# What do the two names tell a reader?

A rule concerns an officeholder's failure to supervise a corporation.
Knowing that much still leaves a question. In a condition that takes
two people, which one represents the corporation?

The earlier reader recognized both roles from context but could assign
neither. A second reader saw the new passage and identified the
officeholder first, the corporation second. An inspector and a road
user presented the same problem.

| Title and line | Earlier Hebrew | After naming the roles |
| --- | --- | --- |
| `il2000206` 325 | כשל בפיקוח על התאגיד · אדם א׳, אדם ב׳, המקום ורגע ק׳ | כשל בפיקוח על התאגיד · נושא המשרה, אדם (תאגיד), המקום ורגע ק׳ |
| `il2007219` 224 | יסוד סביר · אדם א׳, אדם ב׳ והאירוע | יסוד סביר · אדם (פקח), אדם (עובר דרך) והאירוע |
| `il2000981` 207 | ניתן לאתר במאמץ סביר · אדם פ׳ ואדם מ׳ | ניתן לאתר במאמץ סביר · אדם (בן משפחה) ואדם (מטופל) |

In the third case both readers understood the target as a family member
and the reference person as the patient. Why did that not settle the
question? The input itself used a short label that could mean **son**.
A judge took it that way. In the [record](../../tests/il2000981/family.facts)
and §8 the rule needs a separate test of who qualifies. Reading the two
arguments correctly from the passage exposed a worse label in the
formal declaration.

All authors, readers and judges were language models. These results
describe selected drafts on `revision/primary`. They do not measure
human comprehension. No lawyer has verified the readings or the models.
The released lawbook is unchanged.

## The comparison

The first group covered smaller sets of unnamed positions spread across
many titles. The second returned to titles where earlier studies had
covered selected provisions. In each group one reader proposed names,
another checked direction and use across alternative clauses, and
a further reading followed variables through the calls. For example, an
argument can refer to a potential appointee even if that person never
holds office.

| Comparison | First | Second |
| --- | ---: | ---: |
| Titles examined | 375 | 37 |
| Editions compared | 418 | 37 |
| Titles with naming changes | 371 | 36 |
| Repeated person declarations | 3,541 | 1,850 |
| With blank or single-letter positions before | 3,148 | 418 |
| With those positions after | 139 | 25 |
| Calls with letters before | 3,773 of 3,962 | 608 of 2,609 |
| Calls with letters after | 312 | 94 |
| Changed Hebrew readings | 2,710 of 37,157 | 346 of 7,945 |

The first comparison runs from `81b9cf6d1` through `d30c3430d`. The
second ends at `c1cb04a1f`. Every edition passed a [comparison of
parsed rules](../../tools/check_role_edits.py) at each step. In an older
edition a different clause or an absent signature can prevent a name
from carrying over. One declaration can be left partly named if only
one position is clear.

Both comparisons used one renderer. We compared the same definitions
on the latest editions, including those whose wording stayed the same.
Counts here precede the later changes to conditions and evidence.
They overlap with [earlier studies](roles.md) and cannot be
added to them as distinct titles.

## Can someone reading one version identify both positions?

We limited the exercise to the first group. We looked for an input
with two person positions first in the declaration, each with a name
in the revision. The name of the input had to remain visible in both
renderings. We held the order and number of linked calls fixed, required
the marked call to appear just once, and excluded readings over 900
characters. The call had to change, or appear in a completely unchanged
reading to qualify as a control.

The screen gave 1,614 possible calls, with changed examples available
in 297 titles. We ranked each by the SHA-256 digest of `round-three/`,
the title identifier, a slash, the definition name, another slash and
the zero-based position among linked calls. We took the first forty
different titles with changed calls, then eight unused titles with
unchanged calls. Each pair went to different readers with randomized
identifiers. Twelve readers received eight passages each. They described
the two participants in order, with reasons, and could decline either
assignment. Two panels of four judges compared the answers with the
named input declaration. Each judge saw only one answer per pair,
without the original passage, version or reader's explanation.

| Both roles credited in order | Earlier | Revised |
| --- | ---: | ---: |
| Forty changed, panel one | 29 | 40 |
| Forty changed, panel two | 29 | 39 |
| Eight unchanged, each panel | 5 | 7 |

The panels disagreed on which earlier answers were incomplete. Neither
reported a reversal. On the unchanged controls the same passage about
a dependent and a provider produced an incomplete answer and a complete
one. So did a passage about a debt to a seller. A third passage in
`il2210693` names an estate in the condition but uses labels closer to
“person under consideration” and “person through whom they qualify”
in the call. Neither reader recovered the estate and the deceased in
order. Elsewhere in that definition the same variables can refer to
quite different people.

The control results show how much two readers can differ on one passage.
The answer key uses the names we were testing. A reader can match it
even if the declaration is too narrow or the condition is applied to
the wrong person. Test those questions with different evidence, as in
[the two appeals](participants.md) and [a new appointment](renewals.md).
