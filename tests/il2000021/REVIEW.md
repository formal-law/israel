# Water and Sewage Corporations Law, 2001

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

The text is adapted from the consolidated version at https://he.wikisource.org/w/index.php?oldid=3038007 under CC BY-SA 4.0. Editorial notes were removed and the original incorporations restored. It is a consolidated reading, not a reconstruction of every amendment in between. The single unnumbered schedule is at the end and is cited through §6ו. The temporary gas provisions keep their date labels. §§82–98, 148 and 154 are repeal markers.

Gazette pages checked:

* SH 3498, cover and p. 286, §§1–2 and the enactment note: https://fs.knesset.gov.il/25/law/25_lsr_11338829.pdf (official browser extraction L0–23, enacted 9 February 2026, published 10 February 2026). It moved the determining date to 1 January 2027 and the base day of §6ז(ב) to 1 September 2026.
* SH 1802, p. 489, §§141–144: https://olaw.org.il/laws/law-1802.pdf (print image page 37, 31 July 2001, original https://fs.knesset.gov.il/15/law/15_lsr_300397.pdf). The rules for §§141–144 describe those original substitutions only, not the amended laws as they read today.

The publication day of the 2025 budget law, which starts the year in §13יב(ג), is 27 March 2025, as recorded in this repository. For days before 10 February 2026 the earlier determining date was not reconstructed and stays an open finding.

## How to supply records

The rules are split into 18 parts listed in `il2000021.slices.json`. Start a facts file with `# slice il2000021.slices.json PART`. Each part loads the definitions it needs from the others.

* Give every decision, agreement, notice, licence, holding and appointment its own name, and record its dates separately. An approval counts only if the person who gave it held that office on that day.
* An end date is the first day on which the appointment, holding or approval no longer exists. A licence's or permission's "until" date is its last valid day.
* Record regional councils as such. They enter the ownership rules only through `רשות_לעניין_החזקה`, after an order under §151.
* Holdings are in hundredths of a percent, so 10000 is the whole company. The remainder in §63(א1)(3) and the total number of residents are supplied as measurements.
* A number is found only if it is listed. For §130 list the amount asked about and the amount the law names (800000, 1000000, 3500000) under `סוג שקלים`. List each day a rule may produce, such as 1 September 2026 or the forty-fifth day after a notice, under `סוג תאריך`.
* In the parts `conduct`, `reports` and `tariffs`, which work with years or months but do not count days, list the years under `סוג שנה`.
* Fines under the Penal Law, indexed sums and council rules come from outside this law and are recorded as facts.
* Suitability, reasonableness, harm, compliance with the law's purposes and mental state are open findings. Leave one out if nobody has decided it.

## Reading by section

* **§§2–6א.** The first period runs from the first town's start of activity. A later town does not reopen it. A council decision made after three years does not remove the power in §6(א).
* **§§6ב–6ט, 7, schedule.** Each stage has its own clock and its own act. An exemption restarts the clocks when it ends.
* **§§8–13א.** Workers, assets, contracts and claims move separately. Stamp tax relief needs local control. Company tax relief needs full local ownership and applies only to 2011–2022 and 2025–2026.
* **§§13ב–13יג.** Once a separate sewage commissioner serves, that person alone decides sewage company matters. An opinion given on the same day counts as prior. The exclusions in §13יב are grouped by subject. They are applied in the rules for §§6–9, 13א, 13ו, 26, 26א, 28, 54, 112, 116 and 117. For other sections look at `הוראות_אינן_חלות` as well.
* **§§14–21א.** A licence covers one activity of one body. The gas provision includes both 1 June 2023 and 1 June 2028. The earlier draft excluded the last day.
* **§§22–30.** §26 covers a deal only with a town that holds shares, or with a body it controls.
* **§§31–40.** Debt permits disconnection only under approved rules, or under the earlier arrangement until they exist. §40(ג) refers to subsection (א), but the order it describes is in (ב), and it is read so.
* **§§41–53.** Consent, objection and permission are tested for each entry and each owner. §43 names no condition for driving across private land under §42(א)(11), so none is required. Urgent work still needs security approval.
* **§§54–71.** Reports are late on the day after the fixed date. The board is counted by people actually serving. If no resident count is recorded, the limit of eleven directors depends on a separate open finding.
* **§63(a)(4).** Sections 65–66 distinguish meetings, including special meetings. Give each meeting its own identifier, one board and one day. An agenda item or part of a meeting is not a separate meeting. The earlier counts merged meetings on a date. Both thresholds now count meetings missed while serving. The complete absence register treats other serving directors as present. For meetings of the same board on the same day with different absence lists, record `קדמה_באותו_יום` (earlier, later), including all transitive pairs. Identical lists need no order unless another meeting separates them.
  `meeting-order` tests the current run through the inquiry day and `meeting-year` the rolling year ending that day. These day-end checks leave persistence of an unreported duty after attendance resumes unresolved. `meeting-notice` tests majority justification 45 and 46 days after actual notice. Justification affects convening the assembly, leaving the initial count intact. Supply one notice and its response history per director and board.
* **§§72–79.** Unapproved holding is unlawful while it lasts, and votes cast in that time have no effect.
* **§§80–109.** A tariff needs a council decision after hearing the company. The reduced price rule for women aged 62 ends with 2025.
* **§§110–123.** A repair order needs notice, a hearing, an expired repair period and council approval.
* **§§124–137.** Offences need open findings on conduct and mental state. A sanction needs only a reasonable basis. The yearly ceiling of eight million is counted by calendar year of the demands.
* **§§138–157.** The town is released only for services the company has started to provide. The clocks of §153 and §156 are historical.

Not modelled in detail: the content of council rules, the lists of company powers and report contents, interest calculations, and the incorporated provisions of other laws.

## Questions for review

1. **§6א(ב)(4).** A town was ordered to move its services and missed the first deadline. The later text says it is not regarded as violating the order. Does that protect it only until the new deadline of 1 May 2024, or for good? The draft protects it only until that deadline. Record: `transfer_order`.
2. **§6ו(ב).** A company applied for an exemption and the approval came one day after three months. Is it valid? The draft says no. Record: `exemption_cancelled`.
3. **§§43(א)(2), 45(א).** A company gave Ruth fourteen days' notice of a repair in her yard and she objected. May it enter without the commissioner's permission? The draft says yes, because §43(א)(2) asks only for notice. On public land the objection stops it. Record: `repair_notice`.
4. **§63(א)(1א).** The text speaks of a board whose size "exceeds eight or nine". Does the near-equality rule start at eight members or at nine? The draft starts at eight, so three outside directors of eight are too few. Record: `board_eight`.
5. **§130ב(ב), 130ג(ה).** Ruth received more time to answer a sanction notice and had not answered by day forty-five. Did the notice become a payment demand that day? The words say forty-five days without mentioning an extension. The draft says no. Record: `sanction_extension`.
