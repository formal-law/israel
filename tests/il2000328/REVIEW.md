# Tuition Loans Law

Language models wrote and reviewed this draft. No lawyer has checked it.

[Gazette 1892, p. 386](https://fs.knesset.gov.il/16/law/16_lsr_299931.pdf), §§15 and 109, removes §1 institution category (4) from 1 June 2003. The sole edition here includes that deletion. See also [Wikisource](https://he.wikisource.org/w/index.php?oldid=2935564) (CC BY-SA 4.0). Section 8 starts the Act on 1 October 2003 inclusive.

## Checks

At the first independent comparison (48304c50), 56 of 61 cases matched and none differed. Case 46 was disputed. Cases 14, 19, 38 and 47 were skipped. Only comments distinguished the order of procedural steps in 39–40.

After seeing the answers the author added the four missing records, dated procedures and Council positions, payment and degree-completion evidence. Case 19 asks whether every completion yields the full amount. Cases 52 and 60 now test specific proposals. The original questions and answers are unchanged. Subsequent results are regression tests.

The author reproduced seven discrepancies in the first reading's 43 queries. The draft now rejects impossible amounts and durations despite missing data or conflicting orders (`bounds-*`) and checks the joint annual limit (`annual`). The second reading led to tests for lost transfer balances, missing concurrent assessments, duplicate aid deductions, suspension units and conflicting grants (`transfer*`, `missing-assessment`, `shared-*`, `balance`, `installments`, `suspension`, `priority*`).

## Assumptions and limits

* §§1, 2(a). Identify each annual registration by person, degree, institution and academic year. External statutes supply the Area, Council and recognition routes. Section 28A recognition of a degree the school awards qualifies the school. For disputed case 14 any actual study in Israel or the Area in the year suffices. Another reading requires the entire year there. Give a location summary or complete dated list through the inquiry.
* §3. Compare the one-based stage to the shorter customary duration, last unit included. In disputed case 38 the draft excludes completed years of formal suspension. A continuous-period reading includes them. Enter elapsed units since entry, including the suspension. A year is one unit by default. For semesters set `יחידות_משך_בשנה` to 2. Other breaks and transfers need a supplied stage. A valid special period replaces both limits. Conflicting orders leave a choice among their lengths.
* §4. Preserve the degree identity on transfer. The earliest unannulled grant commits the student. A later conflicting grant does not disqualify that degree. Simultaneous first grants leave priority open. Before a grant the two degrees are alternatives. The text does not resolve priority, errors or unused rights. Disputed case 46 takes first degree to mean bachelor's level. A chronological reading would exclude a previous privately funded graduate.
* §2. The lower tuition figure caps the external gross assessment. An excessive assessment requires correction. Deduct tuition entitlements once even before payment. Deducting from the personal fee before comparison could give a higher ceiling. The Collective Agreements Law supplies agreement and extension-order classifications. An arrangement needs writing.
* Give all components of one joint annual assessment together, including zeros. A single shared aid identity needs a total and the share for each registration. Without a split individual amounts may remain open while the yearly arithmetic is known. Use distinct identities across people and years. Check personal tuition limits separately from the aggregate.
* Link each dated grant to the registration with gross allocation and net principal. The annual cap counts the larger of prior allocations and the current assessment per registration, retaining prior allocations on transfer. Legal annulment stops the grant counting. Repayment does not restore room. `זכאי_לסכום` tests total registration entitlement and `נותר_לקבל` tests the positive balance after advances.
* §§2, 3(b), 5–7. Identify each version, subject, adoption, delayed start and first inactive day. Supply procedural findings at adoption or dated consent and consultation histories. Either order works. Same-day steps precede adoption and withdrawal prevails. Later approval requires fresh adoption. Early exercise before §8 needs external authority. Sections 2(b) and 7 are read jointly for both ministers. Section 2(a) permits extra factors. Section 6(b) differentiation requires regulations. Criteria require the same consent and approval at adoption. Their form if separate, later lapse and severability are unclear. Enter severable terms separately.

List all relevant grants, aid, targeted orders and enactments. Vary uncertain rows and update snapshots on every inquiry. Only a complete register establishes a missing measure. Unresolved numeric questions need not share a single missing value. The engine limits queries to 16 reachable unknowns.
