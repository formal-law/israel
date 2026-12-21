// A declared type, a word in a phrase, and evidence about a particular
// record answer three different questions. This view uses only the first.
import {valueUses} from './scope.mjs';
import {escape as esc,name} from './structure.js';
import {declarations} from './declarations.js';
import {groundLabel} from './he.js';

const classifications=new Map([['Obligation','חובה'],['Permission','רשות'],['Event','אירוע']]);
const classified=value=>classifications.has(value)?classifications.get(value)+' ('+name(value)+')':name(value);
const unit=parts=>parts.length?parts.map(esc).join(' × '):'1';
function specification(spec){
  if(!spec)return '';
  const [tag,x,y]=spec;
  if(tag==='kind')return 'סוג עצם · '+name(x);
  if(tag==='role')return 'תפקיד שערכיו נלקחים מן הסוג '+name(x);
  if(tag==='point')return 'נקודה על ציר '+name(x);
  if(tag==='unit'){
    if(!x.length&&!y.length)return 'כמות חסרת ממד';
    return 'יחידת מידה · <bdi dir="ltr">'+unit(x)+(y.length?' / '+(y.length===1?unit(y):'('+unit(y)+')'):'')+'</bdi>';
  }
  return '';
}

export function annotations(doc,url){
  const types=declarations(doc),known=new Set();
  const inputs=new Set(doc.inputs.map(r=>r.name));
  const rules=new Set(doc.relations.map(r=>r.name));
  const groups=new Map();
  const categoryRows=doc.types?.categories??[];
  for(const [sort] of [...(doc.types?.domains??[]),...(doc.types?.sorts??[])])known.add(sort);
  const bySort=new Map();
  for(const use of valueUses(doc)){
    const sort=types.carrier(use.sort);
    if(sort===null)continue;
    known.add(use.sort);
    if(!bySort.has(sort))bySort.set(sort,new Map());
    const values=bySort.get(sort);
    if(!values.has(use.value))values.set(use.value,[]);
    values.get(use.value).push(use);
  }
  const target=(view,params,text)=>'<a href="'+esc(url(view,params))+'">'+text+'</a>';
  function mention(u){
    const assumption=u.assumption!==undefined;
    const rule=assumption?'הנחה '+(u.assumption+1):u.relation;
    const params={rule,...(u.clause!==undefined?{ground:u.clause}:{})};
    const location=target(assumption?'inputs':'rules',params,name(rule));
    const job=u.node[0]==='call'?name(u.node[1])+' · שדה '+(u.position+1):'בדיקת זהות';
    const note=u.coverage?'תחום ההגדרה':u.label?groundLabel(u.label):'';
    return '<li>'+location+(note?' · '+note:'')+'<br>'+job+' ('+name(u.sort)+')</li>';
  }
  function field(sort,value){
    if(!known.has(sort))return name(sort);
    const choose=value===undefined?'':' data-value="'+esc(value)+'"';
    return '<button class="type" type="button" data-sort="'+esc(sort)+'"'+choose+'>'+name(sort)+'</button>';
  }
  function describe(sort,selected){
    const roster=types.domain(sort);
    const values=bySort.get(types.carrier(sort))??new Map();
    const ids=new Set([...(roster??[]),...values.keys()]);
    const spec=specification(types.sort(sort));
    const member=id=>{
      const uses=values.get(id)??[];
      const extra=roster&&!roster.includes(id)?' · הוזכר מחוץ לרשימה המוצהרת':'';
      const text=name(id)+extra;
      if(!uses.length)return '<div>'+text+' <small>ללא אזכור מפורש בתנאים</small></div>';
      return '<details'+(id===selected?' open':'')+'><summary>'+text+' · מופעים ('+uses.length+')</summary>'+
        '<ol>'+uses.map(mention).join('')+'</ol></details>';
    };
    return '<h2>'+name(sort)+'</h2>'+(spec?'<p>'+spec+'</p>':'')+
      (roster?'<p>ברשימה שבנוסח זה '+roster.length+' ערכים. אפשר שההרכבה המלאה תרחיב אותה.</p>':
        '<p>בקטע זה אין רשימת ערכים מפורשת לסוג זה.</p>')+
      (ids.size?'<p class="wording">המופעים מונים אזכורים מפורשים בתנאים, לרבות בהנחות ובתחומי הגדרה. אין בכך קביעה שהתקיימו.</p>':'')+
      '<div class="roster">'+(ids.has(selected)?member(selected):'')+
      [...ids].filter(id=>id!==selected).map(member).join('')+'</div>';
  }
  function category(id,heading=false){
    const code=types.category(id);
    if(!code)return '';
    return heading?' <small class="category">'+classified(code)+'</small>':
      '<p>הסיווג שהוצהר למושג – '+classified(code)+'</p>';
  }
  for(const [id,kind] of categoryRows){
    if(!groups.has(kind))groups.set(kind,[]);
    groups.get(kind).push(id);
  }
  function overview(open){
    if(!known.size&&!groups.size)return '';
    const list=[...groups].map(([kind,ids])=>{
      const links=ids.map(id=>rules.has(id)||inputs.has(id)?
        target(rules.has(id)?'rules':'inputs',{rule:id},name(id)):name(id));
      return '<div><b>'+classified(kind)+'</b> · '+links.join(' · ')+'</div>';
    });
    const sorts=Array.from(known,s=>field(s)).join(' · ');
    return '<details class="declarations"'+(open?' open':'')+
      '><summary>סוגים וסיווגים בפורמליזציה</summary>'+
      (list.length?'<p>הסיווגים נקבעו בהצהרות המחבר. התנאים להחלת כל כלל מופיעים בהגדרה שלו.</p>'+list.join(''):'')+
      (sorts?'<p>בחרו סוג כדי לראות את ההצהרה או את הערכים שנזכרו במפורש בתנאים.</p>'+sorts:'')+
      '</details>';
  }
  return {overview,category,field,describe};
}
