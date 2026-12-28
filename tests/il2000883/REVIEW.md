# Review notes: Customs Ordinance [New Version] (il2000883)

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

- [Pinned mirror](https://he.wikisource.org/w/index.php?oldid=3108010), CC BY-SA 4.0, as amended through amendment 31. Chapter VI of that amendment (other guarantors) begins on 30 September 2026, six months after 31 March 2026 (`update.he.txt`).
- [Issue 3510](https://olaw.org.il/laws/law-3510.pdf): cover, page 350 (adoption), page 362 (section 23), page 369 (sections 36–37).
- [Amendment 28, section 1(1), page 256](https://olaw.org.il/laws/law-2702.pdf), also on the [Knesset site](https://fs.knesset.gov.il/20/law/20_lsr_491910.pdf). It corrects the mirror's merger of import and export into one definition in section 1. Sections 87 and 116 keep their wording.
- [Additional Knesset publication](https://fs.knesset.gov.il/25/law/25_lsr_12846788.pdf).
- The new version began in series 6072, issue 3, page 39, 29 July 1957. The Knesset record has an earlier gap (LawTypeID 6002, LawID 2001799, binding 47911). Earlier wording is not reconstructed. The bilingual glossary is outside the text and has no operation.

## How to supply records

- An act of the customs authority is a decision with one kind, one subject, a giver and a day (`נתן_החלטה`, `סוגה`, `לגבי`). It counts only if the giver held the power that day.
- For §4, give each separately revocable grant its own name on the decision roster. Keep this name distinct from the decisions made under it. Record `אצל` for a signed writing with the grantor, customs officer, grant name and day. Record the decision kinds in `סמכות_בכתב`. Supply `בוטלה_אצילה` for a written revocation with the revoker, grant name and day. The older register used the decision kind in place of the grant and omitted the revoker. In [administration](administration.facts) the former cancellation is recorded as a successor Director's act and the original grant covers all manifest amendments.
- Use `אצילה_לכל_הסוג` for a whole decision kind or list the specific subjects in `אצילה_לעניין`. For a narrower class, district or subdistrict mark `אצילה_לסוג_מצומצם_או_לאזור` and supply the open finding `העניין_בגדר_הסוג_או_האזור` for each grant, decision and day. A single grant can cover several subjects or kinds with the same scope. Record separately limited parts of one writing on its date. The model takes class and territorial membership from evidence.
- Closed facts are treated as false when absent. Complete the record before relying on a "no". Judgments such as reasonable suspicion, intent and reasonable cause are open and leave the answer open when absent.
- One consignment, package or vessel is one item. Keep each file small.
- Hours before arrival are whole hours. Working days are not derived: record the last working day of each count (`יום_אחרון`, `יום_עסקים_שלישי`).
- A stay, prohibition or restriction holds until its end is recorded (`תם_עיכוב_התשלום`, `תם_עיכוב_הקנס`, `הוסר_האיסור`, `הוסרה_ההגבלה`). A sanction set aside on appeal is `בוטל_העיצום_בערעור`. A sum merely reduced on appeal is not covered.
- After a warning, record a later day on which the breach went on (`נמשכה_לאחר_התראה`). `ימי_המשך` counts days only for the amount.
- Record payment once with `שולם_מכס`, and zero duty as `סכום_המכס` 0: unpaid duty blocks release.
- Duty amounts, tax differences, price additions and daily rates are measured outside these rules. Pounds, new shekels and fines fixed by section 61 of the Penal Law are not converted.
- Record a tax difference of 0 when there is none. Percentages yield only whole amounts.

## Reading by section

- 1–13: ownership, ports, delegated power, working hours.
- **§4.** The original officer, kind and day question asks whether the officer holds some power of that kind. Use `מוסמך_להחלטה` for an individual decision, including its withdrawal. In [delegation](delegation.facts) the grant for A leaves B's document missing under §62(d). [Revocation](revocation.facts) checks two grants on one day. The Director in office can revoke one without ending the other or cancelling an earlier waiver. The officer must hold customs office at grant and exercise. The model uses day-level events, including a revocation from its recorded day. [Scope](delegation-scope.facts) distinguishes limited and general grants and preserves the Director's own authority and the collector's permission.
- 14–39: control begins on import (section 144) and ends on delivery or export. Security, luggage and post.
- 40–67: prohibitions and transit, ships and unloading, manifests, declarations and release. A late declaration does not cure a missed deadline.
- 68–99: annual licences, stored goods, shortage, sale.
- 100–123: export, clearance, ship stores.
- 123א–155: who pays, when, at which day's rate, valuation in the statutory order, refunds, payment under protest.
- 156–162ג: drawback, including the tourist's five steps.
- 163–206: coasting, agents, searches, seizure, holds for rights holders, forfeiture.
- 207–223: offences and maximum penalties. 223א–223יח and the Schedule: administrative amounts, procedure and publication.
- 224–241: proceedings, burden, electronic delivery, composition, secrecy, reportable opinions and positions.

The content of regulations is not modelled.

### Requests for reasons and fine demands

For §§61 and 203א, insert a demand name between the person and the date in the facts below. Use a distinct name for each matter, even on the same day. If one document or hearing covers several matters, record that event on the same date against each matter it covers. The older person-and-day questions ask whether any matching demand qualifies. Use the questions with a demand argument to distinguish simultaneous answers.

[Reasons](reasons.facts) treats `דרישת_נימוקים` as a request by a captain or another person concerned about a particular stoppage or prohibition. Record `נמסרו_נימוקים` when the written reasons for that request reach that person, on or after the request day. Delivery to another requester leaves the first person's question outstanding. The record does not decide entitlement to another copy of an answer already received.

For a fine, use the same name for the opportunity to respond, receipt of the written demand, payment, appeal, stay, end of stay and successful appeal. The person is the addressee whose fine is at issue, including where someone else pays it. Record full settlement only. Separate demands for distinct fines can have different outcomes. The draft assumes one demand per fine, one stay at a time on that demand, and the same day for receipt and notice of imposition. Payment and appeal periods can have different starting events in §203א(a) and (c)(1). A recorded successful appeal supplies its own evidence of the outcome.

[Fine appeals](fine_appeal.facts) treats Ruth's single February opportunity as covering both demands. The original record did not specify its scope. The March fine stays cancelled when the June demand arrives. On June 2 neither fine attracts a surcharge. By August only the second does. [Separate demands](fine_demands.facts) gives Noa an opportunity on just one demand. Dan pays one fine and successfully appeals the other, with no payment to refund on that appeal. For Gal the court lifts only one of two stays. The surcharge then depends on the expressly disputed payment. Omitted payment or response facts otherwise count as absent.

### Proof of agency

For §168(b)–(c), record a signed authorization for one agent and owner in `הרשאה_חתומה`. If the agent files, supply `הגיש_הרשאה` with agent, owner and date, and record any separate authentication in `חתימה_אומתה`. If the owner files, supply `הגיש_בעל_הטובין_הרשאה_במסר_מאושר` with owner, agent and date. Both filing registers are closed. Assume the prescribed form and an electronic message signed by the filer as required by §230B(a). The draft assumes one authorization per pair and leaves special outage arrangements under §230H aside.

The draft reads the owner's submission under §168(c) as sufficient filing. It waives only separate authentication of the owner's signature. In [Owner filing](owner_filing.facts) Dana's filing lets Ronit act and declare from May 2 without a §223B(e) ground. Dan's own filing for Dana without authentication gives that ground and leaves him without authority. The authenticated filing for Gal lets him act for Gal.

[Agency](agency.facts) separates permission to act under §168 from an officer's discretion to refuse recognition under §169. Record each proposed or actual demand separately, even on the same day. Supply the agent's claim for that occasion and any demand by a serving customs officer for proof from the named principal. Omitted claims and demands count as absent. A failure to show written authority on that demand permits refusal. Missing evidence of the response leaves that power open. Filing authority under §168 does not settle what was shown on demand.

The draft retains the §1 customs agent status check from the §168 context. A claim alone by someone without that status falls outside this test. Section 169 says “agent” and may also cover others, such as a passenger's nominee under §168(d). The reader leaves §§170 and 171 uncited because the supplied edition marks both as repealed.

### Searches and arrest

[Searches](searches.facts) replaces the shared suspicion finding with two open findings per officer, person and day. Section 184(a) concerns unlawful carriage of the listed goods. Section 195 concerns reasonable grounds to believe the person committed, attempted or was involved in smuggling, unlawful transport or possession of smuggled goods. Supply each separately. These routes assume stable grounds during that day.

For §184(b)–(e), use a fresh demand key for each proposed external search, including repeated requests at the same crossing. Record passage at the station, the officer’s grounds and prior request, and any written consent for that search. The date is the day of assessment. The request names the officer first and the written response names the person searched first. Missing grounds stay open. The detailed question in [external_search.facts](external_search.facts) checks one proposal. The older daily question asks whether any proposal qualifies.

The old ordinary assent row did not establish a prior request. The revised example expressly supplies requests for both kinds. Under §184(b) the visual route tests the request and items (2)–(5) also require written consent. The draft assumes a qualifying drug-unit appointment and a designated station when recorded. It does not decide what the separate procedure law referenced by §184(c) requires after a refusal.

## Questions for review

1. **Section 200א(ג), (ז).** A licensed credit provider's guarantee is lodged on 29 September 2026 and the hold continues the next day. Does it become valid then, or must it be lodged again? The draft looks at the day of lodging. `rights_hold.facts` shows both days.
2. **Section 70(ג).** A licence is first granted in June and its fee is paid before the grant. Does the 1 January date defeat it? The draft accepts payment up to the day of grant. An existing licence paid on 2 January has expired. `warehouses.facts` shows the existing licence.
3. **Section 190(א).** Goods are seized on 31 January. Does the month end on 28 February or run into March? The draft ends it on 28 February. `seizure.facts` shows 28 February and 1 March.
4. **Section 223ו(ב).** A second breach occurs within two years of the first, but before any sanction was imposed for the first. Is it a repeat? The draft requires the earlier sanction to exist on the day of the second breach. `administrative_repeat.facts` shows a sanction imposed in between.
5. **Schedule row 5 and section 223ב(ח).** The section speaks of a warehouse licensee, while the row names a holder of means of control who transfers them. Who pays the 40,000? The draft sets the amount for whoever is recorded as the violator. `administrative_amounts.facts` shows the amount.
6. **Section 223יד(א).** A breach goes on for ten days after a warning. Is the demand for the base sum plus the days, or for the days alone? The draft adds the days to the base sum.
7. **Section 223יח(ג).** An indictment is filed after a sanction was imposed but before it was paid. Is the sanction still collected? The draft stops collection and keeps the sanction as an earlier one for a repeat. `sanction_bars.facts` shows both days.

## Reading audit

A second same-provider model read the law beside the rules without the engine and reported 12 mismatches, in sections 42–43, 57, 62, 112, 192, 203א, 212 with 231ד–231ה, 223ה–223ו, 223יד, 223טז and 223יח. All 12 are repaired, with regression situations in eight new facts files. Its arguable points on sections 47, 48, 50, 84, 104(ב), 200א(א)(1), 206(א), 223ב(ד) and 237 remain unchanged, and no lawyer reviewed any of this.
