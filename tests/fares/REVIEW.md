# Public Transport Fares Law, 2016

This first approximation has author checks only. Language models wrote the rules and tests. No lawyer has reviewed them.

[SH 2524, p. 347](https://fs.knesset.gov.il/20/law/20_lsr_320109.pdf). The supplied publication has no separate update or commencement clause. Assume commencement on publication, 20 January 2016.

## Reading and records

- §1. Identify each fare across amendments to the named order. List the fares in force on 1 January 2016 and immediately before each VAT change. Confirm separately whether each price includes VAT under §2 of the VAT Act. The record supplies the external orders and their amendments.
- §2. A fare with a gross baseline requires a joint update by the finance and transport ministers. The duty shown is what remains at the end of each day through 24 January inclusive. A missed deadline is a separate finding. Use units fine enough for 171/200 of the baseline. Give each completed order item an ID, its participants, completion and effective dates, and both gross amounts. Price Control Law compliance and application of that order's rounding mechanism need external findings. A late order needs evidence that it was intended to carry out the reduction. New or restructured fares lacking a comparable baseline need separate analysis.
- §3. Check an actual reduction against the same fare, payment component and operator, using the state agreement in force at commencement. The increase arises on the effective reduction day. Each agreement period and each operator's funding component have distinct IDs. End dates are exclusive.
- §4. Use the agreement in force on the VAT change date, independently of §2. Preserve the immediately preceding gross fare with VAT at its new rate, isolating the tax effect. This gives the target for adjustment. The rules do not check later payments or independent price changes.

List all relevant prices, instruments, agreements, payments and tax transitions, with at most one tax transition per day. Mark uncertain rows as varying. Contractual need, rates and adjustment direction come from the agreements. Rates use basis points. An omitted required rate leaves candidate rates open. The rules identify the duty at the triggering event and do not calculate cash amounts, resolve competing agreements or trace discharge.

At revision `1a55bdb5`, refrigerator safety informed the distinction between completing an act and the resulting condition. Military rescue informed the link between each actor, a particular action and its later effect. Both examples had two clean model readings without legal review.

Author records cover the original price, deadline, operator, agreement, VAT, rounding and rate questions. `fares.facts` checks a stated rate and `late.facts` leaves a missing rate open. `vat.facts` checks a change of agreement and the unchanged gross target. The reader and all three draft records passed, with 38 author questions.

## Questions for review

- §§2–3. Both ministers complete the update on 24 January, effective on 25 January. Is completion timely or must the fare already have fallen? The draft treats completion as timely. An identical order completed on the 25th misses the deadline. In both instances a qualifying cut can trigger §3 on the 25th. A strict reading of the reference to §2 would withhold the increase after a late order. Compare `fares.facts` with `late.facts`. Check what legally completes the update under price control law and whether the deadline conditions subsidy relief. This distinction may recur where a benefit follows a time-limited official act.
