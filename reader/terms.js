// Lexical choices scoped by book and signature. No clause bodies, connectors
// between calls, or section text. A label is never used as a relation ID.
// Shared vocabulary of the register. The date convention is restricted
// to the exact sort and checked calendar literals. Similar names, integer
// identifiers and other clocks do not get that convention.
const moment=(text,definite)=>({nominal:{slot:2,text,definite}});
const dates={
  מועד_הבדיקה:moment('מועד בדיקה ל{1} זה','מועד הבדיקה ב{1} זה'),
  מועד_הכריתה:moment('מועד כריתה ב{1} זה','מועד הכריתה ב{1} זה'),
  מועד_העסקה:moment('מועד לעסקה ב{1} זה','מועד העסקה ב{1} זה'),
  תחילת_השמירה:moment('מועד לתחילת השמירה ב{1} זה','מועד תחילת השמירה ב{1} זה'),
  מועד_יצירת_היחסים:moment('מועד ליצירת היחסים ב{1} זה','מועד יצירת היחסים ב{1} זה'),
  מועד_יצירת_המישכון:moment('מועד ליצירת המישכון ב{1} זה','מועד יצירת המישכון ב{1} זה')
};
// Case frames say which field a verb governs. There is no default
// transitive reading for a pair of people, or for a legal case.
const action=(lemma,prep='את',tense='past')=>({verb:{
  lemma,tense,subject:1,complements:[[prep,2]]
}});
const transfer=(lemma,...complements)=>({verb:{
  lemma,tense:'past',subject:2,complements,columns:['','','']
}});
const signs=action('חתם','על'), agrees=action('הסכים','ל');
const holds=action('החזיק','ב','present'), attends=action('השתתף','ב');
const executes=action('ביצע'), approves=action('אישר');
const common={
  calendar:['תאריך'],
  groupDigits:['סכום'],
  nouns:{
    אדם:'m',נכס:'m',מסמך:'m',מקום:'m',פריט:'m',רישיון:'m',צו:'m',הליך:'m',צד:'m',שטר:'m',
    בקשה:'f',הצהרה:'f',ישיבה:'f',פעולה:'f',בדיקה:'f',הודעה:'f',רשות:'f',תקנה:'f',
    ועדה:{agreement:'f',afterPrefix:'וועדה'}
  },
  frames:{
    'אדם,חשבון':{words:{בעל:{counted:{slot:1,text:'בעלי ה{2}'}}}},
    'אדם,רכב,חשבון':{words:{חשבון_בפיגור:{counted:{slot:3,text:'החשבונות שבפיגור ל{1} בקשר ל{2}'}}}},
    'לוח.יום':{words:{
      מועד_התחלה:{counted:{slot:1,text:'מועדי ההתחלה'}},
      מועד_סיום:{counted:{slot:1,text:'מועדי הסיום'}}
    }},
    'אדם,ישיבה':{words:{השתתף:attends}},
    'אדם,מסמך':{words:{חתם:signs,מחזיק:holds,מסר:action('מסר')}},
    'אדם,פעולה':{words:{ביצע:executes,הסכים:agrees,אישר:approves,השתתף:attends}},
    'אדם,צו':{words:{קיבל:action('קיבל'),ביצע:executes}},
    'אדם,הליך':{words:{הסכים:agrees}},
    'אדם,בדיקה':{words:{הסכים:agrees}},
    'אדם,בקשה':{words:{הגיש:action('הגיש')}},
    'אדם,מקום':{words:{מחזיק:holds}},
    'אדם,פריט':{words:{מחזיק:holds}},
    'אדם,נכס':{words:{מחזיק:holds}},
    'אדם,רישיון':{words:{מחזיק:holds}},
    'אדם,הצהרה':{words:{חתם:signs}},
    'אדם,הודעה':{words:{חתם:signs}},
    'ועדה,תקנה':{words:{אישרה:approves}},
    'ועדה,מסמך':{words:{אישרה:approves}},
    'רשות,צו':{words:{חתמה:signs}},
    'צד,שטר':{words:{חתם:signs,מחזיק:holds}},
    'מקרה,תאריך':{words:dates},
    'נכס,תאריך':{words:{מועד_הבדיקה:moment('מועד בדיקה ל{1} זה','מועד הבדיקה של ה{1}')}}
  }
};
const terms = {
  lost:{frames:{
    'נכס,אדם,אדם':{words:{
      מסר:transfer('מסר',['את',1],['ל',3]),
      הודיע_לאדם:transfer('הודיע',['ל',3],['על',1]),
      דרש_מאדם:transfer('דרש',['מ',3],'למסור',['את',1]),
      חובת_הודעה_למחזיק:{pattern:'על {א} להודיע ל{ב} על ה{מ}'},
      השיב_לבעלים:{pattern:'{א} השיב את ה{מ} ל{ב}, שהוא בעל האבידה'},
      חובת_מסירה_למחזיק:{pattern:'על {א} למסור את ה{מ} ל{ב}'}
    }},
    'נכס,אדם':{words:{
      מוצא_מזוהה:{nominal:{slot:2,text:'מוצא ל{1}'},pattern:'{2} הוא מוצא ה{1}'},
      מצא_ונטל:{pattern:'{2} מצא את ה{1} ונטל אותו'},
      נמצא_ברשות:{pattern:'ה{1} נמצא ברשותו של {2}'},
      בעל_האבידה:{pattern:'{2} הוא בעל האבידה לעניין ה{1}'},
      דיווח_למשטרה:{verb:{lemma:'דיווח',tense:'past',subject:2,complements:['למשטרה',['על',1]]}},
      קיבל:{verb:{lemma:'קיבל',tense:'past',subject:2,complements:[['את',1]]}},
      דרישת_משטרה:{pattern:'המשטרה דרשה מ{2} למסור את ה{1}'},
      מסר_למשטרה:{verb:{lemma:'מסר',tense:'past',subject:2,complements:[['את',1],'למשטרה']}}
    }}
  }},
  il2000289: {
    namespace:/^חב[0-9]{2}(?=[א-ת])/u,
    sorts:{תאגידחברה:'תאגיד',מסמךחברה:'מסמך',צדחברה:'צד',מנייתחברה:'מניה',עסקתחברה:'עסקה',אסיפתחברה:'אסיפה'},
    frames:{
      'צדחברה,תאגידחברה,מסמךחברה':{actor:true,words:{
        חב01בעל_איגרת:{label:'בעל איגרת חוב'},
        חב01מחזיק_איגרת_רשומה_או_מוצעת_כדין:{
          pattern:'ה{1} מחזיק ב{3} של ה{2}, ואיגרת החוב רשומה או מוצעת כדין'}
      }},
      'תאגידחברה,מסמךחברה':{words:{
        חב01איגרת:{label:'איגרת חוב',pattern:'ה{2} הוא איגרת חוב של ה{1}'}
      }},
      'תאגידחברה':{
        subject:'תאגיד',
        words:{
          חב01חברה:{label:'חברה',noun:'חברה'},
          חב01חוץ:{label:'חברת חוץ'},
          חב01ציבורית:{label:'חברה ציבורית',negative:'אינה חברה ציבורית'},
          חב01פרטית:{label:'חברה פרטית'},
          חב01אגח:{label:'חברת איגרות חוב',pattern:'ה{1} הוא חברת איגרות חוב'},
          חב01התאגדה_לפי_החוק_או_פקודות_לרבות1919ו1921:{
            positive:'התאגד לפי חוק זה או לפי פקודות החברות, לרבות הפקודות משנת 1919 ומשנת 1921'},
          חב01התאגדה_בחוץ:{positive:'התאגד מחוץ לישראל'},
          חב01שותפות:{negative:'אינו שותפות'},
          חב01מניות_מוחזקות_בציבור:{positive:'מניותיה מוחזקות בידי הציבור'},
          חב01מניות_רשומות_בבורסה:{positive:'מניותיה רשומות בבורסה'},
          חב01תשקיף_מניות_לציבור:{positive:'מניותיה הוצעו לציבור על פי תשקיף'},
          חב01הצעת_מניות_בחוץ_במסמך_חובה:{positive:'מניותיה הוצעו לציבור מחוץ לישראל על פי מסמך הצעה שנדרש לפי דין'},
          חב01איגרות_מוחזקות_בציבור:{positive:'איגרות החוב שלה מוחזקות בידי הציבור'},
          חב01איגרות_רשומות_בבורסה:{positive:'איגרות החוב שלה רשומות בבורסה'},
          חב01תשקיף_איגרות_לציבור:{positive:'איגרות החוב שלה הוצעו לציבור על פי תשקיף'},
          חב01הצעת_איגרות_בחוץ_במסמך_חובה:{positive:'איגרות החוב שלה הוצעו לציבור מחוץ לישראל על פי מסמך הצעה שנדרש לפי דין'}
        }
      }
    }
  },
  il2000285:{frames:{
    'מקרה':{words:{
      תפקיד_שמירה_או_אבטחה:{personVerb:'מבצע תפקידי שמירה או אבטחה'},
      שוטר:{personNoun:'שוטר'},סוהר:{personNoun:'סוהר'},חייל:{personNoun:'חייל'},
      חומרה_או_נסיבות_מצדיקות:{positive:'חומרת ההפרה או נסיבותיה מצדיקות את הגדלת התקרה'},
      היתר_פיצויים_לדוגמה_בתקרה_צמודה:{positive:'ניתן לפסוק פיצויים לדוגמה עד לתקרה הצמודה'},
      תקרה_מוגדלת_מאתיים_אלף_לפני_הצמדה:{label:'תקרה מוגדלת של 200,000 שקלים לפני הצמדה'}
    }}
  }},
  il2000297:{
    frames:{
      'אדם,עיסוק':{
        subject:'אדם',scope:'ביחס לעיסוק הנדון',
        words:{
          מנהל_עסק:{positive:'הוא מנהל את העסק'},
          מחזיק_או_שולט:{positive:'הוא מחזיק במקום העיסוק או שולט בעיסוק'},
          בעל_רישיון_דרוש:{positive:'הוא בעל הרישיון הדרוש'}
        }
      }
    }
  }
};

// An entry scoped to a book can replace a shared lexical entry. A new
// clause can never enter through this layer.
export function vocabularyFor(id){
  const local=Object.hasOwn(terms,id)?terms[id]:{};
  const tagged=(words,source)=>Object.fromEntries(Object.entries(words).map(([name,entry])=>
    [name,{...entry,source}]));
  const frames={};
  for(const [signature,frame] of Object.entries(common.frames))
    frames[signature]={...frame,words:tagged(frame.words,'shared')};
  for(const [signature,frame] of Object.entries(local.frames||{})){
    const base=frames[signature];
    frames[signature]={...base,...frame,words:{...base?.words,...tagged(frame.words,'book')}};
  }
  return {...common,...local,namespaceSource:'book',frames};
}
