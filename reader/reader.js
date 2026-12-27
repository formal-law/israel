import {reviewInputs} from './distinctions.mjs';
import {readingIndex} from './reading.mjs';
import {printer, escape as esc, name, bindings} from './structure.js';
import {meaning} from './layout.js';
import {lexicon, definition} from './hebrew.js';
import {vocabularyFor} from './terms.js';
import {annotations} from './annotations.js';
import {argumentLinks, operandSource} from './arguments.js';
import {review as reviewRoles} from './roles.js';
import {words, mode, wordingNotes, groundLabel} from './he.js';
import {layout} from './planned.js';

const $ = id => document.getElementById(id);
const dialog = document.querySelector('dialog');
const mobile = matchMedia('(max-width:760px)');
const views = {rules:'כללים', text:'נוסח החוק', inputs:'נתונים', code:'קוד'};
const latest = b => b.editions.at(-1);
const title = e => e.title.split('\n')[0];
const norm = s => s.replace(/[״׳"'.,־_–-]/g,' ').replace(/\s+/g,' ').trim().toLowerCase();
const num = n => n.toLocaleString('he');
const date = s => s.split('-').reverse().join('.');
const pageSize = 30;
const bySection = new Map(), conclusions = new Map();
const ordering = r=>r.clauses.reduce((best,c)=>Math.min(best,...c.sections.map(k=>bySection.get(k).order)),Infinity);
function prepare(data){
  // Assign occurrence IDs before arranging the definitions by citation.
  occurrences=readingIndex(data);
  published=new Map(data.relations.map((r,i)=>[r,i]));
  ({compounds,positions}=reviewInputs(data,['או']));
  roles=reviewRoles(data,url);
  paths=argumentLinks(data,url);
  notes=annotations(data,url);
  lex=vocabulary(data);
  bySection.clear();
  data.sections.forEach((item,order)=>bySection.set(item.id,{order,item,rules:new Set()}));
  for(const r of data.relations){
    for(const clause of r.clauses)for(const id of clause.sections)bySection.get(id).rules.add(r);
    r.order=ordering(r);
  }
  data.relations.sort((a,b)=>a.order-b.order);
}

let index, books, current, doc, edition, view, serial=0, calls=[], expressions=[], relations, inputs;
let page=0, lex, roles, paths, notes, compounds, positions, review, occurrences;
const fluent=()=>!['explicit','planned'].includes($('style').value);
let published, planning;
// One planner for each loaded edition, made when its style is first chosen.
// A book without a record still prints, in the words of its identifiers.
async function loadPlanner(){
  const target=doc;
  if($('style').value!=='planned'||!target||planning?.doc===target)return;
  const [{planner},record]=await Promise.all([import('./planner.mjs'),
    fetch('records/'+encodeURIComponent(target.id)+'.json').then(r=>{
      if(r.status===404)return {};
      if(!r.ok)throw Error(String(r.status));
      return r.json();
    })]);
  if(doc===target)planning={doc:target,planner:planner(target,record,'he'),provisions:new Map()};
}
function provision(r){
  const {planner,provisions}=planning;
  if(!provisions.has(r)){
    try{provisions.set(r,planner.provision(r,{limit:20000}))}
    catch(error){console.error(r.name,error);provisions.set(r,{declined:error.message})}
  }
  return provisions.get(r);
}
const wordsNotes={
  review:'ניסוח כלל זה טעון בדיקה: ההגדרה השתנתה מאז שנבחרו המילים.',
  disabled:'חלק מהמילים שנרשמו לכלל זה נפסלו ואינן בשימוש.'
};
function wordsNote(r){
  return [...new Set(planning.planner.book.notes.filter(n=>n.name===r.name).map(n=>n.status))]
    .map(status=>'<p class="wording">'+wordsNotes[status]+'</p>').join('');
}
function plannedRule(r,p){
  const link=(id,text)=>{
    let site=occurrences.byId.get(id);
    const negative=site?.op==='not';
    if(negative)site=occurrences.byId.get(id+'.l');
    if(site?.op!=='call')return;
    const context=site.args.filter(a=>a.op==='role').map(a=>[a.name,a.sort]);
    const key=register(site.node,context,{negative},r);
    return '<a class="predicate" data-call="'+key+'" data-node="'+id+'">'+text+'</a>';
  };
  const head=(id,text)=>'<a class="head" data-node="'+id+'" data-conclusion="'+esc(r.name)+'" href="'+
    esc(url('code',{section:r.line}))+'" title="'+esc(r.name)+'">'+text+'</a>'+notes.category(r.name,true);
  const ground=i=>{
    const c=r.clauses[i];
    if(r.clauses.length===1)
      return c.sections.length===1&&c.label.split(' ')[0]===c.sections[0]?'':' '+cite(c);
    return ' '+cite(c)+(c.sections.length?'<small class="ground-label">'+groundLabel(c.label)+'</small>':'');
  };
  return '<div class="definition">'+layout(planning.planner,p,published.get(r),{head,link,cite:ground})+
    wordsNote(r)+signature(r)+'</div>';
}
function vocabulary(data){
  const style=$('style').value;
  const words=style==='reading'||style==='shared'?
    vocabularyFor(data,{sharedOnly:style==='shared'}):undefined;
  return lexicon(data,words,()=>roles.keys);
}
function toggle(closed){
  document.body.classList.toggle('closed',closed);
  $('toggle').setAttribute('aria-expanded',String(!closed));
}
$('toggle').onclick=()=>toggle(!document.body.classList.contains('closed'));
toggle(mobile.matches);
function info(html){
  $('detail').innerHTML=html;
  dialog.showModal();
  dialog.scrollTop=0;
}
$('close').onclick=()=>dialog.close();
function showType(element){
  info(notes.describe(element.dataset.sort,element.dataset.value));
  $('close').focus();
}
dialog.addEventListener('click',e=>{
  const follow=e.target.closest('[data-trace]');
  if(follow){
    const key=Number(follow.dataset.trace);
    info(paths.trace(calls[key],key,Number(follow.dataset.position)));
    dialog.querySelector('[data-description]').focus();
    return;
  }
  const type=e.target.closest('[data-sort]');
  if(type){showType(type);return}
  const link=e.target.closest('[data-description]');
  if(link){
    reveal(link.dataset.description,Number(link.dataset.position));
    $('close').focus();
  }
  if(e.target.closest('a'))dialog.close();
});
$('info').onclick=()=>info('<h2>על המהדורה</h2>'+
  '<p>הכללים מוצגים ישירות ממבנה הפורמליזציה. בנוסח הקריאה אפשר להזכיר פעם אחת משתתפים משותפים. חלק מהשמות והמשפטים נכתבו במילון של החוק. בחרו ״מילון כללי״ כדי לוותר על ניסוחים אלה, ״ללא מילון״ כדי לראות רק את סידור התנאים, או ״מפורש״ כדי לראות את השמות וכל המשתתפים שבקוד.</p>'+
  '<p>לחיצה על מושג מציגה את התפקידים והקישור להגדרה. ההדגשה מבחינה בין מושגים לבין פעולות לוגיות. אפשר לבחור מילת קישור מסומנת או השוואה כדי לעיין בתנאי המלא. הסימון ״נתון אחד״ מופיע כשהמילה ״או״ כלולה בשם של נתון יחיד. חלופות לאותה הגדרה מוצגות בנפרד.</p>'+
  '<p>כדי לברר אם שני תנאים עוסקים באותו אדם או באותו חפץ, בחרו משתתף בכותרת או ברשימה שאחרי ״לעניין״. תוכלו לעקוב אחריו בכל אחת מהחלופות. לחיצה על כותרת עם Ctrl או ⌘ פותחת את הקוד.</p>'+
  '<p>בתוך תנאי אפשר לבחור ביטוי ואחר כך ״מעקב אחר השדה״. הקישורים מציגים היכן מופיע אותו משתנה וכיצד הוא משמש בהגדרה שאליה מפנה הביטוי.</p>'+
  '<p>זו קריאה מחקרית. התצוגה אינה בודקת שהכללים ניתנים להרצה או שהמודל שלם. תאריך הפרסום אינו בהכרח מועד התחילה.</p>'+
  '<p>גרסת המאגר <bdi>'+esc(index.pin.slice(0,12))+'</bdi></p>'+
  (edition?'<p>'+esc(edition.act)+'</p><p><a target="_blank" rel="noopener" href="'+esc(edition.url)+'">'+esc(edition.citation)+'</a></p><code>'+esc(edition.sha)+'</code>':''));
function url(tab='rules',options={}){
  const q=new URLSearchParams({view:tab});
  if(edition!==latest(current))q.set('edition',edition.sha);
  for(const [k,v] of Object.entries(options))q.set(k,v);
  return '#'+encodeURIComponent(current.id)+'?'+q;
}
const link=(id,label)=>'<a href="#'+encodeURIComponent(id)+'"'+(current?.id===id?' aria-current="page"':'')+'>'+label+'</a>';
function list(){
  const query=norm($('find').value);
  const found=books.filter(b=>b.search.includes(query));
  $('count').textContent=query?(found.length===1?'תוצאה אחת':num(found.length)+' תוצאות'):num(books.length)+' מסמכים';
  $('results').innerHTML=found.map(b=>link(b.id,esc(title(latest(b))))).join('')||'אין תוצאות';
  if(!query)$('results').querySelector('[aria-current]')?.scrollIntoView({block:'nearest'});
}
$('find').oninput=list;
$('find').onkeydown=e=>{if(e.key==='Enter')document.querySelector('#results a')?.click()};
$('results').onclick=e=>{if(mobile.matches&&e.target.closest('a'))toggle(true)};
function home(){
  document.title='ספר החוקים · ישראל';
  const primary=books.filter(b=>!b.supplement);
  const total=books.reduce((n,b)=>n+b.editions.length,0);
  const choices=['lost','gift','lease','agency','time','judiciary'].map(id=>books.find(b=>b.id===id)).filter(Boolean);
  $('page').innerHTML='<div class="landing"><div class="eyebrow">ישראל · מהדורת מחקר</div><h1>ספר החוקים</h1>'+
    '<p class="intro">'+num(primary.length)+' חוקים, '+num(books.length-primary.length)+' הוראות שעה ו־'+num(total)+' נוסחים. בחרו חוק כדי לקרוא את הכללים, לעיין בנתונים שעליהם הם נשענים ולהשוות לנוסח החוק.</p>'+
    '<button id="choose">חיפוש בכל החוקים</button><div class="shelf">'+choices.map(b=>link(b.id,esc(title(latest(b)))+
    '<small>'+num(latest(b).rules)+' הגדרות ←</small>')).join('')+'</div></div>';
  if(document.querySelector('meta[name=archive]')){
    const archive=document.createElement('a');
    archive.href='./archive/';
    archive.textContent='למהדורה המאוירת הקודמת ולשאלות לדוגמה ←';
    $('page').append(archive);
  }
  $('choose').onclick=()=>{toggle(false);$('find').focus()};
}
// A caller supplies only the head tuple. Local witnesses do not cross
// that boundary even when two clauses use the same spelling.
function signature(r){
  if(!r?.clauses.some(c=>c.witnesses.length))return '';
  const head=r.roles.length?bindings(r.roles):'ללא ארגומנטים';
  return '<div class="signature"><div>השאלה נשאלת לפי '+head+'</div>'+
    r.clauses.map(c=>c.witnesses.length?'<div>'+(r.clauses.length>1?groundLabel(c.label)+' · ':'')+
      'משתנים מקומיים: '+bindings(c.witnesses)+'</div>':'').join('')+
    '<div>בקריאה לכלל אפשר לציין רק את משתני הכותרת. משתנה מקומי מזוהה בתוך החלופה שלו בלבד.</div></div>';
}
function direction(entry,syntax){
  if(!entry)return '';
  return entry.groups.map(g=>{
    const fields=g.positions.map(i=>'<bdi>'+(i+1)+'</bdi>').join(', ');
    const unknown=g.unnamed.map(i=>'<bdi>'+(i+1)+'</bdi>').join(', ');
    const missing=g.positions.length===g.unnamed.length?'אינם נושאים שמות תפקידים':
      'כוללים שדות ללא שם ('+unknown+')';
    return '<p class="direction">השדות '+fields+' מסוג '+name(g.sort)+' '+missing+
      '. סדר הארגומנטים קבוע בקוד.'+(syntax?' בחירת הנושא הדקדוקי מבוססת על המילון.':'')+'</p>';
  }).join('');
}
function variants(label){
  const names=lex.contexts(label);
  if(!names.length)return '';
  const rows=names.map(({caller,positive})=>
    '<li><a href="'+esc(url('rules',{rule:caller}))+'">'+name(caller)+'</a> – '+esc(positive)+'</li>');
  return '<div class="variants"><p>ניסוחים לפי הקשר לאותו מושג</p><ol>'+rows.join('')+'</ol></div>';
}
function conclusion(r,head,selected){
  const origin=conclusions.get(r);
  const formal=name(r.name)+'('+bindings(r.roles)+')';
  const note=wordingNotes(r,origin);
  const mentions=[];
  for(const el of head.closest('.definition').querySelectorAll('[data-heading-field]'))
    mentions[el.dataset.headingField]=el.textContent;
  info('<h2>'+esc(head.textContent)+'</h2><div class="usage">כאן מוגדר המושג '+formal+'</div>'+
    note.map(text=>'<p class="wording">'+esc(text)+'</p>').join('')+notes.category(r.name)+
    variants(r.name)+signature(r)+paths.heading(r,mentions,selected)+
    '<a href="'+esc(url('code',{section:r.line}))+'">לקוד ההגדרה ←</a>');
}
function reveal(key,position){
  const {node:[,label,args],context,origin,site,rule}=calls[key];
  const r=relations.get(label), input=inputs.get(label);
  const target=r||input, env=new Map(context);
  const ext=label.split('.');
  const parent=index.books.find(b=>b.id===current.supplement);
  const other=parent&&ext[0]==='זמן'?link(parent.id+'',esc(title(latest(parent)))):'';

  const slots=args.map(([kind,x],i)=>{
    const field=target?.roles[i];
    const slot=field?(field[0]?name(field[0])+' · ':'')+notes.field(field[1],kind==='value'?x:undefined):'ארגומנט '+(i+1);
    const reference=origin?.references?.[i];
    const binding=occurrences.byId.get(site.args[i].target);
    const scope={head:'בכותרת הכלל',witness:'משתנה קיומי',some:'משתנה קיומי בתנאי זה',
      every:'לכל ערך בתנאי זה',count:'משתנה בספירה',sum:'משתנה בסכימה'}[binding?.scope];
    const earlier=origin?.describedBy?.[i];
    const description=earlier?document.querySelector('[data-call="'+earlier.key+'"]').textContent:'';
    const same=earlier?'<div>אותו משתנה כמו ב<button type="button" class="description" data-description="'+
      earlier.key+'" data-position="'+earlier.position+'">״'+esc(description)+'״</button></div>':'';
    const note=reference&&scope?' · '+name(reference)+' ('+scope+')':scope?' · '+scope:'';
    const mention=origin?.mentions?.[i];
    const syntax=origin?.syntax;
    const subject=syntax?.subject===i;
    const shared=subject&&syntax.relative||(subject||origin?.inherited)&&origin.implicit===i;
    const printed=mention?'״'+esc(mention)+'״ · ':shared?'נושא משותף · ':'';
    const grammar=subject&&!shared?'נושא דקדוקי · ':'';
    return '<li'+(i===position?' class="chosen-role"':'')+'>'+printed+grammar+slot+' ← '+name(x)+
      ' ('+(kind==='value'?'ערך קבוע':name(env.get(x)||'תפקיד'))+')'+note+same+paths.button(calls[key],key,i)+'</li>';
  });
  const phrase=document.querySelector('[data-call="'+key+'"]').textContent;
  const applied=origin?.appliedGround;
  const ground=applied!==undefined?r?.clauses.findIndex(c=>c.label===applied):-1;
  const destination={rule:label,...(ground>=0?{ground}:{})};
  const purpose={source:'נתון שממצאיו עשויים להשתנות',current:'דיווח מן הרשומה הנוכחית',
    alternative:'דיווח מן החלופה הנבדקת'}[origin?.purpose];
  const defined=r&&(r.clauses.length===1?'מושג המוגדר בכלל אחד':'מושג המוגדר ב־'+num(r.clauses.length)+' כללים');
  const use=rule?'בהגדרת ״'+name(fluent()?lex.term(rule.name):rule.name)+'״':'';
  const cause=origin?.ground?groundLabel(origin.ground):'';
  info('<h2>'+esc(phrase)+'</h2><p>'+(defined||(input?mode[input.mode]:'הפניה חיצונית. במסמך זה אין הגדרה מקומית.'))+
    '</p><code>'+esc(label+'('+args.map(([kind,x])=>kind==='value'?'@'+x:x).join(', ')+')')+'</code>'+
    notes.category(label)+wordingNotes(target,origin).map(note=>'<p class="wording">'+esc(note)+'</p>').join('')+
    signature(r)+variants(label)+(target?roles.facts(label,target,origin?.assumption,origin?.single):'')+
    (origin?.coverage?'<p>זהו תנאי לתחולת ההגדרה. מחוץ לתחום זה נדרשת תשובה חיצונית.</p>':'')+
    (purpose?'<p>'+purpose+'</p>':'')+
    (applied!==undefined?'<p>נבדקת החלופה ״'+groundLabel(applied)+'״ בלבד.</p>':'')+
    (use||cause?'<p class="usage">'+[use,cause].filter(Boolean).join(' · ')+'</p>':'')+
    (origin?.antecedent?'<p>זו הרישה של תנאי. הכלל אינו דורש שיהיה מי שעומד בה. אם היא מתקיימת, נדרש גם ההמשך.</p>':'')+
    (origin?.negative?'<p>התנאי מופיע בשלילה. כדי לברר אם הוא הכרחי, יש לבדוק את החלופות בכלל.</p>':'')+
    (phrase!==label&&fluent()?'<small>התפקידים מוצגים להלן לפי סדרם בקוד.</small>':'')+
    direction(positions.get(label),origin?.syntax)+
    (compounds.has(label)?'<p>הפורמליזציה דורשת נתון אחד. המילה ״או״ מופיעה בשם הנתון. אין כאן שני תנאים שאפשר לבחון בנפרד.</p>':'')+
    (!compounds.has(label)&&lexicalOr(phrase)?'<p>המילה ״או״ שייכת לניסוח של מושג אחד. כאן יש קריאה אחת למושג. אפשר לבדוק את מבנהו בנפרד.</p>':'')+
    (slots.length?'<ol>'+slots.join('')+'</ol>':'')+
    (other?'<p>חוק קשור: '+other+'</p>':'')+
    (target?'<a href="'+esc(url(r?'rules':'inputs',destination))+'">'+(r?'מעבר להגדרה':'מעבר לנתון')+' ←</a>':''));
}
function register(node,context,origin,rule){
  const site=occurrences.at(node);
  if(site?.op!=='call')throw Error('Expected one source occurrence');
  const parent=occurrences.byId.get(site.parent);
  const ground=occurrences.byId.get(site.source.origin);
  const details={...origin,purpose:site.purpose,coverage:rule?.coverage===node,
    ground:ground?.label?.name,appliedGround:parent?.op==='applies'?parent.node[1]:undefined};
  return calls.push({node,context,origin:details,rule,site})-1;
}
const expr=printer(words,register,node=>roles.binder(node));
const explicit=printer(words);
const operations={
  and:['תנאים מצטברים','כל התנאים בקבוצה זו צריכים להתקיים.'],
  or:['חלופות','די בתנאי אחד בקבוצה זו. ייתכן שיתקיימו כמה מהם יחד.'],
  not:['שלילה','הביטוי שולל את התנאי שבתחומו.'],
  none:['שלילת כל החלופות','אף אחד מהתנאים בקבוצה אינו מתקיים.'],
  notAll:['לפחות תנאי אחד אינו מתקיים','די בכך שתנאי אחד ייכשל, גם אם האחרים מתקיימים.'],
  except:['סייגים','נדרש התנאי הראשון, ונוסף עליו נדרש שכל אחד מהסייגים לא יתקיים.'],
  implies:['תנאי','אם התנאי הראשון מתקיים, גם השני צריך להתקיים. בניסוח המפורש, די בכך שהראשון אינו מתקיים או שהשני מתקיים.'],
  applies:['תחולת חלופה','נבדק אם החלופה הנקובה חלה על המשתתפים האלה. תחולת חלופה אחרת של אותה הגדרה אינה מספיקה.'],
  count:['ספירה','כל ערך מתאים נספר פעם אחת, גם אם כמה טעמים מבססים את התנאי.'],
  sum:['סכימה','הערך בשדה האחרון מתווסף פעם אחת לכל צירוף מתאים. שני צירופים שונים עשויים לתרום אותו סכום.'],
  size:['גודל הקבוצה','מספר הערכים מהסוג שצוין, בלי תנאי נוסף.'],
  measured:['יחידות מידה','המספר נמדד ביחידות של הסוג הנקוב. בתצוגה לא נעשתה המרה.'],
  some:['קיום','די בערך אחד מהסוג המצוין המקיים את כל התנאי שבתחום הכמת. ייתכנו כמה ערכים כאלה.'],
  every:['לכל ערך','התנאי נדרש לכל ערך מהסוג המצוין. אם אין ערכים כאלה, התנאי הכללי מתקיים.'],
  witness:['משתנה מקומי','נדרש לפחות ערך אחד שמקיים את התיאור כולו. ייתכנו כמה ערכים מתאימים.'],
  relative:['משתנה משותף','כל התנאים בתיאור נבדקים לגבי אותו ערך.'],
  equal:['זהות','שתי ההפניות מציינות את אותו ערך.'],
  add:['חיבור','מחברים את שני הערכים.'],
  anniversary:['מניין שנים','מוסיפים לשנה את מספר השנים הנקוב. מספרי החודש והיום נשארים כפי שהם בחישוב.'],
  sub:['חיסור','מפחיתים את הערך השני מן הראשון.'],
  mul:['כפל','מכפילים את שני הערכים.']
};
const comparisonNotes={
  '<':'נדרש ערך קטן ממש. ערך הסף אינו נכלל.',
  '>':'נדרש ערך גדול ממש. ערך הסף אינו נכלל.',
  '≤':'נדרש ערך קטן מערך הסף או שווה לו.',
  '≥':'נדרש ערך גדול מערך הסף או שווה לו.',
  '=':'שני הערכים צריכים להיות שווים.'
};
function operation(piece){
  if(piece.kind==='across'){
    const whole=piece.parts.some(x=>x.kind==='record');
    const extent=whole?'נבחנות כל ההכרעות הפתוחות, לרבות תשובות חיצוניות.':
      'ניתן לשנות רק את הממצאים הפתוחים שעליהם נשענים הנתונים המפורטים.';
    const quantifier=piece.value?'התנאי נדרש בכל החלופות המתאימות. אם אין חלופה מתאימה, הדרישה מתקיימת.':
      'חייבת להיות לפחות חלופה מתאימה אחת המקיימת את התנאי.';
    return ['בדיקת חלופות',extent+' ההנחות ממשיכות לחול. '+quantifier];
  }
  return piece.kind==='compare'?['השוואה',comparisonNotes[piece.value]]:operations[piece.kind];
}
function explain(key){
  const {rule,piece,clause,context}=expressions[key];
  const [title,description]=operation(piece);
  const formula=context?piece.source:meaning(piece);
  const locals=context?context.slice(rule.roles.length):clause.witnesses.concat(piece.outer||[]);
  const body=explicit(formula,rule.roles.concat(locals));
  const equality=piece.kind==='not'?piece.parts.find(x=>x.kind==='equal'):piece;
  const type=piece.member??equality?.member;
  const typedName=type?.wording;
  const lexical=typedName?'<p class="wording">'+
    (typedName.source==='book'?'מילון החוק':'מילון משותף')+' · השם ״'+esc(typedName.text)+'״</p>':'';
  const roster=type?'<p>הערך '+name(type.value)+' בסוג '+notes.field(type.sort,type.value)+'</p>':'';
  info('<h2>'+esc(title)+'</h2><p>'+esc(description)+'</p>'+
    '<div class="expression" dir="rtl">'+body+'</div>'+lexical+roster+roles.choices(piece.source)+
    (locals.length?'<p>משתנים מקומיים: '+bindings(locals)+'</p>':'')+
    paths.operands(rule,piece)+'<p>'+groundLabel(clause?.label??'תחום ההגדרה')+'</p>'+
    '<a href="'+esc(url('code',{section:rule.line}))+'">לקוד ההגדרה ←</a>');
}
function heading(r){
  return name(fluent()?lex.term(r.name):r.name)+(r.roles.length?' <span class="args">('+bindings(r.roles)+')</span>':'');
}
function phrasedHeading(phrase){
  return phrase.parts.map(p=>{
    if(typeof p==='string')return esc(p);
    return '<span data-heading-field="'+p.position+'">'+esc(p.text)+'</span>';
  }).join(esc(phrase.separator));
}
function cite(c){
  if(!c.sections.length)return '<small>'+groundLabel(c.label)+'</small>';
  const marker=c.label.split(' ')[0];
  return [...new Set(c.sections)].map(id=>{
    const display=c.sections.length===1?marker:id;
    return '<a class="citation" title="'+esc(c.label)+'" href="'+
      esc(url('text',{section:id}))+'">סעיף <bdi>'+esc(display)+'</bdi></a>';
  }).join(' ');
}
function schedule(r,groups,title){
  const source=r.clauses[0].sections;
  const common=source.length>0&&r.clauses.every(c=>
    c.sections.length===source.length&&c.sections.every((s,i)=>s===source[i]));
  const links=common?[...new Set(source)].map(id=>{
    const description=bySection.get(id).item.title;
    const label=/^[a-z]/i.test(id)&&description?esc(description):'סעיף <bdi>'+esc(id)+'</bdi>';
    return '<a class="citation" href="'+esc(url('text',{section:id}))+'">'+label+'</a>';
  }).join(' '):'';
  const headers=groups.headings.concat(common?[]:['מקור']);
  const header=headers.map(s=>'<th scope="col">'+esc(s)+'</th>').join('');
  const rows=groups.items.map(({cells,condition},i)=>{
    const c=r.clauses[i];
    const values=cells.map(cell=>'<td>'+cell+'</td>').join('');
    const span=' colspan="'+headers.length+'"';
    const extra=condition?'<tr class="row-condition"><td'+span+'>תנאי נוסף לשורה זו – '+condition+'</td></tr>':'';
    return '<tbody data-ground="'+i+'"><tr>'+values+(common?'':'<td>'+cite(c)+'</td>')+'</tr>'+
      extra+'<tr class="ground-label"><td'+span+'>'+groundLabel(c.label)+'</td></tr></tbody>';
  }).join('');
  return '<div class="definition">'+title+' – '+groups.lead+'. '+links+
    '<div class="schedule" role="region" aria-label="'+esc(lex.term(r.name))+'" tabindex="0">'+
    '<table><thead><tr>'+header+'</tr></thead>'+rows+'</table></div></div>';
}
function rule(r){
  function expr(root,env,clause){
    const operator=(source,context)=>expressions.push({rule:r,clause,context,
      piece:{kind:source[0],value:source[1],source}})-1;
    return printer(words,(node,ctx)=>register(node,ctx,null,r),node=>roles.binder(node),operator)(root,env);
  }
  const planned=$('style').value==='planned';
  const checked=planned&&provision(r);
  if(checked&&!checked.declined)return plannedRule(r,checked);
  const annotate=(piece,_,index=0)=>expressions.push({rule:r,piece,clause:r.clauses[index]})-1;
  const variable=r.roles;
  const result=fluent()&&definition(r,lex,(node,env,origin)=>
    register(node,env,origin,r),
    annotate,{tables:true,conclusions:true});
  const guard=text=>'<div class="bound" data-coverage>תחום ההגדרה – '+text+
    '. מחוץ לתחום זה התשובה תלויה בקביעה חיצונית לגבי הצירוף הנבדק.</div>';
  const statement=result&&lex.statement(r.name);
  const phrased=result?.conclusion;
  const caption=phrased?phrasedHeading(phrased):statement?esc(statement.positive):'״'+name(lex.term(r.name))+'״';
  if(result)conclusions.set(r,phrased||{wording:statement?
    {kind:'statement',source:statement.source}:lex.wording(r.name)});
  const display=' data-conclusion="'+esc(r.name)+'"'+(statement?' data-statement="'+esc(r.name)+'"':'');
  const title='<a class="head"'+display+' href="'+esc(url('code',{section:r.line}))+'" title="'+esc(r.name)+'">'+caption+'</a>'+notes.category(r.name,true)+
    (result?.coverage?guard(result.coverage)+'בתחום זה':'');
  const groups=result?.groups;
  if(groups){
    if(groups.headings)return schedule(r,groups,title);
    const items=groups.items.map((body,i)=>{
      const c=r.clauses[i];
      const detail=c.sections.length?'<small class="ground-label">'+groundLabel(c.label)+'</small>':'';
      return '<li data-ground="'+i+'">'+body+' '+cite(c)+detail+'</li>';
    });
    const intro='<div class="definition">'+title+(phrased?' ':' – ')+groups.lead+':';
    return intro+'<ol class="grounds">'+items.join('')+'</ol>'+signature(r)+'</div>';
  }
  const text=result?.text;
  if(text){
    const c=r.clauses[0];
    const separator=(phrased||statement)&&!result.coverage&&text.startsWith('אם ')?' ':' – ';
    return '<div class="definition">'+title+separator+text+(text.endsWith('</ol>')?'':'.')+
      (c.sections.length===1&&c.label.split(' ')[0]===c.sections[0]?'':' '+cite(c))+signature(r)+'</div>';
  }
  const clauses=r.clauses.map((c,i)=>{
    const citation=cite(c);
    const witnesses=c.witnesses.length?(c.witnesses.length===1?'קיים ':'קיימים ')+bindings(c.witnesses)+' כך שמתקיים ':'';
    return '<p data-ground="'+i+'">'+citation+' '+(i?'או אם ':'אם ')+witnesses+
      expr(c.body,variable.concat(c.witnesses),c)+'.</p>';
  });
  return '<h2><a class="head" href="'+esc(url('code',{section:r.line}))+'" title="לקוד ההגדרה">'+heading(r)+'</a>'+notes.category(r.name,true)+'</h2>'+
    (planned?'<p class="wording">אין לכלל זה ניסוח שנבדק: מוצגת הצורה המפורשת</p>'+wordsNote(r):'')+
    (r.coverage?guard(expr(r.coverage,variable)):'')+clauses.join('');
}
function usage(r){
  const entry=compounds.get(r.name)??positions.get(r.name);
  if(!entry)return '';
  const links=entry.uses.map(u=>{
    const assumption=u.assumption!==undefined;
    const label=assumption?'הנחה '+(u.assumption+1):u.relation;
    const link=url(assumption?'inputs':'rules',{rule:label,input:r.name,use:u.occurrence,
      ...(u.coverage?{coverage:1}:{}),...(u.clause===undefined?{}:{ground:u.clause})});
    const fields=entry.groups.flatMap(g=>g.positions).toSorted((a,b)=>a-b).map(i=>{
      const [kind,x]=u.args[i]||[];
      return 'שדה '+(i+1)+' ← '+(x===undefined?'?':name((kind==='value'?'@':'')+x));
    });
    const note=u.coverage?'תחום ההגדרה':u.label;
    const outer=u.path.some(([op])=>op==='or');
    return '<li><a href="'+esc(link)+'">'+name(fluent()&&!assumption?lex.term(label):label)+'</a>'+
      (note?' · '+groundLabel(note):'')+(outer?' · מופיע בתוך ביטוי ״או״ לוגי':'')+
      (fields.length?'<div class="arguments">'+fields.join(' · ')+'</div>':'')+'</li>';
  });
  const title=entry.groups.length?'תפקידים לפי מיקום':'נתון אחד';
  return '<details class="uses"><summary>'+title+' · '+(links.length?'מופעים ישירים ('+num(links.length)+')':'אין מופעים ישירים')+
    '</summary><code>'+esc(r.name)+'</code>'+direction(positions.get(r.name))+
    (entry.markers.length?'<p>המילה ״או״ היא חלק משם הנתון. לכל צירוף של ערכים מתקבלת תשובה אחת.</p>':'')+
    (links.length?'<ol>'+links.join('')+'</ol>':'')+'</details>';
}
function navigate(n){
  const at=p=>url(view,{p,q:$('filter').value,...(review?{[review]:1}:{})});
  return '<div class="browse">'+(page?'<a href="'+esc(at(page))+'">→ הקודם</a>':'<span></span>')+
    '<span><bdi dir="ltr">'+num(page*pageSize+1)+'–'+num(Math.min(n,(page+1)*pageSize))+'</bdi> מתוך '+num(n)+'</span>'+
    ((page+1)*pageSize<n?'<a href="'+esc(at(page+2))+'">הבא ←</a>':'<span></span>')+'</div>';
}
const lexicalOr=text=>/(^|[\s״(])או([\s״)]|$)/u.test(text);
function matches(row,query){
  if(norm(JSON.stringify(row)).includes(query))return true;
  if(!row.name)return false;
  if(norm(lex.term(row.name)).includes(query))return true;
  const base=lex.statement(row.name);
  return base&&[base,...lex.contexts(row.name)].some(w=>
    [w.positive,w.negative].some(s=>s&&norm(s).includes(query)));
}
function render(target){
  conclusions.clear();
  calls=[];
  expressions=[];
  if(!doc)return;
  const q=norm($('filter').value);
  let rows,html,tools='';
  if(view==='rules'){
    rows=doc.relations;
    html=rule;
  }else if(view==='text'){
    rows=doc.sections;
    html=r=>(r.group?.length?'<small>'+r.group.map(esc).join(' · ')+'</small>':'')+'<h2><bdi class="serial">'+esc(r.id)+'</bdi>'+esc(r.title)+'</h2>'+
      r.body.map(s=>'<p>'+esc(s)+'</p>').join('')+
      Array.from(bySection.get(r.id).rules).map(x=>
        '<a class="citation" href="'+esc(url('rules',{rule:x.name}))+'">'+name(x.name)+' ←</a>').join(' ');
  }else if(view==='inputs'){
    rows=[...doc.assumptions.map((f,i)=>({f,name:'הנחה '+(i+1)})),...doc.inputs];
    const filters=[
      ['compound',compounds,'נתונים ששמם כולל ״או״','האם אפשר לבחון כל שיקול בנפרד? האם חשוב לדעת איזה מהם הכריע?'],
      ['positions',positions,'תפקידים לפי מיקום','אותו סוג מופיע בכמה שדות ולפחות אחד מהם ללא שם. מה ישתנה אם נחליף בין המשתתפים?']
    ];
    const selected=filters.find(([id])=>id===review);
    if(selected)rows=rows.filter(r=>selected[1].has(r.name));
    if(selected||filters.some(([,m])=>m.size)){
      const links=filters.filter(([id,m])=>m.size&&id!==review).map(([id,m,label])=>
        '<a href="'+esc(url('inputs',{[id]:1}))+'">'+label+' ('+num(m.size)+')</a>');
      if(selected)links.unshift('<a href="'+esc(url('inputs'))+'">כל הנתונים</a>');
      tools='<div class="audit">'+links.join(' · ')+(selected?'<p>'+selected[3]+'</p>':'')+'</div>';
    }
    if(!review&&page===0&&!q){
      const args=new URLSearchParams(location.hash.split('?')[1]);
      tools+=notes.overview(args.get('declarations')==='1')+roles.overview(args.get('joins')==='1')+
        paths.overview(args.get('unused')==='1');
    }
    html=r=>{
      const words=lex.statement(r.name);
      return '<h2>'+heading({...r,roles:r.roles||[]})+'</h2>'+
        (words?'<p>'+esc(words.positive)+'</p>'+variants(r.name):'')+
        '<p>'+(r.f?expr(r.f,[]):mode[r.mode])+'</p>'+(r.f?'':roles.facts(r.name,r))+usage(r);
    };
  }else{
    rows=doc.source.split('\n').map((line,i)=>({line,id:String(i+1)}));
    html=r=>'<pre><small>'+r.id+'　</small>'+esc(r.line)+'</pre>';
  }
  if(q)rows=rows.filter(r=>matches(r,q));
  const pos=target?rows.findIndex(r=>(r.name||r.id)===target):-1;
  if(target&&pos<0){$('page').textContent='הפריט לא נמצא בנוסח זה';return}
  if(pos>=0)page=Math.floor(pos/pageSize);
  if(page*pageSize>=rows.length)page=0;
  const nav=rows.length>pageSize?navigate(rows.length):'';
  let previous=-1;
  const body=rows.slice(page*pageSize,(page+1)*pageSize).map((r,i)=>{
    let marker='';
    if(view==='rules'&&Number.isFinite(r.order)&&r.order!==previous){
      previous=r.order;
      const item=doc.sections[r.order];
      marker='<h3><a href="'+esc(url('text',{section:item.id}))+'">סעיף <bdi>'+esc(item.id)+'</bdi> · '+esc(item.title)+'</a></h3>';
    }
    return '<section'+(i+page*pageSize===pos?' id="target"':'')+'>'+marker+html(r)+'</section>';
  }).join('');
  const extra=view==='text'&&page===0&&!q?doc.title.split('\n').slice(1).map(x=>'<p>'+esc(x)+'</p>').join(''):'';
  $('page').innerHTML=tools+nav+'<article class="'+view+'"><h1>'+esc(title(edition))+'</h1>'+extra+body+
    (!body?'<p>אין תוצאות</p>':'')+'</article>'+nav;
  for(const head of $('page').querySelectorAll('[data-conclusion]')){
    const symbol=occurrences.declaration(head.dataset.conclusion);
    for(const el of head.closest('.definition').querySelectorAll('[data-heading-field]')){
      const i=Number(el.dataset.headingField), field=symbol.binders[i];
      el.dataset.binding=field.id;
      el.title=field.name+' · '+field.sort+' · שדה '+(i+1);
      if(!head.contains(el)){
        el.setAttribute('role','button');
        el.tabIndex=0;
      }
    }
  }
  for(const a of document.querySelectorAll('[data-call]')){
    const [,label,args]=calls[a.dataset.call].node;
    const {site}=calls[a.dataset.call];
    a.dataset.occurrence=site.id;
    const applied=calls[a.dataset.call].origin?.appliedGround;
    const ground=applied!==undefined?relations.get(label)?.clauses.findIndex(c=>c.label===applied):-1;
    if(relations.has(label)||inputs.has(label))a.href=url(relations.has(label)?'rules':'inputs',
      {rule:label,...(ground>=0?{ground}:{})});
    else {a.href=url('code');a.classList.add('external')}
    if(compounds.has(label))a.classList.add('compound');
    else if(lexicalOr(a.textContent))a.classList.add(inputs.has(label)?'compound':'lexical');
    const origin=calls[a.dataset.call].origin;
    const implicit=origin?.implicit??(origin?.syntax?.relative?origin.syntax.subject:undefined);
    if(implicit!==undefined&&site.args[implicit]?.target){
      a.dataset.binding=site.args[implicit].target;
      a.dataset.implicit=implicit;
    }
    const spoken=new Set();
    for(const part of a.querySelectorAll('[data-argument]')){
      const i=Number(part.dataset.argument);
      part.title=label+' · ארגומנט '+(i+1)+' · '+args[i][1];
      const argument=site.args[i];
      part.dataset.occurrence=argument.id;
      if(argument.target)part.dataset.binding=argument.target;
      spoken.add(i);
    }
    // A short statement can carry a whole tuple. Include every omitted
    // variable when following it, but offer a single hover target only
    // when the phrase can refer to just one of them.
    const inherited=new Set(site.args.flatMap((arg,i)=>arg.target&&!spoken.has(i)?[arg.target]:[]));
    if(inherited.size)a.dataset.inherited=[...inherited].join(' ');
    if(inherited.size===1&&!a.dataset.binding)a.dataset.binding=[...inherited][0];
    a.title=(calls[a.dataset.call].origin?.negative?'שלילה · ':'')+(a.classList.contains('compound')?'נתון אחד · ':'')+label+'('+args.map(([kind,x])=>kind==='value'?'@'+x:x).join(', ')+')';
  }
  for(const el of $('page').querySelectorAll('[data-logic]')){
    const {piece}=expressions[el.dataset.logic];
    const [label]=operation(piece);
    const choice=roles.binder(piece.source);
    if(choice!==undefined)el.dataset.binder=choice;
    el.title=label+' · הצגת התנאי המלא';
    el.setAttribute('aria-label',el.textContent.trim()+' · '+el.title);
  }
  const targetRow=$('target');
  if(targetRow){
    const query=new URLSearchParams(location.hash.split('?')[1]);
    const index=query.get('ground');
    const item=view==='rules'&&/^\d+$/.test(index)&&targetRow.querySelector('[data-ground="'+index+'"]');
    const region=query.get('coverage')==='1'?targetRow.querySelector('[data-coverage]'):item||targetRow;
    const choice=query.get('choice');
    const selected=region&&view==='rules'&&/^\d+$/.test(choice)&&
      region.querySelector('[data-binder="'+choice+'"]');
    const use=query.get('use');
    // The syntax index visits the body of "across" before its reports.
    // Both printers put reports first. Follow the actual argument array
    // in this parsed document, even for two identical calls in one clause.
    const input=query.get('input');
    const entry=compounds.get(input)??positions.get(input);
    const source=entry&&/^\d+$/.test(use)&&entry.uses.find(u=>
      u.occurrence===Number(use)&&(u.assumption!==undefined?
        view==='inputs'&&target==='הנחה '+(u.assumption+1):
        view==='rules'&&u.relation===target&&(u.coverage?query.get('coverage')==='1':
          query.get('coverage')!=='1'&&u.clause===Number(index))));
    const traced=view==='rules'&&paths.find(relations.get(target),query.get('at'),query.get('arg'));
    const test=view==='rules'&&paths.operand(relations.get(target),query.get('field'),query.get('site'));
    const operator=test&&Array.from(targetRow.querySelectorAll('[data-logic]'))
      .find(el=>operandSource(expressions[el.dataset.logic].piece)===test);
    const followed=traced&&Array.from(targetRow.querySelectorAll('[data-call]'))
      .find(a=>calls[a.dataset.call].node===traced);
    if(followed){
      const position=Number(query.get('arg'));
      followed.dataset.traced=position;
      const part=followed.querySelector('[data-argument="'+position+'"]');
      if(part)part.classList.add('selected-role');
    }
    const hit=operator||followed||region&&source&&Array.from(region.querySelectorAll('[data-call]'))
      .find(a=>calls[a.dataset.call].node[2]===source.args);
    if(hit||selected)(hit||selected).classList.add('selected-use');
    else if(item)item.classList.add('selected-ground');
    (hit||selected||item||targetRow).scrollIntoView({block:hit||selected?'center':'start'});
  }
}
$('page').onkeydown=e=>{
  if((e.key==='Enter'||e.key===' ')&&e.target.matches('[data-heading-field]')){
    e.preventDefault();
    e.target.click();
    return;
  }
  if((e.key==='Enter'||e.key===' ')&&e.target.matches('[data-logic]')){
    e.preventDefault();
    explain(e.target.dataset.logic);
  }
};
$('page').onclick=e=>{
  const field=e.target.closest('[data-heading-field]');
  const head=e.target.closest('[data-conclusion]')||field?.closest('.definition').querySelector('[data-conclusion]');
  if(head&&(!(e.ctrlKey||e.metaKey)||field&&!head.contains(field))){
    e.preventDefault();
    conclusion(relations.get(head.dataset.conclusion),head,Number(field?.dataset.headingField));
    return;
  }
  const type=e.target.closest('[data-sort]');
  if(type){showType(type);return}
  const op=e.target.closest('[data-logic]');
  if(op){explain(op.dataset.logic);return}
  const a=e.target.closest('[data-call]');
  if(a&&!e.ctrlKey&&!e.metaKey){
    e.preventDefault();
    reveal(a.dataset.call,Number(e.target.closest('[data-argument]')?.dataset.argument??a.dataset.traced??a.dataset.implicit));
  }
};
// Head roles are shared by coverage and every ground of the definition.
// Witnesses and quantified roles keep their own declaration identities.
let related=[];
function clearRelated(){
  for(const el of related)el.classList.remove('same-binding');
  related=[];
}
$('page').onpointerover=e=>{
  clearRelated();
  const mention=e.target.closest?.('[data-binding]');
  if(!mention)return;
  const id=CSS.escape(mention.dataset.binding);
  related=$('page').querySelectorAll('[data-binding="'+id+'"],[data-inherited~="'+id+'"]');
  for(const el of related)el.classList.add('same-binding');
};
$('page').onpointerleave=clearRelated;
$('style').onchange=async()=>{
  if(!doc)return;
  const token=serial;
  lex=vocabulary(doc);
  try{await loadPlanner()}catch(error){failure(error);return}
  if(token!==serial)return;
  const args=new URLSearchParams(location.hash.split('?')[1]);
  render($('target')?args.get('rule'):null);
};
$('highlight').onclick=()=>{
  const on=$('page').classList.toggle('show');
  $('highlight').setAttribute('aria-pressed',String(on));
};
$('filter').oninput=()=>{page=0;render()};
$('edition').onchange=()=>{location.hash=url(view,{edition:$('edition').value})};
async function fetchDoc(e){
  if(!/^[0-9a-f]{64}$/.test(e.file))throw Error('Invalid edition');
  const res=await fetch('data/'+e.file+'.gz');
  if(!res.ok)throw Error(String(res.status));
  const bytes=await res.arrayBuffer();
  if(globalThis.crypto?.subtle){
    const hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),x=>x.toString(16).padStart(2,'0')).join('');
    if(hash!==e.file)throw Error('Digest mismatch');
  }
  const raw=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
  const data=await new Response(raw).json();
  if(data.format!=='hereby.structure/1'||data.edition!==e.sha)throw Error('Wrong edition');
  return data;
}
async function route(){
  const token=++serial;
  const [path,search]=location.hash.slice(1).split('?');
  const [key,section]=path.split('/').map(decodeURIComponent);
  const args=new URLSearchParams(search);
  const book=books.find(b=>b.id===key);
  current=book;
  edition=undefined;
  $('tabs').hidden=$('toolbar').hidden=!book;
  document.body.classList.toggle('home',!book);
  if(mobile.matches)toggle(true);
  dialog.close();
  list();
  window.scrollTo(0,0);
  if(!book){
    doc=null;
    if(['publications','questions','coverage'].includes(key)&&document.querySelector('meta[name=archive]')){
      location.replace('./archive/'+location.search+location.hash);return
    }
    if(key==='library'){home();toggle(false);$('find').focus();return}
    if(key){$('page').textContent='החוק לא נמצא';return}
    return home();
  }
  const pin=args.get('edition');
  edition=pin?book.editions.find(e=>e.sha===pin||e.date===pin):latest(book);
  if(!edition)throw Error('Unknown edition');
  view=Object.hasOwn(views,args.get('view'))?args.get('view'):section?'text':'rules';
  review=view==='inputs'&&['compound','positions'].find(id=>args.get(id)==='1');
  document.title=title(edition)+' · ספר החוקים';
  $('tabs').innerHTML=Object.keys(views).map(k=>'<a '+(k===view?'aria-current="page" ':'')+'href="'+esc(url(k))+'">'+views[k]+'</a>').join('');
  $('edition').innerHTML=book.editions.slice().reverse().map(e=>'<option '+(edition===e?'selected ':'')+'value="'+e.sha+'">'+
    (e===latest(book)?'אחרון · ':'')+date(e.date)+'</option>').join('');
  if(doc?.edition!==edition.sha||doc?.id!==key){
    doc=null;
    $('page').textContent='טעינת נוסח…';
    let data;
    try{data=await fetchDoc(edition)}catch(e){if(token===serial)throw e;return}
    if(serial!==token)return;
    if(data.id!==key)throw Error('Wrong title');
    doc=data;
    prepare(data);
    relations=new Map(doc.relations.map(r=>[r.name,r]));
    inputs=new Map(doc.inputs.map(r=>[r.name,r]));
  }
  $('style').hidden=!['rules','inputs'].includes(view);
  $('filter').value=args.get('q')||'';
  page=Math.max(1,parseInt(args.get('p'),10)||1)-1;
  await loadPlanner();
  if(serial!==token)return;
  render(args.get('section')||args.get('rule')||section);
}
function failure(error){
  $('page').textContent='לא ניתן להציג את הנוסח · '+error.message;
  console.error(error);
}
fetch('index.json').then(r=>r.json()).then(data=>{
  index=data;
  books=index.books.sort((a,b)=>title(latest(a)).localeCompare(title(latest(b)),'he'));
  for(const b of books)b.search=norm(title(latest(b))+' '+b.folder+' '+b.id);
  addEventListener('hashchange',()=>route().catch(failure));
  return route();
}).catch(failure);
