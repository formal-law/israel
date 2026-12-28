# Value Added Tax Law, 1975

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Text: https://he.wikisource.org/w/index.php?oldid=3023585, CC BY-SA 4.0, cut at the publication of 2026-03-31.
* Amendment 67: https://fs.knesset.gov.il/25/law/25_lsr_12846788.pdf, SH 3510, enacted 2026-03-30 and published 2026-03-31. Pages 350, 385, 387, 405 and 406 were compared. No linked correction was seen.
* The commencement dates behind section 147 follow KT 3539 p. 1793 and KT 3550 p. 1951, as cited in the notes of the pinned text. Those pages and earlier amendments were not compared.
* The 2026 amounts come from the notes of the pinned text: 122,833 (exempt dealer), 212,218 (wages), 362 and 29,112 from July 2026 (section 47א), and the allocation thresholds of 10,000 from January and 5,000 from June 2026. No official index notice was checked. Amounts for other years are recorded.

## How to supply records

The law is split into 23 parts in `il2001068.units`. Each part is tested with the definitions it needs from the others. A fact file names its part in the first line.

* Give each sale, invoice, report, assessment, debt, act and decision its own name. Record who did it, to whom and on which day.
* `תאריך` is written as YYYYMMDD. List every tax year in which a date falls, even if nothing else happens in it. Otherwise the record is refused.
* Amounts are whole shekels. Add amounts that only a result needs, for example a fine or the unused balance of a loss, with `סוג שקלים`.
* Closed facts are complete lists. Evaluations are open: that a sale was commercial, that an invoice was issued unlawfully, that the aim was evasion, that parties are related. Leave them out and the answer stays open.
* Some chapters start from the result of another, so that they can be tested alone. Chapter 9 records the day on which tax became chargeable under chapter 6. Chapters 13 and 14 record the debt and the day of the return, notice or customs payment.

### Indictments and collection demands

* **§52(d).** Supply the convicted person, charge ID, offence group and judgment date to `הורשע_סופית`. Give each distinct debt in an indictment its own charge ID. Record full settlement of the tax debt against that ID with `שולם_חוב_המס_נושא_האישום`, replacing the person-wide payment. Payment can precede conviction. Count payment through the application date, including for a conviction attributed to a body through a manager, partner or substantial shareholder. The identity of the payer is immaterial to this evidence of settlement. The §117(b) route and the conviction check in §61(d) remain independent of that payment. In `charges.facts` payment for one conviction leaves the other debt outstanding, even with two convictions of the same manager on one day.
* **§§112A and 115.** Use `עניין_גבייה_של` to give each collection matter one taxpayer. Give distinct demands different IDs, even on one day. Use the same ID for the proposed step, assessment, written notice and corresponding payment or security. Record the day of the urgent notice under §112A. Under §115 record the item demanded (payment, security or report) and the demand day. If both provisions apply to the same demand, enter both grounds on its ID. A joint notice, payment, application or security can cover multiple matters. Record it against each matter it actually covers.
* Use `קיים_את_הדרישה` for full satisfaction of the particular demand, including payment or adequate security for an urgent notice. It replaces the two person-wide responses. Record the Director's application by matter, person against whom an order is sought and day. List each targeted person when one application covers several. Only applications and responses from the demand day onwards count. At day resolution a same-day response must follow the demand. The order question asks whether a court may issue an order. It does not decide when an existing order expires.

## Reading by section

* **1.** Status is computed for each day. The social bank exception of amendment 67 removes only the ground of using the word "bank", so a social bank with current accounts stays a financial institution. An exempt dealer is tested by the higher of last year's turnover and the figure known by that day. A person registered as authorised stays so until registered again.
* **4.** A bank's loss from 2021 on is used against profits in order, at the first opportunity. Each loss year is followed alone. If two loss years are carried forward together, the same profit is counted against both, so record one at a time.
* **14–29.** The person liable and the day of charge are found for each sale. An undisclosed agent makes two sales.
* **30–37.** Most zero-rate paragraphs share one list of described sales. Conditions that turn on the buyer, the share of votes or export papers have their own rules.
* **38–41.** Deduction runs six months from the invoice. A cash fine blocks it until an appeal against the fine succeeds.
* **52–64.** Registration, hearing, delayed effect and appeal are separate steps. An appeal suspends the change.
* **60.** Identify each term by taxpayer, representative and appointment day. Supply that triple for written consent and append the event day for cessation and `הנציג_הודיע_למנהל_על_הפסקה`. This replaces the undifferentiated notice. Record appointments notified to the Director and each representative's own written notice, including advance notice. The effect under (d) of a taxpayer's notice alone under (c) needs review. In `representation.facts` Ruth confirms her first departure after returning. Her second liability continues until she reports her second departure. Dan's old consent cannot complete a fresh appointment.
* **60(c) and 61(c).** Assume successive terms and day-end observations. The draft treats a fresh valid appointment on the departure day as a replacement even when the same person returns. Whether “new representative” permits that reading needs review. Two appointments of the same person by the same taxpayer on the same day cannot be distinguished. The replacement check takes the taxpayer, departure day and observation day. A term that starts and ends on one day fills any earlier vacancy and starts a fresh fourteen-day period on its own departure. In `vacancy.facts` Ruth's immediate reappointment for Pierre on April 10 ends on April 17. His appointment becomes overdue on May 2, when the Director can first cancel his registration on this ground. Ruth's one-day term for Anna on April 10 leaves Anna overdue on April 25. Her later one-day return for Leo on April 17 gives him through May 1.
* **67–75.** The return is due after 15 days, or 23 for detailed reporting, and moves when three of the five days before it were rest days. The fourth working day afterwards is recorded from the calendar.
* **76–83.** Each assessment has its own clock. A year without a decision accepts the objection.
* **88–105.** Each debt has its own due day and disputed part. The weekly fine is totalled for the first six months. After that only the weekly rate is given.
* **106–106ב.** Collection from a recipient, an estate or an officer has its own cap and time limit.
* **107–116.** Delegation needs publication where the text says so. An appeal suspends an order under section 112 but not a ban under section 113.
* **112A.** Record the Director's fear of nonpayment for the particular matter on the proposed step or demand day. For seizure, supply the court's own finding of reasonable collection risk and the inadequacy of attachment for that matter on the day asked about. In `urgent.facts` security for A opens the objection route for A while the court can still order attachment on B. The person-wide questions ask whether any matter qualifies.
* **115.** In `requests.facts` filing a report leaves a separate tax demand unanswered. The close-company route in (b) uses the same default as (a) but supports only a departure restraint against a qualifying person. A 25% holder and a 26% holder are tested in `coerce.facts`. For (c), record the role in the same body, the Director's reasonable suspicion and the court's findings for the particular officer and collection matter. The departure risk concerns investigating that officer or securing payment and includes the absence of suitable security. Roles and voting or capital shares are supplied for the decision being tested. A report demand alone cannot supply the payment condition.
* **117–121.** The record describes the act. The aim is a separate open fact, so the same false invoice can be punished in two ways.
* **147–150.** One commencement day is recorded for each deal.
* **Regulations.** One table gives the competent minister, the consultation and the approval for each subject. Validity is tested by who held office when the regulation was made.

Not modelled in full: the calculation of index differences and interest, the list of imported Customs and Income Tax Ordinance sections, the internal procedure of the books committee, appeals joined under section 95(ב2)(1), and the forfeiture procedure beyond its result. Sections 42, 57, 122, 131א and 144א contain no rule in this text and are only listed.

## Questions for review

1. **Section 1, social bank.** A public benefit company with a banking licence opens current accounts paid by cheque. If the new exception covers every ground, it is a non-profit body and pays wage tax. If it covers only the use of the word "bank", it is a financial institution and pays tax on wages and profits. The draft takes the second reading. Record: `status.facts`.
2. **Section 106(ב), when the debt must be final.** A trader gives a machine to a sister in June 2022, and the tax debt becomes final in March 2023. The opening words speak of a person who had a final debt and transferred property. The time limit also counts from the later year in which the debt became final. The draft allows collection from the sister. Record: `third.facts`.
3. **Section 91(א)(1), the ninety days.** The Director holds back a refund of 1,000 during an objection. May 500 be held again after the hold lapses, on the same objection? The draft says no until an appeal is filed. Record: `payment.facts`.
4. **Section 59(א), "two consecutive years".** A dealer registered as authorised has a turnover of exactly 120,000 in 2024 and less in 2025. The draft requires a turnover below the amount in both years, so the Director need not change the registration, although the definition of an exempt dealer includes the exact amount. Record: `register.facts`.
5. **Section 117(א2), wrong cross-reference.** An adviser gives a third client the same opinion and does not say so. The offence refers to section 67ב(ו), which concerns online filing. The duty to tell the client is in section 67ג(ה). The draft treats the omission as an offence. Record: `crime.facts`.
6. **Section 115(c).** The body has paid the demanded tax in full. The Director still asserts a reasonable suspicion of nonpayment and the court's findings about the officer's departure still stand. Does the earlier demand suffice? Subsection (c) does not repeat (a)'s express failure to comply. The draft leaves the effect of full payment on (c) open, while retaining its other conditions. Payment of a different debt or filing of a report cannot settle this question. See `requests.facts`.
