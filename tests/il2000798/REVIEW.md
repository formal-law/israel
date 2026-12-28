# Bar Association Law, 1961

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Text: [pinned consolidation](https://he.wikisource.org/w/index.php?oldid=3079007), CC BY-SA 4.0.
* [Latest amendment](https://fs.knesset.gov.il/25/law/25_lsr_14310224.pdf), enacted 2026-07-28, published 2026-07-29. No linked correction seen. Gazette pages checked: SH 3578 pp. 1054, 1055, 1066. Its §3 falls outside the temporary chapter and starts on 29 July 2027.
* [SH 347](https://olaw.org.il/laws/law-0347.pdf) p. 178, adoption on 13 June 1961. [SH 830](https://olaw.org.il/laws/law-0830.pdf) p. 8 §2 confirms 89יא, where the mirror has 8יא. [SH 1732](https://olaw.org.il/laws/law-1732.pdf) §§15, 17, repeal of chapter seven B on 29 March 1995.
* Earlier publications remain historical gaps. The current wording is also used for earlier dates.

## How to supply records

* Dates are `YYYYMMDD`. Tools fill in day numbers. Durations are whole months or years.
* Closed inputs are registers and acts: entries, notices, votes, sentences, payments. One left out did not happen. Open inputs are judgments, such as moral turpitude, fitness, a personal interest or work done as an occupation.
* Every term of office, meeting, decision, sentence, conviction, service, document and fee agreement has its own ID.
* For §9ב list every National Council meeting with its date. For each pair on the same day give `קדמה_באותו_יום` with the earlier meeting first. Missing or inconsistent orders invalidate the record. Record each member's absence and advance leave by term and meeting. An unlisted absence means attendance.
* Replace the two-field registered warning `נשלחה_התראה_ברשום` with `נשלחה_התראה_ברשום_אחרי` (term, meeting, dispatch day). Identify the meeting the warning followed. On the dispatch day this places the letter before any later meeting. Supply the order from evidence. The register assumes the sender, contents and registered delivery method required by §9ב(ב)(2). The later termination notice has its own entry.
* Membership is never an input. It follows from registration and the events that end or suspend it.
* The law is tested in 32 parts, one per subject.

## Reading by section

* **1–6א, 14–19י.** Offices, terms, disqualification, suspension and resignation are computed per term of office. Qualifications left to rules stay external.
* **8–13.** Two fifths elect the head, otherwise two candidates meet again. Vacancy, removal, a missing budget, absence and list succession are separate rules. Election finance is computed per candidate and household.
* **9ב(א)–(ד).** A National Council member must miss at least three consecutive meetings without prior leave over at least three months. The test accepts any qualifying stretch through the assessment day even if an earlier miss preceded it. Attendance or advance leave interrupts the stretch. `council-break` catches two errors from counting dates. The previous draft ignored attendance and leave at the second of two meetings on the first day. Attending only the earlier meeting still allows a fresh start that day.
* The warning must follow the second miss and have been sent by the assessment day. The draft approximates “immediately” by dispatch before the next meeting, with no fixed delay in days. `council` retains next-day dispatch. In `council-warning` the second and third misses share a date. The previous draft missed both the threshold and eventual cessation with a warning between them. Dispatch after the third misses the window. Assessment and the later termination notice still use whole days. Independently, `council` checks three separate dates on which the previous draft could also end the same person's district committee term. Section 9ב concerns the National Council seat alone.
* **20–23, 96–98.** A service is unlawful only if it is reserved, done for pay or as an occupation, and covered by no exception. Trespass, practice during suspension and the fee bar all rest on that finding.
* **24–41ב.** Education, trainers, twelve months of training, the last six months in court, examinations and the Commissioner's ban. Exam content is external.
* **42–52ב, 99–101.** Admission, refusal, lapse, limited membership, judicial office and renewal. Seniority counts from the old roll.
* **53–67א.** Conduct duties by kind of act, law companies, jurisdiction, venue and closed hearings. Details left to ethics rules are external.
* **68–80.** Sanction limits, conditional and overlapping suspensions, appeals by the appellant's own date of receipt, temporary suspension.
* **81–89ח.** Tariffs, contingent fees, lien, and the appointed substitute.
* **90–95.** Privilege, archive periods with the second schedule, dues and budget. Only the six-sevenths share is computed. The split among districts, the linkage amount and a changed 150 percent rate are not.
* **98א–98יג.** A lost foreign licence stops the service at once. Deletion is a separate act. Renewal after deletion under 98ב(ב) and the content of rules are not computed.
* **102–112.** Transitional rules. Repealed sections are cited only to say they give no rule.

The measurement audit has no flags.

## Section 88 and outstanding debts

Give each fee or reimbursable expense its own debt identifier, even for the same service on the same day. Use one lawyer, client and accrual date per debt. In `חוב_שכר_או_הוצאות`, insert the identifier before the date. Replace `שילם_את_חוב_השכר` with `שילם_את_חוב_השכר_או_ההוצאות` and `הגיש_תביעת_שכר` with `הגיש_תביעה_על_שכר_או_הוצאות`. Insert that same identifier before each date. Accrual and filing take the lawyer first, payment takes the client first. Enter one row per debt covered by a joint payment or filing. A payment row records full discharge of that debt. Mark disputed evidence as variable. The record supplies the allocation and the draft does not compute partial balances.

Section 85 distinguishes fees from expenses and §88 allows retention to secure either. The general question about outstanding debt remains available alongside a question for each debt. In [the fee record](fees.facts), Ruth pays only the fee. The document may still be retained through the deadline for the unpaid expense. A claim for the paid fee alone cannot extend that period. The lawyer’s late expense claim against Gal also fails the deadline. One timely action covering both of Yael's debts still supports retention after she pays the fee. A disputed expense payment leaves the later answer open.

Supply claims for the debt they actually concern. The draft checks the three-month upper limit, including the last day, and keeps the existing treatment of a claim already filed before the written demand. Whether such a claim suffices remains a review question. Each demand identifies the property. The record assumes the debts and property concern the same service and does not settle whether retention extends across unrelated engagements. Events on the same day have no finer order.

## Questions for review

1. **11ב(ד).** Eleven members attend, five vote for, four against, two abstain. The text speaks of a majority of the members taking part. The draft adopts the decision because votes for exceed votes against. Record `meetings`.
2. **68ה(ב).** A lawyer serving twelve months is sentenced three months later to twenty-four. Do the months already served count? The draft runs the longer sentence in full from its own start. Record `base`.
3. **9ב(א).** Do the three months of absence start at the first missed meeting or at the last one attended? The draft starts at the first missed meeting. Record `council`.
4. **17(ב).** May a tribunal member who resigned finish a case already begun? The draft allows it only when the term ended because a successor was appointed. Record `resignation`.
5. **98ו(ד).** A foreign lawyer hands in the papers a week before the three years end. The draft does not count them, since they must cover all three years. Record `foreign`.
