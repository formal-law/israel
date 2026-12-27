# Primary law first pass

For the incoming coordinator, in either direction. Work in the existing `israel` checkout
on `revision/primary`. The owner wants broad coverage, quick feedback on difficult readings
and occasional deeper samples to improve the next batch. Delegate the law writing.
All readings are provisional. No lawyer has checked them.

## Current checkpoint

Last verified content commit: `45324bcbd` (27 December 2026). 1070 of 1088 titles have a whole-title revision, up from 820
at the start of that day. 36 are at a higher level than first approximation. In a first approximation one model writes the rules
and tests. Independent sampling and targeted repairs alone do not advance that title to a higher level.

What was checked:

* The full draft test of every title that was rewritten or repaired that day, on its present content.
* The measurement audit and number audit of the last 20 titles recorded: `il2000084` `il2000128` `il2000230` `il2000268` `il2000322` `il2000424` `il2000485` `il2000748` `il2000867` `il2000901` `il2001102` `il2001267` `il2068071` `il2075532` `il2078352` `il2078360` `il2164882` `il2221731` `il2230586` `il2242332`.
* The reader check of the whole book at `45324bcbd`: 1088 titles, 1201 editions. 13 titles revised earlier cite fewer
  sections than the released book. No title of that day does.
* All 15 tool test files, again at the end.
* A regression sample at `410ff5699`: 4868 of the 11975 test files of the titles revised until then passed, none failed. The rest belong to titles that
  did not change that day and passed when they were recorded.

In the [55-title sample](inventory/decisions.md#what-the-blind-samples-changed), readers saw the draft rules
and source material without the author tests or reviews. Across 1,221 runnable records with 2,905 questions,
672 answers differed from expectations before repairs and 219 after replay. Another 180 records were rejected.
Differences include incomplete facts, disputed readings and mistakes. The sample cannot estimate accuracy.

### What is unfinished

No title is half done. 18 titles were not started in this revision and still have their older rules:

`il2000204` `il2000291` `il2000321` `il2000324` `il2000326` `il2000435` `il2000464` `il2000466` `il2000504` `il2000509` `il2000645` `il2000763` `il2000889` `il2000929` `il2001050` `il2001112` `il2004623` `il2016313`

### What to do next

1. **Repair the [findings](inventory/findings/README.md).** Models read laws beside their rules and reported where the two seem to differ,
   although every test passes. 81 laws wait there, with about 1000 points. Nobody checked the reports
   with the engine, and some will be wrong. Start with the points marked as certain. These laws were read this way and repaired:
   `il2000234`, `il2000249`, `il2000479`, `il2000883`, `il2001104`, `il2001189`, `il2068072`.
   Of the last 20 titles, these were read and repaired at least in the most serious points: `il2000084`, `il2000128`, `il2000268`, `il2000748`, `il2000901`, `il2001102`, `il2001267`, `il2075532`, `il2078360`, `il2221731`, `il2230586`, `il2242332`.
   What is still open in them stands in the findings. The others were read, but not repaired after they were recorded.
2. **Take the 18 titles listed above.** Each has between 13,061 and 16,534 words, some 269,000 together. One author with a
   fresh context for each law took 30 to 40 minutes.
3. **Read more finished laws beside their rules.** It finds more than a blind set of cases does, and needs no engine, so many readers can work at once.
   A model of another provider should start with `il2000780`, `il2007081`, `il2001393`, `il2000737`, `il2000255`, `il2000944`, `il2000198`, `il2001104`,
   `il2000234` and `il2000249`, since Claude models wrote and reviewed them.

### Causes that recur in the findings

Look for these first, also in laws nobody has read this way:

* **Exact equations for sums.** A rule that holds only if `rate * base` divides evenly gives no tax, fine or credit for any other sum. State the
  result as a range, or round as the law says.
* **An old event that decides for ever.** One earlier correction, appeal, refusal or extension with no link to the present case blocks or excuses every later
  one. Tie it to the same decision, and give it a day.
* **A state with a start and no end**: an approval after its cancellation, a duty after payment, a ban after the vehicle is returned.
* **A power that exists only on the day of the request or event.**
* **Two variables that nothing ties together**, so that another person's consent, company or offence satisfies the condition.
* **A ceiling that cancels the whole** where the text cuts off only the excess.
* **Two parts that read the same definition differently.**

### Questions for a lawyer

These recur, and drafts answer some of them differently. The [index](inventory/decisions.md) links the
collected cases (`lastday`, `seats`, `officialacts`, `crossing`, `wording`, `carryover`).

* Is a quorum counted from the members in office or from all the seats?
* Does the vote of a defectively appointed member count when it decides the result?
* Does a repeated breach need an earlier sanction, or only an earlier breach?
* Is a permission given for longer than allowed void, or good for the allowed period?
* Does a period of months end on the matching day, with that day inside it? The drafts say yes
  (Interpretation Law §10(ב)). `il2001149` is doubtful on "three years preceding".
* Is a cancellation without the required hearing void?
* Does curing a defect after the deadline help?
* What follows when a police clearance arrives one day late?
* May a penalty reach acts before publication (`il2000007` §7)?
* Is "or" meant as "and" in `il2000308` §4(א)(2)?

### Known faults

* A facts file can give every expected answer and still break an engine limit in `tools/test.py`, which
  grounds the whole law. `tools/cases.py` now reports this too, but it does not run the slice manifest.
  Only `test.py` counts. After a change in one unit, also rebuild the units that depend on it.
* `tools/estimate.py` was not shown to work on a law over the limit.
* `il2242329` repeats the rules of `il2242327` and `il2242328`. Repair all three together.
* `il2073987` §3יא uses 75 percent, whose source was not found.
* `il2002319` assumes publication on 5 August 2014. It was not checked against the gazette.
* `il2000993` §28ו(א) and `il2165156` §91 seem to hold wrong cross-references. They need the gazette page.
* `il2000198`: the columns of schedule י׳ do not add up in the source, and `CHAPTERS.md` describes the earlier draft.
* `il2000613`: do not add values to the type `ימים`, since that breaks engine limits. The reading of §§221 and 223 changed.
* `il2000862` §§25–33, 164–255 and 277–319 had no second reading.
* `il2001104`: the unit `sc02` is almost at the expression-node limit, and one finding on §35יד(ד) is unrepaired.
* `il2000323` §6א refers to §6(א)(10), which the text lacks.
* Eleven titles have planner words that no longer fit their rules, and the publisher omits those lists: `keepers`, `usedcars`, `il2000024`,
  `il2000131`, `il2000278`, `il2000338`, `il2000593`, `il2000851`, `il2000869`, `il2012974` and `il2230587`.
* `il2000782`: `certificate.law` is older than its facts file. Rebuilt, it exceeds an engine limit by 3 percent, so split `certificate.facts` first.
* `il2000529` says little about special polling stations, and `il2000191` tests a recorded allocation of seats
  and does not compute it.
* `il2001207` and `il2000697` depend on dates that are not in their texts. Their `REVIEW.md` names them.
* `il2000322` is thinly tested: 55 questions for 416 rules, with 9 open findings. Start its repair with §42(ד).
* `il2000424` takes its commencement on 1 April 2006 from the earlier rules. It was not checked in the gazette, and `il2001234` seems to use another day.
* Some laws that amend others keep provisions because the rules of the amended title lack them. Their `REVIEW.md` names them. When `il2000291` and
  `il2000509` are drafted, or `il2000626` and `il2000780` repaired, look for such provisions in the laws that amended them.
* Not run: the full draft test of the whole book in one run, and the browser test (`browser.cjs`).

## Resume from Git

Read [AGENTS.md](AGENTS.md), [README.md](README.md), [REVISING.md](REVISING.md) and the
[working decisions](inventory/decisions.md). No earlier chat, private cache or scratch scripts
are required. Use the sibling repositories listed in the README. From here run

```sh
git status -sb
git log -1 --oneline
git rev-parse --short '@{upstream}'
test -x ../hereby/.lake/build/bin/law
python3 -B tools/survey.py --passes
python3 -B tools/pass_queue.py
python3 -B tools/pass_queue.py --csv
```

Reconcile any changes since the checkpoint before assigning work. Preserve local edits.
Use the live queue and `inventory/revised.json` as the source of truth. A pilot or a revised
chapter leaves the title pending. If an interruption left unregistered edits, inspect those
IDs first and finish verification before recording them. Never run two coordinators at once.

Pick a batch by words and dependencies.
Use `python3 -B tools/chapter_plan.py ID` to identify every edition, manifest and shared part.
Invert `inventory/mapping.json` → `folders` to get the publication folder name for each pending
ID. Use that name for `tools/cases.py`, `tools/survey.py LAW` and the revision inventory.
Reader checks and chapter plans use IDs. Draft tests take the queue's `test_folders`.

## Run a batch

0. **Run 10 to 15 authors, not more, and one test queue.** The engine is the bottleneck. On this
   machine five calls at once keep one CPU free. In the last session 64 agents shared those five
   slots: calls queued, a test of two minutes took half an hour, and about 50 laws waited unfinished
   together. Finish the tests of one law before starting those of the next. Let authors run only the
   files they changed, and let the coordinator run the one full `test.py --draft` for each title.
   Agents that only read (audits, sweeps) need no slot and can run beside the authors.
   Use one compiled wrapper as `LAW` that waits for one of N lock files and then executes the engine. Do
   not change it, `JOBS` or the environment during a session: the cache of `test.py` depends on them. `test.py`
   saves each file as it passes, so a stopped run can be repeated and continues where it stopped.
   Give each author one law and a fresh context. When the title is committed, let a reader who has not seen the work compare text and rules for about
   four minutes, and send the points back to the same author while the law is still in context. On 27 December this repaired most points in 3 to 10
   minutes for each law. For a law that amends others, ask the reader first whether every dropped provision has a home (see the author brief).
1. Save the starting commit. Before authors edit, preserve any reader examples required by
   [step 8](REVISING.md#one-law). Check both `browser.cjs` and `reader/README.md`, even when
   the queue says `terms=no`. Assign disjoint titles to parallel authors, grouping shared
   tests and keeping one editor responsible for all editions and shared chapter definitions.
   Keep one CPU free across the team. Use single-worker author checks and limit concurrent
   engine calls. Reserve combined checks, inventory updates and Git writes for the coordinator.
2. Give authors the [author brief](inventory/author-brief.md) and [author notes](inventory/author-notes.md),
   the [first-pass instructions](REVISING.md#work-across-laws-in-passes), the
   [modelling guide](../hereby/docs/modelling.md), the text and rules of both
   [worked examples](inventory/decisions.md#worked-examples) at `1a55bdb5`, and applicable
   decisions. Read all assigned texts and amendment notices including `update.he.txt` when
   present. Preserve source notes, meaningful earlier controls and the direction of open
   answers. Require contrasts across people, dates and missing measurements where relevant.
   Each author reports stable IDs, checks, citation changes and difficult cases in English.
   Record the level, examples used, limits and questions in `tests/ID/REVIEW.md`. When a title
   is ready, its author stops editing it until the coordinator requests a repair.
3. Pool questions early. Ask a fresh reader to check difficult provisions from the source.
   Send working answers back to affected authors. Index reusable decisions and distinguishing
   tests under `inventory/questions/` and link them in `inventory/decisions.md`.
   Compare a sample against the starting commit. For blind reviews use the
   [reading brief](REVISING.md#three-briefs) in a clean context with only sources, draft
   rules and engine access. Keep a reader's inputs separate from this coordinator brief, author
   reports, tests, history and expected answers. Check hashes and replay unchanged inputs. Report rejected
   submissions, persistent differences and new differences separately.
   Claude coordinates Claude subagents during its turn. A fresh Claude review of Claude work
   is same-provider evidence. Flag specific IDs for a different provider on return. Keep
   sampled first approximations at their actual level.
4. Once the relevant files are stable, run the checks below with the affected IDs and folders.
   Inspect flags, lost citations and planner warnings. Return failures to the responsible
   author and rerun after edits. Mark a whole title `first approximation` only after all its
   editions and dependent tests pass. Stage only reviewed files. Commit completed groups
   separately so that an interrupted session can resume from the queue.

```sh
python3 -B tools/audit_measurements.py ID
python3 -B tools/audit_numbers.py ID
python3 -B tools/check_draft_reader.py ID
JOBS=2 python3 -B tools/test.py --draft TEST_FOLDER
git diff --cached --check
```

Run the combined suite once the checkout is stable. An optional trusted private cache outside
the checkout can be used with `--cache DIR` on both draft commands. Keep the same environment
and worker count to reuse results. A cold run works without the cache.

```sh
JOBS=2 python3 -B tools/test.py --draft
python3 -B -m unittest discover -s tools -p 'test_*.py'
python3 -B tools/survey.py --passes
python3 -B tools/pass_queue.py
```

## Return to the other coordinator

Give periodic progress, sample findings and an ETA. Near a limit, stop assigning, collect active
work and leave a verified checkpoint. Replace the current checkpoint above with the last
verified content commit, counts, checks actually run, unresolved issues, pending or partial
IDs, and next sample targets. Keep answers and previous findings away from blind readers.
Preserve useful evidence privately and clear obsolete scratch.

Commit and push on `revision/primary`. Confirm a clean tree and matching upstream tip.
Report the pushed commit separately so the next coordinator can check it without the chat.
If interrupted, identify unfinished files, active workers and checks still due. The next
coordinator should verify the return, handle pending findings and continue the live first-pass
queue. Leave `main` and `../lawbook-israel` alone. A release requires separate owner approval.
