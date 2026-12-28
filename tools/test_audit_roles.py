"""Run with python3 -B tools/test_audit_roles.py. Uses Hereby on small fragments."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import audit_roles as audit


RULES = """# A call in a comment does not count: pays(x,y)
נתון sent(אדם,on:Day,q:אדם,Day) פתוח
נתון pays(payer:אדם,payee:אדם) פתוח
נתון parties(אדם,אדם,אדם) פתוח

הגדרה owed(t:Day,a:אדם,b:אדם) כאשר pays(b,a)
  לפי "1" עבור recipient:אדם אם sent(a,t,recipient,t) וגם pays(a,b) וגם pays(b,a)
  לפי "2" אם קיים x:אדם (pays(b,x)) וגם parties(b,@x,a)
הנחה כל a:אדם (כל b:אדם (pays(a,b)))
הגדרה enough(payer:אדם,payee:אדם)
  לפי "3" אם מספר x:אדם (owed(@today,payer,x)) > 0
  לפי "4" אם סכום x:אדם,amount:Money (pays(x,payee)) > 0
"""


class Roles(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        folders = {}
        for name, rules in [("one", RULES), ("other", "נתון unrelated(x:אדם,y:Day) פתוח\n")]:
            path = root / "publications" / "draft" / "files" / name
            path.mkdir(parents=True)
            (path / "rules.law").write_text(rules)
            folders[name] = path
        self.enterContext(patch.object(audit, "ROOT", root))
        self.enterContext(patch.object(audit, "latest", return_value=folders))
        self.enterContext(patch.object(audit, "titles", return_value={"one": "il1", "other": "il2"}))

    def report(self, *args):
        with redirect_stdout(StringIO()) as output:
            audit.main(args)
        self.assertTrue(output.getvalue().isascii())
        return output.getvalue()

    def test_anonymous_and_one_letter_groups_overlap(self):
        result = json.loads(self.report("--json"))
        self.assertEqual(result["totals"]["scanned"], 2)
        self.assertEqual(result["totals"]["matched"], 1)
        self.assertEqual(result["totals"]["input"], dict(groups=3, unnamed=2, one_letter=1))
        self.assertEqual(result["totals"]["derived"], dict(groups=2, unnamed=0, one_letter=1))
        first, second = result["books"]
        self.assertEqual(first["path"], "publications/draft/files/one/rules.law")
        self.assertEqual(second["groups"], [])
        sent, pays, parties, owed, enough = first["groups"]
        self.assertEqual((sent["line"], sent["positions"], sent["roles"]), (2, [1, 3], ["", "q"]))
        self.assertEqual((sent["unnamed"], sent["one_letter"]), ([1], [3]))
        self.assertEqual(sent["calls"][0]["origins"], [2, "local"])
        self.assertEqual((pays["unnamed"], pays["one_letter"]), ([], []))
        self.assertEqual(parties["positions"], [1, 2, 3])
        self.assertEqual(owed["one_letter"], [2, 3])
        self.assertEqual(enough["calls"], [])

    def test_projection_preserves_coverage_repeated_calls_and_scope(self):
        result = json.loads(self.report("--json", "il1", "il1"))
        self.assertEqual(result["totals"]["scanned"], 1)
        _, pays, parties, owed, _ = result["books"][0]["groups"]
        self.assertEqual([(c["line"], c["origins"], c["reversed"]) for c in pays["calls"]], [
            (6, [3, 2], True), (7, [2, 3], False), (7, [3, 2], True),
            (8, [3, "local"], False), (9, ["local", "local"], False), (12, ["local", 2], False)])
        self.assertIsNone(pays["calls"][4]["caller"])
        triple = parties["calls"][0]
        self.assertEqual(triple["origins"], [3, "value", 2])
        self.assertEqual(triple["one_letter"], [1, 3])
        self.assertTrue(triple["reversed"])
        self.assertEqual(owed["calls"][0]["origins"], [1, "local"])
        self.assertEqual(owed["calls"][0]["one_letter"], [3])

    def test_other_sorts_and_plain_worklist(self):
        self.assertEqual(json.loads(self.report("--all-sorts", "--json"))["totals"]["groups"], 6)
        self.assertIn("il1 input 2 positions 2,4 unnamed 4 one-letter - calls 7 local - reversed -",
                      self.report("--sort", "Day", "il1"))
        self.assertIn("calls 6,7,8,9,12 local 8,9,12 reversed 6,7 one-letter calls 6,7,8,9,12",
                      self.report("il1"))
        self.assertNotIn("positions 2,4", self.report("il1"))

    def test_shared_carrier_and_optional_participant(self):
        path = audit.latest()["one"] / "rules.law"
        path.write_text("""תפקיד Sender = אדם
תפקיד Recipient = אדם
נתון sent(s:Sender,r:Recipient) סגור
נתון waived(s:Sender) סגור
הגדרה complete(s:Sender,r:Recipient)
  לפי "1" אם waived(s) או sent(s,r)
  לפי "2" אם waived(s) וגם אינו sent(s,r)
""")
        result = json.loads(self.report("--json", "il1"))
        sent, complete = result["books"][0]["groups"]
        self.assertEqual(sent["sorts"], ["Sender", "Recipient"])
        self.assertEqual(complete["omissions"], [{"line": 6, "positions": [2]}])
        self.assertEqual(complete["negated_only"], [{"line": 7, "positions": [2]}])
        self.assertEqual(result["totals"]["omissions"], 1)
        self.assertEqual(result["totals"]["negated_only"], 1)
        self.assertEqual(complete["separate_people"], [])

    def test_qualifications_shared_day_and_shared_matter(self):
        path = audit.latest()["one"] / "rules.law"
        path.write_text("""נתון appointed(x:אדם,t:תאריך) סגור
נתון applied(x:אדם,t:תאריך) סגור
נתון served(x:אדם) סגור
נתון party(x:אדם,m:Matter) סגור
נתון request(x:אדם,y:אדם) סגור
הגדרה answer(x:אדם,t:תאריך,y:אדם)
  לפי "1" אם appointed(x,t) וגם applied(y,t)
  לפי "2" אם appointed(x,t) וגם served(y)
  לפי "3" אם appointed(x,t) וגם קיים m:Matter (party(x,m) וגם party(y,m))
  לפי "4" אם appointed(x,t) וגם applied(y,t) וגם אינו request(x,y)
הגדרה matched(x:אדם,t:תאריך,y:אדם) כאשר request(x,y)
  לפי "5" אם appointed(x,t) וגם applied(y,t)
""")
        result = json.loads(self.report("--json", "il1"))
        _, answer, matched = result["books"][0]["groups"]
        self.assertEqual(answer["separate_people"], [
            {"line": 7, "positions": [1, 3], "via_date": True},
            {"line": 8, "positions": [1, 3], "via_date": False}])
        self.assertEqual(matched["separate_people"], [])
        self.assertEqual(result["totals"]["separate_people"], 1)
        self.assertIn("clause 7 person positions 1,3 linked only through head dates", self.report("il1"))
        self.assertIn("clause 8 person positions 1,3 no shared chain of tests", self.report("il1"))

    def test_negative_route_can_lack_an_ownership_check(self):
        path = audit.latest()["one"] / "rules.law"
        path.write_text("""נתון approved(p:אדם) סגור
נתון signed(x:אדם,p:אדם) סגור
נתון owns(x:אדם,k:Unit) סגור
הגדרה offer(x:אדם,p:אדם)
  לפי "1" אם approved(p) וגם אינו signed(x,p)
  לפי "2" אם approved(p) וגם קיים k:Unit (owns(x,k) וגם אינו signed(x,p))
  לפי "3" אם approved(p) וגם קיים k:Unit (owns(x,k) או אינו signed(x,p))
  לפי "4" אם approved(p) או אינו signed(x,p)
""")
        _, offer = json.loads(self.report("--json", "il1"))["books"][0]["groups"]
        self.assertEqual(offer["negated_only"], [
            {"line": 5, "positions": [1]}, {"line": 7, "positions": [1]},
            {"line": 8, "positions": [2]}])
        self.assertEqual(offer["omissions"], [{"line": 8, "positions": [1]}])

    def test_unknown_id_and_missing_lines_fail(self):
        with redirect_stderr(StringIO()) as errors, self.assertRaises(SystemExit):
            audit.main(["il1", "il3"])
        self.assertIn("Unknown reader IDs", errors.getvalue())
        with self.assertRaises(ValueError):
            audit.groups("", dict(format="hereby.structure/1", inputs=[{}], relations=[], assumptions=[]))

    def test_bad_fragment_names_only_the_relative_path(self):
        path = audit.latest()["one"] / "rules.law"
        path.write_text("bad\n")
        with redirect_stderr(StringIO()) as errors, self.assertRaises(SystemExit):
            audit.main(["il1"])
        self.assertNotIn(str(audit.ROOT), errors.getvalue())
        self.assertIn("publications/draft/files/one/rules.law", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
