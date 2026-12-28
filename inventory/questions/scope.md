# Does the evidence belong to this case?

In [two trials](../../tests/il2000870/trials.facts), Dan asks to hear
Gad as a witness in the first trial only. Gad signed the same report
offered in both trials. Neither court requires him to attend.

With only two person fields, *any* value for Dan and Gad's request gave
the same answer in both trials. An engine check with an unknown request
found no assignment producing the required pair of different outcomes.
Naming the two people accurately could never resolve that. The draft now
identifies the trial in both the question and the attendance evidence.

These are provisional comparisons of the supplied Hebrew texts and
executable drafts on `revision/primary`. Language models prepared and
reviewed the material. No lawyer has checked it. These examples do not
raise a review level or change the released lawbook.

## How to test the model

1. Write down exactly what one row identifies. For an authorization,
   identify who grants it, who may act, which act, for whom, for what
   purpose and when. Retain only distinctions supported by the text or
   necessary to represent the evidence.
2. Start with a positive example. Replace one person with a stranger.
   Then keep the people fixed and add a second object, act or proceeding.
   Make the evidence for one different from the other. Ask **both**
   questions in the same record. When each passes separately but no
   combined record can answer both, look for a missing identifier.
3. Follow the result to the controlling question. A test of a defence
   may sensibly be true for anyone outside its scope. A rule that grants a
   right or assigns a duty to a person needs a reason to include them.
   A caller may supply that reason. Check separately whether a standalone
   question makes sense without the caller.
4. Change only the deciding fact from yes to no to unknown where the
   model allows. For an open answer, also check which value produces
   which outcome. The wrong finding can leave a result equally uncertain.
   Distinguish an unknown outcome, an unrepresentable situation and a
   rejected record.
5. Separate a proposed action, permission to take it and evidence that
   it happened. A person's capacity may matter when they sign, when
   they act or when a decision is made. Changing the day of the question
   must not confer a qualification retroactively.
6. Use one key per act where that is the evidence convention. State
   which fields are unique, enforce it when possible, and show how to
   represent a joint event. If different rights must coexist under the
   same key, carry a finer distinction through to the answer.

## Comparisons on the engine

The earlier and revised columns report the behaviour on the linked
examples. Some changes add evidence that could not be entered before.
In those cases the earlier column reports what the old fields could
express. These are focused regressions informed by the failures. They are
not blind measures of correctness.

| Example | Earlier model | Revised model |
| --- | --- | --- |
| [Forests §22](../../tests/il2000870/trials.facts) | One request for a signer and accused crossed trials. | Receipt of the report fails in the first trial and passes in the second. The signer must have held office at signing. A court finding concerns that officer in that trial. |
| [Signs §1 and second §9C](../../tests/il2000245/installation.facts) | Two employees were each chargeable over both signs. | Responsibility attaches to each installation. The active manager still qualifies for both. The installer can be a third person. |
| [Signs, both §9C provisions](../../tests/il2000245/defence.facts) | Proof concerning one offence suppressed another on the same sign. | The proof follows the actor, sign and kind of offence. The supervision presumption also uses the corporation and [field of responsibility](../../tests/il2000245/fields.facts). |
| [Public housing §3A](../../tests/il2000633/residence.facts) | A waiver and a division could trigger the prohibition in an expressly excluded unit. | Both require the same public dwelling. An [allocation](../../tests/il2000633/allocation.facts) is directional even when the underlying [couple facts](../../tests/il2000633/separation-orders.facts) are symmetric. |
| [Public housing §§1 and 3](../../tests/il2000633/residents.facts) | A resident who otherwise qualified failed because the letting did not name her. | Residence is checked separately. A designated public unit can qualify without a lease. A referral alone does not establish actual letting. Duties to a lessee retain their own party checks. |
| [Criminal information §§4, 35 and 39](../../tests/il2078360/helper.facts) | Appointment alone let a helper pass a private printout to the principal and removed the modelled penalty. | A task must cover the disclosure and entry. A private source retains its restriction. An independent source for the same information is tested [separately](../../tests/il2078360/provenance.facts). |
| [Appointments §39](../../tests/il2078360/grants.facts) | Later guidance cured a premature grant automatically. One [old test](../../tests/il2078360/bodies.facts) expected this. | Guidance and approval must precede the grant. A new grant can qualify. On the same day, missing ordering evidence stays open. |
| [Criminal information §§4 and 42](../../tests/il2078360/inspection.facts) | A printout for a person counted as delivery of a later entry on that person. | The delivered entry, recipient, date and channel must match. A printout predating a new case cannot contain it. |
| [Electricity §§2 and 17](../../tests/il2001102/tariffs.facts) | A generator payment and an office cleaner's unrelated bill both triggered supervision. | Only the covered payment triggers a missing-data warning. Check the payer for collections, [payee capacity](../../tests/il2001102/tariff-capacity.facts) and [purpose](../../tests/il2001102/tariff-purpose.facts) for outgoing payments. |
| [Electricity §52](../../tests/il2001102/tariff-evidence.facts) | Missing amounts led to a definite negative on a difference and an associated collection offence. | Keep a missing difference open on that payment. Two suppliers paid on the same day need not have the same result. |
| [Petroleum infrastructure §§12, 29 and 31](../../tests/il2016069/timing.facts) | A transition waiver for entry let a stranger owe a timing reply. | Both editions require actual delivery and a request to the relevant operator. The [handover](../../tests/il2016069/timing-transfer.facts) test uses the request date. A [1,100-day-old notice](../../tests/il2016069/timing-renewal.facts) fails annual coverage. |
| [Trade secrets §6(b)(3)](../../tests/il2001139/recipient.facts) | A secret received by Dan also made Shai pass the intermediate violation test. The final liability question already checked the actor. | Both questions respect the act's actor. Two actors on one act are rejected. |
| [Free zones §35](../../tests/il2000058/vat.facts) | Export of a machine also zero-rated a separate domestic purchase. | The purchase gets the full rate and the export zero in this example, even when the parties recur. A separate export question does not require a known buyer. |
| [Tyre removal §7(b)](../../tests/il2000771/removal-permit.facts) | A permit for an alternative delivery cleared a late landfill transfer and ended the duty. | The same permit must cover the business, person, batch, method, recipient and day. Missing coverage evidence remains open. [Status at grant](../../tests/il2000771/permit-holder.facts) concerns that business on the issue day. The effect of a defective permit can remain open. |
| [Copyright §47](../../tests/il2000641/broadcast.facts) | With both makers on one use, an unlicensed co-maker who authorized the licensed one could escape her own result. | At most one maker per use. A joint broadcast can have two uses. Authorizing the other contribution leaves one's own result intact. Authorization without an identified maker remains expressible. |
| [Civil hearing §§9 and 15](../../tests/il2241319/civil-postponement.facts) | A detainee in a different hearing and even the judge passed the participant test. | A covered participant must belong to the hearing. Consideration of a dependent's welfare can change the parent's result. Actual postponement is still a separate fact. |
| [Adoption §13](../../tests/il2000075/locate.facts) | A birth circumstance barred a search for a person explicitly unrelated to the child. | Both parents can be covered. An additional person may be sought as a possible parent without assuming that parenthood is established. |
| [Local elections §61(b1)](../../tests/il2000529/companions.facts) | A voter's inability alone referred any different companion to the secretary. | A doubt must arise about this proposed pairing. The doubt may concern the voter's own need. Permission to assist is a separate question. |
| [Reconstruction §43(b)(2)](../../tests/il2242357/renewed-offers.facts) | Anyone with no agreement qualified for a renewed offer, including a nonowner. | Require an apartment or plot in that area. Missing evidence of ownership stays open. The agreement check concerns that developer. |

## How the cases were found

The [position audit](../../tools/audit_roles.py) follows the parsed rules.
It does not infer the direction from a relationship's name. On the
released model at `924cd5390`, the worklist for repeated person fields
included these two patterns.

| Pattern | Clauses | Definitions | Titles |
| --- | ---: | ---: | ---: |
| A person is absent on at least one route. | 125 | 98 | 60 |
| A person is mentioned on every route but only under negation on at least one. | 94 | 91 | 76 |

The counts can overlap for different positions or clauses. A route here
is a structural path through conjunctions, alternatives and positive
existentials. Other tests are taken as units. A negated compound counts as
one negated test. The scan does not decide reachability or expand callers.
A positive call can itself ignore one of its arguments. Inspect the body,
coverage condition and calls separately.

```sh
python3 -B tools/audit_roles.py il2000058 il2242357
python3 -B tools/audit_roles.py --json il2000058 il2242357
```

The JSON fields are `omissions` and `negated_only`. Both give clause
lines and one-based positions. A corrected clause may disappear from the
worklist. Keep the distinguishing case with the model.

Six readers divided all 98 definitions in the first group. They saw
short excerpts of flagged clauses and nearby calls. They recommended
11 for a direct probe, nine for further reading and provisionally
accepted 78. We followed the 20 leads to the source and record
conventions, using the engine where a case could distinguish the readings.
Those excerpts included issues already found in earlier readings.
This exercise is triage. The 78 have not been cleared by full review.

| Reason to look more closely | Disposition of those 20 leads |
| --- | --- |
| A missing person mattered in the question or in a caller. | See the examples above for `il2000058`, `il2000075`, `il2000641`, `il2000771`, `il2001139`, `il2016069` and `il2241319`. The joint broadcast requires a change to how a maker's act is identified. |
| A different result depended on collapsing two events into one key. | Keep separate proposed disclosures in `il2000478`, demands in `il2000235`, releases in `il2000851` and custody periods in `keepers`. A single row for two disclosures cannot show that permission was limited to one. |
| Another condition or a documented key supplied the link. | In `il2000479` the family finding already names the victim. In `il2000302` the child-specific outcomes have separate tests. In `il2244226` the fee consequence depends on the paid engagement. In `il2001131` contact is specific to the searcher, although some manner-of-search findings are shared at one place. |
| The branch concerned a different question or a disputed reading. | In `lost`, receipt by the occupier concerns that find. In `il2000199` independent authority does not require the delegating auditor. In `il2000456` the office can owe a duty without a means assessor. In `il2194944` permission can concern the item being published. In `il2000175` the emergency branch omits the operator's medical status. Whether the ordinary physician requirement survives the override remains unresolved. |

The second pattern was checked selectively. In `il2242357` a person
without an agreement could be an unrelated stranger. In `il2000529`
being someone other than the voter could refer a question to the
secretary before there was any doubt. Both are corrected above.
By contrast, in `il2001114` the refusal test itself rules out the
wrong respondent. In `il2000886` the general lien can still be tested
against someone outside the purchase. We found no transfer of a buyer's
protection to another person. The negative test alone would not settle
either issue.

The [follow-up on negative conditions](negative.md) checked more
standalone questions. The general charge in `il2000886` survives,
but its separate priority comparison needed an actual buyer payment.

A [separate sample of corporate officers](officers.md) tests how far the
same approach carries over to other laws, including records in which
one person acts for two companies.

## Decisions that remain open

* [Forests](../../tests/il2000870/REVIEW.md) checks the named accused's
  request. The effect on a co-accused remains unsettled.
* [Public housing](../../tests/il2000633/REVIEW.md) separates joint facts
  from an award in favour of one spouse. The combined §3A(d) query cannot
  identify who proposes to surrender a right or distinguish repeated
  proposals. A lease or lawful occupancy requirement for succession
  merits independent review.
* [Criminal information](../../tests/il2078360/REVIEW.md) provisionally
  permits both directions of communication within a helper's assigned
  function. Reporting back may require independent authority. Two copies
  from the same channel on the same day can remain indistinguishable.
* [Electricity](../../tests/il2001102/REVIEW.md) distinguishes payment for
  an exempt activity from evidence of exempt capacity at payment. An
  activity-based exemption is hard to compare with a continuing status.
  The tender exception's reach is also unsettled.
* [Annual notice](../../tests/il2016069/REVIEW.md) leaves the calendar
  versus rolling-year boundary open, and distinguishes a failure to renew
  from its effects on entry and on a reply.
* [Free zones](../../tests/il2000058/REVIEW.md) still answers a general
  §34 exemption question at goods level. A positive answer there cannot
  say which of several dealings was exempt.
* [Copyright](../../tests/il2000641/REVIEW.md) assumes a person may
  authorize a licensed maker's act. An additional authorizer can have
  different results according to whether the owner or an empowered
  licensee gave permission. The effect on the additional authorizer
  needs review.
* [Civil proceedings](../../tests/il2241319/REVIEW.md) tests the
  individual participant. It does not decide whether the welfare
  safeguard must extend to every participant in the hearing.
