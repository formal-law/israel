# Planning and Building Law

First approximation. Language models wrote the rules, the records and these notes. No lawyer has checked them. The records test the
draft against readings by the same authors, so passing tests do not show that a reading is right. Three authors divided the law. Each
part is tested with extracts of the definitions it needs from the others.

## Supplying records

### Sections 1–99 (p01–p11 and road)

* Give the day of each event: filing, publication, decision, receipt, notice, deposit. The rules count the period. Name in the question the day on which it is asked.
* A size goes into the measurement table of its part (`תז_נמדד`, `תח_נמדד`, `תט_נמדד`, `תי_נמדד`, `תי_מבנה_נמדד`), under the plan and the plot, in whole metres, percent or centimetres as its name says. Without a measurement the answer depends on an open `…_טרם_נמדד` input.
* Votes, attendance, notices and demands are recorded for each person. Say לא for people who are not members or representatives.
* In section 62א(א) name the subject of the plan in `תז_כולל_נושא`, and in 62א(א1) in `תח_כולל_נושא`.
* In section 86 record the last day of the period, extended or not. It counts only when three or six full months have passed since the notice.

### Sections 100–233 and 196א (p12–p22)

- Dates are `YYYYMMDD`. Filings, decisions, service, publication, payments, orders and commencement days are closed registers: an event that is not listed did not happen. Findings and evaluations stay open.
- Supply the closing day of a period set by another decision (nonconforming use, consultation, road relief).
- For periods in working days, supply the running count of working days for every day compared. Parts p14, p16, p17 and p18 each have their own count. Keep records short: many dates or years far apart exceed the engine's limits.
- Give service separately for each person. A joint appeal has one appeal identifier.
- Facts tied to an act, such as an inspector's appointment (205–207), are those on the day of the act.
- Commencement days of Amendments 84, 116 and 149 are inputs. The dates in the records are examples, not checked against the gazette.
- Cumulative totals stay as numbers: years of practice (202ה), days lost before a closure (220(ה)), months of court extensions (224(ב)).

### Sections 234–280 and the schedules (p23–p32, levy, principal)

- Dates are `YYYYMMDD`. A period in days starts on the day after the event and includes its last day.
- Orders, service, notices, decisions, transfers, appeals and payments are closed registers: an event that is not listed did not happen. Evaluations stay open.
- Record the first valid service of an order on each person.
- Dates fixed by other instruments are inputs: the start of Amendment 116, the oil operator's starting day (254טז), the start of the 1966 amending law (269א, 277ו) and the three determining days for the coasts (second schedule, 1).

## Reading by section

### Sections 1–99 (p01–p11 and road)

* 1–6ב: relatives, thresholds, website duties and transfers of powers are derived from dated events.
* 7–40: terms, holdover, composition, delegation and appeals.
* 41–60: quorum, ties, notices, absences and minutes. A decision binds at once, and appeal periods run from publication.
* 61–62ב: competence follows the subject, the measured size and the type of committee.
* 63–70ט: 63 lists permitted subjects. Sections 65–68 and 87 are only marked as repealed.
* 71–76ד: every step in 76ג has an opening day and a completion day. A corrected plan reopens the step. Changes under 76ג1 are recorded one by one, and one change outside the list blocks the plan.
* 77–99: interim conditions end at the earliest event. A chair who is late keeps the power to deposit.
* External: regulations, orders, section 188, the schedules and the Clean Air Law. Planning justification, reasonable proportion and public need remain open.
* Holidays that move a last day are not modelled.

### Sections 100–233 and 196א (p12–p22)

- A duty to act "at the end" of N days takes effect on the next day. An appeal "within" N days includes day N.
- 178–187: a court order to stop needs the last permitted day to have passed. Before it, 184 applies.
- 190(א)(1): the four tenths include land taken earlier from the same plot. 190(א)(4): valuation is on day 60 exactly.
- 195(2): a price above cost plus betterment is not a valid offer.
- 196א: part p20 was kept unchanged.
- 197–202: sections 201 and 202 deny payment for one building or loss, not the whole claim.
- 202ט: removal from the list needs a recorded failed condition. Missing evidence of practice does not remove anyone.
- 219–223: every time window is measured on the day of the affidavit or instruction.
- 222: a filing that stays execution replaces the affidavit as the start of the 60 days. A court extension adds its own last day.

### Sections 234–280 and the schedules (p23–p32, levy, principal)

- 234–254: each order has an addressee, a day of service and a deadline. Continuing fines count per person and day. A deferral longer than a year counts only to the end of the year.
- 254ד–254יז: an authorization ends on the last day before two or five years are complete.
- 261, 265, 266ג–266ה: notices are tested against the day work starts or ends. The duty to remove an antenna ends only on removal.
- 266ו: a plan rejected by the planning body no longer counts as filed. Late work leads to a new discussion, not to expiry.
- 269א–280: the law began on 12 February 1966.
- First schedule: silence of the subcommittee for 30 days frees the plan from approval. Silence on a road plan for 60 days counts as approval.
- Second schedule: silence of the coast subcommittee has the opposite effect, so approval is needed.
- Sixth schedule: age, lease years and the 20-year period are computed from dates. All flats in one compound must pass to the same person on the same day. The seventh schedule lists no lottery breach, so 14(א1)(3) has no effect in this text.
- Third to fifth schedules and levy: earlier reviewed rules kept.

## Questions for review

1. 86(ב),(ד): the applicant meets the conditions ten days after the period ended, and the institution has not decided to act itself. Is the deposit decision still void after thirty days? The draft says yes. `p11-conditional` shows the case without late compliance.
2. 76ג(8),(10): the forwarding notice appears in four newspapers on one day and in the fifth on the next. Do the sixty days start on the first or the last day? The draft uses the last. `p10-transfer`.
3. 62א(א)(ו1): a decision is made on 1.6.2028 itself. The draft treats the powers as still in force on that day. `p07-gates`.
4. 47: an interested member votes before learning that the item concerns them. The draft excludes the member regardless of knowledge, and knowledge only starts the duty to notify. `p05-members`.
5. 34, 38(ג): a fifth of "all members" must ask for a matter to move to the plenum, and members were added for this matter. The draft counts them. `p04-decisions` shows an ordinary committee.
6. 221(א), 223(א): a home finished seven months ago and never occupied. The draft tests only occupation, so an order is possible. Does the six-month limit also apply to homes? `p22-demolition`.
7. 119ד(א5): the panel decides late on an indemnity. The draft leaves the full indemnity in force. Is that the sanction? `p13-indemnity`.
8. 157ב(ג): a refusal given after five working days and before ten. The draft still deems the start approved. Should a late refusal stop it? `p16-start`.
9. 158נז(ב): a complaint about excess topics within six months but after the completion certificate. The draft rejects it. Do both limits apply? `p18-authorised`.
10. 198(ה)(1): the 45 days to ask for a deciding appraiser have no stated start. The draft counts from the committee's decision, not its service. No record shows this.

Section 202י(א) cites suspension under 202ו(ג), but the text has it in 202ו(ב). The draft takes the status as an input.
11. **234, 236 and 243(ו).** A tenant lives in a flat used without a permit. May the court address the closing order to the tenant, who cannot be charged? The draft says yes (`p23-offences`).
12. **254ג(ב)(1).** The prosecutor gives the 21-day notice before the time to demolish has ended. The draft lets it count, and the authority may act once both periods end (`p24-sentence`).
13. **261(ה).** The district planner approves a road, the local engineer objects and nobody refers the dispute to the chair within 30 days. The draft treats this as no decision, so the permission is deemed given (`p25-permission`).
14. **Second schedule, 6(ג)–(ה).** The coast subcommittee is silent, so approval is needed. Do the plenary's 90 days start without a decision? The draft says no, so the file does not pass to the National Council (`p28-coast`).
15. **Sixth schedule, 5(א)(2).** Rent rises on 1 May 2027 and again on 30 April 2028. "Once a year" may mean twelve months or a calendar year. The draft uses twelve months and forbids the second rise (`p32-owner`).

## Sources

Latest draft • SH 3577 §2 • amendment 171

Language models prepared these rules and checks. No lawyer has reviewed them. The chapter review covers §196A, third schedule §19(b)(15) and the connections described below. It gives no whole-law rating.

Gazette pages checked: SH 3576 cover and p. 1050 §1(1)–(3), SH 3577 cover and p. 1052 §§1–2, both enactment footnotes and both page boundaries. Compared full issue images rendered with pdftoppm with the official Knesset PDF extracts. Additional print checks below.

### Publication and application

- [SH 3576](https://fs.knesset.gov.il/25/law/25_lsr_14308432.pdf) · [archive image](https://olaw.org.il/laws/law-3576.pdf) · bill 2240465. Amendment 170 is §1 in full. The printed footnote reads י״ד באב התשפ״ו (28 ביולי 2028). A magnified image confirms the 8. The Hebrew date matches the explicit 28 July 2026 pair in SH 3577, one day before the shared 29 July 2026 cover date, ט״ו באב התשפ״ו. The enacted field therefore uses 2026-07-28. No independent corrigendum identified. The Gregorian year in that footnote is a source discrepancy.
- [SH 3577](https://fs.knesset.gov.il/25/law/25_lsr_14308443.pdf) · [archive image](https://olaw.org.il/laws/law-3577.pdf) · bill 2240475. Enacted 2026-07-28. Municipalities Ordinance amendment 163 §2 is Planning amendment 171. Its statutory citation expressly points to p. 1050. Section 1 changes only the Ordinance. Its municipal levy window from 1 June 2026 through 31 December 2030 does not govern §2.
- Both published 2026-07-29. Neither sets a different general commencement. Use publication for commencement. The print order is SH 3576, then SH 3577. No distinct intraday commencement is established. Both editions include §6(ה)(1),(5) commercial as well as employment land and §6(ה)(6) submission through 31 December 2029. Check the plan submitted to that subcommittee and the submission date independently of approval. The Interior Minister must report annually to the Knesset Interior and Environment Committee on implementation, approved plan and housing unit counts and changes to permitted total floor area for employment or commerce. No particular reporting day is supplied there.
- Only the later text adds third schedule §19(ב)(15). Treat the one year from commencement as 2026-07-29 through 2027-07-28 inclusive for the first reading, subject to legal review of time computation. Identify improvement in the same land caused by construction of the agrivoltaic facility. Test the relevant liability event separately from realization and collection. An ordinary solar installation needs independent grounds. The new item does not determine other §19 exemptions.

### Consolidation and coverage

[Wikisource contributors, oldid 3099041](https://he.wikisource.org/w/index.php?oldid=3099041), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), pinned mirror 714bd03fb8789e3d4cb096028027253a88a6d5e9. Derived Hebrew transcription. Removed Markdown, editorial corrections, unrelated regulations and amendment annotations. Retained temporal applicability labels, repeals and expiry markers. Normalized nested numbering, reference delimiters, schedule headings and punctuation. Adjusted figures in commentary on §198 are excluded. Check the applicable index and fee instrument separately. The mirror notes ministerial transfers in י״פ תש״ף 6344. Preserve the named statutory office and check the authority actually competent at the decision date separately.

Both snapshots parse as all 551 main section identifiers in source order plus a1–a8. Schedules 1–6 retain 17, 13, 26, 17, 8 and 19 internal numeric headings respectively. Schedule 7 retains both part captions. Schedule 8 retains all four parenthesized sites. The sole text difference is schedule 3 §19(ב)(15). The initial snapshot was derived by removing exactly that line from the pinned reading after checking the two independent published amendments. Check §1 and the specific chapter definitions for each authority, plan, parcel, permit, building and party. Match evidence and deadlines to the same proceeding. The text alone cannot establish authority appointments, service, approval, valid orders, plans, surveys or valuations.

Of 168 inventory links these drafts represent the last two type-2 publications only. The 166 earlier links, including original bill 148917, remain historical reconstruction work. Bounded checks do not certify every earlier amendment, order, cross-reference, extension or regulation. Formal legal and executable model review remain separate.

### Earlier print checks and timing

- [SH 467](https://olaw.org.il/laws/law-0467.pdf), cover, pp. 307 and 350. Original title and 12 August 1965 publication. Section 279 starts the original act after six months. Section 280 concerns publication. Neither imposes a six-month delay on the 2026 amendments.
- [SH 2450](https://olaw.org.il/laws/law-2450.pdf) p. 538 end of §76 and [SH 2688](https://olaw.org.il/laws/law-2688.pdf) p. 151 §7. The original seventh schedule was a heading and caption. Amendment 120 replaces its heading with references and part A and B captions only. Require evidence of listed violations under an applicable order for §158לב and schedule 6 §14 where specified. No list inferred from the captions.
- [SH 3510](https://olaw.org.il/laws/law-3510.pdf), pp. 350–352 §§1–3, p. 358 §13 and pp. 370–372 §42, extracted text and image check of p. 351. Section 2 delays §1(1)–(3),(7)(ב),(8) until 2027-01-01. Respect the five markers in §§145(ב3), 157ג, 158טו, 158כב and 158כט. Other amendments include schedule 2, guarantee providers, national infrastructure plans and §151. Section 3 repeals temporary amendment 156.
- [SH 3521](https://olaw.org.il/laws/law-3521.pdf) p. 523 §64. Temporary §119א2 runs from 28 February through 31 May 2026 with an extension power. Mirror marks expired. Check any extension separately. [SH 3565](https://olaw.org.il/laws/law-3565.pdf) p. 848 §13 confirms §12ז(5) jurisdiction over fuel infrastructure claims.
- [SH 3572](https://olaw.org.il/laws/law-3572.pdf) pp. 1030 and 1035–1036 §§111,138. Amendment 169 changes communications references in §§1,145,202ב,261,266ג,266ג2,266ו. Section 111 is outside the early commencement exceptions. Retain the existing terminology for both July 2026 editions and recheck two years from publication on 28 July 2028.

### Source reconciliation

- Prior publication 2203070, SH 3182 p. 626, 19 March 2024. The [printed issue](https://olaw.org.il/laws/law-3182.pdf) shows amendment 152 §§1–2, changing §2(ב)(2) to 13 (the mirror still reads 12, corrected in p02current and tested by p02Thirteen) and adding §7(א1) concerning the northern and southern district committees. This is one of the 166 outstanding historical links.
- Independent mutations restored the superseded count of 12 and removed the temporary exemption from the later bridge. These failed p02Thirteen and planningBridgeInside respectively. The split manifests were verified against the exact edition bytes.
- [SH 1544 pp. 482–483](https://olaw.org.il/laws/law-1544.pdf), amendment 43 §139(5), explicitly replaces first schedule §9. The second heading and the former three-month district notice in the mirror therefore drop out. Retain §9(ז) notice to the planning institution. The corrected chapter p28current removes that obsolete route and tests which institution receives notice.
- [SH 3126 p. 271](https://olaw.org.il/laws/law-3126.pdf) prints §266ו(ב)(1)–(5) and (ג) once. Removed one verbatim duplicate of this sequence. All three source corrections apply identically to both July snapshots. The original working fragments remain available for comparison.
