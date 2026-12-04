"""lessons_part_b8.py - B-35, B-36, B-37, B-38, B-39, B-40 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

# ---------------------------------------------------------------- shared pattern shapes (bull versions)
# B-35: a range. Highs 0.72 at 3, 12 and 0.715 at 21; lows 0.40 at 7, 0.405 at 16; candle 26 sweeps to 0.39
# and closes back above 0.40 (a trough candle closes 0.012-0.045 above its low, so at most 0.435); candle 27
# closes at 0.44; rally to the middle 0.56 (peak 0.57 at 31).
# Example prices: price = 100 + 25 * (y - 0.40) -> 0.38 = 99.50, 0.39 = 99.75, 0.40 = 100, 0.44 = 101,
# 0.56 = 104, 0.72 = 108.
_MR_PATH = [[0, 0.62], [3, 0.72], [7, 0.40], [12, 0.72], [16, 0.405], [21, 0.715], [25, 0.46], [26, 0.39],
            [27, 0.44], [31, 0.57], [33, 0.52], [36, 0.64]]
_MR_HIGH = dict(kind="hline", y=0.72, x0=2, label="RANGE HIGH")
_MR_LOW = dict(kind="hline", y=0.40, x0=6, label="RANGE LOW")
_MR_MID = dict(kind="hline", y=0.56, x0=2, label="MIDDLE", color="muted", dashed=True)
# B-35: failed range trade - same range, buy at 0.44 (candle 27), then a breakdown through 0.38 and lower.
_MR_FAIL = [[0, 0.62], [3, 0.72], [7, 0.40], [12, 0.72], [16, 0.405], [21, 0.715], [25, 0.46], [26, 0.39],
            [27, 0.44], [28, 0.45], [31, 0.31], [33, 0.35], [37, 0.16]]
# B-36: uptrend. Higher highs 0.34 (4), 0.46 (11), 0.60 (20); higher lows 0.28 (6), 0.38 (14); pullback low
# 0.51 at 25 (above the old high 0.46); candle 26 closes 0.515, candle 27 closes at 0.55 (a clear green body);
# rally to a high of 0.66 at 33.
# Example prices: price = 40 + 20 * y -> 0.50 = 50.00, 0.51 = 50.20, 0.55 = 51.00, 0.60 = 52.00, 0.65 = 53.00.
_TF_PATH = [[0, 0.20], [4, 0.34], [6, 0.28], [11, 0.46], [14, 0.38], [20, 0.60], [25, 0.51], [26, 0.515],
            [27, 0.55], [33, 0.66], [35, 0.62], [37, 0.70]]
_TF_SWINGS = [dict(kind="point", at=4, where="high", label="HH", circle=False),
              dict(kind="point", at=11, where="high", label="HH", circle=False),
              dict(kind="point", at=20, where="high", label="HH", circle=False),
              dict(kind="point", at=6, where="low", label="HL", circle=False),
              dict(kind="point", at=14, where="low", label="HL", circle=False)]
# B-36: failed pullback - same trend, buy at 0.55 (27), then a lower low at 32 (0.44) and a lower high at 34.
_TF_FAIL = [[0, 0.20], [4, 0.34], [6, 0.28], [11, 0.46], [14, 0.38], [20, 0.60], [25, 0.51], [26, 0.515],
            [27, 0.55], [28, 0.56], [32, 0.44], [34, 0.48], [38, 0.30]]
# B-36: trailing stop under each higher low: 0.23, 0.34, 0.46, 0.59; the last pullback (35) drops to 0.57.
_TRAIL_PATH = [[0, 0.15], [4, 0.30], [7, 0.24], [11, 0.42], [14, 0.35], [18, 0.55], [21, 0.47], [25, 0.68],
               [28, 0.60], [32, 0.80], [35, 0.57], [37, 0.62]]
# B-37: 15-minute candles; agg=4 merges them into 1-hour candles (groups 0-3, 4-7 ...). Hourly highs 0.32 (5),
# 0.45 (13), 0.58 (23); hourly lows 0.26 (8), 0.38 (17); 15-minute pullback low 0.49 at 28, candle 29 closes
# 0.495, candle 30 closes 0.53, rally to 0.66 at 36. At upto=30 the last hourly candle (28-29) is unfinished.
# Example prices: price = 60 + 20 * y -> 0.48 = 69.60, 0.49 = 69.80, 0.53 = 70.60, 0.58 = 71.60, 0.63 = 72.60.
_MTF_PATH = [[0, 0.15], [5, 0.32], [8, 0.26], [13, 0.45], [17, 0.38], [23, 0.58], [28, 0.49], [29, 0.495],
             [30, 0.53], [36, 0.66], [39, 0.64]]
# B-37: session breakout. Candles 0-15 = a quiet early session, range 0.45-0.55; candle 16 closes 0.52 inside;
# candle 17 closes above 0.55 (peak 0.64), retest low exactly 0.55 at 19 (trough close <= 0.595), candle 20 closes 0.60, rally to 0.74 at 26.
# Example prices: price = 100 + 20 * (y - 0.45) -> 0.45 = 100, 0.54 = 101.80, 0.55 = 102, 0.60 = 103,
# 0.72 = 105.40.
_SESS_PATH = [[0, 0.50], [2, 0.55], [4, 0.46], [6, 0.54], [8, 0.45], [10, 0.53], [12, 0.47], [14, 0.52],
              [15, 0.46], [16, 0.52], [17, 0.64], [19, 0.55], [20, 0.60], [26, 0.74], [28, 0.70], [31, 0.76]]
_SESS_ZONE = dict(kind="zone", y0=0.45, y1=0.55, x0=-0.5, x1=15.5, label="EARLY SESSION RANGE")
_SESS_MARKS = [dict(kind="seg", x0=15.5, y0=0.30, x1=15.5, y1=0.84, color="muted", dashed=True),
               dict(kind="text", x=7.5, y=0.38, text="QUIET SESSION", color="muted", size=20),
               dict(kind="text", x=21, y=0.38, text="BUSY SESSION OPENS", color="muted", size=20)]
_SESS_HIGH = dict(kind="hline", y=0.55, x0=15.5, label="SESSION HIGH", dashed=True)
# B-37: failed session breakout - break above, buy 0.60 at 20, then back inside (low 0.48 at 24) and lower.
_SESS_FAIL = [[0, 0.50], [2, 0.55], [4, 0.46], [6, 0.54], [8, 0.45], [10, 0.53], [12, 0.47], [14, 0.52],
              [15, 0.46], [16, 0.52], [17, 0.62], [19, 0.55], [20, 0.60], [21, 0.61], [24, 0.48], [26, 0.51], [31, 0.32]]
# B-38: 5-minute candles. Yesterday = candles 0-11, closing exactly at 0.28 (candle 11). Today = 12 on.
# Gap fade: candle 12 gaps up and is a peak (high exactly 0.52; its low stays >= 0.445); candle 13 inside;
# candle 14 low exactly 0.44 -> first 15 minutes (12-14) = 0.44-0.52; candle 15 peak 0.50; candle 16 closes
# at 0.43 (below), gap fill low exactly 0.28 at 20.
# Example prices: price = 100 + 10 * (y - 0.28) -> 0.28 = 100, 0.43 = 101.50, 0.44 = 101.60, 0.52 = 102.40,
# 0.53 = 102.50.
_GAPF_PATH = [[0, 0.12], [3, 0.22], [5, 0.17], [9, 0.31], [10, 0.26], [11, 0.28], [12, 0.52, "gap"], [13, 0.49],
              [14, 0.44], [15, 0.50], [16, 0.43], [20, 0.28], [22, 0.32], [26, 0.20]]
# Gap continuation: candle 12 gaps up and closes 0.48 (low >= 0.43, high <= 0.51); candle 13 high exactly
# 0.52; candle 14 low exactly 0.42 -> first 15 minutes = 0.42-0.52 (middle 0.47); candle 15 closes 0.45 (high
# <= 0.50); candle 16 closes 0.535 (through 0.53); rally to 0.66 at 20, 0.72 at the end.
# Example prices (same formula): 0.42 = 101.40, 0.47 = 101.90, 0.52 = 102.40, 0.53 = 102.50, 0.65 = 103.70.
_GAPC_PATH = [[0, 0.12], [3, 0.22], [5, 0.17], [9, 0.31], [10, 0.26], [11, 0.28], [12, 0.48, "gap"], [13, 0.52],
              [14, 0.42], [15, 0.45], [16, 0.535], [20, 0.66], [22, 0.60], [26, 0.72]]
# Failed fade: sell 0.43 at 16, low 0.415 at 17, then a rally through the 0.53 stop to 0.60 and higher.
_GAPF_FAIL = [[0, 0.12], [3, 0.22], [5, 0.17], [9, 0.31], [10, 0.26], [11, 0.28], [12, 0.52, "gap"], [13, 0.49],
              [14, 0.44], [15, 0.50], [16, 0.43], [17, 0.415], [21, 0.60], [23, 0.56], [27, 0.72]]
_GAP_CLOSE = dict(kind="hline", y=0.28, x0=10, label="YESTERDAY'S CLOSE", color="muted", dashed=True)
_GAP_DAYS = [dict(kind="seg", x0=11.5, y0=0.08, x1=11.5, y1=0.80, color="muted", dashed=True),
             dict(kind="text", x=5.5, y=0.06, text="YESTERDAY", color="muted", size=20),
             dict(kind="text", x=19, y=0.06, text="TODAY", color="muted", size=20)]
_GAPF_OR = dict(kind="zone", y0=0.44, y1=0.52, x0=11.5, x1=14.5, label="FIRST 15 MIN")
_GAPC_OR = dict(kind="zone", y0=0.42, y1=0.52, x0=11.5, x1=14.5, label="FIRST 15 MIN")
_GAP_ZONE = dict(kind="zone", y0=0.325, y1=0.42, x0=10.6, x1=12.4, color="accent")
_GAP_TEXT = dict(kind="text", x=8.5, y=0.38, text="GAP", color="accent", size=24)
# B-39: equal highs 0.66 (4) / 0.655 (12); equal lows 0.40 (8) / 0.402 (16); candle 21 closes 0.43; candle 22
# sweeps to a low of exactly 0.35 and (as a trough) closes 0.362-0.395, still below 0.40; candle 23 closes back
# above at 0.44 (the reclaim); rally to 0.65 at 29. dir="bear" mirrors it (equal highs swept from below).
# Example prices: price = 100 + 10 * (y - 0.40) -> 0.34 = 99.40, 0.35 = 99.50, 0.40 = 100, 0.44 = 100.40,
# 0.64 = 102.40, 0.66 = 102.60.
_SW_PATH = [[0, 0.52], [4, 0.66], [8, 0.40], [12, 0.655], [16, 0.402], [19, 0.52], [21, 0.43], [22, 0.35],
            [23, 0.44], [29, 0.65], [31, 0.60], [34, 0.68]]
_SW_LOWS = dict(kind="hline", y=0.40, x0=7, label=["EQUAL LOWS", "EQUAL HIGHS"], dashed=True)
_SW_STOPS = dict(kind="text", x=12, y=0.335, text=["STOPS BELOW", "STOPS ABOVE"], color="stop", size=20)
_SW_HIGHS = dict(kind="hline", y=0.66, x0=3, label=["EQUAL HIGHS", "EQUAL LOWS"], color="muted", dashed=True)
# B-39: failed sweep - reclaim at 23, small bounce (24), then a real breakdown through 0.34 to 0.30 and lower.
_SW_FAIL = [[0, 0.52], [4, 0.66], [8, 0.40], [12, 0.655], [16, 0.402], [19, 0.52], [21, 0.43], [22, 0.35],
            [23, 0.44], [24, 0.45], [27, 0.30], [29, 0.33], [33, 0.14]]
# B-40: three regimes on one chart. Trend 0-14 (highs 0.24, 0.40, 0.58; lows 0.20, 0.35), range 14-28
# (0.47-0.60), then volatile chop 28-35 with big swings both ways (0.70, 0.42, 0.66, 0.38, 0.62).
_REG_PATH = [[0, 0.12], [3, 0.24], [5, 0.20], [9, 0.40], [11, 0.35], [14, 0.58], [17, 0.48], [20, 0.60],
             [23, 0.47], [26, 0.59], [28, 0.49], [29, 0.70], [30, 0.42], [31, 0.66], [32, 0.38], [33, 0.62],
             [35, 0.45]]
_REG_MARKS = [dict(kind="seg", x0=14.5, y0=0.10, x1=14.5, y1=0.78, color="muted", dashed=True, phase=2),
              dict(kind="seg", x0=28.5, y0=0.10, x1=28.5, y1=0.78, color="muted", dashed=True, phase=3),
              dict(kind="text", x=8, y=0.08, text="TREND", color="up", size=22, phase=1),
              dict(kind="text", x=21.5, y=0.38, text="RANGE", color="level", size=22, phase=2),
              dict(kind="text", x=32, y=0.30, text="VOLATILE CHOP", color="stop", size=22, phase=3)]
# B-40: the wrong strategy for the regime - shorting each "range high" (9 and 19) inside an uptrend; each
# short is stopped when the trend resumes (14 and 24).
_REG_FAIL = [[0, 0.12], [4, 0.30], [7, 0.26], [9, 0.31], [11, 0.27], [14, 0.46], [17, 0.41], [19, 0.47],
             [21, 0.42], [24, 0.62], [27, 0.56], [30, 0.74], [32, 0.70], [35, 0.84]]

LESSONS = {
    # ------------------------------------------------------------------ B-35  (topics 317, 318)
    "b35_mean_reversion_range_scalping": dict(
        code="B-35", track="B", topics=[317, 318], playlist=PRICE_ACTION,
        title="Mean Reversion and Range Scalping",
        titles=["Mean Reversion and Range Scalping Explained for Beginners",
                "How to Trade a Range: Buy Support, Sell Resistance, Target the Middle",
                "Range Scalping Strategy: Entry, Stop, Target, Costs and When to Skip"],
        thumb=("MEAN", "REVERSION", "& RANGES"), thumb_tag="FULL LESSON",
        thumb_setup="sr_bounce", panel_tag="PRICE ACTION\nlesson 35",
        level="Price Action Masterclass - lesson 35", seo_setup="sr_bounce",
        extra_tags=["mean reversion", "mean reversion trading", "range scalping", "range trading strategy",
                    "scalping for beginners", "buy support sell resistance", "range bound market",
                    "price action for beginners"],
        hashtags=["#meanreversion", "#scalping", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 35 of the Price Action Masterclass. Learn mean reversion, the idea that a stretched price "
                 "often drifts back toward an average, and range scalping, short trades between support and "
                 "resistance. See the setup conditions, the entry trigger, where the stop and target go, a worked "
                 "example with example numbers, how trading costs change small targets, a failed range trade, "
                 "when to skip, and a checklist."),
        objectives=["What mean reversion and range scalping mean",
                    "The conditions a range needs before you trade it",
                    "Entry trigger, stop and target, long and short",
                    "A worked example, and how costs change small trades",
                    "A range that breaks, and when to skip",
                    "A checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="PRICE KEEPS COMING BACK", noise=0.015,
                 path=_MR_PATH,
                 marks=[dict(_MR_HIGH, phase=1), dict(_MR_LOW, phase=1), dict(_MR_MID, phase=2)],
                 segs=[
                     dict(upto=17, phase=1,
                          say="Not every market is trending. A lot of the time, price just bounces back and forth "
                              "between a floor and a ceiling."),
                     dict(upto=26, phase=2,
                          say="Each time it stretches to one edge, it tends to drift back toward the middle. Some "
                              "traders try to profit from exactly that."),
                     dict(upto=37, phase=2,
                          say="In this lesson you'll learn mean reversion and range scalping: when a range is worth "
                              "trading, how to plan the entry, stop and target, and when to leave it alone."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what mean reversion and range scalping actually mean.",
                     show="Mean reversion and range scalping"),
                dict(say="Then the conditions a range needs before it's worth trading.",
                     show="The setup conditions"),
                dict(say="Next, the entry trigger, the stop and the target, for longs and shorts.",
                     show="Entry, stop and target"),
                dict(say="Then a worked example with example numbers, and why costs matter so much on small "
                         "trades.", show="A worked example, and costs"),
                dict(say="And finally, a range that breaks, when to skip, a checklist, and a quiz.",
                     show="A failed trade, skips, checklist, quiz"),
            ]),
            dict(id="what_mr", chapter="What is mean reversion?", kind="cards",
                 heading="What is mean reversion?", segs=[
                     dict(say="Let's start with the words.", show=None),
                     dict(say="The mean is just another word for an average. Mean reversion is the idea that when "
                              "price stretches far from its average, it often drifts back toward it.",
                          show="MEAN = average. Stretched price drifts back."),
                     dict(say="Often, not always. A stretched price can keep stretching, and that's the main risk "
                              "of every mean reversion trade.", show="Often, not always"),
                     dict(say="Traders measure the average in different ways: the middle of a range, a moving "
                              "average, or the volume weighted average price, called VWAP.",
                          show="Range middle, moving average, or VWAP"),
                     dict(say="It's the opposite of trend following. A trend trader buys strength. A mean reversion "
                              "trader buys weakness near support, and sells strength near resistance.",
                          show="Buys weakness, sells strength"),
                     dict(say="Because the targets are usually close by, mean reversion trades are often short and "
                              "small. That's where scalping comes in.", show="Close targets, short trades"),
                 ]),
            dict(id="what_scalp", chapter="What is range scalping?", kind="cards",
                 heading="What is range scalping?", segs=[
                     dict(say="Now range scalping.", show=None),
                     dict(say="Scalping means taking very short trades, often lasting seconds to minutes, aiming "
                              "for small moves.", show="SCALPING: very short trades, small moves"),
                     dict(say="Range scalping means doing that inside a range. You buy near the floor, sell near "
                              "the ceiling, and take profit before the other side.",
                          show="Buy the floor, sell the ceiling"),
                     dict(say="You learned in the support and resistance lesson that levels are zones. Here, the "
                              "edges of the range are your zones.", show="The range edges are your zones"),
                     dict(say="The appeal is clear: a nearby stop, a nearby target, and many chances in a quiet "
                              "market.", show="Nearby stop, nearby target"),
                     dict(say="The catch is just as clear. Small targets mean costs eat a bigger share of each win, "
                              "and one real breakout can wipe out several small wins.",
                          show="Costs and breakouts are the catch"),
                 ]),
            dict(id="conditions", chapter="Setup conditions", kind="flow", heading="Setup conditions",
                 nodes=[("Clear range", "2+ touches each side"), ("Flat trend", "Higher timeframe sideways"),
                        ("Wide enough", "Target beats costs"), ("Quiet news", "No big report soon"),
                        ("At an edge", "Not in the middle")],
                 segs=[
                     dict(upto=0, say="Before you trade a range, it has to pass a few conditions. First, the range "
                                      "must be clear: at least two touches on the top and two on the bottom."),
                     dict(upto=1, say="Second, the bigger picture should be flat. If the higher timeframe is in a "
                                      "strong trend, the range is often just a pause before the next move."),
                     dict(upto=2, say="Third, the range must be wide enough. The distance to your target has to be "
                                      "big compared with your stop and your trading costs."),
                     dict(upto=3, say="Fourth, no big scheduled news soon. An economic report or earnings release "
                                      "can blow straight through both edges."),
                     dict(upto=4, say="And fifth, price must be at an edge. In the middle of the range, the risk "
                                      "and the reward are both unclear, so there's no trade."),
                     dict(upto=4, note="All five, or no trade.",
                          say="If one condition is missing, skip it. Ranges are common, so there's always another "
                              "one."),
                 ]),
            dict(id="range_chart", chapter="Range trade, step by step", kind="pattern", noise=0.015,
                 path=_MR_PATH,
                 panel=["Range: 2+ touches", "Mark the middle", "Edge rejection", "Buy, stop below",
                        "Target: middle"],
                 marks=[dict(_MR_HIGH, phase=1), dict(_MR_LOW, phase=1),
                        dict(kind="point", at=3, where="high", label="1", phase=1),
                        dict(kind="point", at=12, where="high", label="2", phase=1),
                        dict(kind="point", at=7, where="low", label="1", phase=1),
                        dict(kind="point", at=16, where="low", label="2", phase=1),
                        dict(_MR_MID, phase=2),
                        dict(kind="arrow", at=26, where="low", text="REJECTION", dx=-5, dy=0.10, color="accent",
                             phase=3),
                        dict(kind="hline", y=0.44, x0=26, label="BUY", color="entry", phase=4),
                        dict(kind="hline", y=0.38, x0=26, label="STOP", color="stop", phase=4)],
                 segs=[
                     dict(upto=17, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. Price has touched the top twice "
                              "and the bottom twice. That's a clear range."),
                     dict(upto=22, phase=2, step=1,
                          say="Mark the middle of the range, halfway between the high and the low. For a range "
                              "trader, the middle is the average price, the mean."),
                     dict(upto=27, phase=3, step=2,
                          say="Price falls back to the range low. This candle pokes a little below it, but closes "
                              "back inside. Sellers tried, and buyers pushed back."),
                     dict(upto=28, phase=4, step=3,
                          say="The next candle closes higher, and the trader buys. The stop goes just below the "
                              "rejection wick, outside the range."),
                     dict(upto=37, phase=5, step=4,
                          say="The first target is the middle. Price got there. Some traders take part of the "
                              "trade off at the middle and aim the rest at the other edge."),
                 ]),
            dict(id="rules", chapter="Entry, stop and target", kind="compare", heading="Entry, stop and target",
                 cols=["", "Long at the low", "Short at the high"],
                 rows=[["Where", "At or near the range low", "At or near the range high"],
                       ["Trigger", "Rejection, then a close higher", "Rejection, then a close lower"],
                       ["Stop", "Just below the rejection wick", "Just above the rejection wick"],
                       ["Target 1", "The middle of the range", "The middle of the range"],
                       ["Target 2", "Near the range high", "Near the range low"],
                       ["Wrong if", "A close below the range", "A close above the range"]],
                 segs=[
                     dict(rows=0, say="Here are the rules for both directions side by side."),
                     dict(rows=1, say="Longs happen at the bottom of the range. Shorts happen at the top. Never in "
                                      "the middle."),
                     dict(rows=2, say="The trigger is a rejection, then a candle that closes back toward the "
                                      "middle. Touching the edge alone is not a trigger."),
                     dict(rows=3, say="The stop goes just beyond the rejection wick, outside the range, with a "
                                      "small buffer."),
                     dict(rows=4, say="The first target is the middle of the range, the mean."),
                     dict(rows=5, say="A second target, if you use one, sits just before the other edge, not "
                                      "exactly on it. Price often turns a little early."),
                     dict(rows=6, say="And the idea is wrong if a candle closes outside the range. Then the range "
                                      "may be over, and you want to be out."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015, path=_MR_PATH,
                 panel=["Range 100 to 108", "Wick to 99.75", "Buy 101.00", "Stop 99.50", "Target 104 (2R)"],
                 marks=[dict(kind="hline", y=0.72, x0=2, label="HIGH 108", phase=1),
                        dict(kind="hline", y=0.40, x0=6, label="LOW 100", phase=1, until=3),
                        dict(kind="point", at=26, where="low", label="99.75", phase=2),
                        dict(kind="hline", y=0.44, x0=26, label="BUY 101.00", color="entry", phase=3),
                        dict(kind="hline", y=0.38, x0=26, label="STOP 99.50", color="stop", phase=4),
                        dict(kind="hline", y=0.56, x0=26, label="TARGET 104", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=26, phase=1, step=0,
                          say="Let's put example numbers on it. These are made-up teaching numbers, not a real "
                              "trade. The range runs from 100 up to 108, so the middle is 104."),
                     dict(upto=27, phase=2, step=1,
                          say="Price drops to the range low. One candle wicks down to 99.75, then closes back "
                              "above 100."),
                     dict(upto=28, phase=3, step=2,
                          say="The next candle closes higher, at 101, and the trader buys there, at 101."),
                     dict(upto=28, phase=4, step=3,
                          say="The stop goes 25 cents below the wick, at 99.50. The risk is 101 minus 99.50, "
                              "which is 1.50 per share. Risking 150 dollars, that's 150 divided by 1.50, or 100 "
                              "shares."),
                     dict(upto=28, phase=5, step=4,
                          say="The target is the middle, 104. That's 3 dollars above the entry, which is 2 times the "
                              "risk, so 2 R."),
                     dict(upto=37, phase=5, step=4,
                          say="In this example price reached 104. With 100 shares, that's a gain of 300 dollars "
                              "before costs. If the stop had been hit, the loss would have been about 150 dollars, "
                              "plus costs."),
                 ]),
            dict(id="costs", chapter="Costs on small targets", kind="cards", fixed=True,
                 heading="Costs on small targets", segs=[
                     dict(say="Now the part many scalpers ignore: costs. Here's a second example, with example "
                              "numbers only.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Say a scalp aims for 30 cents, with a stop 20 cents away. On paper, that's a reward "
                              "of 1.5 times the risk.", show="Target 30 cents, stop 20 cents = 1.5 R"),
                     dict(say="Now add costs of 5 cents per share for the round trip: commission, the spread and "
                              "a little slippage.", show="Costs: 5 cents per share, round trip"),
                     dict(say="A win is now 30 minus 5, which is 25 cents. A loss is 20 plus 5, which is also 25 "
                              "cents.", show="Win: 30 - 5 = 25.  Loss: 20 + 5 = 25"),
                     dict(say="So after costs, the trade is only 1 to 1. The smaller the target, the bigger the "
                              "share that costs take.", show="After costs: 1 to 1, not 1.5 to 1"),
                     dict(say="Your real costs depend on your broker and your market, so check them, and always "
                              "include them when you test a scalping plan.", show="Check your own costs"),
                 ]),
            dict(id="tools", fixed=True, chapter="Measuring the mean", kind="compare", heading="Measuring the mean",
                 cols=["", "What it shows", "Watch out for"],
                 rows=[["Range middle", "Halfway between high and low", "Moves when the range changes"],
                       ["Moving average", "Average of recent closes", "Lags behind price"],
                       ["VWAP", "Average price, weighted by volume", "Resets each session"],
                       ["Bollinger Bands", "Bands around an average", "Price can ride a band"],
                       ["RSI", "Strength of recent moves", "Can stay stretched for long"]],
                 segs=[
                     dict(rows=0, say="Price action traders mostly use the range middle. But you'll hear about "
                                      "other tools, so here they are."),
                     dict(rows=1, say="The range middle is simply halfway between the high and the low. It's clear, "
                                      "but it moves if the range gets wider."),
                     dict(rows=2, say="A moving average is the average of recent closing prices. Like every "
                                      "indicator, it lags behind price."),
                     dict(rows=3, say="VWAP is the average price of the day, weighted by volume. Many platforms "
                                      "reset it at the start of each session."),
                     dict(rows=4, say="Bollinger Bands draw bands around a moving average. A common default is 20 "
                                      "periods and 2 standard deviations. In a trend, price can ride a band for a "
                                      "long time."),
                     dict(rows=5, say="RSI measures how strong recent moves were. A common default is 14 periods. "
                                      "It can stay stretched in a trend, so it's not a signal on its own. Check your "
                                      "platform's settings."),
                 ]),
            dict(id="failed", chapter="When the range breaks", kind="pattern", noise=0.015, path=_MR_FAIL,
                 marks=[dict(_MR_HIGH, phase=1), dict(_MR_LOW, phase=1),
                        dict(kind="hline", y=0.44, x0=26, x1=38, label="BUY", color="entry", phase=2),
                        dict(kind="hline", y=0.38, x0=26, x1=38, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=31, where="low", text="CLOSES BELOW", dx=-6, dy=0.12,
                             color="stop", phase=3)],
                 segs=[
                     dict(upto=26, phase=1, label="THE SAME RANGE",
                          say="Now an honest example of a range trade that fails. Illustrative only. The range "
                              "looks just as clean as before."),
                     dict(upto=29, phase=2, label="BUY AT THE LOW",
                          say="Price rejects the low, and the trader buys, with the stop below the range. The "
                              "bounce is tiny."),
                     dict(upto=32, phase=3, label="THE RANGE BREAKS",
                          say="Then sellers take over. Price closes below the range and hits the stop. The range "
                              "is over."),
                     dict(upto=38, phase=3, label="A NEW TREND",
                          say="Price keeps falling. That's why the stop sits outside the range. One planned loss "
                              "is fine. Buying again and again at an edge that has broken is not."),
                 ]),
            dict(id="skip", chapter="When to skip", kind="cards", heading="When to skip", segs=[
                dict(say="Knowing when not to trade a range is half of this strategy. Skip it in these "
                         "situations.", show=None),
                dict(say="When the higher timeframe is trending hard. The range is often a pause, and the break "
                         "usually goes with the trend.", show="The bigger trend is strong"),
                dict(say="When the range is too narrow. If the target is barely bigger than the stop plus costs, "
                         "the maths doesn't work.", show="The range is too narrow"),
                dict(say="Right before big scheduled news, or in the first minutes after it.",
                     show="Big news is due"),
                dict(say="When the touches are getting closer and closer to the edge, with each bounce smaller. "
                         "Pressure is building for a breakout.", show="Bounces are getting smaller"),
                dict(say="And when price has just closed outside the range. The range is over until a new one "
                         "forms.", show="Price just closed outside"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with range trading.", show=None),
                dict(say="One: trading in the middle of the range, where there's no clear edge and no clear "
                         "stop.", show="1. Trading in the middle"),
                dict(say="Two: moving the stop when price breaks the range, hoping it comes back. Sometimes it "
                         "doesn't.", show="2. Moving the stop on a break"),
                dict(say="Three: forgetting costs. A strategy that wins on paper can lose once commissions and "
                         "the spread are included.", show="3. Ignoring costs"),
                dict(say="Four: overtrading. Small targets tempt you to take dozens of trades a day, and every "
                         "trade adds cost and stress.", show="4. Too many trades"),
                dict(say="And five: calling every pause a range. Two touches on each side is only the minimum. It "
                         "doesn't mean the range will hold.", show="5. Seeing ranges everywhere"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A range trade checklist",
                 nodes=[("Range?", "2+ touches each side"), ("Context?", "Flat, no big news"),
                        ("Edge?", "Rejection, then close"), ("Maths?", "Reward beats costs"),
                        ("Plan?", "Stop outside, size")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, is there a real range, with at least two "
                                      "touches on each side?"),
                     dict(upto=1, say="Second, is the context right? A flat higher timeframe, and no big news due."),
                     dict(upto=2, say="Third, is price at an edge, with a rejection and a close back toward the "
                                      "middle?"),
                     dict(upto=3, say="Fourth, does the maths work? The distance to the middle should be clearly "
                                      "bigger than the stop plus your costs."),
                     dict(upto=4, say="And fifth, is the plan complete? A stop outside the range, and a position "
                                      "size that keeps the loss within your limit."),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Test this on past charts and in a demo account first. Ranges look easy in "
                              "hindsight, and much harder live."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price rejects the range low and closes higher. Where is the first target?",
                          options=["The middle of the range", "Below the range low", "Twice the range above"],
                          answer=0,
                          pattern=dict(path=_MR_PATH, noise=0.015, upto=28, phase=1, reveal_upto=32,
                                       reveal_phase=2,
                                       marks=[dict(_MR_HIGH, phase=1), dict(_MR_LOW, phase=1),
                                              dict(_MR_MID, phase=2)])),
                     dict(text="Which of these is a reason to skip a range trade?",
                          options=["Two clean touches on each side", "Big news due in five minutes",
                                   "A flat higher timeframe"], answer=1, tag="SKIP OR TRADE?"),
                     dict(text="Target 30 cents, stop 20 cents, costs 5 cents. Reward to risk after costs?",
                          options=["1.5 to 1", "1 to 1", "2 to 1"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price rejects the range low and closes higher. Where is the "
                             "first target? A, the middle of the range. B, below the range low. Or C, twice the "
                             "range height above.",
                          "The answer is A, the middle of the range.",
                          "Mean reversion aims for the average. In a range, that's the middle. Some traders aim a "
                          "second part of the trade near the other edge.") +
                       _q(1, "Question two. Which of these is a reason to skip a range trade? A, two clean touches "
                             "on each side. B, big news due in five minutes. Or C, a flat higher timeframe.",
                          "The answer is B, big news due in five minutes.",
                          "Big news can blow through both edges of a range. A and C are conditions you want.") +
                       _q(2, "Question three. These are example numbers. A scalp targets 30 cents, with a stop 20 "
                             "cents away and costs of 5 cents. What is the reward to risk after costs? A, 1.5 to 1. "
                             "B, 1 to 1. Or C, 2 to 1.",
                          "The answer is B, 1 to 1.",
                          "The win becomes 30 minus 5, which is 25. The loss becomes 20 plus 5, which is also 25. "
                          "Small targets feel costs the most.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Mean reversion is the idea that a stretched price often drifts back toward its average. "
                         "Often, not always.", show="Stretched price often drifts back"),
                dict(say="Range scalping trades short moves from the edges of a clear range toward the middle.",
                     show="Trade from the edges toward the middle"),
                dict(say="Wait for a rejection and a close. Put the stop just outside the range, and aim first "
                         "for the middle.", show="Rejection, close, stop outside, middle"),
                dict(say="Costs matter most on small targets, so include them in every test.",
                     show="Include costs in every test"),
                dict(say="Skip strong trends, narrow ranges and big news. When a range breaks, it's over.",
                     show="Skip trends, narrow ranges and news"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll do the opposite: trend following and pullback "
                         "continuation, trading with the trend instead of against the edges.",
                     show="Next: Trend Following and Pullbacks"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding ten clear ranges on "
                         "past charts, and marking their edges and middles.", show="Practice: mark 10 past ranges"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-36  (topics 319, 329)
    "b36_trend_following_pullback_continuation": dict(
        code="B-36", track="B", topics=[319, 329], playlist=PRICE_ACTION,
        title="Trend Following and Pullback Continuation",
        titles=["Trend Following and Pullback Continuation Explained for Beginners",
                "How to Trade Pullbacks in a Trend: Entry, Stop, Target and Trailing Stops",
                "Trend Following Strategy for Beginners: Buy the Pullback, Not the Top"],
        thumb=("TREND", "FOLLOWING", "PULLBACKS"), thumb_tag="FULL LESSON",
        thumb_setup="trendline_bounce", panel_tag="PRICE ACTION\nlesson 36",
        level="Price Action Masterclass - lesson 36", seo_setup="trendline_bounce",
        extra_tags=["trend following", "trend following strategy", "pullback trading", "pullback continuation",
                    "buy the pullback", "trailing stop", "higher highs higher lows", "price action for beginners"],
        hashtags=["#trendfollowing", "#pullback", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 36 of the Price Action Masterclass. Learn trend following and the pullback continuation "
                 "setup: how to confirm a trend, where a pullback entry triggers, where the stop and target go, "
                 "and how a trailing stop can manage the trade, with example numbers. Includes a pullback that "
                 "turns into a reversal, when to skip, common mistakes, a checklist and a quiz."),
        objectives=["What trend following means, and why it feels hard",
                    "The conditions for a trend worth following",
                    "The pullback continuation setup, step by step",
                    "Entry, stop and target with example numbers",
                    "Fixed targets vs trailing stops",
                    "A failed pullback, when to skip, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="MOVE WITH THE TREND", noise=0.015,
                 path=_TF_PATH,
                 segs=[
                     dict(upto=21, phase=1,
                          say="When a market is trending, every dip can look like the end of the move. But often, "
                              "it's just a pause before the next leg."),
                     dict(upto=27, phase=1,
                          say="Trend followers don't try to call the top or the bottom. They wait for the trend to "
                              "pause, and then join it in the same direction."),
                     dict(upto=38, phase=1,
                          say="In this lesson you'll learn trend following and the pullback continuation setup: "
                              "the conditions, the entry, the stop, the target, and what happens when it fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what trend following means, and why it feels uncomfortable at first.",
                     show="What trend following means"),
                dict(say="Then the conditions that make a trend worth following.", show="The setup conditions"),
                dict(say="Next, the pullback continuation setup, step by step, and three ways to enter.",
                     show="Pullback continuation, step by step"),
                dict(say="Then a worked example with example numbers, and how to manage the trade with a fixed "
                         "target or a trailing stop.", show="A worked example, and trailing stops"),
                dict(say="And finally, a pullback that fails, when to skip, a checklist, and a quiz.",
                     show="A failed pullback, skips, and a quiz"),
            ]),
            dict(id="what_tf", chapter="What is trend following?", kind="cards",
                 heading="What is trend following?", segs=[
                     dict(say="Let's define it.", show=None),
                     dict(say="Trend following means trading in the direction the market is already moving. In an "
                              "uptrend you look to buy. In a downtrend you look to sell.",
                          show="Trade in the direction of the trend"),
                     dict(say="From the market structure lesson, an uptrend makes higher highs and higher lows. A "
                              "downtrend makes lower highs and lower lows.", show="Uptrend: higher highs, higher lows"),
                     dict(say="Trend followers accept that they will never buy the exact bottom or sell the exact "
                              "top. They give up the start and the end of the move.",
                          show="You give up the start and the end"),
                     dict(say="Results often come from a few bigger winners and many small losses, because trends "
                              "don't start every day. That takes patience, and strict stops.",
                          show="Few big winners, many small losses"),
                     dict(say="It also feels wrong at first. Buying after price has already gone up is hard for "
                              "most beginners. That's why the pullback matters.",
                          show="It feels wrong to buy after a rise"),
                     dict(say="Trend following works on any timeframe, from 5 minute charts to weekly charts. The "
                              "rules in this lesson stay the same. Only the size of the moves and the stops "
                              "change.", show="Any timeframe, same rules"),
                 ]),
            dict(id="conditions", chapter="Is there a trend?", kind="flow", heading="Is there a trend?",
                 nodes=[("Structure", "Higher highs and lows"), ("Higher TF", "Points the same way"),
                        ("Clean swings", "Not choppy"), ("Pullback", "Shallow, holds a level"),
                        ("Room", "Space to next level")],
                 segs=[
                     dict(upto=0, say="Before you follow a trend, check five things. First, structure. At least two "
                                      "higher highs and two higher lows for an uptrend, or the mirror for a "
                                      "downtrend."),
                     dict(upto=1, say="Second, the higher timeframe. A trend on your chart that goes against the "
                                      "bigger chart is weaker. We'll go deeper into this in the next lesson."),
                     dict(upto=2, say="Third, clean swings. The moves in the trend direction should be bigger and "
                                      "faster than the pullbacks."),
                     dict(upto=3, say="Fourth, the pullback itself. You want it to slow down and hold above a "
                                      "level, like the last swing high or the last higher low."),
                     dict(upto=4, say="And fifth, room to run. If a big resistance level sits just above, there may "
                                      "not be enough space for a target."),
                     dict(upto=4, note="Five checks, every time.",
                          say="Many traders also look at a moving average, like a 20 or 50 period average, to "
                              "see the slope. It's a helper, not a signal. It lags behind price."),
                 ]),
            dict(id="pb_chart", chapter="Pullback, step by step", kind="pattern", noise=0.015, path=_TF_PATH,
                 panel=["Uptrend", "Pullback", "Holds old high", "Trigger candle", "Next leg"],
                 marks=[dict(m, phase=1) for m in _TF_SWINGS] +
                       [dict(kind="hline", y=0.46, x0=11, x1=30, label="OLD HIGH", color="muted", dashed=True,
                             phase=3),
                        dict(kind="point", at=25, where="low", label="PULLBACK LOW", phase=3),
                        dict(kind="arrow", at=27, where="high", text="TRIGGER", dx=-4, dy=0.14, color="up",
                             phase=4)],
                 segs=[
                     dict(upto=21, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. Price makes higher highs and "
                              "higher lows. The uptrend is clear."),
                     dict(upto=25, phase=2, step=1,
                          say="Then price pulls back. The candles get smaller, and the drop is slower than the rise "
                              "before it. That's a healthy pullback."),
                     dict(upto=26, phase=3, step=2,
                          say="The pullback stops well above the old swing high. Old resistance is acting as "
                              "support, and the low of the pullback is a new higher low."),
                     dict(upto=28, phase=4, step=3,
                          say="Then a strong candle closes higher, turning up from the pullback. That's the "
                              "trigger. Buyers are back."),
                     dict(upto=38, phase=5, step=4,
                          say="In this example the trend continues to a new high. The trader joined the trend "
                              "after a pause, instead of chasing the top of a big candle."),
                 ]),
            dict(id="entries", chapter="Three ways to enter", kind="compare", heading="Three ways to enter",
                 cols=["", "Close higher", "Break of high", "Limit at level"],
                 rows=[["Trigger", "A strong candle closes up", "Price breaks the last candle's high",
                        "An order waits at the level"],
                       ["Proof", "Some", "More", "None yet"],
                       ["Price", "Middle", "Worst", "Best"],
                       ["Risk", "Late if the candle is big", "Fewer fills, worse price", "Fills even if it breaks"]],
                 segs=[
                     dict(rows=0, say="There are three common ways to enter a pullback."),
                     dict(rows=1, say="You can buy when a strong candle closes higher, when price breaks above the "
                                      "high of the last pullback candle, or with a limit order waiting at the "
                                      "level."),
                     dict(rows=2, say="The break of the high gives the most proof that buyers are back. The limit "
                                      "order gives no proof at all. It fills before anything has turned."),
                     dict(rows=3, say="But the limit order gets the best price, and the break of the high gets the "
                                      "worst."),
                     dict(rows=4, say="Each has a risk. A big trigger candle can make you late. A break entry may "
                                      "not fill. And a limit order also fills when the level is about to break. "
                                      "Pick one, and test it."),
                 ]),
            dict(id="depth", chapter="How deep is too deep?", kind="cards", heading="How deep is too deep?",
                 segs=[
                     dict(say="Not every pullback is a buying chance. Depth tells you a lot.", show=None),
                     dict(say="A shallow pullback, where buyers step in quickly, usually means the trend is "
                              "strong.", show="Shallow pullback: strong trend"),
                     dict(say="Good places for a pullback to stop are the old swing high, a previous breakout "
                              "level, or a rising trendline.", show="Old high, breakout level, trendline"),
                     dict(say="A pullback that breaks below the last higher low is no longer a pullback. The "
                              "structure has changed.", show="Below the last higher low? Not a pullback"),
                     dict(say="Some traders also use a moving average as a rough guide, for example a 20 period "
                              "average. Check your platform's settings, and remember it lags.",
                          show="A moving average is a rough guide"),
                     dict(say="And a pullback that is fast and violent, with big candles against the trend, is a "
                              "warning, even if it hasn't broken anything yet.", show="Fast, violent pullback: warning"),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015, path=_TF_PATH,
                 panel=["High 52.00", "Low 50.20", "Buy 51.00", "Stop 50.00", "Target 53 (2R)"],
                 marks=[dict(kind="hline", y=0.60, x0=19, label="HIGH 52.00", color="muted", dashed=True,
                             phase=1, until=5),
                        dict(kind="point", at=25, where="low", label="50.20", phase=2),
                        dict(kind="hline", y=0.55, x0=25, label="BUY 51.00", color="entry", phase=3),
                        dict(kind="hline", y=0.50, x0=25, label="STOP 50.00", color="stop", phase=4),
                        dict(kind="hline", y=0.65, x0=25, label="TARGET 53.00", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=21, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers, not a real trade. The "
                              "trend has just made a high at 52 dollars."),
                     dict(upto=26, phase=2, step=1,
                          say="Price pulls back to a low of 50.20, which stays above the old swing high. The trend "
                              "structure is intact."),
                     dict(upto=28, phase=3, step=2,
                          say="A strong candle closes at 51, and the trader buys there, at 51."),
                     dict(upto=28, phase=4, step=3,
                          say="The stop goes just below the pullback low, at 50. The risk is 51 minus 50, which is "
                              "1 dollar per share. Risking 100 dollars, that's 100 shares."),
                     dict(upto=28, phase=5, step=4,
                          say="A 2 R target is 2 times 1, which is 2 above the entry. 51 plus 2 is 53. Notice the "
                              "old high at 52 sits on the way. Price may pause there."),
                     dict(upto=38, phase=5, step=4,
                          say="In this example price reached 53, a gain of about 200 dollars before costs. If it "
                              "had fallen to 50 instead, the loss would have been about 100 dollars, plus costs."),
                 ]),
            dict(id="trail", chapter="Trailing the stop", kind="pattern", noise=0.015, path=_TRAIL_PATH,
                 marks=[dict(kind="hline", y=0.23, x0=7, x1=14, label="TRAILING STOP", color="stop", phase=1,
                             until=2),
                        dict(kind="hline", y=0.34, x0=14, x1=21, label="TRAILING STOP", color="stop", phase=2,
                             until=3),
                        dict(kind="hline", y=0.46, x0=21, x1=28, label="TRAILING STOP", color="stop", phase=3,
                             until=4),
                        dict(kind="hline", y=0.59, x0=28, x1=37, label="TRAILING STOP", color="stop", phase=4),
                        dict(kind="arrow", at=35, where="low", text="STOPPED OUT", dx=-5, dy=0.12, color="stop",
                             phase=5)],
                 segs=[
                     dict(upto=12, phase=1, label="STOP UNDER THE HIGHER LOW",
                          say="Another way to manage a trend trade is a trailing stop. Illustrative only. After "
                              "entry, the stop sits just below the last higher low."),
                     dict(upto=19, phase=2, label="NEW HIGHER LOW, STOP MOVES UP",
                          say="Each time the trend makes a new higher low and then a new high, the trader moves "
                              "the stop up, to just below that new higher low."),
                     dict(upto=26, phase=3, label="AND AGAIN",
                          say="The stop only ever moves in the direction of the trade. Never back."),
                     dict(upto=33, phase=4, label="AND AGAIN",
                          say="As long as the structure holds, the trade stays open. There's no fixed target."),
                     dict(upto=38, phase=5, label="THE TREND BREAKS",
                          say="Finally a pullback breaks the last higher low and hits the stop. The trader gives "
                              "back part of the move, but keeps most of the trend."),
                 ]),
            dict(id="manage", chapter="Fixed target or trailing?", kind="compare",
                 heading="Fixed target or trailing stop?",
                 cols=["", "Fixed target", "Trailing stop"],
                 rows=[["How", "Exit at a set price, like 2R", "Stop follows each higher low"],
                       ["Strength", "Simple, wins are banked", "Can catch a long trend"],
                       ["Weakness", "Misses big trends", "Gives back part of the move"],
                       ["Win rate", "Usually higher", "Usually lower"],
                       ["Mix", "Take part at 2R...", "...and trail the rest"]],
                 segs=[
                     dict(rows=0, say="So which is better, a fixed target or a trailing stop? Neither. They're "
                                      "different trade-offs."),
                     dict(rows=1, say="A fixed target exits at a set price, like 2 R. A trailing stop follows the "
                                      "trend, one higher low at a time."),
                     dict(rows=2, say="The fixed target is simple, and the win is banked. The trailing stop can "
                                      "catch the rare long trend."),
                     dict(rows=3, say="But the fixed target misses those big trends, and the trailing stop always "
                                      "gives back part of the move before it exits."),
                     dict(rows=4, say="Fixed targets are usually hit more often. Trailing stops usually win less "
                                      "often, but some wins are bigger. Test which suits you."),
                     dict(rows=5, say="Many traders mix them: take part of the position off at a fixed target, and "
                                      "trail the rest."),
                 ]),
            dict(id="failed", chapter="When the pullback fails", kind="pattern", noise=0.015, path=_TF_FAIL,
                 marks=[dict(m, phase=1) for m in _TF_SWINGS] +
                       [dict(kind="hline", y=0.55, x0=25, x1=39, label="BUY", color="entry", phase=2),
                        dict(kind="hline", y=0.50, x0=25, x1=39, label="STOP", color="stop", phase=2),
                        dict(kind="point", at=32, where="low", label="LOWER LOW", phase=3),
                        dict(kind="point", at=34, where="high", label="LH", circle=False, phase=4)],
                 segs=[
                     dict(upto=26, phase=1, label="A NORMAL PULLBACK?",
                          say="Now an honest example of a pullback that fails. Illustrative only. The trend and the "
                              "pullback look just like before."),
                     dict(upto=29, phase=2, label="BUY, STOP BELOW",
                          say="A trigger candle closes higher, and the trader buys, with the stop below the "
                              "pullback low."),
                     dict(upto=33, phase=3, label="LOWER LOW",
                          say="But the bounce stalls. Price falls through the pullback low and hits the stop. That "
                              "drop makes a lower low."),
                     dict(upto=39, phase=4, label="TREND OVER",
                          say="Next comes a lower high, and price keeps falling. The uptrend is over. The stop "
                              "turned a trend change into one small, planned loss."),
                 ]),
            dict(id="skip", chapter="When to skip", kind="cards", heading="When to skip", segs=[
                dict(say="Trend following only works when there's a trend. Skip it in these situations.",
                     show=None),
                dict(say="When price is chopping sideways, with no clear higher highs and higher lows.",
                     show="No clear structure, just chop"),
                dict(say="When the move is already very stretched, after many big candles in a row. The next "
                         "pullback may be deep.", show="The move is very stretched"),
                dict(say="When the pullback is fast and violent, or breaks the last higher low.",
                     show="A violent or broken pullback"),
                dict(say="When a big level sits just above, leaving no room for the target.",
                     show="No room to the next level"),
                dict(say="And right before big scheduled news, when trends can reverse in seconds.",
                     show="Big news is due"),
                dict(say="And after two losing pullback trades in the same trend on the same day. The trend may be "
                         "tiring, or already ending. Step back and look again.",
                     show="Two losses in the same trend"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with trend following.", show=None),
                dict(say="One: chasing a big candle instead of waiting for the pullback. The stop ends up far "
                         "away.", show="1. Chasing big candles"),
                dict(say="Two: buying every dip, even after the structure has broken.",
                     show="2. Buying dips after a break"),
                dict(say="Three: calling the top. Selling short in a strong uptrend because it feels too high is "
                         "fighting the trend.", show="3. Trying to call the top"),
                dict(say="Four: moving a trailing stop back down, to give the trade more room. That turns a small "
                         "give-back into a big loss.", show="4. Moving a trailing stop back"),
                dict(say="And five: expecting every trend to last. Most pullback trades end with a small win or a "
                         "small loss. The big trends are rare.", show="5. Expecting every trend to run"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A pullback checklist",
                 nodes=[("Trend?", "Two HH, two HL"), ("Pullback?", "Slow, holds a level"),
                        ("Trigger?", "Close, break or limit"), ("Stop?", "Below pullback low"),
                        ("Plan?", "Size, target or trail")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, is there a real trend, with at least two "
                                      "higher highs and two higher lows, and a higher timeframe that agrees?"),
                     dict(upto=1, say="Second, is the pullback healthy? Slower than the rise, and holding a level."),
                     dict(upto=2, say="Third, which trigger are you using? Decide before the trade, not during it."),
                     dict(upto=3, say="Fourth, where is the stop? Just beyond the pullback low, where the trend idea "
                                      "is clearly wrong."),
                     dict(upto=4, say="And fifth, is the plan complete? A size that fits your risk, and a fixed "
                                      "target, a trailing stop, or both."),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Practise this on past charts and in a demo account first. Nothing works every time, "
                              "and trends end without warning."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Higher highs and higher lows. Price pulls back and holds. What is the trend trade?",
                          options=["Sell short", "Look to buy after a trigger", "Buy at the highest high"],
                          answer=1,
                          pattern=dict(path=_TF_PATH, noise=0.015, upto=26, phase=1, reveal_upto=28,
                                       reveal_phase=2,
                                       marks=[dict(m, phase=1) for m in _TF_SWINGS] +
                                             [dict(kind="arrow", at=27, where="high", text="TRIGGER", dx=-4,
                                                   dy=0.14, color="up", phase=2)])),
                     dict(text="In an uptrend, which pullback is no longer a pullback?",
                          options=["One that holds the old high", "One that breaks the last higher low",
                                   "One with small candles"], answer=1, tag="STILL A PULLBACK?"),
                     dict(text="Buy 51, stop 50. Where is a 2R target?",
                          options=["52", "53", "54"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price makes higher highs and higher lows, then pulls back "
                             "and holds. What is the trend trade? A, sell short. B, look to buy after a trigger. Or "
                             "C, buy at the highest high.",
                          "The answer is B, look to buy after a trigger.",
                          "Trend followers trade with the trend, after a pause, and only once a trigger shows "
                          "buyers are back.") +
                       _q(1, "Question two. In an uptrend, which pullback is no longer a pullback? A, one that holds "
                             "the old high. B, one that breaks the last higher low. Or C, one with small candles.",
                          "The answer is B.",
                          "Breaking the last higher low changes the structure. The trend may be ending, so it's "
                          "not a pullback any more.") +
                       _q(2, "Question three. These are example numbers. You buy at 51 with a stop at 50. Where is "
                             "a 2 R target? A, 52. B, 53. Or C, 54.",
                          "The answer is B, 53.",
                          "The risk is 1. Two times 1 is 2, and 51 plus 2 is 53.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Trend following means trading in the direction of the trend, and giving up the exact "
                         "top and bottom.", show="Trade with the trend"),
                dict(say="Confirm the trend with structure, a higher timeframe that agrees, and clean swings.",
                     show="Structure, higher timeframe, clean swings"),
                dict(say="Wait for a healthy pullback that holds a level, then a trigger.",
                     show="Healthy pullback, then a trigger"),
                dict(say="Put the stop below the pullback low. Use a fixed target, a trailing stop, or both.",
                     show="Stop below the pullback. Target or trail."),
                dict(say="If the pullback breaks the last higher low, the idea is wrong. Accept the small loss.",
                     show="Broken structure: accept the loss"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll add a second chart: multi-timeframe continuation, "
                         "and session breakouts.", show="Next: Multi-Timeframe and Sessions"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by marking ten pullbacks in past "
                         "trends, and noting which ones held.", show="Practice: mark 10 past pullbacks"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-37  (topics 322, 323)
    "b37_multi_timeframe_session_breakouts": dict(
        code="B-37", track="B", topics=[322, 323], playlist=PRICE_ACTION,
        title="Multi-Timeframe Continuation and Session Breakouts",
        titles=["Multi-Timeframe Continuation and Session Breakouts Explained for Beginners",
                "How to Use a Higher Timeframe for Direction (Closed Bars Only) and Trade Session Breakouts",
                "Multi-Timeframe Trading and Session Breakouts: Entry, Stop, Target and Look-Ahead Bias"],
        thumb=("MULTI", "TIMEFRAME", "& SESSIONS"), thumb_tag="FULL LESSON",
        thumb_setup="orb", panel_tag="PRICE ACTION\nlesson 37",
        level="Price Action Masterclass - lesson 37", seo_setup="orb",
        extra_tags=["multi timeframe analysis", "multiple time frame trading", "higher timeframe trend",
                    "session breakout", "london session breakout", "asian range breakout", "look ahead bias",
                    "day trading for beginners", "price action for beginners"],
        hashtags=["#multitimeframe", "#sessionbreakout", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 37 of the Price Action Masterclass. Learn multi-timeframe continuation, where a higher "
                 "timeframe gives the direction and a lower timeframe gives the entry, and why you must only use "
                 "closed higher-timeframe candles to avoid look-ahead bias. Then learn session breakouts, trading "
                 "a break of a quiet session's range when a busier session opens, with example numbers, a failed "
                 "breakout, when to skip and a quiz."),
        objectives=["How two timeframes work together",
                    "Look-ahead bias, and why only closed candles count",
                    "Multi-timeframe continuation, with example numbers",
                    "What trading sessions are, and session breakouts",
                    "A session breakout worked example",
                    "A failed breakout, when to skip, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="TWO CHARTS, ONE PLAN", noise=0.015,
                 path=_MTF_PATH,
                 segs=[
                     dict(upto=28, phase=1, agg=4, label="ONE HOUR CANDLES",
                          say="This is an illustrative one hour chart. Higher highs and higher lows. The bigger "
                              "picture is pointing up."),
                     dict(upto=28, phase=1, label="SAME DATA, 15 MINUTE CANDLES",
                          say="Now the same price data on a 15 minute chart. Every hour becomes four candles, and "
                              "you can see the small pullbacks inside the trend."),
                     dict(upto=40, phase=1, label="SAME DATA, 15 MINUTE CANDLES",
                          say="In this lesson you'll learn to use the bigger chart for direction and the smaller "
                              "one for the entry, why only finished candles count, and how session breakouts "
                              "work."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, how two timeframes work together, and which pairs traders often use.",
                     show="How two timeframes work together"),
                dict(say="Then look-ahead bias: a hidden mistake that makes strategies look better than they are.",
                     show="Look-ahead bias: closed candles only"),
                dict(say="Next, multi-timeframe continuation, step by step, with example numbers.",
                     show="Multi-timeframe continuation"),
                dict(say="Then trading sessions, and how a break of a quiet session's range can be traded.",
                     show="Sessions and session breakouts"),
                dict(say="And finally, a failed breakout, when to skip, and a quiz.",
                     show="A failed breakout, skips, and a quiz"),
            ]),
            dict(id="idea", chapter="Two timeframes", kind="cards", heading="Two timeframes, two jobs", segs=[
                dict(say="In the multi-timeframe lesson earlier in this series, you saw that every chart is part "
                         "of a bigger chart. Now we turn that into a strategy.", show=None),
                dict(say="The higher timeframe has one job: direction. Is the bigger trend up, down or sideways?",
                     show="Higher timeframe: the direction"),
                dict(say="The lower timeframe has a different job: timing. It shows the pullback, the trigger "
                         "and a tighter stop.", show="Lower timeframe: the timing"),
                dict(say="Multi-timeframe continuation means taking lower timeframe entries only in the "
                         "direction of the higher timeframe trend.", show="Only trade with the bigger trend"),
                dict(say="Many traders keep the two timeframes about four to six times apart. Far enough to show "
                         "different things, close enough to stay connected.", show="Often 4 to 6 times apart"),
                dict(say="It doesn't make trades safe. It just removes many trades that fight the bigger "
                         "picture.", show="Fewer trades against the big picture"),
            ]),
            dict(id="pairs", fixed=True, chapter="Common pairs", kind="compare", heading="Common timeframe pairs",
                 cols=["", "Higher (direction)", "Lower (entry)"],
                 rows=[["Swing trading", "Daily", "1 hour or 4 hour"],
                       ["Day trading", "1 hour", "15 minute or 5 minute"],
                       ["Fast day trading", "15 minute", "3 minute or 1 minute"],
                       ["Rule of thumb", "Shows the trend", "Shows the pullback"]],
                 segs=[
                     dict(rows=0, say="Here are some common pairs. They're examples, not rules."),
                     dict(rows=1, say="A swing trader might use the daily chart for direction, and a one hour or "
                                      "four hour chart for entries."),
                     dict(rows=2, say="A day trader might use the one hour chart for direction, and the 15 minute "
                                      "or 5 minute chart for entries."),
                     dict(rows=3, say="A faster day trader might use the 15 minute chart for direction, and a 3 "
                                      "minute or 1 minute chart for entries."),
                     dict(rows=4, say="Whatever you pick, the higher chart shows the trend, and the lower chart "
                                      "shows the pullback inside it. Pick one pair and stick with it."),
                 ]),
            dict(id="lookahead", chapter="Closed candles only", kind="cards", fixed=True,
                 heading="Closed candles only", segs=[
                     dict(say="Now one of the most important rules in this lesson.", show=None),
                     dict(say="A one hour candle isn't finished until the hour is over. Until then, its high, low "
                              "and close can still change.", show="An unfinished candle can still change"),
                     dict(say="Say it's 10:15. The 10 o'clock candle has only one 15 minute candle inside it so "
                              "far. It might end the hour green, or red.", show="At 10:15, the 10:00 candle is unfinished"),
                     dict(say="If a backtest reads that candle's final close at 10:15, it uses information nobody "
                              "had at 10:15. That's called look-ahead bias.", show="LOOK-AHEAD BIAS: using the future"),
                     dict(say="Look-ahead bias makes a strategy look much better on past charts than it can ever "
                              "be live.", show="It makes backtests look too good"),
                     dict(say="The rule is simple. Use only the last closed higher timeframe candle. At 10:15, "
                              "that's the candle from 9 to 10.", show="Use the last CLOSED candle only"),
                 ]),
            dict(id="forming", chapter="An unfinished candle", kind="pattern", noise=0.015, path=_MTF_PATH,
                 marks=[dict(kind="text", x=28.5, y=0.40, text="STILL FORMING", color="accent", size=22,
                             phase=1, until=2),
                        dict(kind="text", x=29.5, y=0.40, text="NOW CLOSED", color="up", size=22, phase=2)],
                 segs=[
                     dict(upto=30, phase=1, agg=4, label="ONE HOUR CANDLES",
                          say="Here's the illustrative hourly chart again. The last candle on the right only has "
                              "two of its four 15 minute candles. It's still forming."),
                     dict(upto=30, phase=1, agg=4, label="ONE HOUR CANDLES",
                          say="Right now it's a small candle, and it could still end the hour almost anywhere. "
                              "The hour isn't over, so you can't use it yet. You can only use the candles before it."),
                     dict(upto=32, phase=2, agg=4, label="ONE HOUR CANDLES",
                          say="Now the hour is over. The candle has finished, and only now can it be part of your "
                              "higher timeframe decision."),
                     dict(upto=32, phase=2, agg=4, label="ONE HOUR CANDLES",
                          say="On a live chart this happens on its own. In a spreadsheet or a coded backtest, you "
                              "have to make sure of it yourself."),
                 ]),
            dict(id="mtf_chart", chapter="Continuation, step by step", kind="pattern", noise=0.015,
                 path=_MTF_PATH,
                 panel=["1h: uptrend", "Switch to 15m", "Pullback holds", "15m trigger", "Trend resumes"],
                 marks=[dict(kind="point", at=17, where="low", label="HL", circle=False, phase=1),
                        dict(kind="point", at=23, where="high", label="HH", circle=False, phase=1),
                        dict(kind="point", at=28, where="low", label="PULLBACK LOW", phase=3),
                        dict(kind="arrow", at=30, where="high", text="TRIGGER", dx=-4, dy=0.14, color="up",
                             phase=4)],
                 segs=[
                     dict(upto=24, phase=1, step=0, agg=4, label="ONE HOUR: DIRECTION",
                          say="Step one, on the one hour chart. Using only closed candles, the trend is up: "
                              "higher highs and higher lows. So you only look for buys."),
                     dict(upto=24, phase=1, step=1, label="15 MINUTE: TIMING",
                          say="Step two, switch to the 15 minute chart. You're not looking for a new idea here, "
                              "only a good moment to join the hourly trend."),
                     dict(upto=30, phase=3, step=2, label="15 MINUTE: TIMING",
                          say="Step three, wait for a pullback on the 15 minute chart. It slows down and holds "
                              "above the last hourly higher low."),
                     dict(upto=31, phase=4, step=3, label="15 MINUTE: TIMING",
                          say="Step four, the trigger. A 15 minute candle closes strongly higher, turning up from "
                              "the pullback."),
                     dict(upto=40, phase=4, step=4, label="15 MINUTE: TIMING",
                          say="In this example, the hourly trend resumed. The stop sat under the 15 minute "
                              "pullback, which is much tighter than a stop on the hourly chart."),
                 ]),
            dict(id="mtf_worked", chapter="Worked example: MTF", kind="pattern", fixed=True, noise=0.015,
                 path=_MTF_PATH,
                 panel=["1h: uptrend", "15m low 69.80", "Buy 70.60", "Stop 69.60", "Target 72.60 (2R)"],
                 marks=[dict(kind="point", at=28, where="low", label="69.80", phase=2),
                        dict(kind="hline", y=0.53, x0=28, label="BUY 70.60", color="entry", phase=3),
                        dict(kind="hline", y=0.48, x0=28, label="STOP 69.60", color="stop", phase=4),
                        dict(kind="hline", y=0.63, x0=28, label="TARGET 72.60", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=28, phase=1, step=0, agg=4, label="ONE HOUR: CLOSED CANDLES",
                          say="Now example numbers. These are made-up teaching numbers, not a real trade. The last "
                              "closed hourly candles show an uptrend, so the plan is to buy only."),
                     dict(upto=29, phase=2, step=1, label="15 MINUTE",
                          say="On the 15 minute chart, price pulls back to a low of 69.80."),
                     dict(upto=31, phase=3, step=2, label="15 MINUTE",
                          say="A strong 15 minute candle closes at 70.60, and the trader buys there, at 70.60."),
                     dict(upto=31, phase=4, step=3, label="15 MINUTE",
                          say="The stop goes just below the pullback low, at 69.60. The risk is 70.60 minus 69.60, "
                              "which is 1 dollar per share. Risking 100 dollars, that's 100 shares."),
                     dict(upto=31, phase=5, step=4, label="15 MINUTE",
                          say="A 2 R target is 2 dollars above the entry. 70.60 plus 2 is 72.60."),
                     dict(upto=40, phase=5, step=4, label="15 MINUTE",
                          say="In this example price reached 72.60. A stop under the last hourly higher low would "
                              "have been much further away, so the same 100 dollars of risk would have bought far "
                              "fewer shares."),
                 ]),
            dict(id="sessions", chapter="What is a session?", kind="cards", heading="What is a session?", segs=[
                dict(say="Now the second half of this lesson: sessions.", show=None),
                dict(say="A trading session is a block of hours when one region's traders are most active. The "
                         "big three are often called Asia, London and New York.",
                     show="Asia, London and New York"),
                dict(say="Markets that trade almost around the clock, like forex and many futures, often move "
                         "quietly in one session and much more when the next one opens.",
                     show="Quiet in one session, busy in the next"),
                dict(say="A session breakout means marking the high and low of a quiet session, then trading a "
                         "break of that range when a busier session begins.",
                     show="Mark a quiet range, trade its break"),
                dict(say="A common example is the Asian session range, traded when London opens. It's the same "
                         "box, break and plan idea as the opening range lesson.",
                     show="Example: Asian range, London open"),
                dict(say="Session times are approximate. They shift with daylight saving, and not every country "
                         "changes its clocks on the same day.", show="Times shift with daylight saving"),
            ]),
            dict(id="hours", chapter="Rough session hours", kind="compare", fixed=True,
                 heading="Rough session hours (Eastern Time)",
                 cols=["", "Rough hours, ET", "Often"],
                 rows=[["Asia", "About 7 PM to 4 AM", "Quieter for many markets"],
                       ["London", "About 3 AM to 12 PM", "Busier, often sets direction"],
                       ["New York", "About 8 AM to 5 PM", "Busy, overlaps with London"],
                       ["US stocks", "9:30 AM to 4 PM", "The regular stock session"]],
                 segs=[
                     dict(rows=0, say="Here are rough session hours in US Eastern Time. They're approximate, and "
                                      "they shift with daylight saving. Always check your market's hours."),
                     dict(rows=1, say="The Asian session runs roughly from 7 in the evening to 4 in the morning. "
                                      "For many markets, it's the quieter one."),
                     dict(rows=2, say="London runs roughly from 3 in the morning to noon. It's often busier, and "
                                      "many traders watch how it treats the Asian range."),
                     dict(rows=3, say="New York runs roughly from 8 in the morning to 5 in the afternoon. The "
                                      "overlap with London is often the busiest part of the day."),
                     dict(rows=4, say="And the regular US stock session runs from 9:30 in the morning to 4 in the "
                                      "afternoon, Eastern Time."),
                 ]),
            dict(id="sess_chart", chapter="Session breakout", kind="pattern", noise=0.015, path=_SESS_PATH,
                 panel=["Quiet range", "Busy session", "Close above", "Retest", "Follow-through"],
                 marks=[dict(_SESS_ZONE, phase=1), dict(_SESS_MARKS[1], phase=1),
                        dict(_SESS_MARKS[0], phase=2), dict(_SESS_MARKS[2], phase=2),
                        dict(_SESS_HIGH, phase=2),
                        dict(kind="arrow", at=17, where="high", text="CLOSE ABOVE", dx=-5, dy=0.14, color="up",
                             phase=3),
                        dict(kind="point", at=19, where="low", label="RETEST", phase=4)],
                 segs=[
                     dict(upto=16, phase=1, step=0,
                          say="Here's an illustrative session breakout. During the quiet session, price moves "
                              "sideways in a small range. Mark its high and low."),
                     dict(upto=16, phase=2, step=1,
                          say="Then the busier session opens. More traders arrive, and price often starts to move "
                              "away from the quiet range."),
                     dict(upto=18, phase=3, step=2,
                          say="A strong candle closes above the session high. That's the breakout."),
                     dict(upto=20, phase=4, step=3,
                          say="Price comes back to the old session high and holds it. Old resistance, new "
                              "support."),
                     dict(upto=32, phase=4, step=4,
                          say="Then it follows through. In this example, the busy session kept the move going. "
                              "On other days, it breaks one way, then the other."),
                 ]),
            dict(id="sess_worked", chapter="Worked example: session", kind="pattern", fixed=True, noise=0.015,
                 path=_SESS_PATH,
                 panel=["Range 100 to 102", "Retest 102", "Buy 103.00", "Stop 101.80", "Target 105.40 (2R)"],
                 marks=[dict(_SESS_ZONE, phase=1), dict(_SESS_MARKS[0], phase=1),
                        dict(kind="point", at=19, where="low", label="102", phase=2),
                        dict(kind="hline", y=0.60, x0=19, label="BUY 103", color="entry", phase=3),
                        dict(kind="hline", y=0.54, x0=19, label="STOP 101.80", color="stop", phase=4),
                        dict(kind="hline", y=0.72, x0=19, label="TARGET 105.40", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=18, phase=1, step=0,
                          say="Now example numbers, for a made-up market. The quiet session's range runs from 100 "
                              "to 102, and a candle has closed above 102."),
                     dict(upto=20, phase=2, step=1,
                          say="Price pulls back and tests the old high, with a low of exactly 102. It holds."),
                     dict(upto=21, phase=3, step=2,
                          say="The next candle closes at 103, and the trader buys there, at 103."),
                     dict(upto=21, phase=4, step=3,
                          say="The stop goes just below the retest, back inside the range, at 101.80. The risk "
                              "is 103 minus 101.80, which is 1.20 per unit. Risking 120 dollars, that's 100 units."),
                     dict(upto=21, phase=5, step=4,
                          say="A 2 R target is 2 times 1.20, which is 2.40 above the entry. 103 plus 2.40 is "
                              "105.40."),
                     dict(upto=32, phase=5, step=4,
                          say="In this example price reached 105.40. If it had fallen back into the range and hit "
                              "the stop, the loss would have been about 120 dollars, plus costs."),
                 ]),
            dict(id="combine", chapter="Putting both together", kind="flow", heading="Putting both together",
                 nodes=[("Direction", "Last closed 1h"), ("Mark range", "The quiet session"),
                        ("Filter", "Break with the trend"), ("Entry", "Close or retest"),
                        ("Plan", "Stop inside, size")],
                 segs=[
                     dict(upto=0, say="The two ideas work well together. First, check the direction on the "
                                      "higher timeframe, using closed candles only."),
                     dict(upto=1, say="Second, mark the quiet session's high and low before the busy session "
                                      "opens."),
                     dict(upto=2, say="Third, filter. Only take the break that goes with the higher timeframe "
                                      "trend. Ignore the break the other way."),
                     dict(upto=3, say="Fourth, enter on a close beyond the range, or on a retest. Decide which "
                                      "before the session starts."),
                     dict(upto=4, say="And fifth, plan the stop back inside the range, and size from it."),
                     dict(upto=4, note="Direction first, then the break.",
                          say="This filter won't stop every failure. It just removes the breaks that fight the "
                              "bigger picture."),
                 ]),
            dict(id="failed", chapter="When the breakout fails", kind="pattern", noise=0.015, path=_SESS_FAIL,
                 marks=[dict(_SESS_ZONE, phase=1), dict(_SESS_MARKS[0], phase=1),
                        dict(kind="hline", y=0.60, x0=19, x1=32, label="BUY", color="entry", phase=2),
                        dict(kind="hline", y=0.54, x0=19, x1=32, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=24, where="low", text="BACK INSIDE", dx=-5, dy=0.12, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=20, phase=1, label="BREAK AND RETEST",
                          say="Now an honest example of a session breakout that fails. Illustrative only. Price "
                              "breaks above the quiet range and retests it."),
                     dict(upto=22, phase=2, label="BUY, STOP INSIDE",
                          say="The trader buys, with the stop back inside the range. But the higher timeframe "
                              "here was pointing down, and the trader ignored it."),
                     dict(upto=25, phase=3, label="BACK INSIDE",
                          say="The breakout stalls. Price falls back into the range and hits the stop."),
                     dict(upto=32, phase=3, label="THE BIGGER TREND WINS",
                          say="Then it keeps falling, in the direction of the bigger trend. One planned loss, and a "
                              "clear lesson: check the direction before the break."),
                 ]),
            dict(id="skip", chapter="When to skip", kind="cards", heading="When to skip", segs=[
                dict(say="Here's when to skip these setups, and the mistakes to avoid.", show=None),
                dict(say="Skip when the two timeframes disagree, or the higher one is sideways and choppy.",
                     show="Timeframes disagree, or chop"),
                dict(say="Skip when the quiet session's range is unusually wide. The stop gets large, and the "
                         "room to the target gets small.", show="The session range is unusually wide"),
                dict(say="Skip around big scheduled news, which can break both sides of a range within minutes.",
                     show="Big news is due"),
                dict(say="Avoid the mistake of using an unfinished higher timeframe candle, live or in a "
                         "backtest.", show="Mistake: using an unfinished candle"),
                dict(say="And avoid switching timeframes until one finally agrees with the trade you want. "
                         "That's not analysis. That's searching for permission.",
                     show="Mistake: hunting for a timeframe that agrees"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="It's 10:15. Which hourly candle can your rules use?",
                          options=["The 10:00 candle", "The 9:00 candle, which has closed",
                                   "The 11:00 candle"], answer=1, tag="CLOSED CANDLES ONLY"),
                     dict(text="The higher timeframe is in an uptrend. Which session break do you take?",
                          options=["Only the break above", "Only the break below", "Both breaks"], answer=0,
                          pattern=dict(path=_SESS_PATH, noise=0.015, upto=16, phase=1, reveal_upto=21,
                                       reveal_phase=2,
                                       marks=[dict(_SESS_ZONE, phase=1), dict(_SESS_MARKS[0], phase=1),
                                              dict(kind="arrow", at=17, where="high", text="CLOSE ABOVE", dx=-5,
                                                   dy=0.14, color="up", phase=2)])),
                     dict(text="Buy 103, stop 101.80. What is a 2R target?",
                          options=["104.20", "105.40", "106.60"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. It's 10:15 in the morning. Which hourly candle can your rules "
                             "use? A, the 10 o'clock candle. B, the 9 o'clock candle, which has closed. Or C, the "
                             "11 o'clock candle.",
                          "The answer is B, the 9 o'clock candle.",
                          "The 10 o'clock candle is still forming until 11. Using it would be look-ahead bias. The "
                          "11 o'clock candle hasn't even started.") +
                       _q(1, "Question two. The higher timeframe is in an uptrend. Which session break do you take? "
                             "A, only the break above. B, only the break below. Or C, both breaks.",
                          "The answer is A, only the break above.",
                          "Multi-timeframe continuation means trading only in the direction of the bigger trend.") +
                       _q(2, "Question three. These are example numbers. You buy at 103 with a stop at 101.80. What "
                             "is a 2 R target? A, 104.20. B, 105.40. Or C, 106.60.",
                          "The answer is B, 105.40.",
                          "The risk is 1.20. Two times 1.20 is 2.40, and 103 plus 2.40 is 105.40.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The higher timeframe gives the direction. The lower timeframe gives the timing and a "
                         "tighter stop.", show="Higher for direction, lower for timing"),
                dict(say="Use only closed higher timeframe candles. Anything else is look-ahead bias.",
                     show="Closed candles only"),
                dict(say="Take lower timeframe pullback entries only in the direction of the bigger trend.",
                     show="Trade with the bigger trend"),
                dict(say="A session breakout trades the break of a quiet session's range when a busier one opens. "
                         "Session times are approximate.", show="Quiet range, busy session, break"),
                dict(say="Plan the stop inside the range, size from it, and test on past charts and a demo "
                         "first.", show="Stop inside, size, test first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll look at gaps: when traders fade a gap, and when "
                         "they trade with it. Gap fade and gap continuation.",
                     show="Next: Gap Fade and Gap Continuation"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by marking ten quiet session "
                         "ranges on past charts, with the higher timeframe trend next to each.",
                     show="Practice: mark 10 session ranges"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-38  (topics 324, 325)
    "b38_gap_fade_gap_continuation": dict(
        code="B-38", track="B", topics=[324, 325], playlist=PRICE_ACTION,
        title="Gap Fade and Gap Continuation",
        titles=["Gap Fade and Gap Continuation Explained for Beginners",
                "How to Trade Gaps: Fade the Gap or Go With It? (Entry, Stop and Target)",
                "Gap Fill vs Gap and Go: A Beginner's Guide to Trading Opening Gaps"],
        thumb=("GAP FADE", "OR GAP", "AND GO?"), thumb_tag="FULL LESSON",
        thumb_setup="orb", panel_tag="PRICE ACTION\nlesson 38",
        level="Price Action Masterclass - lesson 38", seo_setup="orb",
        extra_tags=["gap fade", "gap fill strategy", "gap and go", "gap continuation", "opening gap trading",
                    "gap trading for beginners", "overnight gap", "day trading for beginners",
                    "price action for beginners"],
        hashtags=["#gaptrading", "#daytrading", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 38 of the Price Action Masterclass. Learn the two main ways traders handle an opening "
                 "gap: the gap fade, betting price moves back toward yesterday's close, and gap continuation, "
                 "trading in the direction of the gap. See how gaps differ between stocks and nearly 24-hour "
                 "markets like futures, how to measure a gap, entry, stop and target with example numbers, clues "
                 "for choosing a side, a fade that fails, when to skip, a checklist and a quiz."),
        objectives=["What a gap is, in stocks and in 24-hour markets",
                    "How to measure a gap and a gap fill",
                    "The gap fade, step by step, with example numbers",
                    "Gap continuation, step by step, with example numbers",
                    "Clues for choosing a side",
                    "A failed fade, when to skip, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A JUMP AT THE OPEN", noise=0.015,
                 path=_GAPF_PATH,
                 marks=_GAP_DAYS + [dict(_GAP_CLOSE, phase=1), dict(_GAP_ZONE, phase=2), dict(_GAP_TEXT, phase=2)],
                 segs=[
                     dict(upto=12, phase=1,
                          say="Yesterday the market closed here. Overnight, news came out, and orders piled up."),
                     dict(upto=13, phase=2,
                          say="This morning it opened much higher, leaving an empty space on the chart. That empty "
                              "space is a gap."),
                     dict(upto=27, phase=2,
                          say="Some traders bet the gap will close. Others bet it will keep going. In this lesson "
                              "you'll learn both, the gap fade and gap continuation, and how to tell them apart."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a gap is, and how gaps differ between stocks and markets that trade almost "
                         "all day.", show="Gaps in stocks and 24-hour markets"),
                dict(say="Then how to measure a gap, and what a gap fill means.", show="Measuring a gap"),
                dict(say="Next, the gap fade, step by step, with example numbers.", show="The gap fade"),
                dict(say="Then gap continuation, step by step, with example numbers.", show="Gap continuation"),
                dict(say="And finally, clues for choosing a side, a fade that fails, when to skip, and a quiz.",
                     show="Clues, a failed fade, skips, quiz"),
            ]),
            dict(id="what", chapter="What is a gap?", kind="cards", heading="What is a gap?", segs=[
                dict(say="You met gaps in the gaps lesson earlier in this series. Here's a quick reminder.",
                     show=None),
                dict(say="A gap is an empty space on the chart, where today's first price is far from yesterday's "
                         "last price, and no trading happened in between on that chart.",
                     show="GAP: empty space between two prices"),
                dict(say="A gap up opens above yesterday's close. A gap down opens below it.",
                     show="Gap up: above. Gap down: below."),
                dict(say="Stocks gap most often, because the regular session closes every afternoon. News, "
                         "earnings and overnight trading can all move the first price of the next day.",
                     show="Stocks gap at the open"),
                dict(say="A gap fill means price trades back to where it was before the gap, usually yesterday's "
                         "close.", show="GAP FILL: back to yesterday's close"),
                dict(say="Some gaps fill within minutes. Some take weeks. Some never fill at all. There's no rule "
                         "that says a gap must fill.", show="No rule says a gap must fill"),
            ]),
            dict(id="futures", chapter="Gaps in 24-hour markets", kind="cards",
                 heading="Gaps in 24-hour markets", segs=[
                     dict(say="Markets that trade nearly around the clock work differently.", show=None),
                     dict(say="Many futures trade almost 24 hours a day on weekdays. So on a full day chart, there "
                              "often isn't an empty space at all.", show="Futures: often no visible gap"),
                     dict(say="When futures traders talk about a gap, they usually mean the overnight move: where "
                              "price is at the regular session open, compared with the regular session close.",
                          show="Usually: the overnight move vs the close"),
                     dict(say="Charts that show only regular session hours make that move look like a gap. Full "
                              "session charts don't.", show="Session settings change what you see"),
                     dict(say="Real empty spaces do still happen in these markets, often after the weekend, when "
                              "trading stops for a while.", show="Weekend gaps still happen"),
                     dict(say="So keep it general. Know which session your chart uses, and check how your platform "
                              "builds its candles.", show="Check your chart's session settings"),
                 ]),
            dict(id="measure", chapter="Measuring a gap", kind="cards", fixed=True, heading="Measuring a gap",
                 segs=[
                     dict(say="Let's measure one, using example numbers only.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Yesterday's close was 100 dollars. Today the first price is 102. The gap is 102 "
                              "minus 100, which is 2 dollars.", show="Close 100, open 102: gap = 2"),
                     dict(say="As a percentage, that's 2 divided by 100, which is 2 percent.",
                          show="2 / 100 = a 2% gap"),
                     dict(say="A full gap fill would be a move back down to 100. A half fill would be a move back to "
                              "101.", show="Full fill: 100.  Half fill: 101"),
                     dict(say="Compare the gap with a normal day's range. A 2 dollar gap in a stock that usually "
                              "moves 1 dollar a day is huge. In one that moves 8 dollars a day, it's small.",
                          show="Compare it with a normal day's range"),
                 ]),
            dict(id="compare", chapter="Fade or continuation?", kind="compare",
                 heading="Gap fade vs gap continuation",
                 cols=["", "Gap fade", "Gap continuation"],
                 rows=[["Idea", "The jump went too far", "The jump starts a move"],
                       ["Direction", "Against the gap", "With the gap"],
                       ["Trigger", "Break of the early range, back", "Break of the early range, onward"],
                       ["Stop", "Beyond the early high or low", "Back inside the early range"],
                       ["Target", "Toward yesterday's close", "2R, or the next level"]],
                 segs=[
                     dict(rows=0, say="There are two main ways to trade a gap."),
                     dict(rows=1, say="The gap fade bets that the jump went too far, and price will move back toward "
                                      "yesterday's close. Gap continuation bets the jump is the start of a move."),
                     dict(rows=2, say="So the fade trades against the gap, and continuation trades with it."),
                     dict(rows=3, say="Both often use the first minutes of the session, like the opening range from "
                                      "the earlier lesson. The fade waits for a break back toward the gap. "
                                      "Continuation waits for a break onward."),
                     dict(rows=4, say="The fade's stop goes beyond the early high or low. Continuation's stop goes "
                                      "back inside the early range."),
                     dict(rows=5, say="And the fade aims toward yesterday's close, the gap fill. Continuation aims "
                                      "for a multiple of the risk, or the next level."),
                 ]),
            dict(id="fade_chart", chapter="Gap fade, step by step", kind="pattern", noise=0.015, path=_GAPF_PATH,
                 panel=["Gap up", "First 15 minutes", "No new high", "Break below", "Gap fill"],
                 marks=_GAP_DAYS + [dict(_GAP_CLOSE, phase=1), dict(_GAP_ZONE, phase=1),
                                    dict(_GAPF_OR, phase=2),
                                    dict(kind="arrow", at=15, where="high", text="LOWER HIGH", dx=4, dy=0.10,
                                         color="accent", phase=3),
                                    dict(kind="arrow", at=16, where="low", text="BREAK BELOW", dx=5, dy=0.10,
                                         color="down", phase=4)],
                 segs=[
                     dict(upto=13, phase=1, step=0,
                          say="Here's an illustrative gap fade on 5 minute candles. Not a real market. Price gaps up "
                              "well above yesterday's close."),
                     dict(upto=15, phase=2, step=1,
                          say="Mark the high and low of the first 15 minutes, the first three candles. That's the "
                              "early range."),
                     dict(upto=16, phase=3, step=2,
                          say="Buyers try again, but fail to make a new high. The gap is losing its push."),
                     dict(upto=17, phase=4, step=3,
                          say="Then a candle closes below the early range. That's the fade trigger. Buyers from the "
                              "open are now losing money."),
                     dict(upto=27, phase=4, step=4,
                          say="In this example, price slid all the way back to yesterday's close. The gap filled. "
                              "Often it stops part of the way, so plan for that."),
                 ]),
            dict(id="fade_worked", chapter="Worked example: fade", kind="pattern", fixed=True, noise=0.015,
                 path=_GAPF_PATH,
                 panel=["Close 100, gap up", "101.60 to 102.40", "Sell 101.50", "Stop 102.50",
                        "Target 100 (1.5R)"],
                 marks=_GAP_DAYS + [dict(kind="hline", y=0.28, x0=10, label="CLOSE 100", color="muted",
                                         dashed=True, phase=1, until=5),
                                    dict(_GAPF_OR, phase=2),
                                    dict(kind="hline", y=0.43, x0=14, label="SELL 101.50", color="entry", phase=3),
                                    dict(kind="hline", y=0.53, x0=14, label="STOP 102.50", color="stop", phase=4),
                                    dict(kind="hline", y=0.28, x0=16, label="TARGET 100", color="target",
                                         phase=5)],
                 segs=[
                     dict(upto=13, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers, not a real trade. Yesterday "
                              "closed at 100, and today opens with a gap of more than 2 dollars."),
                     dict(upto=15, phase=2, step=1,
                          say="In the first 15 minutes, the high is 102.40 and the low is 101.60."),
                     dict(upto=17, phase=3, step=2,
                          say="A candle closes below the early range, at 101.50, and the trader sells short there, "
                              "at 101.50."),
                     dict(upto=17, phase=4, step=3,
                          say="The stop goes just above the early high, at 102.50. The risk is 102.50 minus 101.50, "
                              "which is 1 dollar per share. Risking 150 dollars, that's 150 shares."),
                     dict(upto=17, phase=5, step=4,
                          say="The target is the gap fill, yesterday's close at 100. That's 1.50 below the entry, or "
                              "1.5 times the risk."),
                     dict(upto=27, phase=5, step=4,
                          say="In this example the gap filled, a gain of about 225 dollars before costs. If price had "
                              "climbed to 102.50 instead, the loss would have been about 150 dollars, plus costs."),
                 ]),
            dict(id="cont_chart", chapter="Gap and go, step by step", kind="pattern", noise=0.015,
                 path=_GAPC_PATH,
                 panel=["Gap up", "First 15 minutes", "Holds the gap", "Break above", "Trend day"],
                 marks=_GAP_DAYS + [dict(_GAP_CLOSE, phase=1), dict(_GAP_ZONE, phase=1),
                                    dict(_GAPC_OR, phase=2),
                                    dict(kind="point", at=14, where="low", label="HOLDS", phase=3),
                                    dict(kind="arrow", at=16, where="high", text="BREAK ABOVE", dx=-4, dy=0.12,
                                         color="up", phase=4)],
                 segs=[
                     dict(upto=13, phase=1, step=0,
                          say="Now gap continuation, often called gap and go. Illustrative only. Again, price gaps up "
                              "above yesterday's close."),
                     dict(upto=15, phase=2, step=1,
                          say="Mark the first 15 minutes. This time, the dip inside the early range is shallow."),
                     dict(upto=16, phase=3, step=2,
                          say="Sellers can't push price anywhere near yesterday's close. The gap is holding, and "
                              "buyers stay in control."),
                     dict(upto=17, phase=4, step=3,
                          say="Then a candle breaks and closes above the early range. That's the continuation "
                              "trigger."),
                     dict(upto=27, phase=4, step=4,
                          say="In this example, price kept climbing for the rest of the morning. The gap never "
                              "filled. Traders who faded it early were trapped."),
                 ]),
            dict(id="cont_worked", chapter="Worked example: gap and go", kind="pattern", fixed=True, noise=0.015,
                 path=_GAPC_PATH,
                 panel=["Close 100, gap up", "101.40 to 102.40", "Buy 102.50", "Stop 101.90",
                        "Target 103.70 (2R)"],
                 marks=_GAP_DAYS + [dict(kind="hline", y=0.28, x0=10, label="CLOSE 100", color="muted",
                                         dashed=True, phase=1),
                                    dict(_GAPC_OR, phase=2),
                                    dict(kind="hline", y=0.53, x0=14, label="BUY 102.50", color="entry", phase=3),
                                    dict(kind="hline", y=0.47, x0=14, label="STOP 101.90", color="stop", phase=4),
                                    dict(kind="hline", y=0.65, x0=14, label="TARGET 103.70", color="target",
                                         dashed=True, phase=5)],
                 segs=[
                     dict(upto=13, phase=1, step=0,
                          say="Example numbers again, made up for teaching. Yesterday closed at 100, and today gaps "
                              "up."),
                     dict(upto=15, phase=2, step=1,
                          say="The first 15 minutes run from 101.40 to 102.40. The middle is 101.90."),
                     dict(upto=17, phase=3, step=2,
                          say="The trader has a buy stop order at 102.50, just above the early high. Price breaks "
                              "out, and the order fills at 102.50."),
                     dict(upto=17, phase=4, step=3,
                          say="The stop goes at the middle of the early range, 101.90. The risk is 102.50 minus "
                              "101.90, which is 60 cents. Risking 120 dollars, that's 120 divided by 0.60, or 200 "
                              "shares."),
                     dict(upto=17, phase=5, step=4,
                          say="A 2 R target is 2 times 60 cents, which is 1.20 above the entry. 102.50 plus 1.20 is "
                              "103.70."),
                     dict(upto=27, phase=5, step=4,
                          say="In this example price reached 103.70. If it had fallen back to the middle of the "
                              "range instead, the loss would have been about 120 dollars, plus costs."),
                 ]),
            dict(id="clues", chapter="Clues for each side", kind="compare", heading="Clues for each side",
                 cols=["", "Fade more likely", "Continuation more likely"],
                 rows=[["News", "No clear reason", "Big, clear news"],
                       ["Gap size", "Small vs a normal day", "Large vs a normal day"],
                       ["Location", "Gaps into a big level", "Gaps above a big level"],
                       ["Early action", "No new high, weak closes", "Holds, shallow dips"],
                       ["Volume", "Fades after the open", "Stays heavy"]],
                 segs=[
                     dict(rows=0, say="So which side do you take? Nobody knows in advance. But these clues tend to "
                                      "lean one way or the other. Tendencies, not rules."),
                     dict(rows=1, say="News. A gap with no clear reason fades more often. A gap on big, clear news, "
                                      "like a major earnings surprise, more often keeps going."),
                     dict(rows=2, say="Size. A gap that's small compared with a normal day's range fills more "
                                      "easily. A very large gap often means a real change in value."),
                     dict(rows=3, say="Location. A gap straight into a big resistance level can stall there. A gap "
                                      "that jumps cleanly above a big level has more room."),
                     dict(rows=4, say="Early action. No new high and weak closes in the first minutes lean toward "
                                      "a fade. A gap that holds, with shallow dips, leans toward continuation."),
                     dict(rows=5, say="And volume. Heavy volume that keeps coming supports continuation. Volume "
                                      "that dries up after the open supports a fade."),
                     dict(rows=5, say="Even when every clue points the same way, gaps still surprise. That's why the "
                                      "stop is decided before the entry, every single time."),
                 ]),
            dict(id="failed", chapter="When the fade fails", kind="pattern", noise=0.015, path=_GAPF_FAIL,
                 marks=_GAP_DAYS + [dict(_GAP_CLOSE, phase=1), dict(_GAPF_OR, phase=1),
                                    dict(kind="hline", y=0.43, x0=14, x1=28, label="SELL", color="entry", phase=2),
                                    dict(kind="hline", y=0.53, x0=14, x1=28, label="STOP", color="stop", phase=2),
                                    dict(kind="arrow", at=21, where="high", text="STOPPED OUT", dx=-6, dy=0.10,
                                         color="stop", phase=3)],
                 segs=[
                     dict(upto=16, phase=1, label="GAP UP, EARLY RANGE",
                          say="Now an honest example of a fade that fails. Illustrative only. The gap and the early "
                              "range look just like before."),
                     dict(upto=18, phase=2, label="SELL THE BREAK",
                          say="A candle closes below the early range, and the trader sells short, with the stop "
                              "above the early high."),
                     dict(upto=22, phase=3, label="BUYERS RETURN",
                          say="But the selling dries up at once. Buyers step back in, and price climbs through the "
                              "early high and the stop."),
                     dict(upto=28, phase=3, label="GAP AND GO",
                          say="The gap turned into a strong trend day. The fade lost its planned 1 R. Without a stop, "
                              "fading a gap that keeps going can turn into a very large loss."),
                 ]),
            dict(id="skip", chapter="When to skip", kind="cards", heading="When to skip", segs=[
                dict(say="Here's when many traders leave a gap alone.", show=None),
                dict(say="When the gap is huge compared with a normal day. Stops get wide, and moves can be "
                         "violent.", show="The gap is huge"),
                dict(say="When you don't know why it gapped. Check the news first. A company report or a big "
                         "economic release changes everything.", show="You don't know why it gapped"),
                dict(say="In the first minute or two. The opening rush is chaotic, and spreads can be wide.",
                     show="The first chaotic minutes"),
                dict(say="When the early range is so wide that your target is barely bigger than your stop.",
                     show="The early range is too wide"),
                dict(say="And when your chart's session settings hide or invent the gap. Make sure you're "
                         "looking at the session you think you are.", show="Unsure which session you see"),
                dict(say="And when you haven't tested either idea on past gaps in your own market. Gaps behave "
                         "differently from one market to another.", show="Not tested in your market"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A gap trade checklist",
                 nodes=[("Gap?", "Size vs normal day"), ("Why?", "News, earnings, none"),
                        ("Early range", "First 15 minutes"), ("Side?", "Fade or continue"),
                        ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, how big is the gap, compared with a normal "
                                      "day's range?"),
                     dict(upto=1, say="Second, why did it gap? Big news, an earnings report, or no clear reason?"),
                     dict(upto=2, say="Third, mark the early range, for example the first 15 minutes, and wait for "
                                      "it to finish."),
                     dict(upto=3, say="Fourth, pick a side from the clues: a break back toward the gap for a fade, "
                                      "or a break onward for continuation."),
                     dict(upto=4, say="And fifth, the plan: a stop, a size that fits your risk, and a target."),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Test both ideas on past gaps first. You'll find that each one works on some days and "
                              "fails on others. That's normal."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The gap fails to make a new high and breaks below the early range. Which idea is it?",
                          options=["Gap fade", "Gap continuation", "Neither"], answer=0,
                          pattern=dict(path=_GAPF_PATH, noise=0.015, upto=17, phase=1, reveal_upto=21,
                                       reveal_phase=2,
                                       marks=_GAP_DAYS + [dict(_GAP_CLOSE, phase=1), dict(_GAPF_OR, phase=1),
                                                          dict(kind="arrow", at=16, where="low",
                                                               text="BREAK BELOW", dx=5, dy=0.10, color="down",
                                                               phase=2)])),
                     dict(text="Yesterday closed at 50. Today opens at 51. How big is the gap in percent?",
                          options=["1%", "2%", "5%"], answer=1, tag="EXAMPLE NUMBERS"),
                     dict(text="In futures, a gap usually means...",
                          options=["An empty space every morning", "The overnight move vs the session close",
                                   "A move that must fill"], answer=1, tag="24-HOUR MARKETS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price gaps up, fails to make a new high, and breaks below the "
                             "early range. Which idea is it? A, gap fade. B, gap continuation. Or C, neither.",
                          "The answer is A, gap fade.",
                          "The trade goes against the gap, back toward yesterday's close.") +
                       _q(1, "Question two. These are example numbers. Yesterday closed at 50, and today opens at 51. "
                             "How big is the gap in percent? A, 1 percent. B, 2 percent. Or C, 5 percent.",
                          "The answer is B, 2 percent.",
                          "The gap is 1 dollar. 1 divided by 50 is 0.02, which is 2 percent.") +
                       _q(2, "Question three. In futures, which trade almost around the clock, what does a gap "
                             "usually mean? A, an empty space every morning. B, the overnight move compared with the "
                             "regular session close. Or C, a move that must fill.",
                          "The answer is B.",
                          "On a full session chart there's often no empty space at all. Traders compare the "
                          "regular session open with the regular session close. And no gap must fill.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A gap is a jump between yesterday's close and today's first price. Stocks gap most "
                         "often.", show="Gap: a jump from yesterday's close"),
                dict(say="In nearly 24-hour markets, a gap usually means the overnight move against the regular "
                         "session close.", show="24-hour markets: the overnight move"),
                dict(say="The gap fade trades back toward yesterday's close, after a break of the early range.",
                     show="Fade: back toward the close"),
                dict(say="Gap continuation trades onward, after the gap holds and the early range breaks.",
                     show="Continuation: onward from the gap"),
                dict(say="Neither side is right every time. Use the clues, plan the stop, and accept small losses.",
                     show="Use clues. Plan the stop."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn the liquidity sweep reversal: what happens "
                         "when price runs the stops beyond a level, and then turns around.",
                     show="Next: Liquidity Sweep Reversal"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding twenty past gaps, and "
                         "noting which ones filled and which kept going.", show="Practice: study 20 past gaps"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-39  (topic 326)
    "b39_liquidity_sweep_reversal": dict(
        code="B-39", track="B", topics=[326], playlist=PRICE_ACTION,
        title="Liquidity Sweep Reversal",
        titles=["Liquidity Sweep Reversal Explained for Beginners (Stop Hunts at Equal Highs and Lows)",
                "How to Trade a Liquidity Sweep: Sweep, Reclaim, Entry, Stop and Target",
                "Stop Hunt vs Real Breakout: The Liquidity Sweep Reversal Strategy"],
        thumb=("LIQUIDITY", "SWEEP", "REVERSAL"), thumb_tag="FULL LESSON",
        thumb_setup="sweep", panel_tag="PRICE ACTION\nlesson 39",
        level="Price Action Masterclass - lesson 39", seo_setup="sweep",
        extra_tags=["liquidity sweep", "liquidity sweep reversal", "stop hunt", "equal highs and lows",
                    "liquidity grab", "sweep and reclaim", "false breakout", "price action for beginners"],
        hashtags=["#liquiditysweep", "#stophunt", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 39 of the Price Action Masterclass. Learn the liquidity sweep reversal: why stop orders "
                 "gather beyond obvious highs and lows, how price can run those stops and then turn, and how "
                 "traders wait for a reclaim before entering. Includes the setup conditions, entry, stop and "
                 "target with example numbers, the bearish mirror, a sweep that turns into a real breakout, when "
                 "to skip, a checklist and a quiz."),
        objectives=["What liquidity means on a chart",
                    "Where stop orders tend to gather",
                    "Sweep and reclaim, step by step",
                    "Entry, stop and target with example numbers",
                    "Sweep vs real breakout, and a failed sweep",
                    "When to skip, a checklist, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sweep", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, say="Price has stopped at the same low twice. Many traders bought there, and put "
                                       "their stop losses just below it."),
                     dict(phase=2, say="Then price dips below the low, hits all those stops, and snaps straight "
                                       "back up. It looks like the market was hunting the stops."),
                     dict(phase=3, say="That move is called a liquidity sweep. In this lesson you'll learn why it "
                                       "happens, how traders trade the reversal after it, and how to tell it from a "
                                       "real breakout."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what liquidity means on a chart, and where stop orders tend to gather.",
                     show="Liquidity, and where stops gather"),
                dict(say="Then the sweep and the reclaim, step by step.", show="Sweep and reclaim"),
                dict(say="Next, the rules: setup conditions, entry, stop and target, with example numbers.",
                     show="Entry, stop and target, with numbers"),
                dict(say="Then how a sweep differs from a real breakout, and a sweep that fails.",
                     show="Sweep vs breakout, and a failure"),
                dict(say="And finally, when to skip, a checklist, and a quiz.", show="Skips, checklist, quiz"),
            ]),
            dict(id="liquidity", chapter="What is liquidity?", kind="cards", heading="What is liquidity?", segs=[
                dict(say="Let's start with the word.", show=None),
                dict(say="Liquidity means orders waiting to be filled. Where many orders wait, a large trader can "
                         "buy or sell a lot without moving price too far.", show="LIQUIDITY: orders waiting to fill"),
                dict(say="Stop losses are orders too. A sell stop below a low turns into a sell order when price "
                         "gets there.", show="Stop losses become orders"),
                dict(say="So below an obvious low, there are often many sell orders waiting. Above an obvious high, "
                         "many buy orders.", show="Sell stops below lows, buy stops above highs"),
                dict(say="A liquidity sweep is a quick move through that level, which fills those waiting orders, "
                         "followed by a fast move back.", show="SWEEP: run the stops, then snap back"),
                dict(say="Nobody can see who caused it. It might be a big trader filling a large order, or simply "
                         "a burst of stops. You only see the footprint on the chart.",
                     show="You only see the footprint"),
            ]),
            dict(id="where", chapter="Where stops gather", kind="cards", heading="Where stops gather", segs=[
                dict(say="Where do these pools of stop orders usually sit? At the levels everyone can see.",
                     show=None),
                dict(say="Equal highs and equal lows. Two or more swings at almost the same price are the classic "
                         "spot.", show="Equal highs and equal lows"),
                dict(say="Yesterday's high and low, from the previous day high and low lesson.",
                     show="Yesterday's high and low"),
                dict(say="The high and low of a session, or of the opening range.",
                     show="Session and opening range edges"),
                dict(say="Obvious swing points in a trend, and round numbers.", show="Obvious swings, round numbers"),
                dict(say="The more obvious a level looks, the more stops tend to sit just beyond it. That's also "
                         "why the traps lesson warned you not to put your stop exactly there.",
                     show="The more obvious, the more stops"),
            ]),
            dict(id="sweep_chart", chapter="Sweep, step by step", kind="chart", setup="sweep", dir="bull",
                 panel=["Equal lows", "The sweep", "The reclaim", "Entry", "Stop + 2R target"], segs=[
                     dict(phase=1, say="Here's an illustrative example, not a real trade. Price makes two lows at "
                                       "almost the same price. Equal lows. Sell stops are probably waiting just "
                                       "below."),
                     dict(phase=2, say="Then a candle drops below the equal lows. The stops are hit. Breakout "
                                       "sellers jump in too. It looks like a breakdown."),
                     dict(phase=3, say="But the sellers run out fast. That candle closes back above the level, and "
                                       "the next one closes strongly higher. That's the reclaim, the most important part."),
                     dict(phase=4, say="The entry comes on the reclaim. Traders who sold the breakdown are now "
                                       "trapped, and their buying back can add fuel."),
                     dict(phase=5, say="The stop goes below the sweep low. If price goes back there, the idea is "
                                       "wrong. The target here is 2 R."),
                     dict(phase=6, say="In this example price reached the target. Next, let's see how to tell a "
                                       "sweep from a breakout that's real."),
                 ]),
            dict(id="vs", chapter="Sweep vs real breakout", kind="compare", heading="Sweep vs real breakout",
                 cols=["", "Liquidity sweep", "Real breakout"],
                 rows=[["Beyond the level", "Briefly, often a wick", "Closes and stays beyond"],
                       ["Next candles", "Close back inside fast", "Keep going"],
                       ["Speed back", "Quick reclaim", "No reclaim"],
                       ["Retest", "Level holds from inside", "Level holds from outside"],
                       ["Trade idea", "Reverse after the reclaim", "Follow the breakout"]],
                 segs=[
                     dict(rows=0, say="A sweep and a real breakout start the same way. Price moves beyond a level. "
                                      "Here's how they tend to differ."),
                     dict(rows=1, say="A sweep goes beyond the level only briefly, often with just a wick or one "
                                      "candle. A real breakout closes beyond it and stays there."),
                     dict(rows=2, say="After a sweep, the next candle or two close back inside. After a real "
                                      "breakout, more candles keep going."),
                     dict(rows=3, say="The sweep reclaims the level quickly. The real breakout doesn't come back."),
                     dict(rows=4, say="If price retests, a sweep holds the level from the inside. A breakout holds "
                                      "it from the outside, like old support becoming resistance."),
                     dict(rows=5, say="So the trade ideas are opposite. You only know which one you have after "
                                      "the reclaim, or the lack of one. Never before."),
                 ]),
            dict(id="rules", chapter="The rules", kind="flow", heading="The rules, step by step",
                 nodes=[("Level", "Obvious highs or lows"), ("Sweep", "Trades beyond it"),
                        ("Reclaim", "Close back inside"), ("Entry", "On the reclaim close"),
                        ("Stop", "Beyond the sweep")],
                 segs=[
                     dict(upto=0, say="Here are the rules. First, the level must be obvious, like equal lows or "
                                      "yesterday's low, marked before price gets there."),
                     dict(upto=1, say="Second, price must actually trade beyond it. A move that stops just short is "
                                      "not a sweep."),
                     dict(upto=2, say="Third, a candle must close back inside, within one or two candles. That's "
                                      "the reclaim. No reclaim, no trade."),
                     dict(upto=3, say="Fourth, the entry: on the close of the reclaim candle, or on a small "
                                      "pullback after it."),
                     dict(upto=4, say="Fifth, the stop goes just beyond the sweep's extreme, with a small buffer. "
                                      "If price goes back there, the reversal idea is wrong."),
                     dict(upto=4, note="Target: 2R, or the liquidity on the other side.",
                          say="For the target, many traders use a multiple of the risk, or the next obvious pool "
                              "of stops on the other side, like equal highs."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015, path=_SW_PATH,
                 panel=["Equal lows 100", "Sweep to 99.50", "Buy 100.40", "Stop 99.40", "Target 102.40 (2R)"],
                 marks=[dict(_SW_LOWS, label="LOWS 100", phase=1),
                        dict(_SW_HIGHS, label="HIGHS 102.60", phase=1),
                        dict(kind="point", at=22, where="low", label="99.50", phase=2),
                        dict(kind="hline", y=0.44, x0=22, label="BUY 100.40", color="entry", phase=3),
                        dict(kind="hline", y=0.34, x0=22, label="STOP 99.40", color="stop", phase=4),
                        dict(kind="hline", y=0.64, x0=22, label="TARGET 102.40", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=19, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers, not a real trade. There are "
                              "equal lows at 100, and equal highs near 102.60."),
                     dict(upto=23, phase=2, step=1,
                          say="A candle drops below the lows, to 99.50, and closes below 100. Stops are hit."),
                     dict(upto=24, phase=3, step=2,
                          say="The next candle closes back above the level, at 100.40. That's the reclaim, and the "
                              "trader buys there, at 100.40."),
                     dict(upto=24, phase=4, step=3,
                          say="The stop goes 10 cents below the sweep low, at 99.40. The risk is 100.40 minus 99.40, "
                              "which is 1 dollar per share. Risking 100 dollars, that's 100 shares."),
                     dict(upto=24, phase=5, step=4,
                          say="A 2 R target is 2 dollars above the entry, at 102.40. That sits just below the equal "
                              "highs, where the next pool of stops may be waiting."),
                     dict(upto=35, phase=5, step=4,
                          say="In this example price reached 102.40, a gain of about 200 dollars before costs. If it "
                              "had dropped back to 99.40, the loss would have been about 100 dollars, plus costs."),
                 ]),
            dict(id="bear", chapter="The bearish mirror", kind="pattern", dir="bear", noise=0.015, path=_SW_PATH,
                 marks=[dict(_SW_LOWS, phase=1), dict(_SW_STOPS, phase=1),
                        dict(kind="arrow", at=22, where="low", text="SWEEP", dx=-4, dy=0.10, color="accent",
                             phase=2),
                        dict(kind="arrow", at=23, where="close", text="RECLAIM", dx=4, dy=0.14, color="down",
                             phase=3)],
                 segs=[
                     dict(upto=20, phase=1, label="EQUAL HIGHS",
                          say="The bearish version is the mirror image. Price makes equal highs. Buy stops from "
                              "short sellers, and breakout buy orders, gather above them."),
                     dict(upto=23, phase=2, label="SWEEP ABOVE",
                          say="A candle pushes above the highs. The buy stops are hit."),
                     dict(upto=24, phase=3, label="RECLAIM BELOW",
                          say="Then a candle closes back below the level. That's the bearish reclaim, and the short "
                              "entry."),
                     dict(upto=35, phase=3, label="REVERSAL DOWN",
                          say="The stop goes above the sweep high, and the target below. Everything else works the "
                              "same, just flipped."),
                 ]),
            dict(id="filters", chapter="Better sweeps", kind="cards", heading="What makes a better sweep?",
                 segs=[
                     dict(say="Not every sweep is worth trading. Traders often look for extra signs.", show=None),
                     dict(say="Location. A sweep of a major level, like yesterday's low or a higher timeframe "
                              "level, tends to matter more than a sweep of a tiny swing.",
                          show="A major level, not a tiny swing"),
                     dict(say="Speed. A fast reclaim, within one or two candles, is a stronger sign than a slow "
                              "drift back.", show="A fast reclaim"),
                     dict(say="Size. A small poke beyond the level is typical. A huge move far beyond it is more "
                              "likely a real breakout.", show="A small poke, not a huge move"),
                     dict(say="Direction. A sweep against the higher timeframe trend is a counter-trend trade. "
                              "A sweep of a pullback low inside an uptrend goes with the trend.",
                          show="With the bigger trend is often better"),
                     dict(say="Timing. Sweeps often happen near session opens, and around news. Those can be the "
                              "fastest, and the most dangerous, moments.", show="Session opens and news: fast"),
                 ]),
            dict(id="manage", chapter="Managing the trade", kind="cards", heading="Managing the trade", segs=[
                dict(say="Once you're in a sweep reversal, how do you manage it?", show=None),
                dict(say="The first few candles matter most. A real reversal usually moves away from the level "
                         "quickly. If price just sits on the level, the idea is getting weaker.",
                     show="It should move away quickly"),
                dict(say="Many traders pick the target before the entry: a multiple of the risk, the middle of "
                         "the range, or the pool of stops on the other side.",
                     show="Pick the target before the entry"),
                dict(say="Some take part of the trade off at the first target, and leave the rest for the far "
                         "side of the range.", show="Part off at the first target"),
                dict(say="Don't move the stop up too early. A second, smaller dip back toward the level is "
                         "common, and a tight stop just turns a good trade into a small loss.",
                     show="Don't tighten the stop too early"),
                dict(say="And if price closes back beyond the sweep's extreme, there's nothing to manage. The "
                         "stop has done its job, and the trade is over.", show="Beyond the extreme: it's over"),
            ]),
            dict(id="failed", chapter="When the sweep fails", kind="pattern", noise=0.015, path=_SW_FAIL,
                 marks=[dict(_SW_LOWS, phase=1),
                        dict(kind="hline", y=0.44, x0=22, x1=34, label="BUY", color="entry", phase=2),
                        dict(kind="hline", y=0.34, x0=22, x1=34, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=27, where="low", text="REAL BREAKDOWN", dx=-6, dy=0.10,
                             color="stop", phase=3)],
                 segs=[
                     dict(upto=23, phase=1, label="A SWEEP?",
                          say="Now an honest example of a sweep that fails. Illustrative only. Price drops below the "
                              "equal lows, just like before."),
                     dict(upto=25, phase=2, label="RECLAIM, BUY",
                          say="A candle closes back above the level, and the trader buys, with the stop below the "
                              "sweep low."),
                     dict(upto=28, phase=3, label="BACK BELOW",
                          say="But the bounce is tiny. Sellers push price back below the level, and then below the "
                              "sweep low. The stop is hit."),
                     dict(upto=34, phase=3, label="A REAL BREAKDOWN",
                          say="It wasn't a sweep at all. It was the start of a real breakdown. The planned loss was "
                              "1 R. Buying again and again on the way down would have been far worse."),
                 ]),
            dict(id="skip", chapter="When to skip", kind="cards", heading="When to skip", segs=[
                dict(say="Here's when many traders leave a sweep alone.", show=None),
                dict(say="When there's no reclaim. A move below a level that stays below is a breakdown, not a "
                         "sweep.", show="No reclaim"),
                dict(say="When the level wasn't obvious. If you only found it after the move, it doesn't count.",
                     show="The level wasn't obvious beforehand"),
                dict(say="When the sweep candle is huge, making the stop much wider than normal.",
                     show="A huge sweep candle, a huge stop"),
                dict(say="When the higher timeframe trend is strongly against the reversal.",
                     show="A strong trend against you"),
                dict(say="And during big news releases, when price can sweep both sides in seconds.",
                     show="During big news"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with sweeps.", show=None),
                dict(say="One: buying while price is still below the level, hoping it's a sweep. Wait for the "
                         "reclaim close.", show="1. Buying before the reclaim"),
                dict(say="Two: calling every failed breakout a sweep after the fact. Mark the level first.",
                     show="2. Labelling it after the move"),
                dict(say="Three: a stop inside the sweep, where a second poke will hit it. The stop belongs beyond "
                         "the sweep's extreme.", show="3. A stop inside the sweep"),
                dict(say="Four: believing someone is hunting your stop personally. It's just orders gathering at "
                         "obvious places.", show="4. Taking it personally"),
                dict(say="And five: putting your own stop at the most obvious place, right beyond the equal lows, "
                         "with no buffer.", show="5. Your stop at the obvious place"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A sweep checklist",
                 nodes=[("Level?", "Marked beforehand"), ("Sweep?", "Traded beyond it"),
                        ("Reclaim?", "Close back inside"), ("Context?", "Trend, news, size"),
                        ("Plan?", "Stop beyond, size")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, was the level obvious, and marked before "
                                      "price got there?"),
                     dict(upto=1, say="Second, did price actually trade beyond it?"),
                     dict(upto=2, say="Third, did a candle close back inside within one or two candles?"),
                     dict(upto=3, say="Fourth, does the context help? The higher timeframe trend, no big news, and "
                                      "a sweep that isn't huge."),
                     dict(upto=4, say="And fifth, is the plan complete? A stop beyond the sweep extreme, a size "
                                      "that fits your risk, and a target."),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Practise spotting sweeps on past charts and in a demo first. Many will turn out to be "
                              "real breakouts, and that's exactly what the stop is for."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price dropped below the equal lows. What do you need before a reversal entry?",
                          options=["Nothing, buy now", "A close back above the level", "A second drop lower"],
                          answer=1,
                          pattern=dict(path=_SW_PATH, noise=0.015, upto=23, phase=1, reveal_upto=24,
                                       reveal_phase=2,
                                       marks=[dict(_SW_LOWS, phase=1),
                                              dict(kind="arrow", at=23, where="close", text="RECLAIM", dx=4,
                                                   dy=0.14, color="up", phase=2)])),
                     dict(text="Where do sell stops usually gather?",
                          options=["Just below obvious lows", "In the middle of a range", "Just above the lows"],
                          answer=0, tag="WHERE ARE THE STOPS?"),
                     dict(text="Buy 100.40 on the reclaim, stop 99.40. What is a 2R target?",
                          options=["101.40", "102.40", "103.40"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price dropped below the equal lows. What do you need before "
                             "a reversal entry? A, nothing, buy now. B, a close back above the level. Or C, a second "
                             "drop lower.",
                          "The answer is B, a close back above the level.",
                          "The reclaim is what separates a sweep from a real breakdown. Without it, there's no "
                          "trade.") +
                       _q(1, "Question two. Where do sell stops usually gather? A, just below obvious lows. B, in the "
                             "middle of a range. Or C, just above the lows.",
                          "The answer is A, just below obvious lows.",
                          "Traders who bought at the lows often place their stops just below them. Those stops "
                          "become sell orders when price gets there.") +
                       _q(2, "Question three. These are example numbers. You buy at 100.40 on the reclaim, with a "
                             "stop at 99.40. What is a 2 R target? A, 101.40. B, 102.40. Or C, 103.40.",
                          "The answer is B, 102.40.",
                          "The risk is 1 dollar. Two times 1 is 2, and 100.40 plus 2 is 102.40.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Liquidity means waiting orders. Stops gather just beyond obvious highs and lows.",
                     show="Stops gather beyond obvious levels"),
                dict(say="A sweep runs through those stops and then snaps back.", show="Sweep: through, then back"),
                dict(say="The reclaim, a close back inside, is the trigger. No reclaim, no trade.",
                     show="No reclaim, no trade"),
                dict(say="The stop goes beyond the sweep's extreme. Targets are 2 R, or the liquidity on the other "
                         "side.", show="Stop beyond the sweep. Target 2R."),
                dict(say="Some sweeps become real breakouts. The stop keeps that a small, planned loss.",
                     show="Some sweeps fail. Keep losses small."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll put all these strategies together: choosing a "
                         "strategy by market regime, and knowing when not to trade at all.",
                     show="Next: Market Regimes and No-Trade Days"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by marking equal highs and lows "
                         "on past charts, and noting which were swept and which broke.",
                     show="Practice: mark 10 equal highs or lows"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-40  (topics 330, 331)
    "b40_market_regime_no_trade_conditions": dict(
        code="B-40", track="B", topics=[330, 331], playlist=PRICE_ACTION,
        title="Choosing a Strategy by Market Regime, and When Not to Trade",
        titles=["Choosing a Trading Strategy by Market Regime (Trend, Range, Chop) for Beginners",
                "When NOT to Trade: No-Trade Conditions Every Beginner Should Know",
                "Trend, Range or Chop? Match Your Strategy to the Market, or Sit Out"],
        thumb=("TREND,", "RANGE OR", "NO TRADE?"), thumb_tag="FULL LESSON",
        thumb_setup="chop_filter", panel_tag="PRICE ACTION\nlesson 40",
        level="Price Action Masterclass - lesson 40", seo_setup="chop_filter",
        extra_tags=["market regime", "trending vs ranging market", "choppy market", "when not to trade",
                    "no trade conditions", "strategy selection", "average true range", "trading checklist",
                    "price action for beginners"],
        hashtags=["#marketregime", "#tradingplan", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 40 of the Price Action Masterclass. Learn what market regimes are, trending, ranging, "
                 "quiet and volatile chop, how to identify them with structure, the higher timeframe and "
                 "volatility, and which strategies from this series fit each one, with example numbers for "
                 "adjusting size. Then learn the market and personal no-trade conditions, a pre-session routine, "
                 "common mistakes and a quiz."),
        objectives=["What a market regime is, and the four main types",
                    "How to identify the regime before you trade",
                    "Which strategies fit which regime",
                    "Adjusting size when volatility changes, with example numbers",
                    "Market and personal no-trade conditions",
                    "A pre-session routine, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="SAME MARKET, THREE MOODS", noise=0.015,
                 path=_REG_PATH, marks=_REG_MARKS,
                 segs=[
                     dict(upto=15, phase=1,
                          say="Look at this illustrative chart. First, price trends up cleanly. A pullback strategy "
                              "would feel easy here."),
                     dict(upto=29, phase=2,
                          say="Then it goes sideways in a range. Now the same pullback strategy keeps buying the top "
                              "of the range."),
                     dict(upto=36, phase=3,
                          say="And then it turns wild, with big swings both ways. In this lesson you'll learn to "
                              "match your strategy to the market's mood, and when to not trade at all."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a market regime is, and the four main types.", show="The four main regimes"),
                dict(say="Then how to identify the regime before you trade.", show="How to identify the regime"),
                dict(say="Next, which strategies from this series fit which regime.",
                     show="Which strategy fits where"),
                dict(say="Then how to adjust size when volatility changes, with example numbers.",
                     show="Adjusting size for volatility"),
                dict(say="And finally, the conditions when you shouldn't trade at all, a routine, and a quiz.",
                     show="No-trade conditions, a routine, a quiz"),
            ]),
            dict(id="what", chapter="What is a regime?", kind="cards", heading="What is a market regime?", segs=[
                dict(say="Let's define it.", show=None),
                dict(say="A market regime is the kind of behaviour the market is showing right now. Think of it "
                         "as the market's mood.", show="REGIME: the market's current mood"),
                dict(say="Trending: clear higher highs and higher lows, or the mirror. Moves in one direction are "
                         "bigger than the pullbacks.", show="TRENDING: one-way moves"),
                dict(say="Ranging: price bounces between a clear floor and ceiling.",
                     show="RANGING: floor and ceiling"),
                dict(say="Quiet: small candles and a tight range, often before a bigger move.",
                     show="QUIET: small, tight candles"),
                dict(say="And volatile chop: big candles in both directions, with no clear structure. Wicks "
                         "everywhere.", show="VOLATILE CHOP: big swings, no structure"),
                dict(say="Regimes change, sometimes within a single day. No strategy fits all of them.",
                     show="Regimes change. No strategy fits all."),
            ]),
            dict(id="regime_chart", chapter="Regimes on a chart", kind="pattern", noise=0.015, path=_REG_PATH,
                 panel=["Trend", "Range", "Volatile chop", "It keeps changing"],
                 marks=_REG_MARKS,
                 segs=[
                     dict(upto=15, phase=1, step=0,
                          say="Here's the same illustrative chart, step by step. In the trend, each rally makes a "
                              "higher high, and each pullback holds a higher low."),
                     dict(upto=29, phase=2, step=1,
                          say="Then the highs stop rising and the lows stop rising. Price bounces between the same "
                              "two areas. That's a range."),
                     dict(upto=36, phase=3, step=2,
                          say="Then the candles get much bigger, and price swings up and down with no follow "
                              "through. That's volatile chop. Stops get hit in both directions."),
                     dict(upto=36, phase=3, step=3,
                          say="You can only label a regime with confidence once it's been going for a while. So "
                              "always ask: what has the market been doing recently, and is it still doing it?"),
                 ]),
            dict(id="identify", chapter="Identify the regime", kind="flow", heading="Identify the regime",
                 nodes=[("Structure", "HH/HL, or flat?"), ("Higher TF", "Trend or range?"),
                        ("Volatility", "Range vs normal"), ("Levels", "Near a big level?"),
                        ("Calendar", "News today?")],
                 segs=[
                     dict(upto=0, say="Here's how to identify the regime before you trade. First, structure. Are "
                                      "there higher highs and higher lows, lower highs and lower lows, or neither?"),
                     dict(upto=1, say="Second, the higher timeframe, using closed candles only. A range on your chart "
                                      "might sit inside a strong trend on the bigger one."),
                     dict(upto=2, say="Third, volatility. Are the candles bigger or smaller than normal? Many traders "
                                      "use the average true range, called ATR, for this. A common default is 14 "
                                      "periods. Check your platform's settings."),
                     dict(upto=3, say="Fourth, levels. Price sitting right at a big level often moves differently "
                                      "from price in open space."),
                     dict(upto=4, say="And fifth, the calendar. A big economic report or earnings release can change "
                                      "the regime in seconds."),
                     dict(upto=4, note="Decide the regime first, then the strategy.",
                          say="Like every indicator, ATR looks backward. It tells you what volatility was, not what "
                              "it will be."),
                 ]),
            dict(id="volatility", chapter="Sizing for volatility", kind="cards", fixed=True,
                 heading="Sizing for volatility", segs=[
                     dict(say="Here's how a change in volatility changes your trade, with example numbers only.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Say a stock normally moves about 2 dollars a day, and your usual stop is 50 cents. "
                              "Risking 100 dollars, that's 100 divided by 0.50, or 200 shares.",
                          show="Normal day: stop 0.50, risk $100 = 200 shares"),
                     dict(say="Today, the first hour alone has already moved 3 dollars. That's more than a whole "
                              "normal day. Volatility is much higher.", show="Today: 3 dollars in the first hour"),
                     dict(say="A 50 cent stop would be hit by normal noise. If your setup now needs a 1.25 stop, "
                              "the size must shrink to 100 divided by 1.25, which is 80 shares.",
                          show="Stop 1.25, risk $100 = 80 shares"),
                     dict(say="Same 100 dollar risk, much smaller position. If even that feels uncomfortable, the "
                              "better choice may be no trade.", show="Same risk, smaller size, or no trade"),
                 ]),
            dict(id="map", chapter="Which strategy fits?", kind="compare", heading="Which strategy fits?",
                 cols=["", "Often fits", "Often fails"],
                 rows=[["Trending", "Pullbacks, MTF continuation, gap and go", "Fading the edges of a range"],
                       ["Ranging", "Mean reversion, range scalps, sweeps", "Chasing breakouts in the middle"],
                       ["Quiet", "Wait, then trade the breakout", "Scalping a tiny range"],
                       ["Volatile chop", "Usually nothing, or much smaller size", "Normal size, tight stops"]],
                 segs=[
                     dict(rows=0, say="Here's how the strategies from this series line up with each regime. These "
                                      "are tendencies, nothing more."),
                     dict(rows=1, say="In a trend, pullback continuation, multi-timeframe continuation and gap and "
                                      "go tend to fit. Fading the edges tends to fail, because the edges keep "
                                      "breaking."),
                     dict(rows=2, say="In a range, mean reversion, range scalping and liquidity sweeps at the edges "
                                      "tend to fit. Chasing breakouts in the middle tends to fail."),
                     dict(rows=3, say="In a quiet market, many traders wait, and trade the breakout from the tight "
                                      "range, like an opening range or session breakout. Scalping a tiny range "
                                      "usually loses to costs."),
                     dict(rows=4, say="And in volatile chop, the usual answer is nothing, or a much smaller size. "
                                      "Normal size with tight stops is how accounts get hurt in chop."),
                 ]),
            dict(id="chop", chapter="Volatile chop", kind="chart", setup="chop_filter", dir="bull",
                 panel=["Choppy market", "Wicks both ways", "Clean moves later"], segs=[
                     dict(phase=1, step=0, say="Here's what chop often looks like. Illustrative only. Candles overlap, "
                                               "and there's no clear higher high or lower low."),
                     dict(phase=2, step=1, say="Wicks poke out on both sides. A breakout trader gets stopped. A range "
                                               "trader gets stopped. Almost every plan loses a little here."),
                     dict(phase=3, step=2, say="Clean moves usually come back. When the candles start moving in one "
                                               "direction again, with follow-through, the regime has changed."),
                     dict(phase=3, step=2, say="Sitting out of chop is a decision, not a failure. Not losing money is "
                                               "part of making money."),
                 ]),
            dict(id="quiet", chapter="Quiet markets", kind="cards", heading="Quiet markets", segs=[
                dict(say="Quiet markets deserve a closer look too.", show=None),
                dict(say="In a quiet regime, candles are small, the range is tight, and volume is often light.",
                     show="Small candles, tight range, light volume"),
                dict(say="Quiet often comes before a bigger move, as orders build up on both sides. But it can "
                         "also stay quiet for a long time.", show="Often before a bigger move, not always"),
                dict(say="Scalping a tiny range rarely works here, because the target is so close that costs take "
                         "most of it.", show="Tiny targets lose to costs"),
                dict(say="Many traders mark the edges and wait for a break, like the opening range and session "
                         "breakouts you've already learned.", show="Mark the edges, wait for the break"),
                dict(say="And if nothing happens all day, that's fine. A day with no trade is still a day that "
                         "followed the plan.", show="No trade still follows the plan"),
            ]),
            dict(id="wrong", chapter="The wrong strategy", kind="pattern", noise=0.015, path=_REG_FAIL,
                 marks=[dict(kind="arrow", at=9, where="high", text="SHORT THE TOP", dx=-4, dy=0.14,
                             color="accent", phase=1),
                        dict(kind="arrow", at=14, where="high", text="STOPPED", dx=-3, dy=0.10, color="stop",
                             phase=2),
                        dict(kind="arrow", at=19, where="high", text="SHORT AGAIN", dx=-3, dy=0.12,
                             color="accent", phase=3),
                        dict(kind="arrow", at=24, where="high", text="STOPPED AGAIN", dx=-3, dy=0.08,
                             color="stop", phase=4)],
                 segs=[
                     dict(upto=10, phase=1, label="LOOKS LIKE A RANGE?",
                          say="Now an honest example of the wrong strategy for the regime. Illustrative only. A "
                              "trader sees a small pause and treats it as a range, selling at the top."),
                     dict(upto=15, phase=2, label="TREND RESUMES",
                          say="But the bigger regime is an uptrend. Price breaks higher and hits the stop."),
                     dict(upto=20, phase=3, label="SAME MISTAKE",
                          say="Another pause, and the trader shorts the top again, using the same range plan."),
                     dict(upto=25, phase=4, label="STOPPED AGAIN",
                          say="And again the trend resumes. Two planned losses. The strategy wasn't broken. It was "
                              "used in the wrong regime."),
                     dict(upto=36, phase=4, label="THE TREND WINS",
                          say="The higher highs and higher lows were there all along. Checking the regime first "
                              "would have pointed to buying the pullbacks instead."),
                 ]),
            dict(id="no_market", chapter="Market no-trade signs", kind="cards",
                 heading="When the market says no", segs=[
                     dict(say="Some days, the market itself gives you reasons to sit out.", show=None),
                     dict(say="Big scheduled news in the next few minutes, or the first chaotic minutes just after "
                              "it.", show="Big news is about to hit"),
                     dict(say="Volatile chop, with no structure, as you just saw.", show="Volatile chop"),
                     dict(say="Thin markets, like holidays or the hours when few traders are active. Spreads can "
                              "widen, and prices can jump.", show="Thin trading, wide spreads"),
                     dict(say="Price stuck in the middle of a range, with no edge in either direction.",
                          show="Stuck in the middle of a range"),
                     dict(say="And the simplest one: none of your tested setups is there. No setup, no trade.",
                          show="No setup, no trade"),
                 ]),
            dict(id="no_personal", chapter="Personal no-trade signs", kind="cards",
                 heading="When YOU should say no", segs=[
                     dict(say="Other reasons to sit out have nothing to do with the chart. They're about you.",
                          show=None),
                     dict(say="You've hit your daily loss limit. In the risk lessons, you learned why that limit "
                              "exists. Respect it.", show="Daily loss limit reached"),
                     dict(say="You feel angry, or desperate to win back a loss. That's the start of revenge "
                              "trading.", show="Angry, or chasing a loss"),
                     dict(say="You're tired, ill or distracted, and can't watch the trade properly.",
                          show="Tired, ill or distracted"),
                     dict(say="The strategy hasn't been tested on past charts or in a demo yet.",
                          show="The strategy isn't tested yet"),
                     dict(say="Or you can't explain the trade in one sentence: the setup, the stop and the target. "
                              "If you can't explain it, don't take it.", show="You can't explain the trade"),
                 ]),
            dict(id="routine", chapter="A pre-session routine", kind="flow", heading="A pre-session routine",
                 nodes=[("Calendar", "News times"), ("Regime", "Trend, range, quiet, chop"),
                        ("One plan", "Pick one strategy"), ("Levels", "Mark them first"),
                        ("Limits", "Loss limit, size")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine before every session. First, check the calendar for "
                                      "big news, and note the times."),
                     dict(upto=1, say="Second, decide the regime, using structure, the higher timeframe and "
                                      "volatility."),
                     dict(upto=2, say="Third, pick one strategy that fits that regime. Just one. Not a different one "
                                      "every hour."),
                     dict(upto=3, say="Fourth, mark your levels before the session: ranges, yesterday's high and low, "
                                      "session edges, equal highs and lows."),
                     dict(upto=4, say="And fifth, set your limits: your risk per trade, your size, and your daily "
                                      "loss limit."),
                     dict(upto=4, note="Write it down before the open.",
                          say="If the regime changes during the day, it's fine to stop. Nobody has to trade every "
                              "hour the market is open."),
                 ]),
            dict(id="one_day", chapter="One day, step by step", kind="cards", fixed=True,
                 heading="One made-up day, step by step", segs=[
                     dict(say="Let's walk through one made-up trading day. These are example numbers only, not a "
                              "real market.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="The calendar shows a big report at 10 o'clock. So the plan says: no trades from a "
                              "few minutes before it until the first wild minutes after it are over.",
                          show="Big report at 10:00: no trades around it"),
                     dict(say="After the report, the first 30 minutes move 2.50 dollars. A normal whole day moves "
                              "about 2 dollars. Big swings, no structure. That's volatile chop, so still no trade.",
                          show="2.50 in 30 minutes vs 2.00 a day: skip"),
                     dict(say="By midday, price settles into a range from 101 to 103, with two touches on each side. "
                              "Now the range plan from the mean reversion lesson fits.",
                          show="Midday: range 101 to 103, range plan"),
                     dict(say="A rejection near 101 gives a long at 101.20, with a stop at 100.80 and a target at the "
                              "middle, 102. The risk is 40 cents, and the reward 80 cents, so 2 R.",
                          show="Buy 101.20, stop 100.80, target 102 (2R)"),
                     dict(say="Risking 80 dollars, that's 80 divided by 0.40, or 200 shares. This time, the stop is "
                              "hit. A planned loss of 80 dollars, plus costs.",
                          show="200 shares. Stopped: -$80 plus costs"),
                     dict(say="In the afternoon, price breaks above 103 and starts trending. That's a new regime. The "
                              "trader can switch to the pullback plan, or simply stop for the day.",
                          show="Afternoon: new regime, new plan, or stop"),
                     dict(say="The point isn't the result. Every decision came from the regime and the written plan, "
                              "not from feelings.", show="Decisions from the regime, not feelings"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with regimes.", show=None),
                dict(say="One: using one strategy in every market, and blaming the strategy when the regime "
                         "changes.", show="1. One strategy for every regime"),
                dict(say="Two: switching strategies after every loss. Normal losses happen in the right regime "
                         "too.", show="2. Switching after every loss"),
                dict(say="Three: deciding the regime from the last two candles. A regime is what the market has "
                         "been doing for a while.", show="3. Judging from two candles"),
                dict(say="Four: trading out of boredom. A quiet day is not a reason to force a trade.",
                     show="4. Trading because you're bored"),
                dict(say="And five: believing a filter makes losses impossible. Nothing works every time. Filters "
                         "only tilt the odds a little.", show="5. Expecting a filter to stop all losses"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Big candles both ways, wicks everywhere, no structure. What's the usual plan?",
                          options=["Normal size, tight stops", "Sit out, or much smaller size",
                                   "Fade every move"], answer=1,
                          chart=dict(setup="chop_filter", dir="bull", phase=1)),
                     dict(text="Clear higher highs and higher lows. Which strategy tends to fit?",
                          options=["Pullback continuation", "Fading the range edges", "Range scalping"], answer=0,
                          pattern=dict(path=_TF_PATH, noise=0.015, upto=26, phase=1, reveal_upto=34,
                                       reveal_phase=1, marks=[dict(m, phase=1) for m in _TF_SWINGS])),
                     dict(text="Risk $100. Today's stop must be 1.25. How many shares?",
                          options=["80", "125", "200"], answer=0, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The candles are big in both directions, with wicks "
                             "everywhere and no structure. What's the usual plan? A, normal size with tight stops. B, "
                             "sit out, or use a much smaller size. Or C, fade every move.",
                          "The answer is B.",
                          "In volatile chop, most plans get stopped in both directions. Sitting out, or trading "
                          "much smaller, protects the account.") +
                       _q(1, "Question two. The chart shows clear higher highs and higher lows. Which strategy tends "
                             "to fit? A, pullback continuation. B, fading the range edges. Or C, range scalping.",
                          "The answer is A, pullback continuation.",
                          "In a trend, joining the trend after a pullback tends to fit. Fading the edges keeps "
                          "fighting the trend.") +
                       _q(2, "Question three. These are example numbers. You risk 100 dollars, and today your stop "
                             "must be 1.25 away. How many shares? A, 80. B, 125. Or C, 200.",
                          "The answer is A, 80.",
                          "100 divided by 1.25 is 80. A wider stop means a smaller size for the same risk.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A market regime is the market's current mood: trending, ranging, quiet or volatile "
                         "chop.", show="Trend, range, quiet, or chop"),
                dict(say="Identify it with structure, the higher timeframe, volatility, levels and the calendar.",
                     show="Structure, timeframe, volatility, news"),
                dict(say="Pick one strategy that fits the regime. When volatility rises, the size shrinks.",
                     show="Fit the strategy. Size for volatility."),
                dict(say="Know the market and personal no-trade signs. No setup, no trade.",
                     show="No setup, no trade"),
                dict(say="Sitting out is a skill. Test everything on past charts and in a demo first. This is "
                         "education, not financial advice.", show="Sitting out is a skill"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="That completes this group of strategy lessons. The next price action lesson builds on "
                         "everything here, so keep your regime routine handy.",
                     show="Next: the next Price Action lesson"),
                dict(say="You'll find it in the Price Action Masterclass playlist. Practice by labelling the regime "
                         "on twenty past days before you look at what came next.",
                     show="Practice: label 20 past days"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
}
