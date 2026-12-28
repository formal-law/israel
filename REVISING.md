# Revising the rules of a law

Language models wrote the rules and tests. No lawyer has checked them. Independent readers have found errors
even in laws that passed every test written by the author and every scorable case written from the text.

The aim is a law that is **reasonably faithful as far as language models can tell**, in the sense of the
[modelling guide](../hereby/docs/modelling.md). Most laws will not get that far soon, and a quick pass or two can already improve them.
So there are [three levels](#three-levels), and `inventory/revised.json` says which one a law has reached. Read the guide
first, then the [language manual](../hereby/docs/books.md) and [what the language cannot do](../hereby/docs/limits.md).

## What to expect

`python3 -B tools/survey.py` counts signs of the usual faults, and `survey.py LAW` shows them for one law.

* The initial survey counted about 199,000 facts and 104,000 rules across 1,088 laws.
* In 487 laws no input type matched the date pattern. Check how the draft handles dates and durations.
  The survey can miss [numeric dates, timestamps and tax years](inventory/decisions.md#six-survey-flags-for-missing-dates).
* In 335 laws a fact referred to a “case” or “file”. Test whether two people, objects or events in one file can have
  different outcomes. A link to a person cannot help if the decisive fact still applies to everyone in the file.
* **Check both directions.** Use `python3 -B tools/audit_roles.py ID` to trace
  [repeated participants](inventory/questions/roles.md). Distinguish a person's identity from the capacity
  being tested. Reverse just two people in a record and ask the question again. For a direct generated record,
  [probe one fact](inventory/questions/directions.md) with `python3 -B tools/probe_roles.py ID RECORD.facts LINE`.
  Keep both people fixed and change just one trial, transaction or object. On each route check
  whether a position can be left out. Review pure renames with `python3 -B tools/check_role_edits.py`
  before changing sorts or meaning.
  When a clause [compares someone with themselves](inventory/questions/anyone.md),
  try one object shared by two people. A right may be public, or the condition may
  depend on which person keeps the object or holds its documents.
  Even when both positions appear, [two appointments on one day](inventory/questions/connections.md)
  may only establish authority to act. Trace the actual demand, recipient and response separately.
  Change one party in a shared file and let a different official take over the case.
  Trace the same position through each helper. When [one worker has two
  employers](inventory/questions/large-roles.md), does a wait start after
  telling any employer, or the one named in the question?
  For [a relationship stated either way](inventory/questions/couples.md), test a single
  negative finding and a missing one. If a conditional finding means a
  denial when false, keep the denial on the complementary branch.
  Check [which parts can be reversed](inventory/questions/reciprocity.md)
  separately. Changing the order of two owners should carry their sites along.
  If people act twice, try [one reply covering both
  demands](inventory/questions/settlement.md) and one covering only the second.
  Try [the same appointment again](inventory/questions/renewals.md). Ask one question
  before the break, one in the gap and one after return. Does the earlier
  permission survive? Does the earlier end cancel a new grant? Try two
  orders on the same day that require different things.
  Where a question counts dates, try [two events on one day](inventory/questions/counting.md)
  and the same events one day apart. Change their order if a run or a warning matters.
* **Tests that pass say little.** They were written with the rules by the same model. In a sample of 45 laws,
  one part of a rule at a time was taken out, and the tests noticed one time in five.
  `python3 -B tools/weaken.py LAW` tries this on a law.
* **The rules grow.** The law on notice of dismissal has 15 sections. It went from 18 rules to 77, and from one test to 69.

See the [independent comparisons](inventory/pilot.md) for the scope of the checks and examples of faults they miss.

## Work across laws in passes

Use the most thoroughly checked laws to teach the first pass. Cover the catalogue in batches.
After each batch, review the difficult points together and give new authors the answers that carry over.
Keep the next pass through the drafts separate from this review of questions.

1. **Assign a batch.** The [author brief](inventory/author-brief.md) condenses this page, the guide and the decisions
   for a first-pass author. Where it is not used, give each author the enacted text, the guide, two [worked examples](inventory/decisions.md)
   and the relevant decisions. Give one editor responsibility for the editions and shared definitions of a large law.
   Check `publications/EVENT/update.he.txt` beside `files/` when present. A commencement, transition or application
   clause can appear only in the amendment. Give each reader the same source passages and publication dates.
   When the consolidated text merely names the amended law, check the original publication for the operative words.
   Separate the period covered by each version from earlier events needed to decide a later question.
   If an amendment changes only part of a law, test an unchanged provision alongside a changed one.
   Hold the person, object and other facts fixed on the days just before and after the effective date.
   Check the commencement and saving clauses before accepting a change in either answer. Identify the
   earlier source or assumption. When the earlier rule is unavailable, keep the answer open and say
   which evidence is missing. See the [blind samples](inventory/decisions.md#what-the-blind-samples-changed).
   Record the examples used and their revision in the law's review so that a correction can be traced to users of the example.
2. **Make a first approximation.** Check the whole text, write a few small contrasting records and preserve useful
   old tests. An open answer shows that both outcomes are possible. It can still pass when the
   rule reverses which outcome follows from a fact. If a previous check related the answer to
   a varying fact, preserve that relation as well. Alternatively, hold other facts fixed and
   check both values of the deciding fact. See the [remote hearing](tests/il2214780/il2214780.facts)
   for a check of permission to mute a participant.
   Send difficult points back as they arise. For each one give the section, the smallest ordinary situation
   where two readings give different answers, the current treatment and the test or missing input. Keep working on
   independent sections. Store the questions with the draft in `tests/ID/REVIEW.md`. Where relevant, try changing
   who holds an ongoing role, reversing two acts on one day, or asking about a right before it is exercised.
   For a continuing duty, ask once when it begins, again before anyone performs it and again after
   performance. Omit one required act entirely. Check whether another duty still exists. Distinguish
   permission to act from the effect of a completed act, and evidence available when deciding from
   later evidence about that decision. When a holder changes, ask which earlier acts still count
   for this particular interest. Try the same act for an unrelated interest.
   Put two judgments in one proceeding or two items in one transfer. Give evidence for one
   item only. Add a later event and ask again about the earlier date. Check whether authority
   already existed when the person acted.
   If a record supplies an exact length or amount, give an unrelated person a different
   value and ask the first question again. Check whether the first measurement can now
   take both values. For a single measurement, identify the object, act and unit before
   requiring a unique value. Leave missing measurements open. The [two funds](tests/il2000601/directions.facts)
   illustrate this with an offer interval in years and a redemption interval in months.
   Run `python3 -B tools/audit_measurements.py ID` to locate some open ages and durations
   compared with a fixed threshold. Check a value just outside the threshold, add a second
   record just inside, then omit the first value entirely. Test the missing value on its
   own as well. When an input represents an exact total, one option is to record the known
   measurements and use a separate open finding only for an unmeasured case. See the
   [service periods](tests/il2001396/duration.facts). A repeated event may supply several
   measurements. The screen uses names and simple comparisons and can miss other forms.
   For amounts and percentages add `--all-units` to the screen. For a direct record try
   `python3 -B tools/probe_roster.py ID RECORD.facts SORT VALUE` with a fresh number on
   the other side of the threshold. This extends a single roster without supplying any fact.
   You can also try a fresh name on a populated person roster. An additional person might
   be a spouse, a recipient or the subject of an earlier order. Work out which links would
   have to hold, explicitly exclude those links and try again. Check whether the original
   question should have required that participant at all. See the
   [alternative grounds and roster examples](inventory/questions/alternatives.md).
   If a settled answer changes, give that number to an unrelated person or event and check
   again. If a measurement is absent, test a roster containing no qualifying value.
   A uniqueness condition may fix the first failure and leave the second one in place.
   Check whether the evidence represents an exact total, several occurrences, or a finding
   by a fixed deadline before choosing a representation.
   When digits in a date encode the order of events within a day, renumber one earlier event from
   00 to 99 without changing its order relative to any other event. Ask at 50 on the anniversary.
   A calendar limit should give the same answer in both records. Explain whether the anniversary
   counts and what happens on leap days. Treat an actual time of day according to the text.
   See the [comparisons](inventory/decisions.md#four-checks-against-the-preceding-rules).
   Keep the distinguishing case even when the answer is disputed.
3. **Review common questions.** Group reports by the decision they require. Check each provision before generalising.
   In the [decision notes](inventory/decisions.md) record the working answer, reason, limits, affected IDs and a test
   that could reveal a mistake. Keep genuine differences of interpretation visible. Send the answer to all affected
   authors. Check a sample of new drafts against their predecessors, including an ordinary case spanning two people or dates.
   If the sample exposes a repeated error, correct the example or instructions and check the other drafts that used them.
4. **Start the next pass with the findings.** A fresh reader first compares the text and rules without seeing
   reports or expected answers. After that reading, give the editor both the new findings and the earlier decisions.
   Reproduce problems on the engine, repair them with controls and record what remains open. Collect new questions
   in the same way. Record runnable questions and rejected records separately using the engine log. Recheck
   disagreements before counting repairs. A decision is ready to close for a law when its distinguishing example
   has been checked there.

Run `python3 -B tools/pass_queue.py` for the remaining whole-law work. Add `--csv` for the assignments or pass
reader IDs to inspect selected pending titles. The queue is rebuilt from the revision inventory and the tests.
Rerun it after integrating a batch. A title with a partial pilot remains in the queue.

- Use `test_folders` and `other_ids` to assign shared tests together. Another title can depend on a changing
  definition even if that title already has a revision.
- For multiple editions and sliced tests, check the publication differences and
  `python3 -B tools/chapter_plan.py ID` before deciding who owns each part. Give each edition in
  `missing_editions` a check that reads that version. An untested title has no existing draft job.
- Match the before and after examples by their facts and effects. A new first-pass test need not use the
  old vocabulary. Keep the source and any earlier comparison records.

Run `python3 -B tools/survey.py --passes` to count titles and words at each level.
Add `--csv` for a list of candidate IDs, editions, lengths and survey signs. Partial reviews count as awaiting a
whole-law revision. At the end of a batch check the reader for every changed title and run the combined draft suite.

Use deep reviews to develop examples for unfamiliar structures and to investigate recurring or consequential errors.
A partial chapter review stays partial. Report laws and text length by level, questions still open and sample findings.
Keep first-pass author checks separate from the independent comparisons.

## Three levels

1. **First approximation.** One agent reads the text of the law, the modelling guide, and two or three laws that were already revised, and writes
   the rules in one go. Take one example that is close to this law, in its subject or its structure, and one that is very different, so that
   the agent copies the way of modelling and not the content. Give the text of each example with its rules.
   Start with the two examples in the decision notes. For a specialised point, add a relevant passage from another
   draft and label the limits of its review.
   The agent writes a few records, so that each conclusion holds once and fails once, and lists in `REVIEW.md` what it was unsure of. No cases, no `weaken.py`.
2. **Second approximation.** A fresh agent reads those rules against the text with the [third brief](#three-briefs), and repairs what it confirms on the engine,
   with a test for each repair. One round.
3. **As far as language models can tell.** Everything under [One law](#one-law).

Each level starts from the rules of the one before, except that the cases for the third are still written from the text alone.
Write `first approximation` or `second approximation` in `inventory/revised.json`, and say it in `REVIEW.md` too: tests that pass at these levels were written by
the agent that wrote the rules. An example that has a fault passes it on, so look for the same fault in the laws that were
modelled on it when you repair one. Try a level on a few laws, and compare them with the old rules, before you do it to many.

All levels keep to the same rules about branches, other editions, stale names and releases: steps 7 to 9 below.

## Which law

1. In the first pass, take laws still missing a whole-law revision. Mix subjects that ordinary people ask about,
   including work, housing, consumers, family, damages, traffic and benefits. Start with short laws and include
   representative chapters of longer ones so the examples cover both. Among equals, take the one with more survey signs.
2. Track known faults, including [Civil Defence Law 22C and 24(b), Banking Ordinance 11C(a)](../hereby/experiments/planner/GAPS.md).
   Keep partial reviews in [the comparison table](inventory/pilot.md) until the whole law has been reviewed.
3. During later passes prioritise questions shared by several laws, then single-law issues. A count below two
   in a detailed review means independent readings are incomplete. These checks can continue alongside first-pass work.

For a large code, plan the chapters together before assigning sections. In a law that amends or repeals another,
check the resulting change at the affected provision and its effective date.

## One law

This is the third level. Work on a branch. `main` holds what was released, and `rebuild.py` without arguments fails when `publications/` differs from it.

1. **Look.** `survey.py LAW` lists the files of each edition and every test that reads the law, also in folders of other laws.
   For a larger law, `python3 -B tools/chapter_plan.py --estimate ID` maps each edition to its test assemblies and shows which parts supply lines to others.
   Keep one owner for shared definitions, test both sides of a cross-chapter dependency and check the assembled law against each amendment.
   Read the whole text and `tests/ID/REVIEW.md` (`inventory/mapping.json` has the ID). Do not start from the old rules.
   Find the day on which the law took effect. The first brief needs it.
2. **Have cases written from the text alone**, by an agent that has not seen the rules, with the first brief below. Save them as
   `tests/ID/cases.md`. Run `python3 -B tools/audit_cases.py --syntax ID` to check the numbering and format without showing the answers.
   Commit the cases and **do not read them yet**. Nobody edits them to fit a rule. A case that turns out wrong gets a note with the reason.
3. **Write the rules** by the guide, for every section, and commit them. Say in `REVIEW.md` what is left out and why. You may take facts
   and phrases from the old rules where they fit. The keepers, used-car and lost-property laws are examples. If the law counts days or
   months, copy `tools/calendar.law` unchanged. Keep such arithmetic out of the rules of the sections, since people will read those as sentences.
   A label of a clause may occur only once in all files that are loaded together, tests included.

   Before seeing the cases, try small records of your own. Distinguish when an act happened, when it took effect,
   when it became known and the day asked about. Reverse two acts on the same day. Add a later event and ask again about
   the earlier day. Try two dealings with one person and one dealing with two people. After a transfer or partial payment,
   check each person's rights and the balance. Use `why` to trace the final consequence. Report these tests separately
   from the independent comparison.

4. **Put the cases to the engine.** Have somebody who does not know the expected answers write the facts, with the second brief.
   Move their `.facts` files from the scratch folder to `tests/ID/`. [Keep the first comparison](#keeping-the-first-comparison)
   when you run `python3 -B tools/cases.py LAW tests/ID/cases-*.facts` against `cases.md`.
   For each case left out, put one line `12: reason` in `tests/ID/skips.txt`, using its number.
   Run `python3 -B tools/audit_cases.py ID` to check coverage and the generated files. Disputed answers count only as regression tests.
   A situation that cannot be written shows what the rules are missing. If you change the rules after you have seen the answers, say so in `REVIEW.md`:
   from then on the cases are tests and no longer evidence.
   Have an independent reader compare a sample of the encoded questions with their descriptions, without seeing any answers.
   Check that the query reaches the intended person and legal consequence. A second, unrelated reason for the same answer
   can hide a mistake. Add a control that removes it.
5. **Try to break it.** `weaken.py LAW` prints what no test notices, as it goes. A run takes an hour or more if a law has many tests. So try
   about a hundred parts with `python3 -B tools/weaken.py LAW --sample 100 --seed 42 | tee FILE`. Add a test for each miss that matters, then run
   `python3 -B tools/weaken.py LAW --again FILE` on the same rules. Record the seed and the rule version. Report invalid variants separately.
   Such tests are situations of your own in a facts file. Take facts out of a full record one at a time too.
   If the rules have several people or things of one kind, `node ../hereby/experiments/planner/identities.mjs RULES` lists participants
   that a rule lost sight of. It is slow, and most of its pairs are harmless.
6. **Have it read blind**, with the third brief. Repeat each finding on the engine, repair it, and add a test that fails on the rules as they were. Then get
   *another* fresh reader. Require two consecutive clean readings of the same text and rules, including one from another provider.
   Give each reader only the text, rules, general instructions and an engine for testing examples. Check the file hashes before and after.
   Reproduce findings independently. Explain disputed readings in the review. A substantive correction resets the count.
7. **Carry it to the other editions.** 85 laws have several. Each edition has its own text, so compare the texts first and change
   only what the amendment changed.
8. **Tidy.** `REVIEW.md` says how the text was read, what the record must supply, and what is wrong or missing, as of now. Update `inventory/revised.json`.
   Remove tests that only fit the old facts, after you have moved each situation that still matters.
   If `terms/ID.forms` or `terms/ID.context` names facts that are gone, remove those rows. They work only for facts about a single case.
   If `browser.cjs` or `reader/README.md` speaks of this law, copy its old rules to `reader/examples/ID.law`, unless there is such a file,
   and its old phrases to `reader/examples/ID.forms`. The browser test uses them, and the real site does not. `inventory/mapping.json` tells the short names, such as `lost`.
9. Run `python3 -B tools/check_draft_reader.py ID` for every affected title, including any with shared vocabulary. Read its citation changes and planner warnings.
   Run `python3 -B tools/test.py --draft` for all tests. Commit and push the branch. Without `--draft` the tests read the released rules, so
   those of this law fail until the release.

Stop and report if a law takes much more than its neighbours. A fault that you cannot repair is written down, with a situation in which it shows.

## Keeping the first comparison

Run `python3 -B tools/first_comparison.py --check inventory/comparisons.md` from this repository with full Git history.
It checks the frozen files against [the table](inventory/pilot.md) at HEAD. Only the first run's log tells us what the
engine actually said where it disagreed with an expectation. Later runs cannot replace it.

For a new title keep a private `RUNS/ID/` folder. Before scoring save `git rev-parse HEAD` in `start`. If known,
save just the lowercase SHA-256 of the executable used in `engine.sha256`. Save the first output of `cases.py`
in `score.log`, including differences. Keep numbered cases separate from author tests. Commit the original records,
contracts, manifests and skip reasons before repairs. Preserve any failed attempt in Git separately. Append the
counts and snapshot to the table and commit it. Extend [the outcomes](inventory/comparisons.md) in a fresh file.

```sh
python3 -B tools/first_comparison.py --previous inventory/comparisons.md --logs RUNS > RUNS/new.md
python3 -B tools/first_comparison.py --check RUNS/new.md
```

After both commands succeed, replace `inventory/comparisons.md` with the checked file. Keep the raw logs outside the repository.

## A release

Collect several laws, since every release changes all commit IDs from the first corrected publication on. Tell the owner what differs, in plain words: what the
old rules got wrong, how the text was read, and what is still open. After approval, merge the branches into `main`, and then:

```sh
python3 -B tools/rebuild.py --edition "What changed"    # local
python3 -B tools/test.py
python3 -B tools/publish.py NEW_FOLDER                  # the reader still builds. It stops at stale rows in terms/
node check-reader.mjs NEW_FOLDER
python3 -B tools/publish.py --examples OTHER_FOLDER     # for the browser test, which needs Playwright and
node browser.cjs ADDRESS/                               # OTHER_FOLDER served as static files
```

Commit, then push both repositories with the command that `rebuild.py` printed.

## Three briefs

Give an agent the file and nothing about earlier findings. Do not tell it what you expect.

**For cases.** “Read this enacted text: FILE. Do not open any other file about this law. Write pairs of situations that differ in one thing
and should be answered differently, or that look different and should be answered alike. Cover every sentence, exception and limit. Include two people, two things
or two events in one situation, the same events in another order, the last day and the day after, and a fact that nobody knows.
The law took effect on DAY.
For each situation give the facts, one question, the answer (yes, no, undecided, or disputed with both readings) and the section it rests on.
Facts that you do not list are known not to hold. Say so where the text leaves something to a judge. Number the situations from 1 without gaps.
Use three paragraphs per situation in the form `**12.** the facts`, `*Question:* one question?` and `*Answer:* **Yes.** reasons`.
The bold word is Yes, No, Undecided or Disputed. Write the facts and the question on separate lines in plain text. End the question with a question mark.”

**For the facts.** The coordinator makes a scratch folder without `cases.md` and runs
`python3 -B tools/audit_cases.py --blind ID > FOLDER/questions.md`. This gives the translator only the numbered facts and questions.
It omits the preamble. The coordinator must pass along any common facts and conventions separately, with answers and reasons removed.
Also give the translator the declarations of types, facts and assumptions with their comments, and a table explaining each conclusion in English.

“Write these situations as `.facts` files in FOLDER. Run `python3 -B tools/cases.py` for the format and
`python3 -B tools/cases.py LAW FOLDER/*.facts` to check that the records load without showing answers.
Do not guess the expected answers or fit the facts to an answer. Do not open the rules, `cases.md` or the tests.
Imagine stripping the comments and giving people and things neutral names. Can you still tell the situations apart?
Check that each date is linked to the right event. A day mentioned only in the question need not be the day of the act.
For a question about a right, duty, power or remedy, query that consequence for the named person.
Checking only a preliminary condition can miss a defence or an exception.
If a situation or its question cannot be written with these facts, give its number and the reason.
All situations of a file are one world, so give people and things of different situations different names. Four to six short situations fit in a file.
Include `= KEY` on every varying input. Use a fresh key for each independent unknown. For a question, keep the Hebrew predicates,
use English operators and prefix constants with `@`. With the calendar, the dates determine which years are available.
If you have to add something that the situation does not say, such as an earlier day on which the work began, choose something harmless and say so in a comment.”

**For a reading.** “Compare these rules, FILE, with the enacted text, FILE, clause by clause. Do not open tests, reviews, other notes or the git history of this law.
I want situations that can really occur, that can be written with the facts the rules take, and in which the answer is one that the text does not support. Look for
events in the wrong order, states that never end, two people or things confused, a condition missing from one of several parallel grounds, and missing facts that are silently decided.
Run each on the engine with a small record before you report it. `python3 -B tools/cases.py`, run without arguments, explains how to write one from a few facts;
keep your files in a scratch folder. For each give the section, the line, the situation, the answer of the rules, and what the text says.
List points that can be read either way separately, in one line each. No remarks on style.”

## The engine

```sh
python3 -B tools/draft.py ask tests/ID/NAME.parts 'conclusion(args)'    # the rules in publications/
python3 -B tools/draft.py why tests/ID/NAME.parts 'conclusion(args)'
python3 -B tools/draft.py estimate tests/ID/NAME.parts                  # its size, and the largest rules
```

`law` itself (`../hereby/.lake/build/bin/law`) takes the same commands. On a test of this repository it reads the released rules, so its answers are not about your draft.

## Trying compact test files

This is a reversible trial. Keep the original `.facts`, `.law`, `.parts` and `.contract` files until all the tools that read them support `.worlds`.
`pack` checks the generated files and stores each `.facts` file as a separate world. It freezes disputed answers from the existing contracts
for regression tests. `render` rebuilds the files in an empty folder. You can discard the scratch folder after the comparison.

```sh
scratch=$(mktemp -d)
python3 -B tools/worlds.py pack tests/gift "$scratch/packed"
python3 -B tools/worlds.py render "$scratch/packed" "$scratch/restored" --evidence tests/gift
python3 -B tools/check_worlds.py gift --packed "$scratch/packed"
python3 -B tools/check_worlds.py gift --packed "$scratch/packed" --draft --engine cases-068-069 cases-074-074 own-special
python3 -B tools/check_worlds.py gift --packed "$scratch/packed" --draft --all
```

`check_worlds.py` renders afresh and compares every world's files and paths. Omit `--packed` to make a fresh pack too.
Only `--engine` (named worlds) and `--all` (all worlds of this title) run the engine. Each runs both forms without a cache.
Omit `--draft` to run against the released rules.

Keep `cases.md`, `skips.txt` and `.answers.json` separately. The checker includes the extra JSON queries in both runs.
Manual, historical and sliced jobs stay separate. Run `tools/test.py` for the full suite.
