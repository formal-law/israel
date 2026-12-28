# Who did what to whom?

A receipt often travels back from the addressee to the sender. A rule that
uses the same two people in both calls can get this wrong while passing
every test in which only one person appears. Identify each position in the
model before writing a sentence about the result.

These are provisional readings and experiments by language models. No
lawyer has checked them. The examples concern the drafts on
`revision/primary`. They do not change the released lawbook or the review
level of any title.

## Where a different answer matters

* [Does this ground need another person?](alternatives.md) A donor
  matters for a prohibited donation. Grant misuse by the same person
  needs no donor. The follow-up covers the 38 mixed or unclear
  declarations below and compares what readers could infer from the
  Hebrew with what the questions actually required.
* [Does it matter which person?](anyone.md) When a debtor shares a
  dog with another debtor, where is the dog kept? A court order
  against a lease can have no named beneficiary. A public inquiry
  can concern the inquirer or someone else.
* [What do the clauses imply?](decisions.md) Two new readers per
  question assessed 24 situations, without the rules or proposed
  answers. Both readers agreed with the revised answer on 23. Both
  questioned how to combine two awards against one pension.
* [What can we reverse?](reciprocity.md) Reversing a joint request
  used to change permission to register a marriage. An employer who
  is a parent can have two reasons to receive the same notice. See
  also the unresolved three-member cycle in the committee example.

* [Who acts for whom?](acting.md) Two people receive a registration.
  One gives notice. Does that cover both? The same question arises when
  an agent or an heir supplies a document.
* [Which company?](firm.md) A vote can count at one board and an
  employment relationship can matter on one day. A fine can depend on
  which company was responsible for inspections.

* [Two positions in one condition](role-checks.md). Can a reader tell
  which person is the inspector? Forty comparisons and eight controls
  also revealed an ambiguity in the answer key.

* [The same person comes back](renewals.md). A departure can end the
  first appointment and leave the second intact. Ask which earlier
  permissions survive the break and which duties start again.

* [Who paid and who received the service?](participants.md) A claim can
  turn on a different person from the client. Follow the exact application
  through payment, objection and decision. The study also compares names
  to independent readings of earlier rules in 88 titles.

* [One worker with two employers](large-roles.md). The elapsed time
  could run from a declaration to the other employer. Trace a participant
  through each call, including calls that only ask if someone qualifies.
  An act targeting two people can involve an injury to just one.

* [Two trials with the same accused and signer](scope.md). No value
  for the old request could produce different outcomes in the two
  trials. Giving the request a trial identifier made the distinction
  expressible. [One officer at two companies](officers.md) can also
  have different responsibilities or evidence of precautions.
* [Two officials in office on the same day](connections.md). A creditor
  may name only one of two debtors in a shared file. Even
  when the people match, ask which proceeding or proposal the hearing
  concerns and which of its grounds was addressed.
* [An eligible person, an outsider and a person of unknown
  status](negative.md). All three satisfied a negative condition.
  Requiring membership for that election changed the answers from
  three affirmatives to yes, no and open.
* [A couple in the same apartment](couples.md). Reversing the record of
  the couple used to change who qualified as a resident. The revised
  model treats the relationship as mutual. Consent to entry still
  belongs to each person.
* [Two demands, one response](settlement.md). A reply on day 31 can
  answer a demand and still miss its deadline. Which demands did the
  reply cover? Which annual debt did the payment settle?
* [Two investigations opened together](counting.md). Closing one left
  the other active. Counting dates could give the wrong answer for
  two beginnings or two endings on one day. A separate test of meeting
  rules found the same issue in attendance counts.
* [One extra measurement](measurements.md). In 128 trials, adding
  one unrelated number changed 22 answers in 11 titles. The revised
  models kept those answers stable. Missing evidence and conflicting
  values still need separate tests.

## Extent and limits

For the later count of 171 and the remaining cases, see
[what remains after reviewing the alternatives](alternatives.md#what-remains).

At `0cf5d0806` the work since `924cd5390` changed draft rules in
**565 titles and 627 editions**. The naming and role-type studies
covered 547 titles. Comparing the parsed drafts across all changed
editions, 379 titles had the same structure after ignoring names,
and 186 had further differences. Of these, 168 also had naming work.
The differences include conditions, evidence formats, helpers and
types. They are not a count of incorrect legal outcomes. The
[housing pilot](#when-should-the-checker-enforce-the-direction)
uses existing Hereby types to catch a reversed variable at compile time.

| Across all 1,088 latest drafts | Before | After |
| --- | ---: | ---: |
| Declarations with repeated person positions | 13,114 | 13,355 |
| Of those, at least one blank or single-letter field | 11,419 | 211 |
| Titles with at least one such declaration | 537 | 80 |
| Calls using a single letter in such positions | 14,125 of 16,026 | 647 of 16,540 |

The denominator changes with new definitions. At this checkpoint 160
of the remaining 211 declarations matched an earlier judgment of
interchangeability by title, declaration name, kind and field names.
Some pairs need two names for the same capacity, particularly if a
third party is involved. For example the two applicants for marriage
can be interchanged while the registrar has a different role. With two
owners and two sites, keep each owner with the right site when reversing
the order. Other positions remain ambiguous or vary by branch. These
counts guide review. A long name can still be wrong.

Of the other 51, the earlier readings found [mixed uses in 19 and
could not settle another 19](unnamed.md). The remaining 13 had no exact match
in that comparison. A useful question for a combined condition is
whether every branch even has a second participant. See the
[leasehold example](anyone.md#when-a-person-is-optional).

Three further readers examined those 13 individually. Seven describe
a relationship in either order. Six retain the order in which evidence
was supplied. For those six, asking for a row backwards can give a
different answer while the eventual conclusion about the pair must
remain the same.

| Finding | What happens on reversing the people? |
| --- | --- |
| [Joint inquiry](../../tests/il2000031/kinship.facts) and [two representatives](../../tests/il2000136/replacement.facts) | The pair stays the same. The decision about which representative to replace still identifies one person. |
| [Two parties to a dispute](../../tests/il2000416/forum.facts) | The dispute is shared. A claimant's power to select the forum can be personal. Use a genuine pair of adversaries. The draft does not exclude a person listed as their own adversary. |
| [Degree of kinship](../../tests/il2000602/degree.facts) | Two inputs and two helpers keep the reported order. The conclusion combines both orders, including when the finding is unresolved. |
| [Spouses in enforcement](../../tests/il2000249/kinship.facts) and [kinship for an application](../../tests/il2001043/family.facts) | The two input rows preserve order. Each caller accepts either order. The latter model assumes one respondent and proposed victim per application. |
| [Spouses at a date](../../tests/il2000606/spouses.facts), [a spouse finding](../../tests/il2000835/spouses.facts) and [a corporate group](../../tests/il2001102/group.facts) | The three conclusions apply in both directions. Other tests can distinguish a claimant, injured person or seller. |

For the evidence behind a name, compare [opposite argument orders](directions.md),
[frequently used inputs](callers.md), [three or four people](several-people.md)
and [cases where every caller agreed](positions.md). In the last group,
authors revised 23 of 77 proposed name pairs after reading the text.
Using those guesses in the public wording would silently present a
further conclusion about the person.

In a [separate reading exercise](field-reading.md), eight readers
assigned roles to pairs of people from Hebrew passages. Two judges
credited both roles in 19 or 20 of the 22 earlier passages and in all
22 revised passages. All three unchanged controls worked in both
versions. Those titles had only changes of names in parsed comparisons.
The test concerned who would act if a condition held. It cannot tell
whether the condition should apply. In a [second sample of twelve
titles](large-roles.md#can-we-reuse-the-names), both judges credited 7 of
12 earlier readings and all 12 revised ones. Both exercises used language
models and selected examples.

## What changes in Hebrew when only the names change?

For the 379 titles with matching parsed structure we exported the
latest edition from both revisions with the
[same reader](https://github.com/formal-law/reader/tree/a36c1d0/register)
and the same publisher. The names of the definitions and their order
matched. Comparing the displayed text without link numbers showed
**3,555 different readings out of 34,090**, in 374 titles. In five
titles a change to a formal name left every reading unchanged.

Of those changes, 3,548 used the ordinary structured reading on both
sides. The other seven in `il2000673` switched from an annotated
sentence to the ordinary reading. The publisher rejects a vocabulary
that no longer fits. In the paragraph on the burden of proof at line
216 this changed the order of the links, retaining the same five
declarations and the same section. In `il2000435` 258 paragraphs had
links to different line numbers. All reached the same declarations
in the same order. These counts concern drafts. They are separate
from the published reading totals.

### Where a clear name can still be misleading

An earlier comparison at `f02df7ef6` included the land title before
the [three branches](anyone.md#when-a-person-is-optional) were split.
With reader `b19865e`, 3,564 of 34,220 readings changed in 375 of 380
titles. We looked for a newly visible definite role noun alongside
words suggesting negation or an exception in passages shorter than
690 characters. From 609 candidates in 169 titles we sampled 24
titles and one passage per title. Four language model readers each
saw six definitions with the formal clause and both versions in
order. They flagged five possible new assumptions and three earlier
ambiguities. No one reported two participants being merged, a
negation reversed or an alternative lost in this sample.

For example, “the supplier is a supplier” can make an independent
status test sound automatic. “The buyer” is easier to follow through
a contract, yet the rule still has to check buyer status **under that
contract**. The [editorial comparisons](https://github.com/formal-law/formal-law.github.io/blob/main/HEBREW-LABELS.md#when-the-title-is-itself-a-condition)
support neutral wording when a person can be identified without a
label. A second person may still need a name. All five examples below
involve multiple participants. The open questions remain worth
checking against the declarations.

| Draft and line at `f02df7ef6` | What the label might suggest | What to check |
| --- | --- | --- |
| `il2000541` 111 | Already carrying out the role | Is the person the appointee or acting on the appointee's behalf? |
| `il2001217` 120 | Established employment | Does this employee work for this employer at the relevant time? |
| `il2000255` 221 | Supplier status already follows from the contract | Is the separate supplier condition met? |
| `il2000506` 303 | Actual performance of the act | Is performance established for this person and this act? |
| `il2000385` 250 | Established buyer status | Is the person the buyer under this particular agreement? |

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
6. Try two people with the same qualification. Which one received
   the request, handled the matter or made the decision? A common
   date alone may be enough for general powers. A duty to respond
   may belong only to the person asked.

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

A [second example](../../tests/il2001171/complaint.facts) starts with
a complaint and its reply. Both calls reverse the positions from the
question about who owes the reply. Trying to swap either pair of
variables failed type checking. The next two tests showed that an
unappointed recipient could still acquire that duty. A separate change
tests the addressee's appointment. The [record instructions](reciprocity.md#when-nobody-has-specified-the-order)
explain why the original order was open to interpretation.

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
an existential. A second list reports positions used only under a
negation on some route. Each other test is taken as a unit.
For the remaining definitions, `separate_people` lists pairs with no
chain of shared tests in a clause, or a chain only through dates in
the head. It includes the coverage condition and joins across
alternatives. For example, two people linked through the same file
are connected even if the file has several unrelated applications.
A repeated spelling in different scopes can hide a gap too.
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
| [Public housing](../../tests/il2000633/repairs.facts) | Reversing tenant and lessor changes the completion duty. Several separation tests have neutral pairs. A [later record](../../tests/il2000633/residence.facts) checks the dwelling. The combined transfer or waiver question still cannot tell which spouse surrenders the right. |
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

[Following the same two people through many rules](callers.md) takes
the ten inputs with at least seven distinct calling definitions in a
separate sample. The study traces one role across the whole definition,
including alternatives in which the person acts in another capacity.

[Comparing declarations with their callers](positions.md) shows why
the same name can appear in every call and still overstate the input.
For [three and four people](several-people.md), the order can change
again when someone receives a report and forwards it.

## When a name cannot repair the rule

[Contrasting records and changes to outcomes](scope.md) show what
happens when a test drops a person, checks only for the absence of an
agreement, or lets evidence about one act carry over to another.
A disclosure by an authorized helper and an electricity supplier's
payment were two examples where the argument order was sound. The
missing information was which task or payment qualified.

## When the same person fills both positions

A scan of the latest drafts at `6a89ec30d` found 40 calls in 23 titles
with an identical argument name in two person positions. We read all
40 against the supplied texts and found no clear case of confusing two
people. This was a reading of the relevant clauses. It cannot establish
that the neighbouring rules are sound.

* The choice of civil burial concerns one's own burial. An application
  to correct a voter's own details also deliberately repeats the person.
* In privacy §13(a), inspecting one's own information is one route.
  Acting through an authorized representative is a different one.
* Some assumptions in the books on contractors and keepers use a
  repeated argument to **exclude** self-pairs.
* A self-pair can still hide another question. In `il2000606`, if the
  deceased received a survivor payment through another honoree, should it
  affect the deceased's own survivor? The draft distinguishes the award
  that paid it. In `il2000140` the judge's consent may still need to
  distinguish disclosures concerning different family members.

A useful control keeps every person and their position fixed, then adds
one value for another case. [These comparisons](measurements.md) show
how that can change the answer even when the people are joined correctly.

## Reading earlier rules

The first audit was run before the tool was committed. To reproduce
the comparisons from this study, use the current audit with the drafts
stored in Git. The title IDs and paths were stable across these
revisions. This recipe applies only while those paths still match.
Run it from the repository root with a revision such as `924cd5390`,
`36b22dafa` or `3e8f479ea` as the first argument. Save the output
outside the checkout. Each temporary file contains one edition.

```python
import json, subprocess, sys, tempfile
sys.path.insert(0, "tools")
import audit_roles as audit

revision = sys.argv[1]
books = []
ids = audit.titles()
for name, folder in audit.latest().items():
    path = str((folder / "rules.law").relative_to(audit.ROOT))
    data = subprocess.check_output(["git", "show", revision + ":" + path])
    with tempfile.NamedTemporaryFile(suffix=".law") as f:
        f.write(data)
        f.flush()
        doc = json.loads(audit.law("--lexicon", audit.LEXICON, "structure", f.name))
    groups = audit.groups(data.decode(), doc)
    books.append(dict(id=ids[name], path=path, groups=groups))
json.dump(dict(books=books, totals=audit.totals(books)), sys.stdout)
```
