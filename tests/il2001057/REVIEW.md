# Residential rental income exemption

Language models wrote the rules and tests. No lawyer has checked them.

Sections 24 and 53 of the [2007 enactment](https://fs.knesset.gov.il/17/law/17_lsr_300638.pdf) remove the sunset and set the NIS 4,200 figure from 1 January 2007. This is the only edition here. [Consolidated text](https://he.wikisource.org/w/index.php?oldid=2964945) under CC BY-SA 4.0.

## Record and readings

- **§1(1)** Supply Ordinance meanings, including individual status and the §3A area. Use calendar tax years, whole NIS, YYYYMM rental months and YYYYMMDD dates. The project's later Ordinance text cannot establish 2007 indexation.
- Split by lessor, tenant, premises, rental month and relevant changes such as birthdays, use or designation. Identify each slice and its first day. Allocate lump sums before entry. Give even identical receipts separate identities with a rental, amount and date. Closed lists are complete. Use varying rows for uncertain events and complementary alternatives for disputed values.
- **§1(2)** Location follows the parent flat. Suitability concerns the leased premises. Actual or required entry excludes only where the lessor must keep those books. Include unopened required books.
- **§1(3)** The Commissioner's finding on principal purpose precedes designation. Supply same-day order. Test publication and continuing effect at the slice's start. Require residential use, nonprofit activity and intent to sublet to a nonemployee individual. One qualifying intended subtenant suffices. Requiring all to qualify could exclude mixed households.
- **§2(a)** Count all own §1(2) rent toward the ceiling but only §1(3) rent directly attributed from a cohabiting spouse or child under 18. Use completed years. No child residence condition. Group by rental month once received and the slice has begun, through assessment day inclusive. Final annual answers need the complete year's ledger.
- **§2(b)–(c)** One excess month defeats the full annual route. Reduce only excess months. At twice the ceiling or more no positive exemption remains. A negative adjusted ceiling has no nonnegative match. Distinguish a covered positive amount, an exact maximum including zero, and no income. Special tax periods, refunds and allocation between claims remain outside.
- **§3** Link each covered slice to a certificate held by its actual lessor on assessment. The direct tenant must sign by hand and confirm exclusively residential use. Supply findings on signatures attributable to bodies. Missing proof reduces eligible rent without lowering gross income.
- **§§5–6** Actual receipt of a benefit excludes the person from the 1989 depreciation regulations even on another dwelling. No expiry is stated. A narrower reading would tie it to the benefited dwelling or tax year. The Finance Minister implements the law.
- **§7** Test receipt strictly after passage separately from the July 1990 rental cutoff and 2007 rates. The register gives publication on 13 June 1990 (SH 1318 p. 148). The vote date is absent. Treat earlier years as before passage. For 1990 receipts through publication, give vote and receipt moments or their order. The vote day in tests 63–65 is illustrative. Give equal moments to all shares of one transfer. Unknown order within a day can differ for distinct payments.

## §4 and uncertainty

The §120B reference day is 1 January 2001. Supply the operative amount for each rental year from 2007, even when equal to the stated figure. Use varying rows for known alternatives. For a wholly unknown adjustment give 2 to 128 representative amounts with `נציג_לתיאום_חסר`. Leave all seven selection bits open. Every person and month of the year shares one choice.

For gross income G and documented rent D include boundaries G, G/2 and (G+D)/2. Include query thresholds such as (G+X)/2 for a proposed reduced amount X, and where an annual sum reaches its target. Represent every nonempty interval between and beyond boundaries in whole shekels. Case 56 uses positive boundaries 2,150 and 4,300. Recheck after changing receipts or questions. The engine checks list size only. Incomplete coverage may hide a possible amount.

## Comparison and subsequent repairs

At `9789f0ba` the first comparison had 60 matches, no mismatches, two disputed regressions and three gaps in 65 questions. Case 36 required 264 Boolean parameters against a limit of 16. The unknown 2007 adjustment in 56 and different dwelling in 59 were inexpressible. The current checks are regressions after seeing the answers.

An independent reading exposed contradictory exemptions for one unknown ceiling. Reproduced and replaced independent answers with the shared choice above. New controls cover incompatible amounts, multiple months, property-specific requests (57–59) and separate vote and receipt moments (63–65).

Another independent reading found that an unknown vote could follow the second of two advances while preceding the first. Reproduced and constrained the order to a single vote across all receipts. The `own-passage*` records test forward and backward implications and same-day ties across lessors. The order fact supplies only missing chronology. A known vote and receipt time control directly.

Of the disputes, 36 now sums monthly relief directly to 6,400. Applying the reduction to the year's 8,000 instead gives 400. Case 43 excludes a child on turning 18, though the wording could include age 18. Case 54 rejects the subtenant's signature. Taking the occupant as the certifying tenant could admit it.
