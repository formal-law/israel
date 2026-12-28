# Following the same two people through many rules

In one of the [interview examples](../../tests/il2000435/conflict.facts)
a lawyer has already represented someone else. The same lawyer appears
in two interviews. A person who is distinct in one call must stay
distinct in the other. Calling the first argument **interviewee** avoids
deciding whether that person is a suspect or a minor before checking
those facts. The order of the other two arguments is lawyer, interview.

These are provisional readings by language models. No lawyer has reviewed
them. They concern draft models on `revision/primary`. The examples of
Hebrew use the [same renderer](https://github.com/formal-law/reader/tree/07b1bfa/register)
on both sides. The released book is unchanged.

## Which inputs to read

Start with the [position audit](roles.md). Among the titles outside
the preceding 81-title study, we selected single-edition first approximations
with no split manifest or slice receipts. At `3987d1e20` this left 2,786
inputs in 348 titles with exactly two person positions and at least one
blank or single-letter name. For each input count the **distinct
definitions** calling it. Two mentions in one definition count once.

We read all inputs used by ten or more definitions. A separate group
then took all those used by seven to nine definitions. Each of those
had seven. Two titles appear in both groups. The second comparison
tests transfer to different declarations within and across titles.
It is not an independent sample of laws.

For each input a reader checked the passage, calls and examples before
naming the two positions. The reader carried the names into directly
calling definitions and local variables only where appropriate. Each
binder keeps its own scope. If a person can qualify through several
routes, name their role in the wider question and leave the narrower
role in the relevant condition.

The columns on the right count existing records and the records that
distinguished a reversed fact. We took the first fixed fact for that
input in each direct record containing one and reversed just those
two positions. All original contracts passed. The last column supplies
one reproducible test per input. Lines are in the facts files.

| Title and input line | Two positions in order | Definitions | Distinguished | Example |
| --- | --- | ---: | ---: | --- |
| Terminal illness 34 | Responsible physician, patient | 24 | 5/5 | [Consent 9](../../tests/il2000296/consent.facts#L9) |
| Witnesses 4 | Witness, accused or civil defendant | 20 | 1/2 | [Filing 2](../../tests/il2000828/filing.facts#L2) |
| Restrictions 63 | Subject of restriction, person named as victim | 14 | 6/6 | [Appeal 2](../../tests/il2000977/appeal.facts#L2) |
| Youth 105 | Interviewee, lawyer | 11 | 2/2 | [Conflict 8](../../tests/il2000435/conflict.facts#L8) |
| Breeders 391 | Worker, employer | 10 | 2/2 | [Notice 6](../../tests/il2000642/notice.facts#L6) |
| Mental health 17 | Guardian, person represented | 7 | 1/1 | [Guardian 8](../../tests/il2000747/guardian.facts#L8) |
| Youth 126 | Parent, minor | 7 | 1/1 | [Placement 2](../../tests/il2000435/placement.facts#L2) |
| Tenant farmers 38 | Sender, addressee | 7 | 2/3 | [Eviction 5](../../tests/il2000848/eviction.facts#L5) |
| Terminal illness 99 | Close person, patient | 7 | 1/3 | [Consent 24](../../tests/il2000296/consent.facts#L24) |
| Terminal illness 100 | Guardian for personal matters, patient | 7 | 4/4 | [Change 4](../../tests/il2000296/change.facts#L4) |

```sh
python3 -B tools/probe_roles.py il2000435 conflict.facts 8
python3 -B tools/probe_roles.py il2000828 filing.facts 2
```

The first contract distinguishes the swap. The second does not.
A failure after reversing one fact shows a dependency. It cannot
establish which version implements the text. In particular there
is no general rule that the first person performs the act.

[First five inputs](https://github.com/formal-law/israel/commit/e252ed893)
and [next five](https://github.com/formal-law/israel/commit/36b22dafa)
preserve the parsed rules after erasing field labels and comparing
scoped variables by binding. All 57 draft jobs passed. In these seven
titles 327 of 330 repeated person declarations started with a missing
or single-letter name. There were 262 left. Calls with a single-letter
person argument fell from 422 to 199. A change to one binder can clarify
several calls in that definition.

## What a reader could tell

Of 977 readings in these titles, 108 changed with the names.
The first five inputs account for 79 changed readings. Here are three
examples of how that happens.

| Role | Earlier | Named |
| --- | --- | --- |
| Worker and employer | טיפוח · המקרה, אדם א׳, אדם ב׳ והזן | טיפוח · המקרה, העובד, המעביד והזן |
| Interviewee and lawyer | עורך דין נוכח · אדם א׳, אדם ב׳ והחקירה | עורך דין נוכח · אדם נחקר, אדם (עורך דין) והחקירה |
| Potential payer and minor | הורה · אדם ב׳ ואדם א׳ | הורה · אדם (מועמד לחיוב) ואדם קטין |

The last example is deliberate. A court considering participation
in costs must test whether a person qualifies as a parent. Treating
the person as already liable would prejudge the question. Similarly,
in the mental health example at line 165 a possible applicant can
be the patient, a relative or a guardian. The applicant cannot be
called a guardian throughout the rule.

We selected two changed readings per input. We required the input's
display name in both versions, a revised reading of at most 760
characters and no repeated example. We ordered eligible examples by
the SHA-256 of `role-sample/`, the title ID, a slash and the definition
name in UTF-8. The following are the definition lines in the two exports.

| Title ID | Lines by input |
| --- | --- |
| il2000296 | 34 → 211, 338 · 99 → 276, 322 · 100 → 294, 347 |
| il2000435 | 105 → 845, 847 · 126 → 1084, 1205 |
| il2000642 | 391 → 416, 433 |
| il2000747 | 17 → 165, 643 |
| il2000828 | 4 → 25, 46 |
| il2000848 | 38 → 185, 200 |
| il2000977 | 63 → 219, 246 |

Four further readers each saw ten excerpts. Each saw only one version
of a title and received the name of the test to inspect. We asked
which people occupied its two positions, in display order, and whether
those roles were explicit, inferred or unclear.

| Reader's assessment | Earlier names | Revised names |
| --- | ---: | ---: |
| Explicit | 0 | 18 |
| Inferred | 14 | 2 |
| Unclear | 6 | 0 |

The two inferred cases after naming are the potential payer and the
possible applicant above. The reader of the old testimony examples
could not reliably identify the other person. The reader of the new
ones identified the parties but still found a repeated word awkward.
The results describe a selected, small reading exercise. A reader's
confidence and the legal correctness of a role are separate questions.

## Remaining work

Across all 1,088 latest editions at `36b22dafa`, 11,072 of 13,157
declarations with repeated person positions still have a missing or
single-letter name, in 519 titles. The comparable starting count was
11,419 of 13,114 in 537 titles. The intervening work added, removed
and changed declarations as well as renaming positions. These are two
inventories. The difference cannot be attributed entirely to renaming.
Neither a single letter nor an unlabelled field by itself proves a wrong
answer.
