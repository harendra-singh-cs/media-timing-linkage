"""Study 2. The observer's moments come from a REAL second recording: the published output of an automatic
speaker diarization system run on one distant tabletop microphone in the 16 AMI test meetings.
Usage: python src/study2_second_recording.py AMI_DIR POWERSET_DIR OUT_DIR"""
import sys
import numpy as np
from common import *

FILES = ["powerset/pretrained", "powerset/adapted", "multilabel/pretrained", "multilabel/adapted", "legacy/pretrained"]
NAME = "AMI-SDM.SpeakerDiarization.Benchmark.test.rttm"
MIN_SPEECH = 10.0


def clip(a, lo, hi):
    b = np.c_[np.maximum(a[:, 0], lo), np.minimum(a[:, 1], hi)]
    return b[b[:, 1] > b[:, 0]]


def overlap(a, b):
    """Seconds during which both interval sets are active (each set is first merged)."""
    ev = []
    for s, q in ((a, 0), (b, 1)):
        last = -1.0
        for x, y in s[np.argsort(s[:, 0])]:
            x = max(x, last)
            if y > x:
                ev += [(x, q, 1), (y, q, -1)]
                last = y
    ev.sort()
    on, prev, tot = [0, 0], 0.0, 0.0
    for t, q, d in ev:
        if on[0] and on[1]:
            tot += t - prev
        on[q] += d
        prev = t
    return tot


def assign(S):
    """One-to-one assignment with the greatest total overlap (rows = system speakers, columns = participants)."""
    from itertools import permutations
    n, m = S.shape
    if n < m:
        return [(i, j) for j, i in assign(S.T)]
    # few participants (3 to 5): search exactly with dynamic programming over subsets of columns
    best = {0: (0.0, ())}
    for i in range(n):
        new = dict(best)
        for mask, (v, p) in best.items():
            for j in range(m):
                if not mask >> j & 1:
                    c = (v + S[i, j], p + ((i, j),))
                    if mask | 1 << j not in new or c[0] > new[mask | 1 << j][0]:
                        new[mask | 1 << j] = c
        best = new
    return list(best[max(best)][1])


def run(path, meet, keys, iv, uem, seed):
    sysiv = intervals(read_rttm(path))
    rng = np.random.default_rng(seed)
    targets, log = [], dict(system_speakers=0, matched=0, included=0, speech_unmatched_s=0.0, speech_s=0.0)
    for m in sorted({k[0] for k in sysiv}):
        L = uem[m]; H = L / 2
        ref = np.flatnonzero(meet == m)
        lab = [k for k in sysiv if k[0] == m]
        S = np.array([[overlap(clip(sysiv[l], 0, H), clip(iv[r], 0, H)) for r in ref] for l in lab])
        pairs = {i: j for i, j in assign(S) if S[i, j] > 0}
        log["system_speakers"] += len(lab); log["matched"] += len(pairs)
        for i, l in enumerate(lab):
            a2 = clip(sysiv[l], H, L); d = (a2[:, 1] - a2[:, 0]).sum(); log["speech_s"] += d
            if i in pairs and d >= MIN_SPEECH and len(clip(iv[ref[pairs[i]]], H, L)):
                targets.append((m, ref, pairs[i], a2, clip(iv[ref[pairs[i]]], H, L), H, L))
            else:
                log["speech_unmatched_s"] += d
    log["included"] = len(targets)
    log["participants"] = int(np.isin(meet, [k[0] for k in sysiv]).sum())
    M = np.array([t[0] for t in targets])
    ci = Bootstrap(M, rng)
    obs = {"second recording": np.stack([draw_moments(t[3], (DRAWS, KMAX), rng) for t in targets]),
           "simulated, same speakers and time": np.stack([draw_moments(t[4], (DRAWS, KMAX), rng) for t in targets])}
    H = np.array([t[5] for t in targets])[:, None, None]
    x = obs["second recording"]
    obs["second recording, clock rotated"] = H + (x - H + rng.uniform(0, 1, (len(targets), DRAWS, 1)) * H) % H
    longest = max(t[6] for t in targets)
    rows, per = [], {}
    for name, X in obs.items():
        for D in WINDOWS:
            occ = occupancy(iv, max(longest, max(a[:, 1].max() for a in iv)), D)
            b, u = np.zeros((len(targets), len(KS))), np.zeros((len(targets), len(KS)))
            wrong = np.zeros((len(targets), len(KS)))
            for t, (m, ref, own, *_ ) in enumerate(targets):
                p, q, left = match(occ[ref], own, X[t], D)
                b[t], u[t] = p.mean(0), q.mean(0)
                wrong[t] = ((left == 1) & ~q).mean(0)
            per[name, D] = b
            for q, k in enumerate(KS):
                rows.append(dict(source=name, window_s=D, k=k, outcome="best match", **row(b[:, q], ci)))
                rows.append(dict(source=name, window_s=D, k=k, outcome="only target left", **row(u[:, q], ci)))
                rows.append(dict(source=name, window_s=D, k=k, outcome="only a wrong person left", **row(wrong[:, q], ci)))
    size = np.array([len(t[1]) for t in targets])
    log["chance_pct"] = 100 * (1 / size).mean()
    log["moments_in_target_speech_pct"] = 100 * np.mean([
        (((a[:, 0][:, None] <= X.ravel()) & (X.ravel() < a[:, 1][:, None])).any(0)).mean()
        for a, X in zip([t[4] for t in targets], obs["second recording"])])
    grp = []
    for D in WINDOWS:
        b = per["second recording", D][:, KS.index(4)]
        for g in sorted({m[:-1] for m in M}):
            s = np.array([m[:-1] == g for m in M])
            grp.append(dict(group=g, window_s=D, k=4, speakers=int(s.sum()), pct=100 * b[s].mean()))
    return rows, log, grp


if __name__ == "__main__":
    ami, pw, outdir = sys.argv[1:4]
    keys, meet, iv, length, uem = load_ami(ami)
    allrows, logs = [], []
    for n, f in enumerate(FILES):
        rows, log, grp = run(f"{pw}/rttm/{f}/{NAME}", meet, keys, iv, uem, 20270101 + n)
        allrows += [dict(system=f, **r) for r in rows]
        logs.append(dict(system=f, **log))
        if n == 0:
            save(grp, "study2_groups.csv", outdir); print(pd.DataFrame(grp).round(1).to_string(index=False))
    df = save(allrows, "study2.csv", outdir)
    print(save(logs, "study2_inclusion.csv", outdir).to_string(index=False))
    print(df[(df.k == 4) & (df.outcome == "best match")].to_string(index=False))
