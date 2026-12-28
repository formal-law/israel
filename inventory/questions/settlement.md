# Which obligation did the response satisfy?

A payroll clerk receives two demands about different claimants and
answers only the second. A different clerk sends a complete answer one
day late. Under the earlier draft, neither had missed a deadline.
In the [revised record](../../tests/il2000193/demands.facts), the first
clerk still owes one answer. The second has answered and has also
missed the deadline. A third clerk answers both demands with one timely
submission.

The useful distinction is **what the act covers**. Counting letters
cannot tell these three cases apart. Neither can a test for any reply
from the same person before the day of the question.

These readings of supplied texts and draft rules, including their
tests and review, are by language models. No lawyer has checked them.
They leave review levels and the released book unchanged.

## A test for repeated acts

1. Hold the people fixed. Give them two demands, appointments or
   payments. Use the same date and amount if possible. Vary just
   which one was answered, cancelled or paid. If both records would
   have exactly the same inputs, look at the model before the wording.
2. Ask about each matter separately and then ask whether **any** remain
   open. Identify what the evidence actually covers. One act may cover
   several matters. In a record, enter each link once. Keep evidence
   that the act took place separate from a finding about its purpose.
3. Try an earlier payment, a timely response, a late response and a
   disputed one. Find out when the underlying debt arose. A payment
   made before a reminder may still settle it. Ask separately whether
   a duty has been performed and whether a deadline was met.
4. Read the surrounding paragraphs. A period, licence term or specific
   amount may identify the matter. Use a separate identifier if those
   fields still permit simultaneous obligations with different answers.
   Keep a common result where the text requires only one completed act.

## Same people, different questions

| Revised record | What the earlier model lost | Distinction to preserve |
| --- | --- | --- |
| [Inquiries](../../tests/il2000191/inquiries.facts) and [elections](../../tests/il2000191/certificates.facts) | A duplicate answer or certificate could clear a fresh duty. | Match both people and the inquiry, or the recipient and the election. A disputed delivery can stay open. |
| [Monitoring](../../tests/il2000274/monitoring.facts) | The report for licence A cleared B. Quality cleared quantity. | Match the licence and the specified result. Repeated pending requests for that result can share a reply. |
| [Examinations](../../tests/il2000439/exam.facts) and [a second examination](../../tests/il2000439/repeat-exam.facts) | An old deposit could change whether a new order was due. | Under §37(b) the order is mandatory on the qualifying request. The deposit may condition performance. Benny's order answer changes from no to yes. Clearance remains no. |
| [Successive offices](../../tests/il2000452/successive-offices.facts) | A later resignation from the council ended permission to finish a committee hearing. | Separate the two bodies. A committee exit can still matter. The example leaves different terms of the same office unresolved. |
| [Fiscal years](../../tests/il2000577/finance-years.facts) | Both concessionaires appeared late on day 31. Only one paid the portion for the reported year. | Keep the yearly share in §102A1(f) separate from a full settlement. A fresh filing need not revive a settled debt. |
| [Fees and expenses](../../tests/il2000798/fees.facts) | Payment of a fee cleared an expense. A claim about a paid fee could preserve retention for an unrelated outstanding expense. | Link both payment and filing to each debt. No automatic allocation of partial payments. |
| [Fines](../../tests/il2000883/fine_demands.facts) and [reasons](../../tests/il2000883/reasons.facts) | Payment in March blocked a surcharge in May on the unpaid April fine. A response for one stoppage could clear another. | Track payment, hearing, appeal, stay and refund for the same demand. In the earlier record we treated Ruth's single opportunity to respond as covering both demands. |
| [Vehicle lists](../../tests/il2000933/list-updates.facts) | After the initial list there was no question about periodic updates. | Record a separate finding about timing. One complete list can cover several changes. A fleet change alone supplies no fixed deadline. |
| [Freight](../../tests/il2000950/goods-demands.facts) and [school closures](../../tests/il2000950/national-surrender.facts) | One payment or surrender could clear both obligations. | Track the demand and packages, or licence and notified closure. An interruption by itself does not require surrender. |
| [Charges](../../tests/il2001068/charges.facts), [security](../../tests/il2001068/urgent.facts) and [company demands](../../tests/il2001068/requests.facts) | Payment for one charge, security for an earlier demand or an earlier report could defeat an unrelated ground. | Connect each application, demand, person and finding. Where §115(c) does not repeat the same default requirement, the effect of full payment remains open if the other conditions hold. |
| [Overcharges](../../tests/il2001403/overcharge-reports.facts) | The reporting duty on January 10, 11 and 12 went yes, no, no. | A new discovery of an equal overcharge on the 12th changes the last answer to yes. Exceptions also attach to the payment. |
| [Printouts](../../tests/il2078360/mandates.facts) | A January delivery still counted after revocation, a new entry in March and a fresh mandate in April. | Match the mandate and retain the actual delivery for disclosure history. A change of court alone need not require a new copy. |
| [Unemployment](../../tests/il2143895/unemployment-spells.facts) | A receipt for the first registration could defeat a claim during the second period. Earlier proof could be reused for another day. | Identify the cessation, registration and day claimed. Whether timely registration must precede filing remains a question for review. |

## A family can have one account and several payments

In [the annual example](../../tests/il2000111/family-years.facts),
two charges of 60 exceed the annual limit of 100 by 20. The debt
survives New Year. This year's charges also produce an excess of 20.
The old model could let last year's refund of 20 extinguish this
year's excess. The fund, family account and liability year identify
the balance. Switching the reference spouse leaves that account intact.

[Two instalments](../../tests/il2000111/family-balance.facts) of 7 and
13 reduce the balance from 20 to 13 and then to zero. A fresh collection
on the same request still counts. [A shared child](../../tests/il2000111/family-allocation.facts)
can leave the allocation in doubt. Test alternative allocations without
charging both accounts for the same payment. The ledger has to supply
the actual credits and annual terms. It does not divide a household on
separation or choose an allocation under incomplete evidence.

[Two foreign reimbursements](../../tests/il2000111/foreign.facts) of 100
followed by one transfer also defeated the earlier record. The revised
question follows each receipt and the destination fund. It retains the
assumption of membership at receipt. A change of fund since the service
is a reason to review that assumption.

## How we chose the examples

The screen used the latest drafts at the [earlier checkpoint](https://github.com/formal-law/israel/commit/4fd2b473c).
We looked on a clause line for a negated existence test over a date and
a subsequent call to an input using that date variable. We kept words
suggesting payment, transfer, receipt, disclosure or response. We kept
inputs with person and date fields and no other fields except bodies and
amounts. This is a search for examples. A later call on the line can
belong to another condition. Different vocabulary, several lines or a
link already present in the wrong place can escape the search entirely.

Five readers divided 58 candidates across 38 titles. They initially
judged 26 plausible, proposed 20 for probes and were unsure about 12.
We reread those last 32 against the supplied context in 21 titles.
Fifteen titles changed, including the family account also reviewed
in the [couple study](couples.md). In the fiscal-year example the
original suspicion about §102A1(d) failed. One historical balance
sufficed. The neighbouring paragraph (f) needed a separate year.

Examples deliberately left alone include the following.

* `il2000249`, §7A2. General information about insolvency can answer
  notices from two files for the same debtor. Another notice after
  the communication still matters. In `il2024870`, article 5(2), one
  departure from the same host territory can likewise answer several
  pending confirmations.
* `il2000279`, §§47–50. The contribution refers to one particular
  month's wages. Postponing its due date creates no second contribution.
  In `il2001400`, §20, the record already assumes one qualifying return
  to service.
* `il2000381`, §110. Full particulars for the provider could cover both
  demands. Whether an answer about only one bill qualifies needs review.
  In `il2002322`, §36, payment per session or per day may turn on
  instructions outside the supplied text.

For any further revision, try a joint act and an unrelated act as well
as two separate responses. Where an earlier record collapses the two
events, comparing the old and new answers requires projecting the events
onto the fields the earlier model actually had.
