# Knesset Elections Law [Consolidated Version] (il2000191)

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

[Mirror](https://he.wikisource.org/w/index.php?oldid=3040536), CC BY-SA 4.0. [Official gazette](https://fs.knesset.gov.il/25/law/25_lsr_14147458.pdf).

Gazette pages checked: SH 3546, cover, pp.762–767, §§1–2 and 6–7, shared verified transcript plus rendered pp.762,767 for vote, scope and permanent changes. Adopted 2026-07-16, published 2026-07-16.

Earlier publication gaps (type, LawID, date): (6002, 2002229, '1969-04-14'). No reconstruction of earlier snapshots.

The amendment transcript follows the shared SH 3546 event, including the Knesset 26 scope in §2. Amendment 79 is temporary and covers only the elections to the 26th Knesset: §7, §24א, §90, the displaced-voter chapter, §126, §132א and item 8 of the schedule. Amendment 80 is permanent and applies independently. A verbatim doubled sentence in §95(א) and superseded title variants were removed. Expired chapters confer no present right.

## How to supply records

The rules stand in fifteen parts under `il2000191.units`. A facts file names its part in the first line. All inputs are closed (what is not recorded did not happen) except evaluations such as whether a mark could identify a voter, whether a defect could have affected the result, or whether a person cannot reach the ordinary booth. Those stay open and must be answered yes or no.

- **Election day.** Record `יום_הבחירות` once for each election and `לכנסת_26` for the election that the temporary provisions cover. Every "nth day before" is computed from it. Record rest days (`יום_מנוחה`), including each Saturday that matters. The rules do not compute the weekday.
- **Tasks.** A duty of an authority with a fixed day is a task (`מטלה`). Record that it is needed (`טעון_ביצוע`) and when it was done (`בוצע`). Record a task as done only if the competent body did it, towards the addressee the section names. An extension under §142 needs its number of days, the day of decision, the votes and a sufficient reason.
- **Late or overdue.** An answer named `איחור_…` describes the day asked about. `בוצע_באיחור` says that a task was completed after its last day.
- **Voting.** A person may vote at a booth if registered, on that booth's voting day, inside the permitted territory, by at least one route (`מסלול`). There are fourteen routes, from the ordinary list to staff of the election committees. The route also fixes the identification, the forms and whether an outer envelope is needed.
- **Seats.** Record the valid votes, the quota, and the seats that the Central Elections Committee calculated. For two linked lists also record, on each of them, the joint votes and joint seats. The rules do not produce the allocation. They test it and name a list that should have had another list's last seat.
- **Hours** are numbers such as 700 or 2200. Opening hours of military booths are counted back from the latest ordinary closing time.
- **Offences.** Record the act by its factual element. The answers give the maximum penalty that the text attaches to it. Intent and guilt are for the court.

### Repeated inquiries and elections

Under §33(a), record the caller, the person asked about, a fresh request identifier and the day on both the inquiry and its answer. They may be the same person. A complete reply counts from the day of inquiry onward, including that day. [Inquiries](inquiries.facts) checks repeat contacts and two questions about the caller. The existing summary asks whether any inquiry for that pair still awaits an answer. It does not decide the general right to make a first inquiry.

Under §84(c), include the election between the recipient and delivery date. Count only a properly signed certificate for that election. The draft checks outstanding delivery from publication and assumes the record identifies valid deliveries. It does not require reissuing a valid certificate solely because it preceded publication. [Certificates](certificates.facts) tests reelection, a duplicate and an uncertain delivery. The summary covers any outstanding election for the recipient.

For a single response or delivery covering several matters, enter each matter it covers. Missing delivery rows count as absent. Use `משתנה` for explicit uncertainty.

### Identity card applications

Under §140, record each valid application and each card issued with the person's name and the date. A reminder keeps the original application date. Enter a new date for a fresh application, including an accepted replacement application after loss. The rules assume that one card issued to that person satisfies all applications pending that day, including one filed that day. They do not decide eligibility for a replacement or distinguish events within a day.

In [Identity cards](id-cards.facts), Yael loses the card issued in August and applies for a replacement on October 13. The registry must issue the replacement by October 26, the day before voting. Issuance on October 28 ends the duty but leaves the missed deadline on record. Lior's October 26 issuance meets the deadline. Ron applies on October 14, too late for §140 to require issuance before voting.

## Reading by section

- **§§1–7, 141–143.** Voting right, register and territory. Deadlines move to the next working day under §141, and by up to five days under §142. Petitions and appeals are never extended (§143), except the election appeal, for which §86(ב) has its own power.
- **§§8–14, 68–71א.** Regions, booth areas, ceilings of 800 and 900 voters, places that may not hold a booth, accessible booths, small areas, second booths and changed voting times.
- **§§15–25, schedule.** Committees, division of the thirty seats, replacement, disqualification, booth composition, observers, quorum, pay and staff limits.
- **§§26–55ג.** Register, data for parties, requests, decisions, petitions and notice to voters.
- **§§56–67.** Restrictions by post, moral turpitude, lists, symbols, defects, approval, appeals and linking.
- **§§72–79א.** Hours, presence, identification, companions, slips, invalid votes, booth records, corrections and preservation of material.
- **§§81–88.** Threshold, quota, largest quotient, linked lists, elected members, publication, election appeal, repeat election, resignation, immunity and release.
- **§§89–116יט1.** Soldiers and police, ships, custody, missions, hospitals, recognised institutions, displaced voters and election staff.
- **§§117–128.** Offences and penalties. Fines are shown in lirot, as in the text. No revaluation under other laws was made.
- **§§129–150.** Campaign limits, curfew, transport, election day pay, exclusive jurisdiction, identity cards, regulations and delegation.

Left out or simplified:

- Counting methods and forms that the law leaves to regulations.
- Details of the duties to inform the public, and the marking of the voters' list (§74(ג)).
- Destruction of an envelope of a person who had no right to vote on a ship (§113(ב)).
- The rank rule for the chair of a military booth (§90(ה)).
- The confirmation form in a recognised institution. The draft asks for it only in a hospital.
- The coronavirus provisions of §144ב, which appear only as conditional on the special law being in force.
- Cancelled and expired sections, which are cited together with the neighbouring rule.

## Questions for review

1. **§116ז(א), a child whose age "does not exceed twenty years".** A state employee's daughter in Paris is twenty years and three months old on the voting day. Either she may vote at the mission until her twenty-first birthday, or the right ended when she turned twenty. The draft follows the ordinary way of stating age and lets her vote until twenty-one. See `missions.facts`.
2. **§142, an extension decided after the act.** A list is handed in one day late, and the next day the Central Committee extends the time by two days. Either the extension cures the late list, or it helps only acts done from the day of the decision. The draft takes the second reading. See `extension.facts`.
3. **§67(א), a list in two linking notices.** A list signs a notice with one partner and a second notice with another, both in time. Either the first link stands, or neither does until the conflict is removed. The draft recognises neither. See `double-link.facts`.
4. **§§99, 116ח and 141, voting on the twelfth day.** An election falls on a Thursday, so the twelfth day before it is a Saturday. Either ships and missions vote on that Saturday, because §141 is about deadlines, or voting moves to Sunday, because §141 speaks of any date the law names. The draft moves it. See the last situation in `ships.facts`.
5. **§95(א), police "at any booth".** An officer wants to vote at a booth in a hospital where the officer is not posted. Either "any booth" includes special booths, or special chapters list their voters exhaustively. The draft allows every booth except those on ships and in missions. See the last situation in `routes.facts`.
