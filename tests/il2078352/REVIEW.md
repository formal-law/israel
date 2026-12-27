# Payment Services Law, 5779–2019

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

The text is the consolidated wording after Amendment 3. [Mirror](https://he.wikisource.org/w/index.php?oldid=2934136), CC BY-SA 4.0. [Official gazette, SH 3235](https://fs.knesset.gov.il/25/law/25_lsr_4642902.pdf), pp. 1016 and 1022–1024 (§2) and 1027 (§4), adopted 2024-07-01, published 2024-07-04. [Original gazette, SH 2778](https://fs.knesset.gov.il/20/law/20_lsr_528386.pdf), pp. 220–226 for §§56–76, and the [3235 print archive](https://olaw.org.il/laws/law-3235.pdf).

The mirror replaces some original amendments with references. Their wording was restored from the original gazette. §79 is repealed and no second repeal is inferred. Both schedules contain headings only. Earlier snapshots of this law have not been reconstructed. The text does not state when chapter 7A (advanced initiation) and other wording of the 2023 regulation law began, so records should contain only events after that day.

## How to supply records

The law is sliced by chapter. `il2078352.units` holds the parts, and each facts file loads one of them with the definitions it needs.

* Days are `YYYYMMDD`. Every person, company and authority is a `צד`. A payment, contract, mandate, access permission, instrument, misuse, application, representation and act each get a name of their own. A new mandate, instrument or application gets a new name.
* Acts, notices, deliveries, charges and refunds are closed registers. List all of them. Evaluations such as a reasonable ground, fraud or unreasonable charge are open.
* “Business day” is fixed by the contract (§1). Give each provider a calendar with the running number of business days up to and including each listed day. Without a calendar the deadline stays open.
* An amount of capped liability is found only if that amount is listed in the record or named in the question. The refund duty does not depend on this.
* For a mandate payment, the payee's demand is recorded as the payment order (§39). A mandate's own sequence of steps can be recorded as an instrument for §§22–23. Chapter 6 does not reach it.

## Reading by section

* **§§2–6.** Every condition in §2(c) and (d) is a condition of validity, including delivery of the copies after signing. Whether the time for prompt delivery has passed is open. Termination is decided for each service in the contract, so card issuing can end before account management.
* **§4.** The actual end of the contract is a dated fact, since a contract may end otherwise than under §6. It must agree with the notices recorded.
* **§§11–16.** An order received outside the business day counts from the next one. A charge before that is early. A revocation given to the advanced initiator reaches the account manager when it is passed on.
* **§17.** The payer's notice alone stops the charge. The provider may charge again after being satisfied that the conditions failed and giving 15 full days' notice. Whether the conditions did hold is a separate conclusion.
* **§18.** The stop period belongs to one insolvency application and ends with the decision on it. A later application opens a new one.
* **§18A.** In force from 2024-10-04. A court order under (e) releases the payment from the trust, the ban and the refund. A postponement order counts up to 2025-07-04. The ban on payments to the merchant has no end in the text. The ban on contracts lasts two years.
* **§§19–21.** The record says at which stage the defect arose, and responsibility follows from that. Under §20 each provider of the same customer answers for the whole payment.
* **§§24–27.** The cap covers all misuse of one instrument together, so refunds are added up for the instrument. The refund is reduced only by the §24(c) amount, even if fraud or handing over is claimed. Those claims support a later charge under §27(b).
* **§§33–38.** A mandate lapses after 24 months without a charge. A later charge does not revive it.
* **§40.** The fine is given as a multiple of the fine in §61(a)(4) of the Penal Law. Its amount is external.
* **§§41–44.** Each chapter lists its own grounds from §42. Amounts of 50,000 and 100,000 shekels and their doubles are computed. Amounts and procedures set by other laws are named only.
* **§§56–76** amend other laws and belong to those titles. §55 is represented by the repeal date. §45, §45A and §46 are standing duties here.
* Ministerial regulations, regulator instructions, the definitions imported from other laws and changed amounts under §24(c)(1) or periods under §50 need external evidence. If such an order exists, the numbers here must be replaced.

Untested: refunds under §18 despite a court order or a lawful resumption, a full refund when the admitted amount is missing (§§28–29), and most of the grounds in §42. Sections 56–76 were read quickly.

## Questions for review

1. **§24(c)(1).** The payer learns of a theft on 5 January and gives notice on 9 January. Are there five days or four? The draft counts both end days (225 shekels), because the text excludes the notice day only when both fall on the same day. See `misuse.facts`.
2. **§2(e).** A signed contract was never followed by copies. Is it void from the start, or void only once the time for prompt delivery has passed? The draft takes the second reading. See `contract.facts`.
3. **§40(e).** “Twice the said fine” for a corporation. The draft reads it as twice the doubled fine, four times the basic one. See `conduct.facts`.
4. **§18A(c)(1).** Does the ban on payments to a determined merchant ever end, for instance after the two years in paragraph (4)? The draft leaves it without an end unless a court orders otherwise. See `offender.facts`.
5. **§§34(b) and 37.** A mandate is charged on the business day after its revocation. The draft finds no breach of §34(b) yet, but treats the charge as made without a valid mandate, to be refunded. See `mandate.facts` and `charges.facts`.
