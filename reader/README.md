# The Hebrew reader of the rules

The register packages the reader's shared subject planner alongside the
Hebrew vocabulary and inflection module. It can introduce a committee
once when both actions have the same bound actor. Two independent
choices stay separate. This depends on declared argument fields and
vocabulary coverage. Unrecognized predicates keep their explicit slots.

With the sibling engine, reader, register tools and legislative checkout available, run:

```sh
(cd ../hereby && lake build law)
python3 -B tools/publish.py ../dist/reading
python3 -B tools/test_terms.py
node check-conventions.mjs ../dist/reading
node check-reader.mjs ../dist/reading
node check-planned.mjs ../dist/reading
```

Use a fresh destination. Serve that directory as static files with JavaScript modules and raw gzip files. Use Node 22 for the tree check. With Playwright and Chromium installed, run `node browser.cjs SITE_ROOT` with a trailing slash, on a site that was built with `python3 -B tools/publish.py --examples FOLDER`. The catalogue is small enough to load once. Each law and edition has its own compressed payload, fetched on selection.

Use the `--examples` build to follow the examples below. For each `reader/examples/ID.law`, the build substitutes those rules in the latest edition of that book. Earlier editions keep their published rules. Where `reader/examples/ID.forms` exists, the build uses that file and its optional `.context` file for the book’s case vocabulary. The ordinary build uses the published rules and the vocabulary in `terms/` throughout.

The publisher verifies the journal before parsing the rules from each event. The register mapping supplies title identity. Citations come from the local clause labels and the numbered transcription. The default order follows the first cited section. The other clauses of that definition remain together. Select a condition to see its arguments, a heading to inspect the code, or a citation to see the text. The latest edition means the last publication included in the journal. It makes no claim about legal effect on any given day.

The Hebrew reader has four styles. **נוסח קריאה** combines the grammar with book vocabulary. **מילון כללי** keeps only the shared Hebrew conventions. **ללא מילון** groups the conditions without the vocabulary. **מפורש** shows the argument lists throughout. A predicate containing the Hebrew word for “or” stays one occurrence. Selecting a phrase reveals its identity and ordered arguments.

A fifth style, **ניסוח נבדק**, prints each rule with the planner in `../hereby/experiments/planner`, which accepts a sentence only if it reads back as the rule. The build compiles that folder's word lists for the sampled books against their latest editions into `records/`; an undeclared phrase keeps its identifier, and a rule the planner declines is shown explicitly with a note. The browser loads `sha256.js` in place of `node:crypto` through an import map. The build needs Node, and `node check-planned.mjs ../dist/reading` plans every rule of the sampled books and of every twentieth other book.

The reader assigns occurrence IDs with the shared `readingIndex` before
sorting the rules by citation. A heading participant belongs to every
ground and its coverage test. A local witness belongs to just its own
ground. Hovering highlights the same binding across those boundaries
only when the rule actually shares it. The structural check compares
these IDs with the independent field traces in each publication. Even an
external predicate can have locally bound arguments.

The vocabulary in `reader/terms.js` covers selected predicates, including those of the Companies, Gift, Hazardous Substances, lost-property and seating examples. The [case vocabulary](../terms/README.md) supplies complete statements for selected predicates whose only argument is a case. The reader checks the signature in the selected edition. A predicate that gains a separate person or date field can no longer use its old case statement. Language models wrote the rules and vocabulary. No lawyer has reviewed them. The renderer cannot reconstruct a test that the model omitted, type check a whole assembly or decide a case. Calendar dependencies can remain external. The earlier illustrated release and its interactive fixtures are separate publications.

For mixed signatures the reader can use lexical patterns with numbered slots. Highlighting identifies an input whose name includes the word ״או״. Such a name can be appropriate for an assessment supplied as a whole. If each alternative needs separate findings, the formalization needs separate calls and a disjunction. Changing a Hebrew phrase cannot introduce that distinction.

In the seating example, the exclusions for the guard are separate negative calls on the same case. The increased ceiling instead depends on one open assessment involving severity or circumstances. Neither consideration can be varied independently in that edition. Describing a factor as something the court considers and asking whether it justifies a particular result are different modeling choices.

For a namespace example, compare נוסח קריאה and ללא מילון at
`#il2000111`. The vocabulary declares the literal prefix `מביס_` and the
sort name `מבאירוע` for this book. They have no effect elsewhere. At
`#il2000944` several definitions would all be called חברה. The reader
adds the section number when all grounds agree on it. Follow
`#il2000944?rule=מסגד_חברה` to see the definition associated with section
104. Select the phrase in a call to see its full identifier and fields.

These choices affect display only. The tests check each edition for
duplicate visible names and verify each disambiguating section against
the actual grounds. An abbreviated identifier can still describe a
single assessment, even if it contains the word או.

Under נתונים, select נתונים ששמם כולל ״או״ to inspect inputs with a possible
internal distinction. Expand an entry to see its identifier and follow its
direct uses. A logical disjunction enclosing a call is marked separately.
The input still supplies a single answer per tuple. The review uses the
sibling lawbook-tools module on the selected edition and leaves the text
and formalization unchanged.

For a rule with separate grounds, the reading can list each alternative
with its own citation. Enable highlighting to see the exact clause labels.
Input uses link to the relevant clause with a zero-based `ground` parameter
in that edition. The number identifies a position within the rule, so pin
the edition when citing a historical ground. A subsection citation can link
to a whole section when the source only has section anchors.

Enable הדגשה to distinguish the arguments a caller supplies from the local
variables of a projected clause. A shorter question may have several
successful witnesses. A named participant in the explanation does not
become an additional argument of the question.

In a projected rule, select its heading to inspect its fields. In
`#lost?rule=השיב_לבעלים` select לאדם ב׳. The recipient appears in the
handover and the ownership test. The sender appears only in the handover.
The heading uses the call's vocabulary and can mention fields in a
different order from the signature. In `#lost?rule=בעלים_קיבל` select
אדם after לעניין. The same links work with an explicit list of fields
when the reader has no full sentence for the conclusion. Ctrl-click or
Command-click on the heading to open its formal definition directly.

In `#lost?rule=אבידה` the subject of the second alternative appears
only in the first. Click נכס שהוזנח and follow the shared subject to
the asset in the first alternative. In `#lost?rule=מוצא_מזוהה` the same
classification is a condition on the item. Compare the applicability
test in `#lost?rule=בעל_האבידה`. The two definitions can take the same
item while using different grammatical constructions. The lexical
note describes the subject's grammatical agreement. When the wording
mentions an owner without a separate owner argument, as in אבד לבעליו,
the inspector identifies the fixed words.

In `#il2000330?rule=השבה_מלאה`, click שילם היטל בשל התכנית. The subject
comes from the alternative about compensation. The plan has a separate
field in each call. The vocabulary describes the payments in the model.
It leaves open the legal question whether the person who paid must also
be the person entitled to reimbursement.

The register vocabulary opts the sort `תאריך` into Gregorian YYYYMMDD
presentation. Other clocks and invalid dates (including year-only codes
with zero months) remain numeric.
The uncustomized reading keeps the original number. The register check
checks that calls and comparisons are registered in source order. A
bound on the number of qualifying people or dates can appear above
their conditions. The check follows each displayed comparison to its
own source expression, including comparisons inside those conditions.
The browser check exercises both strict and inclusive dates.

In the Judiciary example, open `#judiciary?rule=לפחות_שבעה_חברים`.
Both limits apply to a single membership count. Select the population to see the entire test or a
comparison to inspect its endpoint. The noun links to the assumption
allowing at most one count for the case. This still permits a missing
count, which cannot satisfy the existential. In the lease example,
the reader uses the same wording for a notice period in two rules,
one with a 60-day threshold and one with a 90-day threshold.

In a projected sentence, click a logical cue such as למעט or a comparison
to see its expanded condition and ground. Keyboard users can focus it and
press Enter or Space. This follows the structure of the generated sentence.
Words inside a predicate label do not introduce additional logical tests.

In the second ground of `#gift?rule=רשאי_לחזור`, select או between the
two phrases starting with כלפי. It shows the two predicates on one
transaction and one event. Selecting either alternative links those fields
to their earlier description. The donor and family member are mentioned
in the vocabulary. This edition has no separate fields for them in these
predicates. Switching to ללא מילון makes the repeated arguments visible.

Under נתונים, the optional בדיקת זהות בין כללים lists pairs of separately
bound variables of the same type. It uses the structural analysis in
lawbook-tools, including the restriction to matching argument lists.
A link to an assumption explains when a shared bound forces agreement.
Other pairs are prompts for an author. The reader cannot establish that a
record distinguishing the variables actually exists.

Click an input to see its recognized bounds. When a shared lexical entry
uses a definite description such as מועד הבדיקה, the inspection panel
links the exact-one constraint authorizing that choice. The source text
and the current record are never used to infer uniqueness.

The vocabulary also supplies reviewed verb frames for exact signatures.
For example `חתם(אדם,מסמך)` and `חתמה(רשות,צו)` use one verb with
different subjects. For anonymous inputs with two people the order of the
fields is a book-specific convention. Inspect a phrase to see which
argument each participant represents. Select the participant itself
to emphasize that row. With highlighting on, hovering a participant
also shows other marked mentions of the same variable within that clause.
A grammatical subject can be the recipient of an action.

Select מעקב אחר השדה beside an argument to see where the calling
rule uses that variable and where the definition uses the field in
that position. In `#lost?rule=המוצא_הודיע_למשטרה`, select לנכס מוצא
and follow the second field. The same person occurs in the report.
The two grounds of the finder definition use their own local names.
In `#lost?rule=השיב_המוצא`, follow the two people in the return.
Only the recipient is the person in the ownership test.

The link parameters `at` and `arg` identify a call in the syntax of the
definition and a field in the call. Both start at zero and refer to a
particular edition. A link selects the argument when it is visible or
the enclosing phrase when it is implicit. Opening the explanation
selects that field in either case. Selecting another reading style
keeps the reference. These links show mentions, including alternatives.
They do not establish that a condition succeeds or affects an answer.

A role can also occur in a comparison or an arithmetic expression.
The parameters `field` and `site` select the variable and one of its
occurrences in that definition. Selecting the highlighted operation
opens its exact expression. Expand מעקב אחר המשתנה to reach the other
uses of that binding. In `#il2001198?rule=קרקע_מזכה`, following the day
in the first החזקה קובעת leads only to its own comparison. The second
day has the same variable name and a separate scope.

The נתונים view also lists heading fields with no mention in the
definition or its coverage. For example, see
`#il2000508?view=inputs&unused=1`. A common signature may require such
a field. Outside the coverage a provider may still use its value.

The inflection tables and the optional authoring comparison with rootem
are documented in the reader. A published register loads only static
assets and its edition data.

A nested condition can introduce its own variable. Select יש, אין or לכל
to see the scope of that test. Select a comparison inside it to see the
surrounding local variables. Two adjacent existential conditions can bind
different individuals even if the author gave the variables the same name.
The register check compares the entire visible environment at each call
with an independent traversal of the syntax.

Under נתונים, תפקידים לפי מיקום selects inputs in which the same sort
occurs more than once and at least one such position has no name. Expand
an entry to compare the arguments actually supplied by each call. An
occurrence link selects a particular call even when the same predicate
occurs twice in a clause with its arguments reversed. In the reader the
field numbers start at one. The direct link uses zero-based occurrence
and clause indices in the chosen edition.

Selecting a phrase in the reading also reports these unnamed positions.
Assigning one of them as a grammatical subject belongs to the vocabulary
and does not change the input declaration. The register history is
unchanged by this review.

Regular schedules such as budget ceilings use a table. The operator in a
column heading applies to every cell beneath it. Click a number to see
its precise comparison and clause label. Any additional conditions appear
immediately below the figures they qualify. When every row has the same
section links they appear once above the table. Heading numbers, line
identifiers and amounts keep their original scale. Only values of the
declared amount type receive digit grouping.

Selecting a count shows exactly which variable it ranges over. For a sum
the inspector also shows the fields that distinguish contributions of the
same amount. A count of account holders uses the position of the owner
in the formal relation, independently of the wording of the provision.

Where a rule has a coverage condition, תחום ההגדרה precedes the grounds.
Its inspector explains when the provider must answer. An input link goes
to the same call in all three styles, even when a comparison between
records puts the reports before the condition they restrict.

The inspector identifies the source of the wording for each projected
predicate. Literal complements in a verb frame have no field of their own.
A referenced subject links to the phrase that introduced that variable in
the current clause. In a case-only declaration the inspector points out
that the reader cannot select an individual independently of the case.
The register check reports the sources of the wording in the latest
editions separately from the structural totals across all editions.

Use the `rawCalls` report to budget vocabulary work. It counts calls
rendered with identifiers in the latest projected conditions, including
coverage. It excludes headings, assumptions and definitions that fall
back to the explicit printer. Under `identifiers`, `declarations` counts
book-local predicates with such calls. Of these, `singleUse` counts those
called just once across those projections, including other wording.
`unnamedRepeated` counts identifier calls to inputs with a repeated
sort and an unnamed field of that sort. `oneBook` counts identifier
calls whose name and ordered sorts appear in only one book, checking
all declarations even when unused. A match across books still needs a
review of meaning and argument order. These counts measure potential
reuse of vocabulary. Assess the quality of the Hebrew separately.

The ordinary reading enables the shared prose grammar. An explicit
predicate entry takes precedence. The register supplies the time types,
common roles and the units of selected outputs. A ten-digit comparison
against a day followed by `00` becomes a calendar boundary only for a
registered time type and a comparison that splits whole days. A nonzero
sequence, an invalid date and a customs code keep their exact numerals.
The amount and sign of every measured bound come from the rule.
The name and participant list remain available where the grammar lacks
a sentence. The tests check structure and sample wording. They cannot
verify every inferred grammatical role.

The register opts into the reader's Hebrew noun and verb conventions.
Its own terms add calendars, amount grouping, local senses and naming
conventions. The style ללא מילון omits both layers of optional vocabulary.
An entry describing a company or person applies only to the declared
type and cannot introduce an actor into a rule taking a case alone.

The choice review includes inline existential tests. A number beside an
inline choice links to that particular binder, even when the variable
name is repeated. The link uses the zero-based position among `some`
expressions of this clause in source order. Selecting the quantifier
shows the other conditions compared with it. At most three are shown
inside the inspector, with a link to the full review.

For example, in `il2001198`, the two tests in קרקע מזכה each choose a
day called ז. The two literal comparisons force different values. In
`il2001345` the review of ימ02 דרישה instead asks an open question about
the two parties. The structural test cannot decide whether either
provision applies in a particular record.

Under נתונים, open סוגים וסיווגים בפורמליזציה to inspect the declarations
of a fragment. A direct link can use `view=inputs&declarations=1`.
Select a category entry to reach a rule, or a type to see its roster,
unit or named uses. The roster can include values that no condition
mentions. A fragment can also refer to a member of an external roster.
Only explicit calls and identity tests enter this index. A fixed word
in a Hebrew phrase does not.

For example, `gift` classifies two permissions and one obligation.
`il2000107` distinguishes the roster of ministers from the specific
reference to the Minister of Justice. Select the minister in the rule
רשאי להתקין תקנות to inspect the original equality and follow its type.
`il2000283` declares the unit of תעריף as money per duration. The reader
uses declarations supplied by Hereby. It assigns no default legal force,
date convention or conversion rate to those labels.

## Timed claims and shared calculations

The live vocabulary includes `conventions.js` for declarations that name a person, event or other participant and a time. Each phrase binds the arguments in the declaration. The older single-case forms under `examples/` apply to the frozen examples only. With the production register, `node check-conventions.mjs SITE_ROOT` checks both signs of the citizenship predicate and the wording of a day count.

The publisher marks a calculation with `library: "calendar"` when the definition and its one clause match the shared calendar, including the argument order and comparison. Some publications use a local source label on an otherwise identical operation. The public reader can therefore leave the calculation in Code while reading its uses as elapsed days or months. The clause labels, source lines and executable rules are unchanged.
