# Dangerous Drugs Ordinance, new version, 1973

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

- The text is adapted from [Hebrew Wikisource, version 2987323](https://he.wikisource.org/w/index.php?oldid=2987323) under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- 2023 edition: [Sefer HaChukim 3104](https://olaw.org.il/laws/law-3104.pdf), page 62, §8 ([official PDF](https://fs.knesset.gov.il/25/law/25_lsr_3506195.pdf)). It changes only the second minister in §36ח(ב).
- §25ז(ז)(2)–(3) follows [Sefer HaChukim 2770](https://olaw.org.il/laws/law-2770.pdf), pages 129–130, instead of the mirror's repeated inspection clauses.
- June 2025 editions: [Kovetz HaTakanot 11879](https://olaw.org.il/takanot/takanot-11879.pdf), pages 1819–1820 (seven new items, wider chemical groups), and the correction of one word in [11896](https://olaw.org.il/takanot/takanot-11896.pdf), page 1876.
- Gaps: the original text of 10 July 1973 (series 6072, issue 27, page 526) and the amendment of 12 October 2020 (series 370, issue 8816, page 124) are not reconstructed, nor are other earlier versions. There is no conclusion on acts before 8 October 1973, and the start of later penalty amendments is not modelled.

## How to supply records

- Dates are YYYYMMDD. One act (`מעשה`) is one operation on one day. Possession and use are two acts.
- Closed lists are complete: what is missing did not happen. Licences, permits and proofs that the law puts on the accused or a claimant are recorded only when shown (§31(1)).
- Evaluations such as purpose, danger, urgency and reasonable suspicion are open.
- A lot (`חומר`) contains active components. The expert's identification supplies the schedule part, the relation to the item and any exclusion. An unidentified component stays open.
- Amounts under the second schedule are milligrams, or trade units for LSD. Doses are micrograms and concentrations are thousandths of a percent.
- Give birth dates for minors, schools and a trafficker's children.
- Two records named after the earlier editions test them. They have no `.facts` file because `cases.py` reads only the latest rules.

### Investigations before indictment under §36(b)

In all three editions, insert a proceeding name (`הליך`) between the seized item and date in `נפתחה_חקירה_נגד_חשוד` and `נסגרה_חקירה`. The opening records an investigation against a suspect without requiring the suspect's name. Give independently closable investigations different names even when they open together. Record a joint closure for each item and investigation it covers. A closure on or after opening ends that investigation on the closure day. The record cannot order events within a day.

[Investigations](investigations.facts) checks both errors from counting dates. Two openings on one day could make the first closure end both investigations. Two closures on one day could leave an investigation running. The second item has an explicitly disputed closure. [Forfeiture](forfeiture.facts) retains the single investigation and the separate safeguards after indictment under §36(a). The investigation bar concerns destruction alone.

One question remains open. Does an indictment on a separate matter concerning the same seized item end the §36(b) bar while another suspect remains under investigation without charge? The draft retains the existing check for any indictment concerning that item. It does not match an indictment to an investigation.

## Reading by section

- **§1, schedules.** Isomers, esters and ethers count in every division except the first of part A. Derivatives count only where the item says so and by a listed group. Only the 2025 additions are listed one by one, from 8 June 2025.
- **§§2–5, 13–20.** A permit needs every listed detail, the right person, goods and day. The 1971 convention replaces that of 1961 for the divisions the schedule names. Only the customs director licenses removal, while an authorized clerk may demand permits.
- **§§6–12.** One lot unlawfully held is enough. The permission in §11 covers part B only. §12 covers both parts.
- **§§25א–25ד.** A licence for medical self-use takes out of the chapter only the acts done under it. The way to a licence opens by a recommendation, a timely notice that none is needed, or the committee's route. A negative recommendation also opens it, since the decision is the manager's.
- **§§25ה–25יב.** Cancellation takes effect on delivery to the licence holder. The commander's order is cut off on day 30. A request made in time adds seven days, until the court decides. The day on which a period starts is not counted, also for the sixty days of a court extension. There is no offence under an order before its service, which the text does not say.
- **§§25יג, 34.** Failure to supervise is concluded only where a breach occurred.
- **§§26–28.** Obstruction requires a lawful inspection, or a lawful request to enter that was refused.
- **§§31–33.** Proof of ignorance removes liability for drug offences. Other mental elements, attempt, parties and the fine amounts belong to the Penal Law and are supplied.
- **§§35–36י.** The finding that the convicted person is a trafficker belongs to the verdict. The draft accepts it until the sentence and not later. A cancelled forfeiture cannot be replaced by other property. Property only intended for an offence can be forfeited after conviction, not in the civil route. The condition of a copy and an opportunity to answer covers drugs, not utensils.
- **§§37–38.** The two-year disqualification follows only repeated offences under the end of §7(ג).

Not modelled: committee observers, invitations and procedure (§25ד(ב), (ו), (ח)), notice and secret reasons of the confidentiality decision (§25י(ג), (ז)), the regulation topics of §36ט and §39(1)–(3), (5), the start dates of later penalty amendments, and the single substances of the schedules. Repealed §§29 and 30 are cited only through the label of §31(1).

## Questions for review

1. **§25ג(א).** The officer recommends against an applicant. May the manager still grant the licence? The draft says yes. The other reading requires a finding of no objection. `cannabis-advice.facts` records only that a recommendation was delivered, not what it says.
2. **§36ו(ב).** An order is given before proceedings, and a civil forfeiture request follows ten days later without an indictment. Does the order lapse after ninety days? The draft follows the words and says yes. See `civil-forfeiture.facts`.
3. **§31(3).** A person holds two lots of cannabis, of 15 grams and one gram, at once. The draft adds them and presumes that the possession was not for personal use. The other reading weighs each lot. See `possession.facts`.
4. **First schedule, June 2025.** Between 8 and 16 June the list printed a misspelt name for methylenedioxy. Was a derivative by that group a drug then? The latest edition says yes, reading the correction back. The 8 June edition leaves it open. See `additions.facts` and `2025-06-08-11879-1819.law`.
5. **§13.** A customs agent clears an import that its importer was fully permitted to make. Does the agent need a separate permission? The draft says yes, reading "the matter" as the help itself. The other reading looks at whether the import was permitted, as §14 does for a broker. See `offences.facts`.
