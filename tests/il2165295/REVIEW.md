# Financial Information Service Law, 2021

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Consolidated text: https://he.wikisource.org/w/index.php?oldid=3038378 (CC BY-SA 4.0). Latest amendment: https://fs.knesset.gov.il/25/law/25_lsr_14253576.pdf
* Checked by the first reader, not repeated here: SH 3570 cover, p. 916 (adoption) and p. 945 (§§76–77), https://olaw.org.il/laws/law-3570.pdf . Amendment 4 takes the business information bureau out of §§1, 2(ב), 13, 50, 51 and schedule six. It starts six months after publication, on 26 January 2027. The exceptions in its §77 concern only the credit data law. The scan of §76(4) prints ללשכת where the consolidation of §50(א) has לשכת. The removal is read as naming the same bureau.
* SH 2933 pp. 328–329 (§§72–78), https://olaw.org.il/laws/law-2933.pdf . The original §75 adds item מז1, while §76 prints מז, which is kept. SH 3510 §55 was compared for the earlier changes to §§41 and 82.
* The notes of the consolidation record orders that postponed two dates: bank securities baskets to 15 September 2023 and larger or multi-signature corporate accounts to 14 April 2024. The rules use these dates. The orders themselves were not checked in this pass.
* Later incorporations, delegated instruments and the history of corrections remain open. Schedules one and ten are empty.

## How to supply records

* The law is split into parts. Each `.facts` file names the part it loads. `base` holds standing, licences, control and office.
* Dates are year, month, day. An end date is the first day on which the state no longer holds. The exceptions are the last day of access, of an authorisation, of a deadline and of the need for data (`יום_אחרון_שנדרש`): these are the last day included.
* A closed relation is a complete list. Regulations, orders and exemptions are closed too: what is not listed was not made. Evaluations by a regulator or court are open.
* A licence, approval, suspension or revocation takes effect as recorded. Whether it was lawful is asked separately (`הופסק_כדין`).
* For §§8(a) and 17, give each commitment its own identifier. Record (provider, customer, commitment, day made) and
  (commitment, first day no longer outstanding). When one act fulfils several commitments, record each affected identifier.
* The seventh business day after a given day comes from an outside calendar. `חסר_יום_עסקים` reports a missing one.
* Requests for one customer within ten minutes are recorded as one cluster. Holdings are in hundredths of a percent, volumes in millions of shekels.
* A sanction record says which schedule item the act matches. The breach itself is examined in the other parts.

## Reading by section

* §§1–3: service means collection through the interface. Access with the customer's credentials is governed by §§60 and 81. A bank with a licence from the Authority but no approval is not authorised.
* §§4–8, 13–20: the approval needs only §4(א)(3). Suspension on the spot needs a hearing within 30 days. A repair order holds back measures until its deadline. §20 duties run from the event until the report.
* §§8(a), 17. [Commitments](commitments.facts) distinguishes an outstanding promise from one that keeps the provider bound.
  Only a promise made before the effective suspension or cancellation counts for that event. When the earlier of two promises
  to Dan ends, the later one can still count at a subsequent suspension. The same rule applies to approvals. At day precision,
  a promise dated on the day of suspension cannot establish that it came first.
* §§9–12: no permit is needed after a transfer by operation of law. A sale order by the chairman needs reasons and a hearing.
* §§21–28, 38: each act is tested against a written agreement, its chosen uses and sources. Withdrawal by the customer starts the two-day notice and the deletion period. Secrecy outlives the agreement.
* §§29–37: the recipient's standing is tested on the day of transfer. A contract signed after day 30 does not excuse a financial body from deletion. Exactly 20 percent makes a related party.
* §§39–48, 65(א), 79(ב): source type, basket and account type each have their own first day. Any current owner may revoke.
* §§49–58: base amounts, doubling, committee ceilings and fines. Fines are in tenths of the Penal Law §61(א)(4) fine. The credential offence and item 21 start on 14 April 2025.
* §§59, 61–78א, 82–83: defects, powers, who makes which order with whose consent, first directions, reports.

Left to outside evidence: procedures of the securities, banking and other laws applied by reference, contents of regulations, and the proviso in §28(א) that a narrowed agreement must still allow the service. The six commercial matters of §33 are listed, but its general duty to disclose every material detail is not tested.

## Questions for review

1. §13(א) and the definition of the provider's regulator: a credit licensee that is also a payment company. For approval both regulators fit the words, while its supervision belongs to the Authority alone. The draft follows the words. `roles.facts`.
2. §41(ד)(1) with §79(ב)(5ב): a payment company first licensed in 2025. The draft gives it three years as a new source, beyond 1 June 2026. The other reading applies the general date to everyone who existed on it. `small.facts`.
3. §7(ג): the chairman orders a defect repaired by a date. The draft bars revocation for a defect until then. The words may leave the Authority free to act at once. `revoke.facts`.
4. §29(ג)(4): the body contracts with the customer on day 31. The draft treats the deletion as late. Another reading lets the contract cure it. `transfer.facts`.
5. §§2 and 81(ב): an applicant uses customers' credentials during transition. The draft sees no unlicensed service, because collection is defined through the interface. On a wider reading the transition clause lifts only §60. `practice.facts`, `veteran.facts`.
