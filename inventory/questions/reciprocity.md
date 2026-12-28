# What can we reverse?

May Dan and Ruth register with Levy on 1 September 2013? Under §2A of
the Marriage and Divorce (Registration) Ordinance, the earlier draft
answered no in all three cases with Ruth first on the request.

Levy holds the appointment and Dan qualifies. Keep Dan first in the
question. Vary the order on the joint request and the finding on
whether Ruth is Jewish for this purpose.

| Finding for Ruth | Earlier, Dan first | Earlier, Ruth first | Revised, either order |
| --- | --- | --- | --- |
| Positive | yes | no | yes |
| Negative | no | no | no |
| Missing | open | no | open |

An open answer depends on the missing finding.
The [registration record](../../tests/il2000007/joint-request.facts)
also reverses the names in the question. Requests on 1 and 2 September
still give no permission on 3 September.

Language models wrote these provisional readings, rules and tests.
No lawyer has reviewed them. The examples concern drafts
on `revision/primary` through `28fab4035`.

## What does the evidence say?

**Spouse or dependent?** Gal's voting rights put Yael in a conflict at
two [council meetings](../../tests/il2000785/relatives.facts). Under
§§5(f) and 6(a) one spouse entry now bars her participation even
when Gal comes first. At the third meeting Gal still has voting rights.
There is no spouse entry and the bar disappears. Yael also
supports Avi. His interest in a grant counts for her. Her interest
in a licence counts for her alone.

**Whose descendant?** Ruth seeks an order to bring Dan in after he
misses an inquiry about an ordinary debt. The earlier Execution Law draft
barred the order either way. Under the revised §71(b), the family
bar protects Dan as [Ruth's grandson](../../tests/il2000249/kinship.facts).
With Dan as [her grandfather](../../tests/il2000249/july-kinship.facts),
the registrar may issue the order once the waiting period ends.

**Whose authorization?** A court approves the same unpaid friend for
Ruth and Dan in [two small claims](../../tests/il2000140/repeat.facts).
Previously one filing counted for both. Under the revised §63,
the friend can represent only Ruth in the first case. She alone
grants and files a power of attorney. Both grant powers in the
second. Only Dan's is filed, so the friend can represent Dan alone.

**Which marriage?** Ziv and Chen were married for a month in 2010.
They [remarried](../../tests/il2001392/cs04-remarriage.facts) exactly
one year before Ziv died. The earlier pension test counted
from 2010. The revised §28(a)(1) excludes that dissolved marriage.
Chen qualifies as a surviving spouse but fails the three-year test.
Even adding both periods would leave Chen short.

## One finding, two questions

[Marriage](../../tests/il2000639/marriage.facts) can establish Ruth's
priority over a child when David dies. With the same facts and David
listed first, the child used to get priority instead. The revised
question about the couple gives the same answer both ways. The question
about the bereaved person still distinguishes Ruth from David. In the
[household record](../../tests/il2000639/household.facts), keep the
two-year finding with the right couple. The register describes one
assessment. Changes of circumstances require separate records.

An omitted row in a complete register can mean no. With open evidence
there are three possibilities. A single report in either order settles
both questions. A single adverse report also settles both. With neither
report the answers must vary together. In the [executor
example](../../tests/il2000894/spouse-unknown.facts) Gal's position stays
open but agrees in every admissible case with the spouse finding in
reverse order. Switching the person who acts for the estate is a
[different test](../../tests/il2000894/spouses.facts).

The [comparison of four encodings](couples.md) shows why simply testing
both directions of an open input can lose a denial. The draft inputs
change here. When a previous positive finding was conditional on a
variable and the other branch meant denial, put a confirmation on the
variable and an adverse finding on its complement. Leaving the second
branch blank would permit a positive answer even when the variable is
false. If the other branch really means unknown, leave it blank.
Conflicting reports about the same pair in the same context must not
admit a completion.

## Try another person and another event

Four readers revisited ten titles with fresh contrasts. A shared
finding can be right while the answer that uses it is still wrong.

* Dan and Ruth are [co-claimants](../../tests/il2000140/repeat.facts).
  For the permission that concerns the opposing party, distinguishing
  *another* party from Ruth was too weak. It included Dan alongside
  Gal. The record now states which parties oppose each other in the
  case. Fees can also differ by client.
* A [social worker](../../tests/il2000706/renewed-welfare.facts)
  reports an application. A year later the same worker learns of
  possession and finds a danger again. The model recognized the family
  relationship to the new patient. It still allowed the earlier report
  to cover information acquired a year later. Each fresh event now
  matters. One report is assumed to cover everything known about that
  person through that day.
* With [two former spouses](../../tests/il2001392/cs04b-awards.facts),
  separate deductions of 800 and 400 from 4,000 used to give the same
  widow two amounts at once, 3,200 and 3,600. The revised interpretation
  combines the two deductions once, leaving 2,800. This assumes distinct
  effective awards against one base. An [unreported
  rate](../../tests/il2001392/cs04b-missing-rate.facts) prevents a partial
  total. Overlapping awards still need review.
* An applicant in the [adoption record](../../tests/il2000075/distinct.facts)
  could meet an age condition through the possibility of being his own
  spouse. Silence now leaves only a pair of different people open. A
  [monthly transition](../../tests/il2000611/transition.facts) no longer
  needs an express denial about a resident and himself.

## One ranking, three members

The [committee record](../../tests/il2000907/mu04b-chair.facts)
asks who chairs before an appointment. The two longest-serving members
have equal service. In the earlier draft, leaving Ruth's age out made
Dan older by default. Both are now possible chairs. Gal has less
service and cannot win on age. An actual council appointment can still
select Gal.

There is a **remaining counterexample**. In the first part of that
record give Dan two units of service, Ruth one, and omit Gal's service
and all ages. No composition defect or appointment is present. The
draft fixes Dan ahead of Ruth. It allows Ruth ahead of Gal and Gal ahead
of Dan in the very same completion. Nobody chairs. Testing one pair at
a time, even in both directions, misses the cycle.

Two experimental constraints removed the cycle on three members.
A global ordering assumption on an auxiliary table needed 36 Boolean
parameters for a six-member record, over the reference limit of 16,
even for an unrelated question about the committee's composition. A
local test left the composition question alone but needed 30 for the
priority comparison. Both costs also arose with measured service. We
left those constraints out.

Where the evidence gives possible measurements, enter them once.
In [two alternatives](../../tests/il2000907/mu04b-alternatives.facts),
Gal's service is either zero or three. The same choice determines both
comparisons and the result. Dan chairs in one case, Gal in the other.
In an [exact tie](../../tests/il2000907/mu04b-tie.facts) both leaders
remain eligible. These records use the ordinary reference engine.
They leave the counterexample with missing measurements unresolved.

A shared choice of each member's service and age would keep all
comparisons consistent. A shortcut that guesses only the set of
leaders cannot answer arbitrary questions about precedence below the
top. And a single high or low choice for the missing value could lose
a possible middle rank. The language can express correlated alternatives
already. An efficient general treatment of an unmeasured order would
need to preserve the possible rankings, including exact ties.


## When nobody has specified the order

Naming can be an **interface decision**. In four cases the supplied
text distinguishes capacities but earlier calls or records did not
establish which position represented which person. The following
orders are new conventions. Check the underlying evidence before
importing old records. A user of the opposite order may need to
exchange the positions in both evidence and questions.

| Case | Input order and control |
| --- | --- |
| [Quota transfer](../../tests/il2000263/quota-transfer.facts) | Transferor, transferee. A transfer of three units can take the first below a floor or the second above a ceiling. Either can prevent it. A reverse transfer is a different proposal. The external finding still supplies the comparison. |
| [Land transfer](../../tests/il2001035/transfers.facts) | Transferor, transferee. Each body is eligible on either side in the example. An actual transfer in one direction supplies no transfer in the other. The question concerns the exemption for that transaction. |
| [Demand for an item](../../tests/il2001063/demand.facts) | Official making the demand, addressee. The second owes delivery. The first need not physically receive the item. |
| [Complaint](../../tests/il2001171/complaint.facts) | Complainant, addressee, animal. The reply finding keeps that order. The duty question starts with the addressee. An answer to Dan leaves Gal's complaint about the same animal outstanding. |

The first three conventions keep the original formal conditions.
The fourth tries two distinct [role types](roles.md#when-should-the-checker-enforce-the-direction).
Swapping the two local variables in either call gives a type error.
The first eight checks work even before testing the addressee's office.
Two further complaints go to an unappointed veterinarian and the
nonprofit itself. Both triggered obligations until a separate change
required the commissioner on this route. It assumes a complete record of
appointments. Delegation, staff changes and repeated complaints involving
the same parties and animal remain questions.

## How we looked

At `593c9d55a`, we took all 331 declarations with a missing or
one-letter person field and another 155 with possible weak clues
such as an ordinal, a preposition or two general terms for a person.
This selection deliberately favours difficult cases. Some of those
words have a clear meaning in context.

Sixteen readers divided 486 declarations in 149 titles. Their first
classification was 226 interchangeable, 204 directed, 35 unclear and
21 with mixed uses. Eight further readers checked the proposed directed
names. Three proposals were held back. Five readers also followed the
arguments into the surrounding calls. We used 159 of 219 proposed
local names after review. The parse comparisons on names
kept the position, scope and use of each argument fixed. Changes to
conditions and evidence were separate.

The readers identified 57 titles for further work on the conditions or
the evidence. We investigated each, including cases where reversing
one row would violate the instructions for the record. In 44 of those
titles we changed conditions or inputs in this study. Four further
investigations of unspecified positions led to the interface decisions
above. All seven tests of the quota convention passed in each of three
editions. Reversing only the call to the finding broke all seven in
the September edition.

We held back other changes for several reasons.

* A [patient-specific finding](../../tests/il2000981/family.facts)
  can mention a sibling. Reversing the input changes which patient the
  record describes. The person available for contact could also be a
  guardian.
* Some instructions explicitly require reciprocal rows. A comparison
  that drops one of those rows is outside the declared convention. It
  may motivate a simpler interface, but it cannot establish an error in
  the answers for complete records.
* Different benefit rates across a separation and reunion in
  `il2000439` could depend on status at a particular date. The draft
  and the review note disagree about the relevant status. Changing the
  direction of the pair would leave that issue unresolved.

### A shared order and the limit on questions

A further experiment kept one ordering key per person and measurement.
It assumed unique, nonnegative whole numbers on a common scale for
each measurement. For an unknown value, choose a recorded lower
reference value or zero, then a nonnegative offset. With n people,
offsets from zero through n minus one suffice to pack the distinct
missing levels into each gap while preserving ties. Compare all pairs
using those same choices. The keys encode possible orders. They are
not evidence of anybody's actual age.

The three-person trial admitted all thirteen weak orders without
measurements. Dan at two units, Ruth at one and Gal unknown gave
five orders with ages unreported, including both ties. With equal
ages there was no strict intermediate rank between one and two.
Between one and three it was possible. The earlier cycle disappeared.
Completely measured twelve-member records worked. The five existing
chapter contracts also passed in the experiment.

A second reader found a smaller counterexample to adopting it. Give
Dan service 1 and age 55. Use a single disputed finding to give Ruth
and Gal service 1 and age 52 together, or service 2 and age 55 together.
Every measurement is supplied in every alternative. The two members
tie and Dan chairs exactly in the first alternative. The present
chair question uses five parameters. The trial needed seventeen, above
the reference engine's sixteen, even for the direct comparison between
Ruth and Gal. Its internal choices were also exposed as possible
evidence. With six wholly unmeasured members the chair question
required eighteen parameters.

The draft therefore still has the cycle for missing measurements.
Keep the explicit shared alternatives where the record supplies them.
An engine or library proposal should reproduce the feasible orders,
preserve dependencies on shared evidence and keep unrelated queries
and completed records usable. The [existing order checks](https://github.com/formal-law/hereby/blob/41b7ee3/library/quantity/exact.contract)
offer a starting point for comparisons. Completing unknown values
is a separate requirement. This is an experiment by language models
without legal review.
