# Traffic Ordinance, first pass

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Text: [Hebrew Wikisource register pinned on 19 December 2026](https://he.wikisource.org/w/index.php?oldid=3099039), CC BY-SA 4.0. The original instrument is [New Version issue 7, p. 173](https://fs.knesset.gov.il/4/law/4_lsr_vn_525696.PDF), 1 August 1961, with a [secondary link](https://fs.knesset.gov.il/4/SecondaryLaw/4_scl_ei_546696.pdf). Its history before that date is still to be reconstructed.
* July edition: [SH 3572](https://olaw.org.il/laws/law-3572.pdf) p. 1034 §134 and pp. 1035–38 §§138–149 ([Knesset copy](https://fs.knesset.gov.il/25/law/25_lsr_14308264.pdf)), passed 16 July and published 28 July 2026. Section 134 falls under the general two-year commencement, so it starts on 28 July 2028. It adds a second recipient in §84(ב) and shortens the title of the communications law cited in §16ד.
* December edition: [SH 3583](https://olaw.org.il/laws/law-3583.pdf) p. 8 §§1–2, published 20 December 2026, repeals that amendment from 28 July 2026. Acts and reliance in between need separate review.
* Corrections to the pinned text, checked in rendered print: the opening of §77ד(ב)(1) was restored from [SH 2135 p. 213](https://olaw.org.il/laws/law-2135.pdf) and its ending from [SH 3278 p. 1346 §39(23)](https://olaw.org.il/laws/law-3278.pdf). Both negatives and the word “or” in §57(ב) are confirmed by [SH 367 p. 64 §4](https://olaw.org.il/laws/law-0367.pdf).
* Table rows and schedule numbers are transcribed as paragraphs. The two printed versions of §69א share one key and depend on regulations having started.

## How to supply records

Dates are eight digits. A state (an office, a licence deposit, an inspector's appointment) has its own name, a first day, and an end day on which it no longer holds. The last valid day of a licence or permit is still valid. A journey has a driver, a vehicle and a day. A ban, a conviction, an act, a sample, a parked vehicle and a regulation each have a name, so several can stand side by side.

The regulations, orders and gazette notices made under the Ordinance are not modelled. Their values are supplied, for example the alcohol limit, the fine rate and the national parking price. Classifications that belong to other laws are supplied too.

A missing record normally means “did not happen”. Matters of judgment or proof (reasonable suspicion, special circumstances, proof that a vehicle was taken without consent) stay open until answered.

The rules are divided into 33 parts, each with its own record. Start with `driving.facts`, `bans.facts` and `sentence.facts`. `second-recipient.facts` runs only on the July edition.

## Reading by section

* **1–12ד, driving and new drivers.** Licence, age, class, exemptions and bans are separate reasons, and an exemption removes only the reason it speaks about. Accompaniment ends by calendar months. An extension after a conviction runs from the latest of the three dates in §12א(ד).
* **13–16, taxis, service lines, school transport.** Application, consent, decision and operation are separate steps, each with the office holder of that day.
* **16א–16לג and schedules 13 and 14, autonomous vehicles.** The permit has a holder, a vehicle and a term. The cap is 500 unless an order replaced it. Schedule 14 applies until valid regulations replace it.
* **25–34, trial and evidence.** The owner presumption passes from owner to holder to the next holder. Camera powers of a local authority depend on its council's approval.
* **35–46ב, sentence and bans before judgment.** Minimum bans are listed by ground. Earlier convictions are counted by judgment day and offence day.
* **47–61א1, police and licensing authority.** The officer's duty of ninety days in a fatal accident excludes the optional thirty and sixty. Each ban ends by its own route.
* **57א–57ז, bans on vehicle use.** The longer period needs an earlier notice or order for the same vehicle within three years.
* **61ב–69ג and schedules, offences and equipment.** Refusing a sample counts as drunkenness only where the sample could be demanded.
* **70–72, 77 and parking.** Clamping needs one of the four places in §70א(ח). Towing does not. The security entry rule in §70ב3 follows the printed alternatives.
* **71–71ח, public transport information.** Duties are listed by who owes them. Non-renewal is available unless the operator did all it could.
* **71A2(b), registration lists for special vehicles.** The original two-argument question still asks about the first filing. The separate update question asks whether any periodic update remains outstanding for that operator on that day. Keep the existing operator and delivery inputs. Use one continuous period of operation per record. List all deliveries of a complete registration list current on its delivery day to the licensing authority. List all possible update occasions in the order operator, date the list must cover, possible due date. The finding for that triple is open. The words “from time to time” leave timing to outside assessment. A fleet change alone sets no deadline.
  [List updates](list-updates.facts) contrasts two operators after both first filed on January 2. A complete filing on January 5 covers the January 3 and 4 changes before the January 6 assessment. The other operator still owes an update until January 7. A later assessment can leave another update open. Same-day filings cover the day's changes. A stale or partial list does not count. The earlier draft could express only the first filing. The [lane permission](bus.facts) under (a) remains independent.
* **77א–77ה, air pollution plans.** Silence for sixty days counts as a recommendation to approve. A by-law or traffic order cannot last longer than its plan.
* **78א–84.** Accident data has a clock for each group of details. Item 1 and item 6 of schedule 5 are deleted. The added licence fee follows the printed amounts by payment day. In both editions the change of a cited title leaves the control test in §16ד as it was.
* **Powers to make regulations.** One table gives the maker and the required steps by subject. A regulation is valid when the maker held office that day and every step came no later. Sections 23, 24, 31–33 and 78 are repealed and give no authority.

Not modelled in detail: the content of regulations, the technical annexes behind schedule 14, the individual data fields in schedules 5 and 6, and the joint plans of neighbouring authorities in §77א(יד).

## Questions for review

1. **§57(ב), lapse of a dangerous-driver ban.** The printed sentence ends the ban after thirty days if no approval was requested, “or if it was not cancelled by the judge before then”. Shai is banned on 10 January and approval is requested on 9 February. Read literally, the ban still lapses, because no judge cancelled it. The draft keeps it alive because the request was in time, and §59 suspends it after sixty days without a decision. See `bans-dangerous.facts`.
2. **§50(א), three months without a charge.** After three months the ban “shall be cancelled”. After six months without judgment §50(ב) says it “is void”. Or's ban of 10 January is still without a charge on 30 April, and nobody has cancelled it. The draft says there is a duty to cancel, and the ban still binds Or until someone does. The other reading ends it by itself at three months. See `bans-officer.facts`.
3. **§64ב(א), definition of drunk, (3) and (3א).** The presumption that the concentration existed during the three hours before the sample is written only in (3), the general limit. Dan, a new driver, gives a breath sample of 60 three hours after driving. The draft applies the presumption to the lower limit in (3א) too, and finds Dan drunk. The other reading needs separate proof of the level while driving. See `drunk.facts`.
4. **§70ב(ג2), parking price gap of 30%.** The law does not say 30% of which price. Residents pay 10 shekels and others 13.50. Measured from the resident price the gap is 35% and forbidden, as the draft says. Measured from the higher price it is about 26% and allowed. See `parking-price.facts`.
5. **§12א(ד), new driver after a conviction.** The two added years apply “provided that” the driver passed the tests set by the Minister. Ela was convicted and passed them, so the draft adds two years. For a driver who failed or never took the tests, the literal wording adds nothing, which rewards failure. The draft follows the wording. The other reading treats passing as a condition for leaving the status. See `novice-conviction.facts`.
