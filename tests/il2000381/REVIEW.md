# Water Law 1959, first approximation

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

[Pinned text](https://he.wikisource.org/w/index.php?oldid=3017649), CC BY-SA 4.0, a consolidated current edition. [S.H. 3510](https://fs.knesset.gov.il/25/law/25_lsr_12846788.pdf) was checked on its cover, p. 350 and p. 376 §§50–51. [S.H. 288](https://olaw.org.il/laws/law-0288.pdf) p. 188 §§157–158 restored four integrated clauses. Older amendments were not replayed. Neutral captions stand for repealed and deleted sections. Section 51 of amendment 32 is a transition rule and is formalized with §48.

The law is in 21 parts under `il2000381.units/`. `tools/reslice.py il2000381 --sync` joins them into `rules.law`. Each facts file names its part.

## How to supply records

* Days are YYYYMMDD. The order of events within a day is not recorded.
* An order, permit, licence, plan, tariff or set of rules is a document. Record its kind, giver, day and addressee. A refusal is a separate document.
* Offices are recorded by the days on which a person began and ceased to serve. The director's powers are tested on the day of the document or act.
* Council, committee, minister and government approvals are separate dated events.
* An appeal and a stay are separate events. Filing an appeal stays nothing by itself unless the section says so.
* A quantity or sum has one value for one bill, licence or document. Agorot, shekels and cubic metres have separate units.
* The transfer of a bill between director, national authority, municipality and consumer is recorded with its creditor and debtor in that order of parties. Follow the parameter order in the declaration.
* In `build`, record the first day of a plan's effect after it has been tested in `planning`.
* A sanction is identified by the violator and the act. Continuing days are counted once for each act.
* An offence under §156 is recorded by section. The warning must concern the same section.

## Reading by section

* **§§1–20, 9א, first schedule.** Public ownership, recognised purposes and personal rights are separate findings. Preservation orders are the director's. Self-help follows an uncured order, except for immediate danger.
* **§§20א–20כו.** Pollution bans, clean-up orders, permits, private complaints and fines are separate. Aggravated pollution has its own fines.
* **§§21–35א.** Production and supply need a licence valid on the day, for that source, person and quantity. Cancellation requires the grounds and warning stated in the law.
* **§§36–44.** Rationing needs a declared area and published rules. Compensation is a separate right with its own exclusions.
* **§§44א–44כג.** Injection needs its own licence. Payment for it and reduction of quantity can each be challenged.
* **§§45–61.** The national authority and regional authorities are appointed separately. Supervision and correction bind the appointed body on the relevant day.
* **§§48(ב)–48ב and transition.** The national authority charges and pays through licence holders. The municipal collection route during the transition runs from 31 March 2026 to 30 March 2028.
* **§§62–76.** The council approves a plan only after the planning committee, publication, the objection period, a hearing of each timely objection and planning approval. A government approval can replace that of the district committee. A change that harms rights cannot be exempted from publication.
* **§§77–89.** Entry, permanent seizure and seizure of a source are separate powers. A protected dwelling and a business each block eviction until their own condition is met. The temporary restriction ends after two years, or one year for land added by a change. Removal costs fall on the builder or planter, not on the owner as such.
* **§81.** Record each loss of access caused by the plan or its execution and each installation that restores free access to that owner’s land. In `build-access.facts`, Dan gets a replacement route in April. When the next phase cuts off that sole route in May, the authority owes him access again until it installs another route in June. Installation on the day access is lost counts as restoration. The draft leaves the reasonableness of the time taken for review.
* **§83(ב).** The warning must be given after the authority is late. The draft does not count an earlier warning.
* **§§90–95.** Each head of loss is a separate right. The five years run from the later of the cause and the plan. They do not apply to permanent seizure.
* **§§96–108א.** Supply outside the area needs a permit or order for at most three years, or council approval. A transfer agreement needs court approval and publication before it takes effect.
* **§§109–114א.** A tariff needs a hearing and must reflect the cost of its service without cross-subsidy. These two are open assessments. A municipality that paid 80% of a bill is protected from disconnection unless three bills are unpaid and the debt reaches 60% of their average.
* **§112א.** The basket is tested as 35, 15 and 50 parts of three recorded changes. Decreases are not measured.
* **§§115–124ז, 130, 138, 139, second schedule, §103.** Repealed or deleted. They found no new duty. Debts from before the repeal are not decided.
* **§§124ח–124י.** The draft decides whether linkage and interest are owed. It does not calculate them from the published index.
* **§§124יא–139.** Council decisions need three members including the director, a majority of those voting, and five serving members. Defective appointment does not exclude a vote. A public representative with a connection to the matter is excluded.
* **§§140–150א.** Three sit in the tribunal, except for an agreed settlement and interim orders. The register is evidence that can be rebutted.
* **§§150ב–150טז.** Amounts are before annual indexation. Silence turns the notice into a demand when the argument period ends. The same act carries one sanction. An indictment blocks a sanction, and a notice of intent blocks an indictment unless new facts emerge.
* **§§150יז–150כג.** Each inspection needs appointment, qualification, duty, badge and certificate. A dwelling needs a court order. Preservation work also needs a concern and an instruction from the director or an authorized senior officer.
* **§153.** Where the tribunal may stay an act, five full days pass after notice. An act done without notice stays suspended.
* **§156.** Amounts are the original lirot. No conversion is made. A second offence is an offence against the same section after conviction for it.
* **§160.** Balancing fund charges stop with periods from 1 January 1999. The interim coastal charges are recorded in tenths of an agora, before updating.

## Questions for review

1. **§§20ב(ב), 20יא(א).** A person discharges treated waste into a stream under a permit. Section 20יא(א) says that an authorized act is not water pollution. Does it also lift the separate ban on discharge in §20ב(ב)? The draft says yes.
2. **§107.** Notice is published on 1 March and names 1 June. Does the transfer take effect on 1 June, or thirty days after it? The draft chooses 1 June. See `compense.facts` for the ordinary period.
3. **§§97(ב), 99.** A plant supplies exactly 10% of its output outside its area for four years. Section 97(ב) covers less than 10% and §99 covers more. The draft finds neither route. See `outside.facts`.
4. **§150כא.** An inspector digs to expose a hidden source without an instruction from the director. Is exposure one of the acts that need authorization, or is it exempt together with closure for excess quantity? The draft requires authorization.
5. **§112(ב).** The council sets 3.00 shekels for a ritual bath although the cap is 1.61. Is 1.61 payable, or is there no valid tariff? The draft makes the cap payable. See `tariff.facts`.
