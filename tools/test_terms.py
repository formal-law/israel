"""Exercise changes that should invalidate an editorial reading."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from compile_terms import rows, vocabulary


class CaseVocabulary(unittest.TestCase):
    def test_rows(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp)/'terms.forms'
            path.write_text("word | the claim | its denial\n")
            self.assertEqual(rows(path), {"word": ["the claim", "its denial"]})
            for text in ["word", "word |", "word | $1", "word | same | same",
                         "one | a\none | b", "key | a | b | c"]:
                path.write_text(text)
                with self.assertRaises(ValueError):
                    rows(path)

    def compile(self, *, sort="מקרה", body=None, contexts=None, shared=None):
        book = {"id": "trial", "editions": [{"date": "2010-01-10", "sha": "before"},
                                            {"date": "2011-01-10", "sha": "after"}]}
        rule = {"name": "rule", "roles": [["a", "מקרה"]], "clauses": [{"body": body or
                ["call", "P", [["role", "a"]]]}]}

        def read(edition):
            return {"id": "trial", "edition": edition["sha"], "relations": [rule],
                    "inputs": [{"name": "P", "roles": [["", sort]]}]}

        return vocabulary(book, {"P": ["claim"]}, contexts or {}, shared or {}, read)[0]

    def test_context(self):
        exact = {"rule P 2011-01-10": ["reading"]}
        result = self.compile(contexts=exact)
        self.assertEqual(result["versions"], {"before": {}, "after": {"rule": {"P": ["reading"]}}})
        for changes in [
            {"sort": "person"}, {"shared": {"P": ["another"]}},
            {"contexts": exact, "body": ["call", "other", [["value", "P"]]]},
            {"contexts": {"rule P 2011-01-11": ["too late"]}},
            {"contexts": {"missing P": ["unused"]}},
            {"contexts": {**exact, "rule P": ["overlap"]}},
        ]:
            with self.assertRaises(ValueError):
                self.compile(**changes)


if __name__ == '__main__':
    unittest.main()
