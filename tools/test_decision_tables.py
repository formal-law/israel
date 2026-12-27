"""Check the blind review summaries against their own rows."""
from pathlib import Path
import unittest


class DecisionTables(unittest.TestCase):
    def test_blind_comparisons(self):
        text = (Path(__file__).resolve().parents[1] / "inventory/decisions.md").read_text()
        for title in ("What the blind samples changed", "What the blind readings found",
                      "New records on three previously sampled drafts"):
            with self.subTest(title=title):
                section = text.split(f"# {title}\n", 1)[1].split("\n##", 1)[0]
                tables = [p for p in section.split("\n\n") if "| Runnable records |" in p]
                self.assertEqual(len(tables), 1)
                header, _, *rows, total = tables[0].splitlines()
                sums = [0] * (header.count("|") - 2)
                self.assertTrue(rows)
                self.assertTrue(total.startswith("| **Total** |"))
                for line in rows:
                    values = [int(cell.strip()) for cell in line.split("|")[2:-1]]
                    self.assertEqual(len(values), len(sums), line)
                    sums = [a + b for a, b in zip(sums, values)]
                self.assertEqual(sums, [int(cell.strip(" *")) for cell in total.split("|")[2:-1]])


if __name__ == "__main__":
    unittest.main()
