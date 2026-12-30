"""Study 1. The observer's moments are SIMULATED: drawn at random from the target's own speech time.
Usage: python src/study1_simulated_source.py AMI_DIR OUT_DIR"""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from common import *


def setup(root):
    keys, meet, iv, length, uem = load_ami(root)
    rng = np.random.default_rng(20261229)
    obs = np.stack([draw_moments(a, (DRAWS, KMAX), rng) for a in iv])
    ci = Bootstrap(meet, rng)
    r2 = np.random.default_rng(20261230)
    Lc = length[:, None, None]
    cond = {"exact": obs}
    cond["quarter_wrong"] = np.where(r2.random(obs.shape) < 0.25, r2.random(obs.shape) * Lc, obs)
    cond["clock_error_5s"] = np.clip(obs + r2.uniform(-5, 5, obs.shape), 0, Lc - 1e-6)
    cond["rotated_10_90"] = (obs + r2.uniform(0.1, 0.9, (len(iv), DRAWS, 1)) * Lc) % Lc
    r3 = np.random.default_rng(20261231)        # revision analyses
    cond["rotated_full"] = (obs + r3.uniform(0, 1, (len(iv), DRAWS, 1)) * Lc) % Lc
    swap = np.empty_like(obs)
    for t in range(len(iv)):
        same = np.flatnonzero(meet == meet[t])
        swap[t] = obs[r3.choice(same, DRAWS), r3.integers(0, DRAWS, DRAWS)]
    cond["random_participant"] = swap
    for sh in (0, 5, 10, 30, 60, 120, 180, 300, 600):
        cond[f"shift_{sh}s"] = (obs + sh) % Lc
    return keys, meet, iv, length, uem, cond, ci


def within(args):
    root, name, D, half = args
    keys, meet, iv, length, _, cond, ci = CACHE
    off = D / 2 if half else 0.0
    occ, X = occupancy(iv, length.max(), D, off), cond[name]
    N = len(iv)
    b, u, l = np.zeros((N, len(KS))), np.zeros((N, len(KS))), np.zeros((N, len(KS)))
    for t in range(N):
        same = np.flatnonzero(meet == meet[t])
        x, y, z = match(occ[same], int(np.flatnonzero(same == t)[0]), X[t], D, offset=off)
        b[t], u[t], l[t] = x.mean(0), y.mean(0), np.median(z, 0)
    out = []
    for q, k in enumerate(KS):
        base = dict(pool="same meeting", condition=name, windows="half-window shift" if half else "from start", window_s=D, k=k)
        out.append({**base, "outcome": "best match", **row(b[:, q], ci)})
        if name == "exact":
            out.append({**base, "outcome": "only target left", **row(u[:, q], ci), "median_left": np.median(l[:, q])})
    return out


def corpus(args):
    root, D = args
    keys, meet, iv, length, _, cond, ci = CACHE
    occ, X, N = occupancy(iv, length.max(), D), cond["exact"], len(iv)
    b, u, l = np.zeros((N, len(KS))), np.zeros((N, len(KS))), np.zeros((N, len(KS)))
    for t in range(N):
        x, y, z = match(occ, t, X[t], D)
        b[t], u[t], l[t] = x.mean(0), y.mean(0), np.median(z, 0)
    out = []
    for q, k in enumerate(KS):
        base = dict(pool="all timelines", condition="exact", windows="from start", window_s=D, k=k)
        out.append({**base, "outcome": "best match", **row(b[:, q], ci)})
        out.append({**base, "outcome": "only target left", **row(u[:, q], ci), "median_left": np.median(l[:, q])})
    return out


def init(root):
    global CACHE
    CACHE = setup(root)


if __name__ == "__main__":
    root, outdir = sys.argv[1:3]
    init(root)
    keys, meet, iv, length, uem, cond, ci = CACHE
    size = np.array([(meet == m).sum() for m in meet])
    um, cnt = np.unique(meet, return_counts=True)
    print(f"{len(um)} meetings, {len(iv)} speaker timelines, {sum(uem.values())/3600:.1f} hours; "
          f"participants per meeting: { {int(n): int((cnt == n).sum()) for n in np.unique(cnt)} }; "
          f"chance within a meeting {100*(1/size).mean():.2f}%")
    jobs = [(root, c, D, False) for c in cond for D in WINDOWS] + [(root, "exact", D, True) for D in WINDOWS]
    with ProcessPoolExecutor(initializer=init, initargs=(root,)) as ex:
        c = ex.map(corpus, [(root, D) for D in WINDOWS])
        w = ex.map(within, jobs)
        rows = [r for part in list(w) + list(c) for r in part]
    df = save(rows, "study1.csv", outdir)
    print(df[(df.k == 4)].to_string(index=False))
