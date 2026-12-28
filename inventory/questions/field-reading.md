# Can readers recover the two roles?

Consider a condition about a transfer to an employer. The earlier
version names a variety and two people. It never tells the reader
which person is the employer. Another clause calls them by the
same letters, again without naming their roles.

| In the Hebrew reader | Earlier | Revised |
| --- | --- | --- |
| Transfer, `il2000642` line 453 | עבר למעביד לפחות חלק · אדם א׳, אדם ב׳ והזן | עבר למעביד לפחות חלק · העובד, המעביד והזן |
| Relationship, `il2000161` line 46 | בן זוג · אדם ע׳, אדם ב׳ והתאריך | בן זוג · העובד, בן הזוג והתאריך |
| Notice to a relative, `il2000630` line 127 | החליטה להודיע לקרוב · אדם א׳ ואדם ב׳ | החליטה להודיע לקרוב · אדם (נושא האזהרה) והנמען האפשרי |

The earlier reader of the transfer identified the employer as the
recipient but could assign neither position. In the relationship
example, the reader recovered the relationship and could follow
the link to a parent. The worker's position was missing. The last
example split the judges. The answer described someone “whose
warning” would go to a relative. One judge thought that could mean
either author or subject.

The formal change in these examples is **naming the participants**.
The same rendering code saw the new names. In the third case they
make explicit the difference between the subject of the warning and
its possible addressee. They cannot establish that notice actually
reached anyone. All readings and assessments here are by language
models. No lawyer has checked the interpretations, and this exercise
did not involve human readers.

## Method

We started with the 68 titles in the [naming and type studies](roles.md).
We took the latest draft at `6780add87` and compared it with `924cd5390`.
We kept the 52 with changed source but the same parsed structure after
[removing field names and normalizing local binders](../../tools/check_role_edits.py).
This excludes titles with additional changes to the formal conditions
or types. It cannot detect an inaccurate label. Among their 4,571
readings, 259 changed in the output of the same renderer. The baseline
uses the released book at `f65345ff6`. The revised examples are drafts.

We looked for two named people in the first two positions of a displayed
input test. We required both new field names to have more than one letter,
a recognizable test name, a list introduced by a dot or “regarding”,
one occurrence of the displayed phrase in its reading and at most
900 characters in either passage. We excluded cases where the target
text stayed the same while other wording in its passage changed.
To keep one per title, we preferred a changed test. Within each group
we used the lowest SHA-256 of `transfer/ID/DEFINITION/INDEX` in UTF-8,
using the Hebrew definition name and the zero-based index of the call
among the rendered links to declarations. This gave 22 changed excerpts
and three unchanged controls. These are selected examples, with some
titles already seen in development. The readers saw fresh packets. The sample is selective.

Eight readers divided the 50 excerpts. No reader saw both variants of
the same example. Each saw the whole Hebrew passage, with the input
test marked, without the formal rule or an indication of the version.
We asked which role each of its first two participants would have if
the test held. We asked for the printed order even if the first person
was on the receiving end, allowed inference from context and allowed
an unknown answer.

Two further judges independently saw shuffled responses, limited to
the two role descriptions, beside the named input declaration. They
did not see the passage or its version. They scored both roles together,
allowing equivalent descriptions. Their scores compare the answer
to the declared positions. They do not measure how certain the reader
should have been or whether the legal interpretation is right.

| Both roles recovered | Earlier | Revised |
| --- | ---: | ---: |
| Judge one, changed passages | 20/22 | 22/22 |
| Judge two, changed passages | 19/22 | 22/22 |
| Each judge, controls | 3/3 | 3/3 |

Both judges classified all remaining answers as incomplete. Neither
identified a reversal. Context already carried much of the direction
in these short passages. A plausible answer can still be a guess.
The results support making the model explicit wherever its author
knows the roles. They give little basis for automatically filling
unknown fields from the order of a verb's arguments.

## Repeating the comparison

Use these reader IDs and definition lines in the named draft. The
three controls were chosen with the same length and visibility limits.
The small sample and the preference for a visible change matter when
interpreting the results.

| Reader ID | Line | Tested input | Change |
| --- | ---: | --- | --- |
| [`il2000029`](../../tests/il2000029/) | 566 | `מנהל_פעיל` | Changed |
| [`il2000104`](../../tests/il2000104/) | 261 | `מעסיק` | Changed |
| [`il2000145`](../../tests/il2000145/) | 22 | `מבקש_להינשא` | Changed |
| [`il2000161`](../../tests/il2000161/) | 46 | `בן_זוג` | Changed |
| [`il2000221`](../../tests/il2000221/) | 70 | `הורה` | Changed |
| [`il2000394`](../../tests/il2000394/) | 121 | `שולם_מענק` | Control |
| [`il2000399`](../../tests/il2000399/) | 363 | `מעסיק` | Changed |
| [`il2000428`](../../tests/il2000428/) | 282 | `מעסיק` | Changed |
| [`il2000435`](../../tests/il2000435/) | 1084 | `הורה` | Changed |
| [`il2000456`](../../tests/il2000456/) | 185 | `שוכנע_בחוסר_אמצעים_לפי_מבחני_שר_בהתייעצות_סעד` | Changed |
| [`il2000523`](../../tests/il2000523/) | 433 | `מעסיק` | Changed |
| [`il2000598`](../../tests/il2000598/) | 152 | `אפוטרופוס` | Changed |
| [`il2000630`](../../tests/il2000630/) | 127 | `החליטה_להודיע_לקרוב` | Changed |
| [`il2000642`](../../tests/il2000642/) | 453 | `עבר_למעביד_לפחות_חלק` | Changed |
| [`il2000658`](../../tests/il2000658/) | 156 | `מועסק` | Changed |
| [`il2000664`](../../tests/il2000664/) | 266 | `הורה` | Changed |
| [`il2000747`](../../tests/il2000747/) | 671 | `אפוטרופוס` | Changed |
| [`il2000873`](../../tests/il2000873/) | 385 | `מתאים_לוועדת_מבחן` | Control |
| [`il2000921`](../../tests/il2000921/) | 104 | `הראה` | Changed |
| [`il2001044`](../../tests/il2001044/) | 175 | `מנהל` | Changed |
| [`il2001136`](../../tests/il2001136/) | 52 | `בחסות` | Changed |
| [`il2001206`](../../tests/il2001206/) | 304 | `קבע_נבצרות_קבועה` | Control |
| [`il2001264`](../../tests/il2001264/) | 53 | `קבע_טיפול_ודיווח` | Changed |
| [`il2001309`](../../tests/il2001309/) | 46 | `מסר_הודעה` | Changed |
| [`il2069958`](../../tests/il2069958/) | 32 | `עובד_משרדו` | Changed |
