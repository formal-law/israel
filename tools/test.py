#!/usr/bin/env python3
"""Run the tests of the laws against ../lawbook-israel. Name folders of tests/ to run only those.

With --draft they run against publications/, that is, before a correction is released.

A large law is tested in parts. Together the parts must be the published rules, byte for byte.
"""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from history import BOOK, EVENTS, ROOT, require

HEREBY = ROOT.parent / "hereby"
LAW = Path(os.environ.get("LAW", HEREBY / ".lake/build/bin/law")).resolve()
LEXICON = HEREBY / "lexicons/he.txt"


def law(*args):
    run = subprocess.run([LAW, *args], capture_output=True, encoding="utf-8", timeout=600)
    require(run.returncode == 0, f"law {args[0]}: {(run.stderr + run.stdout).strip()[-300:]}")
    return run.stdout.strip()


def latest():
    """The last state of each law in publications/."""
    return {path.parent.name: path.parent for path in sorted(EVENTS.glob("*/files/*/rules.law"), key=lambda path: path.parts[-4])}


def redirect(manifest, folder, place):
    """A copy of a test manifest in which place() has chosen the file of every published law."""
    lines = []
    for line in manifest.read_text().splitlines():
        words = line.split(" ")
        for i, word in enumerate(words[1:], 1):
            path = (manifest.parent / word).resolve()
            if ("/" in word or "." in word) and path.is_file():
                words[i] = str(redirect(path, folder, place) if path.suffix == ".parts" else place(path))
        lines.append(" ".join(words))
    copy = Path(folder) / f"{sha256(str(manifest).encode()).hexdigest()[:12]}-{manifest.name}"
    copy.write_text("\n".join(lines) + "\n")
    return copy


def drafted(path, laws=None):
    """The file in publications/ for a file of ../lawbook-israel."""
    if not path.is_relative_to(BOOK.resolve()):
        return path
    laws = laws or latest()
    return laws[path.parent.name] / path.name


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def whole(manifest, place):
    with TemporaryDirectory() as folder:
        expect(manifest, redirect(manifest, folder, place) if place else manifest)


def expect(source, book):
    law("check", book)
    contract, answers = source.with_suffix(".contract"), source.with_suffix(".answers.json")
    require(contract.exists() or answers.exists(), "No expectations")
    if any(line.startswith(("use ", "include ")) for line in source.read_text().splitlines()):
        law("verify", book)
    if contract.exists():
        law("verify", book, contract)
    if answers.exists():
        for query, expected in json.loads(answers.read_text()).items():
            require(json.loads(law("ask", book, query, "--json")) == expected, f"Different answer to {query}")


def parts(receipt, place):
    info = json.loads(receipt.read_text())
    folder = receipt.parent / (receipt.name.removesuffix(".slices.json") + ".units")
    book = (receipt.parent / info["book"]).resolve()
    book = place(book) if place else book
    require(digest(book) == info["rules"], "The rules have changed since these tests were divided")
    require(digest(folder / "split.json") == info["spec"], "split.json has changed")
    require(all(digest(folder / name) == value for name, value in info["files"].items()), "A test file has changed")
    split = json.loads((folder / "split.json").read_text())
    require(set(split["parts"]) == set(split["assemblies"]), "A part has no tests")
    require(b"".join((folder / f"{part}.law").read_bytes() for part in split["parts"]) == book.read_bytes(), "The parts are not the published rules")
    lines = book.read_bytes().splitlines()
    with TemporaryDirectory() as directory:
        for part, case in split["assemblies"].items():
            require(case["books"].count(part + ".law") == 1, "A part does not test its own rules")
            for name in case["books"]:
                following = iter(lines)
                require(all(not line.strip() or line in following for line in (folder / name).read_bytes().splitlines()),
                        f"{name} has lines that are not in the published rules")
            manifest = Path(directory) / f"{part}.parts"
            manifest.write_text("".join(f"{kind} {folder / name} lexicon {LEXICON}\n" for kind, name in
                                        [*(("book", b) for b in case["books"]), ("record", case["record"])]))
            law("check", manifest)
            result = law("verify", manifest, folder / case["contract"])
            require(re.search(r"^verified .* on [1-9]", result, re.M) and " on 0 tuples " not in result, f"{part} tests nothing")


def main():
    tests = ROOT / "tests"
    names = [name for name in sys.argv[1:] if name != "--draft"]
    laws = latest()
    place = (lambda path: drafted(path, laws)) if "--draft" in sys.argv else None
    chosen = names or [folder.name for folder in tests.iterdir() if folder.is_dir() and folder.name != "shared"]
    jobs = sorted(path for name in chosen for pattern in ("*.parts", "*.slices.json") for path in (tests / name).glob(pattern))
    for name in chosen:
        require(any(path.parent.name == name for path in jobs), f"No tests in {name}")

    def one(path):
        try:
            (parts if path.name.endswith(".slices.json") else whole)(path, place)
        except (OSError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
            return f"{path.relative_to(tests)}: {error}"

    with ThreadPoolExecutor(int(os.environ.get("JOBS", 4))) as pool:
        failures = [failure for failure in pool.map(one, jobs) if failure]
    print(*failures, f"{len(jobs) - len(failures)} of {len(jobs)} passed", sep="\n")
    sys.exit(bool(failures))


if __name__ == "__main__":
    main()
