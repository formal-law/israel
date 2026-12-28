# Income Support Law, 1980

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Consolidated text: [pinned revision](https://he.wikisource.org/w/index.php?oldid=3073764), CC BY-SA 4.0.
* This edition: [SH 3404](https://fs.knesset.gov.il/25/law/25_lsr_6191628.pdf) pp. 504–507, passed 31 March and published 2 April 2025. In 5(א)(3) the broken references to rows 7 and 8 are restored by their labels.
* Original law: [SH 991](https://olaw.org.il/laws/law-0991.pdf). Sections 28–29, which changed other laws, are restored from pp. 36–37. Earlier changes were not reconstructed separately.

## How to supply records

* Repeat daily conditions on each day queried. Record events on the days they occurred.
* For §21(c), insert a demand ID between holder and date in both complete event lists. Each ID fixes the authorized employee, claimant or recipient, and details sought. Link full replies to that employee to every demand covered. Mark disputed deliveries explicitly.
* Couples, children with the claimant, the day of retirement age, residence and the claim are recorded. Age, family composition, column and rate are derived.
* Under §1, record a guardian with the claimant first and child second. Include a former guardian whose appointment ended solely because the child turned 18. The input records that finding without a separate date or reason. For a nonparent, the record must also establish permanent residence with the claimant and the imported §238 criteria in paragraphs (1)–(5). The [guardian record](guardian.facts) counts one of two 18-year-olds living with Ruth. Her appointment for the other child ended for an independent reason.
* For §2(a)(5), record the child first and each parent second, including a parent without custody. A single spouse entry in either order suffices on the day in question. Notices identify the selected person and date, so the draft cannot distinguish separate elections involving that person across different couples or children.
* Rates are in hundredths of a percent of the basic sum: 4214 is 42.14%. Deductions are in hundredths of a percent of the average wage.
* Record income after the deductions of 12–12ב as one sum. The deduction rules give the percentages but do not calculate that sum.
* For travel, record the month's situation and the totals of the claimant and spouse together: departures, days in the year, days up to the end of the month.
* A vehicle of a child who lives with the claimant is recorded as the claimant's.
* Leave capacity for work, suitability of a job, justification and influence on the benefit unrecorded when they are disputed.

## Reading by section

* **1–2, first schedule**: who qualifies, by age 25, by a listed ground, or earlier by a row of the schedule.
* **§§2(a)(5) and 4.** In [parents](parents.facts), Dan and Ruth share an older child. Without an election, Dan qualifies through the toddler in his custody when Leah is the other parent. When Ruth is the other parent, the default favors the mother. Ruth must still meet §2 for Dan to qualify under §4 absent an exception. In June she fails that test in both cases. The change concerns parents recorded for that particular child. Whether a guardian alone counts as a parent for §2(a)(5) remains open for review.
* **3–4, 9א**: exclusions, refusal of work, terror convictions, the spouse's own qualification, vehicles.
* **5–8, 30א, second and fourth schedules**: rate by family and column, the higher rate of a couple, supplement for women from 62, limits on the sum paid.
* **9–12ב, third schedule**: what counts as income or property, and the deductions.
* **13–14ב**: claims, period of payment, absence from Israel, heating grant.
* **15–22**: death grant, compensation, information duties and offences.
* **§21(c).** [Demands](demands.facts) tests overlapping requests. A reply after day 30 answers the request but leaves a missed deadline in the holder’s aggregate result. The deadline excludes the demand day and concerns §21(c) alone.
* **23–32**: protection of the benefit, courts, regulations, financing, earlier recipients, commencement. The amendments of 28–29 are stated only where they still work as rules.

Not worked out: annual indexation of the basic sum, net income in shekels, the child sum subtracted in columns א and ג (only its application is stated), the contents of the imported sections of the National Insurance Law, and the six-month limit for an orphan kept by relatives in row 1(ב1).

`tools/audit_measurements.py` lists no flags.

## Questions for review

1. **3ג(א) and 6(ה)(2)**. A woman's husband was convicted of a terror offence and is not entitled. One provision says he is not counted as a spouse, the other gives her the couple's rate less 7.5%. The draft ignores him when it tests her entitlement and uses the couple's rate less 7.5%. Record: `terror`.
2. **3ג(ב)**. A sentence of ten years ends on 1 March. Is the released prisoner still excluded on that day? The draft says yes. Record: `terror`.
3. **2(א)(5)(ב)**. The six-month limit applies when the parent who does not claim is a registered job seeker. The draft applies it when either parent is registered on the day of the new notice, and an early notice has no effect. Record: `toddler`.
4. **14א(ג1)(2)**. Retired people were abroad for 80 days in the year. The draft denies only the months in which the total had passed 72 days by the end of the month. Record: `abroad`.
5. **7(ג)**. One spouse is under 55 and the other is not. The draft exempts the couple from the determining sum because one exempt spouse is enough. No record shows it.
