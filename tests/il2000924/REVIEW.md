# Pharmacists Ordinance [New Version] (il2000924)

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military rescue examples at `1a55bdb5` through the author brief.

## Sources

* SH 3406, cover, p. 520 and pp. 521–522, §4(1)–(9): https://olaw.org.il/laws/law-3406.pdf and the official copy https://fs.knesset.gov.il/25/law/25_lsr_6192697.pdf. It has no separate commencement or transition clause.
* The body is adapted from the CC BY-SA 4.0 consolidation https://he.wikisource.org/w/index.php?oldid=3083111, with editorial history removed. In §9ח the published second substitution of SH 3406 §4(8) is used, where the consolidation still has the old words.
* The three blank register forms of the fourth schedule come from https://fs.knesset.gov.il/9/law/9_lsr_vn_525786.pdf (PDF p. 52). The ministry stamp was removed under amendment 24 §44, https://fs.knesset.gov.il/20/law/20_lsr_338812.pdf (PDF p. 39).
* The malformed item reference in §26א(ז) was normalized to (346).
* Gaps: the revised text of 15 May 1981 (issue 35, p. 693), prior amendments and the instruments that changed the schedules were not reconstructed. The schedules show the pinned consolidation, not their state in April 2025. Schedule 4ב'3 contains a later change marked 5786. Table order and bilingual names in schedules 1 and 2 need proofreading.

## How to supply records

* The rules are in 42 parts under `il2000924.units`. Name the part at the top of a facts file. The slices carry the shared definitions they need.
* Ask about a day. Appointments, licences, permits, entries, suspensions and notices are dated events. The offices of the Minister, the Director and the Director-General are recorded for each day on which a rule needs them.
* Registers and measurements are closed. Evaluations (danger, fitness, suspicion, proof of an alleged breach) are open.
* Strengths in schedule 3 are in tenths of a percent, amounts in grams or millilitres. For hypochlorites record active chlorine.
* An offence or a sanction is asked about an identified breach. Parts `rx10ph`, `rx10dr`, `rx10tr`, `rx10co` and `rx10im` derive the breach from the substantive rules for the commonest offences. For the other listed offences the breach is recorded, and its proof is an open finding.
* Schedule codes: `a1`–`a4` first to fourth, `a5`–`a7` 4א', 4א'1, 4א'1א, `a8`–`a12` 4ב' to 4ב'4, `a13`–`a15` 4ג' to 4ה', `a16`–`a21` fifth to tenth.

## Reading by section

* **§§1–9ט, licences, assistants, technicians.** §5א(ב), two supervised years, applies only to people who lack three years of practice in the last four. Read literally it would also catch most people who qualify for the one-year route. A board member serves until a successor is appointed (§5ב(ו)). The 21 days of §10(ב) include the last day. In §7ו(ב)(2)(ב) the anniversary is still within the year. §7ה names no starting day for the five years, so the draft counts from the making of the document. Programme, examination and practical training follow schedule 8. The technician's final examination needs 70 overall and 70% of the English questions.
* **§§10–41, pharmacies, prescriptions, poisons.** The 650 metres of §21 include the limit. The labels of §19 may be in Hebrew or Arabic, with Latin letters. The 15 days of §36(ב) include the last day.
* **§§42–55, medicines.** §47א(א2) appears twice in the source and the second version is applied. In §47ד the earlier of six years and six and a half years ends protection. A ban under §47ג(ז)(1) voids the registration at once, while deregistration under (2) only permits cancellation. A poison permit ends the day before its anniversary (§48(ד)).
* **§§55א–55א12יח, cosmetics.** A suspension for an excessive period is treated as wholly invalid. A suspension on suspicion lasts one month and one more at most. On the parallel and European routes the duties of §55א5(ג) and §55א12ה(ה) fall away as listed. Sixty days of silence by the exceptions committee count as a positive recommendation, and government silence of 21 days (63 if extended) as approval. The reference in §55א12ג(ו) is circular in the source. European provisions already in the consolidation are dated from 3 April 2025. §55א1(ב)(4) and §55א4(ג)(1) refer to paragraphs that no longer exist.
* **§§55א13–55יא, danger, import, seizure.** The ban in §55ח applies after 1 January 2014. Seized goods may be destroyed only after 60 full days from notice.
* **§55א13(ג), execution of an instruction.** Both refusal and special urgency require an instruction following a report under §55א13(ב)(3). Give each instruction its own identifier and kind in the existing record. [Execution](rx08-execution.facts) distinguishes a valid testing order under §55א13(ד1) from a later order following a report. Refusal must concern that qualifying order. The Director's separate withdrawal power remains available on its own terms. The query asks whether any instruction qualifies for the business and product. Urgency remains an open finding per product, so use a separate record if it changes.
* **§55ג1(א), free sale certificates.** Give each certificate its own identifier and record its importer, cosmetic, issuing authority and issue day. Record expiry against that identifier on the first day it is no longer valid. [Four imports](rx08imp-certificates.facts) of the same cream by one shop show a breach only in the gap between certificates. Expiry of the second leaves the third in force even though their terms overlap. The model resolves dates by day and assumes a complete register of issues and expiries.
* **§§56–59, discipline and powers.** Reappointment within eight years of the previous start is consecutive (§56ה). An interim measure lapses after day 30 without a complaint (§56כא). Nothing is published before the appeal period ends (§56כ).
* **§56כ(ז), notice to the complainant.** The prosecutor appears as a party in §§56יא(א) and 56יח(א). Supply the new closed input `תובע_בקובלנה` with the person handling the prosecution, proceeding and day queried. Mark uncertainty explicitly. The rule checks §56ח(א) eligibility separately. The input records who acts in the case without requiring a separate appointment. The text leaves succession unspecified, so the model does not infer continued responsibility from filing. [Notice](rx09m-notice.facts) checks two eligible lawyers and a change of responsibility. Record one closing decision per proceeding. Notice to the corresponding complainant on or after that decision ends the duty, including when another prosecutor takes over. The record supplies delivery without identifying its sender. Order within a day remains unresolved.
* **§§60–60כח, offences and sanctions.** Fines are given as the item of Penal Law §61 that applies, not as sums. Updated sums under §60י are recorded. A notice becomes a demand after day 30, and payment is overdue after day 60. The commencement day of amendment 24, from which §60ב counts five years, is recorded.
* **§§61–68, final provisions.** The price rule in §63(ב) uses the four countries of schedule 5 and any that the ministers add or remove.
* **Schedules 1 and 2 (`rx13`–`rx17`).** These older parts were kept. Each item is an identified substance with its form and limits. They have not been joined to the poison definition of the main text, which takes the listing as a record. The physical form and strength of a product are findings in these parts, not dated records.
* **Schedule 3.** A product is listed only within its stated form, strength and pack size. Schedule 3 listing is likewise recorded for the main text.
* **Schedules 4ג' and 4ד'.** Only items still in force are listed. The text of the regulations is not in this law, so the breach itself is recorded, and the draft decides who can commit it and with what result.

Left to external evidence: the regulations and orders made under the Ordinance, the Dangerous Drugs Ordinance, and the state of European annexes on a given day.

## Questions for review

1. **Schedule 2, codeine.** A solution of at most 0.25% in a pack of 21 to 200 ml. The Hebrew column exempts up to 200 ml, the Latin column up to 20 ml. The draft uses the Hebrew column and keeps the Latin one as a separate definition (`rx17.contract`).
2. **§47א(א2).** The paragraph is printed twice with different wording. Does the second replace the first, or do both apply? The draft applies the second (`rx04reg-registration.facts`).
3. **§55א3(ד).** A suspension ordered for longer than the maximum. Is all of it invalid, or only the excess? The draft treats all of it as invalid (`rx05-suspension.facts`).
4. **§5א.** An applicant practised 36 of the last 48 months and 30 of the last 36, so both routes fit. Is one supervised year enough, or two? The draft says one (`rx01-licence.facts`).
5. **§55א12יז(י)(3).** An act done on the very day the European change takes effect. The draft protects only acts done after it (`rx07ad-update.facts`).
