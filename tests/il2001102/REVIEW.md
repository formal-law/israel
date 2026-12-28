# Electricity Sector Law, 1996

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

[Pinned consolidated text](https://he.wikisource.org/w/index.php?oldid=3024580), CC BY-SA 4.0. [Official text of Amendment 20](https://fs.knesset.gov.il/25/law/25_lsr_7458915.pdf), Sefer HaHukim 3432, p. 688, §§1–2 amending §31A, enacted 2025-06-23 and published 2025-06-25. [SH 3432](https://olaw.org.il/laws/law-3432.pdf) was checked against the official text. §59(d) and §§64–66 were restored from the [1996 original](https://fs.knesset.gov.il/13/law/13_lsr_211303.PDF) and [SH 1579, pp. 220 and 222](https://olaw.org.il/laws/law-1579.pdf). The deferrals made under §60A (KT 5780 pp. 132 and 1496, KT 5781 p. 764) are editorial references and are not in the text. The Schedule has expired. The former wording of earlier amendments is not available here.

## How to supply records

* Days are `YYYYMMDD`. Closed inputs are complete registers. Open inputs are evaluations and stay unknown when nobody recorded them.
* Every licence, application, episode of activity, sale, transaction, instrument, appointment, decision and entry has its own name. Generation and the sale of that electricity are two episodes joined by `מקור_החשמל`.
* **§§3(b)(2)(b), 20(c)(2).** Record each pair belonging to the same corporate group once in `באותה_תשלובת`, in either order. Supply all qualifying pairs for the period examined. Group membership is an external finding under the Securities Law. Use a separate record if it changes. Supply the land condition separately for each transfer or sale.
* **§§24, 29(b).** Record each meeting, its date, attendance and any excuse separately. For each pair on one day supply `קדמה_באותו_יום` with the earlier meeting first, as in il2000153. The order must be complete and consistent. Use opposite values of one variable for a disputed pair (`sequence.facts`). Queries include the whole day. The daily absence question still means at least one unexcused absence. Both thresholds count meetings. Attendance or a justified absence interrupts a run. In `absences.facts` five missed meetings on four dates support cancellation even when the intervening excuse is accepted.
* Give each payment one ID, day, payer and payee. Record the principals even if another collects for a licensee. Supply consumer status for the period examined, the activity paid for and any demand-management arrangement. A licence must be active on the payment day. An activity paid for may precede settlement. To show that the payee was generating or storing at payment, link that payment to a same-day episode explicitly.
* A bill names the first day of its month. Price and charge use the same money unit. A charge is excessive only if it exceeds the exact amount by a whole unit.
* Power is in kilowatts. Market volumes are for the date examined. `חסר_נתון_נתח`, `חסר_נתון_תקרה`, `חסר_תעריף_לתשלום` and `חסר_הספק_המיתקן` report missing measurements.
* Hours of an urgent entry are counted from one origin. A limit on its length is recorded as a stop order.
* The commencement of Amendment 16 and the publication of Amendment 14 are supplied as dates, since the text does not state them.

## Reading by section

* **3.** Exemptions attach to an episode and to one branch of activity. The §3(b)(1)(d) transfer exemption covers supply only when its source is itself exempt.
* **4, 6, 6A.** Structural and personal bars are tested on the day the application is considered. Market shares are compared as multiplied totals. The former law on ministerial approval of old licences is an open finding.
* **7, 9(d), 14, 16, 31A, 33, 58.** One table states who makes each instrument and whose consultation, consent or approval must come first. Publication is a separate duty and not a condition of validity. Whether service criteria fit the development plan (§33) is left to external evidence.
* **8.** The considerations are tested for applications and for approvals under §§11–13.
* **9, 17A.** A licence ends only by a decision made with authority: ground, hearing, and ministerial approval where required. Payment before cancellation ends the §17A duty. The structural bars of §6(d1)–(h) are also a §9(a) ground when they arise after the grant. That test reads recorded grants, terms and cancellations and leaves out the transition licences given despite §6.
* **11–15.** Approval must precede the transaction.
* **22–29, 41.** Office is computed from the appointment, its term and each way it can end. A conflict of interest bars appointment and is reported as a prohibition afterwards. It does not end the office by itself.
* **46–50.** Every owner or possessor must consent or be served with an authorisation. The 25 days must have passed in full.
* **52–55.** Conduct and penalties are stated. A failure to keep up the service (§17(a)(4)) is recorded as an incident, and whether all needed steps were taken is an open finding. The base fines and the mental element outside §52(b) come from the Penal Law. Interference and connection under §54 are read as acts without right or the supplier's permission.
* **60, 60A.** Extensions feed the single definition of a licence in force. Replacement of the unified licence is recorded per branch, not per area.
* **64–66** amend the Government Companies Law, the Administrative Offences Law and the Civil Service (Appointments) Law. Their combined text belongs to those titles. Sections 7(b), 49(a), 58D(c–d) and the tax definitions of §62(f)(3) were read quickly or left to external evidence.

Untested: partial combinations of transmission and supply licences, an approved share purchase, the list of permitted works on land, and the days of employment in corporate liability.

## Repairs to the first approximation

* **§§3(b)(1)(d), 3(b)(2)(b), 20(c)(2).** In [group.facts](group.facts), Dan owns the plot and generates electricity there. Gal belongs to the same group and has no rights in the plot. Previously the distribution exemption needed Gal first and the sale under Dan’s self-generation licence needed Dan first. Either order now supports both results. Dan’s distribution to Ruth remains unlicensed. A separate sale to Gal fails the land condition.
* **1, §3(b)(1)(c).** The main use of the plot limits the supply exemption alone. `plot` checks distribution to a user with and without rights and a sale on another plot. For §3(b)(1)(a) the existing reading requires a sale qualifying under (c) or (d) to preserve the small producer’s exemption. Whether the description of a sale in (c) alone suffices remains open.
* **2, §19.** Record each act against a plan with its actor and licence, even for the submitter. `plan` checks a transmission holder’s departure from the system manager’s approved plan, a permitted change and attribution to the right holder. The manager’s plan here concerns transmission and transformation.
* **3, §49A(b)–(c).** Record actual work under the urgent power by entry and hour. `urgent` separates the original entry from work after 96 hours or a stop order. Later approval works only from its hour. Conditions on continuation other than time limits remain external.
* **4, §22(c), (e).** `observer` bars a third full consecutive term, with a control for an early departure. Continuity uses exact three-year anniversaries. Shortened terms followed by immediate reappointment and leap-day adjustments remain unresolved.
* **7, §64(1).** The receiving title applies the special fitness tests for Authority representatives and the chair. See `tests/il2000291/electricity.facts` for the 24-year-old nominee and the five-year experience threshold.
* **§§2, 17(c)–(c1), 52(a).** [Tariffs](tariffs.facts) compares payments on the same day to a licensee and an unrelated cleaner. The missing-tariff warning now applies only to the covered payment. Incoming payments require a consumer or licensee. [Payment purpose](tariff-purpose.facts) ties exempt activity to the payee, distinguishes payments to a consumer for generation or demand management, and tests which supplier collects. Only collection feeds this offence. [Supplier](supplier.facts) records both consumers explicitly.
* **§§17(c)–(c1), 52(a).** [Incomplete payments](tariff-evidence.facts) previously gave definite negative answers for both the mismatch and the collection offence. For a covered payment missing either amount the warning stays on and one open finding records whether the amounts differ. Both suppliers share that finding for one transfer. Independent transfers can differ. Exact amounts settle the comparison.

## Questions for review

1. **§13(c) and §15(b).** A person holds means of control in a network company without approval and a dividend is declared. Section 13(c) denies it, while §15(b) lets the person share profits. The draft applies §13(c) to an unlawful holding and §15(b) to rights under a void transaction (`grants`, `licence`).
2. **§31A(b)(1).** Regulations replace 50 percent of 400 units by 40 percent of 600. The largest possible benefit rises, but a household using 400 units gets less. The draft rejects them, because the floor must hold at every level of use (`regulations`).
3. **§6A.** Does the bar on generation bind the electricity company while it holds the old unified licence, or only after separate licences under §4(b1)(2)? The draft applies it at once, since §60A(f) grants permissions despite §6A (`transition`).
4. **§3(b)(1)(a) and (g).** A small producer sells to a neighbour under the Authority's rules. Paragraph (g) exempts the supply, but paragraph (a) keeps the generation exemption only for sales under (c) or (d). The draft requires a generation licence (`exemptions` shows the sale without any rules).
5. **§25(a).** Three members serve and two seats are vacant. Do two members present form a quorum? The draft counts a majority of serving members because of §26. Counting five seats would require three (`meetings`).
6. **§§2 and 17(c1).** The tariff definition expressly includes exempt generators and storage operators, while §17(c1) names licensees and consumers. In [the capacity check](tariff-capacity.facts), Gal receives one payment for exempt generation and another while generating. The draft covers both because §2 describes the payee and expressly limits the purpose only in the consumer clause. A reading tied to the activity paid for would exclude the second payment. A dated episode alone supplies no lasting status. The model keeps the state-tender exception for all outgoing payments. Whether this exception reaches the separate consumer clause, or an intermediary has independent duties when collecting for a licensee, remains open.
