"""Checks of the tools: python3 -B tools/test_tools.py"""
from calendar import monthrange
from datetime import date, timedelta
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from cases import complete, contract, parse, written
from history import BOOK, EVENTS
from test import LAW, LEXICON, drafted, latest
from weaken import reached, weaker

RULES = '''נתון א(אדם) פתוח
הגדרה ראשון(פ:אדם)
  לפי "1 או 2 וגם" עבור י:יום אם א(פ) וגם (ב(פ,י) או אינו ג(פ)) וגם י >= 0
  לפי "3" אם א(פ)
הגדרה שני(פ:אדם)
  לפי "4" אם אינו קיים י:יום (ב(פ,י) וגם ג(פ))
'''


class Tools(unittest.TestCase):
    def test_each_part_is_taken_out_once(self):
        found = [(line, part) for line, part, _ in weaker(RULES)]
        self.assertEqual(found, [(3, "the whole ground"), (3, "א(פ) וגם"), (3, "(ב(פ,י) או אינו ג(פ)) וגם"), (3, "ב(פ,י) או"),
                                 (3, "או אינו ג(פ)"), (3, "וגם י >= 0"), (4, "the whole ground"), (6, "ב(פ,י) וגם"), (6, "וגם ג(פ)")])

    def test_what_is_left_is_still_a_rule(self):
        for _, part, rules in weaker(RULES):
            self.assertEqual(rules.count("("), rules.count(")"), part)
            self.assertNotRegex(rules, r"(וגם|או|אם)\s+(וגם|או|\)|\n)", part)
            self.assertEqual(len(rules.splitlines()), len(RULES.splitlines()) - (part == "the whole ground"))

    def test_only_tests_that_reach_a_definition_count(self):
        rules = RULES + 'הגדרה שלישי(פ:אדם)\n  לפי "5" אם שני(פ)\n'
        self.assertEqual(reached('define c()\n  under "ראשון" if שלישי(@דן)', [rules]), {"שלישי", "שני"})

    def test_facts_become_a_record(self):
        cases = written("**3.** Dan.  \n*Question:* Is it?  \n*Answer:* **No**, never.\n\n**4.** Dan.\n*Question:* And now?\n*Answer:* **Disputed.** Both.\n")
        self.assertEqual(cases, {"3": ("Is it?", "no"), "4": ("And now?", "disputed")})
        found = parse('# 3\n# a remark\nכן א(דן)\n? ראשון(@רון)\n## 7(a) "Mine"\n? open: ראשון(@דן)\n', cases)
        self.assertEqual([question for _, _, asked in found for question in asked], [("3 Is it?", "no", "ראשון(@רון)"), ('7(a) "Mine"', "open", "ראשון(@דן)")])
        self.assertIn("סוג אדם = דן, רון\n", complete(RULES, found))
        self.assertIn('under "7(a) ""Mine""" if across some record (ראשון(@דן)) and across some record (not (ראשון(@דן)))', contract(found[1][2]))
        self.assertIn("סוג אדם = רון, דן, גד\n", complete(RULES, parse("# 3\nסוג אדם = רון, דן\nכן א(גד)\n? ראשון(@דן)\n", None)))
        with self.assertRaises(ValueError):
            parse("# 5\n? ראשון(@דן)\n", cases)

    def test_zero_argument_relations_need_no_type(self):
        rules = 'נתון א() פתוח\nהנחה א()\nהגדרה ב( )\n  לפי "1" אם א()\nנתון ג(אדם) פתוח\n'
        found = parse("## mixed\nכן א( )\nכן ג(דן)\n? yes: ב() and ג(@דן)\n", None)
        self.assertEqual(complete(rules, found), "סוג אדם = דן\n\n# mixed\nכן א( )\nכן ג(דן)\n")
        for question in ("ב(@דן)", "ג()"):
            with self.assertRaises(ValueError):
                complete(rules, parse(f"## arity\n? yes: {question}\n", None))

    def test_the_calendar_block(self):
        """Months and days between dates, against Python's calendar."""
        block = "סוג ימים = 7, 14\n" + (Path(__file__).parent / "calendar.law").read_text()

        def later(day, months):
            year, month = divmod(day.year * 12 + day.month - 1 + months, 12)
            return date(year, month + 1, min(day.day, monthrange(year, month + 1)[1]))

        number = lambda day: day.year * 10000 + day.month * 100 + day.day
        for first in ("2023-12-29", "2024-01-31", "2024-02-29", "2023-02-28", "1999-11-30", "2000-02-15", "1903-08-31"):
            first = date.fromisoformat(first)
            days = {first} | {later(first, months) + timedelta(step) for months in (0, 1, 2, 12, 24, 36) for step in (-1, 0, 1)}
            days |= {first + timedelta(step) for step in (7, 8, 14, 15)}
            claims = [("חלפו_חודשים", months, day, day >= first and day >= later(first, months)) for day in days for months in (0, 1, 2, 11, 12, 24, 36)]
            claims += [("חלפו_יותר_מ", length, day, (day - first).days > length) for day in days for length in (7, 14)]
            texts = [f"{name}(@{length},@{number(first)},@{number(day)})" for name, length, day, _ in claims]
            with TemporaryDirectory() as folder:
                folder = Path(folder)
                (folder / "rules.law").write_text(block)
                (folder / "facts.law").write_text(complete(block, [("days", [], [("", "yes", text) for text in texts])]))
                (folder / "all.contract").write_text(contract([(str(i), "yes" if claim[3] else "no", text) for i, (claim, text) in enumerate(zip(claims, texts))]))
                (folder / "all.parts").write_text(f"book rules.law lexicon {LEXICON}\nrecord facts.law lexicon {LEXICON}\n")
                run = subprocess.run([LAW, "verify", folder / "all.parts", folder / "all.contract"], capture_output=True, encoding="utf-8")
                self.assertEqual(run.returncode, 0, f"{first}: {(run.stdout + run.stderr)[-300:]}")

    def test_a_draft_is_the_last_state_of_a_law(self):
        laws, order = latest(), {}
        for path in EVENTS.glob("*/files/*/rules.law"):
            order.setdefault(path.parts[-2], []).append(path.parts[-4])
        self.assertEqual({name: folder.parts[-3] for name, folder in laws.items()}, {name: max(all_) for name, all_ in order.items()})
        for name in laws:
            self.assertTrue(drafted((BOOK / name / "rules.law").resolve(), laws).is_file())


unittest.main() if __name__ == "__main__" else None
