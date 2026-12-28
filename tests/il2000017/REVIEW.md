# Maintenance of Cleanliness Law, 1984

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Consolidated text: [pinned revision](https://he.wikisource.org/w/index.php?oldid=3080286), CC BY-SA 4.0.
* This edition: [Gazette 3571](https://fs.knesset.gov.il/25/law/25_lsr_14270421.pdf) pp. 948–987, published 27 July 2026. Sections 1–22 and 28–31 were compared through the PDF text, with print images for pp. 949, 973–975 and 985. Sections 23–27 and 32 amend other statutes.
* [Original law](https://olaw.org.il/laws/law-1118.pdf) p. 145, for sections 20–21 as enacted. The statutes they amend are not reconstructed.
* As printed: section 30 refers to 7יז and 7כו; 11יא refers to 13(ג)(1)(ב), beside a new (1ב); the sixth schedule is empty, so 13(ב)(4כ) and (4כא) need a record that a regulation was listed there.
* The levy tables have no column for 2024 or for any year after 2025.

## How to supply records

* Dates are YYYYMMDD. Quantities are litres, areas square metres, levy rates agorot per tonne.
* Amendment 27 starts on 27 January 2028 and the payment mechanism on 27 July 2029. A deferral needs the order, the committee's approval and the finding that preparation requires it.
* Give each load of waste, container, placement, licence, application, order and sanction file its own name. One container covers skips, vehicles, trains and vessels.
* Offices are held from a day to a day. A decision by someone who did not hold the office has no effect.
* For §7ב(ד), record each report with the operator, the day of the lapse it covers and the day of reporting. For a combined notice list each covered lapse day. Multiple losses on one day are treated together.
* Whether someone acts by way of business, whether steps were reasonable, and whether damage was grave are open findings. The answer stays open until they are recorded.
* If a volume or area was not measured, record the finding that it does or does not exceed the threshold.
* The penalty part starts from an act, its day and the paragraph of section 13. The other parts decide whether a duty was broken, and their labels name the paragraph. Carry that conclusion into the penalty record. The sanction part works the same way.
* Sanction amounts are the base amounts of 15ה. Yearly index updates of the sanctions, of the levy and of the 5,000 shekel payment are not calculated.
* The fifteenth of Nisan is recorded, because the Hebrew calendar is not calculated.

## Reading by section

* **2–6, 9**: a load thrown from a vehicle is attributed to the driver, the person responsible or the owner, with the defences they must prove. Fires, signs and marking of containers are separate duties.
* **7**: councils fix and publish sites. Unloading elsewhere is prohibited. A regional council is treated as a local council.
* **7א–7ה, amending 30(ב)**: registration of businesses and of containers, with the interim right of an existing business until a decision.
* **7ב(ד)**. Check registration when a condition lapses or the business stops. In `lapses` a registered operator reports one loss, restores compliance and loses the condition again. The second loss needs its own report. A report counts from the day of the loss. The draft tracks outstanding duties during an uncured lapse and leaves any consequences of earlier delay to separate review.
* **7ו–7טז, amending 30(ג)**: licences, guarantees, applications, silence, cancellation and suspension. Director's conditions concern the service and not prices. Commissioner's conditions concern the environment and health.
* **7יז–7יח, 7כה–7כז, amending 30(ד)**: joint permits, business licences, and the bar on links between a site and a haulier. An existing operator may complete the conditions within a year.
* **7יט–7כב**: tracking, shipping note, and access to personal data.
* **7כג–7כד**: which councils need no registration or licence, and which duties still bind them.
* **7כח–7כט**: site duties and the payment mechanism.
* **7ל–7לט**: containers in public space, the haulier's destination, the producer's two contracts, the household route up to 500 litres, plans for large works, clean soil.
* **8–8ד**: scrap vehicles, abandoned cars, sale and ownership.
* **10–11יג**: the fund, its purposes and quarter limit, the landfill levy, its table and reports. The levy due for a load is not multiplied out. The table gives the rate.
* **12–12ב**: inspectors, trustees, bans on vehicles and stops. Local police inspectors have the power for two years only.
* **13–15**: grades of offence, maximum imprisonment, and fines as multiples of the Penal Law fine to which the section refers.
* **13ב–13ב1**: grounds, addressees, competing orders, double costs, oral instructions, cancellation.
* **14–15ג, 20–21א**: costs, court orders, payment to a witness, disqualification, forfeiture, private complaints.
* **15ד–15יט**: sanction amounts, notice, deemed demand, payment, publication and the bar on indictment.
* **16–19, 21ב–23, amending 29**: regulations, by-laws, the cleaning day, repeal and commencement.

Not modelled: a second deferral after 27 January 2028, forms, the technical content of standards, the procedure of the objection committee and of the payment company, and the provisions of other statutes applied by reference. The rules do not replay the law as it stood before this publication.

`tools/audit_measurements.py` lists no flags.

## Questions for review

1. **7לז and the fifth schedule**. A building has exactly 2,000 square metres. The section speaks of work that exceeds the schedule, and the schedule says equal to or above 2,000. The draft requires a plan. Record: `plans`.
2. **7לח(א)**. A contractor pays cash to have clean soil taken to a farmer who accepts it lawfully. The section excludes such soil from its chapter but keeps something for payment for removal. The draft keeps the mechanism for the haulage payment and frees the payment to the farmer. Record: `payments`.
3. **13(ה)**. A site operator is convicted twice within two years of failing to register trucks, an offence that carries only a fine. The subsection imposes imprisonment "as in (ב) or (ג), as the case may be". The draft allows one year. Record: `repeat`.
4. **7כז(א)**. An authorised haulier itself applies for a site licence. The words bar an applicant with an interest in a haulier, and nobody has an interest in itself. The draft does not bar it, although a holding company would be barred. Record: `joint`.
5. **Amending 30(ג)**. The business licence of an existing operator ends on 31 December 2028 and it has not applied by the spring. May it work before the last filing day passes? The draft allows it until that day. Record: `operator`.
