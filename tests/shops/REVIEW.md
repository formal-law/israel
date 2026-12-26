# Protection of businesses on rest days, 2017

Second approximation based on the supplied text, [Gazette 2597, p. 334](https://fs.knesset.gov.il/20/law/20_lsr_366955.pdf). Language models wrote and checked these rules. No lawyer has reviewed them. At revision `1a55bdb5`, the fridge example showed how to keep the actor, object and occasion together. The rescue example showed how to leave findings under another law open and separate legal consequences.

## Reading and record

- **§1.** For each operating day in question, list the parties and the businesses and sites covered even if opening was optional. The business owner and a different party owning or managing that complex must both be parties that day. Supply these roles afresh after a transfer. The §18A calendar and each owner's rest day are separate external findings.
- **§2.** List each operative opening demand by contract, term, business, site and day. Split distinct demands and give changed conditions new identifiers. Whether the contract's existence depends on a demand is a separate finding. Any party faces the bar if the day qualifies for at least one participating owner, even if the shop opened.
- **§3.** Actual non-operation is a separate finding. Neither an opening term nor a filed claim is required. An owner, including a co-owner, counts as the business side. Ask separately about cancellation and demanding agreed damages. An absent bar grants no remedy.
- **§4.** Give each agreement one formation date. The publication record gives 16 January 2017. Commencement on publication is assumed and that day is included. A renewal amounting to fresh formation gets a new identifier. List genuine service commitments in the agreement as it stands on the operating day, even if performance falls on another day. Assess necessity and the presence of operating businesses at the service site as of the day in question. The exclusion governs both sections.

Closed lists are complete. Use varying rows for disputed entries. The record supplies the effect of transfers and changes in terms. The rules cannot separate hours within a date, resolve partial closures, decide later enforcement procedure or determine rights on other grounds.

## Second reading

A blind independent model checked 39 questions in 17 records. Replaying them reproduced 19 disagreements in 10 records. The original draft froze ownership, management and service conditions at signing and had one party list for all dates. Only §4(a) expressly fixes formation as the cutoff. Using operating-day roles avoids applying a seller's rest day after a transfer. It also allows a tenant to open later and a security contract to precede the mall opening. See `transfer.facts`, `opening.facts` and `security.facts`. The formation boundary remains in `scope.facts`.

Replaying with unchanged roles and services supplied on the relevant days resolved 12 differences. Seven remained across four records under the disputed readings below. The 44 original author checks and 40 additional regression checks passed. This was one round of model review.

## Questions for review

1. **§§1–3.** The bakery closes on a statutory rest day outside its owner's rest days. Both §3 bars apply because §3 omits the owner qualifier in §2. The reader took “the rest day” to refer back to §2, removing both bars. Check whether §18A itself makes the day person-specific. See `shops.facts`, 29 January. This matters for other §18A references.
2. **§3.** If the owner cites the bakery's closure to cancel, reading the final party restriction across both remedies gives no cancellation bar. Attaching it only to agreed damages would bar cancellation on this ground too. See `shops.facts`, 28 January. For a landlord recorded as a minority co-owner the reader would apply the bar in the landlord role. The rules use ownership because the text distinguishes parties by identity. See `opening.facts`. A shareholding alone does not establish business ownership here.
3. **§4(b).** A shop contract also promising necessary security or cleaning is excluded as a whole, even for a second site, because the exception names a contract and refers to “a complex”. The reader would preserve protection for ancillary services or a different site. A principal-purpose, severability or same-site requirement could yield that result. Whether the contract is genuinely for supplying the service remains a finding. Merely mentioning cleaning or signing a separate contract leaves protection intact. See `service.facts`. This distinction may recur under other contract exclusions.
