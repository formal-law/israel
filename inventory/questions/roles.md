# Who did what to whom?

A receipt often travels back from the addressee to the sender. A rule that
uses the same two people in both calls can get this wrong while passing
every test in which only one person appears. Identify each position in the
model before writing a sentence about the result.

These are provisional readings and experiments by language models. No
lawyer has checked them. The examples concern the drafts on
`revision/primary`. They do not change the released lawbook or the review
level of any title.

## How to review a pair

1. Read the passage, input contract, every relevant call, and at least
   one record. Write the direction of each act in words. A field can
   identify the candidate for office, without saying that person holds
   it. The identity of a person and the capacity in which they act are
   separate questions.
2. Give each directed position a name in the input and the definition.
   Name a witness where it joins the two. Keep one binder for one person
   across the join. Check each independent scope separately. Keep the
   declared order, even if another relation uses the opposite one.
3. Trace each route to the conclusion. A field missing on one route can
   be intentional. Inspect the caller, coverage condition and any link
   through an event or file. Verify who owes the duty and whether this is
   a past act, a proposal or a right still waiting to be exercised.
4. Use two different people in a record where just one direction holds.
   Swap the pair in a question or in a single fact, keeping the other
   evidence fixed. Check the reverse answer including an open answer
   where applicable. Also ask about self-delivery or a role change when
   relevant. Different names do not require different people.
5. For symmetric or genuinely ambiguous positions, document what is
   known. Never decide who acted by position alone. If changing direction
   would correct the rule, separate that repair from any renaming and
   show the changed answers.

### When should the checker enforce the direction?

Use ordinary named fields for changing capacities. Hereby also supports
[role types](https://github.com/formal-law/hereby/blob/main/docs/types.md#objects-and-positions)
for stable positions over a common population. For example, in an English
fragment of the housing problem the recipient must return the acknowledgment.

```
role Submitter = Person
role Recipient = Person
input submitted(sender:Submitter,addressee:Recipient,item:Document) closed
input acknowledged(byWhom:Recipient,toWhom:Submitter,item:Document) closed
define missing(sender:Submitter,addressee:Recipient,item:Document)
  under "2(d)" if submitted(sender,addressee,item) and not acknowledged(addressee,sender,item)
```

In the actual [housing record](../../tests/il2000633/receipt.facts) the
channel must also match. With plain named person fields a reversed call
still compiled in an isolated experiment. It failed both directional
questions and passed the self-pair. With two role types the checker
rejected the swapped call at its first argument. Both correct variants
passed all three questions. A constant from the common population can
still occupy either slot. Keep the directional tests.

Use typed roles when those positions stay consistent throughout a small
set of declarations. A person changing capacity across calls may otherwise
need extra bindings and identity tests to move between roles. The roster
belongs to the common carrier. In a record, supply additional people there
once. Keep the roles in the signatures. The [record generator](../../tools/cases.py)
uses this distinction even when a name appears only in a question.

Field names and sorts are part of the interface. Verify contracts, shared
open evidence, field mappings and reader vocabulary. A role-type change is
a separate interface change. The rename checker deliberately rejects it.

## Review tools

Run these from the repository root. Supply reader IDs for a line-by-line
worklist. Omit the IDs for a summary of current titles.

```sh
python3 -B tools/audit_roles.py
python3 -B tools/audit_roles.py il2000633 il2000221
python3 -B tools/audit_roles.py --all-sorts --json il2000633
python3 -B tools/check_role_edits.py --base HEAD
python3 -B tools/check_draft_reader.py il2000633 il2000221
JOBS=2 python3 -B tools/test.py --draft il2000633 il2000221
```

[The audit](../../tools/audit_roles.py) counts a declaration once per
repeated carrier. It includes Hereby roles over the person carrier.
Specialised types with another carrier need their own scan. The JSON gives
positions, argument names and origins. A reversal means the caller's head
positions appear out of order. Omissions flag positions missing from a
whole clause or a path through its positive alternatives, including inside
an existential. Each other test, including negation, is taken as a unit.
This is a way to locate passages to read. It cannot identify an actor or
infer the legal effect of an omission.

[The rename checker](../../tools/check_role_edits.py) compares current
draft files to a specified commit. It erases input names and compares
binders by scope and position, preserving argument order, signs, guards
and other parsed structure. It cannot tell whether a new label is true
or check information lost in parsing. Read the diff too. Compare a pure
rename before changing a sort, record or legal premise.

## What the audit found

At `924cd5390`, 681 of 1,088 titles had a declaration with repeated
person fields. 537 had at least one missing or one-letter name in such
a group. The scan counted 16,026 calls, including 6,560 with local
participants and 1,021 that reverse head positions. The two categories
can overlap. They include deliberate changes in direction.

| Repeated person positions | Declarations | At least one unnamed | At least one single letter |
| --- | ---: | ---: | ---: |
| Inputs | 6,995 | 4,298 | 1,665 |
| Definition heads | 6,119 | 0 | 5,456 |

These are separate from the wording study's counts of rules in a
development sample. A name longer than one letter can still be wrong.

### Eight targeted readings

The first sample deliberately includes reversals, self-pairs, open
evidence, three participants, and symmetric positions. The 55 inputs
with a repeated person went from 51 with an unnamed or single-letter
position to 6. For the 47 definition heads the corresponding count fell
from 45 to 3. Calls using a single letter at these positions fell from
97 to 8. The [naming change](https://github.com/formal-law/israel/commit/24d70f9b1)
preserves the parsed rules modulo names in all eight editions.
[The separate typed pilot](https://github.com/formal-law/israel/commit/5707960f1)
changes three housing signatures. All 36 draft jobs across the eight
titles passed with it. These are focused checks, with no claim to cover
every use.

| Record | What distinguishes the participants |
| --- | --- |
| [Emergency employment](../../tests/il2000221/roles.facts) | Hold the child fixed and swap the worker with the possible co-parent. Workplace care pairs the worker and child even at the spouse's workplace. |
| [Legal aid](../../tests/il2000456/appointment.facts) | The official decides, then the applicant appeals. On the separate exempt service route, the second person need not assess means. The bureau owes the duty. |
| [Inquiry](../../tests/il2000630/evidence.facts) | The person concerned can receive notice, or a relative may receive it. Selection and delivery are distinct. Missing evidence of selection can leave the answer open. |
| [Public housing](../../tests/il2000633/repairs.facts) | Reversing tenant and lessor changes the completion duty. Several separation tests have neutral pairs. The direction of the transfer or waiver still lacks a distinguishing record. |
| [Shepherd licences](../../tests/il2000921/il2000921.facts) | The holder shows the licence to the person who demanded it. The candidate and proposed issuer can coincide on a different route. |
| [Address updates](../../tests/il2001136/roles.facts) | A parent may also be the mail addressee. A role called applicant obscured that use. |
| [Bee protection](../../tests/il2001264/roles.facts) | The order goes to the beekeeper. The report goes back. A report in the other direction leaves the duty in place. |
| [Cinema](../../tests/il2001309/roles.facts) | Both people have search authority. Only one has grounds concerning the other's involvement. Quorum remains symmetric. |

### Ten more titles

The [second group](https://github.com/formal-law/israel/commit/a233237f2)
covered 60 inputs and 49 definition heads. Of these, 57 inputs and 41 heads
had a missing or one-letter position. None remained in this group after
review. All 53 draft jobs passed. In these two groups together, the count
of declarations with a short or absent name fell from 194 to nine out of
211. A named position can still be used incorrectly.

* [Names](../../tests/il2000598/family.facts) uses one operation for the
  notifier's choice. Changing the spouse on that choice breaks the link
  to the notice, even when the notifier and wedding date stay fixed.
* [Marriage age](../../tests/il2000145/roles.facts),
  [parental illness](../../tests/il2000161/spouse.facts) and
  [religious community](../../tests/il2069958/roles.facts) separate an
  applicant or family member from the person named in a particular test.
* [Special education](../../tests/il2000664/roles.facts) distinguishes
  the pupil from the parents' representative.
  [Registration](../../tests/il2000665/destinations.facts) puts the pupil
  before the person who registered the pupil in the missing-declaration test.
* [Dairy planning](../../tests/il2000029/roles.facts),
  [signs](../../tests/il2000245/roles.facts),
  [forests](../../tests/il2000870/roles.facts) and
  [enforcement](../../tests/il2001044/enforcement.facts) distinguish a
  person from the body through which that person acts. In the forests
  example both bodies employ the buyer. Only the direction of management
  distinguishes the two questions.

A [separate comparison of 34 inputs](directions.md) replays one reversed
fact at a time. See the table for examples where the same relationship
appears in different orders.

## Scope questions to keep open

The branch scan at `5707960f1` found at least one route omitting a
position in 125 clauses across 98 definition heads in 60 titles.

A missing position can be legitimate. In `il2000457` the terms of a
repurchase can give just one side an option. The calling rule checks the
transfer and the actual parties. In `il2000727` the power of entry concerns
premises. Its personal target can be irrelevant even though adjacent powers
have one. Follow the caller before assigning an office or changing a rule.

Two other models merit tests that distinguish scope from direction.
Isolated records showed the following behaviours. Neither record by itself
establishes that the act fell outside the intended legal scope.

* In [electricity supply](../../tests/il2001102/supplier.facts), study
  rules 634–649. With a supplier paying a person with no further facts,
  supervision can apply even without a tariff. Supplying different actual
  and tariff amounts gives a mismatch. A state tender changes supervision.
  The separate offence checks the supplier as payee. Compare a tariff
  payment with an unrelated expense and decide what payments the input
  admits before adding any restriction.
* In [criminal information](../../tests/il2078360/bodies.facts), study
  rules 695–709 and 754–755. A disclosure by a helper changed from
  prohibited to permitted after guidance. The opposite direction also
  passed. The permission route for that pair does not join the entry to
  the delegated task. Test two entries for the same authorised pair, only
  one needed for the task. Examine the separate use-purpose rule too.
