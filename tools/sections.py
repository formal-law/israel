"""Local publication identifiers, section boundaries and citations."""
from pathlib import Path
import re
from history import require

CALENDAR = Path(__file__).with_name("calendar.law").read_text().splitlines()

def calendar_tokens(heading, clause):
    """Preserve the signature and expression, ignoring spacing and the citation."""
    code = re.sub(r'^\s*לפי "[^"]+"', '', clause)
    # An earlier convention called the same strict comparison by this
    # name. Require the same complete signature and arithmetic either way.
    heading = re.sub(r'^הגדרה אחרי_יותר_מ(?=\()', 'הגדרה חלפו_יותר_מ', heading)
    return tuple(re.findall(r'\w+|[^\w\s]', heading + ' ' + code))


# Some books include only part of the shared calendar, with a local citation.
# Match the implementation, never the name or the absence of a section number.
CALENDAR_RULES = {calendar_tokens(line, CALENDAR[i+1]) for i, line in enumerate(CALENDAR)
                  if line.startswith('הגדרה ')}


def calendar_rule(lines, row, relation):
    i = row['line'] - 1
    return (not relation.get('coverage') and len(relation['clauses']) == 1
            and i+1 < len(lines) and lines[i+1].lstrip().startswith('לפי "')
            and calendar_tokens(lines[i], lines[i+1]) in CALENDAR_RULES)


# Stable addresses survive replay, renumbering of the catalogue and later insertions.
TITLES = {
    "חוק-החזקת-תעודת-זהות-והצגתה": ("identity", "Carrying and Presenting Identification", "public"),
    "חוק-הרשויות-המקומיות-מכרזים-משותפים": ("tenders", "Joint Municipal Tenders", "public"),
    "חוק-ביטול-עונש-מלקות": ("flogging", "Abolition of Flogging", "public"),
    "חוק-השטחים-התת-ימיים": ("sea", "Submarine Areas", "public"),
    "חוק-המחאת-חיובים": ("assignment", "Assignment of Obligations", "contracts"),
    "חוק-יסוד-הצבא": ("army", "Basic Law · The Military", "public"),
    "חוק-יסוד-מקרקעי-ישראל": ("land", "Basic Law · Israel Lands", "public"),
    "חוק-השמירה-על-המקומות-הקדושים": ("holy", "Protection of Holy Places", "public"),
    "חוק-השליחות": ("agency", "Agency", "contracts"),
    "חוק-השבת-אבידה": ("lost", "Lost Property", "property"),
    "חוק-חוזה-קבלנות": ("contractor", "Contract for Services", "contracts"),
    "חוק-עשיית-עושר-ולא-במשפט": ("enrichment", "Unjust Enrichment", "property"),
    "חוק-החוזים-חלק-כללי": ("contracts", "Contracts (General Part)", "contracts"),
    "חוק-החוזים-תרופות-בשל-הפרת-חוזה": ("remedies", "Contracts (Remedies for Breach)", "contracts"),
    "חוק-המכר": ("sale", "Sale", "property"),
    "חוק-המתנה": ("gift", "Gift", "property"),
    "חוק-השומרים": ("keepers", "Keepers", "property"),
    "חוק-השכירות-והשאילה": ("lease", "Lease and Loan", "property"),
    "חוק-יסוד-השפיטה": ("judiciary", "Basic Law · The Judiciary", "public"),
    "חוק-קביעת-הזמן": ("time", "Time Determination", "public"),
    "חוק-קביעת-הזמן-הוראת-שעה-1997": ("time-1997", "Temporary Provision of 1997", "temporary"),
    "חוק-קביעת-הזמן-הוראת-שעה-2000": ("time-2000", "Temporary Provision of 2000", "temporary"),
}


SCHEDULES = {f"תוספת {name}": f"a{i}" for i, name in enumerate(
    ("ראשונה", "שנייה", "שלישית", "רביעית", "חמישית", "שישית",
     "שביעית", "שמינית", "תשיעית", "עשירית", "אחת עשרה", "שתים עשרה"), 1)}


def sections(text):
    title, *blocks = text.strip().split("\n\n")
    out, headings = [], []
    insurance=title.startswith("חוק הביטוח הלאומי [נוסח משולב]")
    numbered_tables=0
    military=title.startswith("חוק השיפוט הצבאי")
    companies=title.startswith("חוק החברות,")
    securities=title.startswith("חוק ניירות ערך,")
    penal=title.startswith("חוק העונשין,")
    sequential=next((pattern for opening,pattern in (
        ("חוק הפיקוח על שירותים פיננסיים (ביטוח),",r"תוספת (?:ראשונה|שניה|שנייה|שלישית|רביעית|חמישית)(?: [אב]['׳])?"),
        ("פקודת התעבורה [נוסח חדש]",r"תוספת (?:ראשונה|שניה|שנייה|שלישית|רביעית|חמישית|שישית|שביעית|שמינית|תשיעית|עשירית|אחת עשרה|שתים עשרה|שלוש עשרה|ארבע עשרה|חמש עשרה|שש עשרה)"),
        ("חוק איסור הלבנת הון",r"ה?תוספת (?:ראשונה|שניה|שנייה|שלישית|רביעית)(?: א['׳])?"),
        ("חוק הגנה על בריאות הציבור (מזון),",r"תוספת (?:ראשונה|שנייה|שלישית|רביעית|חמישית|שישית|שביעית|שמינית|תשיעית|עשירית|אחת עשרה|שתים עשרה|שלוש עשרה)(?: [אב]['׳])?"),
        ("פקודת הרוקחים [נוסח חדש]",r"תוספת (?:ראשונה|שניה|שנייה|שלישית|רביעית(?: [אבגדה]['׳][1-4]?א?)?|חמישית|שישית|שביעית|שמינית|תשיעית|עשירית)")
    ) if title.startswith(opening)),None)
    schedule_seen=False
    for paragraph in blocks:
        label = re.fullmatch(r"(\d+[א-ת0-9]*)\. (.+)", paragraph)
        schedule = SCHEDULES.get(paragraph)
        if title.startswith(("חוק הפיקוח על שירותים פיננסיים (ייעוץ, שיווק ומערכת סליקה פנסיוניים)",
                             "חוק הגבלת שכר טרחה (נכי צבא הגנה לישראל וכוחות הביטחון ונפגעי פעולות איבה)",
                             "חוק משפחות חיילים שנספו במערכה","חוק הדואר,",
                             "חוק מס חברות מזערי בקבוצה רב-לאומית,","חוק הנכים (תגמולים ושיקום),",
                             "חוק הבחירות לכנסת [נוסח משולב],","פקודת המכס [נוסח חדש]")) and paragraph=="תוספת":
            schedule='a1'
        if title.startswith("חוק שירות המדינה (גמלאות) [נוסח משולב]") and re.fullmatch("תוספת שלישית א['׳]",paragraph):
            schedule='a3א'
        if title.startswith("פקודת בתי הסוהר [נוסח חדש]") and re.fullmatch("תוספת ראשונה א['׳]",paragraph):
            schedule='a1a'
        if title.startswith("חוק שוויון זכויות לאנשים עם מוגבלות") and re.fullmatch("תוספת שלישית א['׳]",paragraph):
            schedule='a3a'
        if title.startswith("חוק סדר הדין הפלילי [נוסח משולב]"):
            first_part=re.fullmatch("תוספת ראשונה ([אבגד])['׳]",paragraph)
            if first_part:schedule='a1'+first_part[1]
            if paragraph=='תוספת שניה':schedule='a2'
        if sequential and re.fullmatch(sequential,paragraph):
            numbered_tables+=1
            schedule=f'a{numbered_tables}'
        if penal and paragraph=='לוח השוואה':
            schedule='a3'
        if military and re.fullmatch("תוספת חמישית א['׳]",paragraph):
            schedule='a5א'
        if title.startswith("חוק ההוצאה לפועל,") and re.fullmatch("תוספת רביעית א['׳]",paragraph):
            schedule='a4א'
        if (companies or title.startswith(("חוק שירות הקבע בצבא-הגנה לישראל","חוק המים,"))) and re.fullmatch("תוספת ראשונה א['׳]",paragraph):
            schedule='a1א'
        if title.startswith("חוק עובדים זרים"):
            schedule={"תוספת ראשונה 1":"a11","תוספת ראשונה 1א'":"a11a","תוספת ראשונה 1ב'":"a11b"}.get(paragraph.replace("׳","'"),schedule)
        if securities:
            alt=paragraph.replace('׳',"'")
            schedule={"תוספת שנייה א'":"a2a","תוספת שלישית א'":"a3a","תוספת שלישית א'1":"a3a1",
                      "תוספת שלישית ב'":"a3b","תוספת רביעית א'":"a4a","תוספת רביעית ב'":"a4b"}.get(alt,schedule)
        if title.startswith("חוק הסחר הימי העותומני") and paragraph=="תוספת בעניין התנגשויות":
            schedule='a1'
        if title.startswith("פקודת בריאות העם, 1940"):
            letter=re.fullmatch("תוספת ([אבגד])['׳]",paragraph)
            if letter:schedule='a'+str('אבגד'.index(letter[1])+1)
            schedule={"התוספת החמישית":"a5","התוספת השישית":"a6"}.get(paragraph,schedule)
        if title.startswith("פקודת המכרות"):
            schedule={"התוספת השניה":"a2","התוספת השלישית":"a3","התוספת השלישית א'":"a3א",
                      "התוספת הרביעית":"a4","התוספת החמישית":"a5",
                      "התוספת השישית":"a6"}.get(paragraph.replace("׳","'"),schedule)
        if schedule:schedule_seen=True
        if title.startswith("חוק הגנת הדייר") and paragraph=="התוספת":
            schedule='a1'
        if title.startswith('חוק מס הכנסה (תיאומים בשל אינפלציה)'):
            label_letter = re.fullmatch("תוספת ([אבג])['׳]",paragraph)
            if label_letter:
                schedule='a'+str(1+'אבג'.index(label_letter[1]))
        if (not out and ((insurance and paragraph.startswith('הודעה בדבר נוסח משולב')) or
                         (title.startswith("פקודת המכרות") and paragraph.startswith("פקודה המסדירה את דבר כרית מכרות")) or
                         (title.startswith("פקודת בריאות העם, 1940") and paragraph.startswith('פקודה המאחדת ומרחיבה')))):
            out.append(dict(id='0',title=paragraph.splitlines()[0],group=[],body=paragraph.splitlines()[1:]))
            continue
        if insurance and re.fullmatch(r"""לוח [א-ת][׳'״"][א-ת0-9]*(?: \(בוטל\)| \(פקע\))?|לוחות השוואה""",paragraph):
            numbered_tables+=1
            schedule=f'a{numbered_tables}'
        if label or schedule:
            key, caption = label.groups() if label else (schedule, paragraph)
            repeated = ((insurance and key in ('57א','283'))
                        or (securities and key=='35ג')
                        or (key == '35ג' and title.startswith('פקודת המועצות המקומיות'))
                        or (key == '7א' and 'הפיקוח על מעונות' in title)
                        or (key in ('9ג', '9ד') and 'הדרכים (שילוט)' in title))
            if repeated and any(x['id']==key for x in out):
                key+='[2]'  # Second occurrence, without altering the enacted heading.
            out.append(dict(id=key, title=caption, group=headings, body=[]))
            headings = []
        elif ((companies and not schedule_seen and re.match(r"^חלק (?:ראשון|שני|שלישי|רביעי|חמישי|שישי|שביעי|שמיני(?: א['׳])?|תשיעי|עשירי):",paragraph)) or
              (not schedule_seen and (military or penal or title.startswith(("חוק מיסוי רווחים ממשאבי טבע","חוק חדלות פירעון ושיקום כלכלי","פקודת בריאות העם, 1940","פקודת המכרות"))) and
               (paragraph=="חלק מקדמי" or re.match(r"""^חלק [א-ת0-9'׳״"]+(?: *[:–-]|$)""",paragraph))) or
              (paragraph.startswith(("סימן ", "פרק ")) and not paragraph.startswith(("פרק זה ", "סימן זה "))) or
              title.startswith(("פקודת מס הכנסה","חוק הגנת הדייר")) and re.match(r"^חלק [א-ת0-9'׳״\"]+:",paragraph)) and len(paragraph) < 110:
            headings.append(paragraph)
        else:
            require(out and not headings, f"Unplaced text in {title} near {paragraph[:30]}")
            out[-1]["body"].append(paragraph)
    def populated(s):
        return s['body'] or (insurance and re.search(r'\((?:בוטל|פקע|נמחק)\)\.?$', s['title']))
    require(len({s["id"] for s in out}) == len(out) and all(populated(s) for s in out)
            and not headings, f"Check sections in {title}")
    return title, out


def references(label, keys):
    """Resolve the section numbers explicitly cited in one clause label."""
    if re.search(r"\(תש[א-ת]+\)", label):  # commencement in a separate amending act
        return []
    found = []
    for item in re.sub(r"\([^()]*\)", "", label).split(","):
        first, _, last = item.partition("–")
        if last and last[0].isalpha() and last not in keys:
            last = re.match(r"\d+", first)[0] + last
        require(first in keys and (not last or last in keys), f"Unknown citation {label}")
        found += keys[keys.index(first):keys.index(last or first) + 1]
    return found


def definitions(rules, keys):
    out = []
    lines = rules.splitlines()
    calendar_end = 0
    for n, raw in enumerate(lines, 1):
        # Only the unchanged calendar block has arithmetic labels in place
        # of citations. Keep the full label for the engine's matching clause.
        if raw == CALENDAR[0] and lines[n-1:n-1+len(CALENDAR)] == CALENDAR:
            calendar_end = n + len(CALENDAR) - 1
        if raw.startswith("הגדרה "):
            name = raw.split()[1].split("(")[0]
            out.append(dict(name=name, line=n, sections=[]))
        elif raw.strip().startswith("לפי "):
            label = raw.strip().split('"')[1]
            item = out[-1]
            if n <= calendar_end:
                item["calendar"] = label
                continue
            try:
                cited = references(label.split()[0], keys)
            except ValueError as exc:
                raise ValueError(f"line {n}: {exc}") from exc
            for key in cited:
                if key not in item["sections"]:
                    item["sections"].append(key)
    require(out, "Missing definitions")
    return out
