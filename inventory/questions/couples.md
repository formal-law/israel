# When reversing a pair should leave the answer alone

Dan is 60. Ruth is 59. Both live in the same independent apartment.
They are spouses. One consents to entry and the other refuses.
Record the couple once with [Ruth first](../../tests/il2000241/younger-first.facts)
and again with [Dan first](../../tests/il2000241/older-first.facts).
Keep the consents attached to the same people.

In the earlier draft, putting Dan first made Ruth lose resident status.
It changed two more answers about a daily check and Ruth's own consent.
The revised reading accepts either order of the couple entry. The
individuals still decide separately. [Separate units and the age
threshold](../../tests/il2000241/separate-units.facts) still matter.
The model leaves disagreements about actual entry unresolved.

These are provisional readings of supplied texts, records and formal
drafts. Language models prepared the tests and assessed the results.
No lawyer has checked them. These examples leave the public release
and review levels unchanged.

## What does one row assert?

Read the input instructions and the callers first. If a record says
*the two people are spouses*, look up the pair in either order. If it
says *the guarantor qualifies for this exclusion in relation to the
debtor*, the parties have positions. Do not reverse them on the strength
of one word in the input's name. Even an undirected fact can apply at
a particular date or within one file only.

For a complete register a single definition can check both orders.
Use it wherever the same relationship is meant. A condition requiring
two distinct people still needs its own basis.

* [Naturalization and service](../../tests/il2000170/spouses.facts).
  Dan's qualifications support Ruth's application. Ruth's service
  supports the separate question about a grant to Dan. In the earlier
  model a single entry in either order lost one route. It now suffices
  for both. Whether a certificate has actually been issued is separate.
  The condition about the other spouse excludes naming one person twice.
* [Joint debts](../../tests/il2210693/spouses.facts). Dan qualifies in
  the first period and Ruth in the second. The earlier answer depended
  on entry order. A single row now works for both periods. Both must
  owe the debt. Someone named twice cannot use a joint route to avoid
  a personal notice condition. Changes in spouse status still require
  separate records in this snapshot model.

## If an omitted answer is unknown

With an open input, testing `spouse(a,b) or spouse(b,a)` loses a
negative finding when the reverse position is blank. A universal
assumption enforcing agreement can be very expensive. We tried four
approaches on the same 15 existing records in two titles. The table
concerns the original questions after the indicated data conversion.

| Treatment | What we learned |
| --- | --- |
| Require equality of every pair of open cells | Six records exceeded the reference backend's limit of 16 parameters. An unrelated question in one record went from 14 relevant parameters to 24 with the assumption. |
| Complete the record by hand or in a generator | Copy known findings in both directions and give an unreported pair one shared variable. All 15 ran. A raw record could still bypass that convention. |
| Use separate reports for and against, with a third open input for unresolved cases | All 15 ran. An author had to leave that last input empty. Filling it could defeat the purpose of the two reports. |
| Use the two reports and a definition with limited coverage | All 15 and three new records passed on the reference backend. The model enforces the joint answer and has no third input to fill. |

Here is the last pattern in English. Add a period to every occurrence
where the relationship can change. An author enters a positive fact in
one of two complete registers. A no in the original data becomes a
positive entry in the adverse register. The new input names distinguish
those findings from the old directed field.

```text
type Person = A, B, C, D, E
input confirmed(first:Person,second:Person) closed
input excluded(first:Person,second:Person) closed
assume every x:Person (every y:Person (not (confirmed(x,y) and (excluded(x,y) or excluded(y,x)))))
define reported(x:Person,y:Person)
  under "one order" if confirmed(x,y) or excluded(x,y)
define finding(x:Person,y:Person) when reported(x,y)
  under "covered finding" if confirmed(x,y)
define pair(x:Person,y:Person)
  under "either order" if confirmed(x,y) or confirmed(y,x)
  under "missing" if not reported(x,y) and not reported(y,x) and (finding(x,y) or finding(y,x))
yes confirmed(A,B)
yes excluded(A,C)
```

With neither report present, the two uncovered calls supply unresolved
answers. The joint definition uses the same disjunction in both orders.
The answers to `pair(A,D)` and `pair(D,A)` can both be yes or both be
no. They cannot differ in one admissible record. A different pair can
still have a different answer. Ask the joint question. The intermediate
finding is explicitly limited to a single order. The Israeli drafts
test the closed evidence directly before consulting unresolved answers.
That distinction also matters to the cost of the reference calculation.

* [Shared receiver](../../tests/il2000611/couple.facts). The answer
  is positive in April and May, negative in June and July, and open
  in August. In the [earlier example](../../tests/il2000611/transition.facts),
  Dan's entitlement can support Gal's home exemption. Gal does not
  acquire personal eligibility. The month, shared residence and
  presence of a receiver still have to match.
* [Service and employment](../../tests/il2000302/pair.facts). One
  record asks about Dana's family route and dismissal because of
  Ron's service. The earlier pair gave yes and open, then open and
  yes when reversed. Both now pass either way. [Separate
  controls](../../tests/il2000302/findings.facts) exercise negative
  evidence, common uncertainty, dependency and co-parentage.

For both titles we also reversed a positive report, tried conflicting
reports in the same and opposite orders, and tried an unmigrated negative
entry. The reversals passed, the conflicts were inconsistent, and the old
input name was rejected as evidence. See the record instructions in
[il2000611](../../tests/il2000611/REVIEW.md) and
[il2000302](../../tests/il2000302/REVIEW.md). A direct authoring aid
for unordered pairs would need to give the same answer even for a
handwritten record, preserve all other keys and distinguish unknown from
false. Changing the language for every repeated sort would also reverse
ordinary acts such as sending a demand.

## How we challenged the rule

At `4fd2b473c` we took the 49 latest inputs with repeated person fields
named exactly `בן_זוג` or `בני_זוג`. Six readers divided the excerpts,
including callers, selected facts and review notes. They classified
18 as already neutral, 21 as ordered, nine for specific tests and one
as unclear. These are initial judgments. A second reading followed
the ten proposed or unclear cases. Five titles changed in this study.

The [single-fact probe](directions.md) found 92 fixed entries. Four
were in sliced records, 22 already had the reverse present and three
named the same person twice. That left 63 possible changes in 30
titles. Reversing just that row changed at least one contracted answer
in 27 trials and none in 35. The last, `il2000611/transition.facts`
line 8, needed 17 parameters on the earlier draft after reversal.
The experimental diagram backend verified the original and replayed
the counterexample to case 3. Both directions now pass that record
on the reference backend. One changed answer is enough to justify
reading a case. It does not tell us which convention is right.

* In `il2000569` the record instructions specify directed family
  links. In `il2000662` the reader must supply the relative first,
  then the deceased. In `il2230332` a file identifies one applicant.
  An unchecked disjunction could erase an explicit negative.
* In `il2000789` the snapshot and the length of separation serve
  different purposes. In a focused comparison, eleven versus twelve
  months apart changed the share while the other finding stayed fixed.
  If divorce intervenes, whether status at the earlier event should
  persist remains open. Automatically mirroring a row would settle
  neither the relevant date nor the holding period.
* In `il2000111` the group test already searches the possible reference
  adults. Adding the reverse lookup alone can double a refund obligation.
  The [annual account](settlement.md#a-family-can-have-one-account-and-several-payments)
  records the fund, liability year and remaining balance.
