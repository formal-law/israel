import {hebrewTerms} from './hebrew-terms.js';
import {dateLiteral} from './measurements.js';

// Wording for the multi-field declarations used by the current register.
// The renderer binds every placeholder against the ordered signature.
// No entry supplies a condition, duration, threshold or conclusion of its own.
const say=(pattern,negativePattern)=>({pattern,negativePattern});
const occurrence=(...args)=>({event:true,...say(...args)});
const frames={};
const add=(signature,words)=>{
  const frame=frames[signature]??={words:{}};
  Object.assign(frame.words,words);
};

const status={
  ...Object.fromEntries(Object.entries(hebrewTerms.frames.אדם.words)
    .filter(([,entry])=>entry.classNoun).map(([key,entry])=>[key,entry.classNoun])),
  עובד_המדינה:'עובד המדינה',רוקח_מורשה:'רוקח מורשה',ממונה:'ממונה',כונס_רשמי:'כונס רשמי',
  רשם_בתפקיד:'רשם בתפקיד',שר_תחבורה:'שר התחבורה',
  אזרח_ישראל:'אזרח ישראל', אזרח_ישראלי:'אזרח ישראלי', אזרח:'אזרח',
  תושב_ישראל:'תושב ישראל', תושב_חוץ:'תושב חוץ', תושב:'תושב', יהודי:'יהודי',
  קטין:'קטין', בגיר:'בגיר', עובד:'עובד', עובד_מדינה:'עובד מדינה',
  עובד_ציבור:'עובד ציבור', שוטר:'שוטר', חייל:'חייל', שופט:'שופט',
  חבר_כנסת:'חבר הכנסת', שר:'שר', ראש_הממשלה:'ראש הממשלה',
  חבר_המועצה:'חבר המועצה', חבר_מועצה:'חבר מועצה', חבר_ועדה:'חבר ועדה',
  חבר_הוועדה:'חבר הוועדה', מנהל:'מנהל', מפקח:'מפקח', רשם:'רשם',
  בעל_רישיון:'בעל רישיון', עורך_דין:'עורך דין', רופא:'רופא', מעסיק:'מעסיק',
  נושא_משרה:'נושא משרה', בעל_מניות:'בעל מניות', בעל_שליטה:'בעל שליטה'
};
const classifications=Object.fromEntries(Object.entries(status).map(([key,text])=>[key,{classNoun:text}]));
add('אדם',classifications);
for(const time of ['מועד','תאריך','רגע','עת','זמן','יום']){
  const at='{2:at}';
  add(time,{
    תחולה:say('ההוראה חלה {1:at}','ההוראה אינה חלה {1:at}'),
    בתחולה:say('ההוראה חלה {1:at}','ההוראה אינה חלה {1:at}'),
    תחולת_החוק:say('החוק חל {1:at}','החוק אינו חל {1:at}'),
    תחילה:say('תנאי התחילה מתקיימים {1:at}','תנאי התחילה אינם מתקיימים {1:at}'),
    תחילה_כללית:say('תנאי התחילה הכללית מתקיימים {1:at}','תנאי התחילה הכללית אינם מתקיימים {1:at}'),
    תחילת_החוק:say('תנאי התחילה של החוק מתקיימים {1:at}','תנאי התחילה של החוק אינם מתקיימים {1:at}'),
    בתוקף:say('ההוראה בתוקף {1:at}','ההוראה אינה בתוקף {1:at}'),
    חוק_בתוקף:say('החוק בתוקף {1:at}','החוק אינו בתוקף {1:at}'),
    החוק_בתוקף:say('החוק בתוקף {1:at}','החוק אינו בתוקף {1:at}'),
    לאחר_התחילה:say('{1:definite} חל לאחר יום התחילה','{1:definite} אינו חל לאחר יום התחילה'),
    לפני_התחילה:say('{1:definite} חל לפני יום התחילה','{1:definite} אינו חל לפני יום התחילה')
  });
  const dated=Object.fromEntries(Object.entries(status).map(([key,name])=>
    [key,say('{1:definite} הוא '+name+' '+at,'{1:definite} אינו '+name+' '+at)]));
  add('אדם,'+time,{
    ...dated,
    ...Object.fromEntries(['תאריך_לידה','נולד','נפטר','מת'].map(id=>{
      const verb=['נפטר','מת'].includes(id)?'נפטר':'נולד';
      return [id,occurrence('{1:definite} '+verb+' '+at,'{1:definite} לא '+verb+' '+at)];
    })),
    בחיים:say('{1:definite} בחיים '+at,'{1:definite} אינו בחיים '+at),
    רשום:say('{1:definite} רשום '+at,'{1:definite} אינו רשום '+at),
    החוק_חל_על_האדם:say('החוק חל {1:על} '+at,'החוק אינו חל {1:על} '+at)
  });
  for(const office of ['משרה','תפקיד','כהונה']){
    add('אדם,'+office+','+time,{
      מכהן:say('{1:definite} מכהן {2:office} {3:at}','{1:definite} אינו מכהן {2:office} {3:at}'),
      כיהן:say('{1:definite} כיהן {2:office} {3:at}','{1:definite} לא כיהן {2:office} {3:at}')
    });
  }
  for(const item of ['הוראה','החלטה','בקשה','תקנה','תעודה','הודעה','הצעה']){
    add(item+','+time,{
      בתוקף:say('{1:definite} בתוקף {2:at}','{1:definite} אינה בתוקף {2:at}'),
      הוגשה:occurrence('{1:definite} הוגשה {2:at}','{1:definite} לא הוגשה {2:at}'),
      התקבלה:occurrence('{1:definite} התקבלה {2:at}','{1:definite} לא התקבלה {2:at}'),
      ניתנה:occurrence('{1:definite} ניתנה {2:at}','{1:definite} לא ניתנה {2:at}'),
      בוטלה:occurrence('{1:definite} בוטלה {2:at}','{1:definite} לא בוטלה {2:at}')
    });
  }
  for(const item of ['רישיון','צו','חוק','מסמך','הסכם','חוזה']){
    add(item+','+time,{
      בתוקף:say('{1:definite} בתוקף {2:at}','{1:definite} אינו בתוקף {2:at}'),
      ניתן:occurrence('{1:definite} ניתן {2:at}','{1:definite} לא ניתן {2:at}'),
      בוטל:occurrence('{1:definite} בוטל {2:at}','{1:definite} לא בוטל {2:at}'),
      נחתם:occurrence('{1:definite} נחתם {2:at}','{1:definite} לא נחתם {2:at}')
    });
  }
  add('רשות,'+time,{ממונה_על_הביצוע:say('{1:definite} ממונה על הביצוע {2:at}','{1:definite} אינה ממונה על הביצוע {2:at}')});
  for(const item of ['גוף','ועדה','מועצה','תאגיד']){
    add('אדם,'+item+','+time,{חבר:say('{1:definite} חבר {2:ב} {3:at}','{1:definite} אינו חבר {2:ב} {3:at}')});
  }
  if(time!=='תאריך'){
    const day=occurrence('{1:definite} חל {2:at}','{1:definite} אינו חל {2:at}');
    add(time+',תאריך',{ביום:day,יום:day,יום_המועד:day,יום_האירוע:day});
  }
}
add('תאריך,מספר_יום',{מספרו_בלוח:{dayNumber:'ימים'}});
add('תאריך,שנה',{בשנה:say('{1:definite} חל {2:ב}','{1:definite} אינו חל {2:ב}')});
add('מעשה,תאריך',{יום_המעשה:say('{1:definite} נעשה {2:ב}','{1:definite} לא נעשה {2:ב}')});
add('אדם,מעשה',{עשה:say('{1:definite} עשה {2:את}','{1:definite} לא עשה {2:את}')});
add('הליך,אדם',{החייב:say('{2:definite} הוא החייב {1:at}','{2:definite} אינו החייב {1:at}')});

export const conventions={
  prose:true,
  orderedDays:['מועד','רגע','זמן','יום','עת'],
  countNouns:['מניין','מספרי','מספר','כמות','סכום','שנה','גיל','שיעור','מחיר','משקל','סכום_כסף',
    'מספרים','ימים','חודשים','שנים','שעות','דקות','שקלים','אחוז','כסף','עמוד','שורה','פרט','חודשי_מאסר','ערך'],
  nouns:{רגע:'m',עת:'f',אירוע:'m',משרה:'f',מעשה:'m',רשימה:'f',מניין:'m',כנסת:'f',בחירות:'fp',
    אמנה:'f',החלטה:'f',כהונה:'f',חוק:'m',מספרי:'m',כמות:'f',מספר:'m',סכום:'m',מינוי:'m'},
  frames
};

// These two date arguments have the same sort. Bind them by declared name,
// including in a negative call. The strict day test and inclusive month
// threshold come from different shared operations.
export function calendarWords(relations){
  const library=new Set(relations.filter(r=>r.library==='calendar').map(r=>r.name));
  const frames={};
  // Only a single inclusive lower bound allows the two complementary
  // adverbs. A heading named "commencement" may also have exceptions.
  for(const r of relations){
    if(r.name!=='תחילה'||r.coverage||r.roles.length!==1||r.clauses?.length!==1)continue;
    const [[variable,sort]]=r.roles,[clause]=r.clauses;
    const [kind,op,left,right]=clause.body;
    if(!['תאריך','יום','מועד','רגע','זמן','עת'].includes(sort)||clause.witnesses.length||
       kind!=='compare'||op!=='≥'||left[0]!=='role'||left[1]!==variable||
       right[0]!=='value')continue;
    const value=right[1];
    if(!dateLiteral(value)&&!(conventions.orderedDays.includes(sort)&&/^\d{8}00$/.test(value)&&
       dateLiteral(value.slice(0,8))))continue;
    frames[sort]={words:{תחילה:{
      ...say('{1:at} כבר נכנס החוק לתוקף','{1:at} טרם נכנס החוק לתוקף'),
      when:'ביום תחילת החוק או לאחריו',negativeWhen:'לפני יום תחילת החוק'
    }}};
  }
  for(const id of ['חלפו_יותר_מ','אחרי_יותר_מ']){
    if(!library.has(id))continue;
    const frame=frames['ימים,תאריך,תאריך']??={words:{}};
    frame.words[id]=say('מ{א} עד {ב} חלפו יותר מ־{כ:duration}',
                        'מ{א} עד {ב} לא חלפו יותר מ־{כ:duration}');
  }
  if(library.has('חלפו_חודשים'))frames['חודשים,תאריך,תאריך']={words:{
    חלפו_חודשים:say('מ{א} עד {ב} חלפו לפחות {ח:duration}',
                   'מ{א} עד {ב} טרם חלפו {ח:duration}')
  }};
  return {frames,durations:{
    ימים:{variable:'מספר הימים הנקוב',one:'יום אחד',two:'יומיים',many:'ימים'},
    חודשים:{variable:'מספר החודשים הנקוב',one:'חודש אחד',two:'חודשיים',many:'חודשים'},
    שנים:{variable:'מספר השנים הנקוב',one:'שנה אחת',two:'שנתיים',many:'שנים'}
  }};
}
