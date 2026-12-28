# Municipalities Ordinance

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Text: [consolidation 3099011](https://he.wikisource.org/w/index.php?oldid=3099011), CC BY-SA 4.0, headings normalised and editorial notes removed. Catalogue record 6002/2001834, 1964-08-09, series 6072 issue 8 p. 197.
* [SH 3577 p. 1052 §§1–2](https://fs.knesset.gov.il/25/law/25_lsr_14308443.pdf) ([archive](https://olaw.org.il/laws/law-3577.pdf)), passed 28 July and published 29 July 2026. Only §1 changes §252א. §2 is a separate one-year Planning Act measure.
* [SH 3583 p. 8 §§1–2](https://olaw.org.il/laws/law-3583.pdf): the December edition. The rename of the communications law in §274ב(ג)(3) is repealed as from 28 July 2026. The July edition still switches the name on 28 July 2028 under [SH 3572 pp. 1034–1036 §§133,138](https://olaw.org.il/laws/law-3572.pdf#page=44). This is the only rule that differs between the editions. Nothing general is said about revival or reliance.
* [SH 3046 p. 284 §51](https://olaw.org.il/laws/law-3046.pdf): §252א parking rule and tunnels in §274ב. The Water and Sewerage Corporations Law §138 excludes §§170א(ב) and 249א.
* [SH 3287 p. 1490 §44](https://olaw.org.il/laws/law-3287.pdf): §§330א,330יג. [SH 3427 pp. 672–673 §§1,4](https://olaw.org.il/laws/law-3427.pdf): §§19,168א, first report within 30 days.
* [SH 3442 pp. 740–742 §§22,25(b)](https://olaw.org.il/laws/law-3442.pdf): §§337א–337ד from 15 July 2025, earlier inspectors continue.
* [SH 3510 pp. 368–369 §§34,36,37](https://olaw.org.il/laws/law-3510.pdf): §1 bank guarantee, modelled from 30 September 2026.
* Corrections in reading: §311(ב) prints "דמי החכירה" and is read as the proceeds of sale. §203א prints 202(א), although the guarantee power is in 202א.
* Gaps: earlier amendments were not validated line by line. Schedule one is the consolidation's index of declarations, not proof of present boundaries. Fines in §§288 and 331–335 are kept in historic pounds.

## How to supply records

* Each file under `tests/il2000907/` names one part of the law on its first line. Facts accumulate from section to section in a file.
* Offices use one input, `מכהן(person, office, city, day)`. Employment uses `מועסק(person, city, kind, day)`. Both are true on the day stated, so give the day you ask about.
* Dates are written as 20240131. Periods are counted from the day after the event. "Within seven days" still holds on the seventh day.
* For §123 give each council meeting a distinct ID. Attendance and any recognized excuse concern that member at that meeting. For each pair of meetings of the same council on a day, now supply `קדמה_באותו_יום(earlier, later, day)`. Give every pair, including those implied by transitivity. The register rejects incomplete or inconsistent orders. Single-meeting days require no change. If a sitting continues on another date (Schedule Two, item 49), reuse the ID. The draft counts it once and takes one attendance and excuse finding for the whole meeting. It leaves the treatment of partial attendance to the record author.
* Days counted in working days (§330ג) and hours before a meeting (schedule two, item 14) are supplied as a computed last day or a number. The record's author does the count.
* Registers of events are closed: what is not listed did not happen. Evaluations are open: if they are not listed, the answer is "open".
* A number that the law computes, such as residents plus two for each housing unit, must also be listed as a value of its type, or a rule that reads it finds nothing. See `mu01c-count`.
* Regulations, ministerial orders and professional opinions are supplied as events or findings.

### Inspection of municipal documents under §140א

In both editions, supply `(member, document, request ID, day)` for the request, availability, referral to the commissioner and the commissioner's demand. The four registers now take the ID before the date. Each member's request for a particular document has one filing day. Use a new ID for a new request and keep the original for reminders. Record the member's office and oath on each filing day. If one offer of access covers several requests, record it against each. The record author judges what access covered and whether it continued.

In `mu02p-access.facts` Yael inspects a ledger on 2 January and returns it. Her 10 January request for the same ledger remains outstanding on 15 January, when she asks the commissioner to intervene. Access on 18 January ends that duty but leaves a historical delay. A complaint about that delay cannot advance her 26 January request. After a fresh referral and a demand on 2 February, an order is due on 10 February and ceases to be due when access is given on 11 February. The draft allows a referral from filing onward but requires the three days to have expired by the commissioner's demand. Whether an early referral needs renewal remains for review.

### Municipal directors under §§122, 122א and 249א(5)

In both editions the contract assembly uses the municipal corporation and board appointment rules from `mu08b`. Supply the corporation, formation under §249(30), the city's capital or voting share, any special company approval and the representative's capacity and appointment date. These registers are closed. Check external exclusions before using §249א. The shared model assumes one founding city per corporation and has no end date for an appointment.

Record actual management or responsible employment in `מנהל_או_פקיד_אחראי`, including a directorship held as representative. For a council member or city employee on the board, supply `מכהן_רק_מכוח_ייצוג_העירייה(person, corporation, city, day)` when the evidence settles it. Give yes if every such office held by this person on that day derives solely from current representation of this city. Give no if an independent office remains. Withhold the finding if uncertain. Record capital or profit interests separately, including zero when known. Reassess in a separate record if undated management, holdings or relationships change.

The undated `צד_אסור` checks the underlying link. The dated `צד_אסור_במועד` excludes only the particular representative office. In [the board cases](mu02k-board.facts), Yael's sole representative role supplies no ground to cancel the first contract or excuse restitution under §122א(ג). A separate office at the second signing permits both consequences after the minister acts. The third result stays open without the finding. A special company falls outside §249א. In [the stake cases](mu02k-stakes.facts), 11% independently triggers the bar and a missing stake leaves it open. A relative's separate office still counts. Section 122 continues to restrict participation in the discussion.

## Reading by section

* **§§1–35.** Creation, merger and boundary change. Succession of rights, staff and pending proceedings. Population thresholds count two residents for each delivered housing unit only when both the 1,000 and the five per cent tests are met.
* **§§120–146ד.** Disqualification runs from finality. Absence needs both the three months and the missed meetings, after a lawful warning. Resignation takes effect after 48 hours unless withdrawn. Defection, a council chair, recovery plans, appointed councils and convened commissions are separate parts.
* **§123(a)–(b).** Both editions formerly counted dates, so two absences on 10 January failed to trigger the warning on 10 March and a third missed meeting in April could still leave the member in office. The text counts meetings and separately tests elapsed months. Attendance or an accepted excuse interrupts the run through that meeting. Later meetings that day can begin a new run. In `mu02-meetings`, the warning is due after two misses, open if the first excuse is unknown, and no longer due once sent. The third meeting counts only when held. Reversing the January order in `mu02-order` reverses the warning answers for both the member who attended A and the member excused at B. The questions still concern the end of the day. The draft does not resolve the time of a notice within the day or independently assess the effect of a late mailing.
* **§§147–166.** Committees, their composition, the objections committee and the agricultural committee.
* **§156.** In both editions, supply at most one service duration and one age per member, using a common scale for each measure. Use a fresh record if they change. [Seniority](mu04b-seniority.facts) distinguishes zero service from missing service. Only equal service calls for age. In [the interim chair test](mu04b-chair.facts), Dan and Ruth have served equally long. The previous draft treated Ruth’s missing age as zero and selected Dan. Both answers now remain open until the council appoints Gal.
* **§156, uncertain service.** In [the two alternatives](mu04b-alternatives.facts), Dan has served two years and Ruth one. Gal has served either zero or three years. A shared finding and its complement select exactly one value for all comparisons. Dan leads at zero and Gal at three. In [the exact tie](mu04b-tie.facts), Gal and Dan have the same age and service. The draft returns both and supplies no further tie-break.
* **§156, remaining limit.** Omit both of Gal’s service rows from the alternatives and the draft can rank Dan above Ruth, Ruth above Gal and Gal above Dan. That leaves no interim chair in one possible outcome. Incomplete comparisons are local to each pair. Supply shared alternatives only when the evidence supports those possibilities.
* **§§167–173ב.** Senior posts follow the fifth schedule. Appointment, suspension and dismissal are separate events. The auditor's report has its own chain of deadlines.
* **§§174–232ב.** Conflicts, property, contracts, budget, loans, guarantees, books and robust cities. A robust city replaces some ministerial approvals with its council's.
* **§§233–268ב.** Powers, public works, municipal corporations and bylaws.
* **§§269–330.** Rates, exemptions, collection and attachment. Tariff tables are not transcribed.
* **§§330א–330כח.** A collection company acts under a current approval and a written individual decision of the treasurer. It never enters premises or seizes goods. A pending challenge blocks only the disputed part of a debt.
* **§§331–347.** Offences, inspectors, protection of threatened officials, write-off, service and publication.
* **Schedule one** keeps the index of 76 declarations. **Schedule two** covers convening, notice, quorum, agenda, voting, urgent decisions and minutes. It does not apply to a council sitting as a planning committee. **Schedule three** is the farmers' election timetable. **Schedule four** treats budget form as professional findings and tests only the deficit rule numerically.

Left to external evidence: grounds such as "special reasons", public benefit, professional suitability, proper management, land boundaries, the content of regulations, and what other statutes require. The measurement audit has no remaining flags.

## Questions for review

1. **§19(א1), §168א(ב).** Housing units are reported to several addressees, and only one of them received the report. Do the units count? For the size of the council the draft reads only the last delivery to the Interior Minister. Lateness is tested for each addressee separately. Records `mu01c-count`, `mu05-officers`.
2. **§123.** Do the three months of absence run from the last meeting attended or from the first meeting missed? The draft counts from the first meeting missed and also requires the third missed meeting and a lawful warning. Record `mu02-absence`.
3. **§125ב(ג).** The mayor is silent for thirty days and then refuses. Does the late refusal open a new petition period? The draft takes the earlier date and does not extend it. Record `mu02f`.
4. **§170ג(ד).** The mayor's remarks reach the committee late. Does its five-month period move? The draft does not move it. Record `mu05c`.
5. **§330ד(ד).** More than a year has passed since the demand without an attachment, and the debtor received a yearly notice. The draft lets the old demand stand only while yearly notices continued, and leaves it open if nobody recorded them. Record `mu11`.
6. **§122א(ה), §249א(5).** For a pre-term contract, which date controls the representative office? The draft assesses the link on entry to office because the duty to notify arises then. An independent role acquired afterwards leaves that initial assessment intact. Contracts made during the term use the signing date. The effect of a later change on continuing abstention warrants review. Records `mu02k-board`, `mu02k-stakes`.
