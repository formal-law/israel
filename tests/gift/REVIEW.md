# חוק המתנה, תשכ״ח–1968

First reading for the 1968 enactment. The [Knesset publication record](https://main.knesset.gov.il/Activity/Legislation/Laws/Pages/LawSecondary.aspx?lawitemid=149914)
identifies ספר החוקים 529, p. 102. See the [published text](https://fs.knesset.gov.il/6/law/6_lsr_210199.PDF#page=1)
and [event](../../events/1968-06-28-0529-0102/event.json). The law was enacted
on 19 June, published on 28 June, and commenced on 1 October 1968.

The transcription started from `../law/cases/il-gift/SOURCE.md` and was checked
against the Knesset PDF's text layer. In §6 the publication reads במסירת מסמך
where the local consolidation has במסירת המסמך. The transcription uses the
published reading. The title, headings and operative text are included. Spacing,
punctuation, section layout and quotation marks are normalized. Signatures and
the legislative history footnote are omitted. A visual comparison with the scan
would provide an independent transcription check.

## Questions and boundaries

One עסקה identifies one transaction, with a fixed donor, recipient, subject
and legally relevant date. A promise and its later performance can have different
dates and need separate transaction IDs. Examples supply finite rosters. A closed
input treats omissions as false. Use explicit findings for disputed evidence.
The special-law input is open.

| Provision | Distinction tested | Limit of the current reading |
| --- | --- | --- |
| 1 | A waiver or release can complete without physical delivery. Consideration matters even with an entitling document. | Waiver and release inputs mean legally accomplished acts. Their validity is supplied. |
| 2–3 | A timely rejection can defeat the presumption. The examples distinguish the presumption from independently established agreement. | The supplied agreement is a final finding at the relevant time. No rule resolves conflicting declarations. The strict order and the judgment of reasonable time are explicit in the example assembly. |
| 4 | Act and abstention duties on the same gift have distinct beneficiaries. Public interest in one duty does not transfer to the other. | Tests concern an operative gift and attached duties. Conditions are recognized, with no derivation of the fulfillment, validity or effect of a suspensive condition. |
| 5 | Writing, reliance, written waiver, both possible targets, identity of the incident and independent financial justification can change the answer. | The input about a future gift already classifies the promise. The output concerns permission to retract. Exercise, remedies and proof of family status remain open work. |
| 6 | Delivery, an entitling document, and notice to a holder are distinct grounds. A stipulated special rule leaves transfer to an outside provider. | No special statute is chosen here. The apartment is a hypothetical record. |
| 7–8 | The repeal starts on the commencement date. Earlier gifts and earlier promises still require answers under the prior law. | The model identifies the regime and repeal. It does not reconstruct Book VII of the Mejelle. Gregorian YYYYMMDD values are ordered only. |

## Verification

- [gift.contract](gift.contract) checks 14 properties of [examples.law](examples.law)
  over the permitted combinations of its findings. The clock library checks four
  more properties.
- [boundaries.answers.json](boundaries.answers.json) checks nine answers, including
  the identity of the outside provider when a case is beyond this law's reach.
- These checks exercise a bounded interpretation. A useful independent review
  would compare the treatment of express agreement following a rejection, and
  add a gift for which a condition has yet to be satisfied.
