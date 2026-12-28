# Credit Data Law, 5776-2016

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

**Sources**

- Text matched to https://he.wikisource.org/w/index.php?oldid=3039498 (CC BY-SA 4.0). Official issue https://fs.knesset.gov.il/25/law/25_lsr_14253576.pdf
- Gazette 3570, https://olaw.org.il/laws/law-3570.pdf, cover and pages 916–945 (amendment sections 1–78). Pages 916, 934, 943 and 945 were read as images. Gazette 2551, https://olaw.org.il/laws/law-2551.pdf, cover reference and pages 867–868 for sections 119–122, also as images.
- Earlier amendments were checked in the consolidated text only. Section 32 was corrected to 26 January 2027, because amendment section 77(2) delays only sections 26(א)(4), 26(ב1), 31 and 53א to 26 July 2027.
- The electricity dates follow KT 5779 page 54 and KT 5778 page 2657 as given in the pinned text.
- These source checks come from the earlier reading. The present rewrite worked from the pinned Hebrew text.

**How to supply records**

- The law is split into 31 parts. Edit `il2002363.units/PART.law`, then run `tools/reslice.py il2002363 --sync`. The first line of each facts file names the part it loads.
- A report, consent, holding, credit item, complaint and sanction proceeding is a named thing. Its parties, kind and dates are separate facts. A report has one requester, one customer, one deal and one bureau.
- For §§33–34, record each business assignment in the existing order of assignee, person owing payment, supply deal and date. No inputs change. Multiple obligations of the same debtor on one deal remain indistinguishable.
- Offices are recorded by entry and exit. The commissioner, database manager and privacy officer also need employment at the Bank and appointment by the Governor then in office.
- Closed facts mean "recorded or it did not happen". Findings that need judgment are open, for example exceptional circumstances (20, 54), signs of default (22), the mental element (89) and a reasonable basis for a sanction (93).
- For §§11(a) and 87B(c), give each proposed cancellation or suspension its own identifier and insert it before the date in the permission question. Replace the person-and-day hearing entry for these questions with one licence or examiner entry per covered ground. Give the affected person, proposal, ground and date of the opportunity to respond. Section 11(a) requires a reasonable opportunity. If one opportunity covers two proposals or grounds, record both. Omission means no opportunity. Mark disputed coverage as variable.
- For §87B(c), record findings about the information used to grant approval, a breach of a condition in §87B(a), loss of an additional applicable qualification or other circumstances making the examiner unsuitable by examiner, proposal and decision date. These findings are open. The breach finding concerns the specific breach in that proposal. For loss of an additional qualification under §87B(a)(4)–(5), include the computer skill requirement only for the powers named in (5).
- Holdings are in hundredths of a percent. Record a new share on each change.
- Business days (56) come from outside. Record the fourteenth business day after the referral, or leave the finding open.
- Three texts are kept: until 25 January 2027, from 26 January 2027 and, for the four delayed provisions, from 26 July 2027. An approved order moves section 22 separately.
- Sanction sums are the amounts printed in the law. Indexing, interest and fines are not computed. The repealed law of 2002 is an open question, not rebuilt.

**Reading by section**

- 1–6, 13–14: a trader-information service is licensed only until the amendment. Lawfully received data on a trader's business is free from section 4 afterwards.
- 7–12: a licence needs every condition on the day it is granted. A successor in office inherits licences. A cancelled bureau stays bound until each earlier undertaking is performed.
- 16–21: a source's duty covers each prescribed item until it is transferred. A ban names one source and lasts until lifted.
- 22–23: the old text erases identifiers on request. The new text stops reports and indications at once and erases after a year. A default item received within the year revives delivery in full, a later one only restarts storage.
- 25–37: consent is tied to customer, lender and deal. A related individual needs a separate consent. The Bank's duty covers each item of the last three years, and ends when that item reaches the bureau that asked.
- 38–48, 54ב, 59: a mandate counts only for a paid holder who meets the Governor's conditions. Material exposure is strictly above 0.05 percent.
- 49–57: reports, items and corrections each have their own clock. Missing a deadline makes the holder late and does not end the duty.
- 60–88ב: directives, inspections, examiners and orders need the officeholder of that day and the required consultation or hearing.
- 89–105: each breach belongs to the person who committed it. Offences also need the mental element. A sanction needs the section 97 regulations, a notice and the end of the reply period.
- 106–126: compensation differs for an individual and a corporation. Old databases stay with the registrar for two years.

**Whose data may the bureau request?**

From 26 January 2027, §33(a) describes the assignment of another person's obligation. The draft lets an assignee ask about either [borrower in one sale](reports-assignment.facts) when the purpose and notice requirements hold for each. Whether §33(a) itself requires a closer link remains open to review.

Section 34 expressly identifies the customer's obligation. Only Tamar's obligation was assigned. The bureau may ask the Bank for Tamar's data and cannot ask for Dana's on that basis. For [a company and its guarantor](reports-assignment-company.facts), the assignment must concern the company named in the request, even when seeking the guarantor's data. The draft checks the assignment by the day the bureau approaches the Bank.

The lender in the deal still qualifies independently. Sections 33(b)–(c) treat [another person covered by special rules](reports-assignment-other.facts) as a customer. That route stays open when the necessity finding is missing.

**Which proposal could proceed?**

Both permissions require the current commissioner and at least one ground that holds on the decision date and that the person had an opportunity to address in that proposal by then. The opportunity can precede the finding. Permission leaves the licence or approval in force. Record an actual decision separately. The general person-and-day hearing entry still serves §§7B and 88B.

In [the licence record](revoke.facts), two years without starting service give a ground on 2 March. The general question about grounds can already answer yes. A hearing about a preventive order and a chance to address an unfounded allegation of deception each leave cancellation unavailable. In April the bureau can address the two-year ground in a separate proposal. That opportunity leaves the deception proposal unsupported. In May the proposal alleging deception also covers the two-year ground and can proceed on that ground alone.

In [the examiner record](examiner.facts), an appointment hearing and a disproved conflict allegation cannot support cancellation for loss of residency. Section 87B(c) also allows action on independent grounds. An examiner who qualifies again can still face cancellation for false information used to grant approval. Another such allegation with the facts missing stays open. The record also tests breach and other circumstances. The separate §87B(b) notification question still tests the recorded qualifications. It does not settle every possible bar to service.

The match distinguishes categories of grounds. The existing licence and qualification facts do not distinguish repeated events within one category, successive instruments for the same holder or several related people implicated in the same kind of disqualification. Use a record where those facts identify the matter unambiguously. The model cannot order events within a day.

**Questions for review**

1. Section 52(ג). A bank receives a report on 1 June and relies on it on 31 July, the sixtieth day after receipt. Is it already stale? The draft says it is current on day 60 and stale on day 61. See `stale.facts`.
2. Section 22(ב). A customer asks for exclusion on 1 February and the Bank carries it out on 10 February. May a report be delivered on 5 February? The draft lets delivery continue until execution, following "the later of", and keeps a separate duty to execute. See `exclusion-amended.facts`.
3. Section 7א(4). An officer has served since 2020. Must the bureau give the new notice for the officer to stay? The draft leaves this open, and records it as a finding. See `licence-officer.facts`.
4. Section 38(ד). A customer received a free summary in March 2026 and asks again in January 2027. The draft gives a new free summary each calendar year. A rolling year would refuse it. See `summary.facts`.
5. Section 22(ה)(1). A default item was transferred on 1 March 2027. May the customer ask for exclusion on 1 March 2030? The draft includes the anniversary in the three years and allows the request from 2 March. See `exclusion-default.facts`.
