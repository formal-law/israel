# Execution Law, 5727-1967

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

- [SH3572](https://fs.knesset.gov.il/25/law/25_lsr_14308264.pdf): p992 adoption on 16 July 2026, p1029 §107 rendered, pp1035–36 §138 read through the issue text and the shared event. Published 28 July 2026.
- [SH507](https://olaw.org.il/laws/law-0507.pdf) p128: §85(4–7) rendered and restored from the original.
- [Wikisource revision 3099013](https://he.wikisource.org/w/index.php?oldid=3099013), CC BY-SA 4.0. It matched the candidate after normalizing headings, amendment tags and the signature block. The consolidation includes earlier changes without reconstructing every publication. Parallel conditional variants are kept, and table layout and the captions of schedules and repealed sections are standardized. The correction notes pinned to §§68א and 81א are not part of the text.
- [SH2692](https://olaw.org.il/laws/law-2692.pdf) p175, amendment 55 §6, rendered. §81א1(c)(1) restores the word משנה, which the mirror omits.
- SH3572 §107 has no accelerated exception under §138. The schedule alternatives turn on 28 July 2028. [SH3583](https://olaw.org.il/laws/law-3583.pdf) p8 §§1–2, published 20 December 2026, repeals the amending Act retroactively from its publication.

The two editions differ in one rule. In the July edition a cable or satellite licensee is an address source under the third schedule only before 28 July 2028. In the December edition it stays one.

## How to supply records

The law is cut into 19 parts. Each part loads only the rules it needs from the others, and each has a record in both editions.

- **People and files.** Record the judgment, who won and who owes under it, whether it was given in the debtor's presence, the file opened on it, and each service of the warning with its method. The rules work out who is creditor and debtor, and whether service was full.
- **Office holders.** Record appointments and endings. An act by a registrar counts only if the person held office that day. Officials approved to decide applications under §4א are recognized in the office part and are not carried into later parts.
- **Money.** Supply balances and totals for the day asked about. A threshold does not fire when the amount is missing, so `חסרה_יתרת_חוב` shows a missing balance. Without it a "no" may only mean "no figure".
- **Evaluations.** Reasonableness, ability to pay, necessity and good faith are open findings. If nobody states them, the answer stays open.
- **Dates.** "After N days" means strictly more than N days. Periods of 24 and 48 hours are counted in whole days. List every day that matters: §6(ב2) needs the thirtieth day after the judgment (`חסר_יום_חישוב` reports a gap), and §5ח needs the day a licence lapsed.
- **Supplied from outside.** Business days and vacation days, amounts fixed by regulation, minimum tariffs, interest rates and the shekel-interest floor, the commencement of amendment 43 and of the 1992 guarantee amendment, and the two alternative reductions in §69ב20.

## Reading by section

- **§§1–5ט, office.** A registrar who becomes a judge may finish a started hearing for three months. A first licence lasts to the end of the next year, a renewed one to the end of the year in which it was given. Approval by the system manager under §4א is required of employees, not of office managers.
- **§§6–7א3, service.** Service by registered mail starts the warning period. Measures against the person need full service. A complete application for a payment order ends the duty to apply.
- **§§7ב–7ב4, data.** An order without a waiver needs evasion, 45 days from full service and more than seven days from the special notice. The detailed bank and card data also need an earlier spending order and recorded reasons. The creditor may learn of an asset but not of the source.
- **§§8–20, costs.** Priority of proceedings, fees, exit orders, search and payment claims. The exit threshold is 50,000 to issue and below 40,000 to cancel on request.
- **§§20א–20י, short track.** Opening and ending conditions, and what follows when the creditor is silent for thirty days.
- **§§21–32, goods.** The home and business routes are separate. Exemptions are checked item by item. The value limits of the regulations are open findings.
- **§§33–52, land and third parties.** A home is protected until housing is secured and a hearing was held on complete notice.
- **§§53–66, relief.** Receivers, eviction, seizure and performance in kind. An eviction may take place within fourteen days after the warning period, or in an extension of up to fourteen days.
- **§§66א–66ז, limits and registry.** Notice, start, expiry and renewed registration without another notice.
- **§§67–69ב20, payments and recognition.** Ability examination, payment orders, and recognition after consecutive payments.
- **§§69ג–69י19, discharge.** Limited-means declarations, and discharge applications filed while the chapter was in force.
- **§§69יא–74כ, warrants and arrest.** Inquiry, bringing in, imprisonment, notice, release, cumulative arrest and police powers. An order runs ninety days from transfer to the police.
- **§§74א–74טו1, combination.** Maintenance and non-monetary files stay outside.
- **§§75–78א, receipts and estates.** A receipt is applied to costs, fees and then the debt. The debt comes first when the judgment bears higher interest.
- **§§78ב–80, traders and appeals.** Freezing, closing after 21 days and applications to exclude a file. Appeals lie as of right only from the listed decisions, and always in family matters.
- **§§81–88 and schedules, process.** Documents executed as judgments, sum-certain claims, home mortgages, offences and older law. Repealed and expired provisions appear as rules saying they have no effect.

Clauses that delegate power are represented as conditions on the regulation. The content of regulations is outside this title. Forms, committee procedure and the parallel wording variants are represented more thinly than the operative rules.

## Several parties in one file

Both editions allow more than one debtor on a judgment. The earlier draft let a filing concerning Dan support a decision against Gal. It also allowed approval before either party applied and let a decision on one application end both debtors' interim payments. For older records, identify the parties from the evidence before filling these fields.

- **§§43 and 50(d).** Record issuance, file, debtor and holder for each attachment. `allocation.facts` counts two distinct orders issued by serving registrars for the same debtor. The requester can be that debtor, a holder named in either order or a creditor in either attached file at the time of the request. Another creditor of the same debtor cannot qualify through an unrelated file.
- **§49א(a).** Give each third-party attachment application a distinct proceeding identifier. Use it in `ביקש_הליך` for the applicant and filing date, in `הליך_בעניין` for the file and debtor and in `בקשת_עיקול_אצל_צד_שלישי` for the holder named in the application. The third argument of `חובת_תשלום_לצד_שלישי` is now that application identifier. An order alone cannot identify who applied. Supply the regulatory eligibility finding for each holder. The draft asks whether filing creates a duty, with no calculation of amount or collection date. In `attachment-fees.facts` Noa owes Carmel before any order there. Only Yael owes Galil, even though Bar requested a different proceeding in the same file. Noa's filing at Negev gives no duty without an eligibility finding for Negev.
- **§67(a1), (b), (b1) and (d).** Keep `נקבע_מועד_חקירה_אחר` for a different deadline in the warning. Earlier attendance within that period counts. For an actual summons, supply the file, debtor and required appearance date in `נקבעה_חקירת_יכולת_מחייבת`. A creditor's request alone does not establish a summons. Record every appearance in `התייצב_לחקירת_יכולת`. Attendance on the appointed day counts directly, assuming one examination per debtor and file that day. For a late appearance also give the debtor, file, scheduled date and actual date in `התייצבות_מאוחרת_לאותו_זימון`. In `exams.facts` Dan appears early under the warning. Missing March 10 counts from March 11. Attending a different examination on March 17 leaves the first absence outstanding. Only the linked March 18 appearance clears it. This extends the draft's late appearance reading in question 5 to the specific summons.
- **§§68 and 69(a).** Add the debtor whose means are described after the file in `הוגש_תצהיר`. The filing kind still identifies the source. `affidavits.facts` separates a debtor's own filing, the creditor's affidavit, a questionnaire answer and the deadline for answering. The written agreement route to ordinary instalments also follows the named parties.
- **§69ב1(g)–(h).** Give each written agreement a separate name, file, creditor, debtor and date. Record free and informed consent for that agreement. Give each application a separate name, applicant, agreement and date. Attach the decision to that application. Use one agreement entry per party pair and distinct identifiers throughout. In `agreements.facts`, either signatory can apply. Missing consent leaves approval open without suspending interim payments. At day precision the registrar can still approve on the decision day and interim payments end that day. The permission asks whether a route is available for this debtor. It does not identify which proposal was approved.
- **§§69ב9–69ב10, 69ב13–69ב14.** Give each cancellation application a distinct name. In `ביקש_ביטול_הכרה` supply its name, the party applying, file, debtor, recognition date, alleged ground and filing date. Use `אי_קיום_תנאי_ההכרה` for a challenge to original eligibility before the registrar and `פיגור_לאחר_ההכרה` for later missed payments before the office manager. Record the party on whose behalf an application was filed. Assume complete filings with the required supporting papers. For a §69ב10 ruling supply the application name, registrar and decision date in `הוחלט_בבקשת_ביטול`. Record any actual cancellation separately. The earlier file and debtor fields alone cannot identify which application was decided. In `grounds.facts` a registrar can cancel an erroneous recognition for initial ineligibility only once the creditor challenges that ground.
- **When recognition takes effect.** Use one recognition per debtor and file and a common dispatch date for all creditors. The thirty days run from dispatch to the creditor. Only a challenge to original eligibility by a creditor on the filing day delays commencement. In `challenges.facts` Gal files before dispatch and Tal files after day 30 but before Gal's challenge is decided. Recognition takes effect when the registrar rejects Tal's remaining challenge. In `standing.facts` neither the outsider's filing nor the creditor's arrears allegation delays commencement. A later challenge alone cannot suspend recognition. Include each filing and decision date and the query date. Day 30 need not appear separately.
- **§§69י11 and 69י13(a).** Record one opening per debtor. Give `נדחה_מועד_לנושה` the deciding registrar, creditor, debtor, decision date and extended deadline, in that order. Older entries need the decision date from the file. Assume a creditor request and any required recorded reasons. In `extension.facts` Tamar takes office after opening and leaves before filing. Her extension counts through June 10 for Dan. Missing special circumstances leave Gal's deadline open. In `tax-extension.facts` the decision after resignation cannot extend Gal's deadline. Assess timeliness on the filing day. Whether a later decision can validate an earlier filing remains unresolved.
- **§§69יב, 70 and 74.** In `ביקש_הבאה_או_מאסר`, put the target debtor after the file and before the order kind. `targets.facts` switches the target between production and private maintenance imprisonment. `institute.facts` checks both the target and the identity of the registrar who examined ability under §70(a). The fee question still concerns the applicant, file and day.
- **§69יג.** Supply the registrar before the date in `התייצב_לבירור_לפני` and `הובא_לפני_רשם_מסוים`. The former three-argument facts are now derived for questions about whether the debtor appeared. `presiding.facts` distinguishes the registrar hearing the debtor from a second serving registrar, even where the latter issued the production order. Appearance under an imprisonment order alone does not establish this route.

The draft still classifies maintenance collection at file level. How to separate Institute and private claims in a mixed file remains open. For §§69י11–13 it also remains unclear whether a second timely objection by the same creditor requires an independent decision. The rejection check still matches the creditor and debtor without an objection identifier.

## Questions for review

1. **§74(ב) with §§70 and 71(ב).** A maintenance debt is collected by the National Insurance Institute. §74(ב) says §§69ג–69יג and 70 do not apply to a debt arising from a maintenance judgment, yet §70 is only about maintenance collected by the Institute, and §71(ב) contemplates a bringing-in order for maintenance. The draft reads §74 as covering creditors other than the Institute, so an inquiry can be ordered in the Institute's file and not in a private one. See `warrants.facts`.
2. **§3(ד) with §3ב1.** A registrar is appointed a judge in the middle of a hearing. §3(ד) lists the only ways the office ends and does not mention this appointment, while §3ב1 assumes it. The draft treats the appointment as an ending and allows three months. See `office.facts`.
3. **§5ח.** A licence is suspended and then restored. The section voids every assignment at the moment of suspension. The draft does not revive it, so a new assignment is needed. See `agents.facts`.
4. **§7א2.** The debts total exactly 150,000. Paragraph (1) covers a total that does not exceed that sum and paragraph (2) a total of at least that sum. The draft applies both. See `service.facts`.
5. **§67(ד) with §7ב.** A debtor misses the 21-day examination and appears later. The draft ends the presumption of evasion on the day the debtor appears, and lets a registrar's contrary finding displace it. See `payments.facts` for the later appearance and `data.facts` for the contrary finding.

6. **§81א(ג1) with §7(ה).** A cheque or note is filed and the warning is served. The objection period is thirty days, while §7(ה) waits only for the period named in the warning, and only §81א1(ה)(2) on sum-certain claims displaces §7(ה) in terms. The draft waits thirty days for a note as well, but lets the registrar permit an earlier step. See `claims.facts`.
7. **§69ב10(c).** The draft reads “before” against actual commencement, including any delay caused by another challenge. On a possible commencement day it counts filings from earlier days and decisions through that day. A filing on the recognition date is assumed to follow recognition. Same-day ordering, notices dispatched on different dates to different creditors and the effect of incomplete submissions need review.

## Second reading

A second same-provider model read the law beside the rules without the engine and reported 19 mismatches. All 19 are repaired in both editions, each with a regression situation (§§7, 7א, 21, 22, 44, 45, 66ד–66ז, 69–69ב1, 69יב, 70, 73, 74, 74יז, 81א–81ב1), and none remains open. No lawyer reviewed it.

## Checks

Run `tools/test.py --draft il2000249`, `tools/check_draft_reader.py il2000249` and `tools/audit_measurements.py il2000249`. The reader cites all 272 sections in both editions. The audit lists no flags. The records test selected contrasts in every part, not every clause.
