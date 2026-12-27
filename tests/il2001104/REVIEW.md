# Securities Law 1968

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

- The text is adapted from [Hebrew Wikisource, version 3105477](https://he.wikisource.org/w/index.php?oldid=3105477) under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Formatting, amendment notes and editorial links were removed, and the spelling in the second schedule was normalized.
- Amendment 77 was checked in Sefer HaChukim 3579, page 1070, in the [official PDF](https://fs.knesset.gov.il/25/law/25_lsr_14375739.pdf) (passed 28 July 2026, published 2 August 2026). It deletes the seven-day minimum for commercial paper and keeps the first limit of one year. Extensions under §23ב are up to one year each and five years in all. The six-month delay in that law applies only to its §3.
- §57 follows the original in [Sefer HaChukim 541, page 244](https://fs.knesset.gov.il/6/law/6_lsr_210358.PDF). Its changes to the Companies Ordinance are stated as original effects, not as current company law.
- The rate of 3/10,000 in item 2 of the sixth schedule agrees with [the text on the Authority's site, page 187](https://www.new.isa.gov.il/images/Fittings/isa/asset_library_pic/Nyarot01.pdf#page=187). The indexed 2026 amounts were taken from the consolidation and not checked separately. An editorial replacement suggested for item 2 was not adopted.
- Gaps: earlier versions of most sections are not reconstructed. Both printed versions of §35ג are kept, and the registry provisions wait for the commencement of the regulations they name. The dates on which most amendments began are not modelled.

## How to supply records

- Dates are written YYYYMMDD. Give every person, series, offer, document and violation its own name. The same name in two chapters means the same thing only if the record says so in both.
- Appointments, filings, notices, payments, orders and approvals are dated events. A missing event counts as one that did not happen, so these lists must be complete.
- Evaluations stay open when nobody has decided them: whether a detail misleads, whether information is material, intent, reasonable care and reasonable suspicion. A chapter reads at most sixteen of them.
- Business days, trading days here and trading days abroad come from the record. Give the first, second and later business day after each relevant date.
- Duties last until performance is recorded. Lateness is a separate conclusion.
- In §52נט, when days are left out of the count, include the last day of the ordinary period among the dates of the record. Without it the suspension has no effect.
- Percentages, equity and other totals are measured outside the draft unless the section itself adds them.

## Reading by section

- **§1, §23ב.** An issue offered before 2 August 2026 is still tested against the seven-day minimum that was in force. Extensions are counted from the maturity they replace.
- **§§3–10ג.** Members serve three years. The chair serves five and remains a member for that time. A replacement receives only the rest of the term. The three months of §10א end on the anniversary day, which is already free. A permit counts only from the day it was given.
- **§§15–17ד.** Offerees are counted across the year before the offer, by offeror and class. An investor leaves the count under the first schedule only with written consent given by the purchase.
- **§§22–35.** Correction, refund and cancellation periods run from their own events. Prospectus liability and its defences are found for each misleading detail. A claim on the anniversary day itself is already out of time.
- **§§35א–35יב.** A trustee's duty to apply to the court begins after 45 full days without payment.
- **§§35יב1–35טז.** The controlling holder is left out of both the votes present and the votes outstanding. A trustee who resigned continues until a replacement is appointed. Joint demands are added up to reach five per cent. The determining time of ballots is modelled by whole days.
- **§§35יז–35מו.** A foreign corporation's paper may be listed from the third trading day to the last day of the month. The coordinator's yearly report falls due after the year ends.
- **§§36–44.** Each report has a due date and a filing date. §48 gives ten days to object.
- **§§44יב–44ל.** The licence, its conditions and its cancellation are tested on the day of the act.
- **§§45–51.** Exchange and clearing house licences, holdings, directors and administrators have start and end dates. The yearly report in §45טז(ג) is owed all through the following year until filed. A notice under §50ב16 opens sixty full days.
- **§§52א–52יד.** Access to information on the day of the deal, or in the six months before it, makes a person an insider. The presumption of §52ה covers opposite deals within three months.
- **§§52טו–52ל.** A notice of intent needs both periods to be open: one year from discovery and three from the violation. A sanction is owed from the demand and is late after thirty days.
- **§§52לא–52סח.** A decision takes effect sixty days after it is made at the earliest, unless a court advances it. Payment to victims is the higher of two capped amounts.
- **§§53–54ז.** An immediate report more than seven days late, or a periodic report more than two months late, is first evidence of intent to mislead, and can be rebutted. Directors answer only if they held office on the day of the offence.
- **§§54יא1–59.** Documents go back within six months and objects within twelve, unless an extension is in force or evidence is needed after an indictment. A temporary property order lasts a year, with the two further years of §56ב1.
- **Schedules.** The base amounts for individuals in the first schedule are applied before 2019, and the updated ones from 2025 to 2027. No amounts are recorded for 2019 to 2024, so there is no conclusion for individuals then. The 2026 table of the sixth schedule is applied only to violations recorded for that year. The fifth and seventh schedules name the breach and take most of its details from the record, because the duties are in regulations outside this text.

Conclusions of other laws and regulations, such as control, family ties, insolvency and the content of required forms, are supplied as facts.

`tools/audit_measurements.py` reports nothing.

## Questions for review

1. **§4(א),(ב).** A person is appointed chair and a member on the same day, and four years pass. Is the person still a member? The draft says yes, because the chair's five years carry the membership. The other reading ends membership after three years and requires reappointment. See `sc01-offices.facts`.
2. **§35ח(ד2ב)(1).** One of three holders has half of the unpaid sum and objects to an application to the court. A second holder with a quarter then objects too. The draft counts the objection only when the objectors are most of the holders by number and also hold three quarters of the unpaid sum. The other reading looks only at the sum. See `sc04-arrears.facts`.
3. **§50ב5(ב).** A candidate had a disqualifying tie that ended before the appointment. The draft disqualifies the candidate if the tie existed within the two years before the appointment day. A new tie that begins after the appointment is not tested here. The words "and shall not serve" may cover it. See `sc11-office.facts`.
4. **§52ו(א).** A report is published on 1 June and a director trades on 2 June, a trading day. The draft forbids this deal and allows one on 3 June, because a full trading day must pass after publication. The other reading allows a deal once trading on 2 June has begun. See `sc12-insider.facts`.
5. **§52נט(ב).** Proceedings open six years after a violation of the first part of the seventh schedule, and the panel decides after seven years. May it still order payment of the profit to victims? The draft measures the seven years to the opening and says yes. The other reading measures to the decision and leaves only suspension of a licence. See `sc13-limits.facts`.
