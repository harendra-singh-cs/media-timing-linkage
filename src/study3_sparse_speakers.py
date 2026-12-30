"""Study 3. A SIMULATED sparse release: each participant keeps only n speaking turns.
Does a coarse clock still protect people who speak rarely? See protocol/sparse_protocol.md
Usage: python src/study3_sparse_speakers.py AMI_DIR OUT_DIR"""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
from common import *

TURNS, KNOWN, GAP, SEED = [1, 2, 3, 5, 10, 20, None], [1, 4], 2.0, 20261232


def turns(a):
    """Join speech separated by pauses shorter than GAP seconds."""
    out = [list(a[0])]
    for s, e in a[1:]:
        if s - out[-1][1] < GAP:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return np.array(out)


def meeting(args):
    """Mean over trials for every target of one meeting: [target, n, window, known] and counts by m."""
    idx, tl = args
    rng = np.random.default_rng([SEED, idx])
    P = len(tl)
    acc = np.zeros((P, len(TURNS), len(WINDOWS), len(KNOWN)))
    by_m = np.zeros((len(TURNS), P + 1, 2))
    for q, n in enumerate(TURNS):
        for _ in range(DRAWS):
            kept = [t if n is None or len(t) <= n else t[rng.choice(len(t), n, replace=False)] for t in tl]
            for own in range(P):
                x = draw_moments(kept[own], max(KNOWN), rng)
                for w, D in enumerate(WINDOWS):
                    lo = np.floor(x / D) * D
                    hit = np.stack([((t[:, 0][:, None] < lo + D) & (t[:, 1][:, None] > lo)).any(0) for t in kept])
                    hit[own] = True
                    for v, k in enumerate(KNOWN):
                        s = hit[:, :k].sum(1)
                        top = s == s.max()
                        acc[own, q, w, v] += top[own] / top.sum()
                        if D == 300 and k == 1:
                            by_m[q, top.sum()] += (1, top[own] / top.sum())
    return acc / DRAWS, by_m


if __name__ == "__main__":
    root, outdir = sys.argv[1:3]
    keys, meet, iv, *_ = load_ami(root)
    tl = [turns(a) for a in iv]
    um = np.unique(meet)
    with ProcessPoolExecutor() as ex:
        parts = list(ex.map(meeting, [(i, [tl[j] for j in np.flatnonzero(meet == m)]) for i, m in enumerate(um)]))
    acc = np.concatenate([p[0] for p in parts])          # meetings are sorted, as are the timelines
    ci = Bootstrap(np.sort(meet), np.random.default_rng(SEED))
    print(f"turns per participant: median {np.median([len(t) for t in tl]):.0f}, lowest {min(len(t) for t in tl)}")
    rows = [dict(turns_kept="all" if n is None else n, window_s=D, k=k, outcome="best match", **row(acc[:, q, w, v], ci))
            for q, n in enumerate(TURNS) for w, D in enumerate(WINDOWS) for v, k in enumerate(KNOWN)]
    df = save(rows, "study3.csv", outdir)
    print(df.to_string(index=False))
    m = np.zeros((len(TURNS), 6, 2))
    for p in parts:
        m[:, :p[1].shape[1]] += p[1]
    save([dict(turns_kept="all" if n is None else n, speakers_in_window=j, share_of_trials_pct=100 * m[q, j, 0] / m[q, :, 0].sum(),
               pct=100 * m[q, j, 1] / m[q, j, 0]) for q, n in enumerate(TURNS) for j in range(1, 6) if m[q, j, 0]],
         "study3_speakers_in_window.csv", outdir)
