# Food law

First approximation. Language models wrote the rules, the records and these notes. No lawyer has checked them. The records test the
draft against readings by the same authors, so passing tests do not show that a reading is right. Two authors divided the law. Each part is tested
with extracts of the definitions it needs from the others.

## Supplying records

### Parts fd01–fd09 (§§1–176) and the date, plant and import records

`fdCal` holds the calendar and the list `ימים`. An assembly that counts days loads it first.
Acts, applications, decisions, certificates and hearings are complete lists: what is not listed did not happen. Evaluations (danger, suitability, compliance) stay open.
Supply the last day of each working-day period (`תום_ימי_עבודה`) as evidence.
One identifier (`תיקמזון`) stands for one approval, application, order or certificate. Offices are tested on the day of the act.
Each part has its own inputs. The joint parts connect the date rule to food, the licence to the safety approval, and the import to the registrar and the release.

### Parts fd10–fd19 and fines

Every event has its own date. Notices, payments, decisions and orders are complete lists, and evaluations (danger, suitability, breach of an outside regulation) stay open.
One `תיקמזון` is one act, notice, application or order. In `fdFine` the act and the sanction file share one identifier.
For §285 in `fd14` and `fdFine`, supply `תזונהנ_הוטל_עיצום_לפי_חוק_אחר` with the offender, the same act and the
day the other law's monetary penalty was imposed. The former two fields alone cannot distinguish a penalty
before notice from one after demand. Recover the date from the evidence. Omission means no other penalty.
For §270(a), use `תזונהנ_החלטה_אחרי_שקילת_הטענות` for the former `תזונהנ_החלטה_כדין` check on the official and
consideration of arguments. Use `תזונהנ_החלטה_להטיל_כדין` with offender, act and decision day to test imposition
after timely argument. A decision against imposition still requires the written reply.
Declared item numbers: `fd12` uses 100+n for §256(א) and 200+n for §256(ב). `fd13` uses 100+n for §261 and 200+n for §262, and lettered items add 1000 to 5000. `fd19` uses 1–40 for schedule 2B.
Measures are in tenths where the comments say so: symbol sizes, figures, sugars, acidity.
List every food category a product belongs to. A category that is not listed is taken as absent.

## Reading by section

### Parts fd01–fd09 (§§1–176) and the date, plant and import records

- General commencement is 30 September 2016. §§41(א), 52 and 130א apply from 1 August 2026, and §41(ב) from 1 November 2024. Chapter ח׳ and §136(ב) apply from 1 March 2020, and §195(א) two years later.
- §12: the last day itself is lawful.
- §§28(ו), 63(ג), 113(ב): a complete renewal application in time keeps the approval alive through the day of decision.
- §67 as amended covers applications from 4 August 2024, and those pending then if filed from 1 May 2023.
- §§69–71, 163, 168: suspensions and orders end at the statutory maximum even if the order names a later day.
- §96: the test duty is per batch, in the wording in force since 4 August 2024.
- §132: all five conditions are cumulative.
- §190: equal weights fall under neither paragraph.
- §§184, 211: hours are supplied as measured numbers.
- §§46, 48 and 160 are repealed.
- Outside: the content of regulations, European instruments, customs law and the Animal Diseases Ordinance. The wording of §§22 and 52 before 1 August 2026 is not available, so its lists are inputs.

### Parts fd10–fd19 and fines

- §§268–270, 273–276, 285. The draft checks for another penalty when the notice is served and again at
  imposition. An intervening penalty leaves the notice valid but prevents a second penalty. After argument, the
  draft uses the decision day and requires timely argument by that day. Without argument, conversion occurs at
  the end of the last permitted day including any extension. The day of notice sets the amount only if the
  notice converts. A later penalty bars another imposition but leaves collection of the first intact. Section
  285 gives no cancellation or refund procedure. The draft does not decide the effect of the second penalty
  under the other law.
- §319: general commencement 30 September 2016, alcoholic drinks 28 February 2019. The postponements made are already in these dates.
- §320: transition from 1 March 2016 to 29 February 2020.
- §321א: 1 January 2025 to 31 August 2029. The determining date is 1 January 2028 unless postponed.
- Schedule 2A: `fd17` decides from which day an item binds a supplier or seller, and `fd18` decides what the item excludes or changes. A seller is bound through its recorded supplier.
- The meat and fish exclusion runs to 1 November 2026. A later extension is an input.
- Schedule 2B items 1–10 are computed from levels, mixing and batches. Items 11–40 take the breach of the European instrument as an input, and items 12 and 40 also follow from the label rules in `fd18`. `fdFine` turns such a breach into a §262(1א) violation.
- Schedule 10 keeps the published 2026 sums, including 515 in item 2 and 336 in item 3, which do not match the update of the other sums.
- §303 only cites its subject. Its content is in the Veterinary Doctors Law, which is formalized separately.
- §318 has two paragraphs numbered (ז). §§22 and 52 are only in `fd03` and `fd04`.
- Outside: the text of the European instruments and of the local regulations.

## Questions for review

1. §26(א): is an institutional kitchen that serves 1,000 meals a day exempt? The draft reads "שלא" over both alternatives and denies the exemption. Record: `fd03-kitchens`.
2. §61: a declaration takes effect "בתום 60 ימים". The draft says day 61, and the other reading says day 60. Record: `fd04-declaration`.
3. §163(ב): extensions "שלא יעלו בסך הכול על שנה". The draft allows a year beyond the first six months. The other reading allows a year in all. The two differ from month 13. Record: `fd08-extension`.
4. §167(ג): does the 14-day wait also protect sensitive food condemned without a hearing under §167(ה)? The draft says yes. Record: `fd08-measures`.
5. §163(ג): an urgent order whose publication in the gazette is late. The draft lets it lapse after two working days and revive on publication. The other reading keeps it in force. Record: `fd08-danger`.
6. §245(1): the police say after three months that they do not object. The draft does not accept a late reply. Record: `fd11a`.
7. §256: a corporation pays double the individual's fine, and the aggravated fine is itself doubled. The draft reaches four times, the other reading twice. Record: `fd12d`.
8. §§227(2), 233: seven working days of silence. The draft gives silence the effect stated there, without a decision. Record: `fd10b`.
9. §§270(ד), 274: a notice that becomes a demand because no arguments came. The draft counts the 45 payment days from the end of the argument period. Record: `fd14a`.
10. §266: a foreign body (§264) is not doubled for danger, because §266 names only §§261 and 262. Record: `fd14b`.
11. §§270, 285. Does imposition occur at the express decision or on service of the demand? The draft gives
    priority to a decision on 15 January over another penalty on 16 January even when service follows on 17
    January. It counts another penalty on the same day as notice or decision as already imposed. The record has
    no order within a day. In the automatic route, a penalty on day 60 prevents conversion with a 15-day
    extension, but arrives after conversion with a 14-day extension. See [the decision](fd14-decision.facts) and
    [the automatic demand](fd14-priority.facts). These are model readings without legal review.

## Sources

[Official publication](https://fs.knesset.gov.il/25/law/25_lsr_4758414.pdf) · [Printed issue](https://olaw.org.il/laws/law-3276.pdf) · [Consolidation, revision 3107975](https://he.wikisource.org/w/index.php?oldid=3107975), Hebrew Wikisource contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The candidate matches the pinned source line by line on Hebrew letters, Latin letters and numbers after excluding amendment tags. The reading removes wiki formatting, bibliographic notices and signatures. It separates captions and bodies, restores table columns and retains dated qualifications.

Gazette pages checked: SH 3276, 4 August 2024, pp1220–1270, amendment 10 §§1–64, bill 2217171. The p1220 adoption note gives 25 July 2024, in the sitting that began the day before. Text extraction and rendered comparisons cover §§1–43 pp1220–1232 and §§44–45 pp1232–1263, including 44 paired definitions, 31 instrument headings and 40 violation rows. Reconstructed §§46–64 pp1263–1270 from the PDF after excluding duplicate text layers, note references and page furniture. Rendered pp1267, 1269 and 1270 confirm the marketer limitation, temporary exemptions and final application window. Both chapters are included, with §54 amending §109(b) of the 2021 Economic Plan and §§55–64 governing timing. Marginal captions are omitted in the message, and table tabs separate columns.

LawTypeID 6002, LawID 2002268, role 47466, series 6072 issue 36 p750, [19 August 1983](https://fs.knesset.gov.il/10/law/10_lsr_vn_525792.PDF) concerns the former Public Health (Food) Ordinance [New Version]. The 2015 Economic Plan replaced its name and contents. This reading leaves the separate 1983 edition, intervening historical publications and subordinate changes open for individual reconstruction.

Gazette pages checked: [SH 2510, 30 November 2015, pp173–194](https://olaw.org.il/laws/law-2510.pdf#page=137). Restored §§293–309 including §303's fifty embedded sections and three schedules from the [Knesset publication](https://fs.knesset.gov.il/20/law/20_lsr_316718.pdf#page=137). Checked [SH 2664 p4](https://olaw.org.il/laws/law-2664.pdf#page=4), including correction §1(12) to §295(2). The embedded schedules remain within §303. The twenty principal schedules use reader keys a1 through a20 in printed order. Schedule a2 retains both symbol image references and written specifications. Artwork is in the linked consolidation. In a17 the first manufacturing fee band's damaged parentheses are restored around 738 and 369. Amounts marked 2026 come from the pinned source.

The original §62 processed meat and imported fish period ended 31 July 2026. [KT 12517 p2594 §§1–2](https://olaw.org.il/takanot/takanot-12517.pdf#page=2), published 31 August 2026, supplies temporary paragraph (4) effective 1 August through 1 November 2026. Schedule a4 retains the second period. Any extension under Basic Law Knesset §38 is a separate dated fact. The §319 postponements in the pinned source put general commencement on 30 September 2016 and intoxicating beverages on 28 February 2019.

Common populations distinguish party, product, shipment, batch, site and file. Repeated roles use the same legal person. Dated observations, notices and authorizations must match relevant parties, items and transactions. Each chapter is a separate hypothetical scenario. Joint records preserve the relevant domains and facts. External regulatory evidence and professional findings are supplied independently.
