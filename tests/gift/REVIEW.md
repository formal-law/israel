# חוק המתנה, תשכ״ח–1968

This is a language-model reading of every section. No lawyer has checked it.

The [Knesset record](https://main.knesset.gov.il/Activity/Legislation/Laws/Pages/LawSecondary.aspx?lawitemid=149914)
identifies ספר החוקים 529, p. 102. The [gazette](https://fs.knesset.gov.il/6/law/6_lsr_210199.PDF#page=1)
and [publication record](../../publications/1968-06-28-0529-0102/event.json) give enactment on 19 June
1968, publication on 28 June and commencement on 1 October.
The [transcription](../../publications/1968-06-28-0529-0102/files/חוק-המתנה/text.he.txt)
began with `../law/cases/il-gift/SOURCE.md` and was checked against the PDF text layer.
It follows the gazette's במסירת מסמך in §6. Layout and punctuation are normalized.
Signatures and the legislative history footnote are omitted. Visual comparison with the scan remains open.

## Reading and record

Give each attempted disposition and each undertaking one donor, recipient, asset and date. Identify
the promise that a later gift is meant to fulfill with לשם_קיום. Give distinct names to different conditions,
duties, changes of position, incidents and instruments. Omitted closed facts are false.
Use משתנה for uncertain events or classifications, including an unknown special-law exception.
Open findings stay unresolved when omitted. Use YYYYMMDD throughout, or YYYYMMDDhhmm throughout
when order within a day matters. Equal values include events at that instant. The engine orders
numbers and does not validate dates.

* **§§1–2.** Record property type, consideration and donor intent separately. An unknown kind
  leaves eligibility open. An accomplished waiver of the donor's right against the recipient
  or forgiveness of the recipient's debt to the donor needs no handover. Its validity is
  supplied independently of the §6 title routes. A gift completes at the first qualifying
  conveyance with agreement. Express assent lasts until a subsequent rejection or a finding
  of dissent. The recipient can assent again. A finding of dissent defeats assent at that instant.
* **§3.** The recipient's presumed assent can be displaced by notice to this donor within
  a reasonable time of first knowledge. Supply the first date if known. A donor's notice
  can date knowledge unless earlier awareness is already apparent. Assent or rejection shows
  awareness by that time. It cannot date first knowledge precisely. If that date remains
  unknown, assess timeliness using זמן_סביר_בלי_תאריך_ידיעה. A purported rejection before
  an expressly recorded first learning date is disregarded.
  Notice can count before delivery if it identifies this gift. Another reading would require
  the act of giving first.
  A timely later rejection removes the presumption when assessing the earlier conveyance as
  of the later date. Independent proof of agreement can still stand. No remedy is inferred.
* **§4.** A condition alone imposes no duty. Record מתלה as yes for a suspensive condition and
  no for a terminating one. Omission leaves the effect open. Only record fulfillment that
  the term covers, including an earlier event if the term expressly counts it.
  Duties to act or abstain must concern the asset. An express start, fulfillment or expiry
  limits demands by the donor, the beneficiary or, with public interest in that duty, the
  Attorney General or representative. Fulfillment counts from the agreed start, even before
  conveyance, or from formation if the parties set no start. Demands require an operative
  gift. Record recurring installments separately.
* **§5(a).** The future disposition is of property, including a promised waiver or remission.
  Identify the creditor and debtor when specifying either. A written instrument is required
  before §5 withdrawal applies. An oral undertaking fails the form test. Lack of a §5
  permission says nothing about whether the donor is otherwise bound.
* **§5(b)–(c).** Actual change in reliance or a written waiver bars ordinary withdrawal.
  Date a waiver when it takes effect. Signing a document before the promise does not by
  itself settle whether the waiver takes effect on delivery. A particular incident of disgraceful conduct toward the donor or a family member, or
  substantial financial deterioration of the donor, can independently justify it. Each
  judgment concerns the same incident. This reading counts incidents from the promise
  onward. Earlier misconduct discovered later is debatable. A valid withdrawal ends permission
  after exercise. Fulfillment or other expiry also ends it. Performance requires an operative
  gift here. An alternative would count the formation of a conditional gift. A transfer
  arriving after cancellation or effective withdrawal may still complete a gift in its
  own right. It cannot then fulfill an ended undertaking. The rules do not decide remedies.
* **§6.** Delivery, delivery of an entitling instrument, and donor notice to a current holder
  are distinct routes. Possession and entitlement are findings for the relevant instant.
  Special provisions on this transfer displace all three throughout the disposition.
  Each הוראות_מיוחדות_להעברה row identifies the transfer and a possible vesting date under
  that law. A registration date does not start the special regime. The external outcome
  on each candidate date stays open until supplied.
  Title here means passage by this gift, assuming authority to convey. Supply מנוע_מלהקנות
  if the donor lacks authority at that time, including after an earlier disposition.
  The model does not trace chains of ownership. Without that finding two dispositions
  of one asset can both appear effective.
* **§§7–8.** Book VII of the Mejelle is repealed from commencement. The saving applies
  separately to earlier gifts and undertakings. Case 74 treats post-commencement performance
  of an earlier promise as a new gift. The alternative carries the old regime through performance.
  Questions ending in לפי_הדין_החל defer to an outside source for prior law and transactions
  outside this Act, including sales.

## Checks

The independent [situations](cases.md) matched on 35 yes, 34 no and four undecided questions
at the first blind checkpoint, with one disputed question and none skipped. After the answers
were visible, review led to changes for paid exchanges, promised releases, intraday order
and notice before dispatch. A second model's 23 probes led to changes for missing knowledge
dates, continuing assent, unspecified conditions and asset kinds, special-law coverage,
early performance and evidence of authority. After translating one terminating-condition
flag to the new notation, 16 of 23 probe records agreed in full. Five differed on the
readings above concerning accomplished waiver, conditional performance, an oral promise,
a pre-existing condition or earlier misconduct. Two assumed automatic tracking of title.
A third reading prompted changes for earlier evidence of awareness, performance before
conveyance and cancellation before delivery. Twenty of its 21 questions then matched.
The other assumes a waiver signed in advance takes effect on delivery. Both timings
are illustrated in [own-instrument.facts](own-instrument.facts).

The original situations now serve as regressions. The `own-*.facts` records test the
earlier examples, timing, identities, missing findings and combinations
of the grounds for withdrawal. The JSON checks distinguish prior-law referrals from an
unresolved special-law finding.
