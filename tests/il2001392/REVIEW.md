# Civil service pensions

Gazette pages checked: [SH 3510 pp352–353](https://olaw.org.il/laws/law-3510.pdf) §§4–6 rendered and compared with the [official PDF](https://fs.knesset.gov.il/25/law/25_lsr_12846788.pdf) extraction. Passed March 30, published March 31 2026. Existing issue event includes the full enactment. Only §§5–6 excerpted here. §108ב adds the §108ז(a) reference, §108ז(a) adds conditions in both places. New §108ז(a1) requires a National Security Minister's order respecting the later trigger in §6. No finding it has commenced. Do not conflate this with §108ז(b).

[Revision 3087397](https://he.wikisource.org/w/index.php?oldid=3087397), CC BY-SA 4.0. All 4682 mirror lines aligned with candidate, non-heading content identical. Removed markdown, editorial references and template syntax. Retained all seven schedules, a3א parts A through J as one key across four fragments. Rates remain in printed units. Classified §108ז(a1) as enacted but conditional. Historical acts and subordinate orders are not independently reconstructed.

[SH 3384](https://olaw.org.il/laws/law-3384.pdf) pp411–413 sixth schedule and p414 §27 limitation transition. [SH 3484](https://olaw.org.il/laws/law-3484.pdf) pp219–222 §§2–3 extracted and p221 rendered. Repeal of §31 and survivor changes effective February 1 2026 subject to transitional grant offsets and timing. Expected outcomes include full threshold at 75% only if there was a free choice throughout 36 months, 50% current-stock alternative, no same-day profession exclusion and no transfer of an agency's approval to a different instrument.

## Verified print readings

[SH 1919 pp54–55](https://olaw.org.il/laws/law-1919.pdf#page=10) rendered. All four age bands checked. Schedule 2 part B row 6 ends in April 1952 (56 years and eight months). May 1952 starts the age 57 band. This resolves the truncated year in the original chapter note.

[SH 2309 pp1010–1011](https://olaw.org.il/laws/law-2309.pdf#page=8) rendered. Schedule 5 has 18 service-start windows. For January 2013 the October and November 2011 entrants receive 1.0188% and 1.1619%. The mirror dropped both leading ones. December 2011's window extends through January 1, 2012 inclusive. The November 2012 row prints November 30, 2011 as its end, despite 16 Kislev 5773. Retained the printed inconsistency. The rate rule uses the Hebrew date and the adjacent December 1 boundary. The final window ends July 1, 2013 inclusive.

[SH 2425 pp215–229](https://olaw.org.il/laws/law-2425.pdf#page=7) schedule 3A, extracted numeric text and rendered pp220–222. Part D for November 2011 retirements originally printed 1.619% in April 2013. [SH 2466 p713 §24(21)](https://olaw.org.il/laws/law-2466.pdf#page=29) rendered, replacing this with 1.1619%. Confirmed the later heading changes in [SH 2548 §§6–7](https://olaw.org.il/laws/law-2548.pdf). The independent rate_check.py comparison matched all 485 decimal occurrences after amendment by value and multiplicity. It checked nine multipliers, 83 cumulative monthly results and four annual service formulae. The multiplicity comparison alone would not detect swapped cells or displaced zeroes.

[SH 1919 p53 §21(19)](https://olaw.org.il/laws/law-1919.pdf#page=9) rendered. The five §77(c) percentages follow a column gap and a dash. Removed the five editorial gap markers, retaining the dash. Overlapping inclusive endpoints remain as enacted, including both 15% and 30% at 24 months.

print_changes.py applies three verified numeric substitutions and the table formatting repair to the consolidated text. Original chapter sources, model files, tests and hashes remain unchanged. csPrint tests both missing digits, the amended teacher rate and the age boundary in a separate record.

Both existing SH 3510 copies agree exactly on §§5–6. The programme message remains unchanged. The pension amendment excerpt elides their marginal headings and preserves the entire operative body. The inserted §108ז(א1) matches the quotation with paragraph spacing normalized. Confirmed both §108ז(א) substitutions and the §108ב tail. The csRepeal supplement covers §22א, recorded only in the original cs03 notes.

## Integrated chapter checks

Each chapter has its own finite test record. Joint tests reuse the relevant declarations and definitions verbatim with common role populations and matching item, year and person identities. External evidence remains local to the stated scenario.

## cs01

Source cs01.txt at 31 March 2026. Expect 20 of 24 months to exclude ordinary spouse status, with judgment-specific alternatives. Dependence survives the ordinary age only with both hardship conditions. Check 45-day transfer and paid part versus unpaid part. Missing dependency stays open.

Export גמלא_שאיר(גמלאדם,גמלאדם,גמלמסמך,גמלא_ערך) deceased then claimant, judgment and completed age in years. §1 numeric inputs as named in days, months or exact percentage points. Include the actual separation count and all proceedings in the population. External age, appointment, status, medical and court facts remain evidence. §§2–3 use one service portion per period, preserving §10(4) outside the break finding. §4 dependency regulations supplied. §§5–7 express publication duties and incorporated authority without simulating inquiry procedure. Five checks passed. Strict 20 failed cs01test0 and cs01test1. Removing inability to support oneself failed cs01test4.

## cs02

A social worker retired 31 Dec 2011 from Health receives the fixed and Health additions before A. A public defender instead takes B. A teacher retired Dec 2007 earns 5% erosion from July 2008 for herself and a qualifying survivor but not a §28 claimant. A national agreement without the corresponding order is insufficient. A replacement for an old excluded component can itself be excluded from June 1, 2023.

Source cs02.txt and adjacent schedules, revision 3087397, REVIEW as at 31 Mar 2026. §8 uses weighted month-product sum and month count as common integer inputs. One rank and retirement per employee, payroll evidence inclusive of permanent and net of excluded elements, rank determined separately from schedule row. Transition day equality not resolved by the strict wording. §9 uses a3 A and a6 A row numbers observed before judicial salary exclusions. Each a3א part has its own export by employee, retirement date, pension month and processing date. Its applicable row/month and amount come from cs15–18. Ordered operations Vav then Zayin, Chet or Tet as appropriate, before Aleph. CPI data and order amounts external. §9א uses thousandths of a percentage point, exact a4 A–E rates. Indexed differences and salary offsets are imported payroll arithmetic, actual orders distinguished from authority. §9ב narrow article targets use Hebrew numerals and letter ordinals of numbered paragraphs. Eight checks passed. Earlier Health cutoff failed cs02Health.

## cs03

cs03.txt as supplied, March 31 2026. §15(4) checked against cs14 a2 Part A. Expected. 15 residual days zero, 16 one month. 196404 at 484 and 196403 at 480 pass, wrong month rejected. 120 months other-cause dismissal with no disqualification qualifies, career enlistment excluded. 25% disability at 60 months eligible, under 25 separate grant not for police. Former spouse consent at 120 months absent waiver. Return election 12 months not 13. Unknown commission authorization remains open.

Export גמלגסףראשון(א:גמלאדם,ל:גמללידה,ג:גמלגיל) binds only birth YYYYMM and age months before table comparison, with both requested fixtures. Local table §15(4) for standalone verification. One retirement per employee, a spell identifies the disability or service period at issue and each instrument identifies one division judgment. Open evidence except explicit observations. Rates are percent points, amounts common monetary units, dates YYYYMMDD. Time is months apart from residual days, explicitly named years and ordinal ranks. Weighted average tests use two service weights. The equalities use cross multiplication and common-unit cancellation. Small test populations exercise selected rows, not a full payment ledger.

Boundaries by section
* §§10–14 spell totals, multi-period aggregation beyond the two-weight calculation, five/ten-year and best 420 averages, evidence of administrative findings and the lower-paid post are external. §10(6) awarded months stand separately from normal suspension treatment.
* §§15–19 further age tables B and mandatory retirement, severance conversion, medical evidence, tribunal and commission decisions, notice and appeal periods are open inputs. §17א and §18 refer to §46 without recalculating it.
* §§20–21 floors, caps and cumulative increases are separate constraints. No rounding, resolution of inconsistent awards, aggregation across several disabilities or automatic schedule C lookup. §21א requires external transfer, index and former spouse rates. יתרה arguments are full pension, reduction, transfer before reduction and final remainder. Prior months trigger indexation without a CPI series.
* §§22–25 use externally capitalized differences, prescribed installment terms, commutation periods, notice anchor and fractional post rules. §22(ד) and §22א repealed, no live entitlement. §25(3) ratio arguments are months from return to 60, months from first retirement to 60, grant and repayment. §25(7) higher numeric rank is senior.

Twelve contracts include 19670818, two-period weights, §21א half-share, grant ratio, unknown committee approval and wrong spouse. Changing >15 to >=15 failed cs03Days after adding an explicit rejection for one month at 15 days.

## csRepeal

§22א independently supplies no entitlement in the March 2026 edition. This supplement to cs03 checks sole reliance by the identified claimant and reserves any independent alternative basis.
Changing the alternative-basis exclusion to positive evidence fails csRepealOnly and csRepealOther.

## cs04

cs04.txt at 31 March 2026, cs01 §4, cs03 §21א and SH3484 https://olaw.org.il/laws/law-3484.pdf pp219–222 §§2–3. Each snapshot ties one death or retirement to employee, beneficiary and selected judgment. Rates are percentage points unless transfer shares or split results explicitly in basis points. Other quantities are exact common monetary units, months, years and YYYYMMDD as labelled. Expect service at 36 months pension track, shorter service no former spouse grant, former award at 120 only after notional retirement month. SH3484 half grant delays to 18 months, full grant to 36 measured from first half. Different claimant cannot inherit another grant. Immediate §34 disability route at 35 percent. Old entitlement evidence stays open.
Mutation in a private copy. Changing >=120 to >120 failed cs04Order. Snapshot examples are independent hypotheticals. §4 status and independent resources, §§9–12 salary including workload, §21א amounts and registration timeliness, §§46 and 109 exceptions external. §§26,28 rates are before §30 and §36 and §40 election. §§29,31,38,41 identify unavailable routes only, §31 transition separate. SH3484 filing handled by cs05, police-specific in cs08. §30 applies relevant 70 or 90 base then lesser aggregate. §§32,35 supplied payroll ratios, full-time equivalents and indexed figures, §34 grants, §37 month product, §§39–40 weighted histories and actual excess allocations are external where multiplication or division of variable amounts is required. No rounding inferred. Apply age, eligibility and overlap gates before amount functions.

## cs05

An order at half shared fraction qualifies. Wrong former spouse fails. Two years exactly fails the postdeath exception for pensioner. Notify both within 14. Transfer at 45 days only. Pending SH3384 claims need less than four years at publication. SH3484 restarts special claims aged at least two years. Copy the exact exclusions for deemed family status. Unproved court stay remains open.

Read cs05.txt, cs01 transfer definition, [SH3384 §27 p414](https://olaw.org.il/laws/law-3384.pdf#page=30) extraction and rendered [SH3484 §3 pp221–222](https://olaw.org.il/laws/law-3484.pdf#page=5). Four years must not yet have elapsed March 27 2025. Hence cause date strictly after March 27 2021. A newly eligible or increased survivor claim already at least two years old February 1 2026 instead receives two years from commencement. The test evaluates after that new deadline begins to run, expiry on completed anniversaries. Transition payments for old deaths are prospective under §3(b) with grant exceptions handled by cs04 and cs08. Personal inability to control delay and extension order are separate facts.

§§42–44 one order per couple and version, one claim/decision per assessment. Registration decisions excluded. §42 decision mode free, notices, actual adjudication and interim evidence separate. §§45–49 timing rules are overlays on underlying eligibility, including Jan update and November 1 1967 protected recipients. Calendar months completed and alternative observation dates. §§50–52 prior statutory period from SH3384, relatives and shares external. §§53–57 disciplinary, medical, punishment and age-table findings external. §§58–58א amounts in common exact units, rates in percentage points, value population includes 100 for product equations. Transfer date from notice plus 45 days, accumulation from month after registration. §21א reduction supplied. §§59–63 debt categories, finality, disability excess and deemed survivor exclusions are transaction-specific findings. Each period identifies one pension month. No bridge mandated. Eight tests passed, inclusive March 27 mutation failed cs05Transition().

## cs06

Read cs06.txt and §§8–9ב,20,35,61,79א,108ב and REVIEW per GUIDE through 31 March 2026. Expected new appointment after 20031231 excluded absent §108ח, judicial and ordinary bands differ, November exception, 0.9572% last cohort, half plus 52% separate, February cutoff 2025, §28 survivor exception, annual salary grant capped at 24 years, service ten years inclusive, 35% election and 60% floor, exact earnings equality unreduced. Verify wrong recipient, omitted evidence and deliberate rate mutation.

## Coverage

- 63א שירות
- 63א עובד
- 63א תקופה
- 63א פורש
- 63א1(א) מעבר
- 63א1(ב) השמטת_תוספת_למפרע
- 63א1(ג) רשימה_ללא_משפטנים
- 63א1(ג) בסיסי
- 63א1(ד) רכיב_מוחרג
- 63א2(א)(1) מועד_עדכון_אחרון
- 63א2(ב)(1) קודם_דצמבר_2013
- 63א2(ב)(1) קודם_חודש_פרישה
- 63א2(ב)(2) טבלה
- 63א3(א) מדרגות_בסיס
- 63א3(א) מדרגות_שיפוט
- 63א3(א) ניכוי
- 63א3(א) יתרה
- 63א2(ב)(2) שיעור_נוסף
- 63א2(א)(2) הפחתה_שיפוטית
- 63א3(יא) נמען
- 63א3(יא) הפניה_לסעיף_28
- 63א3(א) מקדם
- 63א3(א) בסיס_לניכויים_ושחיקה
- 63א3(א) בסיס_מדד_2008
- 63א3(א) בסיס_שכר
- 63א3(א) בסיס_מדד_מאוחר
- 63א3(א) מכפלת_מדדים
- 63א3(א) שיעור_מסכום
- 63א3(א) עלייה
- 63א3(ב) שחיקה
- 63א3(ג) מדד_מוקדם
- 63א3(ד) הסכמי_שכר
- 63א3(ה) תקופת_מדד
- 63א3(ה) טווח_שנים
- 63א3(ה) צבירת_מדד
- 63א3(א) מחושב_לניכוי
- 63א3(ה) סוג_קיזוז
- 63א3(ה) הפרש_מדדי
- 63א3(ה) מדד_2009_2013
- 63א3(ה) תוספת_חיובית
- 63א3(ו) רצפה
- 63א3(ז) תשלום_מיידי
- 63א3(ז)(3) שליש_דחוי
- 63א3(ח)(1) שחיקה_היסטורית
- 63א3(ח)(2) מדד_מוקדם_היסטורי
- 63א3(ח)(3) שכר_היסטורי
- 63א3(ח) סכום_מוקדם
- 63א3(ח) שערוך_היסטורי
- 63א3(ח)(4) יעד_מדד
- 63א3(ח)(5) יעד_שני
- 63א3(ח)(6) יעד_שלישי
- 63א3(ח)(7) יעד_רביעי
- 63א3(ח)(8) יעד_חמישי
- 63א3(ח) מדד_היסטורי
- 63א3(ח) הפרש_היסטורי
- 63א3(ט)(1) פברואר_מחצית
- 63א3(ט)(2) פברואר_נוסף
- 63א2(א)(2) תשלומי_עדכון
- 63א3(ט) תשלומי_תוספות
- 63א3(י) ירושה_חד_פעמית
- 63א2(א)(2) ירושת_עדכון
- 63א4(1) חלק_לקצבה_גם_למענק_ולתגמול
- 63א4(2) שיוך_בפועל_למעט_37
- 63א4(2) שיוך_למקור_לעניין_37
- 63ב(א) מענק_במקום_22
- 63ב(א) גובה_מענק
- 63ב(ב) רשות_שלילה_חלקית_או_מלאה
- 63ג(ב) מזכה
- 63ג(א) צירוף_חובה
- 63ג(ג) תקרת_שבעים_מוגדלת
- 63ג(ג) לפי_כל_השנים_עד_תקרה
- 63ג(ד) תחולה_מוקדמת
- 63ד(1) הפרש_נכות
- 63ד(2) בחירה
- 63ד(2) אפשרות_20א_עם_מלוא_התגמולים_והזכויות
- 63ד(2) אפשרות_רבע
- 63ד(2) רצפה_לקצבה_ותגמולים
- 63ד1 אין_מסלול_נוסף
- 63ד2(1) קצבה_בחזרה
- 63ד2 אין_שינוי_נוסף_מכוח_מחיקה
- 63ה תגמולים_מלאים_וקצבה_אינה_הכנסה
- 63ו רשות_ממונה_להפחית_להתלות_או_לשלול_עודף
- 63ט1 זמני
- 63ט1 פרק_ה_וכן_295א_ה_עד_ח_וגם_295ב
- 63ז תחליף_חייל_קבע_ושירות_בחוק_הנכים
- 63ח תחליף_בחוק_משפחות
- 63ח משפחה_כולל_ארוסה
- 63ט הרחבת_אזכור_לז
- 63ט הרחבת_אזכור_לח
- 63י נכה_או_קרוב
- 63י הענקת_יתרון_פטור_או_זכות
- 63י סמכות_הענקה
- 63יא רשות_צבאית_לסעיף_3
- 63יב החלת_קבע_23_23א_26_32ה

Temporary mutation כ = 9572 → כ = 9573 failed cs06Band.

Additional isolated checks against this law and the same guide populations, using narrow numeric samples to respect the combined grounding limit. All eight passed. Each February calculation uses nominal total 1000 and index factor 1000000. February 2025 pays 50 and 52 separately, February 2026 fails the second. June 30 2013 retirement fails 9572 in June and gets it in July. Judicial December 2012 and December 2008 retirement variants yield 70730 and 164200 in January 2015. Disability election 35 yes and 34 no. Historical 1000 less zero gives 395. November 1 2013 selects December 2013.

Scope and limitations
- One retirement per person, one relevant pension per recipient/month, one agreement and component per document. Dates YYYYMMDD, months YYYYMM, years YYYY. Age and service durations in months. Pension, grant and salary amounts use exact integral units. Disability in whole percent, all other rates in millionths. Include 1000000 as a numeric domain witness for rate arithmetic and 600 for the conscription ceiling, 288 in months for uncapped grant. No rounding rules inferred.
- §§63א–א1 apply the §108ב appointment criterion and import §108ח exceptions, rank at retirement and matching pay agreement. §§63א2–א3 import schedule IIIA A/J and IV A/B cells by date and month from other sections. Salary and pension base calculations are staged. For each case supply one identified accrual record including prior-stage monetary results, any zero where a component is absent, actual CPI inputs and indexed totals. מקדם uses zero deduction in unlisted periods. עלייה compares positive old to new, December over previous December or over retirement month. מכפלת_מדדים composes adjacent annual factors. צבירת_מדד consumes their scoped product through each specified year with first fractional year, including identity for empty tail. שיעור_מסכום applies a rate to the appropriate base. The law checks stage formulas separately, not the consistency of all supplied accounting figures. No assumption of an unprinted judicial 2009–11 deduction rate. §9א(e) opening uses strictly before September 30 despite inclusive wording in (6), retained strict for current award, §9(b) inclusive for previous index. §9א(h) requires qualifying January award. Subsequent add-on streams use separate aggregated historical totals. Annual delayed catch-up on the assessed difference is one payment per year, not each candidate month. Inheritance tests rate and status, no actuarial convention supplied for capitalization.
- §63א4 preserves §9ב prior purposes plus 63ב and 63ה. Timing for delayed payments separated for §37. §63ב computes gross before disciplinary decision. §63ג qualifying-service totals and service status per §79א(b), first month following historical publication external. §20 all-years amount external before modified cap. §§63ד–ו entitlement path, assessed effective disability after entry adjustment, income under unaffected §35 and excess before §61 action are evidence. No reactivation of repealed routes.
- §§63ז–יב apply the named enactments with substitutions. External statutes supply engagement criteria, injury classification, status of relatives, disability, relief granted versus power, appointment and survivor compensation. No general retirement status inferred for temporary route. No bridge requested.

## cs07

Land Authority and teachers. Wrong retiree failed Post. Ledger steps, no payroll history reconstruction.
cs07.txt with cs03 §10(1), cs09 §94, cs14 a2 and cs19 a5. Assumed contiguous dates in two anomalous schedule rows. November 2012 ends 20121130 despite printed 2011. Part B extends to April 1952 despite 952. No source edits. Gregorian dates YYYYMMDD, births YYYYMM. Month windows by calendar evidence, schedule months use first day, Jan 2012 and Jan 2013 preserve Jan 1 split. No shared exports.
§§63יג–יד model one step at a time. CPI change exact 1/1200 units, points converted via service months. Supply representable rates, denominators, scaled amounts and prior payroll including previous cumulative value. Separate annual and retirement steps even if both January. Fifth schedule parts per million. Floor above ceiling unresolved, no result there. Eligibility windows, totals of recognized components and grade counterfactuals, supplements and final payroll ledger external. §9 updates separate.
§§63טו–יח tribunal dates, commissioner consent, absence and counterfactual amounts supplied. §63יט ten-point limit and independent monetary and service caps, integer points and service months. External retirement grounds, §100 criteria, statutory conversions and 20110518 agreement effective dates. §§64–69 age in months, separately recorded teaching spells, Part B before 180 months, actual next August 31 after compulsory age supplied.
Expected and verified six tests. Retirement June 30 gives July 9410 ppm, July 1 active route, wrong spell blocked, 15 vs 16 residual days, 120 vs 119 teaching months, grant without veteran status. Commissioner approval open. Fixing retiree to Ori failed cs07Post.

## cs08

cs08 at March 2026 together with cs02 §9ב, cs04 §§26,28,30, cs09 §§94–95, cs14 a2/a3 and SH3484 §§2–3 in events/2026-01-18-3484-0218. Expect different consent outcomes at 25/15 service and early age, strict higher assignment after six months, age overlaps at 24 months left visible. Disability 35 qualifies, 34 fails. Death benefits for dependent survivor at ten percent, no transfer of status to other relative. Prior death covered from February 2026, prior grant at 390 months uses age 35 branch not 30-month wait. Verify day and month boundaries, compulsory service cutoff, payment reduction, 940 cap and 300 minimum. Omitted evidence must remain open.

### Scope and decisions

Employee, survivor, administrative decision maker and recipient are roles of one person population. One selected retirement or death per employee and one observation per named measurement in each query. Fixtures are independent examples of local effects, not a single complete employment biography. Periods distinguish service, misconduct or disability episodes. Body fixes which head, classification list and return route apply. §81(6) refers to a three-month prison proviso absent in supplied §76. No such proviso inferred. §69א uses cs14 ages in completed months, reading 952 as 1952 in part B. §70 and §§74–75 model substitutions and lookback periods, with imported military law and ordinary salary calculation external. §71א classifies rows by part and number in a3. Salary and pay-period facts, CPI series and a3א/a4 rates external. Basis points for index, deduction, wage and discount rates. Factor products compound gross multipliers, with exact equality, no rounding. One monetary unit is NIS. A supplied zero includes no entitlement for a component. §71א2(h) historical rates on hypothetical bases, total arrears, payment dates and actuarial present value require payroll evidence. §72 uses actual payment except §37. §76 reading attaches non-denial to the other-cause limb. §77(c) intentionally returns both candidate percentages on common boundaries. No extrapolation below first row. Awards before discretion. §78(b)(2) arithmetic takes degree, salary, benefit and pension after eligibility. Survivor rights before redistribution and grant timing. §78(c)(7) labels the former grant involved in SH3484 §3(d)–(e), printed 78ג(7), distinct from deferred commencement §78ג. Use payment rules after claimant entitlement. General half grants and limitation in cs04–05. §§79–80 require externally evidenced recognized service, aggregate tenure, deadline, publication and underlying health restriction. No normalization of missing orders.

Dates YYYYMMDD, calendar months YYYYMM and whole years as labelled. Years domain also carries §77 whole percent bands. Compact fixtures only enumerate values relevant to the named checks. Other computations need the relevant values and intermediate results in their domains. Unit witnesses supply dimension matching. Table and liability definitions tested selectively. No dedicated joint exports required.

Changing >6 to >=6 failed cs08_appointment. Giving dependency an independent witness failed cs08_dependent. Omitting the negative Ron dependency cell also failed the latter on a true completion, the explicit negative passes. Grounding errors excluded from these results.

## cs09

Expect paid respite on 15 May 1948 at the institution, unpaid with the state, pre-1967 exception only before November, no special agreement without consent, distinct claimant and period. Test anniversary, six months, health exclusions, exact four fifths, delegation exceptions and retirement cutoffs. No assumed external orders.

Source cs09.txt unchanged. Compared cs01 §3 continuity, cs02 §9, cs14 second schedule B and cs19 sixth schedule. No required joint export. §84 works by date slice, §85 treats a protected gap as the particular break in question. §85(ג) displaces ordinary route before 19671101 absent agreement. §§85–92 apply to the selected credited part and its evidence of regulations, payment and retroactivity where applicable. The agreement’s actual scope is separate from authority and consent. §87(ב)(2) controls once notified. §93 is the overriding same-spell election. No presumption of a current instrument or its terms.

Gregorian YYYYMMDD and birth YYYYMM. Completed months measured on anniversaries. §94 at one year included, §96(א) follows its own state physician wording. §95 schedule B reads 952 as 1952 between 1951 and May 1952. §98 ties reassessment to the original injury. §100 award is additional units for the designated spell with government percentage. §§100א–ב use integer service units divisible to fifths, inclusive British endpoints, earlier enlistment only in §100ב. §102 codes 30,49,60 mean 30(א),49(ב),60(ב) alone. 10,11,63,66 denote 10(4),11(4),63טז(ב),66(ב) alone. Unlisted subsections require distinct codes. §§103–104 separate recommendation from completed negotiations.

§105 references to external appointment, creation, repeal and limiting conditions, part A/B/C rank membership, underlying collective agreement and §9 index calculation remain evidence supplied from the governing texts. §105(ג3)(3)(א) points to §9(ב)(2) as printed, left open by rank and date. No silent substitution of §9(ג)(2). The update rule tests authorized order coverage, not a hypothetical amount. §106 fines in printed pounds as alternative to named imprisonment. Fixture rows test independent alternatives by date, not simultaneous actual retirements. Missing corporate entitlement tracked by cs09missing. Replacing the paid fund with אור failed cs09fund on ניר. Restored.

## cs10

Expect March through August 2002, immediate same-day appointment, protected prior authorization, one firefighter spell and minister approval open. Consolidated §§107–108א and a1. §107 uses legacy contributions on eve of 8 August 1955. One unit, appointment and applicable class per employee. §107א presumes calendar end data for the extra two-month cap. Test lawful appointment separately from §17 written instrument. §107ב presumes the same previous employer for agreement and employment. §107ג fiscal limitations are external findings. §§108–108א notices and component-specific agreements are separate, without assuming independent rights from the special insurance provision.

5 checks passed. Replacing י < 20020901 with י <= 20020901 in a temporary copy failed cs10Window.

## cs11

Expected Yael recruited after the cutoff, Ori exactly on it. Thirty days sufficient, 29 insufficient. Selection of a new fund excludes the unrequested legacy fund. On 10,000 salary the illustrative state rate 600 basis points yields 600 and a valid higher election gives 700. Consolidated §§108ב–ו, snapshot with one recruitment per employee and external §108ח exceptions from cs13. Treasury rate and legal cap are supplied by month, salary component totals external with exact whole-money arithmetic limited to the two sample rates. Government selections, replacement regulations, bridging award and fund classification need independent evidence. גמלכגיוסשוטר precedes the exclusion.

5 checks passed. Replacing י > 20031231 with י >= 20031231 in a temporary copy failed cs11Cutoff.

## cs12

### §108ז and SH 3510 §6

Before coding, expect exact 75% with continuous election opportunity or 50% current employees to qualify. Deny an early effective date, same-day hiring and a special exception. Missing order remains unknown. A director recommendation cannot satisfy a police request.

The instrument denotes a specific version, one request or recommendation per agency and profession, and its matching addition date. Statistics use that request date. Counts are exact aggregate evidence for the stated population and observation window, not assumed percentages. Date evidence uses YYYYMMDD and an evidenced calendar anniversary to avoid assuming 730 days. One commencement order per synthetic timeline. The §6 order is distinct from the Finance Minister's profession order. A listed order is considered under the applicable law at addition. Consultation and committee rules apply separately to regulations. The Foreign Affairs and Defense approval substitutes for Finance in the specified security-service window. For the police special circumstances must arise under subsection (a), for agencies under its committee-approved provisions. Each employee record refers to the beginning of work in that specific profession at the body. The prohibition addresses the track only. No actual commencement or listing is assumed.

Dates and counts are exhaustive synthetic observations for the pictured commencement order and the two matched statistical returns. The separate regulation check leaves committee approval open. Strict >75% fails cs12three. No ministerial acts are inferred from the scenario.

## cs13

Expected Ron returns within 24 months after ten years covered, Yael has no exception. Written consent must match claimant, transferor, period and percentage. Six-year future benefits excluded. Consolidated §§108ח–111. Distinct prior spells and bodies, one return per agency. The cutoff is 31 December 2003. §108ח employer agreement, appointment and qualifying grant facts external. §108ט regulations may cover prior insurance and compensation but entitlement depends on their text. §109 bounds apply to other pensions only. §110 early payment needs government conditions independently of counting service. גמלמסייג is the union of exceptions before voluntary transition.

6 checks passed. Replacing כ <= 24 with כ < 24 in a temporary copy failed cs13Control, cs13Break.
Finite service histories for Yael and Ron explicitly deny all unobserved prior periods and returns in the test universe.

## cs14

A 196403 requires 480, 196404 requires 484. Judicial pay excludes lawyer, open pay undecided. Pharmacist falls under prison list and not police list. Test institution match independently.
March 2026 reader. Institution and rank membership as of relevant statutory snapshot. משפטנים includes public defenders and פארארפואי speech therapists. a2 age in months, birth YYYYMM. B row 6 prints 952, end inferred exclusively from next May 1952 boundary, pending print check. Inclusive April mutation fails Test2.

## cs15

A first month 0.1488, last multiple March 2010 2.2320. Public defender B 0.3502 instead. Reject wrong retirement. Unknown role must remain open.
Reader March 2026. §9(b) A and B each 54 retirement months. Months YYYYMM, units 0.0001 percentage point. One retirement per person. Special §63א2,71א1 ranks external. Changing 3502 to 3503 fails Test0.

## cs16

Physician Aug 13 earns 0.191 percent and Aug 14 earns 0.382 percent. No switch to teachers. Missing physician evidence open. Wrong date blocked.
March 2026. §9(b) C and D 54 YYYYMM months each, E YYYYMMDD physicians inclusive dates. Payment YYYYMM. Rates 1/10000 percentage points. Invalid dates excluded by caller. Aug 12 end date fails Test0.

## cs17

a3א F G: expect Aug 2010 1618 agorot at Jan 2012, July zero. G requires Health Ministry, absent evidence open.
March 2026 reader. §9(b)(7) retirement and pension months YYYYMM, 54 F rows agorot then 36 G rows 1/10000 percentage points for ministry rank 16 before part A. Salary calculation external. Incrementing 1618 failed Test0.

## cs18

H first month 0.3684 vs 0.2631, I first month grade determines rate. J law service 15 days excluded, 16 included. Test wrong person, open grade and mutate multiplier.
March 2026. H hospital administration/services, professional grades include engineers, practical engineers and technicians, academics. I diplomatic. Apply H or I before A. J measured service months from Jan of retirement year through retirement plus residual days, valid inputs supplied. Payment and retirement YYYYMM, 1/10000 percentage points. >16 mutation fails Test0.

## cs19

a4 2000 retiree 12% from April 2010, deduction 0.6pt. a5 print Oct 2011 1.0188%, Jan 1 2012 still 1.7115, Jan 2 zero. a6 judicial pay blocks lawyers, PM consent route open.
Rates 1/10000 percentage points, YYYYMMDD dates, pension YYYYMM. March 2026 reader a4 raw rates by retirement, qualification via cited sections. a5 visually checked SH2309 pp1010–11 https://olaw.org.il/laws/law-2309.pdf . Printed Oct and Nov 2011 starters 1.0188 and 1.1619 override mirror missing ones. Printed Nov 2012 end Gregorian year 2011 inconsistent, read Hebrew 16 Kislev 5773. a6 מחר includes psychologists and audit, משפטנים includes defenders, פארארפואי includes speech and medical technologists. Restoring mirror 188 fails Test2.

## csAge

The age component of §15(4) uses the same birth month as schedule two part A. April 1964 needs 484 months and March needs 480. Separate tenure and disciplinary conditions remain in cs03.

## csTrack

The bridge queries the intersection of actual §108ז prohibition and new police classification after the §108ח personal exceptions. It does not limit the general text of §108ז(a1) to new police. One service record and one assessment for each worker.

The bridge record harmonizes the §108ח post-cutoff recruitment observation with the dated records of Yael and Ron. Ori is recruited on the cutoff with no supplied exception grounds. Ron was recruited later but qualifies under the 120/24 return provision. Chapter records remain unaltered.

## csPrint

Independent record for the gazette boundaries, retaining all original dependency clauses. Month updates are applied at the start of the pension month and salaries use units of one ten-thousandth of a percentage point. Retirement by 30 June 2013, service start and the first subsequent payment use separate arguments. §17(1) checks only the age component. The employment-length condition remains in cs03.

## Earlier catalogue records

These references precede the selected change. Their separate historical publications remain open.

* 6002/2002310 · 1970-04-17 · series 6071 · issue 593, p.65.
