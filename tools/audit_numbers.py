#!/usr/bin/env python3
"""List numbers in the rules of a law that its text does not explain.

    python3 -B tools/audit_numbers.py ID ID    # these laws, latest edition
    python3 -B tools/audit_numbers.py          # every recorded law, in a few seconds

A number is explained when the text has it in digits or in Hebrew words, or has a simple
relation of it (half, double, a hundredth, one more, a share out of a hundred). Date
arithmetic, years and labels are skipped. What remains is a reading list, not a list of
faults: printed fractions, "4.5 million", products of two amounts and sums taken from
another law appear here. It cannot see a wrong number that happens to occur elsewhere in
the same text.
"""
import json
import re
import sys

from history import ROOT

ONES = {word: value for value, words in enumerate((
    "אחד אחת", "שניים שנים שני שתי שתיים", "שלושה שלוש שלשה", "ארבעה ארבע", "חמישה חמש חמשה",
    "שישה ששה שש", "שבעה שבע", "שמונה", "תשעה תשע", "עשרה עשר"), 1) for word in words.split()}
TENS = {"עשרים": 20, "שלושים": 30, "שלשים": 30, "ארבעים": 40, "חמישים": 50, "חמשים": 50, "שישים": 60, "ששים": 60,
        "שבעים": 70, "שמונים": 80, "תשעים": 90, "מאה": 100, "מאתיים": 200, "מאתים": 200, "אלף": 1000,
        "אלפיים": 2000, "אלפים": 2000}


def bare(word):
    """The word without attached particles."""
    while word not in ONES and word not in TENS and len(word) > 2 and word[0] in "ובלמכהש":
        word = word[1:]
    return word


def printed(text):
    """Every number the text has, in digits or words."""
    found = {float(n.replace(",", "")) for n in re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", text)}
    words = [bare(word) for word in re.findall(r"[א-ת]+", text)] + ["", ""]
    for word, after, later in zip(words, words[1:], words[2:]):
        if word in ONES:
            value = ONES[word]
            found.add(value)
            if after in ("עשר", "עשרה") and value < 10:
                found.add(value + 10)
            elif after in ("אלפים", "אלף"):
                found.add(value * 1000)
            elif after == "מאות":
                found.add(value * 100)
            elif after in TENS:
                found.add(value + TENS[after])
        elif word in TENS:
            value = TENS[word]
            found.add(value)
            for other in (after, later):
                if other in ONES:
                    found.add(value + ONES[other])
                elif TENS.get(other, value) < value:
                    found.add(value + TENS[other])
                elif other == "אלף":
                    found.add(value * 1000)
    return found


def day(number):
    return 1 <= number // 100 % 100 <= 12 and 1 <= number % 100 <= 31


def calendar(value, line, before):
    number = int(value)
    return (value < 13 or value >= 1e7 or 1880 <= number < 2100 or 5650 <= number < 5800 or number in (28, 29, 30, 31)
            or number % 100 == 0 and number <= 1200 or number % 100 == 0 and 8800 <= number <= 9900
            or number % 10000 == 0 and number <= 70000
            or before in ("+", "-") and (number % 100 == 0 or day(number % 10000) or day(number + 1) or number % 10000 > 8700)
            or number < 130000 and day(number % 10000) and re.search(r"100(?:00)? \*", line))


def explained(value, text):
    return any(other in text for other in (
        value, value / 100, value * 100, value / 10, value / 12, value / 1000, value / 10000, abs(value - 100),
        abs(value - 1000), abs(value - 10000), 100 - value, value * 7, value / 7, value - 1, value + 1, value / 2,
        value * 2, value * 4, value / 60, value / 24, value / 3))


def unexplained(rules, text):
    """Each number the text does not explain, with the first rule line that uses it."""
    numbers, found = printed(text), {}
    for line in rules.splitlines():
        if line.startswith(("#", "סוג", "יחידה")):
            continue
        line = re.sub(r'"(?:[^"]|"")*"', " ", line)
        for match in re.finditer(r"(?<![\w.])\d+(?:\.\d+)?(?!\w)", line):
            value = float(match[0])
            if not calendar(value, line, line[:match.start()].rstrip()[-1:]) and not explained(value, numbers):
                found.setdefault(match[0], line.strip())
    return found


def main():
    folders = json.loads((ROOT / "inventory" / "mapping.json").read_text())["folders"]
    wanted, recorded = set(sys.argv[1:]), json.loads((ROOT / "inventory" / "revised.json").read_text())
    total = 0
    for name, law in folders.items():
        if law not in wanted if wanted else name not in recorded:
            continue
        folder = max((ROOT / "publications").glob(f"*/files/{name}"))
        found = unexplained((folder / "rules.law").read_text(), (folder / "text.he.txt").read_text())
        total += len(found)
        if found:
            print(f"{law}: {len(found)}")
            for number, line in list(found.items())[:None if wanted else 5]:
                print(f"  {number}: {line[:160]}")
    print(f"{total} numbers to read")


if __name__ == "__main__":
    main()
