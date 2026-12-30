# Results

All figures are percentages of trials, with 95% bootstrap intervals over meetings in parentheses. This file is written by `src/make_results_md.py` from the CSV files in `results/`; do not edit it by hand.

**Best match**: the right participant has the highest score, with ties shared equally. **Only the target left**: the right participant is the only one with speech in every observed window.

## Study 2: a real second recording

16 AMI test meetings. The observer's moments come from the published output of an automatic system run on one tabletop microphone. Chance is 25.4%. Primary outcome: best match with four moments.

### Best match, real second recording

| Precision | 1 moment | 2 moments | 3 moments | 4 moments | 6 moments | 8 moments |
|---|---|---|---|---|---|---|
| 1 second | 72.3 (69.1 to 76.1) | 84.9 (81.5 to 88.2) | 90.6 (87.3 to 93.8) | 93.1 (90.0 to 96.2) | 95.3 (92.4 to 98.0) | 96.5 (93.6 to 98.9) |
| 10 seconds | 43.7 (41.5 to 46.4) | 56.4 (53.2 to 60.4) | 65.0 (61.2 to 69.4) | 70.4 (66.5 to 75.1) | 77.2 (72.9 to 82.2) | 80.8 (76.1 to 85.7) |
| 1 minute | 28.3 (26.8 to 29.9) | 30.3 (27.9 to 33.2) | 31.7 (28.8 to 35.2) | 32.9 (29.5 to 36.9) | 34.5 (30.5 to 39.1) | 35.5 (31.2 to 40.5) |
| 5 minutes | 25.5 (25.0 to 26.3) | 25.5 (25.0 to 26.3) | 25.5 (25.0 to 26.4) | 25.5 (25.0 to 26.4) | 25.6 (25.0 to 26.4) | 25.6 (25.0 to 26.5) |

### Only the target left, real second recording

| Precision | 1 moment | 2 moments | 3 moments | 4 moments | 6 moments | 8 moments |
|---|---|---|---|---|---|---|
| 1 second | 55.3 (50.6 to 60.6) | 76.4 (72.0 to 81.2) | 78.9 (74.0 to 83.9) | 76.6 (71.1 to 81.9) | 69.4 (62.8 to 75.7) | 63.2 (56.2 to 70.3) |
| 10 seconds | 11.9 (9.0 to 15.5) | 27.7 (22.6 to 33.5) | 40.2 (34.1 to 47.0) | 48.9 (42.4 to 56.1) | 60.1 (53.0 to 67.7) | 65.6 (58.1 to 73.4) |
| 1 minute | 1.3 (0.0 to 3.2) | 2.5 (0.3 to 5.8) | 3.4 (0.5 to 7.5) | 4.2 (0.8 to 9.1) | 5.4 (1.2 to 11.1) | 6.3 (1.5 to 12.4) |
| 5 minutes | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) |

### Only a wrong person left, real second recording

| Precision | 1 moment | 2 moments | 3 moments | 4 moments | 6 moments | 8 moments |
|---|---|---|---|---|---|---|
| 1 second | 2.3 (1.4 to 3.4) | 3.8 (2.3 to 5.4) | 2.2 (1.0 to 3.6) | 1.3 (0.5 to 2.3) | 0.3 (0.1 to 0.8) | 0.2 (0.0 to 0.5) |
| 10 seconds | 0.2 (0.1 to 0.4) | 1.3 (0.5 to 2.3) | 2.1 (1.0 to 3.6) | 2.7 (1.3 to 4.4) | 3.4 (1.7 to 5.4) | 3.6 (1.8 to 5.8) |
| 1 minute | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.1) | 0.1 (0.0 to 0.2) | 0.2 (0.0 to 0.5) | 0.3 (0.0 to 0.9) | 0.4 (0.0 to 1.2) |
| 5 minutes | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) |

### Best match, four moments: real source, simulated source, and control

| Source of the moments | 1 second | 10 seconds | 1 minute | 5 minutes |
|---|---|---|---|---|
| second recording | 93.1 (90.0 to 96.2) | 70.4 (66.5 to 75.1) | 32.9 (29.5 to 36.9) | 25.5 (25.0 to 26.4) |
| simulated, same speakers and time | 98.4 (97.6 to 99.2) | 74.2 (69.9 to 78.7) | 33.3 (29.8 to 37.3) | 25.6 (25.0 to 26.4) |
| second recording, clock rotated | 26.6 (25.4 to 28.3) | 27.3 (26.0 to 29.1) | 26.3 (25.4 to 27.6) | 25.5 (25.0 to 26.4) |

### Sensitivity: five published outputs of the automatic systems, four moments

| System | 1 second | 10 seconds | 1 minute | 5 minutes |
|---|---|---|---|---|
| powerset/pretrained | 93.1 (90.0 to 96.2) | 70.4 (66.5 to 75.1) | 32.9 (29.5 to 36.9) | 25.5 (25.0 to 26.4) |
| powerset/adapted | 93.7 (90.4 to 96.5) | 71.4 (66.3 to 76.5) | 33.1 (29.8 to 37.0) | 25.6 (25.0 to 26.6) |
| multilabel/pretrained | 95.2 (91.6 to 97.6) | 73.4 (68.7 to 77.9) | 33.5 (29.8 to 38.1) | 25.6 (25.0 to 26.7) |
| multilabel/adapted | 94.3 (90.7 to 97.0) | 72.1 (66.9 to 77.3) | 33.0 (29.7 to 36.7) | 25.6 (25.0 to 26.5) |
| legacy/pretrained | 93.0 (88.8 to 96.5) | 72.0 (66.7 to 77.4) | 33.2 (29.7 to 37.4) | 25.5 (25.0 to 26.4) |

### By group of meetings, four moments

The 16 meetings were held by four groups of people.

| Group | Speakers | 1 second | 10 seconds | 1 minute | 5 minutes |
|---|---|---|---|---|---|
| EN2002 | 15 | 93.2 | 64.8 | 32.4 | 26.7 |
| ES2004 | 16 | 97.0 | 76.2 | 27.0 | 25.0 |
| IS1009 | 16 | 86.6 | 69.9 | 34.4 | 25.0 |
| TS3003 | 14 | 96.0 | 70.5 | 38.6 | 25.6 |

### Inclusion

| System | Labels in the output | Matched to a participant | Included as targets | Participants | Reported speech not used, s (of total) | Moments inside the target's own manual speech, % |
|---|---|---|---|---|---|---|
| powerset/pretrained | 88 | 61 | 61 | 63 | 1125 (14741) | 86.6 |
| powerset/adapted | 93 | 62 | 61 | 63 | 1023 (14729) | 87.7 |
| multilabel/pretrained | 77 | 62 | 62 | 63 | 422 (13671) | 87.4 |
| multilabel/adapted | 85 | 62 | 62 | 63 | 890 (14209) | 86.5 |
| legacy/pretrained | 82 | 61 | 59 | 63 | 681 (13669) | 86.7 |

## Study 1: simulated second source

170 meetings, 678 speaker timelines, 99.4 hours. 162 meetings have four participants, five have three, and three have five. Chance is 25.1%. Primary outcome: only the target left, with four moments.

### Only the target left, candidates: same meeting

| Precision | 1 moment | 2 moments | 3 moments | 4 moments | 6 moments | 8 moments |
|---|---|---|---|---|---|---|
| 1 second | 62.9 (61.1 to 64.9) | 90.1 (89.2 to 91.2) | 97.0 (96.6 to 97.5) | 99.0 (98.8 to 99.2) | 99.8 (99.8 to 99.9) | 100.0 (99.9 to 100.0) |
| 10 seconds | 21.8 (19.7 to 24.1) | 43.8 (40.8 to 47.0) | 58.9 (55.7 to 62.3) | 69.0 (65.9 to 72.3) | 80.8 (78.1 to 83.6) | 86.8 (84.5 to 89.1) |
| 1 minute | 4.2 (3.1 to 5.4) | 8.3 (6.5 to 10.4) | 12.0 (9.6 to 14.7) | 15.1 (12.4 to 18.3) | 20.1 (16.8 to 23.8) | 24.0 (20.4 to 28.0) |
| 5 minutes | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.1) | 0.1 (0.0 to 0.1) | 0.1 (0.0 to 0.2) | 0.1 (0.0 to 0.3) | 0.2 (0.0 to 0.4) |
| 1 second, median candidates left | 1 | 1 | 1 | 1 | 1 | 1 |
| 10 seconds, median candidates left | 2 | 2 | 1 | 1 | 1 | 1 |
| 1 minute, median candidates left | 4 | 3 | 3 | 3 | 2 | 2 |
| 5 minutes, median candidates left | 4 | 4 | 4 | 4 | 4 | 4 |

### Best match, candidates: same meeting

| Precision | 1 moment | 2 moments | 3 moments | 4 moments | 6 moments | 8 moments |
|---|---|---|---|---|---|---|
| 1 second | 79.8 (78.7 to 80.9) | 94.9 (94.4 to 95.5) | 98.5 (98.3 to 98.7) | 99.5 (99.4 to 99.6) | 99.9 (99.9 to 99.9) | 100.0 (100.0 to 100.0) |
| 10 seconds | 51.6 (50.1 to 53.2) | 67.9 (66.0 to 69.9) | 77.5 (75.6 to 79.4) | 83.4 (81.7 to 85.3) | 90.0 (88.5 to 91.4) | 93.2 (92.0 to 94.4) |
| 1 minute | 32.6 (31.7 to 33.7) | 38.1 (36.6 to 39.8) | 42.2 (40.3 to 44.3) | 45.4 (43.2 to 47.8) | 49.9 (47.5 to 52.5) | 53.2 (50.6 to 56.0) |
| 5 minutes | 25.7 (25.5 to 25.9) | 26.1 (25.8 to 26.4) | 26.4 (26.1 to 26.7) | 26.6 (26.2 to 27.0) | 26.9 (26.5 to 27.4) | 27.1 (26.7 to 27.7) |

### Only the target left, candidates: all timelines

| Precision | 1 moment | 2 moments | 3 moments | 4 moments | 6 moments | 8 moments |
|---|---|---|---|---|---|---|
| 1 second | 0.0 (0.0 to 0.0) | 0.3 (0.0 to 0.7) | 1.0 (0.3 to 2.1) | 2.4 (1.2 to 4.0) | 13.7 (11.3 to 16.4) | 39.7 (36.8 to 42.7) |
| 10 seconds | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.1) | 0.1 (0.0 to 0.2) | 0.2 (0.0 to 0.5) | 0.6 (0.1 to 1.3) | 1.0 (0.2 to 2.0) |
| 1 minute | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.1) | 0.0 (0.0 to 0.1) |
| 5 minutes | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) | 0.0 (0.0 to 0.0) |
| 1 second, median candidates left | 182 | 57 | 23 | 11 | 4 | 2 |
| 10 seconds, median candidates left | 329 | 184.5 | 117 | 82 | 47 | 31 |
| 1 minute, median candidates left | 508 | 393 | 328.25 | 285.5 | 230 | 199 |
| 5 minutes, median candidates left | 627 | 558.5 | 496 | 478 | 434.5 | 428 |

### Best match, candidates: all timelines

| Precision | 1 moment | 2 moments | 3 moments | 4 moments | 6 moments | 8 moments |
|---|---|---|---|---|---|---|
| 1 second | 0.9 (0.7 to 1.2) | 3.0 (2.3 to 3.9) | 7.0 (5.8 to 8.5) | 13.7 (12.1 to 15.7) | 37.1 (34.6 to 39.6) | 61.7 (59.2 to 64.1) |
| 10 seconds | 0.5 (0.4 to 0.7) | 1.0 (0.7 to 1.4) | 1.6 (1.2 to 2.2) | 2.4 (1.7 to 3.2) | 4.0 (3.0 to 5.3) | 5.7 (4.4 to 7.3) |
| 1 minute | 0.3 (0.3 to 0.4) | 0.5 (0.4 to 0.7) | 0.7 (0.5 to 0.9) | 0.8 (0.5 to 1.1) | 1.0 (0.7 to 1.5) | 1.2 (0.8 to 1.8) |
| 5 minutes | 0.3 (0.2 to 0.3) | 0.3 (0.2 to 0.5) | 0.4 (0.3 to 0.6) | 0.4 (0.3 to 0.6) | 0.5 (0.3 to 0.7) | 0.6 (0.4 to 0.8) |

### Best match within the meeting, four moments: disturbances and controls

| Condition | 1 second | 10 seconds | 1 minute | 5 minutes |
|---|---|---|---|---|
| Exact moments | 99.5 (99.4 to 99.6) | 83.4 (81.7 to 85.3) | 45.4 (43.2 to 47.8) | 26.6 (26.2 to 27.0) |
| A quarter of the moments wrong on average | 89.6 (89.1 to 90.2) | 67.2 (65.6 to 69.1) | 39.2 (37.7 to 41.0) | 26.1 (25.9 to 26.4) |
| Each moment off by up to 5 seconds | 85.2 (83.9 to 86.6) | 80.6 (78.8 to 82.6) | 45.3 (43.1 to 47.7) | 26.6 (26.2 to 27.0) |
| Control: rotation by 0 to 100% of the recording | 25.3 (25.0 to 25.5) | 25.7 (25.5 to 26.0) | 25.6 (25.3 to 25.9) | 25.3 (25.1 to 25.5) |
| First control: rotation by 10 to 90% only | 22.1 (21.6 to 22.5) | 22.3 (21.8 to 22.7) | 23.7 (23.4 to 24.1) | 25.1 (24.8 to 25.3) |
| Check: moments of a randomly chosen participant | 25.2 (24.9 to 25.5) | 25.2 (24.9 to 25.5) | 25.1 (24.9 to 25.3) | 25.1 (24.9 to 25.3) |

### Best match, four moments, when all moments are shifted by a fixed time

| Shift | 1 second | 10 seconds | 1 minute | 5 minutes |
|---|---|---|---|---|
| 0 s | 99.5 (99.4 to 99.6) | 83.4 (81.7 to 85.3) | 45.4 (43.2 to 47.8) | 26.6 (26.2 to 27.0) |
| 5 s | 71.7 (69.7 to 74.1) | 76.2 (74.2 to 78.5) | 45.0 (42.9 to 47.4) | 26.6 (26.3 to 27.0) |
| 10 s | 61.6 (59.3 to 64.0) | 64.8 (62.4 to 67.4) | 44.4 (42.4 to 46.7) | 26.6 (26.3 to 27.0) |
| 30 s | 46.8 (44.6 to 49.3) | 47.5 (45.2 to 50.1) | 41.3 (39.4 to 43.5) | 26.5 (26.2 to 26.9) |
| 60 s | 39.9 (37.9 to 42.2) | 39.8 (37.9 to 42.0) | 36.0 (34.3 to 37.8) | 26.4 (26.0 to 26.7) |
| 120 s | 32.4 (31.0 to 33.9) | 32.0 (30.7 to 33.4) | 30.1 (29.1 to 31.3) | 26.2 (25.9 to 26.6) |
| 180 s | 28.7 (27.6 to 29.8) | 28.3 (27.3 to 29.4) | 27.3 (26.6 to 28.0) | 25.9 (25.6 to 26.3) |
| 300 s | 23.6 (22.9 to 24.3) | 23.7 (23.0 to 24.3) | 24.1 (23.5 to 24.8) | 25.5 (25.2 to 25.8) |
| 600 s | 21.8 (21.0 to 22.6) | 22.0 (21.3 to 22.7) | 23.7 (23.0 to 24.4) | 25.2 (24.9 to 25.5) |

### Window boundaries displaced by half a window, four moments

| Outcome | 1 second | 10 seconds | 1 minute | 5 minutes |
|---|---|---|---|---|
| best match | 99.5 (99.4 to 99.6) | 83.8 (82.1 to 85.5) | 45.5 (43.6 to 47.8) | 27.4 (26.9 to 27.9) |
| only target left | 99.0 (98.8 to 99.2) | 69.6 (66.5 to 72.8) | 15.1 (12.6 to 18.0) | 0.6 (0.2 to 1.1) |


## Study 3: people who speak rarely (simulated)

Each participant of the 170 meetings keeps only a number of speaking turns chosen at random; the observer's moments are drawn from the target's kept speech. Primary outcome: best match at 5 minutes with one known moment.

### Best match, one known moment

| Turns kept by each participant | 1 second | 10 seconds | 1 minute | 5 minutes |
|---|---|---|---|---|
| 1 | 99.4 (99.3 to 99.4) | 98.3 (98.2 to 98.5) | 93.7 (93.2 to 94.2) | 76.7 (75.3 to 77.9) |
| 2 | 98.9 (98.8 to 99.0) | 96.9 (96.6 to 97.2) | 88.5 (87.6 to 89.2) | 63.3 (61.8 to 64.8) |
| 3 | 98.5 (98.4 to 98.6) | 95.5 (95.1 to 95.8) | 83.7 (82.7 to 84.7) | 54.6 (53.2 to 56.0) |
| 5 | 97.9 (97.7 to 98.0) | 93.1 (92.6 to 93.6) | 76.3 (75.1 to 77.5) | 44.2 (43.0 to 45.4) |
| 10 | 96.2 (95.9 to 96.5) | 87.9 (87.1 to 88.7) | 63.6 (62.2 to 65.0) | 33.7 (32.9 to 34.5) |
| 20 | 93.4 (92.9 to 93.8) | 79.9 (78.8 to 81.0) | 50.1 (48.8 to 51.4) | 28.2 (27.8 to 28.7) |
| all | 78.0 (76.9 to 79.2) | 51.1 (49.6 to 52.7) | 32.5 (31.6 to 33.5) | 25.7 (25.4 to 25.9) |

### Best match, four known moments

| Turns kept by each participant | 1 second | 10 seconds | 1 minute | 5 minutes |
|---|---|---|---|---|
| 1 | 99.5 (99.5 to 99.6) | 98.6 (98.5 to 98.8) | 94.0 (93.5 to 94.4) | 76.9 (75.5 to 78.2) |
| 2 | 99.8 (99.7 to 99.8) | 99.1 (99.0 to 99.1) | 94.4 (93.9 to 94.9) | 74.9 (73.4 to 76.4) |
| 3 | 99.9 (99.8 to 99.9) | 99.2 (99.2 to 99.3) | 94.2 (93.6 to 94.7) | 70.7 (68.9 to 72.4) |
| 5 | 99.9 (99.9 to 99.9) | 99.4 (99.3 to 99.5) | 93.6 (92.7 to 94.4) | 62.1 (60.1 to 64.0) |
| 10 | 100.0 (100.0 to 100.0) | 99.5 (99.3 to 99.7) | 90.5 (89.1 to 91.7) | 46.5 (44.7 to 48.3) |
| 20 | 100.0 (99.9 to 100.0) | 99.0 (98.5 to 99.4) | 81.6 (79.7 to 83.5) | 33.6 (32.5 to 34.8) |
| all | 99.3 (99.2 to 99.4) | 83.0 (81.3 to 84.8) | 45.1 (43.1 to 47.3) | 26.6 (26.2 to 27.0) |

### Participants who speak in the observed 5-minute window, % of trials

With one known moment the match is right in 1/m of the trials in which m participants speak in the window.

| Turns kept | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 1 | 57.1 | 32.5 | 8.6 | 1.9 | 0.0 |
| 2 | 36.1 | 38.7 | 19.3 | 5.9 | 0.0 |
| 3 | 24.0 | 37.3 | 27.3 | 11.4 | 0.0 |
| 5 | 12.1 | 29.0 | 34.6 | 24.2 | 0.0 |
| 10 | 3.3 | 14.1 | 31.8 | 50.6 | 0.2 |
| 20 | 0.7 | 4.5 | 19.0 | 75.2 | 0.6 |
| all | 0.0 | 0.4 | 7.7 | 90.4 | 1.5 |