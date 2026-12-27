# Administrative Traffic Violations Law, 2024

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* [Pinned text](https://he.wikisource.org/w/index.php?oldid=3079192), CC BY-SA 4.0. [Official gazette](https://fs.knesset.gov.il/25/law/25_lsr_4765655.pdf). [SH 3278](https://olaw.org.il/laws/law-3278.pdf), pp. 1328–1365, was checked at first reading: §§1–49, indirect amendments at pp. 1342–1351 and the schedules.
* The first day of application, 8 February 2026, comes from the [official information page](https://www.gov.il/he/service/request-appeal-decision-traffic-court).
* The first schedule in the text includes the later [parking order](https://olaw.org.il/takanot/takanot-12085.pdf#page=2) and urban speed detail at item 87 absent from the original, consistent with [the committee document](https://fs.knesset.gov.il/25/SecondaryLaw/25_scl_r_14182120.pdf). A gloss on parking in §3 that the gazette lacks was removed.

## How to supply records

* Days are `YYYYMMDD`, amounts are agorot and the computed fine is in shekels. Every appointment, decision, notice, objection, appeal, payment and refund has its own name. Evaluations are open, the rest closed.
* A decision names the appointment under which it was made. The reviewer and the court follow from it.
* `סיום_מינוי` is the first day out of office. Record the amount stated in the notice, since payment, arrears and finality compare with it. `חסר_סכום_נקוב` finds a decision without one.
* List the fifteenth day after registered mail when asking about access to the file (`חסר_יום_המצאה`), and the day a decision became final when asking about deletion. Without it deletion comes later, never earlier.
* For speeding record the measured excess and not an item number. An appeal result concerns the fine itself. For a changed fine record the new amount on the day of the ruling (`חסר_קנס_לאחר_שינוי` finds a missing one).

## Reading by section

* **§§1–3, first schedule.** All amounts were compared by program with the text. Speeding uses the measurement. Items 6–8 of the first part are parking matters, as are a sign J regulation, a parking sign or a by-law. Only the police or a §29 inspector enforces those here. A municipal prosecutor may charge a parking breach as an ordinary offence if neither of them decided to fine for it. A former final decision counts if it was final when the new decision was made. The fourfold and double rates combine.
* **§2(b)–(d).** Aggravated circumstances follow the new instructions or, until they exist, the two older ones for their own regulations. A discretionary indictment is barred by service on the same person only.
* **§§4–7.** The day of service by registered mail is the fifteenth day after sending. A notice fixed to a car never makes the decision final or adds arrears, because a personal notice must follow. A reissued notice restarts the periods if an authorised person issued it for an error or fault.
* **§§8–10, 19, 24.** Only a decision by an authorised person or a sitting tribunal member counts. Payment is due 90 days after service, 30 after rejection of an objection or 30 after approval. A stay removes the last date until judgment. A changed fine stands at its new amount, and an excess is refunded if a return was ordered (`changed.facts`). The repeat rate still reads the original violation. Late payment does not erase arrears, but a payment counts as timely if the period reopens after it. The addition is rounded down to an agora. Shekel interest and arrears charges depend on another law, so `נפרע_הקנס` does not include them.
* **§§13–18.** Lawful appointment and holding office are separate answers.
* **§§30–34.** Deletion joins linked entries, also through a third entry, and waits for full payment.
* **§§26–27.** Sections 26 and 54 of the tribunals law are only marked as partly excluded. Police powers stay in the other laws.
* **§§39–46.** These amendments belong to the amended titles. Only the new driver rule with §49 (a criminal notice given in the first six months keeps its effect afterwards), points, the forum, the complaint suspension and collection links are stated here. Later orders that change amounts in the first schedule must be entered in the text and table.

Sections 20, 23, 27, 37, 38 and 46 have rules with few questions or none. The reduced rate for light vehicles and the deadline for the points regulations are untested.

## Focused repairs

The six findings were checked against the supplied text and event. These are author regressions in a first approximation. No lawyer has reviewed the readings.

1. **§§39(20), 47(b).** The old rule applied points to decisions already final before the regulations. Following the Traffic Ordinance draft (§69A, il2000933), the current period of finality must begin on or after commencement. Include the day finality begins even by lapse, and any interruption. The regulations themselves could affect this reading. `points.facts` contrasts the previous day with commencement.
2. **§§10, 19(d), 22(c).** The old inputs rejected multiple due dates and the ordinary deadline charged the unpaid future balance. Enter each effective order by issue day, with a complete principal schedule per instalment order. The latest order replaces earlier terms. The 30% addition counts each missed portion once. Supply the principal credited from a payment if any part went to costs or additions. The draft assumes earlier instalments are covered first. It does not calculate a discretionary charge for deferral or carry old charges through a replacement order. See `instalments.facts`, `shortfall.facts` and `orders.facts`.
3. **§31.** The old exceptions excused later leaks. Give each use or disclosure to a recipient its own identifier. Record whether the law or court order covers that act. `access.facts` checks two recipients on one day and a later disclosure.
4. **§43(3).** Permission alone leaves the member in office. Record actual suspension and the first day back by complaint and appointment. `suspension.facts` checks the ruling and its effect on finality. The draft assumes a suspended member's ruling has no effect here. The text does not settle its validity.
5. **§§11, 45.** The previous record could not express a municipal approval. `collection.facts` checks centre collection between ministerial approval and withdrawal, another city and a state fine. The approval is for the city's traffic fines under paragraph (16A) of the collection law (il2000418). Municipal costs remain with that title.
6. **§26.** Section 28 of the Tribunals Law was marked as applying in full. It now has a changed forum for (d) and (e), using the courts already identified by §24. `hearing.facts` distinguishes a changed section from partial exclusion.

## Questions for review

1. **§3(c).** Does “500 shekels and above” look at the schedule or at the amount after the fourfold rate? Take a company with three earlier violations and a new one worth 250. The draft uses the schedule. `rates.facts` shows the ordinary doubling.
2. **§8(c), 9(a).** An objection filed on day 30 is rejected on day 40. Is payment due 30 days after rejection or still on day 90? The draft uses 30 days after rejection in every case (`objection.facts`).
3. **§9(d).** A late objection was heard and rejected and the driver does nothing more. The text excludes this driver from finality by lapse of time. The draft waits for payment or approval, though arrears run (`late.facts`).
4. **§6.** A notice was sent after the period. The draft reports the breach (`sending.facts`) but does not treat the decision as void.
5. **§16.** May a former member serve a term as head? The draft allows one term in each office. No record tests this.
