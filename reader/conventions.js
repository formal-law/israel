// Wording for the multi-field declarations used by the current register.
// The renderer binds every placeholder against the ordered signature.
// No entry supplies a condition, duration, threshold or conclusion of its own.
const say=(pattern,negativePattern)=>({pattern,negativePattern});
const frames={};
const add=(signature,words)=>{
  const frame=frames[signature]??={words:{}};
  Object.assign(frame.words,words);
};

const status={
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
for(const time of ['מועד','תאריך','רגע','עת']){
  const at='{2:at}';
  add(time,{
    תחולה:say('ההוראה חלה {1:at}','ההוראה אינה חלה {1:at}'),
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
    נולד:say('{1:definite} נולד '+at,'{1:definite} לא נולד '+at),
    נפטר:say('{1:definite} נפטר '+at,'{1:definite} לא נפטר '+at),
    בחיים:say('{1:definite} בחיים '+at,'{1:definite} אינו בחיים '+at),
    רשום:say('{1:definite} רשום '+at,'{1:definite} אינו רשום '+at),
    החוק_חל_על_האדם:say('החוק חל {1:על} '+at,'החוק אינו חל {1:על} '+at)
  });
  for(const office of ['משרה','תפקיד']){
    add('אדם,'+office+','+time,{
      מכהן:say('{1:definite} מכהן {2:ב} {3:ב}','{1:definite} אינו מכהן {2:ב} {3:ב}'),
      כיהן:say('{1:definite} כיהן {2:ב} {3:ב}','{1:definite} לא כיהן {2:ב} {3:ב}')
    });
  }
  if(time!=='תאריך'){
    const day=say('{1:definite} חל {2:ב}','{1:definite} אינו חל {2:ב}');
    add(time+',תאריך',{ביום:day,יום:day,יום_המועד:day,יום_האירוע:day});
  }
}
add('תאריך,מספר_יום',{מספרו_בלוח:{dayNumber:'ימים'}});
add('מעשה,תאריך',{יום_המעשה:say('{1:definite} נעשה {2:ב}','{1:definite} לא נעשה {2:ב}')});
add('אדם,מעשה',{עשה:say('{1:definite} עשה {2:את}','{1:definite} לא עשה {2:את}')});
add('הליך,אדם',{החייב:say('{2:definite} הוא החייב {1:at}','{2:definite} אינו החייב {1:at}')});

export const conventions={
  times:['מועד','רגע'],countNouns:['מניין'],
  nouns:{רגע:'m',עת:'f',אירוע:'m',משרה:'f',מעשה:'m',רשימה:'f',מניין:'m',כנסת:'f',בחירות:'fp'},
  frames
};

// These two date arguments have the same sort. Bind them by declared name,
// including in a negative call. The strict day test and inclusive month
// threshold come from different shared operations.
export function calendarWords(relations){
  const library=new Set(relations.filter(r=>r.library==='calendar').map(r=>r.name));
  const frames={};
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
    חודשים:{variable:'מספר החודשים הנקוב',one:'חודש אחד',two:'חודשיים',many:'חודשים'}
  }};
}
