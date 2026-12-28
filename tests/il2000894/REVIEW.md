# Civil Wrongs Ordinance

First approximation. Author checks only. No lawyer has reviewed these rules. At `1a55bdb5`, refrigerator safety suggested matching each injury to the particular object. Military rescue suggested distinguishing the office held at an act from later changes.

## Sources

The earlier reading used [revision 2966272](https://he.wikisource.org/w/index.php?oldid=2966272), CC BY-SA 4.0. [Official](https://fs.knesset.gov.il/20/law/20_lsr_491934.pdf), [archive](https://olaw.org.il/laws/law-2708.pdf), passed 5 March, published 15 March 2018.
The page checks covered SH 2708 cover and p. 310 enactment extraction, pp. 409 and 417 rendered §§364, 373–375. §373 preserves pending old proceedings. §§374–375 address charges, unamended references and §163, not the express replacement here.
Earlier gap LawTypeID 6002 LawID 2002279 binding 48024, original series 6072 issue 10 p. 266 dated 1968-04-17, [new version](https://fs.knesset.gov.il/6/law/6_lsr_vn_525705.PDF). Earlier amendments and schedule orders are incorporated without separate reconstruction. The schedule is labeled first. Post-signature glossary and comparison table are editorial aids.

The previous review records a failed mutation excluding the first day of the new insolvency regime. Earlier coverage is retained alongside new controls.

## Scope and controls

In `durations`, §§5, 9 and 64 share one age per person and act. Age at the claim is separate. §48 uses one uninterrupted number of years per claimant, property and interference. Each log records at most one known value. With no measurement, the relevant threshold remains open even when another person has a known value.

Each מעשה identifies conduct and a particular head of loss. Use distinct entries for property damage and personal pain from one incident. The normal order is claimant, actor, asset and incident. Use YYYYMMDD for days and append two order digits for same-day litigation events. Occurrence histories are complete. Supply dated roles at the queried time, incident facts as they stood at the act and undated litigation or death findings for the stage being assessed.

- §§1–6. Interpretation, kinship, assets, possession, employment, financial loss, triviality, consent to risk and statutory authority feed separate liability and remedy tests. Supply context, ordinary reasonableness and applicable law.
- §§7–9, 92 and Schedule 1. The nine named bodies are fixed, with the airport authority restricted by function. צפון and דרום represent two local authorities. `public.facts` tests one employee serving both, party joinder, independent applications and decisions. A request ID denotes one timely application. The state notice and dismissal mechanism differs from authority applications. Role at the act controls immunity, including former employees. Regulations, judicial findings and equitable recourse remain evidence. Judicial immunity and the age-at-act bar are separate.
- §§10–22. Corporate loss, joint liability, assistance, employer, principal, contractor, knowledge and marital rules remain separate. Survival against an estate includes death before injury. `trustee.facts` distinguishes proceedings from 15 September 2019, a later opening order, the current trustee, the injured party’s assets and personal losses. With no opening order there is no new §21 route. The text does not resolve the content of the old saved claim. Legal transfer differs from voluntary assignment.
- §§23–41C. Assault, detention, trespass, negligence, military land, proof burdens and dog liability have separate tests. `dogs.facts` keeps the uncertain provocation relationship, age 11 versus 12, particular dog and airport function. The specific dog claim precedes consideration of broader bars.
- §§42–63. Nuisance, sunlight, support, detention of goods, conversion, deception, malicious proceedings, contractual interference and breach of statute distinguish conduct, defences, standing and monetary remedies. Supply the consecutive sunlight years including predecessors. Repeals are indexed with 341 denoting §34A.
- §§64–77. Causation, imputed and shared fault, reductions and contribution limits feed separate questions. Injunction conditions, damages particulars, prior contractual awards and actual satisfaction are distinct. The general remedy screen does not reconcile every concurrent cause or compute awards.
- §§78–87. `family.facts` checks living beneficiaries, six calendar months from death and individual particulars. Insurance, monetary benefits, employer deductions and contribution have distinct tests. `awards.facts` uses one ID per award, a common injured person and loss for related suits, and gross figures for qualifying employer decisions. A variation changes the amount from its date. Cancellation removes the award from the ordering.
- §§88–93. `dates.facts` checks the police stay across the insolvency change, continuing conduct, discovery and the ten-year limit from damage. Supply actual discovery even when immediate. The last corresponding day counts, using month end if missing. Other limitation periods and tolling are outside scope. Admiralty, state procedure, diya, schedule amendments and the 1968 start are distinct from later commencement.

## Proof burdens in §§38–41

The earlier rules could shift the burden without a filed action. In §41 even a bystander who knew nothing about the incident could take the claimant’s place. Record each filed damages demand in `הוגשה_תובענה_על_הנזק` with its action, claimant, defendant and head of loss. Under §2 give a counterclaim or set-off its own ID, using the parties in that direction. An omitted filing is absent from the complete history. Use a varying row for a disputed filing. This record supplies the action at the stage under review. It does not decide standing or check filing dates against §89.

Record proof of causation for each action, asset and loss. A missing finding remains open. The court’s §41 comparison concerns this defendant in that action for that loss. Use separate IDs for demands with distinct findings. Incident facts such as control and the claimant’s knowledge are shared across actions about the same loss. The model does not distinguish courts’ differing assessments of those facts.

In `burdens.facts`, §§38–40 ask whether the named defendant faces the burden in any such action. An owner and custodian can face different actions. In `inference.facts`, §41 also requires the named claimant. Lack of knowledge or lack of ability to know suffices for that element. A trustee can be the claimant without suffering personal loss. These checks concern the burden of proof alone.

## Spouse findings under §§18, 41B and 78–79

Keep asking `זוג` with two people and the incident. Replace a positive input with `כן נמצא_שהם_בני_זוג` and a negative one with `כן נמצא_שאינם_בני_זוג`, followed by the same arguments. One finding settles both orders for that incident. Opposite findings conflict even if the names are reversed. Omit both entries for an unresolved relationship between different people. The two orders then share one answer in each possible world.

When converting a spouse finding that shared a key `K` with another fact, keep that link. If true means confirmed and false means denied, give the confirmation `= K` and the denial `= אינו K` for the same pair and incident. Swap the keys for the opposite meaning. A confirmation alone leaves the false branch unresolved.

In [distinct.facts](distinct.facts), Dan cannot be his own spouse even if a report names him twice. With the parent and child routes excluded, he cannot qualify as his own dependant. Ran’s standing for Gal follows both outcomes of the disputed marriage.

In [spouses.facts](spouses.facts), Ran represents Dan’s estate. The earlier draft left Ran’s standing open when the spouse finding named Gal first. Either order now lets Ran sue for Gal. Neither Gal nor Nir, who represents another estate, can file for Gal the day after Dan dies. A negative finding in either order excludes Yael once the parent and child routes are ruled out. With no finding and those routes excluded, [spouse-unknown.facts](spouse-unknown.facts) leaves Ran’s standing for Gal open.

## National insurance deductions under §82

Replace the combined insured-or-dependant finding with Part B coverage for the worker and, for a dependant’s claim, §22(b) dependency in claimant–worker order. Supply both findings for the loss in question. These are external findings. Section 78 kinship alone does not establish dependency. A worker can claim directly without a dependency finding.

Use the worker to identify who owes premiums, including when §13 extends the employer test to another defendant. Keep damages and the benefit with the claimant for the same event. Use separate loss entries for claims through different workers in one incident. The rule tests deduction and non-transfer without calculating amounts.

In `benefits.facts` two defendants owe damages to one dependant. Only the defendant who owes premiums for the relevant worker qualifies. Another incident tests direct claims, §13 and a deduction that turns on an unresolved dependency.

## Questions for review

1. §21. The same crash breaks the debtor’s machine and injures the debtor. `trustee.facts` separates the property loss from pain. A whole-action reading could transfer both. Check decisions on mixed causes and the trustee’s right of recovery. Similar splits arise on statutory succession.
2. §79. A death on 31 August with no filing by the following 28 February in a non-leap year. `family.facts` opens dependent filing on 1 March. A corresponding-day reading could allow filing on 28 February itself. Confirm the general convention governing periods reserved for another claimant.
