# Military Justice Law

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* [Consolidation 3037785](https://he.wikisource.org/w/index.php?oldid=3037785), CC BY-SA 4.0. Amendments before the two editions here are not replayed separately. LawTypeID 6000, LawID 2140932, binding 64231, issue 8395 p790 (2020-03-18) remains a publication gap.
* [SH 3468 p42 §3](https://fs.knesset.gov.il/25/law/25_lsr_10234828.pdf), passed 10 December and published 14 December 2025, adds §539ב.
* [SH 189 pp229–239](https://olaw.org.il/laws/law-0189.pdf). Original §543(2) supplies §560(2), the repeal of Firearms Law §20א. The old reference to §543 in §562 is preserved. The first schedule is restored from pp231–239, with form blanks as ellipses. The later date and numbering in §563 come from the pinned consolidation.
* Temporary search power, §247: [SH 3035](https://olaw.org.il/laws/law-3035.pdf), [3227](https://olaw.org.il/laws/law-3227.pdf), [3436](https://olaw.org.il/laws/law-3436.pdf), [3553](https://olaw.org.il/laws/law-3553.pdf). The mirror did not index the last change.
* The edition of 14 December 2025 has the temporary power until 30 June 2026. The edition of 20 July 2026 has it from 20 July 2026 to 30 June 2027. From 1 to 19 July 2026 there was none. Everything else is the same in both.

## How to supply records

* Parts share persons, acts and proceedings (`אדם_משותף`, `מעשה_משותף`, `הליך_משותף`). Predicates of each part end in its own suffix.
* Dates are numbers such as 20260315. Give the day of each event (arrest, judgment, notice, objection). The rules count days, months and years themselves. Hours in chapter 6 are counted from the arrest.
* Registers and events are closed: what is not listed did not happen. Findings of degree (reasonableness, danger, special reasons, justice) are open and must be recorded either way. Mark a doubtful event with `משתנה`.
* Amounts in §534 use one unit of money throughout.
* `m07-2025.facts` and `search-2025.facts` belong to the earlier edition, `m07.facts` and `search.facts` to the later one. The other records hold for both.
* Situations headed "Earlier chapter record" are converted from the previous finite records.

## Reading by section

* **§§1–16.** Jurisdiction is asked for a person, act, charge section and day. It lapses 180 days, or one year, after service unless an indictment was filed in time against that person. Days abroad that prevented filing are excluded. An industrial order binds a worker two months after that worker's own notice.
* **§§17–42.** Suspended sentences, their extension and activation use dated offences and convictions. Limitation in §41 begins the day after the anniversary.
* **§§43–133.** The superior is a relation between two persons, not a rank alone. The desertion presumption in §92 follows dated absences.
* **§§134–182.** Objections, stays and limitation of disciplinary proceedings are dated. A direction of the chief advocate and the senior officer's own knowledge start separate periods.
* **§§183–223.** Tenure ends by term, age, consent or removal. One accused at lieutenant colonel or above takes every co-accused to the special court.
* **§§224–243.** Release, warrant and extension hours are cumulative. The holiday timetable in §237ג is computed from the hours to the start and end of the rest.
* **§§244–298.** Officers below major need training and consultation for prison searches. An unsworn statement serves only against its maker.
* **§§299–326.** Publication and taking out a protocol are separate prohibitions.
* **§§327–440.** Appeal periods run from judgment, or from notice for a party who was absent.
* **§§441–512.** Finality is asked on a day, by each route. Mitigation, field-court directions, half-sentence release and six-monthly review depend on it or on their own dates.
* **§§513א–513כח.** Relatives succeed in the statutory order. One who is a suspect in the offence does not block the next. A court order to disclose displaces both the bar and the prosecutor's refusal in §513ז.
* **§§514–541א.** Abuse of rank by a soldier is tried as a military offence. The report in §539ב is due by 31 March after the reported year. Debriefing material stays privileged unless transfer was both allowed and approved.
* **§§542–563.** The commissioner's seven-year term, acting appointments (three months, six at most), vacancies and complaint periods are dated. A late appointment breaches the minister's duty and is not void.
* **Schedules.** Lists are transcribed item by item. The first schedule gives examples of form, not elements of offences.

`charge.facts` joins jurisdiction, the offence and the form of the indictment. `absence.facts` joins jurisdiction, the desertion presumption and the indictment example. `search.facts` joins the search power with the rules on evidence. Medical, civil-service, penal and search-ordinance concepts that this law borrows are inputs.

## Measurement flags

`tools/audit_measurements.py` flags none in either edition. `tools/audit_numbers.py` lists 1861 and 4441. They are codes for sections with a letter (§186א and the withdrawn §444א), not quantities.

## Questions for review

1. **§6 and §11.** A soldier discharged on 8 January 2024 is charged on 9 January 2025 with an offence under §98. Another, a reservist off duty, is charged more than a year after the act. The draft never lets time run for the four excepted sections, and it does count one year from the act for the reservist. `m01-year.facts`.
2. **§41 and §170.** An offence was committed on 1 July 2024. Is it barred on the anniversary or the day after? The draft bars it from the day after. `m02-terms.facts`, `m04-limit.facts`.
3. **§325(א).** A person takes home the protocol of a hearing held in public. The draft requires leave for that, although reporting the same hearing needs none. `m09.facts`.
4. **§442.** A district judgment becomes final when the appeal period ends. Do the thirty days for mitigation start on the last day of that period or on the first day of finality? The draft counts from the last day of the period. `m12-final.facts`.
5. **§472.** A field court has a case pending when the emergency direction is cancelled, or simply expires. The draft voids the undecided trial only on cancellation. `m12-field.facts`.
