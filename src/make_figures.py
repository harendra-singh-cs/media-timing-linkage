"""Draws Figure 1 (from results/*.csv) and Figure 2 (a diagram). Usage: python src/make_figures.py RESULTS_DIR OUT_DIR"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, Polygon

res, out = sys.argv[1:3]
have = {f.name for f in font_manager.fontManager.ttflist}
FONT = next(n for n in ("Arial", "Helvetica", "Liberation Sans", "DejaVu Sans") if n in have)
plt.rcParams.update({"font.family": FONT, "font.size": 8, "pdf.fonttype": 42})
INK, GR, LG, BL = "#1a1a1a", "#4d4d4d", "#dedede", "#1f5fae"


def save(f, n):
    f.savefig(f"{out}/{n}.png", dpi=600, facecolor="white", metadata={"Software": None})
    f.savefig(f"{out}/{n}.pdf", facecolor="white", metadata={"CreationDate": None, "Creator": None, "Producer": None})


def frame(ax, title, ylabel, xlabel):
    for y in (0, 25, 50, 75, 100):
        ax.axhline(y, color=LG, lw=.7, zorder=0)
    ax.set_ylim(-2, 108); ax.set_yticks([0, 25, 50, 75, 100]); ax.tick_params(length=0, colors=GR)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(title, loc="left", fontsize=8.5, weight="bold", color=INK, pad=6)
    ax.set_ylabel(ylabel, color=GR); ax.set_xlabel(xlabel, color=GR)


def figure1():
    a, b = pd.read_csv(f"{res}/study1.csv"), pd.read_csv(f"{res}/study2.csv")
    f, (ax, bx) = plt.subplots(1, 2, figsize=(6.36, 3.6))
    f.subplots_adjust(left=.075, right=.905, top=.93, bottom=.235, wspace=.27)
    W = [1, 10, 60, 300]
    sim = a[(a.pool == "same meeting") & (a.windows == "from start") & (a.k == 4) & (a.outcome == "best match")]
    get = lambda d: d.set_index("window_s").loc[W, ["pct", "lo", "hi"]].to_numpy()
    series = [
        ("Second recording (real), 16 meetings", get(b[(b.system == "powerset/pretrained") & (b.source == "second recording") & (b.k == 4) & (b.outcome == "best match")]),
         dict(color=BL, lw=2, marker="o", ms=5.5, zorder=5)),
        ("Simulated source, 170 meetings", get(sim[sim.condition == "exact"]),
         dict(color=GR, lw=1.2, ls=(0, (5, 2.5)), marker="D", ms=4.5, zorder=4)),
        ("Control: clock broken, 170 meetings", get(sim[sim.condition == "rotated_full"]),
         dict(color=GR, lw=1.2, marker="s", ms=5, mfc="white", mew=1.2, zorder=3)),
    ]
    frame(ax, "(a) Right participant matched, four moments", "Trials (%)", "Precision of each known moment")
    ax.axhline(25.07, color=GR, lw=.9, ls=(0, (1.5, 1.5)), zorder=1)
    for _, y, st in series:
        ax.errorbar(range(4), y[:, 0], yerr=[y[:, 0] - y[:, 1], y[:, 2] - y[:, 0]], elinewidth=1.1, capsize=2.5, **st)
    real, simu, ctl = (s[1][:, 0] for s in series)
    for x in range(4):
        dy = [(-9, -14), (-15, -11), (-20, 9), None][x]
        if dy:
            ax.annotate(f"{real[x]:.1f}", (x, real[x]), xytext=dy, textcoords="offset points", weight="bold", color=BL, ha="center", va="center")
        ax.annotate(f"{simu[x]:.1f}", (x, simu[x]), xytext=[(15, 3), (14, 6), (13, 6), (0, 25)][x], textcoords="offset points", color=GR, ha="center", va="center")
        ax.annotate(f"{ctl[x]:.1f}", (x, ctl[x]), xytext=(0, -10), textcoords="offset points", color=GR, ha="center", va="center")
    ax.annotate(f"{real[3]:.1f}", (3, real[3]), xytext=(0, 12), textcoords="offset points", weight="bold", color=BL, ha="center", va="center")
    ax.set_xlim(-.3, 3.3); ax.set_xticks(range(4), ["1 second", "10 seconds", "1 minute", "5 minutes"], color=INK)
    h = [Line2D([], [], **{k: v for k, v in st.items() if k != "zorder"}) for _, _, st in series] + [Line2D([], [], color=GR, lw=.9, ls=(0, (1.5, 1.5)))]
    f.legend(h, ["Second recording (real source), 16 meetings", "Simulated source, 170 meetings", "Control with the clock broken, 170 meetings", "Chance (25%)"],
             loc="lower left", bbox_to_anchor=(.065, -.005), ncol=2, frameon=False, fontsize=7.8, handlelength=3, labelspacing=.4, columnspacing=2.5, borderpad=.1)
    f.text(.069, .113, "Lines in (a)", weight="bold", color=INK, fontsize=7.8)

    u = a[(a.pool == "same meeting") & (a.windows == "from start") & (a.condition == "exact") & (a.outcome == "only target left")]
    frame(bx, "(b) Only the right participant left, simulated", "", "Moments known to the observer")
    K = [1, 2, 3, 4, 6, 8]
    style = {1: dict(color=BL, lw=2, marker="o", ms=5), 10: dict(color=GR, lw=1.2, ls=(0, (5, 2.5)), marker="D", ms=4),
             60: dict(color=GR, lw=1.2, ls=(0, (1.2, 2)), marker="^", ms=5), 300: dict(color=GR, lw=1.2, marker="s", ms=4.5, mfc="white", mew=1.1)}
    for D, name in zip(W, ["1 second", "10 seconds", "1 minute", "5 minutes"]):
        y = u[u.window_s == D].set_index("k").loc[K, ["pct", "lo", "hi"]].to_numpy()
        bx.errorbar(K, y[:, 0], yerr=[(y[:, 0] - y[:, 1]).clip(0), (y[:, 2] - y[:, 0]).clip(0)], elinewidth=1.1, capsize=2.5, **style[D])
        bx.annotate(name, (8, y[-1, 0]), xytext=(8, 0), textcoords="offset points", va="center", color=INK, annotation_clip=False)
        bx.annotate(f"{y[3, 0]:.1f}", (4, y[3, 0]), xytext={1: (4, -10), 10: (15, -5), 60: (0, 12), 300: (0, 8)}[D], textcoords="offset points", ha="center", va="center",
                    color=BL if D == 1 else GR, weight="bold" if D == 1 else "normal")
    bx.set_xlim(.6, 8.3); bx.set_xticks(range(1, 9), [str(k) for k in range(1, 9)], color=INK)     # linear axis
    save(f, "Singh-fig1")


def figure2():
    W, H = 458, 318                       # points
    f = plt.figure(figsize=(W / 72, H / 72)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")
    X, BW = [2, 122, 242, 362], 91
    ar = dict(arrowstyle="-|>,head_width=2.4,head_length=4.5", color=GR, lw=1, shrinkA=0, shrinkB=0, mutation_scale=1)

    def box(x, y, w, h, r=4, **k):
        ax.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r, boxstyle=f"round,pad={r},rounding_size={r}", **k))
    top = 30
    for x, t in zip(X, ["Capture", "Process", "Share", "Learn, generate"]):
        box(x, top, BW, 26, fc="white", ec=GR, lw=1); ax.text(x + BW / 2, top + 13.5, t, ha="center", va="center", weight="bold", fontsize=9.5, color=INK)
    for i in range(3):
        ax.annotate("", (X[i + 1], top + 13), (X[i] + BW, top + 13), arrowprops=ar)
    sx, lx = X[2] + BW / 2, X[3] + 22
    ax.plot([lx, lx, sx], [top, top - 11, top - 11], color=GR, lw=1); ax.annotate("", (sx, top), (sx, top - 11.5), arrowprops=ar)
    ax.text(sx - 4, top - 15, "Synthetic media return to circulation", ha="center", va="bottom", color=GR)
    l1, l2 = X[3] + 52, X[3] + 78
    ax.plot([l1, l1, l2], [top, top - 11, top - 11], color=GR, lw=1); ax.annotate("", (l2, top), (l2, top - 11.5), arrowprops=ar)
    ax.text(X[3] + BW + 1, top - 15, "or train the next model", ha="right", va="bottom", color=GR)
    rows = [
        ("What is exposed", ["Bystanders, place,\ntime, and background\nspeech", "Identity, and\ninferences drawn\nfrom the signal",
                             "Context, copies, and\nuse outside the\noriginal setting", "Traces of training\nmedia, and synthetic\nlikenesses"]),
        ("What to control", ["Record less, signal\nclearly, and process\non the device", "Derive only what\nthe purpose requires",
                             "Remove context,\nlimit access, and\nlog use", "Confirm permission,\nremove duplicates,\nand test for leakage"]),
        ("What to delete", ["The raw stream, once\nthe edited version\nexists", "Drafts, face and voice\ntemplates, and\nunused scores",
                            "Expired copies, and\naccess logs after\ntheir purpose ends", "Training copies; a\ntrained model may\nstill retain traces"])]
    y = top + 34
    for h, c in rows:
        box(2, y, 454, 55, fc="#efefef", ec="none"); ax.text(9, y + 10, h, weight="bold", color=GR, va="center")
        for x, t in zip(X, c):
            ax.text(x + 7, y + 18.5, t, va="top", color=INK, linespacing=1.15)
        y += 60
    box(2, y, 454, 19, fc="white", ec=BL, lw=1.2)
    ax.text(9, y + 10, "Shared clock", weight="bold", color=BL, va="center")
    ax.text(X[1] - 48, y + 10, "Precise times link the streams at every stage; coarsen or remove them where they are not needed", va="center", color=INK, fontsize=7.6)
    for x in X:
        ax.plot([x + BW / 2] * 2, [y - 5, y], color=BL, lw=1.2)
    y += 29
    ax.text(2, y, "Control left to the people depicted", weight="bold", color=INK, va="center")
    ax.add_patch(Polygon([(2, y + 8), (456, y + 18), (456, y + 21), (2, y + 31)], closed=True, fc="#dce8f5", ec=BL, lw=1))
    ax.text(9, y + 19.7, "Greatest before capture", va="center", color=INK); ax.text(456, y + 29.5, "Least after training", ha="right", va="center", color=INK)
    save(f, "Singh-fig2")


figure1(); figure2()
