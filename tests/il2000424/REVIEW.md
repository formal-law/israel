# Police Law, 5766–2006 (consolidated after Police Ordinance Amendment 45, 5786–2026)

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Current text: pinned mirror 714bd03fb8789e3d4cb096028027253a88a6d5e9 of the Open Book of Laws, Wikisource https://he.wikisource.org/w/index.php?oldid=3002334 (CC BY-SA 4.0). First current reading. Earlier publication history awaits backfill.
* Amendment: https://fs.knesset.gov.il/25/law/25_lsr_13565177.pdf. Gazette pages checked: 3537 cover, pp. 626 and 629 §§8, 10 (https://olaw.org.il/laws/law-3537.pdf).
* The original law is in SH 2045. On p. 144, §77 has no inline heading in the extraction, so its short label is descriptive.

## How to supply records

* Days are YYYYMMDD. Registers marked closed must be complete: service periods, ranks, offices, delegations, filings, hearings, rulings, service of rulings. Evaluations are open.
* A proceeding (`הליך`) is one forum and one stage. Criminal trials, professional discipline, objections, appeals and rehearings are proceedings of their own, joined by `השגה_על` or `דיון_חוזר_של`.
* Reasons are recorded on the day of the decision they explain. A decision and its reasons therefore share a date.
* Ranks are numbers: 11 deputy inspector, 13 chief inspector, 14 superintendent, 15 to 19 up to commissioner. Lower ranks follow police orders, up to 10. “Senior officer” is 15 and above, from the Ordinance.
* A penalty has an identifier with kind, days or agorot, act and schedule item. Daily pay and monthly bases are supplied for the day of sentence.
* Limitation of a penalty (§16) runs from finality. The record must list the first day on which the ruling is final.
* In the annual reports the year is the year reported on.

## Reading by section

* §§1–4. The draft includes 31 August 2026 in the temporary civil-security provision. From 1 September only a period that began before 31 August and has yet to end can continue. In [continuation.facts](continuation.facts), finishing one period in July gives no extension to a new period beginning on 31 August. A period starting on 30 August can continue.
* Enter successive, nonoverlapping periods for each person and service status. Each start counts from that day and each end closes the current period on that day. An end and a new start on one day represent replacement. The test varies the two entries together when replacement is disputed. The register cannot distinguish multiple starts of the same status on one day. There is no change to input order or existing records.
* §§5–8 and First Schedule: every item has a rule. An act is tested only under the item ascribed to it. Items 6, 7, 21 and 26 carry their own mental element. Negligence suffices for the others.
* Item 19(b): the Attorney General decides until 14 February 2027, then the department's director. A valid delay order moves this day by up to four months, and any excess is cut off. Earlier valid decisions survive. The Attorney General's delegations lapse at the change.
* §§10–16: only a disciplinary verdict bars a second disciplinary trial. A void acquittal (§34) does not.
* §§25–28b, 42–46, 54–56: seats, replacement, expiry on leaving the police, and composition of panels.
* §§37, 51, 64(i): fines are compared by multiplied sums.
* §§64–66: a cap of 70 continuous days cuts only the excess. Partial concurrency is not calculated. Refunds after a rehearing (§75a(c)) are calculated for fines, not for compensation.
* §§81–101: notice duties end only toward the person who received the notice. §85's six-month total is tested for one incapacity.
* §§102–102h: privilege, permitted recipients, paid policing and its review. No rule allows delivery to an investigating body.
* External: procedural regulations, police orders, the evidence rules in §77(c), the powers borrowed in §93(d), the wage-protection rate in §71, prices and wage figures, and the wording before 1 April 2006.
* §§105–111 amend other laws and belong to those titles: Police Ordinance, Discipline (Retrial) Law, Knesset Building Law, State Service (Pensions) Law, Criminal Register Law, Security Service (Border Police Reserve) Law and Criminal Procedure (Interrogation of Suspects) Law. Only their commencement is stated here.
* No measured evaluation is decided from missing evidence. Closed amounts have at most one value per object.

## Focused repairs to the first approximation

These are author regressions. No lawyer has reviewed the readings.

* Findings 1 and 3. In `absence_appeal.facts`, §60(a) excuses only the summoned party's absence under §73. Cancellation identifies the dismissal by its date. Another request for that dismissal cannot revive the §60(b) duty.
* Finding 2. Under §§75a(b) and 76(c), a severe reprimand exceeds a simple one. Since §67 requires detention in a facility, the draft treats immediate detention as harsher than a reprimand, a fine or restriction to the place of service for the same or a shorter time. The test for a harsher kind compares the new sanction with every original sanction. Other comparisons need an assessment. §§37 and 51 give no complete ranking. See `penalty_kind.facts` and `rehearing.facts`. The rules do not compare the combined weight of two packages of sanctions.
* Findings 4 and 9. In `collection.facts` and `two_fines.facts`, §71 uses the fine's imposition or activation and the judgment date for compensation. Record full collection per fine as completed execution, and per damage kind for compensation. Execution starts with the first deduction. The undated total in §75a is for refunds only. Annulment of the whole judgment ends collection. Partial annulment is outside this model. Fines collected go to the general fund even if compensation goes to the injured person.
* Finding 5. In `inquiry_end.facts`, stopping the inquiry or issuing a finding ends current §§93–94 duties to hear and assist. Any earlier breach is a separate question. Notice duties under §§95–96 continue.
* Finding 6. `publication.facts` reads §19(a) by session because §18 permits partial closure and §19(b) allows a separate order for a partly open hearing. Supply each reported session by date. A general proceeding reference alone supports only the separate order. The record cannot split sessions on the same day.
* Finding 7. `contempt.facts` checks §21 on the day before and the day of the default. Appealability depends on an actual disciplinary tribunal decision to fine.
* Finding 8. `paid_policing.facts` distinguishes review of an authorized officer's refusal under §102d from a valid allocation and checks the 30-day appeal boundary.

Finding 10 remains open. Section 106 identifies the amended law without the operative amendment. The supplied 2026 update concerns First Schedule item 19(b). The assumed commencement on 1 April 2006 under §112 and the link to the deletion of item 4 in `il2001234` still need the original gazette.

Coverage is thin for §§20, 22–24, 27–31, 61, 72, 97–99, 102e and most items of the First Schedule.

## Questions for review

1. §102(b)(1): may debrief material be used in any disciplinary proceeding, or only in one about a false or concealed statement in the debrief? The draft takes the narrower view. `debrief.facts` shows the court side.
2. §40a: an acquittal by a single judge in a case that no listed body started has no route of objection. Is it final at once? The draft says yes. §40a(2) speaks only of a period that ended.
3. §91(2): a complaint filed more than a year after the act but within a year of learning of it. The draft counts from the later day when knowledge is recorded. `complaints.facts` covers the act alone.
4. §14(b): a reservist is tried only “while in service” and within 90 days of leaving. The draft requires a new period of service on the day of filing. See `reservist.facts`.
5. §3 and §37: is a person in civil-security service a police officer for all of Chapter B? The draft says yes, because §37 sets fines for them, and no for complaints under §81. See `reservist.facts`.
