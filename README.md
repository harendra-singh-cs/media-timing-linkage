# Timing linkage in recorded meetings

Code, protocols, and results for the timing tests in the article "More Than Meets the Eye: Digital Privacy for Multimedia Systems" by Harendra Singh.

**Question.** If every stream of a recorded meeting is perfectly anonymized but keeps its clock, can an observer who knows a few moments at which a person was speaking still tell which anonymous speaker that person is?

**Short answer.** Yes, when the moments are known precisely. Four moments taken from a real second recording matched the right participant in 93.1% of trials at 1-second precision (chance 25.4%) and in 25.5% at 5-minute precision. The coarse clock protects only people who speak often: in a simulation in which each participant kept a single speaking turn, one moment known to 5 minutes still matched the right one in 76.7% of trials. See [RESULTS.md](RESULTS.md) for every table and interval.

## Rerun it

```bash
python3 -m venv env && . env/bin/activate
pip install -r requirements.txt
bash run_all.sh
```

This needs git and Python 3.12 or later. It downloads the two data sources at fixed commits, runs the three tests, writes `results/*.csv`, `RESULTS.md`, and the figures, and ends by comparing each number in the article with the computed one. It takes about three minutes after the download. The last line should read `44 of 44 numbers agree`. Random seeds are fixed, so the CSV files should come out identical with the package versions listed.

## What is here

| Path | Content |
|---|---|
| `src/common.py` | Loading, the matching rule, and the bootstrap |
| `src/study1_simulated_source.py` | 170 meetings; the observer's moments are simulated; controls and sensitivity checks |
| `src/study2_second_recording.py` | 16 meetings; the observer's moments come from a separate tabletop recording |
| `src/study3_sparse_speakers.py` | The same meetings with each participant reduced to a few speaking turns; simulated |
| `src/make_figures.py` | Figure 1 (from the results) and Figure 2 (a diagram) |
| `src/make_results_md.py` | Writes `RESULTS.md` |
| `src/check_article_numbers.py` | Compares the article's numbers with the results |
| `protocol/` | The three protocols, each written before its results were computed |
| `results/`, `figures/` | Output of the run reported in the article |

In the article, the "first test" is `study2_second_recording.py` (the real source) and the "second test" is `study1_simulated_source.py`; the follow-up simulation is `study3_sparse_speakers.py`. The study numbers here follow the order in which they were done.

## Matching rule

Time is cut into fixed, non-overlapping windows of length D (1 s, 10 s, 1 min, or 5 min), counted from the start of the recording. For k known moments, a candidate's score is the number of moments whose window contains any of that candidate's speech.

- **Best match:** the target counts as 1/m when it is among the m candidates with the highest score, and as 0 otherwise. If nobody matches any moment, all candidates tie at zero.
- **Only the target left:** the target is the only candidate with speech in all k windows.

Each target is tried with 200 random sets of moments. Intervals are 95% percentile bootstrap intervals from 2000 resamples of whole meetings.

In the second recording, the automatic system's labels are matched to participants by greatest total overlap in the first half of each recording. Moments are drawn only from the second half. Two participants, who spoke for only a few seconds in the first half of one meeting, received no label and are left out. The names already present in the published output are ignored.

## Data

No data are included. `run_all.sh` downloads:

1. **Speaker timing for the AMI Meeting Corpus**, "only_words" references, from <https://github.com/BUTSpeechFIT/AMI-diarization-setup>, derived from the AMI manual annotations v1.6.2. The AMI Corpus is released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); see <https://groups.inf.ed.ac.uk/ami/corpus/>. The repository has its own licence file. Please cite Carletta et al. (2006) and Landini et al. (2022).
2. **Automatic speaker labels for the AMI test set**, single distant microphone, from <https://github.com/FrenchKrab/IS2023-powerset-diarization>. Please cite Plaquet and Bredin, Interspeech 2023. That repository states no licence, so its files are not copied here.

## Limits

- Both streams are derived from sound. The second is another recording, not another modality.
- The link between the system's labels and the participants also rests on timing, although from the other half of each recording.
- The 16 meetings come from four groups of people.
- In the first and third studies the second source is simulated. In the third, the rare speakers are simulated too, in groups of three to five people and not in a lecture.
