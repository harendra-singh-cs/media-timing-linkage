# Protocol: does a coarse clock still protect people who speak rarely?

Written before any result of this test was computed. Prompted by a comment on a draft of the article: nearly everyone speaks in any 5-minute window of a small meeting, whereas most people in a lecture speak rarely.

**Data.** The manual speaker timing of all 170 AMI meetings, as in the first study (678 timelines). No new data.

**Sparse release (simulated).** Speech by one person with pauses of less than 2 s is joined into one turn. From each participant of a meeting, n turns are kept at random and all others are removed, for n = 1, 2, 3, 5, 10, 20, and all. A participant with fewer turns keeps them all. The thinned timelines are the released stream. Thinning is redrawn in every trial.

**Observer (simulated).** The observer knows one moment, drawn uniformly over the target's kept speech time. This is the case of a single named chat message that follows a question. A second condition uses four moments drawn in the same way (with n = 1 they fall in the same turn).

**Matching.** As before: fixed windows of 1 s, 10 s, 1 min, and 5 min from the start of the recording; a candidate scores one point for each known moment whose window contains any of that candidate's kept speech; ties are split equally; candidates are the participants of the meeting.

**Primary outcome.** Best match at 5 minutes with one known moment, as a function of n.

**Secondary outcomes.** The same at the other precisions and with four moments. Best match with one moment at 5 minutes, grouped by the number m of participants with kept speech in the observed window. By construction this equals 1/m; it is reported as a check and to show how often m is small.

**Trials and intervals.** 200 trials per target; 95% percentile bootstrap over meetings, 2000 resamples; seed 20261232.

**Reading.** If accuracy at 5 minutes rises well above chance when n is small, a fixed 5-minute block does not protect rare speakers, and the advice in the article must say so. All conditions are reported whatever they show.

**Limits known in advance.** The meetings have three to five participants, so the test shows the effect of rarity in a small group, not in a full class. Randomly kept turns do not follow the real pattern of questions in a lecture. Everything in this test is simulated from one stream.
