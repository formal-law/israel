# Independent checks of the primary law drafts

All the readings, expected answers and reviews here are the work of language models. No lawyer has reviewed them. A passing check says what the draft did on the supplied facts. It cannot establish that a translation captured the question, or that the law was read correctly.

## First comparison with cases written from the text

The [question numbers and outcomes](comparisons.md) show both answers for each difference, the answers to disputed questions, skips and failed attempts. Use the listed commits to recover the original records and rules.

Each author had the text and commencement information. A different agent wrote the rules. A third encoded the questions without the answers or rule bodies. The table counts each numbered situation once. **Match** includes a question whose answer was meant to remain open and did. **Disputed** records the draft's choice as a regression only. **Gap** counts questions the translator could not express faithfully and two records too large for the engine to answer. A disputed question without an engine answer counts only as a gap. The snapshots identify the first comparison, before resolving discrepancies. Later tests and repairs do not improve these scores.

| Title and scope | Cases | Match | Difference | Disputed | Gap | Comparison |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [Leave for a partner's pregnancy or childbirth](../tests/sick/REVIEW.md) | 46 | 44 | 0 | 1 | 1 | 489f352 |
| [Gift](../tests/gift/REVIEW.md) | 74 | 73 | 0 | 1 | 0 | 7d00ee9 |
| [Assignment of obligations](../tests/assignment/REVIEW.md) | 90 | 85 | 2 | 1 | 2 | 4590b46 |
| [Liability for defective products](../tests/products/REVIEW.md) | 145 | 137 | 0 | 1 | 7 | fbd002e |
| [Civil Defence §§22C and 24(b)](../tests/il2000278/REVIEW.md) | 64 | 56 | 4 | 1 | 3 | e2feed2 |
| [Banking Ordinance §11C(a)](../tests/il2000851/REVIEW.md) | 64 | 62 | 0 | 1 | 1 | 0e8cdf5 |
| [Unjust enrichment](../tests/enrichment/REVIEW.md) | 57 | 57 | 0 | 0 | 0 | d690398 |
| [Contract for services](../tests/contractor/REVIEW.md) | 65 | 63 | 0 | 0 | 2 | 315d295 |
| [Agency](../tests/agency/REVIEW.md) | 105 | 104 | 0 | 1 | 0 | 5e1998f |
| [Equal pay](../tests/equalpay/REVIEW.md) | 111 | 104 | 1 | 0 | 6 | 2f84550 |
| [Duty to assist](../tests/bystander/REVIEW.md) | 59 | 53 | 0 | 0 | 6 | bffb596 |
| [Residential security services](../tests/guards/REVIEW.md) | 125 | 107 | 3 | 5 | 10 | dd63551 |
| [Discrimination in goods and services](../tests/discrimination/REVIEW.md) | 201 | 182 | 6 | 4 | 9 | e026e99 |
| [Employment and applicant notices](../tests/notice/REVIEW.md) | 195 | 183 | 3 | 6 | 3 | 0aaf754 |
| [Refrigerator safety](../tests/fridges/REVIEW.md) | 44 | 38 | 0 | 3 | 3 | 037fd08a |
| [Security from workers](../tests/il2000094/REVIEW.md) | 75 | 70 | 2 | 2 | 1 | 96bf82bb |
| [Tuition loans](../tests/il2000328/REVIEW.md) | 61 | 56 | 0 | 1 | 4 | 48304c50 |
| [Public employee suspension](../tests/il2073988/REVIEW.md) | 78 | 72 | 0 | 2 | 4 | 8d5812f3 |
| [Military rescuers](../tests/rescue/REVIEW.md) | 41 | 38 | 0 | 2 | 1 | 5024a8d9 |
| [Municipal accessibility](../tests/accessible/REVIEW.md) | 54 | 39 | 7 | 3 | 5 | 5e9f9484 |
| [Health fund restrictions](../tests/il2001175/REVIEW.md) | 56 | 54 | 0 | 2 | 0 | 88e2eac1 |
| [Residential rental income exemption](../tests/il2001057/REVIEW.md) | 65 | 60 | 0 | 2 | 3 | 5e9f9484 |
| [Planning and Building §196A and third schedule §19(b)(15), both 29 July 2026 editions](../tests/il2000613/REVIEW.md) | 59 | 22 | 1 | 4 | 32 | 85655a6e |
| [Stays of proceedings between spouses](../tests/il2000738/REVIEW.md) | 66 | 59 | 1 | 2 | 4 | 8eb9d596 |
| [Protection of the family home](../tests/il2221053/REVIEW.md) | 67 | 62 | 1 | 2 | 2 | bd2f3c47 |
| [Municipal tax objections and appeals](../tests/il2000561/REVIEW.md) | 117 | 91 | 9 | 3 | 14 | bf347504 |
| [Commercial activity in schools](../tests/schools/REVIEW.md) | 129 | 110 | 1 | 13 | 5 | 66e7ca7f |
| [Special continuing tenants in public housing](../tests/il2215833/REVIEW.md) | 103 | 97 | 1 | 2 | 3 | d7475edb |
| [Benefits for a child orphaned by family violence](../tests/il2000605/REVIEW.md) | 71 | 66 | 0 | 1 | 4 | 53f45e77 |
| [Free education for sick children](../tests/il2000663/REVIEW.md) | 120 | 97 | 1 | 6 | 16 | 59b8dcd2 |
| [Employment conditions for contract cleaners and guards in public bodies](../tests/il2001373/REVIEW.md) | 111 | 108 | 0 | 2 | 1 | e9d1a322 |
| Total | 2,718 | 2,449 | 43 | 74 | 152 | |

The assignment differences concern an unstated date and the identity of the creditor asked about. The four Civil Defence cases omit a trial. Keep the original question, show how it was translated and test both the given facts and the version with an express proceeding. Three rows cover selected provisions only. The rest of the Civil Defence Law, the Banking Ordinance and the Planning and Building Law fall outside this comparison.

Equal pay 68 asks about a report transmitted to the Commissioner. The original translation records a reporting status on the day of inquiry but omits it on the earlier day of transmission. The engine left the result open. Three other equal pay questions concern an entire appeal period. Checking only its endpoints would have tested a weaker claim.

The engine allowed 16 Boolean parameters per query. The first record for municipal accessibility 40 at `8bdfa2bb` needed 36 and the first for rental income 36 at `cb874ef7` needed 264. Neither returned an answer. The rental question was disputed and counts only as a gap.

Each Planning and Building question specified one edition, SH 3576 or SH 3577. Of the 32 gaps, 19 concerned levy amounts the rules could not calculate from the facts given. A correction to the citation label for the third schedule left the results of all 27 checks unchanged. The generated contracts matched byte for byte. The replay adds no independent evidence.

## Coverage at `f64f24c5`

The table covers 28 whole laws and selected provisions of three others. The [revision inventory](revised.json) includes four earlier whole drafts outside the table (keepers, used cars, lost property and dismissal notice). Of those 32 whole drafts, only refrigerator safety and military rescuers had two consecutive clean readings by independent models. The other 30 still need fresh readers. No lawyer has reviewed the drafts.

After repairs, 2,711 of the 2,718 questions had records, including 82 disputed questions kept for regression only. Seven remained outside the numbered tests. Four Civil Defence situations omitted a trial. Separate controls test the facts with and without a hearing. Two Planning and Building questions ask whether farming counts as concurrent use, a finding the record must supply. Equal pay 14 asks for an award the court has yet to decide. These counts describe coverage and leave the first scores unchanged.

The 95 older dismissal notice cases (`il2000283`) are separate. Of these, 94 had records and one concerned an amendment to another law.

## What the independent checks add

Independent readers compared samples of first-pass translations with their questions and input declarations, without the answers, rules or engine results. Two of the first 36 needed a closer check. Banking 15 distinguished appointments but left the approved nominee's identity in a comment. The vacancy date could also decide the result. Products 72 tested knowledge of a danger without asking whether the maker had the defence. For both, isolate the issue and check the final consequence with a positive and a negative control.

To reproduce the draw, take the represented numbers in ascending order in each of the six initial comparisons. Use one Python `random.Random(42)` and call `sample(numbers, 6)` in table order. The sample covers only cases with an initial translation.

| Test folder | Questions |
| --- | --- |
| sick | 2, 8, 16, 17, 19, 42 |
| gift | 5, 12, 14, 18, 55, 70 |
| assignment | 4, 12, 29, 31, 67, 80 |
| products | 7, 51, 57, 72, 113, 121 |
| il2000278 | 1, 11, 52, 55, 59, 64 |
| il2000851 | 11, 15, 19, 23, 29, 46 |

The second reader restarted the generator with the same seed and drew eight cases in each of four more laws. In contractor 7 the date of the promised service appeared only as the inquiry date. In equal pay 87 the payment date was available to the engine but lacked a link to the judgment. Check the legal role of each date, including when the expected answer and the engine agree.

| Test folder | Questions |
| --- | --- |
| enrichment | 2, 8, 9, 15, 16, 18, 41, 48 |
| contractor | 7, 8, 36, 39, 45, 49, 60, 65 |
| agency | 4, 5, 12, 28, 30, 55, 65, 78 |
| equalpay | 4, 28, 57, 73, 75, 87, 96, 98 |

Separate targeted checks concerned the missing notice deadline in contractor 18, the carrier's maturity and payment in agency 72 and the link between reporting date and payroll year in equal pay 44.

The third sample used the same method and seed. The three samples together cover 100 translations. They check a person or event against the given description and can uncover problems even where the engine gave the expected answer. Sampling equal numbers per assignment gives extra weight to short statutes. Do not infer a corpus-wide error rate.

| Test folder | Questions |
| --- | --- |
| bystander | 2, 9, 10, 16, 17, 19, 43, 50 |
| guards | 12, 14, 56, 74, 80, 91, 103, 124 |
| discrimination | 7, 8, 9, 24, 56, 61, 134, 160 |
| notice | 52, 58, 109, 142, 146, 170, 183, 187 |

Discrimination 134 omitted proof that the business also refused outsiders. Question 160 used a hypothetical sale to stand for an established tort. Notice 187 grouped two regulatory powers, so reversing the requested combinations did not change the question. The targeted checks included rescue by a single safe method, a separate permit under another statute, the scope of an organization's participation in court and the length of an extended job. Look for details that appear only in a comment or an identifier.

The fourth and fifth readers each restarted `random.Random(42)` and drew eight translated questions per folder in table order. The five samples cover 164 randomly drawn questions. After removing overlaps with their samples, the fourth reader checked 15 additional questions and the fifth checked 17. These targeted checks count separately.

| Test folder | Random sample | Additional targets |
| --- | --- | --- |
| fridges | 2, 7, 8, 9, 15, 16, 18, 43 | 38 |
| il2000094 | 4, 5, 12, 29, 31, 56, 71, 74 | 38–47 |
| il2000328 | 2, 13, 35, 39, 42, 45, 49, 50 | 40 |
| il2073988 | 1, 21, 31, 38, 57, 58, 61, 73 | 46, 47, 71 |

In the fourth group, three pairs had identical facts and queries after removing comments and case numbers and sorting the rows. In il2000094 45 the record omitted proof of personal nonreceipt, leaving it identical to 43. The other two pairs lost the order of consultation and consent in il2000328 39–40 and the order of filings in il2073988 46–47. Fridges 38 checked the penalties listed in the text without testing whether the court must impose a particular sentence. In il2073988 71 the query covered a general power to regulate pay. The proposed reduction to half pay appeared only in a comment.

| Test folder | Random sample | Additional targets |
| --- | --- | --- |
| rescue | 2, 6, 7, 8, 9, 15, 16, 18 | 21, 22, 23, 37 |
| accessible | 2, 3, 6, 14, 15, 29, 34, 39 | 38, 40, 41, 49 |
| il2001175 | 2, 13, 35, 36, 39, 42, 45, 46 | 1, 23, 24, 48 |
| il2001057 | 1, 15, 18, 27, 29, 38, 52, 57 | 36, 58, 63, 64, 65 |

In the fifth group, rescue 21–23 left a second activity in comments, so the records could not test whether the rules attributed the disability to the wrong act. In accessible 49 the record varied proximity without giving the distance. The records in il2001175 23–24 omitted the second health fund's provision of the same treatment. In il2001057 63–65 a single input said whether payment came after a vote. That left an earlier payment indistinguishable from a simultaneous one. These checks concern what the translations can test. They establish no legal outcome.

The sixth reader checked all 59 Planning and Building questions in the selected provisions, including the 27 records and the reasons for all 32 gaps. Each record selected the intended edition. Questions 4 and 5 tested the committee's responsibility in principle. They could not establish a present duty to collect a particular sum. Question 37 asked about responsibility in September alone. To test whether delay made a difference, ask about June on the same facts too.

The seventh reader restarted `random.Random(42)` and drew eight translated questions per folder in table order. This brings the random samples to 196 questions. The reader checked 12 further translations. Ten other targets had no translation. Municipal tax 31–38 asked about jurisdiction. Schools 76 and 109 concerned family consent and a separate permit.

| Test folder | Random sample | Additional targets |
| --- | --- | --- |
| il2000738 | 3, 9, 10, 16, 17, 19, 42, 50 | 18, 27, 33, 34, 52 |
| il2221053 | 2, 3, 7, 13, 16, 30, 40, 67 | 58, 59, 60 |
| il2000561 | 4, 26, 30, 74, 81, 87, 93, 104 | 117 |
| schools | 29, 36, 54, 58, 70, 77, 92, 106 | 108, 121, 122 |

In the spouses' cases 33 and 34, a counsellor's assessment and a prediction about a later month both became the same negative finding by the judge. In family home 30 the query tested whether a safeguard was absent. That alone could not show whether a decision could override another person's right.

The eighth reader restarted `random.Random(42)` and drew eight translated questions per folder in table order. The random samples now cover 228 questions. Of 19 targets, 16 added distinct translations. Question 59 in il2001373 was already in the draw. Question 45 in il2000605 and question 109 in il2000663 had no translation.

| Test folder | Random sample | Additional targets |
| --- | --- | --- |
| il2215833 | 4, 15, 18, 29, 32, 36, 83, 98 | 42, 43, 44, 66, 89 |
| il2000605 | 2, 5, 6, 12, 14, 15, 58, 71 | 46, 47, 48 |
| il2000663 | 4, 26, 71, 78, 85, 92, 101, 103 | 106, 107, 108, 115, 116 |
| il2001373 | 1, 29, 36, 55, 59, 71, 77, 105 | 18, 19, 58 |

In public housing 42–44 the records gave the dates of decisions and notices but omitted the classification of the military action. That omission could mask both contrasts. In family violence 46 the query excluded a half share without testing the exact amount. In education 115–116 the records never established that the two named pupils were the last still to be included. In il2001373 18–19 the records varied the worker's general coverage while leaving the separate grant restriction untested.

## Regression examples

* Pregnancy leave matched every scorable case. A reader still constructed a record in which an absence could be debited twice because payroll posted it a day early. Retain a case for each ordering of the debit, absence and inquiry.
* A lost dog could be sold a second time after the proceeds had already replaced it. Test the effect on the original object when rights or duties pass to another object or person.
* The lost-property tests at 8bcc8fd detected 47 of 100 sampled deletions. They missed 48 and five variants could not run. New controls at 9360d2c cover recurring finds, deposits and deadlines. The rules changed too, so the old deletion counts cannot be compared directly with a run on this draft.
* Unjust enrichment matched all 57 questions. An independent reader still found that two people rescued together could each owe the entire cost of a single taxi ride, even after one had reimbursed it. Check obligations again after a payment by someone else.
* The [refrigerator safety tests](../tests/fridges/REVIEW.md) detected 95 of 100 deletions sampled from 126 at `0f082640`. With added controls, all five misses were detected on the same rules. All variants ran. The other 26 were outside the sample.
* The [military rescue tests](../tests/rescue/REVIEW.md) detected 87 of 100 sampled deletions at `6704557a`. Three more records caught 11 of the 13 misses on unchanged rules. All variants ran. The two remaining conditions appear redundant because other rules already constrain the timing of the rescue and death.
* The [gift tests](../tests/gift/REVIEW.md) detected 82 of 100 sampled deletions at `8be9d420`. Replaying the 18 misses on unchanged rules at `195f7a4f` detected 17. All variants ran. The last deletion removed a duplicate intent check. The sample predates later changes to §§5 and 8.
* The used-car tests detected 60 of 100 sampled deletions on the rules at 7f84c34. With eight additional records, all 40 misses were detected on the same rules at 89e70ac. A fresh reader still found cases involving information created on a different day and multiple signatures on one contract. The deletion check tests conditions the author included. It cannot reveal every omitted condition.

For current coverage see [revised.json](revised.json) and each title's review. Carry a confirmed issue into an executable test, preserve a plausible alternative in the review, and reset the run of clean readings after a material repair. Only count a clean reading for the version actually examined. Compare all editions and rerun tests that use the title, even from a different test folder.
