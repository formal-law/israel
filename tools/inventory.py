"""Compare the recorded lawbook to a dated Knesset primary-law inventory."""
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
import argparse
import json
import math
import time
from urllib.parse import quote
from urllib.request import urlopen

from history import ROOT, EVENTS, require

BASE = 'https://knesset.gov.il/Odata/ParliamentInfo.svc/'
FOLDER = ROOT/'israel/inventory'
SNAPSHOT = FOLDER/'register.json'
ACTIVE = 6079
BILL = 2


def rows(table, query=''):
    # The service leaves the JSON format out of its relative next-page links.
    url = table+'?$format=json'+query
    seen = set()
    while url:
        require(url.startswith(table+'?') and url not in seen, f'Unexpected pagination for {table}')
        seen.add(url)
        for n in range(3):
            try:
                with urlopen(BASE+url, timeout=45) as response:
                    data = json.load(response)
                break
            except (OSError, ValueError):
                if n == 2:
                    raise
                time.sleep(n+1)
        yield from data['value']
        url = data.get('odata.nextLink')
        if url and '$format=' not in url:
            url += '&$format=json'


def download(mapping):
    parents = list(rows('KNS_IsraelLaw'))
    bindings = list(rows('KNS_LawBinding'))
    wanted = set(mapping['parents'].values())
    ids = sorted({b['LawID'] for b in bindings if b['IsraelLawID'] in wanted and b['LawTypeID']==BILL})
    bills = []
    for i in range(0, len(ids), 8):
        clause = ' or '.join('BillID eq '+str(key) for key in ids[i:i+8])
        bills.extend(rows('KNS_Bill', '&$select=BillID,Name,PublicationDate,MagazineNumber,PageNumber,PublicationSeriesID&$filter='+quote(clause)))
    return snapshot(mapping, parents, bindings, bills)


def snapshot(mapping, parents, bindings, bills):
    index = {r['IsraelLawID']: r for r in parents}
    require(len(index)==len(parents) and len({b['LawBindingID'] for b in bindings})==len(bindings),
            'Duplicated API page')
    links = defaultdict(set)
    for row in bindings:
        key = row['IsraelLawID']
        require(key in index, f'Unknown parent law {key}')
        links[key].add((row['LawTypeID'],row['LawID']))
    require(all(r['LawValidityDesc']=='תקף' for r in parents if r['LawValidityID']==ACTIVE), 'Recheck status codes')
    active = [dict(id=k, name=r['Name'].strip(), published=(r['PublicationDate'] or '')[:10],
                   links=sorted(links[k])) for k,r in sorted(index.items()) if r['LawValidityID']==ACTIVE]
    wanted = {i for k in mapping['parents'].values() for t,i in links[k] if t==BILL}
    publications = {str(b['BillID']): [b['PublicationDate'][:10], b['MagazineNumber'], b['PageNumber']]
                    for b in bills if b['BillID'] in wanted and b['PublicationSeriesID']==6071}
    require(set(map(int,publications))==wanted,'Reconcile missing bill or publication series')
    return dict(asOf=date.today().isoformat(), statuses=dict(Counter(r['LawValidityDesc'] for r in parents)),
                bindingRows=len(bindings), parents=active, bills=publications)


def report(register, mapping, books, events, *, folders=None, queue=False):
    from register_adapter import reconcile
    parents = mapping['parents']
    require(set(parents)=={b['id'] for b in books if b['topic']!='temporary'},'Map new statute to a Knesset ID')
    owner = parents | {name:parents[key] for name,key in mapping['supplements'].items()}
    require(set(owner)=={b['id'] for b in books}, 'Reconcile supplementary documents')
    registry = {p['id']:p for p in register['parents']}
    require(len(registry)==len(register['parents'])==register['statuses']['תקף'] and len(set(parents.values()))==len(parents),
            'Check active inventory and statute IDs')
    require(set(parents.values()).union(mapping['next']) <= registry.keys(), 'Reconcile validity status')
    require(len(set(mapping['next']))==len(mapping['next']) and not set(mapping['next']).intersection(parents.values()),
            'Remove started or duplicate statutes from the queue')
    require(all(p['links'] for p in registry.values()), 'Active law with no linked publications')
    # Count only the affected parents actually present in the local snapshot.
    # Match by parent, publication date, issue and starting page of the act.
    journal = []
    started = set()
    corrections = dict(mapping["corrections"])
    specific = {k:dict(v) for k,v in mapping.get("publicationBindings",{}).items()}
    owner_names = {v:k for k,v in parents.items()}
    if folders is None:
        folders = sorted(f for f in EVENTS.iterdir() if f.is_dir())
    for folder, event in zip(folders, events, strict=True):
        affected_links = {}
        journal.append((event['sha'], affected_links))
        day, issue, page = folder.name.rsplit('-',2)
        if folder.name in ('2010-03-03-2232-0406a','2010-03-03-2232-0406b','1976-04-09-0806-0154b','2007-03-28-2090-0158b'):
            page=page[:-1]
        require(day==event['published'], 'Unordered event catalogue')
        # Published correction notices are separate editions. The register
        # attaches them to an existing bill without a new LawBinding row.
        if folder.name in corrections:
            affected,source=corrections.pop(folder.name)
            slugs=affected if isinstance(affected,list) else [affected]
            require(slugs and sorted(event['books'])==sorted(slugs) and event['source']==source and
                    all(parents[slug] in started for slug in slugs), f'Reconcile correction {folder.name}')
            for slug in slugs: affected_links[parents[slug]] = []
            continue
        for parent in {owner[k] for k in event['books']}:
            started.add(parent)
            affected_links[parent] = []
            slug=owner_names[parent]
            special=specific.get(folder.name,{}).pop(slug,None)
            if special:
                require(special['published']==day and special['source']==event['source'] and
                        special['series'] and special['issue'] and special['page'] and len(special['packet'])==64,
                        'Check special publication '+folder.name)
                binding=special['binding']
                if binding is None:
                    require(special.get('basis') and special.get('document'),'Explain unbound enactment')
                else:
                    require(binding[0] in (6000,6002),'Check separate publication link')
                    affected_links[parent].append(tuple(binding))
                continue
            possible = []
            for kind, key in registry[parent]['links']:
                if kind!=BILL:
                    continue
                if str(key) in mapping.get('otherSeries',{}):
                    prior=mapping['otherSeries'][str(key)]
                    require(prior[:2]==[parent,6075] and prior[2]<'2000-01-01','Review annual budget series')
                    continue
                published, number, start = register['bills'][str(key)]
                from printed_coordinates import printed
                published,number,start=printed(key,(published,number,start),table=mapping.get('printedCoordinates',{}))
                override = mapping['gazetteOverrides'].get(str(key))
                if override and number == override['listed'] and event['source']==override['source']:
                    number = override['issue']
                if (published,number,start)==(day,int(issue),int(page)):
                    possible.append((kind,key))
            require(len(possible)==1, f'Reconcile {folder.name} with {parent}')
            affected_links[parent].append(possible[0])
    require(not corrections, 'Missing gazette corrections')
    require(not any(specific.values()), 'Missing separately documented publication')
    require(started==set(parents.values()), 'A mapped statute has no publication')
    status = reconcile(
        {key: list(map(tuple, row['links'])) for key, row in registry.items()},
        journal, {parents[slug]: note['edition'] for slug, note in mapping['reviews'].items()})
    local = {v:k for k,v in parents.items()}
    data = []
    sections = references = definitions = 0
    for p in registry.values():
        parent = p['id']
        slug = local.get(parent)
        entry = dict(id=parent, name=p['name'], total=len(p['links']), recorded=len(p['links'])-len(status[parent].missing))
        if slug:
            entry['book'] = slug
            latest = next(b for b in books if b['id']==slug)['versions'][-1]
            keys = {s['id'] for s in latest['sections']}
            cited = {k for rule in latest['rules'] for k in rule['sections']}
            entry['unlinked'] = sorted(keys-cited)
            sections += len(keys)
            references += len(cited & keys)
            definitions += len(latest['rules'])
        data.append(entry)
    # An audit is a separate, edition-specific record. Citation coverage,
    # executed examples and successful compilation cannot certify a statute.
    reviewed = []
    for slug, note in mapping['reviews'].items():
        parent = parents[slug]
        if status[parent].complete and status[parent].review=='current':
            evidence=(FOLDER/note['file']).resolve()
            require(evidence.is_relative_to(FOLDER) and evidence.is_file() and evidence.read_text().strip(),
                    'Missing signed-off review')
            reviewed.append(parent)
    if queue:
        return dict(asOf=register['asOf'], tip=events[-1]['sha'] if events else None,
                    pending=[dict(id=k, name=registry[k]['name'], latest=v.latest, missing=v.missing,
                                  review=v.review, reviewedAt=v.reviewed_at)
                             for k,v in status.items() if not v.complete or v.review!='current'])
    return dict(asOf=register['asOf'], titles=data, next=mapping['next'], reviewed=reviewed,
                laws=len(parents), total=len(data), publications=len(events), corrections=len(mapping["corrections"]),
                recorded=sum(r['recorded'] for r in data), links=sum(r['total'] for r in data),
                sections=sections,cited=references,definitions=definitions)


def coverage(books, events):
    return report(json.loads(SNAPSHOT.read_text()),json.loads((FOLDER/'mapping.json').read_text()),books,events)


def main():
    from sections import TITLES, sections, definitions
    from history import read_event, BOOK
    from register_adapter import verified_history
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--events',type=Path,default=EVENTS,help='journal matching the published checkout')
    parser.add_argument('--queue',action='store_true',help='emit missing links and review status as JSON')
    parser.add_argument('--refresh',action='store_true',help='download and validate the primary-law index before replacing the local snapshot')
    parser.add_argument('--rate',type=int,nargs='+',default=[25,50,100],help='assumed additional current titles per week')
    args=parser.parse_args()
    mapping=json.loads((FOLDER/'mapping.json').read_text())
    TITLES = dict(TITLES, **{k:(v,'','primary') for k,v in mapping.get('folders',{}).items()})
    reg=download(mapping) if args.refresh else json.loads(SNAPSHOT.read_text())
    folders=sorted(f for f in args.events.iterdir() if f.is_dir())
    books=[]; events=[]; latest={}
    journal=(read_event(folder) for folder in folders)
    try:
        verified = verified_history(BOOK,journal)
    except ValueError as exc:
        parser.error(f'{exc}. Use --events with a frozen journal matching the checkout.')
    for sha,(meta,_,files) in verified:
        latest.update(files)
        events.append(dict(**meta,sha=sha,books=sorted({TITLES[p.parts[0]][0] for p in files})))
    for key,(slug,_,topic) in TITLES.items():
        folder=Path(key)
        _,items=sections(latest[folder/'text.he.txt'].decode())
        rules=definitions(latest[folder/'rules.law'].decode(),[s['id'] for s in items])
        books.append(dict(id=slug,topic=topic,versions=[dict(sections=items,rules=rules)]))
    result=report(reg,mapping,books,events,folders=folders,queue=args.queue)
    if args.refresh:
        tmp=SNAPSHOT.with_suffix('.new')
        tmp.write_text(json.dumps(reg,ensure_ascii=False,separators=(',',':'))+'\n')
        tmp.replace(SNAPSHOT)
    if args.queue:
        print(json.dumps(result,ensure_ascii=False))
        return
    for k in ('asOf','laws','total','recorded','links','publications','corrections','sections','cited','definitions','reviewed'):
        print(k,result[k])
    for k in result['next']:
        row=next(r for r in result['titles'] if r['id']==k)
        print(k,row['name'],row['total'])
    for rate in args.rate:
        require(rate>0,'A rate must be positive')
        print(rate,'additional current titles/week', math.ceil((result['total']-result['laws'])/rate),'weeks to first readings of the active register')


if __name__=='__main__':
    main()
