"""Draft reader checks. Run with python3 -B tools/test_draft_reader.py."""
from contextlib import redirect_stdout
import gzip
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import check_draft_reader as draft
from publish import edition
from sections import definitions
from test import LAW, LEXICON

TEXT = 'Title\n\n1. First\n\nText\n\n2. Second\n\nText\n'
BLOCK = Path(__file__).with_name('calendar.law').read_text()
LAW_RULE = 'הגדרה בחוק(ת:תאריך)\n  לפי "1" אם בשנה_מעוברת(ת)\n'


class DraftReader(unittest.TestCase):
    def test_calendar_and_numbered_rule_in_published_structure(self):
        rules = 'סוג ימים = 7, 14\n' + BLOCK + LAW_RULE
        job = 'example', 'draft', TEXT.encode(), rules.encode()
        with TemporaryDirectory() as tmp:
            record = edition(job, LAW, LEXICON, Path(tmp))
            data = (Path(tmp) / (record['file'] + '.gz')).read_bytes()
        relations = json.loads(gzip.decompress(data))['relations']
        self.assertEqual([c['sections'] for r in relations for c in r['clauses']],
                         [[], [], [], [], [], ['1']])

    def test_only_exact_calendar_source_is_exempt(self):
        for rules in [BLOCK.replace('שנת התאריך', 'שנת התארי'),
                      BLOCK.replace('10000', '10001', 1),
                      BLOCK + LAW_RULE.replace('"1"', '"שנת התאריך"'),
                      BLOCK + LAW_RULE.replace('"1"', '"99"')]:
            with self.assertRaisesRegex(ValueError, 'Unknown citation'):
                definitions(rules, ['1', '2'])

    def test_report_compares_latest_even_when_counts_match(self):
        book = dict(id='example', folder='law', editions=[dict(sha=n, rules=1) for n in ('first', 'latest')])

        def read(record):
            keys = ['1'] if record['sha'] == 'first' else ['2']
            return dict(sections=[dict(id='1'), dict(id='2')], relations=[dict(clauses=[dict(sections=keys)])])

        with TemporaryDirectory() as tmp, patch.object(draft, 'BOOK', Path(tmp)):
            folder = Path(tmp) / 'law'
            folder.mkdir()
            (folder / 'text.he.txt').write_text(TEXT)
            (folder / 'rules.law').write_text(LAW_RULE)
            with redirect_stdout(StringIO()) as out:
                draft.citations(book, read)
        self.assertIn('uncited 2', out.getvalue())
        self.assertIn('lost 1, gained 2', out.getvalue())

    def test_dismissal_draft_without_a_released_checkout(self):
        with TemporaryDirectory() as tmp, patch.object(draft, 'BOOK', Path(tmp)), redirect_stdout(StringIO()) as out:
            draft.check(['il2000283'])
        self.assertIn('No local baseline', out.getvalue())
        self.assertIn('Reader structure passed', out.getvalue())


if __name__ == '__main__':
    unittest.main()
