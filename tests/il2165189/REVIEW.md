# Subway (Metro) Law, 2021

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Text: [pinned consolidation](https://he.wikisource.org/w/index.php?oldid=3099001), CC BY-SA 4.0. Current first reading only. The two editions have the same text and the same rules.
* [SH 3572](https://olaw.org.il/laws/law-3572.pdf), p. 992 and pp. 1035–1036, §§137–138. Section 137 would have replaced the reference to the Communications Law in the §1 definitions from 28 July 2028.
* [SH 3583](https://olaw.org.il/laws/law-3583.pdf), p. 8, §§1–2. It repealed that instruction from 28 July 2026, so the Communications Law §4(ו) reference stays in both editions. Acts done in reliance on the July text need separate review.
* [Knesset file](https://fs.knesset.gov.il/25/law/25_lsr_14308264.pdf).
* The text has the permanent committee names. Replacements by temporary provision for the 25th Knesset are recorded as events.
* The original enactment is in issue 2933. Earlier wordings and downstream enactments are not reconstructed.
* Section 106(ג)(3) says 21 percent, while §106(ג)(5) refers to “22.5%” in it. The rules use 21 percent, and 20 percent for the relief in §19(א1).

## How to supply records

* The law is in twenty parts under `il2165189.units`. The first line of each facts file names the part it loads. `base` has the §1 definitions, the executing company and office holders.
* Dates are YYYYMMDD. A day count starts on the day after the event, and its last day is still in time. Hours are supplied as numbers only in §§8ז and 81. The 72 hours of §90(א)(3) are counted as three calendar days.
* Closed inputs are registers. A missing appointment, notice, payment or approval means that it did not happen. Open inputs are evidence or judgment, and a missing one leaves the answer open.
* An office, holding, concession or agreement starts with one event and ends with another. The end day is no longer included.
* Record every document that the authority's guidelines require under §72(ד). The clock starts when the last one arrives.
* Money is in shekels in the levy and betterment parts and in millions in the budget part. City coefficients are in hundredths. Sound levels are whole decibels for one work and one building.

## Reading by section

* **1, 4, 110.** NTA is the executing company until the first development agreement with a government company. It does not return when that agreement ends. Building above a station stops being metro work five years after approval that the structure below is finished, and operating it is never metro work.
* **8א–8י, 9–14.** Appointments, quorum, ties, conflicts and terms are tied to the person, seat and meeting.
* **15, 18–27, 104, 106.** Betterment tax follows the plan, parcel and realization. The 23-year period and its extensions are included. Valuation and indexation are external.
* **28–36.** Vesting rates, area thresholds and later release are included. The planning committee's choice of land is external.
* **37–57.** The levy is computed from weighted area, city coefficient, number of planned stations and days of ownership. The income tax payment date, indexation and the days of a partial year are supplied. A changed coefficient may only be one of the three in Schedule 2. The incorporated tax provisions are named but not restated.
* **58–70.** Self-development, extra compensation and the compensation committee are included. Appraisals are external.
* **71–81.** Silence approves only a request for approval, never a coordination request. Under §78 the company may work in the infrastructure body's place after silence with the chair's approval, or with the council's permission. Transfer of the works and immunity under §78(ב)–(ג) follow only from the first route, because both refer to subsection (א).
* **83–89.** Each body's silence has its own effect: deemed consultation, no refusal, or transfer of powers to the council. A supplement that was requested and never delivered keeps the water committee's period open.
* **90.** The danger exception covers business licence orders and urgent fire orders only. Nuisance and cleanliness orders always need prior consent. Planning orders need no consent but must come from the head of the national enforcement unit.
* **91–95.** Bylaws do not bind metro work, except development charges on non-transport buildings above stations and bylaws applied by order. The three fire standards are named. Their content and later versions are external.
* **96–99, 108.** The body that starts first excludes the other. The incorporated Government Companies Law provisions are only identified as applicable.
* **100–103, 105, 107.** The Schedule 1 list can be changed on the management committee's recommendation. Section 107 uses the seven kilometres of §74, without a council extension given for a particular matter under §76(א).
* **85, 109(ב), Schedule 3.** The noise rules start with publication of the §101 criteria. The limit is the highest of the alternatives. Legal maximum levels, background noise and shielding efficiency are measured outside the rules.
* General aims, website details and the rate of the inspector's pay in §78(ה) are left out.

## Questions for review

1. **Schedule 3, §2(א)(2)(ב).** The legal limit at night is 50 dB and a flat has shielding that removes 25 dB. The work measures 80 dB outside. If the shielding is added on top of the 20 dB, the limit is 95 and the noise is lawful. If it replaces the 20 dB, the limit is 75. The draft replaces it. See `noise-shield.facts`.
2. **Schedule 3, §2(ג)(2).** An approved day has noise 35 dB over the limit for five straight hours. The words can mean that 30 dB is an absolute ceiling, or that only an excess above 30 dB is limited to five hours. The draft takes the second reading. See `noise-day.facts`.
3. **§67(ב).** The land authority received NIS 600 million and had paid NIS 200 million in advance in an earlier year. May the advance reduce this year's transfer below NIS 500 million? The draft says no. See `budget-advance.facts`.
4. **§78(ב)–(ג).** The council permits the company to move a pipe after the pipe's owner refused. The work damages the pipe. The draft gives the company no immunity, because the subsection covers only work under subsection (א). `coord-permit.facts` contrasts the two routes.
5. **§38(א).** An owner has a taxable shop of 90 m² and a 20 m² office in a zone that is not yet operating. Does the office count toward the 100 m² threshold? The draft counts it. `levy.facts` counts such an office for one owner.
