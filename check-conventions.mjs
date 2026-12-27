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
