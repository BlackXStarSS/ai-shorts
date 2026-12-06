"""
patterns.py - teaching diagrams for the long lessons, drawn from a few key points.

Two scene kinds use this file (see make_long.py):

kind="pattern"  - a price chart described by WAYPOINTS instead of a fixed setup, so any chart pattern
                  can be taught: double tops, head and shoulders, triangles, gaps, pullbacks, trends...
                  Every run adds a little random noise between the waypoints, so no two videos look the
                  same, but every waypoint (the tops, bottoms and breaks the narration talks about) is
                  hit exactly. A peak waypoint becomes that candle's HIGH, a trough becomes its LOW.

  path    [[x, y], ...]   x = candle number (0, 1, 2 ...), y = price level, roughly 0..1.
                          [x, y, "gap"] makes candle x open with a gap (x = previous point's x + 1).
  dir     "bull" (default) or "bear": bear flips the whole picture upside down. Any label can be a
          pair [bull_text, bear_text].
  style   "candles" (default) | "line" | "bars" | "heikin" | "renko" | "pf"   (a seg may override)
  volume  True = volume bars under the price.   vol: [[x, multiplier], ...] = volume spikes.
  noise   wiggle between waypoints (default 0.035).   brick / box: renko brick / P&F box size.
  marks   drawings, each shown when the segment's phase >= its "phase" (and < "until" if given):
            hline   y, label, color, dashed, x0, x1
            zone    y0, y1, x0, x1, label, color
            seg     x0, y0, x1, y1, color, label            (trendlines, necklines)
            point   at, where ("high"|"low"), label, circle  (sits on that candle's real high/low)
            arrow   at, where, text, dx, dy, color
            text    x, y, text, color, size
            measure x, y0, y1, label                         (measured-move bracket)
          colors: level, entry, stop, target, accent, muted, text, up, down
  panel   optional list of step names on the right side (then the chart is narrower)
  segs    [{say, upto (candles shown by the END of this line), phase, style, agg (merge N candles
            into one = a higher timeframe), label (top-left text), step (panel step)}]

kind="anatomy"  - a few BIG candles (or OHLC bars) with labelled parts, for "how to read a candle".
  candles [{o, h, l, c, name, style ("candle"|"bar")}]  values 0..1
  segs    [{say, upto (candles shown), tags: ["high", "1:body", ...]}]
          parts: open, close, high, low, body, upper wick, lower wick, range. "1:body" = 2nd candle.

Every chart is an illustrative example drawn from made-up data, never a real market.
"""
import json
import re

import numpy as np
from matplotlib.patches import Rectangle, FancyBboxPatch

import make_short as ms

BG, GRID, TEXT, MUTED, ACCENT = ms.BG, ms.GRID, ms.TEXT, ms.MUTED, ms.ACCENT
UP, DN = ms.UP, ms.DN
COLORS = dict(level=ms.LEVEL, entry=ms.ENTRY_C, stop=ms.STOP_C, target=ms.TARGET_C, accent=ms.ACCENT,
              muted=ms.MUTED, text=ms.TEXT, up=ms.UP, down=ms.DN)
STYLES = ("candles", "line", "bars", "heikin", "renko", "pf")
MARKS = ("hline", "zone", "seg", "point", "arrow", "text", "measure")
PARTS = ("open", "close", "high", "low", "body", "upper wick", "lower wick", "range")


def col(c, default="level"):
    c = c or default
    return COLORS.get(c, c)


def pick(t, bull):
    if t is None or isinstance(t, str):
        return t
    return t[0] if bull else t[1]


def _points(path):
    out = []
    for p in path:
        out.append((int(p[0]), float(p[1]), len(p) > 2 and str(p[2]) == "gap"))
    return out


# ------------------------------------------------------------------ checks (used by the lesson kit)
def check_scene(scene):
    """Problems in a pattern scene (empty list = OK)."""
    bad = []
    try:
        pts = _points(scene["path"])
    except Exception as e:                       # noqa: BLE001
        return ["path is not a list of [x, y] points: " + str(e)]
    xs = [p[0] for p in pts]
    if len(pts) < 2:
        bad.append("path needs at least 2 points")
    if xs and xs[0] != 0:
        bad.append("path must start at x = 0")
    if any(b <= a for a, b in zip(xs, xs[1:])):
        bad.append("path x values must go up")
    for (xa, _, _), (xb, _, g) in zip(pts, pts[1:]):
        if g and xb != xa + 1:
            bad.append("gap point at x=%d must be right after the previous point" % xb)
    n = (xs[-1] + 1) if xs else 0
    if n > 70:
        bad.append("more than 70 candles - too many to read on screen")
    if scene.get("style", "candles") not in STYLES:
        bad.append("unknown style " + str(scene.get("style")))
    for i, sg in enumerate(scene.get("segs", [])):
        u = sg.get("upto")
        if u is not None and not 0 <= int(u) <= n:
            bad.append("seg %d: upto %s is outside 0..%d" % (i, u, n))
        if sg.get("style", "candles") not in STYLES:
            bad.append("seg %d: unknown style %s" % (i, sg.get("style")))
        if int(sg.get("agg", 1)) < 1:
            bad.append("seg %d: agg must be 1 or more" % i)
    for j, m in enumerate(scene.get("marks", [])):
        if m.get("kind") not in MARKS:
            bad.append("mark %d: unknown kind %s" % (j, m.get("kind")))
            continue
        if "at" in m and not 0 <= int(m["at"]) < n:
            bad.append("mark %d: at=%s is outside the candles 0..%d" % (j, m["at"], n - 1))
        need = dict(hline=["y"], zone=["y0", "y1"], seg=["x0", "y0", "x1", "y1"], point=["at"],
                    arrow=["at", "text"], text=["x", "y", "text"], measure=["x", "y0", "y1"])[m["kind"]]
        for k in need:
            if k not in m:
                bad.append("mark %d (%s): missing %s" % (j, m["kind"], k))
    return bad


def check_anatomy(scene):
    bad = []
    cs = scene.get("candles", [])
    if not 1 <= len(cs) <= 5:
        bad.append("anatomy needs 1 to 5 candles")
    for i, c in enumerate(cs):
        o, h, l, cl = (float(c[k]) for k in ("o", "h", "l", "c"))
        if not (h >= max(o, cl) and l <= min(o, cl)):
            bad.append("candle %d: high must be >= open/close and low <= open/close" % i)
    for i, sg in enumerate(scene.get("segs", [])):
        if not 0 <= int(sg.get("upto", 1)) <= len(cs):
            bad.append("seg %d: upto outside 0..%d" % (i, len(cs)))
        for t in sg.get("tags", []):
            idx, part = _tag(t)
            if part not in PARTS or idx >= len(cs):
                bad.append("seg %d: bad tag %s" % (i, t))
    return bad


# ------------------------------------------------------------------ build the data
def build(scene, seed):
    r = np.random.default_rng(seed)
    bull = scene.get("dir", "bull") == "bull"
    pts = _points(scene["path"])
    if not bull:
        pts = [(x, 1.0 - y, g) for x, y, g in pts]
    n = pts[-1][0] + 1
    noise = float(scene.get("noise", 0.035))
    ys = {x: y for x, y, _ in pts}
    gaps = {x for x, _, g in pts if g}
    xs = [p[0] for p in pts]

    close = np.zeros(n)
    lo_b, hi_b = np.full(n, np.inf), np.full(n, -np.inf)
    close[0] = pts[0][1]
    for (x0, y0, _), (x1, y1, _) in zip(pts, pts[1:]):
        a, b = min(y0, y1), max(y0, y1)
        for x in range(x0, x1 + 1):
            t = (x - x0) / (x1 - x0)
            if x > x0:
                close[x] = y0 + (y1 - y0) * t
            lo_b[x], hi_b[x] = min(lo_b[x], a), max(hi_b[x], b)
    kind = {}
    for i, (x, y, _) in enumerate(pts):
        nb = [pts[j][1] for j in (i - 1, i + 1) if 0 <= j < len(pts)]
        if len(nb) == 2 and y > max(nb):
            kind[x] = "peak"
        elif len(nb) == 2 and y < min(nb):
            kind[x] = "trough"
    for x in range(n):
        if x in ys:
            if kind.get(x) == "peak":
                close[x] = ys[x] - r.uniform(0.012, 0.045)
            elif kind.get(x) == "trough":
                close[x] = ys[x] + r.uniform(0.012, 0.045)
        else:
            close[x] = np.clip(close[x] + r.uniform(-noise, noise), lo_b[x] + 0.004, hi_b[x] - 0.004)
    run_ = scene.get("_run")                            # the final run into the target (see shorten_runs):
    if run_ and 0 <= run_[0] < run_[1] < n:             # trade-colour candles, plus 1-2 small ones against it
        xa, xb = int(run_[0]), int(run_[1])
        sg = 1.0 if close[xb] > close[xa] else -1.0
        mix = {int(x) for x in scene.get("_mix", []) if xa < int(x) < xb}
        if (xa + 1) in mix:                             # room for a small candle the other way right away
            close[xa] = close[xa] + sg * 0.02
        ya_ = ys.get(xa, lo_b[xa] if sg > 0 else hi_b[xa])          # the run's start and end levels
        yb_ = ys.get(xb, close[xb])
        band_lo, band_hi = min(ya_, yb_) + 0.004, max(ya_, yb_) - 0.004
        for x in range(xa + 1, xb):
            if x in ys:
                continue
            lo, hi = lo_b[x] + 0.004, hi_b[x] - 0.004
            if x in mix:                                 # a pullback candle may use the whole run's range,
                lo, hi = min(lo, band_lo), max(hi, band_hi)   # never past where the run started
                lo, hi = max(lo, band_lo), min(hi, band_hi)
            left = xb - x + 1
            step = (close[xb] - close[x - 1]) / left
            if x in mix:
                c = close[x - 1] - sg * max(0.008, abs(step) * r.uniform(0.25, 0.45))
            else:
                c = close[x - 1] + step * r.uniform(0.8, 1.2)
                if sg * (c - close[x - 1]) < 0.006:
                    c = close[x - 1] + sg * max(0.006, abs(step))
            close[x] = float(np.clip(c, lo, hi))
        if sg * (close[xb] - close[xb - 1]) < 0.006:                            # the last candle = trade colour
            if (xb - 1) not in ys:
                close[xb - 1] = float(np.clip(close[xb] - sg * 0.02, lo_b[xb - 1] + 0.004, hi_b[xb - 1] - 0.004))
            else:
                c = close[xb - 1] + sg * 0.01
                if kind.get(xb) == "trough":
                    c = max(c, ys[xb] + 0.002)
                elif kind.get(xb) == "peak":
                    c = min(c, ys[xb] - 0.002)
                close[xb] = c
    opn = np.empty(n)
    opn[0] = close[0] - r.uniform(-0.03, 0.03)
    for x in range(1, n):
        if x in gaps:
            move = ys[x] - close[x - 1]
            opn[x] = ys[x] - np.sign(move) * r.uniform(0.0, 0.02)
        else:
            opn[x] = close[x - 1]
    high = np.maximum(opn, close) + r.uniform(0.004, 0.035, n)
    low = np.minimum(opn, close) - r.uniform(0.004, 0.035, n)
    for x in range(n):
        if kind.get(x) == "peak":
            high[x] = ys[x]
        elif kind.get(x) == "trough":
            low[x] = ys[x]
        lo = lo_b[x] if np.isfinite(lo_b[x]) else -9
        hi = hi_b[x] if np.isfinite(hi_b[x]) else 9
        if x in gaps:                                   # a gap candle only spans its own leg
            lo, hi = min(opn[x], close[x]) - 0.03, max(opn[x], close[x]) + 0.03
        high[x] = min(high[x], hi) if kind.get(x) != "peak" else high[x]
        low[x] = max(low[x], lo) if kind.get(x) != "trough" else low[x]
        high[x] = max(high[x], opn[x], close[x])
        low[x] = min(low[x], opn[x], close[x])
    for x in sorted(gaps):                              # keep a visible empty space for gaps
        if close[x] > close[x - 1]:
            low[x] = max(low[x], high[x - 1] + 0.012)
            opn[x] = max(opn[x], low[x]); close[x] = max(close[x], low[x])
        else:
            high[x] = min(high[x], low[x - 1] - 0.012)
            opn[x] = min(opn[x], high[x]); close[x] = min(close[x], high[x])
        high[x] = max(high[x], opn[x], close[x]); low[x] = min(low[x], opn[x], close[x])
    C = np.column_stack([opn, high, low, close])

    vol = 0.35 + 2.2 * np.abs(close - opn) / max(1e-6, np.mean(np.abs(close - opn))) * 0.3 + r.uniform(0, 0.5, n)
    for x, mult in scene.get("vol", []):
        if 0 <= int(x) < n:
            vol[int(x)] *= float(mult)
    vol = vol / vol.max()

    mark_ys = []
    for m in scene.get("marks", []):
        for k in ("y", "y0", "y1"):
            if k in m:
                mark_ys.append(float(m[k]) if bull else 1.0 - float(m[k]))
    lo_all = min(float(low.min()), min(mark_ys, default=9))
    hi_all = max(float(high.max()), max(mark_ys, default=-9))
    rng_ = max(0.2, hi_all - lo_all)
    P = dict(C=C, n=n, bull=bull, vol=vol, volume=bool(scene.get("volume")), xs=xs,
             ylo=lo_all - 0.12 * rng_, yhi=hi_all + 0.18 * rng_,
             brick=float(scene.get("brick", 0.06)), box=float(scene.get("box", 0.06)))
    P["renko"] = _renko(close, P["brick"])
    P["pf"] = _pf(close, P["box"])
    return P


def _heikin(C):
    o, h, l, c = C[:, 0], C[:, 1], C[:, 2], C[:, 3]
    hc = (o + h + l + c) / 4
    ho = np.empty_like(hc)
    ho[0] = (o[0] + c[0]) / 2
    for i in range(1, len(hc)):
        ho[i] = (ho[i - 1] + hc[i - 1]) / 2
    return np.column_stack([ho, np.maximum.reduce([h, ho, hc]), np.minimum.reduce([l, ho, hc]), hc])


def _renko(close, b):
    """Classic renko: a new brick needs a full brick move; a reversal needs two."""
    base = round(close[0] / b) * b
    top = bot = base
    bricks = []                                         # (low, high, up?, source candle)
    for x, c in enumerate(close):
        while c >= top + b:
            bricks.append((top, top + b, True, x)); bot, top = top, top + b
        while c <= bot - b:
            bricks.append((bot - b, bot, False, x)); top, bot = bot, bot - b
    return bricks


def _pf(close, box, rev=3):
    """Point and figure columns from closes: list of (up?, [levels], source candle of each box)."""
    cols, cur = [], None
    lvl = np.floor(close[0] / box) * box
    for x, c in enumerate(close):
        if cur is None:
            if c >= lvl + box:
                cur = [True, [lvl + box], [x]]
            elif c <= lvl - box:
                cur = [False, [lvl - box], [x]]
            if cur:
                cols.append(cur)
            continue
        up, levels, src = cur
        last = levels[-1]
        if up:
            while c >= last + box:
                last += box; levels.append(last); src.append(x)
            if c <= last - rev * box:
                cur = [False, [], []]
                v = last - box
                while v >= c - 1e-9:
                    cur[1].append(v); cur[2].append(x); v -= box
                cols.append(cur)
        else:
            while c <= last - box:
                last -= box; levels.append(last); src.append(x)
            if c >= last + rev * box:
                cur = [True, [], []]
                v = last + box
                while v <= c + 1e-9:
                    cur[1].append(v); cur[2].append(x); v += box
                cols.append(cur)
    return cols


# ------------------------------------------------------------------ draw
def _axes(ax, xlim, ylim):
    ax.cla()
    ax.set_facecolor(BG)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
    ax.grid(True, color=GRID, lw=1.2)
    ax.set_axisbelow(True)
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)


def _candles(ax, C, xpos, width, upc=UP, dnc=DN, s=1.0):
    if len(C) == 0:
        return
    o, h, l, c = C[:, 0], C[:, 1], C[:, 2], C[:, 3]
    colr = np.where(c >= o, upc, dnc)
    ax.vlines(xpos, l, h, colors=colr, lw=3, zorder=3)
    ax.bar(xpos, np.maximum(np.abs(c - o), 0.006 * s), bottom=np.minimum(o, c), width=width, color=colr, zorder=4)


def _agg(C, k, n):
    rows, pos = [], []
    for i in range(0, k, n):
        g = C[i:min(i + n, k)]
        rows.append([g[0, 0], g[:, 1].max(), g[:, 2].min(), g[-1, 3]])
        pos.append(i + (min(n, k - i) - 1) / 2)
    return np.array(rows).reshape(-1, 4), np.array(pos)


def draw(ax, P, k, phase, style="candles", agg=1, label=None, scene=None):
    """Draw the first k candles of a pattern in the chosen style, plus the marks up to `phase`."""
    C, n, bull = P["C"], P["n"], P["bull"]
    k = int(max(0, min(n, k)))
    ylo, yhi = P["ylo"], P["yhi"]
    span = yhi - ylo
    vlo = ylo - 0.32 * span if P["volume"] else ylo
    if style == "renko":
        nx = max(8, len(P["renko"]))
        xlim = (-1, nx + 5)
    elif style == "pf":
        nx = max(6, len(P["pf"]))
        xlim = (-1, nx + 5)
    else:
        xlim = (-1, n + 6)
    _axes(ax, xlim, (vlo, yhi))
    right = xlim[1] - 0.2
    marks = [m for m in (scene or {}).get("marks", []) if m.get("phase", 1) <= phase < m.get("until", 99)]
    bar_marks = style not in ("renko", "pf")

    def Y(v):
        return float(v) if bull else 1.0 - float(v)

    for m in marks:                                     # background layers
        if m["kind"] == "zone":
            y0, y1 = sorted((Y(m["y0"]), Y(m["y1"])))
            x0, x1 = float(m.get("x0", -0.6)), float(m.get("x1", right))
            c = col(m.get("color"), "level")
            ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=_rgba(c, 0.13), ec=c, lw=2.2, zorder=1))
            if m.get("label"):
                ax.text(x0 + 0.2, y1 + 0.025 * span, pick(m["label"], bull), color=c, fontsize=23,
                        fontweight="bold", va="bottom", zorder=8)

    if style == "line":
        if k > 1:
            ax.plot(np.arange(k), C[:k, 3], color=ms.TARGET_C, lw=4.5, zorder=4, solid_capstyle="round")
        elif k == 1:
            ax.scatter([0], [C[0, 3]], color=ms.TARGET_C, s=40, zorder=4)
    elif style == "bars":
        if k:
            x = np.arange(k)
            colr = np.where(C[:k, 3] >= C[:k, 0], UP, DN)
            ax.vlines(x, C[:k, 2], C[:k, 1], colors=colr, lw=3.5, zorder=4)
            ax.hlines(C[:k, 0], x - 0.33, x, colors=colr, lw=3.5, zorder=4)
            ax.hlines(C[:k, 3], x, x + 0.33, colors=colr, lw=3.5, zorder=4)
    elif style == "heikin":
        H = _heikin(C)[:k]
        _candles(ax, H, np.arange(len(H)), 0.66, s=span)
    elif style == "renko":
        for i, (lo, hi, up, src) in enumerate(P["renko"]):
            if src < k:
                c = UP if up else DN
                ax.add_patch(Rectangle((i - 0.45, lo), 0.9, hi - lo, fc=c, ec=BG, lw=2, zorder=4))
    elif style == "pf":
        for i, (up, levels, src) in enumerate(P["pf"]):
            for v, s_ in zip(levels, src):
                if s_ < k:
                    ax.text(i, v, "X" if up else "O", color=UP if up else DN, fontsize=24, fontweight="bold",
                            ha="center", va="center", zorder=4)
    else:                                               # candles, optionally merged (higher timeframe)
        if agg > 1:
            A, pos = _agg(C, k, int(agg)) if k else (np.zeros((0, 4)), np.zeros(0))
            _candles(ax, A, pos, 0.66 * int(agg) * 0.85, s=span)
        else:
            _candles(ax, C[:k], np.arange(k), 0.66, s=span)

    if P["volume"] and k and bar_marks:
        x = np.arange(k)
        colr = np.where(C[:k, 3] >= C[:k, 0], UP, DN)
        h = P["vol"][:k] * 0.24 * span
        ax.bar(x, h, bottom=vlo + 0.02 * span, width=0.66, color=colr, alpha=0.75, zorder=3)
        ax.text(-0.6, vlo + 0.29 * span, "VOLUME", color=MUTED, fontsize=19, fontweight="bold", zorder=8)

    pending = []
    for m in marks:
        kd = m["kind"]
        c = col(m.get("color"), "level" if kd in ("hline", "seg") else "accent")
        if kd == "hline":
            y = Y(m["y"])
            ax.hlines(y, float(m.get("x0", -0.6)), float(m.get("x1", right)), colors=c, lw=3,
                      linestyles="--" if m.get("dashed") else "-", zorder=5)
            if m.get("label"):
                pending.append((y, pick(m["label"], bull), c))
        elif kd == "seg":
            ax.plot([float(m["x0"]), float(m["x1"])], [Y(m["y0"]), Y(m["y1"])], color=c, lw=3.5, zorder=5,
                    solid_capstyle="round", linestyle="--" if m.get("dashed") else "-")
            if m.get("label"):
                ax.text(float(m["x1"]) + 0.3, Y(m["y1"]), pick(m["label"], bull), color=c, fontsize=22,
                        fontweight="bold", va="center", zorder=8)
        elif kd == "text":
            ax.text(float(m["x"]), Y(m["y"]), pick(m["text"], bull), color=c if m.get("color") else TEXT,
                    fontsize=m.get("size", 24), fontweight="bold", ha=m.get("ha", "center"), va="center", zorder=9)
        elif kd == "measure":
            x, y0, y1 = float(m["x"]), Y(m["y0"]), Y(m["y1"])
            ax.annotate("", xy=(x, y1), xytext=(x, y0), zorder=7,
                        arrowprops=dict(arrowstyle="<|-|>", color=c, lw=3, mutation_scale=26))
            if m.get("label"):
                ax.text(x + 0.4, (y0 + y1) / 2, pick(m["label"], bull), color=c, fontsize=22, fontweight="bold",
                        va="center", zorder=8, bbox=dict(boxstyle="round,pad=0.2", fc=BG, ec="none", alpha=0.85))
        elif kd in ("point", "arrow") and bar_marks:
            at = int(m["at"])
            where = m.get("where", "high")
            if not bull:
                where = {"high": "low", "low": "high"}.get(where, where)
            yv = C[at, 1] if where == "high" else C[at, 2] if where == "low" else C[at, 3]
            sgn = 1 if where == "high" else -1
            if kd == "point":
                if m.get("circle", True):
                    ax.scatter([at], [yv], s=m.get("size", 1300), facecolors="none", edgecolors=c, lw=3.5, zorder=7)
                if m.get("label"):
                    ax.text(at, yv + sgn * 0.075 * span, pick(m["label"], bull), color=TEXT if not m.get("color") else c,
                            fontsize=23, fontweight="bold", ha="center", va="center", zorder=9)
            else:
                dx = float(m.get("dx", -3.0))
                dy = float(m.get("dy", 0.22)) * span * sgn
                ax.annotate(pick(m["text"], bull), xy=(at, yv), xytext=(at + dx, yv + dy), color=c, fontsize=24,
                            fontweight="bold", ha="center", va="center", zorder=9,
                            arrowprops=dict(arrowstyle="-|>", color=c, lw=3, mutation_scale=28))
    if pending:
        px = max(ax.get_window_extent().height, 1.0)
        gap = 44.0 * (yhi - vlo) / px
        for (_, t_, c_), yy in zip(pending, ms._spread([q[0] for q in pending], gap)):
            ax.text(right, yy, t_, color=c_, ha="right", fontsize=23, fontweight="bold", va="center", zorder=8,
                    bbox=dict(boxstyle="round,pad=0.25", fc=BG, ec="none", alpha=0.85))
    if label:
        ax.text(0.015, 0.975, pick(label, bull), transform=ax.transAxes, color=ACCENT, fontsize=30,
                fontweight="bold", va="top", ha="left", zorder=9)
    ax.text(0.985, 0.015, "Illustrative example", transform=ax.transAxes, color=MUTED, fontsize=17,
            ha="right", va="bottom", zorder=9)


def _rgba(c, a):
    from matplotlib.colors import to_rgba
    return to_rgba(c, a)


# ------------------------------------------------------------------ anatomy (big labelled candles)
def _tag(t):
    t = str(t)
    if ":" in t:
        i, p = t.split(":", 1)
        return int(i), p.strip().lower()
    return 0, t.strip().lower()


def draw_anatomy(ax, scene, upto, tags, heading=None):
    cs = scene["candles"]
    m = len(cs)
    width = max(4.6, m * 3.6)
    _axes(ax, (0, width), (-0.12, 1.12))
    ax.grid(False)
    if heading:
        ax.text(0.0, 1.10, heading.upper(), color=ACCENT, fontsize=46, fontweight="bold", va="center",
                transform=ax.transData)
    want = {}
    for t in tags or []:
        i, p = _tag(t)
        want.setdefault(i, []).append(p)
    for i, c in enumerate(cs[:upto]):
        o, h, l, cl = (float(c[k]) for k in ("o", "h", "l", "c"))
        x = (i + 0.5) * width / m + (0.2 if m == 1 else -0.2)
        colr = UP if cl >= o else DN
        bar = c.get("style") == "bar"
        if bar:
            ax.vlines(x, l, h, colors=colr, lw=9, zorder=3)
            ax.hlines(o, x - 0.5, x, colors=colr, lw=9, zorder=3)
            ax.hlines(cl, x, x + 0.5, colors=colr, lw=9, zorder=3)
        else:
            ax.vlines(x, l, h, colors=colr, lw=7, zorder=3)
            ax.add_patch(Rectangle((x - 0.45, min(o, cl)), 0.9, max(abs(cl - o), 0.008), fc=colr, ec=colr, zorder=4))
        if c.get("name"):
            ax.text(x, -0.07, c["name"], color=TEXT, fontsize=28, fontweight="bold", ha="center", va="center")
        lx = x + 0.95
        for p in want.get(i, []):
            if p == "high":
                _callout(ax, (x, h), (lx, h), "HIGH", TEXT)
            elif p == "low":
                _callout(ax, (x, l), (lx, l), "LOW", TEXT)
            elif p == "open":
                _callout(ax, (x - (0.25 if bar else 0.45), o), (x - 1.0, o), "OPEN", ACCENT, left=True)
            elif p == "close":
                _callout(ax, (x + (0.25 if bar else 0.45), cl), (lx, cl), "CLOSE", ACCENT)
            elif p == "body":
                _callout(ax, (x + 0.45, (o + cl) / 2), (lx, (o + cl) / 2), "BODY", colr)
            elif p == "upper wick":
                _callout(ax, (x, (h + max(o, cl)) / 2), (lx, (h + max(o, cl)) / 2 + 0.04), "UPPER WICK", MUTED)
            elif p == "lower wick":
                _callout(ax, (x, (l + min(o, cl)) / 2), (lx, (l + min(o, cl)) / 2 - 0.04), "LOWER WICK", MUTED)
            elif p == "range":
                ax.annotate("", xy=(x - 0.7, h), xytext=(x - 0.7, l),
                            arrowprops=dict(arrowstyle="<|-|>", color=ms.TARGET_C, lw=3, mutation_scale=24))
                ax.text(x - 0.88, (h + l) / 2, "RANGE", color=ms.TARGET_C, fontsize=24, fontweight="bold",
                        ha="center", va="center", rotation=90)
    ax.text(width, -0.115, "Illustrative example", color=MUTED, fontsize=17, ha="right", va="bottom")


def _callout(ax, xy, xyt, text, c, left=False):
    ax.annotate(text, xy=xy, xytext=xyt, color=c, fontsize=27, fontweight="bold", va="center",
                ha="right" if left else "left", zorder=9,
                arrowprops=dict(arrowstyle="-", color=c, lw=2.5, shrinkA=6, shrinkB=2))


# ------------------------------------------------------------------ owner's rule (Dec 6, 2026)
# The final run into the target takes 2-5 candles in every video, mostly the trade's colour with 1-2 small
# candles the other way (buyers AND sellers). Lesson charts were written with other run lengths, so that
# last leg is resized here before the chart is drawn. Pullbacks, retests and every other part of the chart
# stay exactly as written.
# A run is not resized when that could make the chart wrong: a label points at a candle inside the run or
# the narration counts candles. Colours are not mixed when the narration talks about candle colours there.
_COUNT_WORDS = re.compile(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|\d+)\s+(more\s+)?candles?\b|"
                          r"\bcandle\s+\d+", re.I)
_COLOUR_WORDS = re.compile(r"\b(green|red|bullish candles?|bearish candles?|white soldiers|black crows)\b", re.I)
_XKEYS = ("at", "x", "x0", "x1")
RUN_MIN, RUN_MAX = 2, 5


def _run_plan(r, n):
    """Same as make_short.run_plan: 0-based run candles that go against the trade."""
    if n < 2:
        return set()
    if n == 2:
        return {0}
    k = 1 if n == 3 else int(r.integers(1, 3))
    out = set()
    for s_ in r.permutation(list(range(1, n - 1))):
        s_ = int(s_)
        if len(out) >= k:
            break
        if s_ - 1 not in out and s_ + 1 not in out:
            out.add(s_)
    return out


def shorten_runs(scene, seed, report=None):
    """Returns a copy of `scene` whose final entry -> target run is 2-5 candles with mixed colours
    (or the scene unchanged when it has no trade). The name is kept for the callers in make_long.py."""
    def why(msg):
        if report is not None:
            report.append(msg)
        return scene
    marks = scene.get("marks") or []
    ent = [m for m in marks if m.get("kind") == "hline" and m.get("color") == "entry"]
    tgt = [m for m in marks if m.get("kind") == "hline" and m.get("color") == "target"]
    if not ent or not tgt:
        return why("no trade")
    ent = [m for m in ent if "x0" in m]
    if not ent:
        return why("skip: entry has no start candle")
    e = max(ent, key=lambda m: float(m["x0"]))         # the entry actually taken (the latest one drawn)
    try:
        pts = _points(scene["path"])
    except Exception:                                   # noqa: BLE001
        return why("skip: bad path")
    xe, ye = int(round(float(e["x0"]))), float(e["y"])
    best = None                                         # several targets (T1, T2): the first one reached
    for tg_ in tgt:
        yt_ = float(tg_["y"])
        sg_ = 1.0 if yt_ > ye else -1.0
        h_ = next((i for i, (x, y, _) in enumerate(pts) if x > xe and sg_ * (y - yt_) >= -0.005), None)
        if h_ is not None and (best is None or h_ < best[0]):
            best = (h_, tg_)
    if best is None:
        return why("no target hit")
    hit, tg = best
    xw = pts[hit][0]
    # Only the LAST leg into the target changes: every pullback / retest the lesson shows before it stays.
    # The leg starts at the last waypoint before the target (or at the entry candle if that is later).
    # The run starts at the last turning point: legs that keep going the same way are one run.
    j = hit - 1
    sgn = 1.0 if pts[hit][1] > pts[j][1] else -1.0
    while j - 1 >= 0 and pts[j - 1][0] >= xe and sgn * (pts[j][1] - pts[j - 1][1]) > 0:
        j -= 1
    xe = max(xe, pts[j][0])
    run = xw - xe
    rng_ = np.random.default_rng(int(seed) + 7)
    resize = not RUN_MIN <= run <= RUN_MAX
    if resize:
        for m in marks:
            if m is e or m is tg:
                continue
            if m.get("kind") in ("text", "measure", "zone", "seg"):  # these move along with the run
                continue
            for k in _XKEYS:
                v = m.get(k)
                if isinstance(v, (int, float)) and not isinstance(v, bool) and xe < float(v) < xw:
                    return why("skip: a label points inside the run")
        for sg in scene.get("segs", []):
            u = sg.get("upto")
            if u is not None and xe < int(u) <= xw + 2 and _COUNT_WORDS.search(sg.get("say", "")):
                return why("skip: narration counts candles")
    m_new = int(rng_.integers(RUN_MIN, RUN_MAX + 1)) if resize else run
    delta = run - m_new

    def mx(v):
        v = float(v)
        if v >= xw:
            return v - delta
        if v > xe:
            return xe + (v - xe) * m_new / run
        return v

    out = json.loads(json.dumps(scene))
    if resize:
        joints = {(round(float(o["x0"]), 6), round(float(o["y0"]), 6))   # where one line piece starts the next
                  for o in marks if o.get("kind") == "seg"}
        new_path = []
        for p_raw, (x, y, g) in zip(scene["path"], pts):
            if xe < x < xw:
                continue                                # the middle of the run is redrawn
            q = list(p_raw)
            q[0] = int(round(mx(x)))
            new_path.append(q)
        out["path"] = new_path
        for m in out.get("marks", []):
            if m.get("kind") == "seg" and float(m["x0"]) <= xe < float(m["x1"]) and \
                    (round(float(m["x1"]), 6), round(float(m["y1"]), 6)) not in joints:
                x0, y0, x1, y1 = (float(m[k]) for k in ("x0", "y0", "x1", "y1"))
                nx1 = mx(x1)                            # a line from before the run: same slope, new end
                m["y1"] = y0 + (y1 - y0) * (nx1 - x0) / (x1 - x0) if x1 != x0 else y1
                m["x1"] = nx1
                continue
            if m.get("kind") == "seg":                  # pieces of an indicator line move with the candles
                m["x0"], m["x1"] = mx(m["x0"]), mx(m["x1"])
                continue
            for k in _XKEYS:
                v = m.get(k)
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    m[k] = type(v)(round(mx(v))) if isinstance(v, int) else mx(v)
        for sg in out.get("segs", []):
            u = sg.get("upto")
            if u is not None:
                u = int(u)
                sg["upto"] = u if u <= xe else (u - delta if u >= xw else
                                                xe + max(1, int(round((u - xe) * m_new / run))))
        if out.get("vol"):
            out["vol"] = [[int(round(mx(x))), mult] for x, mult in out["vol"] if not (xe < x < xw)]
    # buyers AND sellers: 1-2 small candles the other way inside the run (never the last one)
    talk = " ".join(sg.get("say", "") for sg in scene.get("segs", [])
                    if sg.get("upto") is not None and xe < int(sg["upto"]) <= xw + 2)
    mixed = not _COLOUR_WORDS.search(talk)
    out["_run"] = [xe, xe + m_new]                     # the run candles follow the trade (see build)
    if mixed:
        way = {int(q[0]) for q in out["path"]}          # exact waypoint candles never change colour
        free = [x for x in range(xe + 1, xe + m_new) if x not in way]
        want = len(_run_plan(rng_, m_new))
        pick = []
        for x in rng_.permutation(free):
            x = int(x)
            if len(pick) >= want:
                break
            if x - 1 not in pick and x + 1 not in pick:
                pick.append(x)
        if not pick and m_new == 2 and free:
            pick = free[:1]
        out["_mix"] = sorted(pick)
    if report is not None:
        report.append(("resized %d -> %d candles" % (run, m_new) if resize else "kept %d candles" % run) +
                      (", colours mixed" if mixed else ", colours not mixed (narration names colours)"))
    return out
