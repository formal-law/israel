# Bank Shares under Arrangement (Reduction of Fees) Law, 1985

This first approximation has author checks only. Language models wrote the rules and tests. No lawyer has reviewed them.

[SH 1156, p. 203](https://fs.knesset.gov.il/11/law/11_lsr_210443.PDF). The earlier source note records a comparison of mirror revision `3020971` with the Gazette, including both printed reference dates. No separate update or commencement clause appears in the supplied publication. Assume commencement on publication, 7 August 1985.

## Section 1

- Record all starts and ends of holdings and blocks, even before publication. Use a separate lot for any part held, blocked or released separately. Distinguish the custody deposit, lot, holder and external arrangement. Identify a new deposit if its custody status changes. Qualification of the shares, compliance of the block with the same arrangement and personal coverage by its §3(vav) are external findings. Missing findings stay open.
- At each assessment supply a complete list of annualized charges on the holding, each with its own ID and classification. Identify whether each is for holding the shares and whether another kind of payment is like a commission or custody fee. Omitted events and charges are absent. Use varying rows for uncertain entries.
- Give the lot value as a query argument. Amounts and value use one monetary unit. The ordinary maximum is ten basis points annually, or 0.1% of value. Full exemption gives zero. The rules sum distinct charges, compare without rounding and permit questions about a proposed cash ceiling. A negative excess finding does not establish a debt. Valuation, annualization for partial years, division among joint holders and allocation of excess among payees need external rules.

The numeric time field uses `YYYYMMDDnn`, with `nn` ordering events within a day. In `bankfees.facts` the block on 1 November 1984 predates commencement. The tests cross from `1985080699` to `1985080700` and compare separate assessments on 7 August. Five plus five reaches the ceiling on 10,000, exceeds it on 9,999, and five plus six exceeds it on 10,000. A second holder has complete exemption. In `release.facts`, instants 00 through 04 on 7 August distinguish holding, blocking, release, a second block and departure. These are dated inputs even if a survey misses the time field. All 28 author questions passed in two draft records. The reader cited §1.

At revision `1a55bdb5`, refrigerator safety informed the separation of an act of blocking from continuing custody. Military rescue informed the links between the individual, the relevant event and the external source for that person's status. Both examples had two clean model readings without legal review.

## Questions for review

- §1. The holder retains the lot after release from the block. Does the ceiling survive because the lot was once blocked? The draft ends coverage at release. Compare instants 01 and 02 in `release.facts`. The referenced arrangements' release provisions could distinguish these readings. The distinction between a past act and continuing status may recur in other laws.
- §1. An arrangement is identified by the banking securities subject and Yalkut Hapirsumim 2971. The printed 16 Heshvan 5745 and 23 October 1983 do not correspond. A strict date match leaves identification unresolved. The draft accepts a confirmed match to the publication and subject, leaving identification open without that finding. Verify against the referenced issue before relying on either date. This is specific to this reference.
