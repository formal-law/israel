# Duty to help a person in danger

This is a language-model reading. No lawyer has reviewed it.

## Source and commencement

The source comparison used Wikisource revision 2934096 and [Sefer HaHukkim 1670, p. 245](https://fs.knesset.gov.il/14/law/14_lsr_211515.PDF). The law passed on 22 June 1998 and was published on 30 June. There is one edition here.

For §6 the publication day is excluded, following Interpretation Law §10(a). July and August account for 62 days, so the 90th full day ends on 28 September. The rules apply from **29 September 1998**. This is a fixed commencement date. No interval depends on dates in the record. Each ordered moment has one YYYYMMDD date, with separate moments for events in order within a day. The model does not resolve the first minute of commencement under Interpretation Law §21.

## What the record supplies

* **Section 1(a).** Give each sudden or gradual event its own time. Identify every resulting danger, its onset, one exposed person and all interests threatened. Use a fresh danger for each further victim, recurrence or phase with different seriousness or immediacy. One event may cause several dangers. For each encounter list every way of helping under consideration, including calling for help where relevant. Assess ability, risk to self and risk to others for the **same** method at that moment. A dangerous physical rescue does not exclude a safe call. A new list replaces the previous assessment until the next update. If no method remains possible, record the failed method or close the opportunity.
* **Sections 1 and 4.** Supply the last moment an individual could respond, or the end of the danger for everyone. Both include that moment. Omission means the opportunity continues. Give a simultaneous end even for a completed one-moment encounter. The rules distinguish conditions at the encounter, outstanding duty after a moment, fulfillment, and failure by the close. A late response cannot undo a missed opportunity. The fine is the prescribed sanction. General criminal responsibility, amount, conviction and sentence are outside this law.
* **Section 1(b).** Record the actor, act, addressed danger and moment. Repeat the act for every danger addressed by one call. Distinguish personal aid, completed notice to a named body, and summoning another person. Ability of the person summoned is assessed at the call for the actual danger. Arrival and success are not required. The deeming rule can recognize aid even where the caller had no duty.
* **Section 2(b).** Identify the actual spender, each expense or payment, date, link to the act and danger, reasonableness and each possible causer. Split a partly reasonable cost. To ask about a sum, supply the recorded amount of each item in a consistent whole unit. A missing amount gives no recorded sum. It does not defeat power over the item. The rule reports grounds for a discretionary order against a causer, including the victim, and excludes self-indemnity. It does not decide the order, apportionment, payment or outstanding balance.

The lists of events, danger links, encounters and methods, responses, other duties, costs and their links are complete. Missing entries in these lists mean absence. Mark uncertain entries explicitly with `משתנה`. Missing judgments on suddenness, seriousness, immediacy, sight, capacity, risk, reasonableness and personal causation remain open. For a live feed alone, record no direct sight, the feed and the disputed assessment of its sufficiency.

## Other law and interpretive limits

**Sections 2(a) and 3.** Supply any separate duty from another law for the helper, victim, danger and moment. This Act gives no discharge from it. Preservation is subject to the extension of [Unjust Enrichment Law §5](../../publications/1979-02-01-0924-0042/files/חוק-עשיית-עושר-ולא-במשפט/text.he.txt). A positive `הרחבת_סעיף_5` identifies the act, helper and protected person. In that law use the same act, helper as actor, victim as beneficiary, date via `יום_המועד`, and the actual protective purpose. Disregard this §1 duty when supplying `חייב_לפעול_כלפי`. Assess any independent duty separately. Good faith, reasonable action, objections, costs, property loss and remedies remain for that law. The records are separate. A negative answer on the extension leaves ordinary §5 available for assessment. Section 5 here assigns implementation to the Minister of Justice.

The statute gives no fixed rescue deadline. A helper can have successive opportunities during one danger. Use a personal end only where the opportunity actually closed. A subsequent qualifying encounter then starts a fresh duty. Fulfillment is reported for the latest duty. A missed earlier opportunity remains a violation. A report during the same opportunity can count before sighting the victim, without retroactively making the report compulsory. The first response fulfills the duty. Simultaneous measures can count together. A later independent act is treated as voluntary, though an ongoing rescue after a call could be read more broadly.

Section 2(b) covers a reasonable preparatory outlay such as hiring rope before reaching the victim when connected to the actual assistance. The model reads “the rescued person” as the person aided, without a separate finding that the rescue succeeded.

## Checks and limits of the evidence

The first blind run at `bffb596` matched 53 of 59 situations, including five unsettled answers. Six questions had no translation. After seeing the answers we changed the rules and tests. The numbered situations now serve as regression checks only.

* Question 7 now leaves the effect of live video open. Questions 18 and 19 originally asked about the general duty where the ring was the only possible method. They now ask whether this particular method is the sole safe means of compliance.
* Question 40 distinguishes discretion from compulsion. Questions 53 and 54 check preservation of another duty and the priority of §2(a). Question 57 tests the stronger point that §4 names no sum at all. Question 59 tests the Health Minister as a minister other than Justice.
* The first independent reading exposed three failures on the engine. `renewed.facts`, `call.facts` and `beforeexpense.facts` check a renewed chance, an earlier police report and a preparatory rental. `risk.facts` checks the additional interpretive choice to reassess an outstanding duty if all methods become unsafe. `renewed_breach.facts` reverses the order of performance and omission.
