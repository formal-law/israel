# חוק מכירת רכב משומש (זכאות למידע וגילוי נאות), התשס״ח–2008

The [Gazette](https://fs.knesset.gov.il/17/law/17_lsr_300688.pdf) published the law on 6 August 2008. Four months from publication are read as 6 December 2008. Section 6 starts on 1 January 2010.

Language models wrote and checked the rules and tests. Nobody with legal training has reviewed them. The short records in `.facts` test the interpretations below, including issues raised by a reader who compared the text and rules. They are regression tests written with the answers in view.

## Information and retention

* Under **sections 1 and 2**, a purchase qualifies if the vehicle was registered and licensed by the purchase day. The right runs from purchase, subject to commencement. A garage qualifies from its first service of the car and an insurer from its first cover. Selling the car on or ending the policy does not erase those historical facts.
* For an insurer, “information” means the sums paid and the details of the damage or loss of value. Another reading adds those items to the general definition and would give access to an engineering report about the car even without any payment details.
* Supply the items held on each inquiry day. Losing the only copy ends access. A later finding that the provider once had the item can still matter for retention. The lists of services, times of insurance cover, possession and deliveries are taken as complete for the dates at issue.
* **Section 2(b)** allows a charge for the expense of supplying the particular information to that buyer. Name the charge, information, provider and recipient. Postage for one buyer does not carry over to another buyer or another provider. A standard fee can be recorded for each delivery it covers.
* The rules allow billing after delivery of the only copy if the record identifies the delivery and the buyer qualified at that time. Delivery establishes that the provider had the item then. Another reading would require continued possession. The record decides which expenses the charge covers. The rules do not calculate costs or track payments.
* Under **section 3(a)**, seven years run from the work the item concerns and from each receipt. For condition evidence that the garage itself makes, the rules take creation as the day the information came into its hands. This covers an intake photo and a report made after work. A garage owes no duty before it repairs or services that vehicle. Another reading starts the period for both items on the service day. A later visit alone does not restart the period for an old photo, though the text might also be read to renew all periods on each visit.
* Under **section 3(b)** the insurer's own creation of information and its receipt each start a period. For either provider an undated photo alone does not establish a start day. Whether seven years have passed stays open unless supplied. The tests count the seventh anniversary as the first day outside the period. Loss of the item does not itself end the duty to keep it.

## Disclosure and penalties

* **Section 4(a)** treats the seller as making the deal even when someone else acts for them. Every buyer needs a contract, a form and an acknowledgement of their own. The seller must have signed the form by delivery. The buyer signs for it after receipt and by the day of the deal. Each buyer's deadline for delivery is the first signing of the contract with that buyer in that deal. A signature on another copy cannot cure lateness. The rules do not distinguish rescission and a new sale within a single deal.
* A dealer acting as an intermediary can owe the form duty. The rules exclude a dealer who is a buyer, including a joint buyer. Another reading would require a dealer who both acts for the seller and buys a share to give the other buyer a form.
* **Section 4(b)** tests accurate particulars on the form at delivery, separately for the dealer and each owner. Where the text qualifies disclosure by knowledge, the rules check what the dealer knew by then. Mileage here runs from first registration to delivery. The record states which particulars are accurate. It need not give the actual names, numbers or addresses.
* Dealer status, ownership and the vehicle's status are judged on the day of the deal. **Section 4(d)** applies only to a sale of a used vehicle from general commencement. Rebuttal applies to one deal. The presumption concerns the form and its contents. The business disclosure under **section 4(c)** still requires an actual dealer selling the vehicle. The family exception requires at least one first-degree relative and no owners outside that group other than the seller. Under a broader reading, a parent's share would suffice even if a stranger co-owned the car.
* **Section 5** refers to seven times the fine under section 61(a)(2) of the Penal Law. The amount, liability and sentence are left to that law.

List all owners and buyers of each sale. The record must identify its day, at least one buyer and at least one owner. Actual ownership and registration on the licence are separate. Whether the seller appears on the licence stays open unless supplied. A missing entry alone cannot establish the presumption or the fine. Dealer and insurer classifications under other laws also stay open.

The rules distinguish days for the sale documents and the dealer's knowledge. For example, handing over the form later on the day of signing the contract still counts as timely.

## Annual tests and notices

* Under **section 6(a)** give each annual test a separate identifier with one station, vehicle and date. The station must report the distance travelled in the preceding year. The duty to report is independent of knowing that distance. Its value stays open until supplied, and at most one value can be true per test.
* Under **section 6(b)** record the station, vehicle, test, figure reported, receipt day and receipt order. Only a notice for a matching test covered by section 6(a) counts, received on or after that test. A late notice or correction can therefore count. The authority records the figure in the latest such notice and its receipt day, even if the station gave the wrong figure.
* The text does not restrict receipts to one a day. A station could correct an earlier notice about the same test. Number receipts for each vehicle within a day across stations, with higher numbers later. Two different figures cannot occupy one position. If the order is unknown, `order.facts` shows how to leave both orders possible. Each answer is as of the end of the inquiry day. The licence entry records the day without an hour.

## Test sensitivity

A sample of 100 single deletions from the draft at `7f84c34` used `tools/weaken.py --sample 100 --seed 42`. Eleven records detected 60 deletions. Eight additional records covered the remaining 40 in a replay against those unchanged rules. None of the 40 proved equivalent or untestable. The replay concerns that sample, before the changes to possession, retention, contract signatures and licence evidence. It gives no coverage figure for the current rules.
