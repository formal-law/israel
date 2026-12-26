# Rounding of amounts

[Gazette 1167, pp. 72–73](https://fs.knesset.gov.il/11/law/11_lsr_210470.PDF).
Transcription adapted from [Hebrew Wikisource contributors](https://he.wikisource.org/w/index.php?title=חוק_עיגול_סכומים&oldid=970793)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).

This is a first approximation of the sole supplied edition. The seven records and 53 questions are author checks only. No lawyer has checked the model. At revision `1a55bdb5` the refrigerator safety and military rescue examples each had two clean model readings. The former informed the distinction between a tariff and a particular payment. The latter informed the links from each tax component to its calculation and from each notice and request to its payment.

## Scope and inputs

* §§1–2, 5 and 11. The fixed start is 1 January 1986. Moments use YYYYMMDDnn for within-day order. Record each obligation, refund, payment or balance separately, with the applicable enactment, person, liability at each instant asked about, tax classifications, attributed year including special assessment periods, transaction or withholding dates and the state's due date where relevant. The payment instant can be prospective. Entries for income, land, property and other taxes control separate routes. Record all classifications and dates even on historical items. Absence from a closed list means absence of the fact.
* §§3–5. Record the tariff version, its nominal amount and any amount produced by a statutory rounding clause separately from the aggregate payable. Aggregation under the fee schedule is external. The local eve-of-commencement floor takes priority for the same tariff. A changed tariff gets its own identity. Totals equal to the minima pass through unchanged.
* §6. Round each land or capital gain component before applying the external tax formula. Supply the values used and the resulting principal, with cumulative indexation and interest separately, each once or absent for zero. A component mismatch blocks the calculated amount. For an older tax round the principal to agorot, then add the adjustments once and round the final total to whole shekels. The final limb of §6(b) names debts. A refund uses §5 or §6(a) for its final step. See `gains.facts` and `transition.facts`.
* Inputs are nonnegative thousandths of an agora. Finer precision and signed adjustments are outside this draft. Include all candidate outputs in whole agorot, tens of agorot or whole new shekels as indicated, including intermediate rounded principal and components. Missing monetary rows can leave a calculation without a result.
* §§7–8. The record supplies the director's notice and the person entitled at payment. Missing evidence of that person's request by then stays open. Record the total fine, doubled or including arrears as appropriate, or a linked balance. Identify tax debt at imposition and assessment. Earlier fines require actual payment. The tests retain the earlier identity, tie, minimum, 199-agora fine and loan controls.
* §§9–10. The 1981 Act is repealed at commencement. Responsibility and power to issue implementing regulations are separate. No actual regulations are inferred.

## Questions for review

* §§5(2), 6(a). Income for 1984 is withheld on 1 January 1986. Does the withholding date alone govern, or must the old principal also round to agorot? The draft applies the principal step because §6(a) contains no withholding exception. Compare the later-year control in `transition.facts`. Check the tax-year attribution of late withholding before transferring this reading.
* §4(b)–(c). A bylaw still specifies 0.4 agora at commencement. The old rate rises to one agora here, while direct fraction rounding alone would yield zero. Compare the newly set rate in `rates.facts`. An interpretation of the priority of these two local provisions would settle this.
* §8(b). An old fine paid on 1 January 1986 could fall under §8(a) generally. The draft reads “after” strictly and extends the old-fine rule only from the next day. See `fines.facts`. Compare wording with other commencement clauses before borrowing that boundary.
