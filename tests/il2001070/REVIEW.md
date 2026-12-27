# Property Tax and Compensation Fund Law, 1961 (il2001070)

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Consolidated text: [pinned Hebrew Wikisource revision](https://he.wikisource.org/w/index.php?oldid=3090566), CC BY-SA 4.0.
* Latest amendment: [SH 3525](https://fs.knesset.gov.il/25/law/25_lsr_12958311.pdf), pages 544–562, enacted and published 2026-05-04. Sections 1–3 were compared with the consolidation: §36ד, chapter 8(3), §61, the separate employee definition for the 2026 damage, and the expiry at the end of 2032 with survival of pending claims. The comparison matched the embedded text with marginal headings, layout and punctuation normalized.
* [SH 3448](https://fs.knesset.gov.il/25/law/25_lsr_8007291.pdf), sections 1–2: chapter 8(2) expires at the end of 2027, and pending claims survive.
* [SH 337](https://fs.knesset.gov.il/4/law/4_lsr_208817.PDF), page 112, §67(4): only sections 6–13 of the 1938 exemption ordinance are repealed.
* §38א keeps a word as printed in the consolidation, without the editorial suggestion there.
* Gaps: earlier amendments were read only through the consolidation. Regulations, orders, adjusted amounts and the minister's adaptations for additional periods are not included. The repealed schedule has no operative provision.

## How to supply records

* Dates are YYYYMMDD, months YYYYMM. The record must contain every day asked about. For silence on a claim it must also contain the day on which eight months end. A control definition in the claim part reports a missing day.
* The law is divided into parts, and each facts file names its part. Persons, parcels and claims keep their names across parts.
* A right in land is one record with its owner, parcel, kind, start and end. A transfer, assessment, objection, debt, damage and claim each has its own identifier.
* One claim belongs to one track, June 2025 or spring 2026, and to one claimant.
* Turnover is recorded for each month in two lists, compared months and entitlement months. A two-month report is entered in one of its two months. A compared month is entered only if it was reported by the day the definition requires. A missing month counts as zero, so a missing entry in the entitlement period increases the fall.
* Every intermediate amount (fixed costs, wage costs, wage share, total, ceiling) must be among the amounts in the record. Otherwise the final amount is not found. If the exact wage amount is missing, the highest listed amount below it is used.
* The rate of the fall is entered in hundredths of a percent. It is rejected if it contradicts the bracket derived from the turnover.
* Open findings mark assessments the law leaves to a person, such as whether circumstances make someone like an owner, or whether the loss came from the war. Without an answer the result is unresolved.

## Reading by section

* **1–3, 39–40, 45, 70.** Ownership, buildings, taxable land, farm land and exemptions are tested on a day or for a tax year. The rate is zero, but liability and the duty to declare remain.
* **11–13ב.** Value on 1 October before the tax year. The grove deduction and the family ceiling for owners since before 14 May 1948 are computed.
* **17–24.** A late declaration ends the duty but not the delay. Correction for a gap starts at 20 percent.
* **26–29.** Silence accepts an objection after the period, including extensions given in time. The director cannot extend an appeal. The committee's composition and quorum are checked.
* **20, 30–34א, 51–56ב.** Due dates, collection from tenants and co-owners, allocation of payments, certificates for registration, refunds and rounding.
* **35–38ב, 61.** Damage, notice, claim, regulations, foreign assets, and the two temporary bans on attachment. §61 is limited to chapter 8 until the end of 2032 and returns to its wider wording afterwards.
* **38יח–38לא (June 2025) and 38לו–38מט (spring 2026).** Exclusions, compared turnover, brackets, fixed costs, wages, ceilings, tariffs, windows for claims, silence, advances, overpayment, fines, objections and appeals. Shared rules carry both citations and differ only where the text differs.
* **38לב, 38נ.** The alternative period leaves out months reduced by maternity grounds or reserve duty. The option to use the twelve months before the first reduced month is not computed.
* **38לג–38לה, 38נא–38נה.** Additional periods, the supplement for individuals, lost rent for whole months, indexation and orders in a home front emergency. For June, §38לג(ב) requires the minister to double the thresholds. This is not applied, and the fall in an additional period is entered.
* **46א–50, 57–60, 64–69.** Powers reserved to the director, entry, secrecy, offences, composition, delegation and transition. An officer of a company is liable unless both defences are proved.
* **Repealed and expired sections.** A demand that rests only on such a section and arose after its end has no basis.
* Amounts of compensation are rounded down to a whole shekel at each step, or given in tenths for the tariffs. The law does not state a rounding rule there.

## Questions for review

1. **§38נ(א).** A claimant in the 2026 track had seven days of reserve duty in a compared month and asks for the alternative period. The text multiplies the monthly average by the two months of entitlement and by two again. The draft follows the words, so the comparison is with four months of turnover. Is the second doubling intended for monthly amounts? `track-alternative.facts`
2. **§38כא(א), §38לט(א).** The opening of the window is postponed by up to 15 days because online filing is impossible. The draft counts 90 days from the postponed opening. Does the window instead close on its original day? `claim-postponed.facts`
3. **§38יח, §38לו.** A public institution must pass two income tests in one of two years. The draft lets each test be met in a different year. Must both be met in the same year? `track-excluded.facts` shows the tests, but not this split between years.
4. **§38לו.** Wage costs for March and April 2026 are capped by the average wage times the number of qualifying employees. The draft counts one monthly average wage for each employee, although the wages cover two months. Should the cap be doubled? `amounts-wage.facts`
5. **§38כז, §38מה.** The gap exceeds half of the claim, and the deal was finally found fictitious. The draft imposes 40 percent instead of 25, even if the claimant shows there was no negligence. Is that right? `review.facts` shows the 40 percent fine, without such proof.
