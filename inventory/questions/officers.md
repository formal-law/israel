# Which officer, for which act?

Give an employee two employers. A particular officer works for both.
Only one company has evidence that the officer took precautions about
this act. Can the two questions have different answers in one record?

This is a further test of [whose evidence counts](scope.md) in a
different set of drafts. The findings below describe executable
models and the accompanying texts. Language models wrote and reviewed
them. No lawyer has checked them. These changes are on
`revision/primary` and leave the released book and review levels alone.

## What to look for

* Distinguish responsibility for a field from a general office.
  Identify the field through the particular offence when it matters.
* Check the relation to the organization when the act occurred.
  Name the organization even if the person usually has only one job.
  If an officer's status or defence is a supplied finding, specify
  which act and organization it concerns.
* Ask separately about the preventive duty, the offence, the
  presumption, its rebuttal and the sanction. At each stage check
  whether an earlier link still holds. The same words in two rules
  need not perform the same function.
* Use one change of personnel, one person in two roles and a second
  offence on the same day. Give each question a control. An answer
  about any employer can remain true while the answer about a particular
  one changes.

## Six cases with a change to the draft

| Example | What the old questions allowed | Distinction exercised now |
| --- | --- | --- |
| [Coastal environment §8](../../tests/il2000018/officer-scope.facts) | A clerk's company-wide position covered both excavation and fencing. | Responsibility for excavation alone leaves fencing outside that clerk's remit. Proof follows the offence and corporation. An [employment entry](../../tests/il2000018/officer-employers.facts) alone cannot establish corporate status. |
| [Purchase tax §§22(e) and 23](../../tests/il2001063/offense-proofs.facts) | One finding about the person offering proof answered for two agents or companies in one proceeding. | Proof concerning one actor cannot discharge the test concerning the other. Each independently assessed offence by one actor still needs a separate proceeding key. |
| [Protected housing §46](../../tests/il2000241/officers.facts) | An officer responsible for licensing one home answered for the operator's other home too. | The officer qualifies for the eastern home alone. The [two-employer case](../../tests/il2000241/employers.facts) keeps proof separate for each corporation. A question for one company can be answered even when the aggregate would exceed the engine's limit on unknowns. |
| [Kinneret beaches §§21–22](../../tests/il2000449/company-dates.facts) | A relative's appointment and a member's holding each applied to both contract dates. | The appointment affects the later contract. A drop in a holding to five percent affects only the later assessment. Kinship remains fixed within one record. |
| [Fuel excise §28](../../tests/il2000200/officers.facts) | One role applied to two acts and one defence to two bodies. | The officer can qualify on one act alone and give different proof for each body. Qualification is supplied per offence. No appointment cutoff is inferred. |
| [Foreign workers §5(b)](../../tests/il2001138/officers.facts) | Proof by one officer for the company applied to both offences. | The officer rebuts the first presumption alone. An offence by an employee alone does not activate this corporate presumption. The underlying supervision duty and penalty remain outside this question. |

### Checks upstream and across roles

A second reader for each pair of revised titles looked for further
counterexamples. Two led to more changes.

* [Restoration](../../tests/il2000018/restoration.facts) can be assigned
  to a permit holder who did no work. The presumption was specific to a
  company, but the question feeding it assigned all restoration to the
  performer. The two companies now switch roles on the same day. The
  holder in each act can owe restoration while a different harm offence
  stays with the contractor. The record identifies whose measures apply
  and whose were completed. It assumes stable jobs through the deadline.
* [Purchase tax](../../tests/il2001063/offense-proofs.facts) can involve
  one person in two roles for the same offence. The precaution finding
  for a dealer under §22(e) concerns reasonable measures. The one for
  an officer under §23 concerns appropriate measures. The draft now
  allows different findings. Lack of knowledge of the same offence stays
  shared. Section 25 still needs its own offence or suspicion evidence.

## Other outcomes

Four models distinguished the cases we tried. The Labour Department
Ordinance (`il2001278`), Trade Marks Ordinance (`il2000955`), Seafarers
Law (`il2000466`) and fuel supply restriction (`il2001101`) kept their
rules. This does not establish that they handle all conflicts of role.

Two cases need a decision about the question itself.

* In performers' rights §7 (`il2000638`), an unrelated company's
  manager can owe a duty for the time of a production. Neither the
  presumption nor the fine follows. Is this a general preventive duty
  that can exist before identifying an actor, or does the question ask
  about that company's responsibility for the particular production?
* In used car parts §11 (`il2001128`), an employee works for two
  companies and acts for one. Both employers count under the draft
  presumption. Subsection (a) speaks of work on the company's behalf.
  Subsection (b) refers to an employee. Should the first qualification
  carry through to the presumption?

## Selection

The starting [participant inventory](roles.md) at `924cd5390` yielded
94 titles with a repeated person declaration whose name contained one
of the following strings.

```text
מנהל_פעיל נושא_משרה פקיד_אחראי שותף_לא_מוגבל חובת_פיקוח
עובד_התאגיד שותף_שאינו_מוגבל הוכיח_שעשה_כל הוכיח_כל מנהל_או_עובד_אחראי
```

At `3ad34e3cb` we took single-edition first approximations without
sliced or split tests and set aside titles already in the participant
and scope reviews, including work in progress. Of 49 eligible titles,
23 had a matching name followed by an opening parenthesis in a
`.facts` file and 26 did not. A mention can be a question. It does not
show that a test would distinguish two officers.

Within each group we sorted by the SHA-256 digest of `officers/`
followed by the title ID in UTF-8 and took the first six. Each of
six readers received one from each column in this order.

| Mention | No mention |
| --- | --- |
| il2001278 | il2001063 |
| il2000955 | il2000241 |
| il2000018 | il2000466 |
| il2001101 | il2000449 |
| il2000638 | il2000200 |
| il2001128 | il2001138 |

This selection deliberately looks near a known difficulty. Six changes
in twelve examples are no estimate of an error rate in the book.
