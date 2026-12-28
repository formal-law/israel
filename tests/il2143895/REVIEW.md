# COVID-19 economic assistance programme (temporary measures)

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military
rescue examples at `1a55bdb5` through the author brief.

## Sources

* Original law, SH 2835 pp. 298–323, passed 28 July 2020, published 29 July 2020:
  <https://fs.knesset.gov.il/23/law/23_lsr_578653.pdf>, <https://olaw.org.il/laws/law-2835.pdf>.
* Amendment 8, SH 2987 pp. 972, 981–982 §§19–21, published 4 July 2022:
  <https://fs.knesset.gov.il/24/law/24_lsr_644747.pdf>, <https://olaw.org.il/laws/law-2987.pdf>.
* Pinned consolidation, CC BY-SA 4.0: <https://he.wikisource.org/w/index.php?oldid=2934125>.
* An earlier session compared the consolidation with rendered pages of SH 2859 p. 30, SH 2861 pp. 47–48, SH 2868 pp. 82–89,
  SH 2896 pp. 274–279, SH 2907 p. 338, SH 2923 pp. 388–394 and SH 2955 pp. 726–735. This pass did not reopen them.
* Corrections kept in the text: one garbled word in chapter 6A corrected from SH 2923 p. 389, editorial annotations and list marks
  removed. §21 of SH 2987 prints the title with a spelling that differs from the original law.
* Historical gaps: the ministerial orders, the extension orders and the laws that this one amends are separate sources. The rules
  read the wording in force on 4 July 2022. For isolation that began before 5 August 2021, SH 2923 §16 kept earlier conditions
  that are not reproduced here.

## How to supply records

* The law is checked in 20 parts, listed in `il2143895.slices.json`. The first line of a record names its part.
* Dates are YYYYMMDD and months YYYYMM. Isolation pay is in agorot, other sums in shekels. Rates use the unit named by the type.
* Closed inputs are registers: an unlisted event did not happen. Findings of fact such as cause, intent, reasonable basis
  or harm to justice are open and stay unknown when missing.
* A computed amount or date is found only if the record contains it. List candidate sums and the thirtieth or month-end day that a
  rule computes. Several parts have a control beginning with the word for “missing” that reports such a gap. List every month
  of a run in the chapter 3 records.
* A claim has one claimant, business, chapter and period. An isolation period belongs to one worker or self-employed person and
  one obligation. The other parent has a separate period, linked to the first.
* For §2 registration, receipt of registration information and proof of nonemployment, insert a date between the insured
  person and the event date. Use the employment cessation date for registration, the registration date for receipt and
  the claimed day for proof. Treat one person's registrations on one date as a single registration. For evidence covering
  several claimed days, repeat the proof date for each day covered. One registration can serve several days of the same spell.

## Reading by section

* **§1.** Limits are in basis points of the base year named by the amended law. Other fiscal data are external.
* **§2.** The first qualifying publication in each range decides. Registration within seven days may follow filing but
  must have occurred by assessment. For §179B(c) require proof covering the period claimed. If the person had registered
  for this spell by filing, the institute must still lack information on that registration at assessment.
  [The two-spell test](unemployment-spells.facts) separates a delayed receipt
  for August from September's registration and tests proof for different days. Other routes to unemployment status
  remain outside this question. Conditions of the amended insurance law that the text only names are inputs.
* **§3.** The determining period begins on 1 March 2020, taken from the amended law because this text is silent. Early low
  unemployment does not end it before 31 December 2020. The reduced rate applies to whole months.
* **§§4–5.** Withdrawals accumulate against the ceiling. A soldier discharged after 20 July 2020 counts as one for whom eighteen
  months had not passed.
* **§6.** 2019 counts only if its return was filed and absorbed in time. The better year is chosen by the resulting grant. Offsets
  stop at zero. No rounding is applied, since none is stated.
* **§§6, 7, 11.** Each period has its own opening day, with 90 days to file. One postponement is limited to 30 days and
  extensions together to 180.
* **§§7–9.** Percentage thresholds are strict. The special fuel-dealer coefficient prevails over the general one. The seventh
  period is halved after the floor and ceiling. A specialised coefficient determined outside the law is an input.
* **§10.** The fixed sums for businesses that began in 2020 are separate from §9 and are not halved.
* **§§12–14.** An advance falls due when the Director misses the notice day. It remains due after a late decision until paid.
  Protection from attachment lasts 90 days from payment and does not cover court-ordered maintenance.
* **§§14A–14D.** The combined turnover includes the listed grants. The filing window closes on 10 May 2021 unless extended.
* **§§15–26.** Repayment is due from service of the demand, with 90 days before it is late. Set-off under the Omicron
  law starts on 4 July 2022. Tax, interest rates and indexation amounts are external. The offence follows the listed particulars, so a
  false statement about the cause of the drop is outside it. An appeal period runs only from delivery with notice of
  the right to appeal.
* **§§26A–26G1.** Each day is tested separately. Vaccination grounds use fewer than 30 or 7 days. The other
  parent's absence on the same day bars that day. Daily sick pay is an input, and the law's percentage is applied to it.
* **§§26H–26R.** The first day of paid isolation leave is reimbursed in full, later days at 75 or 50 percent. Head count
  is measured on 1 August 2020.
* **§§26L, 26W.** Data duties name the person concerned. Security standards are reduced to the duties listed in the text.
* **§§26S–26CC.** Three days are payable, four under the temporary order. The updated daily sum is an input
  checked against the index ratio.
* **§§27–32.** Withdrawals in one month add up across funds. Business days are supplied as a numbered calendar.
* **Schedules.** The two declaration forms are represented by delivery of the declaration and its particulars. Blank fields and signature lines
  are not modelled one by one.
* Extension and exclusion orders are inputs with their dates. No order is assumed to have been made.

## Questions for review

1. **§26B(d), pay day.** The copy of the report is delivered six days before wages are paid. The text settles delivery at
   least seven days before. The draft moves payment to the next pay day. The other reading keeps the first.
   See `pay-day.facts`.
2. **§§13–14, late decision.** The Director misses the notice day, then decides before paying the advance. The draft keeps the
   advance due until paid. The other reading replaces it with the duty to pay the grant. See `late-decision.facts`.
3. **§2, registration.** Someone claims on the first day and registers with the employment service on the fifth. The draft accepts registration within
   seven days. The other reading requires it before the claim. See `unemployment-claims.facts`.
4. **§9, large dealers.** A dealer with turnover above 100 million has a drop between 40 and 60 percent in an ordinary period. The
   draft finds entitlement under §8 but no multiplier in §9. The other reading fills the gap with the next band.
   See `fixed-ceilings.facts`.
5. **§16(c), commencement.** A debt from 2021 is set off against an Omicron grant paid before 4 July 2022. The draft allows set-off
   only from publication of amendment 8. The other reading treats it as clarifying. See `overpayment.facts`.
