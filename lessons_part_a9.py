"""lessons_part_a9.py - A-35 to A-40 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

INDICATORS = "Indicators & Tools"


# ---------------------------------------------------------------- sketch helpers
# The indicator lines on the pattern charts below are SKETCHES: they are calculated from the straight
# lines between the chart's waypoints (the candles add a little random noise on top), so they show how
# each indicator behaves, not exact values. Every narrated number is in a fixed=True card/flow/table.
def _interp(pts, x):
    """Straight-line price between waypoints."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / float(x1 - x0)
    return pts[0][1] if x < pts[0][0] else pts[-1][1]


def _line(xy, color, phase, step=1, label=None):
    """Seg marks joining (x, y) points: a hand-drawn indicator line."""
    pts = [(x, round(y, 3)) for x, y in xy][::step]
    last = (xy[-1][0], round(xy[-1][1], 3))
    if pts[-1] != last:
        pts.append(last)
    out = []
    for (a, b), (c, d) in zip(pts, pts[1:]):
        out.append({"kind": "seg", "x0": a, "y0": b, "x1": c, "y1": d, "color": color, "phase": phase})
    if label and out:
        out[-1]["label"] = label
    return out


def _visible(hist):
    pts = [list(p) for p in hist if p[0] >= 0]
    if pts[0][0] != 0:
        pts.insert(0, [0, round(_interp(hist, 0), 3)])
    return pts


def _ichimoku(hist, x1=40, pad=0.015):
    """Tenkan (9), Kijun (26), Span A / Span B (52) shifted 26 ahead, from the waypoint line."""
    s = {x: _interp(hist, x) for x in range(hist[0][0], x1 + 1)}

    def hh(x, n):
        return max(s[i] for i in range(x - n + 1, x + 1)) + pad

    def ll(x, n):
        return min(s[i] for i in range(x - n + 1, x + 1)) - pad
    xs = range(hist[0][0] + 52, x1 + 1)
    ten = {x: (hh(x, 9) + ll(x, 9)) / 2 for x in xs}
    kij = {x: (hh(x, 26) + ll(x, 26)) / 2 for x in xs}
    spa = {x + 26: (ten[x] + kij[x]) / 2 for x in xs}
    spb = {x + 26: (hh(x, 52) + ll(x, 52)) / 2 for x in xs}
    return s, ten, kij, spa, spb


def _ichimoku_marks(hist, cloud_phase=3, tk_phase=2, chikou_phase=None, xend=40, cloud_end=43):
    s, ten, kij, spa, spb = _ichimoku(hist, xend)
    m = []
    for x in range(0, cloud_end + 1):
        a, b = spa[x], spb[x]
        m.append({"kind": "seg", "x0": x, "y0": round(min(a, b), 3), "x1": x, "y1": round(max(a, b), 3),
                  "color": "up" if a >= b else "down", "phase": cloud_phase})
    m += _line([(x, spa[x]) for x in range(0, cloud_end + 1)], "up", cloud_phase, step=2)
    m += _line([(x, spb[x]) for x in range(0, cloud_end + 1)], "down", cloud_phase, step=2)
    m += _line([(x, ten[x]) for x in range(0, xend + 1)], "accent", tk_phase, step=2)
    m += _line([(x, kij[x]) for x in range(0, xend + 1)], "entry", tk_phase, step=2)
    if chikou_phase is not None:
        m += _line([(x, s[x + 26]) for x in range(0, xend - 26 + 1)], "text", chikou_phase, step=2)
    return m


_ICHI_TREND = [[-90, 0.95], [-40, 0.72], [-30, 0.78], [8, 0.33], [12, 0.4], [16, 0.31], [20, 0.36], [33, 0.8],
               [36, 0.72], [40, 0.84]]
_ICHI_CHOP = [[-90, 0.3], [-50, 0.62], [-30, 0.5], [-10, 0.6], [0, 0.52], [4, 0.62], [8, 0.47], [12, 0.6],
              [16, 0.45], [20, 0.61], [24, 0.46], [28, 0.6], [32, 0.47], [36, 0.6], [40, 0.52]]


def _cci(hist, x, n=20):
    w = [_interp(hist, i) for i in range(x - n + 1, x + 1)]
    m = sum(w) / n
    md = sum(abs(v - m) for v in w) / n
    return (w[-1] - m) / (0.015 * md) if md > 1e-9 else 0.0


def _wr(hist, x, n=14, pad=0.01):
    w = [_interp(hist, i) for i in range(x - n + 1, x + 1)]
    hh, ll = max(w) + pad, min(w) - pad
    return (hh - w[-1]) / (hh - ll) * -100


def _cci_y(v):
    """CCI value -> y in the lower band (0.15 = zero, +/-100 = 0.15 +/- 0.08)."""
    return 0.15 + max(-250.0, min(250.0, v)) / 250.0 * 0.2


def _wr_y(v):
    """Williams %R value (0 .. -100) -> y in the lower band (0 = 0.30, -100 = 0.02)."""
    return 0.30 + v / 100.0 * 0.28


_CCI_TREND = [[-25, 0.5], [-15, 0.55], [-5, 0.48], [0, 0.52], [4, 0.56], [8, 0.5], [12, 0.53], [28, 0.9],
              [31, 0.86], [33, 0.92], [40, 0.62]]
_WR_RANGE = [[-15, 0.5], [-8, 0.64], [0, 0.47], [5, 0.64], [10, 0.46], [15, 0.65], [20, 0.46], [24, 0.6],
             [27, 0.66], [36, 0.95], [38, 0.93]]


def _fy(price):
    """Fibonacci example chart: price 100 -> y 0.15, price 200 -> y 0.60."""
    return round(0.15 + (price - 100) * 0.0045, 4)


_FIB_PATH = [[0, 0.17], [2, _fy(100)], [15, _fy(200)], [21, _fy(150)], [23, 0.43], [27, 0.52], [29, 0.49],
             [38, 0.86], [40, 0.84]]
_FIB_RET = [(23.6, 176.4), (38.2, 161.8), (50, 150), (61.8, 138.2), (78.6, 121.4)]
_FIB_EXT = [(127.2, 227.2), (161.8, 261.8)]
_FIB_SWING = [{"kind": "point", "at": 2, "where": "low", "label": "SWING LOW 100", "phase": 1},
              {"kind": "point", "at": 15, "where": "high", "label": "SWING HIGH 200", "phase": 1}]


def _fib_levels(levels, phase, x0, color=None):
    out = []
    for r, price in levels:
        c = color or ("level" if r in (38.2, 50, 61.8) else "muted")
        out.append({"kind": "hline", "y": _fy(price), "label": "%g%% · %g" % (r, price), "color": c,
                    "dashed": True, "x0": x0, "phase": phase})
    return out


def _py(price, p_y=0.4):
    """Pivot example charts: P = 105 sits at p_y, 1 point = 0.04."""
    return round(p_y + (price - 105) * 0.04, 3)


def _pivot_lines(levels, p_y, phase):
    out = []
    for name, price, color in levels:
        out.append({"kind": "hline", "y": _py(price, p_y), "label": "%s %g" % (name, price), "color": color,
                    "dashed": name != "P", "phase": phase})
    return out


LESSONS = {
    # ------------------------------------------------------------------ A-35  (topic 258)
    "a35_ichimoku_cloud": dict(
        code="A-35", track="A", topics=[258], playlist=INDICATORS,
        title="The Ichimoku Cloud",
        titles=["The Ichimoku Cloud Explained for Beginners: All Five Lines, With Worked Examples",
                "Ichimoku Cloud: Tenkan-sen, Kijun-sen, Senkou Spans and Chikou Span (Indicators Lesson 35)",
                "How to Read the Ichimoku Cloud, and Where It Gives False Signals"],
        thumb=("ICHIMOKU", "CLOUD", "EXPLAINED"), thumb_tag="INDICATORS LESSON 35",
        thumb_setup="impulse", panel_tag="INDICATORS\nlesson 35",
        level="Indicators & Tools - lesson 35", seo_setup=None,
        extra_tags=["ichimoku cloud explained", "ichimoku for beginners", "tenkan sen kijun sen",
                    "senkou span a and b", "chikou span", "how to read ichimoku", "ichimoku settings 9 26 52",
                    "kumo cloud trading", "technical indicators course"],
        hashtags=["#ichimoku", "#technicalanalysis", "#tradingforbeginners", "#learntotrade"],
        summary=("Lesson 35 of the ShinobiMaster Trading Academy, in the Indicators & Tools playlist. Learn the "
                 "five lines of the Ichimoku cloud: Tenkan-sen, Kijun-sen, Senkou Span A, Senkou Span B and "
                 "Chikou Span, how each is calculated with the common 9, 26 and 52 settings, and how to read the "
                 "cloud, with a worked example in example numbers. Then see honestly where Ichimoku lags and gives "
                 "false signals in sideways markets. Includes a quiz. Not financial advice."),
        objectives=["What the Ichimoku cloud is, and where it came from",
                    "The five lines and their common 9/26/52 settings",
                    "A worked example: every line in example numbers",
                    "How to read price, the cloud and the Chikou Span",
                    "False signals in chop, and why the cloud lags",
                    "A simple reading checklist, practice and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="impulse", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="The Ichimoku cloud looks scary the first time you see it. Five lines, a shaded cloud, and "
                              "one line that seems to be drawn in the wrong place."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="But every one of those lines is built from simple maths you can do by hand: the middle "
                              "of a recent high and low."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the Indicators and Tools playlist. Today you'll learn all five Ichimoku "
                              "lines, how to read them, and where they give false signals."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what the Ichimoku cloud is, and where it came from.",
                     show="What Ichimoku is, and where it came from"),
                dict(say="Then the five lines, with their common settings of nine, twenty six and fifty two.",
                     show="The five lines: 9, 26 and 52"),
                dict(say="Next, a worked example, where we calculate every line with example numbers.",
                     show="A worked example in numbers"),
                dict(say="Then how to read price, the cloud and the lagging line on a chart.",
                     show="Reading the cloud on a chart"),
                dict(say="And finally, false signals, lag, a simple checklist, and a quiz.",
                     show="False signals, lag, a checklist and a quiz"),
            ]),
            dict(id="whatis", chapter="What is Ichimoku?", kind="cards", heading="What is Ichimoku?", segs=[
                dict(say="Let's start with the name.", show=None),
                dict(say="Ichimoku Kinko Hyo is Japanese. It's often translated as the one glance equilibrium "
                         "chart. The idea is to see trend, momentum and key levels in one look.",
                     show="ICHIMOKU: a one-glance chart"),
                dict(say="It was developed in Japan by a newspaper writer, Goichi Hosoda, long before home "
                         "computers, and it was published in the late nineteen sixties.",
                     show="Developed by Goichi Hosoda, published in the 1960s"),
                dict(say="It's a trend tool. It tries to answer three questions: which way is the trend, how "
                         "strong is short-term momentum, and where are the nearby levels?",
                     show="Trend, momentum and levels"),
                dict(say="Most of its lines use midpoints. A midpoint is the highest high plus the lowest low, "
                         "divided by two. It's the middle of the recent range, not an average of closes.",
                     show="MIDPOINT = (highest high + lowest low) ÷ 2"),
                dict(say="Like every indicator, it's built only from past prices. Keep that in mind, because "
                         "some of its names sound like predictions.", show="Built from past prices only"),
            ]),
            dict(id="lines", chapter="The five lines", kind="compare", fixed=True, heading="The five lines",
                 cols=["", "Plain name", "Common calculation"],
                 rows=[["Tenkan-sen", "Conversion line", "(9-period high + low) ÷ 2"],
                       ["Kijun-sen", "Base line", "(26-period high + low) ÷ 2"],
                       ["Senkou Span A", "Leading span A", "(Tenkan + Kijun) ÷ 2, shifted 26 ahead"],
                       ["Senkou Span B", "Leading span B", "(52-period high + low) ÷ 2, shifted 26 ahead"],
                       ["Chikou Span", "Lagging span", "Today's close, shifted 26 back"]],
                 segs=[
                     dict(rows=0, say="Here are the five lines, with the most common default settings. Check your "
                                      "platform's settings, because they can be changed."),
                     dict(rows=1, say="The Tenkan-sen, or conversion line, is the midpoint of the last nine candles. "
                                      "It's the fast line."),
                     dict(rows=2, say="The Kijun-sen, or base line, is the midpoint of the last twenty six candles. "
                                      "It's the slower line."),
                     dict(rows=3, say="Senkou Span A, or leading span A, is the average of the Tenkan and the Kijun. "
                                      "It's plotted twenty six candles ahead, to the right of today."),
                     dict(rows=4, say="Senkou Span B, or leading span B, is the midpoint of the last fifty two "
                                      "candles, also plotted twenty six candles ahead."),
                     dict(rows=5, say="And the Chikou Span, or lagging span, is simply today's close, plotted twenty "
                                      "six candles back, to the left. The space between the two Senkou spans is the "
                                      "cloud."),
                 ]),
            dict(id="settings", chapter="Why 9, 26 and 52?", kind="cards", fixed=True,
                 heading="Why 9, 26 and 52?", segs=[
                     dict(say="Why those numbers?", show=None),
                     dict(say="They're usually explained by history. When Ichimoku was created, many Japanese markets "
                              "traded six days a week.", show="Created when markets traded 6 days a week"),
                     dict(say="Nine is about a week and a half of trading days, twenty six about a month, and fifty "
                              "two about two months.", show="9 ≈ 1.5 weeks · 26 ≈ 1 month · 52 ≈ 2 months"),
                     dict(say="Most platforms still use nine, twenty six and fifty two by default, on every "
                              "timeframe. Some traders change them, especially in markets that trade every day.",
                          show="Default 9 / 26 / 52 on most platforms"),
                     dict(say="Platforms can also differ in small details, like whether the shift is twenty six or "
                              "twenty five candles. Check your platform, and keep the same settings while you test.",
                          show="Small details differ: check your platform"),
                     dict(say="There's nothing magic in the numbers. What matters is understanding what each line "
                              "measures.", show="Understand the lines, not the magic"),
                 ]),
            dict(id="example", chapter="Worked example", kind="flow", fixed=True,
                 heading="Worked example (example numbers)",
                 nodes=[("Tenkan", "(110 + 100) ÷ 2 = 105"), ("Kijun", "(116 + 96) ÷ 2 = 106"),
                        ("Span A", "(105 + 106) ÷ 2 = 105.5"), ("Span B", "(120 + 86) ÷ 2 = 103"),
                        ("Cloud", "103 to 105.5, 26 ahead")],
                 segs=[
                     dict(upto=0, say="Let's calculate every line with example numbers. Over the last nine candles, the "
                                      "highest high is one hundred and ten, and the lowest low is one hundred. The "
                                      "Tenkan-sen is the middle: one hundred and five."),
                     dict(upto=1, say="Over the last twenty six candles, the high is one hundred and sixteen, and the "
                                      "low is ninety six. The Kijun-sen is one hundred and six."),
                     dict(upto=2, say="Senkou Span A is the average of those two lines. One hundred and five plus one "
                                      "hundred and six, divided by two, is one hundred and five point five."),
                     dict(upto=3, say="Over fifty two candles, the high is one hundred and twenty, and the low is "
                                      "eighty six. Senkou Span B is one hundred and three."),
                     dict(upto=4, say="So the cloud runs from one hundred and three to one hundred and five point five, "
                                      "and it's drawn twenty six candles ahead of today."),
                     dict(upto=4, note="Close 108: above the cloud. Chikou: 108 vs 101, 26 candles ago.",
                          say="If today's close is one hundred and eight, price is above the cloud. And if the close "
                              "twenty six candles ago was one hundred and one, the Chikou Span sits above that old "
                              "price."),
                 ]),
            dict(id="cloud", chapter="The cloud (Kumo)", kind="cards", heading="The cloud (Kumo)", segs=[
                dict(say="Now the part everyone notices: the cloud, called the Kumo in Japanese.", show=None),
                dict(say="The cloud is the space between Senkou Span A and Senkou Span B. Many platforms shade it "
                         "green when Span A is on top, and red when Span B is on top. Colours vary.",
                     show="Span A on top = often green. B on top = often red."),
                dict(say="Price above the cloud suggests an uptrend. Price below the cloud suggests a downtrend.",
                     show="Above = uptrend bias. Below = downtrend bias."),
                dict(say="Price inside the cloud means there's no clear trend. Many Ichimoku traders simply wait.",
                     show="Inside the cloud = no clear trend"),
                dict(say="A thick cloud means the recent highs and lows are far apart. Traders often see it as a "
                         "stronger zone of support or resistance than a thin one.",
                     show="Thick cloud = often a stronger zone"),
                dict(say="When Span A and Span B cross, the cloud changes colour. Traders call that a twist. Because "
                         "the spans are plotted ahead, you see the twist on the right of the chart first.",
                     show="A and B cross = the cloud twists"),
            ]),
            dict(id="reading", chapter="Reading it on a chart", kind="pattern", fixed=True,
                 heading="Reading it on a chart", path=_visible(_ICHI_TREND), noise=0.015,
                 marks=_ichimoku_marks(_ICHI_TREND, cloud_phase=3, tk_phase=2, chikou_phase=4) + [
                     {"kind": "text", "x": 44, "y": 0.8, "text": "TENKAN", "color": "accent", "ha": "left", "phase": 2},
                     {"kind": "text", "x": 44, "y": 0.53, "text": "KIJUN", "color": "entry", "ha": "left", "phase": 2},
                     {"kind": "text", "x": 44, "y": 0.65, "text": "CLOUD", "color": "down", "ha": "left", "phase": 3},
                     {"kind": "text", "x": 15, "y": 0.9, "text": "CHIKOU", "color": "text", "ha": "left", "phase": 4},
                     {"kind": "arrow", "at": 28, "where": "low", "text": "ABOVE THE CLOUD", "dx": 6, "dy": -0.25,
                      "color": "text", "phase": 5}],
                 segs=[
                     dict(upto=41, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart, with hand-made sketches of the Ichimoku lines. Price "
                              "falls, goes sideways for a while, and then rallies hard."),
                     dict(upto=41, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The yellow line is the Tenkan-sen, and the blue line is the Kijun-sen. During the fall, "
                              "the fast Tenkan stays below the Kijun. In the rally, it crosses above."),
                     dict(upto=41, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Now the cloud. At first, price is far below it. During the rally, price climbs into the "
                              "cloud and then closes above it."),
                     dict(upto=41, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="The white line on the left is the Chikou Span: recent closes drawn twenty six candles "
                              "back. It's now well above the old prices, which Ichimoku traders read as confirmation."),
                     dict(upto=41, phase=5, label="ILLUSTRATIVE SKETCH",
                          say="But notice when price cleared the cloud. The rally was already more than half done. And "
                              "the cloud is still red, because it's built from older, lower prices. That's lag."),
                 ]),
            dict(id="chikou", chapter="The Chikou Span", kind="cards", heading="The Chikou Span", segs=[
                dict(say="The Chikou Span confuses almost everyone at first, so let's slow down.", show=None),
                dict(say="It isn't calculated from anything. It's just today's close, drawn twenty six candles to the "
                         "left.", show="Today's close, drawn 26 candles back"),
                dict(say="That makes one comparison easy to see: is today's close above or below the price from "
                         "twenty six candles ago?", show="Compares today with 26 candles ago"),
                dict(say="Above the old prices suggests upward momentum. Below suggests downward momentum. Tangled "
                         "in the old candles suggests no clear direction.",
                     show="Above = up. Below = down. Tangled = unclear."),
                dict(say="It doesn't look into the future. It's drawn in the past, so it never shows anything you "
                         "couldn't already see on today's candle.", show="It shows the past, not the future"),
            ]),
            dict(id="signals", chapter="Common signals", kind="compare", heading="Common Ichimoku signals",
                 cols=["", "What traders look for", "Watch out"],
                 rows=[["Price vs cloud", "Close above or below the cloud", "Late: often after a big move"],
                       ["TK cross", "Tenkan crosses the Kijun", "Whipsaws in sideways markets"],
                       ["Cloud twist", "Span A crosses Span B", "Built from old prices"],
                       ["Chikou", "Clear of the old candles", "Same info as today's close"],
                       ["Kijun as a level", "Pullbacks that hold near it", "Price slices through it often"]],
                 segs=[
                     dict(rows=0, say="Here are the signals you'll hear about most, with the honest catch for each."),
                     dict(rows=1, say="Price closing above or below the cloud is the big trend signal. The catch: it "
                                      "often comes after a large part of the move."),
                     dict(rows=2, say="A TK cross is the Tenkan crossing the Kijun. It works like a moving average "
                                      "crossover, and it whipsaws in sideways markets, just like one."),
                     dict(rows=3, say="A cloud twist is Span A crossing Span B. It looks like an early warning, because "
                                      "it's drawn ahead, but it's made from prices that already happened."),
                     dict(rows=4, say="The Chikou being clear of the old candles is used as confirmation. But it's the "
                                      "same information as today's close."),
                     dict(rows=5, say="And many traders watch the Kijun as a level for pullbacks, or for a stop. Price "
                                      "respects it sometimes, and slices straight through it other times."),
                 ]),
            dict(id="chop", chapter="Ichimoku in chop", kind="pattern", fixed=True, heading="Ichimoku in chop",
                 path=_visible(_ICHI_CHOP), noise=0.015,
                 marks=_ichimoku_marks(_ICHI_CHOP, cloud_phase=1, tk_phase=2) + [
                     {"kind": "text", "x": 20, "y": 0.7, "text": "THIN, FLAT CLOUD", "color": "up", "phase": 1},
                     {"kind": "text", "x": 20, "y": 0.36, "text": "TANGLED LINES", "color": "accent", "phase": 2}],
                 segs=[
                     dict(upto=41, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Now an illustrative sideways market. Price swings up and down, and goes nowhere. Look at "
                              "the cloud. It's thin and flat, and price keeps poking through it from both sides."),
                     dict(upto=41, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Add the Tenkan and the Kijun. They're flat and tangled together, so every small swing "
                              "creates another cross."),
                     dict(upto=41, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="A trader taking every cross, or every move through the cloud, would be stopped out again "
                              "and again. A thin, flat cloud with tangled lines is usually a reason to wait."),
                 ]),
            dict(id="fail", chapter="False signals", kind="cards", heading="Where Ichimoku fails", segs=[
                dict(say="Let's be completely honest about where Ichimoku goes wrong.", show=None),
                dict(say="Sideways markets. Thin clouds and tangled lines produce one false signal after another.",
                     show="Chop: false signal after false signal"),
                dict(say="Late entries. By the time every line agrees, much of the move can be over, and the stop "
                         "below the cloud or the Kijun can be a long way away.",
                     show="Everything agrees = often late, wide stops"),
                dict(say="Sudden news. A surprise can move price far through the cloud in one candle. No line can see "
                         "it coming.", show="News moves faster than the cloud"),
                dict(say="Too many rules. With five lines, it's easy to find one that agrees with what you already "
                         "want to do. That's not confirmation, that's bias.",
                     show="Five lines = easy to cherry-pick"),
                dict(say="Nothing here works every time. Ichimoku describes the trend. It doesn't promise what comes "
                         "next.", show="It describes. It doesn't promise."),
            ]),
            dict(id="lag", chapter="Leading, but lagging", kind="cards", heading="Leading, but lagging", segs=[
                dict(say="One more honest point, about the names.", show=None),
                dict(say="Senkou means leading. But the leading spans are not forecasts. They're old midpoints, moved "
                         "twenty six candles to the right.", show="Leading spans = old data moved forward"),
                dict(say="Span B uses fifty two candles, so it's one of the slowest lines you'll ever put on a chart.",
                     show="Span B: 52 candles, very slow"),
                dict(say="That's why, in our chart, the cloud was still red while price was racing higher. The cloud "
                         "was showing where the market used to be.", show="The cloud shows where price used to be"),
                dict(say="Treat the cloud as a map of recent levels and trend, not as a prediction of where price "
                         "will go.", show="A map of recent levels, not a forecast"),
            ]),
            dict(id="checklist", chapter="A reading checklist", kind="flow", heading="A simple reading checklist",
                 nodes=[("Trend", "Price vs cloud"), ("Momentum", "Tenkan vs Kijun"), ("Confirm", "Chikou is clear"),
                        ("Level", "Kijun or cloud edge"), ("Risk", "Stop and size")],
                 segs=[
                     dict(upto=0, say="Here's one simple way to read the chart, in order. It's a framework to test, not "
                                      "a rule that wins on its own. First, the trend: is price above, below, or inside "
                                      "the cloud?"),
                     dict(upto=1, say="Second, momentum: is the Tenkan above or below the Kijun, and does it agree with "
                                      "the trend?"),
                     dict(upto=2, say="Third, confirmation: is the Chikou Span clear of the old candles, or tangled in "
                                      "them?"),
                     dict(upto=3, say="Fourth, levels: where are the Kijun and the cloud edges? Those are the nearby "
                                      "areas where pullbacks are often watched."),
                     dict(upto=4, say="And fifth, risk. Decide where your idea is wrong, put the stop beyond that, and "
                                      "size the position from your risk rule."),
                     dict(upto=4, note="If the answers don't agree, the simplest choice is no trade.",
                          say="If the answers disagree, for example price is inside the cloud, the simplest choice is "
                              "to wait."),
                 ]),
            dict(id="practice", chapter="Practice routine", kind="cards", heading="Practice routine", segs=[
                dict(say="Here's how to practise without risking money.", show=None),
                dict(say="Add Ichimoku with its default settings to a chart, and write down which settings your "
                         "platform uses.", show="1. Add it with the default settings"),
                dict(say="Use bar replay to step through at least twenty trends and twenty sideways periods.",
                     show="2. Replay trends AND sideways periods"),
                dict(say="Each time price closes above or below the cloud, write down what happened next, in R, "
                         "including the losers.", show="3. Record every cloud break, in R"),
                dict(say="Compare the trend periods with the sideways ones. You'll quickly see where the cloud helps "
                         "and where it misleads.", show="4. Compare trends with chop"),
                dict(say="Then try your rules on a demo account before any real money. This is education, not "
                         "financial advice.", show="5. Demo first. Not financial advice."),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Over 9 candles the high is 110 and the low is 100. What is the Tenkan-sen?",
                          options=["100", "105", "110"], answer=1, tag="DO THE MATH"),
                     dict(text="Price is inside a thin, flat cloud. What does that usually suggest?",
                          options=["A strong uptrend", "No clear trend", "A sure breakout"], answer=1,
                          tag="INSIDE THE CLOUD"),
                     dict(text="What is the Chikou Span?",
                          options=["Today's close drawn 26 back", "A forecast of price", "A 52-period average"],
                          answer=0, tag="CHIKOU SPAN"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Over the last nine candles, the high is one hundred and ten, and "
                             "the low is one hundred. What is the Tenkan-sen? A, one hundred. B, one hundred and five. "
                             "Or C, one hundred and ten.",
                          "The answer is B, one hundred and five.",
                          "The Tenkan-sen is the midpoint of the nine-candle range. One hundred and ten plus one hundred "
                          "is two hundred and ten, divided by two is one hundred and five.") +
                       _q(1, "Question two. Price is inside a thin, flat cloud. What does that usually suggest? A, a "
                             "strong uptrend. B, no clear trend. Or C, a sure breakout.",
                          "The answer is B, no clear trend.",
                          "Inside the cloud, the trend is unclear, and thin, flat clouds often come with chop. Nothing "
                          "makes a breakout sure.") +
                       _q(2, "Question three. What is the Chikou Span? A, today's close drawn twenty six candles back. "
                             "B, a forecast of price. Or C, a fifty two period average.",
                          "The answer is A.",
                          "The Chikou Span is simply today's close, shifted twenty six candles to the left. It shows "
                          "the past, not the future.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Ichimoku uses midpoints: the highest high plus the lowest low, divided by two.",
                     show="Midpoints of recent highs and lows"),
                dict(say="The Tenkan-sen uses nine candles and the Kijun-sen twenty six. Senkou Span A and B form the "
                         "cloud, plotted twenty six ahead.", show="Tenkan 9, Kijun 26, Spans form the cloud"),
                dict(say="The Chikou Span is today's close, drawn twenty six candles back.",
                     show="Chikou: today's close, 26 back"),
                dict(say="Above the cloud suggests an uptrend, below a downtrend, and inside means no clear trend.",
                     show="Above, below, or inside the cloud"),
                dict(say="It lags, and it whipsaws in chop. Test it on past charts and on a demo before you trust it.",
                     show="It lags and whipsaws. Test first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll look at three momentum oscillators: CCI, Williams percent R, and "
                         "the rate of change.", show="Next: Momentum Oscillators: CCI, Williams %R, ROC"),
                dict(say="Every lesson on indicators is in the Indicators and Tools playlist, in order.",
                     show="All lessons: the Indicators & Tools playlist"),
                dict(say="Thanks for watching, and see you in lesson thirty six.", show="See you in lesson 36"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-36  (topics 259, 260, 261, 262)
    "a36_cci_williams_r_roc": dict(
        code="A-36", track="A", topics=[259, 260, 261, 262], playlist=INDICATORS,
        title="Momentum Oscillators: CCI, Williams %R, ROC",
        titles=["CCI, Williams %R, ROC and Momentum Explained: How Each Oscillator Is Calculated",
                "Momentum Oscillators for Beginners: CCI vs Williams %R vs Rate of Change (Lesson 36)",
                "Overbought Isn't a Sell Signal: CCI, Williams %R and ROC, With Worked Examples"],
        thumb=("CCI, %R", "& ROC", "EXPLAINED"), thumb_tag="INDICATORS LESSON 36",
        thumb_setup="flag", panel_tag="INDICATORS\nlesson 36",
        level="Indicators & Tools - lesson 36", seo_setup=None,
        extra_tags=["cci indicator explained", "commodity channel index", "williams percent r",
                    "williams %r explained", "rate of change indicator", "momentum indicator",
                    "overbought oversold explained", "momentum oscillators", "technical indicators course"],
        hashtags=["#cci", "#williamsr", "#technicalanalysis", "#tradingforbeginners"],
        summary=("Lesson 36 of the ShinobiMaster Trading Academy, in the Indicators & Tools playlist. Learn four "
                 "momentum tools: the Momentum indicator, Rate of Change (ROC), the Commodity Channel Index (CCI) "
                 "and Williams %R, each with a tiny worked example in example numbers and common default "
                 "settings. See how to read them, why overbought is not a sell signal in a strong trend, and why "
                 "these four mostly measure the same thing. Includes a quiz. Not financial advice."),
        objectives=["What momentum means, and what an oscillator is",
                    "Momentum and ROC, with a worked example",
                    "The CCI step by step, with example numbers",
                    "Williams %R, and its upside-down scale",
                    "Overbought in trends, and other false signals",
                    "Why they overlap, a test plan, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="flag", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Price doesn't only move up or down. It moves fast or slow. Traders call that speed "
                              "momentum."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Dozens of indicators try to measure it. Many of them have scary names, but the maths "
                              "behind them is surprisingly simple."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Indicators and Tools. Today: four momentum tools, the Momentum "
                              "indicator, Rate of Change, CCI and Williams percent R, worked out by hand, with their "
                              "honest limits."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what momentum means, and what an oscillator is.",
                     show="Momentum, and what an oscillator is"),
                dict(say="Then Momentum and Rate of Change, the simplest two, with a worked example.",
                     show="Momentum and ROC, worked by hand"),
                dict(say="Next, the CCI, step by step with example numbers.", show="The CCI, step by step"),
                dict(say="Then Williams percent R, and its strange upside-down scale.",
                     show="Williams %R and its scale"),
                dict(say="And finally, false signals, why these tools overlap, a test plan, and a quiz.",
                     show="False signals, overlap, a test plan, a quiz"),
            ]),
            dict(id="momentum", chapter="What momentum means", kind="cards", heading="What momentum means", segs=[
                dict(say="Let's start with two words.", show=None),
                dict(say="Momentum is how fast price is changing. A strong rally has strong upward momentum. A slow "
                         "drift has weak momentum.", show="MOMENTUM = how fast price is changing"),
                dict(say="An oscillator is an indicator that swings back and forth, usually in a panel below the "
                         "chart, around a middle line or between two limits.",
                     show="OSCILLATOR: swings in a panel below the chart"),
                dict(say="Some oscillators are bounded, which means they have fixed limits, like zero to minus one "
                         "hundred. Others are unbounded, and can go as far as price pushes them.",
                     show="Bounded = fixed limits. Unbounded = no limits."),
                dict(say="Overbought means price has risen a lot, and fast, compared with its recent past. "
                         "Oversold means it has fallen a lot, and fast.",
                     show="OVERBOUGHT / OVERSOLD: a big, fast move"),
                dict(say="Here's the key idea for this whole lesson. Overbought does not mean price must fall. "
                         "Strong trends can stay overbought for a long time.",
                     show="Overbought is NOT a sell signal by itself"),
            ]),
            dict(id="roc", chapter="Momentum and ROC", kind="flow", fixed=True,
                 heading="Momentum and ROC (example numbers)",
                 nodes=[("Now", "Close 105"), ("10 ago", "Close 100"), ("Momentum", "105 − 100 = +5"),
                        ("ROC", "5 ÷ 100 × 100 = +5%"), ("Falling", "95: −5 and −5%")],
                 segs=[
                     dict(upto=0, say="The two simplest momentum tools compare today's close with the close a set "
                                      "number of candles ago. With example numbers, today's close is one hundred and "
                                      "five."),
                     dict(upto=1, say="Ten candles ago, the close was one hundred. Ten is a common setting, but check "
                                      "your platform, because lengths vary."),
                     dict(upto=2, say="The Momentum indicator is simply the difference: one hundred and five minus one "
                                      "hundred is plus five, in price points."),
                     dict(upto=3, say="Rate of Change, or ROC, turns that into a percentage. Five divided by one "
                                      "hundred, times one hundred, is plus five percent."),
                     dict(upto=4, say="If today's close were ninety five instead, Momentum would be minus five, and ROC "
                                      "minus five percent. Above zero means higher than before. Below zero means "
                                      "lower."),
                     dict(upto=4, note="Both cross zero when today's close equals the old close.",
                          say="Both lines cross zero when today's close is the same as the close ten candles ago. "
                              "That zero line is the one most traders watch."),
                 ]),
            dict(id="rocvsmom", chapter="Points vs percent", kind="cards", fixed=True, heading="Points vs percent",
                 segs=[
                     dict(say="So why have two versions of the same idea?", show=None),
                     dict(say="Momentum is measured in price points. A move of five points is a big deal on a market "
                              "priced at one hundred.", show="Momentum: in price points"),
                     dict(say="But on a market priced at one thousand, five points is only half a percent. Five "
                              "divided by one thousand is zero point five percent.",
                          show="5 points on 1,000 = only 0.5%"),
                     dict(say="ROC is measured in percent, so you can compare it across markets with very different "
                              "prices, or across years when price has changed a lot.",
                          show="ROC: in percent, easy to compare"),
                     dict(say="Apart from the units, the lines have the same shape. They rise and fall together, and "
                              "they cross zero at the same moment.", show="Same shape, same zero crosses"),
                 ]),
            dict(id="cci", chapter="The CCI, by hand", kind="flow", fixed=True,
                 heading="The CCI, by hand (5 periods)",
                 nodes=[("Typical price", "(H + L + C) ÷ 3"), ("Five TPs", "100, 102, 101, 103, 104"),
                        ("Average", "510 ÷ 5 = 102"), ("Mean dev.", "6 ÷ 5 = 1.2"),
                        ("CCI", "2 ÷ (0.015 × 1.2) ≈ 111")],
                 segs=[
                     dict(upto=0, say="Now the Commodity Channel Index, or CCI, introduced by Donald Lambert in 1980. "
                                      "It starts with the typical price of each candle: the high, plus the low, plus "
                                      "the close, divided by three."),
                     dict(upto=1, say="The common setting is twenty candles, but let's use five, to keep the example "
                                      "numbers small. The last five typical prices are one hundred, one hundred and "
                                      "two, one hundred and one, one hundred and three, and one hundred and four."),
                     dict(upto=2, say="Their total is five hundred and ten, so their average is one hundred and two."),
                     dict(upto=3, say="Next, the mean deviation: how far each one is from the average, ignoring the sign. "
                                      "That's two, zero, one, one and two. They add up to six, so the average distance "
                                      "is one point two."),
                     dict(upto=4, say="Finally, take the latest typical price minus the average, which is two, and "
                                      "divide by zero point zero one five times the mean deviation. Two divided by zero "
                                      "point zero one eight is about one hundred and eleven."),
                     dict(upto=4, note="CCI ≈ +111: above +100, an unusually strong reading.",
                          say="A CCI of about plus one hundred and eleven means price is unusually far above its "
                              "recent average, compared with how much it normally moves."),
                 ]),
            dict(id="ccires", chapter="Reading the CCI", kind="cards", heading="Reading the CCI", segs=[
                dict(say="So how do traders read the CCI?", show=None),
                dict(say="The constant, zero point zero one five, was chosen so that most readings fall between minus "
                         "one hundred and plus one hundred.", show="Most readings fall between −100 and +100"),
                dict(say="Above plus one hundred means price is unusually high compared with its average. Below minus "
                         "one hundred means unusually low.", show="Above +100 = unusually high. Below −100 = low."),
                dict(say="The CCI is unbounded. In a strong move it can reach two hundred, three hundred or more.",
                     show="Unbounded: it can go far beyond ±100"),
                dict(say="Some traders sell when CCI is above plus one hundred, hoping for a turn. Others treat a move "
                         "above plus one hundred as a sign of strength. The same reading, two opposite ideas.",
                     show="Same reading, two opposite uses"),
                dict(say="That alone tells you something. The indicator describes a move. It doesn't tell you what to "
                         "do.", show="It describes. You decide."),
            ]),
            dict(id="ccichart", chapter="CCI in a strong trend", kind="pattern", fixed=True,
                 heading="CCI in a strong trend", path=_visible(_CCI_TREND), noise=0.012,
                 marks=[{"kind": "hline", "y": 0.23, "label": "+100", "color": "muted", "dashed": True, "phase": 2},
                        {"kind": "hline", "y": 0.15, "label": "0", "color": "muted", "dashed": True, "phase": 2},
                        {"kind": "hline", "y": 0.07, "label": "−100", "color": "muted", "dashed": True, "phase": 2},
                        {"kind": "text", "x": 0, "y": 0.4, "text": "CCI (20) SKETCH", "color": "accent", "ha": "left",
                         "phase": 2}]
                       + _line([(x, _cci_y(_cci(_CCI_TREND, x))) for x in range(0, 29)], "accent", 2)
                       + _line([(x, _cci_y(_cci(_CCI_TREND, x))) for x in range(28, 41)], "accent", 4)
                       + [{"kind": "text", "x": 21, "y": 0.4, "text": "ABOVE +100 FOR WEEKS", "color": "text",
                           "phase": 3},
                          {"kind": "point", "at": 33, "where": "high", "label": "TOP", "phase": 4}],
                 segs=[
                     dict(upto=29, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart. Price goes sideways, and then starts a strong rally."),
                     dict(upto=29, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Below it is a sketch of a twenty period CCI. In the sideways part, it swings around "
                              "zero. When the rally starts, it jumps above plus one hundred."),
                     dict(upto=29, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="And it stays there, candle after candle, while price keeps climbing. A trader who sold "
                              "every overbought reading would have been fighting the trend the whole way up."),
                     dict(upto=41, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="When the top finally comes, the CCI drops below zero only after price has already "
                              "fallen a long way. Like every indicator here, it's built from past prices, so it lags."),
                 ]),
            dict(id="wr", chapter="Williams %R, by hand", kind="flow", fixed=True,
                 heading="Williams %R (example numbers)",
                 nodes=[("Range", "High 110, low 100"), ("Close 108", "(110 − 108) ÷ 10"), ("× −100", "= −20"),
                        ("Close 102", "(110 − 102) ÷ 10 × −100"), ("Result", "= −80")],
                 segs=[
                     dict(upto=0, say="Next, Williams percent R, created by the trader Larry Williams. The common "
                                      "setting is fourteen candles. With example numbers, the highest high of the last "
                                      "fourteen candles is one hundred and ten, and the lowest low is one hundred."),
                     dict(upto=1, say="Today's close is one hundred and eight. Take the highest high minus the close, "
                                      "which is two, and divide by the range, which is ten."),
                     dict(upto=2, say="Multiply by minus one hundred, and you get minus twenty. The close is near the "
                                      "top of the recent range."),
                     dict(upto=3, say="If the close were one hundred and two instead, that's eight divided by ten, "
                                      "times minus one hundred."),
                     dict(upto=4, say="That gives minus eighty. The close is near the bottom of the range."),
                     dict(upto=4, note="0 = close at the high. −100 = close at the low.",
                          say="So the scale runs upside down, from zero at the very top of the range, to minus one "
                              "hundred at the very bottom. Above minus twenty is often called overbought, and below "
                              "minus eighty oversold."),
                 ]),
            dict(id="wrchart", chapter="%R: range, then trend", kind="pattern", fixed=True,
                 heading="Williams %R: range, then trend", path=_visible(_WR_RANGE), noise=0.012,
                 marks=[{"kind": "hline", "y": 0.244, "label": "−20", "color": "muted", "dashed": True, "phase": 2},
                        {"kind": "hline", "y": 0.076, "label": "−80", "color": "muted", "dashed": True, "phase": 2},
                        {"kind": "text", "x": 0, "y": 0.35, "text": "%R (14) SKETCH", "color": "accent", "ha": "left",
                         "phase": 2}]
                       + _line([(x, _wr_y(_wr(_WR_RANGE, x))) for x in range(0, 25)], "accent", 2)
                       + _line([(x, _wr_y(_wr(_WR_RANGE, x))) for x in range(24, 39)], "accent", 3)
                       + [{"kind": "text", "x": 31, "y": 0.35, "text": "STUCK NEAR 0", "color": "text", "phase": 4}],
                 segs=[
                     dict(upto=25, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Now an illustrative range. Price swings between a clear floor and a clear ceiling."),
                     dict(upto=25, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The sketch of a fourteen period Williams percent R swings too. It reaches near zero at "
                              "each top of the range, and near minus one hundred at each bottom. In a range, those "
                              "extremes line up with the turns."),
                     dict(upto=39, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Then price breaks out of the range and trends higher. Percent R goes above minus twenty, "
                              "into the overbought zone."),
                     dict(upto=39, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="And it stays stuck near zero for the whole move. The same reading that worked in the "
                              "range would have meant shorting a strong trend. The market changed, so the signal "
                              "changed."),
                 ]),
            dict(id="compare", chapter="The four side by side", kind="compare", fixed=True,
                 heading="The four side by side",
                 cols=["", "What it measures", "Common default", "Scale"],
                 rows=[["Momentum", "Close minus close n ago", "10 candles", "Points, around 0"],
                       ["ROC", "That change, in percent", "Often 10 or 12", "Percent, around 0"],
                       ["CCI", "Distance from its average", "20 candles", "No limits, ±100 lines"],
                       ["Williams %R", "Close within the recent range", "14 candles", "0 to −100"]],
                 segs=[
                     dict(rows=0, say="Let's put all four side by side, with common default settings. Check your "
                                      "platform's settings, because they vary."),
                     dict(rows=1, say="Momentum: today's close minus the close a number of candles ago, often ten, in "
                                      "price points."),
                     dict(rows=2, say="Rate of Change: the same change, in percent. Ten and twelve are both common."),
                     dict(rows=3, say="CCI: how far the typical price is from its average, usually over twenty candles. "
                                      "No fixed limits, with lines at plus and minus one hundred."),
                     dict(rows=4, say="Williams percent R: where the close sits inside the recent high to low range, "
                                      "usually over fourteen candles, from zero to minus one hundred."),
                 ]),
            dict(id="false", chapter="Common false signals", kind="cards", heading="Common false signals", segs=[
                dict(say="Here are the false signals that catch beginners most often.", show=None),
                dict(say="Selling overbought in a strong uptrend, or buying oversold in a strong downtrend. In trends, "
                         "extremes can last a long time.", show="1. Fading extremes in a strong trend"),
                dict(say="Zero-line crosses in chop. In a sideways market, Momentum and ROC flip above and below zero "
                         "again and again.", show="2. Zero-line whipsaws in chop"),
                dict(say="Divergence that keeps diverging. Price makes a higher high while the oscillator makes a "
                         "lower high, and price just keeps rising anyway.",
                     show="3. Divergence that never pays off"),
                dict(say="Setting shopping. Change the length from fourteen to nine, and a perfect signal appears. "
                         "On new charts, it won't be there.", show="4. Tweaking settings until it looks perfect"),
                dict(say="None of these tools works every time. They lag, because they're built from past prices.",
                     show="5. Forgetting that all of them lag"),
            ]),
            dict(id="overlap", chapter="Four views, one idea", kind="cards", heading="Four views, one idea", segs=[
                dict(say="Here's something many traders take years to notice.", show=None),
                dict(say="All four of these tools are built from the same thing: recent closes compared with past "
                         "prices.", show="All four: recent closes vs past prices"),
                dict(say="So they usually agree with each other. When one says overbought, the others often say it "
                         "too.", show="So they usually agree"),
                dict(say="Four oscillators agreeing is not four pieces of evidence. It's one piece of evidence, "
                         "repeated four times.", show="Four agreeing = ONE piece of evidence"),
                dict(say="Pick one that you understand well, and learn how it behaves in trends and in ranges. We'll "
                         "come back to this idea in the lesson on confluence.",
                     show="Pick one, and learn it well"),
            ]),
            dict(id="test", chapter="A simple test plan", kind="flow", heading="A simple test plan",
                 nodes=[("One tool", "Default settings"), ("One rule", "Write it down"), ("Replay", "Trends and ranges"),
                        ("Record", "Every result in R"), ("Demo", "Then small size")],
                 segs=[
                     dict(upto=0, say="Here's how to test one of these tools honestly. First, choose one oscillator, "
                                      "with its default settings."),
                     dict(upto=1, say="Second, write one exact rule. For example: in a range, look for longs only when "
                                      "percent R goes below minus eighty near support."),
                     dict(upto=2, say="Third, use bar replay to find many examples, in trends as well as in ranges."),
                     dict(upto=3, say="Fourth, record every result in R, including the losers and the fees."),
                     dict(upto=4, say="And only then, try it on a demo account, and later with small real size. This is "
                                      "education, not financial advice."),
                     dict(upto=4, note="The goal is to learn where the rule fails, not to prove it works.",
                          say="The point of testing is to find where your rule fails. Every rule fails somewhere."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="High 110, low 100, close 108 over 14 candles. What is Williams %R?",
                          options=["−20", "−80", "+80"], answer=0, tag="DO THE MATH"),
                     dict(text="The close is 105. Ten candles ago it was 100. What is the 10-period ROC?",
                          options=["+5", "+5%", "+105%"], answer=1, tag="RATE OF CHANGE"),
                     dict(text="In a strong uptrend, CCI stays above +100 for weeks. What does it mean?",
                          options=["Strong momentum, not a sell signal by itself", "A top is guaranteed",
                                   "The indicator is broken"], answer=0, tag="OVERBOUGHT?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Over fourteen candles, the high is one hundred and ten, the low "
                             "is one hundred, and the close is one hundred and eight. What is Williams percent R? A, "
                             "minus twenty. B, minus eighty. Or C, plus eighty.",
                          "The answer is A, minus twenty.",
                          "The high minus the close is two. Two divided by the range of ten, times minus one hundred, "
                          "is minus twenty, near the top of the range.") +
                       _q(1, "Question two. The close is one hundred and five. Ten candles ago it was one hundred. What "
                             "is the ten period Rate of Change? A, plus five. B, plus five percent. Or C, plus one "
                             "hundred and five percent.",
                          "The answer is B, plus five percent.",
                          "Five divided by one hundred, times one hundred, is five percent. Plus five, in points, would "
                          "be the Momentum indicator.") +
                       _q(2, "Question three. In a strong uptrend, the CCI stays above plus one hundred for weeks. What "
                             "does that mean? A, strong momentum, not a sell signal by itself. B, a top is guaranteed. "
                             "Or C, the indicator is broken.",
                          "The answer is A.",
                          "Strong trends can stay overbought for a long time. Nothing guarantees a top, and the "
                          "indicator is doing exactly what it measures.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Momentum is today's close minus an older close. ROC is the same change in percent.",
                     show="Momentum = points. ROC = percent."),
                dict(say="The CCI measures how far the typical price is from its average, with lines at plus and "
                         "minus one hundred, and no fixed limits.", show="CCI: distance from average, ±100 lines"),
                dict(say="Williams percent R shows where the close sits in the recent range, from zero to minus one "
                         "hundred.", show="%R: 0 at the high, −100 at the low"),
                dict(say="Overbought and oversold are descriptions, not signals. In strong trends, they can last.",
                     show="Overbought is a description, not a signal"),
                dict(say="All four measure much the same thing. Pick one, test it, and practise on a demo first.",
                     show="They overlap. Pick one and test it."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll add volume to the picture, with three volume indicators: OBV, the "
                         "Money Flow Index, and Chaikin Money Flow.", show="Next: Volume Indicators: OBV, MFI and CMF"),
                dict(say="Every lesson on indicators is in the Indicators and Tools playlist, in order.",
                     show="All lessons: the Indicators & Tools playlist"),
                dict(say="Thanks for watching, and see you in lesson thirty seven.", show="See you in lesson 37"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-37  (topics 263, 264, 265)
    "a37_obv_mfi_cmf": dict(
        code="A-37", track="A", topics=[263, 264, 265], playlist=INDICATORS,
        title="Volume Indicators: OBV, MFI and CMF",
        titles=["Volume Indicators Explained: OBV, Money Flow Index and Chaikin Money Flow for Beginners",
                "OBV vs MFI vs CMF: How Each Volume Indicator Is Calculated (Indicators Lesson 37)",
                "On-Balance Volume, MFI and Chaikin Money Flow: Worked Examples and Honest Limits"],
        thumb=("VOLUME", "INDICATORS", "OBV · MFI · CMF"), thumb_tag="INDICATORS LESSON 37",
        thumb_setup="breakout_retest", panel_tag="INDICATORS\nlesson 37",
        level="Indicators & Tools - lesson 37", seo_setup=None,
        extra_tags=["obv indicator explained", "on balance volume", "money flow index", "mfi indicator",
                    "chaikin money flow", "cmf indicator", "volume indicators for beginners", "volume divergence",
                    "technical indicators course"],
        hashtags=["#volume", "#obv", "#technicalanalysis", "#tradingforbeginners"],
        summary=("Lesson 37 of the ShinobiMaster Trading Academy, in the Indicators & Tools playlist. Learn three "
                 "volume indicators: On-Balance Volume (OBV), the Money Flow Index (MFI) and Chaikin Money Flow "
                 "(CMF), each worked out by hand with example numbers and common default settings. See how traders "
                 "use them to confirm moves and spot divergence, and where they mislead: volume spikes, gaps, and "
                 "markets with no central volume. Includes a quiz. Not financial advice."),
        objectives=["Why traders add volume, and its data limits",
                    "OBV step by step, and how to read it",
                    "The Money Flow Index, with a worked example",
                    "Chaikin Money Flow, candle by candle",
                    "Divergence, breakouts and blind spots",
                    "A side-by-side table, practice and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="A candle tells you where price went. It doesn't tell you how many people pushed it "
                              "there."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="That's what volume adds: how much was actually traded. And some indicators try to "
                              "combine price and volume into one line."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Indicators and Tools. Today you'll learn three volume indicators, OBV, "
                              "MFI and CMF, worked out by hand, plus their blind spots."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why traders add volume at all, and the limits of volume data.",
                     show="Why add volume, and its data limits"),
                dict(say="Then On-Balance Volume, the simplest volume line, step by step.", show="OBV, step by step"),
                dict(say="Next, the Money Flow Index, with a worked example.", show="The Money Flow Index"),
                dict(say="Then Chaikin Money Flow, worked candle by candle.", show="Chaikin Money Flow, by hand"),
                dict(say="And finally, divergence, blind spots, a side-by-side table, and a quiz.",
                     show="Divergence, blind spots, and a quiz"),
            ]),
            dict(id="why", chapter="Why add volume?", kind="cards", heading="Why add volume?", segs=[
                dict(say="In the gaps and volume lesson, you saw that volume is how much was traded in each candle. "
                         "Why would an indicator use it?", show=None),
                dict(say="The idea is simple. A move on heavy volume had a lot of participation behind it. A move on "
                         "light volume had very little.", show="Heavy volume = more participation"),
                dict(say="Volume indicators try to show whether that participation is mostly on the buying side or "
                         "the selling side.", show="Is volume mostly buying or selling?"),
                dict(say="One warning about data. Stocks and futures report volume from the exchange. Spot forex has "
                         "no central exchange, so platforms usually show tick volume, a count of price changes.",
                     show="Forex: usually tick volume, not real volume"),
                dict(say="Volume can also differ between data feeds and platforms. So the same indicator can look a "
                         "little different on two screens.", show="Different feeds, different numbers"),
                dict(say="And remember, volume doesn't show who was aggressive. Every share bought was also sold by "
                         "someone.", show="Every trade has a buyer AND a seller"),
            ]),
            dict(id="obv", chapter="OBV, step by step", kind="flow", fixed=True,
                 heading="OBV, step by step (example numbers)",
                 nodes=[("Start", "OBV = 0"), ("Up close", "Volume 1,000: +1,000"), ("Down close", "Volume 600: 400"),
                        ("Up close", "Volume 800: 1,200"), ("Same close", "Volume 500: 1,200")],
                 segs=[
                     dict(upto=0, say="On-Balance Volume, or OBV, was made popular by Joseph Granville in the nineteen "
                                      "sixties. It's a running total. With example numbers, we start at zero."),
                     dict(upto=1, say="Candle one closes higher than the candle before, on a volume of one thousand. "
                                      "Up close, so we add the whole thousand. OBV is one thousand."),
                     dict(upto=2, say="Candle two closes lower, on six hundred. Down close, so we subtract six hundred. "
                                      "OBV is four hundred."),
                     dict(upto=3, say="Candle three closes higher again, on eight hundred. We add it. OBV is one thousand "
                                      "two hundred."),
                     dict(upto=4, say="Candle four closes exactly where the last one did, on five hundred. No change in "
                                      "the close, so OBV stays at one thousand two hundred."),
                     dict(upto=4, note="Up close: add the volume. Down close: subtract it.",
                          say="That's the whole rule. The entire volume of a candle counts as buying or selling, "
                              "based only on whether the close went up or down."),
                 ]),
            dict(id="readobv", chapter="Reading OBV", kind="cards", heading="Reading OBV", segs=[
                dict(say="So how do traders read it?", show=None),
                dict(say="The number itself means nothing. It depends on where the chart starts. What matters is the "
                         "direction of the line.", show="The number means nothing. The slope matters."),
                dict(say="Rising OBV means more volume on up closes than on down closes. Falling OBV means the "
                         "opposite.", show="Rising = more volume on up closes"),
                dict(say="Many traders like to see OBV rising with price in an uptrend, as a sign the move has "
                         "participation.", show="OBV rising with price = participation"),
                dict(say="And some watch for divergence, when price and OBV disagree. Let's look at an example.",
                     show="Price and OBV disagree = divergence"),
            ]),
            dict(id="diverge", chapter="OBV divergence", kind="pattern", fixed=True, heading="OBV divergence",
                 path=[[0, 0.45], [14, 0.8], [20, 0.62], [28, 0.85], [31, 0.78], [33, 0.8], [40, 0.58]], noise=0.015,
                 marks=[{"kind": "text", "x": 0, "y": 0.4, "text": "OBV SKETCH", "color": "accent", "ha": "left",
                         "phase": 2}]
                       + _line([(0, 0.08), (4, 0.13), (8, 0.2), (11, 0.24), (14, 0.3), (17, 0.24), (20, 0.2), (24, 0.23),
                                (28, 0.255)], "accent", 2)
                       + _line([(28, 0.255), (31, 0.2), (34, 0.17), (37, 0.11), (40, 0.07)], "accent", 5)
                       + [{"kind": "point", "at": 14, "where": "high", "label": "HIGH", "phase": 3},
                          {"kind": "point", "at": 28, "where": "high", "label": "HIGHER HIGH", "phase": 3},
                          {"kind": "seg", "x0": 14, "y0": 0.3, "x1": 28, "y1": 0.255, "color": "stop", "phase": 4,
                           "label": "LOWER HIGH"}],
                 segs=[
                     dict(upto=29, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart, with a hand-made sketch of OBV below it. Price rallies, "
                              "pulls back, and rallies again. OBV rises with it at first."),
                     dict(upto=29, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Price makes a higher high on the second rally."),
                     dict(upto=29, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="But OBV makes a lower high. Less volume came in on the up closes this time. That's a "
                              "bearish divergence: price and volume disagree."),
                     dict(upto=41, phase=5, label="ILLUSTRATIVE SKETCH",
                          say="In this example, price then falls. But often, divergences last for a long time, and "
                              "price keeps climbing anyway. A divergence is a warning to be careful, not a sell button."),
                 ]),
            dict(id="mfi", chapter="The MFI, by hand", kind="flow", fixed=True,
                 heading="Money Flow Index (example numbers)",
                 nodes=[("Raw flow", "Typical price × volume"), ("Sort", "Up: +, down: −"),
                        ("Add up", "+6,000 and −2,000"), ("Ratio", "6,000 ÷ 2,000 = 3"), ("MFI", "100 − 100 ÷ 4 = 75")],
                 segs=[
                     dict(upto=0, say="Next, the Money Flow Index, or MFI. For each candle, take the typical price, the "
                                      "high plus the low plus the close divided by three, and multiply by volume. That's "
                                      "the raw money flow."),
                     dict(upto=1, say="If the typical price rose from the candle before, that flow counts as positive. "
                                      "If it fell, it counts as negative."),
                     dict(upto=2, say="Add them up over the period, usually fourteen candles. With example numbers, "
                                      "positive flow totals six thousand, and negative flow totals two thousand."),
                     dict(upto=3, say="Divide positive by negative. Six thousand divided by two thousand gives a money "
                                      "ratio of three."),
                     dict(upto=4, say="Finally, MFI is one hundred minus one hundred divided by one plus the ratio. One "
                                      "hundred divided by four is twenty five, so MFI is seventy five."),
                     dict(upto=4, note="MFI = 75: mostly positive money flow, but not above 80.",
                          say="If you've seen the RSI lesson, this formula looks familiar. The MFI is often described "
                              "as an RSI that also uses volume."),
                 ]),
            dict(id="readmfi", chapter="Reading the MFI", kind="cards", heading="Reading the MFI", segs=[
                dict(say="Reading the MFI works much like other bounded oscillators.", show=None),
                dict(say="It runs from zero to one hundred. Fourteen candles is a common default. Check your "
                         "platform's settings.", show="0 to 100, often 14 candles"),
                dict(say="Above eighty is often called overbought, and below twenty oversold. Some traders use ninety "
                         "and ten instead.", show="Above 80 overbought, below 20 oversold"),
                dict(say="And the same warning as last lesson applies. In a strong trend, the MFI can stay above eighty "
                         "for a long time while price keeps rising.", show="Strong trends can stay overbought"),
                dict(say="One big-volume candle can swing it sharply, because that candle's money flow dominates the "
                         "whole fourteen-candle window.", show="One huge candle can dominate it"),
            ]),
            dict(id="cmf", chapter="CMF, candle by candle", kind="flow", fixed=True,
                 heading="Chaikin Money Flow: one candle",
                 nodes=[("Candle", "High 110, low 100, close 108"), ("Factor", "(8 − 2) ÷ 10 = 0.6"),
                        ("MF volume", "0.6 × 1,000 = 600"), ("Close at high", "Multiplier +1"),
                        ("Close at low", "Multiplier −1")],
                 segs=[
                     dict(upto=0, say="Now Chaikin Money Flow, or CMF, developed by Marc Chaikin. It looks at where each "
                                      "candle closed inside its own range. With example numbers: high one hundred and ten, "
                                      "low one hundred, close one hundred and eight."),
                     dict(upto=1, say="The money flow multiplier is the close minus the low, which is eight, minus the high "
                                      "minus the close, which is two. That's six, divided by the range of ten. The "
                                      "multiplier is zero point six."),
                     dict(upto=2, say="Multiply by the candle's volume, one thousand, to get the money flow volume: six "
                                      "hundred."),
                     dict(upto=3, say="A close right at the high gives a multiplier of plus one. All of the volume counts "
                                      "as buying pressure."),
                     dict(upto=4, say="A close right at the low gives minus one. And a close exactly in the middle gives "
                                      "zero."),
                     dict(upto=4, note="The multiplier always sits between −1 and +1.",
                          say="So every candle gets a score from minus one to plus one, based on where it closed in its "
                              "range."),
                 ]),
            dict(id="cmfsum", chapter="CMF over a period", kind="compare", fixed=True,
                 heading="CMF over 3 candles",
                 cols=["", "High / low / close", "Multiplier", "Volume → MF volume"],
                 rows=[["Candle 1", "110 / 100 / 108", "+0.6", "1,000 → +600"],
                       ["Candle 2", "110 / 100 / 104", "−0.2", "500 → −100"],
                       ["Candle 3", "110 / 100 / 107", "+0.4", "1,500 → +600"],
                       ["Total", "", "", "3,000 → +1,100"],
                       ["CMF", "1,100 ÷ 3,000", "≈ +0.37", "Above zero"]],
                 segs=[
                     dict(rows=0, say="The CMF adds this up over a period, usually twenty candles. Let's use just three, "
                                      "with example numbers."),
                     dict(rows=1, say="Candle one closes at one hundred and eight. Multiplier plus zero point six, on one "
                                      "thousand volume: plus six hundred."),
                     dict(rows=2, say="Candle two closes at one hundred and four, below the middle. Multiplier minus zero "
                                      "point two, on five hundred: minus one hundred."),
                     dict(rows=3, say="Candle three closes at one hundred and seven. Plus zero point four, on one "
                                      "thousand five hundred: plus six hundred."),
                     dict(rows=4, say="The total volume is three thousand, and the total money flow volume is plus one "
                                      "thousand one hundred."),
                     dict(rows=5, say="CMF is one thousand one hundred divided by three thousand, about plus zero point "
                                      "three seven. Above zero suggests buying pressure. Below zero suggests selling "
                                      "pressure."),
                 ]),
            dict(id="breakout", chapter="Volume at a breakout", kind="pattern", fixed=True,
                 heading="Volume at a breakout",
                 path=[[0, 0.45], [4, 0.55], [8, 0.42], [12, 0.55], [16, 0.42], [20, 0.54], [21, 0.7], [24, 0.66],
                       [30, 0.82], [33, 0.8]], noise=0.015, volume=True, vol=[[21, 3.0]],
                 marks=[{"kind": "zone", "y0": 0.53, "y1": 0.56, "x0": 0, "x1": 20.5, "label": "RANGE HIGH",
                         "color": "level", "phase": 1},
                        {"kind": "arrow", "at": 21, "where": "high", "text": "BIG VOLUME", "dx": -5, "dy": 0.12,
                         "color": "text", "phase": 2}],
                 segs=[
                     dict(upto=21, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative range, with volume bars underneath. Price keeps turning back at "
                              "the range high."),
                     dict(upto=22, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Then a strong candle closes above the range, on much bigger volume. It also closes near "
                              "its high, so OBV jumps by that whole volume, and its CMF multiplier is close to plus one."),
                     dict(upto=34, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Here the breakout held. Many traders like this combination. But heavy volume doesn't "
                              "guarantee anything. Breakouts on big volume fail too, and your stop still decides the "
                              "loss."),
                 ]),
            dict(id="blind", chapter="Blind spots", kind="cards", heading="Blind spots", segs=[
                dict(say="Each of these tools has a blind spot, and it helps to know them.", show=None),
                dict(say="OBV counts the whole volume as buying, even if the close rose by the smallest possible "
                         "amount. A tiny up close and a huge up close count the same.",
                     show="OBV: a tiny up close counts the full volume"),
                dict(say="CMF only looks inside each candle. If price gaps down a long way but closes near the "
                         "candle's high, CMF scores it as buying pressure.", show="CMF: ignores gaps between candles"),
                dict(say="MFI can be swung by one giant-volume candle, for example on big news.",
                     show="MFI: one giant candle can swing it"),
                dict(say="And all three depend on the volume data your platform uses. Tick volume, or a feed that "
                         "misses some trades, changes the lines.", show="All three: only as good as the data"),
            ]),
            dict(id="table", chapter="Side by side", kind="compare", heading="OBV vs MFI vs CMF",
                 cols=["", "OBV", "MFI", "CMF"],
                 rows=[["Uses", "Close up or down", "Typical price × volume", "Close within the candle"],
                       ["Scale", "Running total", "0 to 100", "−1 to +1"],
                       ["Common default", "No length", "14 candles", "20 candles"],
                       ["Often watched", "Slope, divergence", "Above 80, below 20", "Above or below zero"],
                       ["Blind spot", "Size of the move", "Giant candles", "Gaps"]],
                 segs=[
                     dict(rows=0, say="Here are all three side by side. Common defaults vary, so check your platform."),
                     dict(rows=1, say="What they use. OBV only asks whether the close went up or down. MFI uses typical "
                                      "price times volume. CMF uses where the close sits inside each candle."),
                     dict(rows=2, say="Their scales. OBV is a running total. MFI runs from zero to one hundred. CMF runs "
                                      "from minus one to plus one."),
                     dict(rows=3, say="Their settings. OBV has no length at all. MFI is often fourteen candles, and CMF "
                                      "twenty."),
                     dict(rows=4, say="What traders watch. OBV's slope and divergences. MFI's extremes. And whether CMF "
                                      "is above or below zero."),
                     dict(rows=5, say="And their blind spots, which you just saw."),
                 ]),
            dict(id="fail", chapter="When they mislead", kind="cards", heading="When they mislead", segs=[
                dict(say="Let's be honest about when these indicators mislead.", show=None),
                dict(say="Special days. Holidays, half days and contract rolls can have unusual volume that has "
                         "nothing to do with real buying or selling interest.", show="Unusual days distort volume"),
                dict(say="Chop. In a sideways market, OBV and CMF drift up and down with no useful message.",
                     show="Chop: lines drift with no message"),
                dict(say="Lasting divergences. Price can keep trending for a long time while a volume line disagrees.",
                     show="Divergence can last a long time"),
                dict(say="And they still lag. They're built from candles that have already closed.",
                     show="They're built from closed candles: they lag"),
                dict(say="No volume indicator tells you what happens next. It adds context to what price is already "
                         "showing.", show="Context, not prediction"),
            ]),
            dict(id="practice", chapter="Practice routine", kind="flow", heading="Practice routine",
                 nodes=[("Pick one", "OBV, MFI or CMF"), ("Find moves", "Breakouts and trends"),
                        ("Compare", "Line vs price"), ("Record", "Helped or not?"), ("Demo", "Before real money")],
                 segs=[
                     dict(upto=0, say="Here's a practice routine. First, pick just one of the three, with its default "
                                      "settings."),
                     dict(upto=1, say="Second, use bar replay to find twenty breakouts and twenty trend moves on past "
                                      "charts."),
                     dict(upto=2, say="Third, at each one, note what the volume line was doing: agreeing with price, or "
                                      "disagreeing."),
                     dict(upto=3, say="Fourth, record what happened next, and whether the volume line actually helped."),
                     dict(upto=4, say="And only then try it on a demo account. This is education, not financial advice."),
                     dict(upto=4, note="Use volume as context for price, not as a signal on its own.",
                          say="You may find a volume line helps you skip a few weak breakouts. You will also find it "
                              "is often wrong. Both are worth knowing."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="OBV is 1,000. The next candle closes higher on 500 volume. New OBV?",
                          options=["500", "1,000", "1,500"], answer=2, tag="OBV MATH"),
                     dict(text="Positive money flow is 6,000 and negative is 2,000. What is the MFI?",
                          options=["25", "75", "300"], answer=1, tag="MFI MATH"),
                     dict(text="A candle closes exactly at its low. What is its CMF multiplier?",
                          options=["−1", "0", "+1"], answer=0, tag="CMF MULTIPLIER"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. OBV is one thousand. The next candle closes higher, on a volume of "
                             "five hundred. What is the new OBV? A, five hundred. B, one thousand. Or C, one thousand "
                             "five hundred.",
                          "The answer is C, one thousand five hundred.",
                          "An up close adds the whole volume. One thousand plus five hundred is one thousand five "
                          "hundred.") +
                       _q(1, "Question two. Positive money flow is six thousand, and negative money flow is two "
                             "thousand. What is the MFI? A, twenty five. B, seventy five. Or C, three hundred.",
                          "The answer is B, seventy five.",
                          "The money ratio is three. One hundred divided by one plus three is twenty five, and one "
                          "hundred minus twenty five is seventy five.") +
                       _q(2, "Question three. A candle closes exactly at its low. What is its CMF multiplier? A, minus "
                             "one. B, zero. Or C, plus one.",
                          "The answer is A, minus one.",
                          "A close at the low means the close minus the low is zero, so the multiplier is minus the full "
                          "range divided by the range: minus one.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="OBV adds the volume on up closes and subtracts it on down closes. Watch its slope, not its "
                         "number.", show="OBV: add up closes, subtract down closes"),
                dict(say="The MFI is an RSI-style oscillator that uses typical price times volume, from zero to one "
                         "hundred.", show="MFI: money flow, 0 to 100"),
                dict(say="CMF scores where each candle closed in its range, weighted by volume, from minus one to "
                         "plus one.", show="CMF: close within the candle, −1 to +1"),
                dict(say="Each has a blind spot: the size of the move, giant candles, or gaps. And volume data "
                         "differs between markets and feeds.", show="Each has a blind spot. Data varies."),
                dict(say="Use volume as context for price, test it on past charts, and practise on a demo first.",
                     show="Context, not signals. Test first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll draw some of the most popular levels in trading: Fibonacci "
                         "retracements and extensions.", show="Next: Fibonacci Retracements and Extensions"),
                dict(say="Every lesson on indicators is in the Indicators and Tools playlist, in order.",
                     show="All lessons: the Indicators & Tools playlist"),
                dict(say="Thanks for watching, and see you in lesson thirty eight.", show="See you in lesson 38"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-38  (topics 266, 267)
    "a38_fibonacci_retracement_extension": dict(
        code="A-38", track="A", topics=[266, 267], playlist=INDICATORS,
        title="Fibonacci Retracements and Extensions",
        titles=["Fibonacci Retracements and Extensions Explained: How to Calculate Every Level",
                "How to Draw Fibonacci Retracements for Beginners: 38.2, 50 and 61.8 (Indicators Lesson 38)",
                "Fibonacci Levels, Honestly: Worked Examples, Extensions and Why They're Subjective"],
        thumb=("FIBONACCI", "LEVELS", "EXPLAINED"), thumb_tag="INDICATORS LESSON 38",
        thumb_setup="trendline_bounce", panel_tag="INDICATORS\nlesson 38",
        level="Indicators & Tools - lesson 38", seo_setup=None,
        extra_tags=["fibonacci retracement explained", "how to draw fibonacci retracement", "fibonacci extension",
                    "61.8 fibonacci level", "golden ratio trading", "fibonacci for beginners", "fib levels trading",
                    "fibonacci targets", "technical indicators course"],
        hashtags=["#fibonacci", "#technicalanalysis", "#tradingforbeginners", "#learntotrade"],
        summary=("Lesson 38 of the ShinobiMaster Trading Academy, in the Indicators & Tools playlist. Learn where "
                 "the Fibonacci ratios come from, how to calculate every retracement and extension level by hand "
                 "from a swing of 100 to 200, how to draw them in uptrends and downtrends, and a worked trade with "
                 "a stop and position size in example numbers. Then see honestly why Fibonacci levels are "
                 "subjective and partly self-fulfilling. Includes a quiz. Not financial advice."),
        objectives=["Where the Fibonacci ratios come from",
                    "Every retracement level from a 100 to 200 swing",
                    "Downtrends, and how the levels flip",
                    "Extensions: 127.2% and 161.8% targets",
                    "A worked trade with a stop and a size",
                    "Why Fibonacci is subjective, practice and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="trendline_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Price rallies, then pulls back. The big question is always the same: how far will the "
                              "pullback go before buyers step in again, if they do at all?"),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Fibonacci levels are one of the most popular ways traders try to answer that. You'll see "
                              "them on charts everywhere."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Indicators and Tools. Today you'll calculate every Fibonacci level by "
                              "hand, learn to draw retracements and extensions, and see honestly why they're so "
                              "subjective."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, where the Fibonacci ratios come from.", show="Where the ratios come from"),
                dict(say="Then every retracement level, worked out from a simple swing of one hundred to two "
                         "hundred.", show="Every retracement level, by hand"),
                dict(say="Next, downtrends, and extensions for targets.", show="Downtrends and extensions"),
                dict(say="Then a worked trade, with a stop and a position size in example numbers.",
                     show="A worked trade with risk"),
                dict(say="And finally, why Fibonacci is subjective and partly self-fulfilling, a practice routine, "
                         "and a quiz.", show="Subjective, self-fulfilling, and a quiz"),
            ]),
            dict(id="ratios", chapter="Where the ratios come from", kind="cards", fixed=True,
                 heading="Where the ratios come from", segs=[
                     dict(say="The Fibonacci sequence is a list of numbers where each one is the sum of the two before "
                              "it.", show="0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89 ..."),
                     dict(say="Divide one number by the next one, and you get close to zero point six one eight. For "
                              "example, fifty five divided by eighty nine is about zero point six one eight.",
                          show="55 ÷ 89 ≈ 0.618, so 61.8%"),
                     dict(say="Skip one number, and you get about zero point three eight two. Thirty four divided by "
                              "eighty nine.", show="34 ÷ 89 ≈ 0.382, so 38.2%"),
                     dict(say="Skip two, and you get about zero point two three six. Twenty one divided by eighty "
                              "nine.", show="21 ÷ 89 ≈ 0.236, so 23.6%"),
                     dict(say="Seventy eight point six percent is the square root of zero point six one eight. And "
                              "fifty percent isn't a Fibonacci ratio at all, but traders add it because halfway is a "
                              "natural place to watch.", show="78.6% = √0.618.  50% = simply halfway"),
                     dict(say="The maths is real. Whether markets care about it is a different question, and we'll "
                              "come back to that honestly.", show="Real maths. Do markets care? Later."),
                 ]),
            dict(id="idea", chapter="What a retracement is", kind="cards", heading="What a retracement is", segs=[
                dict(say="Now, what is a retracement?", show=None),
                dict(say="Trends move in swings. Price pushes in the trend direction, then pulls back part of the way, "
                         "then pushes again.", show="Trends move in swings"),
                dict(say="A retracement is that pullback, measured as a percentage of the last swing.",
                     show="RETRACEMENT = pullback as a % of the swing"),
                dict(say="In an uptrend, you draw the tool from the swing low to the swing high. In a downtrend, from "
                         "the swing high to the swing low.", show="Uptrend: low to high. Downtrend: high to low."),
                dict(say="A shallow pullback, like twenty three point six percent, often comes in a strong trend. A "
                         "deep one, past sixty one point eight, suggests the trend is weakening.",
                     show="Shallow = strong trend. Very deep = weakening."),
                dict(say="The tool doesn't predict which level will hold. It just marks where those percentages are.",
                     show="It marks percentages. It doesn't predict."),
            ]),
            dict(id="levels", chapter="Every level, by hand", kind="compare", fixed=True,
                 heading="Swing 100 to 200 (example numbers)",
                 cols=["", "Calculation", "Price"],
                 rows=[["23.6%", "200 − (100 × 0.236)", "176.4"], ["38.2%", "200 − (100 × 0.382)", "161.8"],
                       ["50%", "200 − (100 × 0.5)", "150"], ["61.8%", "200 − (100 × 0.618)", "138.2"],
                       ["78.6%", "200 − (100 × 0.786)", "121.4"]],
                 segs=[
                     dict(rows=0, say="Let's calculate every level with example numbers. Price rallies from a swing low of "
                                      "one hundred to a swing high of two hundred. The swing is one hundred points."),
                     dict(rows=1, say="Retracements are measured down from the high. Twenty three point six percent of "
                                      "one hundred is twenty three point six, so the level is one hundred and seventy "
                                      "six point four."),
                     dict(rows=2, say="Thirty eight point two percent gives one hundred and sixty one point eight."),
                     dict(rows=3, say="Fifty percent is halfway: one hundred and fifty."),
                     dict(rows=4, say="Sixty one point eight percent gives one hundred and thirty eight point two."),
                     dict(rows=5, say="And seventy eight point six percent gives one hundred and twenty one point four. "
                                      "Below that, most traders see the swing as mostly undone."),
                 ]),
            dict(id="retchart", chapter="Retracement on a chart", kind="pattern", fixed=True,
                 heading="Retracement on a chart", path=_FIB_PATH, noise=0.015,
                 marks=_FIB_SWING + _fib_levels(_FIB_RET, 2, 2)
                       + [{"kind": "point", "at": 21, "where": "low", "label": "PULLBACK", "phase": 3}],
                 segs=[
                     dict(upto=16, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart. Price rallies from a swing low at one hundred to a swing "
                              "high at two hundred."),
                     dict(upto=16, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Drawing the tool from the low to the high gives these levels. The three in orange, thirty "
                              "eight point two, fifty and sixty one point eight, are the ones most traders watch."),
                     dict(upto=22, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Price pulls back, and this time the low lands near the fifty percent level, at about one "
                              "hundred and fifty."),
                     dict(upto=30, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Then buyers return, and the trend continues. It looks neat, but notice that price also "
                              "passed through two other levels on the way down without stopping."),
                 ]),
            dict(id="down", chapter="In a downtrend", kind="cards", fixed=True, heading="In a downtrend", segs=[
                dict(say="In a downtrend, everything flips. Let's use example numbers again.", show=None),
                dict(say="Price falls from a swing high of two hundred to a swing low of one hundred. Now the "
                         "pullback is a bounce upwards.", show="Swing: 200 down to 100"),
                dict(say="Retracements are measured up from the low. Thirty eight point two percent is one hundred and "
                         "thirty eight point two.", show="38.2% bounce = 138.2"),
                dict(say="Fifty percent is still one hundred and fifty.", show="50% bounce = 150"),
                dict(say="And sixty one point eight percent is one hundred and sixty one point eight.",
                     show="61.8% bounce = 161.8"),
                dict(say="Notice the numbers swap places compared with the uptrend. That's why it matters which way you "
                         "draw the tool. Most platforms handle it for you, if you click the right points in order.",
                     show="Click the swing points in the right order"),
            ]),
            dict(id="ext", chapter="Extensions for targets", kind="compare", fixed=True,
                 heading="Extensions (example numbers)",
                 cols=["", "Calculation", "Price"],
                 rows=[["127.2%", "100 + (100 × 1.272)", "227.2"], ["161.8%", "100 + (100 × 1.618)", "261.8"],
                       ["200%", "100 + (100 × 2)", "300"],
                       ["From pullback", "150 + 100 (100% projection)", "250"]],
                 segs=[
                     dict(rows=0, say="Retracements look for where a pullback might stop. Extensions look beyond the old "
                                      "high, for possible targets. Same swing, one hundred to two hundred."),
                     dict(rows=1, say="One hundred and twenty seven point two percent of the swing, added to the low, is "
                                      "two hundred and twenty seven point two."),
                     dict(rows=2, say="One hundred and sixty one point eight percent gives two hundred and sixty one point "
                                      "eight. That's the extension most traders talk about."),
                     dict(rows=3, say="Two hundred percent, a full second swing, gives three hundred."),
                     dict(rows=4, say="Some tools use a three-point version instead, measured from the pullback low. From a "
                                      "pullback at one hundred and fifty, a one hundred percent projection is two hundred "
                                      "and fifty. Check which one your platform draws."),
                 ]),
            dict(id="extchart", chapter="Extensions on a chart", kind="pattern", fixed=True,
                 heading="Extensions on a chart", path=_FIB_PATH, noise=0.015,
                 marks=_FIB_SWING + _fib_levels([(50, 150)], 1, 2)
                       + [{"kind": "point", "at": 21, "where": "low", "label": "PULLBACK", "phase": 1}]
                       + _fib_levels(_FIB_EXT, 2, 15, color="target"),
                 segs=[
                     dict(upto=22, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Back to our illustrative chart: the swing from one hundred to two hundred, and the pullback "
                              "to about fifty percent."),
                     dict(upto=22, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The green lines are the extensions of that swing: one hundred and twenty seven point two "
                              "percent at two hundred and twenty seven point two, and one hundred and sixty one point "
                              "eight percent at two hundred and sixty one point eight."),
                     dict(upto=41, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Here, price rallied through the first extension and stalled just below the second. In "
                              "another chart, it could stop at the first one, or run far past both. Extensions are "
                              "possible places to take profit, not promises."),
                 ]),
            dict(id="risk", chapter="A Fib trade in $", kind="cards", fixed=True,
                 heading="A Fib trade (example numbers)", segs=[
                     dict(say="Let's turn the pullback into a planned trade, with example numbers. The example account "
                              "is five thousand dollars, and the rule is to risk one percent, which is fifty dollars.",
                          show="Account $5,000 · risk 1% = $50"),
                     dict(say="A candle bounces near the fifty percent level, and you enter at one hundred and fifty two.",
                          show="Entry: $152, after a bounce near 50%"),
                     dict(say="The stop goes below the sixty one point eight level, at one hundred and thirty seven. "
                              "That's fifteen dollars a share.", show="Stop below 61.8%: $137 = $15 a share"),
                     dict(say="Fifty divided by fifteen is three point three, so you round down to three shares, "
                              "risking forty five dollars.", show="$50 ÷ $15 = 3.3 → 3 shares, risk $45"),
                     dict(say="A two R target is thirty dollars above the entry, at one hundred and eighty two.",
                          show="Target 2R: $152 + $30 = $182"),
                     dict(say="If it works, that's ninety dollars before fees. If price falls through the levels, it's a "
                              "loss of about forty five, plus fees and slippage. The level gave you the idea. The risk "
                              "rule decided the size.", show="Win +$90 · loss −$45 (before fees)"),
                 ]),
            dict(id="subjective", chapter="Why it's subjective", kind="cards", heading="Why it's subjective", segs=[
                dict(say="Now the honest part. Fibonacci levels are far more subjective than they look.", show=None),
                dict(say="Which swing? Two traders can pick different swing lows and highs, and get completely "
                         "different levels on the same chart.", show="Which swing? Different traders, different levels"),
                dict(say="Wicks or bodies? Drawing from the wick or from the candle body moves every level.",
                     show="Wicks or bodies? Every level moves"),
                dict(say="Which timeframe? A swing on the hourly chart and a swing on the daily chart give two separate "
                         "sets of levels.", show="Each timeframe has its own swings"),
                dict(say="Too many levels. With five levels, and price wiggling around each one, a pullback almost "
                         "always ends near one of them. After the fact, it always looks like it worked.",
                     show="Five levels: something always looks close"),
                dict(say="That's hindsight. The real test is whether you can pick the level before price gets there.",
                     show="The test: pick the level BEFORE price gets there"),
            ]),
            dict(id="selffulfil", chapter="Partly self-fulfilling", kind="cards", heading="Partly self-fulfilling",
                 segs=[
                     dict(say="So why do Fibonacci levels sometimes seem to work?", show=None),
                     dict(say="Part of the reason is simply that many traders watch them. If enough people place orders "
                              "near the same level, price can react there.", show="Many traders watch the same levels"),
                     dict(say="That makes the levels partly self-fulfilling. They matter because people act on them, not "
                              "because of a law of nature.", show="Self-fulfilling, not a law of nature"),
                     dict(say="It also means the effect is weak and unreliable. Not everyone draws the same swing, and "
                              "big orders can push straight through.", show="Weak and unreliable"),
                     dict(say="Ignore claims that the golden ratio controls markets. Treat Fibonacci as a way to mark "
                              "possible zones, and look for other reasons too.", show="A way to mark zones, nothing more"),
                 ]),
            dict(id="confluence", chapter="Using Fib carefully", kind="flow", heading="Using Fib carefully",
                 nodes=[("Clear swing", "Obvious on the chart"), ("Draw", "Mark a zone"), ("Other reason", "Old level, trend"),
                        ("Confirm", "A reaction candle"), ("Risk", "Stop beyond, size")],
                 segs=[
                     dict(upto=0, say="Here's one careful way to use the tool. First, only use clear swings that anyone "
                                      "would agree on. If you have to hunt for the swing, skip it."),
                     dict(upto=1, say="Second, draw the levels, and think of the area between thirty eight point two and "
                                      "sixty one point eight as a zone, not three exact prices."),
                     dict(upto=2, say="Third, look for another reason in that zone: an old support or resistance level, "
                                      "or the direction of the bigger trend."),
                     dict(upto=3, say="Fourth, wait for price to react, like a rejection candle. Don't buy just because "
                                      "price touched a line."),
                     dict(upto=4, say="And fifth, set the stop beyond the zone and size from your risk rule, like the "
                                      "example you just saw."),
                     dict(upto=4, note="A Fib level is a place to pay attention, not a reason on its own.",
                          say="If the zone breaks, accept the small loss. Price owes nothing to any line you draw."),
                 ]),
            dict(id="fail", chapter="When Fibonacci fails", kind="cards", heading="When Fibonacci fails", segs=[
                dict(say="Let's be clear about when Fibonacci fails.", show=None),
                dict(say="Strong trends often barely pull back at all. Waiting for sixty one point eight can mean missing "
                         "the whole move.", show="Strong trends: shallow pullbacks"),
                dict(say="Real reversals slice through every level. The trend is simply over.",
                     show="Reversals cut through every level"),
                dict(say="Sideways markets have no clean swing to measure, so the levels mean very little.",
                     show="Sideways: no clean swing to measure"),
                dict(say="And redrawing. Moving the tool after the fact until a level lines up is the most common "
                         "beginner mistake.", show="Redrawing until it fits"),
                dict(say="No level works every time. That's why the stop matters more than the line.",
                     show="The stop matters more than the line"),
            ]),
            dict(id="practice", chapter="Practice routine", kind="cards", heading="Practice routine", segs=[
                dict(say="Here's a practice routine that tests Fibonacci honestly.", show=None),
                dict(say="Scroll back on a past chart, and use bar replay so you can't see what came next.",
                     show="1. Bar replay: hide the future"),
                dict(say="When a clear swing finishes, draw the levels before the pullback starts.",
                     show="2. Draw before the pullback starts"),
                dict(say="Write down which zone you expect to matter, and why. Then step forward.",
                     show="3. Write your expectation first"),
                dict(say="Record where the pullback really stopped, even when it ignored every level.",
                     show="4. Record what really happened"),
                dict(say="After twenty or thirty swings, you'll know how useful the levels are for you. Then demo "
                         "trade before any real money. This is not financial advice.",
                     show="5. 20 to 30 swings, then demo first"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price rallies from 100 to 200. Where is the 38.2% retracement?",
                          options=["138.2", "161.8", "182.0"], answer=1, tag="DO THE MATH"),
                     dict(text="Same swing, 100 to 200. Where is the 161.8% extension?",
                          options=["227.2", "261.8", "300"], answer=1, tag="EXTENSION"),
                     dict(text="Why are Fibonacci levels subjective?",
                          options=["Traders pick different swings", "The exchange changes them daily",
                                   "They are random numbers"], answer=0, tag="SUBJECTIVE?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price rallies from one hundred to two hundred. Where is the thirty "
                             "eight point two percent retracement? A, one hundred and thirty eight point two. B, one "
                             "hundred and sixty one point eight. Or C, one hundred and eighty two.",
                          "The answer is B, one hundred and sixty one point eight.",
                          "Thirty eight point two percent of the one hundred point swing is thirty eight point two, "
                          "measured down from the high of two hundred.") +
                       _q(1, "Question two. Same swing, one hundred to two hundred. Where is the one hundred and sixty "
                             "one point eight percent extension? A, two hundred and twenty seven point two. B, two hundred "
                             "and sixty one point eight. Or C, three hundred.",
                          "The answer is B, two hundred and sixty one point eight.",
                          "One point six one eight times the one hundred point swing is one hundred and sixty one point "
                          "eight, added to the low of one hundred.") +
                       _q(2, "Question three. Why are Fibonacci levels subjective? A, because traders pick different "
                             "swings. B, because the exchange changes them daily. Or C, because they are random numbers.",
                          "The answer is A.",
                          "The maths is fixed, but the swing you choose, wicks or bodies, and the timeframe are all up to "
                          "you. Different choices give different levels.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The key ratios come from the Fibonacci sequence: twenty three point six, thirty eight point "
                         "two and sixty one point eight percent, plus fifty and seventy eight point six.",
                     show="23.6, 38.2, 50, 61.8 and 78.6%"),
                dict(say="Retracements measure a pullback as a percentage of the last swing. From one hundred to two "
                         "hundred, fifty percent is one hundred and fifty.", show="Swing 100 to 200: 50% = 150"),
                dict(say="Extensions project beyond the swing for possible targets, like one hundred and sixty one "
                         "point eight percent.", show="Extensions: possible targets beyond the high"),
                dict(say="The levels are subjective and partly self-fulfilling. Use them as zones, with other reasons.",
                     show="Subjective zones, not exact prices"),
                dict(say="Draw before price arrives, keep the stop beyond the zone, and test on past charts first.",
                     show="Draw first, stop beyond, test first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll calculate another set of levels that day traders watch: pivot "
                         "points.", show="Next: Pivot Points"),
                dict(say="Every lesson on indicators is in the Indicators and Tools playlist, in order.",
                     show="All lessons: the Indicators & Tools playlist"),
                dict(say="Thanks for watching, and see you in lesson thirty nine.", show="See you in lesson 39"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-39  (topic 268)
    "a39_pivot_points": dict(
        code="A-39", track="A", topics=[268], playlist=INDICATORS,
        title="Pivot Points",
        titles=["Pivot Points Explained for Beginners: How to Calculate P, R1 and S1 (With Examples)",
                "Classic Pivot Points: Formulas, Worked Example and Honest Limits (Indicators Lesson 39)",
                "How Day Traders Use Pivot Points, and Why They Fail on Trend Days"],
        thumb=("PIVOT", "POINTS", "EXPLAINED"), thumb_tag="INDICATORS LESSON 39",
        thumb_setup="sr_bounce", panel_tag="INDICATORS\nlesson 39",
        level="Indicators & Tools - lesson 39", seo_setup=None,
        extra_tags=["pivot points explained", "how to calculate pivot points", "pivot point trading",
                    "r1 s1 pivot levels", "classic pivot points", "fibonacci pivot points", "daily pivot points",
                    "pivot points for beginners", "technical indicators course"],
        hashtags=["#pivotpoints", "#daytrading", "#technicalanalysis", "#tradingforbeginners"],
        summary=("Lesson 39 of the ShinobiMaster Trading Academy, in the Indicators & Tools playlist. Learn how "
                 "classic pivot points are calculated from the previous high, low and close, with a full worked "
                 "example in example numbers: P = (H + L + C) / 3, R1 = 2P - L, S1 = 2P - H, and the R2, S2, R3 and "
                 "S3 levels. See how traders read them during the day, why session data changes the levels, other "
                 "pivot types, and why pivots fail on trend days. Includes a quiz. Not financial advice."),
        objectives=["What pivot points are, and who watches them",
                    "Every classic formula, from P to R3 and S3",
                    "A full worked example in example numbers",
                    "Reading pivots on a quiet day and a trend day",
                    "Session data, other pivot types, self-fulfilment",
                    "A simple plan with risk, practice and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Before the market even opens, many day traders already have a set of lines on their "
                              "chart. They didn't draw them by hand. They calculated them."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Those lines are pivot points, worked out from yesterday's high, low and close, with "
                              "simple arithmetic."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Indicators and Tools. Today you'll calculate pivot points by hand, learn "
                              "how traders read them, and see honestly when they fail."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what pivot points are, and who watches them.", show="What pivot points are"),
                dict(say="Then every classic formula, with a full worked example in example numbers.",
                     show="The formulas, worked by hand"),
                dict(say="Next, how pivots look on a quiet day, and on a trend day.", show="A quiet day and a trend day"),
                dict(say="Then session data, other pivot types, and why pivots are partly self-fulfilling.",
                     show="Data, other types, self-fulfilment"),
                dict(say="And finally, a simple plan with risk, a practice routine, and a quiz.",
                     show="A plan with risk, practice, and a quiz"),
            ]),
            dict(id="whatis", chapter="What pivot points are", kind="cards", heading="What pivot points are", segs=[
                dict(say="Let's start with the idea.", show=None),
                dict(say="Pivot points are price levels calculated from the previous period's high, low and close. "
                         "For day traders, that usually means yesterday.", show="Levels from the last high, low, close"),
                dict(say="They became popular with floor traders on exchanges, who needed quick levels for the day "
                         "before computers did the work.", show="Popular with floor traders"),
                dict(say="There's a central pivot, called P, resistance levels above it, called R1, R2 and R3, and "
                         "support levels below it, called S1, S2 and S3.", show="P in the middle, R above, S below"),
                dict(say="Daily pivots are used for intraday trading. Weekly and monthly pivots, from the last week or "
                         "month, are used by swing traders.", show="Daily, weekly or monthly"),
                dict(say="Because everyone using the same data gets the same numbers, pivots are watched by a lot of "
                         "traders at once. That matters, and we'll come back to it.",
                     show="Same data = same levels for everyone"),
            ]),
            dict(id="formulas", chapter="The classic formulas", kind="compare", fixed=True,
                 heading="Classic pivots (example numbers)",
                 cols=["", "Formula", "H 110, L 98, C 107"],
                 rows=[["P", "(H + L + C) ÷ 3", "315 ÷ 3 = 105"], ["R1", "2 × P − L", "210 − 98 = 112"],
                       ["S1", "2 × P − H", "210 − 110 = 100"], ["R2", "P + (H − L)", "105 + 12 = 117"],
                       ["S2", "P − (H − L)", "105 − 12 = 93"],
                       ["R3 / S3", "H + 2(P − L) / L − 2(H − P)", "110 + 14 = 124 / 98 − 10 = 88"]],
                 segs=[
                     dict(rows=0, say="Here are the classic formulas, with example numbers. Yesterday's high was one "
                                      "hundred and ten, the low ninety eight, and the close one hundred and seven."),
                     dict(rows=1, say="The pivot, P, is the average of the three. One hundred and ten plus ninety eight "
                                      "plus one hundred and seven is three hundred and fifteen. Divided by three, P is "
                                      "one hundred and five."),
                     dict(rows=2, say="R1 is two times P, minus the low. Two hundred and ten minus ninety eight is one "
                                      "hundred and twelve."),
                     dict(rows=3, say="S1 is two times P, minus the high. Two hundred and ten minus one hundred and ten "
                                      "is one hundred."),
                     dict(rows=4, say="R2 is P plus yesterday's range. The range is twelve, so R2 is one hundred and "
                                      "seventeen."),
                     dict(rows=5, say="S2 is P minus the range: ninety three."),
                     dict(rows=6, say="R3 is the high plus two times P minus the low: one hundred and ten plus fourteen, "
                                      "which is one hundred and twenty four. S3 is the low minus two times the high minus "
                                      "P: ninety eight minus ten, which is eighty eight."),
                     dict(rows=6, say="You don't need to memorise all of these. Your platform calculates them for you. "
                                      "What matters is knowing where they come from."),
                 ]),
            dict(id="example", chapter="Worked example", kind="flow", fixed=True,
                 heading="Worked example: the key three",
                 nodes=[("Yesterday", "H 110, L 98, C 107"), ("P", "315 ÷ 3 = 105"), ("R1", "2 × 105 − 98 = 112"),
                        ("S1", "2 × 105 − 110 = 100"), ("Today", "S1 100 · P 105 · R1 112")],
                 segs=[
                     dict(upto=0, say="Most traders focus on three levels, so let's slow down on those. Start with "
                                      "yesterday's example numbers: a high of one hundred and ten, a low of ninety eight, "
                                      "and a close of one hundred and seven."),
                     dict(upto=1, say="Add them up and divide by three. The pivot is one hundred and five."),
                     dict(upto=2, say="Double the pivot to get two hundred and ten, and subtract the low. R1 is one "
                                      "hundred and twelve."),
                     dict(upto=3, say="Double the pivot again and subtract the high. S1 is one hundred."),
                     dict(upto=4, say="So today's map is: S1 at one hundred, P at one hundred and five, and R1 at one "
                                      "hundred and twelve. These stay fixed all day."),
                     dict(upto=4, note="Pivots are fixed for the day: they don't move with price.",
                          say="That's a big difference from a moving average. Pivot levels don't move as the day goes "
                              "on. They're set before the session starts."),
                 ]),
            dict(id="read", chapter="How traders read them", kind="cards", fixed=True, heading="How traders read them", segs=[
                dict(say="So how do traders use these levels?", show=None),
                dict(say="Above the pivot, many traders lean towards longs for the day. Below the pivot, towards "
                         "shorts. It's a bias, not a signal.", show="Above P = long bias. Below P = short bias."),
                dict(say="R1 and S1 are watched as the first areas where price might pause or turn, and as possible "
                         "places to take profit.", show="R1 and S1: first areas to watch"),
                dict(say="On quiet days, price may spend much of the session between S1 and R1.",
                     show="Quiet days: often between S1 and R1"),
                dict(say="On strong trend days, price can run straight through several levels and never look back.",
                     show="Trend days: straight through the levels"),
                dict(say="Like every level in this course, treat pivots as zones, not exact prices.",
                     show="Zones, not exact prices"),
            ]),
            dict(id="quiet", chapter="A quiet day", kind="pattern", fixed=True, heading="A quiet day",
                 path=[[0, _py(106)], [8, _py(105.2)], [22, _py(111.8)], [28, _py(109)], [34, _py(111.5)],
                       [38, _py(110)]], noise=0.015,
                 marks=_pivot_lines([("R1", 112, "stop"), ("P", 105, "level"), ("S1", 100, "target")], 0.4, 1)
                       + [{"kind": "point", "at": 8, "where": "low", "label": "HOLDS AT P", "phase": 2},
                          {"kind": "point", "at": 22, "where": "high", "label": "STALLS AT R1", "phase": 3}],
                 segs=[
                     dict(upto=1, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative intraday chart, with the levels from our example: S1 at one "
                              "hundred, P at one hundred and five, and R1 at one hundred and twelve."),
                     dict(upto=10, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Price opens just above the pivot, dips back to it, and holds. Traders who lean long above "
                              "the pivot are watching exactly this area."),
                     dict(upto=24, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="Then price rallies towards R1, and stalls just below it."),
                     dict(upto=39, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="For the rest of the day, it stays between the pivot and R1. On a day like this, the levels "
                              "look very useful. But not every day is like this."),
                 ]),
            dict(id="trend", chapter="A trend day", kind="pattern", fixed=True, heading="A trend day",
                 path=[[0, _py(104, 0.75)], [4, _py(105.5, 0.75)], [12, _py(100.5, 0.75)], [14, _py(101.5, 0.75)],
                       [30, _py(94, 0.75)], [33, _py(96, 0.75)], [36, _py(94.5, 0.75)]], noise=0.015,
                 marks=_pivot_lines([("P", 105, "level"), ("S1", 100, "target"), ("S2", 93, "target")], 0.75, 1)
                       + [{"kind": "arrow", "at": 20, "where": "high", "text": "THROUGH S1", "dx": 4, "dy": 0.12,
                           "color": "text", "phase": 2}],
                 segs=[
                     dict(upto=5, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Now an illustrative trend day, using the same levels. Price opens below the pivot, pokes "
                              "above it briefly, and gets pushed back down."),
                     dict(upto=15, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="It falls to S1 at one hundred. A trader buying the first touch of support is hoping for "
                              "a bounce."),
                     dict(upto=22, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="But sellers keep pushing, and price slices straight through S1."),
                     dict(upto=37, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="It keeps falling towards S2 at ninety three. Every level on the way looked like support. "
                              "On a trend day, a stop is the only thing that keeps a bounce trade small."),
                 ]),
            dict(id="data", chapter="Which data?", kind="cards", heading="Which data?", segs=[
                dict(say="Here's a detail that surprises many beginners: two platforms can show different pivots for the "
                         "same market.", show=None),
                dict(say="It depends on what counts as yesterday. Some markets trade nearly around the clock, so the "
                         "high, low and close depend on which session you use.",
                     show="What counts as 'yesterday'?"),
                dict(say="For example, a futures chart might use the full overnight session, or only regular trading "
                         "hours. Those give different highs, lows and closes.",
                     show="Full session vs regular hours"),
                dict(say="In forex, which has no single close, platforms pick a time of day as the close, and the "
                         "choice changes the levels.", show="Forex: the chosen 'close' time matters"),
                dict(say="So check your platform's pivot settings, and use the same ones every day while you test.",
                     show="Check your settings, keep them the same"),
            ]),
            dict(id="types", chapter="Other pivot types", kind="compare", fixed=True, heading="Other pivot types",
                 cols=["", "How it differs", "Example (H 110, L 98, C 107)"],
                 rows=[["Classic", "The formulas in this lesson", "P 105, R1 112, S1 100"],
                       ["Fibonacci", "P ± 38.2%, 61.8%, 100% of range", "R1 ≈ 109.6, S1 ≈ 100.4"],
                       ["Woodie", "Gives the close more weight", "P = (H + L + 2C) ÷ 4 = 105.5"],
                       ["Camarilla", "Tighter levels near the close", "Check your platform's formula"]],
                 segs=[
                     dict(rows=0, say="You'll also see other kinds of pivots in your platform's settings. Here are the "
                                      "common ones, with the same example numbers."),
                     dict(rows=1, say="Classic pivots are the ones you just calculated: P one hundred and five, R1 one "
                                      "hundred and twelve, S1 one hundred."),
                     dict(rows=2, say="Fibonacci pivots use the same P, then add and subtract Fibonacci percentages of "
                                      "yesterday's range. Thirty eight point two percent of twelve is about four point "
                                      "six, so R1 is about one hundred and nine point six."),
                     dict(rows=3, say="Woodie pivots give the close more weight. In one common version, P is the high, "
                                      "plus the low, plus two times the close, divided by four: one hundred and five "
                                      "point five."),
                     dict(rows=4, say="Camarilla pivots put tighter levels close to yesterday's close. Formulas vary "
                                      "between platforms, so check yours. None of these types is proven better."),
                 ]),
            dict(id="selffulfil", chapter="Partly self-fulfilling", kind="cards", heading="Partly self-fulfilling",
                 segs=[
                     dict(say="So why would arithmetic on yesterday's prices matter today?", show=None),
                     dict(say="Partly because so many people watch the same levels. Orders to buy, sell and stop out "
                              "cluster around them, so price sometimes reacts there.",
                          show="Many traders, same levels, clustered orders"),
                     dict(say="That makes pivots partly self-fulfilling. They matter only as much as traders act on "
                              "them.", show="They matter because people act on them"),
                     dict(say="But big news, or a strong trend, overrides them easily. Nothing about yesterday's close "
                              "forces price to stop at R1 today.", show="News and trends override them"),
                     dict(say="And with seven levels, plus the midpoints some platforms add, price is almost always near "
                              "one of them. After the fact, they can look more useful than they are.",
                          show="Many levels = always near one"),
                 ]),
            dict(id="false", chapter="Common false signals", kind="cards", fixed=True, heading="Common false signals", segs=[
                dict(say="Here are the false signals to watch out for.", show=None),
                dict(say="Treating a touch as a turn. Price reaching R1 doesn't mean it will reverse there.",
                     show="1. A touch is not a turn"),
                dict(say="Fading a trend day. Selling every R level in a strong rally, or buying every S level in a "
                         "strong fall.", show="2. Fading levels on a trend day"),
                dict(say="Ignoring gaps. If price opens far above R1, yesterday's levels may be far behind it.",
                     show="3. A big gap makes the levels stale"),
                dict(say="News at the open. Big scheduled news can blow through every level in seconds.",
                     show="4. News can blow through every level"),
                dict(say="And using pivots alone. They're more useful next to the structure you already know: the trend, "
                         "and real swing highs and lows.", show="5. Using pivots with nothing else"),
            ]),
            dict(id="plan", chapter="A simple pivot plan", kind="flow", heading="A simple pivot plan",
                 nodes=[("Before open", "Mark S1, P, R1"), ("The open", "Above or below P?"), ("Wait", "Reaction at a level"),
                        ("Confirm", "Structure agrees"), ("Risk", "Stop beyond, size")],
                 segs=[
                     dict(upto=0, say="Here's one simple way to use pivots. It's a framework to test, not a rule that wins "
                                      "on its own. First, before the open, mark S1, P and R1. Keep the chart clean."),
                     dict(upto=1, say="Second, notice where price opens and trades: above or below the pivot. That's your "
                                      "bias for the day, and nothing more."),
                     dict(upto=2, say="Third, wait for price to come to a level and react, for example a rejection candle "
                                      "at the pivot."),
                     dict(upto=3, say="Fourth, check that the bigger structure agrees: the trend, and nearby swing highs "
                                      "and lows."),
                     dict(upto=4, say="And fifth, put the stop beyond the level, and size the trade from your risk rule."),
                     dict(upto=4, note="If price slices through the level, the stop ends the idea.",
                          say="If price slices through the level, the stop ends the idea with a small, planned loss."),
                 ]),
            dict(id="risk", chapter="A pivot trade in $", kind="cards", fixed=True,
                 heading="A pivot trade (example numbers)", segs=[
                     dict(say="Let's put example numbers on a bounce at the pivot. The example account is five thousand "
                              "dollars, and the rule is to risk one percent, which is fifty dollars.",
                          show="Account $5,000 · risk 1% = $50"),
                     dict(say="Price dips to the pivot at one hundred and five, and a candle rejects it. You enter at one "
                              "hundred and five point five.", show="Entry: $105.50, after a rejection at P"),
                     dict(say="The stop goes below the pivot zone, at one hundred and four point five. That's one dollar "
                              "a share, so fifty dollars buys fifty shares.", show="Stop $104.50 = $1 a share → 50 shares"),
                     dict(say="A two R target is one hundred and seven point five. R1, at one hundred and twelve, is a "
                              "possible second target, much further away.", show="Target 2R: $107.50 · R1 $112 further"),
                     dict(say="If it works, that's one hundred dollars at two R, before fees. If price breaks the pivot, "
                              "it's a loss of about fifty, plus fees and slippage.",
                          show="Win +$100 · loss −$50 (before fees)"),
                 ]),
            dict(id="practice", chapter="Practice routine", kind="cards", heading="Practice routine", segs=[
                dict(say="Here's a way to practise with pivots, without risking money.", show=None),
                dict(say="Turn on daily classic pivots, and write down which session data your platform uses.",
                     show="1. Classic daily pivots, note the data"),
                dict(say="Use bar replay on twenty past days. Before each day starts, write down S1, P and R1 yourself, "
                         "and check them against the platform.", show="2. Calculate the levels yourself first"),
                dict(say="Mark each day as quiet or trending, and note how price behaved at each level.",
                     show="3. Quiet day or trend day?"),
                dict(say="Count how often a level held, and how often price went straight through.",
                     show="4. Count holds and breaks, honestly"),
                dict(say="Then try a written plan on a demo account first. This is education, not financial advice.",
                     show="5. Demo first. Not financial advice."),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Yesterday: high 110, low 98, close 107. What is the classic pivot P?",
                          options=["104", "105", "107"], answer=1, tag="DO THE MATH"),
                     dict(text="P is 105 and yesterday's low was 98. What is R1 = 2P − L?",
                          options=["100", "112", "117"], answer=1, tag="FIND R1"),
                     dict(text="Price slices through S1 and S2 on a strong trend day. What does it show?",
                          options=["Pivots are not walls", "The data is wrong", "A bounce is guaranteed next"],
                          answer=0, tag="TREND DAY"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Yesterday's high was one hundred and ten, the low ninety eight, and "
                             "the close one hundred and seven. What is the classic pivot? A, one hundred and four. B, one "
                             "hundred and five. Or C, one hundred and seven.",
                          "The answer is B, one hundred and five.",
                          "Add the three, which gives three hundred and fifteen, and divide by three. That's one hundred "
                          "and five.") +
                       _q(1, "Question two. P is one hundred and five, and yesterday's low was ninety eight. What is R1, "
                             "two times P minus the low? A, one hundred. B, one hundred and twelve. Or C, one hundred and "
                             "seventeen.",
                          "The answer is B, one hundred and twelve.",
                          "Two times one hundred and five is two hundred and ten. Minus ninety eight is one hundred and "
                          "twelve. One hundred is S1, and one hundred and seventeen is R2.") +
                       _q(2, "Question three. Price slices through S1 and S2 on a strong trend day. What does that show? "
                             "A, pivots are not walls. B, the data is wrong. Or C, a bounce is guaranteed next.",
                          "The answer is A, pivots are not walls.",
                          "Pivots are levels people watch, not barriers. On trend days, price often runs straight through "
                          "them, and nothing guarantees a bounce.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The classic pivot is yesterday's high plus low plus close, divided by three.",
                     show="P = (H + L + C) ÷ 3"),
                dict(say="R1 is two times P minus the low, and S1 is two times P minus the high. R2 and S2 add and "
                         "subtract yesterday's range.", show="R1 = 2P − L · S1 = 2P − H"),
                dict(say="Above P suggests a long bias, below P a short bias, and R1 and S1 are the first areas to "
                         "watch.", show="Above or below P sets a bias"),
                dict(say="Session data changes the levels, and pivots are partly self-fulfilling.",
                     show="Data matters. Partly self-fulfilling."),
                dict(say="On trend days they fail. Use a stop, test on past days, and demo first.",
                     show="Trend days break them. Stop, test, demo."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll pull this whole section together: using indicators well, with lag, "
                         "confluence and their limits.", show="Next: Using Indicators Well"),
                dict(say="Every lesson on indicators is in the Indicators and Tools playlist, in order.",
                     show="All lessons: the Indicators & Tools playlist"),
                dict(say="Thanks for watching, and see you in lesson forty.", show="See you in lesson 40"),
            ]),
        ]),
}
