# Bankruptcy Ordinance [New Version], 1980

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

- [Mirror](https://he.wikisource.org/w/index.php?oldid=2981523), CC BY-SA 4.0. [Official gazette](https://fs.knesset.gov.il/20/law/20_lsr_491934.pdf) https://olaw.org.il/laws/law-2708.pdf
- Gazette pages checked earlier: SH 2708, cover, p. 310 adoption, pp. 393 and 417, §§358, 373 and 375, rendered and checked with the existing §373 transcript. Adopted 2018-03-05, published 2018-03-15.
- Earlier publication gap (type, LawID, date): (6002, 2002294, '1980-09-09'). No earlier snapshot is reconstructed.
- Insolvency Act §358 repeals the Ordinance except §97. §373 makes this effective on 15 September 2019, eighteen months after publication. §373(b) keeps the earlier law for bankruptcy proceedings pending on the eve of that day. §375(a) reads older references to a bankrupt as references to an individual with an order opening proceedings. The first and second schedules are repealed. The §86(7) schedule remains for saved cases.

## How to supply records

Each part in `il2000963.units` is one chapter, with the shared part `base`. A proceeding (`הליך`) belongs to one debtor. Record the petition with its filer and day. The receiving order, adjudication, discharge, their cancellation and any other end of the case are dated events. Closed registers must be complete up to the day asked about. `כונס_רשמי` lists who held the office on each day used. A demand, consent or certificate counts only if its author held the office on that day.

Evaluations stay open: reasonableness, good faith, intent, need, prospects. Amounts, values and percentages are closed with at most one value. A protected item or small estate without a recorded value uses a separate open finding. If a record uses a slice without the day numbers of the calendar, list the years in `סוג שנה`.

Updated amounts under §§78(1) and 241 are entered with their first day. Without an entry the printed amount applies: 87,564 (§7), 17,514 (§17), 35,128 (§19A) and 25,630 (§78).

### Demands and summonses under §§18C and 59–60

Give each item in each demand its own `דרישה` after the proceeding in `דרש_מידע`, `מסר_מידע`, `יסוד_סביר_שבידו_מידע` and `ביקש_צו_זימון`. Enter even same-day responses against every item covered. These replace combined demand and compliance facts for documents. For examination use `נדרש_להתייצב_לפי_18ג` and `התייצב_לפי_הדרישה`, assuming a valid §18C demand.

For §18C(b)(1) record reasonable grounds to believe the person holds the item or knows the information. The draft reads §59(a)(2) as requiring grounds for possession for a witness. Whether knowledge alone can suffice here needs review. Use the same finding for possession in both sections. Record a court direction to the receiver's representative during an examination for the specific demand it authorises.

In `ניתן_צו_זימון` enter the supporting demand and a fresh `צו_זימון` before the day. Identify each enforceable direction separately. Use its identifier for the deadline, summons, compliance and actual production of the person before the court.

Replace `הוראה_אחרת_בצו` and implicit appearances with exactly one `הורה_להתייצב_בצו` (order, destination) or `הורה_למסור_בצו` (order, item, destination) per identifier. Use `יעד_הכונס` for the receiver, `יעד_בית_המשפט` for the court and `יעד_אחר` for anyone else. Give the ordered item's demand key, or a fresh key for an unrequested item. The draft checks applications on the order day and compliance through the deadline. Ancillary terms, delays before issue and same-day sequencing remain outside this reading.

For §60(b)–(c), replace `ביקש_תשלום_או_מסירה` with `ביקש_צו_לתשלום_חוב` for payment and `ביקש_צו_למסירת_נכס` per asset, inserting it before the date. Enter both for joint motions. The draft ties each order to the remedy sought. In [Gil's case](payment-delivery.facts) requesting the truck alone previously enabled payment and both deliveries. Now only the truck qualifies.

## Reading by section

- **Saving.** The filing day decides whether the Ordinance applies. A case that ended before the repeal does not resume, but its discharge remains effective. Only §97 also reaches new cases, through the opening order.
- **§§2–19A.** Acts of bankruptcy, petition and order are separate. Seven days for a notice count from the day after service. A secured petitioner counts only the excess over the estimate, unless ready to waive. The receiver's certificate or the special case route opens a debtor's order.
- **§§20–32, 56–60A.** Stay, temporary order (45 days, one extension of 30), reports, examinations, arrest grounds and information orders. Duties last until performed to the holder of the office.
- **§§59–60.** In [Gil's case](summons.facts), delivering ledger one used to block a summons for ledger two. The court may now order production of ledger two even though Gil supplied ledger three on the day both were requested. A purported order on ledger three cannot support arrest. An appearance order requires a summons before nonappearance can justify arrest. Examination under oath requires that Gil was actually brought before the court under a valid order.
- **§59(a)–(b).** [Dan's missed examination](order-directions.facts) previously supported arrest for withholding a ledger nobody demanded. It supports only an order to appear before the receiver. A failed information demand can support appearance before the receiver or court, or delivery of that item to either. Gil's failure to deliver another item or to deliver to a third party cannot support arrest.
- **§§33–41, 52–55.** Votes are weighed by value and number among those present and voting. Exactly three quarters suffices. Later payments and sales survive cancellation.
- **§§61–70.** Late notice blocks the hearing. Each fact in §63(b) is separate, and time limits in (9) and (11) are computed. A discharge does not release guarantors or excepted debts.
- **§§71–90.** Provable debts, set-off, priority classes, a spouse's business loan that waits for creditors who gave value (§83), relation back, protected property and a second bankruptcy.
- **§§91–102.** Knowledge of the petition and knowledge of an act of bankruptcy are separate facts. Section 99 reads only the second, §100 only the first, §91 both. Incomplete execution, gifts within two and ten years, unregistered assignments right by right, preferences within three months, and protected dealings.
- **§§103–171.** Vesting follows the trustee in office. A committee's consent covers one act. Disclaimer ends 28 days after a written demand. Money held over ten days and above the limit has consequences.
- **§147(b).** Count fourteen days from a qualifying request still awaiting action. [Gil's June 1 request](meeting-deadline.facts) stays timely through June 15. Previously an unsupported or fulfilled May request made it overdue. A resolution alone starts no such clock. Support and deposits still attach to the requester and proceeding. A summons covers all pending requests there.
- **§§172–211.** Forum, leave to appeal, 45 days for appeals from the receiver, partners, small cases, deceased debtors and unclaimed money.
- **§193.** Record each partner pair once in either order. Assume one partnership per group. The first petition must precede every competing petition in a pending case with an active receiving order. In [three cases](partner-trustee.facts) Dan’s trustee Ruth carries over to Gal. The court’s exception for Noa is undated and affects only her case.
- **§193(1).** Record [known filing order](partner-day.facts) once, earlier case first. For [filings minutes apart](partner-strict.facts) use one unknown key and its complement for the opposite order. Exactly one of Ruth and Tamar must serve Gal. With [no timing evidence](partner-missing.facts) the draft allows Ruth alone, Tamar alone or neither. It excludes both together. The draft does not infer priority through a third filing.
- **§§20(a), 44, 193(2).** The [court’s receiving order](partner-receiver.facts) makes Gil receiver of Dan’s property. His appointment for Noa is required even before Dan’s adjudication makes him trustee. Once the court appoints Ruth as Dan’s trustee, the requirement follows her. Record actual appointments separately.
- **§§212–229.** The offences have the printed maximum terms and the three-year limit. The physical elements of each paragraph are one finding per act, since they restate the text. Status, period, mental element and defence are separate. In §216(5), (10), (12) and (15) fraud is part of the offence and is read from the mental element.
- **Repealed headings.** §§31, 110, 117, 121, 145, 146, 153, 161, 180, 203 and 233 have no operative text and are listed as repealed.
- **Left outside.** Forms, regulations, fees, index figures and rates, the tariff update formula, the bank named by the minister, and the general criminal and company law. Arithmetic of actual dividends and the split of a payment between principal and interest (§134(b)) are described but not computed. Court powers without conditions in the text (§§177, 181, 185–187, 190) are stated together for the court seised.

## Reading audit

A second model of the same provider read the law beside the rules without the engine and reported seven mismatches. All seven are repaired, in §§35, 83, 91, 93, 94, 99, 100, 216 and 224; the points it marked as arguable, chiefly in §§22, 37, 42, 51, 54, 55, 62, 64, 67, 78, 92, 100 and 219, remain open. No lawyer reviewed it.

## Questions for review

1. **§216.** The opening words punish acts done after adjudication or a receiving order, yet many paragraphs concern acts up to a year before the petition. Dan hid an asset exactly a year before the petition. The draft requires the later order for the person and applies the paragraph's own period to the act (`offences`).
2. **§35(g).** The table has no percentage for a proposal made from the fourth anniversary of the order until the fifth. The draft treats such a proposal as not covered unless the court set other rates (`composition-table`).
3. **§78(1).** Is 25,630 the ceiling for each worker or for all workers together? The draft applies it to each worker (`provable-debts`).
4. **§208.** An heir pays a debt in good faith after notice of the petition but before the administration order. The payment does not release the heir, although the act remains valid. The draft keeps the two results apart (`deceased-estate`).
5. **§96.** Does a gift fall by the day of adjudication, or by the earlier start of bankruptcy under §84? For a gift two years and a day before adjudication the results may differ. The draft uses the day of adjudication (`transactions`).
