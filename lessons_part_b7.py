"""lessons_part_b7.py - B-29, B-30, B-31, B-32, B-33, B-34 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

# ---------------------------------------------------------------- shared pattern shapes (bull versions)
# B-29: falling trendline through the highs at 3 (0.80), 10 (0.70), 17 (0.60): line(x) = 0.80 - (x - 3) / 70.
# Line is 0.514 at 23, 0.486 at 25. Candle 22 closes 0.47 (below), candle 23 closes 0.56 (break), peak 0.58 at
# 24, retest low 0.495 at 25 (just above the line), candle 26 closes 0.55 (confirmation), rally to 0.72 at 33.
# Example prices: price = 100 * y -> buy 55, stop 49 (risk 6), 2R target 67.
_TL_PATH = [[0, 0.74], [3, 0.80], [7, 0.55], [10, 0.70], [14, 0.45], [17, 0.60], [20, 0.38], [22, 0.47],
            [23, 0.56], [24, 0.58], [25, 0.495], [26, 0.55], [33, 0.72], [35, 0.69]]
_TL_LINE = dict(kind="seg", x0=1, y0=0.8286, x1=30, y1=0.4143, color="level")
_TL_TOUCH = [dict(kind="point", at=3, where="high", label="1"), dict(kind="point", at=10, where="high", label="2"),
             dict(kind="point", at=17, where="high", label="3")]
# B-29: falling channel. Upper line u(x) = 0.78 - 0.015 (x - 2) through highs 2, 10, 18; lower line u(x) - 0.16
# through lows 6, 14, 22. Candle 25 closes 0.39 (below u = 0.435), candle 26 closes 0.50 (above u = 0.42),
# peak 0.52 at 27, retest low 0.40 at 29 (u = 0.375), candle 30 closes 0.46, rally to 0.66 at 37.
# dir="bear" = rising channel broken to the downside. Bear example prices: price = 100 * (1 - y) ->
# sell 54 (y 0.46), stop 61 (y 0.39, retest high 60), risk 7, 2R target 40 (y 0.60).
_CH_PATH = [[0, 0.70], [2, 0.78], [6, 0.56], [10, 0.66], [14, 0.44], [18, 0.54], [22, 0.32], [25, 0.39],
            [26, 0.50], [27, 0.52], [29, 0.40], [30, 0.46], [37, 0.66], [39, 0.62]]
_CH_UP = dict(kind="seg", x0=0, y0=0.81, x1=31, y1=0.345, color="level")
_CH_LO = dict(kind="seg", x0=0, y0=0.65, x1=27, y1=0.245, color="level")
# B-30: support at 0.40 (lows at 5 and 15), resistance near 0.635 (highs 0.64 at 10, 0.63 at 20). Third visit:
# wick low 0.395 at 24 (close back above 0.40), candle 25 closes 0.45 (confirmation), rally to 0.62 at 33.
# Long example: price = 100 * y -> buy 45, stop 39, risk 6, 2R target 57 (resistance near 63).
# dir="bear" = resistance rejection: price = 100 * (1 - y) -> wick 60.50, sell 55, stop 61, target 43,
# support near 37. The same hline y values (0.45 / 0.39 / 0.57) work for both directions.
_SR_PATH = [[0, 0.70], [5, 0.40], [10, 0.64], [15, 0.40], [20, 0.63], [24, 0.395], [25, 0.45], [33, 0.62],
            [35, 0.58]]
_SR_SUP = dict(kind="hline", y=0.40, x0=4, label=["SUPPORT", "RESISTANCE"])
_SR_RES = dict(kind="hline", y=0.635, x0=9, label=["RESISTANCE", "SUPPORT"], dashed=True, color="muted")
_SR_SUP_BEAR, _SR_RES_BEAR = _SR_SUP, _SR_RES
# B-30 failed bounce: same start, weak rally to 0.47 (26), candle 29 closes 0.36 below support and the stop 0.39.
_SR_FAIL = [[0, 0.70], [5, 0.40], [10, 0.64], [15, 0.40], [20, 0.63], [24, 0.395], [25, 0.45], [26, 0.47],
            [28, 0.42], [29, 0.36], [36, 0.22]]
# B-31: range 0.34-0.60 (highs 3, 11; lows 7, 15). Candle 20 closes 0.63 above the range, candle 21 makes the
# failed high 0.66, candle 22 closes back inside at 0.57, low 0.36 at 31. Example prices: price = 100 * y ->
# sell 57, stop 67, risk 10, 2R target 37 (range low 34).
_FB_PATH = [[0, 0.48], [3, 0.60], [7, 0.34], [11, 0.60], [15, 0.34], [19, 0.58], [20, 0.63], [21, 0.66],
            [22, 0.57], [25, 0.50], [26, 0.53], [31, 0.36], [33, 0.41]]
_FB_ZONE = dict(kind="zone", y0=0.34, y1=0.60, x0=-0.5, x1=34, label="RANGE")
# B-31 failed reversal: after the close back inside (22), low 0.55 at 23, candle 26 closes 0.69 above the stop.
_FB_FAIL = [[0, 0.48], [3, 0.60], [7, 0.34], [11, 0.60], [15, 0.34], [19, 0.58], [20, 0.63], [21, 0.66],
            [22, 0.57], [23, 0.55], [26, 0.69], [32, 0.82]]


def _vline(pts, phase=1, label="VWAP", color="accent", until=None):
    """A curved indicator line (VWAP / EMA) as a chain of seg marks; the label sits at the right end."""
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        m = dict(kind="seg", x0=x0, y0=y0, x1=x1, y1=y1, color=color, phase=phase)
        if until is not None:
            m["until"] = until
        out.append(m)
    if label:
        out[-1]["label"] = label
    return out


# B-32: VWAP pullback (5-minute candles). VWAP line _VW_P (0.505 at 16). Price rallies to 0.63 (10), pulls back to
# a low of 0.50 at 16 (just under VWAP), candle 17 closes 0.56, rally to 0.76 at 26.
# Example prices: price = 100 * y -> buy 56, stop 49, risk 7, 2R target 70. dir="bear" = VWAP rejection.
_VW_P = [(0, 0.40), (4, 0.44), (8, 0.47), (12, 0.49), (16, 0.505), (20, 0.53), (26, 0.57), (30, 0.59)]
_VWP_PATH = [[0, 0.42], [10, 0.63], [16, 0.50], [17, 0.56], [26, 0.76], [28, 0.72], [31, 0.78]]
# B-32: VWAP reclaim. VWAP line _VW_R (0.471 at 15, 0.472 at 18). Price falls below VWAP to 0.36 (8), candle 14
# closes 0.42 (high <= 0.455, below VWAP), candle 15 closes 0.53 above VWAP (reclaim), peak 0.56 at 16, retest
# low 0.48 at 18 (above VWAP), candle 19 closes 0.53, rally to 0.68 at 27.
# Example prices: price = 100 * y -> buy 53, stop 47, risk 6, 2R target 65.
_VW_R = [(0, 0.60), (4, 0.55), (8, 0.50), (12, 0.475), (16, 0.47), (20, 0.475), (26, 0.50), (30, 0.515)]
_VWR_PATH = [[0, 0.60], [8, 0.36], [11, 0.42], [13, 0.38], [14, 0.42], [15, 0.53], [16, 0.56], [18, 0.48],
             [19, 0.53], [27, 0.68], [30, 0.65]]
# B-32 failed reclaim: same start, candle 19 closes 0.53, then candle 22 closes 0.46 below VWAP and the stop 0.47.
_VWR_FAIL = [[0, 0.60], [8, 0.36], [11, 0.42], [13, 0.38], [14, 0.42], [15, 0.53], [16, 0.56], [18, 0.48],
             [19, 0.53], [20, 0.54], [22, 0.46], [23, 0.42], [30, 0.30]]
# B-33: EMA lines computed in Python (EMA 9 = fast, EMA 21 = slow) from the straight lines between the waypoints.
# Crossover: low 0.40 at 14, swing low 0.56 at 24, the fast EMA crosses above the slow one between 25 and 26,
# candle 26 closes 0.62, rally to 0.78 at 31. Example prices: price = 100 * y -> buy 62, stop 55, risk 7, 2R 76.
_EX_PATH = [[0, 0.75], [8, 0.45], [11, 0.52], [14, 0.40], [17, 0.50], [19, 0.46], [22, 0.60], [24, 0.56],
            [26, 0.62], [31, 0.78], [34, 0.74]]
_EX_F = [(2, 0.729), (4, 0.689), (6, 0.636), (8, 0.575), (10, 0.543), (12, 0.527), (14, 0.487), (16, 0.475),
         (18, 0.48), (20, 0.482), (22, 0.517), (24, 0.536), (26, 0.561), (28, 0.6), (30, 0.648), (32, 0.693),
         (34, 0.712)]
_EX_S = [(2, 0.74), (4, 0.719), (6, 0.688), (8, 0.65), (10, 0.622), (12, 0.6), (14, 0.569), (16, 0.548),
         (18, 0.538), (20, 0.529), (22, 0.537), (24, 0.543), (26, 0.554), (28, 0.574), (30, 0.601), (32, 0.631),
         (34, 0.651)]
# B-33: EMA trend pullback. Uptrend, pullback low 0.56 at 20 (fast EMA 0.566 there, slow EMA 0.50), candle 21
# closes 0.61, rally to 0.80 at 28. Example prices: price = 100 * y -> buy 61, stop 55, risk 6, 2R target 73.
_EP_PATH = [[0, 0.28], [7, 0.50], [10, 0.44], [16, 0.64], [20, 0.56], [21, 0.61], [28, 0.80], [31, 0.76]]
_EP_F = [(2, 0.298), (4, 0.331), (6, 0.376), (8, 0.417), (10, 0.428), (12, 0.451), (14, 0.49), (16, 0.539),
         (18, 0.564), (20, 0.566), (22, 0.587), (24, 0.62), (26, 0.661), (28, 0.707), (30, 0.733), (31, 0.738)]
_EP_S = [(2, 0.288), (4, 0.306), (6, 0.332), (8, 0.359), (10, 0.375), (12, 0.395), (14, 0.423), (16, 0.458),
         (18, 0.484), (20, 0.499), (22, 0.521), (24, 0.548), (26, 0.58), (28, 0.616), (30, 0.645), (31, 0.655)]
# B-33: choppy range - the two EMAs tangle and cross many times (bull cross near 20, swing low 0.45 at 18,
# low 0.43 at 24 below a 0.44 stop, then back up to 0.57 at 27).
_EC_PATH = [[0, 0.50], [3, 0.60], [6, 0.44], [9, 0.58], [12, 0.42], [15, 0.60], [18, 0.45], [21, 0.59],
            [24, 0.43], [27, 0.57], [30, 0.44], [33, 0.52]]
_EC_F = [(2, 0.519), (4, 0.537), (6, 0.511), (8, 0.511), (10, 0.525), (12, 0.496), (14, 0.502), (16, 0.527),
         (18, 0.508), (20, 0.513), (22, 0.53), (24, 0.503), (26, 0.503), (28, 0.518), (30, 0.497), (32, 0.491),
         (33, 0.497)]
_EC_S = [(2, 0.509), (4, 0.52), (6, 0.51), (8, 0.51), (10, 0.518), (12, 0.505), (14, 0.506), (16, 0.518),
         (18, 0.51), (20, 0.512), (22, 0.521), (24, 0.509), (26, 0.508), (28, 0.515), (30, 0.505), (32, 0.501),
         (33, 0.503)]


def _emas(f, s, phase=1, fl="EMA 9", sl="EMA 21"):
    return _vline(f, phase=phase, label=fl, color="text") + _vline(s, phase=phase, label=sl, color="accent")


# B-34: momentum breakout. Resistance 0.60 (highs at 3 and 11). Candle 19 closes 0.58, candle 20 opens 0.58 and
# closes 0.70 (low clipped to 0.58, high 0.70-0.735): a momentum candle. Rally to 0.88 at 27.
# Example prices: price = 100 * y -> buy 70, candle middle 64, stop 63, risk 7, 2R target 84.
_MO_PATH = [[0, 0.45], [3, 0.60], [7, 0.48], [11, 0.60], [15, 0.50], [19, 0.58], [20, 0.70], [27, 0.88],
            [29, 0.84]]
_MO_RES = dict(kind="hline", y=0.60, x0=2, label=["RESISTANCE", "SUPPORT"])
# B-34: low-volume breakout that fails: candle 20 opens 0.595 and closes 0.62 (small body), 21 peaks 0.635, back
# below by 23, falls to 0.40.
_MO_FAKE = [[0, 0.45], [3, 0.60], [7, 0.48], [11, 0.60], [15, 0.50], [19, 0.595], [20, 0.62], [21, 0.635],
            [23, 0.55], [30, 0.40], [32, 0.43]]
# B-34: volatility squeeze. Wide swings, then a tight range 18-24 (low 0.48 at 18, high 0.55 at 20; candles 21-24
# stay <= 0.55: 23 and 24 close 0.50 / 0.51 on short rising legs), candle 25 closes 0.60, run to 0.76 at 32.
# Bands = 10-candle mean +/- 2 SD of the closes (illustrative).
# Example prices: price = 100 * y -> buy-stop 56, stop 47, risk 9, 2R target 74.
_SQ_PATH = [[0, 0.40], [3, 0.62], [6, 0.42], [9, 0.58], [12, 0.46], [15, 0.57], [18, 0.48], [20, 0.55],
            [22, 0.49], [23, 0.50], [24, 0.51], [25, 0.60], [32, 0.76], [34, 0.72]]
_SQ_UP = [(4, 0.669), (6, 0.645), (8, 0.63), (10, 0.634), (12, 0.63), (14, 0.588), (16, 0.596), (18, 0.594),
          (20, 0.579), (22, 0.574), (24, 0.571), (26, 0.619), (28, 0.688), (30, 0.758), (32, 0.814)]
_SQ_LO = [(4, 0.368), (6, 0.355), (8, 0.37), (10, 0.41), (12, 0.402), (14, 0.415), (16, 0.448), (18, 0.448),
          (20, 0.452), (22, 0.467), (24, 0.466), (26, 0.44), (28, 0.437), (30, 0.435), (32, 0.476)]
_SQ_BOX = dict(kind="zone", y0=0.48, y1=0.55, x0=17.5, x1=24.5, label="SQUEEZE", color="accent")


def _bands(phases=(1, 1, 1), upto=32):
    """Bands drawn in three parts (to x=18, to x=24, to x=32) so they can grow with the candles."""
    out = []
    for (a, b), ph in zip(((4, 18), (18, 24), (24, 32)), phases):
        if a >= upto:
            break
        for pts in (_SQ_UP, _SQ_LO):
            out += _vline([p for p in pts if a <= p[0] <= min(b, upto)], phase=ph, label=None, color="muted")
    out.append(dict(kind="text", x=6, y=0.71, text="BANDS", color="muted", size=20, phase=phases[0]))
    return out

LESSONS = {
    # ------------------------------------------------------------------ B-29  (topics 307, 328)
    "b29_trendline_channel_breakouts": dict(
        code="B-29", track="B", topics=[307, 328], playlist=PRICE_ACTION,
        title="Trendline and Channel Breakouts",
        titles=["Trendline Breakout and Retest Strategy Explained for Beginners",
                "How to Trade Trendline and Channel Breakouts: Entry, Stop and 2R Target",
                "Channel Breakout Trading: Rules, Worked Example and Failed Breakouts"],
        thumb=("TRENDLINE", "& CHANNEL", "BREAKOUTS"), thumb_tag="FULL LESSON",
        thumb_setup="trendline", panel_tag="PRICE ACTION\nlesson 29",
        level="Price Action Masterclass - lesson 29", seo_setup="trendline",
        extra_tags=["trendline breakout", "trendline break and retest", "channel breakout",
                    "trendline breakout strategy", "channel breakout strategy", "trend reversal",
                    "break and retest", "price action for beginners"],
        hashtags=["#trendline", "#channelbreakout", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 29 of the Price Action Masterclass. Learn a complete strategy for trendline breakouts "
                 "and channel breakouts: the setup conditions, the body close, the retest, the entry, where the "
                 "stop goes and how to plan a 2R target, with example numbers for a long trade and a short trade. "
                 "Includes a failed breakout, when to skip the setup, a checklist and a quiz."),
        objectives=["What a trendline breakout really is",
                    "The setup conditions, in order",
                    "A worked long example with example numbers",
                    "Channel breakouts, and a worked short example",
                    "A failed breakout, and when to skip",
                    "A checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="WHEN THE SLOPE BREAKS", noise=0.015,
                 path=_TL_PATH,
                 marks=[dict(_TL_LINE, phase=2)],
                 segs=[
                     dict(upto=21, phase=1,
                          say="A downtrend can look unstoppable. Every rally fails, and every high is lower than "
                              "the last one."),
                     dict(upto=21, phase=2,
                          say="But draw one line over those falling highs, and you can watch for the moment the "
                              "pattern changes. When price closes above that line, sellers are losing control."),
                     dict(upto=36, phase=2,
                          say="In this lesson you'll learn a complete strategy for trendline and channel breakouts: "
                              "the rules, the entry, the stop, the target, a losing example, and when to stay "
                              "out."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a trendline breakout really is, and what it is not.",
                     show="What a trendline breakout is"),
                dict(say="Then the setup conditions, in the order they appear on the chart.",
                     show="The setup conditions, in order"),
                dict(say="Next, a worked long trade with example numbers: entry, stop, size and a 2 R target.",
                     show="A worked long example"),
                dict(say="Then channel breakouts, with a worked short trade.",
                     show="Channel breakouts and a short example"),
                dict(say="And finally, a breakout that fails, when to skip the setup, a checklist, and a quiz.",
                     show="A failed trade, when to skip, and a quiz"),
            ]),
            dict(id="what", chapter="What is a trendline break?", kind="cards",
                 heading="What is a trendline breakout?", segs=[
                     dict(say="Let's start with a quick reminder from the trendlines lesson.", show=None),
                     dict(say="A falling trendline connects lower highs. It shows sellers pushing every rally "
                              "down a little earlier than the last one.",
                          show="Falling trendline: over the lower highs"),
                     dict(say="A rising trendline connects higher lows. It shows buyers stepping in a little "
                              "higher each time.", show="Rising trendline: under the higher lows"),
                     dict(say="A trendline breakout is a candle body that closes clearly on the other side of the "
                              "line. A wick poking through is not enough.",
                          show="Breakout = a BODY close beyond the line"),
                     dict(say="A break does not mean the trend has reversed. It only means the old slope has "
                              "stopped working. Price may reverse, move sideways, or rejoin the trend.",
                          show="A break is a warning, not a reversal"),
                     dict(say="That's why this strategy waits for one more piece of evidence: a retest of the "
                              "broken line that holds.", show="So we wait for a retest that holds"),
                 ]),
            dict(id="rules", chapter="The setup conditions", kind="flow", heading="The setup conditions",
                 nodes=[("Clear line", "3 touches, not steep"), ("Body close", "Beyond the line"),
                        ("Retest", "Back to the line"), ("Confirm", "Close away from it"),
                        ("Plan", "Stop, size, 2R")],
                 segs=[
                     dict(upto=0, say="Here are the conditions, in order. First, a clear trendline with at least "
                                      "three touches, drawn before the break. Very steep lines break too easily to "
                                      "mean much."),
                     dict(upto=1, say="Second, a candle body closes clearly beyond the line. Ideally it's a strong "
                                      "candle, bigger than the ones around it."),
                     dict(upto=2, say="Third, price comes back to the broken line. This is the retest. It can "
                                      "touch the line or dip slightly into it, but it shouldn't close back on the "
                                      "old side."),
                     dict(upto=3, say="Fourth, a confirmation candle closes away from the line, in the breakout "
                                      "direction. That close is the entry trigger."),
                     dict(upto=4, say="Fifth, the plan. The stop goes just beyond the retest swing, the size comes "
                                      "from the stop, and the first target is 2 R, twice the risk."),
                     dict(upto=4, note="Any step missing? No trade.",
                          say="If any step is missing, there's no trade. These are the same rules as the range "
                              "breakout and retest, just with a sloping line."),
                 ]),
            dict(id="steps", chapter="Long setup, step by step", kind="pattern", noise=0.015, path=_TL_PATH,
                 panel=["Three touches", "Body close above", "Retest", "Confirmation", "Follow-through"],
                 marks=[dict(_TL_LINE, phase=1)] + [dict(m, phase=1) for m in _TL_TOUCH] +
                       [dict(kind="arrow", at=23, where="high", text="CLOSE ABOVE", dx=-1, dy=0.30, color="up",
                             phase=2),
                        dict(kind="point", at=25, where="low", label="RETEST", phase=3),
                        dict(kind="arrow", at=26, where="high", text="CONFIRM", dx=5, dy=0.12, color="entry",
                             phase=4)],
                 segs=[
                     dict(upto=19, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. Price is falling, and the line "
                              "touches three lower highs. We drew it before the break."),
                     dict(upto=22, phase=1, step=0,
                          say="Price drops to a new low, then starts to climb back toward the line. Nothing to do "
                              "yet."),
                     dict(upto=24, phase=2, step=1,
                          say="Then a strong candle closes above the line. That's the breakout. Many traders "
                              "chase here. We wait."),
                     dict(upto=26, phase=3, step=2,
                          say="Price pulls back and its low touches the area of the broken line, but it doesn't "
                              "close back below it. That's the retest."),
                     dict(upto=27, phase=4, step=3,
                          say="The next candle closes higher, away from the line. That's the confirmation, and "
                              "the trigger for a long entry."),
                     dict(upto=36, phase=5, step=4,
                          say="In this example, buyers followed through. Notice the line's role changed: it was "
                              "falling resistance, and on the retest it acted as support."),
                 ]),
            dict(id="worked", chapter="Worked example: long", kind="pattern", fixed=True, noise=0.015,
                 path=_TL_PATH,
                 panel=["Retest low 49.50", "Buy 55", "Stop 49, risk 6", "Size: 40 shares", "Target 67 (2R)"],
                 marks=[dict(_TL_LINE, phase=1),
                        dict(kind="point", at=25, where="low", label="49.50", phase=1),
                        dict(kind="hline", y=0.55, x0=24, label="BUY 55", color="entry", phase=2),
                        dict(kind="hline", y=0.49, x0=24, label="STOP 49", color="stop", phase=3),
                        dict(kind="hline", y=0.67, x0=24, label="TARGET 67", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=26, phase=1, step=0,
                          say="Now let's add example numbers. These are made-up teaching numbers, not a real "
                              "trade. After the break, the retest low is 49.50."),
                     dict(upto=27, phase=2, step=1,
                          say="The confirmation candle closes at 55, and the trader buys at 55."),
                     dict(upto=27, phase=3, step=2,
                          say="The stop goes just below the retest low, at 49. The risk is 55 minus 49, which is "
                              "6 per share."),
                     dict(upto=27, phase=4, step=3,
                          say="The trader's rule is to risk 240 dollars on this trade. 240 divided by 6 is 40 "
                              "shares."),
                     dict(upto=27, phase=5, step=4,
                          say="A 2 R target is 2 times 6, which is 12 above the entry. 55 plus 12 is 67. If it's "
                              "reached, the trade makes about 480 dollars, before costs."),
                     dict(upto=36, phase=5, step=4,
                          say="In this example, price reached 67. If it had fallen to 49 instead, the loss would "
                              "have been about 240 dollars, as planned, plus costs and any slippage."),
                 ]),
            dict(id="short", chapter="The short version", kind="chart", setup="trendline", dir="bear",
                 panel=["Rising trendline", "Break below", "Retest", "Entry", "Stop + 2R target"], segs=[
                     dict(phase=1, say="The short version is the mirror image. Here, an illustrative uptrend, with a "
                                       "rising trendline under the higher lows."),
                     dict(phase=2, say="A strong candle closes below the line. Buyers are losing control of the "
                                       "slope."),
                     dict(phase=3, say="Price bounces back up to the broken line from below, and it holds as "
                                       "resistance."),
                     dict(phase=4, say="A confirmation candle closes lower, and the trader goes short."),
                     dict(phase=5, say="The stop goes just above the retest high, and the target is 2 R below the "
                                       "entry."),
                     dict(phase=6, say="In this example, price fell to the target. Same rules, just flipped "
                                       "upside down."),
                 ]),
            dict(id="channel_what", chapter="What is a channel break?", kind="cards",
                 heading="What is a channel breakout?", segs=[
                     dict(say="Now channels. You met them in the trendlines lesson: two parallel lines, with "
                              "price moving between them like a car in a lane.", show=None),
                     dict(say="A channel breakout is a body close outside either line. There are two very "
                              "different kinds.", show="A body close outside either line"),
                     dict(say="A break against the channel's slope, like price closing above a falling channel, "
                              "is a possible reversal. That's the trade we'll study.",
                          show="Against the slope = possible reversal"),
                     dict(say="A break with the slope, like price closing above a rising channel, means the trend "
                              "is speeding up. Those moves often fade back inside, so many traders don't chase "
                              "them.", show="With the slope = speeding up, often fades"),
                     dict(say="The channel gives you one extra tool: its width. Some traders use the width as a "
                              "rough guide for how far a breakout might travel. It's a guide, not a promise.",
                          show="Channel width = a rough guide"),
                 ]),
            dict(id="channel_chart", chapter="Channel breakout chart", kind="pattern", noise=0.015,
                 path=_CH_PATH,
                 panel=["Falling channel", "Lower touches", "Close above", "Retest holds", "Follow-through"],
                 marks=[dict(_CH_UP, phase=1), dict(_CH_LO, phase=2),
                        dict(kind="arrow", at=26, where="high", text="CLOSE ABOVE", dx=-6, dy=0.12, color="up",
                             phase=3),
                        dict(kind="point", at=29, where="low", label="RETEST", phase=4)],
                 segs=[
                     dict(upto=19, phase=1, step=0,
                          say="Here's an illustrative falling channel. The upper line runs over the lower highs."),
                     dict(upto=24, phase=2, step=1,
                          say="A parallel line runs under the lower lows. Price bounces between the two lines, "
                              "falling steadily."),
                     dict(upto=27, phase=3, step=2,
                          say="Then a strong candle closes above the upper line. Price has left the channel "
                              "against its slope."),
                     dict(upto=31, phase=4, step=3,
                          say="Price pulls back toward the old upper line and holds above it. Then a candle "
                              "closes higher. Same rules as before: retest, then confirmation."),
                     dict(upto=40, phase=5, step=4,
                          say="Here price rallied by more than the channel's width. On another day it might stall "
                              "much sooner. That's why the first target comes from your risk, not from hope."),
                 ]),
            dict(id="channel_worked", chapter="Worked example: short", kind="pattern", fixed=True, dir="bear",
                 noise=0.015, path=_CH_PATH,
                 panel=["Retest high 60", "Sell 54", "Stop 61, risk 7", "Size: 30 shares", "Target 40 (2R)"],
                 marks=[dict(_CH_UP, phase=1), dict(_CH_LO, phase=1),
                        dict(kind="point", at=29, where="low", label="60", phase=1),
                        dict(kind="hline", y=0.46, x0=28, label="SELL 54", color="entry", phase=2),
                        dict(kind="hline", y=0.39, x0=28, label="STOP 61", color="stop", phase=3),
                        dict(kind="hline", y=0.60, x0=28, label="TARGET 40", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=30, phase=1, step=0,
                          say="Now a short trade with example numbers. These are made-up teaching numbers. A rising "
                              "channel breaks to the downside, and the retest bounces up to 60."),
                     dict(upto=31, phase=2, step=1,
                          say="The confirmation candle closes at 54, and the trader sells short at 54."),
                     dict(upto=31, phase=3, step=2,
                          say="The stop goes just above the retest high, at 61. The risk is 61 minus 54, which is "
                              "7 per share."),
                     dict(upto=31, phase=4, step=3,
                          say="Risking 210 dollars, the size is 210 divided by 7, which is 30 shares."),
                     dict(upto=31, phase=5, step=4,
                          say="A 2 R target is 2 times 7, which is 14 below the entry. 54 minus 14 is 40."),
                     dict(upto=40, phase=5, step=4,
                          say="In this example, price fell to 40. A loss at 61 would have cost about 210 dollars, "
                              "plus costs. With a short, a fast spike up can also slip past the stop, so keep the "
                              "size modest."),
                 ]),
            dict(id="compare", chapter="Trendline vs channel", kind="compare",
                 heading="Trendline break vs channel break",
                 cols=["", "Trendline break", "Channel break"],
                 rows=[["Lines", "One sloping line", "Two parallel lines"],
                       ["Best signal", "Close beyond the line", "Close outside, against the slope"],
                       ["Entry", "Confirmation after the retest", "Confirmation after the retest"],
                       ["Stop", "Beyond the retest swing", "Beyond the retest swing"],
                       ["Target", "2R first", "2R first, width as a rough guide"]],
                 segs=[
                     dict(rows=0, say="Let's compare the two."),
                     dict(rows=1, say="A trendline break uses one sloping line. A channel break uses two parallel "
                                      "lines."),
                     dict(rows=2, say="The best signal for a trendline is a body close beyond it. For a channel, "
                                      "it's a close outside the channel, against its slope."),
                     dict(rows=3, say="The entry is the same for both: the confirmation candle after the retest "
                                      "holds."),
                     dict(rows=4, say="The stop is the same too: just beyond the retest swing, where the idea is "
                                      "clearly wrong."),
                     dict(rows=5, say="And the target. Both start with 2 R. The channel's width can add a rough "
                                      "second guide, but never a promise."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="chart", setup="trendline", dir="bull", fail=True,
                 panel=["Falling trendline", "Break", "Retest", "Entry", "Stop + 2R target"], segs=[
                     dict(phase=1, say="Now an honest example of a trendline breakout that fails. Illustrative "
                                       "only."),
                     dict(phase=2, say="Price breaks above the falling trendline with a strong close, just like "
                                       "the textbook."),
                     dict(phase=3, say="It comes back to retest the line, and the retest looks fine."),
                     dict(phase=4, say="A confirmation candle closes higher, so the trader buys, exactly by the "
                                       "rules."),
                     dict(phase=5, say="The stop goes below the retest, and the target at 2 R."),
                     dict(phase=6, say="But sellers return. Price falls back through the line and hits the stop. "
                                       "The trade loses 1 R."),
                     dict(phase=6, say="That's normal. No setup wins every time. With a 2 R target, you only need "
                                       "to be right about one time in three to break even, before costs. That's "
                                       "maths, not a promise."),
                 ]),
            dict(id="skip", chapter="When to skip it", kind="cards", heading="When to skip it", segs=[
                dict(say="Knowing when not to trade is part of the strategy. Here's when to skip.", show=None),
                dict(say="Skip lines with only two touches, or lines you had to redraw after the break to make "
                         "them fit.", show="✗  Only 2 touches, or a redrawn line"),
                dict(say="Skip very steep lines. They break all the time, often just before the trend continues.",
                     show="✗  Very steep lines"),
                dict(say="Skip breaks that run straight into a big level, like yesterday's high or a strong "
                         "resistance zone, with no room for 2 R.", show="✗  A big level blocks the 2R target"),
                dict(say="Skip it when the retest closes back on the old side of the line. The break has "
                         "already failed.", show="✗  The retest closes back inside"),
                dict(say="And be careful right before major news, when price can jump through any line and come "
                         "straight back.", show="✗  Big news due"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A trendline breakout checklist",
                 nodes=[("Drawn first?", "3 touches"), ("Body close?", "Not a wick"), ("Retest held?", "No close back"),
                        ("Room?", "2R before a level"), ("Size?", "From the stop")],
                 segs=[
                     dict(upto=0, say="Here's a checklist to use on every chart. First, was the line drawn before "
                                      "the break, with at least three touches?"),
                     dict(upto=1, say="Second, did a candle body close beyond the line, not just a wick?"),
                     dict(upto=2, say="Third, did the retest hold, with no close back on the old side?"),
                     dict(upto=3, say="Fourth, is there room for a 2 R target before the next big level?"),
                     dict(upto=4, say="And fifth, did you size the trade from the stop, so a loss costs only what "
                                      "your plan allows?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Five yeses, or no trade. Practise this on past charts and in a demo account before "
                              "you use real money."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price breaks above a falling trendline. What do you wait for?",
                          options=["A retest that holds", "Nothing, buy now", "A new low"], answer=0,
                          pattern=dict(path=_TL_PATH, noise=0.015, upto=24, phase=1, reveal_upto=27,
                                       reveal_phase=2,
                                       marks=[dict(_TL_LINE, phase=1),
                                              dict(kind="point", at=25, where="low", label="RETEST", phase=2)])),
                     dict(text="Price closes ABOVE a rising channel. What does that usually mean?",
                          options=["A reversal down", "The trend is speeding up", "Nothing at all"], answer=1,
                          tag="CHANNEL BREAK"),
                     dict(text="Buy 55, stop 49. Where is a 2R target?",
                          options=["61", "67", "73"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price breaks above a falling trendline. What do you wait "
                             "for? A, a retest that holds. B, nothing, you buy now. Or C, a new low.",
                          "The answer is A, a retest that holds.",
                          "The retest, followed by a confirmation close, filters out many false breaks, and it "
                          "gives a clear place for the stop.") +
                       _q(1, "Question two. Price closes above a rising channel. What does that usually mean? A, a "
                             "reversal down. B, the trend is speeding up. Or C, nothing at all.",
                          "The answer is B, the trend is speeding up.",
                          "A break with the channel's slope is acceleration, not reversal. Those moves often fade, "
                          "so many traders don't chase them.") +
                       _q(2, "Question three. These are example numbers. You buy at 55 with a stop at 49. Where is a "
                             "2 R target? A, 61. B, 67. Or C, 73.",
                          "The answer is B, 67.",
                          "The risk is 6. Two times 6 is 12, and 55 plus 12 is 67.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A trendline breakout is a body close beyond a line you drew before the break.",
                     show="Body close beyond a line drawn first"),
                dict(say="A break is only a warning. Wait for the retest to hold, then a confirmation close.",
                     show="Break, retest, confirmation"),
                dict(say="The stop goes beyond the retest swing, the size comes from the stop, and the first "
                         "target is 2 R.", show="Stop beyond the retest. Target 2R."),
                dict(say="Channel breaks against the slope can signal a reversal. Breaks with the slope often "
                         "fade.", show="Against the slope: reversal. With it: careful."),
                dict(say="Breakouts fail too. Skip steep lines, crowded levels and big news, and keep losses "
                         "small.", show="Skip bad charts. Keep losses small."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll trade the opposite idea: support bounces and "
                         "resistance rejections, where the level holds instead of breaking.",
                     show="Next: Support Bounce and Resistance Rejection"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding ten trendline breaks "
                         "on past charts, and noting which retests held.", show="Practice: 10 trendline breaks"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-30  (topics 308, 309)
    "b30_support_bounce_resistance_rejection": dict(
        code="B-30", track="B", topics=[308, 309], playlist=PRICE_ACTION,
        title="Support Bounce and Resistance Rejection",
        titles=["Support Bounce and Resistance Rejection Strategy Explained for Beginners",
                "How to Trade a Bounce off Support: Entry, Stop, 2R Target and Room to Run",
                "Resistance Rejection Trading: Rules, Worked Examples and a Failed Bounce"],
        thumb=("SUPPORT", "BOUNCE &", "REJECTION"), thumb_tag="FULL LESSON",
        thumb_setup="sr_bounce", panel_tag="PRICE ACTION\nlesson 30",
        level="Price Action Masterclass - lesson 30", seo_setup="sr_bounce",
        extra_tags=["support bounce", "resistance rejection", "support and resistance strategy",
                    "rejection candle", "bounce trading", "how to trade support", "pin bar at support",
                    "price action for beginners"],
        hashtags=["#supportandresistance", "#priceaction", "#bouncetrade", "#tradingforbeginners"],
        summary=("Lesson 30 of the Price Action Masterclass. Learn a complete strategy for trading a bounce off "
                 "support and a rejection from resistance: how to pick the level, what a real rejection candle "
                 "looks like, where to enter, where the stop goes, how to check there is room for a 2R target, "
                 "with example numbers for a long and a short. Includes a failed bounce, when to skip, a "
                 "checklist and a quiz."),
        objectives=["What a bounce and a rejection are",
                    "The setup conditions, in order",
                    "Strong vs weak rejection candles",
                    "A worked long and a worked short",
                    "Checking room for a 2R target",
                    "A failed bounce, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="THE FLOOR HOLDS AGAIN", noise=0.015,
                 path=_SR_PATH,
                 marks=[dict(_SR_SUP, phase=2)],
                 segs=[
                     dict(upto=16, phase=1,
                          say="Price falls, stops, and turns up. Later it falls again, and stops at almost the same "
                              "price."),
                     dict(upto=24, phase=2,
                          say="Now it's heading there a third time. Will the floor hold, or will it break? Traders "
                              "who trade bounces have a plan for both answers."),
                     dict(upto=36, phase=2,
                          say="In this lesson you'll learn a complete strategy for support bounces and resistance "
                              "rejections: the rules, the entry, the stop, the target, and what to do when the "
                              "level fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a bounce and a rejection are, and how they differ from breakouts.",
                     show="Bounces, rejections, and breakouts"),
                dict(say="Then the setup conditions, in order, and what a strong rejection candle looks like.",
                     show="The conditions and the rejection candle"),
                dict(say="Next, a worked long trade at support and a worked short trade at resistance, with "
                         "example numbers.", show="A worked long and a worked short"),
                dict(say="Then the step most beginners skip: checking there's room for the target.",
                     show="Room for the target"),
                dict(say="And finally, a bounce that fails, when to skip, a checklist, and a quiz.",
                     show="A failed bounce, a checklist, and a quiz"),
            ]),
            dict(id="what", chapter="Bounce or rejection?", kind="cards", heading="Bounce or rejection?", segs=[
                dict(say="Let's define the two trades.", show=None),
                dict(say="A support bounce is a long trade. Price falls to a floor where buyers stepped in "
                         "before, buyers step in again, and you buy as price turns up.",
                     show="SUPPORT BOUNCE: buy as the floor holds"),
                dict(say="A resistance rejection is a short trade. Price rises to a ceiling where sellers "
                         "stepped in before, they push it back down, and you sell as price turns down.",
                     show="RESISTANCE REJECTION: sell as the ceiling holds"),
                dict(say="It's the opposite bet to a breakout. A breakout trader bets the level will give way. "
                         "A bounce trader bets it will hold.", show="The opposite bet to a breakout"),
                dict(say="Neither is right every time. That's why both need a stop just beyond the level, where "
                         "the bet is clearly wrong.", show="Both need a stop beyond the level"),
                dict(say="We covered how to draw levels in the support and resistance lesson. Today is about "
                         "trading them, step by step.", show="Drawing levels: see lesson 1"),
            ]),
            dict(id="rules", chapter="The setup conditions", kind="flow", heading="The setup conditions",
                 nodes=[("Level", "Drawn in advance"), ("Arrive", "Price reaches it"),
                        ("Reject", "Wick in, close out"), ("Confirm", "Close away from it"),
                        ("Plan", "Stop, room, 2R")],
                 segs=[
                     dict(upto=0, say="Here are the conditions, in order. First, a clear level drawn before price "
                                      "gets there, with at least two clean touches. Higher timeframe levels "
                                      "usually matter more."),
                     dict(upto=1, say="Second, price arrives at the level. Arriving is not a signal. Many traders "
                                      "lose money buying the first touch with no sign that buyers are there."),
                     dict(upto=2, say="Third, a rejection. A candle pokes into the level, but closes back away from "
                                      "it, leaving a wick. Someone defended the level."),
                     dict(upto=3, say="Fourth, a confirmation candle closes further away from the level, in your "
                                      "direction. That close is the entry trigger in this lesson."),
                     dict(upto=4, say="Fifth, the plan. The stop goes just beyond the rejection wick. Then you check "
                                      "that a 2 R target fits before the next level."),
                     dict(upto=4, note="No rejection, no room? No trade.",
                          say="If there's no rejection, or no room for the target, there's no trade."),
                 ]),
            dict(id="candle", chapter="Strong vs weak rejection", kind="anatomy",
                 heading="Strong vs weak rejection",
                 candles=[dict(o=0.50, h=0.62, l=0.15, c=0.60, name="STRONG"),
                          dict(o=0.60, h=0.64, l=0.15, c=0.19, name="WEAK")],
                 segs=[
                     dict(upto=2, tags=[], say="What does a rejection look like? Here are two candles. Both fell to "
                                               "the same support level, at the very bottom of their wicks."),
                     dict(upto=2, tags=["lower wick"],
                          say="The first has a long lower wick. Sellers pushed price deep into the level, and buyers "
                              "pushed it all the way back up."),
                     dict(upto=2, tags=["lower wick", "close"],
                          say="And it closes near its high. That's a strong rejection. Buyers won the fight inside "
                              "this candle."),
                     dict(upto=2, tags=["1:close"],
                          say="The second candle also touched the level, but it closes near its low. Buyers barely "
                              "showed up. That's not a rejection. It's a warning."),
                     dict(upto=2, tags=["lower wick", "1:close"],
                          say="The rule of thumb: a long wick into the level, and a close well away from it. For "
                              "resistance, flip it: a long upper wick and a close near the low."),
                 ]),
            dict(id="support_chart", chapter="Support bounce chart", kind="pattern", noise=0.015,
                 path=_SR_PATH,
                 panel=["Support level", "Third visit", "Rejection", "Confirmation", "Follow-through"],
                 marks=[dict(_SR_SUP, phase=1), dict(_SR_RES, phase=1),
                        dict(kind="point", at=24, where="low", label="WICK IN", phase=3),
                        dict(kind="arrow", at=25, where="high", text="CONFIRM", dx=-5, dy=0.16, color="entry",
                             phase=4)],
                 segs=[
                     dict(upto=21, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. Support was drawn after two clean "
                              "touches. Resistance sits higher up, where the rallies stopped."),
                     dict(upto=24, phase=2, step=1,
                          say="Price falls back toward support for the third time. No trade yet. We need to see "
                              "what buyers do."),
                     dict(upto=25, phase=3, step=2,
                          say="This candle's wick dips just below the line, into the zone, and it closes back "
                              "above. It isn't a textbook candle, but buyers did defend the level. Real charts "
                              "are rarely perfect."),
                     dict(upto=26, phase=4, step=3,
                          say="The next candle closes clearly higher. That's the confirmation, and the trigger to "
                              "buy."),
                     dict(upto=36, phase=5, step=4,
                          say="In this example, price rallied back toward resistance. The floor held a third "
                              "time. Next, let's put numbers on it."),
                 ]),
            dict(id="worked_long", chapter="Worked example: long", kind="pattern", fixed=True, noise=0.015,
                 path=_SR_PATH,
                 panel=["Wick low 39.50", "Buy 45", "Stop 39, risk 6", "Size: 30 shares", "Target 57 (2R)"],
                 marks=[dict(_SR_SUP, phase=1),
                        dict(kind="point", at=24, where="low", label="39.50", phase=1),
                        dict(kind="hline", y=0.45, x0=23, label="BUY 45", color="entry", phase=2),
                        dict(kind="hline", y=0.39, x0=23, label="STOP 39", color="stop", phase=3),
                        dict(kind="hline", y=0.57, x0=23, label="TARGET 57", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=25, phase=1, step=0,
                          say="These are made-up teaching numbers, not a real trade. Support is at 40. The "
                              "rejection candle's wick reaches 39.50, and it closes back above 40."),
                     dict(upto=26, phase=2, step=1,
                          say="The confirmation candle closes at 45, and the trader buys at 45."),
                     dict(upto=26, phase=3, step=2,
                          say="The stop goes just below the wick, at 39. The risk is 45 minus 39, which is 6 per "
                              "share."),
                     dict(upto=26, phase=4, step=3,
                          say="The trader risks 180 dollars on this trade. 180 divided by 6 is 30 shares."),
                     dict(upto=26, phase=5, step=4,
                          say="A 2 R target is 2 times 6, which is 12 above the entry. 45 plus 12 is 57. "
                              "Resistance is near 63, so there's room."),
                     dict(upto=36, phase=5, step=4,
                          say="In this example, price reached 57, a gain of about 360 dollars before costs. A loss "
                              "at 39 would have cost about 180 dollars, plus costs."),
                 ]),
            dict(id="res_chart", chapter="Resistance rejection", kind="pattern", dir="bear", noise=0.015,
                 path=_SR_PATH,
                 panel=["Resistance level", "Third visit", "Rejection", "Confirmation", "Follow-through"],
                 marks=[dict(_SR_SUP_BEAR, phase=1), dict(_SR_RES_BEAR, phase=1),
                        dict(kind="point", at=24, where="low", label="WICK IN", phase=3),
                        dict(kind="arrow", at=25, where="high", text="CONFIRM", dx=-5, dy=0.16, color="entry",
                             phase=4)],
                 segs=[
                     dict(upto=21, phase=1, step=0,
                          say="The resistance rejection is the mirror image. Here, an illustrative example: two "
                              "rallies stopped at the same ceiling."),
                     dict(upto=24, phase=2, step=1,
                          say="Price climbs back to resistance a third time. Again, arriving is not a signal."),
                     dict(upto=25, phase=3, step=2,
                          say="This candle's wick pokes just above the line, and it closes back below. Sellers "
                              "defended the ceiling."),
                     dict(upto=26, phase=4, step=3,
                          say="The next candle closes clearly lower. That's the confirmation, and the trigger to "
                              "sell short."),
                     dict(upto=36, phase=5, step=4,
                          say="Here price fell back toward support. The ceiling held a third time."),
                 ]),
            dict(id="worked_short", chapter="Worked example: short", kind="pattern", fixed=True, dir="bear",
                 noise=0.015, path=_SR_PATH,
                 panel=["Wick high 60.50", "Sell 55", "Stop 61, risk 6", "Size: 40 shares", "Target 43 (2R)"],
                 marks=[dict(_SR_SUP_BEAR, phase=1),
                        dict(kind="point", at=24, where="low", label="60.50", phase=1),
                        dict(kind="hline", y=0.45, x0=23, label="SELL 55", color="entry", phase=2),
                        dict(kind="hline", y=0.39, x0=23, label="STOP 61", color="stop", phase=3),
                        dict(kind="hline", y=0.57, x0=23, label="TARGET 43", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=25, phase=1, step=0,
                          say="Now the short, with new example numbers. Resistance is at 60. The rejection "
                              "candle's wick reaches 60.50, and it closes back below 60."),
                     dict(upto=26, phase=2, step=1,
                          say="The confirmation candle closes at 55, and the trader sells short at 55."),
                     dict(upto=26, phase=3, step=2,
                          say="The stop goes just above the wick, at 61. The risk is 61 minus 55, which is 6 per "
                              "share."),
                     dict(upto=26, phase=4, step=3,
                          say="This time the trader risks 240 dollars. 240 divided by 6 is 40 shares."),
                     dict(upto=26, phase=5, step=4,
                          say="A 2 R target is 12 below the entry. 55 minus 12 is 43. Support is near 37, so "
                              "there's room."),
                     dict(upto=36, phase=5, step=4,
                          say="In this example, price fell to 43. Same rules as the long, just flipped. Different "
                              "risk in dollars, so a different size."),
                 ]),
            dict(id="entries", chapter="Three ways to enter", kind="compare", heading="Three ways to enter",
                 cols=["", "Limit at the level", "Rejection close", "Confirmation close"],
                 rows=[["Trigger", "Order waits at the level", "The wick candle closes", "Next candle closes away"],
                       ["Price", "Best price", "Middle", "Worst price"],
                       ["Evidence", "None yet", "Some", "The most"],
                       ["Main risk", "Catching a falling level", "A weak follow-up", "A wider stop, less room"]],
                 segs=[
                     dict(rows=0, say="There are three common ways to enter a bounce. This lesson uses the third, "
                                      "but you should know all of them."),
                     dict(rows=1, say="You can leave a limit order waiting at the level, enter when the rejection "
                                      "candle closes, or wait for the next candle to confirm."),
                     dict(rows=2, say="The limit order gets the best price. The confirmation close gets the worst."),
                     dict(rows=3, say="But the limit order has no evidence at all. You're buying before anyone has "
                                      "defended the level. Confirmation has the most evidence."),
                     dict(rows=4, say="Each has a main risk. The limit order can catch a level that's breaking. "
                                      "Confirmation means a wider stop and less room to the target. Pick one, and "
                                      "test it on past charts."),
                 ]),
            dict(id="room", chapter="Room for the target", kind="cards", fixed=True,
                 heading="Room for the target", segs=[
                     dict(say="Here's the step most beginners skip. Before you enter, check there's room for the "
                              "target.", show=None),
                     dict(say="In our long example, the entry was 45, the stop 39, and the 2 R target 57. "
                              "Resistance was near 63. The target fit inside the range.",
                          show="Buy 45, target 57, resistance 63: room"),
                     dict(say="Now imagine resistance was at 50 instead. The target at 57 sits beyond a level "
                              "where sellers have stepped in before.", show="Resistance at 50? Target 57 is blocked"),
                     dict(say="From 45 to 50 is only 5, less than 1 R. You'd be risking 6 to make maybe 5. That's "
                              "usually a skip.", show="Risk 6 to make 5? Usually skip"),
                     dict(say="Small ranges are where this goes wrong most often. The wider the range compared with "
                              "your stop, the more room each bounce has.",
                          show="Narrow range + wide stop = no room"),
                 ]),
            dict(id="failed", chapter="When the level breaks", kind="pattern", noise=0.015, path=_SR_FAIL,
                 marks=[dict(_SR_SUP, phase=1),
                        dict(kind="hline", y=0.39, x0=23, x1=37, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=29, where="low", text="CLOSE BELOW", dx=-6, dy=0.14, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=26, phase=1, label="A THIRD BOUNCE?",
                          say="Now an honest example of a bounce that fails. Illustrative only. The third visit, a "
                              "wick into support, and a confirmation close. The trader buys."),
                     dict(upto=28, phase=2, label="WEAK FOLLOW-THROUGH",
                          say="The stop sits just below the wick. But the rally is weak. Small candles, and price "
                              "drifts back down."),
                     dict(upto=30, phase=3, label="STOPPED OUT",
                          say="Then a candle closes below support and hits the stop. The trade loses 1 R."),
                     dict(upto=37, phase=3, label="SUPPORT BROKEN",
                          say="Support has broken, and price keeps falling. The loss was planned and small. Every "
                              "level breaks eventually, and the stop is what protects you when it does."),
                     dict(upto=37, phase=3, label="SUPPORT BROKEN",
                          say="Notice something: a broken support often becomes resistance later. That's the "
                              "breakout trader's setup, which you learned in earlier lessons."),
                 ]),
            dict(id="skip", chapter="When to skip it", kind="cards", heading="When to skip it", segs=[
                dict(say="Here's when experienced traders often skip a bounce.", show=None),
                dict(say="Skip it when the bigger trend is strongly against you, like buying support in a steep "
                         "downtrend. Levels break more often against the trend.",
                     show="✗  A strong trend against the trade"),
                dict(say="Be careful when a level has been hit again and again in a short time. Each visit can use "
                         "up some of the waiting orders.", show="✗  A level hit many times in a row"),
                dict(say="Skip it when there's no clear rejection, just price sitting on the level.",
                     show="✗  No rejection, just sitting there"),
                dict(say="Skip it when the next level is closer than your 2 R target.",
                     show="✗  No room for the target"),
                dict(say="And skip it in choppy, overlapping candles, where every level gets pierced in both "
                         "directions.", show="✗  Choppy, overlapping candles"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A bounce and rejection checklist",
                 nodes=[("Level?", "Drawn first, 2+ touches"), ("Trend?", "Not strongly against"),
                        ("Rejection?", "Wick in, close out"), ("Room?", "2R before next level"),
                        ("Size?", "From the stop")],
                 segs=[
                     dict(upto=0, say="Here's a checklist for every bounce. First, was the level drawn in advance, "
                                      "with at least two clean touches?"),
                     dict(upto=1, say="Second, is the bigger trend not strongly against the trade?"),
                     dict(upto=2, say="Third, did a candle reject the level, with a wick in and a close out, and did "
                                      "a confirmation candle follow?"),
                     dict(upto=3, say="Fourth, is there room for a 2 R target before the next level?"),
                     dict(upto=4, say="And fifth, is the size calculated from the stop, so a loss stays small?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Five yeses, or no trade. Test it on past charts, then in a demo account, before you "
                              "risk real money. This is education, not financial advice."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price has just reached support. Is that an entry signal?",
                          options=["Yes, buy now", "No, wait for a rejection", "Yes, sell now"], answer=1,
                          pattern=dict(path=_SR_PATH, noise=0.015, upto=24, phase=1, reveal_upto=26,
                                       reveal_phase=2,
                                       marks=[dict(_SR_SUP, phase=1),
                                              dict(kind="point", at=24, where="low", label="WICK IN",
                                                   phase=2)])),
                     dict(text="Which candle is the stronger rejection at support?",
                          options=["Long lower wick, close near the high", "Close near the low",
                                   "A tiny candle"], answer=0, tag="STRONG OR WEAK?"),
                     dict(text="Buy 45, stop 39, resistance at 50. What should you do?",
                          options=["Take it, 2R is 57", "Skip it, no room for 2R", "Move the stop to 44"],
                          answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price has just reached support. Is that an entry signal? "
                             "A, yes, buy now. B, no, wait for a rejection. Or C, yes, sell now.",
                          "The answer is B. Wait for a rejection.",
                          "Arriving at a level tells you nothing yet. A wick into the level and a close away from "
                          "it shows someone is defending it.") +
                       _q(1, "Question two. Which candle is the stronger rejection at support? A, a long lower wick "
                             "and a close near the high. B, a close near the low. Or C, a tiny candle.",
                          "The answer is A.",
                          "The long lower wick shows sellers were pushed back, and the close near the high shows "
                          "buyers won the candle.") +
                       _q(2, "Question three. These are example numbers. You'd buy at 45 with a stop at 39, but "
                             "resistance is at 50. What should you do? A, take it, because 2 R is 57. B, skip it, "
                             "because there's no room for 2 R. Or C, move the stop to 44.",
                          "The answer is B. Skip it.",
                          "The target at 57 sits beyond resistance at 50. Squeezing the stop to fit is how a normal "
                          "wick stops you out.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A support bounce buys as the floor holds. A resistance rejection sells as the ceiling "
                         "holds.", show="Bounce = long. Rejection = short."),
                dict(say="Draw the level first. Arriving is not a signal. Wait for a wick in and a close out.",
                     show="Level first. Then a rejection."),
                dict(say="Enter on the confirmation close, with the stop just beyond the wick.",
                     show="Confirmation close. Stop beyond the wick."),
                dict(say="Check there's room for 2 R before the next level, and size from the stop.",
                     show="Room for 2R. Size from the stop."),
                dict(say="Levels break eventually. Skip strong opposing trends, chop and crowded ranges.",
                     show="Levels break. Skip bad conditions."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll trade what happens when a breakout fails: failed "
                         "breakout reversals.", show="Next: Failed Breakout Reversals"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding ten bounces on past "
                         "charts, and checking the room for 2 R on each one.", show="Practice: 10 bounces, check room"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-31  (topics 310, 327)
    "b31_failed_breakout_reversals": dict(
        code="B-31", track="B", topics=[310, 327], playlist=PRICE_ACTION,
        title="Failed Breakout Reversals",
        titles=["Failed Breakout Reversal Strategy Explained for Beginners",
                "How to Spot a Breakout Failure and Trade the Reversal (Entry, Stop, 2R)",
                "Failed Breakouts: Exit Fast as a Breakout Trader, or Trade the Trap"],
        thumb=("FAILED", "BREAKOUT", "REVERSALS"), thumb_tag="FULL LESSON",
        thumb_setup="fakeout", panel_tag="PRICE ACTION\nlesson 31",
        level="Price Action Masterclass - lesson 31", seo_setup="fakeout",
        extra_tags=["failed breakout", "failed breakout reversal", "breakout failure", "fakeout trading",
                    "false breakout", "bull trap", "bear trap", "price action for beginners"],
        hashtags=["#fakeout", "#failedbreakout", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 31 of the Price Action Masterclass. Learn how to recognise a breakout failure, how a "
                 "breakout trader can exit early, and a complete strategy for trading the reversal: the close "
                 "back inside, the entry, the stop beyond the failed extreme and a 2R target, with example "
                 "numbers. Includes a reversal that fails too, when to skip, a checklist and a quiz."),
        objectives=["What a failed breakout is, and who gets trapped",
                    "Early signs that a breakout is failing",
                    "How a breakout trader can exit early",
                    "The reversal setup, step by step",
                    "A worked short with example numbers",
                    "A reversal that fails, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="THE BREAKOUT THAT FAILS", noise=0.015,
                 path=_FB_PATH,
                 marks=[dict(_FB_ZONE, phase=1)],
                 segs=[
                     dict(upto=21, phase=1,
                          say="Price breaks out above a range with a strong close. Breakout buyers jump in, "
                              "expecting a big move."),
                     dict(upto=23, phase=1,
                          say="Then, one candle later, it's back inside the range. The buyers who chased are now "
                              "losing, and many of them will have to sell."),
                     dict(upto=34, phase=1,
                          say="In this lesson you'll learn how to spot a breakout failure early, how to protect "
                              "yourself if you're the one trapped, and a complete strategy for trading the "
                              "reversal."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a failed breakout is, and why it can reverse so quickly.",
                     show="What a failed breakout is"),
                dict(say="Then the early warning signs, and how a breakout trader can get out with a small loss.",
                     show="Warning signs, and exiting early"),
                dict(say="Next, the reversal setup, step by step, and a worked short trade with example numbers.",
                     show="The reversal setup, with numbers"),
                dict(say="Then the choice of target, and a reversal trade that fails too.",
                     show="Targets, and a failed reversal"),
                dict(say="And finally, when to skip, a checklist, and a quiz.", show="When to skip, and a quiz"),
            ]),
            dict(id="what", chapter="What is a failed breakout?", kind="cards",
                 heading="What is a failed breakout?", segs=[
                     dict(say="Let's define it.", show=None),
                     dict(say="A failed breakout is a close beyond a level that can't hold. Price closes back on "
                              "the old side of the level soon after, usually within a few candles.",
                          show="A close beyond, then a close back inside"),
                     dict(say="You'll also hear fakeout, false breakout, bull trap or bear trap. They describe the "
                              "same idea. We met it in the traps lesson earlier in this series.",
                          show="Fakeout, false breakout, trap"),
                     dict(say="Who gets trapped? The traders who bought the breakout. Their stops usually sit "
                              "back inside the range, or below it.", show="Breakout buyers get trapped"),
                     dict(say="When price moves against them, those stops turn into sell orders. That extra "
                              "selling is one reason failed breakouts can reverse fast.",
                          show="Their stops add fuel to the reversal"),
                     dict(say="So there are two lessons in one. If you're the breakout trader, get out quickly. If "
                              "you're watching, there may be a trade in the other direction.",
                          show="Exit fast, or trade the other side"),
                 ]),
            dict(id="signs", chapter="Signs a break is failing", kind="cards",
                 heading="Signs a breakout is failing", segs=[
                     dict(say="A breakout doesn't fail out of nowhere. There are often warning signs.", show=None),
                     dict(say="No follow-through. The breakout candle is not followed by more candles in the same "
                              "direction. Price just stalls above the level.", show="No follow-through after the break"),
                     dict(say="Long wicks beyond the level. Price pushes out, but gets pulled back before the "
                              "candle closes.", show="Long wicks pointing beyond the level"),
                     dict(say="Volume that fades. If your chart shows volume, a break on shrinking volume tends to "
                              "be less convincing. Tends to, not always.", show="Volume fading after the break"),
                     dict(say="A break straight into a bigger level, like a daily resistance zone just above the "
                              "range.", show="A bigger level right overhead"),
                     dict(say="And the clearest sign of all: a candle body closes back inside the range. At that "
                              "point the breakout idea is broken.", show="A body close back inside = failure"),
                 ]),
            dict(id="where", chapter="Where failures cluster", kind="cards", heading="Where failures cluster",
                 segs=[
                     dict(say="Failed breakouts can happen anywhere, but traders notice them more often in some "
                              "places than others.", show=None),
                     dict(say="Against the bigger trend. A break above a range inside a daily downtrend has the "
                              "bigger sellers against it.", show="Breaks against the higher timeframe trend"),
                     dict(say="At obvious levels that everyone watches, like yesterday's high or low, where a lot "
                              "of stop orders sit just beyond the line.", show="Obvious levels with stops beyond them"),
                     dict(say="In quiet, low-volume periods, when there aren't enough buyers or sellers to keep a "
                              "move going.", show="Quiet, low-volume periods"),
                     dict(say="Around big news, when price can spike through a level in seconds and snap straight "
                              "back.", show="Spikes around big news"),
                     dict(say="And after a long, tired trend, when the last buyers or sellers have already joined. "
                              "These are tendencies to watch for, not rules that always work.",
                          show="At the end of a long, tired trend"),
                 ]),
            dict(id="exit", chapter="If you're trapped", kind="cards", heading="If you're the one trapped",
                 segs=[
                     dict(say="What if you bought the breakout, and it starts to fail? Here's how many breakout "
                              "traders protect themselves.", show=None),
                     dict(say="Decide your failure rule before you enter. For example: if a candle closes back "
                              "inside the range, I exit, even if my stop hasn't been hit.",
                          show="Write the failure rule BEFORE entry"),
                     dict(say="That early exit is often smaller than a full stop loss. You give up the trade before "
                              "it costs the whole 1 R.", show="An early exit can be smaller than 1R"),
                     dict(say="Never move the stop further away to give it more room. That turns a small, planned "
                              "loss into a big one.", show="Never move the stop further away"),
                     dict(say="Don't flip straight to the other side out of frustration. If you want to trade the "
                              "reversal, it needs its own setup and its own plan.",
                          show="Don't flip sides out of frustration"),
                     dict(say="And write it in your journal. If many of your breakouts fail, the problem may be "
                              "the conditions you trade in, not bad luck.", show="Journal it. Look for patterns."),
                 ]),
            dict(id="rules", chapter="The reversal setup", kind="flow", heading="The reversal setup",
                 nodes=[("Clear range", "Drawn in advance"), ("Break", "Close beyond"),
                        ("Fail", "Body close back in"), ("Enter", "On that close"),
                        ("Plan", "Stop past extreme")],
                 segs=[
                     dict(upto=0, say="Here's the reversal setup, in order. First, a clear range or level, drawn "
                                      "before the breakout, with at least two touches on each side."),
                     dict(upto=1, say="Second, a breakout: a candle closes beyond the level. On its own, that's "
                                      "not our trade."),
                     dict(upto=2, say="Third, the failure. Within a few candles, a candle body closes back inside "
                                      "the range. A wick back inside is not enough."),
                     dict(upto=3, say="Fourth, the entry. In this lesson, we enter on the close of that candle, in "
                                      "the opposite direction to the breakout."),
                     dict(upto=4, say="Fifth, the plan. The stop goes just beyond the failed breakout's extreme, "
                                      "the highest point it reached. The first target is 2 R, if the range gives "
                                      "room for it."),
                     dict(upto=4, note="No close back inside? No trade.",
                          say="If price never closes back inside, there's no trade. Guessing that a breakout will "
                              "fail, before it does, is just fighting the market."),
                 ]),
            dict(id="chart", chapter="The short, step by step", kind="pattern", noise=0.015, path=_FB_PATH,
                 panel=["Clear range", "Close above", "Fails to follow", "Close back inside", "Reversal"],
                 marks=[dict(_FB_ZONE, phase=1),
                        dict(kind="arrow", at=20, where="high", text="CLOSE ABOVE", dx=-7, dy=0.05, color="up",
                             phase=2),
                        dict(kind="point", at=21, where="high", label="FAILED HIGH", phase=3),
                        dict(kind="arrow", at=22, where="high", text="BACK INSIDE", dx=6, dy=0.08, color="down",
                             phase=4)],
                 segs=[
                     dict(upto=19, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. A clear range, with two touches "
                              "on the high and two on the low."),
                     dict(upto=21, phase=2, step=1,
                          say="Price rallies, and a candle closes above the range high. Breakout buyers are in."),
                     dict(upto=22, phase=3, step=2,
                          say="The next candle pushes a little higher, then gets pulled back. That's the failed "
                              "high. No follow-through."),
                     dict(upto=23, phase=4, step=3,
                          say="Then a candle body closes back inside the range. The breakout has failed, and that "
                              "close is the short entry trigger."),
                     dict(upto=34, phase=5, step=4,
                          say="In this example, price fell back across the range. The trapped buyers' stops added "
                              "to the selling."),
                 ]),
            dict(id="worked", chapter="Worked example: short", kind="pattern", fixed=True, noise=0.015,
                 path=_FB_PATH,
                 panel=["Range 34 to 60", "Failed high 66", "Sell 57", "Stop 67, risk 10", "Target 37 (2R)"],
                 marks=[dict(_FB_ZONE, phase=1),
                        dict(kind="point", at=21, where="high", label="66", phase=2),
                        dict(kind="hline", y=0.57, x0=21, label="SELL 57", color="entry", phase=3),
                        dict(kind="hline", y=0.67, x0=21, label="STOP 67", color="stop", phase=4),
                        dict(kind="hline", y=0.37, x0=21, label="TARGET 37", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=19, phase=1, step=0,
                          say="Now with example numbers. These are made-up teaching numbers, not a real trade. The "
                              "range runs from 34 up to 60."),
                     dict(upto=22, phase=2, step=1,
                          say="A candle closes above 60, at 63. The next one reaches 66, but can't hold. 66 is the "
                              "failed high."),
                     dict(upto=23, phase=3, step=2,
                          say="Then a candle closes back inside, at 57. The trader sells short at 57."),
                     dict(upto=23, phase=4, step=3,
                          say="The stop goes just above the failed high, at 67. The risk is 67 minus 57, which is "
                              "10 per share. Risking 250 dollars, that's 25 shares."),
                     dict(upto=23, phase=5, step=4,
                          say="A 2 R target is 2 times 10, which is 20 below the entry. 57 minus 20 is 37. The "
                              "range low is 34, so the target fits inside the range."),
                     dict(upto=34, phase=5, step=4,
                          say="In this example, price reached 37, a gain of about 500 dollars before costs. A stop "
                              "at 67 would have cost about 250 dollars, plus costs."),
                 ]),
            dict(id="long", chapter="The long version", kind="chart", setup="fakeout", dir="bull",
                 panel=["Range", "Close below", "Trapped sellers", "Entry", "Stop + target"], segs=[
                     dict(phase=1, say="The long version is the mirror image: a failed breakdown. Here's an "
                                       "illustrative range."),
                     dict(phase=2, say="A candle closes below the range low. Breakdown sellers jump in."),
                     dict(phase=3, say="But price can't stay down there. The sellers who chased the break are now "
                                       "trapped."),
                     dict(phase=4, say="A candle closes back inside the range, and that's the long entry."),
                     dict(phase=5, say="The stop goes below the failed low. In this version, the target is the far "
                                       "side of the range, the range high."),
                     dict(phase=6, say="Price rallied back across the range. Same idea, flipped: a failed break of "
                                       "the low can become fuel for a move up."),
                 ]),
            dict(id="targets", chapter="Choosing the target", kind="compare", fixed=True, heading="Choosing the target",
                 cols=["", "2R", "Middle of range", "Far side of range"],
                 rows=[["Based on", "Your risk", "Range halfway point", "The opposite edge"],
                       ["Distance", "Fixed by the stop", "Usually short", "Usually longest"],
                       ["Reached", "Often enough to test", "Most often", "Least often"],
                       ["Watch for", "Is there room?", "May be under 1R", "Price can stall halfway"]],
                 segs=[
                     dict(rows=0, say="Where should the target go? Traders commonly use one of three. These are "
                                      "tendencies, not rules."),
                     dict(rows=1, say="A 2 R target is based on your risk. The middle of the range is the halfway "
                                      "point. The far side is the opposite edge."),
                     dict(rows=2, say="2 R is fixed by your stop. The middle is usually a short move. The far side "
                                      "is usually the longest."),
                     dict(rows=3, say="Closer targets get reached more often, and further ones less often. That's "
                                      "the trade-off in every strategy."),
                     dict(rows=4, say="And each has a catch. 2 R needs room inside the range. The middle can be "
                                      "less than 1 R away. The far side can stall halfway. This lesson uses 2 R, "
                                      "and checks the room first."),
                 ]),
            dict(id="failed", chapter="When the reversal fails", kind="pattern", noise=0.015, path=_FB_FAIL,
                 marks=[dict(_FB_ZONE, phase=1),
                        dict(kind="hline", y=0.67, x0=21, x1=33, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=26, where="high", text="BREAKOUT RESUMES", dx=-7, dy=0.12,
                             color="up", phase=3)],
                 segs=[
                     dict(upto=23, phase=1, label="CLOSE BACK INSIDE",
                          say="Now an honest example where the reversal fails. Illustrative only. A breakout, a "
                              "failed high, and a close back inside. Every rule is met."),
                     dict(upto=24, phase=2, label="SHORT, STOP ABOVE",
                          say="The trader sells short, with the stop above the failed high."),
                     dict(upto=27, phase=3, label="STOPPED OUT",
                          say="But buyers come straight back. Price breaks out again and runs through the stop. The "
                              "trade loses 1 R."),
                     dict(upto=33, phase=3, label="THE TREND WINS",
                          say="Sometimes the first break is just a shakeout before the real move. A failed failure "
                              "can be strong, because now the short sellers are the ones trapped."),
                     dict(upto=33, phase=3, label="THE TREND WINS",
                          say="That's why the stop goes beyond the failed extreme, never further. Once price is "
                              "back above it, the reversal idea is simply wrong."),
                 ]),
            dict(id="skip", chapter="When to skip it", kind="cards", heading="When to skip it", segs=[
                dict(say="Here's when to leave a failed breakout alone.", show=None),
                dict(say="Skip it in a strong trend that's breaking out in the trend's direction. Those breakouts "
                         "fail less often, and pullbacks inside them are normal.",
                     show="✗  A strong trend breaking with the trend"),
                dict(say="Skip it when the close back inside is only a wick. You need a body close.",
                     show="✗  Only a wick back inside"),
                dict(say="Skip it when the failed extreme is so far away that the stop is huge for your account.",
                     show="✗  Stop too far away"),
                dict(say="Skip it when the range is too narrow to fit a 2 R target.",
                     show="✗  No room inside the range"),
                dict(say="And be careful around big news, when price can swing through both sides of a range in "
                         "minutes.", show="✗  Big news due"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A failed breakout checklist",
                 nodes=[("Range?", "Drawn first"), ("Broke?", "Body close beyond"), ("Failed?", "Body close back"),
                        ("Room?", "2R inside range"), ("Size?", "From the stop")],
                 segs=[
                     dict(upto=0, say="Here's a checklist. First, was the range or level drawn before the "
                                      "breakout?"),
                     dict(upto=1, say="Second, did a candle body actually close beyond it?"),
                     dict(upto=2, say="Third, did a body close back inside within a few candles?"),
                     dict(upto=3, say="Fourth, does a 2 R target fit before the far side of the range?"),
                     dict(upto=4, say="And fifth, is the size calculated from a stop beyond the failed extreme?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Five yeses, or no trade. Practise on past charts first. Failed breakouts happen "
                              "fast, and a demo account is the place to learn that speed."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A candle closed above the range. Is that the short entry?",
                          options=["Yes, sell now", "No, wait for a close back inside", "Yes, buy now"], answer=1,
                          pattern=dict(path=_FB_PATH, noise=0.015, upto=21, phase=1, reveal_upto=23,
                                       reveal_phase=2,
                                       marks=[dict(_FB_ZONE, phase=1),
                                              dict(kind="arrow", at=22, where="high", text="BACK INSIDE", dx=6,
                                                   dy=0.08, color="down", phase=2)])),
                     dict(text="Where does the stop go on a failed breakout short?",
                          options=["Just above the failed high", "At the range low", "Right at the entry"],
                          answer=0, tag="WHERE IS THE STOP?"),
                     dict(text="Sell 57, stop 67. Where is a 2R target?",
                          options=["47", "37", "27"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A candle just closed above the range. Is that the short "
                             "entry? A, yes, sell now. B, no, wait for a close back inside. Or C, yes, buy now.",
                          "The answer is B. Wait for a close back inside.",
                          "Until a body closes back inside, the breakout hasn't failed. Selling early is guessing.") +
                       _q(1, "Question two. Where does the stop go on a failed breakout short? A, just above the "
                             "failed high. B, at the range low. Or C, right at the entry.",
                          "The answer is A, just above the failed high.",
                          "If price gets back above the failed high, the breakout is working after all, and the "
                          "reversal idea is wrong.") +
                       _q(2, "Question three. These are example numbers. You sell at 57 with a stop at 67. Where is "
                             "a 2 R target? A, 47. B, 37. Or C, 27.",
                          "The answer is B, 37.",
                          "The risk is 10. Two times 10 is 20, and 57 minus 20 is 37.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A failed breakout closes beyond a level, then closes back inside soon after.",
                     show="Close beyond, then close back inside"),
                dict(say="Warning signs: no follow-through, long wicks, fading volume, and a big level nearby.",
                     show="No follow-through, wicks, fading volume"),
                dict(say="Breakout traders: write a failure rule before you enter, and never widen the stop.",
                     show="Breakout traders: exit fast"),
                dict(say="The reversal trade enters on the close back inside, with the stop beyond the failed "
                         "extreme.", show="Enter on the close back in. Stop past it."),
                dict(say="Target 2 R if the range has room. And remember, the reversal can fail too.",
                     show="2R if there's room. It can fail too."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn three VWAP setups: the pullback, the "
                         "reclaim and the rejection.", show="Next: VWAP Pullback, Reclaim and Rejection"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding ten failed breakouts "
                         "on past charts, and noting where the stop would have gone.",
                     show="Practice: find 10 failed breakouts"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-32  (topics 311, 312, 313)
    "b32_vwap_pullback_reclaim_rejection": dict(
        code="B-32", track="B", topics=[311, 312, 313], playlist=PRICE_ACTION,
        title="VWAP Pullback, Reclaim and Rejection",
        titles=["VWAP Trading Strategy for Beginners: Pullback, Reclaim and Rejection",
                "How to Trade VWAP: 3 Setups With Entry, Stop and 2R Target",
                "VWAP Pullback, VWAP Reclaim and VWAP Rejection Explained (Day Trading Lesson)"],
        thumb=("VWAP", "PULLBACK &", "RECLAIM"), thumb_tag="FULL LESSON",
        thumb_setup="trendline_bounce", panel_tag="PRICE ACTION\nlesson 32",
        level="Price Action Masterclass - lesson 32", seo_setup=None,
        extra_tags=["VWAP", "VWAP trading strategy", "VWAP pullback", "VWAP reclaim", "VWAP rejection",
                    "volume weighted average price", "day trading for beginners", "intraday trading strategy"],
        hashtags=["#vwap", "#daytrading", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 32 of the Price Action Masterclass. Learn what VWAP, the volume-weighted average price, "
                 "actually measures, and three complete day-trading setups built on it: the VWAP pullback, the "
                 "VWAP reclaim and the VWAP rejection. Each has clear conditions, an entry trigger, a stop and a "
                 "2R target, with example numbers. Includes a failed reclaim, when to skip, a checklist and a "
                 "quiz. VWAP is a lagging average, not a signal on its own."),
        objectives=["What VWAP measures, with a simple example",
                    "Price above vs below VWAP",
                    "The VWAP pullback, with example numbers",
                    "The VWAP reclaim, with example numbers",
                    "The VWAP rejection, the short version",
                    "A failed reclaim, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="THE DAY'S AVERAGE PRICE", noise=0.015,
                 path=_VWP_PATH,
                 marks=_vline(_VW_P, phase=2),
                 segs=[
                     dict(upto=11, phase=1,
                          say="Price rallies after the open. Buyers are in control. But where would a careful trader "
                              "want to join, without chasing?"),
                     dict(upto=17, phase=2,
                          say="Many day traders watch this line. It's called VWAP, the volume-weighted average "
                              "price. Here, price pulled back to it and turned up again."),
                     dict(upto=32, phase=2,
                          say="In this lesson you'll learn what VWAP measures, and three complete setups built on "
                              "it: the pullback, the reclaim and the rejection, each with an entry, a stop and a "
                              "target."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what VWAP is, with a simple example of how it's calculated.",
                     show="What VWAP measures"),
                dict(say="Then what it means when price is above or below it.", show="Above VWAP vs below VWAP"),
                dict(say="Next, the VWAP pullback and the VWAP reclaim, each with a worked example.",
                     show="The pullback and the reclaim, with numbers"),
                dict(say="Then the VWAP rejection, the short version.", show="The rejection"),
                dict(say="And finally, a reclaim that fails, when to skip, a checklist, and a quiz.",
                     show="A failed reclaim, a checklist, and a quiz"),
            ]),
            dict(id="what", chapter="What is VWAP?", kind="cards", heading="What is VWAP?", segs=[
                dict(say="Let's start with the definition.", show=None),
                dict(say="VWAP stands for volume-weighted average price. It's the average price of all the trading "
                         "so far today, where prices with more volume count for more.",
                     show="VWAP = today's volume-weighted average"),
                dict(say="It usually starts fresh at the beginning of each session, and it's drawn as one line on "
                         "an intraday chart, like a 1 or 5 minute chart.", show="Resets each session"),
                dict(say="Some large traders use VWAP as a benchmark for their own buying and selling. That's one "
                         "reason so many people watch it.", show="A benchmark many traders watch"),
                dict(say="Session start times and the exact formula can differ between platforms. Many use the "
                         "typical price of each candle. Check your platform's settings.",
                     show="Settings differ. Check your platform."),
                dict(say="And like every indicator, VWAP lags. It's built from prices that already happened. It "
                         "shows context, not the future.", show="It lags. Context, not a crystal ball."),
            ]),
            dict(id="math", chapter="VWAP in one example", kind="cards", fixed=True,
                 heading="VWAP in one example", segs=[
                     dict(say="Here's the idea with tiny example numbers. Imagine only two trades happened today.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="First, 100 shares traded at 10 dollars. That's 1,000 dollars of trading.",
                          show="100 shares × $10 = $1,000"),
                     dict(say="Then 300 shares traded at 11 dollars. That's 3,300 dollars.",
                          show="300 shares × $11 = $3,300"),
                     dict(say="Add the dollars, 4,300, and divide by all the shares, 400. The VWAP is 10.75 "
                              "dollars.", show="$4,300 ÷ 400 shares = $10.75"),
                     dict(say="A simple average of 10 and 11 would be 10.50. VWAP sits closer to 11, because more "
                              "shares traded there.", show="Simple average: $10.50. VWAP: $10.75"),
                     dict(say="Your platform does this for every candle, all day long. You never have to calculate "
                              "it yourself.", show="Your platform calculates it for you"),
                 ]),
            dict(id="read", chapter="Above or below VWAP", kind="compare", heading="Above or below VWAP",
                 cols=["", "Price above VWAP", "Price below VWAP"],
                 rows=[["Suggests", "Buyers have the upper hand", "Sellers have the upper hand"],
                       ["Average buyer today", "Is in profit", "Is at a loss"],
                       ["VWAP may act as", "Support on pullbacks", "Resistance on rallies"],
                       ["Setup to look for", "Pullback or reclaim, long", "Rejection, short"]],
                 segs=[
                     dict(rows=0, say="How do traders read it? Mostly by where price is compared with the line."),
                     dict(rows=1, say="Price holding above VWAP suggests buyers have had the upper hand today. Below "
                                      "it, sellers."),
                     dict(rows=2, say="Above VWAP, the average buyer today is in profit. Below it, the average buyer "
                                      "is at a loss, and some may sell to get out near break even."),
                     dict(rows=3, say="So above it, VWAP may act as support when price pulls back. Below it, it may "
                                      "act as resistance when price rallies."),
                     dict(rows=4, say="That gives us three setups. A pullback or a reclaim for longs, and a "
                                      "rejection for shorts. These are tendencies, not rules."),
                 ]),
            dict(id="pb_rules", chapter="Pullback conditions", kind="flow", heading="VWAP pullback conditions",
                 nodes=[("Trend day?", "Above a rising VWAP"), ("Pullback", "Calm, back to VWAP"),
                        ("Hold", "No close below"), ("Confirm", "Close back up"), ("Plan", "Stop, size, 2R")],
                 segs=[
                     dict(upto=0, say="Setup one, the VWAP pullback. First, price has been holding above VWAP, and "
                                      "VWAP itself is sloping up. A flat VWAP with price crossing it all day is a "
                                      "different market."),
                     dict(upto=1, say="Second, price pulls back calmly toward VWAP, with smaller candles than the "
                                      "rally before it."),
                     dict(upto=2, say="Third, it holds. A wick can touch or dip just under the line, but no candle "
                                      "body closes clearly below it."),
                     dict(upto=3, say="Fourth, a confirmation candle closes back up, away from VWAP. That close is "
                                      "the entry trigger."),
                     dict(upto=4, say="Fifth, the plan. The stop goes just below the pullback low, the size comes "
                                      "from the stop, and the first target is 2 R."),
                     dict(upto=4, note="Flat VWAP, choppy price? Skip.",
                          say="If VWAP is flat and price keeps crossing it, skip the pullback. There's no trend to "
                              "join."),
                 ]),
            dict(id="pb_chart", chapter="Pullback, step by step", kind="pattern", noise=0.015, path=_VWP_PATH,
                 panel=["Above VWAP", "Calm pullback", "Holds VWAP", "Confirmation", "Follow-through"],
                 marks=_vline(_VW_P, phase=1) +
                       [dict(kind="point", at=16, where="low", label="TOUCH", phase=3),
                        dict(kind="arrow", at=17, where="high", text="CONFIRM", dx=-5, dy=0.14, color="entry",
                             phase=4)],
                 segs=[
                     dict(upto=11, phase=1, step=0,
                          say="Here's an illustrative example on 5 minute candles, not a real market. Price rallies "
                              "and stays above a rising VWAP."),
                     dict(upto=16, phase=2, step=1,
                          say="Then it pulls back, drifting lower toward the line."),
                     dict(upto=17, phase=3, step=2,
                          say="This candle's low touches VWAP, but it doesn't close below it. The line is holding."),
                     dict(upto=18, phase=4, step=3,
                          say="The next candle closes back up, away from VWAP. That's the confirmation, and the long "
                              "entry."),
                     dict(upto=32, phase=5, step=4,
                          say="In this example, the rally continued. VWAP didn't cause the bounce. It simply marked "
                              "an area where many traders were ready to buy."),
                 ]),
            dict(id="pb_worked", chapter="Worked example: pullback", kind="pattern", fixed=True, noise=0.015,
                 path=_VWP_PATH,
                 panel=["Pullback low 50", "Buy 56", "Stop 49, risk 7", "Size: 40 shares", "Target 70 (2R)"],
                 marks=_vline(_VW_P[:7], phase=1) +
                       [dict(kind="point", at=16, where="low", label="50", phase=1),
                        dict(kind="hline", y=0.56, x0=15, label="BUY 56", color="entry", phase=2),
                        dict(kind="hline", y=0.49, x0=15, label="STOP 49", color="stop", phase=3),
                        dict(kind="hline", y=0.70, x0=15, label="TARGET 70", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=17, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers, not a real trade. The "
                              "pullback low is 50, right at VWAP."),
                     dict(upto=18, phase=2, step=1,
                          say="The confirmation candle closes at 56, and the trader buys at 56."),
                     dict(upto=18, phase=3, step=2,
                          say="The stop goes just below the pullback low, at 49. The risk is 56 minus 49, which is "
                              "7 per share."),
                     dict(upto=18, phase=4, step=3,
                          say="Risking 280 dollars, the size is 280 divided by 7, which is 40 shares."),
                     dict(upto=18, phase=5, step=4,
                          say="A 2 R target is 2 times 7, which is 14 above the entry. 56 plus 14 is 70."),
                     dict(upto=32, phase=5, step=4,
                          say="In this example, price reached 70. Notice the stop is under the pullback low, not "
                              "under VWAP itself. VWAP keeps moving, but the low you're protecting doesn't."),
                 ]),
            dict(id="rc_chart", chapter="The VWAP reclaim", kind="pattern", noise=0.015, path=_VWR_PATH,
                 panel=["Below VWAP", "Close above", "Retest from above", "Confirmation", "Follow-through"],
                 marks=_vline(_VW_R, phase=1) +
                       [dict(kind="arrow", at=15, where="high", text="RECLAIM", dx=-5, dy=0.16, color="up",
                             phase=2),
                        dict(kind="point", at=18, where="low", label="RETEST", phase=3)],
                 segs=[
                     dict(upto=14, phase=1, step=0,
                          say="Setup two, the VWAP reclaim. Here's an illustrative example. Price falls below VWAP "
                              "after the open, and stays below it for a while. Sellers are in control."),
                     dict(upto=16, phase=2, step=1,
                          say="Then a strong candle closes back above VWAP. That's the reclaim. The average buyer "
                              "today is suddenly back in profit."),
                     dict(upto=19, phase=3, step=2,
                          say="Just like a breakout and retest, careful traders wait. Price dips back toward VWAP, "
                              "and holds above it."),
                     dict(upto=20, phase=4, step=3,
                          say="A confirmation candle closes higher. That's the long entry."),
                     dict(upto=31, phase=5, step=4,
                          say="In this example, price trended higher for the rest of the session. The short version "
                              "is called a VWAP loss: a close below VWAP, then a retest from below."),
                 ]),
            dict(id="rc_worked", chapter="Worked example: reclaim", kind="pattern", fixed=True, noise=0.015,
                 path=_VWR_PATH,
                 panel=["Retest low 48", "Buy 53", "Stop 47, risk 6", "Size: 20 shares", "Target 65 (2R)"],
                 marks=_vline(_VW_R[:7], phase=1) +
                       [dict(kind="point", at=18, where="low", label="48", phase=1),
                        dict(kind="hline", y=0.53, x0=17, label="BUY 53", color="entry", phase=2),
                        dict(kind="hline", y=0.47, x0=17, label="STOP 47", color="stop", phase=3),
                        dict(kind="hline", y=0.65, x0=17, label="TARGET 65", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=19, phase=1, step=0,
                          say="Example numbers again, made up for teaching. After the reclaim, the retest low is 48, "
                              "just above VWAP."),
                     dict(upto=20, phase=2, step=1,
                          say="The confirmation candle closes at 53, and the trader buys at 53."),
                     dict(upto=20, phase=3, step=2,
                          say="The stop goes just below the retest low, at 47. The risk is 53 minus 47, which is 6 "
                              "per share."),
                     dict(upto=20, phase=4, step=3,
                          say="This trader risks only 120 dollars. 120 divided by 6 is 20 shares. A smaller account "
                              "simply means a smaller size."),
                     dict(upto=20, phase=5, step=4,
                          say="A 2 R target is 2 times 6, which is 12 above the entry. 53 plus 12 is 65."),
                     dict(upto=31, phase=5, step=4,
                          say="In this example, price reached 65, about 240 dollars before costs. A loss at 47 "
                              "would have cost about 120 dollars, plus costs."),
                 ]),
            dict(id="rj_chart", chapter="The VWAP rejection", kind="pattern", dir="bear", noise=0.015,
                 path=_VWP_PATH,
                 panel=["Below VWAP", "Rally to VWAP", "Rejected", "Confirmation", "Follow-through"],
                 marks=_vline(_VW_P, phase=1) +
                       [dict(kind="point", at=16, where="low", label="REJECTED", phase=3),
                        dict(kind="arrow", at=17, where="high", text="CONFIRM", dx=-5, dy=0.14, color="entry",
                             phase=4)],
                 segs=[
                     dict(upto=11, phase=1, step=0,
                          say="Setup three, the VWAP rejection. It's the short version of the pullback. Price falls "
                              "after the open and stays below a falling VWAP."),
                     dict(upto=16, phase=2, step=1,
                          say="Then it rallies back up toward the line. Buyers who are at a loss today may be keen "
                              "to get out near break even."),
                     dict(upto=17, phase=3, step=2,
                          say="This candle's high touches VWAP, but it doesn't close above it. Sellers are "
                              "defending the line."),
                     dict(upto=18, phase=4, step=3,
                          say="The next candle closes lower, away from VWAP. That's the confirmation, and the short "
                              "entry. The stop goes just above the rejection high."),
                     dict(upto=32, phase=5, step=4,
                          say="In this example, price fell for the rest of the session. Target 2 R, just like the "
                              "long setups, flipped."),
                 ]),
            dict(id="compare", chapter="Three setups compared", kind="compare", fixed=True,
                 heading="Three VWAP setups compared",
                 cols=["", "Pullback", "Reclaim", "Rejection"],
                 rows=[["Before", "Above rising VWAP", "Below VWAP", "Below falling VWAP"],
                       ["Trigger", "Touch, then close up", "Close above, retest", "Touch, then close down"],
                       ["Direction", "Long", "Long", "Short"],
                       ["Stop", "Below pullback low", "Below retest low", "Above rejection high"],
                       ["Target", "2R first", "2R first", "2R first"]],
                 segs=[
                     dict(rows=0, say="Here are the three setups side by side."),
                     dict(rows=1, say="Before the trade: the pullback starts above a rising VWAP. The reclaim starts "
                                      "below it. The rejection starts below a falling VWAP."),
                     dict(rows=2, say="The trigger: a touch and a close back up, a close above and a retest, or a "
                                      "touch and a close back down."),
                     dict(rows=3, say="The direction: the pullback and the reclaim are longs. The rejection is a "
                                      "short."),
                     dict(rows=4, say="The stop always goes beyond the swing that proves the idea wrong, not at the "
                                      "VWAP line itself."),
                     dict(rows=5, say="And all three use 2 R as the first target in this lesson. Test them on past "
                                      "charts before trusting any of them."),
                 ]),
            dict(id="failed", chapter="When the reclaim fails", kind="pattern", noise=0.015, path=_VWR_FAIL,
                 marks=_vline(_VW_R, phase=1) +
                       [dict(kind="hline", y=0.47, x0=17, x1=31, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=22, where="low", text="BACK BELOW", dx=-6, dy=0.14, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=20, phase=1, label="RECLAIM AND RETEST",
                          say="Now an honest example of a reclaim that fails. Illustrative only. A close above VWAP, "
                              "a retest that holds, and a confirmation candle. The trader buys."),
                     dict(upto=21, phase=2, label="STOP BELOW THE RETEST",
                          say="The stop sits below the retest low."),
                     dict(upto=23, phase=3, label="STOPPED OUT",
                          say="But there's no follow-through. Price slips back under VWAP and hits the stop. The "
                              "trade loses 1 R."),
                     dict(upto=31, phase=3, label="SELLERS WIN",
                          say="Sellers take control again for the rest of the day. That's a planned loss. On "
                              "choppy days, price can cross VWAP many times, and each cross looks like a signal."),
                 ]),
            dict(id="skip", chapter="When to skip it", kind="cards", heading="When to skip it", segs=[
                dict(say="Here's when to leave VWAP setups alone.", show=None),
                dict(say="Skip them when VWAP is flat and price has crossed it again and again. That's a balanced, "
                         "choppy day.", show="✗  Flat VWAP, many crosses"),
                dict(say="Be careful in the first few minutes after the open. VWAP has very little data yet, so it "
                         "can jump around.", show="✗  The first minutes of the session"),
                dict(say="Skip it when the stop would be far away after a huge move. Price can be stretched a long "
                         "way from VWAP.", show="✗  Price stretched far from VWAP"),
                dict(say="Skip it when a big level, like yesterday's high, sits right in the way of your 2 R "
                         "target.", show="✗  A big level blocks the target"),
                dict(say="And around big news, any line on the chart can be ignored for a while.",
                     show="✗  Big news due"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A VWAP setup checklist",
                 nodes=[("Context?", "Trend or flat?"), ("Which setup?", "Pullback, reclaim..."),
                        ("Trigger?", "A real close"), ("Stop?", "Beyond the swing"), ("Room?", "2R before a level")],
                 segs=[
                     dict(upto=0, say="Here's a checklist. First, what's the context? Is VWAP sloping with price, or "
                                      "flat and crossed all day?"),
                     dict(upto=1, say="Second, which setup is it? Pullback, reclaim or rejection. Name it before you "
                                      "trade it."),
                     dict(upto=2, say="Third, did a candle actually close in your direction, or are you guessing?"),
                     dict(upto=3, say="Fourth, is the stop beyond the swing that proves you wrong, and is the size "
                                      "calculated from it?"),
                     dict(upto=4, say="And fifth, is there room for 2 R before the next big level?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Five yeses, or no trade. VWAP is a tool for context, not a promise. Test it on past "
                              "sessions and in a demo account first."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Two trades: 100 shares at $10, 300 shares at $11. What is the VWAP?",
                          options=["$10.50", "$10.75", "$11.00"], answer=1, tag="EXAMPLE NUMBERS"),
                     dict(text="Price was below VWAP, then closed above it. What is that called?",
                          options=["A VWAP reclaim", "A VWAP rejection", "A VWAP pullback"], answer=0,
                          pattern=dict(path=_VWR_PATH, noise=0.015, upto=16, phase=1, reveal_upto=16,
                                       reveal_phase=2,
                                       marks=_vline(_VW_R, phase=1) +
                                       [dict(kind="arrow", at=15, where="high", text="RECLAIM", dx=-5, dy=0.16,
                                             color="up", phase=2)])),
                     dict(text="On a VWAP pullback long, where does the stop go?",
                          options=["Exactly on the VWAP line", "Just below the pullback low", "At the day's low"],
                          answer=1, tag="WHERE IS THE STOP?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. These are example numbers. 100 shares trade at 10 dollars, "
                             "and 300 shares trade at 11 dollars. What is the VWAP? A, 10.50. B, 10.75. Or C, 11.",
                          "The answer is B, 10.75.",
                          "4,300 dollars of trading divided by 400 shares is 10.75. More volume at 11 pulls the "
                          "average toward 11.") +
                       _q(1, "Question two. Price was below VWAP, then a candle closed above it. What is that "
                             "called? A, a VWAP reclaim. B, a VWAP rejection. Or C, a VWAP pullback.",
                          "The answer is A, a VWAP reclaim.",
                          "Price took back the line from below. Many traders then wait for a retest that holds "
                          "before buying.") +
                       _q(2, "Question three. On a VWAP pullback long, where does the stop go? A, exactly on the VWAP "
                             "line. B, just below the pullback low. Or C, at the day's low.",
                          "The answer is B, just below the pullback low.",
                          "That low is the swing that proves the idea wrong. VWAP keeps moving, and the day's low is "
                          "usually far too far away.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="VWAP is the volume-weighted average price of the session. It resets each day, and it "
                         "lags.", show="VWAP: today's weighted average. It lags."),
                dict(say="Above VWAP, buyers have had the upper hand. Below it, sellers.",
                     show="Above = buyers. Below = sellers."),
                dict(say="The pullback and the reclaim are longs. The rejection is a short.",
                     show="Pullback, reclaim, rejection"),
                dict(say="Wait for a real close, put the stop beyond the swing, and target 2 R if there's room.",
                     show="Real close. Stop beyond the swing. 2R."),
                dict(say="Skip flat, choppy VWAP days. They create signal after signal that goes nowhere.",
                     show="Skip flat, choppy days"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll trade moving averages: the EMA crossover and the "
                         "EMA trend pullback.", show="Next: EMA Crossover and EMA Trend Pullback"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by marking VWAP pullbacks, "
                         "reclaims and rejections on ten past sessions.", show="Practice: 10 past sessions"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-33  (topics 314, 315)
    "b33_ema_crossover_trend_pullback": dict(
        code="B-33", track="B", topics=[314, 315], playlist=PRICE_ACTION,
        title="EMA Crossover and EMA Trend Pullback",
        titles=["EMA Crossover and EMA Pullback Strategy Explained for Beginners",
                "How to Trade the EMA Crossover (and Why It Lags): Entry, Stop and 2R Target",
                "EMA Trend Pullback Strategy: Rules, Worked Example and Whipsaws"],
        thumb=("EMA", "CROSSOVER &", "PULLBACK"), thumb_tag="FULL LESSON",
        thumb_setup="trendline_bounce", panel_tag="PRICE ACTION\nlesson 33",
        level="Price Action Masterclass - lesson 33", seo_setup=None,
        extra_tags=["EMA crossover", "EMA crossover strategy", "EMA pullback", "moving average crossover",
                    "9 21 EMA", "trend pullback strategy", "moving average strategy", "price action for beginners"],
        hashtags=["#ema", "#movingaverage", "#trendtrading", "#tradingforbeginners"],
        summary=("Lesson 33 of the Price Action Masterclass. Learn two complete moving average strategies: the EMA "
                 "crossover, where a fast EMA crosses a slow one, and the EMA trend pullback, where price dips "
                 "back to the EMAs inside a trend. Each has clear conditions, an entry trigger, a stop and a 2R "
                 "target, with example numbers. Includes why crossovers lag, how they whipsaw in ranges, when to "
                 "skip, a checklist and a quiz."),
        objectives=["A quick EMA recap: fast, slow and common settings",
                    "The EMA crossover setup, with example numbers",
                    "Why crossovers lag, and how they whipsaw",
                    "The EMA trend pullback, with example numbers",
                    "Crossover vs pullback, and when to skip",
                    "A checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="TWO LINES, ONE SIGNAL", noise=0.015,
                 path=_EX_PATH,
                 marks=_emas(_EX_F, _EX_S),
                 segs=[
                     dict(upto=20, phase=1,
                          say="Here are two moving averages on a falling chart. The faster one, in white, stays "
                              "below the slower one, in yellow."),
                     dict(upto=27, phase=1,
                          say="Then price turns up, and the fast line crosses above the slow one. Many traders call "
                              "that a buy signal. But look how late it came."),
                     dict(upto=35, phase=1,
                          say="In this lesson you'll learn two complete EMA strategies, the crossover and the trend "
                              "pullback, including where they work, where they lag, and how to plan the risk."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, a quick recap of what an EMA is, and the common settings traders use.",
                     show="EMA recap and common settings"),
                dict(say="Then the EMA crossover setup, with a worked example.", show="The crossover, with numbers"),
                dict(say="Next, the honest part: why crossovers lag, and how they whipsaw in sideways markets.",
                     show="Lag and whipsaws"),
                dict(say="Then the EMA trend pullback, with its own worked example.",
                     show="The trend pullback, with numbers"),
                dict(say="And finally, a comparison, when to skip, a checklist, and a quiz.",
                     show="Compare, skip, checklist, quiz"),
            ]),
            dict(id="recap", chapter="EMA in one minute", kind="cards", fixed=True, heading="EMA in one minute",
                 segs=[
                     dict(say="A quick recap. A moving average is the average closing price over a set number of "
                              "candles, redrawn on every candle.", show=None),
                     dict(say="An EMA, or exponential moving average, gives more weight to the most recent "
                              "candles, so it reacts faster than a simple average.",
                          show="EMA: recent candles count more"),
                     dict(say="A fast EMA uses few candles, like 9. A slow EMA uses more, like 21. Other common "
                              "pairs are 20 and 50. These are common defaults, not magic numbers.",
                          show="Common pairs: 9 and 21, or 20 and 50"),
                     dict(say="Check your platform's settings. Most let you choose the length, and whether the EMA "
                              "uses the closing price.", show="Check your platform's settings"),
                     dict(say="And remember, every moving average lags. It's built only from prices that already "
                              "happened, so it always reacts after the move starts.",
                          show="Every moving average lags"),
                     dict(say="We'll use 9 and 21 in this lesson. The Start Here lessons on moving averages cover "
                              "the different types in more detail.", show="This lesson: EMA 9 and EMA 21"),
                 ]),
            dict(id="x_rules", chapter="Crossover conditions", kind="flow", heading="EMA crossover conditions",
                 nodes=[("Context", "Trend change?"), ("Cross", "Fast over slow"), ("Close", "Above both EMAs"),
                        ("Stop", "Below swing low"), ("Plan", "Size, 2R")],
                 segs=[
                     dict(upto=0, say="Here's the crossover setup, in order. First, context. Is there a reason to "
                                      "expect a trend change, like a break of a falling trendline or a higher low?"),
                     dict(upto=1, say="Second, the cross. For a long, the fast EMA crosses above the slow EMA."),
                     dict(upto=2, say="Third, the entry trigger: the first candle that closes above both EMAs after "
                                      "the cross. We enter on that close."),
                     dict(upto=3, say="Fourth, the stop goes just below the most recent swing low. Not below the "
                                      "EMAs, because they keep moving."),
                     dict(upto=4, say="Fifth, size the trade from the stop, and set the first target at 2 R."),
                     dict(upto=4, note="A cross alone is not enough.",
                          say="For a short, flip everything: the fast EMA crosses below the slow, and the stop goes "
                              "above the swing high."),
                 ]),
            dict(id="x_chart", chapter="Crossover, step by step", kind="pattern", noise=0.015, path=_EX_PATH,
                 panel=["Downtrend", "Higher low", "The cross", "Close above both", "Follow-through"],
                 marks=_emas(_EX_F, _EX_S) +
                       [dict(kind="point", at=14, where="low", label="LOW", phase=1),
                        dict(kind="point", at=24, where="low", label="HIGHER LOW", phase=2),
                        dict(kind="arrow", at=26, where="high", text="CROSS", dx=-5, dy=0.16, color="entry",
                             phase=3)],
                 segs=[
                     dict(upto=15, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. Price falls, and the fast EMA stays "
                              "below the slow EMA the whole way down."),
                     dict(upto=25, phase=2, step=1,
                          say="Then price turns up, and makes a higher low. The fast line is curling up toward the "
                              "slow one."),
                     dict(upto=26, phase=3, step=2,
                          say="Now the fast EMA is crossing above the slow EMA. That's the crossover."),
                     dict(upto=27, phase=4, step=3,
                          say="This candle closes above both lines, right after the cross. That close is the entry "
                              "trigger."),
                     dict(upto=35, phase=5, step=4,
                          say="In this example, the new uptrend continued. But notice how far price had already "
                              "climbed from the low before the signal came."),
                 ]),
            dict(id="x_worked", chapter="Worked example: crossover", kind="pattern", fixed=True, noise=0.015,
                 path=_EX_PATH,
                 panel=["Swing low 56", "Buy 62", "Stop 55, risk 7", "Size: 50 shares", "Target 76 (2R)"],
                 marks=_emas(_EX_F, _EX_S, fl=None, sl=None) +
                       [dict(kind="point", at=24, where="low", label="56", phase=1),
                        dict(kind="hline", y=0.62, x0=23, label="BUY 62", color="entry", phase=2),
                        dict(kind="hline", y=0.55, x0=23, label="STOP 55", color="stop", phase=3),
                        dict(kind="hline", y=0.76, x0=23, label="TARGET 76", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=26, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers, not a real trade. The most "
                              "recent swing low is 56."),
                     dict(upto=27, phase=2, step=1,
                          say="After the cross, a candle closes above both EMAs at 62. The trader buys at 62."),
                     dict(upto=27, phase=3, step=2,
                          say="The stop goes just below the swing low, at 55. The risk is 62 minus 55, which is 7 "
                              "per share."),
                     dict(upto=27, phase=4, step=3,
                          say="Risking 350 dollars, the size is 350 divided by 7, which is 50 shares."),
                     dict(upto=27, phase=5, step=4,
                          say="A 2 R target is 2 times 7, which is 14 above the entry. 62 plus 14 is 76."),
                     dict(upto=35, phase=5, step=4,
                          say="In this example, price reached 76, about 700 dollars before costs. A loss at 55 would "
                              "have cost about 350 dollars, plus costs."),
                 ]),
            dict(id="lag", chapter="The price of lag", kind="cards", fixed=True, heading="The price of lag",
                 segs=[
                     dict(say="Let's be honest about what just happened, using the same example numbers.",
                          show=None),
                     dict(say="The low of the move was 40. The entry came at 62. Price had already climbed 22 "
                              "before the signal.", show="Low 40, entry 62: 22 already gone"),
                     dict(say="The rally went from 40 to about 78. So more than half of the climb happened before "
                              "the crossover said buy.", show="More than half the move came first"),
                     dict(say="That's the cost of lag. The crossover can't catch the turn. It can only confirm, "
                              "late, that a turn may have happened.", show="It confirms late. It can't catch turns."),
                     dict(say="Lag also widens the stop. The swing low is often far below the entry by the time the "
                              "cross appears, so the position has to be smaller.",
                          show="Late entry = wider stop = smaller size"),
                     dict(say="In return, you skip some of the false starts that happen near a bottom. That's the "
                              "trade-off, and only testing tells you if it's worth it.",
                          show="Fewer false starts, later entries"),
                 ]),
            dict(id="whipsaw", chapter="Whipsaws in a range", kind="pattern", noise=0.015, path=_EC_PATH,
                 marks=_vline(_EC_F, label=None, color="text") + _vline(_EC_S, label=None, color="accent") +
                       [dict(kind="text", x=27, y=0.66, text="EMAs TANGLED", color="accent", size=22, phase=1),
                        dict(kind="arrow", at=21, where="high", text="BUY SIGNAL?", dx=-5, dy=0.10, color="entry",
                             phase=2),
                        dict(kind="hline", y=0.44, x0=17, x1=26, label="STOP", color="stop", phase=3),
                        dict(kind="arrow", at=24, where="low", text="STOPPED", dx=-5, dy=0.12, color="stop",
                             phase=3),
                        dict(kind="arrow", at=27, where="high", text="UP AGAIN", dx=4, dy=0.10, color="up",
                             phase=4)],
                 segs=[
                     dict(upto=18, phase=1, label="A SIDEWAYS MARKET",
                          say="Now the biggest weakness of crossovers. Here's an illustrative sideways market. The "
                              "two EMAs flatten out and tangle together."),
                     dict(upto=22, phase=2, label="A BUY CROSS",
                          say="The fast line crosses above the slow one, and a candle closes above both. By the "
                              "rules, that's a buy."),
                     dict(upto=25, phase=3, label="STOPPED OUT",
                          say="But there's no trend to follow. Price drops back below the swing low and hits the "
                              "stop. That's a 1 R loss."),
                     dict(upto=28, phase=4, label="WHIPSAW",
                          say="Then the lines cross down, which says sell, and price turns straight back up. Being "
                              "jerked both ways like this is called a whipsaw."),
                     dict(upto=34, phase=4, label="WHIPSAW",
                          say="In a range, crossovers can lose again and again. That's why the setup needs context, "
                              "like a trendline break or a higher low, and why flat EMAs mean stay out."),
                 ]),
            dict(id="p_rules", chapter="Pullback conditions", kind="flow", heading="EMA trend pullback conditions",
                 nodes=[("Trend", "Fast above slow"), ("Slope", "Both rising"), ("Pullback", "Into the EMAs"),
                        ("Confirm", "Close back up"), ("Plan", "Stop, size, 2R")],
                 segs=[
                     dict(upto=0, say="Setup two, the EMA trend pullback. This one joins a trend that's already "
                                      "running, instead of trying to catch a new one. First, the fast EMA is above "
                                      "the slow EMA."),
                     dict(upto=1, say="Second, both lines slope up, with a clear gap between them. Flat or tangled "
                                      "lines mean no trend."),
                     dict(upto=2, say="Third, price pulls back into the area of the EMAs, usually near the fast "
                                      "one, without closing below the slow one."),
                     dict(upto=3, say="Fourth, a confirmation candle closes back up, away from the EMAs. That close is "
                                      "the entry trigger."),
                     dict(upto=4, say="Fifth, the stop goes just below the pullback low, and the first target is "
                                      "2 R."),
                     dict(upto=4, note="A close below the slow EMA? No trade.",
                          say="If the pullback closes below the slow EMA, the trend may be ending. Skip it."),
                 ]),
            dict(id="p_chart", chapter="Pullback, step by step", kind="pattern", noise=0.015, path=_EP_PATH,
                 panel=["Uptrend", "EMAs rising", "Pullback", "Confirmation", "Follow-through"],
                 marks=_emas(_EP_F, _EP_S) +
                       [dict(kind="point", at=20, where="low", label="PULLBACK", phase=3),
                        dict(kind="arrow", at=21, where="high", text="CONFIRM", dx=-5, dy=0.14, color="entry",
                             phase=4)],
                 segs=[
                     dict(upto=12, phase=1, step=0,
                          say="Here's an illustrative uptrend. Price climbs, and the fast EMA stays above the slow "
                              "EMA."),
                     dict(upto=17, phase=2, step=1,
                          say="Both lines are rising, with a clear gap between them. That's what a trend looks like "
                              "on moving averages."),
                     dict(upto=21, phase=3, step=2,
                          say="Price pulls back, and its low dips to the fast EMA. It stays well above the slow "
                              "EMA."),
                     dict(upto=22, phase=4, step=3,
                          say="The next candle closes back up, away from the lines. That's the confirmation, and the "
                              "long entry."),
                     dict(upto=32, phase=5, step=4,
                          say="In this example, the trend continued. The EMAs didn't push price up. They marked where "
                              "a normal pullback in this trend had tended to stop."),
                 ]),
            dict(id="p_worked", chapter="Worked example: pullback", kind="pattern", fixed=True, noise=0.015,
                 path=_EP_PATH,
                 panel=["Pullback low 56", "Buy 61", "Stop 55, risk 6", "Size: 50 shares", "Target 73 (2R)"],
                 marks=_emas(_EP_F, _EP_S, fl=None, sl=None) +
                       [dict(kind="point", at=20, where="low", label="56", phase=1),
                        dict(kind="hline", y=0.61, x0=19, label="BUY 61", color="entry", phase=2),
                        dict(kind="hline", y=0.55, x0=19, label="STOP 55", color="stop", phase=3),
                        dict(kind="hline", y=0.73, x0=19, label="TARGET 73", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=21, phase=1, step=0,
                          say="Example numbers again, made up for teaching. The pullback low is 56, right at the "
                              "fast EMA."),
                     dict(upto=22, phase=2, step=1,
                          say="The confirmation candle closes at 61, and the trader buys at 61."),
                     dict(upto=22, phase=3, step=2,
                          say="The stop goes just below the pullback low, at 55. The risk is 61 minus 55, which is 6 "
                              "per share."),
                     dict(upto=22, phase=4, step=3,
                          say="Risking 300 dollars, the size is 300 divided by 6, which is 50 shares."),
                     dict(upto=22, phase=5, step=4,
                          say="A 2 R target is 2 times 6, which is 12 above the entry. 61 plus 12 is 73."),
                     dict(upto=32, phase=5, step=4,
                          say="In this example, price reached 73, about 600 dollars before costs. A loss at 55 would "
                              "have cost about 300 dollars, plus costs."),
                 ]),
            dict(id="compare", chapter="Crossover vs pullback", kind="compare", heading="Crossover vs pullback",
                 cols=["", "EMA crossover", "EMA trend pullback"],
                 rows=[["Tries to catch", "A new trend", "More of an existing trend"],
                       ["Entry", "Close after the cross", "Close back up after a dip"],
                       ["Lag", "Large, enters late", "Smaller, the trend is known"],
                       ["Worst market", "Sideways chop", "A trend that is ending"],
                       ["Stop", "Below the swing low", "Below the pullback low"]],
                 segs=[
                     dict(rows=0, say="Let's compare the two setups."),
                     dict(rows=1, say="The crossover tries to catch a new trend. The pullback tries to join a trend "
                                      "that's already running."),
                     dict(rows=2, say="The crossover enters on the close after the cross. The pullback enters on a "
                                      "close back up, after a dip into the EMAs."),
                     dict(rows=3, say="The crossover has large lag. The pullback has less, because it doesn't wait "
                                      "for the lines to cross."),
                     dict(rows=4, say="Each has a worst market. Crossovers suffer in sideways chop. Pullbacks suffer "
                                      "when a trend is ending, and the dip turns into a reversal."),
                     dict(rows=5, say="And both put the stop beyond a swing on the chart, never on the moving line "
                                      "itself."),
                 ]),
            dict(id="skip", chapter="When to skip it", kind="cards", heading="When to skip it", segs=[
                dict(say="Here's when to leave EMA setups alone.", show=None),
                dict(say="Skip them when the EMAs are flat and tangled. That's a range, and both setups struggle "
                         "there.", show="✗  Flat, tangled EMAs"),
                dict(say="Skip a crossover when price is already far above both lines. The stop is huge and the "
                         "easy part of the move is gone.", show="✗  Price already far from the EMAs"),
                dict(say="Skip a pullback that closes below the slow EMA. The trend may be ending.",
                     show="✗  A close below the slow EMA"),
                dict(say="Skip it when a big level sits right above the entry, with no room for 2 R.",
                     show="✗  A big level blocks the target"),
                dict(say="And be careful around big news. Indicators can't see news coming. They only react "
                         "after it.", show="✗  Big news due"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="An EMA setup checklist",
                 nodes=[("Trend?", "Lines apart, sloping"), ("Setup?", "Cross or pullback"),
                        ("Close?", "A real close"), ("Stop?", "Beyond a swing"), ("Room?", "2R before a level")],
                 segs=[
                     dict(upto=0, say="Here's a checklist. First, are the EMAs sloping with a gap between them, or "
                                      "flat and tangled?"),
                     dict(upto=1, say="Second, which setup is it: a crossover with a reason for a trend change, or "
                                      "a pullback inside a running trend?"),
                     dict(upto=2, say="Third, did a candle actually close in your direction?"),
                     dict(upto=3, say="Fourth, is the stop beyond a swing on the chart, and is the size calculated "
                                      "from it?"),
                     dict(upto=4, say="And fifth, is there room for 2 R before the next big level?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Five yeses, or no trade. Test both setups on past charts, and in a demo account, "
                              "before you trust either one."),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's a simple way to test these setups without risking money.", show=None),
                dict(say="Pick one market and one timeframe, and add the two EMAs with the same settings every "
                         "time.", show="1. One market, one timeframe, same settings"),
                dict(say="Scroll back, then move forward one candle at a time. Mark every crossover and every "
                         "pullback that meets the checklist.", show="2. Mark every setup that fits the rules"),
                dict(say="For each one, write down the entry, the stop, and whether 2 R or the stop came first.",
                     show="3. Entry, stop, and which came first"),
                dict(say="Count the whipsaws separately. You'll quickly see which market conditions cost you the "
                         "most.", show="4. Count the whipsaws"),
                dict(say="After fifty examples, you'll know far more than any rule of thumb can tell you. Then try "
                         "it in a demo account.", show="5. Fifty examples, then demo"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The two EMAs are flat and tangled. What should you expect from crossovers?",
                          options=["Clean trends", "Whipsaws", "Guaranteed profits"], answer=1,
                          pattern=dict(path=_EC_PATH, noise=0.015, upto=34, phase=1, reveal_upto=34,
                                       reveal_phase=1,
                                       marks=_vline(_EC_F, label=None, color="text") +
                                       _vline(_EC_S, label=None, color="accent"))),
                     dict(text="Uptrend, EMAs rising. Price dips to the fast EMA. What do you wait for?",
                          options=["A close back up", "A close below the slow EMA", "Nothing, buy the dip"],
                          answer=0,
                          pattern=dict(path=_EP_PATH, noise=0.015, upto=21, phase=1, reveal_upto=22,
                                       reveal_phase=2,
                                       marks=_emas(_EP_F, _EP_S) +
                                       [dict(kind="arrow", at=21, where="high", text="CONFIRM", dx=-5, dy=0.14,
                                             color="entry", phase=2)])),
                     dict(text="Buy 62, stop 55. Where is a 2R target?",
                          options=["69", "76", "83"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The two EMAs are flat and tangled together. What should you "
                             "expect from crossovers here? A, clean trends. B, whipsaws. Or C, guaranteed profits.",
                          "The answer is B, whipsaws.",
                          "Flat, tangled lines mean a range, and crossovers in a range flip back and forth. And "
                          "nothing in trading is guaranteed.") +
                       _q(1, "Question two. Price is in an uptrend with rising EMAs, and it dips to the fast EMA. What "
                             "do you wait for? A, a close back up. B, a close below the slow EMA. Or C, nothing, you "
                             "buy the dip right away.",
                          "The answer is A, a close back up.",
                          "The confirmation close shows buyers returning. A close below the slow EMA would be a "
                          "warning, not an entry.") +
                       _q(2, "Question three. These are example numbers. You buy at 62 with a stop at 55. Where is a "
                             "2 R target? A, 69. B, 76. Or C, 83.",
                          "The answer is B, 76.",
                          "The risk is 7. Two times 7 is 14, and 62 plus 14 is 76.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="An EMA weights recent prices more. Common pairs are 9 and 21, or 20 and 50. All moving "
                         "averages lag.", show="EMA 9 and 21 are common. All of them lag."),
                dict(say="The crossover enters on the first close above both lines after a cross, with the stop "
                         "below the swing low.", show="Crossover: close after the cross"),
                dict(say="It enters late, and it whipsaws in ranges. Use it only with context.",
                     show="Late, and weak in ranges"),
                dict(say="The trend pullback joins a running trend after a dip into the EMAs and a close back up.",
                     show="Pullback: dip, then close back up"),
                dict(say="Stops go beyond a swing, the first target is 2 R, and flat EMAs mean stay out.",
                     show="Stop beyond a swing. 2R. Skip flat EMAs."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll trade breakouts with extra fuel: momentum, "
                         "volatility and volume breakouts.", show="Next: Momentum, Volatility and Volume"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding ten crossovers and ten "
                         "pullbacks on past charts, and counting the whipsaws.", show="Practice: 10 of each setup"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-34  (topics 316, 320, 321)
    "b34_momentum_volatility_volume_breakouts": dict(
        code="B-34", track="B", topics=[316, 320, 321], playlist=PRICE_ACTION,
        title="Momentum, Volatility and Volume Breakouts",
        titles=["Momentum, Volatility and Volume Breakouts Explained for Beginners",
                "How to Trade a Volatility Squeeze Breakout and a Momentum Breakout (Entry, Stop, 2R)",
                "Volume-Confirmed Breakouts: Real Breakout or Fakeout? (Full Price Action Lesson)"],
        thumb=("MOMENTUM", "& VOLUME", "BREAKOUTS"), thumb_tag="FULL LESSON",
        thumb_setup="impulse", panel_tag="PRICE ACTION\nlesson 34",
        level="Price Action Masterclass - lesson 34", seo_setup="impulse",
        extra_tags=["momentum breakout", "volatility breakout", "volume breakout", "volatility squeeze",
                    "bollinger band squeeze", "breakout volume", "momentum trading strategy",
                    "price action for beginners"],
        hashtags=["#breakout", "#momentum", "#volume", "#tradingforbeginners"],
        summary=("Lesson 34 of the Price Action Masterclass. Learn three ways traders add evidence to a breakout: "
                 "a momentum candle, a volatility squeeze that expands, and a jump in volume. Each comes with "
                 "clear conditions, an entry trigger, a stop and a 2R target, with example numbers for the "
                 "momentum and squeeze breakouts. Includes a low-volume breakout that fails, when to skip, a "
                 "checklist and a quiz. Indicators lag and no filter works every time."),
        objectives=["Momentum, volatility and volume: what each adds",
                    "The momentum breakout, with example numbers",
                    "The volatility squeeze breakout, with example numbers",
                    "What volume confirmation looks like",
                    "A low-volume breakout that fails",
                    "When to skip, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="BREAKOUTS WITH FUEL", noise=0.015,
                 path=_MO_PATH, volume=True, vol=[[20, 2.6]],
                 marks=[dict(_MO_RES, phase=1)],
                 segs=[
                     dict(upto=20, phase=1,
                          say="Price has hit this ceiling twice. Every breakout trader is watching it. But most "
                              "breaks of a level like this go nowhere."),
                     dict(upto=21, phase=1,
                          say="Now look at this candle. It's huge, it closes near its high, and the volume bar "
                              "underneath is the tallest on the chart. That's a breakout with fuel."),
                     dict(upto=30, phase=1,
                          say="In this lesson you'll learn three ways traders add evidence to a breakout: "
                              "momentum, volatility and volume, each with an entry, a stop and a target."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what momentum, volatility and volume each tell you about a breakout.",
                     show="What each one adds"),
                dict(say="Then the momentum breakout, with a worked example.", show="The momentum breakout"),
                dict(say="Next, the volatility squeeze breakout, with its own worked example.",
                     show="The squeeze breakout"),
                dict(say="Then volume confirmation, and a low-volume breakout that fails.",
                     show="Volume confirmation, and a failure"),
                dict(say="And finally, when to skip, a checklist, and a quiz.", show="When to skip, and a quiz"),
            ]),
            dict(id="three", chapter="Three kinds of fuel", kind="compare", heading="Three kinds of fuel",
                 cols=["", "Momentum", "Volatility", "Volume"],
                 rows=[["Looks at", "Size of the break candle", "Quiet, then expansion", "Shares or contracts traded"],
                       ["Good sign", "Big body, close near end", "Tight range breaks", "Well above average"],
                       ["Entry", "On the candle's close", "Stop order past range", "On the confirmed close"],
                       ["Main risk", "Chasing, wide stop", "False break, slippage", "Spikes from news"]],
                 segs=[
                     dict(rows=0, say="All three are filters for the breakouts you learned earlier in this series. "
                                      "They don't replace the level. They add evidence."),
                     dict(rows=1, say="Momentum looks at the breakout candle itself. Volatility looks at a quiet "
                                      "period that suddenly expands. Volume looks at how much was traded."),
                     dict(rows=2, say="The good signs: a big body that closes near its end, a tight range that "
                                      "breaks, and volume well above its recent average."),
                     dict(rows=3, say="The entries differ. Momentum enters on the candle's close. Squeeze traders "
                                      "often use a stop order just past the range. Volume traders wait for the "
                                      "close, then check the bar."),
                     dict(rows=4, say="And each has a main risk: chasing with a wide stop, a false break with "
                                      "slippage, or a volume spike caused by news that fades."),
                 ]),
            dict(id="mo_candle", chapter="A momentum candle", kind="anatomy", heading="Momentum or not?",
                 candles=[dict(o=0.30, h=0.88, l=0.27, c=0.85, name="MOMENTUM"),
                          dict(o=0.45, h=0.85, l=0.42, c=0.55, name="WEAK BREAK")],
                 segs=[
                     dict(upto=1, tags=["body"],
                          say="What makes a momentum candle? First, a big body, clearly bigger than the candles "
                              "before it. Many traders want at least about twice the recent average size."),
                     dict(upto=1, tags=["body", "close"],
                          say="Second, it closes near its high, with only a small upper wick. Buyers were still "
                              "pushing when the candle ended."),
                     dict(upto=2, tags=["1:upper wick"],
                          say="Compare this one. It also poked above the level, but it left a long upper wick, and "
                              "a small body."),
                     dict(upto=2, tags=["1:upper wick", "1:close"],
                          say="Sellers pushed most of the move back before the close. That's not momentum. It's a "
                              "warning that the break may fail."),
                 ]),
            dict(id="mo_rules", chapter="Momentum conditions", kind="flow", heading="Momentum breakout conditions",
                 nodes=[("Level", "Drawn in advance"), ("Big candle", "About 2x average"),
                        ("Strong close", "Near the high"), ("Enter", "On the close"), ("Plan", "Stop, size, 2R")],
                 segs=[
                     dict(upto=0, say="Here's the momentum breakout, in order. First, a clear level drawn before "
                                      "the break, like a resistance that held twice."),
                     dict(upto=1, say="Second, a candle breaks it with a body much bigger than recent candles."),
                     dict(upto=2, say="Third, it closes near its high, clearly beyond the level."),
                     dict(upto=3, say="Fourth, the entry is on that candle's close. Strong breaks often don't come "
                                      "back for a retest, so this setup doesn't wait for one."),
                     dict(upto=4, say="Fifth, the stop. A common choice is just below the middle of the momentum "
                                      "candle. If price falls back that far, the momentum is gone. Then size from "
                                      "the stop, and target 2 R."),
                     dict(upto=4, note="Big candle + strong close, or no trade.",
                          say="A wider choice is a stop below the candle's low. It's safer from noise, but it "
                              "means a smaller position for the same risk."),
                 ]),
            dict(id="mo_worked", chapter="Worked example: momentum", kind="pattern", fixed=True, noise=0.015,
                 path=_MO_PATH,
                 panel=["Candle 58 to 70", "Buy 70", "Stop 63, risk 7", "Size: 30 shares", "Target 84 (2R)"],
                 marks=[dict(_MO_RES, phase=1),
                        dict(kind="arrow", at=20, where="low", text="OPEN 58", dx=-5, dy=0.12, color="muted",
                             phase=1),
                        dict(kind="hline", y=0.70, x0=19, label="BUY 70", color="entry", phase=2),
                        dict(kind="hline", y=0.63, x0=19, label="STOP 63", color="stop", phase=3),
                        dict(kind="hline", y=0.84, x0=19, label="TARGET 84", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=21, phase=1, step=0,
                          say="These are made-up teaching numbers, not a real trade. Resistance is at 60. The "
                              "momentum candle opens at 58 and closes at 70, far bigger than the candles before it."),
                     dict(upto=21, phase=2, step=1,
                          say="The trader buys on the close, at 70."),
                     dict(upto=21, phase=3, step=2,
                          say="The middle of the candle is halfway between 58 and 70, which is 64. The stop goes "
                              "just below it, at 63. The risk is 70 minus 63, which is 7 per share."),
                     dict(upto=21, phase=4, step=3,
                          say="Risking 210 dollars, the size is 210 divided by 7, which is 30 shares."),
                     dict(upto=21, phase=5, step=4,
                          say="A 2 R target is 2 times 7, which is 14 above the entry. 70 plus 14 is 84."),
                     dict(upto=30, phase=5, step=4,
                          say="In this example, price reached 84, about 420 dollars before costs. Notice the entry "
                              "was 10 above the level. Momentum entries always buy higher, which is why the stop "
                              "can't be below the old resistance without shrinking the size a lot."),
                 ]),
            dict(id="squeeze", chapter="What is a squeeze?", kind="cards", fixed=True,
                 heading="What is a volatility squeeze?", segs=[
                     dict(say="Now volatility. Volatility simply means how much price is moving.", show=None),
                     dict(say="Markets tend to swing between quiet periods and busy periods. A very quiet period, "
                              "where the candles get small and the range gets tight, is often called a squeeze.",
                          show="SQUEEZE: small candles, a tight range"),
                     dict(say="Traders measure it in different ways. One common tool is Bollinger Bands, often "
                              "set to 20 candles and 2 standard deviations. When the bands pinch together, "
                              "volatility is low.", show="Bollinger Bands: often 20 and 2"),
                     dict(say="Another is the average true range, or ATR, often set to 14 candles. A falling ATR "
                              "means smaller candles. Check your platform's settings for both.",
                          show="ATR: often 14. Check your platform."),
                     dict(say="The idea is that quiet periods often end with a burst of movement. A squeeze does "
                              "not tell you the direction. It only says a bigger move may be coming.",
                          show="A squeeze doesn't tell you the direction"),
                     dict(say="And like all indicators, bands and ATR lag. You can often see a squeeze just by "
                              "looking at the candles.", show="They lag. The candles show it too."),
                 ]),
            dict(id="sq_chart", chapter="Squeeze, step by step", kind="pattern", noise=0.015, path=_SQ_PATH,
                 panel=["Wide swings", "Bands pinch", "Tight range", "Break", "Expansion"],
                 marks=_bands(phases=(2, 3, 5)) +
                       [dict(_SQ_BOX, phase=3),
                        dict(kind="arrow", at=25, where="high", text="BREAK", dx=-5, dy=0.14, color="up",
                             phase=4)],
                 segs=[
                     dict(upto=13, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. Early on, price swings widely up "
                              "and down."),
                     dict(upto=19, phase=2, step=1,
                          say="These bands show how much price has been moving. As the swings shrink, the bands "
                              "pinch closer together."),
                     dict(upto=25, phase=3, step=2,
                          say="Now the candles are small, and price is stuck in a tight range. That's the squeeze. "
                              "Mark its high and its low."),
                     dict(upto=26, phase=4, step=3,
                          say="Then one strong candle breaks out of the tight range. Quiet has turned into "
                              "movement."),
                     dict(upto=35, phase=5, step=4,
                          say="The bands open up, and in this example the expansion carried price much higher. It "
                              "could just as easily have broken down. That's why the plan works the same both ways."),
                 ]),
            dict(id="sq_worked", chapter="Worked example: squeeze", kind="pattern", fixed=True, noise=0.015,
                 path=_SQ_PATH,
                 panel=["Range 48 to 55", "Buy-stop 56", "Stop 47, risk 9", "Size: 30 shares", "Target 74 (2R)"],
                 marks=[dict(_SQ_BOX, phase=1),
                        dict(kind="hline", y=0.56, x0=17.5, label="BUY-STOP 56", color="entry", phase=2),
                        dict(kind="hline", y=0.47, x0=17.5, label="STOP 47", color="stop", phase=3),
                        dict(kind="hline", y=0.74, x0=17.5, label="TARGET 74", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=25, phase=1, step=0,
                          say="Now example numbers, made up for teaching. The squeeze runs from a low of 48 to a "
                              "high of 55."),
                     dict(upto=25, phase=2, step=1,
                          say="The trader places a buy-stop order at 56, just above the range. It only fills if "
                              "price breaks out upward."),
                     dict(upto=25, phase=3, step=2,
                          say="The stop goes just below the range, at 47. The risk is 56 minus 47, which is 9 per "
                              "share. A tight range keeps that number small."),
                     dict(upto=25, phase=4, step=3,
                          say="Risking 270 dollars, the size is 270 divided by 9, which is 30 shares."),
                     dict(upto=26, phase=5, step=4,
                          say="A 2 R target is 2 times 9, which is 18 above the entry. 56 plus 18 is 74. Here the "
                              "breakout candle fills the order."),
                     dict(upto=35, phase=5, step=4,
                          say="In this example, price reached 74, about 540 dollars before costs. In fast breaks a "
                              "stop order can fill a little worse than planned, which is called slippage. Some "
                              "traders place a sell-stop under the range too, and cancel the other once one "
                              "fills."),
                 ]),
            dict(id="volume", chapter="Volume confirmation", kind="cards", fixed=True,
                 heading="Volume confirmation", segs=[
                     dict(say="Now volume. Volume is how many shares or contracts traded during each candle. It "
                              "appears as bars under the price.", show=None),
                     dict(say="The idea is simple. A real breakout usually needs many traders to agree. That "
                              "often shows up as a volume bar much taller than recent bars.",
                          show="Real breaks often come with high volume"),
                     dict(say="A common rule of thumb is volume of about one and a half to two times the average of "
                              "the last 20 candles. Many platforms can draw that average for you.",
                          show="Rule of thumb: about 1.5 to 2x average"),
                     dict(say="A breakout on low volume tends to be less convincing. Fewer traders are pushing it, "
                              "so it can fade more easily.", show="Low-volume breaks fade more easily"),
                     dict(say="Volume isn't perfect. News can create huge volume in both directions, and some "
                              "markets, like spot forex, don't show one central volume figure.",
                          show="News spikes. Some markets lack central volume."),
                 ]),
            dict(id="vol_chart", chapter="A volume-confirmed break", kind="pattern", noise=0.015, path=_MO_PATH,
                 volume=True, vol=[[20, 2.6]],
                 panel=["Resistance", "Normal volume", "Break + spike", "Close confirms", "Follow-through"],
                 marks=[dict(_MO_RES, phase=1),
                        dict(kind="arrow", at=20, where="high", text="VOLUME SPIKE", dx=-6, dy=0.10, color="up",
                             phase=3)],
                 segs=[
                     dict(upto=12, phase=1, step=0,
                          say="Here's the same illustrative chart, with volume bars underneath. Resistance held "
                              "twice."),
                     dict(upto=20, phase=2, step=1,
                          say="While price is under the level, volume is ordinary. Nothing special is happening."),
                     dict(upto=21, phase=3, step=2,
                          say="Then the breakout candle comes with the tallest volume bar on the chart. Many "
                              "traders acted at the same time."),
                     dict(upto=21, phase=4, step=3,
                          say="Momentum and volume agree: a big candle, a strong close, and heavy volume. Two "
                              "pieces of evidence instead of one."),
                     dict(upto=30, phase=5, step=4,
                          say="In this example, the move followed through. More evidence doesn't make a trade "
                              "safe. It makes it a little better informed."),
                 ]),
            dict(id="failed", chapter="A low-volume failure", kind="pattern", noise=0.015, path=_MO_FAKE,
                 volume=True, vol=[[20, 0.45], [21, 0.35]],
                 marks=[dict(_MO_RES, phase=1),
                        dict(kind="arrow", at=20, where="high", text="LOW VOLUME", dx=-6, dy=0.10, color="accent",
                             phase=2),
                        dict(kind="arrow", at=23, where="low", text="BACK BELOW", dx=5, dy=0.10, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=20, phase=1, label="SAME LEVEL",
                          say="Now an honest example of a breakout that fails. Illustrative only. Same resistance, "
                              "same approach."),
                     dict(upto=22, phase=2, label="A WEAK BREAK",
                          say="A candle closes just above the level. But its body is small, and the volume bar is "
                              "short. Few traders are behind it."),
                     dict(upto=24, phase=3, label="BACK BELOW",
                          say="Price falls straight back under resistance. Anyone who bought that break is now "
                              "losing."),
                     dict(upto=33, phase=3, label="FAILED",
                          say="Then it slides much lower. The filters were warning us: small body, low volume. In "
                              "this lesson's rules, there was no trade at all."),
                     dict(upto=33, phase=3, label="FAILED",
                          say="But be honest with yourself. Sometimes low-volume breakouts work, and "
                              "high-volume ones fail. Filters shift the odds a little. They never remove risk."),
                 ]),
            dict(id="skip", chapter="When to skip it", kind="cards", heading="When to skip it", segs=[
                dict(say="Here's when to leave these breakouts alone.", show=None),
                dict(say="Skip a momentum candle that's so big the stop would be far too wide for your account.",
                     show="✗  A candle so big the stop is too wide"),
                dict(say="Skip the third or fourth huge candle in a row. By then, the move may be tired, and you're "
                         "chasing.", show="✗  Late, after several huge candles"),
                dict(say="Be careful when the volume spike comes from scheduled news. It can reverse just as fast.",
                     show="✗  Volume from a news spike"),
                dict(say="Skip a squeeze that sits in the middle of nowhere, with a big level just beyond it.",
                     show="✗  A big level right beyond the squeeze"),
                dict(say="And skip breakouts with no clear level at all. Fuel without a level is just a big "
                         "candle.", show="✗  No clear level"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A breakout fuel checklist",
                 nodes=[("Level?", "Drawn first"), ("Momentum?", "Big body, close"), ("Volume?", "Above average"),
                        ("Stop?", "Mid-candle or range"), ("Size?", "From the stop")],
                 segs=[
                     dict(upto=0, say="Here's a checklist. First, is there a clear level or tight range, drawn "
                                      "before the break?"),
                     dict(upto=1, say="Second, does the breakout candle have momentum: a big body and a close near "
                                      "its end?"),
                     dict(upto=2, say="Third, if your market shows volume, is it clearly above its recent average?"),
                     dict(upto=3, say="Fourth, where's the stop: below the middle of the momentum candle, or beyond "
                                      "the squeeze range?"),
                     dict(upto=4, say="And fifth, did you size the trade from that stop, with room for 2 R?"),
                     dict(upto=4, note="Level first. Fuel second. Size always.",
                          say="Level first, fuel second, and size always. Test it on past charts and in a demo "
                              "account before using real money. This is education, not financial advice."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which breakout candle shows the most momentum?",
                          options=["Big body, close near the high", "Long upper wick, small body",
                                   "A tiny candle"], answer=0, tag="MOMENTUM?"),
                     dict(text="The candles get small and the bands pinch together. What is it called?",
                          options=["A squeeze", "A trend", "A gap"], answer=0,
                          pattern=dict(path=_SQ_PATH, noise=0.015, upto=25, phase=1, reveal_upto=25,
                                       reveal_phase=2, marks=_bands(upto=24) + [dict(_SQ_BOX, phase=2)])),
                     dict(text="Candle opens 58, closes 70. Stop just below the middle. Where is the middle?",
                          options=["62", "64", "66"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which breakout candle shows the most momentum? A, a big body "
                             "with a close near the high. B, a long upper wick and a small body. Or C, a tiny "
                             "candle.",
                          "The answer is A.",
                          "A big body closing near its high shows buyers pushing right to the end. A long upper "
                          "wick shows sellers pushing back.") +
                       _q(1, "Question two. The candles get small, and the bands pinch together. What is that called? "
                             "A, a squeeze. B, a trend. Or C, a gap.",
                          "The answer is A, a squeeze.",
                          "Low volatility often comes before a bigger move. But the squeeze doesn't tell you which "
                          "way.") +
                       _q(2, "Question three. These are example numbers. A momentum candle opens at 58 and closes at "
                             "70. Where is its middle? A, 62. B, 64. Or C, 66.",
                          "The answer is B, 64.",
                          "Halfway between 58 and 70 is 64. A stop just below it, at 63, gives a risk of 7.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Momentum, volatility and volume are filters. They add evidence to a level, never replace "
                         "it.", show="Filters add evidence to a level"),
                dict(say="A momentum breakout enters on the close of a big candle, with the stop below its middle.",
                     show="Momentum: big candle, stop below the middle"),
                dict(say="A squeeze breakout uses a stop order past a tight range, with the stop on the other side.",
                     show="Squeeze: stop order past a tight range"),
                dict(say="Volume well above average tends to support a breakout. Low volume is a warning.",
                     show="High volume supports. Low volume warns."),
                dict(say="Indicators lag, filters fail sometimes, and the size always comes from the stop.",
                     show="They lag. Size from the stop."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll switch from breakouts to ranges: mean reversion and "
                         "range scalping.", show="Next: Mean Reversion and Range Scalping"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding ten squeezes on past "
                         "charts, and noting which way each one broke.", show="Practice: find 10 squeezes"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
}
