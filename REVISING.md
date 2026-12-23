# Revising the rules of a law

The rules of most laws here were written quickly, by language models, and before we knew what goes wrong. Three were then
written again and read against their text by readers who had not seen the rules before. In each, those readers found
faults that every test had missed. So expect faults in the others.

The aim is a law that is **reasonably faithful as far as language models can tell**, in the sense of the
[modelling guide](../hereby/docs/modelling.md). A law that meets it is worth more than ten that were touched. Read that guide
first, then the [language manual](../hereby/docs/books.md) and [what the language cannot do](../hereby/docs/limits.md).

## What to expect

`python3 -B tools/survey.py` counts signs of the usual faults, and `survey.py LAW` shows them for one law.

* 1,088 laws have 199,000 facts and 104,000 rules. **They will not all be revised.** Choose.
* 487 laws record no day at all. In them nothing can come too late or be over.
* In 286 laws there is an anonymous “case”. Two people or two things of one case cannot be told apart. Some of these laws
  got a “case” with links from it to people and things. That is the same fault with more words.
* **Tests that pass say little.** They were written with the rules by the same model. In a sample of 45 laws,
  one part of a rule at a time was taken out, and the tests noticed one time in five.
  `python3 -B tools/weaken.py LAW` tries this on a law.

## Which law

1. The three in `inventory/revised.json`: they still need two clean readings in a row.
2. Confirmed faults: [Civil Defence Law 22C and 24(b), Banking Ordinance 11C(a)](../hereby/experiments/planner/GAPS.md).
3. Laws that ordinary people ask about: work, housing, consumers, family, damages, traffic, benefits. The rules are meant for a
   site where people read the law in plain sentences and ask about their own situation. Take short ones first.
4. Among equals, the one with more signs.

Leave the large codes, and laws that only amend, name or repeal, until somebody asks for them.

## One law

1. **Look.** `survey.py LAW` lists the files of each edition and every test that reads the law, also in folders of other laws.
   Read the whole text and `tests/ID/REVIEW.md` (`inventory/mapping.json` has the ID). Do not start from the old rules.
2. **Have cases written from the text alone**, by an agent that has not seen the rules, with the first brief below. Commit them as
   `tests/ID/cases.md` before you write rules. Nobody edits them to fit a rule. A case that turns out wrong gets a note with the reason.
3. **Write the rules** by the guide, for every section. Say in `REVIEW.md` what is left out and why. You may take facts
   and phrases from the old rules where they fit. The keepers, used-car and lost-property laws are examples.
4. **Put the cases to the engine.** Each becomes a record (`NAME.law`), a `NAME.parts` that reads the published path, and a
   question in `NAME.contract` whose label starts with the number of the case. An answer that should stay open goes into `NAME.answers.json`.
   Have somebody who does not know the expected answers write the facts. A record that you cannot write shows what the rules are missing.
5. **Try to break it.** `weaken.py LAW` prints what no test notices. Add a case for each part that matters. Take facts out of a full record
   one at a time. Run `node ../hereby/experiments/planner/identities.mjs RULES` for participants that a rule lost sight of.
6. **Have it read blind**, with the second brief. Repeat each finding on the engine, repair it, and add a test that fails on the old rules. Then get
   *another* fresh reader. The law is ready when two in a row find no clear fault. One of them should be a model of another company; ask the owner
   to arrange that.
7. **Carry it to the other editions.** 85 laws have several. Each edition has its own text, so compare the texts first and change
   only what the amendment changed.
8. **Tidy.** `REVIEW.md` says how the text was read, what the record must supply, and what is wrong or missing, as of now. Update `inventory/revised.json`.
   If `terms/ID.forms` or `terms/ID.context` names facts that are gone, remove those rows. They work only for facts about a single case.
9. `python3 -B tools/test.py --draft` for all tests. Commit and push the branch.

Stop and report if a law takes much more than its neighbours. A fault that you cannot repair is written down, with a situation in which it shows.

## A release

Collect several laws, since every release changes all commit IDs from the first corrected publication on. Tell the owner what differs, in plain words: what the
old rules got wrong, how the text was read, and what is still open. After approval:

```sh
python3 -B tools/rebuild.py --edition "What changed"    # local
python3 -B tools/test.py
python3 -B tools/publish.py NEW_FOLDER                  # the reader still builds. It stops at stale rows in terms/
node check-reader.mjs NEW_FOLDER
```

Commit, then push both repositories with the command that `rebuild.py` printed.

## Two briefs

Give an agent the file and nothing about earlier findings. Do not tell it what you expect.

**For cases.** “Read this enacted text: FILE. Do not open any other file about this law. Write pairs of situations that differ in one thing
and should be answered differently, or that look different and should be answered alike. Cover every sentence, exception and limit. Include two people, two things
or two events in one situation, the same events in another order, the last day and the day after, and a fact that nobody knows.
For each situation give the facts, one question, the answer (yes, no, undecided, or disputed with both readings) and the section it rests on.
Facts that you do not list are known not to hold. Say so where the text leaves something to a judge.”

**For a reading.** “Compare these rules, FILE, with the enacted text, FILE, clause by clause. Do not open tests, reviews, other notes or the git history of this law.
I want situations that can really occur, that can be written with the facts the rules take, and in which the answer is one that the text does not support. Look for
events in the wrong order, states that never end, two people or things confused, a condition missing from one of several parallel grounds, and missing facts that are silently decided.
Run each on the engine with a small record before you report it. For each give the section, the line, the situation, the answer of the rules, and what the text says.
List points that can be read either way separately, in one line each. No remarks on style.”

The engine: `law ask FILE.parts 'conclusion(args)'` and `law why`, with a `FILE.parts` of two lines, as in `tests/lost/lost.parts`.
