# חוק למניעת מפגעים (בטיחות מקררים), תשכ״ה–1965

[Sefer HaHukkim 459, p. 190](https://fs.knesset.gov.il/5/law/5_lsr_208574.PDF). The statute has no commencement clause. We assume it took effect on publication, 16 July 1965. Language models wrote the rules and tests. No lawyer has reviewed them.

## First comparison and later changes

On the first draft, 38 of 44 situations agreed with the expected answers, none differed, three were disputed and three could not be expressed. The initial question for case 38 tested the printed combinations as a proxy for a mandatory sentence. That agreement provides limited evidence. The loan in case 16 was entered directly as a transfer.

The rules changed after the answers were known. All 44 situations now run as regression tests. Cases 21, 39 and 44 cover the former gaps. Cases 16 and 38 now ask through the passage of possession and the nature of the penalty provision respectively. The four disputed readings in cases 16, 21, 32 and 33 are described below.

Reviewers also found that the initial usage inputs could exclude new and disused refrigerators, and that the rules required one person to have removed every door ever recorded. See `function.facts` and `together.facts`. A further review found that a door falling off could only be entered by inventing a remover. Separate evidence of detachment now affects both the doors needing a release (§2) and those still attached at abandonment or neglect (§3). See `remaining.facts`, `detachment.facts` and `attribution.facts`.

## Independent readings

Both readers checked the same text and rules. The first replay matched all 56 expectations in 13 records. The Claude replay matched 47 of 49 in 20 records. Only executed questions count, including checks of record conventions. The two differences turn on the following defensible readings. Neither reviewer found a clear fault.

* **§2, temporary removal.** The rules require a door that can be opened at transfer. If the only door is off for delivery but the unit still meets §1, a release left in the body fails this test. The words about a mechanism fixed in the unit could instead cover one that works once the door is refitted. See `delivery.facts`.
* **§3, joint abandonment.** “After he removed” supports testing each actor's participation. Removing the only door protects the remover, while a second person who did nothing can still violate §3. If each removed one door and both are off, both qualify. A reading based solely on eliminating the hazard would protect both in either situation. See `coowners.facts`.

SHA-256 before and after both readings matched the text `5245d5587fb03763bf6889d2e3db0c8aa0836a1b9993029ca7ebc07721e2c651` and rules `8b9dca590c58197880ed17773475354430dfcc4956d7ce62d52a6c1690c5c290`.

## Deletion checks

At `0f082640`, seed 42 selected 100 of 126 possible single deletions. The 57 records detected 95 and missed five. We added controls for a rack outside §1, the installation warning with an incapable release or an absent door, whether an installed release qualifies while the door is off, and a fine selected without imprisonment. Replaying only the five misses on the same rules and 57 expanded records detected all five. Both runs had zero invalid variants. The remaining 26 deletions were outside the sample.

## Reading and limits

* **§1.** Test enclosure by construction. Briefly opening a door does not change it. Actual storage for cooling or an assigned function of storage for cooling suffices. A newly manufactured or unplugged unit can retain that function. If it has been converted, assess the new function. Whether a stripped cabinet still qualifies as enclosed needs a finding.
* **§2.** Test manufacture and each transfer separately. Passing exclusive possession counts, even on loan (16) or to a repairer. The text states no exception for repairs. A narrower reading might require title to pass or exclude temporary custody for repairs. A move within one person's possession is outside the rule. Enter an undisputed transfer directly. Shared possession and other borderline transactions require classification.
* **§2, releases.** For each fitted door, at least one installed release must itself allow opening from inside and meet the applicable regulatory requirements. One escape route per compartment might instead suffice. A doorless unit that still meets §1 fails the mechanism condition even on transfer for scrap. A reading concerned only with entrapment could exempt it. Apply the standards in force. Where none exist (21), require the release alone. The alternative reading makes the exception unavailable until regulations exist. Actual regulatory content and conformity need external evidence.
* **§3.** Abandonment and neglect each require strictly prior removal, even within a day. All doors must be off and the actor must be responsible for at least one removal that remains effective. A previous owner may have removed another door, or it may have fallen off. A fall alone gives no credit for personal removal. A stricter reading requires the actor to remove every door. A broader safety reading accepts removal entirely by strangers (32). Refitting, including a replacement at the same opening, defeats an earlier removal at that opening (33). The alternative reading would preserve any past removal. Neither a release nor an open door substitutes for removal. The assessment of neglect is external.
* **§4.** A prohibition can be queried prospectively. Only a completed violation brings the printed alternatives of six months in prison or a fine of 500 Israeli pounds. Zero denotes an absent component in a queried pair. The Act does not require both penalties (38). The eventual choice (39) depends on separate open findings about whether the court will impose a listed alternative and which it will select for that act. The choice result covers only the two exact alternatives as printed. A negative answer for three months says nothing about whether a shorter sentence could be lawful if the printed figures are maxima. General criminal law, aggregation of offences and later monetary changes need other sources.
* **§5.** The named Minister of Commerce and Industry is responsible for implementation and has discretion to issue implementing regulations (44). The purpose of a particular proposal and succession to the office require external evidence.

## Record

Give every moment a number and one YYYYMMDD date. Use successive numbers for repeated acts or changes, including within a day. Record neglect at each instant being assessed. Repeat open findings at each relevant moment. For a negative classification consider both actual use and designated function.

List all acts, door and mechanism fittings, removals and refittings, including relevant pre-commencement events. Omitted events are absent. Mark disputed events and rival orders explicitly as varying. For one certain removal on one of two dates, use the same key and its complement as in `coowners.facts`. Independent keys allow no removal at all. Keep a door identifier for a particular opening across replacements. A recorded removal proves detachment. For a fall use `ניתקה_דלת` alone. If detachment is certain but responsibility is disputed, use this row and a varying `הוריד_דלת` at the same instant.

Enter existing equipment as fitted at the start. A review exposed an ambiguity about histories starting with removal. A strict inventory convention would reject a missing initial fitting. We also accept a first removal as evidence of initial presence, given a complete history of changes. This holds separately for each door and mechanism on the unit. If the first change is a fitting, nothing is inferred before it. A later removal can establish that a door was present during an earlier transfer but cannot satisfy the requirement for earlier removal. See `initial-doors.facts`, `initial-equipment.facts` and `initial-transfer.facts`.

Joint removers share a moment. Two distinct detachments of the same door require a refitting in between, as do two dismantlings of the same mechanism. The engine excludes inconsistent histories, including inconsistent alternatives in a varying record. See `consistency.facts`.

The identity checker flags the actor and remover in two places, and the actor's removal time and a detachment time. Any remover can establish a door's physical state. The separate participation check requires the actor's own removal. Different doors may come off at different moments.

A missing door with no evidence of fitting or detachment can change the answer. Check `חסר_תיעוד_דלת` for a covered unit with no known door at all. It cannot detect an omitted second door. A mechanism's capability alone does not establish installation. Check `יכולת_פתיחה_ללא_התקנה` for a reported capability on a fitted door without a corresponding installed mechanism. A loose release and an omitted installation can give the same warning.
