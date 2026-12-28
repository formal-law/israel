"""Check role clarifications against the rules in a Git commit.

    python3 -B tools/check_role_edits.py
    python3 -B tools/check_role_edits.py --base HEAD~1 [publications/.../rules.law ...]

Without paths, compare changed rules in publications/ as they stand in the
working tree to --base (default HEAD). Added or removed rules files fail.

Compare Hereby's parsed structure using the current law executable and lexicon
on both versions. Ignore input field names and consistent local renamings.
Comments, formatting and other distinctions lost in parsing are invisible.
The check cannot judge the meaning of a label, including labels exchanged on
two same-sort input fields. Review the wording and run tools/test.py --draft
separately. This does not link, type-check, compile or evaluate the models.
"""
from argparse import ArgumentParser, RawDescriptionHelpFormatter
import json
from pathlib import Path
import subprocess
from tempfile import NamedTemporaryFile

from history import EVENTS, ROOT, require
from test import LEXICON, law

RULES = str(EVENTS.relative_to(ROOT) / "*/files/*/rules.law")


def bind(scope, roles):
    """Hereby forbids both duplicate bindings and shadowing."""
    names = scope + [name for name, _ in roles]
    require(len(names) == len(set(names)), "Duplicate or shadowed role")
    return [sort for _, sort in roles], names


def expression(node, scope):
    """Replace role references by binding positions, preserving ordered subtrees."""
    match node:
        case ["role", name]:
            require(name in scope, "Unbound role")
            return ["role", scope.index(name)]
        case ["every" | "some" | "count", name, sort, body]:
            _, inner = bind(scope, [(name, sort)])
            return [node[0], sort, expression(body, inner)]
        case ["sum", indices, amount, body]:
            sorts, inner = bind(scope, indices + [amount])
            return ["sum", sorts[:-1], sorts[-1], expression(body, inner)]
        case list():
            # Other nodes, call arguments, across sources and report pairs
            # have no binders. Only walk expressions, never sort declarations.
            return [expression(part, scope) for part in node]
        case _:
            return node


def structure(source):
    with NamedTemporaryFile(suffix=".law") as file:
        file.write(source)
        file.flush()
        doc = json.loads(law("--lexicon", LEXICON, "structure", file.name))
    require(doc["format"] == "hereby.structure/1", "Unexpected document version")
    for item in doc["inputs"]:
        fields = [name for name, _ in item["roles"] if name]
        require(len(fields) == len(set(fields)), "Duplicate input field")
        item["roles"] = [sort for _, sort in item["roles"]]
    doc["assumptions"] = [expression(body, []) for body in doc["assumptions"]]
    for relation in doc["relations"]:
        relation["roles"], head = bind([], relation["roles"])
        relation["coverage"] = expression(relation["coverage"], head)
        for clause in relation["clauses"]:
            clause["witnesses"], scope = bind(head, clause["witnesses"])
            clause["body"] = expression(clause["body"], scope)
    return doc


def compare(before, after, where="structure"):
    """Locate the first difference without printing an entire formula."""
    if before == after:
        return
    if isinstance(before, dict) and isinstance(after, dict) and before.keys() == after.keys():
        for key in before:
            compare(before[key], after[key], f"{where}.{key}")
    if isinstance(before, list) and isinstance(after, list):
        for i, (left, right) in enumerate(zip(before, after)):
            compare(left, right, f"{where}[{i}]")
    raise ValueError(f"{where} differs")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def changed(base):
    spec = ":(glob)" + RULES
    tracked = git("diff", "--no-renames", "--name-only", "-z", base, "--", spec)
    new = git("ls-files", "--others", "--exclude-standard", "-z", "--", spec)
    return sorted({Path(name) for name in (tracked + new).decode().split("\0") if name})


def check(base, paths):
    commit = git("rev-parse", "--verify", "--end-of-options", base + "^{commit}").decode().strip()
    paths = paths or changed(commit)
    for path in paths:
        try:
            file = ROOT / path
            require(len(path.parts) == 5 and path.match(RULES) and ".." not in path.parts,
                    "Expected a repository-relative publication rules path")
            require(file.is_file() and file.resolve() == file, "Missing or linked rules file")
            original = git("cat-file", "blob", f"{commit}:{path}")
            compare(structure(original), structure(file.read_bytes()))
        except (ValueError, OSError, subprocess.SubprocessError) as error:
            raise ValueError(f"{path}: {error}") from error
    print(f"Checked parsed rules against {commit[:12]} in {len(paths)} edition{'s' if len(paths) != 1 else ''}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__, formatter_class=RawDescriptionHelpFormatter)
    parser.add_argument("--base", default="HEAD", metavar="REF")
    parser.add_argument("paths", nargs="*", type=Path, metavar="PATH")
    args = parser.parse_args()
    try:
        check(args.base, args.paths)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"{exc}\n")
