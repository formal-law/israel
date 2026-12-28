// Exercise the renderer on every condition, including those off the first page.
import {readFileSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
const root=resolve(process.argv[2]);
const load=file=>import(pathToFileURL(resolve(root,file)));
const {printer,escape}=await load('structure.js');
const {words}=await load('he.js');
const {definition,lexicon,reading,alternatives,sentence,groundSentences}=await load('hebrew.js');
const {matchesClause}=await load('layout.js');
const {matchesConclusion}=await load('atom.js');
const {vocabularyFor}=await load('terms.js');
const {assertions}=await load('assertions.js');
const {cardinality,reviewJoins}=await load('keys.mjs');
const {reviewInputs}=await load('distinctions.mjs');
const {review:reviewRoles}=await load('roles.js');
const {annotations}=await load('annotations.js');
const {operandSource}=await load('arguments.js');
const {valueUses,bindingIndex}=await load('scope.mjs');
const {readingIndex}=await load('reading.mjs');
const {declarations}=await load('declarations.js');
let categories=0, domains=0, sorts=0, fixed=0, fixedSites=0;
let guarded=0, tables=0, rows=0;
let positional=0, positionalDocs=0, flagged=0, documents=0;
let inflected=0, mentions=0, quantified=0;
// Wording coverage and structural coverage answer different questions.
let current=false;
let statementEditions=0, statementHeads=0, statementInputs=0, contextual=0;
let variables=0, references=0, operands=0, unused=0, ignoredBooks=0;
const conclusions={latest:0,allEditions:0,fields:0,mentionsOutOfOrder:0,lists:0,listedFields:0};
const kinds={},sources={};
const labels={total:0,short:0,qualified:0};
// How much of the remaining vocabulary could a dictionary keyed by
// spelling and ordered sorts even reach in a second book? Count a key
// even if its other declaration never appears in a rendered call.
const signatures=new Map();
const identifiers={declarations:0,singleUse:0,unnamedRepeated:0,oneBook:0};
// Compare the visible spans with the callback's ordered fields. A
// lexical entry can permute them or leave a shared subject implicit.
function checkOutput(fragments,registered){
  const text=fragments.flatMap(item=>item?.cells?[...item.cells,item.condition]:item).join('');
  const anchors=text.matchAll(/<a class="predicate" data-call="(\d+)"[^>]*>(.*?)<\/a>/gs);
  let count=0;
  for(const [,key,body] of anchors){
    assert.equal(Number(key),++count);
    const fields=registered[count-1]?.mentions??[];
    const visible=new Map();
    for(const [,i,word] of body.matchAll(/<span data-argument="(\d+)">([^<]+)<\/span>/g)){
      assert(!visible.has(Number(i)));
      visible.set(Number(i),word);
    }
    assert.equal(visible.size,fields.filter(Boolean).length);
    for(const [i,word] of visible)assert.equal(word,escape(fields[i]));
  }
  assert.equal(count,registered.length);
}
function checkMentions(node,origin,uses){
  assert(origin.wording?.kind&&origin.wording.source);
  const {kind,source}=origin.wording;
  if(kind==='statement'){
    assert.equal(node[2].length,1);
    assert.equal(node[2][0][0],'role');
    assert.deepEqual(origin.identities,[0]);
    if(origin.wording.caller){
      assert(origin.wording.base);
      contextual++;
    }
  }
  if(current){
    kinds[kind]=(kinds[kind]??0)+1;
    sources[source]=(sources[source]??0)+1;
    const use=uses.get(node[1])??{calls:0,raw:0};
    use.calls++;
    if(kind==='identifier')use.raw++;
    uses.set(node[1],use);
  }
  if(!origin.mentions)return;
  if(origin.syntax){
    if(origin.syntax.form!=='class')inflected++;
    assert(node[2][origin.syntax.subject]);
    assert(origin.syntax.word);
  }
  assert.equal(origin.mentions.length,node[2].length);
  for(const [position,text] of origin.mentions.entries()){
    assert.equal(typeof text,'string');
    const implicit=origin.implicit===position||!!origin.syntax?.relative&&position===origin.syntax.subject;
    assert.equal(!text,implicit);
    if(node[2][position][0]==='value')assert(text);
    if(text)mentions++;
  }
}
let definite=0, singleCounts=0, joinPairs=0, jointKeys=0, separate=0, inlinePairs=0, calendar=0;
let comparisons=0, bound=0, grouped=0, grounds=0, factored=0, shortened=0;

const index=JSON.parse(readFileSync(resolve(root,'index.json')));
assert.equal(new Set(index.books.map(b=>b.id)).size,index.books.length);
let editions=0, rules=0, clauses=0, local=0, external=0, max=0;
for(const book of index.books)for(const edition of book.editions){
  current=edition===book.editions.at(-1);
  const data=readFileSync(resolve(root,'data',edition.file+'.gz'));
  assert.equal(createHash('sha256').update(data).digest('hex'),edition.file);
  const doc=JSON.parse(gunzipSync(data));
  assert.equal(doc.edition,edition.sha);
  assert.equal(doc.id,book.id);
  assert.equal(doc.sections.length,edition.sections);
  assert.equal(doc.relations.length,edition.rules);
  const keys=new Set(doc.sections.map(s=>s.id));
  const names=new Map([...doc.inputs,...doc.relations].map(r=>[r.name,r]));
  const syntax=readingIndex(doc);
  for(const missing of syntax.unresolved){
    assert.equal(missing.kind,'predicate');
    assert(!names.has(missing.name));
  }
  const uses=new Map();
  const catalog=declarations(doc);
  const metadata=annotations(doc,()=>'#');
  const overview=metadata.overview(true);
  for(const [id,kind] of doc.types.categories){
    assert.equal(catalog.category(id),kind);
    assert(names.has(id));
    assert(overview.includes(kind));
    categories++;
  }
  for(const [sort,spec] of doc.types.sorts){
    assert.deepEqual(catalog.sort(sort),spec);
    assert(metadata.field(sort).includes('data-sort'));
    sorts++;
  }
  for(const [sort,roster] of doc.types.domains){
    assert.deepEqual(catalog.domain(sort),roster);
    assert(metadata.field(sort).includes('data-sort'));
    domains++;
  }
  const sites=valueUses(doc);
  for(const u of sites){
    assert(overview&&metadata.field(u.sort,u.value).includes('data-value'));
    const site=u.node[0]==='call'?u.node[2][u.position]:u.node[u.position+1];
    assert.deepEqual(site,['value',u.value]);
    if(u.node[0]==='call')assert.equal(u.sort,names.get(u.node[1]).roles[u.position][1]);
  }
  if(current&&sites.length){fixed+=sites.length;fixedSites++}
  const {compounds:found,positions}=reviewInputs(doc,['או']);
  const repeated=doc.inputs.filter(i=>i.roles.some(([name,sort],j)=>
    !name&&i.roles.some(([,s],k)=>k!==j&&sort===s)));
  assert.deepEqual([...positions.keys()],repeated.map(r=>r.name));
  if(edition===book.editions.at(-1)&&positions.size){positional+=positions.size;positionalDocs++}
  const occurrences=new Map();
  function checkUses(node,env){
    occurrences.clear();
    printer(words,([,id,args])=>{
      const hit=positions.get(id);
      if(hit){
        const use=hit.uses.find(u=>u.args===args);
        assert(use);
        if(!occurrences.has(id))occurrences.set(id,new Set());
        const seen=occurrences.get(id);
        assert(!seen.has(use.occurrence));
        seen.add(use.occurrence);
      }
      return 1;
    })(node,env);
    for(const seen of occurrences.values())for(const i of seen)assert(i>=0&&i<seen.size);
  }
  const counts=new Map(doc.inputs.filter(i=>i.name.includes('_או_')).map(i=>[i.name,0]));
  assert.deepEqual([...found.keys()],[...counts.keys()]);
  if(edition===book.editions.at(-1)&&found.size){flagged+=found.size;documents++}
  const keysReview=cardinality(doc);
  const joins=reviewJoins(doc,keysReview);
  for(const j of joins){
    assert.equal(j.left.sort,j.right.sort);
    if(j.common)assert(doc.assumptions[j.common.assumption]);
  }
  if(joins.some(j=>j.left.inline||j.right.inline)){
    const review=reviewRoles(doc,()=> '#');
    const explicit=printer(words,undefined,review.binder);
    const lex=lexicon(doc,vocabularyFor(doc),()=>keysReview);
    const rendered=new Map();
    for(const j of joins){
      const rule=names.get(j.relation);
      if(!rendered.has(rule)){
        const markers=new Set();
        const reading=definition(rule,lex,()=>0,piece=>{
          if(piece.kind==='some')markers.add(piece.source);
        },{tables:true});
        rendered.set(rule,reading&&markers);
      }
      for(const arm of [j.left,j.right])if(arm.inline){
        const n=review.binder(arm.inline);
        assert(Number.isSafeInteger(n));
        const clause=rule.clauses[j.clause];
        assert(explicit(clause.body,rule.roles.concat(clause.witnesses)).includes('data-binder="'+n+'"'));
        const markers=rendered.get(rule);
        if(markers)assert(markers.has(arm.inline),rule.name);
        assert(review.choices(arm.inline));
      }
    }
  }
  if(edition===book.editions.at(-1)){
    separate+=joins.filter(j=>j.disjoint).length;
    inlinePairs+=joins.filter(j=>j.left.inline||j.right.inline).length;
    joinPairs+=joins.length;
    jointKeys+=joins.filter(j=>j.common).length;
  }
  const chosenTerms=vocabularyFor(doc);
  const lex=lexicon(doc,chosenTerms,()=>keysReview);
  const automatic=lexicon(doc);
  const displayed=new Map();
  for(const [name,row] of names){
    const text=lex.term(name).replaceAll('_',' ').normalize('NFC').replace(/\s+/gu,' ').trim();
    assert(text&&!displayed.has(text),doc.id+' · '+name+' / '+displayed.get(text));
    displayed.set(text,name);
    const wording=lex.wording(name);
    if(wording.kind==='qualified'){
      assert(keys.has(wording.section));
      assert(row.clauses.length&&row.clauses.every(c=>c.sections.length===1&&c.sections[0]===wording.section));
      assert(text.endsWith('(סעיף '+wording.section+')'));
    }
    if(current){
      labels.total++;
      if(wording.kind==='abbreviation')labels.short++;
      if(wording.kind==='qualified')labels.qualified++;
    }
  }
  if(current&&Array.isArray(chosenTerms.namespace)){
    for(const prefix of chosenTerms.namespace){
      assert(prefix.endsWith('_'));
      assert([...names.keys()].some(name=>name.startsWith(prefix)),doc.id+' · '+prefix);
    }
    for(const sort of Object.keys(chosenTerms.sorts)){
      assert([...names.values()].some(r=>r.roles.some(x=>x[1]===sort)),doc.id+' · '+sort);
    }
  }
  let skips=false;
  const terms=assertions.books[book.id];
  if(terms){
    const contexts=terms.versions[doc.edition];
    assert(contexts);
    statementEditions++;
    const unpinned=lexicon(doc,vocabularyFor({...doc,edition:'unlisted'}));
    for(const [id,r] of names){
      assert.equal(unpinned.statement(id),null);
      const expected=r.roles.length===1&&r.roles[0][1]==='מקרה'&&
        (terms.forms[id]??assertions.common[id]);
      const words=lex.statement(id);
      if(!expected){assert.equal(words,null);continue}
      assert.equal(words.positive,expected[0]);
      assert.equal(words.negative,expected[1]);
      if(current){
        if(r.clauses)statementHeads++;
        else statementInputs++;
      }
      for(const note of lex.contexts(id)){
        assert(names.has(note.caller));
        assert.equal(note.positive,contexts[note.caller][id][0]);
        assert.deepEqual(note.base,expected);
      }
    }
  }
  const print=printer(words,([,name,args],env)=>{
    if(counts.has(name))counts.set(name,counts.get(name)+1);
    const rel=names.get(name);
    if(rel){
      assert.equal(args.length,rel.roles.length,book.id+' '+name);
      local++;
    }else external++;
    for(const [k,x] of args)if(k==='role')assert(new Map(env).has(x),book.id+' '+x);
    return 1;
  });
  for(const r of doc.relations){
    const index=bindingIndex(r);
    const fields=new Map(), reverse=new Map();
    assert.equal(index.unresolved.length,0,r.name);
    const rawTests=new Set(),readingTests=new Set();
    const record=piece=>{
      const test=operandSource(piece);
      if(test&&['equal','compare','add','sub','mul'].includes(test[0])){
        assert(rawTests.has(test),r.name);
        readingTests.add(test);
      }
      return 0;
    };
    let projected=false;
    let total=0;
    const verify=printer(words,(node,env)=>{
      const k=index.indexOf(node);
      assert.notEqual(k,null);
      const item=index.calls[k];
      const site=syntax.at(node);
      assert.equal(item.node,node);
      for(const [p,[kind,name]] of node[2].entries()){
        const field=item.args[p];
        const binder=site.args[p].target;
        if(kind==='value'){assert.equal(field,null);assert.equal(binder,undefined);continue}
        assert(field&&field.variable===name&&field.sort===new Map(env).get(name));
        assert.equal(syntax.byId.get(binder).scope,field.scope);
        if(!fields.has(field)){fields.set(field,binder);reverse.set(binder,field)}
        assert.equal(fields.get(field),binder);
        assert.equal(reverse.get(binder),field);
        assert(field.sites.some(s=>s.node===node&&s.position===p&&s.call===k));
      }
      return ++total;
    },undefined,node=>rawTests.add(node).size);
    if(r.coverage)verify(r.coverage,r.roles);
    for(const c of r.clauses)verify(c.body,r.roles.concat(c.witnesses));
    assert.equal(index.calls.length,total,r.name);
    {
      const calls=[];
      const report=definition(r,lex,node=>calls.push(node),record,{tables:true,conclusions:true});
      const scope=report?.text||report?.groups?.lead||'';
      const labels=Array.from(scope.matchAll(/data-heading-field="([0-9]+)"/g),m=>Number(m[1]));
      if(labels.length){
        assert(!report.conclusion);
        assert.deepEqual(labels,r.roles.map((_,i)=>i),book.id+' · '+r.name);
        if(current){
          conclusions.lists++;
          conclusions.listedFields+=labels.length;
        }
      }
      if(report)assert.deepEqual(calls,index.calls.map(x=>x.node),book.id+' · '+r.name);
      if(report?.conclusion){
        assert(!r.coverage&&matchesConclusion(report.conclusion,r));
        const fields=syntax.declaration(r.name).binders;
        const mentions=report.conclusion.parts.filter(p=>typeof p!=='string');
        assert.equal(mentions.length,fields.length);
        for(const {variable,sort,position} of mentions){
          assert.equal(fields[position].name,variable);
          assert.equal(fields[position].sort,sort);
          assert.equal(index.heading[position].variable,variable);
        }
        conclusions.allEditions++;
        if(current){
          conclusions.latest++;
          conclusions.fields+=fields.length;
          if(mentions.some((p,i)=>p.position!==i))conclusions.mentionsOutOfOrder++;
        }
      }
    }
    if(current){
      variables+=index.fields.length;
      for(const f of index.fields){
        references+=f.sites.length;
        if(f.scope==='head'&&!f.sites.length){unused++;skips=true}
      }
    }
    if(r.coverage){
      const events=[],trace=[],registered=[];
      const report=definition(r,lex,(node,env,o)=>{
        checkMentions(node,o,uses);
        registered.push(o);
        return events.push([node,env,!!o.coverage]);
      },record);
      if(report){
        projected=true;
        assert(report.coverage);
        checkOutput([report.coverage,report.text,...(report.groups?.items??[])],registered);
        trace.push([r.coverage,r.roles,true]);
        for(const c of r.clauses)printer(words,(n,env)=>trace.push([n,env,false]))(c.body,r.roles.concat(c.witnesses));
        assert.deepEqual(events,trace);
        guarded++;
      }else assert(!events.length);
    }
    const phrases=groundSentences(r,lex,{tables:true})?.items||[sentence(r,lex)];
    for(const [i,phrase] of phrases.entries()){
      if(phrase)assert(matchesClause(phrase,r.clauses[i]),book.id+' '+r.name+' '+r.clauses[i].label);
    }
    const sites=[],registered=[];
    const groups=alternatives(r,lex,(node,env,origin)=>{
      checkMentions(node,origin,uses);
      registered.push(origin);
      return sites.push([origin.clause,node,env]);
    },record,{tables:true});
    if(groups){
      projected=true;
      checkOutput(groups.items,registered);
      const expected=[];
      assert.equal(groups.items.length,r.clauses.length);
      if(groups.headings){
        tables++;
        rows+=groups.items.length;
        for(const row of groups.items){
          assert.equal(row.cells.length,groups.headings.length);
          assert(row.cells.every(cell=>cell.includes('data-comparison=')));
        }
      }
      r.clauses.forEach((c,i)=>{
        printer(words,(node,env)=>expected.push([i,node,env]))(c.body,r.roles.concat(c.witnesses));
        const content=groups.headings?groups.items[i].condition||'':groups.items[i];
        assert.equal(content.split('data-call=').length-1,expected.filter(([j])=>i===j).length);
      });
      assert.deepEqual(sites,expected,r.name);
      grouped++;
      grounds+=groups.items.length;
    }else assert.equal(sites.length,0);
    registered.length=0;
    const calls=[],contexts=[],comparisonsInSourceOrder=[];
    const wording=reading(r,lex,(node,env,origin)=>{
      registered.push(origin);
      contexts.push(env);
      if(env.length>r.roles.length+r.clauses[0].witnesses.length)quantified++;
      checkMentions(node,origin,uses);
      if(origin.assumption!==undefined){
        assert(keysReview.forRelation(node[1]).some(f=>f.total&&f.bound.assumption===origin.assumption&&
          origin.witnesses[f.value]&&f.keys.every(i=>!origin.witnesses[i])));
        definite++;
      }
      if(origin.single!==undefined){
        assert(keysReview.forRelation(node[1]).some(f=>f.bound.assumption===origin.single&&
          f.value===origin.introduces&&origin.witnesses[f.value]));
        assert.equal(origin.assumption,undefined);
        singleCounts++;
      }
      if(origin.references){
        bound++;
        assert.deepEqual(origin.slots.map(i=>i===null?null:env[i][0]),
          node[2].map(([tag,v])=>tag==='role'?v:null));
        assert.deepEqual(origin.witnesses,origin.slots.map(i=>i!==null&&i>=r.roles.length));
      }
      calls.push(node);
      return calls.length;
    },piece=>{
      record(piece);
      if(piece.kind==='compare')return comparisonsInSourceOrder.push(piece.source);
      return 0;
    });
    if(wording){
      projected=true;
      checkOutput([wording],registered);
      calendar+=(wording.match(/<bdi title="[0-9]{8}">/g)||[]).length;
      const original=[],scopes=[];
      const record=printer(words,(node,env)=>{
        scopes.push(env);
        return original.push(node);
      });
      record(r.clauses[0].body,r.roles.concat(r.clauses[0].witnesses));
      assert.deepEqual(calls,original,r.name);
      assert.deepEqual(contexts,scopes,r.name);
      const withoutTerms=[];
      assert(reading(r,automatic,n=>withoutTerms.push(n)));
      assert.deepEqual(withoutTerms,original,r.name);
      assert.equal(wording.split('data-call=').length-1,calls.length);
      const operators=[];
      function collect(node){
        // Registration follows the source, even when a count threshold
        // is displayed above a list containing its own comparisons.
        node.forEach((child,i)=>{
          if(node[0]==='compare'&&i===3)operators.push(node);
          if(Array.isArray(child))collect(child);
        });
      }
      collect(r.clauses[0].body);
      assert.equal(comparisonsInSourceOrder.length,operators.length,r.name);
      operators.forEach((op,i)=>assert.equal(comparisonsInSourceOrder[i],op,r.name));
      const remaining=new Set(operators);
      for(const [,sign,key] of wording.matchAll(/data-comparison="([^"]+)" data-logic="(\d+)"/g)){
        const op=comparisonsInSourceOrder[Number(key)-1];
        assert(remaining.delete(op),r.name);
        assert.equal(sign.replace('&lt;','<').replace('&gt;','>'),op[1],r.name);
      }
      assert.equal(remaining.size,0,r.name);
      comparisons+=operators.length;
      factored++;
      shortened+=calls.length;
    }else assert.equal(calls.length,0);
    for(const field of index.fields)for(const site of field.sites){
      if(site.call!==undefined)continue;
      assert(rawTests.has(site.node),book.id+' '+r.name);
      if(projected)assert(readingTests.has(site.node),book.id+' '+r.name+' '+site.node[0]);
      if(current)operands++;
    }
    max=Math.max(max,r.clauses.length);
    if(r.coverage){assert(print(r.coverage,r.roles));if(positions.size)checkUses(r.coverage,r.roles)}
    for(const c of r.clauses){
      assert(c.sections.every(id=>keys.has(id)));
      assert(print(c.body,r.roles.concat(c.witnesses)));
      if(positions.size)checkUses(c.body,r.roles.concat(c.witnesses));
      clauses++;
    }
    rules++;
  }
  for(const q of doc.assumptions){assert(print(q,[]));if(positions.size)checkUses(q,[])}
  for(const [key,n] of counts)assert.equal(found.get(key).uses.length,n,key);
  if(current)for(const {name,roles} of names.values()){
    const key=JSON.stringify([name,roles.map(([,sort])=>sort)]);
    const group=signatures.get(key)??{books:0,raw:0};
    group.books++;
    signatures.set(key,group);
    const use=uses.get(name);
    if(!use?.raw)continue;
    group.raw+=use.raw;
    identifiers.declarations++;
    if(use.calls===1)identifiers.singleUse++;
    if(positions.has(name))identifiers.unnamedRepeated+=use.raw;
  }
  if(skips)ignoredBooks++;
  editions++;
}
let rawCalls=0;
for(const {books,raw} of signatures.values()){
  rawCalls+=raw;
  if(books===1)identifiers.oneBook+=raw;
}
assert.equal(rawCalls,kinds.identifier??0);
console.log({labels,conclusions});
console.log({latest:{books:index.books.length,rawCalls,identifiers}});
console.log({latest:{variables,references,operands,unused,ignoredBooks}});
console.log({latest:{kinds,sources,fixed,fixedSites,statementHeads,statementInputs},
  statementEditions,contextual,categories,domains,sorts});
console.log({guarded,tables,rows,positional,positionalDocs,quantified,inflected,mentions,definite,singleCounts,calendar,joinPairs,jointKeys,inlinePairs,separate,flagged,documents,editions,rules,clauses,local,external,max,comparisons,bound,grouped,grounds,factored,shortened});
