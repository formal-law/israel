# Liquefied Petroleum Gas Law, 2020: review notes

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Amendment 2, SH 3356 pp. 234–235 §§1–3: [official PDF](https://fs.knesset.gov.il/25/law/25_lsr_5565179.pdf). Passed 20 January and published 21 January 2025, with no special commencement clause.
* Consolidated text: [Hebrew Wikisource, revision 3007366](https://he.wikisource.org/w/index.php?oldid=3007366), CC BY-SA 4.0, with the schedule X amounts shown there.
* [Original law](https://fs.knesset.gov.il/23/law/23_lsr_592903.pdf) and [rendering](https://olaw.org.il/laws/law-2880.pdf) pp. 172–176, from which §§85–91 were restored.
* [Correction](https://fs.knesset.gov.il/24/law/24_lsr_651238.pdf), PDF index 37 §§1–2, affects §§32, 50, 88 and schedules I and X.
* The interest reform 2192648 took effect on 1 January 2025. Earlier interest wording and the individual indexation notices are not reconstructed.

## How to supply records

* The rules are 18 slices in `il2151346.units`. A `.facts` file names its slice in the first line. Dates are `YYYYMMDD`.
* People, acts, installations, licences, decisions, violations and deferrals each get a name. A renewed licence is a new licence. An installation whose capacity or use changed gets a new name.
* Give each act one actor and date. If an agent actually acts for two suppliers together, enter each supplier against the same act. Record the two engagements separately. A finding that the agent exceeded the terms of an authorization now takes the act and supplier, in that order. Leave disputed compliance open for that supplier.
* Registers of who, what and when are closed, so an unlisted event is read as not having happened. Evaluations are open. A capacity, distance or volume is one closed number, with a separate open finding used only when no number is recorded.
* When testing a renewal request, list the anniversary on which the licence ends. `חסר_יום_תום` reports a missing one. List every number that a rule must return.
* A revocation ground is a closed finding attached to the decision. Mark a disputed one `משתנה`.
* Insurance conditions in §§4, 15 and 29 are findings on the application or contract. The policy itself is tested in the slice `insure`. Keep the two consistent.
* For §33(b), record each finding of equal terms as `באותם_תנאים_כמו_הספק` with the agent's policy, supplier and day being checked, in that order. Compare the terms separately from the policy dates. Include every match on the days in question. Use `משתנה` for a disputed match. Give a new policy name to a change in its amount or deductible.
* The first working day of each quarter is supplied, since holidays are outside the law.
* Number supply periods consecutively from 1 at each installation in the order they began, including starts on the same day. Record the supplier, installation, period number and date for each start and each end. Use the same number for both events. The ordinary dated start and end are derived from these records. If the order of starts is unknown, the record is incomplete for §25(i)(2).
* For each change whose complete documentation a delivery covers, record the sender, recipient, installation, incoming period number, incoming start date and delivery date, in that order. A supplier who returns gets a new number.

## Reading by section

* **1, schedules I–IV.** Permit thresholds are above 10 or 20 tonnes. The storage and carriage exemptions count containers and litres together.
* **2, 3, 9, 14.** A licence must cover the kind of act on its day, and a permit must also cover the installation. An agent relies on the principal's permit. §92(b)(2) delays permit duties to 1 January 2022 where the old law required none.
* **6, 12, 17, 94.** Terms are computed from the grant. A permit lapses with the revoked supplier licence and does not revive under a new one. Old permits without a term need a request by 1 January 2023 and end after 1 July 2023.
* **8, 13, 18, 32.** A decision by the director in office takes effect. Lack of a ground or a hearing is reported separately, because the law does not say that such a decision is void. Pending proceedings do not justify revocation.
* **20(b).** The invoice counts through the fifth day. Closeness to the supply is an open finding.
* **23.** The duty arises on the reporting day for changes in the preceding quarter and stays until a report is made.
* **25.** Five years run through the anniversary. Deferrals are counted in months from each installation's own date. Each is at most four, and completion extensions total at most eight. Only the Fuel Administration director may grant them, from 21 January 2025.
* **25(i)(2), (j).** The draft assumes successive exclusive suppliers and a single incoming supplier per change. A change occurs at the next numbered start when the previous supplier is different and ended that period between its own start and the new start, inclusive. This includes a gap. Whether a gap counts as replacement under the referenced law needs review. A complete delivery counts for the change it identifies even if made in advance.
* In `successors`, Or delivers to Tal, who then gives way to Gal. Or owes no further delivery, and Tal owes one to Gal even if Tal starts and stops on July 1 and Gal starts that day. Reversing the order of Tal and Gal makes Or's delivery to Tal insufficient. In `repeated`, a delivery for the first of two changes from Or to Tal on July 1 leaves the second outstanding. In `changes`, Gal's late delivery for April leaves the June duty outstanding. Only the handover rule uses the period order. Other duties still use calendar dates.
* **27.** Lack of access excuses only the refusal ground.
* **28, 29(6), 32, 34, 50(b)(1)(d), 95.** Section 29(6) limits grants. The draft can still test actual joint conduct. In `joint-agency`, Or's transitional authority leaves Gal's use of the same agent unauthorized, whether Gal acts alone or with Or. In `joint-permit` and `joint-contract`, the agent can rely on Or's permit or contract. Gal's documents cannot substitute because only Or has permission to use the agent.
* `joint-terms` assumes two recorded permissions remain effective in the absence of a prohibition. It leaves the propriety of those grants for separate review. On the first sale only Or breached its terms. On the second, Gal complied and Or's breach remains open. This comparison concerns the conditions in each supplier's own licence.
* **33(b).** In [agent insurance](agent-insurance.facts), an agent moves from Or to Gal. The agent keeps a $5 million policy matching Or and has $8 million cover matching Gal through 31 January. The earlier rule treated the match with Or as sufficient for Gal in February. The draft reads the amount as one of the terms that must match. In February Gal still carries $8 million, so the $5 million policy meets the statutory minimum but fails the comparison. In March Gal changes cover and the continuing policy matches both suppliers. The comparison is a supplied finding. The rules check the minimum and the coverage dates separately.
* **35.** An audit missing a component does not restart the six months. A sample is 1%, at least 10 (or all, if fewer) and never more than 500.
* **42.** Powers follow the office held on the day of the act. Delegation reaches chapter 8 only.
* **50.** Each offence is graded beside its duty. The slice `penal` turns grades into terms and Penal Code paragraphs. Fine amounts are external.
* **52–60.** Without a timely argument the notice becomes a demand when the argument period ends, and 45 more days run for payment.
* **56, 57, schedule XI.** Reductions are percentages of the fixed amount. The continuing and repeated additions are kept in full.
* **69–80.** Army installations are closed to inspectors except filling plants and fuelling stations. An entry delay lasts only while its ground lasts.
* **85–91.** Only the operative effects are given. The amended laws must be read for their present text.
* **Left out.** Schedule VI part B details, most of the tariff in schedule X, and the content of the orders and regulations cited in schedules IX and X. The findings that those orders were breached are inputs.

## Questions for review

1. **§94(c) and §95(a).** The request must not have been rejected “by that date”. A permit request filed in December 2022 is rejected in March 2023. The draft reads the filing deadline, so the permit continues to 1 July. The other reading ends it in March. `renewal.facts` and `transition-agent.facts` use this deadline.
2. **§50(a)(1).** A supplier licensed only to sell also carries gas. The draft treats this as acting without a licence (two years), not as breach of licence terms (18 months). `acts.facts` shows the contrasting treatment of work licences under §50(c)(3).
3. **Schedule XI.** A violation continued for two months and the reduction is 80%. The draft leaves the 10% addition whole. The other reading reduces it too. `amounts.facts` applies the calculation.
4. **§25(b2)(2).** Completion extensions of eight months follow a four-month deferral. The draft allows twelve in total. The other reading counts the first deferral within the eight. `general-deferral.facts` shows it.
5. **§58 and item 19A.** The text still shows NIS 340, the figure enacted in January 2025, although amounts are indexed every January. The draft compares with the printed figure. Which amount applied on the day of the demand? See `amounts.facts`.
