#!/usr/bin/env python3
"""Turn short facts into complete test records, and compare the engine's answers with the expected ones.

    python3 -B tools/cases.py LAW FOLDER/NAME.facts ...

LAW is the law's folder name in publications/. Give each numbered situation one question.
Write an expression that holds if the answer is yes. In this example exactly one of two people paid.

    # 12
    כן קיבל(דן)
    לא קיבל(רות)
    משתנה שילם(דן) = payer12
    משתנה שילם(רות) = אינו payer12
    ? זכאי(@דן) and not זכאי(@רות)

Facts use bare values. After ? keep the Hebrew predicates, use English operators (and, or, not)
and prefix every constant with @, including dates and amounts. Every משתנה needs = KEY.
Here = אינו payer12 gives the opposite of the same finding. Use fresh keys for independent unknowns.
All situations in a file share one world. Give people and things distinct names across situations.

Add extra values with סוג KIND = NAME, NAME. For roles, add values to their shared base type.
With calendar.law the list of years is rebuilt from dates. To include a missing year,
add a date in it, for example סוג תאריך = 20240101.
Use # for comments. For tests of your own, use ## TITLE and ? yes: EXPR, ? no: EXPR or ? open: EXPR.

To use only one chapter, start the file with # slice NAME.slices.json ASSEMBLY
before any headings. Use the receipt filename in tests/ID/ and a key from its
split.json assemblies. NAME is the test ID for the latest draft or a publication
folder name for a pinned edition. This works in a scratch folder too.

This writes NAME.law and NAME.parts beside the facts. In a folder without cases.md it checks
numbered situations without showing answers. Beside cases.md it compares answers from publications/
and writes NAME.contract. A disputed case records the current answer as a regression test.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import date
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

import case_slices
from history import BOOK, require
from test import LAW, LEXICON, drafted, latest, redirect

DAY, YEAR, NUMBER, CALENDAR = "תאריך", "שנה", "מספר_יום", "מספרו_בלוח"
OPEN = "across some record ({0}) and across some record (not ({0}))"


def spreadsheet_day(day):
    return (date(day // 10000, day // 100 % 100, day % 100) - date(1899, 12, 30)).days


def written(cases):
    """Read numbered cases with either line breaks or blank lines between paragraphs."""
    found = re.findall(r"^\*\*(\d+)\.\*\*(?:(?!^\*\*\d).*\n)*?"
                       r"\*Question:\*[ \t]*(.*?)[ \t]*\n(?:[ \t]*\n)*"
                       r"\*Answer:\* *\*\*(Yes|No|Undecided|Disputed)\b", cases, re.M)
    return {number: (question, {"Yes": "yes", "No": "no", "Undecided": "open", "Disputed": "disputed"}[answer]) for number, question, answer in found}


def parse(text, cases, name="facts"):
    """The situations of a facts file: (heading, facts, [(label, expected answer, expression)]).
    The expected answer is None if there are no cases to take it from."""
    situations = []
    for number, line in enumerate(text.splitlines(), 1):
        line, where = line.strip(), f"{name}:{number}"
        heading = re.fullmatch(r"# *(\d+)|## *(.+)", line)
        if heading:
            situations.append((heading[1] or heading[2], [], []))
        elif line:
            require(situations, f"{where}: a heading comes first")
            heading, facts, questions = situations[-1]
            if line.startswith("?"):
                inline = re.match(r"\?\s*(yes|no|open)\s*:\s*(.*)", line)
                if inline:
                    label = heading + (f" ({len(questions) + 1})" if questions else "")
                    questions.append((label, *inline.groups()))
                else:
                    require(cases is None or heading in cases, f"{where}: cases.md has no answer for “{heading}”. For a test of your own write ? yes: or ? no: or ? open:")
                    require(not questions, f"{where}: a numbered case has one question")
                    question, answer = ("", None) if cases is None else cases[heading]
                    tag = f" ({answer})" if answer == "disputed" else ""
                    questions.append((f"{heading}{tag} {question}", answer, line[1:].strip()))
            else:
                require(re.match(r"#|(כן|לא|משתנה|סוג) ", line), f"{where}: a fact starts with כן, לא or משתנה")
                facts.append(line)
    return situations


def complete(rules, situations):
    """The whole record: every list of names that the rules use, the calendar, and the facts."""
    def arguments_of(text):
        return [word.strip() for word in text.split(",")] if text.strip() else []

    fields = {name: [field.split(":")[-1].strip() for field in arguments_of(roles)]
              for name, roles in re.findall(r"^(?:נתון|הגדרה) ([^\s(]+)\(([^)]*)\)", rules, re.M)}
    declared, numeric = (set(re.findall(rf"^[ \t]*(?:{word})[ \t]+([^\s=#]+)[ \t]*=", rules, re.M))
                         for word in ("סוג", "יחידה|נקודה"))
    # Signatures keep their role types. Only roster membership uses the shared carrier.
    carriers = {}
    for role, base in re.findall(r"^[ \t]*תפקיד[ \t]+([^\s=#]+)[ \t]*=[ \t]*([^\s=#]+)", rules, re.M):
        require(role not in carriers, f"Duplicate role type {role}")
        require(role not in declared, f"Role {role} already has a domain")
        carriers[role] = base
    for role, base in carriers.items():
        require(base not in carriers, f"Role {role} needs a base domain, got role {base}")
    domains = {carriers.get(kind, kind) for roles in fields.values() for kind in roles}
    names = {kind: {} for kind in domains.union(carriers.values())}
    for heading, facts, questions in situations:
        for more in [fact for fact in facts if fact.startswith("סוג ")]:
            kind, members = more[4:].split("=")
            kind = kind.strip()
            if kind in carriers:
                raise ValueError(f"{heading}: role {kind} shares the {carriers[kind]} roster")
            require(kind in names and kind not in declared, f"{heading}: the rules leave no names to add to {kind}")
            names[kind].update(dict.fromkeys(word.strip() for word in members.split(",")))
        for text in [fact for fact in facts if not fact.startswith(("#", "סוג "))] + [question[2] for question in questions]:
            for relation, arguments in re.findall(r"([^\s(),@]+)\(([^()]*)\)", text):
                arguments = arguments_of(arguments)
                require(relation in fields, f"{heading}: the rules have no {relation}")
                require(len(arguments) == len(fields[relation]), f"{heading}: {relation} takes {', '.join(fields[relation])}")
                asked = text in [question[2] for question in questions]
                for word, kind in zip(arguments, fields[relation]):
                    if not asked or word.startswith("@"):
                        names[carriers.get(kind, kind)][word.lstrip("@")] = None
    lines = []
    if DAY in names and not names[DAY]:
        names[DAY]["20240101"] = None
    if CALENDAR in fields:
        days = sorted(map(int, names[DAY]))
        names[DAY], names[YEAR] = days, sorted({day // 10000 for day in days})
        names[NUMBER] = [spreadsheet_day(day) for day in days]
        lines = ["", "# לוח השנה", *(f"כן {CALENDAR}({day},{spreadsheet_day(day)})" for day in days)]
    elif "בשנה" in fields and DAY in names and YEAR in names:
        # A chapter may load only the part of the calendar that reads years from dates.
        names[YEAR] = sorted({*map(int, names[YEAR]), *(int(day) // 10000 for day in names[DAY])})
    lists = [f"סוג {kind} = {', '.join(map(str, names[kind])) or ('0' if kind in numeric else 'אין')}" for kind in sorted(names) if kind not in declared]
    for heading, facts, _ in situations:
        lines += ["", f"# {heading}", *(fact for fact in facts if not fact.startswith("סוג "))]
    return "\n".join(lists + lines) + "\n"


def contract(questions):
    """One claim for each question. questions: [(label, answer, expression)]"""
    form = {"yes": "{0}", "no": "not ({0})", "open": OPEN}
    return "".join(f"define case{i}()\n  under \"{label.replace(chr(34), chr(34) * 2)}\" if {form[answer].format(text)}\n"
                   for i, (label, answer, text) in enumerate(questions, 1))


def run(name, path, laws):
    """Write the three files and return the lines to print."""
    facts, selected = case_slices.read(path, laws[name])
    draft = selected or [laws[name] / "rules.law"]
    books = selected or [BOOK.resolve() / name / "rules.law"]
    folder = path.parent
    source = folder / "cases.md"
    situations = parse(facts, written(source.read_text()) if source.exists() else None, path.name)
    questions = [question for _, _, asked in situations for question in asked]
    require(questions, f"{path.name} asks nothing")
    require(len({label for label, _, _ in questions}) == len(questions), f"{path.name}: two tests have the same heading")
    record = path.with_suffix(".law")
    record.write_text(f"# Written by tools/cases.py from {path.name}. Change that file.\n" + complete(case_slices.declarations(draft), situations))
    relative = lambda file: os.path.relpath(file, folder.resolve())
    path.with_suffix(".parts").write_text("".join(f"book {relative(book)} lexicon {relative(LEXICON)}\n" for book in books)
                                          + f"record {record.name} lexicon {relative(LEXICON)}\n")
    lines, settled, wrong = [], [], 0
    with TemporaryDirectory() as scratch:
        scratch = Path(scratch)
        (scratch / "q.law").write_text("".join(f"define q{i}()\n  under \"q{i}\" if {text}\n" for i, (_, _, text) in enumerate(questions)))
        (scratch / "q.parts").write_text("".join(f"book {book} lexicon {LEXICON}\n" for book in draft)
                                         + f"book q.law\nrecord {record.resolve()} lexicon {LEXICON}\n")
        law = lambda *args: subprocess.run([LAW, *args], capture_output=True, encoding="utf-8", timeout=600)
        # One run builds the record and checks all the expected answers. Only a surprise needs a question at a time.
        # Without expected answers, or if the build fails, check gives the size or the reason.
        matched, size = set(), "all answers checked together"
        if all(expected in ("yes", "no", "open") for _, expected, _ in questions):
            (scratch / "q.contract").write_text(contract(questions))
            report = law("verify", scratch / "q.parts", scratch / "q.contract").stdout
            matched = {int(number) - 1 for number in re.findall(r"^verified case(\d+) on [1-9]", report, re.M)}
        if len(matched) < len(questions):
            check = law("check", scratch / "q.parts")
            size = (check.stdout + check.stderr).strip().replace(f"{scratch}/", "")
            if check.returncode:
                path.with_suffix(".contract").unlink(missing_ok=True)
                return [f"{path.name}: {size}"], True
        for i, (label, expected, text) in enumerate(questions):
            if expected is None:
                continue
            if i in matched:
                settled.append((label, expected, text))
                continue
            answer = law("ask", scratch / "q.parts", f"q{i}()")
            said = (answer.stdout + answer.stderr).strip()
            require(answer.returncode == 0, f"{label}: {said[:200]}")
            got = {"always": "yes", "never": "no"}.get(said, "open")
            settled.append((label, got if expected == "disputed" else expected, text))
            if expected == "disputed":
                lines.append(f"{path.name}: disputed, now {got}: {label}")
            elif expected != got:
                wrong += 1
                lines.append(f"{path.name}: expected {expected}, got {got}: {label}")
    if settled:
        path.with_suffix(".contract").write_text(contract(settled))
    return lines + [f"{path.name}: {wrong} of {len(settled)} unexpected; {size}"], wrong > 0


def ground(path, laws):
    """The questions reach only some of the rules. tools/test.py grounds them all, and may meet a limit or an empty type."""
    with TemporaryDirectory() as folder:
        book = redirect(path.with_suffix(".parts"), folder, lambda rules: drafted(rules, laws))
        check = subprocess.run([LAW, "check", book], capture_output=True, encoding="utf-8", timeout=600)
        message = (check.stdout + check.stderr).strip().replace(f"{folder}/", "")
        return [f"{path.name}: tools/test.py will fail: {message}"] if check.returncode else []


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    laws = latest()
    require(sys.argv[1] in laws, f"No law {sys.argv[1]} in publications/")

    def one(path):
        try:
            lines, wrong = run(sys.argv[1], path, laws)
            more = ground(path, laws)
            return lines + more, wrong or bool(more)
        except (OSError, ValueError, subprocess.TimeoutExpired) as error:
            return [f"{path.name}: {error}"], True

    with ThreadPoolExecutor(int(os.environ.get("JOBS", 4))) as pool:
        failed = False
        for lines, wrong in pool.map(one, map(Path, sys.argv[2:])):
            print(*lines, sep="\n", flush=True)
            failed |= wrong
    sys.exit(failed)


if __name__ == "__main__":
    main()
