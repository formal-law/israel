"""Check the reader against publications/ before rebuilding the lawbook.

    python3 -B tools/check_draft_reader.py assignment il2000283
    python3 -B tools/check_draft_reader.py          # all titles and shared terms

Use reader IDs. Check every edition of each title. Compare latest citations
with the local lawbook-israel files when present. Citation changes and the
publisher's fallback for outdated planner words are reported for review.
All reader files are temporary. No history or release verification is run.
"""
import argparse
import gzip
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from compile_terms import compile_terms, rows, vocabulary
from history import BOOK, EVENTS, ROOT, read_event, require
from publish import compile_record, copy_assets, edition, encode, word_lists
from sections import TITLES, definitions, sections
from test import LAW, LEXICON


def drafts(ids, destination):
    mapping = json.loads((ROOT / 'inventory/mapping.json').read_text())
    names = {k: v[0] for k, v in TITLES.items()} | mapping['folders']
    known = set(names.values())
    require(len(known) == len(names), 'Duplicate reader identity')
    wanted = set(ids) or known
    require(wanted <= known, f'Unknown IDs: {sorted(wanted - known)}')
    books = {}
    data = destination / 'data'
    data.mkdir()
    for event in sorted(EVENTS.iterdir()):
        if not event.is_dir():
            continue
        if ids and not any(names.get(p.name) in wanted for p in (event / 'files').iterdir()):
            continue
        info, _, files = read_event(event)
        for folder in sorted({p.parent for p in files}):
            key = names[folder.name]
            if key not in wanted:
                continue
            book = books.setdefault(key, dict(id=key, folder=folder.name, editions=[]))
            # Event names distinguish publications even on the same day.
            job = key, event.name, files[folder / 'text.he.txt'], files[folder / 'rules.law']
            record = edition(job, LAW, LEXICON, data)
            book['editions'].append(dict(sha=event.name, date=info['published'], **record))
    require(wanted == books.keys(), f'Unpublished IDs: {sorted(wanted - books.keys())}')
    return books


def citations(book, read):
    def listing(keys):
        return ', '.join(sorted(keys)) or 'none'

    for record in book['editions']:
        doc = read(record)
        keys = {s['id'] for s in doc['sections']}
        cited = {s for r in doc['relations'] for c in r['clauses'] for s in c['sections']}
        print(f"{book['id']} {record['sha']}  {record['rules']} rules, "
              f"{len(cited)}/{len(keys)} sections cited, uncited {listing(keys - cited)}")
    # As in inventory.py, the comparison concerns the last publication only.
    old = BOOK / book['folder']
    if not old.exists():
        print('  No local baseline')
        return
    _, items = sections((old / 'text.he.txt').read_text())
    before = [item['id'] for item in items]
    rules = definitions((old / 'rules.law').read_text(), before)
    previous = {s for r in rules for s in r['sections']}
    print(f'  Latest baseline {len(previous)}/{len(before)}, '
          f'lost {listing(previous - cited)}, gained {listing(cited - previous)}')


def selected_terms(destination, books, read):
    """Only a full build can reject shared terms unused across the catalogue."""
    folder = ROOT / 'terms'
    common = rows(folder / 'common.forms')
    checked = {}
    for key, book in books.items():
        forms, context = folder / (key + '.forms'), folder / (key + '.context')
        if not forms.exists():
            require(not context.exists(), f'Missing base file for {context.name}')
            continue
        contexts = rows(context) if context.exists() else {}
        checked[key], _ = vocabulary(book, rows(forms), contexts, common, read)
    payload = encode(dict(common=common, books=checked))
    (destination / 'assertions.js').write_bytes(b'export const assertions=' + payload + b'\n')
    print(len(checked), 'selected books with case vocabulary')


def planned_words(destination, books):
    (destination / 'records').mkdir()
    sources = word_lists()
    for key, book in books.items():
        source = sources.get(book['folder'])
        if source is None:
            continue
        run = compile_record(destination, book, source)
        if run.returncode:
            errors = [line for line in run.stderr.splitlines()
                      if line.startswith('line ') or ' · disabled · ' in line]
            require(run.returncode == 1 and errors, run.stderr or f'{key} planner failed')
            print(f'{key} outdated planner words in {source.parent.name}/{source.name}, '
                  f'{len(errors)} issues, publisher will omit this list')
        else:
            print(key, 'planner words compiled,', run.stderr.count(' · review · '), 'review notes')


def check(ids):
    with TemporaryDirectory() as tmp:
        destination = Path(tmp)
        books = drafts(ids, destination)

        def read(record):
            path = destination / 'data' / (record['file'] + '.gz')
            return json.loads(gzip.decompress(path.read_bytes()))

        for book in books.values():
            citations(book, read)
        if ids:
            selected_terms(destination, books, read)
        else:
            compile_terms(destination, books)
        planned_words(destination, books)
        copy_assets(destination)
        (destination / 'index.json').write_bytes(encode(dict(books=list(books.values()))))
        run = subprocess.run(['node', ROOT / 'check-reader.mjs', destination], capture_output=True, text=True)
        require(not run.returncode, run.stderr or 'Reader check failed')
        print('Reader structure passed for', len(books), 'titles,',
              sum(len(b['editions']) for b in books.values()), 'editions')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('ids', nargs='*', metavar='ID')
    try:
        check(parser.parse_args().ids)
    except (KeyError, OSError, ValueError) as exc:
        parser.exit(1, f'{exc}\n')
