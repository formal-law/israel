# Primary law first pass

For the incoming coordinator, in either direction. Work in the existing `israel` checkout
on `revision/primary`. The owner wants broad coverage, quick feedback on difficult readings
and occasional deeper samples to improve the next batch. Delegate the law writing.
All readings are provisional. No lawyer has checked them.

## Current checkpoint

The [review of alternative grounds](inventory/questions/alternatives.md)
compares `92ebfc296` with `5cee90ba5` on this branch. It revisits the
38 mixed or unclear declarations in nineteen titles and follows related
questions into fifteen others. The 34 titles overlap earlier work.
Among 13,394 declarations with repeated person fields, 171 in 64 titles
still have a blank or single-letter position. Many are interchangeable.
Test which actor, transaction and date a decision concerns before
renaming more positions. See the
[record migration examples](inventory/questions/alternatives.md#direction-and-symmetry).

All 13,371 draft jobs passed, with 278 fresh runs and 13,093 matching
results reused. The 537 facts files in the 34 titles regenerated.
All 121 tool tests passed. The register reader checked 41 changed
editions. Four additional person-roster experiments reached engine
limits. The [ranking trial](inventory/questions/reciprocity.md#a-shared-order-and-the-limit-on-questions)
still breaks a fully specified three-member example. No review grade
or lawbook release changed.

## Earlier participant study

The [participant study](inventory/questions/roles.md) on `revision/primary`
covers **565 titles and 627 changed editions** between `924cd5390` and
`0cf5d0806`. In 379 titles the parsed rules match after normalizing
names across every changed edition. The other 186 include changes
to conditions, evidence, helper rules or types. Of 547 titles with
naming or role-type work, 168 are in that second group. The audit
leaves 211 of 13,355 repeated person declarations with an unnamed
or single-letter position. Many of the pairs are interchangeable.
No review grades or release changed.

The full draft run passed all 13,319 jobs. The last invocation ran
six and reused 13,313 matching results. Across the changed titles
7,163 facts files regenerate, with 14,807 records and 49,209 questions.
All 119 tool tests passed. Reader structure passed for all 1,201
draft editions. Compared with the released lawbook, the latest
drafts lost citations to Customs §§170 and 171, both
repealed in the supplied text. The publisher skips seven outdated
word lists among these 565 titles. Those lists are optional.

Start with [24 questions about outcomes](inventory/questions/decisions.md).
Read the pension example before relying on a total across two
awards. The [committee example](inventory/questions/reciprocity.md)
still admits a cycle with missing comparisons. When adding examples
try [one file and two debtors](inventory/questions/anyone.md),
[one worker with two employers](inventory/questions/large-roles.md)
and [two acts on the same day](inventory/questions/counting.md).
Check whether an alternative needs a different set of participants
before naming the arguments. The [38 earlier questions](inventory/questions/unnamed.md)
include the proposed comparisons. A clearer label can expose an omission
while leaving the answer unchanged.

The first pass covers **1,088 of 1,088 titles**, all 1,201 editions and 5,495,227 words in the latest
texts. The queue first reached zero at `28d9cc325` on 27 December 2026. The content checkpoint after
repairs is `9dda4334f`. The [27 December release](https://github.com/formal-law/lawbook-israel/commit/4389117661b253ade5036450e9eed2f57f4ee67f)
points to `f65345ff6`. The release pin and examples are in `40a47b82e`. The date on the
lawbook’s main branch is the date of its latest legal publication, 20 December 2026.
Use the first parents of `editions` to follow releases.

The inventory records 1,052 first approximations,
4 second approximations, 30 awaiting further readings and 2 with two clean readings. Targeted checks
alone do not advance a title. Coverage by title does not establish that every provision is modelled.

The return from Claude at `e2a317e11` added 250 titles in 278 editions after the 820-title checkpoint.
The incoming check matched those editions to the inventory. The last 18 titles added 268,974 words
in 21 editions. Their 334 draft cases contain 2,825 questions. For examples and unresolved choices,
see [one event with several effects](inventory/questions/separateeffects.md).

### Checks

* All 18 new drafts and 18 earlier titles with repairs passed their complete draft cases, reader checks,
  measurement and number audits with flags inspected, and comparisons of generated records with their
  inputs. The 708 draft cases contain 5,542 questions. No text or amendment notice changed.
  No latest edition in this group lost a section citation against the preceding release.
* The Civil Service records now include the new currency unit. Two cases for `il2000485` were split
  to keep all their questions within engine limits. The stale certificate for `il2000782` was also
  split and regenerated. Check the complete title even when all the newly written cases pass.
* All 93 tool tests passed. A separate comparison of 4,557 generated records across the 250
  incoming titles found no remaining mismatch with their facts on the checked inputs.
* The browser exercised 36 edition payloads on a private draft build with 34 frozen examples.
  The Health Insurance example uses different vocabulary than the current rules at the same
  edition ID. The renderer now chooses from the declared types. The unchanged browser assertions
  and a separate reader check of the two affected live titles passed.
* All 12,870 jobs passed in the combined draft run using checked results from the batches.
  A second, uncached run against the rebuilt book passed all 12,870 as well. Rebuilding again
  reproduced the same tip across 787 legal publications. Both release reader builds covered
  1,088 titles in 1,201 editions. The structure and browser checks passed.
* The pre-release reader comparison found 53 missing section references in 13 latest editions
  relative to `a3ac9630c`. A missing reference alone does not establish a missing rule.
  Review these titles against that baseline because the live baseline changes on release.
  `il2000283` `il2001128` `il2016291` `equalpay` `il2000414` `il2000238`
  `il2000783` `il2000919` `il2000747` `il2000701` `il2001162` `il2001353`
  `il2001135`.

### Independent samples

In the [58-title comparison](inventory/decisions.md#what-the-blind-samples-changed), 1,237 runnable
records asked 2,984 questions. Differences fell from 698 to 223 on replay. Another 200 records were
rejected before they produced answers. This includes the three latest Claude CLI readings of Codex
drafts, with 16 runnable records, 20 rejected and 79 questions. Differences fell from 26 to 4.
See `il2000324`, `il2000466` and `il2000929`.

Separately, [three earlier Claude drafts](inventory/decisions.md#new-records-on-three-previously-sampled-drafts)
received new blind Codex readings. All 11 records ran, with 66 questions. All 29 differences cleared on
replay. Neither new sample introduced a difference on previously agreeing questions. These figures
describe the original comparisons on targeted cases. They include incomplete facts and disputed
readings and cannot estimate overall accuracy.

### What to do next

1. **Work through the [findings](inventory/findings/README.md).** The queue fell from 81 files
   with 1,059 numbered findings to 71 with 970. A report entry may be disputed or untested.
   The 89 closed entries include eight in inheritance, 80 across thirteen more titles, and one in an
   amending law settled in its destination title.
   A file may include both untested reports and points already reproduced but left open. Check the
   individual reviews before counting a point as an error. The last group kept open inheritance
   §128 (`il2000322`), commencement (`il2000424`), written approval (`il2000485`) and the extent
   of an exemption (`il2000641`). The extra radio channel in `il2068071` was fixed in both editions
   of `il2000509`. Its two other findings remain.
2. **Take the next independent sample.** Of the ten Claude titles flagged on return, Codex sampled
   `il2000255`, `il2000737` and `il2001393`. The other seven are `il2000780`, `il2007081`, `il2000944`,
   `il2000198`, `il2001104`, `il2000234` and `il2000249`. Give blind readers only the material in the
   reading brief. For a separate comparison of all clauses, let new readers identify mismatches
   between text and rules, including amendments whose effects were moved to another title.
3. **Pool difficult points before broadening the next pass.** Ask for controls that distinguish the
   alternatives and check related titles together. Use the [decision index](inventory/decisions.md)
   and [review levels](REVISING.md#work-across-laws-in-passes). No whole title remains to be assigned
   for the first pass.

### Causes that recur in the findings

Look for these first, also in laws nobody has read this way:

* **Exact equations for sums.** A rule that holds only if `rate * base` divides evenly gives no tax, fine or credit for any other sum. State the
  exact fraction where possible, or a range with stated bounds. Apply any prescribed rounding.
* **An old event that decides for ever.** One earlier correction, appeal, refusal or extension with no link to the present case blocks or excuses every later
  one. Tie it to the same decision, and give it a day.
* **A state with a start and no end** can leave an approval after its cancellation, a duty after payment, a ban after the vehicle is returned.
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
* The publisher omits 13 optional word lists that no longer fit the drafts.
  The affected titles are `keepers`, `usedcars`, `il2000024`, `il2000131`,
  `il2000278`, `il2000338`, `il2000593`, `il2000673`, `il2000851`,
  `il2000869`, `il2001098`, `il2012974` and `il2230587`.
* `il2000529` says little about special polling stations, and `il2000191` tests a recorded allocation of seats
  and does not compute it.
* `il2001207` and `il2000697` depend on dates that are not in their texts. Their `REVIEW.md` names them.
* `il2000424` takes its commencement on 1 April 2006 from the earlier rules. It was not checked in the gazette, and `il2001234` seems to use another day.
* Check for overlapping amendments before deleting provisions. For `il2000291` and `il2000509` see the
  [comparison](inventory/questions/separateeffects.md#where-an-amendment-belongs). Review both copies
  and all dates before deciding where each rule should live. Check `il2000626` and `il2000780` in the same way.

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
Use the findings, the live queue and `inventory/revised.json` to select further work. A pilot or a revised
chapter leaves the title pending. If an interruption left unregistered edits, inspect those
IDs first and finish verification before recording them. Never run two coordinators at once.

Pick a batch by open findings, words and dependencies.
Use `python3 -B tools/chapter_plan.py ID` to identify every edition, manifest and shared part.
Invert `inventory/mapping.json` → `folders` to get the publication folder name for each pending
ID. Use that name for `tools/cases.py`, `tools/survey.py LAW` and the revision inventory.
Reader checks and chapter plans use IDs. Draft tests take the test folder name. Check shared cases and slice manifests in the chapter plan.

## Run a batch

0. **Start with 10 to 15 authors and one test queue.** Keep one CPU free. The engine is the bottleneck.
   In an earlier session 64 agents shared the available slots. A test of two minutes took half an hour,
   and about 50 laws waited unfinished together. Finish the tests of one law before starting those of the next. Let authors run only the
   files they changed, and let the coordinator run the one full `test.py --draft` for each title.
   Agents that only read (audits, sweeps) need no slot and can run beside the authors.
   Use one compiled wrapper as `LAW` that waits for one of N lock files and then executes the engine. Do
   not change it, `JOBS` or the environment during a session because the cache of `test.py` depends on them. `test.py`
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

Commit and push further revisions on `revision/primary`. Confirm a clean tree and matching upstream tip.
Report the pushed commit separately so the next coordinator can check it without the chat.
If interrupted, identify unfinished files, active workers and checks still due. The next
coordinator should verify the return, handle pending findings and check the first-pass
queue for new material. Leave `main` and `../lawbook-israel` alone. A release requires separate owner approval.
