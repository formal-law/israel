#!/usr/bin/env python3
"""Run the tests of the laws against ../lawbook-israel. Name folders of tests/ to run only those.

With --draft they run against publications/, that is, before a correction is released.

With --draft --cache DIR, reuse passing jobs from a trusted local directory outside the
checkout. Use the ordinary law executable and a stable system environment. Unrecognized
dependencies always run. Omit --cache to check every job from scratch.

A large law is tested in parts. Together the parts must be the published rules, byte for byte.
"""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest, sha256
import json
import os
from pathlib import Path
import re
from stat import S_ISREG
import subprocess
import sys
from tempfile import NamedTemporaryFile, TemporaryDirectory

import history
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


def reference(manifest, word):
    if "/" in word or "." in word:
        path = (manifest.parent / word).resolve()
        if path.is_file():
            return path


def redirect(manifest, folder, place):
    """A copy of a test manifest in which place() has chosen the file of every published law."""
    lines = []
    for line in manifest.read_text().splitlines():
        words = line.split(" ")
        for i, word in enumerate(words[1:], 1):
            if path := reference(manifest, word):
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
    with path.open("rb") as source:
        return file_digest(source, "sha256").hexdigest()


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


def library_inputs(path):
    """Hereby's Library.load reads paths relative to the library, without draft redirection."""
    text = path.read_bytes().decode()
    require(not re.search(r"[^\S \t\r\n]", text), "Unusual library syntax")
    for line in text.split("\n"):
        match line.partition("#")[0].split():
            case [] | ["concept", _] | ["sorts", *_]:
                continue
            case ["rules" | "contract", name]:
                yield path.parent / name
            case ["terms", *names]:
                yield from (path.parent / name for name in names)
            case _:
                raise ValueError("Unknown library field")


def manifest_inputs(path, place, parents=()):
    """Cache only directives whose file arguments we can account for in full."""
    require(path not in parents, "Circular include")
    yield path
    for line in path.read_text().splitlines():
        if not line or line.startswith("#"):
            require(not any(reference(path, word) for word in line.split(" ")[1:]), "Reference in a comment")
            continue
        words = line.split()
        require(line == " ".join(words) and "#" not in line, "Unusual manifest syntax")
        match words:
            case ["include", _] | ["use", _, "as", _] | ["use", _, "as", _, "expect", _]:
                files = {1}
            case ["book" | "record" | "library" | "interpretation" | "contract", _, *tail]:
                files = {1}
                if tail[:1] == ["as"] and len(tail) >= 2:
                    tail = tail[2:]
                if tail[:1] == ["lexicon"] and len(tail) >= 2:
                    files.add(len(words) - len(tail) + 1)
                    tail = tail[2:]
                require(not tail or re.fullmatch(r"within \w+:\w+ (?:sharing|varying)(?: \w+)+", " ".join(tail)),
                        "Unknown part option")
            case ["bind", _, _] | ["supply" | "extend", _] | ["expose", _, "at", _, *_]:
                files = set()
            case _:
                raise ValueError("Unknown manifest directive")
        for i, word in enumerate(words[1:], 1):
            source = reference(path, word)
            require(bool(source) == (i in files), "Unresolved or ambiguous reference")
            if not source:
                continue
            if words[0] == "include":
                require(source.suffix == ".parts", "Unknown include format")
                yield from manifest_inputs(source, place, (*parents, path))
                continue
            actual = place(source)
            require(source.suffix != ".parts" and not re.search(r"[\s#]", str(actual)), "Unusual file name")
            yield source
            if source != actual:
                yield actual
            if words[0] == "use":
                yield from library_inputs(actual)


def inputs(job, place):
    if job.suffix == ".parts":
        yield from manifest_inputs(job, place)
        expectations = [job.with_suffix(suffix) for suffix in (".contract", ".answers.json")]
        present = [file for file in expectations if file.is_file()]
        require(present and all(file.is_file() or not file.exists() for file in expectations), "Missing expectations")
        yield from present
        return

    yield job
    info = json.loads(job.read_text())
    require(info.keys() == {"book", "rules", "spec", "files"}, "Unknown receipt")
    source = (job.parent / info["book"]).resolve()
    yield source
    yield place(source)
    yield LEXICON
    folder = job.parent / (job.name.removesuffix(".slices.json") + ".units")
    yield folder / "split.json"
    split = json.loads((folder / "split.json").read_text())
    require(split.keys() == {"parts", "assemblies"}, "Unknown split")
    # Check both lists independently. A receipt can omit a file used by the assembly.
    files = set(info["files"]) | {part + ".law" for part in split["parts"]}
    for case in split["assemblies"].values():
        require(case.keys() == {"books", "record", "contract"}, "Unknown assembly")
        files.update([*case["books"], case["record"], case["contract"]])
    require(not re.search(r"[\s#]", f"{folder}{LEXICON}"), "Unusual manifest path")
    for name in sorted(files):
        require(re.fullmatch(r"[\w.-]+", name), "Unusual assembly path")
        yield folder / name


def key(value):
    return sha256(json.dumps(value).encode()).hexdigest()


def snapshot(files, context):
    """Content determines reuse. Separately compare file identities across the run."""
    contents, stamps = [], []
    for path in files:
        info = path.stat()
        require(S_ISREG(info.st_mode), "Not a regular file")
        contents.append((str(path), digest(path)))
        stamps.append((info.st_dev, info.st_ino, info.st_ctime_ns))
    return key([context, contents]), stamps


def cacheable_engine():
    # The ordinary law CLI bundles its readers. A wrapper or a custom loader can add hidden inputs.
    with LAW.open("rb") as executable:
        return executable.read(2) != b"#!" and not any(os.environ.get(name) for name in (
            "LD_PRELOAD", "LD_AUDIT", "LD_LIBRARY_PATH", "DYLD_INSERT_LIBRARIES", "DYLD_LIBRARY_PATH"))


def engine():
    require(os.access(LAW, os.X_OK), "Cannot execute law")
    env = sorted((k, v) for k, v in os.environ.items() if
                 k.startswith(("LC_", "LEAN", "LD_", "GLIBC", "PYTHON")) or
                 k in ("LAW", "LANG", "JOBS", "PATH", "TMPDIR", "TZ"))
    return snapshot([LAW, Path(__file__), Path(history.__file__), Path(sys.executable)],
                    [sys.version, str(sys.flags), str(Path.cwd()), env])


def job_snapshot(job, place, context):
    try:
        return snapshot(inputs(job, place), context)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError):
        # A missing dependency, malformed input or unfamiliar format must face the real checks.
        return None


def selected(names):
    tests = ROOT / "tests"
    chosen = names or [folder.name for folder in tests.iterdir() if folder.is_dir() and folder.name != "shared"]
    jobs = sorted(path for name in chosen for pattern in ("*.parts", "*.slices.json") for path in (tests / name).glob(pattern))
    covered = {path.parent.name for path in jobs}
    for name in chosen:
        require(name in covered, f"No tests in {name}")
    return jobs


def main():
    parser = ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--draft", action="store_true")
    parser.add_argument("--cache", type=Path, metavar="DIR")
    parser.add_argument("names", nargs="*")
    args = parser.parse_intermixed_args()
    if args.cache and not args.draft:
        parser.error("--cache requires --draft")
    if args.cache and not cacheable_engine():
        print("Cache disabled for a script wrapper or custom library loader", file=sys.stderr)
        args.cache = None
    jobs = selected(args.names)
    laws = latest()
    place = (lambda path: drafted(path, laws)) if args.draft else None
    hits, pending = set(), {}
    if args.cache:
        args.cache.mkdir(mode=0o700, parents=True, exist_ok=True)
        context = engine()
        for path in jobs:
            if before := job_snapshot(path, place, context[0]):
                marker = args.cache / (key(str(path)) + ".passed")
                if marker.is_file() and marker.read_bytes() == before[0].encode():
                    hits.add(path)
                pending[path] = (marker, before)

    def one(path):
        if path in hits:
            return
        try:
            (parts if path.name.endswith(".slices.json") else whole)(path, place)
        except (OSError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
            print(f"{path.relative_to(ROOT / 'tests')}: {error}", flush=True)
            return error
        # Save at once, so that an interrupted run keeps its passes. Nothing may have changed since the job began.
        if path in pending:
            marker, before = pending[path]
            if job_snapshot(path, place, context[0]) == before and engine() == context:
                with NamedTemporaryFile(dir=args.cache, delete=False) as temp:
                    temp.write(before[0].encode())
                Path(temp.name).replace(marker)

    with ThreadPoolExecutor(int(os.environ.get("JOBS", 4))) as pool:
        failures = [(path, error) for path, error in zip(jobs, pool.map(one, jobs)) if error]
    if args.cache:
        print(f"{len(hits)} reused, {len(jobs) - len(hits)} run")
        if (any(job_snapshot(path, place, context[0]) != before for path, (_, before) in pending.items())
                or selected(args.names) != jobs or latest() != laws or engine() != context):
            sys.exit("Inputs changed during verification. Only unchanged jobs were saved. Run again.")
    print(f"{len(jobs) - len(failures)} of {len(jobs)} passed")
    sys.exit(bool(failures))


if __name__ == "__main__":
    main()
