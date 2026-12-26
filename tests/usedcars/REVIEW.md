# חוק מכירת רכב משומש (זכאות למידע וגילוי נאות), התשס״ח–2008

The [Gazette](https://fs.knesset.gov.il/17/law/17_lsr_300688.pdf) published the law on 6 August 2008. Four months from publication are read as 6 December 2008. Section 6 starts on 1 January 2010.

Language models wrote and checked the rules and tests. Nobody with legal training has reviewed them. The short records in `.facts` test the interpretations below, including issues raised by a reader who compared the text and rules. They are regression tests written with the answers in view.

## Information and retention

* Under **sections 1 and 2**, a purchase qualifies if the vehicle was registered and licensed by the purchase day. The buyer's right runs from purchase, subject to commencement. For an insurer, “information” means the sums paid and the details of the damage or loss of value. Another reading adds those items to the general definition.
* **Section 2(b)** allows a charge for the expense of supplying the particular information to that buyer. Name the charge, information, provider and recipient. Postage for one buyer does not carry over to another buyer or another provider. A standard fee can be recorded for each delivery it covers. The record decides which expenses the charge covers. The rules do not calculate the cost or track payment.
* Under **section 3(a)**, seven years run from the work the record concerns and from each receipt. Evidence of condition that the garage itself creates on the day it services that vehicle counts too. A photograph of corrosion can qualify even when the garage worked only on the engine. A later visit alone does not restart the period for an old photo. Another reading starts a fresh period for every item about the car at every visit. Under **section 3(b)** the insurer's own creation of information and its receipt each start a period.
* The record must identify the relevant work or receipt. Mere possession of an undated photo does not establish a start day. Whether seven years have passed stays open unless supplied. The tests count the seventh anniversary as the first day outside the period. Possession and insurance are supplied as of the inquiry, so a change in either needs an updated record.

## Disclosure and penalties

* **Section 4(a)** treats the seller as making the deal even when someone else acts for them. Every buyer needs a contract, a form and an acknowledgement of their own. The seller must have signed the form by delivery. The buyer signs for it after receipt and by the day of the deal.
* **Section 4(b)** tests accurate particulars on the form at delivery, separately for the dealer and each owner. Where the text qualifies disclosure by knowledge, the rules check what the dealer knew by then. Mileage here runs from first registration to delivery. The record states which particulars are accurate. It need not give the actual names, numbers or addresses.
* Dealer status, ownership and the vehicle's status are judged on the day of the deal. **Section 4(d)** applies only to a sale of a used vehicle from general commencement. Rebuttal applies to one deal. The presumption concerns the form and its contents. The business disclosure under **section 4(c)** still requires an actual dealer selling the vehicle. The family exception requires at least one first-degree relative and no owners outside that group other than the seller. Under a broader reading, a parent's share would suffice even if a stranger co-owned the car.
* **Section 5** refers to seven times the fine under section 61(a)(2) of the Penal Law. The amount, liability and sentence are left to that law.

For every sale supply its day, at least one buyer and all owners of the vehicle that day. The rules reject a sale lacking any of those three kinds of evidence. Dealer and insurer classifications under other laws stay open until supplied. The rules distinguish days for the sale documents and the dealer's knowledge. For example, handing over the form later on the day of signing the contract still counts as timely.

## Annual tests and notices

* Under **section 6(a)** give each annual test a separate identifier with one station, vehicle and date. The station must report the distance travelled in the preceding year. The duty to report is independent of knowing that distance. Its value stays open until supplied, and at most one value can be true per test.
* Under **section 6(b)** record the station, vehicle, test, figure reported, receipt day and receipt order. Only a notice for a matching test covered by section 6(a) counts, received on or after that test. A late notice or correction can therefore count. The authority records the figure in the latest such notice and its receipt day, even if the station gave the wrong figure.
* The text does not restrict receipts to one a day. A station could correct an earlier notice about the same test. Number receipts for each vehicle within a day across stations, with higher numbers later. Two different figures cannot occupy one position. If the order is unknown, `order.facts` shows how to leave both orders possible. Each answer is as of the end of the inquiry day. The licence entry records the day without an hour.
