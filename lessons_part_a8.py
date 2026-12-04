"""lessons_part_a8.py - A-29 to A-33 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

INDICATORS = "Indicators & Tools"


# ------------------------------------------------------------------ indicator sketch helpers
# The indicator lines in these lessons are hand-made SKETCHES: they are worked out from the waypoint
# path (no noise), so they follow the candles closely but not tick for tick. The narration says so.
def _interp(path):
    """Closes along the waypoints (no noise)."""
    out = []
    for (x0, y0, *_), (x1, y1, *_) in zip(path, path[1:]):
        for x in range(x0, x1):
            out.append(y0 + (y1 - y0) * (x - x0) / (x1 - x0))
    out.append(path[-1][1])
    return out


def _wig(c, amp=0.012):
    """A small fixed wiggle, so momentum sketches don't sit flat at their extremes."""
    pat = [0.0, 1.0, -0.6, 0.4, -1.0, 0.7, -0.3]
    return [v + amp * pat[i % len(pat)] for i, v in enumerate(c)]


def _line(pts, color, phase, label=None, until=None, step=1, dashed=False):
    """Seg marks joining (x, y) points; the label sits after the last point."""
    pts = [p for i, p in enumerate(pts) if i % step == 0 or i == len(pts) - 1]
    out = []
    for i, ((xa, ya), (xb, yb)) in enumerate(zip(pts, pts[1:])):
        m = {"kind": "seg", "x0": xa, "y0": round(ya, 3), "x1": xb, "y1": round(yb, 3), "color": color,
             "phase": phase}
        if dashed:
            m["dashed"] = True
        if until:
            m["until"] = until
        if label and i == len(pts) - 2:
            m["label"] = label
        out.append(m)
    return out


def _vwap(path, start=0, vol=None):
    """(x, vwap) from candle `start` on, using the closes and relative volumes [(x, multiplier)]."""
    c = _interp(path)
    vols = [1.0] * len(c)
    for x, m in (vol or []):
        vols[x] = m
    out, s, v = [], 0.0, 0.0
    for i in range(start, len(c)):
        s += c[i] * vols[i]
        v += vols[i]
        out.append((i, s / v))
    return out


def _rsi(c, n=14):
    """Wilder's RSI of a list of closes."""
    g = [0.0] + [max(0.0, b - a) for a, b in zip(c, c[1:])]
    lo = [0.0] + [max(0.0, a - b) for a, b in zip(c, c[1:])]
    ag, al, out = sum(g[1:n + 1]) / n, sum(lo[1:n + 1]) / n, []
    for i in range(len(c)):
        if i > n:
            ag, al = (ag * (n - 1) + g[i]) / n, (al * (n - 1) + lo[i]) / n
        out.append(100.0 if al == 0 else 100 - 100 / (1 + ag / al))
    return out


def _warm(path, warm=20, amp=0.012):
    """Closes with a quiet sideways warm-up in front (so the sketch starts settled) and a small wiggle."""
    c = _interp(path)
    return _wig([c[0]] * warm + c, amp), warm


def _rsi_vals(path):
    c, w = _warm(path)
    return _rsi(c)[w:]


def _py(v, lo=10, hi=90, y0=0.02, y1=0.36):
    """Oscillator value -> y inside the lower panel of a chart (price sits above 0.45)."""
    return y0 + (v - lo) / (hi - lo) * (y1 - y0)


def _panel(n, title, levels, phase, lo=10, hi=90):
    """Dashed level lines and a title for an oscillator drawn under the candles."""
    m = [{"kind": "text", "x": -0.5, "y": 0.40, "text": title, "color": "accent", "ha": "left", "size": 20,
          "phase": phase}]
    for v, lab in levels:
        m.append({"kind": "hline", "y": round(_py(v, lo, hi), 3), "x1": n - 0.5, "label": lab, "color": "muted",
                  "dashed": True, "phase": phase})
    return m


def _rsi_marks(path, phase=2, color="accent"):
    r = _rsi_vals(path)
    return (_panel(len(r), "RSI 14 (SKETCH)", [(70, "70"), (30, "30")], phase) +
            _line([(i, _py(v)) for i, v in enumerate(r)], color, phase))


def _rsi_at(path, x):
    return round(_py(_rsi_vals(path)[x]), 3)


def _rsi_part(path, a, b, phase, color="accent"):
    """Only candles a..b of the RSI sketch, so the line can grow with the candles."""
    r = _rsi_vals(path)
    return _line([(i, _py(r[i])) for i in range(a, b + 1)], color, phase)


def _ema(v, n):
    k, out = 2.0 / (n + 1), [v[0]]
    for x in v[1:]:
        out.append(out[-1] + k * (x - out[-1]))
    return out


_MZ, _MS = 0.14, 3.0           # MACD panel: zero line y, and y per price unit (same scale on every chart)


def _macd_vals(path):
    """(MACD line, signal line) of a 12/26/9 MACD on the sketch closes."""
    c, w = _warm(path, 30)
    m = [a - b for a, b in zip(_ema(c, 12), _ema(c, 26))]
    s = _ema(m, 9)
    return m[w:], s[w:]


def _macd_marks(path, p_line, p_sig, p_hist, a=0, b=None, title=True):
    """MACD (blue), signal (yellow) and histogram bars for candles a..b, revealed at the given phases."""
    m, s = _macd_vals(path)
    b = len(m) - 1 if b is None else b
    out = []
    if title:
        out += [{"kind": "text", "x": -0.5, "y": 0.40, "text": "MACD 12/26/9 (SKETCH)", "color": "accent",
                 "ha": "left", "size": 20, "phase": p_line},
                {"kind": "hline", "y": _MZ, "x1": len(m) - 0.5, "label": "0", "color": "muted", "dashed": True,
                 "phase": p_line}]
    out += _line([(i, _MZ + m[i] * _MS) for i in range(a, b + 1)], "entry", p_line)
    out += _line([(i, _MZ + s[i] * _MS) for i in range(a, b + 1)], "accent", p_sig)
    for i in range(a, b + 1):
        h = m[i] - s[i]
        out.append({"kind": "seg", "x0": i, "y0": _MZ, "x1": i, "y1": round(_MZ + h * _MS, 3),
                    "color": "up" if h >= 0 else "down", "phase": p_hist})
    return out


def _hist_at(path, x):
    m, s = _macd_vals(path)
    return round(_MZ + (m[x] - s[x]) * _MS, 3)


def _sma(v, n):
    return [sum(v[max(0, i - n + 1):i + 1]) / len(v[max(0, i - n + 1):i + 1]) for i in range(len(v))]


def _boll(path, n=20, k=2.0):
    """(x, middle, upper, lower) of 20, 2 Bollinger Bands on the sketch closes, from candle n-1 on."""
    c = _wig(_interp(path))
    out = []
    for i in range(n - 1, len(c)):
        w = c[i - n + 1:i + 1]
        m = sum(w) / n
        sd = (sum((x - m) ** 2 for x in w) / n) ** 0.5
        out.append((i, m, m + k * sd, m - k * sd))
    return out


def _steps(pts):
    """A staircase through (x, y) points: flat to the next x, then straight up or down."""
    out = [pts[0]]
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        out += [(xb, ya), (xb, yb)]
    return out


def _donchian_upper(path, start, level, x_from):
    """Upper Donchian sketch: flat at `level` until price closes above it, then the running high."""
    c, run, pts = _interp(path), level, [(start, level)]
    for i in range(x_from, len(c)):
        run = max(run, round(c[i] + 0.025, 3))
        pts.append((i, run))
    return _steps(pts)


def _stoch_vals(path, n=14):
    """Slow stochastic 14, 3, 3 on the sketch (high/low = close +/- 0.02): (%K, %D)."""
    c, w = _warm(path)
    hi, lo = [x + 0.02 for x in c], [x - 0.02 for x in c]
    k = []
    for i in range(len(c)):
        hh, ll = max(hi[max(0, i - n + 1):i + 1]), min(lo[max(0, i - n + 1):i + 1])
        k.append(100 * (c[i] - ll) / (hh - ll) if hh > ll else 50.0)
    ks = _sma(k, 3)
    return ks[w:], _sma(ks, 3)[w:]


def _stoch_marks(path, p_k, p_d, title="STOCH 14,3,3 (SKETCH)"):
    k, d = _stoch_vals(path)
    return (_panel(len(k), title, [(80, "80"), (20, "20")], p_k, 0, 100) +
            _line([(i, _py(v, 0, 100)) for i, v in enumerate(k)], "entry", p_k) +
            _line([(i, _py(v, 0, 100)) for i, v in enumerate(d)], "accent", p_d))


def _srsi_marks(path, p_rsi, p_s, n=14):
    """RSI 14 (muted) and a stochastic RSI (14, smoothed 3) of it (blue), on one 0..100 panel."""
    c, w = _warm(path, 40)
    r = _rsi(c)
    s = []
    for i in range(len(r)):
        win = r[max(0, i - n + 1):i + 1]
        hh, ll = max(win), min(win)
        s.append(100 * (r[i] - ll) / (hh - ll) if hh > ll else 50.0)
    s, r = _sma(s, 3)[w:], r[w:]
    return (_panel(len(r), "RSI 14 AND STOCH RSI (SKETCH)", [(80, "80"), (20, "20")], p_rsi, 0, 100) +
            _line([(i, _py(v, 0, 100)) for i, v in enumerate(r)], "muted", p_rsi, label="RSI") +
            _line([(i, _py(v, 0, 100)) for i, v in enumerate(s)], "entry", p_s))


# ------------------------------------------------------------------ A-29 charts
_VW_PATH = [[0, 0.5], [4, 0.4], [12, 0.72], [17, 0.55], [19, 0.6], [26, 0.82], [29, 0.74], [33, 0.8], [35, 0.77]]
_VW_VOL = [[0, 2.5], [1, 1.8], [2, 1.5], [12, 1.5], [17, 1.4], [18, 1.6]]
_AV_PATH = [[0, 0.62], [4, 0.52], [6, 0.56], [10, 0.25], [15, 0.52], [19, 0.66], [24, 0.5], [26, 0.55], [33, 0.82],
            [35, 0.78]]
_CF_PATH = [[0, 0.52], [3, 0.59], [5, 0.54], [8, 0.6], [10, 0.55], [14, 0.6], [16, 0.565], [19, 0.72], [23, 0.6],
            [25, 0.64], [31, 0.82], [34, 0.78]]
_CF_VOL = [[19, 1.8], [23, 1.3]]
_CH_PATH = [[0, 0.5], [3, 0.6], [6, 0.42], [9, 0.58], [12, 0.44], [15, 0.6], [18, 0.43], [21, 0.57], [24, 0.45],
            [27, 0.59], [30, 0.44], [33, 0.55], [35, 0.5]]

# ------------------------------------------------------------------ A-30 charts (RSI sketches from _rsi_vals)
# _RS_PATH: RSI ~84 at candle 11 (above 70), ~29 at candle 24 (around 30).  _OB_PATH: RSI above 70 almost all
# the way up.  _BD_PATH: highs 0.76 / 0.80 / 0.85 at candles 11 / 19 / 31, RSI ~82 / 74 / 69 = two bearish
# divergences before the fall.  _UD_PATH: lows 0.60 / 0.52 at candles 12 / 23, RSI ~16 / 26 = bullish divergence.
_RS_PATH = [[0, 0.55], [3, 0.52], [11, 0.88], [14, 0.8], [16, 0.82], [24, 0.45], [27, 0.54], [29, 0.5], [35, 0.64]]
_OB_PATH = [[0, 0.48], [6, 0.6], [8, 0.58], [14, 0.72], [16, 0.7], [22, 0.84], [24, 0.82], [30, 0.95], [32, 0.93],
            [35, 0.97]]
_BD_PATH = [[0, 0.48], [3, 0.45], [11, 0.76], [14, 0.68], [19, 0.8], [24, 0.64], [31, 0.85], [34, 0.76], [35, 0.78],
            [38, 0.55]]
_UD_PATH = [[0, 0.9], [3, 0.93], [12, 0.6], [16, 0.72], [23, 0.52], [26, 0.64], [28, 0.61], [35, 0.9]]

# ------------------------------------------------------------------ A-31 charts (MACD sketches from _macd_vals)
# _MC_PATH: MACD above zero in the rally, crosses below in the fall.  _MF_PATH: histogram shrinks after candle 8
# and turns negative at candle 23 (cross down), then the trend carries on = a false signal.
# _BD_PATH (from A-30): histogram peaks ~2.9 / 1.2 / 0.5 (x100) at candles 11 / 19 / 31 while price makes higher
# highs.  _CH_PATH (from A-29): MACD tangled around zero.
_MC_PATH = [[0, 0.5], [3, 0.47], [12, 0.8], [15, 0.74], [18, 0.82], [27, 0.5], [30, 0.56], [32, 0.52], [38, 0.64]]
_MF_PATH = [[0, 0.45], [8, 0.7], [10, 0.66], [16, 0.78], [19, 0.74], [23, 0.8], [26, 0.76], [35, 0.95]]

# ------------------------------------------------------------------ A-32 charts (stochastic sketches)
# _SR_PATH: a range 0.5-0.8; %K ~85-90 at the tops (candles 4, 14, 24), ~10-20 at the lows (9, 19, 29), and
# %K crosses above %D at candles 11 and 21 (just after the lows).  _OB_PATH (A-30): %K above 80 almost all the
# way.  _SS_PATH: steady uptrend; RSI stays ~55-77 while stoch RSI swings from ~100 down to ~21 (candle 25).
_SR_PATH = [[0, 0.6], [4, 0.8], [9, 0.5], [14, 0.8], [19, 0.5], [24, 0.8], [29, 0.5], [33, 0.66], [35, 0.62]]
_SS_PATH = [[0, 0.5], [5, 0.6], [8, 0.56], [13, 0.68], [16, 0.63], [21, 0.76], [24, 0.7], [29, 0.84], [32, 0.79],
            [35, 0.86]]

# ------------------------------------------------------------------ A-33 charts
# _BB_PATH: a range that gets quieter (band width ~0.165 at candle 19 -> ~0.095 at 32 = squeeze), then a breakout
# (width ~0.53 by candle 44 = expansion) with price riding the upper band.  _DC_PATH: range high 0.70 (candle 8),
# low 0.50 (candle 14); the first close above 0.70 is candle 23 = the Donchian breakout.
_BB_PATH = [[0, 0.5], [3, 0.64], [6, 0.48], [9, 0.62], [12, 0.5], [15, 0.6], [18, 0.52], [21, 0.59], [24, 0.54],
            [27, 0.58], [29, 0.55], [31, 0.57], [37, 0.84], [39, 0.8], [44, 0.92]]
_DC_PATH = [[0, 0.55], [4, 0.66], [8, 0.7], [14, 0.5], [18, 0.66], [20, 0.6], [24, 0.78], [26, 0.74], [33, 0.92],
            [35, 0.9]]


LESSONS = {
    # ------------------------------------------------------------------ A-29  (topics 243, 244)
    "a29_vwap_anchored_vwap": dict(
        code="A-29", track="A", topics=[243, 244], playlist=INDICATORS,
        title="VWAP and Anchored VWAP",
        titles=["VWAP and Anchored VWAP Explained for Beginners (How It's Calculated, With Examples)",
                "What Is VWAP? Volume Weighted Average Price and Anchored VWAP, Step by Step (Lesson 29)",
                "VWAP vs Anchored VWAP: How Traders Read Them, and Where They Fail"],
        thumb=("VWAP", "& ANCHORED", "VWAP"), thumb_tag="INDICATORS LESSON 29",
        thumb_setup="sr_bounce", panel_tag="INDICATORS\nlesson 29",
        level="Indicators & Tools - lesson 29", seo_setup=None,
        extra_tags=["vwap explained", "anchored vwap", "volume weighted average price", "how to calculate vwap",
                    "vwap for beginners", "vwap vs moving average", "anchored vwap explained",
                    "intraday indicators", "beginner trading course"],
        hashtags=["#vwap", "#technicalanalysis", "#daytrading", "#learntotrade"],
        summary=("Lesson 29 of the ShinobiMaster Trading Academy, in the Indicators & Tools playlist. Learn what "
                 "VWAP, the volume weighted average price, really is, and work it out by hand from three candles "
                 "with example numbers. See how to read price above and below VWAP, why it resets every session "
                 "and slows down as the day goes on, and how anchored VWAP lets you start the same calculation "
                 "from any candle you choose. Then see honestly where VWAP fails, and how it can support, not "
                 "replace, your price levels. Includes a quiz."),
        objectives=["What VWAP is, and why volume matters",
                    "VWAP worked out by hand from 3 candles",
                    "Reading price above and below VWAP",
                    "Session resets, settings, and VWAP vs an MA",
                    "Anchored VWAP and how to choose an anchor",
                    "VWAP with price levels, failures, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Two candles can move the same distance, but one might trade ten times more shares "
                              "than the other. Should they count the same?"),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="A normal moving average says yes. VWAP says no. It gives more weight to the prices "
                              "where more trading actually happened."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back. Today you'll learn VWAP and anchored VWAP: how they're calculated by "
                              "hand, how traders read them, and where they let you down."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what VWAP is, and why volume matters.", show="What VWAP is, and why volume matters"),
                dict(say="Then we'll calculate VWAP by hand from three candles.", show="VWAP by hand, from 3 candles"),
                dict(say="Next, how to read price above and below VWAP, and why it resets every session.",
                     show="Reading VWAP, and session resets"),
                dict(say="Then anchored VWAP, where you choose the starting candle yourself.",
                     show="Anchored VWAP and choosing an anchor"),
                dict(say="And finally, using VWAP with price levels, where it fails, and a quiz.",
                     show="VWAP with levels, failures, and a quiz"),
            ]),
            dict(id="whatis", chapter="What is VWAP?", kind="cards", heading="What is VWAP?", segs=[
                dict(say="VWAP stands for volume weighted average price.", show="VWAP = Volume Weighted Average Price"),
                dict(say="Volume, as you saw in the gaps and volume lesson, is how much was traded. VWAP is the "
                         "average price of the session, where every price is weighted by how much traded there.",
                     show="Average price, weighted by volume"),
                dict(say="Prices where lots of trading happened pull the line strongly. Prices where very little "
                         "traded hardly move it.", show="Busy prices pull hard, quiet prices barely"),
                dict(say="Think of it as the average price paid by everyone who traded so far today. Some traders "
                         "use it as a rough idea of fair value for the session.",
                     show="Roughly: the average price paid today"),
                dict(say="Large traders sometimes use VWAP as a benchmark, to judge whether they bought or sold at "
                         "a good price compared with the day's average.", show="Also used as a benchmark for fills"),
                dict(say="Like every indicator, it's built from the past. It tells you where trading has happened, "
                         "not where price will go next.", show="Built from the past, like every indicator"),
            ]),
            dict(id="byhand", chapter="VWAP from 3 candles", kind="flow", fixed=True, heading="VWAP from 3 candles",
                 nodes=[("Typical", "(H + L + C) ÷ 3"), ("× Volume", "1,000 + 3,600 + 1,100"),
                        ("Add up", "5,700 and 500"), ("Divide", "5,700 ÷ 500 = 11.4"), ("Compare", "Plain average: 11")],
                 segs=[
                     dict(upto=0, say="Let's calculate VWAP by hand, with example numbers. First, each candle gets a "
                                      "typical price: the high, plus the low, plus the close, divided by three."),
                     dict(upto=0, say="For example, a candle with a high of ten point six, a low of nine point five "
                                      "and a close of nine point nine has a typical price of thirty divided by three, "
                                      "which is ten."),
                     dict(upto=1, say="Our three example candles have typical prices of ten, twelve and eleven, with "
                                      "volumes of one hundred, three hundred and one hundred. Multiply each price by "
                                      "its volume: one thousand, three thousand six hundred, and one thousand one "
                                      "hundred."),
                     dict(upto=2, say="Add those up, and you get five thousand seven hundred. The total volume is five "
                                      "hundred."),
                     dict(upto=3, say="Divide five thousand seven hundred by five hundred. The VWAP is eleven point "
                                      "four."),
                     dict(upto=4, note="Heavy volume at 12 pulled VWAP up from 11 to 11.4.",
                          say="A plain average of ten, twelve and eleven would be eleven. VWAP is higher, at eleven "
                              "point four, because three times as much traded at twelve."),
                 ]),
            dict(id="running", chapter="The running VWAP", kind="compare", fixed=True, heading="VWAP candle by candle",
                 cols=["", "Typical price", "Volume", "VWAP so far"],
                 rows=[["Candle 1", "10", "100", "1,000 ÷ 100 = 10.0"], ["Candle 2", "12", "300", "4,600 ÷ 400 = 11.5"],
                       ["Candle 3", "11", "100", "5,700 ÷ 500 = 11.4"], ["Candle 4", "13", "100", "7,000 ÷ 600 ≈ 11.67"]],
                 segs=[
                     dict(rows=0, say="VWAP isn't calculated once. It keeps a running total from the start of the "
                                      "session, and updates on every candle. Same example numbers."),
                     dict(rows=1, say="After the first candle, VWAP is simply that candle's typical price: ten."),
                     dict(rows=2, say="After candle two, the totals are four thousand six hundred and four hundred, so "
                                      "VWAP is eleven point five. The heavy candle pulled it up a long way."),
                     dict(rows=3, say="After candle three, it's eleven point four, the number we worked out before."),
                     dict(rows=4, say="Now candle four has a typical price of thirteen, on a volume of one hundred. "
                                      "VWAP only rises to about eleven point six seven."),
                     dict(rows=4, say="Notice that. As the session goes on, the running totals get bigger, so each new "
                                      "candle moves VWAP less. Late in the day, VWAP becomes slow and steady."),
                 ]),
            dict(id="chart", chapter="VWAP on a chart", kind="pattern", fixed=True, heading="VWAP on a chart",
                 path=_VW_PATH, noise=0.02, volume=True, vol=_VW_VOL,
                 marks=(_line(_vwap(_VW_PATH, 0, _VW_VOL), "accent", 2, label="VWAP", step=2) +
                        [{"kind": "point", "at": 17, "where": "low", "label": "PULLBACK", "phase": 3}]),
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative intraday chart, one trading session, with volume underneath. "
                              "The session opens with heavy volume, dips, and then rallies."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The yellow line is a sketch of VWAP. It starts at the first candle of the session, and "
                              "it rises more and more slowly as the day goes on."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="In the middle of the session, price pulls back to the area of VWAP and turns up "
                              "again. Many intraday traders watch for that kind of reaction."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="But it's an area, not an exact line. On another day, price could slice straight "
                              "through VWAP and keep falling."),
                 ]),
            dict(id="read", chapter="Reading VWAP", kind="compare", heading="Reading VWAP",
                 cols=["", "What it suggests", "What many traders do"],
                 rows=[["Price above a rising VWAP", "Buyers paid up all day", "Look mainly for longs"],
                       ["Price below a falling VWAP", "Sellers in control so far", "Look mainly for shorts, or wait"],
                       ["Price crossing a flat VWAP", "No clear side today", "Trade less, or not at all"]],
                 segs=[
                     dict(rows=0, say="So how do traders read it? Mostly as a quick picture of who's been in control "
                                      "during the session."),
                     dict(rows=1, say="If price holds above a rising VWAP, buyers have been willing to pay more than "
                                      "the day's average. Many traders then look mainly for long trades."),
                     dict(rows=2, say="If price stays below a falling VWAP, sellers have had the upper hand. They look "
                                      "mainly for shorts, or simply wait."),
                     dict(rows=3, say="And if price keeps crossing a flat VWAP, neither side is in control. That's "
                                      "often a day to trade less."),
                     dict(rows=3, say="It's the same idea as the trend filter from the EMA lesson. VWAP describes the "
                                      "session so far. It doesn't tell you when to enter."),
                 ]),
            dict(id="settings", chapter="Resets and settings", kind="cards", heading="Resets and settings", segs=[
                dict(say="A few practical details matter a lot with VWAP.", show=None),
                dict(say="Standard VWAP resets at the start of every session. Yesterday's trading is forgotten, and "
                         "the running totals start again from zero.", show="It resets every session"),
                dict(say="That makes it mainly an intraday tool, used on charts like the one, five or fifteen minute. "
                         "On a daily chart, a session VWAP doesn't tell you much.",
                     show="Mainly for intraday charts"),
                dict(say="Platforms can define the session differently, for example regular hours only, or including "
                         "extended hours. That changes the line, so check your platform's settings.",
                     show="Session start differs: check your settings"),
                dict(say="It needs volume data. In markets without one central exchange, like spot forex, platforms "
                         "often use tick volume instead, so VWAP is only an estimate there.",
                     show="Needs volume: weaker where volume is estimated"),
                dict(say="Some platforms also draw bands above and below VWAP, based on how far price has spread out. "
                         "They're optional extras, with the same limits.", show="Optional bands: same limits"),
            ]),
            dict(id="vsma", chapter="VWAP vs a moving average", kind="compare", heading="VWAP vs a moving average",
                 cols=["", "VWAP", "Moving average"],
                 rows=[["Uses volume?", "Yes, busy prices count more", "No, usually closes only"],
                       ["Where it starts", "Session start (or your anchor)", "Always the last N candles"],
                       ["Over time", "Gets slower all session", "Same speed every candle"],
                       ["Main use", "Intraday reference", "Any timeframe"]],
                 segs=[
                     dict(rows=0, say="It helps to compare VWAP with the moving averages from the last two lessons."),
                     dict(rows=1, say="VWAP uses volume. A busy candle counts more. A normal moving average treats "
                                      "every close the same."),
                     dict(rows=2, say="VWAP starts at a fixed point, the session open, and includes every candle "
                                      "since then. A moving average always uses a sliding window of the last N candles."),
                     dict(rows=3, say="So VWAP gets slower all session, as the totals grow. A moving average reacts "
                                      "at the same speed on every candle."),
                     dict(rows=4, say="And while moving averages are used on every timeframe, session VWAP is mainly "
                                      "an intraday reference. Different tools, different questions."),
                 ]),
            dict(id="anchored", chapter="Anchored VWAP", kind="cards", heading="Anchored VWAP", segs=[
                dict(say="Now the second topic: anchored VWAP.", show=None),
                dict(say="Anchored VWAP is the same calculation, but instead of starting at the session open, you "
                         "choose the starting candle yourself. That candle is called the anchor.",
                     show="Same maths, YOU choose the start"),
                dict(say="From the anchor onwards, it adds up price times volume, and divides by total volume, "
                         "exactly like the three candle example.", show="From the anchor: price × volume ÷ volume"),
                dict(say="It doesn't reset each day, so it works on daily and weekly charts too.",
                     show="No daily reset: works on any timeframe"),
                dict(say="The question it answers is: since that important moment, what's the average price people "
                         "have paid? Are they, on average, in profit or in loss?",
                     show="Since that moment: average price paid?"),
                dict(say="The hard part isn't the maths. It's choosing an anchor that actually means something.",
                     show="The hard part: a meaningful anchor"),
            ]),
            dict(id="avchart", chapter="Anchored VWAP on a chart", kind="pattern", fixed=True,
                 heading="Anchored VWAP on a chart",
                 path=_AV_PATH, noise=0.02,
                 marks=([{"kind": "point", "at": 10, "where": "low", "label": "ANCHOR", "phase": 2}] +
                        _line(_vwap(_AV_PATH, 10), "accent", 3, label="AVWAP", step=2) +
                        [{"kind": "point", "at": 24, "where": "low", "label": "TEST", "phase": 4}]),
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart, say a daily chart. Price falls to a clear swing low, "
                              "and then starts a new rally."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="We anchor the VWAP on the candle that made that swing low. That's the moment the "
                              "buyers took over."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="The yellow line is a sketch of the anchored VWAP from that low. It's the average price "
                              "paid by everyone who traded since then."),
                     dict(upto=36, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Later, price pulls back to the line and holds. Some traders read that as buyers "
                              "defending their average price."),
                     dict(upto=36, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="This one held. Plenty don't. If price had closed well below the line, that would tell "
                              "you the average buyer since the low was now losing money."),
                 ]),
            dict(id="anchors", chapter="Choosing an anchor", kind="compare", heading="Common anchor points",
                 cols=["", "The question it answers"],
                 rows=[["A major swing low", "Are buyers since the low still ahead?"],
                       ["A major swing high", "Are sellers since the top still ahead?"],
                       ["A big gap or news day", "Who's winning since the surprise?"],
                       ["A breakout candle", "Is the breakout holding on average?"]],
                 segs=[
                     dict(rows=0, say="So where do traders anchor it? Here are common choices. Each one asks a "
                                      "slightly different question."),
                     dict(rows=1, say="A major swing low. Are the buyers who came in since the low still ahead, on "
                                      "average?"),
                     dict(rows=2, say="A major swing high. The same question for sellers since the top. In a "
                                      "downtrend, that line often sits above price."),
                     dict(rows=3, say="A big gap or news day. Since the surprise, which side is winning?"),
                     dict(rows=4, say="And a breakout candle. Is the breakout holding, on average, or have the "
                                      "breakout buyers fallen into a loss?"),
                     dict(rows=4, say="Pick the anchor before you look for a signal, and pick obvious points. If you "
                                      "move the anchor around until the line fits, it means nothing."),
                 ]),
            dict(id="level", chapter="VWAP plus a price level", kind="pattern", fixed=True,
                 heading="VWAP plus a price level",
                 path=_CF_PATH, noise=0.02, volume=True, vol=_CF_VOL,
                 marks=([{"kind": "hline", "y": 0.6, "x1": 19, "label": "OLD RESISTANCE", "color": "level", "phase": 1}] +
                        _line(_vwap(_CF_PATH, 0, _CF_VOL), "accent", 2, label="VWAP", step=2) +
                        [{"kind": "point", "at": 23, "where": "low", "label": "RETEST", "phase": 3},
                         {"kind": "hline", "y": 0.645, "x0": 23.5, "x1": 29, "label": "ENTRY", "color": "entry",
                          "phase": 4},
                         {"kind": "hline", "y": 0.565, "x0": 23.5, "x1": 29, "label": "STOP", "color": "stop",
                          "dashed": True, "phase": 4}]),
                 segs=[
                     dict(upto=20, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="This is how VWAP can support your price action, not replace it. In this illustrative "
                              "session, price ranges under resistance, then breaks out on high volume."),
                     dict(upto=20, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Here's the sketch of VWAP. It has been creeping up underneath, towards the old "
                              "resistance level."),
                     dict(upto=24, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Price pulls back to retest the old resistance, like in the breakout and retest "
                              "lessons. And VWAP sits in the same area. Two reasons point to one zone."),
                     dict(upto=26, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="The level gives the plan. Enter as price turns back up, and put the stop below the "
                              "retest and below VWAP, where the idea is clearly wrong."),
                     dict(upto=35, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="This time it worked. Lining things up can make an idea clearer, but it doesn't make it "
                              "certain. The stop is still there for the days it fails."),
                 ]),
            dict(id="fail", chapter="When VWAP fails", kind="pattern", fixed=True, heading="When VWAP fails",
                 path=_CH_PATH, noise=0.02,
                 marks=_line(_vwap(_CH_PATH), "accent", 2, label="VWAP", step=2),
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Now the other side. Here's an illustrative choppy session. Price swings up and down, "
                              "and goes nowhere."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The VWAP sketch is flat, right in the middle. Price crosses it again and again. Every "
                              "cross looks like a signal, and most go nowhere."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Other common failures: big news can blow straight through VWAP. And late in the "
                              "session, VWAP moves so slowly that it may lag far behind price."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="And because so many people watch it, price often pokes just through it, and stops out "
                              "anyone with a tight stop right on the line."),
                 ]),
            dict(id="practice", chapter="Practice routine", kind="flow", heading="Practice routine",
                 nodes=[("Add VWAP", "Intraday chart"), ("Replay", "Many sessions"), ("Mark", "Trend or chop day?"),
                        ("Anchor", "Obvious points only"), ("Note", "Helped or not")],
                 segs=[
                     dict(upto=0, say="Here's a simple way to practise. Add VWAP to an intraday chart, and check which "
                                      "session it resets on."),
                     dict(upto=1, say="Use bar replay to step through many past sessions, not just the pretty ones."),
                     dict(upto=2, say="For each session, note whether price mostly stayed on one side of VWAP, a trend "
                                      "day, or kept crossing it, a chop day."),
                     dict(upto=3, say="Then try anchored VWAP on a daily chart, from obvious swing highs and lows only."),
                     dict(upto=4, say="And write down where the line helped your decisions, and where it only added "
                                      "noise."),
                     dict(upto=4, note="Test on past charts and a demo account first.",
                          say="As always, test on past charts and on a demo account first. VWAP is a reference line, "
                              "not a trading system, and this isn't financial advice."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Typical prices 10, 12, 11 with volumes 100, 300, 100. What is the VWAP?",
                          options=["11.0", "11.4", "12.0"], answer=1, tag="DO THE MATH"),
                     dict(text="When does a standard session VWAP start again from zero?",
                          options=["Every candle", "At each new session", "Never"], answer=1, tag="THE RESET"),
                     dict(text="How is anchored VWAP different?",
                          options=["It ignores volume", "You choose the start candle", "It only uses highs"],
                          answer=1, tag="ANCHORED VWAP"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Three candles have typical prices of ten, twelve and eleven, "
                             "with volumes of one hundred, three hundred and one hundred. What is the VWAP? A, eleven. "
                             "B, eleven point four. Or C, twelve.",
                          "The answer is B, eleven point four.",
                          "Price times volume adds up to five thousand seven hundred. Divided by the total volume of "
                          "five hundred, that's eleven point four.") +
                       _q(1, "Question two. When does a standard session VWAP start again from zero? A, on every "
                             "candle. B, at each new session. Or C, never.",
                          "The answer is B, at each new session.",
                          "Session VWAP keeps running totals from the session open, and resets at the next session. "
                          "Check your platform for which session it uses.") +
                       _q(2, "Question three. What makes anchored VWAP different from session VWAP? A, it ignores "
                             "volume. B, you choose the starting candle. Or C, it only uses highs.",
                          "The answer is B, you choose the starting candle.",
                          "The maths is the same. Anchored VWAP simply starts from a candle you pick, like a swing "
                          "low, and doesn't reset each day.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="VWAP is the average price of the session, weighted by volume. Busy prices count more.",
                     show="VWAP: average price, weighted by volume"),
                dict(say="It's price times volume, added up, divided by total volume, using the typical price of "
                         "each candle.", show="Σ(typical price × volume) ÷ Σ volume"),
                dict(say="Price above a rising VWAP shows buyers in control so far. It resets each session, and gets "
                         "slower as the day goes on.", show="Above or below, resets, slows down"),
                dict(say="Anchored VWAP is the same maths from a candle you choose. Pick obvious anchors.",
                     show="Anchored: same maths, your start candle"),
                dict(say="It whipsaws in chop and lags late in the day. Use it to support your levels, never to "
                         "replace your stop.", show="Supports your levels, never replaces your stop"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll learn RSI, the relative strength index, and RSI divergence.",
                     show="Next: RSI and RSI Divergence"),
                dict(say="Every indicator lesson is in the Indicators and Tools playlist, in order.",
                     show="All lessons: the Indicators & Tools playlist"),
                dict(say="Thanks for watching, and see you in lesson thirty.", show="See you in lesson 30"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-30  (topics 245, 246)
    "a30_rsi_rsi_divergence": dict(
        code="A-30", track="A", topics=[245, 246], playlist=INDICATORS,
        title="RSI and RSI Divergence",
        titles=["RSI Explained for Beginners: How the Relative Strength Index Works (and RSI Divergence)",
                "RSI and RSI Divergence: Calculation, Overbought vs Oversold, and False Signals (Lesson 30)",
                "How to Read RSI Honestly: 70/30, the 50 Line, and Why Divergence Can Last a Long Time"],
        thumb=("RSI", "& RSI", "DIVERGENCE"), thumb_tag="INDICATORS LESSON 30",
        thumb_setup="impulse", panel_tag="INDICATORS\nlesson 30",
        level="Indicators & Tools - lesson 30", seo_setup=None,
        extra_tags=["rsi explained", "relative strength index", "rsi divergence", "how rsi is calculated",
                    "rsi overbought oversold", "bearish divergence", "bullish divergence", "rsi for beginners",
                    "beginner trading course"],
        hashtags=["#rsi", "#technicalanalysis", "#tradingforbeginners", "#learntotrade"],
        summary=("Lesson 30 of the ShinobiMaster Trading Academy, in the Indicators & Tools playlist. Learn what "
                 "the RSI, the relative strength index, actually measures: the size of recent gains compared with "
                 "recent losses. Work it out by hand with example numbers, see Wilder's smoothing, and learn why "
                 "overbought is not a sell signal. Then see bearish and bullish RSI divergence on illustrative "
                 "charts, why divergence can last a long time, and how to use it with price action levels instead "
                 "of on its own. Includes a quiz."),
        objectives=["What RSI measures, and its common settings",
                    "Average gain vs average loss, worked by hand",
                    "Wilder's smoothing in one simple step",
                    "Overbought, oversold, and the 50 line",
                    "Bearish and bullish divergence on a chart",
                    "Using RSI with price levels, failures, quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="impulse", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Price is rising. But is it rising with force, or is it running out of steam? Candles "
                              "alone don't always make that easy to see."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="The RSI is one of the most popular tools for measuring that force. It's also one of "
                              "the most misunderstood."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back. Today you'll learn how RSI is calculated, how to read it honestly, and "
                              "what RSI divergence really tells you, and what it doesn't."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what RSI measures, and its common settings.", show="What RSI measures"),
                dict(say="Then the core idea, average gain against average loss, worked out by hand.",
                     show="Average gain vs loss, by hand"),
                dict(say="Next, overbought, oversold, and why the fifty line matters.",
                     show="Overbought, oversold, and the 50 line"),
                dict(say="Then divergence: what it is, and why it can last a long time.",
                     show="Divergence, and why it can last"),
                dict(say="And finally, using RSI with price levels, where it fails, and a quiz.",
                     show="RSI with levels, failures, and a quiz"),
            ]),
            dict(id="whatis", chapter="What is RSI?", kind="cards", fixed=True, heading="What is RSI?", segs=[
                dict(say="RSI stands for relative strength index. It was introduced by J. Welles Wilder in the "
                         "nineteen seventies.", show="RSI = Relative Strength Index"),
                dict(say="It's a momentum oscillator. Momentum means the speed and force of a move. An oscillator "
                         "is a line that swings between fixed limits, usually drawn in a panel under the chart.",
                     show="A momentum OSCILLATOR, in its own panel"),
                dict(say="RSI always sits between zero and one hundred.", show="Always between 0 and 100"),
                dict(say="It compares the size of recent up moves with the size of recent down moves. Bigger gains "
                         "push it up. Bigger losses push it down.", show="Compares recent gains with recent losses"),
                dict(say="The most common setting is fourteen periods, so fourteen candles on whatever timeframe "
                         "you use. It's a common default, so check your platform's settings.",
                     show="Common default: 14 periods"),
                dict(say="And it uses closing prices only. It says nothing about volume, levels or news.",
                     show="Uses closes only"),
            ]),
            dict(id="byhand", chapter="Gains vs losses, by hand", kind="flow", fixed=True,
                 heading="Gains vs losses, by hand",
                 nodes=[("Changes", "+2, −1, +1, +1, −1"), ("Avg gain", "4 ÷ 5 = 0.8"), ("Avg loss", "2 ÷ 5 = 0.4"),
                        ("RS", "0.8 ÷ 0.4 = 2"), ("RSI", "100 − 100 ÷ 3 ≈ 66.7")],
                 segs=[
                     dict(upto=0, say="Let's work out the idea by hand, with example numbers. To keep it tiny, we'll "
                                      "use five candles instead of fourteen. The closes change by plus two, minus "
                                      "one, plus one, plus one and minus one."),
                     dict(upto=1, say="The gains are two, one and one, which add up to four. Over five candles, the "
                                      "average gain is zero point eight."),
                     dict(upto=2, say="The losses are one and one, which add up to two. The average loss is zero "
                                      "point four. Losses are counted as positive numbers."),
                     dict(upto=3, say="Divide the average gain by the average loss. That's called RS, the relative "
                                      "strength. Zero point eight divided by zero point four is two."),
                     dict(upto=4, say="Then RSI is one hundred, minus one hundred divided by one plus RS. One plus two "
                                      "is three. One hundred divided by three is about thirty three point three. So "
                                      "RSI is about sixty six point seven."),
                     dict(upto=4, note="Gains twice as big as losses: RSI ≈ 66.7.",
                          say="In plain words: recent gains were twice the size of recent losses, so RSI sits well "
                              "above the middle."),
                 ]),
            dict(id="table", chapter="From RS to RSI", kind="compare", fixed=True, heading="From RS to RSI",
                 cols=["", "RS", "RSI"],
                 rows=[["No gains at all", "0", "0"], ["Gains half the losses", "0.5", "About 33.3"],
                       ["Gains equal the losses", "1", "50"], ["Gains twice the losses", "2", "About 66.7"],
                       ["Gains 9 times the losses", "9", "90"]],
                 segs=[
                     dict(rows=0, say="Here's how RS turns into RSI, using the same formula."),
                     dict(rows=1, say="If there were no gains at all, RS is zero, and RSI is zero."),
                     dict(rows=2, say="If gains were half the size of losses, RSI is about thirty three point three."),
                     dict(rows=3, say="If gains and losses were the same size, RS is one, and RSI is exactly fifty, "
                                      "the middle."),
                     dict(rows=4, say="Gains twice the losses gives about sixty six point seven, like our example."),
                     dict(rows=5, say="And gains nine times bigger than losses gives ninety."),
                     dict(rows=5, say="So the formula simply squeezes the balance between gains and losses into a "
                                      "scale from zero to one hundred. Fifty means balanced."),
                 ]),
            dict(id="wilder", chapter="Wilder's smoothing", kind="cards", fixed=True, heading="Wilder's smoothing",
                 segs=[
                     dict(say="Real RSI doesn't start a fresh average on every candle. After the first one, it "
                              "smooths the averages, using Wilder's method.", show="Real RSI smooths the averages"),
                     dict(say="With fourteen periods, the new average gain is the old average gain times thirteen, "
                              "plus today's gain, all divided by fourteen. Losses work the same way.",
                          show="New avg = (old avg × 13 + today) ÷ 14"),
                     dict(say="Example numbers: the old average gain is zero point eight, and today gains two. Zero "
                              "point eight times thirteen is ten point four. Plus two is twelve point four. Divided by "
                              "fourteen, about zero point eight nine.",
                          show="Gain: (0.8 × 13 + 2) ÷ 14 ≈ 0.886"),
                     dict(say="The old average loss is zero point four, and today had no loss. Zero point four times "
                              "thirteen is five point two, divided by fourteen, about zero point three seven.",
                          show="Loss: (0.4 × 13 + 0) ÷ 14 ≈ 0.371"),
                     dict(say="RS is now about two point three eight, and RSI is about seventy point five. One strong "
                              "up candle moved it from about sixty six point seven to about seventy point five.",
                          show="RS ≈ 2.38 → RSI ≈ 70.5"),
                     dict(say="You'll never need to do this by hand. Your platform does it. But now you know RSI is "
                              "just a smoothed balance of gains and losses.", show="A smoothed balance of gains and losses"),
                 ]),
            dict(id="chart", chapter="RSI on a chart", kind="pattern", fixed=True, heading="RSI on a chart",
                 path=_RS_PATH, noise=0.02,
                 marks=(_rsi_marks(_RS_PATH, 2) +
                        [{"kind": "text", "x": 11, "y": 0.415, "text": "ABOVE 70", "color": "up", "size": 20,
                          "phase": 3},
                         {"kind": "text", "x": 24, "y": 0.04, "text": "AROUND 30", "color": "down", "size": 20,
                          "phase": 3}]),
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart. Price rallies hard, then falls hard, and then starts to "
                              "recover."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Underneath is a sketch of a fourteen period RSI, worked out from the shape of this "
                              "chart. The dashed lines mark seventy and thirty."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="During the strong rally, RSI climbs above seventy. Traders call that area overbought. "
                              "During the sharp fall, it drops to around thirty, the area called oversold."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Overbought only means recent gains were much bigger than recent losses. Oversold means "
                              "the opposite. Neither word tells you what price will do next."),
                 ]),
            dict(id="overbought", chapter="Overbought is not a sell", kind="pattern", fixed=True,
                 heading="Overbought is not a sell",
                 path=_OB_PATH, noise=0.02,
                 marks=(_rsi_marks(_OB_PATH, 1) +
                        [{"kind": "point", "at": 6, "where": "high", "label": "ABOVE 70 HERE", "phase": 2},
                         {"kind": "text", "x": 26, "y": 0.56, "text": "RSI STILL ABOVE 70", "color": "accent",
                          "phase": 3}]),
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="This is the most common beginner mistake with RSI. Here's an illustrative strong "
                              "uptrend, with its RSI sketch underneath."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="RSI went above seventy early in the move. A trader who sells short every time RSI is "
                              "overbought would have sold here."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="But price kept climbing, and RSI stayed above seventy for most of the trend. In a "
                              "strong trend, overbought can stay overbought for a long time."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="So a high RSI in an uptrend is often a sign of strength, not a sell signal. The same is "
                              "true for a low RSI in a strong downtrend."),
                 ]),
            dict(id="fifty", chapter="The 50 line", kind="cards", heading="The 50 line", segs=[
                dict(say="Many traders find the middle of RSI more useful than the edges.", show=None),
                dict(say="Above fifty, recent average gains are bigger than recent average losses. Below fifty, "
                         "losses are bigger.", show="Above 50: gains bigger. Below 50: losses bigger."),
                dict(say="In many uptrends, RSI tends to swing in the upper part of the scale, and dips often stop "
                         "somewhere around forty to fifty.", show="Uptrends: dips often hold around 40 to 50"),
                dict(say="In many downtrends, it swings in the lower part, and bounces often stall around fifty to "
                         "sixty.", show="Downtrends: bounces often stall around 50 to 60"),
                dict(say="These are tendencies some traders notice, not rules. But they're a calmer way to read "
                         "momentum than chasing every move above seventy or below thirty.",
                     show="Tendencies, not rules"),
            ]),
            dict(id="divdef", chapter="What is divergence?", kind="cards", heading="What is divergence?", segs=[
                dict(say="Now the second topic: divergence.", show=None),
                dict(say="Divergence is when price and RSI disagree. Price goes one way, and momentum doesn't "
                         "follow.", show="Price and RSI disagree"),
                dict(say="Bearish divergence: price makes a higher high, but RSI makes a lower high. The new push "
                         "up had less force than the last one.", show="BEARISH: price higher high, RSI lower high"),
                dict(say="Bullish divergence: price makes a lower low, but RSI makes a higher low. The new push down "
                         "had less force.", show="BULLISH: price lower low, RSI higher low"),
                dict(say="You may also hear about hidden divergence, which some traders use for trend "
                         "continuation. It's the same idea in reverse, with the same limits.",
                     show="Hidden divergence: same idea, same limits"),
                dict(say="Divergence describes momentum slowing down. It doesn't say when, or even whether, price "
                         "will turn.", show="Slowing momentum, not a turn signal"),
            ]),
            dict(id="bearish", chapter="Bearish divergence", kind="pattern", fixed=True, heading="Bearish divergence",
                 path=_BD_PATH, noise=0.02,
                 marks=(_panel(39, "RSI 14 (SKETCH)", [(70, "70"), (30, "30")], 1) +
                        _rsi_part(_BD_PATH, 0, 20, 1) + _rsi_part(_BD_PATH, 20, 32, 3) + _rsi_part(_BD_PATH, 32, 38, 4) +
                        [{"kind": "seg", "x0": 11, "y0": 0.76, "x1": 19, "y1": 0.8, "color": "stop", "phase": 2},
                         {"kind": "seg", "x0": 11, "y0": _rsi_at(_BD_PATH, 11), "x1": 19, "y1": _rsi_at(_BD_PATH, 19),
                          "color": "stop", "phase": 2},
                         {"kind": "seg", "x0": 19, "y0": 0.8, "x1": 31, "y1": 0.85, "color": "stop", "phase": 3},
                         {"kind": "seg", "x0": 19, "y0": _rsi_at(_BD_PATH, 19), "x1": 31, "y1": _rsi_at(_BD_PATH, 31),
                          "color": "stop", "phase": 3}]),
                 segs=[
                     dict(upto=21, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative uptrend with an RSI sketch. Price makes a high, pulls back, and "
                              "then makes a higher high."),
                     dict(upto=21, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="But RSI made a lower high. Price went higher with less force. That's bearish "
                              "divergence. Many beginners would sell short right here."),
                     dict(upto=33, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Look what happened next. Price pulled back and then made yet another higher high, and "
                              "RSI made yet another lower high. A second divergence. An early short would have been "
                              "stopped out or sat through a painful move."),
                     dict(upto=39, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Only after that did price finally fall. The divergence was a warning that momentum was "
                              "fading. It didn't tell you when the turn would come."),
                 ]),
            dict(id="lasts", chapter="Divergence can last", kind="cards", heading="Divergence can last", segs=[
                dict(say="This is the most important thing to remember about divergence.", show=None),
                dict(say="Divergence can last a long time. Price can keep making new highs for many swings while RSI "
                         "makes lower and lower highs.", show="It can last for many swings"),
                dict(say="In a strong trend, momentum often slows without the trend ending. The trend just moves "
                         "more calmly.", show="Slowing is not the same as ending"),
                dict(say="Divergence on a one minute chart can mean very little on the daily chart. Check the "
                         "bigger picture, as in the multi-timeframe lesson.", show="Small timeframes: small meaning"),
                dict(say="And divergence is easy to see after the fact. In real time, you don't know which "
                         "divergence will be the last one.", show="Easy in hindsight, hard in real time"),
                dict(say="So treat divergence as a reason to pay attention, and maybe tighten your plan, not as a "
                         "reason to enter on its own.", show="A reason to pay attention, not to enter"),
            ]),
            dict(id="bullish", chapter="Bullish divergence + price", kind="pattern", fixed=True,
                 heading="Bullish divergence + price",
                 path=_UD_PATH, noise=0.02,
                 marks=(_panel(36, "RSI 14 (SKETCH)", [(70, "70"), (30, "30")], 1) +
                        _rsi_part(_UD_PATH, 0, 24, 1) + _rsi_part(_UD_PATH, 24, 31, 4) + _rsi_part(_UD_PATH, 31, 35, 5) +
                        [{"kind": "seg", "x0": 12, "y0": 0.6, "x1": 23, "y1": 0.52, "color": "up", "phase": 2},
                         {"kind": "seg", "x0": 12, "y0": _rsi_at(_UD_PATH, 12), "x1": 23, "y1": _rsi_at(_UD_PATH, 23),
                          "color": "up", "phase": 2},
                         {"kind": "hline", "y": 0.72, "x0": 15, "x1": 32, "label": "MINOR HIGH", "color": "level",
                          "phase": 3},
                         {"kind": "hline", "y": 0.735, "x0": 30.5, "x1": 35, "label": "ENTRY", "color": "entry",
                          "phase": 4},
                         {"kind": "hline", "y": 0.5, "x0": 22, "x1": 35, "label": "STOP", "color": "stop",
                          "dashed": True, "phase": 4}]),
                 segs=[
                     dict(upto=24, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Now the bullish side, used together with price action. In this illustrative downtrend, "
                              "price makes a low, bounces, and then makes a lower low."),
                     dict(upto=24, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="RSI made a higher low. The second push down had less force. That's bullish divergence. "
                              "But on its own, it's only a warning."),
                     dict(upto=24, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="So we wait for price itself to change. The level that matters is the minor high "
                              "between the two lows. A close above it would break the pattern of lower highs."),
                     dict(upto=31, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Price closes above the minor high. Now price and RSI agree. The entry goes above that "
                              "level, and the stop below the second low, where the idea is clearly wrong."),
                     dict(upto=36, phase=5, label="ILLUSTRATIVE SKETCH",
                          say="Notice how far away that stop is. Waiting for confirmation often means a wider stop, so "
                              "your position must be smaller for the same risk. And many times, the break fails."),
                 ]),
            dict(id="steps", chapter="RSI with price levels", kind="flow", heading="RSI with price levels",
                 nodes=[("Level", "Mark it first"), ("RSI", "Context only"), ("Trigger", "Price confirms"),
                        ("Stop", "Beyond the swing"), ("Size", "From your risk")],
                 segs=[
                     dict(upto=0, say="Here's a simple checklist for using RSI to support price action, not replace "
                                      "it. Step one: mark your levels first, like support, resistance and swing "
                                      "points."),
                     dict(upto=1, say="Step two: look at RSI for context only. Is momentum strong, fading, or "
                                      "diverging, as price reaches your level?"),
                     dict(upto=2, say="Step three: wait for price itself to confirm, for example a close back above or "
                                      "below a level, or a break of a minor high or low."),
                     dict(upto=3, say="Step four: put the stop beyond the swing that would prove you wrong, never just "
                                      "on an RSI number."),
                     dict(upto=4, say="Step five: size the position from your risk rule, like in the position size "
                                      "lesson."),
                     dict(upto=4, note="Test it on past charts and a demo account before real money.",
                          say="Then test the whole checklist with bar replay and on a demo account. This is a way to "
                              "organise your thinking, not financial advice, and many trades will still lose."),
                 ]),
            dict(id="fail", chapter="When RSI fails", kind="cards", heading="When RSI fails", segs=[
                dict(say="Let's be honest about where RSI goes wrong.", show=None),
                dict(say="Strong trends. RSI can sit overbought or oversold for a long time, and fading it can be "
                         "very costly.", show="Strong trends: extremes can last"),
                dict(say="Early divergence. One, two or three divergences can come before any turn, or the trend "
                         "simply continues.", show="Divergence can come early, or never pay"),
                dict(say="Lag. RSI is built from past closes, so like every indicator, it reacts after price.",
                     show="It lags, like every indicator"),
                dict(say="Settings and timeframes. A different period, or a different timeframe, gives a different "
                         "picture. Don't hunt for the setting that agrees with you.",
                     show="Don't hunt for a setting that agrees"),
                dict(say="And news. A surprise can push price through any reading, overbought or not. No RSI "
                         "reading works every time.", show="News ignores RSI. Nothing works every time."),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Average gain 0.8, average loss 0.4. About what is the RSI?",
                          options=["33.3", "50", "66.7"], answer=2, tag="DO THE MATH"),
                     dict(text="RSI is above 70 in a strong uptrend. What does that tell you?",
                          options=["Sell now", "Recent gains were much bigger", "The trend has ended"], answer=1,
                          tag="OVERBOUGHT?"),
                     dict(text="Price makes a higher high, RSI a lower high. What is it?",
                          options=["Bearish divergence", "Bullish divergence", "A guaranteed top"], answer=0,
                          tag="DIVERGENCE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The average gain is zero point eight, and the average loss is "
                             "zero point four. About what is the RSI? A, thirty three point three. B, fifty. Or C, "
                             "sixty six point seven.",
                          "The answer is C, about sixty six point seven.",
                          "RS is zero point eight divided by zero point four, which is two. One hundred minus one "
                          "hundred divided by three is about sixty six point seven.") +
                       _q(1, "Question two. RSI is above seventy in a strong uptrend. What does that tell you? A, sell "
                             "now. B, recent gains were much bigger than recent losses. Or C, the trend has ended.",
                          "The answer is B, recent gains were much bigger than recent losses.",
                          "Overbought describes the past. In strong trends, RSI can stay above seventy for a long "
                          "time.") +
                       _q(2, "Question three. Price makes a higher high, but RSI makes a lower high. What is that? A, "
                             "bearish divergence. B, bullish divergence. Or C, a guaranteed top.",
                          "The answer is A, bearish divergence.",
                          "It shows the new push had less force. It's a warning, not a guarantee, and it can last for "
                          "several swings.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="RSI compares recent average gains with recent average losses, on a scale from zero to one "
                         "hundred. Fourteen periods is the common default.", show="RSI: gains vs losses, 0 to 100"),
                dict(say="RSI is one hundred minus one hundred divided by one plus RS, where RS is average gain "
                         "divided by average loss.", show="RSI = 100 − 100 ÷ (1 + RS)"),
                dict(say="Overbought and oversold describe the past. In strong trends they can last.",
                     show="Overbought is not a sell signal"),
                dict(say="Divergence shows momentum fading. It can last for many swings, so wait for price to "
                         "confirm.", show="Divergence can last: wait for price"),
                dict(say="Use RSI as context around your levels, with a stop and a size from your risk rule.",
                     show="Context for your levels, never the whole plan"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll learn MACD and the MACD histogram, built from the EMAs you "
                         "already know.", show="Next: MACD and the MACD Histogram"),
                dict(say="Every indicator lesson is in the Indicators and Tools playlist, in order.",
                     show="All lessons: the Indicators & Tools playlist"),
                dict(say="Thanks for watching, and see you in lesson thirty one.", show="See you in lesson 31"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-31  (topics 247, 248)
    "a31_macd_histogram": dict(
        code="A-31", track="A", topics=[247, 248], playlist=INDICATORS,
        title="MACD and the MACD Histogram",
        titles=["MACD Explained for Beginners: MACD Line, Signal Line and Histogram (With Examples)",
                "How MACD Is Calculated: 12 EMA Minus 26 EMA, the Signal Line and Histogram (Lesson 31)",
                "MACD and the MACD Histogram: How to Read Them Honestly, and Where They Fail"],
        thumb=("MACD", "& THE", "HISTOGRAM"), thumb_tag="INDICATORS LESSON 31",
        thumb_setup="trendline", panel_tag="INDICATORS\nlesson 31",
        level="Indicators & Tools - lesson 31", seo_setup=None,
        extra_tags=["macd explained", "macd histogram", "macd signal line", "how macd is calculated",
                    "macd crossover", "macd divergence", "macd for beginners", "12 26 9 macd",
                    "beginner trading course"],
        hashtags=["#macd", "#technicalanalysis", "#tradingforbeginners", "#learntotrade"],
        summary=("Lesson 31 of the ShinobiMaster Trading Academy, in the Indicators & Tools playlist. Learn how "
                 "MACD is built from two EMAs: the 12 EMA minus the 26 EMA, then a 9 period signal line, and the "
                 "histogram that shows the gap between them. Work through each part with example numbers, read "
                 "zero-line crosses, signal crosses and a shrinking histogram on illustrative charts, and see "
                 "MACD divergence. Then see honestly why MACD lags, why its values can't be compared across "
                 "markets, and how it whipsaws in choppy markets. Includes a quiz."),
        objectives=["What MACD is, and its three parts",
                    "The MACD line: 12 EMA minus 26 EMA",
                    "The signal line and the histogram, by hand",
                    "Zero-line crosses, signal crosses, fading bars",
                    "MACD divergence, and why it can last",
                    "Lag, chop, using it with levels, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="trendline", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="In the moving average lessons, you saw two EMAs, a fast one and a slow one. What if "
                              "you measured the gap between them, candle by candle?"),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="That's exactly what MACD does. It's one of the most widely used indicators in the "
                              "world, and it's simpler than it looks."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back. Today you'll learn how MACD and its histogram are calculated, how "
                              "traders read them, and where they give false signals."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what MACD is, and its three parts.", show="What MACD is: three parts"),
                dict(say="Then the MACD line, the signal line and the histogram, each worked out by hand.",
                     show="Each part, worked out by hand"),
                dict(say="Next, how to read crosses and a fading histogram on a chart.",
                     show="Crosses and a fading histogram"),
                dict(say="Then MACD divergence, and why it can last a long time.", show="MACD divergence"),
                dict(say="And finally, lag, chop, using MACD with price levels, and a quiz.",
                     show="Lag, chop, levels, and a quiz"),
            ]),
            dict(id="whatis", chapter="What is MACD?", kind="cards", fixed=True, heading="What is MACD?", segs=[
                dict(say="MACD stands for moving average convergence divergence. It was developed by Gerald Appel in "
                         "the late nineteen seventies.", show="MACD = Moving Average Convergence Divergence"),
                dict(say="Convergence means the two averages are moving closer together. Divergence here means "
                         "they're moving apart.", show="Averages moving together, or apart"),
                dict(say="It has three parts. The MACD line, the signal line, and the histogram.",
                     show="3 parts: MACD line, signal line, histogram"),
                dict(say="The common default settings are twelve, twenty six and nine. You'll see why in a moment. "
                         "Check your platform's settings, because they can be changed.",
                     show="Common default: 12, 26, 9"),
                dict(say="Like RSI, it's drawn in its own panel under the chart. Unlike RSI, it has no fixed top or "
                         "bottom. Its centre is a zero line.", show="Own panel, no fixed limits, a zero line"),
            ]),
            dict(id="line", chapter="The MACD line, by hand", kind="flow", fixed=True,
                 heading="The MACD line, by hand",
                 nodes=[("Fast EMA", "12 EMA = 105"), ("Slow EMA", "26 EMA = 103"), ("Subtract", "105 − 103 = +2"),
                        ("Positive", "Fast above slow"), ("Negative", "101 − 102 = −1")],
                 segs=[
                     dict(upto=0, say="The MACD line is simply the twelve period EMA minus the twenty six period EMA. "
                                      "Let's use example numbers. The twelve EMA is at one hundred and five."),
                     dict(upto=1, say="The twenty six EMA is at one hundred and three."),
                     dict(upto=2, say="Subtract: one hundred and five minus one hundred and three is plus two. That's "
                                      "the MACD line, on this candle."),
                     dict(upto=3, say="A positive MACD means the fast EMA is above the slow EMA. Recent prices are "
                                      "higher than older prices, so short-term momentum is up."),
                     dict(upto=4, say="Later, the twelve EMA is at one hundred and one, and the twenty six at one "
                                      "hundred and two. The MACD line is minus one. The fast EMA is now below the "
                                      "slow one."),
                     dict(upto=4, note="MACD = 12 EMA − 26 EMA. Zero = the two EMAs are equal.",
                          say="And when MACD is exactly zero, the two EMAs are equal. That's the moment they cross, "
                              "just like the crossovers in the EMA setups lesson."),
                 ]),
            dict(id="signal", chapter="The signal line", kind="cards", fixed=True, heading="The signal line", segs=[
                dict(say="The second part is the signal line.", show=None),
                dict(say="The signal line is a nine period EMA of the MACD line itself. It's an average of the "
                         "average gap.", show="Signal = 9 EMA of the MACD line"),
                dict(say="Its smoothing factor is two divided by ten, which is zero point two, like the nine EMA you "
                         "already know.", show="k = 2 ÷ 10 = 0.2"),
                dict(say="Example numbers: the signal line is at one point zero, and the MACD line is at two point "
                         "zero. The gap is one point zero.", show="Signal 1.0, MACD 2.0: gap 1.0"),
                dict(say="Zero point two times one point zero is zero point two. So the new signal line is one point "
                         "two.", show="New signal = 1.0 + 0.2 × 1.0 = 1.2"),
                dict(say="Because it's an average of the MACD line, the signal line is slower. It always follows "
                         "the MACD line, a little behind.", show="Slower: it follows the MACD line"),
            ]),
            dict(id="hist", chapter="The histogram, by hand", kind="compare", fixed=True,
                 heading="Histogram = MACD − signal",
                 cols=["", "MACD line", "Signal line", "Histogram"],
                 rows=[["Candle 1", "2.0", "1.2", "0.8"], ["Candle 2", "2.2", "1.4", "0.8"],
                       ["Candle 3", "2.1", "1.54", "0.56"], ["Candle 4", "1.8", "About 1.59", "About 0.21"]],
                 segs=[
                     dict(rows=0, say="The third part is the histogram. It's the MACD line minus the signal line, "
                                      "drawn as bars. Let's follow four candles with example numbers."),
                     dict(rows=1, say="Candle one: MACD is two, the signal line is one point two, so the histogram is "
                                      "zero point eight."),
                     dict(rows=2, say="Candle two: MACD rises to two point two. The signal line moves to one point "
                                      "four. The histogram is still zero point eight."),
                     dict(rows=3, say="Candle three: MACD slips to two point one. The signal line rises to one point "
                                      "five four. The histogram shrinks to zero point five six."),
                     dict(rows=4, say="Candle four: MACD drops to one point eight, and the histogram shrinks to about "
                                      "zero point two one."),
                     dict(rows=4, say="Look closely. MACD is still positive the whole time, so the fast EMA is still "
                                      "above the slow one. But the shrinking bars show that momentum is fading."),
                 ]),
            dict(id="chart", chapter="MACD on a chart", kind="pattern", fixed=True, heading="MACD on a chart",
                 path=_MC_PATH, noise=0.02, marks=_macd_marks(_MC_PATH, 2, 3, 4),
                 segs=[
                     dict(upto=39, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart. Price rallies, tops out, falls, and then starts to "
                              "recover."),
                     dict(upto=39, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Underneath is a sketch of the MACD line in blue, worked out from this chart, with the "
                              "zero line dashed. It rises above zero during the rally, and drops below zero during "
                              "the fall."),
                     dict(upto=39, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="The yellow line is the signal line. It follows the MACD line, a little later."),
                     dict(upto=39, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="And the bars are the histogram, the gap between the two lines. Green bars above zero, "
                              "red bars below."),
                     dict(upto=39, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Notice the order. The histogram turns first, then the MACD line crosses the signal "
                              "line, and the zero line cross comes last. Every one of them happens after price has "
                              "already turned."),
                 ]),
            dict(id="read", chapter="Reading MACD", kind="compare", heading="Three things traders watch",
                 cols=["", "What it means", "Speed"],
                 rows=[["Histogram shrinking", "The gap is closing: momentum fading", "Earliest, most false signals"],
                       ["MACD crosses signal", "The histogram flips sign", "Middle"],
                       ["MACD crosses zero", "12 EMA crosses the 26 EMA", "Slowest, fewer false signals"]],
                 segs=[
                     dict(rows=0, say="So there are three common things traders watch, from fastest to slowest."),
                     dict(rows=1, say="First, the histogram shrinking. The gap between the lines is closing, so "
                                      "momentum is fading. It's the earliest clue, and also the one with the most "
                                      "false signals."),
                     dict(rows=2, say="Second, the MACD line crossing the signal line. That's the moment the "
                                      "histogram flips from positive to negative, or back."),
                     dict(rows=3, say="Third, the MACD line crossing zero. That's the twelve EMA crossing the twenty "
                                      "six EMA. It's the slowest, and it filters out more noise."),
                     dict(rows=3, say="It's the same trade-off as every moving average. Faster signals come earlier, "
                                      "but they're wrong more often. Slower ones are calmer, but later."),
                 ]),
            dict(id="fade", chapter="Fading bars, false alarm", kind="pattern", fixed=True,
                 heading="Fading bars, false alarm",
                 path=_MF_PATH, noise=0.02,
                 marks=(_macd_marks(_MF_PATH, 1, 1, 1, 0, 23) + _macd_marks(_MF_PATH, 4, 4, 4, 23, 35, title=False) +
                        [{"kind": "text", "x": 13, "y": 0.07, "text": "BARS SHRINK", "color": "muted", "size": 20,
                          "phase": 2},
                         {"kind": "text", "x": 26, "y": 0.07, "text": "SIGNAL CROSS DOWN", "color": "down",
                          "size": 20, "phase": 3}]),
                 segs=[
                     dict(upto=24, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Now an illustrative uptrend where the first push is strong, and later pushes are "
                              "calmer. Here's the MACD sketch underneath."),
                     dict(upto=24, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="After the first push, the histogram bars shrink, even though price keeps making higher "
                              "highs. Momentum is fading."),
                     dict(upto=24, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Then the MACD line crosses below the signal line. Some traders would call that a sell "
                              "signal."),
                     dict(upto=36, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="But look what happened. Price only paused, and then the trend carried on higher. The "
                              "MACD line never even dropped below zero."),
                     dict(upto=36, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Fading momentum in a trend often just means the trend is resting. A signal cross on its "
                              "own isn't a reason to fight the trend."),
                 ]),
            dict(id="div", chapter="MACD divergence", kind="pattern", fixed=True, heading="MACD divergence",
                 path=_BD_PATH, noise=0.02,
                 marks=(_macd_marks(_BD_PATH, 1, 1, 1, 0, 20) + _macd_marks(_BD_PATH, 3, 3, 3, 20, 32, title=False) +
                        _macd_marks(_BD_PATH, 4, 4, 4, 32, 38, title=False) +
                        [{"kind": "seg", "x0": 11, "y0": 0.76, "x1": 19, "y1": 0.8, "color": "stop", "phase": 2},
                         {"kind": "seg", "x0": 11, "y0": _hist_at(_BD_PATH, 11), "x1": 19,
                          "y1": _hist_at(_BD_PATH, 19), "color": "stop", "phase": 2},
                         {"kind": "seg", "x0": 19, "y0": 0.8, "x1": 31, "y1": 0.85, "color": "stop", "phase": 3},
                         {"kind": "seg", "x0": 19, "y0": _hist_at(_BD_PATH, 19), "x1": 31,
                          "y1": _hist_at(_BD_PATH, 31), "color": "stop", "phase": 3}]),
                 segs=[
                     dict(upto=21, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="MACD divergence works like RSI divergence. In this illustrative uptrend, price makes a "
                              "high, and then a higher high."),
                     dict(upto=21, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="But the histogram peak on the second high is much smaller than on the first. Price went "
                              "higher, with less momentum behind it."),
                     dict(upto=33, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="And then it happened again. Another higher high in price, and an even smaller "
                              "histogram peak. Anyone who sold on the first divergence had to sit through this."),
                     dict(upto=39, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Only then did price fall. Divergence warned that momentum was fading, but it couldn't "
                              "tell you when. It can last for many swings, or the trend can simply continue."),
                 ]),
            dict(id="units", chapter="Units and settings", kind="cards", heading="Units and settings", segs=[
                dict(say="Two practical details that many beginners miss.", show=None),
                dict(say="MACD is measured in price units, the same units as the chart. It isn't a zero to one "
                         "hundred scale like RSI.", show="Measured in PRICE units, not 0 to 100"),
                dict(say="So a MACD of two means something very different on a market priced around one hundred "
                         "than on a market priced in the thousands. You can't compare MACD values across markets.",
                     show="Don't compare MACD values across markets"),
                dict(say="You can't even compare it well over long periods on the same market, if price has "
                         "changed a lot. Look at its shape and direction, not the exact number.",
                     show="Read the shape, not the number"),
                dict(say="Twelve, twenty six and nine are only common defaults. Faster settings react sooner and "
                         "give more false signals. Check what your platform uses.",
                     show="12/26/9 are defaults, not magic"),
            ]),
            dict(id="lag", chapter="Built-in lag", kind="cards", heading="Built-in lag", segs=[
                dict(say="MACD has more lag than you might think.", show=None),
                dict(say="The MACD line is built from two EMAs, and each one already lags price.",
                     show="Two EMAs: both lag price"),
                dict(say="The signal line is an EMA of that difference, so it lags the MACD line on top of that.",
                     show="Signal: an average of an average"),
                dict(say="That's why MACD crosses often arrive after a good part of the move is already over.",
                     show="Crosses often arrive late"),
                dict(say="The histogram reacts first, because it compares the MACD line with its own slower "
                         "average. That makes it earlier, and noisier.", show="Histogram: earliest, and noisiest"),
            ]),
            dict(id="chop", chapter="MACD in chop", kind="pattern", fixed=True, heading="MACD in chop",
                 path=_CH_PATH, noise=0.02, marks=_macd_marks(_CH_PATH, 2, 2, 2),
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's the same choppy, sideways market you saw in the VWAP lesson."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The MACD sketch stays close to zero, and the lines cross back and forth again and "
                              "again. Each cross would be a signal, and most of them lead nowhere."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="A flat MACD hugging the zero line is a warning in itself. It usually means there's no "
                              "trend for MACD to measure."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Some traders add a filter, for example skipping MACD signals while it hugs zero, or only "
                              "taking them in the direction of the higher timeframe trend. Test any filter on past "
                              "charts before you trust it."),
                 ]),
            dict(id="steps", chapter="MACD with price levels", kind="flow", heading="MACD with price levels",
                 nodes=[("Trend", "Higher timeframe"), ("Level", "Where to act"), ("MACD", "Momentum check"),
                        ("Trigger", "Price confirms"), ("Risk", "Stop and size")],
                 segs=[
                     dict(upto=0, say="Here's one way to use MACD to support price action. First, check the trend on "
                                      "a higher timeframe."),
                     dict(upto=1, say="Second, mark the price level where you'd consider acting, like support, "
                                      "resistance, or a pullback area."),
                     dict(upto=2, say="Third, use MACD as a momentum check. For example, in an uptrend pullback, is "
                                      "the histogram starting to turn back up?"),
                     dict(upto=3, say="Fourth, wait for price to confirm at the level, with a clear candle close."),
                     dict(upto=4, say="And fifth, set the stop beyond the swing that proves you wrong, and size from "
                                      "your risk rule."),
                     dict(upto=4, note="MACD adds context. Price, the stop and the size make the plan.",
                          say="Test this on past charts and on a demo account first. It's a framework to study, not "
                              "financial advice, and plenty of trades will still lose."),
                 ]),
            dict(id="fail", chapter="When MACD fails", kind="cards", heading="When MACD fails", segs=[
                dict(say="Let's sum up honestly where MACD goes wrong.", show=None),
                dict(say="Chop. Flat markets create cross after cross, and fees add up.",
                     show="Chop: cross after cross"),
                dict(say="Lag. Crosses come after the move has started, sometimes after most of it.",
                     show="Lag: signals after the move"),
                dict(say="Fading isn't reversing. A shrinking histogram in a trend often just means a pause.",
                     show="Fading bars often just mean a pause"),
                dict(say="Divergence can last. It can repeat for many swings before any turn, or never pay off.",
                     show="Divergence can repeat, or never pay"),
                dict(say="And no MACD signal works every time. It's a summary of two averages, not a forecast.",
                     show="A summary of averages, not a forecast"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The 12 EMA is 105 and the 26 EMA is 103. What is the MACD line?",
                          options=["+2", "−2", "208"], answer=0, tag="DO THE MATH"),
                     dict(text="What does the MACD histogram show?",
                          options=["Volume", "MACD line minus signal line", "RSI above 70"], answer=1,
                          tag="THE HISTOGRAM"),
                     dict(text="The histogram shrinks in an uptrend. What is the most honest reading?",
                          options=["Momentum is fading", "The trend is over", "Sell everything"], answer=0,
                          tag="FADING BARS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The twelve EMA is one hundred and five, and the twenty six EMA "
                             "is one hundred and three. What is the MACD line? A, plus two. B, minus two. Or C, two "
                             "hundred and eight.",
                          "The answer is A, plus two.",
                          "The MACD line is the twelve EMA minus the twenty six EMA. One hundred and five minus one "
                          "hundred and three is plus two.") +
                       _q(1, "Question two. What does the MACD histogram show? A, volume. B, the MACD line minus the "
                             "signal line. Or C, RSI above seventy.",
                          "The answer is B, the MACD line minus the signal line.",
                          "The bars show the gap between the two lines. When they shrink, the lines are coming "
                          "together.") +
                       _q(2, "Question three. The histogram shrinks during an uptrend. What is the most honest "
                             "reading? A, momentum is fading. B, the trend is over. Or C, sell everything.",
                          "The answer is A, momentum is fading.",
                          "Fading momentum can come before a turn, or just a pause. Price has to confirm anything "
                          "more.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The MACD line is the twelve EMA minus the twenty six EMA. Above zero, the fast EMA is above "
                         "the slow one.", show="MACD line = 12 EMA − 26 EMA"),
                dict(say="The signal line is a nine period EMA of the MACD line. The histogram is the MACD line minus "
                         "the signal line.", show="Signal = 9 EMA of MACD. Histogram = gap."),
                dict(say="Histogram turns come first, signal crosses next, zero-line crosses last. Faster means more "
                         "false signals.", show="Bars, then signal cross, then zero cross"),
                dict(say="MACD is in price units, lags, whipsaws in chop, and its divergences can last.",
                     show="Price units, lag, chop, long divergences"),
                dict(say="Use it as a momentum check around your price levels, with a stop and a planned size.",
                     show="A momentum check for your levels"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll learn the stochastic oscillator and stochastic RSI.",
                     show="Next: Stochastic and Stochastic RSI"),
                dict(say="Every indicator lesson is in the Indicators and Tools playlist, in order.",
                     show="All lessons: the Indicators & Tools playlist"),
                dict(say="Thanks for watching, and see you in lesson thirty two.", show="See you in lesson 32"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-32  (topics 249, 250)
    "a32_stochastic_stoch_rsi": dict(
        code="A-32", track="A", topics=[249, 250], playlist=INDICATORS,
        title="Stochastic and Stochastic RSI",
        titles=["Stochastic Oscillator and Stochastic RSI Explained for Beginners (With Examples)",
                "How the Stochastic Oscillator Is Calculated: %K, %D and Stoch RSI, Step by Step (Lesson 32)",
                "Stochastic vs Stochastic RSI vs RSI: How to Read Them, and Their False Signals"],
        thumb=("STOCHASTIC", "& STOCH", "RSI"), thumb_tag="INDICATORS LESSON 32",
        thumb_setup="sr_bounce", panel_tag="INDICATORS\nlesson 32",
        level="Indicators & Tools - lesson 32", seo_setup=None,
        extra_tags=["stochastic oscillator explained", "stochastic rsi", "stoch rsi explained", "percent k percent d",
                    "how to calculate stochastic", "stochastic overbought oversold", "stochastic vs rsi",
                    "momentum oscillator", "beginner trading course"],
        hashtags=["#stochastic", "#technicalanalysis", "#tradingforbeginners", "#learntotrade"],
        summary=("Lesson 32 of the ShinobiMaster Trading Academy, in the Indicators & Tools playlist. Learn what "
                 "the stochastic oscillator measures: where the close sits inside the recent high-low range. "
                 "Work out %K and %D by hand with example numbers, see the slow stochastic, and read it in a range "
                 "and in a strong trend on illustrative charts. Then learn stochastic RSI, the same formula applied "
                 "to RSI, see why it is so fast and noisy, and compare RSI, stochastic and stochastic RSI side by "
                 "side, with their false signals. Includes a quiz."),
        objectives=["What the stochastic oscillator measures",
                    "%K worked out by hand, and what values mean",
                    "%D and the slow stochastic",
                    "Reading it in ranges and in strong trends",
                    "Stochastic RSI: the formula applied to RSI",
                    "False signals, using it with levels, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="When a candle closes, is that close near the top of the recent range, or near the "
                              "bottom? That one simple question is the whole idea behind the stochastic oscillator."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="It's fast, it's popular, and it gives a lot of signals. Many of them are false."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back. Today you'll learn the stochastic oscillator and stochastic RSI, how "
                              "each is calculated, how to read them, and when not to trust them."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what the stochastic oscillator measures.", show="What the stochastic measures"),
                dict(say="Then percent K and percent D, worked out by hand.", show="%K and %D, by hand"),
                dict(say="Next, how it behaves in a range, and in a strong trend.", show="In a range, and in a trend"),
                dict(say="Then stochastic RSI, and how it compares with RSI.", show="Stochastic RSI vs RSI"),
                dict(say="And finally, false signals, using it with price levels, and a quiz.",
                     show="False signals, levels, and a quiz"),
            ]),
            dict(id="whatis", chapter="What is the stochastic?", kind="cards", fixed=True,
                 heading="What is the stochastic?", segs=[
                     dict(say="The stochastic oscillator was made popular by George Lane in the nineteen fifties. "
                              "Stochastic is just a fancy word here. Don't worry about it.",
                          show="Made popular by George Lane, 1950s"),
                     dict(say="It asks one question: where did the close land inside the range of the last few "
                              "candles?", show="Where is the close inside the recent range?"),
                     dict(say="Near the top of the range, the reading is high. Near the bottom, it's low. It always "
                              "sits between zero and one hundred.", show="Near the top: high. Near the bottom: low."),
                     dict(say="A common default is fourteen periods, with two smoothing settings of three. You'll "
                              "often see it written as fourteen, three, three. Check your platform's settings.",
                          show="Common default: 14, 3, 3"),
                     dict(say="It's drawn with two lines, called percent K and percent D, in a panel under the "
                              "chart.", show="Two lines: %K and %D"),
                     dict(say="The idea behind it: in a rising market, closes tend to land near the top of the "
                              "recent range. In a falling market, they tend to land near the bottom. When that "
                              "changes, momentum may be changing too.",
                          show="Uptrends: closes near the top of the range"),
                 ]),
            dict(id="byhand", chapter="%K, by hand", kind="flow", fixed=True, heading="%K, by hand",
                 nodes=[("Highest", "14-candle high 120"), ("Lowest", "14-candle low 100"), ("Close", "Now 115"),
                        ("Distances", "15 out of 20"), ("%K", "15 ÷ 20 × 100 = 75")],
                 segs=[
                     dict(upto=0, say="Let's work out percent K with example numbers. First, find the highest high "
                                      "of the last fourteen candles. Here it's one hundred and twenty."),
                     dict(upto=1, say="Then the lowest low of the same fourteen candles: one hundred. So the range is "
                                      "twenty."),
                     dict(upto=2, say="The latest close is one hundred and fifteen."),
                     dict(upto=3, say="The close is fifteen above the low, out of a range of twenty."),
                     dict(upto=4, say="Fifteen divided by twenty is zero point seven five. Times one hundred, percent "
                                      "K is seventy five."),
                     dict(upto=4, note="%K = (close − low) ÷ (high − low) × 100",
                          say="In plain words, the close is three quarters of the way up the recent range."),
                 ]),
            dict(id="values", chapter="What %K values mean", kind="compare", fixed=True,
                 heading="Same range: low 100, high 120",
                 cols=["", "Close", "%K"],
                 rows=[["At the very low", "100", "0"], ["In the middle", "110", "50"],
                       ["Three quarters up", "115", "75"], ["Near the high", "118", "90"],
                       ["At the very high", "120", "100"]],
                 segs=[
                     dict(rows=0, say="Here's the same range, low one hundred, high one hundred and twenty, with "
                                      "different closes."),
                     dict(rows=1, say="A close right at the low gives zero."),
                     dict(rows=2, say="A close in the middle, at one hundred and ten, gives fifty."),
                     dict(rows=3, say="One hundred and fifteen gives seventy five, our example."),
                     dict(rows=4, say="One hundred and eighteen is eighteen out of twenty, which gives ninety."),
                     dict(rows=5, say="And a close right at the high gives one hundred."),
                     dict(rows=5, say="Many traders call above eighty overbought, and below twenty oversold. Like with "
                                      "RSI, those words only describe where the close sits, not what comes next."),
                 ]),
            dict(id="pctd", chapter="%D and the slow stochastic", kind="cards", fixed=True,
                 heading="%D and the slow stochastic", segs=[
                     dict(say="Percent K on its own is very jumpy. So the second line, percent D, smooths it.",
                          show="%K is jumpy, %D smooths it"),
                     dict(say="Percent D is usually a three period simple average of percent K.",
                          show="%D = 3-period average of %K"),
                     dict(say="Example numbers: if the last three percent K values are seventy five, eighty and "
                              "eighty five, they add up to two hundred and forty. Divided by three, percent D is "
                              "eighty.", show="(75 + 80 + 85) ÷ 3 = 80"),
                     dict(say="Many platforms show the slow stochastic by default. It smooths percent K with a three "
                              "period average first, then makes percent D from that. That's where fourteen, three, "
                              "three comes from.", show="SLOW stochastic: %K smoothed first (14, 3, 3)"),
                     dict(say="The raw, unsmoothed version is called the fast stochastic. It reacts sooner, and it's "
                              "even noisier.", show="FAST stochastic: raw %K, even noisier"),
                 ]),
            dict(id="range", chapter="Stochastic in a range", kind="pattern", fixed=True,
                 heading="Stochastic in a range",
                 path=_SR_PATH, noise=0.02,
                 marks=([{"kind": "hline", "y": 0.8, "label": "RESISTANCE", "color": "level", "phase": 1},
                         {"kind": "hline", "y": 0.5, "label": "SUPPORT", "color": "level", "phase": 1}] +
                        _stoch_marks(_SR_PATH, 2, 3) +
                        [{"kind": "text", "x": 21, "y": 0.43, "text": "CROSS UP", "color": "up", "size": 20,
                          "phase": 4},
                         {"kind": "text", "x": 31, "y": 0.43, "text": "CROSS UP", "color": "up", "size": 20,
                          "phase": 4}]),
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative sideways range, between support and resistance."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Underneath is a sketch of a slow stochastic. The blue line is percent K. It rises "
                              "above eighty near resistance, and drops below twenty near support."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="The yellow line is percent D, following a little behind. Some traders watch for "
                              "percent K to cross back above percent D after a dip below twenty."),
                     dict(upto=36, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="In this range, those crosses came just after price bounced off support. Here the "
                              "stochastic agreed with the level. The level did the real work."),
                     dict(upto=36, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Ranges are where the stochastic looks its best. The problem is that ranges end, and "
                              "you only know they've ended afterwards."),
                 ]),
            dict(id="trend", chapter="Stuck at the top", kind="pattern", fixed=True, heading="Stuck at the top",
                 path=_OB_PATH, noise=0.02,
                 marks=(_stoch_marks(_OB_PATH, 1, 1) +
                        [{"kind": "text", "x": 26, "y": 0.56, "text": "STILL ABOVE 80", "color": "accent",
                          "phase": 2}]),
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Now a strong illustrative uptrend, the same one from the RSI lesson, with a stochastic "
                              "sketch underneath."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="In a steady trend, each close lands near the top of the recent range, so the "
                              "stochastic stays above eighty for most of the move."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Every small cross down would have looked like a sell signal. Selling each one would "
                              "have meant fighting the trend again and again."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="So check the bigger trend first. Many traders only use oversold readings to look for "
                              "longs in an uptrend, and ignore overbought readings completely."),
                 ]),
            dict(id="srsi", chapter="What is stochastic RSI?", kind="cards", fixed=True,
                 heading="What is stochastic RSI?", segs=[
                     dict(say="Now the second topic: stochastic RSI, often called stoch RSI. It was introduced by "
                              "Tushar Chande and Stanley Kroll in the nineteen nineties.", show="Stoch RSI: 1990s"),
                     dict(say="It takes the stochastic formula and applies it to RSI values, instead of to price.",
                          show="The stochastic formula, applied to RSI"),
                     dict(say="So it asks: where is today's RSI inside the range of the last fourteen RSI readings?",
                          show="Where is RSI inside its own recent range?"),
                     dict(say="Some platforms show it from zero to one, others from zero to one hundred. Same "
                              "thing, different scale.", show="Scale: 0 to 1, or 0 to 100"),
                     dict(say="It's an indicator of an indicator. That makes it very sensitive, and very noisy.",
                          show="An indicator of an indicator: very noisy"),
                     dict(say="Most platforms also smooth it, often with two settings of three, like the slow "
                              "stochastic, and often use fourteen periods for both the RSI and the range. Settings "
                              "vary, so check your platform's settings.",
                          show="Usually smoothed too: check your settings"),
                 ]),
            dict(id="srsihand", chapter="Stoch RSI, by hand", kind="flow", fixed=True, heading="Stoch RSI, by hand",
                 nodes=[("RSI high", "Last 14: 70"), ("RSI low", "Last 14: 40"), ("RSI now", "64"),
                        ("Distances", "24 out of 30"), ("Stoch RSI", "0.8, or 80")],
                 segs=[
                     dict(upto=0, say="Example numbers again. Over the last fourteen candles, the highest RSI reading "
                                      "was seventy."),
                     dict(upto=1, say="The lowest RSI reading was forty. So RSI's own range is thirty."),
                     dict(upto=2, say="Today's RSI is sixty four."),
                     dict(upto=3, say="Sixty four is twenty four above the low of forty, out of a range of thirty."),
                     dict(upto=4, say="Twenty four divided by thirty is zero point eight. On a zero to one hundred "
                                      "scale, that's eighty."),
                     dict(upto=4, note="RSI 64 is only mildly strong. Stoch RSI says 80.",
                          say="Notice that an RSI of sixty four isn't extreme at all. But stoch RSI already reads "
                              "eighty, because it only compares RSI with its own recent range."),
                 ]),
            dict(id="srsichart", chapter="RSI vs stoch RSI", kind="pattern", fixed=True, heading="RSI vs stoch RSI",
                 path=_SS_PATH, noise=0.02, marks=_srsi_marks(_SS_PATH, 2, 3),
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative steady uptrend, with small pullbacks."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The grey line is a sketch of RSI. It drifts calmly in the upper half of the scale, and "
                              "never comes close to oversold."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="The blue line is a sketch of stoch RSI from the same data. It swings from the top of "
                              "the scale to near the bottom, on every small pullback."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="So an oversold stoch RSI in an uptrend may only mean RSI is at the low end of its own "
                              "recent range. It doesn't mean price is weak, and it isn't a signal on its own."),
                 ]),
            dict(id="compare", chapter="Three oscillators", kind="compare", heading="Three oscillators side by side",
                 cols=["", "Measures", "Speed"],
                 rows=[["RSI", "Average gains vs losses", "Steady"],
                       ["Stochastic", "Close inside the price range", "Fast"],
                       ["Stoch RSI", "RSI inside its own range", "Very fast, very noisy"]],
                 segs=[
                     dict(rows=0, say="Let's put the three oscillators side by side."),
                     dict(rows=1, say="RSI measures the balance of average gains and losses. It's the steadiest of "
                                      "the three."),
                     dict(rows=2, say="The stochastic measures where the close sits inside the recent price range. "
                                      "It's faster."),
                     dict(rows=3, say="And stoch RSI measures where RSI sits inside its own range. It's the fastest, "
                                      "and the noisiest."),
                     dict(rows=3, say="They all measure momentum from the same closing prices. Putting all three on "
                                      "one chart doesn't give you three opinions. It gives you one opinion, three "
                                      "times."),
                     dict(rows=3, say="So pick one, learn how it behaves on the markets and timeframes you trade, and "
                                      "keep your chart clean. Knowing one tool well beats watching three you barely "
                                      "understand."),
                 ]),
            dict(id="false", chapter="False signals", kind="cards", heading="False signals", segs=[
                dict(say="Here's where these oscillators most often mislead traders.", show=None),
                dict(say="Strong trends. Readings can stay above eighty, or below twenty, for a long time.",
                     show="Trends: extremes can last"),
                dict(say="Constant crosses. Percent K and percent D cross very often, and most crosses mean very "
                         "little.", show="%K and %D cross all the time"),
                dict(say="Noise on small timeframes. On a one minute chart, these lines can flip many times in an "
                         "hour.", show="Small timeframes: lots of flips"),
                dict(say="Divergence works here too, but like with RSI and MACD, it can last a long time before "
                         "anything happens.", show="Divergence can last here too"),
                dict(say="Nothing about these lines works every time. They describe recent closes. They can't see "
                         "news, levels or orders.", show="They can't see news, levels or orders"),
                dict(say="And settings change everything. Shorter settings give more signals, and more of them are "
                         "false. Don't keep changing settings until the past looks perfect.",
                     show="Don't tune settings until the past looks perfect"),
            ]),
            dict(id="steps", chapter="Stochastic with levels", kind="flow", heading="Stochastic with levels",
                 nodes=[("Trend", "Which side?"), ("Level", "Support or resistance"), ("Oscillator", "Reset at level?"),
                        ("Trigger", "Price confirms"), ("Risk", "Stop and size")],
                 segs=[
                     dict(upto=0, say="Here's a simple way to use a stochastic to support price action. First, decide "
                                      "which side the bigger trend favours."),
                     dict(upto=1, say="Second, mark your level, like support in an uptrend."),
                     dict(upto=2, say="Third, check whether the stochastic has reset, for example dipped below twenty, "
                                      "while price pulled back into your level."),
                     dict(upto=3, say="Fourth, wait for price to confirm, like a strong close back up from the level. "
                                      "A cross of the lines alone isn't enough."),
                     dict(upto=4, say="And fifth, put the stop beyond the level, and size from your risk rule."),
                     dict(upto=4, note="The level is the reason. The oscillator is a second opinion.",
                          say="Try it in bar replay and on a demo account first. It's a way to study charts, not "
                              "financial advice, and many setups will still fail."),
                 ]),
            dict(id="practice", chapter="Practice routine", kind="flow", heading="Practice routine",
                 nodes=[("One tool", "Stochastic or stoch RSI"), ("Replay", "Ranges and trends"),
                        ("Mark", "Every 80 and 20"), ("Check", "What price did"), ("Count", "Helped or not")],
                 segs=[
                     dict(upto=0, say="Here's a practice routine. Pick one tool, either the stochastic or stoch RSI, "
                                      "with your platform's default settings."),
                     dict(upto=1, say="Use bar replay on past charts, and include both ranges and strong trends."),
                     dict(upto=2, say="Each time the line goes above eighty or below twenty, make a note, before you "
                                      "see what happens next."),
                     dict(upto=3, say="Then step forward, and write down what price actually did: reversed, paused, "
                                      "or kept going."),
                     dict(upto=4, say="After many examples, count how often the reading helped, and in which kind of "
                                      "market."),
                     dict(upto=4, note="Your own notes beat anyone's opinion about an indicator.",
                          say="You'll quickly see that the same reading means very different things in a range and "
                              "in a trend. That lesson is worth more than any setting."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="14-candle high 120, low 100, close 115. What is %K?",
                          options=["15", "75", "115"], answer=1, tag="DO THE MATH"),
                     dict(text="What is stochastic RSI built from?",
                          options=["Volume", "RSI values", "Moving averages of price"], answer=1, tag="STOCH RSI"),
                     dict(text="The stochastic stays above 80 in a strong uptrend. What is it?",
                          options=["A guaranteed sell", "Common in strong trends", "A broken indicator"], answer=1,
                          tag="STUCK AT THE TOP"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The fourteen candle high is one hundred and twenty, the low is "
                             "one hundred, and the close is one hundred and fifteen. What is percent K? A, fifteen. "
                             "B, seventy five. Or C, one hundred and fifteen.",
                          "The answer is B, seventy five.",
                          "The close is fifteen above the low, in a range of twenty. Fifteen divided by twenty, times "
                          "one hundred, is seventy five.") +
                       _q(1, "Question two. What is stochastic RSI built from? A, volume. B, RSI values. Or C, moving "
                             "averages of price.",
                          "The answer is B, RSI values.",
                          "It applies the stochastic formula to RSI, which is why it's so fast and noisy.") +
                       _q(2, "Question three. The stochastic stays above eighty during a strong uptrend. What is "
                             "that? A, a guaranteed sell signal. B, something common in strong trends. Or C, a broken "
                             "indicator.",
                          "The answer is B, something common in strong trends.",
                          "When closes keep landing near the top of the range, the reading stays high. That's a sign "
                          "of strength, not a sell signal.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The stochastic shows where the close sits inside the recent high-low range, from zero to "
                         "one hundred.", show="Close inside the recent range, 0 to 100"),
                dict(say="Percent K is the close minus the lowest low, divided by the range, times one hundred. "
                         "Percent D is its three period average.", show="%K by formula, %D = 3-period average"),
                dict(say="It looks best in ranges, and stays stuck at the extremes in strong trends.",
                     show="Neat in ranges, stuck in trends"),
                dict(say="Stoch RSI applies the same formula to RSI. It's very fast and very noisy.",
                     show="Stoch RSI: fast and noisy"),
                dict(say="Use oscillators as a second opinion at your levels, never as the whole plan.",
                     show="A second opinion at your levels"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll learn the volatility tools: ATR, Bollinger Bands, Keltner "
                         "Channels and Donchian Channels.", show="Next: ATR, Bollinger, Keltner and Donchian"),
                dict(say="Every indicator lesson is in the Indicators and Tools playlist, in order.",
                     show="All lessons: the Indicators & Tools playlist"),
                dict(say="Thanks for watching, and see you in lesson thirty three.", show="See you in lesson 33"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-33  (topics 251, 252, 253, 254)
    "a33_atr_bollinger_keltner_donchian": dict(
        code="A-33", track="A", topics=[251, 252, 253, 254], playlist=INDICATORS,
        title="Volatility Tools: ATR, Bollinger, Keltner and Donchian",
        titles=["ATR, Bollinger Bands, Keltner and Donchian Channels Explained for Beginners",
                "Volatility Indicators: How ATR, Bollinger Bands, Keltner and Donchian Are Calculated (Lesson 33)",
                "ATR Stops, Bollinger Squeeze, Keltner and Donchian Channels: An Honest Beginner Guide"],
        thumb=("ATR", "BOLLINGER", "& CHANNELS"), thumb_tag="INDICATORS LESSON 33",
        thumb_setup="breakout_retest", panel_tag="INDICATORS\nlesson 33",
        level="Indicators & Tools - lesson 33", seo_setup=None,
        extra_tags=["atr indicator explained", "average true range", "bollinger bands explained", "bollinger squeeze",
                    "keltner channels", "donchian channels", "atr stop loss", "volatility indicators",
                    "beginner trading course"],
        hashtags=["#atr", "#bollingerbands", "#technicalanalysis", "#learntotrade"],
        summary=("Lesson 33 of the ShinobiMaster Trading Academy, in the Indicators & Tools playlist. Learn four "
                 "tools that measure volatility, how much price moves, not where it goes. Work out the true range "
                 "and ATR by hand, use ATR to set a stop and a position size with example numbers, and see how "
                 "Bollinger Bands, Keltner Channels and Donchian Channels are built and read on illustrative "
                 "charts, including the squeeze and the channel breakout. Then see honestly where each one fails. "
                 "Includes a quiz."),
        objectives=["What volatility is, and why it matters for risk",
                    "True range and ATR, worked out by hand",
                    "Using ATR for stops and position size",
                    "Bollinger Bands, the squeeze and expansion",
                    "Keltner and Donchian Channels",
                    "How the four compare, failures, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Some days a market crawls. Other days it races. A stop that's sensible on a quiet day "
                              "can be far too tight on a wild one."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Volatility tools measure how much price is moving. They don't tell you the direction, "
                              "but they can make your risk planning much more realistic."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back. Today you'll learn four of them: ATR, Bollinger Bands, Keltner Channels "
                              "and Donchian Channels, how each is built, and where each one fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what volatility is, and the true range, worked out by hand.",
                     show="Volatility and the true range"),
                dict(say="Then ATR, and how to use it for stops and position size.", show="ATR for stops and size"),
                dict(say="Next, Bollinger Bands, the squeeze, and expansion.", show="Bollinger Bands and the squeeze"),
                dict(say="Then Keltner Channels and Donchian Channels.", show="Keltner and Donchian Channels"),
                dict(say="And finally, how all four compare, where they fail, and a quiz.",
                     show="All four compared, failures, and a quiz"),
            ]),
            dict(id="vol", chapter="What is volatility?", kind="cards", heading="What is volatility?", segs=[
                dict(say="You met volatility in an early lesson. Here's a quick reminder.", show=None),
                dict(say="Volatility is how much and how fast price moves. Big candles and big swings mean high "
                         "volatility. Small candles mean low volatility.", show="How much, and how fast, price moves"),
                dict(say="It says nothing about direction. A market can be very volatile going up, going down, or "
                         "going nowhere.", show="It says nothing about direction"),
                dict(say="Volatility changes over time. Quiet periods are often followed by busy ones, and busy "
                         "periods by quiet ones. But not on a schedule.", show="It changes: quiet, then busy, then quiet"),
                dict(say="Why it matters: your stop, your target and your position size should all fit how much the "
                         "market is actually moving right now.", show="Stops, targets and size should fit it"),
            ]),
            dict(id="tr", chapter="True range, by hand", kind="flow", fixed=True, heading="True range, by hand",
                 nodes=[("High − low", "105 − 101 = 4"), ("High − prev", "105 − 99 = 6"),
                        ("Low − prev", "101 − 99 = 2"), ("Largest", "True range = 6"), ("Why", "Gaps count too")],
                 segs=[
                     dict(upto=0, say="ATR is built from something called the true range. Example numbers: today's "
                                      "high is one hundred and five, the low is one hundred and one, and yesterday's "
                                      "close was ninety nine. First, high minus low is four."),
                     dict(upto=1, say="Second, the distance from today's high to yesterday's close: one hundred and "
                                      "five minus ninety nine is six."),
                     dict(upto=2, say="Third, the distance from today's low to yesterday's close: one hundred and one "
                                      "minus ninety nine is two. These distances are always counted as positive."),
                     dict(upto=3, say="The true range is the largest of the three. Here, that's six."),
                     dict(upto=4, say="Why not just use high minus low? Because today opened with a gap above "
                                      "yesterday's close. The plain range of four would miss that jump. The true "
                                      "range includes it."),
                     dict(upto=4, note="True range = the largest of the three distances.",
                          say="So the true range is the real distance price covered, including any gap from the "
                              "previous close."),
                 ]),
            dict(id="atr", chapter="ATR: the average", kind="cards", fixed=True, heading="ATR: the average", segs=[
                dict(say="ATR, the average true range, was introduced by J. Welles Wilder, the same person behind "
                         "RSI.", show="ATR = Average True Range"),
                dict(say="It's simply an average of recent true ranges. The common default is fourteen periods. "
                         "Check your platform's settings.", show="An average of true ranges, often 14"),
                dict(say="A tiny example with five candles: true ranges of two, three, six, three and one add up to "
                         "fifteen. Divided by five, the average is three.", show="(2 + 3 + 6 + 3 + 1) ÷ 5 = 3.0"),
                dict(say="Like RSI, most platforms smooth it with Wilder's method. With fourteen periods, an old ATR "
                         "of three and a new true range of four gives three times thirteen, plus four, divided by "
                         "fourteen. About three point zero seven.", show="(3.0 × 13 + 4) ÷ 14 ≈ 3.07"),
                dict(say="ATR is measured in price units. An ATR of three means a typical candle has recently covered "
                         "about three points or dollars of movement.", show="In price units: a typical candle's move"),
                dict(say="And it has no direction. A rising ATR means bigger candles, up or down.",
                     show="Rising ATR = bigger candles, either way"),
            ]),
            dict(id="risk", chapter="ATR for stop and size", kind="risk", fixed=True,
                 rows=["Example account: $5,000", "Rule: risk 1% = $50", "Entry: $100.00",
                       "ATR $0.50: stop = 2 × ATR = $1.00", "Stop $99.00 → $50 ÷ $1 = 50 shares", "Target 2R: $102.00",
                       "If ATR were $1.00: stop $98, 25 shares"],
                 segs=[
                     dict(stage=0, rows=2, say="One of the most practical uses of ATR is setting stops. Example numbers: "
                                               "your example account is five thousand dollars, and you risk one "
                                               "percent, fifty dollars."),
                     dict(stage=1, rows=3, say="You enter at one hundred dollars."),
                     dict(stage=2, rows=5, say="ATR is fifty cents. Some traders place the stop a multiple of ATR away, "
                                               "for example two times ATR, which is one dollar. The stop goes at ninety "
                                               "nine. Fifty dollars divided by one dollar is fifty shares."),
                     dict(stage=4, rows=6, say="A two R target is one hundred and two dollars."),
                     dict(stage=4, rows=7, say="Now imagine the market is twice as volatile, with an ATR of one dollar. "
                                               "The same rule puts the stop two dollars away, at ninety eight. To keep "
                                               "the risk at fifty dollars, you buy only twenty five shares."),
                     dict(stage=4, rows=7, say="That's the key idea. A wilder market means a wider stop and a smaller "
                                               "position, so the dollar risk stays the same. Ideally the stop also sits "
                                               "beyond a real price level, not just at a number."),
                 ]),
            dict(id="bbcalc", chapter="Bollinger Bands, built", kind="cards", fixed=True,
                 heading="Bollinger Bands, built", segs=[
                     dict(say="Bollinger Bands were developed by John Bollinger in the nineteen eighties.",
                          show="Bollinger Bands: John Bollinger, 1980s"),
                     dict(say="The middle band is a twenty period simple moving average. The upper and lower bands are "
                              "two standard deviations above and below it. Twenty and two are the common defaults.",
                          show="20 SMA ± 2 standard deviations"),
                     dict(say="Standard deviation measures how spread out recent closes are around their average. A "
                              "tiny example with three closes: ninety eight, one hundred and one hundred and two.",
                          show="Example closes: 98, 100, 102"),
                     dict(say="The average is one hundred. The distances are minus two, zero and plus two. Square them, "
                              "four, zero and four. Their average is about two point six seven, and its square root "
                              "is about one point six three.", show="Standard deviation ≈ 1.63"),
                     dict(say="Two standard deviations is about three point two seven. So the bands would be at about "
                              "one hundred and three point two seven, and ninety six point seven three.",
                          show="Bands ≈ 103.27 and 96.73"),
                     dict(say="When closes spread out, the bands widen. When price goes quiet, they narrow. Your "
                              "platform does the maths.", show="Spread out: wider. Quiet: narrower."),
                 ]),
            dict(id="bbchart", chapter="Squeeze and expansion", kind="pattern", fixed=True,
                 heading="Squeeze and expansion",
                 path=_BB_PATH, noise=0.02,
                 marks=(_line([(i, u) for i, m, u, lo in _boll(_BB_PATH)], "accent", 2, label="UPPER") +
                        _line([(i, m) for i, m, u, lo in _boll(_BB_PATH)], "muted", 2, dashed=True) +
                        _line([(i, lo) for i, m, u, lo in _boll(_BB_PATH)], "accent", 2, label="LOWER") +
                        [{"kind": "text", "x": 26, "y": 0.43, "text": "SQUEEZE", "color": "muted", "phase": 3},
                         {"kind": "text", "x": 39, "y": 0.34, "text": "EXPANSION", "color": "up", "phase": 4}]),
                 segs=[
                     dict(upto=45, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart. Price chops sideways, gets quieter and quieter, and then "
                              "breaks out."),
                     dict(upto=45, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Here's a sketch of twenty, two Bollinger Bands, worked out from this chart. They start "
                              "at the twentieth candle, because they need twenty closes."),
                     dict(upto=45, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="As the range gets quieter, the bands pinch together. Traders call this a squeeze. Low "
                              "volatility often comes before a bigger move, but the squeeze doesn't tell you which "
                              "way."),
                     dict(upto=45, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Then price breaks out, and the bands open up wide. That's expansion. Notice how price "
                              "keeps pressing against the upper band. Traders call that walking the band."),
                     dict(upto=45, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="So a touch of the upper band isn't automatically a sell. In a strong move, price can "
                              "ride the band for a long time, just like RSI can stay overbought."),
                 ]),
            dict(id="keltner", chapter="Keltner Channels", kind="cards", fixed=True, heading="Keltner Channels",
                 segs=[
                     dict(say="Keltner Channels are named after Chester Keltner. The version most platforms use today "
                              "is built from an EMA and ATR.", show="Keltner Channels: EMA ± a multiple of ATR"),
                     dict(say="The middle line is often a twenty period EMA. The outer lines are a multiple of ATR "
                              "above and below it, often two. Settings vary a lot, so check your platform.",
                          show="Often: 20 EMA ± 2 × ATR"),
                     dict(say="Example numbers: the twenty EMA is one hundred, and ATR is one point two. Two times ATR "
                              "is two point four.", show="EMA 100, ATR 1.2: 2 × ATR = 2.4"),
                     dict(say="So the upper line is one hundred and two point four, and the lower line is ninety seven "
                              "point six.", show="Upper 102.4, lower 97.6"),
                     dict(say="Because ATR changes more smoothly than standard deviation, Keltner Channels are usually "
                              "smoother and steadier than Bollinger Bands.", show="Usually smoother than Bollinger"),
                 ]),
            dict(id="bbkc", chapter="Bollinger vs Keltner", kind="compare", heading="Bollinger vs Keltner",
                 cols=["", "Bollinger Bands", "Keltner Channels"],
                 rows=[["Middle line", "20 SMA (common)", "20 EMA (common)"],
                       ["Width from", "Standard deviation of closes", "ATR, the average true range"],
                       ["Behaviour", "Reacts fast, pinches and bulges", "Smoother, steadier"],
                       ["A common combo", "Inside Keltner = a squeeze", "Used as the reference"]],
                 segs=[
                     dict(rows=0, say="Bollinger Bands and Keltner Channels look similar, so let's compare them."),
                     dict(rows=1, say="The middle line: commonly a twenty SMA for Bollinger, and a twenty EMA for "
                                      "Keltner."),
                     dict(rows=2, say="The width: Bollinger uses the standard deviation of closes. Keltner uses ATR."),
                     dict(rows=3, say="So Bollinger Bands react quickly, pinching and bulging. Keltner Channels are "
                                      "smoother."),
                     dict(rows=4, say="Some traders combine them. When the Bollinger Bands move inside the Keltner "
                                      "Channels, volatility is unusually low, and they call it a squeeze."),
                     dict(rows=4, say="It's just a way of measuring quiet. A squeeze can break up, break down, or fake "
                                      "one way and then go the other."),
                 ]),
            dict(id="donchian", chapter="Donchian Channels", kind="cards", fixed=True, heading="Donchian Channels",
                 segs=[
                     dict(say="Donchian Channels are named after Richard Donchian, an early trend following trader. "
                              "They're the simplest of the four.", show="Donchian Channels: the simplest of the four"),
                     dict(say="The upper line is the highest high of the last N candles. The lower line is the lowest "
                              "low. Twenty is a common setting.", show="Highest high and lowest low of the last N"),
                     dict(say="Example numbers: over the last twenty candles, the highest high is one hundred and "
                              "twelve, and the lowest low is ninety eight.", show="20 candles: high 112, low 98"),
                     dict(say="Some platforms also draw a middle line, halfway between. Here that's one hundred and "
                              "twelve plus ninety eight, divided by two: one hundred and five.",
                          show="Middle: (112 + 98) ÷ 2 = 105"),
                     dict(say="No averages, no smoothing. A new high pushes the upper line up straight away. It "
                              "only moves down when an old high drops out of the window.",
                          show="No smoothing: moves in steps"),
                 ]),
            dict(id="dcchart", chapter="A channel breakout", kind="pattern", fixed=True, heading="A channel breakout",
                 path=_DC_PATH, noise=0.02,
                 marks=(_line([(8, 0.7), (23, 0.7)], "accent", 2) +
                        _line([(23, 0.7), (23, 0.76), (24, 0.76)], "accent", 3) +
                        _line([p for p in _donchian_upper(_DC_PATH, 8, 0.7, 23) if p[0] >= 24], "accent", 4,
                              label="UPPER") +
                        _line([(14, 0.5), (24, 0.5)], "accent", 2) +
                        _line([(24, 0.5), (35, 0.5)], "accent", 4, label="LOWER") +
                        [{"kind": "arrow", "at": 23, "where": "high", "text": "NEW 20-CANDLE HIGH", "dx": -6,
                          "dy": 0.2, "color": "up", "phase": 3}]),
                 segs=[
                     dict(upto=23, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart. Price makes a high, falls to a low, and starts to climb "
                              "again."),
                     dict(upto=23, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Here's a hand-drawn sketch of the Donchian upper and lower lines. The upper line sits "
                              "at the highest high, and the lower line at the lowest low, of the last twenty candles."),
                     dict(upto=24, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="This candle closes above the upper line, making a new twenty candle high. Breakout "
                              "traders who use Donchian Channels watch for exactly this."),
                     dict(upto=36, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="Here the trend carried on, and the upper line stepped up with every new high. But many "
                              "channel breakouts fail and fall back inside, as you saw in the failed breakouts "
                              "lesson. Trend followers accept many small losses for the occasional big trend."),
                 ]),
            dict(id="compare", chapter="All four compared", kind="compare", heading="All four compared",
                 cols=["", "Built from", "Common use"],
                 rows=[["ATR", "Average true range", "Stop distance and position size"],
                       ["Bollinger", "20 SMA ± 2 standard deviations", "Squeeze, expansion, stretch"],
                       ["Keltner", "20 EMA ± a multiple of ATR", "Smoother channel, squeeze combo"],
                       ["Donchian", "Highest high, lowest low", "Breakouts, trailing exits"]],
                 segs=[
                     dict(rows=0, say="Let's put all four side by side."),
                     dict(rows=1, say="ATR is a single number, the average true range. It's mostly used for stop "
                                      "distance and position size."),
                     dict(rows=2, say="Bollinger Bands use standard deviation around a twenty SMA. Traders watch the "
                                      "squeeze, the expansion, and how stretched price is from the middle."),
                     dict(rows=3, say="Keltner Channels use ATR around an EMA. They're smoother, and sometimes used "
                                      "together with Bollinger to spot a squeeze."),
                     dict(rows=4, say="Donchian Channels use the highest high and lowest low. They're used for "
                                      "breakouts, and some traders trail their exits along the opposite line."),
                     dict(rows=4, say="All four describe the size of recent moves. None of them can tell you the next "
                                      "direction."),
                 ]),
            dict(id="fail", chapter="When they fail", kind="cards", heading="When they fail", segs=[
                dict(say="Let's be honest about the limits.", show=None),
                dict(say="They all lag. ATR and the bands are built from past candles. A sudden news spike arrives "
                         "before any of them can adjust.", show="They lag: news arrives first"),
                dict(say="A band touch isn't a signal. Price can walk the band in a trend, or slice through it.",
                     show="A band touch is not a signal"),
                dict(say="A squeeze doesn't give a direction, and the first breakout from a squeeze is often a fake.",
                     show="A squeeze has no direction"),
                dict(say="Channel breakouts fail often, especially in ranges, and losses add up with fees.",
                     show="Many channel breakouts fail"),
                dict(say="And an ATR stop still needs a real price level. If two times ATR puts your stop right on "
                         "an obvious level, normal noise may take it out.", show="ATR stops still need a real level"),
            ]),
            dict(id="practice", chapter="Practice routine", kind="flow", heading="Practice routine",
                 nodes=[("Add ATR", "Note its value"), ("Plan", "Stop and size"), ("Bands", "Mark squeezes"),
                        ("Replay", "What came next?"), ("Record", "In your journal")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine. Add ATR to your chart, and note its value on quiet days "
                                      "and busy days."),
                     dict(upto=1, say="For every practice trade, write down the stop distance in ATRs, and the size "
                                      "that keeps your risk the same."),
                     dict(upto=2, say="Add Bollinger Bands, and mark every squeeze you can find on past charts."),
                     dict(upto=3, say="Use bar replay to see what came next: a real move up, a real move down, or a "
                                      "fake."),
                     dict(upto=4, say="And record it all in your journal, with the losers."),
                     dict(upto=4, note="Volatility tools size the risk. They don't pick the direction.",
                          say="Test it on past charts and a demo account first. This is education, not financial "
                              "advice."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="High 105, low 101, previous close 99. What is the true range?",
                          options=["2", "4", "6"], answer=2, tag="DO THE MATH"),
                     dict(text="ATR doubles. Same dollar risk, same ATR stop rule. Your position size...",
                          options=["Doubles", "Halves", "Stays the same"], answer=1, tag="ATR SIZING"),
                     dict(text="What does a Bollinger squeeze tell you?",
                          options=["Price will rise", "Volatility is unusually low", "Price will fall"], answer=1,
                          tag="THE SQUEEZE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Today's high is one hundred and five, the low is one hundred "
                             "and one, and yesterday's close was ninety nine. What is the true range? A, two. B, four. "
                             "Or C, six.",
                          "The answer is C, six.",
                          "The largest of the three distances is from today's high to yesterday's close: one hundred "
                          "and five minus ninety nine is six.") +
                       _q(1, "Question two. ATR doubles. You keep the same dollar risk and the same ATR stop rule. What "
                             "happens to your position size? A, it doubles. B, it halves. Or C, it stays the same.",
                          "The answer is B, it halves.",
                          "The stop is twice as far away, so you need half the size to keep the same dollar risk.") +
                       _q(2, "Question three. What does a Bollinger squeeze tell you? A, price will rise. B, volatility "
                             "is unusually low. Or C, price will fall.",
                          "The answer is B, volatility is unusually low.",
                          "A squeeze measures quiet. It can be followed by a move either way, or a fake breakout.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Volatility is how much price moves, not where it goes.", show="Volatility: how much, not where"),
                dict(say="True range includes gaps. ATR averages it, and helps you set a stop and a size that keep "
                         "the dollar risk the same.", show="ATR: stop distance and size"),
                dict(say="Bollinger Bands are a twenty SMA plus and minus two standard deviations. They squeeze in "
                         "quiet markets and expand in busy ones.", show="Bollinger: squeeze and expansion"),
                dict(say="Keltner Channels use an EMA and ATR. Donchian Channels use the highest high and lowest "
                         "low.", show="Keltner: EMA ± ATR. Donchian: highs and lows."),
                dict(say="They all lag, and none of them gives a direction. Combine them with price levels and your "
                         "risk rule.", show="They size risk, they don't predict"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll learn trend strength tools: ADX, Supertrend and Parabolic SAR.",
                     show="Next: ADX, Supertrend and Parabolic SAR"),
                dict(say="Every indicator lesson is in the Indicators and Tools playlist, in order.",
                     show="All lessons: the Indicators & Tools playlist"),
                dict(say="Thanks for watching, and see you in lesson thirty four.", show="See you in lesson 34"),
            ]),
        ]),
}
