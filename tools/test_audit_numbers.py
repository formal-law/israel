#!/usr/bin/env python3
"""Tests for the number audit."""
import unittest

from audit_numbers import printed, unexplained

TEXT = "תוך שלושים וחמישה ימים; קנס של 4,500 שקלים; שמונה עשר חודשים; ארבעת אלפים; בתוך 60 ימים"


class Numbers(unittest.TestCase):
    def test_reads_digits_and_words(self):
        self.assertLessEqual({35, 4500, 18, 60}, printed(TEXT))

    def test_skips_labels_years_and_date_arithmetic(self):
        rules = '  לפי "77 דבר" אם ת >= א + 300 וגם ת < 20240331 וגם ש >= 2016 וגם ת > 10000 * ש + 1231\n'
        self.assertEqual({}, unexplained(rules, TEXT))

    def test_reports_a_number_the_text_does_not_have(self):
        self.assertEqual(["555"], list(unexplained('  לפי "1" אם ס = 555 וגם ק = 4500 וגם י = 35\n', TEXT)))


if __name__ == "__main__":
    unittest.main()
