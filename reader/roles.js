// Structural review for the selected edition. Keep data assertions out
// of the reading. A common bound is meaningful only on admitted records.
import {escape as esc, name} from './structure.js';
import {cardinality, reviewJoins} from './keys.mjs';

export function review(doc, url) {
  const keys=cardinality(doc);
  const pairs=reviewJoins(doc,keys);
  const link=(view,args,text)=>'<a href="'+esc(url(view,args))+'">'+text+'</a>';
  const assumption=i=>{
    const title='הנחה '+(i+1);
    return link('inputs',{rule:title},title);
  };
  const call=arm=>link('rules',{rule:arm.relation},name(arm.relation))+' ('+name(arm.variable)+')';
  function pair(p){
    const target=link('rules',{rule:p.relation,ground:p.clause},name(p.relation));
    const text=p.common?'אם יש התאמה בשניהם, הערך חייב להיות זהה לפי '+assumption(p.common.assumption)+'.':
      'האם נדרש אותו ערך בשתי ההגדרות? בבדיקה זו לא נמצא אילוץ משותף שמבטיח זאת.';
    return '<li>'+target+' · '+name(p.left.sort)+'<br>'+call(p.left)+' וכן '+call(p.right)+
      '<br>'+text+'</li>';
  }
  function overview(open){
    if(!pairs.length)return '';
    return '<details class="joins"'+(open?' open':'')+'><summary>בדיקת זהות בין כללים ('+pairs.length+')</summary>'+
      '<p>בכל זוג להלן שני כללים בוחרים בנפרד ערך מקומי מאותו סוג. גם אם שם המשתנה חוזר, הבחירות עשויות להיות שונות. לעיתים זה מכוון.</p>'+
      '<p>הבדיקה עוסקת בצירופים ישירים ובהפניות פשוטות בלבד. היא אינה בודקת אם אפשר לבנות מקרה שבו הבחירות שונות.</p>'+
      '<ol>'+pairs.map(pair).join('')+'</ol></details>';
  }
  function facts(label,rel,reliesOn){
    return keys.forRelation(label).map(f=>{
      const field=i=>name(rel.roles[i][1])+' ('+(i+1)+')';
      const scope=f.keys.length?'לכל '+f.keys.map(field).join(', ')+' ':'';
      const limit=f.total?'נדרש ערך אחד בדיוק':'מותר לכל היותר ערך אחד';
      const why=f.bound.assumption===reliesOn?' הניסוח כאן נשען על היחידות והקיום שבהנחה זו.':'';
      const path=f.via.length?' דרך '+f.via.map(s=>link('rules',{rule:s},name(s))).join(', '):'';
      return '<div class="bound">'+scope+limit+' בשדה '+field(f.value)+
        ' לפי '+assumption(f.bound.assumption)+path+'.'+why+'</div>';
    }).join('');
  }
  return {keys,overview,facts};
}
