"""Shared pieces of the timing-linkage study: data loading, matching, intervals."""
import glob, os
import numpy as np
import pandas as pd

WINDOWS = [1, 10, 60, 300]          # precision of a known moment, seconds
KS = [1, 2, 3, 4, 6, 8]             # moments known to the observer (nested prefixes)
DRAWS, KMAX, BOOT = 200, 8, 2000
COLS = ["type", "meeting", "ch", "start", "dur", "a", "b", "spk", "c", "d"]


def read_rttm(path):
    return pd.read_csv(path, sep=r"\s+", header=None, names=COLS, keep_default_na=False)


def intervals(seg):
    """{(meeting, speaker): array of [start, end] rows sorted by start}, keys sorted."""
    out = {}
    for key, d in seg.groupby(["meeting", "spk"], sort=True):
        a = np.c_[d.start, d.start + d.dur]
        out[key] = a[np.argsort(a[:, 0])]
    return out


def load_ami(root):
    seg = pd.concat([read_rttm(f"{root}/only_words/rttms/{s}.rttm") for s in ("train", "dev", "test")])
    uem = {}
    for f in sorted(glob.glob(f"{root}/uems/*/*.uem")):
        with open(f) as fh:
            for line in fh:
                p = line.split()
                if p:
                    uem[p[0]] = float(p[3])
    iv = intervals(seg)
    keys = list(iv)
    meet = np.array([k[0] for k in keys])
    iv = [iv[k] for k in keys]
    length = np.array([max(uem[m], a[:, 1].max()) for m, a in zip(meet, iv)])
    return keys, meet, iv, length, uem


def occupancy(iv, longest, D, offset=0.0):
    """Rows = timelines, columns = fixed, non-overlapping windows of D seconds counted from the start
    of the recording (or displaced by `offset`). True where the person speaks at any time in the window."""
    M = np.zeros((len(iv), int(np.ceil((longest + 10 + offset) / D)) + 1), bool)
    for i, a in enumerate(iv):
        lo = ((a[:, 0] + offset) // D).astype(int)
        hi = ((np.nextafter(a[:, 1], 0) + offset) // D).astype(int)
        for x, y in zip(lo, hi):
            M[i, x:y + 1] = True
    return M


def draw_moments(a, size, rng):
    """Random instants, uniform over the total time covered by the intervals `a`."""
    dur = a[:, 1] - a[:, 0]
    c = np.cumsum(dur)
    r = rng.random(size) * c[-1]
    j = np.minimum(np.searchsorted(c, r, side="right"), len(c) - 1)
    return a[j, 0] + (r - (c[j] - dur[j]))


def match(occ, own, times, D, ks=KS, offset=0.0):
    """Score every candidate row of `occ` against the observed moments of one target.

    score(candidate) = number of observed moments whose window contains speech by that candidate.
    best    : 1/m if the target is among the m candidates with the highest score, else 0 (ties split evenly;
              if nobody matches any moment, all candidates tie at zero).
    unique  : 1 if exactly one candidate has speech in every observed window (the target, for exact moments).
    left    : number of candidates with speech in every observed window.
    Each is returned per draw and per k, shape (draws, len(ks)).
    """
    w = np.clip(((times + offset) // D).astype(int), 0, occ.shape[1] - 1)
    s = np.cumsum(occ[:, w], axis=2, dtype=np.int16)[:, :, np.array(ks) - 1]
    top = s == s.max(0)
    best = top[own] / top.sum(0)
    full = s == np.array(ks)
    left = full.sum(0)
    return best, (left == 1) & full[own], left


class Bootstrap:
    """95% percentile interval for a mean over timelines, resampling whole meetings."""
    def __init__(self, meet, rng, n=BOOT):
        um = np.unique(meet)
        self.mi = np.searchsorted(um, meet)
        self.B = np.stack([np.bincount(rng.integers(0, len(um), len(um)), minlength=len(um)) for _ in range(n)])
        self.den = self.B @ np.bincount(self.mi)

    def __call__(self, x):
        v = (self.B @ np.bincount(self.mi, weights=x)) / self.den
        return np.percentile(v, [2.5, 97.5])


def row(x, ci):
    lo, hi = ci(x)
    return dict(pct=100 * x.mean(), lo=100 * lo, hi=100 * hi)


def save(rows, name, outdir):
    df = pd.DataFrame(rows).round(3)
    df.to_csv(os.path.join(outdir, name), index=False)
    return df
