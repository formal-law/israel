# Disabled Persons (Benefits and Rehabilitation) Law, 1959 (Consolidated Version)

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

Consolidation: https://he.wikisource.org/w/index.php?oldid=3037589 (CC BY-SA 4.0). Latest amendment (No. 35): https://fs.knesset.gov.il/25/law/25_lsr_14184812.pdf, also https://olaw.org.il/laws/law-3549.pdf, Sefer HaHukkim 3549, cover and pages 798–800, §§1–10, read as browser text and as rendered pages 799–800. Passed 15 July and published 19 July 2026. Its §§7–8 amend other laws.

Allowance table of §9כח: https://olaw.org.il/laws/law-3072.pdf, rendered page 599. Rows 3, 5, 6, 8, 9 and 10 have no amount in print or in the consolidation. The draft supplies none and marks these people for inquiry.

Earlier publication gap (type, LawID, date): (6002, 2002247, 1959-09-23). Earlier snapshots were not reconstructed. The 1959 text replaced the 1949 law, and bracketed heading numbers belong to the earlier text. The grant cell merged over several rows of §9ז is repeated for each row.

Amounts are those printed in the consolidation, some from July 2023. Later index updates and personal awards need outside evidence.

## How to supply records

* Days are `YYYYMMDD`. An end day is the first day on which the state no longer holds.
* Record each injury, its recognition, and each rating decision with its impairments. Benefits follow a recognition in force and a rating in force. The §1 test of disability is a separate answer.
* A person's lasting states (licence, prison, unemployment pay, guide dog and others) have a start and an end.
* Findings of a doctor, officer or committee that the law leaves to judgment are open. Filings, notices, payments and appointments are closed.
* For §9ד(b) use the §30 recognition application identifier, applicant and filing date. Use a fresh identifier for each application, including simultaneous filings. Record the officer's favorable assessment and the regional physician's forecast of at least 50 percent by application and day. These two dated assessments are closed registers. Record a disputed assessment as a variable. Use the §31 decision on that application in place of the applicant's general decision date. Record each housing request separately. Keep the injury and date register for other sections.
* For §37(b)–(e) insert the examination identifier between the person and the date on requests, deposit conditions and credits, orders, scheduled and actual attendance, changed results and cost exemptions. Give each requested or officer-initiated examination its own key per person. Record a joint act against each examination it covers. Use one request, deposit condition and attendance date per key. Record the day a full deposit was credited to that request. Same-day credit counts. The model assumes a complete list of acts and treats a disputed credit as a variable.
* Income and allowances are in agorot, home prices and car ceilings in shekels. An amount must appear in the record or the question.
* A State-owned car is recorded as a car received and also as owned by the State.
* `tests/il2000439/il2000439.units/` holds the rules in fifteen parts, joined into `rules.law`.

## Reading by section

* §§1–2ב: misconduct, compensation under another law and the National Insurance choice are tested for each injury. A second injury does not lose its benefits because of the first.
* §§4–7ו: a rating of 10 to 19 leads to a grant or, for earlier claims, a monthly benefit. From 20 the benefit is monthly. The grant is paid once.
* §§9א–9כ: a grant and a loan for one home request are separate, so one does not use up the other. A temporary rating supports a loan with six months left on the day of application.
* §§9ד(b), 9ה(d). In `recognition-rent`, the knee refusal leaves two later applications open. Assessments split between them do not qualify Avi. Both assessments on the shoulder application support interim eligibility from the later assessment until the decision. The draft counts assessments from filing onward. A benefits claim alone does not establish a recognition application. In `interim-rent`, the ordinary and student routes retain their housing conditions and time limits. Receiving student rent blocks ordinary rent for that period. These answers concern eligibility. Approval and payment remain separate under §9ב(b).
* §§9כא–9כח: levels rank by amount, so level 5 is below level 4. Mobility is asked as if the person applied on the day in question. A replacement car is due after 42 months, on the matching day.
* §9לב: an aggravated condition counts at its overall rating only from the officer's approval.
* §9לו: heirs return a State car within sixty days of the death. The duty lasts until the car is returned.
* §§9לח–9מב: a member may not handle a matter in which the member or a relative has a conflicting interest. Secrecy lasts after office.
* §16: sixty days pass before deduction. The seven years are counted back from the notice, or from the start of deduction if it began more than two years later.
* §18א: thirty months for a request that reaches the first day. A later request reaches twelve months back, but not for a one-time entitlement.
* §20א: thirty-six months from the end of the month of death.
* §§32–33: three years from discharge, and sixty days to appeal with up to thirty more. The last day is included.
* §36(א1): in a terrorism claim the claimant keeps the higher of the difference and 75 percent.
* §37(b) requires the officer to issue an order on a qualifying request. The deposit condition concerns carrying out the examination. In `exam.facts` the answer to whether Benny is owed an order therefore changes from no to yes. A separate question confirms that the deposit still blocks performance. It tests only this condition and can be asked before or after the order. In `repeat-exam.facts` last year's deposit cannot release this year's condition. An unrelated order leaves the duty outstanding. The original question asks whether any qualifying request by that person still awaits an order. Attendance, reductions and costs follow the matching examination under §37(c)–(e). Supply effective appointments and credits under the regulations separately. The draft does not calculate estimated costs or determine whether a credit can be transferred.
* §43 and §44ג: amendment 35 has no commencement clause, so its duties and powers are tested from 19 July 2026. The former advisory committee continues until the regulations take effect. First regulations on combat stress go for approval by 19 January 2027.
* §§49–52: benefits rise with the index and do not fall. Car levels and mobility allowances move both ways.
* Left outside: full calculation of monthly benefits and index updates, the content of regulations and orders, rules of evidence and hearing procedure, and the reimbursement account between the Treasury and National Insurance.

## Questions for review

1. §9כז(א)(3)–(4). These refer to §9כב(3) and (5), which may be left over from older numbering. The draft follows the printed references, so a temporary rating reaches level 3 only for a blind person with a guide dog. Is that intended? No record isolates this.
2. §9כח. What are the amounts for the six blank rows? The draft gives a mark and no amount (`statecar.facts`, last question).
3. §6 and the grant. A second rating is again 19 or less. Is another grant due? The draft says no.
4. §9כב(3). Four children raise the car level. Does this mean children as defined in §1, normally under 21? The draft says yes (`levels.facts`, first question).
5. §18(א). The committee may set a later first day. Does it also postpone a claim filed within a year of discharge? The draft applies it only to later claims. No record isolates this.
6. §7(א)(2)(ב). Does a recognised partner count as married? The draft says yes, through the §1 definition.
7. §36(א1). Where the two amounts differ, the draft gives the claimant the higher one (`compensation.facts`, first three questions). Is the 75 percent taken from the whole award? The draft says yes.
8. §44ג(ה). The three months run from receipt of all documents. The draft tests this only for documents received from 19 July 2026 (`deadline.facts`, first two questions). Do pending requests get the same deadline?
9. §37(ב). A demand made before six months have passed. Must it be repeated? The draft says yes. No record isolates this.
10. §44ב(ה). Is the first ministerial report due for 2026? The draft says yes. The section gives no first year.
