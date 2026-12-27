# Regulation of Investment Advice, Investment Marketing and Portfolio Management Law, 1995

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

[Consolidation](https://he.wikisource.org/w/index.php?oldid=3085782), adapted under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). [2026 Gazette](https://fs.knesset.gov.il/25/law/25_lsr_12846788.pdf), [1995 print archive](https://olaw.org.il/laws/law-1539.pdf), [original](https://fs.knesset.gov.il/13/law/13_lsr_207777.TIF).

Gazette pages checked: 3510 pp. 350, 360 (section 16, with the guarantee wording read from the rendered page), 369 (sections 36–37), 387–388 (sections 54–55 and the banking section 1 definitions), 403 (banking section 8), text extraction. 1539 pp. 428–429, sections 43–46, from rendered pages to restore incorporated text.

Two changes of 2026 have different starting days. The tiny-bank exception applies from publication, 31 March 2026. The guarantee from another guarantor counts from 30 September 2026. The consolidated text prints both as in force. Earlier amendments are not reconstructed: rules other than those of sections 47–48 are applied as they read now, also to earlier days.

## How to supply records

The law is cut into 11 parts, each with a record in `il2000451.units/`. The other records are the `.facts` files. The first line of each names the part it uses.

* Days are `YYYYMMDD`. A status holds from its first day and no longer holds on the day recorded as its end.
* Control, holdings, employment, office, directorship and partnership are links between two persons with a start and an end. A link with no recorded start already existed. Rates are in hundredths of a percent, so 1,000 is ten percent.
* A licence has a holder, a kind, a day of grant and, if there was one, of cancellation, suspension and end of suspension. Restoring a cancelled licence is a new licence.
* An engagement is one client with one provider. The provider is the corporation, or the individual when acting alone. An act is one piece of advice or one trade within an engagement, with the individual who did it.
* Record a client's consent only if it was given before the act and for that act. The exceptions are the consents that have a day of their own.
* Registers of events, persons, decisions and amounts are closed: what is not listed did not happen. Evaluations are open, for example whether advice suits the client, whether a fact is material, or whether a demand is unreasonable. If they are missing the answer is "open".
* For a qualified client, an unmeasured fortune, equity or number of trades has its own open input. A recorded amount decides the test.
* A calculated sanction is found only if the record or the question lists the amount.
* The size of a portfolio group on 31 December is supplied for the whole group. So are the numbers of clients and of clients harmed, if they are not all listed by name.

## Reading by section

* **1, schedule 1.** Advice by someone with an interest in the asset is marketing. The interest is tested on the day of the advice, for the individual and for the provider. Commission refunds and distribution fees under 17(b)(3)–(5) are no interest. Qualification is tested on the day of engagement.
* **2, 3, 9, 10A–10I.** For each act: which service it was, whether the provider and the individual could give it, or whether an exemption covered it. A bank may not manage portfolios even where section 3 exempts the service. Foreign practitioners act only while registered with the licensed corporation.
* **4, 4A.** Each holding has an origin and a day of purchase. The seven days run from the licence or purchase. Concentration rules use the published lists and the statutory rates.
* **5–8A, 10, 20C, 20D, 41, 48.** Eligibility, the bars in 7(c1)–(c3), refusal, hearing, cancellation, suspension and renewal are separate. An open unfitness circumstance leaves entitlement open. Exceeding the tiny-bank threshold is recorded for each fiscal year. For an ordinary bank record its years too, otherwise it is treated as tiny.
* **3(a1)–(d), 9(c), 10C, 11–21.** One table states which sections bind each engagement: full licence, licence limited to money funds, bank, foreign practitioner, exempt with a qualified client, exempt with up to five clients, exempt for money funds.
* **16(b)–(d), 22–26.** Trades in an affiliated underwriter's securities, separation of assets, records kept seven years, and quarterly reports. A late report ends the duty and the lateness remains.
* **24A–24K, schedule 1A.** The chapter binds from the seventh month after the company first became large. The missing appointments are duties until filled. Conditions of the Companies Law for external directors are inputs. The general clause 24B(f) and the manner of committee work are left out.
* **27–29, 40D, 40E.** Yearly, immediate and January reports, demands for information, entry, supervision instructions and their publication. An information demand binds if whoever made it was authorised on that day. The immediate report also covers a new ground for cancellation or suspension. Record it under the same kind of event as a licence condition that lapsed.
* **38A–38L, 39, 40, 40B, 40C, schedules 2–4.** Breaches are entered with the item of schedule 2. The other parts say whether a duty was broken, and no rule links the two. The numbered breaches (3)–(29) of schedule 4 are one input. The procedure of the Securities Law is only referred to. The cap of section 38E is the 2,000,000 shekels printed in the text. An updated cap may be recorded.
* **30–38, 40A.** Repealed or renumbered. They are cited only to say so.
* **42–46, 49.** Who must propose, be consulted or approve before the Minister makes regulations. The amendments of 1995 are stated as enacted, not as those laws read today.

No measurement flag remains.

## Questions for review

1. **Section 3(a)(3).** Someone without a licence advised five clients since January and takes a sixth in February. Is the February advice to the first client unlawful, or only the service to the sixth, or everything since January? The draft counts clients up to the day of each act, so everything from the sixth client's start is unlawful and earlier advice stays exempt. `exemptions.facts`.
2. **Section 3(a1)(1).** Someone exempt with up to five clients manages one portfolio. The text applies "chapters 3 or 4, as the case may be". Does chapter 4 replace chapter 3 or join it? The draft applies chapter 3 always and adds chapter 4 for management. `regimes.facts` shows the advice side only.
3. **Section 1 with section 2.** A licensed adviser recommends one fund whose manager pays the adviser. Is this advice in breach of the duties, or marketing without a licence? The draft says marketing, and so unlawful for an adviser. `practice.facts`.
4. **Schedule 1A with section 24J.** A company had 1,001 clients on 31 December 2025 and 900 a year later. The draft keeps it large for three years from the first 31 December on which it fell short, until 31 December 2029, whatever happens during the year. A reading that counts from the actual drop would end earlier. `board.facts`.
5. **Schedule 3, item 1.** A company with 100,000,000 shekels under management owes 68,273.77 shekels for a part A breach. The text has no rounding rule. The draft drops the fraction. `sanctions.facts`.
