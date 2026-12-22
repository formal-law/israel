// Plan every rule of the books with records and a sample of the others.
//   node check-planned.mjs SITE_ROOT
import {existsSync,readFileSync,readdirSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';
import {spawn} from 'node:child_process';
import {fileURLToPath,pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
import {resolve} from 'node:path';

const root=resolve(process.argv[2]), workers=3, part=process.argv[3];
const load=file=>import(pathToFileURL(resolve(root,file)));
const json=file=>JSON.parse(readFileSync(resolve(root,file)));
const {books}=json('index.json');
const recorded=new Set(readdirSync(resolve(root,'records')).map(f=>f.replace(/\.json$/,'')));
const chosen=[...books.filter(b=>recorded.has(b.id)),
  ...books.filter(b=>!recorded.has(b.id)).filter((_,i)=>i%20===0)];

async function check(share){
  const {planner}=await load('planner.mjs');
  const {layout}=await load('planned.js');
  const {readingIndex}=await load('reading.mjs');
  const {createHash}=await load('sha256.js'), native=(await import('node:crypto')).createHash;
  const sum={books:0,recorded:{rules:0,printed:0,declined:0},others:{rules:0,printed:0,declined:0},
    links:0,max:0,slowest:'',reasons:{}};
  const space=s=>s.replace(/\s+/g,' ').trim();
  const entity={amp:'&',lt:'<',gt:'>',quot:'"'};
  const textOf=s=>space(s.replace(/<li>|<\/div><div[^>]*>/g,' ').replace(/<[^>]*>/g,'')
    .replace(/&(amp|lt|gt|quot);/g,(_,c)=>entity[c]));
  for(const book of share){
    const doc=JSON.parse(gunzipSync(readFileSync(resolve(root,'data',book.editions.at(-1).file+'.gz'))));
    const has=recorded.has(book.id), count=sum[has?'recorded':'others'];
    const record=has?json('records/'+book.id+'.json'):{};
    const index=readingIndex(doc), p=planner(doc,record,'he');
    // The browser's digest must agree, or every entry would ask for review.
    for(const r of doc.relations){
      const text=JSON.stringify([r.coverage,r.clauses]);
      assert.equal(createHash('sha256').update(text).digest('hex'),native('sha256').update(text).digest('hex'));
    }
    sum.books++;
    for(const [i,r] of doc.relations.entries()){
      const at=book.id+' · '+r.name, start=performance.now();
      const q=p.provision(r,{limit:20000});
      const ms=performance.now()-start;
      if(ms>sum.max){sum.max=ms;sum.slowest=at}
      count.rules++;
      if(q.declined){
        count.declined++;
        const why=q.declined.replace(/ ground \d+| coverage/,'');
        sum.reasons[why]=(sum.reasons[why]??0)+1;
        continue;
      }
      count.printed++;
      const linked=new Set(), cited=[];
      const page=layout(p,q,i,{head:(id,text)=>'<a data-node="'+id+'">'+text+'</a>',
        link:(id,text)=>{
          let site=index.byId.get(id);
          if(site?.op==='not')site=index.byId.get(id+'.l');
          if(site?.op!=='call')return;
          linked.add(site.id);sum.links++;
          return '<a data-node="'+id+'">'+text+'</a>';
        },cite:k=>{cited.push(k);return ''}});
      // Each ground has its own citation, beside its own words.
      assert.deepEqual(cited,r.clauses.map((_,k)=>k),at+' · citations');
      for(const [,id] of page.matchAll(/data-node="([^"]+)"/g))
        assert(index.byId.has(id),at+' · no occurrence '+id);
      assert.equal(textOf(page),space(p.print(q)),at);
      // No test of the rule may be left without an address.
      for(const call of index.calls)if(call.id.startsWith('r'+i+'.'))
        assert(linked.has(call.id),at+' · no phrase for '+call.id);
    }
  }
  return sum;
}

if(part!==undefined){
  console.log(JSON.stringify(await check(chosen.filter((_,i)=>i%workers===Number(part)))));
}else{
  assert(existsSync(resolve(root,'records')));
  const start=performance.now();
  const results=await Promise.all(Array.from({length:workers},(_,i)=>new Promise((done,fail)=>{
    const child=spawn(process.execPath,[fileURLToPath(import.meta.url),root,String(i)],
      {stdio:['ignore','pipe','inherit']});
    let out='';
    child.stdout.on('data',d=>out+=d);
    child.on('close',code=>code?fail(Error('worker '+i+' failed')):done(JSON.parse(out)));
  })));
  const total=results.reduce((a,b)=>{
    for(const k of ['recorded','others'])for(const n in a[k])a[k][n]+=b[k][n];
    for(const [k,n] of Object.entries(b.reasons))a.reasons[k]=(a.reasons[k]??0)+n;
    if(b.max>a.max){a.max=b.max;a.slowest=b.slowest}
    a.books+=b.books;a.links+=b.links;
    return a;
  });
  total.max=Math.round(total.max)+' ms';
  total.elapsed=Math.round((performance.now()-start)/1000)+' s';
  console.log(total);
}
