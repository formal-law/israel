# Railways Ordinance [New Version]

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Consolidated text: [pinned revision](https://he.wikisource.org/w/index.php?oldid=3082725), CC BY-SA 4.0.
* This edition: SH 3510 pp. 350 and 372, section 43, enacted 30 March 2026 and published 31 March 2026, [official text](https://fs.knesset.gov.il/25/law/25_lsr_12846788.pdf), [print archive](https://olaw.org.il/laws/law-3510.pdf). It deletes the government approval in 46א(א). The draft applies the change from publication and still asks for the approval of earlier concessions.
* The new version of 1972: [restatement](https://fs.knesset.gov.il/7/law/7_lsr_vn_525744.PDF) (issue 23, p. 485), [linked file](https://fs.knesset.gov.il/7/SecondaryLaw/7_scl_ei_546712.pdf). Binding 49044, LawTypeID 6002, LawID 2002290, series 6072.
* 46ג(א) items 1–17 were missing in the extraction. They come from [SH 2318](https://fs.knesset.gov.il/18/law/18_lsr_301316.pdf) pp. 1180–82 ([printing](https://olaw.org.il/laws/law-2318.pdf)) and [SH 2629 section 4](https://olaw.org.il/laws/law-2629.pdf) p. 609.
* 17(א) refers twice to compensation in the pinned text. SH 2318 section 9 confirms the sum of 250 and the approval of a higher one.
* The history before this edition, with the linked 1972 files, was not reconstructed.

## How to supply records

* Record who held a ministerial office and from when, then who that person appointed. The manager for the national lines, for local lines and for lines under section 48 is recorded separately, even when it is one person.
* Record a line by its marking in the national plan or by the start of public service. The rules then decide whether it is national or local.
* One licence record serves five kinds: operating permit, operations management, training school, national driving, local driving. Record its holder, line, grant, grounds, demand, hearing, decision and delivery.
* Days are dates. Urgent entry and the 48-hour report use hours counted from any fixed starting point.
* Working days in 23ט(ד)(3) and every extended period are supplied as the resulting last date.
* Record each act (entry, incident, ride, demand, offence, animal) under its own name with one day. In offences, record the conduct, the line and the person. Whether the person is an officer or a licensed local driver is derived.
* Leave an evaluation such as danger, severe damage, exceptional circumstances or intent unrecorded when it is disputed. The answer then stays open and names it.
* Qualifying years for an operations manager are recorded as years within the window the section names.

## Freight demands under §20

Give each sum demanded its own identifier. Add it to the demand and payment after the debtor, and list the packages carried for that sum. Record payment against each debt it settles in full. One remittance can settle several debts on the same day. The draft does not allocate partial payments. The person-level debt question still asks whether any sum remains due.

Identify each advance notice, the recipient and delivery day. List each proposed sale the notice covers by demand and package. One notice can cover several combinations. This records scope without assuming the notice must name each package. Give the finding on reasonable lead time for that recipient, notice and proposed sale day. Delivery must precede that day.

In [goods-demands.facts](goods-demands.facts), paying the second demand leaves the first unpaid. The original packages qualify by their connection to that demand. The draft tests another package of the same debtor only after all the listed originals have been removed. Record removal dates, packages on the line at assessment and later arrivals still in the operator's possession with their receipt and assessment days. Use one operator's records together. The day model assumes removal first if receipt falls on the same day. The effect of partial removal remains unresolved.

## School closures under §23ט(d)

Identify the holder and school licence on each plan, interruption and termination. Supply the licence type and holder. Identify a notice by the holder, licence, kind of change, date of the change and delivery date. Repeat a joint notice for every licence it covers. Record interruption length at its start and any urgent circumstances for that change. Assess promptness for the particular notice. The existing holder-level questions ask whether any matching change requires notice or received timely notice.

For surrender, match the termination notice to the actual closure date. Record the supplied third working day and any effective surrender against the holder, licence and closure. A notice of interruption alone cannot trigger surrender. The draft checks for a termination notice by the assessment day independently of the 180-day test. It assumes that an amended date has a corresponding notice and does not decide the effect of a change without one.

In [national-surrender.facts](national-surrender.facts), the holder returns A on its deadline while B remains outstanding after its own deadline. The licence and holder questions concern what remains overdue on the day asked. A later surrender leaves earlier answers intact. The draft does not decide whether a historical breach survives late surrender.

## Reading by section

* **1–2א, 46ב, 48**: domains of the manager and kinds of line. A marking in the national plan prevails over public service.
* **3–14**: works, emergency entry with report in 72 hours, crossings for neighbours, felling and building near the line. More than 50 metres needs no permission.
* **14א–14יד**: surveys, light and significant acts, strengthening, urgent entry, force, compensation. The metro track of 14יג1 changes distances and periods. 14יא has expired and gives no right today.
* **16–23, 36, 38, 42**: tickets, demands, seats, goods. Civil interest and enforcement are tested by date, not computed. The words on a double fare in 17(א) are garbled in the text and are not modelled.
* **23א–23יג, 57א and the schedule**: national roles, schooling, schools, plans, drivers, incidents and the inquiry committee. The five roles and both columns of the schedule are listed.
* **27–43, 50, 55**: every conduct has its own mental element, danger, permission and excuse. Penalties are maximums. A fine is named by its place in section 61 of the Penal Law and not by a sum.
* **44–46, 46מז–46מח**: identification, removal and detention.
* **46א–46יא, 59–60**: concession, permit, transitional concessions, deals and pledges.
* **46יב–46כח**: operations managers and local drivers.
* **46כט–46לה**: classes of incident, reports, inquiry, the scene and police approval.
* **46טז1–46טז8**: purchase of a local authority's rights in land. Ownership passes on publication and not on the decision.
* **46ג, 46לו–46מו**: owner of a train for traffic law, recorder data, inspectors, local offences and officers of a corporation.
* **47–48א, 51, 53א, 57–58**: private lines, transfer order, service, regulations with their approvals. 58 is only a statement that traffic powers remain.

Not worked out: the content of plans and permits beyond the listed items, how each traffic-law section in 46ג is adapted, court procedure, sums of compensation, the technical part of regulations, and the use of a tachograph beyond admissibility, handing over and tampering. Repealed sections are only marked as repealed.

Further choices:

* An approval recorded on the same day counts as given beforehand, except the plan deposit of 47.
* An extended decision period after a hearing runs to the later of the two dates.
* The 21 days in 14ד(ד) are replaced in both places for the metro, although the replacement does not say "in every place" there.
* A practical engineer of any branch qualifies as a track controller.
* A suspension without conditions may last three calendar months to the same day.
* Environmental damage makes an accident only on national lines, as 23יג says.
* The incident reports use the date of the incident, also for the monthly and yearly reports.
* `tools/audit_measurements.py` lists no flags.

## Questions for review

1. **14ח(א)(2)**. The manager hears the owner one hour after the 72 hours. Does the right to stay on the land end, or does only the manager breach a duty? The draft ends the right at hour 72. Record: `urgent-hours`.
2. **46ט(ב)**. The holder cures the defect the day after the demand period and before any decision. May the manager still revoke? The draft allows it. Record: `licence-steps`.
3. **50**. A person laid an object on the track 13 months ago. The section frees a charge under 27–35 from the one-year limit. Does it also free a civil claim for the same event? The draft bars the claim and allows the charge. Record: `offences-elements`.
4. **46טז3(ד)**. The authority never answered. Do the 60 days of the minister run from the end of its 21 days or from the transfer of the request? The draft counts from the end of the 21 days. Record: `land-deadline`.
5. **23יג(ב)**. The minister appointed only two members to an inquiry committee. Do the powers of the inspector stop at once, or only when a committee of three exists? The draft waits for a valid committee. Record: `incidents-inquiry`.
