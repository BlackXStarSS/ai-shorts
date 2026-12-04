"""lessons_part_a10.py - A-34 and A-40 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

INDICATORS = "Indicators & Tools"


# ---------------------------------------------------------------- sketch helpers
# The indicator lines on the pattern charts below are SKETCHES: they are calculated from the straight lines
# between the chart's waypoints (high/low = close +/- 0.02, plus a small fixed wiggle), so they show how each
# indicator behaves, not tick-exact values on the noisy candles. Every narrated number is in a fixed=True scene.
def _closes(path):
    out = []
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        for x in range(x0, x1):
            out.append(y0 + (y1 - y0) * (x - x0) / float(x1 - x0))
    out.append(path[-1][1])
    return out


def _wig(c, amp=0.008):
    pat = [0.0, 1.0, -0.6, 0.4, -1.0, 0.7, -0.3]
    return [v + amp * pat[i % len(pat)] for i, v in enumerate(c)]


def _hlc(path, warm, half=0.02):
    c = _closes(path)
    c = _wig([c[0]] * warm + c)
    return [x + half for x in c], [x - half for x in c], c


def _wilder(v, n):
    out, s = [], 0.0
    for i, x in enumerate(v):
        s = sum(v[:i + 1]) / (i + 1) if i < n else (s * (n - 1) + x) / n
        out.append(s)
    return out


def _sma(v, n):
    return [sum(v[max(0, i - n + 1):i + 1]) / len(v[max(0, i - n + 1):i + 1]) for i in range(len(v))]


def _seg_line(pts, color, phase, dashed=False):
    out = []
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        m = {"kind": "seg", "x0": xa, "y0": round(ya, 3), "x1": xb, "y1": round(yb, 3), "color": color,
             "phase": phase}
        if dashed:
            m["dashed"] = True
        out.append(m)
    return out


def _adx(path, n=14, warm=30):
    """Wilder's ADX, +DI and -DI (14) on the sketch candles."""
    h, lo, c = _hlc(path, warm)
    pdm, mdm, tr = [0.0], [0.0], [h[0] - lo[0]]
    for i in range(1, len(c)):
        up, dn = h[i] - h[i - 1], lo[i - 1] - lo[i]
        pdm.append(up if up > dn and up > 0 else 0.0)
        mdm.append(dn if dn > up and dn > 0 else 0.0)
        tr.append(max(h[i] - lo[i], abs(h[i] - c[i - 1]), abs(lo[i] - c[i - 1])))
    a, p, m = _wilder(tr, n), _wilder(pdm, n), _wilder(mdm, n)
    pdi = [100 * x / y for x, y in zip(p, a)]
    mdi = [100 * x / y for x, y in zip(m, a)]
    dx = [100 * abs(x - y) / (x + y) if x + y > 0 else 0.0 for x, y in zip(pdi, mdi)]
    return _wilder(dx, n)[warm:], pdi[warm:], mdi[warm:]


def _ay(v):
    """ADX / DI value (0..50) -> y inside the lower panel (price sits above 0.45)."""
    return 0.02 + min(50.0, v) / 50.0 * 0.34


def _adx_marks(path, p_adx, p_di, upto=None):
    a, p, m = _adx(path)
    upto = len(a) - 1 if upto is None else upto
    out = [{"kind": "text", "x": -0.5, "y": 0.40, "text": "ADX 14 AND DMI (SKETCH)", "color": "accent", "ha": "left",
            "size": 20, "phase": p_adx},
           {"kind": "hline", "y": round(_ay(25), 3), "x1": len(a) - 0.5, "label": "25", "color": "muted",
            "dashed": True, "phase": p_adx}]
    out += _seg_line([(i, _ay(a[i])) for i in range(upto + 1)], "text", p_adx)
    if p_di is not None:
        out += _seg_line([(i, _ay(p[i])) for i in range(upto + 1)], "up", p_di)
        out += _seg_line([(i, _ay(m[i])) for i in range(upto + 1)], "down", p_di)
    return out


def _supertrend(path, n=10, mult=3.0, warm=20):
    """(x, line, direction) of a 10, 3 Supertrend on the sketch candles."""
    h, lo, c = _hlc(path, warm)
    tr = [h[0] - lo[0]] + [max(h[i] - lo[i], abs(h[i] - c[i - 1]), abs(lo[i] - c[i - 1])) for i in range(1, len(c))]
    atr = _wilder(tr, n)
    fu = fl = None
    d, out = 1, []
    for i in range(len(c)):
        mid = (h[i] + lo[i]) / 2
        bu, bl = mid + mult * atr[i], mid - mult * atr[i]
        if fu is None:
            fu, fl = bu, bl
        else:
            fu = bu if (bu < fu or c[i - 1] > fu) else fu
            fl = bl if (bl > fl or c[i - 1] < fl) else fl
        if d == 1 and c[i] < fl:
            d = -1
        elif d == -1 and c[i] > fu:
            d = 1
        out.append((i - warm, fl if d == 1 else fu, d))
    return [o for o in out if o[0] >= 0]


def _st_marks(path, phase, a=0, b=None):
    """Green line under price in an uptrend, red line above it in a downtrend; no join across a flip."""
    st = _supertrend(path)
    b = len(st) - 1 if b is None else b
    out = []
    for (x0, y0, d0), (x1, y1, d1) in zip(st[a:b], st[a + 1:b + 1]):
        if d0 == d1:
            out += _seg_line([(x0, y0), (x1, y1)], "up" if d0 == 1 else "down", phase)
    return out


def _st_flips(path):
    st = _supertrend(path)
    return [x1 for (x0, y0, d0), (x1, y1, d1) in zip(st, st[1:]) if d0 != d1]


def _psar(path, warm=3, af0=0.02, step=0.02, amax=0.2):
    """(x, sar, direction, af) of a 0.02 / 0.02 / 0.2 Parabolic SAR on the sketch candles."""
    h, lo, c = _hlc(path, warm)
    d, sar, ep, af, out = 1, lo[0], h[0], af0, []
    for i in range(1, len(c)):
        sar = sar + af * (ep - sar)
        if d == 1:
            sar = min(sar, lo[i - 1], lo[max(0, i - 2)])
            if lo[i] < sar:
                d, sar, ep, af = -1, ep, lo[i], af0
            elif h[i] > ep:
                ep, af = h[i], min(amax, af + step)
        else:
            sar = max(sar, h[i - 1], h[max(0, i - 2)])
            if h[i] > sar:
                d, sar, ep, af = 1, ep, h[i], af0
            elif lo[i] < ep:
                ep, af = lo[i], min(amax, af + step)
        out.append((i - warm, sar, d))
    return [o for o in out if o[0] >= 0]


def _sar_marks(path, phase, a=0, b=None):
    out = []
    for x, y, d in _psar(path):
        if x < a or (b is not None and x > b):
            continue
        out.append({"kind": "seg", "x0": x - 0.22, "y0": round(y, 3), "x1": x + 0.22, "y1": round(y, 3),
                    "color": "up" if d == 1 else "down", "phase": phase})
    return out


# ------------------------------------------------------------------ A-34 charts
# _ADX_PATH: a quiet range (ADX ~8, below 20), a rally (ADX crosses 25 near candle 22, +DI on top), then a
# fall (-DI crosses above +DI near candle 38, ADX dips to ~34 and rises again) = strength, not direction.
# _ST_PATH: an uptrend with pullbacks; the 10, 3 Supertrend steps up, stays flat on pullbacks, flips at 33.
# _SAR_PATH: dots above price, flip up at 5, dots accelerate (AF reaches 0.2 by candle 14), flip down at 25.
# _CHOP_PATH: a range; the Supertrend flips at 8, 13, 18, 23, 29 and 34 while ADX stays below 20.
_ADX_PATH = [[0, 0.64], [3, 0.68], [6, 0.62], [9, 0.67], [12, 0.63], [14, 0.65], [26, 0.96], [28, 0.94], [30, 0.95],
             [42, 0.55]]
_ST_PATH = [[0, 0.3], [6, 0.45], [8, 0.41], [15, 0.62], [17, 0.58], [25, 0.85], [27, 0.82], [29, 0.84], [40, 0.4]]
_SAR_PATH = [[0, 0.35], [4, 0.32], [18, 0.8], [20, 0.77], [23, 0.84], [25, 0.8], [34, 0.45]]
_CHOP_PATH = [[0, 0.62], [4, 0.76], [9, 0.55], [14, 0.8], [19, 0.56], [24, 0.79], [29, 0.55], [34, 0.78], [38, 0.66]]


# ------------------------------------------------------------------ A-40 helpers and charts
def _ext(path, amp=0.008):
    """Closes of a path that may start at a negative x (a hidden warm-up), plus the index of candle 0."""
    x0 = path[0][0]
    return _wig(_closes([[x - x0, y] for x, y in path]), amp), -x0


def _ema(v, n):
    k, out = 2.0 / (n + 1), [v[0]]
    for x in v[1:]:
        out.append(out[-1] + k * (x - out[-1]))
    return out


def _rsi(c, n=14):
    g = [0.0] + [max(0.0, b - a) for a, b in zip(c, c[1:])]
    lo = [0.0] + [max(0.0, a - b) for a, b in zip(c, c[1:])]
    ag, al, out = sum(g[1:n + 1]) / n, sum(lo[1:n + 1]) / n, []
    for i in range(len(c)):
        if i > n:
            ag, al = (ag * (n - 1) + g[i]) / n, (al * (n - 1) + lo[i]) / n
        out.append(100.0 if al == 0 else 100 - 100 / (1 + ag / al))
    return out


def _stoch(c, n=14, half=0.02):
    k = []
    for i in range(len(c)):
        w = c[max(0, i - n + 1):i + 1]
        hh, ll = max(w) + half, min(w) - half
        k.append(100 * (c[i] - ll) / (hh - ll))
    return _sma(k, 3)


def _cci(c, n=20):
    out = []
    for i in range(len(c)):
        w = c[max(0, i - n + 1):i + 1]
        m = sum(w) / len(w)
        md = sum(abs(x - m) for x in w) / len(w)
        out.append((c[i] - m) / (0.015 * md) if md > 1e-9 else 0.0)
    return out


def _oy(v):
    """Oscillator value (0..100) -> y inside the lower panel (price sits above 0.45)."""
    return 0.02 + max(0.0, min(100.0, v)) / 100.0 * 0.34


def _osc_panel(title, levels, phase, n):
    m = [{"kind": "text", "x": -0.5, "y": 0.40, "text": title, "color": "accent", "ha": "left", "size": 20,
          "phase": phase}]
    for v in levels:
        m.append({"kind": "hline", "y": round(_oy(v), 3), "x1": n - 0.5, "label": str(v), "color": "muted",
                  "dashed": True, "phase": phase})
    return m


def _ma_marks(path, n, color, phase, label, split, phase2, warm=25):
    """SMA sketch: candles 0..split at `phase`, the rest at `phase2` (so the line grows with the candles)."""
    c = _closes(path)
    v = _sma([c[0]] * warm + c, n)[warm:]
    out = _seg_line([(i, v[i]) for i in range(split + 1)], color, phase)
    tag = dict(out[-1], label=label, until=phase2)
    rest = _seg_line([(i, v[i]) for i in range(split, len(v))], color, phase2)
    rest[-1]["label"] = label
    return out + [tag] + rest


def _same_marks(path):
    """RSI 14 (white), stochastic %K 14,3 (blue) and CCI 20 squeezed onto 0..100 (yellow), same candles."""
    c, o = _ext(path)
    r, k = _rsi(c)[o:], _stoch(c)[o:]
    cc = [(x + 200) / 4.0 for x in _cci(c)[o:]]
    n = len(r)
    out = _osc_panel("RSI · STOCHASTIC · CCI (SKETCH)", [80, 20], 2, n)
    out += _seg_line([(i, _oy(r[i])) for i in range(n)], "text", 2)
    out += _seg_line([(i, _oy(k[i])) for i in range(n)], "entry", 3)
    out += _seg_line([(i, _oy(cc[i])) for i in range(n)], "accent", 3)
    return out


def _conf_marks(path, split=25, grow=5):
    c, o = _ext(path)
    e, r = _ema(c, 20)[o:], _rsi(c)[o:]
    n = len(e)
    out = [{"kind": "zone", "y0": 0.70, "y1": 0.735, "x0": 10, "x1": n - 0.5, "color": "level", "phase": 1},
           {"kind": "text", "x": 32, "y": 0.66, "text": "OLD HIGH = LEVEL", "color": "level", "phase": 1}]
    out += _seg_line([(i, e[i]) for i in range(split + 1)], "entry", 2)
    out.append(dict(out[-1], label="20 EMA", until=grow))
    out += _seg_line([(i, e[i]) for i in range(split, n)], "entry", grow)
    out[-1]["label"] = "20 EMA"
    out += _osc_panel("RSI 14 (SKETCH)", [70, 50], 3, n)
    out += _seg_line([(i, _oy(r[i])) for i in range(split + 1)], "text", 3)
    out += _seg_line([(i, _oy(r[i])) for i in range(split, n)], "text", grow)
    return out


# _LAG_PATH: top at candle 20. Price closes below the 10 SMA sketch at 26, the 10 SMA turns down at 27 and the
# 20 SMA only at 32, when price (0.57) has given back about half of the 0.30 -> 0.85 rally.
# _SAME_PATH: RSI, stochastic and CCI sketches all peak at candles 6, 20, 34 and bottom at 13, 27 together.
# _CONF_PATH: old high 0.72 (candle 12), breakout, pullback to 0.72 at 25 where the 20 EMA (~0.72) sits;
# RSI cools from ~80 to ~55 (above 50) and turns up; bullish candle at 27.
_LAG_PATH = [[0, 0.25], [4, 0.3], [20, 0.85], [22, 0.82], [24, 0.84], [40, 0.3]]
_SAME_PATH = [[-21, 0.6], [-14, 0.45], [-7, 0.72], [0, 0.6], [6, 0.8], [13, 0.55], [20, 0.85], [27, 0.58],
              [34, 0.84], [40, 0.66]]
_CONF_PATH = [[-20, 0.5], [0, 0.5], [5, 0.62], [8, 0.58], [12, 0.72], [15, 0.65], [19, 0.87], [22, 0.8], [25, 0.72],
              [27, 0.76], [29, 0.74], [38, 0.95]]


def _visible(path):
    return [list(pt) for pt in path if pt[0] >= 0]


LESSONS = {
    # ------------------------------------------------------------------ A-34  (topics 255, 256, 257)
    "a34_adx_supertrend_parabolic_sar": dict(
        code="A-34", track="A", topics=[255, 256, 257], playlist=INDICATORS,
        title="Trend Strength: ADX, Supertrend and Parabolic SAR",
        titles=["ADX, Supertrend and Parabolic SAR Explained for Beginners: Trend Strength Indicators",
                "How ADX, DMI, Supertrend and Parabolic SAR Are Calculated, With Examples (Lesson 34)",
                "Trend Strength Indicators, Honestly: ADX, Supertrend, Parabolic SAR and False Flips"],
        thumb=("ADX", "SUPERTREND", "& SAR"), thumb_tag="INDICATORS LESSON 34",
        thumb_setup="trendline", panel_tag="INDICATORS\nlesson 34",
        level="Indicators & Tools - lesson 34", seo_setup=None,
        extra_tags=["adx indicator explained", "average directional index", "dmi indicator", "supertrend indicator",
                    "parabolic sar explained", "trend strength indicator", "trailing stop indicator",
                    "adx above 25", "technical indicators course"],
        hashtags=["#adx", "#supertrend", "#technicalanalysis", "#tradingforbeginners"],
        summary=("Lesson 34 of the ShinobiMaster Trading Academy, in the Indicators & Tools playlist. Learn three "
                 "trend tools: the ADX with +DI and -DI, which measures trend strength rather than direction, the "
                 "ATR-based Supertrend, and Parabolic SAR with its 0.02 acceleration step. Each one is worked out "
                 "by hand in example numbers, shown on illustrative charts, and used as a trend filter or a "
                 "trailing stop. Then see honestly how they flip falsely in sideways markets. Includes a quiz. "
                 "Not financial advice."),
        objectives=["Why trend strength is not trend direction",
                    "ADX, +DI and -DI, worked out by hand",
                    "Supertrend: an ATR line that flips",
                    "Parabolic SAR: dots that speed up",
                    "False flips in chop, and a trailing stop in $",
                    "How the three compare, practice and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="impulse", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Is this market trending, or just wandering around? It sounds like a simple question, "
                              "but it's one of the hardest to answer while it's happening."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Some indicators try to measure how strong a trend is. Others draw a line that follows "
                              "the trend, and flips when it seems to end."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Indicators and Tools. Today you'll learn three of them: ADX, Supertrend "
                              "and Parabolic SAR, how each is worked out, and where each one fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the difference between how strong a trend is and which way it's going.",
                     show="Trend strength vs trend direction"),
                dict(say="Then the ADX and its two partner lines, plus DI and minus DI, worked out by hand.",
                     show="ADX, +DI and -DI, by hand"),
                dict(say="Next, Supertrend, a line built from ATR that flips from one side of price to the other.",
                     show="Supertrend: an ATR line that flips"),
                dict(say="Then Parabolic SAR, the trailing dots that speed up as a trend goes on.",
                     show="Parabolic SAR: dots that speed up"),
                dict(say="And finally, false flips in sideways markets, a trailing stop in dollars, and a quiz.",
                     show="False flips, a trailing stop, and a quiz"),
            ]),
            dict(id="strength", chapter="Strength, not direction", kind="cards", fixed=True,
                 heading="Strength, not direction", segs=[
                     dict(say="Let's start with the most important idea in this lesson.", show=None),
                     dict(say="The ADX, the average directional index, was introduced by J. Welles Wilder in nineteen "
                              "seventy eight, the same person behind RSI and ATR.",
                          show="ADX: J. Welles Wilder, 1978"),
                     dict(say="ADX measures how strong a trend is. It does not tell you which way it's going. A strong "
                              "fall and a strong rally can both give a high ADX.",
                          show="ADX = strength, NOT direction"),
                     dict(say="Direction comes from two partner lines: plus DI, for upward movement, and minus DI, for "
                              "downward movement. Together, the three lines are often called the DMI.",
                          show="+DI vs -DI = direction"),
                     dict(say="The common setting is fourteen periods. Check your platform's settings, because some "
                              "show ADX alone, and some show all three lines.", show="Common default: 14 periods"),
                     dict(say="Many traders read an ADX above about twenty five as trending, and below about twenty "
                              "as weak or no trend. That's a convention, not a law of the market.",
                          show="Above ~25 = often read as trending"),
                 ]),
            dict(id="dmi", chapter="DMI and ADX, by hand", kind="flow", fixed=True,
                 heading="DMI and ADX (example numbers)",
                 nodes=[("Up move", "105 − 102 = 3"), ("Down move", "99 − 98 = 1"), ("+DM", "+DM 3, −DM 0"),
                        ("+DI / −DI", "+DI 30, −DI 15"), ("DX", "15 ÷ 45 × 100 ≈ 33")],
                 segs=[
                     dict(upto=0, say="Let's work it out with example numbers. Today's high is one hundred and five, and "
                                      "yesterday's high was one hundred and two. The up move is three."),
                     dict(upto=1, say="Today's low is ninety eight, and yesterday's low was ninety nine. The down move "
                                      "is one."),
                     dict(upto=2, say="Only the bigger move counts. The up move of three wins, so today's plus DM, the "
                                      "directional movement, is three, and minus DM is zero."),
                     dict(upto=3, say="Over fourteen candles, these are smoothed and divided by the ATR. Say the average "
                                      "plus DM is zero point six, the average minus DM zero point three, and ATR is two. "
                                      "Times one hundred, plus DI is thirty, and minus DI is fifteen."),
                     dict(upto=4, say="Next, DX: the gap between the two lines, divided by their total. Thirty minus "
                                      "fifteen is fifteen, divided by forty five, times one hundred, is about thirty "
                                      "three."),
                     dict(upto=4, note="ADX = DX smoothed over 14 more candles.",
                          say="The ADX is simply DX smoothed over fourteen more candles. Notice that it only uses the "
                              "size of the gap, never its sign. That's why it has no direction."),
                 ]),
            dict(id="adxchart", chapter="ADX on a chart", kind="pattern", fixed=True, heading="ADX on a chart",
                 path=_ADX_PATH, noise=0.015,
                 marks=_adx_marks(_ADX_PATH, 2, 3)
                       + [{"kind": "text", "x": 7, "y": 0.27, "text": "QUIET: ADX LOW", "color": "muted", "phase": 2},
                          {"kind": "text", "x": 37, "y": 0.42, "text": "−DI ON TOP", "color": "down", "phase": 4}],
                 segs=[
                     dict(upto=43, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart. Price goes sideways, then rallies hard, then falls just as "
                              "hard."),
                     dict(upto=43, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The white line below is a sketch of a fourteen period ADX. In the quiet range, it sits "
                              "low, under twenty. During the rally, it climbs above the twenty five line."),
                     dict(upto=43, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Now add plus DI in green and minus DI in red. In the rally, plus DI is on top. That's "
                              "where the direction comes from."),
                     dict(upto=43, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Then price falls. Minus DI crosses above plus DI, but the ADX stays above twenty five, "
                              "and turns up again. A strong fall is still a strong trend."),
                     dict(upto=43, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Notice the lag too. ADX is smoothed twice, so it crossed twenty five when the rally was "
                              "already well underway. It confirms a trend. It doesn't spot one early."),
                 ]),
            dict(id="stcalc", chapter="Supertrend, by hand", kind="flow", fixed=True,
                 heading="Supertrend 10, 3 (example numbers)",
                 nodes=[("Middle", "(104 + 96) ÷ 2 = 100"), ("Bands", "100 ± 3 × 2 = 106 / 94"),
                        ("Rally", "Mid 104 → line 98"), ("Pullback", "Band 95: line stays 98"),
                        ("Flip", "Close 97: line above")],
                 segs=[
                     dict(upto=0, say="Next, Supertrend, built from the ATR you met last lesson. Common defaults are an "
                                      "ATR of ten and a multiplier of three, but check your platform. With example "
                                      "numbers, a candle's high is one hundred and four, and its low ninety six. The "
                                      "middle is one hundred."),
                     dict(upto=1, say="ATR is two. Three times two is six. So the upper band is one hundred and six, and "
                                      "the lower band is ninety four. In an uptrend, the line you see is the lower band, "
                                      "under price."),
                     dict(upto=2, say="Next candle, price rallies, and the middle rises to one hundred and four. The new "
                                      "lower band is ninety eight, so the line steps up to ninety eight."),
                     dict(upto=3, say="Then price pulls back, and the middle drops to one hundred and one. That band "
                                      "would be ninety five, but in an uptrend the line only moves up. It stays at "
                                      "ninety eight."),
                     dict(upto=4, say="Finally, a candle closes at ninety seven, below the line. The Supertrend flips. "
                                      "Now it shows the upper band, above price, and only moves down."),
                     dict(upto=4, note="Line under price = uptrend. It flips on a close through it.",
                          say="So Supertrend is a ratchet. It follows the trend in one direction, and flips when a "
                              "close goes through it."),
                 ]),
            dict(id="stchart", chapter="Supertrend on a chart", kind="pattern", fixed=True,
                 heading="Supertrend on a chart", path=_ST_PATH, noise=0.015,
                 marks=_st_marks(_ST_PATH, 2, 0, 32) + _st_marks(_ST_PATH, 4, 33)
                       + [{"kind": "text", "x": 11, "y": 0.75, "text": "STEPS UP, FLAT ON PULLBACKS", "color": "up",
                           "phase": 3},
                          {"kind": "arrow", "at": 33, "where": "low", "text": "FLIP: CLOSE BELOW", "dx": -6, "dy": 0.25,
                           "color": "text", "phase": 4}],
                 segs=[
                     dict(upto=33, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative uptrend, with a couple of pullbacks along the way."),
                     dict(upto=33, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The green line is a sketch of a ten, three Supertrend, worked out from this chart. It sits "
                              "under price the whole way up."),
                     dict(upto=33, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="See how it steps up as price rises, and stays flat during each pullback. That's the "
                              "ratchet you just worked out by hand."),
                     dict(upto=41, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="After the top, price falls, and a candle closes below the line. It flips to red, above "
                              "price. Notice how far price had already dropped from the high. Supertrend gives back part "
                              "of every move before it flips."),
                 ]),
            dict(id="sarcalc", chapter="Parabolic SAR, by hand", kind="flow", fixed=True,
                 heading="Parabolic SAR (example numbers)",
                 nodes=[("Start", "SAR 100, EP 110"), ("Step", "100 + 0.02 × 10 = 100.2"), ("New high", "EP 112, AF 0.04"),
                        ("Next", "100.2 + 0.04 × 11.8 ≈ 100.67"), ("Flip", "Price below the dot")],
                 segs=[
                     dict(upto=0, say="Parabolic SAR is another Wilder tool from nineteen seventy eight. SAR means stop and "
                                      "reverse, and it's drawn as dots, under price in an uptrend. With example numbers, "
                                      "today's dot is at one hundred, and the trend's highest high, the extreme point, "
                                      "is one hundred and ten."),
                     dict(upto=1, say="Each new dot moves towards the extreme point by a fraction called the acceleration "
                                      "factor. It starts at zero point zero two. Ten points of gap, times zero point zero "
                                      "two, moves the dot up by zero point two, to one hundred point two."),
                     dict(upto=2, say="Now price makes a new high at one hundred and twelve. The extreme point becomes one "
                                      "hundred and twelve, and the factor steps up by zero point zero two, to zero point "
                                      "zero four."),
                     dict(upto=3, say="The gap is now eleven point eight. Times zero point zero four is about zero point "
                                      "four seven, so the next dot is about one hundred point six seven. The dots are "
                                      "speeding up."),
                     dict(upto=4, say="The factor keeps rising with each new high, up to a common maximum of zero point "
                                      "two. That's reached after nine new highs. When price trades below the dot, the "
                                      "SAR flips above price, and the factor resets to zero point zero two."),
                     dict(upto=4, note="Defaults: start 0.02, step 0.02, maximum 0.2. Check your platform.",
                          say="Platforms add a few small extra rules, and settings can be changed, so check yours."),
                 ]),
            dict(id="sarchart", chapter="Parabolic SAR on a chart", kind="pattern", fixed=True,
                 heading="Parabolic SAR on a chart", path=_SAR_PATH, noise=0.015,
                 marks=_sar_marks(_SAR_PATH, 2, 0, 24) + _sar_marks(_SAR_PATH, 4, 25)
                       + [{"kind": "text", "x": 13, "y": 0.3, "text": "DOTS SPEED UP", "color": "up", "phase": 3},
                          {"kind": "arrow", "at": 25, "where": "low", "text": "FLIP", "dx": 4, "dy": -0.25,
                           "color": "text", "phase": 4}],
                 segs=[
                     dict(upto=25, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart. Price dips a little, then rallies strongly, then stalls."),
                     dict(upto=25, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="These dots are a sketch of Parabolic SAR with the default settings. At first, they sit "
                              "above price. When the rally starts, they flip underneath."),
                     dict(upto=25, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="As the rally makes new highs, the gap between the dots and price shrinks faster and "
                              "faster. That's the acceleration factor rising towards zero point two."),
                     dict(upto=35, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="When price stalls, the fast dots catch up, and price trades through them. The SAR flips "
                              "above price. Here, the fall that followed was real. But a stall is not always a top, as "
                              "you'll see next."),
                 ]),
            dict(id="chop", chapter="False flips in chop", kind="pattern", fixed=True, heading="False flips in chop",
                 path=_CHOP_PATH, noise=0.015,
                 marks=_st_marks(_CHOP_PATH, 1) + _adx_marks(_CHOP_PATH, 3, None)
                       + [{"kind": "point", "at": x, "where": "low" if i % 2 == 0 else "high", "label": "FLIP",
                           "phase": 2} for i, x in enumerate(_st_flips(_CHOP_PATH))],
                 segs=[
                     dict(upto=39, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Now an illustrative sideways market, with the same Supertrend sketch. Price swings up and "
                              "down inside a range."),
                     dict(upto=39, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The line flips six times. Each flip up comes near the top of a swing, and each flip down "
                              "near the bottom. Following every flip means buying high and selling low, again and again."),
                     dict(upto=39, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Here's the ADX sketch for the same chart. It stays below twenty the whole time. That's how "
                              "many traders use ADX: as a filter that says, this is probably not a trend right now."),
                     dict(upto=39, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Parabolic SAR does the same in chop, often faster. In a range, these flips are mostly "
                              "noise."),
                 ]),
            dict(id="compare", chapter="The three compared", kind="compare", fixed=True,
                 heading="The three side by side",
                 cols=["", "Shows", "Common default", "Weak spot"],
                 rows=[["ADX / DMI", "Strength; DIs show direction", "14 periods", "Slow: smoothed twice"],
                       ["Supertrend", "A line that flips on a close", "ATR 10, multiplier 3", "Gives back part of moves"],
                       ["Parabolic SAR", "Dots that speed up", "0.02 step, 0.2 max", "Flips on small stalls"]],
                 segs=[
                     dict(rows=0, say="Let's put the three side by side, with their common defaults. Check your "
                                      "platform's settings."),
                     dict(rows=1, say="ADX shows strength, and its DI lines show direction, usually over fourteen "
                                      "periods. Its weak spot is lag. It's smoothed twice."),
                     dict(rows=2, say="Supertrend is one line that flips on a close through it, often with an ATR of ten "
                                      "and a multiplier of three. Its weak spot: it always gives back part of the move "
                                      "before it flips."),
                     dict(rows=3, say="Parabolic SAR is a trail of dots that speeds up, with a zero point zero two step and "
                                      "a zero point two maximum. Its weak spot: once the dots are fast, a small pause can "
                                      "flip it."),
                 ]),
            dict(id="trail", chapter="A trailing stop in $", kind="cards", fixed=True,
                 heading="A trailing stop (example numbers)", segs=[
                     dict(say="Many traders use Supertrend or SAR as a trailing stop: a stop that moves up as the trade "
                              "goes your way. Let's put example numbers on it.", show=None),
                     dict(say="The example account is five thousand dollars, and the rule is to risk one percent, which "
                              "is fifty dollars.", show="Account $5,000 · risk 1% = $50"),
                     dict(say="You buy at fifty dollars, and the Supertrend line is at forty eight. That's two dollars a "
                              "share, so fifty dollars buys twenty five shares.",
                          show="Entry $50, line $48: $2 a share → 25 shares"),
                     dict(say="Over the next days, the line steps up to fifty three. Your stop follows it. The worst "
                              "planned outcome is now a gain of three dollars a share.",
                          show="Line rises to $53: stop follows"),
                     dict(say="Then a candle closes below the line, and you exit near fifty three. Three dollars times "
                              "twenty five shares is seventy five dollars, or one point five R, before fees.",
                          show="Exit ≈ $53: +$75 = 1.5R (before fees)"),
                     dict(say="Be honest about the catch. A gap can open far below the line, so the real exit can be "
                              "worse. And if the trade fails straight away, it's the normal fifty dollar loss.",
                          show="Gaps can exit worse. Failures still cost 1R."),
                 ]),
            dict(id="filter", chapter="Filter, then trail", kind="flow", heading="Filter, then trail",
                 nodes=[("Filter", "ADX above ~25?"), ("Direction", "+DI or −DI on top"), ("Level", "Price setup first"),
                        ("Stop", "Beyond the line"), ("Trail", "Follow the line")],
                 segs=[
                     dict(upto=0, say="Here's one way to combine them. It's a framework to test, not a rule that wins on "
                                      "its own. First, the filter: is ADX above about twenty five? If not, many traders "
                                      "skip trend setups."),
                     dict(upto=1, say="Second, direction: is plus DI or minus DI on top? Only look for trades in that "
                                      "direction."),
                     dict(upto=2, say="Third, the setup still comes from price, like a pullback to a level, as you learned "
                                      "in the price action lessons. The indicator doesn't pick the entry."),
                     dict(upto=3, say="Fourth, place the stop beyond the Supertrend line or the SAR dot, and size the trade "
                                      "from your risk rule."),
                     dict(upto=4, say="And fifth, trail the stop along the line, and let a flip close the trade."),
                     dict(upto=4, note="ADX = filter. Supertrend or SAR = trailing stop.",
                          say="One tool as the filter, one as the trail. Stacking all three doesn't make it three times "
                              "better."),
                 ]),
            dict(id="fail", chapter="When they fail", kind="cards", heading="When they fail", segs=[
                dict(say="Let's be honest about where these tools go wrong.", show=None),
                dict(say="Sideways markets. Supertrend and SAR flip again and again, and every flip costs a small loss "
                         "plus fees.", show="Chop: flip after flip, loss after loss"),
                dict(say="Late signals. ADX confirms a trend after much of it has happened, and a flip comes after "
                         "price has already turned.", show="They confirm late, they flip late"),
                dict(say="Sudden news. A gap can jump straight past a trailing line, so the exit is worse than "
                         "planned.", show="Gaps jump past the line"),
                dict(say="A high ADX near the end of a trend. ADX is often highest just as a move runs out of steam. "
                         "High does not mean it will keep going.", show="High ADX doesn't mean it keeps going"),
                dict(say="Nothing here works every time. These lines describe the trend so far. They don't know what "
                         "comes next.", show="They describe. They don't predict."),
            ]),
            dict(id="practice", chapter="Practice routine", kind="cards", heading="Practice routine", segs=[
                dict(say="Here's how to practise without risking money.", show=None),
                dict(say="Add ADX with plus and minus DI, and one trailing tool, Supertrend or SAR, with your "
                         "platform's default settings. Write the settings down.", show="1. ADX + one trailing tool"),
                dict(say="Use bar replay on past charts, with both trending and sideways periods.",
                     show="2. Replay trends AND ranges"),
                dict(say="At every flip, note the ADX reading, and write down what happened next, in R, including the "
                         "losers and fees.", show="3. Record every flip, in R"),
                dict(say="Compare flips with ADX above twenty five against flips below twenty. Your own notes will tell "
                         "you whether the filter helps.", show="4. Compare high ADX vs low ADX"),
                dict(say="Then demo trade before any real money. This is education, not financial advice.",
                     show="5. Demo first. Not financial advice."),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="+DI is 30 and −DI is 15. What is the DX?",
                          options=["15", "About 33", "45"], answer=1, tag="DO THE MATH"),
                     dict(text="SAR 100, extreme point 110, AF 0.02. Where is the next dot?",
                          options=["100.2", "102", "110"], answer=0, tag="PARABOLIC SAR"),
                     dict(text="ADX rises to 40 while price falls steadily. What does it suggest?",
                          options=["A strong downtrend", "A strong uptrend", "No trend at all"], answer=0,
                          tag="STRENGTH OR DIRECTION?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Plus DI is thirty, and minus DI is fifteen. What is the DX? A, "
                             "fifteen. B, about thirty three. Or C, forty five.",
                          "The answer is B, about thirty three.",
                          "The gap is fifteen, and the total is forty five. Fifteen divided by forty five, times one "
                          "hundred, is about thirty three.") +
                       _q(1, "Question two. The SAR is one hundred, the extreme point is one hundred and ten, and the "
                             "acceleration factor is zero point zero two. Where is the next dot? A, one hundred point "
                             "two. B, one hundred and two. Or C, one hundred and ten.",
                          "The answer is A, one hundred point two.",
                          "The gap of ten, times zero point zero two, is zero point two. One hundred plus zero point two "
                          "is one hundred point two.") +
                       _q(2, "Question three. ADX rises to forty while price falls steadily. What does that suggest? A, "
                             "a strong downtrend. B, a strong uptrend. Or C, no trend at all.",
                          "The answer is A, a strong downtrend.",
                          "ADX measures strength, not direction. A falling price with minus DI on top and a high ADX "
                          "is a strong downtrend.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="ADX measures trend strength, not direction. Plus DI and minus DI show the direction.",
                     show="ADX = strength. DIs = direction."),
                dict(say="An ADX above about twenty five is often read as trending. It's a convention, and ADX lags.",
                     show="Above ~25: a convention, and it lags"),
                dict(say="Supertrend is an ATR line, often ten and three, that steps with the trend and flips on a "
                         "close through it.", show="Supertrend: ATR line that flips"),
                dict(say="Parabolic SAR is a trail of dots that speeds up, from zero point zero two to zero point two.",
                     show="SAR: dots that speed up, 0.02 to 0.2"),
                dict(say="In chop they flip falsely. Use them as a filter or a trailing stop, and test on past charts "
                         "and a demo first.", show="Filter or trail. Test first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll learn one of the busiest-looking indicators of all: the Ichimoku "
                         "cloud.", show="Next: The Ichimoku Cloud"),
                dict(say="Every lesson on indicators is in the Indicators and Tools playlist, in order.",
                     show="All lessons: the Indicators & Tools playlist"),
                dict(say="Thanks for watching, and see you in lesson thirty five.", show="See you in lesson 35"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-40  (topics 269, 270, 271)
    "a40_indicator_lag_confluence_limits": dict(
        code="A-40", track="A", topics=[269, 270, 271], playlist=INDICATORS,
        title="Using Indicators Well: Lag, Confluence and Limits",
        titles=["How to Use Indicators Well: Lag, Confluence and Their Limits (Beginner Guide)",
                "Indicator Lag, Redundant Indicators and Real Confluence, Explained (Indicators Lesson 40)",
                "Repainting, Look-Ahead Bias and Overfitting: The Honest Limits of Trading Indicators"],
        thumb=("USING", "INDICATORS", "WELL"), thumb_tag="INDICATORS LESSON 40",
        thumb_setup="chop_filter", panel_tag="INDICATORS\nlesson 40",
        level="Indicators & Tools - lesson 40", seo_setup=None,
        extra_tags=["indicator lag explained", "indicator confluence", "best indicator combination",
                    "redundant indicators", "repainting indicators", "look ahead bias", "overfitting trading strategy",
                    "clean chart trading", "technical indicators course"],
        hashtags=["#indicators", "#technicalanalysis", "#tradingforbeginners", "#learntotrade"],
        summary=("Lesson 40 of the ShinobiMaster Trading Academy, and the last lesson in the Indicators & Tools "
                 "playlist. Learn why every indicator lags, with a moving average worked out by hand in example "
                 "numbers, why RSI, the stochastic and CCI together are one opinion repeated three times, and what "
                 "real confluence looks like: a level, a trend and momentum, each from a different family. Then "
                 "the honest limits: repainting, look-ahead bias and overfitting settings, and a clean-chart "
                 "checklist. Includes a quiz. Not financial advice."),
        objectives=["Why every indicator lags, worked out by hand",
                    "The speed vs noise trade-off in settings",
                    "Redundant indicators: one opinion, three times",
                    "Real confluence from different indicator families",
                    "Repainting, look-ahead bias and overfitting",
                    "A clean-chart checklist, a section recap and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_flip", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Over the last lessons, you've met a lot of indicators. Moving averages, oscillators, "
                              "bands, clouds and levels."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="It's tempting to put all of them on one chart. Many beginners do, and end up more "
                              "confused than before."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to the last lesson of Indicators and Tools. Today: why indicators lag, how to "
                              "combine them without fooling yourself, and their honest limits."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, lag: why every indicator is late, worked out by hand with a moving average.",
                     show="Why every indicator lags, by hand"),
                dict(say="Then the trade-off between fast settings and slow ones.", show="Fast vs slow settings"),
                dict(say="Next, redundant indicators, and what real confluence looks like.",
                     show="Redundancy vs real confluence"),
                dict(say="Then three limits that fool even experienced traders: repainting, look-ahead bias and "
                         "overfitting.", show="Repainting, look-ahead, overfitting"),
                dict(say="And finally, a clean-chart checklist, a recap of the whole section, and a quiz.",
                     show="A checklist, a section recap, and a quiz"),
            ]),
            dict(id="lagcalc", chapter="Lag, worked out", kind="compare", fixed=True,
                 heading="A 5-period SMA (example numbers)",
                 cols=["", "Close", "Last 5 closes", "5 SMA"],
                 rows=[["Before", "100", "5 × 100", "500 ÷ 5 = 100"],
                       ["Candle 1", "110", "4 × 100 + 110", "510 ÷ 5 = 102"],
                       ["Candle 2", "110", "3 × 100 + 2 × 110", "520 ÷ 5 = 104"],
                       ["Candle 3", "110", "2 × 100 + 3 × 110", "530 ÷ 5 = 106"],
                       ["Candle 4", "110", "100 + 4 × 110", "540 ÷ 5 = 108"],
                       ["Candle 5", "110", "5 × 110", "550 ÷ 5 = 110"]],
                 segs=[
                     dict(rows=0, say="Every indicator is calculated from prices that already happened. So every "
                                      "indicator is late. Let's see exactly how late, with a five period simple moving "
                                      "average and example numbers."),
                     dict(rows=1, say="For a long time, price closes at one hundred. The average of the last five closes "
                                      "is one hundred."),
                     dict(rows=2, say="Then price jumps to one hundred and ten, and stays there. The average only moves "
                                      "to one hundred and two, because four of the five closes are still old ones."),
                     dict(rows=3, say="Next candle, one hundred and four."),
                     dict(rows=4, say="Then one hundred and six."),
                     dict(rows=5, say="Then one hundred and eight."),
                     dict(rows=6, say="Only on the fifth candle at the new price does the average finally reach one "
                                      "hundred and ten. Price moved in one step. The average took five candles to "
                                      "catch up. That delay is lag."),
                 ]),
            dict(id="lagchart", chapter="Lag on a chart", kind="pattern", fixed=True, heading="Lag on a chart",
                 path=_LAG_PATH, noise=0.015,
                 marks=_ma_marks(_LAG_PATH, 10, "entry", 2, "10 SMA", 20, 4) + _ma_marks(_LAG_PATH, 20, "accent", 3, "20 SMA", 20, 4)
                       + [{"kind": "point", "at": 20, "where": "high", "label": "TOP", "phase": 4},
                          {"kind": "text", "x": 33, "y": 0.83, "text": "THE AVERAGES TURN LATE", "color": "text",
                           "phase": 5}],
                 segs=[
                     dict(upto=21, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart. Price rallies strongly."),
                     dict(upto=21, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The blue line is a sketch of a ten period simple moving average. It follows the rally, "
                              "but always a step behind and below price."),
                     dict(upto=21, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="The yellow line is a twenty period average. It's smoother, and even further behind."),
                     dict(upto=41, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Now price makes a top and falls. Watch the averages. They keep rising for a while after "
                              "the top, because their windows are still full of high prices."),
                     dict(upto=41, phase=5, label="ILLUSTRATIVE SKETCH",
                          say="By the time the twenty period average turns down, price has given back about half of "
                              "the rally. The averages didn't do anything wrong. They described the past, which is all "
                              "any indicator can do."),
                 ]),
            dict(id="speed", chapter="Faster isn't free", kind="cards", fixed=True, heading="Faster isn't free", segs=[
                dict(say="So why not just use a very short setting, with less lag?", show=None),
                dict(say="A simple way to think about it: the data in a simple moving average is, on average, the "
                         "length minus one, divided by two, candles old.", show="Average age of an SMA: (n − 1) ÷ 2"),
                dict(say="So a five period average is about two candles behind. A twenty period average about nine "
                         "and a half. A two hundred period average about ninety nine and a half.",
                     show="5 SMA ≈ 2 · 20 SMA ≈ 9.5 · 200 SMA ≈ 99.5"),
                dict(say="A short setting reacts faster, but it also reacts to every bit of noise, so it gives many more "
                         "false signals.", show="Short = faster, but noisier"),
                dict(say="A long setting is calmer, but later. That's true for moving averages, RSI, ADX, the cloud, and "
                         "every other indicator in this section.", show="Long = calmer, but later"),
                dict(say="No setting removes the trade-off. You can only choose which problem you'd rather live with.",
                     show="Pick your problem: noise or lag"),
            ]),
            dict(id="same", chapter="One opinion, three times", kind="pattern", fixed=True,
                 heading="One opinion, three times", path=_visible(_SAME_PATH), noise=0.015,
                 marks=_same_marks(_SAME_PATH),
                 segs=[
                     dict(upto=41, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart that swings up and down."),
                     dict(upto=41, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The white line is a sketch of RSI. It rises with each rally, and falls with each drop."),
                     dict(upto=41, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Now add a stochastic in blue, and a CCI in yellow, squeezed onto the same scale. Look how "
                              "closely they move together. They peak together, and they bottom together."),
                     dict(upto=41, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="That's because all three are built from the same recent closes. When all three say "
                              "oversold, it isn't three pieces of evidence. It's one opinion, repeated three times."),
                     dict(upto=41, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="The same goes for stacking three moving averages, or MACD with a moving average "
                              "crossover. More lines from the same data feel convincing, but they add very little."),
                 ]),
            dict(id="families", chapter="Indicator families", kind="compare", heading="Indicator families",
                 cols=["", "Question it answers", "Examples"],
                 rows=[["Levels", "Where might price react?", "Pivots, Fibonacci, VWAP"],
                       ["Trend", "Which way, and how strong?", "Moving averages, ADX, Supertrend"],
                       ["Momentum", "How fast is it moving?", "RSI, stochastic, CCI, MACD"],
                       ["Volatility", "How big are the moves?", "ATR, Bollinger Bands"],
                       ["Volume", "How much participation?", "OBV, MFI, CMF"]],
                 segs=[
                     dict(rows=0, say="A better way to think about indicators is in families. Each family answers a "
                                      "different question."),
                     dict(rows=1, say="Levels ask where price might react: pivots, Fibonacci levels and VWAP."),
                     dict(rows=2, say="Trend tools ask which way price is going, and how strongly: moving averages, ADX "
                                      "and Supertrend."),
                     dict(rows=3, say="Momentum tools ask how fast price is moving: RSI, the stochastic, CCI, and MACD."),
                     dict(rows=4, say="Volatility tools ask how big the moves are: ATR and Bollinger Bands."),
                     dict(rows=5, say="And volume tools ask how much participation there is: OBV, MFI and CMF. Two "
                                      "tools from the same family mostly repeat each other. Tools from different "
                                      "families can add something new."),
                 ]),
            dict(id="confluence", chapter="Real confluence", kind="pattern", fixed=True, heading="Real confluence",
                 path=_visible(_CONF_PATH), noise=0.015, marks=_conf_marks(_CONF_PATH) + [
                     {"kind": "arrow", "at": 27, "where": "high", "text": "BUYERS RETURN", "dx": 5, "dy": 0.2,
                      "color": "up", "phase": 4}],
                 segs=[
                     dict(upto=26, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Confluence means several different reasons pointing to the same area. Here's an "
                              "illustrative chart. First, a level: price broke above an old high, and has now pulled "
                              "back to it."),
                     dict(upto=26, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Second, the trend. A sketch of a twenty period EMA is still rising, and the pullback has "
                              "come back to it, near the same level."),
                     dict(upto=26, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Third, momentum. A sketch of RSI cooled from above seventy to the mid fifties during the "
                              "pullback. It reset, but stayed above fifty."),
                     dict(upto=28, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Then a strong candle closes up from the zone. A level, a trend and momentum: three "
                              "different families, telling one story."),
                     dict(upto=39, phase=5, label="ILLUSTRATIVE SKETCH",
                          say="Here, the trend continued. But confluence only improves the odds, it doesn't decide them. "
                              "The stop still goes below the zone, and many setups like this still fail."),
                 ]),
            dict(id="clutter", chapter="Confluence vs clutter", kind="cards", heading="Confluence vs clutter", segs=[
                dict(say="So where is the line between confluence and clutter?", show=None),
                dict(say="Confluence is a few reasons from different families, that you decided on before you looked "
                         "at the trade.", show="Confluence: few, different, decided first"),
                dict(say="Clutter is eight lines on a chart. With that many, one of them almost always agrees with "
                         "whatever you already want to do.", show="Clutter: one line always agrees"),
                dict(say="Clutter also means conflict. Some lines say buy, some say sell, and you freeze, or pick the "
                         "ones you like.", show="Clutter: conflicting signals, frozen trader"),
                dict(say="And price gets hidden. When the chart is full of lines, it's hard to see the swings and "
                         "levels that matter most.", show="Too many lines hide the price"),
                dict(say="A useful rule of thumb: if you can't say in one sentence why each indicator is on your chart, "
                         "remove it.", show="Can't explain it in one sentence? Remove it."),
            ]),
            dict(id="repaint", chapter="Repainting", kind="cards", heading="Repainting", segs=[
                dict(say="Now the honest limits. The first is repainting.", show=None),
                dict(say="An indicator repaints when its past values or signals change after the fact. The chart you "
                         "see today isn't what a trader saw at the time.", show="REPAINTING: past signals change later"),
                dict(say="The mildest case is the live candle. Its RSI or moving average moves until the candle "
                         "closes. A signal at mid-candle can disappear by the close.",
                     show="Live candle: values move until the close"),
                dict(say="Some tools need future candles to confirm a swing high or low, like zigzag lines. The mark "
                         "appears later, but it's drawn back in time.", show="Some marks are drawn back in time"),
                dict(say="Higher timeframe values on a lower timeframe chart can also change until the bigger candle "
                         "closes.", show="Higher timeframe values aren't final yet"),
                dict(say="A simple test: watch the indicator in bar replay, candle by candle. If old signals move or "
                         "vanish, it repaints. Base decisions on closed candles.",
                     show="Test in replay. Use closed candles."),
            ]),
            dict(id="lookahead", chapter="Look-ahead bias", kind="cards", heading="Look-ahead bias", segs=[
                dict(say="The second limit is look-ahead bias.", show=None),
                dict(say="Look-ahead bias means using information in a test that you couldn't have known at the time.",
                     show="LOOK-AHEAD: using what you couldn't know"),
                dict(say="For example, a test that buys at a candle's open, because that same candle closed above a "
                         "moving average. At the open, the close didn't exist yet.",
                     show="Buying at the open because of the close"),
                dict(say="Or a rule that buys at the day's low. You only know which price was the low after the day is "
                         "over.", show="Buying 'at the low of the day'"),
                dict(say="Backtests with look-ahead bias look amazing, and then fail in real time. If a result looks too "
                         "good, check for this first.", show="Too good to be true? Check this first."),
                dict(say="Bar replay helps, because it hides the future. Make each decision with only the candles you "
                         "can see.", show="Bar replay hides the future"),
            ]),
            dict(id="overfit", chapter="Overfitting settings", kind="flow", fixed=True,
                 heading="Overfitting (example numbers)",
                 nodes=[("Tune", "3 settings × 10 choices"), ("Search", "1,000 combinations"),
                        ("Best", "Fits the past"), ("New data", "Results fade"), ("Fix", "Test on unseen data")],
                 segs=[
                     dict(upto=0, say="The third limit is overfitting. Say a rule has three settings, for example an RSI "
                                      "length, an oversold level and a moving average length, and you try ten choices "
                                      "for each."),
                     dict(upto=1, say="Ten times ten times ten is one thousand combinations. With that many tries, some "
                                      "will look great on past charts purely by luck."),
                     dict(upto=2, say="You pick the best one. It fits the past almost perfectly, including all its "
                                      "random wiggles."),
                     dict(upto=3, say="Then you use it on new data, and the results fade, or turn into losses. The "
                                      "settings were fitted to noise, not to anything that repeats."),
                     dict(upto=4, say="A fairer test: choose settings on older charts, then check them once on newer "
                                      "charts you haven't looked at. Then demo trade before any real money."),
                     dict(upto=4, note="Common default settings + few rules = less to overfit.",
                          say="This is also why common default settings and simple rules are a sensible place to "
                              "start. Fewer choices means fewer ways to fool yourself."),
                 ]),
            dict(id="checklist", chapter="A clean-chart checklist", kind="cards", heading="A clean-chart checklist",
                 segs=[
                     dict(say="Here's a simple checklist for a clean chart. It's a starting point to test, not a rule "
                              "that wins on its own.", show=None),
                     dict(say="One. Price first. Mark the trend, the swings, and the key support and resistance levels.",
                          show="1. Price first: trend, swings, levels"),
                     dict(say="Two. At most one trend tool, like a moving average.", show="2. At most one trend tool"),
                     dict(say="Three. At most one momentum or volume tool, from a different family.",
                          show="3. At most one momentum or volume tool"),
                     dict(say="Four. For each one, know what it measures, how much it lags, and your exact settings. "
                              "Check your platform's settings and write them down.",
                          show="4. Know what it measures, and its lag"),
                     dict(say="Five. Decide on closed candles only, and test with bar replay so the future is hidden.",
                          show="5. Closed candles, tested in replay"),
                     dict(say="And six. Stop and size come from your risk rule, not from any indicator.",
                          show="6. Risk rule sets the stop and size"),
                 ]),
            dict(id="section", chapter="The section in review", kind="cards", heading="The section in review", segs=[
                dict(say="This is the last lesson of the Indicators and Tools section, so let's look back at what you've "
                         "learned.", show=None),
                dict(say="Moving averages and VWAP, to read trend and the average price.",
                     show="Moving averages and VWAP"),
                dict(say="RSI, MACD, the stochastic, CCI, Williams percent R and rate of change, to read momentum.",
                     show="RSI, MACD, stochastic, CCI, %R, ROC"),
                dict(say="ATR and the bands and channels, to read volatility. And ADX, Supertrend, SAR and the Ichimoku "
                         "cloud, to read trends.", show="ATR, bands, ADX, Supertrend, SAR, Ichimoku"),
                dict(say="OBV, MFI and CMF for volume, and Fibonacci and pivot points for levels.",
                     show="OBV, MFI, CMF, Fibonacci and pivots"),
                dict(say="Every one of them lags, and none of them works every time. Used well, they're tools to "
                         "describe the chart, not machines that predict it.", show="Tools to describe, not to predict"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The last 5 closes are 100, 100, 100, 100 and 110. What is the 5-period SMA?",
                          options=["102", "105", "110"], answer=0, tag="DO THE MATH"),
                     dict(text="RSI, stochastic and CCI all say oversold. How many independent opinions?",
                          options=["Three", "Really just one", "None"], answer=1, tag="REDUNDANT?"),
                     dict(text="Which of these is look-ahead bias?",
                          options=["Entering at the open because of that candle's close", "Using closed candles only",
                                   "Testing on a demo account"], answer=0, tag="LOOK-AHEAD BIAS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The last five closes are one hundred, one hundred, one hundred, "
                             "one hundred, and one hundred and ten. What is the five period simple moving average? A, "
                             "one hundred and two. B, one hundred and five. Or C, one hundred and ten.",
                          "The answer is A, one hundred and two.",
                          "The five closes add up to five hundred and ten. Divided by five, that's one hundred and two. "
                          "Price is at one hundred and ten, but the average is still catching up. That's lag.") +
                       _q(1, "Question two. RSI, the stochastic and CCI all say oversold. How many independent opinions "
                             "is that? A, three. B, really just one. Or C, none.",
                          "The answer is B, really just one.",
                          "All three are momentum tools built from the same recent closes, so they usually agree. It's "
                          "one opinion, repeated three times.") +
                       _q(2, "Question three. Which of these is look-ahead bias? A, entering at the open because of that "
                             "same candle's close. B, using closed candles only. Or C, testing on a demo account.",
                          "The answer is A.",
                          "At the open, that candle's close didn't exist yet. A test that uses it is using information "
                          "you couldn't have had.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Every indicator lags, because it's built from past prices. A five period average took five "
                         "candles to catch up.", show="Every indicator lags"),
                dict(say="Short settings are faster but noisier. Long settings are calmer but later.",
                     show="Fast and noisy, or calm and late"),
                dict(say="Tools from the same family repeat each other. Real confluence combines a level, a trend and "
                         "momentum.", show="Confluence = different families"),
                dict(say="Watch out for repainting, look-ahead bias and overfitted settings.",
                     show="Repainting, look-ahead, overfitting"),
                dict(say="Keep the chart clean, test on past charts and a demo first, and let your risk rule set the "
                         "stop.", show="Clean chart, test first, risk first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="That completes the Indicators and Tools section. Next, we start a new section on futures, with "
                         "index futures: NQ and MNQ, and ES and MES.", show="Next: Index Futures: NQ/MNQ and ES/MES"),
                dict(say="It's the first lesson of the Futures Trading playlist.",
                     show="New playlist: Futures Trading"),
                dict(say="Thanks for watching, and see you in the first Futures Trading lesson.", show="See you in Futures lesson 1"),
            ]),
        ]),
}
