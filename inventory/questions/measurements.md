# Can someone else's number change the answer?

An apprentice has been away for 14 days. A filing came on day 16.
In the earlier [apprenticeship](../../tests/il2000305/intervals.facts)
draft, the answer to each of two questions was **no**. Was the
notice timely? Could the employer end the placement on this ground?
Adding only a second apprentice's 15-day absence made both answers
**open**. The test of the notice penalty went from **yes** to **open**.

Both placements had the right people. The first person's absence and
filing dates were unchanged. The second person's record introduced 15
into the list of numbers available to *both* questions. We reproduced
the effect by simply adding 15 to the list. The revised draft keeps the
answers for the first placement and permits a different result for the
second one.

These are working examples on `revision/primary`. Language models prepared
and checked the drafts against the supplied texts. No lawyer has reviewed
them. The comparisons describe the model, with no change of review level
or release.

## What the language can express

In Hereby, an open input leaves each unreported tuple undecided.
Recording 11 for A does not say whether 12 also applies to A.
Conversely, a search for a qualifying value can only see values in
the finite domain. A roster containing only 11 gives a definite negative
answer to “at least 12” even when A has no known value.

We tried four encodings of a single measurement in four small books
each. The question is whether A meets a threshold of 12. The first
book has only 11 available. The second also records B at 12. The
third has only 11 available and no observation. The fourth records
both 11 and 12 for A.

| Treatment of each observation | A has 11 | Also B has 12 | A unmeasured | Conflicting values |
| --- | --- | --- | --- | --- |
| Open input | No | Open | No | Yes |
| Open, at most one | No | No | No | Rejected |
| Closed, at most one, open finding if absent | No | No | Open | Rejected |
| Closed, at most one, coverage limited to measured cases | No | No | Open | Rejected |

Here is the fourth version with B present.

```text
type Key = A, B
type Value = 11, 12
input observed(Key,Value) closed
assume every k:Key (count v:Value (observed(k,v)) <= 1)
define measured(k:Key)
  under Known if some v:Value (observed(k,v))
define meets(k:Key) when measured(k)
  under Standard if some v:Value (observed(k,v) and v >= 12)
yes observed(A,11)
yes observed(B,12)
```

The `when` condition limits coverage of this comparison. Outside
coverage its answer can remain open. Independent requirements should
still be checked. When someone can establish the threshold without
reporting the exact value, replace the definition of `meets` with the
following third version.

```text
input atLeastTwelve(Key) open
define meets(k:Key)
  under Standard if some v:Value (observed(k,v) and v >= 12)
  under Unmeasured if not measured(k) and atLeastTwelve(k)
```

If the same number governs several thresholds, keep them consistent.
A possible reading of 40 cannot at the same time be below 20. A closed
list of exact observations cannot by itself represent partial evidence
such as “any value except 12”. Preserve such evidence explicitly when
the record needs it. Where the record deliberately enumerates every
possible value, an open input may be the right choice.

The choice between a single value and several events requires reading
the provision. A language default of one value per last position would
lose valid records below. These experiments use existing Hereby features.

## What kind of evidence is this?

We followed up the [earlier measurement review](../decisions.md#exact-measurements-and-missing-evidence).
At `6a89ec30d` the original screen returned 22 uses in ten titles, counting
both editions where applicable. We examined all ten. These examples
include related comparisons in the same questions. The screen can
point to a different input from the one that causes the failure.

| Evidence | What the paired cases test |
| --- | --- |
| [Adoption](../../tests/il2000075/residence.facts) | Twelve months for one applicant no longer reopen another's result. Months and years have different units. [Continuous periods](../../tests/il2000075/spells.facts) are individual observations, so two short ones do not make one long one. |
| [Consumer protection](../../tests/il2000237/certificate.facts) | Several certificate dates can matter. One five-year interval cannot borrow another consumer's shorter one. A further undated certificate can leave the result open. [Consent](../../tests/il2000237/consent.facts) concerns the parties, transaction and call. Both editions have cases. |
| [Apprenticeship](../../tests/il2000305/incomplete.facts) | Several forms can be filed for one apprentice. One previous long absence does not extend the current stoppage. A partial list and a complete list with no timely notice have different effects. |
| [Physicians](../../tests/il2000922/transfer.facts) | A cumulative total and an authorization count are separate. [Two notices](../../tests/il2000922/notice.facts) can precede a change. An unmeasured additional notice can matter when the measured one was late. |
| [Purchase tax](../../tests/il2001063/position-benefits.facts) | Keep the annual benefit separate from the largest relevant total over up to four years. [Turnover](../../tests/il2001063/turnover.facts) concerns the dealer and year. A three-million turnover and a three-million-plus-one turnover coexist. The [sparse test](../../tests/il2001063/turnover-unknown.facts) supplies neither. |
| [Land tax](../../tests/il2001072/fortnights-alone.facts) | A day as an arithmetic unit is a constant. A second person's one-day delay cannot be required to compute a fine of 620 for a 28-day delay. Candidate completed fortnight counts still need to be available. |
| [Redevelopment](../../tests/il2001158/filing-alone.facts) | The question asks about filing **by** a deadline. Missing information about month 54 stays open even if the only observation is month 55. The law supplies its checkpoints. |
| [Vehicle services](../../tests/il2006522/REVIEW.md) | No change. The duration of an agreement is distinct from an order's coverage of that length. An order can cover several lengths. Denying coverage at 11 months stayed decisive after adding another agent at 12 months. |
| [Congestion](../../tests/il2165280/intervals.facts) | Compare a 31-minute gap and a 30-minute gap for different vehicles. A 30-day appeal must not supply a different appointment interval. [Missing intervals](../../tests/il2165280/intervals-missing.facts) can still matter. |
| [Minimum corporate tax](../../tests/il2238756/election.facts) | Two targets in one group can differ on their election year. Treat the count separately from the effect on the election. A [missing count](../../tests/il2238756/election-missing.facts) can remain open. |

## A separate test with other units

We widened the search to other units, including pressure, population,
amounts and percentages. We kept the ten earlier titles out. The
[comparison set](rosters.tsv) fixes the possible values we actually
tried. Its input files are the same at `6a89ec30d` and `8bb9c620c`.
The latter includes the replay command.

Each row identifies a record and one sort. Add **one** listed value
at a time to the original generated roster without changing any
fact. The last column gives the original claim numbers affected by
the last value in the row. A dash means no claim changed. Earlier
values in the same row left all claims intact.

```sh
python3 -B tools/audit_measurements.py --all-units il2001060
python3 -B tools/probe_roster.py il2001060 leases.facts כמות 5
python3 -B tools/probe_roster.py il2001060 waiver.facts כמות 51
```

At the comparison revision, adding 5 affected claim 2 in the first
record. Adding 51 affected claim 5 in the second. Five residents in
another building and a different sale of 51 apartments gave the same
effects. The keys joined the right parties, yet a different count
could also hold for the original building or buyer.

The wider screen follows the same simple comparisons with constants
as the age and duration screen. For this exercise we looked for
unsliced records mentioning a flagged input, excluded obvious dates
and times, and looked near literal comparisons in the clause. For
each numeric roster we tried up to four fresh nonnegative values
from the constants and their immediate neighbours, in ascending
order, stopping at the first change. A number may affect a different
condition using the same domain. The trigger alone cannot identify
the faulty input. We read the relevant clauses and tested another
person or object before changing a rule.

There were 128 additions to 53 rosters in 48 records from 31 titles.
Fourteen additions in eleven titles affected 22 claims. The other
114 additions left those contracts unchanged. The sample is selected
and the probes are dependent. These counts describe what we tried.
They do not measure the fraction of erroneous rules.

### The eleven follow-ups

| Regression | Which two findings need to coexist? |
| --- | --- |
| [Fuel excise](../../tests/il2000200/sale-amount.facts) | A fine of 400 can exceed three times one sale's savings of 100. Other sale amounts must not supply a second fine rate. The rate is constant in one record. Missing amounts still require a sufficient candidate range. |
| [Gas](../../tests/il2000213/pressure.facts) | A nonvehicle intake at 249 bar cannot supply a pressure for a commercial vehicle intake at 251. An intake identifies the installation, source and reading. |
| [Factions](../../tests/il2000325/faction-counts.facts) | Two in a group of six and two in seven fall on different sides of the threshold. One unrelated day must not supply a different faction size. |
| [Appeals and assistance](../../tests/il2000607/measurements.facts) | Adding a person's age must not alter the days available to appeal, the basic amount or another person's disability grade. |
| [Schools](../../tests/il2000665/demand.facts) | A school with 89 percent stays below the 90 percent threshold after adding 91 percent for another school. Each is the only official school in its authority in this example. |
| [Fees](../../tests/il2000865/grades.facts) | A person at 34 percent cannot use another applicant's 36 percent. The assessment is fixed within a record. |
| [Coastal distances](../../tests/il2001034/distance.facts) | A second site at 11.999 nautical miles leaves the first at 13 miles. A new survey day can have a different distance. |
| [Buildings and sales](../../tests/il2001060/counts.facts) | One lodging has four permanent residents over 65 and another five. An apartment count concerns a particular sale and buyer. All four editions use these distinctions. |
| [Combat service](../../tests/il2001177/combat.facts) | Another person's 76 percent cannot replace the need for a reasoned decision for someone at 70 percent. Unmeasured bands are mutually consistent. |
| [Bags](../../tests/il2002362/thickness.facts) | A bag at 21 microns does not bring a 19 or 51 micron bag into the single-use band. [Unmeasured thickness](../../tests/il2002362/unknown-thickness.facts) cannot be both below 20 and in that band. |
| [Local appointments](../../tests/il2009636/population.facts) | An authority with 20,001 inhabitants cannot change the population used for another appointment of the same person. Both editions have cases. |

### Replay

At `10b1f9380` the 128 comparisons preserved the original answers.
We also checked that the original questions and expected answers were
still present in the original order. The test compares every claim in
the current contract with and without the additional candidate. An
answer remaining open can have changed its dependencies, so these
replays cannot replace inspection of the missing-evidence cases.

Two [gas](../../tests/il2000213/existing.facts) [records](../../tests/il2000213/special.facts)
now include the second facility at 249. To isolate a roster change we
temporarily omitted that added scenario, retained all original questions
and compared the revised records with and without 249. The full tests
also exercise the second facility. Where a revised record has a new
evidence contract the comparison uses the new facts. A denial of one
possible pressure in the original draft, for instance, now needs a
finding about the commercial source to express the intended example.

These cases are regressions after seeing the original failures. We
also asked independent readers to look for counterexamples beyond the
measurements that first changed an answer. Their follow-ups include
these distinctions at `e9dd0234b`.

* A [further notice](../../tests/il2000922/notice.facts) may be
  undated even though another one is known to have been late.
* A [filing date](../../tests/il2001072/fine-dates.facts) supplied
  for another person allowed two different charges for one delay.
  A record now identifies one date per filing snapshot. With no
  known date, the roster still needs the relevant alternatives.
* [Filing by month 54](../../tests/il2001158/filing-order.facts)
  implies filing by month 66 for the same project and building.
  The reverse inference would be wrong.
* [Reversing two crossings](../../tests/il2165280/shared-gap.facts)
  preserves the physical interval. Other conditions can still give
  different results for the two crossings.
* [Protection against revocation](../../tests/il2238756/election-continuing.facts)
  through year five gives no automatic end date. Year six can involve
  continuation, revocation or missing evidence. We changed an earlier
  test that inferred expiry from the year alone. [Prior revocations](../../tests/il2238756/election-history.facts)
  can affect a later election. Same-year re-election remains unsettled.
* [Two recipients of one opinion](../../tests/il2001063/initiative.facts)
  can have identical fees and confidentiality conditions while only
  one is approached on the provider's initiative.
