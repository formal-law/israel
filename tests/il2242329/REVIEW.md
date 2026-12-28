# Economic Plan Law (Legislative Amendments for the 2026 Budget Year)

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

[SH 3510](https://fs.knesset.gov.il/25/law/25_lsr_12846788.pdf) pp. 350–411, bill 1046680, enacted 30 March and published 31 March 2026. The [pinned Hebrew text](https://he.wikisource.org/w/index.php?oldid=3002793) (CC BY-SA 4.0, mirror 714bd03fb8789e3d4cb096028027253a88a6d5e9) marks incorporated changes by reference, so an earlier pass restored their wording from the enactment and adjusted spacing, punctuation and margin captions. It compared §§1–55 with the Knesset PDF by extracted text and word counts, and looked at rendered pp. 350–357, 366, 368–377, 387 and 411. Counts cannot show errors of order or punctuation. Only the original publication is linked.

The law amends about forty others. The rules cover what this law inserts or changes. Unchanged conditions of the amended laws, and their history, belong to those laws. The target provisions were read for §§7, 9, 31, 42, 44 and 50 in the amended texts of this repository.

## How to supply records

Each part is loaded alone. Start a facts file with `# slice il2242329.slices.json PART`.

| Part | Sections | Records |
| --- | --- | --- |
| `a1` | 1–6 | `planning`, `coast`, `contracts`, `contract-end`, `police` |
| `a2` | 7–8 | `fire`, `fire-dates`, `defence` |
| `a3` | 9–11 | `estates`, `estates-owners`, `estates-transition`, `estates-periods` |
| `a4` | 12–37 | `guarantees`, `guarantees-homes`, `ministries` |
| `a5` | 38–46 | `infrastructure`, `infrastructure-sites`, `infrastructure-committee` |
| `a6` | 47–51 | `reports`, `reports-knesset`, `water` |
| `rd` | 52–53 | `rd-*` |
| `bank` | 54–55 | `bank-*` |

* Days are `YYYYMMDD`. Lists of acts, offices, licences and notices are closed: what is not listed did not happen. Evaluations are open.
* A document (order, regulations or determination) has one identifier. Each participant who makes, consents to, requests, consults on or approves it has a dated entry.
* A state that can stop and start again has one entry for each start and each stop.
* Measured numbers are closed, one per item. Where a number is missing, an open finding “by other evidence” is read instead. Control definitions such as `חסרים_נתוני_דוחות` report missing company reports.
* Voting power and rights to appoint directors (§8) hold for all days of a record. If they changed, use two records.

## Reading by section

* **Commencement.** There is no general clause, so publication is assumed. §2 defers listed committee approvals to 2027, §6 the police order, §37 chapter 6 to 30 September 2026 and §48 employer reports to 2030.
* **§1.** Regulations without a required approval gain effect when the approval arrives. The building checker's finding replaces an environmental approval. Silence in the permit information does so only for a requirement in a plan. The coastal chair must hold office on the day of decision, and day seven is in time. A plan received before publication follows the earlier text.
* **§§4–6.** A special contract needs complete regulations in force. An occupation order needs one of five grounds and binds only officers who started in the occupation after it.
* **§4.** Record each instrument made and ended even if authority at signing is disputed. For each ending, add the governing regulations and signing date between the officer and end date. Use one instrument per officer, regulation set and signing day. A joint ending can have several entries on the same day. At day's end only a contract made with authority and still in force supports coverage. [Contract endings](contract-end.facts) checks that ending a premature May instrument cannot cancel a valid July contract. A replacement can also start on the day an earlier instrument ends, even if the earlier authority remains unresolved. Whether a termination is effective requires evidence.
* **§7.** The issuer of a certificate is tested on the day of issue. Failing the foreign standard is no offence, but failing to hold a required certificate can be. The minister's duty to make regulations continues after the deadline. Items left in the Third Schedule lapse after 1 July 2027, or after a valid postponement, unless replaced in time.
* **§8.** The 40 percent test averages the three annual rates. Revenue must exceed five billion shekels in each year. Subsidiaries chain through further subsidiaries.
* **§§9–11.** Four routes to the state are separate: court order after located owners stay passive, ten years, the short route for low value, and land. Search must begin a year, nine months or eighteen months before the period ends. Only property already past its period at commencement gets two years (§11). The threshold follows later orders and yearly updates if recorded. The owner's right survives the transfer, and the form of recovery depends on whether the state still holds the asset.
* **§§12–37.** One definition serves the ordinary destinations. §17 adds three licences, §31 requires an extended licence and compliance with stability rules, and §§34–35 also name banks. Bank guarantees at the other destinations follow the earlier law and are not tested. A licence is tested on the day the guarantee is given.
* **§§38–46.** Percentages and areas both limit a planning change, the lower one deciding. The remaining conditions of §76ג1 are external. Committee members by office, appointed members, deputies and earlier appointees have separate clocks.
* **§§47–51.** Each payroll line and each of the two items is a separate duty. From 2030 until the conditions are met there is neither a duty nor a power to ask. A municipality without a water company can be collected from after both approvals, for its separated water economy, or fully after it misses the separation date.
* **§§52–55** contain two complete laws, il2242327 and il2242328. Parts `rd` and `bank` repeat the current rules and records of those titles with parent citations. Their reviews give the readings and further questions. A change there must be copied here.

Left out or external: technical renumbering (§1(10)(ב), parts of §§26, 40 and 44), the update procedure of §39(1), the amounts, interest and costs of §9(2)(ו), the text of the bank supervisor's and capital market rules, other changes to the Sale (Apartments) Law in §31(4)–(9), guarantees under §30(3), and what survives the repeal in §3.

## Questions for review

1. **§9(2), subsection (ג1)(2).** The administrator filed the report but the court has not approved it. Must the transfer wait? The words that made approval follow the transfer were deleted. The draft makes the transfer due on filing (`estates.facts`, first plot).
2. **§11.** Land managed for 16 years at commencement, with no search begun. Is the period “in those subsections” 25 years, or 15 as §10 reads it for seven years? The draft uses 15 and so gives two years to begin (`estates-transition.facts`).
3. **§36 and §37.** Ministries have six months from publication, yet the chapter itself starts at that same moment. Is a ministry in breach on 1 October 2026? The draft gives §36 its own clock from publication and says yes (`ministries.facts`).
4. **§6.** Must the minister's order name exactly the later of the two dates, or may it name a later day? The draft accepts any day not before it. `police.facts` tests the earlier bound only.
5. **§7(3).** The commissioner decides that accredited laboratories certify a standard. May an approved laboratory still do so? The draft reads “unless” as replacement and says no (`fire.facts`, last question).
