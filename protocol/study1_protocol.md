# Protocol: does a shared timeline alone link an anonymized speaker to an observed person?
Fixed before any linkage result was computed.

Data: AMI Meeting Corpus speaker timing, 'only_words' references from BUTSpeechFIT/ami-diarization-setup (commit 2509d89),
derived from AMI manual annotations v1.6.2. 170 meetings, 678 speaker timelines (one person in one meeting).
No audio, words, names or voices are used: only when each pseudonymous speaker was talking.

Release model: speech is perfectly anonymized (voice and words carry no cue) but keeps time from the start of the recording.
Observer model: from another synchronized source the observer knows k moments at which the target was talking, each known to a resolution D.
SIMULATED PART: that second source is not a recorded stream. The k moments are drawn at random from the target's own speech time.

Candidate pools: (W) the 3-5 speakers of the target's meeting; (C) all 678 timelines, meeting unknown.
Match rule: time is cut into windows of length D from the recording start. A candidate stays if it has speech in every observed window.
Factors: D = 1, 10, 60, 300 s and whole session; k = 1, 2, 4, 8. 200 random draws per target, the same moments at every D. Seed 20261229.
Primary outcome: share of targets singled out (only the target remains), k = 4. Also: median candidates remaining.
Robustness (best-match score, ties broken at random; outcome = correct identification):
  a) one quarter of the observed moments, on average, are wrong (a random time in the recording);
  b) each moment is off by up to +/-5 s;
  c) CONTROL: the target's timeline is rotated by a random 10-90% of the recording, which keeps how much and how the person talks but breaks the shared clock.
Uncertainty: 95% bootstrap interval over meetings, 2000 resamples.
