# Protocol for the revision analyses

Written before any of the results below was computed. The first study's protocol (study1_protocol.md) stays as it was; everything here is additional and is labeled so.

## A. Why the broken-clock control sits below chance

Observed in the first study: 22.1, 22.3, 23.7, and 25.1% at 1 s, 10 s, 1 min, and 5 min, against 25.07% by chance (k = 4). The rotation was drawn from 10 to 90% of the recording.

Hypothesis: people speak in bursts, so a person's speech is positively related to itself at short shifts. The mean over all circular shifts is fixed, so leaving out short shifts leaves a deficit at the others.

Tests, all with the original moments, k = 4 and the same tie rule:
1. Rotation over the full recording (0 to 100%).
2. "Another speaker's moments": the target is scored on moments drawn from the speech of a randomly chosen participant of the same meeting (the target included). This is exact chance by symmetry and checks the matching and tie code.
3. Accuracy against shift: fixed shifts of 0, 5, 10, 30 s, 1, 2, 3, 5, 10 min.
The hypothesis is supported if (1) returns to about chance and (3) is above chance at short shifts and below it at longer ones. If (2) is not at chance, the matching code is at fault.

## B. Complete reporting of the first study

k = 1, 2, 3, 4, 6, 8 (nested prefixes of the same eight moments) for the primary outcome (only the target remains) and the best-match outcome, at all four precisions, within the meeting and against all 678 timelines.
Sensitivity to window placement: the same analysis at k = 4 with window boundaries displaced by half a window.

## C. A real second stream

Question: do the results hold when the observer's moments come from a separate recording and not from the target timeline?

- Released stream: the manual speaker timing used in the first study, made from the transcripts of the individual close-talking microphones.
- Second stream: published output of an automatic speaker diarization system run on one distant tabletop microphone (AMI array 1, channel 1): the 16 meetings of the AMI test set, from github.com/FrenchKrab/IS2023-powerset-diarization (Plaquet and Bredin, Interspeech 2023). It was made by other researchers for another purpose, from another microphone, and it contains real errors (missed speech, false alarms, confused speakers).
- Primary file: powerset/pretrained, because it has the lowest published diarization error rate (21.96%) of the two powerset outputs listed in the authors' table. The four other AMI-SDM outputs in that repository are used as a sensitivity check.
- Observer model: the observer has the second recording and knows by name one speaker in it. The observer notes k moments at which the system reports that speaker talking.
- Ground truth: the system's speaker labels are matched one-to-one to participants by greatest total overlap (assignment problem) in the FIRST half of each recording only. Moments are drawn from the SECOND half only. The labels supplied in the file are ignored.
- Inclusion: a system speaker matched to a participant with positive overlap in the first half, and with at least 10 s of reported speech in the second half. Exclusions are counted and reported.
- Candidates: all participants of the meeting. Windows, precisions, k, 200 draws, and tie rule as in the first study.
- Primary outcome: best-match accuracy, k = 4 (elimination is not suitable, because one wrong moment removes the target). Also: k = 1, 2, 3, 6, 8.
- Comparison: moments drawn from the released timeline itself, same participants, same second half (the simulated source on the same data).
- Controls: rotation of the moments within the second half over its full length.
- Uncertainty: 95% bootstrap over the 16 meetings, 2000 resamples. The meetings come from only four groups of people, so results are also shown for each group.
- All outcomes are reported, whatever they are.

What this cannot show: both streams are derived from sound. It is a second recording, not a second modality.
