# Sports Betting (Regulation) Law, 5727-1967 (il2000737)

First approximation. Language models wrote the rules and author checks. No lawyer has reviewed them. The examples at `1a55bdb5` informed the treatment of successive appointments (refrigerator safety) and participation at the time of a request (military rescue).

## Sources

- [Mirror](https://he.wikisource.org/w/index.php?oldid=3026244), CC BY-SA 4.0, consolidated after Amendment 15.
- [Gazette](https://fs.knesset.gov.il/25/law/25_lsr_3028637.pdf), issue 3081, pages 650–657, adopted 30 July 2023 and published 3 August 2023. An earlier reading checked amendment sections 1–16, including the transitional council and the five-year exception.
- [Original law](https://fs.knesset.gov.il/6/law/6_lsr_211662.PDF), issue 509, page 143, supplies sections 12–14 as enacted.
- A stray amendment instruction in section 8ד, template markup and repeated pages were removed earlier. Intermediate versions and separate corrections were not backfilled.

## How to supply records

- Dates are YYYYMMDD, broadcast times HHMM. Budget amounts are in thousands of shekels, station commission and winnings in shekels.
- Each term of office has its own identifier. An extension is a new term of the same person.
- One receipt is one separately redeemable combination of bets. The holder on payment day may differ from the person coded on issue.
- A resignation is recorded with the authority that received it, and takes effect only at the one that made the appointment. The chief executive's must reach both the council and the Minister. A member of the old council needs a term record too, so that leaving can be recorded.
- `פעל_לגבי` records an approval, consent or consultation about one document. A missing approval counts as not given.
- A budget proposal needs all six components, zero included. Otherwise the floors remain an open finding.
- Unfitness, conflict, justification for absence, identity match and doubt, and sport content of a broadcast are findings that may stay open.
- No current order amount for identification, cash limit or broadcast order is assumed.

## Reading by section

- 4–4ב: seven of the thirteen members are its majority. A member continues after three years until replaced, for less than six more months. Removal needs a ground and a hearing. Consultation with the chair is needed only for absence. A member of the council that continued under amendment 15 §16 also leaves by resignation, change of status, removal or replacement (`leaving`).
- 5: votes count only at a meeting with a quorum. Abstentions are ignored. The chair may decide only after a second tie at another meeting (`ties`). A majority at a repeat vote in the same meeting is accepted, though §5(ב) could be read to bar that vote.
- 6(ט)–(יב): the chief executive's removal needs a ground and a hearing, and for poor performance also the Minister's approval (`leaving`).
- 7, 9: reports are due on fixed calendar days, and each transfer fifteen days after the due day, even if the report came early.
- 8א: the station cap is cumulative over the three bands.
- 8א1: broadcasts from 13:00 up to but excluding 19:00 are barred.
- 8ג: the public share is marginal above NIS 2,600 million. The balance percentage of the highest band reached applies to the whole turnover.
- 8ג(ג)(4): five percent is available only without prior use of the special allocation, from 3 August 2023 through 2 August 2028.
- 10ב: a possible win equal to the order amount needs no coding. The issue threshold uses the possible win, and the payment check uses the actual win.
- 9א, 9ב and 15 are historical. 8ב and 16 are repealed.
- 11–14 record the Penal Law text of 1964 as this law changed it. Later penal law is not reconstructed.

Not modelled: contents of delegated rules, the committee's qualitative duties, the choice of a member's substitute for a long incapacity (4א(ג)(2)), and support criteria under 9ב. Partial redemption under 10ב(ח) is handled only by one receipt per combination.

## Questions for review

1. Section 8ד(ב). Turnover is NIS 3,500 million and advertising NIS 60 million. Is the 70 million deducted from turnover before taking 1.75 percent, or from the result? The draft deducts it from turnover, so the spending is allowed. Deducting it from the result would make this branch almost never matter. Record: `marketing`.
2. Section 8ג(ב)(3). Turnover is NIS 3,000 million. Must the balance be 23 percent of the whole turnover, or 20.9 and 23 percent on separate bands? The draft uses the whole turnover, because the proviso refers to the council's turnover. Record: `floors`.
3. Section 4א(ב). A term ends and nobody is appointed. Does the six-month limit apply to the holdover, or only to a renewed term? The draft limits the holdover, and the member then leaves. Record: `council`.
4. Section 4ב(ד). A member resigns, or leaves the ministry. Is a hearing needed first, since the subsection also refers to subsection (א)? The draft ends the office without one. Record: `council`.
5. Section 10ב(ו)(1). A presenter's identity check has been done, but someone raises a doubt that is unresolved. Is payment barred at once? The draft leaves the answer open until the doubt is found to exist or not. Record: `identity`.

## Blind sample

A fresh same-provider model read the text and the rules without the tests or notes. It wrote 19 runnable records and two rejected ones, with 46 questions. Two answers differed before the repair. A second tie at the same meeting let the chair decide, and a member of the old council who had resigned still counted as serving. The chair now needs a tie at an earlier, different meeting (`ties.facts`), and the old council reads the events that end a term (`leaving.facts`). The rejected records could not name who received a resignation, or remove the chief executive without a hearing. Both can now be recorded (`leaving.facts`). With the records unchanged, 18 run and none differs. The nineteenth, the resignation, is now refused because it names no recipient, and it agrees once the recipient is added. No lawyer reviewed it.

## Later blind comparison

A fresh reader supplied three records. The engine accepted all 16 questions and rejected none. A separate replay reproduced all eight differences and eight agreements. After repair the same three files ran unchanged, with 16 agreements, no rejections and no new differences. These are now regression checks.

- Section 4B(c), one difference in three questions. Missing only the last of five meetings allowed removal because the count could start at that meeting. The draft now counts all meetings in the twelve months ending on the decision date. The text leaves the year unspecified. In `annual` the first January absence would suffice under a calendar year to date. It is exactly one third under the trailing year, until the oldest meeting drops out on its anniversary.
- Sections 5(b1), 4(b), 4D(d) and 10C, five differences in eight questions. Each member's request counts for the first meeting at least seven days later. Three members can renew the same topic. This assumes signatures for different meetings do not accumulate (`requests`). An earlier cessation no longer cancels reappointment. The returning chair owes notice to the minister and the security post is filled (`returning`). A cessation on the appointment date takes precedence.
- Section 10B(i), two differences in five questions. All three deletion deadlines now require a game subject to identification (`deletion`). The reader stipulated that full identification included guaranteed payment to the same participant and compliance with other law under 10B(k). The input assumes all those conditions together. A covered receipt still has a deadline even without proof of actual encoding (`identity`). Whether anything remains to erase is a separate factual question.

Outside those counts, section 4(a)(1) requires special grounds for the culture ministry director general. With no finding the engine had accepted the appointment outright. It now leaves eligibility open. The author checks in `returning` test both directions.
