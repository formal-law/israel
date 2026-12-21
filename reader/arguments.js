// Follow an argument position into the called definition, and follow
// its binding back through the calling definition. Keep these two
// questions separate even for a recursive call.
import {bindingIndex} from './scope.mjs';
import {escape as esc, name, printer} from './structure.js';
import {words,groundLabel} from './he.js';

const explicit=printer(words);
const descriptions={
  head:'שדה בכותרת',witness:'משתנה מקומי בחלופה',some:'משתנה קיומי בתנאי',
  every:'משתנה בכמת לכל',count:'משתנה בספירה',sum:'משתנה בסכימה'
};
const title=f=>name(f.sort)+' '+name(f.variable);
const origin=location=>location.coverage?'תחום ההגדרה':groundLabel(location.label);
// "Is not X" can be one word group in a reading. In the explicit
// printer the variable is an operand of the equality inside the sign.
export function operandSource({source}){
  return source?.[0]==='not'&&source[1][0]==='equal'?source[1]:source;
}
function signature(node,i){
  const args=node[2].map(([tag,x],position)=>{
    const text=(tag==='value'?'@':'')+name(x);
    return position===i?'<b>'+text+'</b>':text;
  });
  return name(node[1])+'('+args.join(', ')+')';
}
export function argumentLinks(doc,url){
  const index=new WeakMap();
  const rules=new Map(doc.relations.map(r=>[r.name,r]));
  function of(r){
    if(!index.has(r))index.set(r,bindingIndex(r));
    return index.get(r);
  }
  function find(r,at,position){
    if(!r||!/^\d+$/.test(at)||!/^\d+$/.test(position))return null;
    const call=of(r).calls[Number(at)];
    return call?.args[Number(position)]?call.node:null;
  }
  function operand(r,field,site){
    if(!r||!/^\d+$/.test(field)||!/^\d+$/.test(site))return null;
    const use=of(r).fields[Number(field)]?.sites[Number(site)];
    return use&&use.call===undefined?use.node:null;
  }
  function position(r,node,i){
    if(!r)return null;
    const data=of(r);
    return data.calls[data.indexOf(node)]?.args[i]??null;
  }
  function link(r,location,more,content){
    const where=location.coverage?{coverage:1}:{ground:location.clause};
    return '<a href="'+esc(url('rules',{rule:r.name,...where,...more}))+'">'+content+'</a>';
  }
  function use(r,field,site){
    const {node,location,call,position}=site;
    const details=call===undefined?link(r,location,
      {field:of(r).fields.indexOf(field),site:field.sites.indexOf(site)},explicit(node,[])):
      link(r,location,{at:call,arg:position},signature(node,position))+' · שדה '+(position+1);
    // A local binding has a single ground, identified in the panel.
    const where=field.location?'':'<div class="where">'+origin(location)+'</div>';
    return '<li>'+details+where+'</li>';
  }
  function places(r,field,exclude){
    const sites=field.sites.filter(s=>!exclude||s.node!==exclude.node||
      (exclude.position!==undefined&&s.position!==exclude.position));
    if(!sites.length)return '<p>'+(exclude?'אין עוד אזכורים של המשתנה בכלל זה.':
      'השדה אינו מוזכר בתנאים של ההגדרה הזאת.')+'</p>';
    const list=(slice,start=1)=>'<ol start="'+start+'">'+slice.map(s=>use(r,field,s)).join('')+'</ol>';
    const n=8;
    return list(sites.slice(0,n))+(sites.length>n?'<details><summary>שאר המופעים ('+
      (sites.length-n)+')</summary>'+list(sites.slice(n),n+1)+'</details>':'');
  }
  function operands(rule,piece){
    const node=operandSource(piece);
    if(!node||!['equal','compare','mul','add','sub'].includes(node[0]))return '';
    const vars=of(rule).fields.filter(f=>f.sites.some(s=>s.node===node));
    return vars.map(f=>'<details class="route"><summary>מעקב אחר המשתנה · '+title(f)+'</summary>'+
      '<p>'+descriptions[f.scope]+'</p>'+
      places(rule,f,{node})+'</details>').join('');
  }
  // Start at the declared field, before choosing a ground. An occurrence
  // in the coverage test is distinct from a use in a particular ground.
  function heading(r,mentions=[],selected){
    return of(r).heading.map((f,i)=>{
      const chosen=selected===i;
      const spoken=mentions[i]?'״'+esc(mentions[i])+'״ · ':'';
      return '<details class="route" data-field="'+i+'"'+(chosen?' open':'')+'>'+
        '<summary'+(chosen?' class="chosen-role"':'')+'>'+spoken+'שדה '+(i+1)+' · '+title(f)+
        ' ('+f.sites.length+')</summary>'+places(r,f)+'</details>';
    }).join('');
  }
  function button(call,key,i){
    const {rule,node}=call;
    if(!rules.has(node[1])&&!position(rule,node,i))return '';
    return ' <button type="button" class="trace" data-trace="'+key+'" data-position="'+i+'">מעקב אחר השדה</button>';
  }
  function trace({node,rule},key,i){
    const from=position(rule,node,i);
    const target=rules.get(node[1]);
    const to=target&&of(target).heading[i];
    const heading='<button type="button" class="description" data-description="'+key+
      '" data-position="'+i+'">חזרה להסבר</button><h2>שדה '+(i+1)+' · '+signature(node,i)+'</h2>';
    const local=from?'<h3>בכלל שבו מופיע הביטוי · '+name(rule.name)+'</h3>'+
      '<p>'+title(from)+' · '+descriptions[from.scope]+(from.location?' · '+origin(from.location):'')+'</p>'+
      '<h4>מופעים נוספים של אותו משתנה</h4>'+places(rule,from,{node,position:i}):
      node[2][i][0]==='value'?'<p>ערך קבוע · '+name(node[2][i][1])+'</p>':'';
    const onward=to?'<h3>בהגדרת '+name(node[1])+'</h3>'+
      '<p>שדה '+(i+1)+' בכותרת ההגדרה · '+title(to)+'</p>'+places(target,to):
      '<p>למושג אין הגדרה מקומית נוספת.</p>';
    return '<div class="route">'+heading+local+onward+
      '<p class="wording">המופעים מציינים היכן המשתנה מוזכר. הם יכולים להשתייך לחלופות שונות. עצם האזכור אינו קובע שהתנאי התקיים או שינה את התשובה.</p></div>';
  }
  let unused;
  function overview(open){
    if(!unused){
      unused=[];
      for(const r of rules.values()){
        const data=of(r);
        if(data.unresolved.length)continue;
        for(const f of data.heading)if(!f.sites.length)unused.push([r,f]);
      }
    }
    if(!unused.length)return '';
    const rows=unused.map(([r,f])=>'<li><a href="'+esc(url('rules',{rule:r.name}))+'">'+
      name(r.name)+'</a> · שדה '+(f.position+1)+' · '+title(f)+
      ' · <a href="'+esc(url('code',{section:r.line}))+'">לקוד</a></li>');
    return '<details class="joins unused"'+(open?' open':'')+'><summary>שדות שאינם מוזכרים בתנאים ('+
      unused.length+')</summary><p>השדה נדרש בשאלה, אך אינו מופיע בגוף ההגדרה או בתנאי התחולה שלה. ייתכן שהשדה נשמר כדי להתאים לכללים אחרים. תשובה שמתקבלת מחוץ להגדרה עשויה להיות תלויה בו.</p>'+
      '<ol>'+rows.join('')+'</ol></details>';
  }
  return {overview,button,trace,find,operand,operands,heading};
}
