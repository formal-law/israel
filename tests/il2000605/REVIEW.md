# Orphans of family violence

Language models wrote the rules and tests. No lawyer has reviewed them.

[Consolidated text, CC BY-SA 4.0](https://he.wikisource.org/w/index.php?oldid=2934363)
and [Amendment 3, sections 85 and 110 of the 2021 Economic Plan Law](https://fs.knesset.gov.il/24/law/24_lsr_611801.pdf).
The amendment was adopted on 4 November 2021 and published on 18 November. The repository has one edition.
Section 85 supplies the immediately preceding 75% wording. No earlier amendments were reconstructed.

## Record

Give each receipt, decision, extension, filing, appeal, expense, transfer and reimbursement its own ID.
Use one determination per death and alleged act, one payment line per child, parent and benefit period,
and one transfer time per bank remittance. A demand can cover several expenses.
Keep each ID's participants and instant consistent. Only some uniqueness constraints are checked.
Closed tables list all events, family links, official roles and attributions relevant to the questions.
Use varying rows for disputed occurrences. Open findings await evidence.

Order events as YYYYMMDDnn with two digits for sequence within a day.
Include the YYYYMMDD calendar dates of all such instants, years 1901 through 2099.
Use YYYYMMDD for the day covered by the benefit, with a calendar entry in each benefit year.
Different days in one month can have different eligibility. A monthly payment covers the same
award across those days. Do not add the monthly rates for several days of the same month.
Ask about it as of a separate instant. Use one common integer money unit fine enough for exact shares.
Rates use parts per 10,000. Ask about candidate amounts directly. A missing amount or table row
can leave an amount question open. No inference of a zero award from an empty list of matches.

## Readings and limits

* **1, 2, 10.** The Act commenced on 1 September 1995. Include deaths from 1 March 1994,
  with no benefit for an earlier period than commencement or death. Supply parentage and National
  Insurance residence at death, every sibling, and the child's status under sections 1 and 238
  of the consolidated National Insurance Law 1995 for each period. The Institute has that law's meaning.
  The deciding official's finding concerns reasonable grounds for the same death by a spouse due to
  a felony. No conviction or actual commission need be separately proved here. On a negative ruling
  also record which issues the official decided. Parentage at death is an input.
  Later births, posthumous recognition and entitlement for a partial month need outside law.
  A query for a day before death excludes that day even in the month of death.
* **2, 5, 7.** Distinguish the State Attorney ground alone from overall entitlement.
  The latter treats a positive labour court finding as a substitute in light of the appeal
  and filing provisions. On a narrower reading the judicial finding satisfies section 7 alone.
  Both are available separately. A positive finding can establish a past eligible period as
  assessed after that finding. It cannot validate a filing before it. Give successive filings
  different instants, even on the same day. The claimant may represent another person.
  Identify which appeal a regional court ruled on. A contrary decision on the merits
  displaces the challenged determination from judgment. A later decision by that court in
  a different matter does not. The link stays open if missing. The rules take a judgment
  given on the merits as operative even if the appeal's formal compliance is uncertain.
  Record other cancellations explicitly. Scope for back payments, finality
  and any preserved awards after reversal depend on outside law.
* **3.** Give the external average wage under section 2 in force on the death date and
  the aggregate section 132(6) rate for the representative day and qualifying child count.
  Where those data are incomplete, an externally stipulated aggregate under section 132(6)
  may be given for the same parent, period and qualifying count. The complete wage and rate
  calculation takes priority.
  Use 75% of that wage through 31 December 2021 and the full wage from 1 January 2022,
  regardless of decision or payment date. Count eligible siblings for the same parent and period
  and divide equally. Rounding, transitional weeks or partial months, multiple-parent offsets,
  and the substantive adjustments required by sections 141–143, 392, 396, 397 and Chapter XIV
  are outside this text. The rules identify each provision incorporated with necessary changes.
* **4.** The State Attorney or a valid appointee decides. List the capacity at each relevant
  instant for this parent. The receiving official bears the individual duty on a pending
  request. A new request needs its own answer, even if a sibling already obtained a finding.
  Reassignment is outside the model. Link even a negative answer to its request. A late answer ends
  the outstanding duty and preserves the breach. The ordinary month ends inclusively on the
  corresponding date or the final day of a shorter month. The reading requires both an extension
  decision and special reasons recorded within the time then remaining, including a valid
  earlier extension. The text sets no express recording deadline. Later recording could
  suffice on another reading. No limit to one extension is inferred. Cancellation alone
  does not impose a new duty. For a remittal requiring a new decision, record a fresh receipt
  if such a receipt occurred. The Act supplies no remittal procedure or new clock.
  Supply any extended last day. Otherwise a valid extension leaves lateness after the month open.
* **5, 6.** Appeals of positive and negative State Attorney decisions go to a regional labour
  court as defined in the Labour Courts Law 1969. Count from each appellant's first actual knowledge
  of notice. Allow filing on awareness through day 30 inclusive. Written form and attached reasons
  concern that filing. The model requires a recorded knowledge event and leaves holiday adjustments,
  standing and other procedural cures outside. Exclusive jurisdiction covers benefit suits and
  recovery suits alleging mistake or illegality in a particular benefit payment. Identify
  both pleaded grounds separately from the findings on their merits. A bare repayment
  request leaves the ground uncertain. A literal reading might require the actual error
  or illegality to be established. Jurisdiction supplies no conclusion about success or an order to repay.
* **8.** Treasury funding passes through the Institute for each qualifying child.
  Record the actual payee separately. The Act does not name a collecting representative.
  Supply credits applied to each particular award. The balance describes the statutory amount
  remaining before outside procedural restrictions. It does not determine immediate
  enforceability or assume a claim has been filed. Treasury reimbursement requires an Institute
  demand covering a cost already incurred by it. Enter only transfers credited to the expense.
  They include any advance so allocated once the cost has been incurred. A direct expense is covered in full. For administration,
  supply the attributable fraction, including an explicit zero where appropriate. A demand covers its
  whole named line. Repeating it leaves prior credits intact. Split mixed or partial expense lines.
  A single bank remittance covering several expenses has a single total. Give the amount
  allocated per expense, or list all candidate allocations in the credit domain, including
  possible partial amounts. An omitted allocation can be zero. The allocations must add to
  the transfer. A domain too small can exclude real alternatives. Keep the set of open
  allocations small or supply the breakdown. The engine limits simultaneous unknowns.
* **9.** The Labour and Welfare Minister is responsible for implementation and may issue
  implementing regulations. The proposed provision's connection to implementation is an open finding.

## Author's checks

The own-*.facts records exercise commencement, the 18-month boundary, the two wage bases,
sibling shares and credits, official authority, same-day filing order, separate requests,
month ends, extension evidence, appeal form, day 30, jurisdiction and Treasury payments.
In own-pay, the third instant leaves 200 for the first child. At the fourth instant
the same child's two credits exhaust its 400 while the second child's 400 remains due.
In own-basics, the first affirmative finding on commencement day supports the judicial
ground only. These are regression checks written by the drafter.

## Independent comparison and subsequent repairs

Against the first rules (SHA-256 prefix 4bcce20a), 66 answers matched, none differed,
case 34 was disputed, and 37, 45, 50 and 61 could not be expressed. The two readings for 34
are above. All revisions after disclosure and all reruns are regression tests.

* A separate encoding review found proxy questions in 46 and 48. Cases 45–48 now supply
  the stipulated totals. Case 45 asks the Institute's exact liability for both children.
  Case 46 asks about the whole 8,000 for the sole filer. Cases 47 and 48 ask the duty to
  group the two child-parent relationships. The own-groups records check 4,000 for each
  qualifying sibling, 6,000 for a sole qualifier, and 6,000 per unrelated family.
  Cases 37, 50 and 61 now distinguish permission to hear a suit, unchanged application
  and compulsory rulemaking. Cases 54, 55 and 57 use one demand for both expense lines.
* Other differences in the encoding sample concern facts the Act gives no separate role.
  Cases 5–6 omit the spouse's residence. Case 12 records the absence of a causal felony.
  Case 14 omits weak evidence and the absence of prosecution. Case 15 uses receipt,
  omitting dispatch. Case 58 has no incurred expense and omits the projected date and amount.
* The first independent reading exposed a child dying before the parent on the same day,
  a credit before the period's representative date and double-counting a bank remittance.
  Each failed on the initial draft. The rules now require survival at the parent's death,
  recognize settlement credited to this period by the assessment instant, and conserve
  the transfer total across expense lines. The individual duty for a living person without
  any request also failed and is now tied to an outstanding request. See own-death,
  own-advance, own-transfer, own-allocated and own-duty for paired controls.

* A further reading of e667fe57 produced 19 differences in 51 questions, reproduced before
  revision. The own-renewal pair tests a second extension on either side of expiry.
  Cases 38–40 now supply the pleaded grounds. The own-pleading and own-merits records
  separate jurisdiction from success. The reversal, link and unrelated records distinguish
  an appellate judgment from an unconnected ruling. Additional controls check the actual
  recipient of a request, an allocated Treasury advance and credits across days of one month.
  The remaining differences concern the readings above on late recording, remittal,
  repeat requests, the death month and claim procedure. The pre-2022 rate follows section 85.

After disclosure all 71 situations run. The 70 determinate or unsettled expectations match
and the chosen reading for 34 is affirmative. All 171 additional checks across 35 author and
repair records are regression tests. No independent clean reading is claimed here.
