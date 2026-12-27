// Run against the production register, without the frozen --examples books.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

const root=resolve(process.argv[2]);
const load=name=>import(pathToFileURL(resolve(root,name)));
const {vocabularyFor}=await load('terms.js');
const {definition,lexicon}=await load('hebrew.js');
const {cardinality}=await load('keys.mjs');
const {books}=JSON.parse(readFileSync(resolve(root,'index.json')));
function latest(id){
  const file=books.find(book=>book.id===id).editions.at(-1).file;
  return JSON.parse(gunzipSync(readFileSync(resolve(root,'data',file+'.gz'))));
}
function read(doc,r){
  const lex=lexicon(doc,vocabularyFor(doc),cardinality);
  const result=definition(r,lex,()=>1,undefined,{conclusions:true});
  assert(result);
  return (result.text??result.groups.items.join(' ')).replace(/<[^>]+>/g,'');
}
for(const [id,name,phrase] of [
  ['nation','עילת_הגנה','האדם הוא אזרח ישראל באותו מועד'],
  ['return','פליט_מכוח_עצמו','האדם אינו אזרח ישראל באותו מועד']
]){
  const doc=latest(id);
  const text=read(doc,doc.relations.find(r=>r.name===name));
  assert(text.includes(phrase));
  assert(!text.includes('״אזרח ישראל״ לגבי'));
}
const doc=latest('il2000645');
const duration=doc.relations.find(r=>r.name==='חלפו_יותר_מ');
assert.equal(duration.library,'calendar');
const uses=doc.relations.filter(r=>JSON.stringify(r.clauses).includes('חלפו_יותר_מ'));
assert(uses.some(r=>/לא חלפו יותר מ־[0-9]+ ימים/.test(read(doc,r))));
delete duration.library;
assert(!vocabularyFor(doc).frames['ימים,תאריך,תאריך']?.words.חלפו_יותר_מ);
console.log('Positive and negative citizenship, calendar provenance and day counts passed.');
const aliases=latest('il2000848');
assert(aliases.relations.some(r=>r.name==='אחרי_יותר_מ'&&r.library==='calendar'));
const inline=latest('il2000040');
const windowRule=inline.relations.find(r=>r.name==='חלון_לבקשת_הרוב');
assert(!windowRule.library);
const clause=read(inline,windowRule);
assert(clause.includes('49 ימים')&&!clause.includes('סכום הערכים של מספר יום'));
console.log('Alternate calendar names and inline date bounds passed.');

// Keep distinct dates for the two grounds. 00 is an ordering position,
// not a clock time, and "<" excludes the entire first day of the change.
const treaty=latest('il2000101');
const agent=treaty.relations.find(r=>r.name==='מייצג_את_המדינה_לעניין_חברות');
const grounds=read(treaty,agent);
assert.match(grounds,/החוק חל באותו מועד, האמנה היא אמנת החברה, המועד חל לפני 21 במאי 2018 וכן הרשות היא בנק ישראל/);
assert.match(grounds,/המועד אינו מוקדם מ־21 במאי 2018 וכן הרשות היא שר האוצר/);
assert(!grounds.includes('2018052100'));
const changed=JSON.parse(JSON.stringify(agent).replaceAll('2018052100','2024022900'));
assert.match(read(treaty,changed),/29 בפברואר 2024/);

const labour=latest('il2000117');
const oath=labour.relations.find(r=>r.name==='חייב_אמונים');
const links=[];
const lex=lexicon(labour,vocabularyFor(labour),cardinality);
const duty=definition(oath,lex,(node,env,origin)=>links.push([node[1],origin.identities]),
  undefined,{conclusions:true});
assert(duty.conclusion);
assert.deepEqual(links,[['מינוי_קבוע',[0,2]],['מינוי_זמני',[0,2]],['הצהיר_אמונים',[0,3]]]);
const interval=read(labour,oath);
assert.match(interval,/מינוי קבוע או .*מינוי זמני/);
assert(interval.includes('האדם לא הצהיר אמונים מאותו מועד ועד מועד הבדיקה (כולל שני המועדים)'));
assert(!interval.includes('הערך של'));
for(const [op,strict] of [['≥','>'],['≤','<']]){
  const copy=JSON.parse(JSON.stringify(oath).replaceAll(op,strict));
  assert(!read(labour,copy).includes('כולל שני המועדים'));
}
const other=structuredClone(oath);
other.clauses[0].body[2][1][3][1][2][3][1]='ז';
assert(!read(labour,other).includes('כולל שני המועדים'));
const term=labour.relations.find(r=>r.name==='משך_נשיאות');
assert.match(read(labour,term),/תקופת כהונתו היא 7 שנים/);
assert.match(read(labour,labour.relations.find(r=>r.name==='תקופת_נציג')),/תקופת כהונתו היא 4 שנים/);
const modified=structuredClone(term);
modified.clauses[0].body[2][3][1]='2';
assert.match(read(labour,modified),/תקופת כהונתו היא שנתיים/);
modified.clauses[0].body[2][1]='≤';
assert(!read(labour,modified).includes('תקופת כהונתו היא'));
console.log('Representation, inclusive event windows and scoped term lengths passed.');
const elections=latest('il2000037');
const barred=elections.relations.find(r=>r.name==='פסלות_מאסר');
const limits=read(elections,barred);
assert.match(limits,/מספר חודשי המאסר גדול מ־3 וכן מספר השנים שחלפו מההשלמה קטן מ־7/);
assert.match(limits,/מספר חודשי המאסר גדול מ־84/);
assert.match(limits,/מספר השנים שחלפו מההשלמה קטן מ־14/);
console.log('Distinct measurement fields keep their own thresholds across alternatives.');

// These exact namespace markers are local to one register. Ambiguous
// short names must remain distinct even if a later edition adds a term.
const access=latest('il2001218');
const accessLex=lexicon(access,vocabularyFor(access));
assert.equal(accessLex.sort('גוףשו'),'גוף');
assert.equal(accessLex.term('שוחיה_אילוף_לשירות'),'אילוף לשירות');
const tagged=accessLex.lookup('שוחיה_אילוף_לשירות');
const bare={...tagged,name:'אילוף_לשירות'};
const paired={...access,inputs:[...access.inputs,bare]};
const collision=lexicon(paired,vocabularyFor(paired));
assert.notEqual(collision.term(tagged.name),collision.term(bare.name));
const unrelated={id:'other',inputs:[tagged],relations:[]};
const foreign=lexicon(unrelated,vocabularyFor(unrelated));
assert.equal(foreign.term(tagged.name),'שוחיה אילוף לשירות');
assert.equal(foreign.sort('גוףשו'),'גוףשו');
const land=latest('il2001072');
const landLex=lexicon(land,vocabularyFor(land));
assert.equal(landLex.term('קרקע_בישראל_מסא'),'קרקע בישראל');
assert.equal(landLex.sort('זכות_נדלן'),'זכות');
console.log('Book-specific abbreviations, collisions and unchanged external names passed.');

// Vary the names and argument positions independently. In particular
// neither lookup alone determines the result of the joined definition.
function joined({label='הזמנה',filter='cutoff',reverse=false,negate=false,
                 op='≥',value='20320229',keys=2,alter=x=>x}={}){
  const owner=['key','מסמך'],middle=['via','בקשה'],out=['result','תאריך'];
  const pair=(x,y)=>reverse?[y,x]:[x,y];
  const call=(id,fields)=>['call',id,fields.map(([v])=>['role',v])];
  const lookup=(id,x,y)=>call(id,pair(x,y));
  const upper=(id,x,y)=>['every',...x,['compare','≤',['count',...y,lookup(id,x,y)],['value','1']]];
  const source=alter({name:label,roles:pair(owner,out),clauses:[{witnesses:[middle],body:[
    'and',lookup('next',middle,out),lookup('start',owner,middle)
  ]}]});
  const test=call(filter,[out]);
  const rule={name:'question',roles:[owner],clauses:[{witnesses:[out],
    body:['and',lookup(label,owner,out),negate?['not',test]:test]}]};
  const doc={format:'hereby.structure/1',id:'generated',
    inputs:[{name:'known',roles:[owner,out]},{name:'start',roles:pair(owner,middle)},{name:'next',roles:pair(middle,out)}],
    assumptions:[upper('start',owner,middle),upper('next',middle,out)].slice(0,keys),
    relations:[source,{name:filter,roles:[out],clauses:[{witnesses:[],body:[
      'compare',op,['role',out[0]],['value',value]
    ]}]},rule]};
  const lex=lexicon(doc,vocabularyFor(doc),cardinality);
  const links=[];
  const result=definition(rule,lex,(node,_,origin)=>links.push({id:node[1],...origin}));
  assert.deepEqual(links.map(t=>t.id),[label,filter]);
  assert.deepEqual(links.map(t=>t.negative),[false,negate]);
  assert.equal(lex.unique(label,reverse?0:1),undefined);
  return {links,text:result.text.replace(/<[^>]+>/g,'')};
}
for(const reverse of [false,true])for(const label of ['הזמנה','מסירה','field']){
  const filter=reverse?'window':'limit';
  const {links,text}=joined({label,reverse,filter});
  assert.equal(links[0].wording.kind,'field');
  assert.deepEqual(links[1].describedBy,[{key:1,position:reverse?0:1}]);
  assert.match(text,/ב־29 בפברואר 2032 או לאחר מכן/);
  assert.match(joined({label,reverse,filter,negate:true}).text,/לפני 29 בפברואר 2032/);
  assert.match(joined({label,reverse,filter,op:'>',value:'20320301'}).text,/אחרי 1 במרץ 2032/);
}
for(const options of [
  {keys:0},{keys:1},{value:'20310229'},{negate:true,op:'='},
  {alter:r=>({...r,coverage:['call','known',[['role','key'],['role','result']]]})},
  {alter:r=>({...r,clauses:[...r.clauses,...r.clauses]})},
  {alter:r=>{r.clauses[0].body[0]='or';return r}},
  {alter:r=>{const a=r.clauses[0].body;a[1]=['not',a[1]];return r}},
  {alter:r=>{r.clauses[0].witnesses=[];r.clauses[0].body=['call',r.name,[['role','key'],['role','result']]];return r}}
])assert.notEqual(joined(options).links[0].wording.kind,'field');
console.log('Composed partial keys, renamed fields, reversed signatures, polarity and conservative fallbacks passed.');
