# Aviation Law, 2011

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

Two editions, `2026-07-28-3572-0992` and `2026-12-20-3583-0008`. They differ only in § 171.

## Sources

* [SH 3572](https://fs.knesset.gov.il/25/law/25_lsr_14308264.pdf), p. 992 (title and date of passage), p. 1030 § 109, pp. 1035–1036 § 138(a)–(g). An earlier reading rendered these pages. [Second copy](https://olaw.org.il/laws/law-3572.pdf#page=40).
* [SH 2296](https://fs.knesset.gov.il/18/law/18_lsr_301172.pdf), the original law. Pp. 902–909 (§§ 181–194) were compared with the text.
* [SH 3583](https://olaw.org.il/laws/law-3583.pdf#page=2), p. 8 §§ 1–2, the December repeal, retroactive to 28 July 2026.
* [SH 3234](https://fs.knesset.gov.il/25/law/25_lsr_4642867.pdf), PDF p. 7, paragraph (8), an earlier amendment.
* [KT 7429](https://olaw.org.il/takanot/takanot-7429.pdf#page=5) moved the § 195 date from 13 October 2014 to 13 April 2015.
* [Pinned consolidation](https://he.wikisource.org/w/index.php?oldid=3107914), CC BY-SA 4.0. The text restores §§ 182–193 where the consolidation has only editorial notices.

Commencement is 13 April 2011, subject to §§ 195–206. Historical gaps: no edition before July 2026 is modelled. Later changes to the laws amended by §§ 182–193 are not followed. The amounts in § 144 are the printed ones.

July edition: § 109 of the July law shortens the communications law's title in § 171 from 28 July 2028. The December repeal removes that switch, so the December edition always gives the longer title.

These page checks come from the earlier reading. This rewrite worked from the stored Hebrew text and did not open the PDFs again.

## How to supply records

* Record events with their date: appointment, end of office, grant, measure, notice, payment. Each question names a day and reads events up to that day.
* A licence, rating, approval or certificate is one document with a type, holder, grant date and last day. Renewal is a new document.
* Give each act, flight, event, demand and decision its own name. List all relevant ones. Most events are closed facts, so an event left out counts as not having happened.
* Leave evaluations out when they are unknown. Danger, reasonableness, compliance with terms or regulations and good cause then stay open findings.
* Hours are whole numbers on one common clock. Dates are written as YYYYMMDD. Money is in whole shekels.
* For a question with an amount, list every amount that may be the answer.
* Record every flight once, with its operator, aircraft and day. For a foreign aircraft in Israel the draft assumes that binding international standards exist on the matters listed in § 173(א), so the listed local sections give way. Record the exception where no standard exists.
* Each facts file loads one part of the law. Its first line names the part.

## Reading by section

* **1, 169** (`base`) Office holders, delegation, documents, suspension, Israeli and foreign aircraft. A delegation counts if made by the director then in office for a delegable matter.
* **2–16** (`crew`) Licences, medical fitness, reports by doctors, medical appeals, alcohol and drugs, employers, schools.
* **17–36** (`operator`) Commercial operation, repair, traffic services, airfields, aids.
* **37–62** (`permit`) Measures against licences, urgent suspension, appeals, type and production certificates, register.
* **63–79** (`flight`) Airworthiness, noise, equipment, documents, dangerous goods, commander, conduct on board, orders not to fly.
* **80–102** (`control`) Airspace, traffic directions, hovering craft, inspectors, samples, safety trustees.
* **103–117א** (`inquiry`) Accidents and incidents, notices, access, 48 hours before testimony, seized items, first report and interim statements.
* **118–129** (`report`) Draft, comments, recipients, recommendations, privilege, suspected offences, inquiries shared with other states.
* **130–141** (`mixed`) Events with military or police aircraft, 72-hour reports, safety information, recordings.
* **142–143** (`crime`) Each live item of § 142 is tied to the prohibition it punishes. Deleted items are absent. Officers may rebut the presumption.
* **145א–149** (`breach`) Every item has its own value and percentage. Items whose content lies in regulations rest on one open finding about that regulation.
* **144–145, 150, 155** (`amounts`) Basic amount by activity and aircraft mass, repeat within 18 months, daily addition, index.
* **151–162** (`levy`) Notice, arguments, demand, interest, appeal, publication, criminal track. Only the director acts here.
* **163–171** (`general`) Overflight claims, noise, exemptions, regulation powers with their required consents, temporary orders.
* **172–180** (`reach`) Israeli aircraft abroad, foreign and state aircraft, transfer agreements, police and army.
* **181–206** (`changes`) Commencement, old documents and offices, amended laws.

The regulation table in `general` states who must propose, consent or approve. It does not state what regulations say. §§ 182–193 are recorded by their effect and not word for word. § 178(b) is a summary: it groups the sections applied to the police and lists the main consultations.

## Questions for review

1. **§ 153(ג) with §§ 156 and 159.** A company ignores a charge notice delivered on 1 January 2024. When do 30 days for payment and appeal start? The draft treats the notice as a demand after day 60 and allows 30 more days, so interest starts on day 91. Record `levy-process.facts`.
2. **§ 114(ב)(2).** An owner asks for a copy of seized papers and copying would disrupt the inquiry. Do the 90 days of delay run from the seizure or the request? The draft counts from the request. Record `inquiry-seizure.facts`.
3. **§ 13.** A teacher works in a licensed school without a personal school licence. Does the school's licence cover the teacher? The draft says yes when teaching on the school's behalf. Record `crew-drink-school.facts`.
4. **§ 169(א).** The director delegates a power in writing but the notice is not yet in the official gazette. May the employee act? The draft says yes and reports a separate duty to publish. Record `base-offices.facts`.
5. **§ 145(ג).** A person who holds only an instructor's licence errs outside instruction. Is the basic amount 2,000 or 1,000 shekels? The draft gives 1,000 only to one who also holds another crew licence. Record `amounts-base.facts`.

## Measurements

`tools/audit_measurements.py` lists no flags for this law.
