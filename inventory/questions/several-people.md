# Following three people through one act

Leah reports a matter concerning Ruth to Tal. Tal sends the report
on to Dan. Which person should change places in the formal arguments?
In the [record](../../tests/il2000461/report.facts) the order is
reporter, recipient, subject, inquiry, day. Tal moves from second to
first. Ruth stays third. The two deliveries to Dan have different
effects because his appointment comes between them.

These are draft model comparisons by language models. No lawyer has
checked the readings. They do not raise review levels or change the
released book.

## Which positions to test

1. List the positions in the order of the **called** declaration.
   A question about the first patient can call a test that starts
   with the service provider. The heading, reason and consequence
   can each start with a different person.
2. Ask who can occupy more than one position in this act. Two labels
   can refer to the same person. An owner can receive a report on a
   change in that owner's own consideration.
3. Vary only one connection. Preserve the other participants, action
   and dates. Use a wrong contract for the right client, then the
   right contract for a different client. Compare facts before and
   after an appointment. A person can also hold two jobs at once.
4. Keep the same people and vary what happened. State whether one
   request, claim or deal can contain more than one decision. In an
   aggregate record, specify exactly which decisions it covers. Check
   that a more detailed record uses the same identifying fields.

At `36b22dafa`, the [audit](roles.md) located 136 inputs and 279
definitions with three positions on the person carrier, and two inputs
and eleven definitions with four. We selected inputs with a blank or
one-letter name, at least two calls or four people, a single edition
and a direct test supplying a fact. These ten titles were all first
approximations. Three already appeared in the [two-person
study](directions.md). Authors read the corresponding provisions, the
calls and the records. The [naming pass](https://github.com/formal-law/israel/commit/9270edf00)
preserved parsed structure under scoped renaming. It reduced the
number of short or unnamed declarations in these titles from 653 to
620 out of 659. All 73 selected jobs passed before the changes to
outcomes below.

## What the existing questions could detect

The table uses the lines at `9270edf00`. Each row gives **only the
people** in order. For every listed fact we exchanged each pair of
people once in a temporary copy of the original generated record.
All other values, rosters, answers sought and questions stayed fixed.
The counts show the swaps that broke at least one expected answer
over all actual swaps.

| Title and declaration | People in order | Record and lines | Detected |
| --- | --- | --- | ---: |
| Sports 169 | Approver, person demanding departure, person asked to leave | [Removal 15–16](../../tests/il2000078/removal.facts#L15) | 3/6 |
| Allowances 343 | Requester, proposed payee, child | [Recipient 14](../../tests/il2000302/recipient.facts#L14) | 3/3 |
| Strengthening buildings 191 | Reporter, owner whose consideration changed, recipient | [Reports 14–15](../../tests/il2000415/reports.facts#L14) | 5/5 |
| Social services 70 | Reporter, recipient, subject | [Report 4, 6, 8](../../tests/il2000461/report.facts#L4) | 6/9 |
| Patients 23 | Provider, first patient, second patient | [Emergency 21](../../tests/il2000634/emergency.facts#L21) | 3/3 |
| Dismissal 436 | Contractor, worker, host employer | [Dismissal 5](../../tests/il2001135/dismissal.facts#L5) | 3/3 |
| Severance 50 | Worker, previous employer, new employer | [Contract 8](../../tests/il2001162/contract.facts#L8) | 3/3 |
| Severance 51 | New employer, worker, previous employer | [Contract 9](../../tests/il2001162/contract.facts#L9) | 3/3 |
| Severance 96 | Worker, outgoing contractor, incoming contractor, client | [Contract 12](../../tests/il2001162/contract.facts#L12) | 6/6 |
| Equal opportunities 70 | Worker or applicant, contractor, host employer | [Work 4](../../tests/il2001217/work.facts#L4) | 3/3 |
| Ownership transfer 187 | Sender, previous owner, new owner | [Transfer 12](../../tests/il2001410/transfer.facts#L12) | 3/3 |
| Publication 51 | Claimant, defendant, casualty | [Claims 20–21](../../tests/il2194944/il2194944.facts#L20) | 6/6 |

Of 54 pairs across 17 facts, one used the same person twice.
Of the remaining 53, **47** changed an answer. Every input had at
least one such test. All six ineffective swaps concerned facts which
were insufficient even in their original order. In the first record
the second approver lacked the relevant authority. In the report
example Dan had yet to be appointed. This exercise tests dependency
on a fact. Reversing a fact does not tell us which order implements
the source.

Use absolute field positions in the replay command, including
intervening fields of other types. In the second example the deal
and the change time occupy positions 2 and 4.

```sh
python3 -B tools/probe_roles.py il2001162 contract.facts 12 --positions 2 3
python3 -B tools/probe_roles.py il2000415 reports.facts 15 --positions 3 5
```

## Does the same answer have to apply twice?

**Patients.** One provider makes two age distinctions involving the
same first patient on one request. Medical necessity accounts for
one distinction alone. When the request identified the finding,
there was no assignment giving the two fine results in the
[example](../../tests/il2000634/comparisons.facts). The
[revised inputs](https://github.com/formal-law/israel/commit/fc507ca25)
attach the ground and medical necessity to the provider, both patients
and the request. The record distinguishes a different provider as
well. Nothing in the order alone identifies the disadvantaged person.
Use a new identifier for another decision with all these fields equal.

**Reports to all owners.** The same owner's consideration changes
twice in one deal. At time 4, the reporter informs everyone about
the change at time 3. The aggregate record also cleared the change at
time 2, although detailed reports could distinguish them. [Both
forms now identify the change](https://github.com/formal-law/israel/commit/320d705af).
The [test](../../tests/il2000415/successive.facts) keeps the first
breach until the other report at time 5. A third change with missing
delivery evidence leaves the result open.

**Controls.** The [two contractor transfers](../../tests/il2001162/transfers.facts)
already support opposite outcomes. Only one missing engagement matters
for the second transfer. In contrast the [allowance](../../tests/il2000302/REVIEW.md)
uses a snapshot of one installment. Changing the payee for one month
while retaining last month's recipient requires different snapshots.
The effect of a later request on past payments remains unresolved.
