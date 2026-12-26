#!/usr/bin/env python3
"""Check inventory/comparisons.md against Git or append first results from new score logs.

Run at the root of the Israeli law repository. See REVISING.md for the capture procedure.
No engine or sibling checkout is needed. An observed disagreement cannot be reconstructed
from its contract, which asserts the expected answer. Only --logs imports observations.
"""
import argparse
import ast
import hashlib
import json
import re
import subprocess
import sys
from functools import cache
from pathlib import Path

INTRO = """# First comparison outcomes

Each row corresponds to one row of the pilot. A difference gives the question number and expected → observed answer. Disputes give only the observed answer. Open means undecided. All remaining numbered questions matched their written answer except the skips and failures, which together make up the gaps.

Skips have reasons in the snapshot's `skips.txt`. Failures show the written answer, Boolean parameters needed / allowed and the commit preserving the attempt. They returned no answer. An unknown engine means the first run did not record an executable digest.

Use the snapshot's `tests/ID/` for the questions, numbered facts, manifests and contracts. Use its `publications/EDITION/files/` for the draft. For a chapter use the books in the manifest. Civil Defence (il2000278) changed at `057ef43a` between the two commits. The first run’s exact rule version remains unknown. Separate replays of the 61 answered questions on both versions reproduced the same results, including the four differences. Replays do not change the first comparison.

These are model comparisons. No lawyer has checked the readings. Contracts preserve expectations and choices on disputes. The original score logs supply the observed differences, which Git alone cannot verify.

| Folder | Logged start | Snapshot | Draft editions | Differences | Disputed | Skips | Failed attempts | Engine SHA-256 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
"""
ROW = r'^\| \[.*?\]\(\.\./tests/([a-z0-9_-]+)/REVIEW\.md\) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| ([0-9a-f]{7,40}) \|$'
OUTCOME = r'(yes|no|open)'
QUESTIONS = r'^\*\*(\d+)\.\*\*'
HEADINGS = r'^\s*# *(\d+)\s*$'
LEX = ' lexicon ../../../hereby/lexicons/he.txt'
CLAIM = {'yes': '{}', 'no': 'not ({})', 'open': 'across some record ({0}) and across some record (not ({0}))'}
# The logged start and comparison bracket one material edit. Do not resolve it by rerunning.
CIVIL = ('il2000278', '52ac6e4b31c7', 'e2feed2', '2024-03-21-3185-0638',
         'cf78d1e3edcad63c5ca611ab8eac46f8c90d9e57', '8918c2e8d66567e3c7c8a32793ae681c0813f725')


def need(ok, message):
    if not ok:
        raise ValueError(message)


def git(*args, data=None):
    return subprocess.check_output(['git', *args], input=data, stderr=subprocess.DEVNULL)


def commit(prefix):
    """Resolve only a literal commit ID, never an option, revision expression or branch."""
    need(re.fullmatch(r"[0-9a-f]{7,40}", prefix), "invalid commit ID")
    oid = git("rev-parse", "--verify", "--end-of-options", prefix + "^{commit}").decode().strip()
    need(oid.startswith(prefix), "commit ID shadowed by another reference")
    return oid


def title_for(tip, law):
    """Read both frozen title maps without importing historical Python code."""
    names = json.loads(git("cat-file", "blob", tip + ":inventory/mapping.json"))["folders"]
    if law not in names.values():
        for stmt in ast.parse(git("cat-file", "blob", tip + ":tools/sections.py")).body:
            if isinstance(stmt, ast.Assign) and getattr(stmt.targets[0], "id", None) == "TITLES":
                names.update({name: item[0] for name, item in ast.literal_eval(stmt.value).items()})
    titles = [title for title, code in names.items() if code == law]
    need(len(titles) == 1, "missing or ambiguous title in snapshot")
    return titles[0]


def files(tip, folder):
    """Read only committed regular files. Never run code from an old revision."""
    names = {}
    for line in git('ls-tree', '-rz', tip, folder).decode().split('\0')[:-1]:
        meta, path = line.split('\t', 1)
        if meta.startswith('100') and path.endswith(('.md', '.law', '.parts', '.json', '.contract', '.facts', '.txt')):
            names[path.removeprefix(folder)] = meta.split()[-1]
    data = git('cat-file', '--batch', data=''.join(x + '\n' for x in names.values()).encode())
    pos = 0
    for path, oid in names.items():
        end = data.index(b'\n', pos)
        obj, kind, size = data[pos:end].decode().split()
        need((obj, kind) == (oid, 'blob'), 'unexpected object')
        pos = end + 1 + int(size) + 1
        names[path] = data[end + 1:pos - 1].decode()
    return names


@cache
def editions(tip):
    result = {}
    for line in git('ls-tree', '-rz', tip, 'publications').decode().split('\0')[:-1]:
        if line.endswith('/rules.law'):
            meta, path = line.split('\t', 1)
            _, edition, location, title, _ = path.split('/')
            need(location == "files" and meta.startswith("100"), "invalid draft rule entry")
            result.setdefault(title, {})[edition] = meta.split()[-1]
    return result


def manifest(docs, stem, law):
    lines = docs[stem + '.parts'].splitlines()
    need(lines and lines[-1] == 'record ' + stem + '.law' + LEX, 'wrong record in ' + stem)
    books = [line.removeprefix('book ').removesuffix(LEX) for line in lines[:-1]]
    need(lines[:-1] == ['book ' + x + LEX for x in books], 'malformed books')
    header = re.match(r'# slice ([\w-]+)\.slices\.json ([\w-]+)\n', docs[stem + '.facts'])
    if not header:
        need(not re.search(r'^\s*#\s*slice\b', docs[stem + '.facts'], re.M), 'unexpected chapter header')
        need(len(books) == 1 and books[0].startswith('../../../lawbook-israel/'), 'expected a single ordinary book')
        return books[0], None
    name, group = header.groups()
    receipt = json.loads(docs[name + '.slices.json'])
    if name == law:
        need(receipt['book'].startswith('../../../lawbook-israel/'), 'wrong latest chapter reference')
    else:
        need(receipt['book'].startswith(f'../../publications/{name}/files/'), 'wrong pinned chapter reference')
    need(re.fullmatch(r'[0-9a-f]{64}', receipt['rules']), 'invalid chapter rule digest')
    prefix = name + '.units/'
    spec = docs[prefix + 'split.json']
    need(hashlib.sha256(spec.encode()).hexdigest() == receipt['spec'], 'split receipt mismatch')
    selected = json.loads(spec)['assemblies'][group]['books']
    need(selected and all(re.fullmatch(r'[\w-][\w.-]*\.law', x) for x in selected), 'invalid chapter names')
    need(books == [prefix + x for x in selected], 'wrong chapter books')
    for path in selected:
        need(hashlib.sha256(docs[prefix + path].encode()).hexdigest() == receipt['files'][path], 'chapter mismatch')
    return receipt['book'], receipt['rules']


def verify_rule(law, start, tip, ref, receipt, expected_title):
    m = re.fullmatch(r'(?:\.\./\.\./\.\./lawbook-israel|\.\./\.\./publications/([\w-]+)/files)/([^/]+)/rules\.law', ref)
    need(m, 'unexpected book path')
    pin, title = m.groups()
    need(title == expected_title, 'manifest points to another law')
    before, after = editions(start)[title], editions(tip)[title]
    edition = pin or max(after)
    need(re.fullmatch(r"[\w-]+", edition), "invalid publication folder")
    obj = after[edition]
    if receipt is not None:
        need(hashlib.sha256(git('cat-file', 'blob', obj)).hexdigest() == receipt, 'edition receipt mismatch')
    if (pin or max(before)) != edition or before.get(edition) != obj:
        need((law, start[:12], tip[:7], edition, before.get(edition), obj) == CIVIL,
             'rules changed between logged start and comparison')
        print(law + ' has different rules at start and snapshot. Rule identity unverified.', file=sys.stderr)
        edition += ' (changed)'
    return edition


def questions(source):
    numbers = list(map(int, re.findall(QUESTIONS, source, re.M)))
    q = re.findall(r'^\*Question:\* *(.+?)\s*$', source, re.M)
    a = re.findall(r'^\*Answer:\* *\*\*(Yes|No|Disputed|Undecided)\.?\*\*', source, re.M)
    need(numbers == list(range(1, len(numbers) + 1)) and len(q) == len(a) == len(numbers), 'broken numbering')
    expected = {i:v.lower().replace('undecided', 'open') for i, v in zip(numbers, a)}
    labels = {i:str(i) + (' (disputed)' if expected[i] == 'disputed' else '') + ' ' + text for i, text in zip(numbers, q)}
    return expected, labels


def from_log(run, expected, labels):
    """Use only the first score. Unknown failures and partial summaries stop generation."""
    diff, choices, failed, totals, sources = {}, {}, {}, {}, {}
    for line in (run / 'score.log').read_text().splitlines():
        filename, text = line.split(': ', 1)
        if m := re.fullmatch(r'(\d+) of (\d+) unexpected; .+', text):
            need(filename not in totals, 'duplicate file summary')
            totals[filename] = tuple(map(int, m.groups()))
            continue
        if m := re.fullmatch('expected ' + OUTCOME + ', got ' + OUTCOME + r': ((\d+) .+)', text):
            exp, got, label, number = m.groups()
            n = int(number)
            need(exp == expected[n] and got != exp, 'bad recorded difference')
            diff[n] = got
        elif m := re.fullmatch('disputed, now ' + OUTCOME + r': ((\d+) .+)', text):
            got, label, number = m.groups()
            n = int(number)
            choices[n] = got
        elif m := re.fullmatch(r'((\d+) .+): query needs (\d+) Boolean parameters, enumeration limit is (\d+)', text):
            label, number, used, limit = m.groups()
            n = int(number)
            failed[n] = (int(used), int(limit))
        else:
            raise ValueError('unexpected score line or execution failure, inspect the original log')
        need(n not in sources and labels[n] == label, 'wrong or repeated score label')
        sources[n] = filename
    return diff, choices, failed, totals, sources


def from_row(row):
    diff, choices, failed = {}, {}, {}
    for item in row[4].split(', ') if row[4] != '—' else []:
        number, _, _, got = item.split()
        diff[int(number)] = got
    for item in row[5].split(', ') if row[5] != '—' else []:
        number, got = item.split()
        choices[int(number)] = got
    for item in row[7].split(', ') if row[7] != '—' else []:
        number, _, counts, _ = item.split()
        failed[int(number)] = tuple(map(int, counts.split('/')))
    return diff, choices, failed, None, {}


def verify_batches(docs, expected, labels, diff, choices, law):
    cases, totals, rules = {}, {}, set()
    for path in sorted(docs):
        if not path.endswith('.facts'):
            continue
        if not path.startswith('cases-'):
            need(not re.search(HEADINGS, docs[path], re.M), 'unexpected numbered record')
            continue
        stem = path[:-6]
        rules.add(manifest(docs, stem, law))
        sections = re.split(HEADINGS, docs[path], flags=re.M)
        numbers = list(map(int, sections[1::2]))
        generated = docs[stem + '.law']
        need(generated.startswith('# Written by tools/cases.py from ' + path + '. Change that file.\n'), 'wrong record source')
        need(numbers and list(map(int, re.findall(HEADINGS, generated, re.M))) == numbers, 'record numbers')
        need(not re.search(r'^\s*##', docs[path], re.M) and not re.search(r'^\s*\?', sections[0], re.M), 'mixed questions')
        contracts = []
        for index, (n, body) in enumerate(zip(numbers, sections[2::2]), 1):
            need(n not in cases and n in expected, 'unknown or duplicate case')
            cases[n] = path
            query, = re.findall(r'^\s*\?\s*(\S[^\n]*)', body, re.M)
            if expected[n] == 'disputed':
                need(choices.get(n) in CLAIM, 'missing or invalid disputed answer')
            answer = choices[n] if expected[n] == 'disputed' else expected[n]
            expression = CLAIM[answer].format(query.strip())
            label = labels[n].replace('"', '""')
            contracts.append(f'define case{index}()\n  under "{label}" if {expression}\n')
        need(''.join(contracts) == docs[stem + '.contract'], 'contract does not match ' + stem)
        totals[path] = (sum(n in diff for n in numbers), len(numbers))
    return cases, totals, rules


def comparison(head, law, snapshot, counts, run, saved):
    need(re.fullmatch(r'[a-z0-9][a-z0-9_-]*', law), 'invalid test folder')
    need(re.fullmatch(r'[0-9a-f]{7,40}', snapshot), 'invalid snapshot ID')
    if saved is not None:
        need(len(saved) == 9 and saved[0] == law and saved[2] == snapshot, 'wrong saved folder or snapshot')
        start_id, engine = saved[1], saved[8]
        need(re.fullmatch(r'[0-9a-f]{12}', start_id), 'bad logged start')
    else:
        start_id = (run / 'start').read_text().strip()
        need(re.fullmatch(r'[0-9a-f]{40}', start_id), 'bad logged start')
        digest = run / 'engine.sha256'
        engine = digest.read_text().strip() if digest.exists() else 'unknown'
    need(re.fullmatch('unknown|[a-f0-9]{64}', engine), 'bad engine identifier')
    start, tip = commit(start_id), commit(snapshot)
    git('merge-base', '--is-ancestor', start, tip)
    git('merge-base', '--is-ancestor', tip, head)
    folder = 'tests/' + law + '/'
    docs = files(tip, folder)
    source = docs['cases.md']
    for ref in (start, head):
        need(git('show', ref + ':' + folder + 'cases.md') == source.encode(), 'original questions changed')
    expected, labels = questions(source)
    diff, choices, failures, logged, sources = from_row(saved) if saved else from_log(run, expected, labels)
    cases, totals, refs = verify_batches(docs, expected, labels, diff, choices, law)
    need(refs, 'no manifest from which to identify the draft')
    if any(receipt for _, receipt in refs):
        # The executable chapter books must also be unchanged across both commits.
        changed = git('diff', '--name-only', start, tip, '--', folder + '*.units/*', folder + '*.slices.json')
        need(not changed, 'chapter files changed between logged start and snapshot')
    title = title_for(tip, law)
    editions_used = sorted(verify_rule(law, start, tip, ref, receipt, title) for ref, receipt in refs)
    if logged is not None:
        need(logged == totals, 'incomplete or inconsistent per-file score summaries')
        need(all(cases[n] == sources[n] for n in diff.keys() | choices.keys()), 'score linked to wrong file')
    need({n for n in cases if expected[n] == 'disputed'} == choices.keys(), 'disputed result missing or wrong')
    need(all(n in cases and expected[n] != got and n not in choices and got in CLAIM for n, got in diff.items()), 'invalid difference')

    skipped = set()
    for line in docs.get('skips.txt', '').splitlines():
        if line.strip():
            number, why = line.split(':', 1)
            n = int(number)
            need(n not in skipped and n not in cases and why.strip(), 'duplicate or unexplained skip')
            skipped.add(n)
    need(cases.keys() | skipped == expected.keys(), 'incomplete coverage')
    observed = [len(expected), len(cases) - len(diff) - len(choices), len(diff), len(choices), len(skipped)]
    need(observed == counts, 'totals differ from the first comparison in pilot.md')

    failed = []
    for n, (used, limit) in sorted(failures.items()):
        filename = f'cases-{n:03d}-{n:03d}.facts'
        need(n in skipped and used > limit > 0 and sources.get(n, filename) == filename, 'execution failure not isolated')
        refs = git('log', '--format=%H', '--diff-filter=A', start + '..' + tip, '--', folder + filename).decode().splitlines()
        original, = refs
        attempt = git('show', original + ':' + folder + filename).decode()
        need(re.findall(HEADINGS, attempt, re.M) == [str(n)], 'original attempt differs')
        need(git('show', original + ':' + folder + 'cases.md') == source.encode(), 'different questions for attempt')
        need(not any(filename[:-6] + ext in docs for ext in ['.facts', '.law', '.contract', '.parts']), 'failure has a record')
        reason, = [line for line in docs['skips.txt'].splitlines() if line.startswith(f'{n}:')]
        need(f'{used} Boolean parameters' in reason and f'limit is {limit}' in reason, 'failure details differ')
        failed.append(f'{n} {expected[n]} {used}/{limit} @{original[:8]}')
    need({int(n) for n in re.findall(r'^(\d+): .*Boolean parameters', docs.get('skips.txt', ''), re.M)} == failures.keys(), 'missing failure')

    differences = [f'{n} {expected[n]} → {got}' for n, got in sorted(diff.items())]
    disputes = [f'{n} {got}' for n, got in sorted(choices.items())]
    groups = [editions_used, differences, disputes, [str(n) for n in sorted(skipped - failures.keys())], failed]
    row = [law, start[:12], snapshot, *[', '.join(items) or '—' for items in groups], engine]
    need(not saved or row == saved, 'row differs from frozen evidence')
    return row


def markdown(rows):
    return INTRO + ''.join('| ' + ' | '.join(row) + ' |\n' for row in rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--logs', type=Path, help='generate new rows from first-run folders, writing Markdown to stdout')
    mode.add_argument('--check', type=Path, help='verify saved Markdown with Git only')
    parser.add_argument('--previous', type=Path, help='with --logs, retain these rows unchanged and import only new rows')
    args = parser.parse_args(argv)
    need(not args.previous or args.logs, '--previous requires --logs')
    head = git('rev-parse', 'HEAD').decode().strip()
    pilot = git('show', head + ':inventory/pilot.md').decode()
    claims = re.findall(ROW, pilot, re.M)
    totals = re.search(r'^\| Total \| (.*) \| \|$', pilot, re.M)
    need(totals and claims and len(claims) == len(set(x[0] for x in claims)), 'missing or duplicate rows')
    numbers = [int(x.replace(',', '')) for x in totals[1].split(' | ')]
    need([sum(int(row[i]) for row in claims) for i in range(1, 6)] == numbers, 'pilot total mismatch')
    previous = args.check or args.previous
    old = []
    if previous:
        text = previous.read_bytes().decode()
        old = [line[2:-2].split(' | ') for line in text.splitlines() if line.startswith('| ')][2:]
        need(text == markdown(old), 'malformed comparison document')
        need(len(old) <= len(claims) and (not args.check or len(old) == len(claims)), 'missing or extra rows')
    result = []
    for i, (law, *counts, tip) in enumerate(claims):
        run = args.logs / law if args.logs else None
        try:
            result.append(comparison(head, law, tip, list(map(int, counts)), run, old[i] if i < len(old) else None))
        except (KeyError, IndexError, OSError, subprocess.CalledProcessError, TypeError, ValueError) as error:
            detail = str(error) if type(error) is ValueError else type(error).__name__
            raise ValueError(law + ': ' + detail) from None
    if args.check:
        print(f'Checked {len(result)} rows, {numbers[0]} questions, {numbers[2]} differences, {numbers[3]} disputes and {numbers[4]} gaps.')
    else:
        sys.stdout.write(markdown(result))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
