# Working notes for authors

What [the brief](author-brief.md) does not say. Written by language models. No lawyer has checked it.

## Labels and the reader check

Only `check_draft_reader.py` reads citations. `cases.py` and `test.py` pass labels that it refuses.

* The citation ends at the first blank. Outside brackets, a comma starts a new section number.

| Refused | Accepted |
| --- | --- |
| `5(א),(ג)` | `5(א,ג)` or `5(א),5(ג)` |
| `6(ה)(5),(6)` | `6(ה)(5–6)` |
| `194(א), 204` | `194(א),204` |
| `3-5` (hyphen) | `3–5` (en dash) |

* Schedules are cited as `a1`, `a2` before the first blank: `"1,a1 כותרת"`. One headed only “תוספת” has a key in a few
  titles, shown among the “uncited” in the reader check. Without a key, use the brief's form.
* Labels are unique across all parts of the law.
* The calendar needs no citations only while `tools/calendar.law` stands in `rules.law` as one unchanged block. Put
  `סוג ימים` and your own date helpers outside it, and start each helper's label with a section number.
* A count with comparisons inside may stand on either side of a comparison.

## Dates and months

* `חלפו_חודשים(@6,א,ת)` is already true on the last day of the period, so its negation drops that day.
* For `Y` years and `M` months (0 < M < 12) let `I = 10000*Y + 100*M`, and write the results as numbers.
  * Within: `ת <= א + I או (א + 10000*Y + 8000 <= ת וגם ת <= א + I + 8800)`.
  * Late: `(א + I < ת וגם ת < א + 10000*Y + 8000) או א + I + 8800 < ת`.
  * For 18 months the sums are 10600 and 19400.
* These forms are right at month ends. An exact-day test (`ת = א + 300 או ת = א + 9100`) finds no day when the last
  month is shorter, as three months after 30 November.
* Late means that the deadline passed with no act on or before the last day. “Still owed and past the deadline” is
  erased by the late act, with every sanction that depends on it.
* Compare with a statutory date: `ת >= 20130114`. A variable that must equal it finds nothing unless the record lists
  that day.
* For a number of days outside `סוג ימים`, compare day numbers:
  `סכום מ:מספר_יום (מספרו_בלוח(ב,מ)) > סכום נ:מספר_יום (מספרו_בלוח(א,נ)) + 30`.
* With the calendar, `cases.py` fills `שנה` and `מספר_יום` from dates alone. A year in a fact or question needs a date in
  it (`סוג תאריך = 19980401`). Give a recorded count of days its own numeric type.

## Numbers and units

* The silent “no” for an unlisted number also hits every intermediate amount passed between definitions. Naming the
  amount in a question (`@3000`) lists it.
* A type with `סוג` in the rules is closed to records. Leave measured amounts undeclared, with
  `יחידה X = 1`.
* A named constant takes `@` in comparisons too: `ש = @הודעה`. Only numbers and dates go bare.
* A sum over several variables adds the **last** one: `סכום פ:פדיון,ת:תאריך,ש:שקלים (…)`.
* A helper that yields an amount from either of two sources loses one when they are equal. Add two sums.
* Give different quantities different types, so that each ranges only over its own values.

## Engine limits

All are totals over the law and the record, and `estimate.py` shows each of them, also when one is exceeded. Two are easy to
miss: witness bindings (applications times the number of `עבור` variables) and aggregate terms (rows of `מספר` and `סכום`,
times everything around them).

| Over the limit | Rewrite |
| --- | --- |
| input tuples | Name the act and give it facts of two or three fields. |
| ground heads | Drop a field. Write one definition per period or kind instead of a field for it. |
| applications, witness bindings | Define who acted on which day, then ask `קיים י:תאריך (… וגם י <= ת)` in place of `עבור`. |
| quantifier branches | Put each `קיים` around only the conditions that mention its variable, or use a helper with fewer fields. |
| aggregate terms | Do not quantify over two amounts beside a sum. Give each its own sum, and the bracket a helper. |
| expression nodes | Replace nested start and end dates by “starts up to today > ends up to today”, if they alternate. |

* The whole calendar costs (37 + periods) × dates² heads and 148 × dates² × years aggregate terms. With 14 periods, 26
  dates exceed the first limit. Twenty dates in nine years exceed the second. Use an extract without `חלפו_חודשים` and the
  month forms above.
* Definitions that depend on each other in a circle have a limit of 262,144 “ordinary writes”, which `estimate.py` does not show. The cost
  grows with about the square of the size of the circle, so move clauses with several `עבור` variables out of it.
* When splitting a clause, keep a variable shared by two conditions in one helper. Otherwise two
  different people may meet them unnoticed. Moving an unrelated situation to its own facts file is safer.
* `cases.py` ends with “all answers checked together” when the joint check passed. “0 unexpected” with engine counts
  means that it did not, and `test.py` will probably fail. If a `? open` over a large record is the cause, ask both
  directions: `? yes: X or not FACT` and `? no: X and not FACT`.

## Sliced laws

* Parts and assemblies in `split.json` have the same names, calendar included. Each needs a nonempty `PART.cases.law` and
  `PART.contract`. Run `cases.py` on a facts file of the part, copy its `.law` and `.contract` there under those names, and
  reslice.
* To slice an unsliced law, write the parts and `split.json`, an empty `PART.cases.law` and `PART.contract` for each part, and a stub `ID.slices.json` whose
  `book` has the same form as in another sliced law (`tests/il2000128`). Then run `reslice.py ID --fresh`, which cannot create the first receipt itself.
* To use another part's definitions, list `PART-deps.law` first in `books` and create it empty. `--sync` fills it. `--fresh`
  also clears leftovers, but drops names that only a question uses.
* After changing a shared part, rerun `cases.py` for every part that loads it and renew those copies. Do not edit units
  while `cases.py` runs.
* `test.py` stops at the first failing part. `reslice.py ID --check PART PART` does not.
* When sharing a title, lock for one or two parts at a time. Run the full test once, at the end.

## Messages

| Message | Usual cause and cure |
| --- | --- |
| `unknown domain X` | No loaded input or conclusion uses X: move its `יחידה` to the part that does. Or an old record: rerun `cases.py` on **all** facts. Or an empty `PART.cases.law`, or a stale extract (`--fresh`). |
| `needs N Boolean parameters` | Too many open facts. Put a closed input in the same clause, not behind a definition. Deny the rest with `לא`. |
| `no admissible world` | `= 1` for `<= 1`, a required amount missing, or a slice without years (`סוג שנה = 2024`). |
| `unbound role X` | A constant without `@`. |
| `V outside X` | A constant that the type does not list. |
| `leave no names to add` | The rules close the type, or no input or conclusion uses it. |
| `אין is not a natural amount` | Add `יחידה` for that type. |
| `duplicate sort annotation` | A `יחידה` declared twice, often also in the calendar. |
| `duplicate evidence` | One fact in two situations of a file. Use other names. |
| `Stale receipt`, `has changed` | A unit was edited: reslice. |
| `not an ordered extract` | Run `--sync`. |
| `Unknown citation` | See the labels above. For `שנת`, the calendar block was altered. |
| `ID · prefix_` | `reader/terms.js` lists old names of this law. Report it. |

`cases.py` always checks an unsliced record against the latest edition and writes that edition in `.parts`. For a record of an older edition,
point the `book` line back to the older `rules.law` after each run, and trust `test.py --draft`.

`law check` on the `.parts` of an unsliced law reads the released rules. Use `test.py --draft`.
