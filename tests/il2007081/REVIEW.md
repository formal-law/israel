# Supervision of Financial Services (Regulated Financial Services) Law, 5776–2016

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

- Text: [official publication](https://fs.knesset.gov.il/25/law/25_lsr_14187324.pdf) and the [consolidation](https://he.wikisource.org/w/index.php?oldid=3085738) (CC BY-SA 4.0).
- Latest amendment: SH 3569, pp. 904, 910–913, §§7, 10–12 ([issue](https://olaw.org.il/laws/law-3569.pdf)), passed 17 July and published 22 July 2026. §49א and §72(ב)(29א) start on 22 March 2027, with a possible deferral of up to four months for a class.
- Amendment clauses restored from SH 2570 pp. 1129–1131, 1135 ([law](https://fs.knesset.gov.il/20/law/20_lsr_348251.pdf), [issue](https://olaw.org.il/laws/law-2570.pdf)), SH 2591 pp. 151–155 ([law](https://fs.knesset.gov.il/20/law/20_lsr_366409.pdf), [issue](https://olaw.org.il/laws/law-2591.pdf)) and SH 2601 p. 377 ([law](https://fs.knesset.gov.il/20/law/20_lsr_367942.pdf), [issue](https://olaw.org.il/laws/law-2601.pdf)).
- Credit brokerage: [SH 2655 pp. 1079–1080](https://fs.knesset.gov.il/20/law/20_lsr_390377.pdf). [SH 3046 pp. 348, 350](https://olaw.org.il/laws/law-3046.pdf) keeps נוספות in §11א and deletes the superseded §72(א)(1ב), unlike the mirror.
- Corrections: the Hebrew dates in §114(א) and (ב) were restored. מסודרים at the end of §113ה stays as printed. The second schedule is empty.
- Gaps: the amendments to other laws are recorded by their start dates and not replayed there. The later start in §114 uses KT 5778 p. 2068 as noted in the consolidation. The order and the postal designated date need separate review.

## How to supply records

- Record each event on its date, YYYYMMDD. A question looks only at events up to its own date. A state starts on its opening event and has ended on the day of its closing event.
- Record every corporation, association and bank. Anyone else is an individual.
- Amounts are nominal shekels. Index-linked amounts and thresholds set by the Minister must be entered as events or findings.
- Record credit, deposits and unused credit lines separately for each day asked about. If a balance is missing, a related open finding keeps the answer open.
- Take the end of each business-day period from the calendar and record it.
- The rules are split into 20 parts because the whole law exceeds the engine's limits. Each facts file names its part. Keep a record to about four people and eight dates.
- Opinions of the Supervisor, reasonableness, knowledge and court findings are open inputs.
- Under §56, record the last day of a suspension or of a limit on powers, and the day from which a transfer order was cancelled. Without an end the restriction continues.
- After a revocation, record each commitment to a client (`התחייב_ללקוח`) and the day it was met. Without an open commitment the former licensee is no longer held to a licensee's duties.

## Reading by section

- **§§1–10, 102:** offices, registers, directions and the advisory committee.
- **§§11–25, 25א–25כד:** regulated activities, exemptions, basic and extended licences, conditions, applications, suspension and revocation. §23 grounds are separate from the hearing.
- **§§24(א), 71:** one definition says who is still bound after a revocation, and duties that depend on the licence or its grade read it: capital, recorded calls, display, licence terms, extended-licence duties. Powers, exemptions, the register and revocation itself still need a licence in force. Under §115(א1) a business awaiting a decision needs at least the capital of a basic licensee.
- **§§26–40:** control permits, officers, capital, permitted activities of associations, trust accounts, reports and meeting records.
- **§§41–50ו:** misleading conduct, undue influence, tying, housing loans, minors, disclosure, contracts, recorded calls and credit brokerage. Each duty has its own performance event.
- **§§51–70:** complaints, defects, special supervisor, authorized manager, inspection and closure orders.
- **§§71–93:** each violation in §72 is its own item. The proceeding then gives the amount, the repeat and continuing additions, argument, demand, appeal, undertaking and publication.
- **§§94–104:** offences, fines, presumed breach by officers, secrecy, fees and reports to the Knesset.
- **§§105–127:** amendments to other laws, start dates, existing businesses and temporary closure powers.
- Repealed sections are listed as repealed and have no effect.

## Questions for review

1. **§12(ג).** A lender with a basic licence passes 25 million on 10 January and has not yet applied on 1 February. May it lend in the meantime, or only after it files? The draft tolerates the first thirty days, up to twice the threshold. `scale.facts`
2. **§§1, 23.** A licence is suspended for three weeks. Is the lender still a licensee for its duties to customers? The draft keeps the duties and forbids new business. `holders.facts`
3. **§49א(ב).** A customer asks again for call details already delivered, and the Supervisor has issued no fee directions. May the lender charge? The draft does not treat the charge as a breach. `calls.facts`
4. **First schedule, item (2)(ב).** The table starts at 25 million. How much capital does an extended lender with 20 million of credit need? The draft requires one million, as in the lowest row. `capital.facts`
5. **§114(ב), (ג).** A currency exchange operates without a licence in July 2018. The answer depends on whether the later start was postponed, so the draft leaves it open until that is recorded. `holders.facts`
6. **§§24(א), 49א, 71, 72(ב)(29א).** An extended licence was revoked yesterday, a client is still owed money, and today the firm makes an unrecorded marketing call. The duty continues, because §24(א) keeps every provision that binds a licensee. May a sanction follow, although the item says “a provider holding an extended licence”? The draft says yes, since §71 counts such a firm as a provider and §72 uses the same words for other continuing duties. `sanctioncalls.facts`
7. **§§21(ב), 24(א).** Must that firm still display the revoked licence and print its number? The draft follows the words of §24(א) and §72(ב)(3), although the display could mislead. `afterdisplay.facts`

## Blind sample

A fresh model from the same provider read the text and then the rules, without seeing the tests or these notes. It reported 31 runnable and 2 rejected records with 70 questions. Five answers differed before the repair, all about a status or restriction that had ended. One differs when the same records are replayed unchanged. That record says a limit on an officer's powers was lifted but had no input for it, so the limit still counts as running. With the last day recorded the answer is the expected one (`limits.facts`). Duties that depend on the licence or its grade now last after a revocation while earlier commitments to clients are open: capital, recorded calls, display and licence terms, with the sanctions for them. The same scope now governs the transitional standing of holders and officers (§115(ב), (ג)) and the junior-employee exemption (§72(ד)(1)). Limits on powers and transfers under §56 can now end. The regression records are `aftercapital`, `aftercalls`, `afterdisplay`, `afterterms`, `aftersanction`, `sanctioncalls`, `aftercontrol`, `afterworker`, `legacycapital` and `limits`. No lawyer reviewed it.
