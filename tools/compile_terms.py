"""Check the register's one-case vocabulary against the editions it describes."""
import argparse
from datetime import date
import gzip
import json
from pathlib import Path

from history import ROOT, require


def rows(path):
    table = {}
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip() or line.startswith('#'):
            continue
        key, *words = (s.strip() for s in line.split('|'))
        require(key and key not in table and len(words) in (1, 2) and all(words) and len(set(words)) == len(words)
                and all('$' not in w and '{' not in w and '}' not in w for w in words),
                f'Invalid or duplicate assertion in {path.name} at {n}')
        table[key] = words
    return table


def called(expr, name):
    if not isinstance(expr, list):
        return False
    if expr and expr[0] == 'call':
        return expr[1] == name
    return any(called(item, name) for item in expr)


def vocabulary(book, forms, contexts, shared, read):
    """Only an enclosing rule can select a contextual term. A publication
    date filters the vocabulary and says nothing about commencement."""
    allowed = set(forms) | set(shared)
    require(not set(forms) & set(shared), f"Duplicate shared term in {book['id']}")
    require(all(len(k.split()) == 1 for k in forms), 'Expected a single predicate name')
    versions, covered, contextual = {}, set(), set()
    for edition in book['editions']:
        doc = read(edition)
        require((doc['id'], doc['edition']) == (book['id'], edition['sha']), 'Edition mismatch')
        declarations = doc['inputs'] + doc['relations']
        names = {r['name'] for r in declarations if [s for _, s in r['roles']] == ['מקרה']}
        covered.update(names & allowed)
        overrides = {}
        rules = {r['name']: r for r in doc['relations']}
        for key, phrases in contexts.items():
            fields = key.split()
            require(len(fields) in (2, 3), f'Invalid context {key}')
            caller, term, *start = fields
            if start and date.fromisoformat(edition['date']) < date.fromisoformat(start[0]):
                continue
            if term not in names or caller not in rules:
                continue
            rule = rules[caller]
            bodies = [c['body'] for c in rule['clauses']] + [rule.get('coverage')]
            if caller not in names or not any(called(expr, term) for expr in bodies):
                continue
            require(term in allowed, f'Missing base for {key}')
            alternatives = overrides.setdefault(caller, {})
            require(term not in alternatives, f'Overlapping terms for {key}')
            alternatives[term] = phrases
            contextual.add(key)
        versions[edition['sha']] = overrides
    unused = (set(forms) - covered) | (set(contexts) - contextual)
    require(not unused, f"Stale terms for {book['id']}: {sorted(unused)}")
    return {'forms': forms, 'versions': versions}, covered


def compile_terms(destination, books, sources=(ROOT/'terms',)):
    def read(edition):
        path = destination / 'data' / (edition['file'] + '.gz')
        return json.loads(gzip.decompress(path.read_bytes()))

    common = rows(sources[0]/'common.forms')
    vocabulary_by_book, used = {}, set()
    # A later source replaces the whole vocabulary of a book.
    forms_of = {path.stem: path for source in sources for path in source.glob('*.forms')}
    for _, path in sorted(forms_of.items()):
        if path.stem == 'common':
            continue
        key = path.stem
        require(key in books, f'Unknown book {key}')
        extra = path.with_suffix('.context')
        forms = rows(path)
        contexts = rows(extra) if extra.exists() else {}
        terms, covered = vocabulary(books[key], forms, contexts, common, read)
        vocabulary_by_book[key] = terms
        used.update(covered)
    require(set(common) <= used, f'Stale common terms {sorted(set(common) - used)}')
    for path in (path for source in sources for path in source.glob('*.context')):
        require(path.stem in vocabulary_by_book, f'Missing base file for {path.name}')

    payload = {'common': common, 'books': vocabulary_by_book}
    # Data only. Keep the edition payloads and source checksums independent.
    data = json.dumps(payload, ensure_ascii=False, separators=(',', ':'))
    (destination/'assertions.js').write_text('export const assertions=' + data + '\n')
    print(len(vocabulary_by_book), 'books with case vocabulary,', len(used), 'distinct names')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('destination', type=Path)
    folder = cli.parse_args().destination
    index = json.loads((folder/'index.json').read_text())
    compile_terms(folder, {b['id']: b for b in index['books']})
