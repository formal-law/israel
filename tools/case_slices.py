"""Bind one .facts file to a checked chapter assembly, with no paths in its header."""
import json
import os
import re

from chapter_plan import split_plan
from history import BOOK, EVENTS, ROOT, require
from sections import TITLES


NAME = r"[A-Za-z0-9][A-Za-z0-9_-]*"
HEADER = re.compile(rf"# slice ({NAME})\.slices\.json ({NAME})")


def titles():
    return ({name: details[0] for name, details in TITLES.items()}
            | json.loads((ROOT / "inventory/mapping.json").read_text())["folders"])


def local(file):
    require(file.resolve() == file and file.is_file(), f"Missing or linked file: {file.name}")


def books(law, path, stem, part):
    """Resolve through the law's own test ID, even for facts outside the repository."""
    code = titles().get(law.name)
    require(code and re.fullmatch(NAME, code), "Unknown test ID")
    folder = ROOT / "tests" / code
    location = path.parent.resolve()
    require(not re.search(r"[\s#]", f"{folder}{location / path.name}"), f"{path.name}: unsafe manifest path")
    require(not location.is_relative_to(ROOT / "tests") or location == folder, "Wrong test folder for this law")
    receipt = folder / f"{stem}.slices.json"
    units = folder / f"{stem}.units"
    local(receipt)
    local(units / "split.json")
    info = json.loads(receipt.read_text())
    # Only the ID denotes the latest edition. A pinned edition names its publication.
    if stem == code:
        book = BOOK / law.name / "rules.law"
        rules = law / "rules.law"
    else:
        book = rules = EVENTS / stem / "files" / law.name / "rules.law"
    require(info["book"] == os.path.relpath(book, folder), f"{receipt.name}: wrong title or edition")
    local(rules)

    # split_plan reads every receipt file and part, and requires every assembly
    # file to be in the receipt. Check their paths before it opens any of them.
    for name in info["files"]:
        require(re.fullmatch(r"[\w-][\w.-]*", name), f"{receipt.name}: unsafe file name")
        local(units / name)
    layout = json.loads((units / "split.json").read_text())
    require(all(name + ".law" in info["files"] for name in layout["parts"]), "Receipt omits a part")
    _, assemblies, *_ = split_plan(receipt, rules)
    require(part in assemblies, f"{receipt.name}: unknown assembly {part}")
    selected = assemblies[part]["books"]
    require(isinstance(selected, list) and all(name.endswith(".law") for name in selected), "Invalid assembly books")
    return [units / name for name in selected]


def read(path, law):
    """Return facts and optional chapter books, retaining physical line numbers."""
    text = path.read_text()
    headers = list(re.finditer(r"^[ \t]*#[ \t]*slice\b.*", text, re.M))
    if not headers:
        return text, []
    first = headers[0]
    match = HEADER.fullmatch(first[0].strip())
    require(len(headers) == 1 and not text[:first.start()].strip() and match,
            f"{path.name}: put # slice NAME.slices.json ASSEMBLY once at the start")
    require(path.suffix == ".facts", f"{path.name}: expected a .facts file")
    for suffix in (".law", ".parts", ".contract"):
        require(not path.with_suffix(suffix).is_symlink(), f"{path.name}: linked output")
    try:
        selected = books(law, path, *match.groups())
    except (KeyError, TypeError, AttributeError) as error:
        raise ValueError(f"{path.name}: malformed slice receipt or split") from error
    return text[:first.start()] + text[first.end():], selected


def declarations(selected):
    return "\n".join(book.read_text() for book in selected)
