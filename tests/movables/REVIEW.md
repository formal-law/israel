# Movables Law 1971

**First approximation** across three editions. Language models wrote these rules and the author checks. No lawyer has reviewed them. At revision `1a55bdb5` the [refrigerator example](../fridges/REVIEW.md) informed the separation of control, intent and the actor's conduct. The [military rescue example](../rescue/REVIEW.md) informed the treatment of earlier events, changes of participants and later consequences. Both examples had two clean model readings.

## Sources and dates

- The [original Act](https://fs.knesset.gov.il/7/law/7_lsr_210195.PDF) occupies pp. 184–186 of issue 636. The Sale amendment below its signatures has a separate event. Text adapted from [Hebrew Wikisource revision 1387276](https://he.wikisource.org/w/index.php?oldid=1387276) with §§14–15 restored from the gazette and punctuation normalized.
- The [correction in issue 646](https://fs.knesset.gov.il/7/law/7_lsr_ec_317334.pdf) of 28 January 1972 changes only the Hebrew month in §17. Publication day stands in for the undated correction in the enactment field. The printed Gregorian commencement remains 1 January 1972.
- The [amendment in issue 1507](https://fs.knesset.gov.il/13/law/13_lsr_211105.PDF) appears above the State Comptroller amendment. Its §2 adds §10A, provisionally effective on publication, 2 March 1995. Its §1 concerns the Land Law. The separate sale condition and tenant protection amendment there do not appear in Movables §10A.

## Record and scope

Dates use `YYYYMMDDnn`. Order separate changes within the day with the final two digits. Closed lists include all relevant events, classifications, terms, court findings and exceptions. Mark a disputed row as varying. Open findings include special legislation, suitability of applying the Act to a right, intention and good faith. Give each agreement version, component, order, transaction and debt a distinct identity.

- **§§1–3, 7–8, 13.** Identify tangible assets, land and rights separately. Check special legislation per asset, issue and moment. Enter opening ownership before the first act and both sides of external transfers. The prior roster controls taking and abandonment. The resulting roster includes §3 acquisitions, §4 products and §7 losses. Ownerless status at the start needs evidence. Simultaneous rival takers, one co-owner abandoning a share and the content of Land Law §§15–20 need further work. §2 restrictions are supplied per category of act.
- **§§4–6.** Each new product has two distinct contributors with one bundle each. Identify the previous owner of each bundle or the worker. Work must change the other person's goods. Equal treatment of its value does not require physical inseparability. State principal status independently. Exact original shares use a numerator and denominator and positive values in a common unit. Give the enrichment amount separately. The duty can arise without a value finding. Other remedies are preserved without awarding damages. A prior charge or attachment follows the specific share, acquired accessory or payment claim. A pledge moved to a share or claim triggers the §5(c) duties on the creditor's demand. Mere extension to the accessory is treated differently. The steps under the Pledge Law and later enforcement remain external.
- **§§9–10.** Unequal contribution values rebut the sharing presumption until a change. Supply later contrary evidence. Record agreements between partners, parties and subject matter. For others test actual or constructive knowledge of both existence and terms. The transferor's two notice duties arise at the grant using the earlier roster. Compliance remains external. §9(e) identifies each incorporated Land Law provision, subject to the relevant binding term. A restrictive term can defeat the particular partner's ordinary demand. Separate a just judicial override, dissolution by agreement, an actual order, its sale method and execution. Record an order's end on completion or cancellation. Orders under §10 are accepted as decisions without trying their merits again.
- **§10A, 1995 only.** Identify the spouses' co-owned home rights at decision, then supply minor children, custody and operative court findings at the execution check. Require one suitable joint arrangement. An interim option needs a court-set period. The record supplies whether the finding still holds. A stay also bars ordering execution. Removing the stay gives no separate power to execute.
- **§11.** Record an independent statutory or contractual basis per debt and asset, including land. An alternative contractual term applies to its issue. The debtor's power to substitute adequate security precedes tender. Supply actual release independently. Voluntary surrender by the creditor ends the lien, and a fresh lien needs a new basis. Supply valuation findings and separability. The draft does not determine the exact portion to release or track assignment of the debt.
- **§12.** Compare undertakings pairwise, with substantive incompatibility supplied. Require distinct buyers, one promisor and asset, and no qualifying first performance through the second undertaking. Check the later buyer's good faith at both stages and consideration separately. Partial performance, intervening changes of good faith and global rankings among several buyers remain outside scope.
- **§§14–17.** Identify the State Assets Law amendment, the Interpretation Ordinance's two terms and saving for earlier enactments, and the repeal of books 8 and 10 of the Mejelle. Consolidating the amended laws and supplying earlier meanings require their own texts.

## Questions for review

1. **§17.** A person takes an ownerless bicycle on 1 January 1972. The original's 14 Shevat and Gregorian date conflict. Following the latter permits acquisition that day. Following the former could delay it. Both pinned editions use 1 January. Authority on the effect of a published correction would settle reliance in the interval. This also matters to other corrected commencement clauses. Compare the [original](movables-1971-08-06-0636-0184.facts) and [corrected](movables-1972-01-28-0646-0034.facts) checks.
2. **§10A timing.** A February division in kind remains pending on 2 March without alternative housing. Applying the new bar to execution stays it. Restriction to decisions made since publication leaves it outside. The draft follows the execution date. A transition rule or authority on pending orders would distinguish these readings for this and other procedural amendments. See [home](home.facts).
3. **§10A household.** With joint custody, is accommodation for both custodial spouses required, or just the spouse housing the children after partition? The draft protects each custodial spouse. It assumes at least one minor and a custodial spouse for a stay. Authority on split residence would clarify this family-specific issue. [Home](home.facts) tests shared custody with one parent omitted from the housing findings.

## Author checks

The reader cited all 17, 17 and 18 sections respectively. The draft suite passed 212 checks in 12 jobs, including 23 pinned checks per earlier edition. Each of the two earlier editions also passed the eight common records below, 124 checks apiece. These are author regressions.

The two dated manifests are pinned to their publications. The other manifests use the latest draft. Keep the pins when regenerating dated records, since the default in `tools/cases.py` is the latest edition. The legacy acquisition, combination, work, notice, partition, housing, lien and priority scenarios now use actual parties, property and moments.

To rerun the common checks on both earlier texts from the repository root, use the same records and contracts as the latest edition.

```sh
PYTHONPATH=tools python3 -B - <<'PY'
from pathlib import Path
from test import BOOK, whole
folder = Path('tests/movables')
for pin in sorted(folder.glob('movables-*.parts')):
    rules = (folder / pin.read_text().split()[1]).resolve()
    for name in 'title contributions labor shares partition liens buyers faith'.split():
        whole(folder / (name + '.parts'), lambda p: rules if p.is_relative_to(BOOK.resolve()) else p)
        print(pin.stem, name, 'passed')
PY
```
