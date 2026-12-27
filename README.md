# The Israeli laws: sources, tests and tools

[lawbook-israel](https://github.com/formal-law/lawbook-israel) holds one version of each law, with one commit for each published legal change. It is built from this repository, and nobody edits it by hand.

## First pass through the full collection

The [27 December 2026 release](https://github.com/formal-law/lawbook-israel/commit/4389117661b253ade5036450e9eed2f57f4ee67f)
collects the [revised rules](https://github.com/formal-law/lawbook-israel/tree/f65345ff6de5b8cfde4283985789f1cadabbddba).
Language models have revised the rules for all **1,088 titles** in the collection, including earlier
editions where present. This release changes the rules in 1,201 editions. It keeps the same enacted
texts and publication dates. The models also wrote the tests. No lawyer has reviewed this work.

### Two cases to discuss

* **Who owes the reply?** The old [Labour Department](tests/il2001278/REVIEW.md) rules could record
  who received a demand but had no separate field for its addressee. In the [revised case](tests/il2001278/il2001278.facts),
  a demand addressed to Ram and delivered to Gil binds neither. A copy addressed to Gil binds
  him from the day he receives it.
* **How much may be disclosed?** The old [asset declaration](tests/il2001185/REVIEW.md) rule gave
  permission over a document. In the [revised case](tests/il2001185/secrecy.facts), Dan consents to
  disclosure of his salary. That leaves the other items in his declaration protected.

See [what changed in the tests](inventory/decisions.md#three-comparisons-with-the-preceding-rules)
and [difficult cases from the last eighteen titles](inventory/questions/separateeffects.md).
One open question is whether silence that counts as service also starts the appeal period under
the [Civil Service Law](tests/il2016313/REVIEW.md).

### How to read the results

At release, 1,052 titles were [first approximations](REVISING.md#work-across-laws-in-passes).
A passing test means that the rules give the expected answer for those particular facts.
[Independent readers](inventory/decisions.md#what-the-blind-samples-changed) found errors even when
the original tests passed. They chose difficult cases, so their results cannot estimate the overall
error rate. The [open reports](inventory/findings/README.md) held 970 numbered findings in 71 files.
Some are untested and some involve disputed readings. Further omissions may exist in any title.

For a correction, identify the title, edition and section. Describe the facts, what answer the
rules give and why the text suggests a different one. A second example that changes just one fact
can help distinguish two readings. See the [handoff](HANDOFF.md) for coverage and known gaps.

## Repository layout

| Folder | What it holds |
| --- | --- |
| `publications/` | One folder for each published change: the announcement, and the text and rules of every law it touched, as they stood after it |
| `tests/` | For each law, situations with the expected answers, and `REVIEW.md` with the sources, assumptions and open questions |
| `inventory/` | The Knesset's register of laws, and which of its publications are covered |
| `reader/`, `terms/` | The Hebrew reader of the rules and its vocabulary |
| `tools/` | The commands below |

Put `hereby`, `lawbook-israel`, `lawbook-tools` and `reader` beside this folder.

**To revise the rules of a law, start with [REVISING.md](REVISING.md).** The [reader](reader/README.md) has its own page.

## Correcting a law

1. Change the files under `publications/`. A correction to an old publication usually has to be repeated in the later ones of the same law.
   `python3 -B tools/survey.py LAW` lists them, and `python3 -B tools/test.py --draft` tests them before the release. `tools/draft.py` asks them a question.
2. `python3 -B tools/rebuild.py --edition "What changed and why"` rebuilds `../lawbook-israel` locally and records its new tip as `PIN` in `tools/history.py`.
3. `python3 -B tools/test.py` runs all tests, or those of the laws you name.
4. Commit here, then push both repositories. The second command prints how. This replaces a public branch, so the owner approves each release.

The same `publications/` always give the same commit IDs, so `tools/rebuild.py` with no arguments checks that the two repositories agree.

## The history of the history

A correction to an old publication changes every later commit of `lawbook-israel`, so its `main` is replaced and not extended. Two things keep track of that. The commits of this repository say what was corrected. The branch `editions` of `lawbook-israel` has one entry for each release, whose parents are the entry before it and the new `main`, so links to older commits keep working.

```sh
cd ../lawbook-israel
git log --first-parent editions     # the releases
git diff editions~1 editions        # what the last one changed
git log editions~1 -- LAW           # the history of a law as it was before
```

`main` has only legal changes. Tests passing means that the rules answer as their authors, who were language models, expected. No statute has had a legal review.

## The register

`python3 -B tools/inventory.py` counts what is covered. Add `--queue` for the missing publications of each law. The register is a dated copy, and its links do not say when a law took effect. Review the rights to redistribute the sources before making this repository public.
