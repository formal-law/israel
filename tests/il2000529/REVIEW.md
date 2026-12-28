# Local Authorities (Elections) Law, 1965

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* [Pinned text](https://he.wikisource.org/w/index.php?oldid=2992745), CC BY-SA 4.0.
* [Gazette](https://fs.knesset.gov.il/25/law/25_lsr_10912167.pdf), enacted 2026-01-14, published 2026-01-18. SH 3485 pages 226–227 were checked earlier for §§1–6 of the amending law, adoption and end. No linked correction was seen.
* Original [SH 465](https://olaw.org.il/laws/law-0465.pdf), pages 248 and 263–264, checked earlier for adoption and §§98–101.
* §39ב(a): the mirror duplicated the word for "elections" before "regional elections" and kept a residual "that was submitted". Both were removed under the literal substitutions in §2(2) of the amending law.
* Publications between 1965 and 2026 remain historical gaps. The rules read the current text.

## How to supply records

* The rules are split into 15 parts. A record names its part in the first line, for example `# slice il2000529.slices.json vote`. `calendar` and `base` are shared.
* An election is one contest day in one authority. Dates are YYYYMMDD and clock times are HHMM. An event counts from its recorded day. The end date of an office, employment, service or committee membership is the first day without it.
* Most inputs are closed registers: an unlisted appointment, filing, notice, payment or decision did not happen. Evaluations such as good cause, risk of confusion, grounds for a ban and influence on the result are open. If they are not recorded, the answer stays open.
* List every statutory rest day near a tested deadline. A missing rest day gives a deadline that is too early.
* List every committee member, valid vote, linked list and competing list. Majorities, quotas and seat order are counted from them.
* For seats, list the quota, the final divisor and the divisor inside each linked pair as `סוג קולות = …`. The definitions `חסר_מודד` and `חסר_מודד_פנימי` report a missing divisor.
* Rates, percentages and prison terms use the units stated in the comment beside each input.

## Reading by section

* **§§1, 97, 97ג.** "Day N before the election" is the election day minus N. A last day that is a rest day moves to the next working day, for days counted backwards too. The minister's extension covers administrative acts, not petitions or appeals. It adds at most five days and must be decided by day 100.
* **§§3–5א.** The Hebrew-calendar election date is an input. After a change of authority, "after the end of three years" starts after the anniversary day.
* **§§6–8.** Eligibility is tested for each person and date. Under §7א, a candidate convicted after submission who sends neither notice nor request is treated as resigned when the seven days end. A pending request to the chair prevents this until the decision. §8 compares elections held on the same day.
* **§§10–23ד.** The extraction day (47) is a date of reference, so it does not move for a rest day. The register is in force from day 44. Requests by the person, by a council member and by a late applicant have separate last days.
* **§15(a).** In `זכאי_לברר`, give the inquirer first, the person asked about second and the method third. This order is a new author convention. Anyone may ask the Ministry of the Interior whether they or another person appear in the register. Each name is deliberately compared only with itself. The [inquiry checks](inquiry.facts) cover unrelated people in both orders and a person asking about himself. Phone and writing qualify. Other methods fall outside this right. The online route in §15(d) has separate conditions. This is a provisional model reading without lawyer review.
* **§§24–33.** Office holders are tested on the day of the act. The one-hour quorum rule applies only to a meeting called on 24 hours' notice.
* **§§35–45ב.** Double signatures are deducted. A missing affidavit cannot be cured. The 48 hours in §43(א1) are counted as two days. The three days in §45א exclude rest days.
* **§§39א–39ה.** The 2026 wording is applied to lists submitted from 2026-01-18. For earlier lists the rules return an open answer instead of guessing the earlier wording. A decision given late is recorded as late and is not void.
* **§§46–66.** Validity is decided for each envelope and slip. The order of counting is an input when two handwritten slips come from one person.
* **§61(b), (b1).** Use one election day per accompaniment record. For the secretary's role, record whether doubt arose about any condition, including the voter's need for help. Give the voter first and the proposed companion second. An explicit negative leaves no issue to resolve for that pair. Missing evidence leaves the question open for distinct people. Permission and prior help take the companion first. The model does not track the secretary's decision or distinguish repeated proposals for the same pair. `companions.facts` checks both argument orders, the difference between no doubt and missing evidence, an institutional employee and a companion who already helped two other voters.
* **§§67–73א.** Quota, surplus order, linked pairs and lots are computed. A tie that decides a seat is reported until a lot is recorded. The appeal rules are a separate part.
* **§§74–77.** Quiet hours run from 19:00 on the eve to the end of election day. §75 does not say when "elections are taking place" begins, so that is an open input.
* **§§78–84כז.** Soldiers', prisoners', institution, hospital and officials' stations have separate entitlement, identification and committee rules. The rules cover who may vote and which envelopes count. They do not follow each physical step of transport and sealing.
* **§§85–94.** Each offence gives the maximum months and the fine printed in the law. A zero fine means the section names none. Conversion under the Penal Law is external.
* **§§95–101.** Election-day pay also depends on the residence rule in the Knesset Elections Law (§97ב(d)), which is external. §98 amended other laws. Its amendments are not repeated here. Repealed and expired sections are listed as having no effect.

Left to external evidence: Hebrew dates, index-linked deposit amounts, regulations and forms, the Knesset Elections Law provisions applied by reference, the Penal Law, court procedure, and findings of fact by a court.

## Questions for review

1. **§28(a), one hour late.** On the day before the election a committee is called on three hours' notice and less than half attend. The general rule lets any number proceed after one hour. The draft does not apply that rule to a short-notice meeting, so the meeting stays unlawful. Record: `prep.facts`, second situation.
2. **§97, days counted backwards.** The last day for a notice falls on a rest day. The draft lets the authority act on the next working day, closer to the election. Another reading keeps the full period and requires the day before. Record: `acts.facts`, second situation.
3. **§7א, notice without a request.** A candidate gives notice of a final judgment but does not ask for a finding on moral turpitude. The draft treats the candidate as resigned that day. Another reading lets the request follow until the seven days end. Record: `cand.facts`, second situation.
4. **§93(4), "the farther".** A person canvasses 40 metres from the polling room and 24 metres from the outer wall. The draft finds an offence, because the wider protected area applies. Measuring only from the farther point would find none. Record: `crimes.facts`, third situation.
5. **§97ב, who gets the day off.** A voter registered in the town works for an employer elsewhere. The draft gives the day off and, after fourteen continuous days, the pay. A reading tied only to the workplace would not. Record: `misc.facts`, first situation.
