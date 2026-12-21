// Structural review for the selected edition. Keep data assertions out
// of the reading. A common bound is meaningful only on admitted records.
import {escape as esc, name, printer} from './structure.js';
import {words} from './he.js';
import {walkExpression} from './scope.mjs';
import {cardinality, reviewJoins} from './keys.mjs';

export function review(doc, url) {
  const keys=cardinality(doc);
  const pairs=reviewJoins(doc,keys);
  const link=(view,args,text)=>'<a href="'+esc(url(view,args))+'">'+text+'</a>';
  const assumption=i=>{
    const title='הנחה '+(i+1);
    return link('inputs',{rule:title},title);
  };
  // Index by the binder in the source, never by the printed name or by
  // the number of preceding links. Numbering restarts in each clause.
  const numbers=new WeakMap(),related=new WeakMap(),indexed=new Set();
  const rules=new Map(doc.relations.map(r=>[r.name,r]));
  for(const p of pairs)for(const arm of [p.left,p.right]){
    if(!arm.inline)continue;
    const clause=rules.get(p.relation).clauses[p.clause];
    if(!indexed.has(clause)){
      indexed.add(clause);
      let number=0;
      walkExpression(clause.body,node=>{if(node[0]==='some')numbers.set(node,number++)});
    }
    if(!related.has(arm.inline))related.set(arm.inline,[]);
    related.get(arm.inline).push(p);
  }
  const binder=node=>numbers.get(node);
  const choice=(p,arm)=>{
    if(!arm.inline)return link('rules',{rule:arm.relation},name(arm.relation))+' ('+name(arm.variable)+')';
    const n=binder(arm.inline);
    return link('rules',{rule:p.relation,ground:p.clause,choice:n},
      'בחירה '+(n+1)+' ('+name(arm.variable)+')');
  };
  const explicit=printer(words);
  function explanation(p){
    let text='';
    if(p.common)text+='אם שני התנאים מתקיימים, הערך חייב להיות זהה לפי '+assumption(p.common.assumption)+'.';
    if(p.disjoint){
      text+=(text?'<br>':'')+'ההשוואות מחייבות ערכים שונים. '+
        '<span class="restrictions">'+explicit(p.disjoint.left,[])+' לעומת '+explicit(p.disjoint.right,[])+'</span>.';
      if(p.common)text+='<br>בהנחה זו שני התנאים אינם יכולים להתקיים יחד.';
    }
    return text||'האם נדרש אותו ערך בשני התנאים? בבדיקה זו לא נמצא אילוץ משותף שמבטיח זאת.';
  }
  function pair(p){
    const target=link('rules',{rule:p.relation,ground:p.clause},name(p.relation));
    return '<li>'+target+' · '+name(p.left.sort)+'<br>'+choice(p,p.left)+' וכן '+choice(p,p.right)+
      '<br>'+explanation(p)+'</li>';
  }
  function overview(open){
    if(!pairs.length)return '';
    const groups=[
      ['תנאים שאינם מתיישבים',p=>p.common&&p.disjoint],
      ['זהות נדרשת',p=>p.common&&!p.disjoint],
      ['נדרשים ערכים שונים',p=>!p.common&&p.disjoint],
      ['שאלות פתוחות',p=>!p.common&&!p.disjoint]
    ];
    const content=groups.map(([title,select])=>{
      const items=pairs.filter(select);
      if(!items.length)return '';
      const list='<ol>'+items.map(pair).join('')+'</ol>';
      return pairs.length>8?'<details><summary>'+title+' ('+items.length+')</summary>'+list+'</details>':list;
    });
    return '<details class="joins"'+(open?' open':'')+'><summary>בדיקת זהות בין תנאים ('+pairs.length+')</summary>'+
      '<p>כל זוג תנאים בוחר בנפרד ערך מאותו סוג. גם כשהשם זהה בשני המקומות, מדובר בשתי בחירות. התוצאות עשויות להיות זהות או שונות.</p>'+
      '<p>הבדיקה נעזרת באילוצי יחידות ובהשוואות למספרים. היא אינה קובעת אם קיים מקרה שמקיים את שני התנאים.</p>'+
      content.join('')+'</details>';
  }
  function choices(node){
    const rows=related.get(node);
    if(!rows)return '';
    const a=rows.slice(0,3).map(p=>{
      const other=p.left.inline===node?p.right:p.left;
      return '<div class="bound">בחירה נפרדת מאותו סוג – '+choice(p,other)+'.<br>'+explanation(p)+'</div>';
    });
    if(rows.length>3)a.push(link('inputs',{joins:1},'לכל בדיקות הזהות'));
    return a.join('');
  }
  function facts(label,rel,reliesOn,single){
    return keys.forRelation(label).map(f=>{
      const field=i=>name(rel.roles[i][1])+' ('+(i+1)+')';
      const scope=f.keys.length?'לכל '+f.keys.map(field).join(', ')+' ':'';
      const limit=f.total?'נדרש ערך אחד בדיוק':'מותר לכל היותר ערך אחד';
      const why=f.bound.assumption===reliesOn?' הניסוח כאן נשען על היחידות והקיום שבהנחה זו.':
        f.bound.assumption===single?' הניסוח כאן נשען על כך שלכל מקרה יש לכל היותר מניין אחד. הכלל עצמו דורש שיהיה מניין מתאים.':'';
      const path=f.via.length?' דרך '+f.via.map(s=>link('rules',{rule:s},name(s))).join(', '):'';
      return '<div class="bound">'+scope+limit+' בשדה '+field(f.value)+
        ' לפי '+assumption(f.bound.assumption)+path+'.'+why+'</div>';
    }).join('');
  }
  return {keys,overview,facts,binder,choices};
}
