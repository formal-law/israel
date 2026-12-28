# Career Service in the Israel Defence Forces (Pensions) Law, consolidated version

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

[Pinned text](https://he.wikisource.org/w/index.php?oldid=2995430), CC BY-SA 4.0. [Gazette](https://fs.knesset.gov.il/25/law/25_lsr_10912219.pdf) of the last amendment, enacted 2026-01-14, published 2026-01-18. No linked correction seen. Type 6002, LawID 2002312, dated 1985-07-10, links 51815.

Gazette pages checked at transcription: [SH3484](https://olaw.org.il/laws/law-3484.pdf) pp. 218–222 (sections 1–3 and adoption), [SH2425](https://olaw.org.il/laws/law-2425.pdf) p. 230 (schedule 1A, part A, restores the word for "multiplied" in the first row), [SH2365](https://olaw.org.il/laws/law-2365.pdf) p. 471 (schedule 2, part A, restores 31 December 2001). Earlier publications remain historical gaps.

Section 2 of the amending law concerns another title. Its sections 1 and 3 are covered here. The concordance after schedule 5 is historical indexing and has no rules.

## How to supply records

The law is cut into 24 parts, each with a record in `il2001400.units/`. The other records are the `.facts` files. The first line of each names the part it uses.

* Days are `YYYYMMDD`, months `YYYYMM`. An age or a number of years is reached on the same calendar day.
* Service is a list of periods. Each period has a person, a class (career, compulsory and so on), a start, an end, and its completed months and spare days, counted by whoever supplies the record. A break has a start, a return and a reason.
* Registers of events, persons, decisions and amounts are closed: what is not listed did not happen. Evaluations are open, for example a permanent separation, wilfulness, a sufficient reason, or the Commissioner being convinced. If they are missing the answer is "open".
* Pension rates are in 1/6000 of the salary, the retirement grant in 1/288 of an annual salary, a former spouse's share in 1/20000, and the double-benefit reduction in tenths of a shekel. A calculated value is found only if the record or the question lists it. The same holds for a month in which a survivor's pension begins.
* Mandatory retirement age comes from another law, so the day on which a person reaches it is an input. So are the consumer price index, average wage, ratings, weighted salary, and the start date of amendment 37, which this text does not state.

## Reading by section

* **1–9, 13, 18, 70.** Continuous service, recognised breaks, unpaid absence and compulsory service that counts are derived from the periods. Dismissal is separate from its reason. Performance, exceptional conduct, disability and an offence involving disgrace are different reasons, because section 14B treats only some of them alike.
* **5, 6, 6A, 6B.** The determining salary, ratings and yearly updates are rules. The reduced basis from January 2026 is a table. The start of the 2017–2018 efficiency law was taken as 1 January 2017 from general knowledge and needs a source.
* **10–12A, 19.** Each ground for a pension is separate. Schedule 3 ages use the dates of birth in the schedule. For a birth on the 31st, an age of years and months may be reached one day late here.
* **14–17, 20, 33.** Rates by length of service, with the ceilings, additions for dismissal and re-enlistment.
* **14A, 47A–47C, 62A.** A sharing judgment binds the payer only after a valid note. The notice periods, the transfer date and the former spouse's share are rules. A transfer stops with the death of either person.
* **21–30, 35.** Spouse, orphan and dependant are derived from marriage, divorce, separation, age and support. The amounts are percentages of the determining salary. Section 27 was repealed. It is cited for the months before 1 February 2026 and in the transition rules. The former spouse's share is left out of the sum that triggers section 26.
* **23(d)–(e), 23A, 24, 35.** The open routes, each survivor's choice and the Commissioner's decision are three different things. Survivors who disagree get no route until the Commissioner decides. After fifteen years of military service the same holds for separate households. Before that, separate households affect only how the pension is divided. The grant that the Government sets under section 24 is an input.
* **Transition.** The new rules start on 1 February 2026, also for earlier deaths, with no payment for earlier months. Someone who received a former grant gets only the monthly difference until 18, 36 or 30 months have passed, or until age 35. Entitlement under the new rules is an input in that part. If the former section 27 grant was paid in one sum, record its first half on the same day. Application to reservists under section 3(g) is left out.
* **30–32, 34, 42A.** Section 30 is repealed and has no content. It is cited beside section 31 only so that the citation is not lost. Every pension is recorded with its source and full amount, including any capitalised part. The reduction applies above 70% of the salary, or above the section 17 pension where there is one. The higher of the two salaries is an input. Section 31(d), which divides the reduction between two laws, is left out. Someone who meets both 34(d) and 34(e) gets two overlapping results, which are not added together.
* **36–42.** Agreements are recorded with signatory, start, named person and consent. A special agreement binds only after consent. The time limits for choosing under section 39 are set by the agreement or regulations and are inputs.
* **43–52.** A decision counts only if the Commissioner held office that day, it gives reasons and states the right of appeal, and it was sent. Appeals run from the day the decision arrived. The District Court period runs separately for each side.
* **53–59, 61–65, 67.** Payment starts in the second month after the ground arose. Deferred pensions, the four months before a claim and extensions are separate. Uncollected money lapses only by decision.
* **67A–67I.** New soldiers, pension funds and the bridging pension have their own parts.
* **47C, 68, 69.** Maximum imprisonment, approvals for regulations and the 25% capitalisation limit are rules. The content of the regulations is external, and so is the rule in 69(a)(2)(b) that capitalisation does not reduce the survivors’ pension.

Amounts have been checked only against the author's own examples.

## Reappointment under sections 44 and 56

Record each appointment and each end of service with its date. Keep the same people and committee across successive terms. An end takes effect on its date and closes any appointment through that day. Use distinct dates when the order of events matters.

* In [guardian.facts](guardian.facts), Dan receives payment directly between Or's two terms as guardian. The second appointment directs payment back to Or. The Commissioner has not taken over the benefit.
* In [panel.facts](panel.facts), the appeals committee has only two members after its sole soldier leaves. His fresh appointment restores the three members required by section 44(b).

## Questions for review

1. **10(a)(5).** A soldier is dismissed for a disability below 35%. Does "dismissed for another reason" include that dismissal? The draft says no, because disability is a listed reason. See `disability.facts`.
2. **Section 1, transfer date.** The pensioner and the former spouse get notice of the note on different days. Do the 45 days run from the later one? The draft says yes. See `divorce-note.facts`.
3. **6(d)(2)(f).** The text fixes the total update but not its split over three years. The draft marks the case and gives no yearly rate. See `recovery-split.facts`.
4. **59.** A pensioner is proved to have tried to obtain one benefit by fraud. Does the 25% cut apply to that benefit only, and for how long? The draft cuts every benefit from the day of proof, with no end. See `payment.facts`.
5. **57 and the transition.** A survivor had part of a pension before the reform and more after it. Does the new two-year limit cover only the added part? The draft applies one limit to the whole claim if the reform added a right. See `limitation.facts`.
