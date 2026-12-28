"""Compare the same contract before and after one change to a generated draft record."""
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

import audit_cases
import audit_roles
from case_slices import NAME, local
import cases
from check_worlds import book_for
from history import BOOK, ROOT, require
from test import LAW, LEXICON, redirect


def verify(manifest, contract, count):
    """Return failed case numbers, or None for a rejected record."""
    run = subprocess.run([LAW, "verify", manifest, contract, "--json"], capture_output=True, timeout=600)
    report = json.loads(run.stdout)
    require(report["format"] == "law.verify/1", "Unexpected verification format")
    result = run.returncode, report["status"]
    if result == (1, "error"):
        failure = report["failure"]
        if failure["reason"] in ("invalid", "inconsistent"):
            return None
        if failure["reason"] == "limit":
            resource = failure.get("resource")
            requested, bound = failure.get("requested"), failure.get("bound")
            if (isinstance(resource, str) and re.fullmatch("[a-z ]+", resource)
                    and isinstance(requested, int) and isinstance(bound, int)):
                raise ValueError(f"Engine limit for {resource} ({requested} requested, bound {bound}). No comparison.")
    require(result in ((0, "verified"), (2, "counterexample")), "Engine failed to complete verification")
    check, = report["contracts"]
    require(check["source"] == str(contract) and len(check["properties"]) == count > 0,
            "Missing or unexpected claims")
    failed = []
    for i, prop in enumerate(check["properties"], 1):
        require(prop["name"] == f"case{i}" and prop["checked"] == prop["tuples"] == 1, "Incomplete claim")
        if (failure := prop["failure"]) is not None:
            require(failure["replayed"] is True and failure["tuple"] == f"case{i}()", "Unconfirmed counterexample")
            failed.append(i)
    require(bool(failed) == (run.returncode == 2), "Inconsistent verification report")
    return failed


def compare(key, filename, change):
    """Run a transform of (record, fact lines, groups) and report changed claims.

    The transform returns the altered record and a description of the edit.
    Reject unsupported layouts before verifying either version.
    """
    folder = ROOT / "tests" / key
    path = folder / Path(filename).name
    require(re.fullmatch(NAME, key) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*\.facts", path.name)
            and filename in (path.name, str(path.relative_to(ROOT))), "Use ID RECORD.facts")
    local(path)
    text = path.read_text()
    require(not re.search(r"^\s*#\s*slice\b", text, re.M), "Sliced records are unsupported")
    lines = text.splitlines()
    parts, record, contract = (path.with_suffix(ext) for ext in (".parts", ".law", ".contract"))
    for file in (parts, record, contract):
        local(file)
    audit = next(audit_roles.scan([key], audit_roles.PERSON))
    rules = ROOT / audit["path"]
    published = book_for(parts)
    require(published == BOOK.resolve() / rules.parent.name / "rules.law", "Manifest refers to a different book")
    evidence = folder / "cases.md"
    answers = cases.written(evidence.read_text()) if evidence.exists() else {}
    audit_cases.generated(path, text, answers, rules.read_text())
    original = record.read_text()
    changed, description = change(original, lines, audit["groups"])
    queries = [n for n, line in enumerate(lines, 1) if line.lstrip().startswith("?")]
    with TemporaryDirectory() as tmp:
        copy = Path(tmp) / record.name
        copy.write_text(original)
        files = {published: rules, record: copy}
        manifest = redirect(parts, tmp, lambda file: files.get(file, file))
        require(manifest.read_text().splitlines() == [f"book {rules} lexicon {LEXICON.resolve()}",
                                                     f"record {copy} lexicon {LEXICON.resolve()}"],
                "Draft manifest does not select the intended rules and record")
        require(verify(manifest, contract, len(queries)) == [], "Original contract does not pass")
        copy.write_text(changed)
        failed = verify(manifest, contract, len(queries))
    print(f"{path.relative_to(ROOT)} {description}. Original contract passed.")
    if failed is None:
        return None
    return [f"case{n} (question line {queries[n - 1]})" for n in failed]
