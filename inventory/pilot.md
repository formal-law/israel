# Independent checks of the primary law drafts

All the readings, expected answers and reviews here are the work of language models. No lawyer has reviewed them. A passing check says what the draft did on the supplied facts. It cannot establish that a translation captured the question, or that the law was read correctly.

## First comparison with cases written from the text

Each author had the text and commencement information. A different agent wrote the rules. A third encoded the questions without the answers or rule bodies. The table counts each numbered situation once. **Match** includes a question whose answer was meant to remain open and did. **Disputed** records the draft's choice as a regression only. **Gap** means the translator could not ask the question faithfully. The snapshots identify the first comparison, before resolving discrepancies. Later tests and repairs do not improve these scores.

| Title and scope | Cases | Match | Difference | Disputed | Gap | Comparison |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Leave for a partner's pregnancy or childbirth](../tests/sick/REVIEW.md) | 46 | 44 | 0 | 1 | 1 | 489f352 |
| [Gift](../tests/gift/REVIEW.md) | 74 | 73 | 0 | 1 | 0 | 7d00ee9 |
| [Assignment of obligations](../tests/assignment/REVIEW.md) | 90 | 85 | 2 | 1 | 2 | 4590b46 |
| [Liability for defective products](../tests/products/REVIEW.md) | 145 | 137 | 0 | 1 | 7 | fbd002e |
| [Civil Defence §§22C and 24(b)](../tests/il2000278/REVIEW.md) | 64 | 56 | 4 | 1 | 3 | e2feed2 |
| [Banking Ordinance §11C(a)](../tests/il2000851/REVIEW.md) | 64 | 62 | 0 | 1 | 1 | 0e8cdf5 |
| Total | 483 | 457 | 6 | 6 | 14 | |

The assignment differences concern an unstated date and the identity of the creditor asked about. The four Civil Defence cases omit a trial. Keep the original question, show how it was translated and test both the given facts and the version with an express proceeding. The two rows for selected provisions leave the rest of those laws outside this comparison.

## What the independent checks add

An independent reader compared six first-pass translations per row with their questions and input declarations, without the answers, rules or engine results. Two of the 36 needed a closer check. Banking 15 distinguished appointments but left the approved nominee's identity in a comment. The vacancy date could also decide the result. Products 72 tested knowledge of a danger without asking whether the maker had the defence. For both, isolate the issue and check the final consequence with a positive and a negative control.

To reproduce the draw, take the represented numbers in ascending order in each of the six initial comparisons. Use one Python `random.Random(42)` and call `sample(numbers, 6)` in table order. The sample covers only cases with an initial translation.

| Test folder | Questions |
| --- | --- |
| sick | 2, 8, 16, 17, 19, 42 |
| gift | 5, 12, 14, 18, 55, 70 |
| assignment | 4, 12, 29, 31, 67, 80 |
| products | 7, 51, 57, 72, 113, 121 |
| il2000278 | 1, 11, 52, 55, 59, 64 |
| il2000851 | 11, 15, 19, 23, 29, 46 |

## Regression examples

* Pregnancy leave matched every scorable case. A reader still constructed a record in which an absence could be debited twice because payroll posted it a day early. Retain a case for each ordering of the debit, absence and inquiry.
* A lost dog could be sold a second time after the proceeds had already replaced it. Test the effect on the original object when rights or duties pass to another object or person.
* The used-car tests detected 60 of 100 sampled deletions on the rules at 7f84c34. With eight additional records, all 40 misses were detected on the same rules at 89e70ac. A fresh reader still found cases involving information created on a different day and multiple signatures on one contract. The deletion check tests conditions the author included. It cannot reveal every omitted condition.

For current coverage see [revised.json](revised.json) and each title's review. Carry a confirmed issue into an executable test, preserve a plausible alternative in the review, and reset the run of clean readings after a material repair. Only count a clean reading for the version actually examined. Compare all editions and rerun tests that use the title, even from a different test folder.
