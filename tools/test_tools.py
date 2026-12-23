"""Checks of the tools that need no engine: python3 -B tools/test_tools.py"""
import unittest

from history import BOOK, EVENTS
from test import drafted, latest
from weaken import weaker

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

    def test_a_draft_is_the_last_state_of_a_law(self):
        laws, order = latest(), {}
        for path in EVENTS.glob("*/files/*/rules.law"):
            order.setdefault(path.parts[-2], []).append(path.parts[-4])
        self.assertEqual({name: folder.parts[-3] for name, folder in laws.items()}, {name: max(all_) for name, all_ in order.items()})
        for name in laws:
            self.assertTrue(drafted((BOOK / name / "rules.law").resolve(), laws).is_file())


unittest.main() if __name__ == "__main__" else None
