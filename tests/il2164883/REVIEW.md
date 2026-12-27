# Settlement between public general hospitals and health funds (national budgeting), 2021

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military
rescue examples at `1a55bdb5` through the author brief.

## Sources

The text is the [pinned transcription](https://he.wikisource.org/w/index.php?oldid=3087076), CC BY-SA 4.0. The 2026
amendment is in the [gazette](https://fs.knesset.gov.il/25/law/25_lsr_12846863.pdf), SH 3511 pp. 414 and 442, chapter VI,
embedded sections 25 and 28. The [original law](https://olaw.org.il/laws/law-2932.pdf) was compared at SH 2932 pp. 39–40 and
42–43 for sections 21 and 26. The heading of section 21 was repaired and the consequential amendment in section 26
inserted. The transcription notes the extension through 2025, KT 5785 p. 844. The order itself was not read here.

## How to supply records

* An account is one fund, one hospital, one calendar year and one type of service. Amounts are whole shekels and rates
  are basis points. Hospital class, ownership, registration and training are recorded for each year.
* Acts, dates, amounts and signatures are closed registers. An order needs both Ministers' signatures.
* The ceilings and floors that were set are inputs. The rules ending in “כדין” compare them with the statutory formula
  and allow a difference of less than one shekel.
* For 2025 record the extension order: the day it was brought to the committee, the data, the approval and both signatures.
* List a month as YYYYMM for each monthly payment and for the month in which a bill was received. List the total net
  internal medicine ceilings of 2021 among the amounts. `חסר_נתון_לתשלום` and `חסר_חודש_הקבלה` report gaps.
* Record all monthly notices for a year and all portions of one national addition before relying on totals.
* Keep a record to about ten accounts and fifteen amounts. The engine limits are close beyond that.

## Reading by section

* **1**: a fund's purchases in a hospital that it or its subsidiary owns are outside the ceilings. Costs are supplied
  already updated to 2021 prices.
* **4, 13**: the internal medicine distribution has no formula, so its evaluation is open. A home care agreement permits
  a lower ceiling but does not set it.
* **5–8**: net amounts are 80% of gross plus the shekel amounts added by a valid order.
* **9**: the monthly payment continues after 2025. From 2026 the hospital must meet the new definition. Late notice still
  binds. Partial and misdirected payments leave the duty open. The content of the regulations is external.
* **14–15**: “not more than” gives a range, so `תשלום_אפשרי` lists the possible annual amounts. When the Ministers found a
  refusal to supply, the floor falls away and no amount is stated, because the section gives none.
* **15(b)**: the supplement is 90 million, or 110 million for 2022, with 70% when the scores are late. Each hospital's part
  by beds or by scores is left to the notices.
* **16**: the highest of three amounts is paid only when each is covered. Interest and set-off sums are external.
* **16(d), finding 1 repaired.** The original enactment in il2164882 §3 and the consolidated text both preserve other
  debts. The 2026 amendment changed the title and section 9. Record each separate debt with its own fund, hospital,
  start date and any full discharge. Its basis and amount are external. The question concerns the effect of a particular
  monthly bill from receipt onward. A negative answer leaves the underlying debt to its own terms. In `billing.facts`
  paying that bill leaves the contractual debt intact until separately discharged. In `extension.facts` two bills arrive
  in 2026. Section 16(d) here covers 2025 services with a valid extension order and excludes 2026 services.
* **17**: from 2023 until a new order the 2014 order applies. Its rate is not in this text.
* **20**: a revocation takes effect from the year in which it was made. Late notice by the Ministers is reported but does not
  block the revocation.
* **24**: annual reporting is read as continuing with the monthly payment after 2025.
* **26**: only the base years and the periods are modelled.
* **28**: 28(c)(9) refers to 17(b)(2), which does not exist. It is read as 17(c).

## Questions for review

1. **9(g)**. The new definition applies “in this subsection”, which contains nothing else. A hospital had exactly 0.25% of
   the 2025 payments. The draft applies the definition to all of section 9 from 2026, so it is not paid. A literal reading
   leaves the old definition. See `monthly.facts`.
2. **15(b)(2)(b)**. Scores for the previous year are due by 31 March. The draft divides the 2022 supplement by scores due on
   31 March 2022. The date could also be 31 March 2023, after the year ends. See `supplement.facts`.
3. **28(c)(2)**. The 2025 ceiling adds 0.2% of “the total gross ceilings for 2024”. For a ceiling of 100,000 the draft adds
   200, from the same account. Another reading takes the national total. See `extension.facts`.
4. **2(b)(2)**. A hospital grew 10% and the average was 5%. The draft cuts the ceiling by 4.94%. Reading the 1.2% as
   percentage points gives 3.8%. See `ceilings.facts`.
5. **14(b)**. A fund used 450 of 500 in other services and 1,100 of 1,000 in differential services. The draft moves the
   unused 50 and also raises the net ceiling by 80% of it. The section mentions only the gross ceiling. See `payments.facts`.
