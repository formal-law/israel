# Suspension of a public employee during criminal proceedings

Language-model draft and tests. No lawyer has checked them.

Sources are the [consolidated text](https://he.wikisource.org/w/index.php?oldid=2934427) (CC BY-SA 4.0), the [original enactment including §6](https://fs.knesset.gov.il/20/law/20_lsr_504226.pdf) (26 July 2018, SH 2744 p. 905), and [Penal Law amendment 152](https://fs.knesset.gov.il/25/law/25_lsr_6235343.pdf) §§21, 24 (enacted 31 March, published 3 April 2025, SH 3407 p. 528). §7 starts the Act on 26 January 2019. I apply the cap to continuing suspensions then, counting from the actual start. There is no explicit transition for that situation.

## Interpretation and open points

Give each spell of employment, suspension, investigation, offence, filing, period, ruling, notice and right its own identity. Closed lists are exhaustive. Vary uncertain entries explicitly. Omitted open findings wait for evidence. Dates are YYYYMMDD, evaluated at day's end. Return dates are exclusive.

- §§1, 3. Use one spell per workplace with stable employer and discipline status. The external classifications need evidence. Applicable collective arrangements count alongside collective agreements.
- §2(a). Check the suspension's source and causal investigation against this worker. Include the first suspended day. Only the affected employer can apply. Each requested period has its own six-month cap and reasonableness finding. Nature, gravity and circumstances are illustrative factors. Record operative orders separately. The model does not decide whether a defective order is void.
- §2(b). Give the investigation's suspicions at filing, applying external transitional classifications under amendment §24. Bare Penal Code §347 is listed only before 3 April 2025. I apply the listed route to mixed allegations until decision. Case 45 could instead impose the shorter period. A wage ruling or interim direction alone leaves the merits pending.
- A filing can occur during provisional continuation. Supply same-day filing order explicitly. Duplicate ordinary filings do not reset the 45 days. Count them after the base period or the connected span of terms in the order being renewed. An early lapse prevents revival on the original return date. Separate overlapping orders and the immediate consequences of early lapse remain open.
- §2(c), (e). The court hearing the application can regulate suspension pay through decision day. I read the specific override as permitting a reduction by express order, though §4 might protect a guaranteed floor (71). Compare percentages of the same full wage. All regional labour court decisions under §2 are appealable as of right. Appeal deadlines lie elsewhere.
- §2(d). Give workplace representation or evidence of its absence. Only the first choice requires writing and the representative channel. Delivery of a change to the employer triggers prompt filing. Specify order for same-day delivery and filing. I read a fresh valid election against filing as superseding an outstanding demand, which could also be read as irrevocable. Consensual continuation ends on delivery. After the ordinary period, I count an ensuing nonlisted extension from filing. Protection in the gap is uncertain.
- §§4–6. Supply existing rights by source, employment and date. Test external information authority per demand and purpose. This Act supplies no independent grant. The three-month substitution affects both salary and its possible increase in Discipline Law §49(a), independently of §3. Calculating pay belongs to that law.

## Checks

The first comparison at `8d5812f3` had 72 matches, zero differences, two disputed readings and four skips among 78 situations. After seeing the answers I added the declined-action and unresolved-outcome questions (24, 25, 52) and the amendment boundary (76). I separated interim directions from approvals (31), recorded filing order (46–47), tested specific wage conflicts (49–50, 71) and encoded immediate feasibility (62). Case 42 shares one unknown across the possible listed classifications to stay within the engine's enumeration limit.

Independent examples exposed errors on filing during provisional continuation and successive periods within one order. Both and the disputed repeat election have controls. The original questions and answers are unchanged. The updated cases are regression tests only.
