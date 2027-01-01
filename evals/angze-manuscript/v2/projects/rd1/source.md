# Waiting for the branch train | evidence file

All places, titles, authors and publications here are fictional. These extracts and transcriptions constitute the complete available evidence. Times are seconds unless specified. The question put by the East Fan timetable forum is whether to retain a limited departure hold for the branch at intermediate interchanges. The forum cares about missed trips, total time to destination and reliable dispatch. It has assigned no weights across them. No network-wide trial is planned yet.

## N6 | Engineering addendum

Dora Pell, *When is a slot gone?*, Trestle Dispatch School, working note 41, 2033. On the shared approach a freight path takes priority at the absolute clock mark 08:16:00. A branch dispatched at 08:15:59 clears under the old authority. A release at the mark itself must await a new path. On the original timetable this boundary is 60 seconds after scheduled departure, on the winter retiming it is 45. The first additional wait under the local simulator is 240 seconds, added to elapsed hold. These numbers describe Gate Junction only. Neither the single-track diagram nor the wait distribution was supplied for the two outer stations. A rule capped at the boundary itself cannot guarantee clearance.

## C2 | A much quoted success

Mira Sel and Joss Fenn, “A pulse kept intact”, *Quarterly of the East Fan* 8 (2031), 14–23. Reed station, plain platform, weekday mornings, 40 scheduled pulses in September without discretion and 40 in October with discretion. Scheduled departure every 900 seconds, no competing path. Five intending transfer riders per pulse, listed on connecting tickets before arrival. All appear in the count, including those left behind. Door staff signal when the last ticketed rider reaches the painted boarding line. A protected departure may wait up to 90 seconds from timetable time. Dispatchers may decline protection if the train is crowded. They accepted 18 requests out of 24, of which 15 saved at least one connection. The article headline reports 15/18 successful interventions. The comparison of all riders is in the ledger below.

September recorded 148 of 200 aboard, October 176 of 200. Median inbound lateness fell from 75 to 40. October added a second stair opening. Median branch departure offset rose from 0 to 12. Through loads were sampled on just eight mornings, ranging from 9 to 64. The authors infer that the timetable could sustain a longer cap. Neither unused slack nor final arrivals were observed. There was no observation of October with the stair closed. Reed appears again in a later digest.

## G4 | Codebook leaf

Ivo Kett, *Scoring a pulse*, Fan Ledger Office memorandum 3 (2032), scoring conventions used by North Loop and Gate Junction only. A pulse is a scheduled departure and its nominated feeder. A protected trip is one offered the fallback instruction, whether or not the dispatcher waits. Timetable departure is the zero of delay. All offsets are relative to that zero. The scoring convention follows.

A kept connection requires crossing the boarding threshold before door lock on the nominated train. A seat on the next train counts as a miss.

The clock at the boarding threshold is synchronised to the door relay. A simultaneous crossing and lock is scored as a miss. Reed used a manual count aboard after lock. Nobody reported ambiguous ties there.

## B9 | Fare accounting

Neve Orl, “Whose minute?”, *Small Rail Economics* 12 (2034), 88–96. This is an accounting example, not a sample of delays. On a line with a 900 second interval, six riders who would all miss without a hold and all board with it each gain 900 minus the unrecovered delay d at destination. Thirty other riders already aboard each lose d. Assume the later train would arrive on time and there are no other affected riders or transfers. Net saving in passenger seconds is 5400 minus 36d. At d = 60 the saving is 3240. At d = 150 it vanishes. At d = 300 the loss is 5400. The example charges the delay to newly boarding riders too. Recovery is measured after the final stop. A scheduled turn allowance that occurs after riders alight cannot reduce d. Observed terminal offsets on a vehicle chart often include that allowance.

Orl repeats the exercise for a 300 second interval with the same loads. Break-even is 50 seconds. For nonuniform gains use the sum of individual counterfactual arrival differences. An earlier departure of the following service, missed onward departures and denied boarding all break the simple substitution of the interval. No value of reliability or crowding was included. The author argues for publishing the distribution of winners and losers alongside the sum.

## L3 | Paired timetable replay

Kes Varo and Ada Brin, *Doors against the clock*, North Loop Methods Circular 19 (2033). Sixty distinct morning feeder traces at Ledge, replayed once per rule using the same recorded threshold arrivals and fixed through loads. Traces were selected to include twenty in each of three lateness bands. Four ticketed transfer riders and twenty through riders per trace, next train 900 seconds later. The branch never meets a competing path. Simulated locks occur at the scheduled instant or, under protection, immediately after the final nominated crossing if within the cap, otherwise at the cap. Crossings exactly at the cap lose. Dispatch follows lock immediately. The observed arrival traces are held fixed even if staff behaviour might change. No crowding or capacity limit. The simulator consumes up to 30 seconds of running margin before the destination, never more than the actual hold. Modelled downstream delay is relative to an on-time baseline.

For each band the transcription gives trace count, kept riders with no hold, kept at 45, kept at 90, then sums of destination delay over traces at 45 and 90 in seconds.

| feeder offset | traces | zero | short | long | sum short | sum long |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| at most 30 | 20 | 66 | 80 | 80 | 90 | 90 |
| above 30 through 75 | 20 | 30 | 60 | 76 | 300 | 720 |
| above 75 | 20 | 4 | 8 | 36 | 300 | 1200 |

Feeder offset is measured at the inbound signal. Walking routes vary. A positive signal offset can coexist with a timely crossing because the timetable allows a transfer interval. The sums cannot be multiplied by a single average transfer load for an exact passenger balance. Those aboard vary with the lock and delay. The trace-level pairing of rider counts to delays was discarded. Every rider missing a train takes the next service, on time. A preserved calculation shows 20 times each delay sum as the exact through cost. The authors favoured 90 because the rider count increased in both late bands. Their claimed prevalence of severe delay refers to the designed sample.

## T8 | Independent field allocation

Uma Dorn, “No free path”, *Gate Junction Operations Papers* 5 (2034), 3–25. Sixty matched pairs of weekday morning pulses, one pulse per day, matched by weekday and planned freight diagram. Within each pair a draw assigned one day to a 60 second offer and one to ordinary dispatch. Analysis retained refusals. Every day had five nominated riders. The winter retiming had not started. Door and path events were logged separately. There was no departure delay on ordinary days. No carryover was observed by the next morning. The study relied on constant ticket coverage and did not track final destinations. Numbers below are arm totals, not paired differences by day.

| diagram | days per arm | kept ordinary | kept offered | offered days waiting | offered days losing path |
| --- | ---: | ---: | ---: | ---: | ---: |
| shared | 36 | 104 | 126 | 25 | 9 |
| clear | 24 | 68 | 90 | 18 | 0 |

All nine losses followed a release at exactly 60. There were no path losses on ordinary days. Path logs show an added 210 to 310 seconds per loss, beyond the hold. This range is observed, not the simulator constant. On the shared diagram the freight train was sometimes cancelled at short notice, so absence of a loss does not imply an early release. The study supplies no cross-tab of kept riders by path loss. No paired variance or sequence of draws survives. Dorn recommends withholding offers on shared mornings. An accompanying editorial calls 43 waiting days the effective sample and counts 44 extra connections as a success rate. The ordinary comparison includes all 60 days.

## H5 | Later reconstruction

Sol Venn, *What happens behind the signal*, Switch House Technical Reports 26 (2035). Used Dorn's 36 shared offered days, with reconstructed movement logs, to compare a virtual release strictly before the freight boundary with the observed policy. In the reconstruction a 55 second hard stop would remove all nine conflicts and retain 121 of the 126 observed boardings. Five late crossings fall in the removed interval on three days. The model assumes authority checks instantaneous and unchanged walking times. This is a subset and a counterfactual. Venn favours retaining a shorter offer on shared days. A five second nominal gap has no published safety qualification.

## P7 | Audit of the reconstruction

Ria Quill, “The last relay”, *Dispatch Instrument Notes* 6 (2035), 51–58. At Gate Junction an independent bench test replayed 48 commands with the standard staffing sequence, 24 under ordinary radio traffic and 24 under a scripted burst. Elapsed time from the last permitted crossing cutoff to release was 1–4 seconds in ordinary tests and 3–8 in bursts. Ten burst trials took at least five seconds. No linkage to the nine historic conflicts is possible. Quill argues that a 55 second door cutoff cannot guarantee a release strictly before 60. Venn's public reply says the proposed stop controls release itself, with doors closed earlier as necessary. No distribution of resulting lost crossings is available. The archived 121 estimate uses the full 55 seconds for crossings. Neither group has tested a release interlock in service.

## D1 | Abstracting service

Arlo Denn, *Annual register of branch innovations* (2035), items 12, 44 and 45. Item 12 reports an 88 percent connection rate after protection at Reed and quotes Sel and Fenn's October roster. Item 44 describes 72 shared days from Dorn. Item 45 describes 36 protected days from Venn. The register adds these last two counts to describe the scale of interest. Its index calls both “independent deployments”. No additional observations were collected.

## M2 | Consequences beyond the branch

Tali Ren, *After the turn*, West Arc Passenger Diary 7 (2034). At Bay End, on a different line, 32 volunteer riders kept two consecutive weekday diaries each. Of 64 journeys, 16 involved another timed connection. Four of those 16 missed it after arriving 2–4 minutes late. Those four reached their destinations 18, 18, 24 and 30 minutes late. The other twelve had between 5 and 14 minutes of scheduled interchange slack. Two volunteers supplied both a missed and a successful interchange. No dispatch instruction or feeder movement was recorded. A station chart reported zero late departures of the returning vehicle after an eight minute turn allowance. Ren disputes using return punctuality as a measure of rider recovery. This volunteer series establishes a possible consequence, with neither a population frequency nor an attribution to holds.

## A4 | Timetable forum minutes

East Fan timetable forum, public sitting 11 (2036). A proposed winter test would record nominated riders before the draw, planned and actual freight occupation, door lock, command, release, branch arrival before turnaround and individual final arrival including riders already aboard. Operators can randomise an offer against ordinary dispatch within eligible timetable and load strata. They cannot assign a conflict deliberately. The regulator has not cleared any new cutoff. The forum asks whether to pool Reed and Ledge with Gate, whether a station can promise a connection, and which missing measurement could settle the dispute about a shorter offer. It will accept an answer conditional on path clearance. There is no cost schedule for additional staff.
