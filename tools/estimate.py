"""How close the draft of a law is to the engine's grounding limits, record by record.

python3 -B tools/estimate.py ID [NAME ...] [--rules N]

For each manifest tests/ID/NAME.parts (all of them without NAME) this prints the engine's own
estimate on the draft in publications/, over a limit or not, then the clauses that take one
percent or more of a limit. The engine adds up the whole law, including rules that no question
reaches, so tools/test.py can fail where tools/cases.py passed. If the engine names no clause,
the N rules that seem to cost most are listed instead, by a rough count of the text.
"""

import argparse
import re
import subprocess
from tempfile import TemporaryDirectory

from history import ROOT
from test import LAW, drafted, latest, redirect

# The budget in ../hereby/Law/Estimate.lean. Applications with a constant-false body do not count.
LIMITS = {"input tuples": 65_536, "ground heads": 32_768, "applications": 131_072, "witness bindings": 262_144,
          "quantifier branches": 524_288, "aggregate terms": 524_288, "expression nodes": 2_097_152}
FIELD = re.compile(r"([^\s,:()]+)\s*:\s*([^\s,:()]+)")


def costly(text):
    """(quantifier branches, applications, conclusion, label) of every rule, largest first."""
    size = {m[1]: m[2].count(",") + 1 for m in re.finditer(r"^סוג (\S+) = (.*)$", text, re.M)}

    def product(fields):
        total = 1
        for _, kind in FIELD.findall(fields):
            total *= size.get(kind, 1)
        return total

    rows, heads, name = [], 1, ""
    for line in text.splitlines():
        if match := re.match(r"הגדרה ([^(]+)\((.*)\)\s*$", line):
            name, heads = match[1], product(match[2])
        elif match := re.match(r'  לפי ("(?:[^"]|"")*")(?: עבור (.*?))? אם (.*)', line):
            applications = heads * product(match[2] or "")
            branches, stack = 0, [applications]
            for token in re.finditer(r"(?:קיים|כל|מספר|סכום) ((?:[^\s,:()]+:[^\s,:()]+,?)+) \(|\(|\)", match[3]):
                if token[1]:
                    stack.append(stack[-1] * product(token[1]))
                    branches += stack[-1]
                elif token[0] == "(":
                    stack.append(stack[-1])
                elif len(stack) > 1:
                    stack.pop()
            rows.append((branches, applications, name, match[1]))
    return sorted(rows, reverse=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("id")
    parser.add_argument("names", nargs="*")
    parser.add_argument("--rules", type=int, default=5)
    args = parser.parse_args()
    laws = latest()
    for path in sorted((ROOT / "tests" / args.id).glob("*.parts")):
        if args.names and path.stem not in args.names:
            continue
        with TemporaryDirectory() as folder:
            copy = redirect(path, folder, lambda source: drafted(source, laws))
            run = subprocess.run([LAW, "estimate", copy], capture_output=True, encoding="utf-8", timeout=600)
            text = "\n".join((copy.parent / line.split(" ")[1]).read_text() for line in copy.read_text().splitlines()
                             if line.split(" ")[0] in ("book", "record"))
        found = {label: int(match[1]) for label in LIMITS if (match := re.search(rf"(\d+) {label}", run.stdout))}
        if not found:
            print(f"{path.stem}: {(run.stderr + run.stdout).strip()[-300:]}")
            continue
        if skipped := re.search(r"(\d+) constant-false bodies", run.stdout):
            found["applications"] -= int(skipped[1])
        over = [label for label, count in found.items() if count > LIMITS[label]]
        print(f"{path.stem}: " + " · ".join(f"{label} {count:,} ({100 * count // LIMITS[label]}%)" for label, count in found.items())
              + (f" · OVER: {', '.join(over)}" if over else ""))
        clauses = re.findall(r"^\d+% of the .*$", run.stdout, re.M)
        for line in clauses[:args.rules]:
            print(f"  {line}")
        for branches, applications, name, label in [] if clauses else costly(text)[:args.rules]:
            print(f"  {branches:>9,} branches {applications:>8,} applications  {name} {label}")


if __name__ == "__main__":
    main()
