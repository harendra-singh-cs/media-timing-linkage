"""Compares every number that the article reports from these tests with the CSV files.
Usage: python src/check_article_numbers.py RESULTS_DIR. Exit status 1 if any differs."""
import sys
import pandas as pd

a, b = pd.read_csv(f"{sys.argv[1]}/study1.csv"), pd.read_csv(f"{sys.argv[1]}/study2.csv")
inc, grp = pd.read_csv(f"{sys.argv[1]}/study2_inclusion.csv"), pd.read_csv(f"{sys.argv[1]}/study2_groups.csv")
W, bad, n = [1, 10, 60, 300], 0, 0


def check(label, got, want, nd=1):
    global bad, n
    n += 1
    ok = abs(round(float(got) + 1e-9, nd) - want) < 1e-6
    bad += not ok
    print(f"{'ok  ' if ok else 'DIFF'} {label}: article {want}, computed {float(got):.3f}")


def s1(cond, D, k=4, o="best match", pool="same meeting", w="from start"):
    return a[(a.condition == cond) & (a.window_s == D) & (a.k == k) & (a.outcome == o) & (a.pool == pool) & (a.windows == w)].iloc[0]


def s2(src, D, k=4, o="best match", sy="powerset/pretrained"):
    return b[(b.source == src) & (b.window_s == D) & (b.k == k) & (b.outcome == o) & (b.system == sy)].iloc[0]


for D, v in zip(W, [(93.1, 90.0, 96.2), (70.4, 66.5, 75.1), (32.9, 29.5, 36.9), (25.5, 25.0, 26.4)]):
    r = s2("second recording", D)
    for c, x in zip(("pct", "lo", "hi"), v):
        check(f"real source, {D} s, {c}", r[c], x)
for D, v in zip(W, [98.4, 74.2, 33.3, 25.6]):
    check(f"simulated source, same people and period, {D} s", s2("simulated, same speakers and time", D).pct, v)
o = [s2("second recording", 1, sy=s).pct for s in b.system.unique() if s != "powerset/pretrained"]
check("other systems, lowest, 1 s", min(o), 93.0); check("other systems, highest, 1 s", max(o), 95.2)
check("chance, first test", inc.chance_pct[0], 25.4); check("targets", inc.included[0], 61, 0); check("participants", inc.participants[0], 63, 0)
check("moments outside the person's own speech, %", 100 - inc.moments_in_target_speech_pct[0], 13, 0)
g = grp[grp.window_s == 1].pct
check("lowest group, 1 s", g.min(), 86.6); check("highest group, 1 s", g.max(), 97.0)
for D, v, u in zip(W, [99.5, 83.4, 45.4, 26.6], [99.0, 69.0, 15.1, 0.1]):
    check(f"simulated source, {D} s", s1("exact", D).pct, v); check(f"only target left, {D} s", s1("exact", D, o="only target left").pct, u)
check("simulated, 300 s, lo", s1("exact", 300).lo, 26.2); check("simulated, 300 s, hi", s1("exact", 300).hi, 27.0)
check("a quarter wrong, 1 s", s1("quarter_wrong", 1).pct, 89.6); check("off by up to 5 s, 1 s", s1("clock_error_5s", 1).pct, 85.2)
c = [s1("rotated_full", D).pct for D in W]
check("control, lowest", min(c), 25.3); check("control, highest", max(c), 25.7)
check("shift of 1 minute, 1 s", s1("shift_60s", 1).pct, 39.9); check("shift of 10 minutes, 1 s", s1("shift_600s", 1).pct, 21.8)
for k, v in ((4, 2.4), (8, 39.7)):
    check(f"all 678 timelines, {k} moments, only target left", s1("exact", 1, k, "only target left", "all timelines").pct, v)
z = pd.read_csv(f"{sys.argv[1]}/study3.csv", dtype={"turns_kept": str}).set_index(["turns_kept", "window_s", "k"]).pct
for t, v in (("1", 76.7), ("5", 44.2), ("all", 25.7)):
    check(f"rare speakers, turns kept {t}, one moment, 300 s", z[t, 300, 1], v)
m = pd.read_csv(f"{sys.argv[1]}/study3_speakers_in_window.csv", dtype={"turns_kept": str}).set_index(["turns_kept", "speakers_in_window"])
check("rare speakers, one turn kept, nobody else in the window", m.share_of_trials_pct["1", 1], 57.1)
d = max(abs(s1("exact", D, o=q).pct - s1("exact", D, o=q, w="half-window shift").pct) for D in W for q in ("best match", "only target left"))
n += 1; ok = d < 1; bad += not ok
print(f"{'ok  ' if ok else 'DIFF'} half-window displacement changes results by less than one point: largest change {d:.2f}")
print(f"\n{n - bad} of {n} numbers agree")
sys.exit(bad > 0)
