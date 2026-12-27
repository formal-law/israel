# Customs Tariff and Exemptions Ordinance 1937

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

- [MKH 2197](https://olaw.org.il/meches/meches-2197.pdf), cover and [p. 74](https://olaw.org.il/meches/meches-2197.pdf#page=2), published 20 August 2026: temporary order 7, in force from the next day to 30 June 2028. All three changes in heading 88.02 and Israeli note 1(ה) were checked in print.
- [MKH 1806 pp. 41](https://olaw.org.il/meches/meches-1806.pdf#page=11)–[42](https://olaw.org.il/meches/meches-1806.pdf#page=12): columns א–ג of the 2017 order replace the ordinance schedule. Purchase tax columns are not part of it.
- Ordinance body through VAT amendment 6, [SH 1195](https://olaw.org.il/laws/law-1195.pdf) pp. 264, 275–277 ([official scan](https://fs.knesset.gov.il/11/law/11_lsr_206526.TIF)). Text from the [pinned mirror](https://he.wikisource.org/w/index.php?oldid=2999096), CC BY-SA 4.0.
- Tax Authority tariff printed 18 December 2026: [framework order](https://shaarolami-query.customs.mof.gov.il/CustomspilotWeb/he/CustomsBook/Home/DownloadFileWithName?fileName=FrameOrder.pdf#page=5), [Part XVII](https://shaarolami-query.customs.mof.gov.il/CustomspilotWeb/he/CustomsBook/Home/DownloadFileWithName?fileName=XVII.pdf) and the sibling files for the other parts and the exemption codes. The rendered pages of the notes were compared with the text. The Gazette controls in a conflict.
- Schedule identification only: [KT 4918 pp. 717–718](https://olaw.org.il/takanot/takanot-4918.pdf), [KT 4972 p. 1498](https://olaw.org.il/takanot/takanot-4972.pdf#page=14).
- **Gaps.** The [1937 tariff](https://fs.knesset.gov.il/0/law/0_lsr_561170.pdf#page=3), the 1986 tariff and the amendments of 1938, 1939, 1948 and 1965 are not reconstructed. No later change to columns א–ג was found up to 19 December 2026.

The text is the snapshot of **19 December 2026**: 22 parts, 98 chapters, 13,052 rows. All printed rows were compared with the rate tables. None is missing or added. Of 183 distinct rates, 169 formulas were also computed and 14 read by eye. The 328 conditional marks agree.

## How to supply records

- **Slices.** The title is divided into 99 assemblies. Start a record with `# slice il2000972.slices.json PART` and keep it small. About 22 goods and 14 dates reach the limit in `ex03`.
- **Codes.** An item is its ten digits without check digit. For a special exemption code add 10,000,000,000. Neither order nor size gives a code priority. Rate numbers 1–183 follow the sorted printed expressions. 102 is an express exemption. An empty cell never means exemption.
- **Lots.** One lot is one homogeneous assessment. Revaluation or another declaration needs another lot.
- **Closed registers.** Acts, dates and measurements are closed: what is not listed did not happen or was not measured. Each measurement belongs to its item (and metal, year or person where the text distinguishes them) and has at most one value. An absent number means the test is not met. For an item not yet measured write `משתנה input(item,candidate) = key`, or use the open input `…_ללא_מדידה` where one exists.
- **Open findings.** Evaluations, rights under other laws and classification terms are open.
- **Rounding.** Round fractions up to the unit in the input's name for "more than" and "at most", down for "at least" and "less than".
- **Complete lists.** Enter all competing materials, ingredients or headings with weights, and deny headings that do not describe the item. For an alloy enter the whole assay, with 0 for an absent element.
- **Numbers.** Each numeric type needs a member. Totals the rules compute must be listed, for example 1730 for motorcycle credits of 600 and 1130.
- **Offices** are recorded with the day. "In advance" means before the day of import.
- **Amounts.** Choose one denominator D that clears every fraction. Value, quantities and referenced duty are numerators over D. The result is in units of 1/(10,000 D) NIS.
- **Metals in chapter 71:** 1 platinum, 2 iridium, 3 osmium, 4 palladium, 5 rhodium, 6 ruthenium, 7 gold, 8 silver.
- **Chemicals in chapter 38:** 1–36 follow the printed list of subheading note 1 and 37–48 that of note 2. 49–57 are the substances that only note 3 names, in its order.

## Reading by section

**Ordinance.** §§2, 3(ב), 5: a direction, or an order changing the schedule, counts only if its giver was minister on the day it was issued. Treaty accession cures only a departure made for that treaty. §3(א): before 19 December 2026 the rate of the edition then in force is entered. From that day it is read from the tables. §6: transport between Israel and the area is no import, from 16 February 1979 or, for the two deferred classes, from 1 October 1986. §§7, 8 are repealed. §9 preserves an exemption a charity already had.

**Framework order.** It is external to the ordinance. Titles classify nothing. Terms, notes, specificity, essential character and likeness are findings, compared one level at a time among siblings. Chapters 98–99 win unless both rates in 1–97 are lower. A correction is in time within three calendar months of release, or within six with a special extension, and needs continuous proof. Use must start within twelve months unless the item or the director says otherwise. A breach brings the duty of the ordinary item. The markers (JOR) in chapter 88 create no preference.

**Calculation and `entry`.** Only a hypothetical selected rate is priced. Valuation and rounding are external. `entry` joins one import, classification, conditions and amount. It loads the first rate group only, through the two-line `entryIndex.law`, which must stay that size. Preference and other regimes block a net amount until denied.

**Chapters 1–60**
- 16.2: the leading ingredient is compared with each listed one. 22: strength is that at 20°.
- 27, 29, 34, 38, Israeli notes on substitute fuel: one approval act with giver, day, plant, tax year, conditions and the chapters it covers. All four chapters read the same register of director, approvals and yearly fuel. The purpose must be incidental to production and not energy.
- 29 (among headings only), 39.4, 48.7 and XI.2: at equality the last heading takes the goods.
- 39 Israeli 3: a cellular vessel is disposable at any thickness. The director-general's approval is tested on its day.
- 40.5: the materials in (ב) matter only when the rubber has lost its character as a raw material.

**Chapters 61–97**
- 71 Israeli 1: the office is tested on the day of the certificate, which must not be later than release.
- 72.1(ט) limits continuous casting to primary hot rolling too. 72.1(יא): a non-rectangular outline needs no minimum size. 74 sub-heading 1(ב): zinc may equal tin when tin is at least 3%.
- 84.7, 84.9, 85.4 and their sub-headings read dimensions, weight, speed and dose from the item.
- 87.5(ד): one table of credits and one sum, capped at half the tax. Group ב follows from rule 4. The exact luxury percentage is found only when it is whole.
- 88 Israeli 1(ה): the approval of the aircraft must precede import, and the approval of the facility concerns the facility tested.

**Exemption codes**
- Classification is tested on the day of import and does not change later. A later breach is `פטמN_תנאי_הופר(ט,ת)`, the state on day ת.
- 007 (`ex03`): an entry carries visa, day, border and time abroad. Statuses are derived and quantities summed per entry. `פטמ3_שאר_כללי_פרט_7_מתקיימים` is one open finding for the remaining rules.
- The notes to item 7 (`cn26`) derive the same statuses from their own inputs. The two are not joined, because `entry` and `special` do not load `cn26`. A record for one part does not serve the other.
- 822: the item (`ex09`) and its note (`cn27`) read the same vehicle, registration, engine and end of taxi use. The two amounts compared in the item are still entered separately from the note's calculation.
- 98.04: entitlement under item 7 is an open finding, not joined to `ex03`.
- External: agreements (006), Petroleum law (008–018), excise order (415, 416), qualifying countries (group 4), purchase tax exemptions.

**Doubtful print and smaller choices**
- 15 sub-heading 2 prints "2%" and "less than 2%". The draft requires less (`cn03`). 8.3: rehydrated or preserved dried fruit must always keep its character (`cn02`).
- XI sub-heading 1(ב)(1) says "if the context otherwise requires", the parallel fabric rule "unless". 72.1(יג) does not exclude the bars of (יב), so a round bar also meets the words for a profile. The draft follows the print in both.
- 39 Israeli 3: the exception names (א) and (ב), while foam is in (ג). The draft lets the approval of a reusable foam cup remove it. 97.2: mass production excludes every listed form of mosaic.
- 87.4 group ה: a private motor home pays 60%, since the rate names the rental term only in part. 007 rule 1(י)(6) breaks off after שהוא, and the draft creates no such immigrant.
- 601: beekeeping equipment must be classified inside 44.21 or 84.36 (`ex07`). 660: the note on goods used to make an exempt product does not bind a finished newspaper (`ex07`).
- 831.3 prints "1000", read as 100000. A new electric taxi goes only to 994.123. A second competitive vehicle without approval falls to 831.9.

**Audits.** No measurement flags. The number audit lists 31275, 18450 and 1590 in chapter 48. Each is a printed table value times the width of its weight interval: 75 × 417, 15 × 1,230 and 15 × 106.

## Questions for review

1. **27, 29, 34, 38 Israeli notes.** A plant has 1,000 tonnes of approved fuel, an incidental use of 60 under chapter 27, and asks for 41 more under chapter 38. Is the tenth measured per approval, per chapter or over the plant's year? The draft adds up the year across chapters, so this approval fails at 101. Records: `cross-fuel`, `cn06`.
2. **007 rule 1(ה).** Someone aged 18 brings 2,001 ml of wine. Is all of it taxed, or only the excess? The draft exempts none. Record: first situation of `ex03`.
3. **007 rows 4020 and 4030.** A resident returns after exactly two years. One row says less than two years, the other more. The draft applies neither. Record: `ex03`, shirt ב.
4. **98.04.** A traveller has the item 7 exemption from customs but none from purchase tax. Must both be missing, or is it enough that they are not held together? The draft requires both to be missing. Record: `ex12`, game ד.
5. **Rate of 8.40%, at least 1.84 ₪ per kg and at most 71.40%.** For cheap heavy goods the floor exceeds the cap. Which prevails? The draft gives no amount and reports a conflict. Record: `calcBoth` in the units.
