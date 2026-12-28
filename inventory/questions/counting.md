# What does one count represent?

Two investigations concerning the same seized item open on Monday. One
closes on Tuesday. An earlier rule counted one opening date and one
closing date. The investigation bar disappeared while one case was
still open. Start them on different days and close both on Tuesday.
Now the bar survived both closures.

[The comparison](../../tests/il2000901/investigations.facts) uses the
same item, no indictment and two identifiable investigations. It
works in three supplied editions. The effect of an unrelated indictment
about the same item remains a question for review.

These experiments concern the supplied texts and draft models on
`revision/primary`. Language models wrote and assessed them. No lawyer
has checked them. They do not change review levels or the public release.

## Four ways a count can go wrong

1. **Two events on one date.** Counting distinct dates can be correct
   for days of absence. For meetings missed, use distinct meetings.
   An adjournment and continuation can still be one meeting. Record
   the order within a day if changing it can change the answer.
2. **Two positions for one person.** An applicant's withdrawal need
   not end the same person's later service as counsel. The beginnings
   and endings need the same role, office and proceeding.
3. **A new term relying on an earlier one.** Even a complete sequence
   of effective appointments and departures can give the right answer
   on tenure while a separate test uses an earlier qualification,
   notice or payment. Change only that earlier fact. Which current
   answers should move?
4. **Intervals that overlap.** Time spent waiting on two requests can
   be the same time. Test a partial overlap, a nested wait, two separate
   waits and two requests that remain open. Check each side of the
   deadline.

A count of start dates greater than a count of end dates is a useful
shortcut for one alternating history of effective events. Check that
the beginning and ending counts use the same unit, chronology and
coverage. For example, a register may contain attempted contracts. An
end of one defective instrument can cancel a valid instrument in the
calculation if only valid beginnings count but all endings count.
Use [the closing event for that instrument](../../tests/il2242329/contract-end.facts)
instead. A disputed first contract can then leave a later one unaffected.

A related [power of attorney](../../tests/il2078360/replacement.facts)
escaped a first repair. Under the record's single-current-power
convention, a second grant replaces the first. Revoking the second
ends authority. Two grants minus one revocation gave the wrong result.
The revised record identifies the grant revoked. Overlapping powers
and more than one new grant per pair per day remain outside this model.

## Comparisons by unit

| Unit | Before and after |
| --- | --- |
| [Position in a proceeding](../../tests/il2000026/role-change.facts) | An applicant's exit cancelled a later position as counsel. With separate positions, a change of capacity preserves the new role and its duties. |
| [Field of responsibility](../../tests/il2000697/fields.facts) | A payroll breach reached a procurement official of the same body. Both the assignment and the act now identify the field. An act can concern several fields. |
| [Work proposed](../../tests/il2000230/permits.facts) | A permit for another alteration on the same lease could sustain an eviction claim. The relevant work can now have its own expired or replacement permit. |
| [Service period](../../tests/il2000424/continuation.facts) | Earlier service that ended in July could keep an August 31 start alive in September. Only the qualifying period can continue. |
| [Application](../../tests/il2000468/registration-link.facts) | A temporary certificate on an abandoned application could backdate a later registration. A disputed match remains open. |
| [Delegation](../../tests/il2000883/delegation-scope.facts) | A waiver limited to one consignment could affect another. Check scope at issue and withdrawal. For the [older example](../../tests/il2000883/administration.facts) we assigned the formerly anonymous revocation to a successor Director. |
| [Certificate](../../tests/il2000884/manager-certificates.facts) | Suspending one credential disqualified the manager at both mines. Identify the credentials and their actual coverage, including one shared credential. |
| [Renewal period](../../tests/il2000955/restoration.facts) | The first restoration application and payment supplied evidence for a second lapse. A request in the new window and payment for that term can now be tested separately. |
| [Authority at grant](../../tests/il2001090/office.facts) | Starting work at a ministry could activate an earlier delegation. Test employment at grant. On the draft's existing convention exit ends authority and rehire alone cannot restore it. |
| [Most recent appointment](../../tests/il2001203/reappointment.facts) | An earlier eligible term validated a later ineligible appointment. The two editions now allow the new qualification to fail or remain disputed. |
| [Publication](../../tests/il2001392/cs01-reappointment.facts) | Reprinting an old notice cleared a new duty. The notice and address must refer to the relevant appointment. The question concerns the current holder. |
| [Outstanding commitment](../../tests/il2165295/commitments.facts) | A new promise after suspension could extend supervision. Changing just which of two promises ended can now change the answer while some commitment remains outstanding. Intraday ordering is unresolved. |

### Overlapping waits

In [the application example](../../tests/il2001381/decision-waits.facts)
the application is filed on January 1. Details requested on January 11
and 16 arrive on January 21 and 26 respectively. Counting two ten-day
waits separately deducts 20 days. Only 15 elapsed during the combined
wait. By April 17 the clock has run for 91 days. The earlier draft
gave an even stronger warning sign. It gave “late” on January 16 with
both requests still open and “on time” in April.

Count elapsed time from the first outstanding request until all the
details have arrived. Check day 90 and day 91 separately. One reply
can cover several requests. The draft assumes proper requests for
necessary information and groups requests from the same day. It does
not determine the propriety of issuing concurrent demands.

## How the comparisons were selected

We looked for two counts over date fields separated by a comparison
on one line. At the `f5694fe2c` checkpoint that found 172 lines in
33 latest titles, including two assumptions. The power of attorney
example above was already being repaired. Six readers looked at the
lines and their surrounding uses. They suggested tests in 15 titles,
were unsure about four and left 14 alone. Closer reading led to
changes in 16 titles, including the construction permit among the four
uncertain ones. Some issues concerned the use of an otherwise valid
count in a neighbouring provision. The screen cannot determine what
the author meant to count.

Three uncertain cases remain as they were. The supplied water amendment
in `il2000274` does not establish concurrent licence coverage of the same
activity. In `il2000706`, employment ending suspends a route, but the
effect of later rehire on an outstanding certificate needs review.
In `il2002319`, separate payments on repeated lapses may depend on
the pension arrangement. None of these readings follows from counting
event dates alone.

## Further test on meeting rules

We looked separately at clause lines containing a count of dates
without the direct comparison between counts, at `470128189`. There
were 107 lines in 55 titles. Excluding the original council example
and looking for the Hebrew stem for a meeting (`ישיב`) gave 15 lines
in seven other titles. We read all seven. Five changed their unit of
count. Two kept the daily convention. One of those two needed a
separate repair to the timing of a notice.

* **Original example.** [Two unexcused absences](../../tests/il2000153/share.facts)
  in six meetings on five dates make one third. The earlier numerator
  and denominator could give two fifths, crossing the threshold of
  **more than** one third. An excused absence still counts in the
  denominator. [Four consecutive misses](../../tests/il2000153/run.facts)
  can span only three dates. An intervening excuse breaks the run.
  The draft uses the calendar year through the question day.
* [Directors](../../tests/il2000021/meeting-order.facts). Three meetings
  on two dates count. Swapping a pair of meetings can exchange two
  directors' answers. Ties between identical absences need no further
  order unless another meeting separates them. A later majority
  justification affects the assembly step after notice.
* [Annual minimum](../../tests/il2000781/council.facts). Two genuinely
  separate convenings can meet the minimum on one day. A single
  continued meeting counts once. There is no need to order the two.
* [National Council](../../tests/il2000798/council-warning.facts).
  A warning can occur between two meetings on one date. Attendance
  or leave breaks a run. A separate restriction keeps the result
  from ending a district term. The draft allows next-day dispatch
  where no meeting intervenes. It sets no fixed delay.
* [Municipal council](../../tests/il2000907/mu02-order.facts). Both
  editions now account for an attended or excused session in its own
  place in the sequence. The starting point for the elapsed months
  still needs review.
* [A disputed order](../../tests/il2001102/sequence.facts). Both the
  order and its reversal are tested. A record can explicitly leave
  their order unresolved. Missing or contradictory order evidence
  is rejected for meetings on the same date.
* In `il2000626` the executive board has an explicit daily limit in
  the model. The adoption committee uses meeting days and has no
  separate record of same-day sessions. We kept both conventions.
  In [the other daily model](../../tests/il2000449/absence-notice.facts)
  a complete notice first sent on October 2 used to end the seat on
  October 1. A later correction can no longer complete the earlier
  notice retrospectively. Whether a late notice suffices from its
  own date remains unresolved.

A title can validly require more detail in one register than another.
An order matters for consecutive absences. Very often it has no
effect on the annual count. Check the distinction with the same
meetings, members, dates and excuses in both orders.
