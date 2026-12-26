# Movables Law 1971

**First approximation** across three editions, with corrections after one blind model sample. Language models wrote these rules and tests. No lawyer has reviewed them. At revision `1a55bdb5` the [refrigerator example](../fridges/REVIEW.md) informed the separation of control, intent and the actor's conduct. The [military rescue example](../rescue/REVIEW.md) informed the treatment of earlier events, changes of participants and later consequences. Both examples had two clean model readings.

## Sources and dates

- The [original Act](https://fs.knesset.gov.il/7/law/7_lsr_210195.PDF) occupies pp. 184–186 of issue 636. The Sale amendment below its signatures has a separate event. Text adapted from [Hebrew Wikisource revision 1387276](https://he.wikisource.org/w/index.php?oldid=1387276) with §§14–15 restored from the gazette and punctuation normalized.
- The [correction in issue 646](https://fs.knesset.gov.il/7/law/7_lsr_ec_317334.pdf) of 28 January 1972 changes only the Hebrew month in §17. Publication day stands in for the undated correction in the enactment field. The printed Gregorian commencement remains 1 January 1972.
- The [amendment in issue 1507](https://fs.knesset.gov.il/13/law/13_lsr_211105.PDF) appears above the State Comptroller amendment. Its §2 adds §10A, provisionally effective on publication, 2 March 1995. Its §1 concerns the Land Law. The separate sale condition and tenant protection amendment there do not appear in Movables §10A.

## Record and scope

Dates use `YYYYMMDDnn` with the last two digits ordering same-day changes. Closed lists of events, terms, classifications and court findings are complete. Mark disputed rows as varying. Use separate identities for agreement versions, components, orders, transactions and debts.

- **§§1–3, 7–8, 13.** Separate tangible assets, land and rights. Special legislation and adaptation to rights are open by issue and moment. Enter opening title or ownerlessness before the first act and both sides of external transfers. Taking and abandonment use the prior owners. Both update title, as does combination. Supply intent and legal or contractual restrictions. Simultaneous rival takers, abandonment by one co-owner and Land Law §§15–20 need further work.
- **§§4–6.** Model two contributors with one bundle each. Work must change the other person's goods. Supply principal status, positive values in a common unit and enrichment separately. Original shares are exact fractions. The duty to pay can arise before valuation. Other remedies survive. A prior charge or attachment follows the specific share, accessory or payment claim. A pledge moved to a share or claim triggers §5(c) duties on the creditor's demand. Extension alone does not. Pledge Law steps and later enforcement remain external.
- **§§9–10.** Record changes in proportions, binding terms and actual or constructive knowledge of existence and terms. Supply contrary evidence after reapportionment or a change in owner count. The grant triggers two notices using prior ownership. Compliance stays external. §9(e) identifies incorporated Land Law provisions subject to the agreement. Distinguish a restricted demand, judicial override, dissolution by agreement, an actual order and its execution. Record completion or cancellation.
- **§10A, 1995 only.** Identify spouses' home rights at decision. Supply minor children, custody and current court findings at execution. Temporary housing requires a court-set period. A stay bars ordering execution. Lifting it grants no separate power.
- **§11.** Record each lien's external basis per debt and asset, including land. Contract terms displace particular issues. Supply release, payment, valuation and divisibility. Voluntary surrender ends the lien. A fresh lien needs a new basis. Exact portions to release and debt assignment remain external.
- **§12.** Identify conflicting promises to different buyers by one promisor for one asset. Check first performance through the second promise, then consideration and good faith at both stages. Rescission, partial performance and rankings beyond pairs remain external.
- **§§14–17.** Identify the State Assets amendment, the Interpretation Ordinance definitions and saving for earlier enactments, and repeal of Mejelle books 8 and 10. Earlier meanings and amended statutes need their own texts.

## Questions for review

1. **§17.** A person takes an ownerless bicycle on 1 January 1972. The original's 14 Shevat and Gregorian date conflict. Following the latter permits acquisition that day. Following the former could delay it. Both pinned editions use 1 January. Authority on the effect of a published correction would settle reliance in the interval. This also matters to other corrected commencement clauses. Compare the [original](movables-1971-08-06-0636-0184.facts) and [corrected](movables-1972-01-28-0646-0034.facts) checks.
2. **§10A timing.** A February division in kind remains pending on 2 March without alternative housing. Applying the new bar to execution stays it. Restriction to decisions made since publication leaves it outside. The draft follows the execution date. A transition rule or authority on pending orders would distinguish these readings for this and other procedural amendments. See [home](home.facts).
3. **§10A household.** With split custody, each parent has a home suitable for the children living there. The draft lifts the stay. A reading requiring all children together would maintain it. With joint custody each home must cover the shared child. The text does not resolve split residence or custody schedules. See [custody](custody.facts) and [home](home.facts).

## Blind sample and corrections

One blind model sample on the latest edition produced 24 submissions. One syntax error and four duplicate-evidence records gave no answers. Replaying the 19 valid records reproduced 12 differences in 45 answers. Eight changed after correction. These runs do not establish general accuracy.

- **§§2, 11(c).** [Substitution](substitution.facts) checks the owner's possession restriction and the effect of sufficient security immediately and later. An adequate substitute provided by the debtor now ends retention and its restriction on immediate possession. An insufficient tender or a contractual exclusion does not release the goods.
- **§§4, 9(b), 10(c).** [Transfers](transfers.facts) keeps a 75/25 division when a buyer simply replaces one owner. [Directions](directions.facts) distinguishes replacement, express coexistence and revocation. The default reading assumes a new valid method replaces the previous one.
- **§10A.** [Custody](custody.facts) allows two suitable homes without requiring the separated parents to live together. Only the 1995 edition changed here.

Four answers still differ on the original records. In §4(b) the paint and the paint contribution had distinct identifiers with no link. [Accessory](accessory.facts) adds the new link and checks that unrelated stock stays put. Later transfers need entries for each tracked asset. The other three differences reflect disputed readings. [Transfers](transfers.facts) flags a missing value and keeps the §9(b) presumption until rebutted, leaving exact shares uncalculated. [Shares](shares.facts) tests §9(c) knowledge when the agreement is invoked, so learning the terms later can bind prospectively. The alternative fixes knowledge at entry. It also keeps the §9(d) duty to notify every other existing partner, even a recipient who already knows of the grant.

## Author checks

The reader cited all 17, 17 and 18 sections respectively. The draft suite passed 270 checks in 17 jobs, including 23 pinned checks per earlier edition. Each of the two earlier editions also passed the twelve common records below, 172 checks apiece. These are author regressions.

The two dated manifests are pinned to their publications. The other manifests use the latest draft. Keep the pins when regenerating dated records, since the default in `tools/cases.py` is the latest edition. The earlier scenarios now use identified parties, property and moments.

To rerun the common checks on both earlier texts from the repository root, use the same records and contracts as the latest edition.

```sh
PYTHONPATH=tools python3 -B - <<'PY'
from pathlib import Path
from test import BOOK, whole
folder = Path('tests/movables')
for pin in sorted(folder.glob('movables-*.parts')):
    rules = (folder / pin.read_text().split()[1]).resolve()
    for name in 'title contributions labor shares partition liens buyers faith accessory transfers directions substitution'.split():
        whole(folder / (name + '.parts'), lambda p: rules if p.is_relative_to(BOOK.resolve()) else p)
        print(pin.stem, name, 'passed')
PY
```
