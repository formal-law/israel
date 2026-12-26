# חוק עשיית עושר ולא במשפט

[Sefer HaHukkim 924, p. 42](https://fs.knesset.gov.il/9/law/9_lsr_209223.PDF),
[enacted text](../../publications/1979-02-01-0924-0042/files/חוק-עשיית-עושר-ולא-במשפט/text.he.txt).
One edition. We assume commencement on publication, 1 February 1979,
and apply it to receipts and interventions from that day. The Act gives
no transition rule. A negative for a pre-commencement event says only
that this draft supplies no right under this Act. Rights under earlier
law are unresolved. Language models wrote and checked this draft. No
lawyer has reviewed it.

## Reading and records

* **§1(a)–(b).** Identify the recipient, source, item, form of benefit and
  day of each receipt. A fresh receipt needs a fresh ID, even on the same
  day. The parties must differ. Who brought it about makes no difference.
  Either impossibility or unreasonableness of return substitutes value.
  We assume sending cash alone cannot displace a feasible, reasonable
  return. An accepted substitute might instead be a §6 agreement.
  Each payment ID identifies one amount, receipt, payer, payee and day.
  Split allocations across receipts. An expressly allocated advance
  counts when its receipt or expense exists. Earlier unrelated transfers
  do not count. Include every change in the feasibility or reasonableness
  of return in the date list. Full credit discharges the duty on the
  first recorded day when monetary substitution applies, even if the
  payment was earlier. Recovery of the item does not revive the duty.
* **§§2–3.** A finding of no loss or other injustice gives discretion.
  Only a grant releases the affected component. Separate components for
  partial grants. A reasonable expense, undertaking or investment must
  be the recipient's and for obtaining this benefit. Use one expense ID
  through commitment, payment and deduction. A power to deduct leaves
  the balance unchanged until exercised. The amount questions limit
  relief to the outstanding sum and deduction to the expense as well.
  The in-kind credit shows the deduction exercised on a returnable
  item. Exhausting its value leaves no further deduction. We count
  contingent cash against the ceiling only when substitution applies.
  The Act leaves open whether such an advance should reduce an in-kind
  credit and how to implement the credit on an indivisible object.
  Record a released commitment or third-party liability separately.
  The release does not undo an actual outlay or reopen a past deduction.
* **§4.** Record the receipt, debt, payer, debtor, payment day and amount
  given. We read §4 as restricting §1. It supplies no independent cause
  of action here. Only duty to the debtor defeats voluntariness. A
  reasonable ground to oppose even part bars this payment, whether
  voiced or not. The uncontested portion might instead remain recoverable.
  Apply the payment ceiling to value before crediting deductions and
  payments. Deducting expenses before applying the payment ceiling
  could give a larger balance. Requests above the ceiling leave smaller
  claims available. The day of the discharge causing the benefit must
  be no later than the receipt, regardless of the bank posting date.
* **§5(a)–(b).** Record one actor and day per act, and the interests
  protected for each beneficiary. Success is unnecessary. Assess good
  faith and reasonableness of the act, then each claimant's duty to the
  beneficiary. A reasonable connected expense includes an undertaking
  and liability to a distinct third party. Only the actor gets indemnity.
  Property loss caused by the action can justify a discretionary award,
  including for a non-actor whose assets were used. We allow that award
  without a separate outlay. Another reading would require an expense
  first, or assess the duty of the actual actor for the owner's claim.
  A finding on justice and an actual award are different events.
* **§5(c).** Objection or reasonable grounds concerning the action, use
  of assets or level of expenses affect both remedies. Life, bodily
  integrity or health protection for that beneficiary defeats this bar.
  Record distinct interventions separately when different assets or
  expenses serve different purposes or face different objections.
  An objection to the act or use must stand at the intervention.
  Withdrawal by then removes it. Objections to the amount count at
  inquiry because the cost may only emerge later. This reading bars
  both remedies even for objections to the amount alone. It is disputed
  whether those objections may be made later or affect damages at all.
* **§6(a)–(c).** Supply special-law coverage on each relevant day,
  including an order or deduction day. Record a displacing agreement
  at its effective start, then any end by that start date and the first
  day outside coverage. Overlapping periods count independently. Combine
  periods with identical matter, parties and start date. We test current
  coverage after the agreement ends. The Act does not specify the fate
  of rights arising during the agreement. The matters
  are restitution by receipt and each §5 remedy by act and pair. We
  treat an existing judgment as surviving a later agreement absent
  actual satisfaction. Its modification or release needs separate law.
  The State occupies ordinary person roles. Other remedies are preserved
  without calculating recovery under other enactments. For the separate
  duty-to-rescue law's §2(a) extension, match the act, actor, injured
  person and day. Supply the protective purpose, and assess any independent
  duty separately from the rescue duty covered by that extension. There
  is no automatic link between the books.
* **§7.** The repeal concerns §3 of the 1964 bodily injury amelioration
  statute alone. No other book is changed by this result.

## Boundaries

Dates are end-of-day YYYYMMDD. Events on a day can satisfy a condition
on that day. Supply complete event lists, including agreements and
their termination dates, and mark uncertain entries as varying. Missing
open judgments remain undecided. Use one monetary unit. For a missing
valuation, expense amount or award figure, positive amount questions
await an external answer. The finite alternatives admit at most one
positive amount per item, taking the first in numeric order if several
provider answers are true. Supply actual figures for accounting after a
payment or deduction, and for a §4 payment.

One fully reimbursed expense, compensated loss or exercised deduction
cannot be claimed again, including from a different beneficiary or against
a different receipt. Reimbursement can precede the rescue if the expense
already exists, or be an advance tied to a specific future cost. Split
separately settled or allocated parts and record only the amount credited
to each. The rules do not apportion a joint cost, choose among conflicting
allocations on one day, recover excess payments, or decide the effect of
appeals. Reimbursement takes precedence over a same-day deduction of the
same item. On a cash obligation we count payments before deductions made
that day. A separately adjudicated loss or part of an award also needs
its own ID.

## Checks

The first draft at `d690398` matched **57 of 57** independently written
questions, including one undecided, with no skips. The rules changed
after those answers were seen. These cases are now regression tests.
Cases 12–16 use a component for the proposed relief, 17–21 ask about
a particular cost, 22–26 ask about the monetary limit and 27–28 test
the §4 bar alone. In 46 the next day's loss is unrelated, so there is
no causal loss row. The separate amount tests exercise partial relief
and over-limit requests directly. In 17–21 the two grounds for cash
substitution were varied as complements. The control for 18 also tries
both together. In 48 a trolley breaking during a rescue was treated as
caused by it. Mere coincidence in time would leave the power open if
causation is unknown, as tested separately in `encoding_controls.facts`.

The first independent reading found repeat recovery, reimbursement
before the protective act, and missing amounts giving negative answers.
A second reading exposed late objections, duplicated payments, omitted
advances and a missing amount for deductions in kind. The new checks
also cover inconsistent payment dates, settlement of separate parts,
overlapping agreements, releases and a claim exhausted by deduction.
The third reading found a duty that revived when an item reappeared
and inconsistent ceilings for permission and exercise of deductions.
The checks include discharge between transfers and an ineffective
deduction on one receipt followed by a valid deduction on another.
