# Joint tenders by local authorities, 1972

First approximation. A language model wrote 30 author checks per printing. No lawyer reviewed this draft. At `1a55bdb5` refrigerator safety informed ordering publication and contracting, and military rescue informed matching the committee, authority, decision and signature. Both had two clean model readings without legal review.

[Gazette 666, pp. 155–156](https://fs.knesset.gov.il/7/law/7_lsr_211652.PDF) and [printing correction in Gazette 670, p. 6](https://fs.knesset.gov.il/7/law/7_lsr_ec_317369.pdf). The partly illegible §9 heading follows the [consolidation](https://he.wikisource.org/w/index.php?title=חוק_הרשויות_המקומיות_(מכרזים_משותפים)&oldid=970456). Its operative text follows the printed ציבורי. Assume commencement on publication, 4 August. The correction uses publication on 2 November for both dates as there is no separate adoption date.

§§1–3. Give each tender a fixed subject, purpose and complete group of authorities, including unions of cities. Supply the approved budget finding for each or the minister's authorization. An actual joint decision, order or direction can require prior joint public notice. Simultaneous publication fails. Unknown sequence on one day remains open. Orders and decisions are assumed to continue. Record the relevant acts already effective when contracting.

§§4–6. The committee requirement is triggered by an actual qualifying decision or instruction. Procedure and composition require Knesset Interior Committee approval, which can remain open. Supply actual committee membership, decisions and signatures. Substitution for a council decision can precede a signed contract subject to joint supervision.

§§7–10. Check one final settlement per tender, exact whole amounts and integer percentages of preparation and committee costs together. Supply each proposed budget change and its fiscal year finding. Use a distinct contract for each tender and approval for the particular authority, contract and winner. §9 alone does not resolve competing mandatory tender duties. §10 identifies the responsible minister.

Run `python3 -B tests/tenders/compare.py` from `israel/` to compare the same facts under both printings. The dated manifest preserves the August text. Only the fresh direction on 2 November changes the expected result.

## Questions for review

§3(b). A minister directs two authorities to tender for a park in August. The printed “specified matter” permits this despite the sewerage heading. The draft applies “sewerage” to fresh directions from 2 November. The earlier assumption that the correction applied from August would also defeat the park direction, committee requirement and §8 power. Check the legal effect of printing corrections across laws. See checks 8–14 in `tenders.facts`.

§8. A general §3(a) sewerage order makes a joint tender necessary, and a special reason justifies adjusting this year's budget. The draft permits the change. Requiring an affirmative §3(b) direction would exclude it. Check what counts as ordering a tender in the general order example. This issue is local to the cross-reference.

§9. A private organization publishes a tender. Even with ministerial approval the draft excludes its winner because it reads “public” as qualifying both organization and institution. Limiting it to institution would permit the contract. See the private organization check. Similar adjective scope can arise elsewhere.
