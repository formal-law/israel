# Which person comes first?

Look at the disagreement between the name of a relationship and the order
of its arguments. In [military cemeteries](../../tests/il2000142/transfer.facts)
the input called “child” takes the parent first. The
[passport](../../tests/il2000244/people.facts) question about adding a
child takes the child first. Its parentage test takes the parent first.
Neither a uniform word order nor the order of the enclosing question
recovers both.

These are draft models. Language models prepared and reviewed the examples.
No lawyer has checked them. The directions describe the evidence expected
by a rule. They cannot determine a person's legal status.

## Repeating a comparison

Run from the repository root on `revision/primary`. The table describes the
[naming revision](https://github.com/formal-law/israel/commit/981a0245f).
Line numbers may change with later rule edits.

```sh
python3 -B tools/probe_roles.py il2000244 people.facts 9
python3 -B tools/probe_roles.py il2000244 people.facts 10
```

[The probe](../../tools/probe_roles.py) checks the original contract against
the draft. It switches two different people in one fact of a temporary
record, preserves the sign, then checks the same questions. In the first
run, case 1 fails. In the second, the questions still pass. The second
record may need a more discriminating question. A rejected record cannot
establish either result. This probe accepts direct generated records only
and does not test separate queries outside the contract.

A counterexample shows a dependency. It does not settle which order is
right. Read the source, callers and scenario. Check that a separate reason
cannot explain the answer. Also hold the people fixed and change the object,
proceeding or occasion to which their evidence belongs.

## Selection and limits

Starting outside the [two focused groups](roles.md), we looked for short or
missing names on two person positions of the following inputs.

* Parent and child names were `הורה`, `הורה_של`, `ילד`, `ילד_של` and `ילדו_של`.
* Employment names were `מעסיק`, `מעסיק_של`, `מעביד`, `עובד_של`, `עובד_אצל`, `מועסק_אצל` and `מועסק`.

The screen found 77 inputs. It set aside six in editions or test layouts
outside the study and 25 without a recorded pair of different people.
For each remaining input it tried up to the first four eligible rows in
file name and record order, stopping on a difference. Of 46 inputs, two
used sliced records, six returned unchanged answers and 38 produced a
difference. Eight readers divided those 38 between them. They checked
declarations, relevant calls, source passages and recorded cases.

* In `il2000435` the source includes guardians. Naming the role “parent”
  alone could narrow it.
* In `il2000658` one record denies both parent and child relations in the
  same order. A positive sibling example cannot distinguish these two
  positions. The employment input in that title has independent evidence.
* In `il2001098` the direction was clear. Changing the input signature
  would invalidate reviewed planner words in `words/08.txt`. Coordinate
  that change with the vocabulary revision.

The 34 adopted input declarations have 81 calls. Fifteen put the parent
first, five the child, seven the employer and seven the employee. Each pair
below has at least one replayed counterexample. The parsed definitions,
calls and argument order remained unchanged. All 422 draft jobs in these
34 titles passed. This is a deliberately selected sample of relationships
with records. Its success rate cannot estimate error rates elsewhere.

## Evidence for each input

The cited case is one question that changed when the two people in the
linked fact exchanged places. Section numbers describe the supplied text.
Rule line numbers refer to the naming revision.

| Draft | Person positions in order | Recorded fact and affected case | How the order was checked |
| --- | --- | --- | --- |
| [il2000142](../../publications/2026-01-01-3480-0210/files/חוק-בתי-קברות-צבאיים/rules.law#L23) | parent, child | [transfer, line 4](../../tests/il2000142/transfer.facts#L4), case 1 | Schedule A(2) ranks the deceased's children second. Dan's card names Gad, while Shai is Dan's surviving child in the family circle (rules 131–135). |
| [il2000193](../../publications/2025-04-02-3404-0504/files/חוק-הבטחת-הכנסה/rules.law#L35) | child, parent | [toddler, line 8](../../tests/il2000193/toddler.facts#L8), case 2 | §§1, 15(a). Noam is the toddler in Dan's custody. Guardianship has a separate reversed input. The death grant also puts the surviving child before the deceased parent. |
| [il2000230](../../publications/2023-02-09-3016-0016/files/חוק-הגנת-הדייר-נוסח-משולב/rules.law#L156) | parent, child | [children, line 9](../../tests/il2000230/children.facts#L9), case 1 | §§1, 20(b), 22(b)–(c), 25(b). Avi rented the flat and Dan is his child. The grandchild chain repeats parent first. Abandonment can instead put the successor in the parent slot. |
| [il2000244](../../publications/2023-06-14-3049-0404/files/חוק-הדרכונים/rules.law#L86) | parent, child | [people, line 9](../../tests/il2000244/people.facts#L9), case 1 | §3(a), rule 94. Gal holds the document to which Ron, still under 17, may be added. The call reverses the question’s child-first order. |
| [il2000259](../../publications/1992-01-02-1377-0034/files/חוק-הסדרים-במשק-המדינה-תיקוני-חקיקה-1992/rules.law#L59) | child, parent | [health-funds, line 6](../../tests/il2000259/health-funds.facts#L6), case 1 | §2, rule 140. Noa's birth date sets the cutoff for coverage through Dan, the insured parent. |
| [il2000305](../../publications/2014-07-15-2459-0600/files/חוק-החניכות/rules.law#L18) | parent, child | [placements, line 15](../../tests/il2000305/placements.facts#L15), case 5 | §1(b)(1), rules 207 and 209. Rachel, 17, works for Uri in the first placement. Both calls check whether the host is the young worker’s parent. |
| [il2000326](../../publications/2026-01-18-3486-0230/files/חוק-הכשרות-המשפטית-והאפוטרופסות/rules.law#L98) | parent, child | [adulthood, line 5](../../tests/il2000326/adulthood.facts#L5), case 3 | §14 and rule 563 test minority on the second person. Mother represents Daughter in adulthood.facts. Rule 1198 checks both orders for kinship under §80. |
| [il2000377](../../publications/2012-07-31-2373-0566/files/חוק-המילוות-הוראות-שונות/rules.law#L132) | parent, child | [attachment, line 25](../../tests/il2000377/attachment.facts#L25), case 3 | Sections 3(b), 3A(a) and 5A put the parent first. Dan and Ruth both link to Tal as their common child for the divorce transfer. Only Dan links to Gal. |
| [il2000394](../../publications/2006-12-03-2072-0024/files/חוק-המסייעים-לנטרול-תוצאות-אסון-צ-רנוביל/rules.law#L35) | parent, child | [rights, line 11](../../tests/il2000394/rights.facts#L11), case 1 | §7(a), rules 37 and 58. The resident holds the cleanup certificate. The noncitizen child qualifies for recommended monitoring through that parent. |
| [il2000513](../../publications/2023-07-31-3069-0558/files/חוק-הצלילה-הספורטיבית/rules.law#L38) | parent, child | [intro, line 2](../../tests/il2000513/intro.facts#L2), case 1 | Sections 1, 2(a1) and 2A(b). The father signs and fills out the questionnaire for the nine-year-old diver. Rule 55 admits an appointed guardian through a separate input. |
| [il2000634](../../publications/2025-04-03-3407-0528/files/חוק-זכויות-החולה/rules.law#L98) | parent, child | [information, line 3](../../tests/il2000634/information.facts#L3), case 1 | §§14B(a)(3), 16A(a). The first person ranks as the patient's parent and in the disclosure case Yael faces charges concerning her minor child Noa. |
| [il2000639](../../publications/2026-04-05-3520-0490/files/חוק-זכויות-נפגעי-עבירה/rules.law#L51) | child, parent | [hostage, line 15](../../tests/il2000639/hostage.facts#L15), case 2 | Sections 2 and 22B(b)(2), (c)(1) place Tal and Gal in the second priority as children of David, the hostage. Parents rank third. |
| [il2000725](../../publications/2024-03-20-3184-0630/files/חוק-להגדלת-שיעור-ההשתתפות-בכוח-העבודה-ולצמצום-פערים-חברתיים-מענק-עבודה/rules.law#L43) | parent, child | [single_parent, line 5](../../tests/il2000725/single_parent.facts#L5), case 2 | §1(a) and rule 61 apply the age limit to Omer, second in Noa's parentage record. The toddler query deliberately takes Omer first. |
| [il2000751](../../publications/2010-07-22-2250-0580/files/חוק-ליישום-ההסכם-בין-ממשלת-מדינת-ישראל-לבין-הארגון-לשיתוף-פעולה-ולפיתוח-כלכלי-בדבר-זכויות-יתר-2000751/rules.law#L79) | child, parent | [immunities, line 10](../../tests/il2000751/immunities.facts#L10), case 6 | Agreement art. 14(1)–(2), rules 181 and 185. The second person holds office. Gal qualifies as Secretary-General Dan’s child at 17 but loses that route at 18. |
| [il2000873](../../publications/2004-08-12-1957-0530/files/פקודת-המבחן-נוסח-חדש/rules.law#L102) | parent, child | [amend, line 25](../../tests/il2000873/amend.facts#L25), case 4 | Sections 11(3) and 22(a). Lia's mother requests amendment of Lia's probation order. Both the applicant and costs clauses test minority on the second person. |
| [il2001217](../../publications/2024-12-01-3324-0100/files/חוק-שוויון-ההזדמנויות-בעבודה/rules.law#L116) | child, parent | [parents, line 5](../../tests/il2001217/parents.facts#L5), case 1 | §4(a)–(b). Dan is the employee claiming the contribution for Tal. Ruth used the day-care place for Tal. The sole-custody alternative joins Dan to Tal in reverse order. |
| [il2001414](../../publications/2018-01-17-2683-0114/files/חוק-שירותי-הסעד/rules.law#L73) | parent, child | [recovery, line 13](../../tests/il2001414/recovery.facts#L13), case 1 | §7(a)–(b). Gal received the scholarship at 15. Tal’s income supports recovery from Tal as Gal’s parent in rule 168. |
| [il2002355](../../publications/2026-07-20-3559-0830/files/חוק-אומנה-לילדים/rules.law#L97) | parent, child | [consent, line 14](../../tests/il2002355/consent.facts#L14), case 2 | §§33(a), 43(d), 64, 86(b). Dan must notify Ruth about Gal's treatment. Contact, nonparent care exclusions and support all place Gal's parent first. |
| [il2078360](../../publications/2026-07-26-3570-0916/files/חוק-המידע-הפלילי-ותקנת-השבים/rules.law#L557) | parent, child | [viewing, line 4](../../tests/il2078360/viewing.facts#L4), case 1 | Section 4(b)(1) allows the officer to let Dalia view her child Noam’s record. Noam’s birth date controls minority. Guardianship has a separate route. |
| [il2221053](../../publications/2024-07-18-3250-1086/files/חוק-הגנה-על-זכויות-בדירת-המשפחה-של-ילד-שהורהו-הומת-בידי-בן-זוגו/rules.law#L22) | parent, child | [cases-001-001, line 5](../../tests/il2221053/cases-001-001.facts#L5), case 1 | §§1 and 2(a)(6), rules 120 and 184. Dina and Adam each appear first as Lior’s parents. The deceased parent route covers adult Lior, while the other route checks the spouse’s minor child. |
| [il2000019](../../publications/2018-06-21-2725-0698/files/חוק-שעות-עבודה-ומנוחה/rules.law#L36) | employee, employer | [il2000019, line 3](../../tests/il2000019/il2000019.facts#L3), case 2 | §§9D1(a)(2), 28, 30–31, rules 181, 183 and 242. Dan faces the worker exclusions and holds the cashier job with Ran. The worker objects to the employer’s rest-day demand. |
| [il2000104](../../publications/2023-11-21-3119-0204/files/חוק-ארגון-הפיקוח-על-העבודה/rules.law#L45) | employer, employee | [closure, line 5](../../tests/il2000104/closure.facts#L5), case 7 | §6A(g) and rule 262 require normal pay for the absent worker. Dan was absent and Gal paid him in closure.facts. |
| [il2000213](../../publications/2023-12-19-3132-0308/files/חוק-הגז-בטיחות-ורישוי/rules.law#L111) | employer, employee | [criteria, line 44](../../tests/il2000213/criteria.facts#L44), case 18 | §§9(b), 25. Ron employs Gal at the site. Gal does the unlicensed gas work. The domestic-consumer exception tests the employer, distinguishing Dan from Ron with Gal fixed. |
| [il2000399](../../publications/2026-07-16-3546-0762/files/חוק-המפלגות/rules.law#L53) | employer, employee | [il2000399, line 30](../../tests/il2000399/il2000399.facts#L30), case 4 | §17B(b), (e). Ruth is the voter who notifies Dan. Rules 364 and 558 both place Dan, the employer who must keep her information private, first. |
| [il2000428](../../publications/2023-11-19-3117-0142/files/חוק-המתווכים-במקרקעין/rules.law#L49) | employer, employee | [interest-and-secrets, line 12](../../tests/il2000428/interest-and-secrets.facts#L12), case 3 | Sections 11 and 13. Dan employs the administrative worker who disclosed client information. The brokerage branch checks the second person's licence. |
| [il2000519](../../publications/2022-07-04-2985-0934/files/חוק-הקרינה-הבלתי-מייננת/rules.law#L94) | employee, employer | [application, line 8](../../tests/il2000519/application.facts#L8), case 3 | Section 18(a) tests whether the person measuring works for the permit applicant. The second measurement is by an employee of the applicant company. |
| [il2000523](../../publications/2023-08-02-3078-0634/files/חוק-הרופאים-הווטרינרים/rules.law#L127) | employer, employee | [practice, line 33](../../tests/il2000523/practice.facts#L33), case 6 | §29, rule 434. The clinic employs Dan and Noam for surgery. The rule tests the second person’s authorization and the clinic faces the penalty only for Dan. |
| [il2000658](../../publications/2026-07-20-3554-0820/files/חוק-חופשה-שנתית/rules.law#L32) | employee, employer | [choice, line 3](../../tests/il2000658/choice.facts#L3), case 2 | §§2 and 6(b), rules 157 and 188. Dan chooses leave for his sister's memorial and gives notice to Gal. State and group workers have separate routes. |
| [il2000758](../../publications/2024-07-25-3261-1122/files/חוק-למניעת-הטרדה-מינית/rules.law#L43) | employee, employer | [employer, line 11](../../tests/il2000758/employer.facts#L11), case 10 | §§7, 9, 10. Gal works directly for the company and sues its supervisor and the company. Rule 65 covers direct employment, with agency and service arrangements on separate routes. |
| [il2000771](../../publications/2023-11-19-3117-0142/files/חוק-לסילוק-ולמיחזור-צמיגים/rules.law#L119) | employee, employer | [offences, line 13](../../tests/il2000771/offences.facts#L13), case 3 | §§11(a)(1), 16(a). Rules 316 and 390 put the worker before the supervised employer. The negative fact denies that the company works for the limited partner, excluding the direct employer route in 388. |
| [il2001135](../../publications/2026-05-04-3525-0544/files/חוק-עבודת-נשים/rules.law#L28) | employer, employee | [birth, line 2](../../tests/il2001135/birth.facts#L2), case 1 | Sections 6 and 10 put Dan as employer of Ruth and Yael. Leave depends on each worker’s tenure, and pregnancy notice goes from worker to employer. |
| [il2001378](../../publications/2023-02-09-3016-0016/files/חוק-הפיקוח-על-מזון-לבעלי-חיים/rules.law#L412) | employee, employer | [penalties, line 15](../../tests/il2001378/penalties.facts#L15), case 5 | §30(a)–(b). Gil committed the offence as the factory’s employee. The second party is his corporate employer, whose manager Dana faces the presumption. |
| [il2020940](../../publications/2017-08-07-2662-1176/files/חוק-העיצובים/rules.law#L35) | employer, employee | [il2020940, line 47](../../tests/il2020940/il2020940.facts#L47), case 11 | Sections 12(a)–(b) and 111(b). Dan designs using Ran's resources and Ran is the employer. Rules 301 and 303 both put the employer first in this input and second in the enclosing head. |
| [il2068070](../../publications/2023-05-31-3045-0148/files/חוק-ההתייעלות-הכלכלית-תיקוני-חקיקה-להשגת-יעדי-התקציב-לשנת-התקציב-2019/rules.law#L170) | employee, employer | [payments, line 10](../../tests/il2068070/payments.facts#L10), case 3 | §34(b) and rule 175 use Tamar's monthly income for the factory's risk payment. The payment query deliberately takes the factory first. |
