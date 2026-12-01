"""Charts for study guides, drawn in the app palette. Spec: (title, kind, xs, series, caption, xlabel, ylabel)
kind: line | bar | payoff.  series: [[name, ys], ...]. Used by the PDF (PNG) and mirrored by nismguide.js (SVG)."""
import os, hashlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = "/tmp/nism_charts"; os.makedirs(OUT, exist_ok=True)
for f in ("figtree-R.ttf", "figtree-B.ttf", "bricolage-XB.ttf"):
    try: fm.fontManager.addfont(os.path.join(HERE, "fonts", f))
    except Exception: pass
FAM = fm.FontProperties(fname=os.path.join(HERE, "fonts", "figtree-R.ttf")).get_name()
BF = fm.FontProperties(fname=os.path.join(HERE, "fonts", "figtree-B.ttf")).get_name()
INK, GOLD, GOLDD, BLUE, OK, BAD, LINE, CREAM, MUTE = "#3B3224", "#F6B800", "#C98F00", "#3D6A9E", "#1FA45B", "#E5484D", "#E6DFCE", "#FFFFFF", "#7A6F5E"
COLS = [BLUE, GOLD, OK, BAD, "#8A5CC9"]
def render(spec):
    title, kind, xs, series, cap, xl, yl = (list(spec) + [""] * 7)[:7]
    key = hashlib.md5(repr(spec).encode()).hexdigest()[:12]; path = f"{OUT}/{key}.png"
    if os.path.exists(path): return path
    plt.rcParams["font.family"] = FAM
    fig, ax = plt.subplots(figsize=(7.4, 3.3), dpi=200); fig.patch.set_facecolor(CREAM); ax.set_facecolor(CREAM)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    for s in ("left", "bottom"): ax.spines[s].set_color(INK); ax.spines[s].set_linewidth(1.3)
    ax.tick_params(colors=INK, labelsize=8.5); ax.grid(axis="y", color=LINE, lw=.8); ax.set_axisbelow(True)
    if kind == "bar":
        n = len(series); w = .8 / n; xi = range(len(xs))
        for i, (nm, ys) in enumerate(series):
            b = ax.bar([x + i * w - .4 + w / 2 for x in xi], ys, w * .92, color=COLS[i % 5], edgecolor=INK, linewidth=1.2, label=nm)
            for r, y in zip(b, ys): ax.text(r.get_x() + r.get_width() / 2, y, f"{y:g}", ha="center", va="bottom", fontsize=8, color=INK, fontfamily=BF)
        ax.set_xticks(list(xi)); ax.set_xticklabels(xs)
    else:
        for i, (nm, ys) in enumerate(series): ax.plot(xs, ys, color=COLS[i % 5], lw=3, solid_capstyle="round", label=nm)
        if kind == "payoff":
            ax.axhline(0, color=INK, lw=1.4)
            for i, (nm, ys) in enumerate(series):
                ax.fill_between(xs, ys, 0, where=[y > 0 for y in ys], color=OK, alpha=.16, interpolate=True); ax.fill_between(xs, ys, 0, where=[y < 0 for y in ys], color=BAD, alpha=.16, interpolate=True)
    if xl: ax.set_xlabel(xl, color=MUTE, fontsize=9)
    if yl: ax.set_ylabel(yl, color=MUTE, fontsize=9)
    ax.set_title(title, loc="left", fontsize=12, color=INK, fontfamily=BF, pad=10)
    if len(series) > 1: ax.legend(frameon=False, fontsize=8.5, loc="best")
    fig.tight_layout(); fig.savefig(path, facecolor=CREAM); plt.close(fig); return path
