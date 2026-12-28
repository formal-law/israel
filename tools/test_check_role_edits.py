"""Run with python3 -B tools/test_check_role_edits.py. Uses Hereby's parser."""
from pathlib import Path
import unittest
from unittest.mock import patch

import check_role_edits as edits


BEFORE = '''סוג Person = x, y
תפקיד Party = Person
נתון sent(Person,Person) סגור
נתון paid(Person,Person,Money) פתוח
הנחה כל x:Person (מספר i:Person (sent(x,i)) >= 1)
הגדרה owes(x:Person,y:Person) כאשר sent(y,x)
  לפי "1 x" עבור z:Person אם sent(x,z) וגם אינו קיים w:Person (sent(w,y) או w = @x)
  לפי "2" אם סכום i:Person,j:Person,n:Money (paid(i,j,n)) - 1:Money > 2:Money
  לפי "3" אם על־פני כל (sent(x,y)) בהתאמה (sent(y,x) מול sent(x,x)) (חל "1 x" owes(x,y))
'''

AFTER = '''סוג Person = x, y
תפקיד Party = Person
נתון sent(sender:Person,recipient:Person) סגור
נתון paid(payer:Person,payee:Person,amount:Money) פתוח
הנחה כל sender:Person (מספר recipient:Person (sent(sender,recipient)) >= 1)
הגדרה owes(debtor:Person,lender:Person) כאשר sent(lender,debtor)
  לפי "1 x" עבור recipient:Person אם sent(debtor,recipient) וגם אינו קיים sender:Person (sent(sender,lender) או sender = @x)
  לפי "2" אם סכום sender:Person,recipient:Person,amount:Money (paid(sender,recipient,amount)) - 1:Money > 2:Money
  לפי "3" אם על־פני כל (sent(debtor,lender)) בהתאמה (sent(lender,debtor) מול sent(debtor,debtor)) (חל "1 x" owes(debtor,lender))
'''


class RoleEdits(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original = edits.structure(BEFORE.encode())

    def test_renames_are_local_and_leave_constant_and_label_alone(self):
        edits.compare(self.original, edits.structure(AFTER.encode()))

    def test_changed_structure(self):
        for old, new in [
            ("sent(x,z)", "sent(z,x)"),             # same-sort witness and head
            ("sent(w,y)", "sent(w,x)"),             # other head in nested scope
            ("sent(x,i)", "sent(i,x)"),             # assumption
            ("כאשר sent(y,x)", "כאשר sent(x,y)"),   # coverage
            ("paid(i,j,n)", "paid(j,i,n)"),         # sum indices
            ("(sent(x,y))", "(sent(y,x))"),         # across sources
            ("sent(y,x) מול", "sent(x,y) מול"),     # report
            ('"1 x" owes(x,y)', '"1 x" owes(y,x)'),
            ('חל "1 x"', 'חל "2"'),
            ('לפי "1 x"', 'לפי "1 y"'),
            ("אינו קיים", "קיים"),
            ("קיים w", "כל w"),
            ("אינו קיים w:Person (sent(w,y)", "קיים w:Person (אינו sent(w,y)"),
            ("sent(w,y) או w = @x", "w = @x או sent(w,y)"),
            ("w = @x", "w = @y"),
            ("w = @x", "w = x"),
            (" - 1:Money > 2:Money", " - 2:Money > 1:Money"),
            (" >= 1", " > 1"),
            ("סגור", "פתוח"),
            ("Party = Person", "Party = Other"),
            ("Person = x, y", "Person = y, x"),
            ("sent(Person,Person)", "sent(Person,Party)"),
            ("owes(x:Person", "owes(x:Party"),
            ("z:Person", "z:Party"),
            ("w:Person", "w:Party"),
            ("owes(", "due("),
            ("sent(", "gave("),
        ]:
            with self.subTest(old=old, new=new):
                changed = edits.structure(BEFORE.replace(old, new).encode())
                with self.assertRaisesRegex(ValueError, "differs"):
                    edits.compare(self.original, changed)

    def test_forbidden_bindings(self):
        for old, new, error in [
            ("sent(Person,Person)", "sent(x:Person,x:Person)", "Duplicate input"),
            ("y:Person", "x:Person", "Duplicate"),
            ("z:Person", "x:Person", "shadowed"),
            ("w:Person", "z:Person", "shadowed"),
            ("w:Person", "other:Person", "Unbound"),
            ("sent(x,z)", "sent(w,z)", "Unbound"),  # w bound in sibling subtree
            ("paid(i,j,n)", "paid(i,z,n)", "Unbound"),  # z in preceding clause
        ]:
            with self.subTest(old=old, new=new), self.assertRaisesRegex(ValueError, error):
                edits.structure(BEFORE.replace(old, new).encode())

    def test_changed_paths_cover_all_editions_and_untracked_rules(self):
        paths = [Path("publications") / day / "files/event name/rules.law" for day in ("a", "b", "c")]
        names = [str(path).encode() + b"\0" for path in paths]
        with patch.object(edits, "git", side_effect=[names[1] + names[0], names[2]]):
            self.assertEqual(edits.changed("base"), paths)


if __name__ == "__main__":
    unittest.main()
