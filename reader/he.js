import {escape as esc} from './structure.js';

// The first token in a ground is its reference in this register.
// Isolate a list such as 8,a2,a3 from the Hebrew title that follows.
export function groundLabel(label){
  const ref=label.match(/^\S+/u)?.[0];
  if(!ref||!/[0-9]/u.test(ref))return esc(label);
  const direction=/[א-ת]/u.test(ref)?'rtl':'ltr';
  return '<bdi class="reference" dir="'+direction+'">'+esc(ref)+'</bdi>'+esc(label.slice(ref.length));
}

export const words = {and:'וגם',or:'או',not:'לא מתקיים',every:'לכל',some:'קיים',count:'מספר הערכים של',
  where:'כך שמתקיים',applies:'חלה ההוראה',for:'לגבי',allRecords:'בכל החלופות',someRecords:'בחלופה כלשהי',
  vary:'בשינוי',matching:'בהתאמה בין',sum:'סכום הערכים של',size:'גודל הקבוצה',add:'ועוד',mul:'כפול',sub:'פחות',
  '<':'קטן מ־','>':'גדול מ־','≤':'אינו עולה על','≥':'גדול או שווה ל־','=':'שווה ל־'};
export const mode = {
  open:'נתון פתוח. אם אין דיווח, הערך נותר לא ידוע.',
  closed:'נתון סגור. צירוף שלא נרשם נחשב לשלילי.',
  required:'נתון נדרש. יש לספק ערך לכל צירוף.'};

// The words can be more specific than the information supplied to a
// call. Keep the account of how we got them outside the reading itself.
const source={grammar:'דקדוק עברי',book:'מילון החוק',register:'מילון החוקים',shared:'מילון משותף',vocabulary:'מילון'};
const construction={
  pattern:'תבנית לפי שדות',phrase:'ניסוח מילוני',statement:'טענה על המקרה',label:'שם חלופי',
  class:'שם או תואר',abbreviation:'קיצור שם',qualified:'שם בצירוף מספר הסעיף',nominal:'צירוף שמני',
  counted:'שם הקבוצה הנספרת',relative:'פסוקית זיקה',qualifier:'תיאור של אותו נושא',negation:'שלילת הפועל'
};
const tense={past:'עבר',present:'הווה',future:'עתיד'};
const agreement={m:'זכר יחיד',f:'נקבה יחידה',mp:'זכר רבים',fp:'נקבה רבות'};

export function wordingNotes(target,origin){
  const notes=[];
  const plan=origin?.wording;
  if(plan?.kind==='identifier')notes.push('המילים לקוחות משם המושג בקוד.');
  else if(plan){
    const syntax=origin.syntax;
    const kind=syntax?.form==='class'?
      (syntax.complement==='noun'?'שם עצם':'שם תואר')+' כנשוא · הנושא בלשון '+agreement[syntax.agreement]:
      syntax?('הטיית ״'+syntax.lemma+'״ · '+tense[syntax.tense]+' · '+agreement[syntax.agreement]):
      construction[plan.kind];
    notes.push(source[plan.source]+' · '+kind);
    if(plan.kind==='qualified')notes.push('מספר הסעיף מבדיל בין מושגים ששמם המקוצר זהה.');
    if(plan.unit)notes.push('המילה ״'+plan.unit+'״ בניסוח הכמות נבחרה לפי המילון של המושג.');
    if(plan.caller)
      notes.push('בכלל ״'+plan.caller.replaceAll('_',' ')+'״ נבחר ניסוח מיוחד. הניסוח הרגיל הוא ״'+plan.base+
        '״. בשני המקומות נבדק אותו מושג. לגבי אותו מקרה התשובה אחת.');
    for(const text of new Set([...(syntax?.fixed??[]),...(plan.fixed??[])]))
      notes.push('״'+text+'״ הוא חלק קבוע מניסוח המושג. אין לו שדה משלו בקריאה זו.');
  }
  if(target?.roles.length===0)
    notes.push('למושג אין שדות. אי אפשר לציין בקריאה אליו אדם או עצם מסוים.');
  if(target?.roles.length===1&&target.roles[0][1]==='מקרה')
    notes.push('המושג נבדק לפי המקרה בלבד. אין בו שדה נפרד לזהות האדם.');
  return notes;
}
