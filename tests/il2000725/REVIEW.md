# Review notes: Work Grant Law, 2007 (il2000725)

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

- [Pinned mirror 3081385](https://he.wikisource.org/w/index.php?oldid=3081385), CC BY-SA 4.0.
- [Official print of the 2024 amendment](https://fs.knesset.gov.il/25/law/25_lsr_4239836.pdf), enacted 18 March 2024, and [issue 3184](https://olaw.org.il/laws/law-3184.pdf), pages 630–634. It applies to income of tax year 2024 onward.
- [Issue 2123](https://olaw.org.il/laws/law-2123.pdf): sections 24 and 25 were incorporated in other laws.
- [Issue 2539](https://olaw.org.il/laws/law-2539.pdf): both adjacent ends in section 6ב(א)(1) are 6,740, so the mirror's 6,730 is read as 8,000 after indexing. The 500 cap in section 6ב1(א)(1)(א) and the 4,270 in section 6ב2(א)(2)(ב) follow the same consistency reading. They were not checked against a 2026 index notice.
- The expired pandemic programmes and earlier wording are not reconstructed.

## How to supply records

- Record births as dates and compute ages from them. Record annual income by kind in whole shekels, and each month by the kind of period.
- Record in `חל_עדכון` which indexing day governs the tax year. The amounts here are those of 1 January 2026. Another day gives no amount.
- Grant amounts are in ten-thousandths of a shekel, without rounding: 3300000 is 330 shekels.
- The worker's monthly average must be a whole number of shekels, and every amount the calculation uses (basic grant, toddler grant, excess, grant after the reduction, yearly sum) must appear in the record or in a question. `חסר_ערך_ביניים` is true when one of them is missing, also for the spouse. A missing amount never counts as zero: the grant that depends on it is not given, and the answer "no" is then not a finding of no entitlement.
- The spouse's average need not be whole when household income is within the ceiling. The spouse's yearly total is compared with the ceiling times the months. A positive excess must be whole and listed, otherwise the warning is given.
- With an adjusted minimum wage no yearly amount is computed and the warning is given. Only the adjusted threshold is available.
- Closed facts are treated as false when absent. Falsity of a claim and fraud are open.
- For §16(c), replace the former account entry keyed only to the deceased and date with `מסר_פרטי_חשבון`. Give the person supplying the details to the director, the deceased worker, the account holder and the date, in that order. Record each heir's relationship to the deceased separately.

## Reading by section

- 1–2, 6ב, 6ה: status, months, averages and five grant tracks. 4, 6ב(ב), 6ה(ב): additional income.
- 5, 6ב1(ב), 6ה(ג): household excess. `spouse_fraction.facts` has two spouses on either side of the ceiling, `missing_amounts.facts` the missing amounts. 6א: 150% for parents. 6ב1–6ב2: toddlers.
- 3, 7, 17–17א: exclusions, claim and reports.
- 9–14: decision, objection, payment dates, overpayment and shortfall. The debt follows from the two amounts, and their difference need not be listed.
- 15–16: false claims, protection, heirs. 6ג and 26–27: early years.

### Who supplies the bank details under §16(c)

The provision gives the heirs a collective right, then uses one singular subject for presenting the succession or probate order and supplying the bank details. I read this as requiring the same heir to do both. The account can belong to any heir of that worker. A competing reading would let different heirs complete the two steps independently for the estate.

In [heir.facts](heir.facts), David filed his claim before death. Ruth supplies the order and Dan independently submits his bank details. Neither qualifies on June 2. Ruth's submission of a non-heir's account also fails. When Ruth supplies Dan's details on June 4 she qualifies, and Dan qualifies when he supplies both items himself. The collective reading would allow the split submissions on June 2. This record leaves open how to attribute submissions made through a representative.

## Questions for review

1. **Section 6(א).** The text replaces 5,680 everywhere by 5,680 less 4,260 times the coefficient. For a disabled worker with coefficient one half this gives 3,550 as the end of the plateau, while sections 6ב(ג) and 6ה(ד) replace the additional-income threshold with the parallel expression. Was 1,420 meant? The draft computes no amount for such a worker. No record shows it.
2. **Sections 5, 6א and 6ב1(ב).** A mother of a toddler has a working spouse. Is the excess deducted before or after the ordinary part is raised to 150%? The draft deducts it from the enhanced total for toddler parents and before enhancement for others. `spouse.facts` shows the ordinary case and `toddlers.facts` the reduction of a toddler grant.
3. **Section 8.** Income of 2025 is claimed in 2026 after the January update. Which amounts apply? The draft asks for the governing update. All amount records state it for 2026.
4. **Section 6ה(א).** A woman of 61 also has a toddler grant through a spouse's reduction. Are the two totals compared after each spouse reduction? The draft compares them after reduction. `older_woman.facts` shows the comparison without a spouse.
5. **Section 10(ב).** The director asks for documents and receives them 80 days after the objection. Do 90 new days run? The draft says yes. `decision.facts` shows the period without documents.

## Blind sample

A fresh model from the same provider read the enacted text and the rules without the tests or these notes. It wrote 15 runnable records with 37 questions, and none was rejected. Its second round of situations was chosen after it had seen the rules, so that part is not blind. Four answers differed before the repair and none after it, with its records replayed unchanged. The serious fault: when the spouse's monthly average was not a whole shekel, or the excess was not in the record, the reduction counted as zero, the full grant was given and no warning appeared. The grant is now withheld unless the reduction is known. Household income within the ceiling is recognised from yearly totals. The warning covers every amount the result uses. The check of the other sums found three more silent gaps, now repaired: a missing toddler amount, a comparison of the two tracks of section 6ה with one of them missing, and an overpayment whose difference was not listed. A worker with exactly 4,260 of earnings and 1,420 of additional income had no amount and now has one (`pension_limit.facts`). No lawyer reviewed it.
