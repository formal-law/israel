# Duty to help a person in danger

This is a language-model reading. No lawyer has reviewed it.

## Source and commencement

The source comparison used Wikisource revision 2934096 and [Sefer HaHukkim 1670, p. 245](https://fs.knesset.gov.il/14/law/14_lsr_211515.PDF). The law passed on 22 June 1998 and was published on 30 June. There is one edition here.

For §6 the publication day is excluded under Interpretation Law §10(a). July and August account for 62 days, so day 90 ends on 28 September. The model uses **29 September 1998** as the fixed commencement date. It does not resolve the first minute under Interpretation Law §21.

## The record

Give each moment one YYYYMMDD date. Order events within a day by their moment numbers. Events, danger links, encounters, possible methods, acts, other duties and costs form complete lists. Missing entries mean absence. Mark uncertain entries with `משתנה`. Judgments on suddenness, seriousness, immediacy, sight, ability, risk, reasonableness and personal causation stay open when missing.

* **Section 1(a).** Give each victim, recurrence or change in seriousness or immediacy a fresh danger ID. One event may cause several dangers. At each assessment list every method under consideration, including calls where relevant. Each list replaces the last. Without a `דרך_עזרה` row, ability and risk entries alone have no effect. Assess ability and both risks for each listed method. Hearing alone is insufficient on this reading. For live video alone, record no direct sight, the feed and the disputed assessment of its sufficiency.
* **Sections 1 and 4.** Sight and safe capacity trigger the duty. Stepping out of sight to telephone does not cancel it. For direct acts assess whether aid materially addressed this danger (`נתן_מענה_ממשי`). Success is unnecessary. Missing materiality stays open. Give the last moment for a timely response, individually or for everyone. It counts, even for a one-moment opportunity. The statute gives no fixed deadline. Omitting an end means an ongoing opportunity, even days later. Vary the end if uncertain.
* **Section 1(b).** Record each act, actor, moment and danger addressed. Repeat the act for all victims covered by one call. Completed notice to a listed body or summoning a capable third person counts regardless of arrival or success. Another caller’s act does not discharge this helper. If a duplicate call could no longer help, assess ability accordingly. “Another person” could mean anyone other than the caller. On the third-person reading a warning to the victim can still be actual personal aid.
* **Section 2(b).** Give each expense or payment, spender, time, act, danger and possible causer. Split partly reasonable items and give each spender a separate item for their share of a bill. Give recorded amounts in whole units for monetary questions. Missing amounts leave the power over the item intact. A reasonable preparatory rental can qualify. The power is discretionary, extends to a victim who caused the danger and excludes self-indemnity. The model assumes no separate finding of rescue success. It leaves orders, apportionment and balances outside scope.

## Interpretation and other law

`חלה_חובת_עזרה` checks trigger conditions before performance. `עדיין_חייב_להושיט_עזרה` asks what remains to be done. `הפר_את_החובה` reports a missed real opportunity. If risk or another rescue intervened before there was time, record no ability. Later action does not erase a prior violation. Section 4 prescribes a fine. Mental state, general defenses, interrupted attempts, amount and sentence are outside this model.

Aid counts throughout the same continuous danger, including a departure and return. A warning before commencement or before a new immediate phase receives no credit for that phase. A continuous-emergency reading might credit it. A report before sighting the victim can discharge the need to act without becoming compulsory retroactively. Section 2 includes connected follow-up acts during the same rescue while safe assistance remains possible. A narrower reading would exclude further help after a call. A new chance after a missed one can qualify separately.

**Safety under §2.** Link each act to its actual method with `אמצעי_הפעולה`. Use separate acts for distinct methods. The last assessment at or before the act supplies the risks. Without a matched method, safety remains open. A dangerous but material rescue can count as aid under §1. Under the narrower reading of §2, the dangerous method was outside the duty even if a safe call was available. The broader reading covers any aid once the safe alternative triggers the duty.

**Sections 2(a) and 3.** Supply separate duties under other laws. This Act gives no discharge from them. Preservation is subject to the extension of [Unjust Enrichment Law §5](../../publications/1979-02-01-0924-0042/files/חוק-עשיית-עושר-ולא-במשפט/text.he.txt). For a positive `הרחבת_סעיף_5`, use the same act, helper as actor, victim as beneficiary, date via `יום_המועד` and actual protective purpose in that separate record. Disregard this §1 duty in `חייב_לפעול_כלפי`. Independent duties and remaining conditions belong to that law. A negative result leaves ordinary §5 available for assessment. Section 5 here designates the Minister of Justice.

## Checks and limits of the evidence

The first blind run at `bffb596` matched 53 of 59 situations, including five unsettled answers. Six questions had no translation. After seeing the answers we changed the rules and tests. The numbered situations now serve as regression checks only, including the method and direct-aid findings supplied for the revised questions.

* Question 7 now leaves the effect of live video open. Questions 18 and 19 originally asked about the general duty where the ring was the only possible method. They now ask whether this particular method is the sole safe means of compliance.
* Question 40 distinguishes discretion from compulsion. Questions 53 and 54 check preservation of another duty and the priority of §2(a). Question 57 tests the stronger point that §4 names no sum at all. Question 59 tests the Health Minister as a minister other than Justice.
* The first independent reading exposed three failures on the engine. `renewed.facts`, `call.facts` and `beforeexpense.facts` check a renewed chance, an earlier police report and a preparatory rental. `risk.facts` checks the additional interpretive choice to reassess an outstanding duty if all methods become unsafe.
* The second reading exposed loss of credit on return, loss of the duty while walking to a phone, and exclusion of treatment after a preliminary call. See `return.facts`, `phone.facts` and `bandage.facts`. The revised reading also covers follow-up aid in `window.facts` and preserves credit in `changes.facts` and `renewed_breach.facts`.
* The second reader expected no fine despite recorded ability before a change of risk or another rescue, and uncertainty on two records with no personal end. Those records assert a real chance and a complete list of ends. `risk_later.facts`, `intervening.facts`, `delay.facts` and `closure.facts` distinguish the alternatives. `warning.facts` checks the third-person reading.
* Two further readings reproduced the risky-rescue result. One disputed it and the other judged it a mismatch. Both exposed the missing link from act to method. `fire.facts`, `swim.facts` and `missing_method.facts` check the narrower reading. `blanket.facts` and `assessment.facts` distinguish a token act and uncertain materiality. `shares.facts` checks allocation by spender. `replacement.facts` and `escalation.facts` capture the full-list convention and the separate-phase reading.
