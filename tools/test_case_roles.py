"""Run with python3 -B tools/test_case_roles.py. Checks a small record with Hereby."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import case_slices
import cases
from test import LEXICON, law


ROLES = "תפקיד Sender = Person\nתפקיד Recipient=Person # same roster\n"
RULES = """נתון sent(sender:Sender,recipient:Recipient) סגור
נתון receipt(Recipient,Sender) סגור
הגדרה missing(s:Sender,r:Recipient)
  לפי "Outstanding" אם sent(s,r) וגם אינו receipt(r,s)
"""
FACTS = """## Direction
סוג Person = Cy, Ada
כן sent(Ada,Bo)
כן receipt(Bo,Ada)
כן sent(Bo,Bo)
? no: missing(@Ada,@Bo)
? yes: missing(@Bo,@Bo)
? no: missing(@Di,@Ada)
"""


class CaseRoles(unittest.TestCase):
    def test_one_roster_across_files_and_both_directions(self):
        with TemporaryDirectory() as directory:
            body, roles, record = [Path(directory) / name for name in ("body.law", "roles.law", "all.law")]
            body.write_text(RULES)
            roles.write_text(ROLES)
            rules = case_slices.declarations([body, roles])
            situations = cases.parse(FACTS, None)
            generated = cases.complete(rules, situations)
            plain = RULES.replace("Sender", "Person").replace("Recipient", "Person")
            self.assertEqual(generated, cases.complete(plain, situations))
            self.assertEqual(generated.splitlines()[0], "סוג Person = Cy, Ada, Bo, Di")
            record.write_text(rules + generated)
            contract = record.with_suffix(".contract")
            contract.write_text(cases.contract(situations[0][2]))
            law("--lexicon", LEXICON, "verify", record, contract)
            record.write_text(rules.replace("receipt(r,s)", "receipt(s,r)") + generated)
            with self.assertRaisesRegex(ValueError, "argument 1.*Sender.*Recipient"):
                law("--lexicon", LEXICON, "check", record)

    def test_shared_with_plain_columns_and_other_domains_kept_separate(self):
        rules = ROLES + RULES + "נתון other(Person,Item) סגור\n"
        facts = cases.parse("## Shared\nכן other(Ada,Box)\nכן sent(Bo,Ada)\n", None)
        self.assertEqual(cases.complete(rules, facts).splitlines()[:2], ["סוג Item = Box", "סוג Person = Ada, Bo"])

    def test_declared_carrier_and_manual_additions(self):
        rules = "סוג Person=Ada,Bo\n" + ROLES + RULES
        self.assertNotIn("סוג", cases.complete(rules, cases.parse("## Fixed\nכן sent(Bo,Ada)\n", None)))
        with self.assertRaisesRegex(ValueError, "no names to add to Person"):
            cases.complete(rules, cases.parse(FACTS, None))
        with self.assertRaisesRegex(ValueError, "Sender shares the Person roster"):
            cases.complete(ROLES + RULES, cases.parse("## Extra\nסוג Sender = Cy\n", None))

    def test_defaults_follow_the_carrier(self):
        for annotation in ("יחידה Amount = crown", "נקודה Amount = day"):
            rules = ROLES + RULES + f"תפקיד Value = Amount\n{annotation}\nנתון paid(Sender,Value) סגור\n"
            self.assertEqual(cases.complete(rules, []), "סוג Amount = 0\nסוג Person = אין\n")

    def test_role_only_in_a_quantifier(self):
        rules = ROLES + 'הגדרה same()\n  לפי "Identity" אם קיים s:Sender (קיים r:Recipient (s = r))\n'
        situations = cases.parse("## People\nסוג Person = Ada, Bo\n? yes: same()\n", None)
        self.assertEqual(cases.complete(rules, situations), "סוג Person = Ada, Bo\n\n# People\n")

    def test_signatures_and_invalid_role_domains(self):
        with self.assertRaisesRegex(ValueError, "sent takes Sender, Recipient"):
            cases.complete(ROLES + RULES, cases.parse("## Short\nכן sent(Ada)\n", None))
        for declaration in ("תפקיד Agent = Sender", "תפקיד Sender = Item", "סוג Recipient = Ada"):
            with self.subTest(declaration=declaration), self.assertRaises(ValueError):
                cases.complete(declaration + "\n" + ROLES + RULES, [])


if __name__ == "__main__":
    unittest.main()
