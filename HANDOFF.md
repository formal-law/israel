# Primary law first pass

For the incoming coordinator, in either direction. Work in the existing `israel` checkout
on `revision/primary`. The owner wants broad coverage, quick feedback on difficult readings
and occasional deeper samples to improve the next batch. Delegate the law writing.
All readings are provisional. No lawyer has checked them.

## Current checkpoint

The verified law changes end at `c7c387f6`. No assignments or unfinished edits are outstanding.
Of 1,088 titles, 820 have a whole-law revision covering 2,212,238 of 5,495,227 latest-text words.
784 are first approximations, four are second approximations, 30 await further readings and two
have two clean readings. The 268 remaining comprise 231 single, 15 multiple and 22 sliced
assignments. The sliced group alone has 1,285,765 words.

All 8,296 draft jobs passed (483 executed, 7,813 reused), as did 88 tooling tests.
The reader check covered 1,201 editions and the browser fetched 36. Seven outdated optional
planner lists were omitted. [Blind samples](inventory/decisions.md#what-the-blind-samples-changed)
cover 34 titles, 805 runnable submissions, 161 rejected, 1,818 answers and 616 initial
disagreements, with 201 remaining after replay. These targeted comparisons cannot estimate
accuracy. [Measurement checks](inventory/decisions.md#exact-measurements-and-missing-evidence)
still flag 22 uses in ten revised titles. Some represent repeat events.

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

Pick a mixed batch by words and dependencies. At this checkpoint `il2000714` is a short
single, `il2000901` has three editions and `il2000111` is a large sliced title with a
browser example. Check that any suggested IDs are still pending before assigning them.
Use `python3 -B tools/chapter_plan.py ID` to identify every edition, manifest and shared part.
Invert `inventory/mapping.json` → `folders` to get the publication folder name for each pending
ID. Use that name for `tools/cases.py`, `tools/survey.py LAW` and the revision inventory.
Reader checks and chapter plans use IDs. Draft tests take the queue's `test_folders`.

## Run a batch

1. Save the starting commit. Before authors edit, preserve any reader examples required by
   [step 8](REVISING.md#one-law). Check both `browser.cjs` and `reader/README.md`, even when
   the queue says `terms=no`. Assign disjoint titles to parallel authors, grouping shared
   tests and keeping one editor responsible for all editions and shared chapter definitions.
   Keep one CPU free across the team. Use single-worker author checks and limit concurrent
   engine calls. Reserve combined checks, inventory updates and Git writes for the coordinator.
2. Give authors the [first-pass instructions](REVISING.md#work-across-laws-in-passes), the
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
