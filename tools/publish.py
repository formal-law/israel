"""Build per-edition reading data from an independently verified publication journal."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import gzip
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from history import BOOK, PIN, ROOT, publications, require
from register_adapter import verified_history
from sections import TITLES, sections, definitions, references, calendar_rule
from compile_terms import compile_terms

ENGINE = ROOT.parent/'hereby'
PLANNER = ENGINE/'experiments/planner'


def encode(data):
    return json.dumps(data,ensure_ascii=False,separators=(',',':')).encode()


def edition(job, law, lexicon, dest):
    slug, sha, text, rules = job
    try:
        title, items = sections(text.decode())
        keys = [row['id'] for row in items]
        source = rules.decode()
        with TemporaryDirectory() as tmp:
            path = Path(tmp)/'rules.law'
            path.write_bytes(rules)
            result = subprocess.run([law,'--lexicon',lexicon,'structure',path],capture_output=True)
        require(not result.returncode, result.stderr.decode()[:300] or result.stdout.decode()[:300])
        doc = json.loads(result.stdout)
        require(doc['format']=='hereby.structure/1','Unexpected document version')
        lines = source.splitlines()
        rows = definitions(source,keys)
        require([r['name'] for r in rows]==[r['name'] for r in doc['relations']], 'Heading mismatch')
        for rel,row in zip(doc['relations'],rows):
            rel['line'] = row['line']
            if calendar_rule(lines, row, rel):
                rel['library'] = 'calendar'
            for clause in rel['clauses']:
                label = clause['label']
                clause['sections'] = [] if label == row.get('calendar') else references(label.split()[0], keys)
        doc.update(title=title, sections=items, source=source, text=text.decode(), edition=sha, id=slug)
        data = gzip.compress(encode(doc),compresslevel=5,mtime=0)
        digest = sha256(data).hexdigest()
        (dest/(digest+'.gz')).write_bytes(data)
        return dict(file=digest,title=title,rules=len(rows),sections=len(items))
    except Exception as exc:
        identity = sha if '-' in sha else sha[:8]  # draft publication name or release commit
        raise ValueError(f'{slug} {identity}: {exc}') from exc


def word_lists():
    collections = [('sample.json','words'),('transfer.json','words-transfer'),('whole.json','words-whole')]
    # A list for a whole law replaces the list for its sampled rules.
    return {item['book']:PLANNER/words/f'{i:02}.txt' for sample,words in collections
            for i,item in enumerate(json.loads((PLANNER/sample).read_text()),1)}


def compile_record(destination,book,source):
    latest = book['editions'][-1]['file']
    target = destination/'records'/(book['id']+'.json')
    with TemporaryDirectory() as tmp:
        structure = Path(tmp)/'structure.json'
        structure.write_bytes(gzip.decompress((destination/'data'/(latest+'.gz')).read_bytes()))
        result = subprocess.run(['node',PLANNER/'words.mjs',source,structure,
                                 '--out',target],capture_output=True,text=True)
    if result.returncode:
        target.unlink(missing_ok=True)
    return result


def compile_records(destination,books,names):
    """Compile each annotator's words against the latest structure of its book."""
    (destination/'records').mkdir(exist_ok=True)
    work = word_lists()
    outdated = []
    for book,source in work.items():
        key = names[book]
        result = compile_record(destination,books[key],source)
        if result.returncode:
            outdated.append(key)
        else:
            print(key,result.stderr,sep=': ',end='',flush=True)
    # The words were written for rules that have since been reworked. The reader words such a book without them.
    print(len(work)-len(outdated),'books with their own words. Outdated words:',*outdated or ['none'])
    for script in ['planner.mjs','languages.mjs','contract.mjs','outputs.mjs']:
        shutil.copyfile(PLANNER/script,destination/script)


def build(destination,law,lexicon,examples=None):
    require(not destination.exists(), 'Use a new destination')
    mapping = json.loads((ROOT/'inventory/mapping.json').read_text())
    names = {k:v[0] for k,v in TITLES.items()} | mapping['folders']
    require(len(names)==len(set(names.values())), 'Duplicate reader identity')
    books = {}
    tasks = []
    history = verified_history(BOOK,publications(),PIN)
    for sha,(info,_,files) in history:
        for folder in sorted({path.parent for path in files}):
            key = names[folder.name]
            book = books.setdefault(key,dict(id=key,folder=folder.name,
                supplement=mapping['supplements'].get(key),editions=[]))
            book['editions'].append(dict(sha=sha,date=info['published'],citation=info['citation'],
                                         url=info['source'],act=info['title']))
            tasks.append((key,sha,files[folder/'text.he.txt'],files[folder/'rules.law']))
    require(set(books)==set(names.values()),'Unpublished title')
    for path in sorted(examples.glob('*.law')) if examples else []:
        # The browser test needs rules that do not change when a law is revised.
        require(path.stem in books,f'Unknown book {path.stem}')
        last = max(i for i,task in enumerate(tasks) if task[0]==path.stem)
        tasks[last] = (*tasks[last][:3],path.read_bytes())
    dest = destination/'data'
    dest.mkdir(parents=True,exist_ok=True)
    failed = []
    with ThreadPoolExecutor(4) as pool:
        jobs = [(job,pool.submit(edition,job,law,lexicon,dest)) for job in tasks]
        for i,((key,sha,_,_),future) in enumerate(jobs,1):
            try:
                record = next(e for e in books[key]['editions'] if e['sha']==sha)
                record.update(future.result())
            except ValueError as exc:
                print(exc,flush=True)
                failed.append(key)
            if i%200==0:print(i,'editions processed',flush=True)
    require(not failed,f'{len(failed)} editions failed')
    index = dict(pin=PIN,publications=len(history),books=list(books.values()))
    copy_assets(destination)
    compile_terms(destination,books,[ROOT/'terms',*([examples] if examples else [])])
    compile_records(destination,books,names)
    (destination/'index.json').write_bytes(encode(index))
    print(len(books),'documents',len(tasks),'editions')


def copy_assets(destination):
    for asset in (ROOT/'reader').iterdir():
        if asset.suffix in {'.js','.html','.css','.ttf'} or asset.name=='OFL.txt':
            shutil.copyfile(asset,destination/asset.name)
    for script in ['distinctions.mjs','keys.mjs','scope.mjs','reading.mjs']:
        shutil.copyfile(ROOT.parent/'lawbook-tools'/script,destination/script)
    for script in ['structure.js','plan.js','subjects.mjs','declarations.js','layout.js','atom.js','vocabulary.js','hebrew-terms.js','descriptions.js','measurements.js','attributes.js','relationships.js','fields.js','hebrew.js','prose.js','inflection.js','verbs.js']:
        shutil.copyfile(ROOT.parent/'reader/register'/script,destination/script)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination',type=Path)
    parser.add_argument('--law',type=Path,default=ENGINE/'.lake/build/bin/law')
    parser.add_argument('--lexicon',type=Path,default=ENGINE/'lexicons/he.txt')
    parser.add_argument('--examples',action='store_true',help='for browser.cjs only: the laws in reader/examples/ have the rules given there')
    args=parser.parse_args()
    build(args.destination,args.law,args.lexicon,ROOT/'reader/examples' if args.examples else None)
