# Real Estate Brokers Law, 1996

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

Consolidation: [Wikisource 2971162](https://he.wikisource.org/w/index.php?oldid=2971162) (CC BY-SA 4.0). Latest amendment: [Gazette 3117](https://fs.knesset.gov.il/25/law/25_lsr_3568695.pdf), 19 November 2023, §63 (the contents list says 56). Its start was postponed to 1 January 2025 by [order](https://www.gov.il/BlobFolder/legalinfo/standards_law/he/laws_standards-law_law11484.pdf#page=2). The [original law](https://fs.knesset.gov.il/13/law/13_lsr_211261.pdf#page=3) supplies §14(a)(1) and the day of adoption, 29 January 1996. [Amendment 4](https://fs.knesset.gov.il/16/law/16_lsr_299856.pdf) confirms §9(b2). Earlier wordings of the other sections are not replayed.

## How to supply records

Days are `YYYYMMDD`, and `cases.py` fills in the calendar. Licences, orders, exclusivity documents, signatures, notices, hearings and votes are closed registers. A matter (`עניין`) is a transaction or a committee topic. One complaint concerns one act of one broker. An authority's findings are entered as findings. Ownership shares are in thousandths. Fine ceilings are supplied from the Penal Law.

### Committee appointments and removals

Under §§4(g) and 14ו(b), the minister may remove a serving member by written notice. The question `רשאי_השר_להעביר` now takes the member, committee and day. Record appointments and early endings, including automatic departures under §4(f), in the closed registers. A ground for removal alone leaves service unchanged. Service ends on the recorded departure day or the term anniversary. See `removal.facts` for one member serving on the two committees at different times.

Add the relevant committee and assessment day to each incapacity finding. Append the day to findings of unfitness and frequent conflict, including for appointments. Keep missing findings open. Append the day to each advisory attendance count. Supply the consecutive count for that term and match annual absences to the total for the same year. The record supports one annual comparison per member per assessment day. The previously undated attendance example in `appointments.facts` uses 1 January 2023, during both terms.

Sections 4(c), 14ג(1) and 14ו(b)(3) distinguish conviction from final judgment. Supply `יום_ההרשעה` for the advisory appointment and `פסק_דין_סופי` for disciplinary finality, each keyed to the conviction. If the conviction date is missing, an advisory appointment can remain open until the final judgment establishes that conviction has occurred. Record a separate court finding without conviction in `קבע_בית_המשפט_שעבר_עבירה_פוסלת` with person, affected committee and finding day. The tests in `committee-offence.facts` isolate these grounds. Pending proceedings can independently bar an appointment or allow suspension.

## Reading by section

* **§§1–2, 13, 15, 17–18, 20–21.** Acting needs a licence in force and paid fees, unless the exemption that ended on 28 January 1998 applies. An administrative employee needs no licence.
* **§§3–4א, 14ב–14י.** Terms last three and four years. A third consecutive term needs a full break. A member may finish a hearing within six months after some endings of office.
* **§§5–7.** Conditions are tested on the application day. A cancellation without prior consultation and hearing has no effect here.
* **§§8, 10–12.** Disclosure and written consent must both precede brokerage. Exactly 5% is not control.
* **§9.** Periods run from the signature on the order, not on the exclusivity document, and their last day is included. A third of an agreed period is counted in days. A private seller's exclusivity ends after a third if prescribed marketing was not completed.
* **§14.** Commission needs a licence throughout, a signed full order, a binding contract and effective cause. Exclusivity with marketing creates a rebuttable presumption. The amount is external.
* **§§14א–14כו.** Disciplinary grounds, evidence, quorum, publicity, sanctions, votes, costs, appeals and publication follow the text. Discretion is shown only as permission.
* **§14כז.** Interim suspension lapses at six months, or at the end of an extension up to twelve, unless charges were brought in time.
* **§§16, 17א, 19.** The proportional fee is reported multiplied by twelve, without rounding. Calculation of interest and its transition is external.

## Questions for review

1. §14(a)(2): a broker received exclusivity, did no marketing, but was the effective cause. The draft allows commission, because the failure only ended the exclusivity. See `commission.facts` and `exclusivity.facts`.
2. §§14(a)(1), 18(b): a licensed broker had not paid the annual fee when acting. The draft finds a breach of §2 but does not deny commission. See `licence.facts`.
3. §9(a): the order was signed after the parties were introduced. The draft accepts it if signed by the day commission is claimed. See `commission.facts`.
4. §9(b2): from which period is the third taken when the agreed term exceeds the maximum? The draft uses the earlier of the two results. See `apartment.facts`.
5. §14כז(c): charges are brought after six months, during a valid extension. The draft lets suspension continue until final judgment, beyond twelve months. See `interim-suspension.facts`.
