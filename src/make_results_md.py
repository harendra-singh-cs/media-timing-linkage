"""Writes RESULTS.md from the CSV files. Usage: python src/make_results_md.py RESULTS_DIR OUT_FILE"""
import sys
import pandas as pd

res, out = sys.argv[1:3]
a, b = pd.read_csv(f"{res}/study1.csv"), pd.read_csv(f"{res}/study2.csv")
inc, grp = pd.read_csv(f"{res}/study2_inclusion.csv"), pd.read_csv(f"{res}/study2_groups.csv")
P = {1: "1 second", 10: "10 seconds", 60: "1 minute", 300: "5 minutes"}
K = [1, 2, 3, 4, 6, 8]
c = lambda r: f"{r.pct:.1f} ({r.lo:.1f} to {r.hi:.1f})"
L = []


def grid(d, title, extra=None):
    L.extend([f"### {title}", "", "| Precision | " + " | ".join(f"{k} moment{'s' if k > 1 else ''}" for k in K) + " |", "|---" * 7 + "|"])
    for D in P:
        x = d[d.window_s == D].set_index("k")
        L.append(f"| {P[D]} | " + " | ".join(c(x.loc[k]) for k in K) + " |")
    if "median_left" in d and d.median_left.notna().any():
        for D in P:
            x = d[d.window_s == D].set_index("k")
            L.append(f"| {P[D]}, median candidates left | " + " | ".join(f"{x.loc[k].median_left:g}" for k in K) + " |")
    L.append("")


def by_precision(rows, title, head):
    L.extend([f"### {title}", "", f"| {head} | " + " | ".join(P.values()) + " |", "|---" * 5 + "|"])
    for name, d in rows:
        x = d.set_index("window_s"); L.append(f"| {name} | " + " | ".join(c(x.loc[D]) for D in P) + " |")
    L.append("")


L += ["# Results", "", "All figures are percentages of trials, with 95% bootstrap intervals over meetings in parentheses. "
      "This file is written by `src/make_results_md.py` from the CSV files in `results/`; do not edit it by hand.", "",
      "**Best match**: the right participant has the highest score, with ties shared equally. "
      "**Only the target left**: the right participant is the only one with speech in every observed window.", ""]
L += ["## Study 2: a real second recording", "",
      "16 AMI test meetings. The observer's moments come from the published output of an automatic system run on one tabletop microphone. "
      f"Chance is {inc.chance_pct[0]:.1f}%. Primary outcome: best match with four moments.", ""]
q = b[b.system == "powerset/pretrained"]
for o, t in (("best match", "Best match"), ("only target left", "Only the target left"), ("only a wrong person left", "Only a wrong person left")):
    grid(q[(q.source == "second recording") & (q.outcome == o)], f"{t}, real second recording")
f4 = b[(b.k == 4) & (b.outcome == "best match")]
by_precision([(s, f4[(f4.system == "powerset/pretrained") & (f4.source == s)]) for s in f4.source.unique()], "Best match, four moments: real source, simulated source, and control", "Source of the moments")
by_precision([(s, f4[(f4.system == s) & (f4.source == "second recording")]) for s in f4.system.unique()], "Sensitivity: five published outputs of the automatic systems, four moments", "System")
L += ["### By group of meetings, four moments", "", "The 16 meetings were held by four groups of people.", "", "| Group | Speakers | " + " | ".join(P.values()) + " |", "|---" * 6 + "|"]
for g, d in grp.groupby("group"):
    x = d.set_index("window_s"); L.append(f"| {g} | {d.speakers.iloc[0]} | " + " | ".join(f"{x.loc[D].pct:.1f}" for D in P) + " |")
L += ["", "### Inclusion", "", "| System | Labels in the output | Matched to a participant | Included as targets | Participants | Reported speech not used, s (of total) | Moments inside the target's own manual speech, % |", "|---" * 7 + "|"]
for r in inc.itertuples():
    L.append(f"| {r.system} | {r.system_speakers} | {r.matched} | {r.included} | {r.participants} | {r.speech_unmatched_s:.0f} ({r.speech_s:.0f}) | {r.moments_in_target_speech_pct:.1f} |")
L += ["", "## Study 1: simulated second source", "", "170 meetings, 678 speaker timelines, 99.4 hours. 162 meetings have four participants, five have three, and three have five. "
      "Chance is 25.1%. Primary outcome: only the target left, with four moments.", ""]
e = a[(a.condition == "exact") & (a.windows == "from start")]
for pool in ("same meeting", "all timelines"):
    for o, t in (("only target left", "Only the target left"), ("best match", "Best match")):
        grid(e[(e.pool == pool) & (e.outcome == o)], f"{t}, candidates: {pool}")
s4 = a[(a.pool == "same meeting") & (a.windows == "from start") & (a.k == 4) & (a.outcome == "best match")]
nm = {"exact": "Exact moments", "quarter_wrong": "A quarter of the moments wrong on average", "clock_error_5s": "Each moment off by up to 5 seconds",
      "rotated_full": "Control: rotation by 0 to 100% of the recording", "rotated_10_90": "First control: rotation by 10 to 90% only",
      "random_participant": "Check: moments of a randomly chosen participant"}
by_precision([(v, s4[s4.condition == k]) for k, v in nm.items()], "Best match within the meeting, four moments: disturbances and controls", "Condition")
by_precision([(f"{int(k[6:-1])} s", s4[s4.condition == k]) for k in s4.condition.unique() if k.startswith("shift_")], "Best match, four moments, when all moments are shifted by a fixed time", "Shift")
h = a[(a.windows == "half-window shift") & (a.k == 4)]
by_precision([(o, h[h.outcome == o]) for o in ("best match", "only target left")], "Window boundaries displaced by half a window, four moments", "Outcome")
L += ["", "## Study 3: people who speak rarely (simulated)", "", "Each participant of the 170 meetings keeps only a number of speaking turns chosen at random; the observer's moments are drawn from the target's kept speech. "
      "Primary outcome: best match at 5 minutes with one known moment.", ""]
z = pd.read_csv(f"{res}/study3.csv", dtype={"turns_kept": str})
for k in (1, 4):
    by_precision([(t, z[(z.turns_kept == t) & (z.k == k)]) for t in z.turns_kept.unique()], f"Best match, {'one known moment' if k == 1 else 'four known moments'}", "Turns kept by each participant")
m = pd.read_csv(f"{res}/study3_speakers_in_window.csv", dtype={"turns_kept": str}).pivot(index="turns_kept", columns="speakers_in_window", values="share_of_trials_pct").loc[list(z.turns_kept.unique())]
L += ["### Participants who speak in the observed 5-minute window, % of trials", "", "With one known moment the match is right in 1/m of the trials in which m participants speak in the window.", "",
      "| Turns kept | " + " | ".join(str(c) for c in m.columns) + " |", "|---" * (len(m.columns) + 1) + "|"]
L += [f"| {t} | " + " | ".join("0.0" if pd.isna(v) else f"{v:.1f}" for v in r) + " |" for t, r in zip(m.index, m.to_numpy())]
open(out, "w").write("\n".join(L))
