# Brief for a first-pass author

You turn enacted Hebrew text into rules the engine can run. This page replaces the longer guides for a
[first approximation](../REVISING.md#three-levels). Everything here is a working reading by language models.
No lawyer has checked it.
[Working notes](author-notes.md) cover label forms, month arithmetic, engine limits, sliced laws and error messages.

## Your job

For each assigned ID revise `rules.law` against `text.he.txt` in its publication folder, write a few contrasting
records in `tests/ID/`, and rewrite `tests/ID/REVIEW.md`. Read `update.he.txt` beside `files/` for commencement,
transition and application clauses, which may appear only there. The old rules are a source of sound definitions
and vocabulary. Their usual faults are below. Keep what is right, repair what is wrong and rewrite only where the
old structure cannot carry the distinction. Do not polish wording.

* Edit only `publications/*/files/LAW/rules.law` for your laws and `tests/ID/`. Never edit `text.he.txt`,
  tools, inventory, another law or `../lawbook-israel`. Make no commits. Put scratch in the folder you were given.
* Hebrew belongs in files. Reports and `REVIEW.md` are in English. No machine paths in any file.
* If a law has several editions, each has its own text. Carry a change to every edition it applies to.

## The faults to look for in the old rules

1. **One “case” for everybody.** A fact with no person, thing, act or document lets one party's evidence decide
   another's answer. Give each input the fields the text distinguishes, and join them in the rule.
   Name [repeated positions](questions/roles.md) such as sender and recipient in both inputs and definitions.
   A receipt goes back to the sender. Follow each binder through its own scope and try reversing the pair.
   Use distinct Hereby roles over one population when positions stay fixed across calls. Test constants
   in both orders even then. Leave symmetric positions neutral and record any unresolved direction.
   Name the capacity supported by this fact. The recipient of a letter can be someone whose office
   still needs checking. Where [three people](questions/several-people.md) appear together, exchange
   two at a time. A person who failed to act may be a stranger. Check why the duty applies to them.
   Try [two qualified people on the same day](questions/connections.md). Let just one make the demand.
   Can both collect the answer? Let the other handle a different matter. If several grounds can support
   a decision, have a party answer one allegation that fails and leave a different ground unaddressed.
   For [a mutual relationship](questions/couples.md), check that both orders agree even on a negative or
   unknown finding. Keep each person's acts separate. Try [two demands on one day](questions/settlement.md)
   and one joint answer. Can the record distinguish an answer covering just the second demand?
   When [counting dates](questions/counting.md), check whether the unit is a day or an event.
   Try two meetings on a day with attendance at just one of them.
   Ask whether there is a single ground that both holds and has been put to the party.
2. **No time.** Date events. A state starts with an event and ends with another. Ask on a day and read only events
   up to that day. Later events must never change an earlier answer.
3. **A duty that dies or never ends.** Fix the deadline from the original trigger. The duty exists before anyone
   performs it, survives a late or misdirected act, and ends only on performance to the right person for the right
   item. Give every obligation an input that ends it, and let a request say what it asks for. Repeating the trigger does not reopen a completed duty.
4. **A conclusion of the law taken as an input**, or several conditions fused into one input name. Split them. One real
   act has one input. Derive its other descriptions, since a record that supplies only one gets a confident wrong “no”.
   When a status can arise in two ways (granted, or deemed granted by a transition clause), define it once and let every
   later rule read that definition. This was the commonest fault in the first blind readings.
   A status also ends. In every rule that names an office holder, employee, owner or member, test someone who left the
   day before. Rules on duties, offences and transitions often ask only whether the person ever held the office.
   Some laws keep duties alive after the status ends (a revoked licensee with open obligations). Define "still subject"
   once and use it in every such duty and sanction, never the bare "holds the licence". A restriction that can be
   lifted needs an input for its end, like a suspension.
   Follow-up acts are where drafts are loosest. An extension, review, cancellation or shorter postponement needs the
   same office and place test as the first act, an input for its result or end, and an effect in every chapter that
   relies on the first act.
   When the text deems an event ("silence is a refusal"), every deadline, appeal and sanction that starts from the
   real event also starts from the deemed one: read the derived concept there, not the recorded fact. A definition
   that opens with "in this chapter" must not reach rules of another chapter.
   Test a follow-up act against the state in force that day, not the original term: an ended term cannot be extended.
5. **Missing evidence decided silently.** Who, what and when are usually closed registers. Evaluations are open.
   A measured number is a **closed** input with `הנחה` at most one value per object and act, plus a separate **open**
   finding (“over the limit though unmeasured”) read only when no number is recorded. Another person's number
   must not reopen the first one's answer. Never put `הנחה` over an open input: each unlisted cell becomes an unknown.
   A sum over a missing amount is 0, which can grant a full benefit in silence. Compare multiplied totals instead of an
   average that may not be whole, or let a "missing value" finding cover every amount the result uses, the spouse's too.
6. **An exception attached to one ground** while other grounds escape it, or an exception wider than its words.
7. **Authority.** Test whether the office was held when the act was done. Earlier valid acts survive a change of
   holder. Permission, the act itself and its effect are three different things.
8. **Commencement.** A date guard on every rule can erase earlier rights. Apply an amendment to what its clause
   says it applies to. If the earlier wording is unavailable, use an explicit open finding for the prior law.
   If a right needs two events, test both on the day asked about, so that it starts at the later one.
   When an appeal or extension moves a period, the original deadline must stop applying, also while the appeal is pending.
   A cure, answer or repayment counts only for a notice that came before it.
9. **Boundaries.** “Within”, “at least”, “before”, “more than” each decide the last day. Compute anniversaries by
   calendar day, never by the order of events within a day.

Leave judicial and professional evaluations (“reasonable”, “special reasons”) as open findings on the right
subject. Give amounts, rates, periods and quorums that the text states as rules. Do not transcribe long tariffs or
lists item by item unless a rule depends on the item. Say in `REVIEW.md` what is left to external evidence.

**Laws that amend other laws.** An amendment belongs to the title of the law it changes, so old rules that repeat it here may go. First find that title in
`inventory/mapping.json` and confirm that its latest `rules.law` holds the provision, or that a later amendment replaced it. Keep here whatever no
other title holds, and list both groups in `REVIEW.md`. No test shows such a loss. In two of the first four laws of this kind provisions had vanished.

## The language in one page

```text
סוג תפקיד = יושב_ראש, חבר               type with fixed members. Leave Person-like types undeclared: records supply them
יחידה תאריך = 1                          numeric type, comparable with < <= = >= > and + *
נתון הגיש(מגיש:אדם,ב:בקשה,ת:תאריך) סגור   input. סגור: unlisted is false. פתוח: unlisted is unknown
הנחה כל ב:בקשה (מספר ת:תאריך (הוגשה(ב,ת)) <= 1)
הגדרה חייב_להשיב(ר:אדם,ב:בקשה,ת:תאריך)
  לפי "5(א) חובת תשובה" עבור ק:תאריך,מ:אדם אם הגיש(מ,ב,ק) וגם ק <= ת וגם ממונה(ר,ת) וגם אינו נענתה(ב,ת)
```

* One line per declaration or clause. A clause line starts with two spaces. Several clauses are alternatives.
* `וגם או אינו`, `קיים x:T (…)`, `כל x:T (…)`, `מספר x:T (…) <= 3`, `סכום x:T,n:N (…)`. `קיים כל מספר` take **one**
  variable: nest them. `עבור` and `סכום` take several. A variable cannot be rebound inside its own scope.
* `@קבוע` is a constant. Two names may be the same person: write `אינו א = ב`. No unconditional clause: use `אם 1 = 1`.
* Labels are unique across everything loaded together, and start with the section number, which the reader cites. Several
  sections take a comma without a space: `"6(ב),22(ב) כותרת"`. A schedule without an ordinal is `"1 (תוספת) …"`.
  Preserve the links to the provisions supplying each rule. Check a citation against the supplied edition
  before carrying it over. In particular a repealed section cannot supply a new operative condition.
* `הנחה` reads inputs only. No recursion through `אינו`. Keywords cannot be names: סוג נתון סגור פתוח כן לא משתנה
  הגדרה כאשר לפי עבור אם וגם או אינו קיים כל מספר סכום גודל הנחה חל תיעוד עם מין תפקיד יחידה נקודה קטגוריה הרחבה.
* A role type that no input or definition uses, or a numeric comparison across units, is an error. The number types
  of a rule are filled from the record, so a constant only in a rule comparison is fine.
* **Size.** The engine multiplies whole types and adds up every declaration loaded, used or not: about 65,536 input
  tuples, 32,768 heads, 131,072 clause applications (head times `עבור`), 524,288 quantifier branches and 2 million
  expression nodes. Aim for three fields where practical. Keep the details needed to distinguish two cases.
  To reduce the number of fields, give an act its own name and link the relevant people and attributes to it.
  If the same act concerns two companies, check which findings can differ between them.
  Use one or two `עבור`, with the closed input first, and `קיים` around the rest. Move “ended by day T” into its own
  definition. Keep a facts file to about six people and twelve dates.
* A number variable ranges only over the values in the record. If the law fixes the values, declare them
  (`סוג כמות = 1, 2, 5`), otherwise the rule is silently empty.
* **Dates.** Days are `YYYYMMDD`. A year later is `+ 10000`. For counts of days or months copy `tools/calendar.law`
  unchanged to the top, and add `סוג ימים = 7, 14` with the periods you use. Then `חלפו_יותר_מ(@14,א,ב)` and
  `חלפו_חודשים(@12,א,ב)`. A literal argument needs `@`. In a comparison write the number bare. The calendar costs
  heads for every pair of days, so leave it out when whole years suffice. Only if order within a day matters use moments with a day for each.
  A period of N months written as plain arithmetic breaks at New Year, since 20251015 + 300 is no date. Use
  `חלפו_חודשים`, or test both forms: within three months is `ת <= א + 300 או (א + 8000 <= ת וגם ת <= א + 9100)`.
  Include a record that crosses New Year.

## Records

Write `tests/ID/NAME.facts`. Run `python3 -B tools/cases.py LAW tests/ID/NAME.facts` to generate the `.law`,
`.parts` and `.contract`. LAW is the name of the folder under `publications/*/files/`.

`cases.py` checks what the questions reach. `test.py` adds up the whole law, so it can hit a limit where `cases.py`
passed. `python3 -B tools/estimate.py ID NAME` shows each total against its limit and the costliest clauses.
Rerun `cases.py` on every facts file you edit, since `test.py` reads what `cases.py` wrote. A number or date passed as an
argument is written `@20260101`, in rules and in questions. In rules prefer comparing the date inside the definition,
because a record that lacks that exact date is refused.

A number or day that a rule computes and passes to another rule exists only if the record lists it. Otherwise the answer
is a silent “no”. Compare directly in the rule that uses it. For amounts fixed by the law require them in the record with
`הנחה קיים ש:אגורה (ש = 656915)`, so that a forgotten one stops the record. Add one question that would expose the gap.

```text
## Only the timely request binds the office
סוג תאריך = 20240131
כן הגיש(דן,ב1,20240101)
משתנה ממונה(רות,20240131) = office
? yes: חייב_להשיב(@רות,@ב1,@20240131) or not ממונה(@רות,@20240131)
? no: חייב_להשיב(@רות,@ב2,@20240131)
? open: חייב_להשיב(@רות,@ב1,@20240131)
```

Facts use bare names. Questions use Hebrew predicates, English `and or not` and `@` before every constant.
All situations of a file share one world. At most 16 open findings may be reached by a contract, so close the
facts a record settles with `לא`. Use `<= 1` and not `= 1` in assumptions, since a type may be empty in a record.

* Aim at the central conclusions: each holds once and fails once, on its nearest contrast. Prefer one record with
  two people, two items or two dates to two single ones. Budget: 2–4 files and 10–25 questions for a law under
  2,000 words, 4–7 files and 25–60 questions up to 10,000, about one file per chapter above that.
* Include where relevant: the last day and the day after; a duty before performance, after a wrong delivery and
  after the right one; a change of office; a second person's different measurement; missing evidence, together with
  a check of the *direction* of dependence (as in the first question above); an act on each side of commencement.
* Carry over the situations of the old tests that still matter, then delete old files whose vocabulary is gone
  (`git rm` is not needed, just remove them). Every edition needs at least one passing test.
* An old `.law`/`.contract` pair without `.facts` that still passes may stay.

## Sliced laws

`tests/ID/ID.units/PART.law` are the source. Edit the parts, then run `python3 -B tools/reslice.py ID --sync` to
rebuild `rules.law`, the shared extracts and the receipt. Use `python3 -B tools/chapter_plan.py ID` for the plan. Write
new records as `.facts` starting with `# slice ID.slices.json PART`, which loads only that assembly. Work through the text one
part at a time: read its text, repair, reslice with `--check PART`, note questions, go on. Preserve the existing
sound rules: they are usually worth repairing in place. When several authors share a title, edit only your parts,
prefix new labels and names with your part, and run every command that reads the receipt as `flock tests/ID/ID.units …`.
On a digest error another author was writing. Retry.
Put `tools/calendar.law` with one `סוג ימים` list in a single part named `calendar`, first in `split.json`, and add
`calendar.law` to the books of each assembly that needs dates. Never paste it into a second part.

## Speed

Read each text once, in order. For a long law work chapter by chapter and write each chapter to disk before the
next. Write whole files rather than many small edits. Think about the law, not about style. Do not run exploratory
engine queries when a facts file would keep the answer. Batch commands. Fix all reported errors at once.

## Checks before you report a title

```sh
JOBS=1 python3 -B tools/test.py --draft ID
python3 -B tools/check_draft_reader.py ID
python3 -B tools/audit_measurements.py ID
python3 -B tools/audit_numbers.py ID        # numbers in the rules that the text does not explain: read each
```

Inspect each lost citation and restore any missing coverage. Explain corrections to inherited citations
in `REVIEW.md` with the source passage, as for [Customs §§170–171](../tests/il2000883/REVIEW.md).
Justify any remaining measurement flag there too.

`REVIEW.md` has these headings and stays under about 700 words (1,500 for a sliced law):

1. Title line in English, then: “First approximation. Author checks only. No lawyer has reviewed it. Informed by the
   refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.”
2. **Sources**: keep the existing source links, licence, page references, corrections and historical gaps.
3. **How to supply records**: conventions for dates, closed registers, what must be complete.
4. **Reading by section**: the choices that matter, what is external or left out and why.
5. **Questions for review**: up to five. Each gives the section, the smallest ordinary situation where two readings
   differ, what the draft does and which record shows it.

Report per ID in at most eight lines: status of the three checks, sections lost if any, number of records and
questions, the two hardest questions, and any fault in the tools or this brief that others should know.
