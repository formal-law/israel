# Engineers and Architects Law

First approximation using [revision 2985996](https://he.wikisource.org/w/index.php?oldid=2985996), CC BY-SA 4.0, and [SH 2933](https://fs.knesset.gov.il/24/law/24_lsr_611801.pdf) §§62–63 pp. 234–240, enacted 4 November and published 18 November 2021. Original publication 3 April 1958. The special commencement on 30 June 2022 controls over the general January date. Earlier revisions are available only in consolidation. For earlier professional rules establish applicability separately before the publication of this amendment. The later shortened reference in §11B is treated as editorial. The optional planner list in `words/02.txt` is outdated and omitted by the publisher.

## Scope and controls

* §§1–10 distinguish title, entitlement, entry and licence by profession and branch. Written job titles need the technician's qualifier. Council seats, appointments and recognition have separate records. Supply the complete roster, relevant recommendations, representative status, findings on standards and the matching institution, diploma and branch. Recognition alone cannot establish a different person's entitlement. `registration.facts` checks the distinction.
* §§11–12 and 21–23 use credited periods, openings by branch, actual grants, reserved work and project limits. Supply disjoint totals in whole months, one per credit category, and include the 12-month ceiling in the quantity domain when relevant. The month comparison assumes matching days exist. Short months and discontinuities need separate review. Exam, training and other regulatory conditions are external. `internship.facts` checks student credit. `foreign.facts` checks the strict USD 500 million threshold, one-year limit and project-specific permission. `service.facts` checks supervision, countersignature and extension. Statutory savings remain distinct from a grant.
* §§13–14 separate a current fee bar from unlicensed acts. One fee year and a complete grant and payment history are assumed. The first licence after June and public service exemptions are checked at the relevant time. Changes of service status and recovery of old debt remain unresolved. §13A counts distinct successful applications in the decade tied to the same applicant and request. Supply one integral square-metre total per permit. Five and 5,000 suffice. An absent affidavit may leave the result open while confirmed absence defeats registration. A later finding requires its own hearing opportunity for cancellation. See `fees.facts` and `permits.facts`.
* §§15–16G separate conduct, disciplinary proceedings, professional appointments, disqualification, term limits, completion of an existing matter, prosecution and investigation. Supply legal and professional qualifications, any earlier consecutive terms, the responsible investigators and prosecutors, expert judgments and the ethics rules in force. The former committee's procedure and results require evidence beyond this edition. `transition.facts` and `committee.facts` test the change of committee, resignation and ordinary expiry.
* §§16H–16K distinguish urgent suspension of permit status from restrictions on registration or practice. `urgent.facts` checks recommendation, chair, same-case hearing, termination and notification. Actual orders and continuous extensions are supplied separately from authority to make them. One file identifies one respondent, branch, matter and interim clock. Include each material filing, termination, hearing and related criminal disposition. The merits and coercive powers incorporated from other enactments remain external.
* §§17–20A distinguish actual sanctions, conditional periods, notices to identified recipients, publication, appeal, stay and restoration. `conditional.facts` and `appeal.facts` cover the decision instrument, later events and different recipients. Service can start the ordinary appeal period for an absent party. Interim appeals run from the decision. Criminal findings, sentencing limits, military status and official decisions require independent evidence.

Dates use YYYYMMDD and events use YYYYMMDDnn with a complete calendar of relevant dates and years. Order earlier and later acts even within one day. Supply complete histories for closed records, including legally effective orders, exact ends and any stays. Use distinct instants to ask about authority just before an order and its effect once made. Author checks only, no lawyer review. At 1a55bdb5 the refrigerator example informed the distinction between qualification and actual exercise, and the rescue example the treatment of roles that change during a continuing matter.

## Calendar and removal checks

* §13A(a). A permit application prepared ten years before filing counts through the
  anniversary day. Both [early](decade00.facts) and [late](decade99.facts) preparation
  give the fifth qualifying permit. Excluding the date ten years back would leave four.
* §17(c)–(e). The conditional period begins at notice unless otherwise directed.
  The draft excludes conduct on the anniversary, even with [early](period00.facts)
  or [late](period99.facts) notice. It counts conduct on the preceding day despite
  a later finding. The sequence digits order acts on the same date. Check each
  anniversary boundary and how 29 February carries into an ordinary year.
* §16E(b)–(c). Record [permanent inability](member.facts) or other unfitness once
  at onset. Supply a matching end only for other circumstances. The [hearing](fitness.facts)
  must address the ground after it arises and precede removal. It leaves the duty to
  remove in place. [Term expiry](renewal.facts), resignation or written removal ends
  that duty for the appointment. A new term requires a fresh finding. Section 16C
  disqualifications remain current findings. Check whether a temporary ground that
  ends before action still requires removal. The draft treats it as spent and does
  not specify how soon the minister must act.

## Questions for review

1. Amendment §63(b). Does opening an investigation suffice to preserve former law? `transition.facts` uses a pending committee hearing begun before the new appointment. Two earlier acts can therefore follow different procedures. A broader reading saves investigations too. Check the former committee's rules on the start of proceedings.
2. §13. An existing licensee has paid nothing on 31 March. `fees.facts` allows that day and applies the double-payment bar on 1 April. A beginning-of-March deadline would bar March work too. Check annual notices and fee regulations.
3. §16I(c). A complaint arrives during a valid extension and the decision is still pending in month seven. `interim.facts` and `continuation.facts` apply the six-month ceiling to the filing extension and continue a timely case until final disposition or earlier release. An absolute cap would end the measure earlier. Check interim orders under this provision. Related extension questions also arise under il2001186.
