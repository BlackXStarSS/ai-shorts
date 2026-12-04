"""lessons_part_b6.py - B-56 .. B-58 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

# ShinobiMaster Two-Candle Range Breakout, lessons 5-7 (B-56, B-57, B-58).
# Every waypoint chart below was checked over 400 random seeds with the real patterns.build():
# green + red pair, R = highest wick of the pair, S = lowest wick, breakout body >= 50% outside,
# retest wick reaches the level, stop/target hit on the candle the narration names.
# Chart units: R = 0.60, S = 0.40 (bull coordinates; dir="bear" flips the picture).

TC = "ShinobiMaster Two-Candle Method"
_HIDDEN = dict(o=0.5, h=0.5, l=0.5, c=0.5)   # never shown (upto <= 4): keeps the 4th name clear of the corner note


def _rs(x0=9.6, ph=1):
    """R and S lines starting at the pair (labels swap automatically on bear charts)."""
    return [dict(kind="hline", y=0.60, x0=x0, label=["R", "S"], phase=ph),
            dict(kind="hline", y=0.40, x0=x0, label=["S", "R"], phase=ph)]


# BUY, Stop A trade, no retest, 1:1 target hit on candle 18. Breakout = candle 14 (opens 0.50, closes 0.78).
_BUY_A = [[0, 0.36], [3, 0.50], [5, 0.40], [7, 0.47], [9, 0.48], [10, 0.60], [11, 0.40], [12, 0.46], [13, 0.50],
          [14, 0.78], [15, 0.86], [16, 0.80], [18, 1.12], [20, 1.00], [22, 1.06], [24, 0.98]]
# BUY, Stop B trade: breakout 14, retest 15 (low 0.592, closes above R), target reached on candle 16.
_BUY_B = [[0, 0.44], [2, 0.52], [4, 0.45], [6, 0.55], [8, 0.47], [9, 0.50], [10, 0.60], [11, 0.40], [12, 0.47],
          [13, 0.52], [14, 0.76], [15, 0.592], [16, 0.80], [17, 0.74], [19, 0.90], [21, 0.82], [23, 0.88]]
# Failed BUY, Stop A trade: breakout 14, candle 15 goes higher (no retest), candle 17 hits the stop.
_FAIL_A = [[0, 0.34], [2, 0.46], [4, 0.38], [6, 0.52], [8, 0.44], [9, 0.49], [10, 0.60], [11, 0.40], [12, 0.46],
           [13, 0.50], [14, 0.78], [15, 0.84], [16, 0.62], [17, 0.44], [18, 0.52], [20, 0.36], [22, 0.46],
           [24, 0.40]]
# Failed SELL (dir="bear"), Stop B trade: breakout 14, retest 15, small bounce 16, candle 17 hits the stop.
_FAIL_B = [[0, 0.47], [2, 0.53], [4, 0.45], [6, 0.56], [8, 0.46], [9, 0.50], [10, 0.60], [11, 0.40], [12, 0.47],
           [13, 0.52], [14, 0.76], [15, 0.592], [16, 0.64], [17, 0.48], [18, 0.56], [20, 0.42], [22, 0.50],
           [24, 0.44]]

_BUY_A_MARKS = _rs() + [
    dict(kind="text", x=10.5, y=0.33, text="PAIR", color="muted", size=20, phase=1),
    dict(kind="point", at=14, where="high", label="BREAKOUT", phase=2),
    dict(kind="hline", y=0.78, x0=13.6, label="ENTRY", color="entry", phase=3),
    dict(kind="hline", y=0.48, x0=13.6, label="STOP A", color="stop", phase=3),
    dict(kind="hline", y=1.08, x0=13.6, label="1:1 TARGET", color="target", dashed=True, phase=4),
    dict(kind="measure", x=25.5, y0=0.48, y1=0.78, label="RISK", phase=4),
    dict(kind="measure", x=25.5, y0=0.78, y1=1.08, label="REWARD", phase=4),
]
_BUY_B_MARKS = _rs() + [
    dict(kind="point", at=14, where="high", label="BREAKOUT", phase=2, until=5),
    dict(kind="point", at=15, where="low", phase=3),
    dict(kind="arrow", at=15, where="low", text="RETEST", dx=3.4, dy=0.16, color="accent", phase=3),
    dict(kind="arrow", at=15, where="close", text="ENTRY", dx=3.6, dy=-0.12, color="entry", phase=4),
    dict(kind="hline", y=0.557, x0=14.6, label="STOP B", color="stop", phase=4),
    dict(kind="point", at=16, where="high", label="1:1 HIT", color="target", phase=5),
]
_FAIL_A_MARKS = _rs() + [
    dict(kind="point", at=14, where="high", label="BREAKOUT", circle=False, phase=2),
    dict(kind="hline", y=0.78, x0=13.6, label="ENTRY", color="entry", phase=2),
    dict(kind="hline", y=0.48, x0=13.6, label="STOP A", color="stop", phase=2),
    dict(kind="hline", y=1.08, x0=13.6, label="1:1 TARGET", color="target", dashed=True, phase=2),
    dict(kind="point", at=17, where="low", label="STOP HIT", color="stop", phase=4),
]
_FAIL_B_MARKS = _rs() + [
    dict(kind="point", at=14, where="high", label="BREAKOUT", phase=2),
    dict(kind="point", at=15, where="low", phase=3),
    dict(kind="arrow", at=15, where="close", text="ENTRY", dx=3.6, dy=-0.12, color="entry", phase=3),
    dict(kind="hline", y=0.557, x0=14.6, label="STOP B", color="stop", phase=3),
    dict(kind="point", at=17, where="low", label="STOP HIT", color="stop", phase=4),
]

# ---- B-57 charts
# Late on a Stop A BUY: breakout 14 closes 0.78; candles 15-16 run away; you arrive at the close of candle 16.
_LATE_A = [[0, 0.36], [3, 0.50], [5, 0.40], [7, 0.47], [9, 0.48], [10, 0.60], [11, 0.40], [12, 0.46], [13, 0.50],
           [14, 0.78], [15, 0.88], [16, 0.97], [17, 0.90], [19, 1.12], [21, 1.02], [23, 1.08]]
# Late on a Stop B SELL (dir="bear"): breakout 14, retest 15 closes back below S, candles 16-17 run away.
_LATE_B = [[0, 0.45], [2, 0.53], [4, 0.44], [6, 0.55], [8, 0.47], [9, 0.50], [10, 0.60], [11, 0.40], [12, 0.47],
           [13, 0.52], [14, 0.76], [15, 0.592], [16, 0.70], [17, 0.84], [18, 0.80], [20, 0.94], [22, 0.86],
           [24, 0.92]]
_LATE_A_MARKS = _rs() + [
    dict(kind="point", at=14, where="high", label="BREAKOUT", circle=False, phase=2),
    dict(kind="hline", y=0.78, x0=13.6, label="PLANNED ENTRY", color="entry", phase=2),
    dict(kind="hline", y=0.48, x0=13.6, label="STOP A", color="stop", phase=2),
    dict(kind="hline", y=1.08, x0=13.6, label="1:1 TARGET", color="target", dashed=True, phase=2),
    dict(kind="arrow", at=16, where="close", text="YOU ARRIVE", dx=4.2, dy=-0.05, color="accent", phase=3),
]
_LATE_B_MARKS = _rs() + [
    dict(kind="point", at=14, where="high", label="BREAKOUT", circle=False, phase=2),
    dict(kind="point", at=15, where="low", phase=3),
    dict(kind="arrow", at=15, where="low", text="RETEST CLOSED", dx=4.4, dy=0.10, color="accent", phase=3),
    dict(kind="arrow", at=17, where="close", text="YOU ARRIVE", dx=4.0, dy=-0.10, color="entry", phase=4),
    dict(kind="text", x=27.5, y=0.70, text="NO TRADE", color="stop", size=30, phase=5),
]
_NO_RETEST_MARKS = _rs() + [
    dict(kind="point", at=14, where="high", label="BREAKOUT", phase=2),
    dict(kind="arrow", at=15, where="low", text="NO RETEST", dx=4.5, dy=0.04, color="accent", phase=3),
    dict(kind="text", x=26.5, y=0.72, text="STOP B:\nNO TRADE", color="stop", size=26, phase=4),
]

# ---- B-58 charts
_EMA_C, _VWAP_C = "#a78bfa", "#e879f9"


def _line(pts, color, label=None, ph=1):
    """A drawn indicator-style line (illustration only, not calculated from the candles)."""
    out = [dict(kind="seg", x0=a[0], y0=a[1], x1=b[0], y1=b[1], color=color, phase=ph)
           for a, b in zip(pts, pts[1:])]
    if label:
        out[-1]["label"] = label
    return out


# BUY above a rising EMA-style line (line stays under every candle low; checked over 400 seeds).
_EMA_BUY = [[0, 0.12], [2, 0.22], [4, 0.18], [6, 0.32], [8, 0.30], [9, 0.48], [10, 0.60], [11, 0.40], [12, 0.46],
            [13, 0.50], [14, 0.78], [15, 0.86], [16, 0.80], [18, 1.12], [20, 1.00], [22, 1.06], [24, 0.98]]
_EMA_BUY_LINE = [(0, 0.04), (6, 0.16), (11, 0.32), (16, 0.46), (24, 0.72)]
# A SELL breakout (pair R 0.70 / S 0.55, red breakout 14 closes 0.44) while price is still above a rising line.
# Stop A (0.62) is hit on candle 17.
_EMA_SELL = [[0, 0.20], [3, 0.38], [5, 0.33], [8, 0.52], [9, 0.62], [10, 0.70], [11, 0.55], [12, 0.64], [13, 0.60],
             [14, 0.44], [15, 0.40], [16, 0.58], [17, 0.72], [19, 0.86], [21, 0.80], [23, 0.94]]
_EMA_SELL_LINE = [(0, 0.08), (8, 0.28), (14, 0.36), (24, 0.62)]
# SELL below a VWAP-style line: _BUY_A drawn with dir="bear" (bull-coordinate line under every low).
_VW_LINE = [(0, 0.26), (10, 0.33), (16, 0.44), (24, 0.62)]
# Multi-timeframe: 32 fifteen-minute candles = 8 one-hour bars. With 30 candles the last hour is still
# forming and looks green; once candles 30-31 close, that hour closes red (checked over 400 seeds).
_MTF = [[0, 0.20], [2, 0.26], [3, 0.24], [5, 0.32], [7, 0.30], [9, 0.40], [11, 0.37], [13, 0.45], [15, 0.42],
        [17, 0.50], [19, 0.47], [21, 0.55], [23, 0.52], [25, 0.58], [27, 0.60], [28, 0.66], [29, 0.70], [30, 0.58],
        [31, 0.50]]

_EMA_BUY_MARKS = _rs() + _line(_EMA_BUY_LINE, _EMA_C, "EMA", 1) + [
    dict(kind="text", x=4.0, y=0.03, text="EMA-STYLE LINE (DRAWN)", color=_EMA_C, size=18, phase=1),
    dict(kind="point", at=14, where="high", label="BREAKOUT", phase=2),
    dict(kind="text", x=8.0, y=0.80, text="FILTER: BUY OK", color="target", size=28, phase=3),
]
_EMA_SELL_MARKS = [dict(kind="hline", y=0.70, x0=9.6, label="R", phase=1),
                   dict(kind="hline", y=0.55, x0=9.6, label="S", phase=1)] + \
    _line(_EMA_SELL_LINE, _EMA_C, None, 1) + [
    dict(kind="text", x=7.0, y=0.10, text="EMA-STYLE LINE (DRAWN)", color=_EMA_C, size=18, phase=1),
    dict(kind="point", at=14, where="low", label="SELL BREAKOUT", phase=2),
    dict(kind="text", x=20.5, y=0.28, text="FILTER: SKIP", color="stop", size=28, phase=2),
    dict(kind="hline", y=0.62, x0=13.6, x1=19.5, label="STOP A", color="stop", dashed=True, phase=3),
]
_VW_MARKS = _rs() + _line(_VW_LINE, _VWAP_C, "VWAP", 1) + [
    dict(kind="point", at=14, where="high", label="SELL BREAKOUT", phase=2),
    dict(kind="hline", y=0.78, x0=13.6, label="ENTRY", color="entry", phase=3),
    dict(kind="hline", y=0.48, x0=13.6, label="STOP A", color="stop", phase=3),
    dict(kind="hline", y=1.08, x0=13.6, label="1:1 TARGET", color="target", dashed=True, phase=3),
]
_MTF_MARKS = [
    dict(kind="zone", y0=0.40, y1=0.68, x0=23.5, x1=27.5, label="CLOSED", color="target", phase=2),
    dict(kind="zone", y0=0.45, y1=0.80, x0=27.5, x1=31.5, label="FORMING", color="accent", phase=2, until=3),
    dict(kind="zone", y0=0.45, y1=0.80, x0=27.5, x1=31.5, label="NOW CLOSED RED", color="stop", phase=3),
]

LESSONS = {
    # ------------------------------------------------------------------ B-56  (topics 429, 430, 431)
    "b56_one_to_one_target_failed": dict(
        code="B-56", track="B", topics=[429, 430, 431], playlist=TC,
        title="The 1:1 Target and Failed Setups",
        titles=["The 1:1 Target and Failed Setups | ShinobiMaster Two-Candle Method (Lesson 5)",
                "1:1 Reward-to-Risk on NQ, MNQ and Gold: Worked BUY and SELL Examples",
                "Two-Candle Range Breakout: 1:1 Targets, Break-Even Win Rate and Losing Trades"],
        thumb=("THE 1:1", "TARGET", "+ FAILED SETUPS"),
        thumb_tag="TWO-CANDLE 5",
        thumb_setup="breakout_retest",
        panel_tag="TWO-CANDLE\nlesson 5",
        level="ShinobiMaster Two-Candle Method - lesson 5",
        seo_setup="breakout_retest",
        extra_tags=["1:1 reward to risk", "one to one target trading", "two candle range breakout",
                    "nq futures breakout strategy", "mnq day trading", "gold futures breakout",
                    "break even win rate", "failed breakout trade", "shinobimaster two candle method"],
        hashtags=["#daytrading", "#futurestrading", "#riskmanagement", "#priceaction"],
        summary=("Lesson 5 of the ShinobiMaster Two-Candle Method. You learn how the 1:1 target is worked out for "
                 "the Stop A and Stop B trade, for BUYs and SELLs, with example numbers on NQ, MNQ, GC and MGC. "
                 "We show why a 1:1 target needs a win rate above 50% once costs are included, and walk through "
                 "a failed BUY and a failed SELL honestly. The method has not been independently backtested; "
                 "test it on past charts or a demo account first. Education only, not financial advice."),
        objectives=["What a 1:1 reward-to-risk target means",
                    "The 1:1 maths for Stop A and Stop B trades",
                    "A worked BUY and a mirrored SELL on NQ and MNQ",
                    "A gold example on GC and MGC",
                    "Why break-even is 50% before costs and higher after",
                    "A failed BUY and a failed SELL, and why losses are normal"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="One trade, one plan",
                 path=_BUY_A, noise=0.02, marks=_BUY_A_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Every trade in the ShinobiMaster Two-Candle Method has its exit decided before you "
                              "click. Here's an illustrative example, made-up prices, with the range drawn in."),
                     dict(upto=15, phase=2,
                          say="A green candle breaks out above R, with most of its body outside the range."),
                     dict(upto=15, phase=3,
                          say="The entry is at its close, and the stop sits a few ticks under its low. Now one "
                              "question is left. Where do you take profit?"),
                     dict(upto=25, phase=4,
                          say="The answer is the one to one target. The reward is the same size as the risk. In "
                              "this lesson you'll learn the maths, the real break-even win rate, and what failed "
                              "setups look like."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="This is lesson five of the ShinobiMaster Two-Candle Method. Here's the plan.", show=None),
                dict(say="First, what one to one reward-to-risk means, in plain words.",
                     show="What a 1:1 target means"),
                dict(say="Then the maths for both trade types, Stop A and Stop B, with a worked BUY example.",
                     show="1:1 maths for Stop A and Stop B"),
                dict(say="The same example mirrored for a SELL, plus one example on gold futures.",
                     show="A mirrored SELL, and a gold example"),
                dict(say="Then the honest part: why one to one needs a win rate above fifty percent once costs "
                         "are counted.", show="Break-even: 50% before costs, more after"),
                dict(say="And finally a failed BUY and a failed SELL, because losing trades are part of every "
                         "method.", show="A failed BUY and a failed SELL"),
            ]),
            dict(id="oneone", chapter="What 1:1 means", kind="risk", fixed=True,
                 rows=["Entry: $100.00", "Stop: $99.00",
                       "Risk: $1.00 = 1R", "1:1 target: $100 + $1 = $101.00",
                       "BUY: target = entry + (entry - stop)", "SELL: target = entry - (stop - entry)"],
                 segs=[
                     dict(stage=0, rows=0,
                          say="In the earlier lessons you learned the range, the fifty percent body rule, the "
                              "retest, and where Stop A and Stop B go. Now, the target."),
                     dict(stage=2, rows=3,
                          say="Simple example numbers first. You buy at one hundred dollars, with a stop at ninety "
                              "nine. The distance from entry to stop is your risk, one dollar. We call it one R."),
                     dict(stage=3, rows=4,
                          say="A one to one target sits the same distance on the other side: one hundred and one. "
                              "Win, and you make one R. Lose, and you lose one R."),
                     dict(stage=3, rows=6,
                          say="For a BUY, the target is the entry plus the risk. For a SELL, the stop is above, so "
                              "the target is the entry minus the risk. Stop A and Stop B trades both use this one to "
                              "one target, and these prices are before fees."),
                 ]),
            dict(id="buyex", chapter="Worked BUY example", kind="anatomy", fixed=True,
                 heading="Worked BUY on NQ / MNQ",
                 candles=[dict(o=0.25, h=0.55, l=0.20, c=0.50, name="GREEN"),
                          dict(o=0.50, h=0.60, l=0.25, c=0.30, name="RED"),
                          dict(o=0.50, h=0.90, l=0.45, c=0.85, name="BREAKOUT"),
                          dict(o=0.85, h=0.925, l=0.575, c=0.70, name="RETEST"), _HIDDEN],
                 segs=[
                     dict(upto=2, tags=["1:high", "0:low"],
                          say="Now the worked example from the owner's rules, on NQ or MNQ, with example numbers. "
                              "R, the highest wick of the pair, is the red high, 25,014. S, the lowest wick, is the "
                              "green low, 24,998."),
                     dict(upto=3, tags=["2:body", "2:close"],
                          say="A later green candle opens at 25,010 and closes at 25,024. Its body is 14 points, "
                              "and 10 of those are above R. That's about 71 percent, more than half. A valid "
                              "breakout."),
                     dict(upto=3, tags=["2:close", "2:low"],
                          say="Stop A trade. Entry at the breakout close, 25,024. The breakout low is 25,008, and "
                              "4 ticks below that is 25,007. The risk is 17 points, or 68 ticks."),
                     dict(upto=3, tags=["2:close", "2:low"],
                          say="The one to one target is 25,024 plus 17, which is 25,041."),
                     dict(upto=4, tags=["3:low", "3:close"],
                          say="Stop B trade. The next candle dips to 25,013, at or below R, so it's a retest. It "
                              "closes at 25,018, back above R. Entry at that close, 25,018."),
                     dict(upto=4, tags=["3:low", "3:close"],
                          say="Stop B goes 4 ticks under the retest low, at 25,012. The risk is 6 points, or 24 "
                              "ticks, and the target is 25,018 plus 6, which is 25,024."),
                 ]),
            dict(id="buytable", chapter="BUY: Stop A vs Stop B", kind="compare", fixed=True,
                 heading="Worked BUY - example numbers",
                 cols=["", "Stop A trade", "Stop B trade"],
                 rows=[["Entry", "25,024 (breakout close)", "25,018 (retest close)"],
                       ["Stop", "25,007 (4 ticks under 25,008)", "25,012 (4 ticks under 25,013)"],
                       ["Risk", "17 points = 68 ticks", "6 points = 24 ticks"],
                       ["1:1 target", "25,024 + 17 = 25,041", "25,018 + 6 = 25,024"],
                       ["Risk, 1 MNQ", "17 x $2 = $34", "6 x $2 = $12"],
                       ["Risk, 1 NQ", "17 x $20 = $340", "6 x $20 = $120"]],
                 segs=[
                     dict(rows=0, say="Here are the same numbers side by side. Remember, you pick one trade type "
                                      "before the trade, and you never switch."),
                     dict(rows=3, say="Stop A enters earlier, with a stop under the breakout candle: 17 points of "
                                      "risk. Stop B enters at the retest close, with a stop under the retest candle: "
                                      "only 6 points."),
                     dict(rows=4, say="Each target is one risk away from its own entry. 25,041 for Stop A, and "
                                      "25,024 for Stop B."),
                     dict(rows=6, say="MNQ is two dollars per point, and NQ is twenty. So one MNQ risks 34 or 12 "
                                      "dollars, and one NQ risks 340 or 120. Check the CME contract page for current "
                                      "specs."),
                 ]),
            dict(id="buychart", chapter="Stop B on a chart", kind="pattern", heading="A BUY, Stop B trade",
                 path=_BUY_B, noise=0.02, marks=_BUY_B_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's a Stop B trade on an illustrative chart, made-up prices. First the pair, and "
                              "the frozen R and S lines."),
                     dict(upto=15, phase=2,
                          say="A green breakout candle closes above R, with more than half of its body outside."),
                     dict(upto=16, phase=3,
                          say="The very next candle comes back and its wick touches R. That's the retest. Its "
                              "colour doesn't matter, and here it closes back above R."),
                     dict(upto=16, phase=4,
                          say="You enter at the retest close. Stop B goes a few ticks under the retest wick. "
                              "Notice how close the stop is. The risk is small, so the target is close too."),
                     dict(upto=24, phase=5,
                          say="On the next candle, price travels one risk above the entry, and the one to one "
                              "target fills. The trade is over. What price does afterwards doesn't change it."),
                 ]),
            dict(id="sellex", chapter="Worked SELL example", kind="anatomy", fixed=True,
                 heading="Worked SELL - the mirror",
                 candles=[dict(o=0.80, h=0.85, l=0.50, c=0.55, name="RED"),
                          dict(o=0.55, h=0.80, l=0.45, c=0.75, name="GREEN"),
                          dict(o=0.55, h=0.60, l=0.15, c=0.20, name="BREAKOUT"),
                          dict(o=0.20, h=0.475, l=0.125, c=0.35, name="RETEST"), _HIDDEN],
                 segs=[
                     dict(upto=2, tags=["0:high", "1:low"],
                          say="Now the SELL, an exact mirror, with example numbers. This time the red candle comes "
                              "first. Either order is fine."),
                     dict(upto=2, tags=["0:high", "1:low"],
                          say="The red candle's high is 25,014, so R is 25,014. The green candle's low is 24,998, "
                              "so S is 24,998. The same range as before."),
                     dict(upto=3, tags=["2:body", "2:close"],
                          say="A red candle opens at 25,002 and closes at 24,988. Its body is 14 points, and 10 of "
                              "them are below S. About 71 percent. A valid SELL breakout."),
                     dict(upto=3, tags=["2:close", "2:high"],
                          say="Stop A trade. Sell at the close, 24,988. The breakout high is 25,004, and 4 ticks "
                              "above that is 25,005. The risk is 17 points."),
                     dict(upto=3, tags=["2:close", "2:high"],
                          say="For a SELL, the target is below. 24,988 minus 17 is 24,971."),
                     dict(upto=4, tags=["3:high", "3:close"],
                          say="Stop B trade. The next candle's high is 24,999, at or above S, so it's a retest. "
                              "It's green, and that's fine. It closes at 24,994, back below S."),
                     dict(upto=4, tags=["3:high", "3:close"],
                          say="Sell at 24,994. Stop B goes 4 ticks above the retest high, at 25,000. The risk is 6 "
                              "points, and the target is 24,994 minus 6, which is 24,988."),
                 ]),
            dict(id="selltable", chapter="SELL: Stop A vs Stop B", kind="compare", fixed=True,
                 heading="Worked SELL - example numbers",
                 cols=["", "Stop A trade", "Stop B trade"],
                 rows=[["Entry (sell)", "24,988 (breakout close)", "24,994 (retest close)"],
                       ["Stop", "25,005 (4 ticks over 25,004)", "25,000 (4 ticks over 24,999)"],
                       ["Risk", "17 points = 68 ticks", "6 points = 24 ticks"],
                       ["1:1 target", "24,988 - 17 = 24,971", "24,994 - 6 = 24,988"],
                       ["Risk, 1 MNQ / 1 NQ", "$34 / $340", "$12 / $120"]],
                 segs=[
                     dict(rows=0, say="And the SELL numbers in one table. The stop is above the entry, and the "
                                      "target is below it."),
                     dict(rows=3, say="The risks are the same sizes as the BUY: 17 points for Stop A, 6 points for "
                                      "Stop B."),
                     dict(rows=5, say="The targets are one risk below each entry, 24,971 and 24,988. The dollars "
                                      "match the BUY too. Direction changes. The maths doesn't."),
                 ]),
            dict(id="gold", chapter="A gold example", kind="cards", fixed=True, heading="Gold: GC and MGC",
                 page=6, segs=[
                     dict(say="Now gold futures, with example numbers, not real prices. Gold moves in ticks of ten "
                              "cents.", show=None),
                     dict(say="The pair gives R at 3,002.8 and S at 2,999.6.",
                          show="Pair: R = 3,002.8   S = 2,999.6"),
                     dict(say="A green candle opens at 3,002.0 and closes at 3,004.8. Its body is 2.8, and 2.0 of "
                              "it is above R. That's about 71 percent, so it's valid.",
                          show="Breakout: 3,002.0 to 3,004.8, 71% above R"),
                     dict(say="Stop A trade. Entry at 3,004.8. The breakout low is 3,001.6, and 4 ticks below is "
                              "3,001.2.", show="Entry 3,004.8   Stop A 3,001.2"),
                     dict(say="The risk is 3.6 dollars per ounce, which is 36 ticks. The one to one target is "
                              "3,004.8 plus 3.6, which is 3,008.4.", show="Risk 3.6 = 36 ticks   Target 3,008.4"),
                     dict(say="GC is 100 ounces, so each tick is 10 dollars: 36 ticks is 360 dollars. MGC is 10 "
                              "ounces, one dollar per tick: 36 dollars. Check CME for current specs.",
                          show="GC: 36 x $10 = $360   MGC: 36 x $1 = $36"),
                 ]),
            dict(id="breakeven", chapter="Break-even win rate", kind="compare", fixed=True,
                 heading="Break-even with a 1:1 target",
                 cols=["1 MNQ", "Win / loss", "Break-even win rate"],
                 rows=[["Stop A, no costs", "+$34 / -$34", "50%"],
                       ["Stop A, $2 costs", "+$32 / -$36", "36 / 68 = about 53%"],
                       ["Stop B, no costs", "+$12 / -$12", "50%"],
                       ["Stop B, $2 costs", "+$10 / -$14", "14 / 24 = about 58%"]],
                 segs=[
                     dict(rows=0, say="Now the honest maths. With no costs, a win and a loss are the same size, so "
                                      "you must win half your trades just to break even."),
                     dict(rows=1, say="The Stop A trade on one MNQ: win 34 dollars, or lose 34. Break even at fifty "
                                      "percent."),
                     dict(rows=2, say="Now add a made-up round number of 2 dollars per round trip for commission and "
                                      "fees. Real costs depend on your broker. A win nets 32, a loss costs 36. Divide "
                                      "the loss by the win plus the loss: about 53 percent."),
                     dict(rows=4, say="The Stop B trade: win 10, lose 14. That's about 58 percent. The same cost "
                                      "hurts more when the risk is small."),
                     dict(rows=4, say="Slippage on stops pushes it higher still. So this method only makes money if "
                                      "it wins clearly more than half the time, after costs. Nobody has proven that "
                                      "it does."),
                 ]),
            dict(id="failbuy", chapter="A failed BUY", kind="pattern", heading="A failed BUY (Stop A trade)",
                 path=_FAIL_A, noise=0.02, marks=_FAIL_A_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Now the part every honest lesson needs: setups that fail. Here's an illustrative "
                              "BUY with made-up prices, and the frozen R and S."),
                     dict(upto=15, phase=2,
                          say="A valid breakout closes above R. This trader picked a Stop A trade: entry at the "
                              "close, stop under the breakout low, target one risk above."),
                     dict(upto=16, phase=3,
                          say="The next candle goes higher and doesn't retest. With a Stop A trade, you simply stay "
                              "in."),
                     dict(upto=18, phase=4,
                          say="Then sellers take over. Price falls back through R and into the range, and hits "
                              "the stop. The trade loses one R, about 17 points in our NQ example."),
                     dict(upto=25, phase=4,
                          say="Price kept falling afterwards. The stop did its job: it kept the loss small and "
                              "planned."),
                 ]),
            dict(id="failsell", chapter="A failed SELL", kind="pattern", heading="A failed SELL (Stop B trade)",
                 path=_FAIL_B, noise=0.02, dir="bear", marks=_FAIL_B_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="And a failed SELL, again illustrative. Here the red candle comes first, then the "
                              "green one. R and S are drawn from their wicks."),
                     dict(upto=15, phase=2,
                          say="A red candle closes below S with most of its body outside the range. A valid SELL "
                              "breakout."),
                     dict(upto=16, phase=3,
                          say="This trader picked a Stop B trade. The next candle's wick reaches back up to S and "
                              "it closes below, so they sell at that close, with Stop B just above the retest wick."),
                     dict(upto=18, phase=4,
                          say="Price dips a little further, then the next candle rallies straight through the "
                              "stop. The trade loses one R, like 6 points in our example, plus costs."),
                     dict(upto=25, phase=4,
                          say="Every rule was followed, and it still lost. That is not a mistake. It's what a loss "
                              "looks like in a method with a fixed stop."),
                 ]),
            dict(id="normal", chapter="Losses are normal", kind="cards", fixed=True,
                 heading="Losses are part of the plan", segs=[
                     dict(say="Let's be very clear about losing trades.", show=None),
                     dict(say="A failed setup is not proof that you did something wrong. If you followed the rules "
                              "and kept the planned stop, a loss is a normal result.",
                          show="Rules followed + planned loss = a normal trade"),
                     dict(say="Losses also come in groups. In a simple simulation with a 55 percent win rate, nearly "
                              "two out of three runs of 100 trades had five or more losses in a row.",
                          show="Example: 55% win rate, 5 losses in a row is common"),
                     dict(say="So keep the risk per trade small. A losing streak should hurt, not end your account.",
                          show="Small risk per trade survives streaks"),
                     dict(say="This method has not been independently backtested. Nobody knows its real win rate "
                              "yet, including on your market and your hours.",
                          show="Not independently backtested. Win rate unknown."),
                     dict(say="So test it on past charts or a demo account first, and count your results honestly. "
                              "This is education only, not financial advice.",
                          show="Test on past charts or demo first"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common 1:1 mistakes", page=6,
                 segs=[
                     dict(say="Here are the mistakes that break the one to one plan.", show=None),
                     dict(say="Measuring from the wick tip instead of the close. The entry is the candle's close, "
                              "and the target is measured from there.", show="1. Measuring from the wick, not the close"),
                     dict(say="Moving the stop when price gets close to it. The ShinobiMaster rule is simple: never "
                              "move the stop mid-trade.", show="2. Moving the stop mid-trade"),
                     dict(say="Switching trade types. You chose Stop A or Stop B before the trade. You don't switch "
                              "to the other one halfway through.", show="3. Switching between Stop A and Stop B"),
                     dict(say="Stretching the target because the trade feels strong. Some traders use bigger "
                              "targets. That's not the ShinobiMaster rule, which is one to one.",
                          show="4. Stretching the target past 1:1"),
                     dict(say="And forgetting costs. A one to one method that wins exactly half the time loses "
                              "money once fees are paid.", show="5. Forgetting fees and slippage"),
                 ]),
            dict(id="practice", chapter="Practice routine", kind="flow", heading="Practise the 1:1 maths",
                 nodes=[("Find pair", "Mark R and S"), ("Breakout", "Check 50% body"),
                        ("Pick A or B", "Before the trade"), ("Write prices", "Entry, stop, target"),
                        ("Log result", "Win or loss, in R")],
                 segs=[
                     dict(upto=0, say="A practice routine for past charts. Find a green and red pair on a "
                                      "fifteen-minute chart, and mark R and S."),
                     dict(upto=1, say="Find the breakout candle, and check that half of its body is outside."),
                     dict(upto=2, say="Decide Stop A or Stop B before you look further right. Cover the future "
                                      "candles if you need to."),
                     dict(upto=3, say="Write down the entry, the stop and the one to one target, in points, ticks "
                                      "and dollars."),
                     dict(upto=4, say="Then reveal the next candles and record the result in R, after example costs. "
                                      "Fifty setups give you a first idea of the win rate. Not proof."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="SELL, Stop A trade: entry 24,988, stop 25,005. Where is the 1:1 target?",
                          options=["24,971", "25,022", "24,980"], answer=0, tag="1:1 SELL"),
                     dict(text="With a 1:1 target, what win rate do you need to break even after costs?",
                          options=["Exactly 50%", "More than 50%", "About 33%"], answer=1, tag="BREAK-EVEN"),
                     dict(text="Your BUY hit its stop, exactly as planned. What should you do?",
                          options=["Move the stop lower next time it gets close", "Take the planned loss and log it",
                                   "Switch to a Stop B trade"], answer=1,
                          pattern=dict(path=_FAIL_A, noise=0.02, marks=_FAIL_A_MARKS, upto=18, phase=4,
                                       reveal_upto=25, reveal_phase=4)),
                 ],
                 segs=(
                     _q(0, "Time for the quiz. Question one. A SELL, Stop A trade. The entry is 24,988 and the stop is "
                           "25,005. Where is the one to one target? A, 24,971. B, 25,022. Or C, 24,980.",
                        "The answer is A, 24,971.",
                        "The risk is 25,005 minus 24,988, which is 17 points. For a SELL, the target is below the "
                        "entry: 24,988 minus 17 is 24,971.")
                     + _q(1, "Question two. With a one to one target, what win rate do you need to break even after "
                             "costs? A, exactly fifty percent. B, more than fifty percent. Or C, about thirty three "
                             "percent.",
                          "The answer is B, more than fifty percent.",
                          "Fifty percent only breaks even before costs. Fees and slippage make every win a little "
                          "smaller and every loss a little bigger, so you need more than half.")
                     + _q(2, "Question three. Your BUY hit its stop, exactly as planned. What should you do? A, move "
                             "the stop lower next time it gets close. B, take the planned loss and log it. Or C, "
                             "switch to a Stop B trade.",
                          "The answer is B.",
                          "A planned loss is a normal result. Moving the stop and switching trade types both break "
                          "the ShinobiMaster rules. Log it, and look at your results over many trades.")
                 )),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", fixed=True, segs=[
                dict(say="Let's sum up.", show=None),
                dict(say="One to one means the target is as far from the entry as the stop.",
                     show="1:1: reward = risk"),
                dict(say="For a BUY, the target is the entry plus the risk. For a SELL, the entry minus the risk.",
                     show="BUY: entry + risk.  SELL: entry - risk."),
                dict(say="Stop A and Stop B trades each measure from their own entry and their own stop.",
                     show="Each trade type: its own entry, stop, target"),
                dict(say="Break-even is fifty percent before costs, and higher after costs, especially with small "
                         "stops.", show="Break-even: 50% before costs, more after"),
                dict(say="And failed setups are normal. Keep the planned stop, take the loss, and test the method on "
                         "past charts before risking money.", show="Losses are normal. Never move the stop."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, Missed Entries and No-Trade Examples, you'll learn what to do when "
                         "you're late, and when to skip a setup completely.",
                     show="Next: Missed Entries and No-Trade Examples"),
                dict(say="All the lessons in this series are in the ShinobiMaster Two-Candle Method playlist.",
                     show="Playlist: ShinobiMaster Two-Candle Method"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ B-57  (topics 432, 433)
    "b57_missed_entries_no_trade": dict(
        code="B-57", track="B", topics=[432, 433], playlist=TC,
        title="Missed Entries and No-Trade Examples",
        titles=["Missed Entries and No-Trade Examples | ShinobiMaster Two-Candle Method (Lesson 6)",
                "Don't Chase the Breakout: Missed Entries and When to Skip a Trade",
                "Two-Candle Range Breakout: 7 No-Trade Examples Every Beginner Should Know"],
        thumb=("MISSED IT?", "DON'T", "CHASE"),
        thumb_tag="TWO-CANDLE 6",
        thumb_setup="fakeout",
        panel_tag="TWO-CANDLE\nlesson 6",
        level="ShinobiMaster Two-Candle Method - lesson 6",
        seo_setup="breakout_retest",
        extra_tags=["missed entry trading", "dont chase breakouts", "no trade setup", "when not to trade",
                    "two candle range breakout", "nq futures day trading", "mnq breakout strategy",
                    "trading discipline", "shinobimaster two candle method"],
        hashtags=["#daytrading", "#futurestrading", "#tradingdiscipline", "#priceaction"],
        summary=("Lesson 6 of the ShinobiMaster Two-Candle Method. You learn what to do when you miss an entry "
                 "(don't chase, and never take a Stop B trade after the retest candle has closed and moved on), "
                 "with example numbers that show why chasing breaks the 1:1 plan. Then we go through the main "
                 "no-trade examples: no green and red pair, a doji, a wick-only break, a body under 50%, a missing "
                 "retest on a Stop B trade, and news release minutes. Education only, not financial advice."),
        objectives=["What a missed entry is, and why chasing breaks the plan",
                    "Chasing in numbers: what happens to risk and reward",
                    "Why a Stop B trade is gone once the retest has moved on",
                    "No pair, doji, wick-only and under-50% examples",
                    "No retest on a Stop B trade, and news minutes",
                    "A no-trade checklist to use before every trade"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="You were five minutes late",
                 path=_LATE_A, noise=0.02, marks=_LATE_A_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="You step away for a coffee. While you're gone, your setup appears. Here's an "
                              "illustrative chart, made-up prices: a green and red pair, with R and S drawn in."),
                     dict(upto=15, phase=2,
                          say="A strong green candle breaks out above R. The plan was to buy at its close, with "
                              "Stop A under its low and a one to one target above."),
                     dict(upto=17, phase=3,
                          say="But you get back two candles later. Price is already far above the planned entry. "
                              "It feels like the trade is leaving without you."),
                     dict(upto=17, phase=4,
                          say="This lesson is about that moment, and about all the setups you should skip. "
                              "Knowing when not to trade is part of the ShinobiMaster method too."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="This is lesson six of the ShinobiMaster Two-Candle Method. Here's the plan.", show=None),
                dict(say="First, missed entries, and the simple rule for them: don't chase.",
                     show="Missed entries: the don't-chase rule"),
                dict(say="We'll put numbers on chasing, so you can see exactly what it does to your risk.",
                     show="Chasing in numbers"),
                dict(say="Then why a Stop B trade is gone once the retest candle has closed and price moved on.",
                     show="Stop B: once the retest moves on, it's gone"),
                dict(say="After that, the no-trade examples: no pair, a doji, a wick-only break, a weak body, a "
                         "missing retest, and news.", show="Six no-trade examples"),
                dict(say="And to finish, a checklist you can run before every trade, and a short quiz.",
                     show="A no-trade checklist and a quiz"),
            ]),
            dict(id="missed", chapter="What a missed entry is", kind="cards", heading="What is a missed entry?",
                 segs=[
                     dict(say="Let's define it first.", show=None),
                     dict(say="In this method, every entry is at a candle's close. For a Stop A trade, the breakout "
                              "close. For a Stop B trade, the retest close.",
                          show="Entries are at a candle's close"),
                     dict(say="A missed entry means that close has come and gone, and you weren't in. Maybe you "
                              "were away, maybe you hesitated, maybe your platform froze.",
                          show="Missed entry: that close has passed"),
                     dict(say="Now price is somewhere else. Your planned entry, stop and target were all built "
                              "around a price that no longer exists.", show="The plan was built on the old price"),
                     dict(say="The ShinobiMaster rule is short: don't chase. If price is already far from the "
                              "planned entry, you skip the trade.", show="The rule: don't chase. Skip it."),
                     dict(say="It sounds harsh, but the next numbers show why it protects you.",
                          show="Next: why chasing hurts"),
                 ]),
            dict(id="chase", chapter="Chasing in numbers", kind="compare", fixed=True,
                 heading="Chasing a BUY - example numbers",
                 cols=["", "Planned (Stop A)", "Chased, late"],
                 rows=[["Entry", "25,024 (breakout close)", "25,036 (two candles later)"],
                       ["Stop A", "25,007", "25,007 (same stop)"],
                       ["Risk", "17 points", "29 points"],
                       ["Room to target", "17 points (to 25,041)", "5 points (to 25,041)"],
                       ["1 MNQ: risk / room", "$34 / $34", "$58 / $10"]],
                 segs=[
                     dict(rows=0, say="Let's use the worked BUY from the earlier lessons, with example numbers on "
                                      "NQ or MNQ."),
                     dict(rows=1, say="The plan was to buy at the breakout close, 25,024. You arrive late, and "
                                      "price is now 25,036."),
                     dict(rows=3, say="The stop still belongs under the breakout candle, at 25,007. From your late "
                                      "price, that's 29 points of risk instead of 17."),
                     dict(rows=4, say="And the one to one target is still 25,041. Only 5 points away. You'd be "
                                      "risking 29 points to make 5."),
                     dict(rows=5, say="On one MNQ, that's 58 dollars of risk for 10 dollars of room. The trade you "
                                      "planned was one to one. The trade you chased is not."),
                     dict(rows=5, say="You might think: just move the stop or the target to fit the new price. But "
                                      "that's a new trade the rules don't allow. Stops come from candles, not from "
                                      "where you happen to be."),
                 ]),
            dict(id="lateb", chapter="Late on a Stop B trade", kind="pattern",
                 heading="Late on a Stop B SELL", path=_LATE_B, noise=0.02, dir="bear", marks=_LATE_B_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Now a SELL on an illustrative chart, made-up prices. A red and green pair, with R "
                              "and S."),
                     dict(upto=15, phase=2,
                          say="A red candle closes below S, with more than half of its body outside. A Stop B "
                              "trader waits for the retest."),
                     dict(upto=16, phase=3,
                          say="The next candle's wick comes back up to S, and it closes below. That close was the "
                              "Stop B entry."),
                     dict(upto=18, phase=4,
                          say="But you weren't there. You arrive after the next two candles, and price has dropped "
                              "far away from the retest."),
                     dict(upto=25, phase=5,
                          say="The rule here is firm: never enter a Stop B trade after the retest candle has "
                              "closed and moved on. The entry was one close. It's gone. No trade."),
                 ]),
            dict(id="farrule", chapter="How far is too far?", kind="cards", heading="How far is too far?", segs=[
                dict(say="A fair question is: how far from the entry counts as far?", show=None),
                dict(say="The written ShinobiMaster rules don't give a number of ticks. They say: if price is "
                         "already far from the planned entry, skip.", show="The rules give no tick number"),
                dict(say="The simplest way to follow it: if you can't enter at the close you planned, you don't "
                         "enter at all.", show="Simplest: no planned close, no entry"),
                dict(say="Some traders allow a small personal limit, like a couple of ticks of difference. That's "
                         "a personal variant you'd have to test. It is not the ShinobiMaster rule.",
                     show="A tick limit is a variant, not the rule"),
                dict(say="A small difference from slippage when you enter on time is normal. Arriving a candle or "
                         "two late is not slippage. It's a different trade.",
                     show="Slippage on time is normal. Late is not."),
                dict(say="And remember, there's always another pair, another range and another breakout. Missing one "
                         "trade costs you nothing.", show="Another setup will come"),
            ]),
            dict(id="list", chapter="No-trade examples", kind="cards", heading="Six no-trade examples", page=7,
                 segs=[
                     dict(say="Now the no-trade examples. If any of these is true, there's no trade.", show=None),
                     dict(say="One. There's no back-to-back green and red candle pair, so there's no range.",
                          show="1. No green + red pair"),
                     dict(say="Two. One of the two candles is a doji, with no body. Zero-body candles don't count.",
                          show="2. A doji in the pair"),
                     dict(say="Three. Only a wick pokes through R or S, but the candle closes back inside.",
                          show="3. A wick-only break"),
                     dict(say="Four. The breakout candle closes outside, but less than half of its body is "
                              "outside the range.", show="4. Breakout body under 50% outside"),
                     dict(say="Five. You chose a Stop B trade, and the very next candle does not retest the level.",
                          show="5. Stop B trade, but no retest"),
                     dict(say="And six, a safety habit rather than a written rule: the minutes around a big "
                              "scheduled news release.", show="6. News release minutes"),
                 ]),
            dict(id="nopair", chapter="No pair, no range", kind="anatomy", heading="No pair, no range",
                 candles=[dict(o=0.20, h=0.45, l=0.15, c=0.40, name="GREEN"),
                          dict(o=0.40, h=0.62, l=0.36, c=0.58, name="GREEN"),
                          dict(o=0.58, h=0.80, l=0.55, c=0.74, name="GREEN"),
                          dict(o=0.74, h=0.82, l=0.66, c=0.74, name="DOJI"), _HIDDEN],
                 segs=[
                     dict(upto=2, tags=[],
                          say="Here are big candles, an illustrative example. Two green candles in a row. Both "
                              "closed higher than they opened."),
                     dict(upto=2, tags=["0:body", "1:body"],
                          say="A range needs one green and one red candle, back to back, in either order. Two "
                              "greens are not a pair, so there's no R and no S yet."),
                     dict(upto=4, tags=["3:open", "3:close"],
                          say="Next, a green candle and then a doji. The doji opened and closed at the same price, "
                              "so it has no body. It's not red, and it's not green."),
                     dict(upto=4, tags=["3:high", "3:low"],
                          say="It has a high and a low, but zero-body candles don't count in this method. So "
                              "still no pair. You simply wait for a real green and red pair."),
                 ]),
            dict(id="weak", chapter="Wick-only, weak bodies", kind="anatomy", fixed=True,
                 heading="Wick-only and weak breaks",
                 candles=[dict(o=0.25, h=0.55, l=0.20, c=0.50, name="GREEN"),
                          dict(o=0.50, h=0.60, l=0.25, c=0.30, name="RED"),
                          dict(o=0.30, h=0.775, l=0.25, c=0.55, name="WICK ONLY"),
                          dict(o=0.55, h=0.70, l=0.50, c=0.625, name="UNDER 50%"), _HIDDEN],
                 segs=[
                     dict(upto=2, tags=["1:high", "0:low"],
                          say="Back to our worked range, with example numbers. R is 25,014 and S is 24,998."),
                     dict(upto=3, tags=["2:high", "2:close"],
                          say="This green candle's wick reaches 25,021, well above R. But it closes at 25,012, back "
                              "inside the range. A wick poking through R is not a breakout. No trade."),
                     dict(upto=4, tags=["3:open", "3:close"],
                          say="The next candle opens at 25,012 and closes at 25,015, above R. But its body is only 3 "
                              "points, and just 1 point is above R. That's 33 percent."),
                     dict(upto=4, tags=["3:open", "3:close"],
                          say="The rule needs at least half of the body outside the range. 33 percent is not "
                              "enough, so this is not a valid breakout either. Closing outside isn't the whole "
                              "test."),
                 ]),
            dict(id="noretest", chapter="No retest, no Stop B", kind="pattern",
                 heading="No retest = no Stop B trade", path=_BUY_A, noise=0.02, dir="bear",
                 marks=_NO_RETEST_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's an illustrative SELL chart, made-up prices. A red and green pair, with R and "
                              "S."),
                     dict(upto=15, phase=2,
                          say="A strong red candle closes below S with most of its body outside. A valid SELL "
                              "breakout."),
                     dict(upto=16, phase=3,
                          say="Now look at the very next candle. It keeps falling. Its high never comes back up to "
                              "S. There's no retest."),
                     dict(upto=25, phase=4,
                          say="If you chose a Stop B trade, there is no trade, even though price then falls a long "
                              "way. A Stop A trader would already be in. That's the trade-off you accepted when "
                              "you picked your type."),
                     dict(upto=25, phase=4,
                          say="Don't switch to Stop A after the fact, and don't sell later. Watching a move go "
                              "without you is part of following rules."),
                 ]),
            dict(id="news", chapter="News minutes", kind="cards", heading="News release minutes", segs=[
                dict(say="Now the news. This one is not in the written ShinobiMaster rules. It's a safety habit "
                         "that many traders use, and we suggest it.", show="A safety habit, not a written rule"),
                dict(say="Big scheduled reports, like the US jobs report or inflation data, are usually released "
                         "at 8:30 AM Eastern Time. Interest rate decisions usually come in the afternoon.",
                     show="Big reports: often 8:30 AM ET"),
                dict(say="In the minutes around a release, price can jump through R or S and snap back. Spreads "
                         "can widen, and stops can fill worse than planned.",
                     show="Jumps, wide spreads, worse stop fills"),
                dict(say="On a fifteen-minute chart, one news candle can be huge. It can make a range or a breakout "
                         "that doesn't mean much.", show="One news candle can distort the range"),
                dict(say="So check an economic calendar before your session. Many traders stand aside for a few "
                         "minutes before and after a big release.", show="Check the calendar before you start"),
                dict(say="Release times and dates change, so always check the calendar itself, not your memory.",
                     show="Times change. Check, don't guess."),
            ]),
            dict(id="tradeskip", chapter="Trade or skip?", kind="compare", heading="Trade or skip?", fixed=True,
                 cols=["Situation", "Stop A trader", "Stop B trader"],
                 rows=[["Valid breakout", "Trade at the close", "Wait for the retest"],
                       ["Retest that holds", "Already in, keep Stop A", "Trade at its close"],
                       ["No retest", "Stay in with Stop A", "No trade"],
                       ["Two candles late", "Skip, don't chase", "Skip, don't chase"],
                       ["Body under 50%", "No trade", "No trade"],
                       ["Big release soon", "Stand aside (habit)", "Stand aside (habit)"]],
                 segs=[
                     dict(rows=0, say="Let's put it together. Here's what each trade type does in common "
                                      "situations."),
                     dict(rows=1, say="A valid breakout, and you're on time. The Stop A trader enters at the close. "
                                      "The Stop B trader waits."),
                     dict(rows=2, say="The next candle retests and closes back on the breakout side, the safer "
                                      "version we teach. The Stop A trader is already in. The Stop B trader enters "
                                      "at that close."),
                     dict(rows=3, say="If the next candle doesn't retest, the Stop A trader stays in, and the Stop B "
                                      "trader has no trade."),
                     dict(rows=4, say="If you arrive late, both skip. No chasing."),
                     dict(rows=6, say="A weak breakout body means no trade for anyone. And around big news, both "
                                      "stand aside, as a habit rather than a written rule."),
                 ]),
            dict(id="checklist", chapter="Before you click", kind="flow", heading="Before you click",
                 nodes=[("Pair?", "Green + red, no doji"), ("Breakout?", "Body 50%+ outside"),
                        ("Type?", "Stop A or B chosen"), ("On time?", "At the planned close"),
                        ("News?", "Calendar checked")],
                 segs=[
                     dict(upto=0, say="Here's a checklist to run before every trade. Is there a real pair, one green "
                                      "and one red, with no doji?"),
                     dict(upto=1, say="Is the breakout valid, with at least half of the body outside, not just a "
                                      "wick?"),
                     dict(upto=2, say="Did you choose Stop A or Stop B before the trade? And for Stop B, did the very "
                                      "next candle retest?"),
                     dict(upto=3, say="Are you on time, at the planned close? If not, skip."),
                     dict(upto=4, say="And is the calendar clear? If any answer is no, there is no trade. A skipped "
                                      "trade costs nothing."),
                 ]),
            dict(id="practice", chapter="Practice routine", kind="cards", heading="Practice on past charts", segs=[
                dict(say="Here's how to practise this on past charts.", show=None),
                dict(say="Scroll back on a fifteen-minute chart of NQ, MNQ, GC or MGC, and hide the candles to the "
                         "right.", show="Hide the future candles"),
                dict(say="Step forward one candle at a time. Each time a green and red pair forms, ask: is this a "
                         "real pair?", show="Step forward one candle at a time"),
                dict(say="When a candle closes outside, work out the body percentage before you look further.",
                     show="Check the body percentage every time"),
                dict(say="Write trade or skip, with one word for the reason. Count your skips as well as your "
                         "trades.", show="Log trade or skip, and why"),
                dict(say="This method has not been independently backtested, so this practice is how you start to "
                         "learn whether it suits you. Use a demo account before any real money.",
                     show="Not backtested. Practise first, then demo."),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You planned a Stop A BUY but arrive two candles late, far above the entry. What now?",
                          options=["Buy now with the same stop", "Skip the trade",
                                   "Buy now and move the stop up"], answer=1,
                          pattern=dict(path=_LATE_A, noise=0.02, marks=_LATE_A_MARKS, upto=17, phase=3,
                                       reveal_upto=17, reveal_phase=4)),
                     dict(text="R is 25,014. A green candle opens at 25,008 and closes at 25,018. Valid breakout?",
                          options=["Yes, it closed above R", "No, only 40% of the body is above R",
                                   "Yes, if the next candle is green"], answer=1, tag="50% RULE"),
                     dict(text="Stop B trade: the retest candle closed two candles ago and price moved on. Your move?",
                          options=["Enter now", "No trade", "Switch to a Stop A trade"], answer=1,
                          tag="STOP B"),
                 ],
                 segs=(
                     _q(0, "Quiz time. Question one. You planned a Stop A BUY, but you arrive two candles late, and "
                           "price is far above the planned entry. What now? A, buy now with the same stop. B, skip "
                           "the trade. Or C, buy now and move the stop up.",
                        "The answer is B. Skip it.",
                        "With the same stop, the risk is much bigger and the room to the target is tiny. Moving the "
                        "stop makes a new trade the rules don't allow. Don't chase.")
                     + _q(1, "Question two. R is 25,014. A green candle opens at 25,008 and closes at 25,018. Is it a "
                             "valid breakout? A, yes, it closed above R. B, no, only 40 percent of the body is above "
                             "R. Or C, yes, if the next candle is green.",
                          "The answer is B.",
                          "The body is 10 points, from 25,008 to 25,018. Only 4 points are above R. That's 40 "
                          "percent, and the rule needs at least 50.")
                     + _q(2, "Question three. You chose a Stop B trade. The retest candle closed two candles ago, and "
                             "price has moved on. What's your move? A, enter now. B, no trade. Or C, switch to a "
                             "Stop A trade.",
                          "The answer is B, no trade.",
                          "A Stop B entry is only at the retest candle's close. Once that close has passed, the "
                          "trade is gone. And you never switch trade types.")
                 )),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's sum up.", show=None),
                dict(say="Every entry is at one candle's close. Miss it, and the trade is gone.",
                     show="Missed the close? The trade is gone."),
                dict(say="Don't chase. A late entry makes the risk bigger and the reward smaller.",
                     show="Don't chase: bigger risk, smaller reward"),
                dict(say="Never enter a Stop B trade after the retest candle has closed and moved on.",
                     show="Stop B: never after the retest moved on"),
                dict(say="No pair, a doji, a wick-only break, a body under half, or no retest: no trade.",
                     show="No pair, doji, wick, weak body, no retest"),
                dict(say="And check the news calendar. Skipping a trade costs nothing.",
                     show="Check the calendar. Skipping is free."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, EMA and VWAP Combo and the Multi-Timeframe Filter, we'll look at "
                         "optional filters some traders add on top of the core rules.",
                     show="Next: EMA/VWAP Combo and Multi-Timeframe Filter"),
                dict(say="Find every lesson in the ShinobiMaster Two-Candle Method playlist.",
                     show="Playlist: ShinobiMaster Two-Candle Method"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ B-58  (topics 434, 435)
    "b58_ema_vwap_combo_multi_timeframe": dict(
        code="B-58", track="B", topics=[434, 435], playlist=TC,
        title="EMA/VWAP Combo and the Multi-Timeframe Filter",
        titles=["EMA/VWAP Combo and Multi-Timeframe Filter | ShinobiMaster Two-Candle Method (Lesson 7)",
                "Optional Trade Filters: EMA, VWAP and the 1-Hour Closed-Bar Trend",
                "Why Unclosed Bars Repaint: Multi-Timeframe Filters Explained for Beginners"],
        thumb=("EMA + VWAP", "+ 1-HOUR", "FILTER"),
        thumb_tag="TWO-CANDLE 7",
        thumb_setup="breakout_retest",
        panel_tag="TWO-CANDLE\nlesson 7",
        level="ShinobiMaster Two-Candle Method - lesson 7",
        seo_setup="breakout_retest",
        extra_tags=["ema filter trading", "vwap filter", "ema vwap strategy", "multi timeframe analysis",
                    "repainting indicator", "look ahead bias", "closed bar", "two candle range breakout",
                    "shinobimaster two candle method"],
        hashtags=["#daytrading", "#futurestrading", "#vwap", "#priceaction"],
        summary=("Lesson 7, the last lesson of the ShinobiMaster Two-Candle Method series. EMA and VWAP filters "
                 "and a higher-timeframe trend filter are optional add-ons, not part of the owner's core rules. "
                 "You see how a simple EMA or VWAP filter works on a BUY and a SELL, why a 1-hour filter must use "
                 "the last CLOSED 1-hour candle, and how unclosed bars repaint and create look-ahead in testing. "
                 "Ends with a recap of the whole method. Not independently backtested; education only."),
        objectives=["Core rules vs optional filters: the clear line",
                    "An EMA filter on a BUY and on a SELL",
                    "A VWAP filter, and the EMA + VWAP combo",
                    "A 1-hour trend filter using closed bars only",
                    "Why unclosed bars repaint and look ahead",
                    "How to test a filter fairly, and a recap of the series"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="An optional extra check",
                 path=_EMA_BUY, noise=0.02, marks=_EMA_BUY_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Many traders like to add one more check before they take a breakout. Here's an "
                              "illustrative chart, made-up prices, with a moving-average style line drawn in."),
                     dict(upto=16, phase=2,
                          say="The breakout follows the ShinobiMaster rules. But price is also above a rising line. "
                              "Does that make it a better trade?"),
                     dict(upto=25, phase=3,
                          say="Maybe, maybe not. In this last lesson of the series, you'll learn how EMA, VWAP and "
                              "higher-timeframe filters work, why they are optional, and how to test them "
                              "honestly."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="This is lesson seven, the final lesson of the ShinobiMaster Two-Candle Method.", show=None),
                dict(say="First, the clear line between the owner's core rules and optional filters.",
                     show="Core rules vs optional filters"),
                dict(say="Then an EMA filter on a BUY and on a SELL, and a VWAP filter.",
                     show="EMA and VWAP filters, BUY and SELL"),
                dict(say="We'll combine them, and talk honestly about what filters cost you.",
                     show="The combo, and the cost of filters"),
                dict(say="Then a one-hour trend filter, and why it must use closed bars only.",
                     show="A 1-hour filter with closed bars"),
                dict(say="And we finish with a fair way to test a filter, and a recap of the whole method.",
                     show="Testing fairly, and a series recap"),
            ]),
            dict(id="core", chapter="Core rules vs add-ons", kind="compare", heading="Core rules vs add-ons",
                 cols=["", "Core rules", "Optional filters"],
                 rows=[["What", "Pair, R and S, 50% breakout, Stop A or B", "EMA, VWAP, 1-hour trend"],
                       ["Who decided", "The channel owner", "You, after your own testing"],
                       ["Required?", "Yes, every trade", "No, an add-on to test"],
                       ["Target", "1:1", "Still 1:1, filters don't change it"],
                       ["Effect", "Defines the trade", "Removes some trades"]],
                 segs=[
                     dict(rows=0, say="Let's draw a clear line first."),
                     dict(rows=1, say="The core rules are what you've learned in this series: the pair, R and S, the "
                                      "fifty percent breakout, and Stop A or Stop B."),
                     dict(rows=2, say="Those come from the channel owner. EMA, VWAP and higher-timeframe filters do "
                                      "not. They're not part of the owner's core rules."),
                     dict(rows=3, say="So a filter is never required. It's an optional add-on that some traders test, "
                                      "and keep only if their own records support it."),
                     dict(rows=5, say="A filter never changes the entry, the stop or the one to one target. It only "
                                      "does one thing: it removes some trades."),
                 ]),
            dict(id="brief", chapter="EMA and VWAP in brief", kind="cards", heading="EMA and VWAP in brief",
                 segs=[
                     dict(say="A quick reminder of the two tools. Both were covered in their own lessons.",
                          show=None),
                     dict(say="An EMA, or exponential moving average, is an average of recent closes that gives "
                              "more weight to the newest ones. You choose a length, like 20 or 50 candles.",
                          show="EMA: an average of closes, newest weigh more"),
                     dict(say="A rising EMA is often read as a sign that price has been moving up on average.",
                          show="Rising EMA: price rising on average"),
                     dict(say="VWAP is the volume-weighted average price of the session. It resets each session, "
                              "and your platform setting decides which session it uses.",
                          show="VWAP: session average price, by volume"),
                     dict(say="Both lines are built from past prices. They follow price. They don't predict it.",
                          show="Both follow price. Neither predicts."),
                     dict(say="On our charts the lines are drawn by hand, as illustrations, not calculated from "
                              "the candles.", show="Our lines are drawn illustrations"),
                 ]),
            dict(id="emabuy", chapter="EMA filter: a BUY", kind="pattern", heading="EMA filter on a BUY",
                 path=_EMA_BUY, noise=0.02, marks=_EMA_BUY_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's an example filter rule some traders test: only take BUYs when price is above "
                              "a rising EMA. The chart is illustrative, with a drawn EMA-style line."),
                     dict(upto=15, phase=2,
                          say="A green and red pair forms, and a green candle breaks out above R with most of its "
                              "body outside. The core rules say this is a valid BUY."),
                     dict(upto=15, phase=3,
                          say="Now the filter check, at the breakout close. Price is above the line, and the line "
                              "is rising. So the filter agrees. The trade goes ahead, with the normal Stop A or "
                              "Stop B and the one to one target."),
                     dict(upto=25, phase=3,
                          say="Here it worked out. But one chart proves nothing. A filter is only worth keeping if "
                              "it helps across many trades."),
                 ]),
            dict(id="emasell", chapter="EMA filter: a SELL", kind="pattern", heading="EMA filter on a SELL",
                 path=_EMA_SELL, noise=0.02, marks=_EMA_SELL_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="The mirror rule for SELLs: only take SELLs when price is below a falling EMA. Here's "
                              "another illustrative chart. Price is above a rising line."),
                     dict(upto=15, phase=2,
                          say="A red candle closes below S with most of its body outside. The core rules see a "
                              "valid SELL. But price is still above a rising line, so this filter says skip."),
                     dict(upto=24, phase=3,
                          say="In this example, price turns back up and would have hit a Stop A stop. The filter "
                              "saved one loss here."),
                     dict(upto=24, phase=3,
                          say="Be careful with that conclusion. On another day, the same filter skips a SELL that "
                              "would have won. Only a count over many setups tells you which happens more often."),
                 ]),
            dict(id="vwap", chapter="VWAP filter", kind="pattern", heading="VWAP filter on a SELL",
                 path=_BUY_A, noise=0.02, dir="bear", marks=_VW_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="A VWAP filter works the same way. An example rule: only take BUYs above VWAP, and "
                              "only take SELLs below it. Here's an illustrative chart with a drawn VWAP-style line."),
                     dict(upto=15, phase=2,
                          say="A red candle breaks out below S, with more than half of its body outside. Price is "
                              "below the VWAP-style line, so the filter allows the SELL."),
                     dict(upto=15, phase=3,
                          say="The trade is planned with the normal rules: a Stop A trade, entry at the close, stop "
                              "above the breakout high, and a one to one target below."),
                     dict(upto=25, phase=3,
                          say="Here price reaches the target. Remember that the VWAP line moves during the "
                              "session, so you read it at the breakout close, not later."),
                 ]),
            dict(id="combo", chapter="The combo filter", kind="compare", heading="EMA + VWAP combo (example rule)",
                 cols=["Price", "EMA", "The combo rule says"],
                 rows=[["Above VWAP", "Rising", "BUYs allowed, SELLs skipped"],
                       ["Below VWAP", "Falling", "SELLs allowed, BUYs skipped"],
                       ["Above VWAP", "Falling", "They disagree: skip both"],
                       ["Below VWAP", "Rising", "They disagree: skip both"]],
                 segs=[
                     dict(rows=0, say="Some traders combine both. Here's one example combo rule you could test. "
                                      "Both checks are read at the breakout candle's close."),
                     dict(rows=1, say="Price above VWAP, and the EMA rising: BUYs are allowed, SELLs are skipped."),
                     dict(rows=2, say="Price below VWAP, and the EMA falling: SELLs are allowed, BUYs are skipped."),
                     dict(rows=4, say="When the two disagree, this rule skips both directions."),
                     dict(rows=4, say="That's stricter, so you'll take fewer trades. Whether fewer trades means "
                                      "better results is exactly what you'd have to test. Again, this combo is not "
                                      "part of the ShinobiMaster core rules."),
                 ]),
            dict(id="cost", chapter="The cost of filters", kind="cards", heading="What filters cost you", segs=[
                dict(say="Filters sound safe, so let's be honest about their costs.", show=None),
                dict(say="Every filter removes trades. Some of the removed trades would have been winners.",
                     show="Filters also remove winners"),
                dict(say="Fewer trades also means a smaller sample. It takes longer to learn anything reliable "
                         "from your results.", show="Fewer trades = slower, weaker evidence"),
                dict(say="If you keep adding filters until past charts look perfect, you've probably fitted the "
                         "past, not found an edge. That's called overfitting.", show="Too many filters = overfitting"),
                dict(say="Settings matter too. A 20 EMA and a 50 EMA give different answers, so choose one before "
                         "testing, and don't keep changing it.", show="Pick the settings before you test"),
                dict(say="So add one filter at a time, and only keep it if it helps on charts it was not tuned on.",
                     show="One filter at a time. Test it fairly."),
            ]),
            dict(id="htf", chapter="Higher timeframe filter", kind="cards", heading="A 1-hour trend filter", segs=[
                dict(say="Now a different kind of filter: the higher timeframe.", show=None),
                dict(say="The method trades fifteen-minute candles. Four of them make one one-hour candle.",
                     show="4 x 15-minute candles = 1 one-hour candle"),
                dict(say="An example rule: only take BUYs when the last closed one-hour candle is green, and only "
                         "SELLs when it's red.", show="Example: BUY only if last closed hour is green"),
                dict(say="Some traders use a one-hour EMA instead. The idea is the same: read the bigger trend "
                         "first.", show="Or: a 1-hour EMA, read on closed bars"),
                dict(say="The key word is closed. You only use a one-hour candle after it has finished.",
                     show="The key word: CLOSED"),
                dict(say="Like the other filters, this is optional, and not part of the owner's core rules.",
                     show="Optional, not a core rule"),
            ]),
            dict(id="mtfchart", chapter="Closed vs unclosed bar", kind="pattern",
                 heading="Why the unclosed bar lies", path=_MTF, noise=0.02, marks=_MTF_MARKS,
                 segs=[
                     dict(upto=30, phase=1,
                          say="Here are illustrative fifteen-minute candles. Every group of four is one hour. The "
                              "last hour has only two finished candles so far."),
                     dict(upto=30, phase=2, agg=4,
                          say="Now the same chart as one-hour candles. The last bar is still forming, and right now "
                              "it looks green. The bar before it is closed, and green."),
                     dict(upto=32, phase=3, agg=4,
                          say="Thirty minutes later, the hour finishes. Price fell, and the same bar closes red."),
                     dict(upto=32, phase=3, agg=4,
                          say="A filter that read the forming bar said green, BUYs allowed. That answer changed "
                              "later. Changing like this is called repainting. The closed bar never changes."),
                 ]),
            dict(id="whichhour", chapter="Which hour counts?", kind="compare", fixed=True,
                 heading="Which 1-hour candle counts?",
                 cols=["Close at", "Last closed hour", "Why"],
                 rows=[["10:15", "9:00 to 10:00", "10:00 to 11:00 is still forming"],
                       ["10:45", "9:00 to 10:00", "Still forming until 11:00"],
                       ["11:00", "10:00 to 11:00", "It just closed, at 11:00"],
                       ["11:30", "10:00 to 11:00", "11:00 to 12:00 is still forming"]],
                 segs=[
                     dict(rows=0, say="Let's make the timing exact, with example times. Each hourly candle closes "
                                      "on the hour."),
                     dict(rows=1, say="If your fifteen-minute breakout closes at 10:15, the 10 o'clock hour isn't "
                                      "finished. The last closed one-hour candle is 9:00 to 10:00."),
                     dict(rows=2, say="At 10:45 it's the same. 9:00 to 10:00 is still the last closed hour."),
                     dict(rows=3, say="At 11:00, the 10:00 to 11:00 candle has just closed, so now you use that one."),
                     dict(rows=4, say="And at 11:30, it's still 10:00 to 11:00. Simple rule: use the most recent hour "
                                      "that has already ended."),
                 ]),
            dict(id="lookahead", chapter="Repainting, look-ahead", kind="cards", heading="Repainting and look-ahead",
                 segs=[
                     dict(say="Why does this matter so much? Two reasons.", show=None),
                     dict(say="Live, an unclosed bar keeps changing. Your filter can say yes, and then no, after you "
                              "already entered.", show="Live: the unclosed bar keeps changing"),
                     dict(say="On past charts, it's worse. The hourly bar you see is the finished one. It already "
                              "includes candles from after your entry.", show="Past charts: you see the finished bar"),
                     dict(say="That's look-ahead. Your test secretly uses information you couldn't have had at the "
                              "time, so results look better than they would be live.",
                          show="Look-ahead: using the future by accident"),
                     dict(say="Some indicators and higher-timeframe tools on trading platforms can show values "
                              "that repaint. Check how yours handles unclosed bars.",
                          show="Check if your tools repaint"),
                     dict(say="The fix is simple: only ever read higher-timeframe candles that had closed before "
                              "your fifteen-minute entry.", show="Fix: only closed higher-timeframe bars"),
                 ]),
            dict(id="testing", chapter="Testing a filter fairly", kind="flow", heading="Test a filter fairly",
                 nodes=[("Core rules", "Log every setup"), ("Add filter", "One, settings fixed"),
                        ("Same charts", "Mark pass or skip"), ("Compare", "Win rate, R, count"),
                        ("Decide", "Keep or drop")],
                 segs=[
                     dict(upto=0, say="Here's a fair way to test a filter on past charts. First, log every setup "
                                      "with the core rules only: the result in R, after example costs."),
                     dict(upto=1, say="Then add one filter, with its settings chosen before you start."),
                     dict(upto=2, say="Go through the same setups, and mark each one pass or skip, using only "
                                      "closed bars and values known at the breakout close."),
                     dict(upto=3, say="Compare the two groups: number of trades, win rate, and total R after costs."),
                     dict(upto=4, say="Then check it on a fresh set of charts. Keep the filter only if it still "
                                      "helps there. Then demo trade it before any real money."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Are EMA and VWAP filters part of the owner's core Two-Candle rules?",
                          options=["Yes, every trade needs them", "No, they are optional add-ons to test",
                                   "Only for SELL trades"], answer=1, tag="CORE RULES"),
                     dict(text="Your 15-minute breakout closes at 10:30. Which 1-hour candle should the filter use?",
                          options=["10:00 to 11:00", "9:00 to 10:00", "11:00 to 12:00"], answer=1, tag="CLOSED BAR"),
                     dict(text="Filter: SELLs only below a falling EMA. This SELL breakout is above a rising EMA. "
                               "What does the filter say?",
                          options=["Take the SELL", "Skip it", "Take a BUY instead"], answer=1,
                          pattern=dict(path=_EMA_SELL, noise=0.02, marks=_EMA_SELL_MARKS, upto=15, phase=1,
                                       reveal_upto=24, reveal_phase=3)),
                 ],
                 segs=(
                     _q(0, "Quiz time. Question one. Are EMA and VWAP filters part of the owner's core Two-Candle "
                           "rules? A, yes, every trade needs them. B, no, they are optional add-ons to test. Or C, "
                           "only for SELL trades.",
                        "The answer is B.",
                        "The core rules are the pair, R and S, the fifty percent breakout, Stop A or Stop B, and the "
                        "one to one target. Filters are optional extras you would test yourself.")
                     + _q(1, "Question two. Your fifteen-minute breakout closes at 10:30. Which one-hour candle should "
                             "a closed-bar filter use? A, 10:00 to 11:00. B, 9:00 to 10:00. Or C, 11:00 to 12:00.",
                          "The answer is B, 9:00 to 10:00.",
                          "At 10:30, the 10 o'clock hour is still forming, and 11:00 to 12:00 hasn't started. The "
                          "last hour that has closed is 9:00 to 10:00.")
                     + _q(2, "Question three. Your filter says: SELLs only below a falling EMA. This SELL breakout "
                             "closes above a rising EMA. What does the filter say? A, take the SELL. B, skip it. Or "
                             "C, take a BUY instead.",
                          "The answer is B, skip it.",
                          "The breakout is valid by the core rules, but the filter's condition isn't met, so the "
                          "filter skips it. A filter never turns a SELL signal into a BUY.")
                 )),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's sum up this lesson.", show=None),
                dict(say="EMA, VWAP and higher-timeframe filters are optional. They're not part of the owner's core "
                         "rules.", show="Filters are optional, not core rules"),
                dict(say="A filter only removes trades. It never changes the entry, stop or one to one target.",
                     show="Filters remove trades, nothing else"),
                dict(say="Read every filter at the breakout close, with values known at that moment.",
                     show="Read filters at the breakout close"),
                dict(say="Higher-timeframe filters use the last closed bar. Unclosed bars repaint and look ahead.",
                     show="Closed bars only. Unclosed bars repaint."),
                dict(say="And test one filter at a time, on fresh charts, before trusting it.",
                     show="One filter at a time, tested fairly"),
            ]),
            dict(id="recap", chapter="Series recap", kind="cards", heading="The whole method in one minute",
                 segs=[
                     dict(say="And since this is the last lesson of the series, here's the whole ShinobiMaster "
                              "Two-Candle Method in one minute.", show=None),
                     dict(say="Find two back-to-back candles on the fifteen-minute chart: one green and one red, in "
                              "either order.", show="1. A green + red pair, back to back"),
                     dict(say="R is the highest wick of the two, and S is the lowest wick. The levels are frozen.",
                          show="2. R = highest wick, S = lowest wick"),
                     dict(say="A breakout candle must close outside with at least half of its body beyond R or S. "
                              "A wick alone doesn't count.", show="3. Breakout: 50%+ of the body outside"),
                     dict(say="Pick Stop A or Stop B before the trade, and never switch. Target one to one, and "
                              "never move the stop.", show="4. Stop A or B, 1:1 target, stop never moves"),
                     dict(say="Late, unclear, or news coming? Skip it. And remember, this method hasn't been "
                              "independently backtested. Test it on past charts first.",
                          show="5. When in doubt, no trade. Test it first."),
                 ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="That's the end of the ShinobiMaster Two-Candle Method series. Your next step: practise it "
                         "on past charts, then on a demo account, and keep an honest record.",
                     show="Practise on past charts, then demo"),
                dict(say="To keep each loss small and handle losing streaks, continue with the Risk and Trading "
                         "Psychology playlist.", show="Next: the Risk & Trading Psychology playlist"),
                dict(say="This is education only, not financial advice. Thanks for watching the whole series, and "
                         "see you in the next lesson.", show="Thanks for watching the series"),
            ]),
        ],
    ),
}
