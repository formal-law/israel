# Public Health Ordinance, 1940

First approximation. Author checks only. No lawyer has reviewed it. Informed by the refrigerator safety and military
rescue examples at `1a55bdb5` through the author brief.

## Sources

* Text: [Hebrew Wikisource revision 3105130](https://he.wikisource.org/w/index.php?oldid=3105130), CC BY-SA 4.0. For the
  first edition's schedule B: [revision 2880078](https://he.wikisource.org/w/index.php?oldid=2880078), unchanged in
  [2965891](https://he.wikisource.org/w/index.php?oldid=2965891).
* 2024-09-15: [Gazette](https://fs.knesset.gov.il/25/law/25_lsr_4962463.pdf), enacted 2024-09-09.
  [SH 3289](https://olaw.org.il/laws/law-3289.pdf) cover and pp. 1502–1504, §§1–3 with the consequential §22א of the
  medical information mobility law. It adds §65ב1.
* 2025-12-07: [KT 12112](https://olaw.org.il/takanot/takanot-12112.pdf) pp. 312–318, signed 2025-11-26. It replaces schedule B.
* 2026-10-20: [KT 12555](https://olaw.org.il/takanot/takanot-12555.pdf) p. 242, signed 2026-10-05. It adds item 22א.
* No linked correction was seen. §29ג prints the privacy law reference in its enacted wording (revised from 14 August 2025).
  The mirror notes interim relief on private room cameras in HCJ 8699/19 until 1 January 2028.
* Earlier publications remain gaps: LawID 2001729 (1940-12-20), 2069294 (1941-12-18), 2069448 (1945-09-04),
  2069498 (1946-06-29), 2069569 (1947-06-14), 2069603 (1947-10-18), 2001730 (1949-02-04).

## How to supply records

The rules are divided into 24 parts (`*.units/split.json`). A record starts with `# slice il2000837.slices.json PART`.
The three editions differ only in the part `schedule`.

* Days are `YYYYMMDD`. Where hours matter (burial, disease reports, vaccines, the committee's 72 hours, village notices)
  a moment is a number of minutes from the start of the record, and `יום_הרגע` gives its day.
* `כיהן` says who held an office on a day. Record it for the day of each act. In the malaria and nuisance chapters “the
  director” is the person appointed by the environment minister (`מנהל_לעניין_סביבה`, §42א).
* Acts, notices, orders and appointments are closed registers. Danger, harm, suspicion, quality, malice and similar
  evaluations are open. Measurements are closed, with an open finding where the text needs a limit and nothing was measured.
* A disease code is the item number times ten plus the sub-item. Items 22א.1–2 are 2221 and 2222. A heading row is no disease.
* A nuisance, order, water source, system, amendment and offence each have an identity. One place may have several.

## Reading by section

* §§7–8, 10: a licence counts only from a competent doctor, after notice of the cause of death and with no police or
  unnatural death hold. Three and forty-eight hours are exact. §8(6) counts fourteen days after the day of the licence.
* §12, schedule B: relatives and then the holder owe notice while those before them have not given it. “At once” stays open
  for twelve hours, after which delay is certain. Suspicion binds the doctor for marked rows only.
* §§14–19, 39: refusing entry is an offence only once a warrant was shown to that person. A vaccination exactly three years
  before the order no longer excuses.
* §20: measures need a declaration in force on the day of the order. Quarantine and body inspection have their own authority.
* §§20א–20ח: rules apply only on days within the declaration. The double fine under §20ד(ג)(1) needs the same offence.
* §§20B and 20E. Ask about authority to impose a fine on the proposed day of imposition. Keep the existing
  role and offence arguments. Record the official's role on that day and the declaration's first and last
  days, both inclusive. With no start in the complete register, the model finds no §20E authority.
  In [the boundary checks](corona.facts) the role alone previously sufficed before the first day for masks
  and after the last day for police and government designees. All three routes now require an active declaration.
  The model assumes a government designation covers all four offences. Limited designations and enforcement
  of earlier fines under other powers remain outside this check.
* §20H(a)–(e). Give each proposed information request in an inquiry an identifier. Keep it for renewed attempts to
  obtain that information. Use a different one for unrelated information or another inquiry. Insert it before the day
  in the question about authority, the need for the information and the respondent's choice. Identify the person
  asking first and the respondent second. Record whether each assistant helps an epidemiological investigator
  on that matter that day. This finding can be unknown. Several assistants may help, and authority can be tested
  before anyone asks. The investigator's own route needs no assistance finding.
  [Inquiries](inquiries.facts) checks two assistants and two requests to Gad. The earlier person-day question gave
  both assistants the same answer. Now Gad's choice to give school information only to an investigator leaves
  both assistants able to ask him about the market. [The acquaintance check](corona_order.facts) uses the same
  request for two respondents.
* §20H(f)–(g). For each use of information obtained under this section give the user, person the information
  concerns, a distinct use identifier and the day, in that order. Use the same four fields for its purpose and
  the question about prohibited use. A request can lead to several uses. A source can report on another person.
  The complete purpose register marks uses to locate the patient's whereabouts or close contacts to curb spread.
  Mark uncertainty explicitly. In [the use tests](corona.facts) tracing leaves a second use for marketing prohibited
  on the same day. A third use with a disputed purpose stays open. Under §20B the test applies during the
  declaration. Any continuing duties of secrecy after it ends, storage restrictions and disclosure are separate.
* §§24א–25א: the fifth schedule is given as numbers. An objection does not delay a closure order. The last day is the
  matching day three months later.
* §25ב, sixth schedule: qualification, supervision, the July 2024 seniority and the two transition dates are separate routes.
  The final test is barred only for the same system.
* §§24ג–24ד: the interval binds only once regulations fix it between four and eight months.
* §§29ג–29טו: retention is 60 or 45 days unless kept for an inquiry. An exemption counts only if the director personally
  gave it. The contents of the sign, staff briefing and technical protection are evidence outside the rules.
* §§53–58, 63: notice to the wrong person does not discharge the authority. An application to cancel an order does not
  suspend it. §56 records a valid closure order as a fact, tested in the part `nuisance`.
* §65ב1: reporting covers vaccines given from 15 March 2025, six months after publication. Holders must pass on
  earlier particulars, but failure is not an offence, so it has no fine rule.
* §§71–71ד and the sections' own penalties: maximums only. Conversion of pounds and the current Penal Law fine levels are external.
* Regulation powers (§§3א, 9, 23, 29, 33–36, 42, 52, 62ב, 70, 71ג and others) are one table of authority and required
  approvals. Contents of regulations and director's procedures are external.
* Not modelled: details of §20ו reports beyond the dates, §20ז(א)(2)(ב)–(ג) committee and Knesset timetable (its outcome is
  a fact), §29ח(א) camera quality, §35 institution rules, expenses procedure, §68 post-mortem premises beyond the authority.

## Questions for review

1. §19: a resident knowingly refuses an ordered vaccination against measles. Do the words “against smallpox, cholera or
   plague” limit both kinds of vaccination or only “another vaccination”? The draft limits both, so there is no offence.
   Record: `measures.facts`, third situation.
2. §8(3): a Jew dies on Friday after four and is to be buried Saturday night before eleven. Is the district officer's consent
   still needed? The draft needs it and stops it at eleven. Record: `burial.facts`, last
   situation.
3. §12(1)(א): the head of the family hears at noon and is silent, and a relative reports at one. Is the head still in
   breach at midnight? The draft keeps the head's own duty open. Record: `disease.facts`, last situation.
4. §22(4): a child had mumps years ago. Does the duty to show a certificate last for ever, or only three months as for an
   illness at home? The draft puts no limit on the child's own illness. Record: `exposure.facts`, third situation.
5. §71א(ב): a person ignores a nuisance notice. Is prison under §71א(א) still possible beside the doubled fine? The draft gives
   no prison term for that route. `sanctions.facts` tests the fine only.
6. §20H(e). Record a notice given in response to an assistant's request. The draft treats it as limiting further
   demands by any assistant for that information from that person, starting on the notice day. It cannot order
   the initial request and the response within that day. Whether the notice limits only delivery is unresolved.
   The record supplies the investigator assistance relationship, without identifying the supervising investigator.
