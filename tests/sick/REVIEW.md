# Sick leave for a partner’s pregnancy and childbirth

Language models wrote these rules and tests. No lawyer has checked them. All legal results concern the **15 July 2014 wording**. Check `הנוסח_בתוקף` for the absence or other relevant day. A negative answer for 14 July 2014 means this edition gives no entitlement for that day, even on a later inquiry. The earlier wording may give one. For an episode crossing the boundary the count includes only days in this edition.

## Absence (§§1 and 4)

Name the worker, employer, partner, absence and causal events. The State is an ordinary employer. List actual days away separately for each job. Split episodes when causes or regulatory findings change. The text ties the entitlement to the worker’s absence. On that reading, employment and partnership are tested on the absence day. Testing partnership at birth instead could cover a subsequent absence after the partner died in childbirth and exclude a relationship begun after delivery.

* Give a full partner list for each day, or affirm `אין_בת_זוג` if empty. Otherwise status stays open. Deny a particular relationship without a list via a negative `בירור_זוגיות_בהיעדר_רשימה`.
* List all causes. Without a list the link to recorded events stays open in `בירור_הסיבה_בהיעדר_רשימה`. Mark unrelated kinds with `אירוע_אחר`. Treat a test, treatment and birth separately when causation, necessity or evidence differs. If a common admission covers both a dated treatment and a later birth, the birth cannot erase the treatment.
* This model tests completed absences and events. Travel today for tomorrow’s examination can qualify once the exam happens. Another reading would recognize travel or labour before the event if causation, proof and necessity are established. The statute does not settle approval of planned leave. For undated events give any known kind, woman and bounds. An affirmation of `התרחש_עד_הבירור` carries forward and a denial covers earlier dates. One undated event has one kind and at most one woman giving birth. When the event was either a test or a specific woman’s delivery, bind the alternatives to opposite values of the same key. For more complicated alternatives, explicitly rule out other women.
* Supply external findings, including exemptions, for each inquiry. Proof and necessity concern the same woman and cause. Notice concerns that worker, employer and absence. Missing findings, worker status and pregnancy connection remain open. The text does not say how defects in rulemaking affect employees. Assessments under §1 are independent of the regulation inventory under §2.

## Accounts (§1)

Ask for additional whole days by episode or employer, absence year and inquiry day. A denial of a second debit says nothing about whether the first was lawful. Only that worker’s account at that employer qualifies. Give its balance after postings at inquiry. This measures what can be charged now and allows later accrual to cover an earlier absence. Measuring accrual at absence could exclude it. A missing balance stays open. Fractions, pay and accrual calculations are outside this model.

* Supply the complete §1 ledger across all jobs. An empty ledger means known zero use. **If earlier charges might be missing**, affirm `רישום_זקיפות_חלקי` for that worker, absence year and inquiry day. A reported gap persists until `הושלם_רישום_הזקיפות` for that worker and year. The completion date counts as complete. A new report later reopens the issue. A missing posting might cover a claimed date. Leave `יום_נוסף_שנוצל` and `התאמה_לחיוב_חסר` open unless evidence narrows the uncertainty. If exactly one of seven dates is missing, mark slot 1 used and slots 2–7 unused. It can match at most one new date among listed absences. It can also be a date outside the file. A missing debit on an already counted date takes no extra slot.
* The possible matches are computed separately for each inquiry. If several candidate dates compete for fewer unknown slots the rules accept candidates in date order. Each possible subset up to the limit is represented by leaving the candidates open. To constrain which dates are charged, or to carry the same uncertainty across inquiries, give linked varying posting rows instead.
* Give worker, employer, absence day and posting day in `נזקף_אצל`. For an unidentified employer use `נזקף_יום` and list all jobs missed that day. Give any identifications or exclusions in `שיוך_זקיפה_לא_מזוהה`. An unidentified debit with a list of possible jobs comes from exactly one account. Exclusions can narrow the list to one. Supply consistent evidence and use one row per debit. For multiple debits on the same day use employer-specific rows. Older disjoint days may be batched. The engine cannot detect duplicated batch days or contradictory identifications.
* For unidentified debits spanning three or more jobs, give the file order of their absence records in `קודמת_ברשימה` for each pair. Leave `סימון_פנימי` open. These help choose a single source when several possibilities tie. Every unexcluded account remains possible until a source is identified, regardless of file order.
* Count distinct dates in one calendar-year quota per worker. A work year could keep December and January together. Separate employer caps could allow another seven after a job change. A **final debit** counts from posting against the year of absence, even in advance. Waiting until the future absence could authorize an eighth charge. Exclude provisional reservations. For reversals keep separate snapshots before and after correction. There is no dated reversal input.
* No repeat debit at the same employer. Leave `פרשנות_הדין(זקיפה_מקבילה_בשתי_עבודות)` open or choose a reading. On the permissive reading an already counted date takes no extra place at another job. The numerical checks `במכסה_השנתית` and `ניתן_לנצל` concern new dates before checking employment or entitlement. Queries do not book days.

## Other provisions

**§2.** The Minister’s duty covers proof of pregnancy and birth, necessity for each and worker notices to the employer. List subjects, committee approvals, adoptions and lapses. Use separate identifiers for different versions, for same-day replacements and for topics with different repeal dates. Approval by adoption day counts. Later approval alone does not cure defects on this reading. Earlier approved rules continue until lapse. Even for identical wording, a fresh adoption after repeal needs approval on or after the repeal date. Treating committee approval as permanently attached to the wording could give a different answer. A known approved instrument can settle a topic. Finding an outstanding duty requires `מרשם_כללים_מלא` for the inquiry date. Silence leaves that question open.

**§3.** Identify vested worker rights under law or agreement by day, including rights surviving termination. Preservation implies no amount or double recovery. **§5** assigns implementation separately.

Use YYYYMMDD dates and include a date per year for `tools/calendar.law`. Many unsettled findings can exceed engine limits.

## Checks

The first independent translation matched all 44 determinate or open answers. One disputed case uses calendar years. Number 13 could not ask about a spouse’s account. We added that query after seeing the answers. The original score applies only to the earlier model. All revised records are regression tests.

After independent review we corrected advance postings, duplicate charges, attribution across jobs, gaps in evidence and ledgers, linked alternatives for undated events and approval after repeal. We added checks for a shared admission, a missing cause and an incomplete ministerial register. The timing and edition choices above remain disputed.

The original questions and expected answers are unchanged. The records now make the sister’s status explicit in case 6, classify fishing as an unrelated event in case 7 and record the stated completeness of cases 31–36.

## Source reconciliation

Knesset law 2000163. Checked all five sections against [the original scan, SH 1744 p. 222](https://fs.knesset.gov.il/15/law/15_lsr_300225.pdf), published 6 July 2000, and [Wikisource revision 2934232](https://he.wikisource.org/w/index.php?oldid=2934232). The second section is numbered 2 on the page despite OCR errors. Omitted editorial amendment markers and signatures.

[The 2014 amendment, SH 2459 pp. 600 and 604](https://fs.knesset.gov.il/19/law/19_lsr_306572.pdf) is shared across statutes. The message excerpts the three applicable substitutions in §1(1), (2), (6) and schedule item 34. Only §2 and §4 change here. No separate commencement clause. Applied the publication date under §10(a) of the Law and Administration Ordinance, as described by the [Knesset drafting guide](https://main.knesset.gov.il/About/Departments/LDInstructions/Leg15112022.pdf#page=44). The current text applies from 15 July 2014. Earlier wording and ministerial rules remain separate.
