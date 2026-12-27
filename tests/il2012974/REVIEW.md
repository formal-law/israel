# Economic Efficiency Law (Legislative Amendments for the Budget Targets of 2017 and 2018), 5777-2016

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* Original law: SH 2592 (29 December 2016), pp. 217–318, https://fs.knesset.gov.il/20/law/20_lsr_366872.pdf. All pages were compared with the text in an earlier pass.
* Pinned consolidation: https://he.wikisource.org/w/index.php?oldid=3106131, CC BY-SA 4.0. Amending directives that the consolidation shortens were restored from the printed pages.
* Latest amendment: SH 3055 (28 June 2023), p. 512, https://fs.knesset.gov.il/25/law/25_lsr_2800099.pdf. It repeals §25א(b).
* SH 2606 p. 428 §41 changes terms in §§105, 108 and 110. SH 2691 p. 166 §§15 and 17 delete §103(1) from 1 March 2018 and §104(a). Bill 2161821 §26 supplies the later psychiatric dates and the 40% ceiling. The Health Committee reference in §78 comes from a later amendment.
* The table of chapter IV is printed for 2024 in the section and headed 2025 in its last column (pp. 227–228). The mismatch is kept. That column does not by itself authorise a payment for 2025.
* Chapter XII (§§115–148) was annulled in HCJ 10042/16. Its supplement follows the consolidation. The print (p. 313) has other constants, and the order that changed them was not found.
* §§149–150א carry no annulment mark in the consolidation of this law. Every clause they inserted is marked repealed in the pinned consolidations of the three laws they amend. They are therefore treated like chapter XII.
* The rules state the amendments as this law made them. Later changes to the amended laws are not followed.

## How to supply records

* The law is sliced into 26 chapters, a shared hospital part, the chapter IV table, a calendar and a list of office holders. A record names its slice in the first line. The prefix of each input shows its part.
* Dates are `YYYYMMDD`. A record must contain each date it asks about. Parts 14 and 15 also need 1 January 2017 and 2018 and 30 June 2016, and part 18 needs 1 July 2017. A missing one stops the run with an error.
* Inputs marked closed are complete registers: an act that is not listed did not happen. Inputs marked open are findings for a person, and a missing one leaves the answer open.
* Do not list future acts as if they had happened. A late act ends the duty but does not erase the lateness.
* Amounts are whole shekels unless the input name says millions. A computed amount that is not whole has no answer. Declare each amount that the rules should return.
* Growth rates in part 9 are factors of 100,000. Each record there starts with `סוג תקט_גורם = 100667, 100800, 101200, 101400, 102820, 103120` and adds its measured factors. Part 10 needs members for `תקי_שיעור` and `תקי_דירוג`.
* Chapter XII and §§149–150א act only when the record states the scenario before the annulment for the year. Without it no duty, power, offence or exemption arises.

## Reading by section

* **§§1–19, pension saving by the self-employed.** The warning period runs from dispatch and includes day 90. A deposit within it counts for the earlier year but gives no retroactive rights. The fine starts with 2018. Prior withdrawals, tax credits and indexation come from outside.
* **§20.** Each deposit is one item. Only the excess is taxed on deposit. Percentages of fund profits stay with the fund.
* **§§21–26.** Grants need the right minister in office on the day of the decision. All 61 rows of the table are stated.
* **§§27–38, defence budget and pensions.** Decision B/136 is not printed in the law, so conformity with it is an open finding. Averages limit the minister's rules and not the pension of one person.
* **§§39–53, injury in service.** Injury is tested by the day of the event and illness by the day of the claim. Causation and the special character of the service are open. The earlier law is outside the text.
* **§§54–79, hospital payments.** Yearly totals enter as measured. The rules compute ceilings, floors, reductions and payment dates. Consumption of exactly 92% or 95% gets the same floor from both neighbouring ranges, although §57 does not mention those points. A tie between two service types in §62(a)(3)(b) is an open finding. So is the force of a defective agreement before it is cancelled under §70(b).
* **§§80–86, investment and preferred technology.** An objection is deemed accepted when more than eight months pass without a decision. The count follows calendar months, including month ends. External approvals and the group's consolidated income are records.
* **§§87–99, income tax.** Rates and brackets are stated for the years printed. Economic purpose, private use and the character of an activity are open findings.
* **§§100–111, national insurance.** The rules cover contributions, objections to disability decisions, collection from recipients and controlling holders, and employers. Benefit amounts in the amended law are outside.
* **§§112–114.** Early retirement in the civil service and the sports betting council. Transfers are counted up to the last day allowed.
* **§§115–150א, annulled.** The text is reconstructed for a stated scenario only. Purpose of evasion, reasonable time and suspicion are open. The yearly tax input leaves out additions under §130(b), which have their own due dates. The exponent and the logarithm of the area are computed outside, in thousandths, and the rules check the formula.
* **§§151–153.** Payments of the Airports Authority. Each instalment is tested by what was paid by its last day.
* **§§154–164.** Municipal election finance, survivors' grants, the long school day, reading groups and savings for each child. A school year is named by the calendar year in which it opens. Indexation uses supplied index values.
* **Commencement.** 1 January 2017 under §164 unless a section says otherwise.

`tools/audit_measurements.py` reports no candidate declarations.

`tools/audit_numbers.py` lists nine numbers, all derived from the text. Six are the growth rates of §§54, 55 and 61 as factors of 100,000. 3124 comes from joining the 55% and 33% bands of §62(a)(3) at 108%. 6935/7300 is 95% of a yearly price per day. 44210 is 30,000 + 7,482 + 6,728 from the chapter XII supplement, in thousandths.

## Questions for review

1. **§103(17).** An employer receives a notice of intent on 1 January and does not answer. The demand may count from that day or from the end of the 45 days. The draft leaves the choice open. Lateness after 75 days follows on both readings. Record: `ec20-employers.facts`, questions 3 and 4.
2. **§96(a).** A shareholder drew a loan before 2016 and did not return it by the end of 2017. The text exempts a returned balance and does not say when the unreturned one becomes income. The draft leaves a charge at the end of 2017 open. Record: `ec16-withdrawals.facts`, question 4.
3. **§156(2).** The extra 15% for the 2018 elections excludes “(a)(1)(3)”. This may mean paragraph (3) alone or paragraphs (1) and (3). The draft excludes (3) and leaves (1) open. Record: `ec26-elections.facts`, question 4.
4. **§20(1).** A worker has two employers, and each deposits less than the yearly severance ceiling. Together they exceed it. The draft applies one ceiling to all employers and taxes the later excess. A ceiling for each employer would tax nothing. Record: `ec03-deposits.facts`, question 2.
5. **§55(c).** Growth rates differ between types of hospital service. The draft computes the overall ceiling as the sum of the ceilings by type. One rate applied to the total would give another amount. Record: `ec09-ceilings.facts`, question 4.
