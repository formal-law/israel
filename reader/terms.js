import {conventions,calendarWords} from './conventions.js';
import {hebrewTerms} from './hebrew-terms.js';
import {composeVocabulary,statements} from './vocabulary.js';
import {assertions} from './assertions.js';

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
const transfer=(lemma,...complements)=>({verb:{
  lemma,tense:'past',subject:2,complements,columns:['','','']
}});
const payment=object=>({verb:{
  lemma:'שילם',tense:'past',subject:1,complements:[object,['בשל',2]]
}});
// Office names are values, never rules. Identical portfolio names in
// other rosters retain their own meaning and spelling.
const office=(text,agreement='m')=>({text,agreement});
const portfolios=Object.fromEntries(
  'משפטים אוצר פנים בריאות חקלאות חינוך עבודה רווחה ביטחון בטחון חוץ תחבורה דתות תקשורת משטרה כלכלה'
    .split(' ').map(id=>[id,office('שר ה'+id)]));
const common={
  nouns:{שר:'m'},
  values:{
    רשות:{בנק_ישראל:office('בנק ישראל'),שר_האוצר:office('שר האוצר'),שר_המשפטים:office('שר המשפטים'),
      שר_החוץ:office('שר החוץ'),ועדת_הכספים_של_הכנסת:office('ועדת הכספים של הכנסת','f')},
    שר:{...portfolios,עבודה_ורווחה:office('שר העבודה והרווחה'),
      חינוך_ותרבות:office('שר החינוך והתרבות'),כלכלה_ותעשייה:office('שר הכלכלה והתעשייה'),
      חינוך_תרבות_וספורט:office('שר החינוך, התרבות והספורט')},
    גוף:{ממשלה:office('הממשלה','f'),צבא:office('הצבא'),אוצר:office('האוצר'),
      בנק_ישראל:office('בנק ישראל'),שר_האוצר:office('שר האוצר')}
  },
  calendar:['תאריך','יום','מועד','זמן'],
  yearSpans:['תאריך'],
  groupDigits:['סכום','שקלים','כסף','לירות','אגורות','שקל'],
  frames:{
    'אדם,חשבון':{words:{בעל:{counted:{slot:1,text:'בעלי ה{2}'}}}},
    'אדם,רכב,חשבון':{words:{חשבון_בפיגור:{counted:{slot:3,text:'החשבונות שבפיגור ל{1} בקשר ל{2}'}}}},
    'לוח.יום':{words:{
      מועד_התחלה:{counted:{slot:1,text:'מועדי ההתחלה'}},
      מועד_סיום:{counted:{slot:1,text:'מועדי הסיום'}}
    }},
    'מקרה,תאריך':{words:dates},
    'נכס,תאריך':{words:{מועד_הבדיקה:moment('מועד בדיקה ל{1} זה','מועד הבדיקה של ה{1}')}}
  }
};
// These are literal local namespace segments. Require the underscore.
// Similar spelling in another book or another segment has no effect.
const segments=names=>names.split(' ').map(id=>id+'_');
const terms = {
  il2000322:{nouns:{עיזבון:'m'},frames:{
    'עיזבון':{words:{
      חל_החוק_על_הירושה:{pattern:'חוק הירושה חל על {1:definite}'},
      חל_הדין_הקודם:{pattern:'הדין הקודם חל על {1:definite}'},
      נמשך_לפי_הדין_הקודם:{pattern:'הליך הירושה בעניין {1:definite} נמשך לפי הדין הקודם'}
    }},
    'עיזבון,תאריך':{words:{
      הליך_ירושה_התחיל:{event:true,contextEvent:'ההליך החל',pattern:'הליך הירושה בעניין {1:definite} החל {2:at}'},
      פטירה:{event:true,contextEvent:'המוריש נפטר',pattern:'בעל {1:definite} נפטר {2:at}',
        negativePattern:'בעל {1:definite} לא נפטר {2:at}'},
      חולק_העיזבון:{event:true,pattern:'{1:definite} חולק {2:at}',negativePattern:'{1:definite} לא חולק {2:at}'}
    }},
    'עיזבון,אדם':{words:{
      עזבונו_של:{pattern:'{1:definite} הוא עיזבונו של {2:definite}',negativePattern:'{1:definite} אינו עיזבונו של {2:definite}'}
    }}
  }},
  il2000791:{frames:{
    'אדם,מועד':{words:{
      מינה_החקלאות_לבדיקה:{event:true,pattern:'שר החקלאות מינה {1:את} למבקר {2:at}',
        negativePattern:'שר החקלאות לא מינה {1:את} למבקר {2:at}'},
      חדל_לבדוק:{event:true,pattern:'{1:definite} חדל לשמש מבקר {2:at}',negativePattern:'{1:definite} לא חדל לשמש מבקר {2:at}'},
      מבקר:{pattern:'{1:definite} משמש מבקר {2:at}',negativePattern:'{1:definite} אינו משמש מבקר {2:at}'}
    }},
    'אדם,מינוי,מועד':{words:{
      מינה_החקלאות_למנהל:{pattern:'שר החקלאות מינה {1:את} למנהל במסגרת {2:definite} {3:at}'}
    }}
  }},
  il2000865:{frames:{
    'אדם,מקום,תאריך':{words:{
      אישר_מנהל_בקשה:{pattern:'המנהל אישר את בקשת {1:definite} לנטוע טבק {2:ב} {3:at}'},
      ניתן_רשיון_נטיעה:{event:true,pattern:'ניתן {1:ל} רישיון לנטוע טבק {2:ב} {3:at}',
        negativePattern:'לא ניתן {1:ל} רישיון לנטוע טבק {2:ב} {3:at}'},
      בקשת_נטיעה_במועד:{pattern:'הגשת הבקשה של {1:definite} לנטוע טבק {2:ב} {3:at} עומדת בדרישת המועד'},
      נותר_לפקיד_לתת_רשיון:{pattern:'על הפקיד לתת {1:ל} רישיון לנטוע טבק {2:ב} {3:at}'},
      רשאי_לתת_באיחור:{pattern:'הפקיד רשאי לתת {1:ל} רישיון לנטוע טבק {2:ב} גם באיחור {3:at}'}
    }},
    'אדם,מקום':{words:{
      טופס_שטח_באזור:{pattern:'{1:definite} פירט בטופס את שטח החלקה {2:ב} והגיש אותו לפקיד באזור'},
      רשאי_להגביל_שטח:{pattern:'המנהל רשאי להגביל את שטח הנטיעה {2:ב} ברישיון של {1:definite}'}
    }},
    'אדם,מקום,תאריך,שנה':{words:{
      ביקש_רשיון_נטיעה:{pattern:'{1:definite} ביקש {3:at} רישיון לנטוע טבק {2:ב} באותה {4}'}
    }}
  }},
  // The register uses different internal names in each of these books.
  // Restrict the stem and its position to the local naming convention.
  // The reader reserves the original labels and resolves collisions before
  // using either a short predicate name or a common noun for a field.
  il2000002:{
    namespace:/^תקש(?:[א-י]|י[א-ז])_/u,
    sorts:{תקשגורם:'גורם',תקשפעולה:'פעולה'}
  },
  il2000845:{
    namespace:/^כלא[אבגדהוזחטיכלמנסעפצקרשת]_/u,
    sorts:{אדםבס:'אדם',אירועבס:'אירוע',מסמךבס:'מסמך',מתקןבס:'מתקן',חודשיםבס:'חודשים',תאריךבס:'תאריך'}
  },
  il2000601:{
    namespace:/^קרנות[אבגדהוזחטיכ]_/u,
    sorts:{צדקרן:'צד',זהותקרן:'זהות',פעולתקרן:'פעולה',הפרתקרן:'הפרה',מסמךקרן:'מסמך',מועדקרן:'מועד'}
  },
  il2001104:{
    namespace:/^שוק[אבגדהוזחטיכלמנסעפצ]_/u,
    sorts:{צדנייר:'צד',מסמךנייר:'מסמך',הפרתנייר:'הפרה',מכשירנייר:'מכשיר',הצעתנייר:'הצעה'}
  },
  il2001345:{
    namespace:/^ימ(?:0[1-9]|1[0-5])_/u,
    sorts:{ימצד:'צד',ימאירוע:'אירוע',ימכלי:'כלי שיט',יממסע:'מסע',יממשלוח:'משלוח',ימפוליסה:'פוליסה',
      יממסמך:'מסמך',ימעניין:'עניין',ימהלוואה:'הלוואה',ימחוזה:'חוזה',ימנמל:'נמל'}
  },
  il2000972:{
    namespace:/^(?:מכס[1-9][0-9]?|פטמ[1-9][0-9]?)_/u,
    sorts:{פריטמכס:'פריט מכס',נוסחתמכס:'נוסחת מכס'}
  },
  il2001122:{
    namespace:/^ספ(?:0[1-9]|1[0-7])_?(?=[א-ת])/u,
    sorts:{תיקפלילי:'תיק',צדפלילי:'צד',עבירהפלילית:'עבירה',משפטפלילי:'משפט',מועדפלילי:'מועד',הודעתקנס:'הודעת קנס'}
  },
  il2001218:{
    namespace:segments('שוהפרות שוצו שואכיפה שועבודה שוביטוח שופטור שומקום שוחיה שולוחות שושירות שוחיבור'),
    sorts:{אירועשו:'אירוע',גוףשו:'גוף',אדםשו:'אדם',מקוםשו:'מקום',שירותשו:'שירות',חיהשו:'חיה'}
  },
  il2000503:{
    namespace:/^מבטחה[אבגדהוזחטיכלמנ]_?(?=[א-ת])/u,
    sorts:{צדביטוח:'צד',תיקביטוח:'תיק',קרןביטוח:'קרן',פוליסתביטוח:'פוליסת ביטוח',שיחתביטוח:'שיחה'}
  },
  il2000198:{
    namespace:/^ביטוח_/u,
    sorts:{אדם_מבוטח:'אדם',מעסיק_ביטוח:'מעסיק'}
  },
  il2000595:{
    namespace:/_צב[אבגדהוזחטיכלמנסעפצקרשת]$/u,
    sorts:{אדם_משותף:'אדם',הליך_משותף:'הליך',מעשה_משותף:'מעשה',יום_משותף:'יום'}
  },
  il2001072:{
    namespace:/_מס[אבגדהוזחטיכלמנסעפצקרשת]$/u,
    sorts:{אדם_נדלן:'אדם',עסקה_נדלן:'עסקה',זכות_נדלן:'זכות',יום_נדלן:'יום'}
  },
  il2000237:{
    sorts:{צרכ_צד:'צד',צרכ_עסקה:'עסקה',צרכ_שיחה:'שיחה',צרכ_יום:'יום'}
  },
  il2000695:{
    sorts:{נתק_אדם:'אדם',נתק_תביעה:'תביעה',נתק_נכס:'נכס',נתק_עסק:'עסק',נתק_שח:'שקלים',
      נתק_יום:'יום',נתק_תשלום:'תשלום',נתק_בית:'בית',נתק_החלטה:'החלטה',נתק_שטח:'שטח'}
  },
  il2006522:{
    sorts:{רכבאדם:'אדם',רכבפעולה:'פעולה',רכבכלי:'כלי רכב',רכברשיון:'רישיון',רכבמוצר:'מוצר',
      רכבמועד:'מועד',רכבמוסך:'מוסך',רכבערבות:'ערבות'}
  },
  il2238756:{sorts:{גלוב_שנה:'שנה',גלוב_ישות:'ישות',גלוב_קבוצה:'קבוצה',גלוב_תחום:'תחום'}},
  il2000101:{
    values:{אמנה:{הסכם_כינון_החברה_הבין_אמריקנית_להשקעות:office('ההסכם בדבר כינון החברה הבין־אמריקנית להשקעות')}},
    frames:{
      אמנה:{words:{אמנת_החברה:{pattern:'{1:definite} היא אמנת החברה',negativePattern:'{1:definite} אינה אמנת החברה'}}},
      'רשות,אמנה,מועד':{words:{
        מייצג_את_המדינה_לעניין_חברות:{pattern:'{3:ב} הנבדק {1:definite} מייצגת את המדינה לעניין החברות בחברה לפי {2:definite}'}
      }}
    }
  },
  il2000117:{frames:{
    'אדם,זמן':{words:{
      חייב_אמונים:{pattern:'{2:ב} חלה על {1:definite} חובה להצהיר אמונים'},
      מינוי_קבוע:{event:true,pattern:'{1:definite} קיבל מינוי קבוע {2:at}'},
      מינוי_זמני:{event:true,pattern:'{1:definite} קיבל מינוי זמני {2:at}'},
      הצהיר_אמונים:{event:true,pattern:'{1:definite} הצהיר אמונים {2:at}',negativePattern:'{1:definite} לא הצהיר אמונים {2:at}'},
      מינה_נשיא_המדינה:{pattern:'נשיא המדינה מינה {1:את} {2:at}'},
      מינה_נשיא_העליון_לתקופה:{pattern:'נשיא בית המשפט העליון מינה {1:את} לתקופה קצובה {2:at}'},
      נשיא_או_סגן_ארצי:{pattern:'{1:definite} מכהן {2:ב} הנבדק כנשיא בית הדין הארצי או כסגנו'},
      נשיא_או_סגן_אזורי:{pattern:'{1:definite} מכהן {2:ב} הנבדק כנשיא בית דין אזורי או כסגנו'},
      שופט_ארצי:{pattern:'{1:definite} מכהן כשופט בבית הדין הארצי {2:at}'},
      שופט_אזורי:{pattern:'{1:definite} מכהן כשופט בבית דין אזורי {2:at}'},
      נציג:{pattern:'{1:definite} מכהן כנציג ציבור {2:ב} הנבדק'}
    }},
    'אדם,מספרי,זמן':{words:{
      משך_נשיאות:{label:'תקופת הכהונה של נשיא או סגן נשיא',result:{field:'ג',subject:'תקופת כהונתו',feminine:true,unit:'שנים'}},
      תקופת_נציג:{label:'תקופת הכהונה של נציג ציבור',result:{field:'ג',subject:'תקופת כהונתו',feminine:true,unit:'שנים'}}
    }},
    אדם:{words:{
      ניתן_למנות_לקבוע:{pattern:'ניתן למנות {1:את} למינוי קבוע'},
      ניתן_למנות_לזמני:{pattern:'ניתן למנות {1:את} למינוי זמני'},
      הסכמה_אישית:{pattern:'{1:definite} נתן את הסכמתו'},
      כשיר_למחוזי:{pattern:'{1:definite} כשיר להתמנות לשופט בבית משפט מחוזי'}
    }}
  }},
  // Local senses are scoped to their book. In particular the person
  // and the instant of a status must remain visible in both alternatives.
  nation:{frames:{
    'אדם,אירוע,מועד':{words:{
      עילת_הגנה:{pattern:'יש עילה להגן על {1:definite} בעקבות {2:definite} {3:at}'},
      חובת_המדינה_לשקוד_על_הבטחת_שלומו:{
        pattern:'על המדינה לשקוד {3:ב} על הבטחת שלומו של {1:definite} בעקבות {2:definite}'}
    }},
    'אדם,אירוע':{words:{
      בשל_יהדותו:{pattern:'{2:definite} נבע מיהדותו של {1:definite}'},
      בשל_אזרחותו:{pattern:'{2:definite} נבע מאזרחותו של {1:definite}'}
    }},
    'מועד':{words:{
      המדינה_פתוחה_לעלייה_יהודית:{pattern:'{1:ב} המדינה פתוחה לעלייה יהודית'},
      המדינה_פתוחה_לקיבוץ_גלויות:{pattern:'{1:ב} המדינה פתוחה לקיבוץ גלויות'},
      עברית_שפת_המדינה:{pattern:'{1:ב} עברית היא שפת המדינה'},
      מעמד_מיוחד_לערבית:{pattern:'{1:ב} לשפה הערבית מעמד מיוחד'},
      התקווה_המנון_המדינה:{pattern:'{1:ב} ״התקווה״ היא המנון המדינה'},
      שם_המדינה_ישראל:{pattern:'{1:ב} שם המדינה הוא ״ישראל״'},
      ישראל_מדינת_הלאום_של_העם_היהודי:{pattern:'{1:ב} ישראל היא מדינת הלאום של העם היהודי'},
      ירושלים_השלמה_והמאוחדת_בירת_ישראל:{pattern:'{1:ב} ירושלים השלמה והמאוחדת היא בירת ישראל'}
    }}
  }},
  return:{frames:{
    'אדם,מועד':{words:{
      זיקת_עקירה:{pattern:'{1:ל} יש זיקה לעקירה {2:at}'},
      פליט_מכוח_עצמו:{pattern:'{1:definite} נחשב לפליט מכוח עצמו {2:at}'},
      פליט:{pattern:'{1:definite} נחשב לפליט {2:ב}'},
      חל_חוק_השבות:{pattern:'חוק השבות חל {1:על} {2:ב}',negativePattern:'חוק השבות אינו חל {1:על} {2:ב}'},
      יצא_מגבולות_ישראל:{pattern:'{1:definite} יצא מגבולות ישראל {2:ב}'},
      היציאה_בעטיה_של_מלחמה:{pattern:'יציאתו של {1:definite} {2:ב} הייתה בעטיה של מלחמה'}
    }},
    אדם:{words:{עקור_1967:{classNoun:'עקור משנת 1967'},פליט_1948:{classNoun:'פליט משנת 1948'}}}
  }},
  il2000037:{frames:{
    'כנסת,מניין':{words:{
      בית_הנבחרים_בירושלים:{fields:{מ:'מספר חברי הכנסת'},pattern:'הכלל בדבר מושב {1:definite} בירושלים ובדבר {2} חל'}
    }},
    כנסת:{words:{נבחרה:{pattern:'{1:definite} נבחרה'}}},
    בחירות:{words:{
      שיטת_בחירה:{pattern:'{1:definite} עומדות בדרישות שיטת הבחירה'},
      כללית_ארצית_וישירה:{pattern:'{1:definite} כלליות ארציות וישירות'},
      שווה_חשאית_ויחסית:{pattern:'{1:definite} שוות חשאיות ויחסיות'}
    }},
    'אדם,בחירות,מניין':{words:{
      זכות_בחירה:{fields:{מ:'הגיל הנבדק'},pattern:'{1:ל} זכות לבחור {2:ב} לפי {3}'},
      גיל_לפי_חוק_הבחירות:{pattern:'{3:definite} הוא גילו של {1:definite} {2:ב} לפי חוק הבחירות'}
    }},
    'אדם,בחירות':{words:{
      שלילה_שיפוטית_לבחור:{pattern:'בית המשפט שלל {1:מ} את הזכות לבחור {2:ב}',
        negativePattern:'בית המשפט לא שלל {1:מ} את הזכות לבחור {2:ב}'},
      הוכיח_אחרת:{pattern:'{1:definite} הוכיח אחרת לעניין {2:definite}',negativePattern:'{1:definite} לא הוכיח אחרת לעניין {2:definite}'},
      מועמד_בבחירות:{pattern:'{1:definite} מועמד {2:ב}'}
    }},
    'רשימה,בחירות':{words:{
      הגשה_בידי_מפלגה:{pattern:'{1:definite} הוגשה כדין {2:ל} בידי מפלגה'},
      הגישה_מפלגה:{pattern:'מפלגה הגישה את {1:definite} {2:ל}'},
      תנאי_רישום_והגשה:{pattern:'{1:definite} עומדת בתנאי הרישום וההגשה {2:ל}'}
    }}
  }},
  il2000330:{
    nouns:{תכנית:'f'},
    frames:{'אדם,תכנית':{words:{
      שילם_פיצויים:payment('פיצויים'),
      שילם_היטל:payment('היטל')
    }}}
  },
  // The frozen Health Insurance example retains the prefixed person sort
  // and the corresponding local names. Its edition ID matches the live book.
  il2000111:relations=>relations.some(r=>r.roles.some(([,sort])=>sort==='מבאדם'))?{
    namespace:segments('מביס משינ ממימ מחלצ מניה משקד מתלו ממעב מנויר מתזונ'),
    sorts:{מבאדם:'אדם',מבאירוע:'אירוע',מבגוף:'גוף',מבסכום:'סכום',מבמועד:'מועד'}
  }:{
    namespace:segments('מנויר מתזונ'),
    sorts:{מבמועד:'מועד'}
  },
  il2000944:{
    namespace:segments('מסאב מסאג מסאד מסאה מסאו מסאז מסאח מסאט מסאי '+
      'מסבא מסבב מסבג מסבד מסבה מסבו מסבז מסבח מסבט מסבי '+
      'מסגא מסגב מסגג מסגד מסגה מסגו מסגז מסגח מסגט מסגי '+
      'מסדא מסדב מסדג מסדד מסדה מסדו מסדז'),
    sorts:{צדמס:'צד',שנתמס:'שנת מס',פריטמס:'פריט',נכסמס:'נכס',שומתמס:'שומת מס',נאמנותמס:'נאמנות'}
  },
  il2000924:{
    namespace:segments('רוקחמ רוקחנ רוקחס רוקחע רוקחפ'),
    sorts:{פריטפק:'פריט'}
  },
  il2000613:{
    namespace:segments('תא תב תג תד תה תו תז תח תט תי תיא תיב תיג תיד תטו תטז '+
      'תיז תיח תיט תכ תכא תכב תכג תכד תכה תכו תכז תכח תכט תל תלא תלב'),
    sorts:{תכנון_מוסד:'מוסד תכנון',תכנון_תכנית:'תכנית',תכנון_אדם:'אדם',תכנון_בקשה:'בקשה',
      תכנון_מקרקעין:'מקרקעין',תכנון_בניין:'בניין',תכנון_השבחה:'השבחה'}
  },
  il2000839:{
    namespace:segments('תזונהא תזונהב תזונהג תזונהד תזונהה תזונהז תזונהח תזונהט תזונהי תזונהל '+
      'תזונהמ תזונהנ תזונהס תזונהפ תזונהצ'),
    sorts:{צדמזון:'צד',תיקמזון:'תיק',מוצרמזון:'מוצר מזון',משלוחמזון:'משלוח מזון',אתרמזון:'אתר',אצווהמזון:'אצווה'}
  },
  judiciary:{frames:{
    'מקרה,מניין':{words:{
      מספר_חברים:{nominal:{slot:2,text:'בוועדה שב{1} זה',quantity:{plural:'חברים'}}},
      תומכים:{nominal:{slot:2,text:'ב{1} זה',quantity:{plural:'תומכים'}}},
      נוכחים:{nominal:{slot:2,text:'ב{1} זה',quantity:{plural:'נוכחים'}}}
    }}
  }},
  lease:{frames:{
    'מקרה,ימים':{words:{
      ימי_הודעה:{nominal:{slot:2,text:'ב{1} זה תקופת הודעה',quantity:{unit:'ימים'}}}
    }}
  }},
  gift:{frames:{
    'עסקה':{words:{
      חל_חוק_המתנה:{pattern:'חוק המתנה חל על ה{1}'},
      חלות_דרכי_ההקניה:{pattern:'דרכי ההקניה שבחוק חלות על ה{1}'},
      התחייבות:{pattern:'ה{1} היא התחייבות לתת מתנה',positive:'יש התחייבות לתת מתנה'},
      הרעה_ניכרת_במצב_הכלכלי_של_הנותן:{positive:'חלה הרעה ניכרת במצבו הכלכלי של הנותן',embedded:['הנותן']},
      שינה_מצבו_בהסתמך_על_ההתחייבות:{label:'המקבל שינה את מצבו בהסתמך על ההתחייבות',embedded:['המקבל']},
      ויתר_בכתב_על_רשות_החזרה:{label:'הנותן ויתר בכתב על הרשות לחזור בו',embedded:['הנותן']},
      ההרעה_מצדיקה_חזרה:{positive:'ההרעה מצדיקה חזרה מן ההתחייבות'}
    }},
    'עסקה,תאריך':{words:{
      נעשתה_ביום:moment('מועד לעריכת ה{1}','מועד עריכת ה{1}')
    }},
    'תאריך':{words:{
      לאחר_תחילה:{relative:{slot:1,text:'חל ביום התחילה או לאחריו'},
        negativeRelative:{slot:1,text:'קדם ליום התחילה'}}
    }},
    'עסקה,אירוע':{words:{
      התנהגות_מחפירה_של_המקבל:{embedded:['המקבל'],nominal:{slot:2,head:'התנהגות',text:'במסגרת ה{1} התנהגות מחפירה של המקבל'}},
      כלפי_הנותן:{embedded:['הנותן'],qualifier:{head:'התנהגות',form:'phrase',text:'כלפי הנותן'}},
      כלפי_בן_משפחתו:{embedded:['בן משפחתו','הנותן'],qualifier:{head:'התנהגות',form:'phrase',text:'כלפי בן משפחתו של הנותן'}},
      ההתנהגות_מצדיקה_חזרה:{qualifier:{head:'התנהגות',form:'clause',text:'מצדיקה חזרה מן ההתחייבות'}}
    }}
  }},
  lost:{frames:{
    נכס:{words:{
      אבידה:{classNoun:'אבידה'},
      אבידה_בפועל:{classNoun:'אבידה בפועל'},
      נכס_שהוזנח:{classNoun:'נכס שהוזנח'},
      הנכס_הוא_מיטלטלין:{classNoun:'מיטלטלין'},
      הנכס_הוא_בעל_חיים:{classNoun:'בעל חיים'},
      תחולה:{pattern:'הוראות חוק זה חלות על {1:definite}'},
      דין_מיוחד:{pattern:'בחוק אחר יש הוראות מיוחדות לעניין {1:definite}',
        negativePattern:'אין בחוק אחר הוראות מיוחדות לעניין {1:definite}'},
      הנכס_אבד_לבעליו:{pattern:'{1:definite} אבד לבעליו',embedded:['לבעליו']},
      יש_להניח_שהנכס_יצא_משליטת_בעליו:{pattern:'יש להניח ש{1:definite} יצא משליטת בעליו',embedded:['בעליו']}
    }},
    'נכס,אדם,אדם':{words:{
      מסר:transfer('מסר',['את',1],['ל',3]),
      הודיע_לאדם:transfer('הודיע',['ל',3],['על',1]),
      דרש_מאדם:transfer('דרש',['מ',3],'למסור',['את',1]),
      חובת_הודעה_למחזיק:{pattern:'{א:על} להודיע {ב:ל} {מ:על}'},
      השיב_לבעלים:{pattern:'מסירת {מ:definite} {א:מ} {ב:ל} היא השבה לבעל האבידה'},
      חובת_מסירה_למחזיק:{pattern:'{א:על} למסור {מ:את} {ב:ל}'}
    }},
    'נכס,אדם':{words:{
      בעלות:{pattern:'{1:definite} בבעלות {2:definite}'},
      זכאות_להחזיק:{pattern:'{2:topic} זכאי להחזיק {1:ב}'},
      מוצא_מזוהה:{nominal:{slot:2,text:'ל{1} מוצא'},pattern:'{2:topic} הוא מוצא {1:definite}'},
      מצא_ונטל:{pattern:'{2:topic} מצא {1:את} ונטל אותו'},
      נמצא_ברשות:{pattern:'{1:definite} נמצא ברשותו {2:של}'},
      בעל_האבידה:{pattern:'{2:topic} הוא בעל האבידה לעניין {1:definite}'},
      דיווח_למשטרה:{verb:{lemma:'דיווח',tense:'past',subject:2,complements:['למשטרה',['על',1]]}},
      קיבל:{verb:{lemma:'קיבל',tense:'past',subject:2,complements:[['את',1]]}},
      דרישת_משטרה:{pattern:'המשטרה דרשה {2:מ} למסור {1:את}'},
      מסר_למשטרה:{verb:{lemma:'מסר',tense:'past',subject:2,complements:[['את',1],'למשטרה']}}
    }}
  }},
  il2000289: {
    namespace:/^חב[0-9]{2}_?(?=[א-ת])/u,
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
export function vocabularyFor({id,edition,relations,inputs=[]},{sharedOnly=false}={}){
  const declared=new Set([...relations,...inputs].flatMap(r=>r.roles.map(([,s])=>s)));
  const sorts={};
  if(declared.has('מספרי'))sorts.מספרי='מספר';
  if(declared.has('זמן'))sorts.זמן='מועד';
  const layers=[['shared',hebrewTerms],['shared',{...conventions,sorts}],['shared',common],
    ['shared',calendarWords(relations)]];
  if(sharedOnly)return composeVocabulary(...layers);
  const book=Object.hasOwn(assertions.books,id)&&assertions.books[id];
  if(book&&Object.hasOwn(book.versions,edition)){
    const contexts=book.versions[edition];
    layers.push(['register',statements('מקרה',assertions.common,contexts)],
      ['book',statements('מקרה',book.forms,contexts)]);
  }
  const entry=Object.hasOwn(terms,id)?terms[id]:{};
  const local=typeof entry==='function'?entry(relations):entry;
  if(local.namespace)layers.push(['book',{qualify:(text,section)=>text+' (סעיף '+section+')'}]);
  const result=composeVocabulary(...layers,['book',local]);
  result.calendar=[...result.calendar];
  for(const type of declared){
    // Namespace conventions for sort names follow those of the book.
    // Even after shortening, the reader reserves all original names.
    if(local.namespace&&!Object.hasOwn(result.sorts,type)){
      const matches=Array.isArray(local.namespace)?local.namespace.filter(x=>type.startsWith(x)):[local.namespace];
      const prefix=matches.length===1&&matches[0];
      const label=prefix&&type.replace(prefix,'');
      if(label&&label!==type)result.sorts[type]=label.replaceAll('_',' ');
    }
    if(type==='שנתפרסום')result.sorts[type]='שנת פרסום';
    const label=result.sorts[type]??type;
    if(['יום','תאריך','מועד'].includes(label)||
       /^(?:תקציב_יום|תאריך[0-9]{2}|מועד_חישוב|תאריך_בדיקה|יום_אשפוז|יוםחוזה|יוםשטר|יום_39|היטל_יום|(?:מים|שונות|הגנה|אשפוז|אכיפה|בריאות|גמלה)_תאריך)$/u.test(type))
      result.calendar.push(type);
  }
  return result;
}
