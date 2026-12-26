# Sick leave for a partner’s pregnancy and childbirth

Language models wrote these rules and tests. No lawyer has checked them. All legal results concern the **15 July 2014 wording**. Check `הנוסח_בתוקף` for the absence or other relevant day. A later inquiry does not bring an earlier absence into this edition. Its negative answers do not decide earlier rights.

## Absence (§§1 and 4)

Name the worker, employer, partner, absence and causal events. The State is an ordinary employer. List actual absence days separately for each job. Split episodes when causes or regulatory findings change. Test employment and partnership on the absence day. Testing partnership at birth instead could cover absence after the partner died in childbirth and exclude a relationship begun after delivery.

* Give the full partner list for the worker and day, or affirm `אין_בת_זוג` for an empty list. Without either, status remains open. Deny one woman’s status without a list via a negative `בירור_זוגיות_בהיעדר_רשימה`. A negative entry in a closed list cannot certify completeness.
* Date treatments, examinations and births separately. Name the woman giving birth. Mark unrelated event kinds with `אירוע_אחר`. An event can differ in date from the absence but must have occurred by inquiry. For an undated event, give any known kind, woman and bounds on occurrence. An affirmation of `התרחש_עד_הבירור` carries forward. A denial covers earlier dates. Missing kind or time stays open within these constraints. A single event cannot be recorded as both a test and a birth or as births by two women.
* Supply findings under the external rules, including exemptions, at each inquiry. Proof and necessity must concern the same woman and cause. Notice must concern the right worker and employer. Missing findings, worker status and pregnancy connection remain open. Event and posting lists are otherwise complete. Mark uncertain entries with `משתנה`.

## Accounts (§1)

Ask for additional whole days by episode or employer, absence year and inquiry day. Only the worker’s account at that employer qualifies. Give its remaining balance after postings at inquiry. A missing balance is open. An absence-day balance could exclude later accrual. Fractions, pay and accrual calculations are outside this model.

* List actual postings by worker, employer, absence day and posting day in `נזקף_אצל`. For an unidentified employer use `נזקף_יום`. List all jobs missed that day. Record any identifications or exclusions with `שיוך_זקיפה_לא_מזוהה`. A single remaining job receives the debit. If multiple sources remain, individual answers can stay open. Identify each debit for joint account questions because separate open attributions need not agree. Older disjoint days may be batched by worker, absence year and posting date. The engine cannot detect duplicated batch days.
* Count one calendar-year quota per worker, each date once. A work year might keep December and January together. Separate employer caps could allow another seven after a job change. Record advance debits individually. They count once both dates arrive. Counting final debits immediately could reserve future dates against earlier claims.
* No repeat debit at the same employer. Leave `פרשנות_הדין(זקיפה_מקבילה_בשתי_עבודות)` open or choose a reading for another job. On the permissive reading an already counted date takes no extra place even at seven. The numerical checks `במכסה_השנתית` and `ניתן_לנצל` concern **new** dates. Entitlement accounts for overlap. Queries do not book days.

## Other provisions

**§2.** The Minister’s duty covers proof of pregnancy and birth, necessity for each and worker notices to the employer. List subjects, committee approvals, making and lapse. Give each fresh enactment a new identity, including after repeal, to avoid carrying over earlier approval. Approval by adoption day counts. Later approval alone does not cure defects on this reading. Earlier approved rules continue until lapse. The outstanding-duty question assumes a complete register and does not adjudicate consequences for employees.

**§3.** Identify each vested worker right under law or agreement by day, including rights surviving termination. Preservation implies no amount or double recovery. **§5** assigns implementation separately.

Use YYYYMMDD dates and include a date per year for `tools/calendar.law`. Many unsettled findings can exceed engine limits.

## Checks

The first independent translation matched all 44 determinate or open answers. One disputed case uses calendar years. Number 13 could not query the spouse’s account. After seeing the answers we added that query and controls in `account.facts`. A model reader found lost advance debits allowing duplicate or eighth days. We reproduced and corrected both in `advance.facts`.

Another reading prompted account-specific postings, the open multiple-job interpretation and open omissions. See `jobs.facts`, `unassigned.facts`, `missing.facts` and `undated.facts`. We recorded an explicit negative partner finding for the sister in case 6 and marked fishing as another event in case 7. A further independent reading found four unnecessary open answers. We corrected the carry-forward of occurrence, the identity of an undated event and the attribution of a debit to the sole remaining account. See `when.facts`, `identity.facts` and `sole.facts`. The original questions and expected answers are unchanged. The revised records are regression tests. The initial score describes only the earlier model.

## Source reconciliation

Knesset law 2000163. Checked all five sections against [the original scan, SH 1744 p. 222](https://fs.knesset.gov.il/15/law/15_lsr_300225.pdf), published 6 July 2000, and [Wikisource revision 2934232](https://he.wikisource.org/w/index.php?oldid=2934232). The second section is numbered 2 on the page despite OCR errors. Omitted editorial amendment markers and signatures.

[The 2014 amendment, SH 2459 pp. 600 and 604](https://fs.knesset.gov.il/19/law/19_lsr_306572.pdf) is shared across statutes. The message excerpts the three applicable substitutions in §1(1), (2), (6) and schedule item 34. Only §2 and §4 change here. No separate commencement clause. Applied the publication date under §10(a) of the Law and Administration Ordinance, as described by the [Knesset drafting guide](https://main.knesset.gov.il/About/Departments/LDInstructions/Leg15112022.pdf#page=44). The current text applies from 15 July 2014. Earlier wording and ministerial rules remain separate.
