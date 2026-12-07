"""lessons_part_b10.py - B-47, B-48, B-49, B-50, B-51 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

SMART_MONEY = "Smart Money & Order Flow"

# ---------------------------------------------------------------- shared pattern shapes (bull versions)
# B-47: a quiet range (highs 0.50 at 3, 0.49 at 9; lows 0.40 at 6, 0.38 at 14), then candle 16 = the
# displacement candle (opens 0.43, closes 0.60, low exactly 0.43). Candle 15 closes 0.43, its high lands
# between about 0.434 and 0.465; candle 17 opens 0.60 and its low is exactly 0.60 -> the imbalance (fair value
# gap) between candle 15's high and candle 17's low is drawn as the zone 0.45-0.60 (middle 0.525).
# Peak 0.70 at 19, pullback low 0.52 at 24 (just through the middle, still inside the gap), rally to 0.84.
# Example prices: price = 100 + 20 * (y - 0.40) -> 0.425 = 100.50, 0.43 = 100.60, 0.45 = 101, 0.50 = 102,
# 0.52 = 102.40, 0.525 = 102.50, 0.60 = 104, 0.70 = 106, 0.725 = 106.50, 0.78 = 107.60.
_DI_PATH = [[0, 0.44], [3, 0.50], [6, 0.40], [9, 0.49], [14, 0.38], [15, 0.43], [16, 0.60], [17, 0.63],
            [19, 0.70], [24, 0.52], [25, 0.56], [30, 0.78], [32, 0.74], [35, 0.84]]
_DI_HIGH = dict(kind="hline", y=0.50, x0=2, x1=19, label=["RANGE HIGH", "RANGE LOW"], color="muted", dashed=True)
_DI_ZONE = dict(kind="zone", y0=0.45, y1=0.60, x0=14.6, color="accent")
_DI_ZTXT = dict(kind="text", x=28.5, y=0.475, text="IMBALANCE", color="accent", size=20)
_DI_MID = dict(kind="hline", y=0.525, x0=15, label="MIDDLE", color="muted", dashed=True)
_DI_DISP = dict(kind="arrow", at=16, where="high", text="DISPLACEMENT", dx=-7, dy=0.16, color="up")
# B-47: failed imbalance - same start, the pullback runs through the whole gap and below the displacement
# candle's low (0.43), low 0.40 at 27, small bounce, then lower.
_DI_FAIL = [[0, 0.44], [3, 0.50], [6, 0.40], [9, 0.49], [14, 0.38], [15, 0.43], [16, 0.60], [17, 0.63],
            [19, 0.70], [23, 0.55], [24, 0.57], [27, 0.38], [29, 0.44], [33, 0.24]]
# B-48: swing low exactly 0.20 at 4 (trough), swing high exactly 0.70 at 14 (peak). Equilibrium (50%) = 0.45.
# Retracement levels measured down from the high: 62% -> 0.70 - 0.62 * 0.50 = 0.39, 70.5% -> 0.3475,
# 79% -> 0.305. First pullback low 0.58 at 17 (premium), bounce 0.61 at 18, retracement low 0.34 at 21
# (inside the 62-79% zone, above 0.305), then a rally to 0.78 at 28 and 0.84 at the end.
# Example prices: price = 100 + 20 * (y - 0.20) -> 0.19 = 99.80, 0.20 = 100, 0.305 = 102.10, 0.34 = 102.80,
# 0.3475 = 102.95, 0.39 = 103.80, 0.45 = 105, 0.70 = 110, 0.78 = 111.60.
_PD_PATH = [[0, 0.42], [4, 0.20], [7, 0.36], [9, 0.31], [14, 0.70], [17, 0.58], [18, 0.61], [21, 0.34],
            [22, 0.38], [28, 0.78], [30, 0.72], [33, 0.84]]
_PD_HI = dict(kind="hline", y=0.70, x0=13, label=["SWING HIGH", "SWING LOW"])
_PD_LO = dict(kind="hline", y=0.20, x0=3, label=["SWING LOW", "SWING HIGH"])
_PD_EQ = dict(kind="hline", y=0.45, x0=4, label="EQUILIBRIUM 50%", color="text", dashed=True)
_PD_PREM = dict(kind="zone", y0=0.45, y1=0.70, x0=14.5, color="stop")      # bear scene swaps the colours
_PD_DISC = dict(kind="zone", y0=0.20, y1=0.45, x0=14.5, color="up")
_PD_PTXT = dict(kind="text", x=36, y=0.585, text=["PREMIUM", "DISCOUNT"], color="stop", size=20)
_PD_DTXT = dict(kind="text", x=36, y=0.25, text=["DISCOUNT", "PREMIUM"], color="up", size=20)
_PD_OTE = dict(kind="zone", y0=0.305, y1=0.39, x0=14.5, color="entry")
_PD_OTXT = dict(kind="text", x=36, y=0.3475, text="OTE 62-79%", color="entry", size=20)
# B-48: failed retracement - same swing, the pullback runs through the zone and below the swing low
# (0.15 at 26), a small bounce, then lower.
_PD_FAIL = [[0, 0.42], [4, 0.20], [7, 0.36], [9, 0.31], [14, 0.70], [17, 0.58], [18, 0.61], [21, 0.34],
            [22, 0.38], [23, 0.36], [26, 0.15], [28, 0.22], [32, 0.06]]
# B-48: which swing? A bigger swing from 0.10 (at 3) to 0.80 (at 22) contains a smaller one from 0.50 (at 17)
# to 0.80. Big swing 50% = 0.45; small swing 50% = 0.65. Price pulls back to 0.60 at 27: discount on the
# small swing, premium on the big one.
_SW2_PATH = [[0, 0.30], [3, 0.10], [8, 0.42], [11, 0.30], [15, 0.54], [17, 0.50], [22, 0.80], [27, 0.60],
             [28, 0.64], [33, 0.86]]
# B-49: one illustrative day squeezed into 34 candles. Asia = candles 0-11 (range: high exactly 0.52 at 2,
# low exactly 0.44 at 8), London = 12-21 (high exactly 0.70 at 21), New York = 22-33 (high exactly 0.76 at 25,
# low exactly 0.60 at 32). Example prices: price = 100 + 25 * (y - 0.44) -> 0.44 = 100, 0.52 = 102,
# 0.60 = 104, 0.70 = 106.50, 0.76 = 108. Asia range 2.00, whole day 8.00 -> Asia = 25% of the day's range.
_SE_PATH = [[0, 0.48], [2, 0.52], [4, 0.45], [6, 0.51], [8, 0.44], [10, 0.50], [11, 0.47], [13, 0.56],
            [15, 0.53], [18, 0.66], [19, 0.62], [21, 0.70], [23, 0.64], [25, 0.76], [28, 0.62], [30, 0.68],
            [32, 0.60], [33, 0.63]]
_SE_SPLIT = [dict(kind="seg", x0=11.5, y0=0.30, x1=11.5, y1=0.84, color="muted", dashed=True),
             dict(kind="seg", x0=21.5, y0=0.30, x1=21.5, y1=0.84, color="muted", dashed=True),
             dict(kind="text", x=5.5, y=0.37, text="ASIA", color="muted", size=20),
             dict(kind="text", x=16.5, y=0.37, text="LONDON", color="muted", size=20),
             dict(kind="text", x=27.5, y=0.37, text="NEW YORK", color="muted", size=20)]
_SE_AZONE = dict(kind="zone", y0=0.44, y1=0.52, x0=-0.5, x1=11.5, color="accent")
_SE_AHI = dict(kind="hline", y=0.52, x0=1, label="ASIA HIGH", color="accent", dashed=True)
_SE_ALO = dict(kind="hline", y=0.44, x0=3, label="ASIA LOW", color="accent", dashed=True)
_SE_LHI = dict(kind="hline", y=0.70, x0=20, label="LONDON HIGH", color="level", dashed=True)
# B-49: a messy day - London pokes above the Asia high (0.58 at 13) and falls back inside, New York pokes
# below the Asia low (0.36 at 24) and comes back: false breaks both ways.
_SE_FAIL = [[0, 0.48], [2, 0.52], [4, 0.45], [6, 0.51], [8, 0.44], [10, 0.50], [11, 0.47], [13, 0.58],
            [16, 0.46], [18, 0.55], [20, 0.45], [21, 0.48], [24, 0.36], [27, 0.50], [30, 0.40], [33, 0.47]]
# B-50: Asia = candles 0-11 (high exactly 0.62 at 3, a near-equal high 0.615 at 9, low exactly 0.50 at 6).
# London = 12-23: candle 12 closes 0.54 (its low stays above 0.50); candle 13 sweeps the Asia low to exactly
# 0.44 and, as a trough, closes 0.452-0.485 (still below 0.50); candle 14 closes back above at 0.53 = the
# reclaim; rally to 0.74 at 20. New York = 24-31, high 0.84 at the end.
# Example prices: price = 100 + 10 * (y - 0.50) -> 0.43 = 99.30, 0.44 = 99.40, 0.50 = 100, 0.53 = 100.30,
# 0.62 = 101.20, 0.68 = 101.80, 0.73 = 102.30, 0.74 = 102.40.
_SR_PATH = [[0, 0.56], [3, 0.62], [6, 0.50], [9, 0.615], [12, 0.54], [13, 0.44], [14, 0.53], [20, 0.74],
            [22, 0.66], [26, 0.80], [28, 0.75], [31, 0.84]]
_SR_SPLIT = [dict(kind="seg", x0=11.5, y0=0.30, x1=11.5, y1=0.88, color="muted", dashed=True),
             dict(kind="seg", x0=23.5, y0=0.30, x1=23.5, y1=0.88, color="muted", dashed=True),
             dict(kind="text", x=5.5, y=0.36, text="ASIA", color="muted", size=20),
             dict(kind="text", x=17.5, y=0.36, text="LONDON", color="muted", size=20),
             dict(kind="text", x=27.5, y=0.36, text="NEW YORK", color="muted", size=20)]
_SR_ZONE = dict(kind="zone", y0=0.50, y1=0.62, x0=-0.5, x1=11.5, color="accent")
_SR_LOW = dict(kind="hline", y=0.50, x0=5, label=["ASIA LOW", "ASIA HIGH"], dashed=True)
_SR_HIGH = dict(kind="hline", y=0.62, x0=2, label=["ASIA HIGH", "ASIA LOW"], color="muted", dashed=True)
_SR_STOPS = dict(kind="text", x=7, y=0.465, text=["STOPS BELOW", "STOPS ABOVE"], color="stop", size=20)
# B-50: failed sweep - reclaim at 14, small bounce to 0.545 at 15, then a real breakdown to 0.40 and lower.
_SR_FAIL = [[0, 0.56], [3, 0.62], [6, 0.50], [9, 0.615], [12, 0.54], [13, 0.44], [14, 0.53], [15, 0.545],
            [18, 0.40], [20, 0.45], [24, 0.28], [26, 0.32], [29, 0.20]]
_SR_FSPLIT = [dict(kind="seg", x0=11.5, y0=0.22, x1=11.5, y1=0.88, color="muted", dashed=True),
              dict(kind="text", x=5.5, y=0.30, text="ASIA", color="muted", size=20),
              dict(kind="text", x=17.5, y=0.30, text="LONDON", color="muted", size=20)]
# B-51: invalidation by acceptance. Equal lows 0.40 (8) / 0.402 (16); candle 22 drops to exactly 0.35 and closes
# below 0.40; candle 23 is a small peak at exactly 0.38 (no close back above 0.40); low 0.36 at 24; retest from
# below peaks at exactly 0.395 at 26 (still under 0.40); then lower lows 0.30 at 28 and 0.18 at the end.
_INV_PATH = [[0, 0.55], [4, 0.66], [8, 0.40], [12, 0.62], [16, 0.402], [19, 0.50], [21, 0.43], [22, 0.35],
             [23, 0.38], [24, 0.36], [26, 0.395], [28, 0.30], [30, 0.33], [34, 0.18]]
_INV_LOWS = dict(kind="hline", y=0.40, x0=7, label="EQUAL LOWS", dashed=True)
# B-51: hindsight. A choppy chart; afterwards five "levels" are drawn and price happened to turn at one of them
# (the low of exactly 0.36 at candle 21 sits on the "SESSION LOW" line).
_HB_PATH = [[0, 0.50], [3, 0.62], [5, 0.52], [8, 0.70], [11, 0.48], [13, 0.58], [16, 0.40], [18, 0.47],
            [21, 0.36], [24, 0.55], [26, 0.50], [29, 0.68], [31, 0.60], [34, 0.75]]
_HB_LINES = [dict(kind="hline", y=0.62, x0=-0.6, label="OLD HIGH", color="muted", dashed=True),
             dict(kind="hline", y=0.52, x0=-0.6, label="A GAP?", color="muted", dashed=True),
             dict(kind="hline", y=0.48, x0=-0.6, label="SWING LOW", color="muted", dashed=True),
             dict(kind="hline", y=0.42, x0=-0.6, label="50% LINE", color="muted", dashed=True),
             dict(kind="hline", y=0.36, x0=-0.6, label="SESSION LOW", color="accent", dashed=True)]

LESSONS = {
    # ------------------------------------------------------------------ B-47  (topics 349, 350)
    "b47_displacement_imbalance": dict(
        code="B-47", track="B", topics=[349, 350], playlist=SMART_MONEY,
        title="Displacement and Imbalance",
        titles=["Displacement and Imbalance Explained for Beginners (Fair Value Gaps)",
                "What Is Displacement in Trading? Strong Candles, Imbalances and Their Limits",
                "Fair Value Gap and Displacement: How to Mark Them, Trade Ideas and Failures"],
        thumb=("DISPLACEMENT", "& IMBALANCE", "EXPLAINED"), thumb_tag="SMART MONEY 7",
        thumb_setup="impulse", panel_tag="SMART MONEY\nlesson 7",
        level="Smart Money & Order Flow - lesson 7", seo_setup="impulse",
        extra_tags=["displacement trading", "imbalance trading", "fair value gap", "fvg trading",
                    "smart money concepts", "price imbalance", "three candle pattern", "smc for beginners"],
        hashtags=["#displacement", "#fairvaluegap", "#smartmoney", "#tradingforbeginners"],
        summary=("Lesson 7 of the Smart Money & Order Flow playlist. Learn what displacement means, a strong, "
                 "one-sided move of large candles, and the imbalance it can leave behind, often called a fair "
                 "value gap. See how to mark the three-candle gap, how some traders plan a trade when price "
                 "returns to it, a worked example with example numbers, the bearish mirror, a gap that fails, "
                 "common mistakes and a checklist. Not financial advice."),
        objectives=["What displacement is, and how to judge it",
                    "The three-candle imbalance, or fair value gap",
                    "How to mark the gap and its middle",
                    "A trade plan with example numbers",
                    "The bearish mirror, and a gap that fails",
                    "Mistakes, a checklist, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A SUDDEN, ONE-SIDED MOVE", noise=0.012,
                 path=_DI_PATH,
                 segs=[
                     dict(upto=15, phase=1,
                          say="Price drifts sideways for a while. Small candles, no clear winner between buyers and "
                              "sellers."),
                     dict(upto=18, phase=1,
                          say="Then, out of nowhere, one huge candle rips higher and leaves the range behind. The "
                              "move is so fast that some prices are barely traded at all."),
                     dict(upto=36, phase=1,
                          say="Traders call that move displacement, and the thin area it leaves behind an "
                              "imbalance. In this lesson you'll learn how to spot both, how traders use them, and "
                              "where they go wrong."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what displacement means, and how to tell a strong move from an ordinary one.",
                     show="What displacement is"),
                dict(say="Then the imbalance: a simple three-candle pattern, often called a fair value gap.",
                     show="The three-candle imbalance"),
                dict(say="Next, how to mark it on a chart, including its middle line.",
                     show="Marking the gap and its middle"),
                dict(say="Then a trade plan with example numbers, the bearish mirror, and a gap that fails.",
                     show="A worked example, a mirror, a failure"),
                dict(say="And finally, common mistakes, a checklist, and a short quiz.",
                     show="Mistakes, checklist, quiz"),
            ]),
            dict(id="what_disp", chapter="What is displacement?", kind="cards",
                 heading="What is displacement?", segs=[
                     dict(say="Let's start with the word.", show=None),
                     dict(say="Displacement is a strong, fast move in one direction, made of one or a few large "
                              "candles with small wicks.", show="DISPLACEMENT: a strong, fast, one-way move"),
                     dict(say="Price is displaced, pushed away, from where it was. The candles are much bigger "
                              "than the ones before them.", show="Much bigger than the candles before"),
                     dict(say="It shows that, for that moment, one side was far more aggressive. Buyers paid up "
                              "quickly, or sellers dumped quickly.", show="One side was far more aggressive"),
                     dict(say="Smart money traders read it as a sign that larger orders may have entered. But "
                              "that's an interpretation. A news headline or a burst of stop orders can look the "
                              "same.", show="An interpretation, not a fact"),
                     dict(say="Displacement often breaks a level, like a range high or a swing point. You met "
                              "breaks like that in the market structure lessons.",
                          show="It often breaks a level"),
                 ]),
            dict(id="three", chapter="The three-candle gap", kind="anatomy", heading="Three candles",
                 candles=[dict(o=0.30, h=0.37, l=0.26, c=0.35, name="CANDLE 1"),
                          dict(o=0.35, h=0.79, l=0.33, c=0.76, name="CANDLE 2"),
                          dict(o=0.76, h=0.88, l=0.62, c=0.84, name="CANDLE 3")],
                 segs=[
                     dict(upto=1, tags=[],
                          say="The imbalance is easiest to see with three candles. Here's an illustrative "
                              "example. Candle one is an ordinary candle."),
                     dict(upto=2, tags=["1:body"],
                          say="Candle two is the displacement candle. A big body, with small wicks."),
                     dict(upto=3, tags=["1:body"],
                          say="Candle three keeps going in the same direction."),
                     dict(upto=3, tags=["0:high", "2:low"],
                          say="Now compare candle one's high with candle three's low. There's empty space "
                              "between them. Only candle two traded there, and it did it fast."),
                     dict(upto=3, tags=["0:high", "2:low"],
                          say="That empty space is the imbalance. In a bullish gap, it runs from the high of candle "
                              "one up to the low of candle three."),
                 ]),
            dict(id="what_imb", chapter="What is an imbalance?", kind="cards", heading="What is an imbalance?",
                 segs=[
                     dict(say="So what does that space mean?", show=None),
                     dict(say="An imbalance is a price area that was crossed in one direction, with very little "
                              "trading back and forth.", show="IMBALANCE: crossed fast, one way"),
                     dict(say="Many traders call it a fair value gap, or F V G. Some use other names. The idea is "
                              "the same.", show="Also called a fair value gap (FVG)"),
                     dict(say="The bullish version sits between candle one's high and candle three's low. The "
                              "bearish version sits between candle one's low and candle three's high.",
                          show="Bull: high 1 to low 3. Bear: low 1 to high 3"),
                     dict(say="The theory is that price may come back later to trade that thin area more fully. "
                              "Traders call that a fill, or a rebalance.", show="Price may come back to fill it"),
                     dict(say="May, not must. Some gaps fill completely, some only partly, and some are never "
                              "touched again.", show="Some fill, some don't"),
                 ]),
            dict(id="disp_chart", chapter="On a chart, step by step", kind="pattern", noise=0.012, path=_DI_PATH,
                 panel=["Quiet range", "Displacement", "Mark the gap", "Mark the middle", "Price returns"],
                 marks=[dict(_DI_HIGH, phase=1), dict(_DI_DISP, phase=2), dict(_DI_ZONE, phase=3),
                        dict(_DI_ZTXT, phase=3), dict(_DI_MID, phase=4)],
                 segs=[
                     dict(upto=15, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. Price moves sideways in a "
                              "quiet range, with small candles."),
                     dict(upto=18, phase=2, step=1,
                          say="Then one big candle breaks the range high in a single move. That's displacement."),
                     dict(upto=18, phase=3, step=2,
                          say="Look at the candle before it and the candle after it. Between the first one's high "
                              "and the third one's low is the gap. Mark it as a zone."),
                     dict(upto=18, phase=4, step=3,
                          say="Many traders also mark the middle of the gap, halfway between its top and its "
                              "bottom. It's a simple reference line, nothing magic."),
                     dict(upto=26, phase=4, step=4,
                          say="Later, price pulls back into the gap, dips just through the middle, and stops."),
                     dict(upto=36, phase=4, step=4,
                          say="In this example the gap held, and the trend continued. It won't always go like "
                              "this, as you'll see later in the lesson."),
                 ]),
            dict(id="judge", chapter="Strong or weak?", kind="compare", heading="Strong or weak displacement?",
                 cols=["", "Stronger", "Weaker"],
                 rows=[["Candle size", "Several times the recent candles", "Only a little bigger"],
                       [ "Wicks", "Small, closes near the extreme", "Long wicks against the move"],
                       ["Follow-through", "Next candles keep going", "Next candle gives it back"],
                       ["Structure", "Breaks a clear level", "Stays inside the range"],
                       ["Context", "Fits the bigger trend", "Fights the bigger trend"]],
                 segs=[
                     dict(rows=0, say="Not every big candle is meaningful displacement. Here's how traders usually "
                                      "judge it."),
                     dict(rows=1, say="Size first. A strong move is clearly bigger than the recent candles, not "
                                      "just a little."),
                     dict(rows=2, say="Wicks. A strong candle closes near its extreme. A long wick against the move "
                                      "means the other side pushed back."),
                     dict(rows=3, say="Follow-through. After a strong move, the next candles tend to keep going. If "
                                      "the very next candle gives it all back, be careful."),
                     dict(rows=4, say="Structure. Strong displacement usually breaks a clear level, like a range "
                                      "high or a swing low."),
                     dict(rows=5, say="And context. A move with the bigger trend tends to carry more weight than "
                                      "one against it. These are tendencies, not rules."),
                 ]),
            dict(id="mark", chapter="Marking an imbalance", kind="flow", heading="Marking an imbalance",
                 nodes=[("Find it", "A strong one-way move"), ("3 candles", "Before, big, after"),
                        ("The gap", "High 1 to low 3"), ("Middle", "Halfway line"), ("Wait", "Let price return")],
                 segs=[
                     dict(upto=0, say="Here's the routine for marking an imbalance. First, find a strong move in "
                                      "one direction, the displacement."),
                     dict(upto=1, say="Second, pick out three candles: the one before the big candle, the big "
                                      "candle, and the one after it."),
                     dict(upto=2, say="Third, draw the gap. For a move up, from the high of candle one to the low "
                                      "of candle three. If those two overlap, there's no gap."),
                     dict(upto=3, say="Fourth, mark the middle of the gap. Some traders call it the consequent "
                                      "encroachment. You can just call it the middle."),
                     dict(upto=4, say="And fifth, wait. The gap is a place to watch, not an order to buy right "
                                      "away."),
                     dict(upto=4, note="A gap is a place to watch, not a signal.",
                          say="Mark it before price comes back. If you only draw it afterwards, you'll see what you "
                              "want to see."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.012, path=_DI_PATH,
                 panel=["Gap 101 to 104", "Middle 102.50", "Buy 102.50", "Stop 100.50", "Target 106.50 (2R)"],
                 marks=[dict(kind="hline", y=0.60, x0=14.6, label="GAP TOP 104", phase=1),
                        dict(kind="hline", y=0.45, x0=14.6, label="GAP BOTTOM 101", phase=1),
                        dict(_DI_ZONE, phase=1),
                        dict(kind="hline", y=0.525, x0=15, label="MIDDLE 102.50", color="muted", dashed=True,
                             phase=2, until=3),
                        dict(kind="hline", y=0.525, x0=15, label="BUY 102.50", color="entry", phase=3),
                        dict(kind="hline", y=0.425, x0=15, label="STOP 100.50", color="stop", phase=4),
                        dict(kind="hline", y=0.725, x0=15, label="TARGET 106.50", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=18, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers, not a real trade. The gap "
                              "runs from 101 up to 104."),
                     dict(upto=18, phase=2, step=1,
                          say="The gap is 3 dollars tall, so the middle is 1.50 above the bottom: 101 plus 1.50 is "
                              "102.50."),
                     dict(upto=18, phase=3, step=2,
                          say="One common plan is a limit order to buy at the middle, 102.50, waiting for price to "
                              "come back."),
                     dict(upto=18, phase=4, step=3,
                          say="The stop goes 10 cents below the low of the big candle, which was 100.60. So the "
                              "stop is 100.50, and the risk is 2 dollars per share. Risking 100 dollars, that's 50 "
                              "shares."),
                     dict(upto=18, phase=5, step=4,
                          say="A 2 R target is 2 times 2, which is 4 dollars above the entry: 102.50 plus 4 is "
                              "106.50."),
                     dict(upto=25, phase=5, step=4,
                          say="Price comes back, trades down to 102.40, and the limit order fills. Notice the "
                              "order could just as easily have been missed, if price had turned a little higher."),
                     dict(upto=36, phase=5, step=4,
                          say="In this example price reached 106.50, about 200 dollars before costs. If the stop "
                              "had been hit, the loss would have been about 100 dollars, plus costs."),
                 ]),
            dict(id="bear", chapter="The bearish mirror", kind="pattern", dir="bear", noise=0.012, path=_DI_PATH,
                 marks=[dict(_DI_HIGH, phase=1), dict(_DI_DISP, phase=2), dict(_DI_ZONE, phase=3),
                        dict(_DI_ZTXT, phase=3)],
                 segs=[
                     dict(upto=15, phase=1, label="A QUIET RANGE",
                          say="The bearish version is the mirror image. Illustrative only. Price drifts sideways "
                              "above a range low."),
                     dict(upto=18, phase=2, label="DISPLACEMENT DOWN",
                          say="Then a big red candle smashes through the range low. That's bearish displacement."),
                     dict(upto=18, phase=3, label="THE GAP",
                          say="The gap now runs from the low of candle one down to the high of candle three."),
                     dict(upto=36, phase=3, label="RETURN, THEN LOWER",
                          say="Price bounces back up into the gap, stalls, and falls again. A short idea would "
                              "put the stop above the big candle's high. Everything else is flipped."),
                 ]),
            dict(id="failed", chapter="When the gap fails", kind="pattern", noise=0.012, path=_DI_FAIL,
                 marks=[dict(_DI_ZONE, phase=1),
                        dict(kind="hline", y=0.525, x0=15, x1=34, label="BUY", color="entry", phase=2),
                        dict(kind="hline", y=0.425, x0=15, x1=34, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=27, where="low", text="THROUGH THE GAP", dx=-7, dy=0.10,
                             color="stop", phase=3)],
                 segs=[
                     dict(upto=20, phase=1, label="THE SAME GAP",
                          say="Now an honest example of a gap that fails. Illustrative only. The displacement and "
                              "the gap look just as clean as before."),
                     dict(upto=26, phase=2, label="BUY AT THE MIDDLE",
                          say="Price comes back, and the limit order at the middle fills, with the stop below the "
                              "big candle."),
                     dict(upto=28, phase=3, label="STOPPED OUT",
                          say="But price doesn't stop. It falls through the whole gap and hits the stop. The "
                              "imbalance didn't hold."),
                     dict(upto=34, phase=3, label="THE MOVE IS UNDONE",
                          say="Then price keeps falling, below where the move started. The displacement was undone. "
                              "One planned loss is fine. Buying the same gap again and again is not."),
                 ]),
            dict(id="limits", chapter="What a gap doesn't mean", kind="cards", heading="What a gap doesn't mean",
                 segs=[
                     dict(say="A few honest limits, before you use this.", show=None),
                     dict(say="A gap is not a promise. Price doesn't have to come back to it, and it doesn't have "
                              "to turn there if it does.", show="Not a promise to fill, or to hold"),
                     dict(say="Gaps are everywhere. On a one-minute chart you can find dozens a day. Most of them "
                              "mean very little.", show="Small charts are full of gaps"),
                     dict(say="Context matters more than the gap. A gap that formed when a key level broke, with "
                              "the bigger trend, is very different from a random one.",
                          show="Context matters more than the gap"),
                     dict(say="Nobody can see who made the move. Calling it the footprint of big institutions is "
                              "a story that fits some charts, not something you can check.",
                          show="Nobody can see who made it"),
                     dict(say="And this three-candle gap is not the same as a price gap between sessions, where "
                              "the market opens away from yesterday's close. Different idea, same word.",
                          show="Not the same as an opening gap"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with imbalances.", show=None),
                dict(say="One: marking every tiny gap. Only gaps left by real displacement are worth watching.",
                     show="1. Marking every tiny gap"),
                dict(say="Two: buying a gap with no stop, because it's supposed to fill. When it fails, the loss "
                         "keeps growing.", show="2. No stop, because it should fill"),
                dict(say="Three: chasing the displacement candle itself, at the worst price, after the move is "
                         "already done.", show="3. Chasing the big candle"),
                dict(say="Four: ignoring the bigger trend. A bullish gap against a strong downtrend is a "
                         "counter-trend idea, with lower odds of holding.", show="4. Ignoring the bigger trend"),
                dict(say="And five: drawing the gap after price has already reacted, then calling it proof.",
                     show="5. Drawing it after the fact"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="An imbalance checklist",
                 nodes=[("Strong?", "Big, clean candles"), ("Level?", "Broke something"),
                        ("Gap?", "High 1 below low 3"), ("Context?", "Trend, news, time"),
                        ("Plan?", "Entry, stop, size")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, was the move really strong? Big candles, "
                                      "small wicks, clear follow-through."),
                     dict(upto=1, say="Second, did it break a level that matters, like a range high or a swing low?"),
                     dict(upto=2, say="Third, is there a real gap? For a move up, candle one's high must be below "
                                      "candle three's low."),
                     dict(upto=3, say="Fourth, does the context help? The bigger trend, no big news due, and a time "
                                      "of day when your market is active."),
                     dict(upto=4, say="And fifth, is the plan complete before price returns? Entry, stop beyond "
                                      "the big candle, size and target."),
                     dict(upto=4, note="Five yeses, or just watch.",
                          say="Practise marking gaps on past charts, then scroll forward and note what really "
                              "happened. Use a demo account before any real money."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="In a bullish imbalance, where does the gap run?",
                          options=["Candle 1 high to candle 3 low", "Candle 2 open to close",
                                   "Candle 1 low to candle 3 high"], answer=0,
                          pattern=dict(path=_DI_PATH, noise=0.012, upto=18, phase=1, reveal_upto=18,
                                       reveal_phase=2,
                                       marks=[dict(_DI_DISP, phase=1), dict(_DI_ZONE, phase=2)])),
                     dict(text="Price returns to a gap. What is true?",
                          options=["It must turn there", "It may hold, or run through",
                                   "It can't go below the gap"], answer=1, tag="FILL OR FAIL?"),
                     dict(text="The gap runs from 101 to 104. Where is its middle?",
                          options=["102.00", "102.50", "103.00"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In a bullish imbalance, where does the gap run? A, from "
                             "candle one's high to candle three's low. B, from candle two's open to its close. Or "
                             "C, from candle one's low to candle three's high.",
                          "The answer is A, from candle one's high to candle three's low.",
                          "That's the space only the big middle candle traded through. For a bearish gap, it's "
                          "flipped: candle one's low down to candle three's high.") +
                       _q(1, "Question two. Price comes back to a gap. What is true? A, it must turn there. B, it "
                             "may hold, or it may run straight through. Or C, it can't go below the gap.",
                          "The answer is B, it may hold, or run straight through.",
                          "A gap is a place to watch, not a promise. That's why every plan needs a stop beyond it.") +
                       _q(2, "Question three. These are example numbers. A gap runs from 101 up to 104. Where is its "
                             "middle? A, 102. B, 102.50. Or C, 103.",
                          "The answer is B, 102.50.",
                          "The gap is 3 dollars tall. Half of 3 is 1.50, and 101 plus 1.50 is 102.50.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Displacement is a strong, fast, one-way move of large candles that often breaks a level.",
                     show="Displacement: strong, fast, one way"),
                dict(say="It can leave an imbalance, or fair value gap, between candle one's high and candle "
                         "three's low.", show="Gap: candle 1 high to candle 3 low"),
                dict(say="Mark the gap and its middle before price returns, and treat it as a place to watch.",
                     show="Mark it early. Watch, don't chase."),
                dict(say="Gaps can hold, fill partly, or fail completely. A stop beyond the big candle limits the "
                         "damage.", show="It can fail. Always use a stop."),
                dict(say="Nobody can see who caused the move, so test the idea on past charts before you trust "
                         "it.", show="Test it on past charts first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll look at premium, discount, equilibrium and the optimal trade "
                         "entry zone: ways to judge whether price is cheap or expensive within a swing.",
                     show="Next: Premium, Discount and OTE"),
                dict(say="It's in the Smart Money and Order Flow playlist. Practice by marking ten gaps left by "
                         "strong moves on past charts, and noting which held and which failed.",
                     show="Practice: mark 10 gaps on past charts"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-48  (topics 351, 352, 353)
    "b48_premium_discount_ote": dict(
        code="B-48", track="B", topics=[351, 352, 353], playlist=SMART_MONEY,
        title="Premium, Discount, Equilibrium and OTE",
        titles=["Premium, Discount and Equilibrium Explained for Beginners (Plus the OTE Zone)",
                "What Is the OTE Zone? The 62-79% Retracement Convention, With Example Numbers",
                "Premium vs Discount in Trading: The 50% Level, Fibonacci Retracements and Their Limits"],
        thumb=("PREMIUM", "DISCOUNT", "& OTE"), thumb_tag="SMART MONEY 8",
        thumb_setup="trendline_bounce", panel_tag="SMART MONEY\nlesson 8",
        level="Smart Money & Order Flow - lesson 8", seo_setup="trendline_bounce",
        extra_tags=["premium and discount", "equilibrium trading", "optimal trade entry", "ote zone",
                    "fibonacci retracement", "smart money concepts", "50 percent retracement", "smc for beginners"],
        hashtags=["#premiumdiscount", "#fibonacci", "#smartmoney", "#tradingforbeginners"],
        summary=("Lesson 8 of the Smart Money & Order Flow playlist. Learn how traders split a swing into premium "
                 "and discount around its 50% equilibrium, and what the optimal trade entry, or OTE, zone is: a "
                 "common convention that marks a 62% to 79% retracement. Every level is worked out with example "
                 "numbers. Includes the entry-depth trade-off, the bearish mirror, a retracement that fails, the "
                 "problem of choosing the swing, mistakes, a checklist and a quiz. Not financial advice."),
        objectives=["What a swing range is, and how to pick one",
                    "Equilibrium: the 50% line of a swing",
                    "Premium and discount, for buyers and sellers",
                    "The OTE zone: a 62-79% retracement convention",
                    "A worked example, and the entry-depth trade-off",
                    "A failed retracement, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="CHEAP OR EXPENSIVE?", noise=0.015,
                 path=_PD_PATH,
                 segs=[
                     dict(upto=15, phase=1,
                          say="Price rallies hard, from a low to a new high. You'd like to buy, but buying at the top "
                              "of a big move feels expensive."),
                     dict(upto=22, phase=1,
                          say="So you wait for a pullback. But how far back is far enough? Halfway? Most of the "
                              "way?"),
                     dict(upto=34, phase=1,
                          say="In this lesson you'll learn how traders answer that with premium, discount and "
                              "equilibrium, and a popular retracement zone called the optimal trade entry, plus its "
                              "limits."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a swing range is, because every level in this lesson is measured from one.",
                     show="The swing range"),
                dict(say="Then equilibrium, the halfway line, and premium and discount on either side of it.",
                     show="Equilibrium, premium and discount"),
                dict(say="Next, the optimal trade entry zone, a 62 to 79 percent retracement convention.",
                     show="The OTE zone: 62% to 79%"),
                dict(say="Then a worked example with example numbers, and why a deeper entry is a trade-off.",
                     show="A worked example and a trade-off"),
                dict(say="And finally, a retracement that fails, common mistakes, a checklist, and a quiz.",
                     show="A failure, mistakes, checklist, quiz"),
            ]),
            dict(id="range", chapter="The swing range", kind="cards", heading="The swing range", segs=[
                dict(say="Everything here starts with one swing.", show=None),
                dict(say="A swing range is the distance between a swing low and a swing high. Some traders call it "
                         "a dealing range.", show="SWING RANGE: swing low to swing high"),
                dict(say="In an up move, you measure from the swing low up to the swing high. In a down move, from "
                         "the swing high down to the swing low.", show="Measure in the direction of the move"),
                dict(say="A swing high is a peak with lower candles on both sides. A swing low is a valley with "
                         "higher candles on both sides. You met these in the market structure lessons.",
                     show="Peaks and valleys, as in market structure"),
                dict(say="The swing should be clear and finished. If price is still making new highs, the top of "
                         "the range keeps moving.", show="Use a clear, finished swing"),
                dict(say="And here's the honest part: which swing you pick changes every level. We'll come back "
                         "to that later.", show="Which swing? It changes every level"),
            ]),
            dict(id="pd_cards", chapter="Premium and discount", kind="cards", heading="Premium and discount",
                 segs=[
                     dict(say="Now split the swing in half.", show=None),
                     dict(say="The halfway point is called equilibrium. It's simply the 50 percent level of the "
                              "swing.", show="EQUILIBRIUM: the 50% line"),
                     dict(say="Above equilibrium is the premium half. Price there is relatively expensive, "
                              "compared with this swing.", show="PREMIUM: the upper half, expensive"),
                     dict(say="Below equilibrium is the discount half. Price there is relatively cheap, compared "
                              "with this swing.", show="DISCOUNT: the lower half, cheap"),
                     dict(say="The idea: if you expect higher prices, look to buy in discount. If you expect lower "
                              "prices, look to sell in premium.", show="Buy in discount, sell in premium"),
                     dict(say="Relatively is the key word. Cheap here only means cheap compared with this one "
                              "swing. It says nothing about what the asset is worth.",
                          show="Cheap only compared with this swing"),
                 ]),
            dict(id="pd_chart", chapter="On a chart, step by step", kind="pattern", noise=0.015, path=_PD_PATH,
                 panel=["Find the swing", "Equilibrium 50%", "Premium above", "Discount below", "Price retraces"],
                 marks=[dict(_PD_HI, phase=1), dict(_PD_LO, phase=1),
                        dict(kind="point", at=4, where="low", label="LOW", phase=1),
                        dict(kind="point", at=14, where="high", label="HIGH", phase=1),
                        dict(_PD_EQ, phase=2), dict(_PD_PREM, phase=3), dict(_PD_PTXT, phase=3),
                        dict(_PD_DISC, phase=4), dict(_PD_DTXT, phase=4)],
                 segs=[
                     dict(upto=18, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. Price makes a clear swing low, "
                              "then rallies to a clear swing high."),
                     dict(upto=18, phase=2, step=1,
                          say="Halfway between them is equilibrium, the 50 percent line."),
                     dict(upto=18, phase=3, step=2,
                          say="The upper half is premium. The first small pullback stays up here, so for a buyer, "
                              "price is still expensive."),
                     dict(upto=18, phase=4, step=3,
                          say="The lower half is discount. That's where a buyer who wants a better price would "
                              "rather wait."),
                     dict(upto=23, phase=4, step=4,
                          say="Then price pulls back further, through equilibrium and into discount."),
                     dict(upto=34, phase=4, step=4,
                          say="In this example, buyers stepped in there and price made a new high. On another day, "
                              "the pullback could just as well keep falling."),
                 ]),
            dict(id="who", chapter="Buyers vs sellers", kind="compare", heading="Buyers vs sellers",
                 cols=["", "Expecting higher", "Expecting lower"],
                 rows=[["Swing", "Swing low up to swing high", "Swing high down to swing low"],
                       ["Look to act in", "Discount, below 50%", "Premium, above 50%"],
                       ["Avoid", "Buying in premium", "Selling in discount"],
                       ["Idea wrong if", "Price breaks the swing low", "Price breaks the swing high"],
                       ["First target", "The swing high", "The swing low"]],
                 segs=[
                     dict(rows=0, say="Here's how the same idea looks for buyers and for sellers."),
                     dict(rows=1, say="A buyer measures an up swing, from low to high. A seller measures a down "
                                      "swing, from high to low."),
                     dict(rows=2, say="A buyer looks to act in discount, below the middle. A seller looks to act in "
                                      "premium, above it."),
                     dict(rows=3, say="So a buyer avoids chasing in premium, and a seller avoids selling in "
                                      "discount."),
                     dict(rows=4, say="The idea is wrong if price breaks the far end of the swing. For a buyer, a "
                                      "break below the swing low means the up swing has failed."),
                     dict(rows=5, say="A common first target is the other end of the swing. That's a starting "
                                      "point for a plan, not a promise."),
                 ]),
            dict(id="ote", fixed=True, chapter="What is OTE?", kind="cards", heading="What is OTE?", segs=[
                dict(say="Now the optimal trade entry, usually shortened to O T E.", show=None),
                dict(say="It's a zone deep inside the discount half for buyers, or deep inside premium for sellers.",
                     show="A zone deep in discount, or premium"),
                dict(say="It's measured with a Fibonacci retracement tool, which draws percentage levels between a "
                         "swing low and a swing high.", show="Drawn with a Fibonacci retracement tool"),
                dict(say="By the usual convention, the zone runs from a 62 percent retracement to a 79 percent "
                         "retracement, with 70.5 percent often marked in the middle.",
                     show="Convention: 62% to 79%, middle 70.5%"),
                dict(say="It's a convention, not a law of the market. Many tools show 61.8 and 78.6 instead, and "
                         "traders round them differently.", show="A convention. Some use 61.8% and 78.6%"),
                dict(say="And optimal is just a name. Price can turn before the zone, inside it, or run straight "
                         "through it.", show="'Optimal' is just a name"),
            ]),
            dict(id="maths", chapter="The maths", kind="cards", fixed=True, heading="Retracement maths", segs=[
                dict(say="Let's work it out with example numbers. A swing runs from a low of 100 to a high of 110.",
                     show="EXAMPLE: swing low 100, swing high 110"),
                dict(say="The swing is 10 dollars tall. Equilibrium is half of that below the high: 110 minus 5 "
                         "is 105.", show="Range 10.  50%: 110 - 5 = 105"),
                dict(say="A 62 percent retracement is 62 percent of 10, which is 6.20, below the high. 110 minus "
                         "6.20 is 103.80.", show="62%: 110 - 6.20 = 103.80"),
                dict(say="The 70.5 percent level is 7.05 below the high, at 102.95.",
                     show="70.5%: 110 - 7.05 = 102.95"),
                dict(say="And the 79 percent level is 7.90 below the high, at 102.10.",
                     show="79%: 110 - 7.90 = 102.10"),
                dict(say="So in this example, the OTE zone runs from 103.80 down to 102.10. Your chart tool does "
                         "this for you, but it helps to know where the numbers come from.",
                     show="OTE zone: 103.80 down to 102.10"),
            ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015, path=_PD_PATH,
                 panel=["Swing 100 to 110", "50% at 105", "OTE 103.80-102.10", "Buy 103.80", "Target 110"],
                 marks=[dict(kind="hline", y=0.70, x0=13, label="HIGH 110", phase=1, until=5),
                        dict(kind="hline", y=0.20, x0=3, label="LOW 100", phase=1, until=4),
                        dict(kind="hline", y=0.45, x0=4, label="50% 105", color="text", dashed=True, phase=2),
                        dict(_PD_OTE, phase=3),
                        dict(kind="hline", y=0.39, x0=14.5, label="62% 103.80", color="entry", dashed=True,
                             phase=3, until=4),
                        dict(kind="hline", y=0.305, x0=14.5, label="79% 102.10", color="entry", dashed=True,
                             phase=3),
                        dict(kind="hline", y=0.39, x0=14.5, label="BUY 103.80", color="entry", phase=4),
                        dict(kind="hline", y=0.19, x0=3, label="STOP 99.80", color="stop", phase=4),
                        dict(kind="hline", y=0.70, x0=13, label="TARGET 110", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=18, phase=1, step=0,
                          say="Now the same numbers on a chart. These are made-up teaching numbers, not a real "
                              "trade. The swing runs from 100 up to 110."),
                     dict(upto=18, phase=2, step=1,
                          say="Equilibrium is at 105. The first pullback stays above it, in premium, so a buyer "
                              "using this idea waits."),
                     dict(upto=18, phase=3, step=2,
                          say="The OTE zone runs from 103.80 down to 102.10."),
                     dict(upto=18, phase=4, step=3,
                          say="One plan is a limit order to buy at the top of the zone, 103.80, with a stop just "
                              "below the swing low, at 99.80. The risk is 4 dollars per share. Risking 100 dollars, "
                              "that's 25 shares."),
                     dict(upto=18, phase=5, step=4,
                          say="The first target is the swing high, 110. That's 6.20 above the entry, which is 6.20 "
                              "divided by 4, or about 1.55 R."),
                     dict(upto=22, phase=5, step=4,
                          say="Price pulls back to a low of 102.80. The order at 103.80 fills, but price never "
                              "reaches 102.10, the bottom of the zone."),
                     dict(upto=34, phase=5, step=4,
                          say="In this example price went on to 111.60, so the target at 110 was hit: about 155 "
                              "dollars before costs. If the stop had been hit, the loss would have been about 100 "
                              "dollars, plus costs."),
                 ]),
            dict(id="depth", chapter="Entry depth trade-off", kind="compare", fixed=True,
                 heading="How deep should you buy?",
                 cols=["", "Buy at 62%", "Buy at 79%"],
                 rows=[["Entry price", "103.80", "102.10"],
                       ["Risk to 99.80", "4.00", "2.30"],
                       ["Reward to 110", "6.20", "7.90"],
                       ["Reward to risk", "About 1.55 R", "About 3.4 R"],
                       ["In this example", "Filled", "Never filled"]],
                 segs=[
                     dict(rows=0, say="Why not just buy at the bottom of the zone, for a better price? Here's the "
                                      "trade-off, with the same example numbers."),
                     dict(rows=1, say="One trader buys at the 62 percent level, 103.80. Another waits lower, at the "
                                      "79 percent level, 102.10."),
                     dict(rows=2, say="With the stop at 99.80, the first risks 4 dollars per share. The second "
                                      "risks only 2.30."),
                     dict(rows=3, say="To the swing high at 110, the first can make 6.20. The second can make 7.90."),
                     dict(rows=4, say="So the deeper entry has the better reward to risk: about 3.4 R, against "
                                      "about 1.55 R."),
                     dict(rows=5, say="But in this example, price turned at 102.80, and the deeper order never "
                                      "filled. Deeper entries get better prices, and more missed trades."),
                 ]),
            dict(id="bear", chapter="The bearish mirror", kind="pattern", dir="bear", noise=0.015, path=_PD_PATH,
                 marks=[dict(_PD_HI, phase=1), dict(_PD_LO, phase=1), dict(_PD_EQ, phase=2),
                        dict(_PD_PREM, color="up", phase=2), dict(_PD_PTXT, color="up", phase=2),
                        dict(_PD_DISC, color="stop", phase=2), dict(_PD_DTXT, color="stop", phase=2),
                        dict(_PD_OTE, phase=3), dict(_PD_OTXT, phase=3)],
                 segs=[
                     dict(upto=18, phase=1, label="A DOWN SWING",
                          say="The bearish version is the mirror image. Illustrative only. Price falls from a "
                              "swing high to a swing low."),
                     dict(upto=18, phase=2, label="PREMIUM ON TOP",
                          say="Equilibrium is still the 50 percent line. Premium is still the upper half, and "
                              "that's now where a seller wants to act."),
                     dict(upto=18, phase=3, label="OTE IN PREMIUM",
                          say="The OTE zone is a 62 to 79 percent retracement of the down move, measured up from "
                              "the low. So it sits deep in premium."),
                     dict(upto=34, phase=3, label="RALLY, THEN LOWER",
                          say="Price rallies into the zone, stalls, and falls to a new low. A short idea would put "
                              "the stop above the swing high."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.015, path=_PD_FAIL,
                 marks=[dict(_PD_HI, phase=1), dict(_PD_LO, phase=1), dict(_PD_OTE, phase=1),
                        dict(_PD_OTXT, phase=1),
                        dict(kind="hline", y=0.39, x0=14.5, x1=33, label="BUY", color="entry", phase=2),
                        dict(kind="hline", y=0.19, x0=3, x1=33, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=26, where="low", text="BELOW THE SWING LOW", dx=-8, dy=0.10,
                             color="stop", phase=3)],
                 segs=[
                     dict(upto=18, phase=1, label="THE SAME SWING",
                          say="Now an honest example of a retracement that fails. Illustrative only. Same swing, "
                              "same zone."),
                     dict(upto=22, phase=2, label="BUY IN THE ZONE",
                          say="Price pulls back into the zone, and the limit order at the top of it fills."),
                     dict(upto=27, phase=3, label="STOPPED OUT",
                          say="But the bounce is tiny. Price falls through the whole zone and below the swing low. "
                              "The stop is hit."),
                     dict(upto=33, phase=3, label="THE SWING HAS FAILED",
                          say="The up swing has failed, and price keeps falling. Discount can always get cheaper. "
                              "The stop below the swing low kept this to one planned loss."),
                 ]),
            dict(id="which", chapter="Which swing?", kind="pattern", noise=0.015, path=_SW2_PATH,
                 marks=[dict(kind="hline", y=0.80, x0=21, label="SWING HIGH", phase=1),
                        dict(kind="hline", y=0.10, x0=2, label="BIG SWING LOW", color="muted", phase=1),
                        dict(kind="hline", y=0.45, x0=3, label="BIG SWING 50%", color="muted", dashed=True,
                             phase=1),
                        dict(kind="hline", y=0.50, x0=16, label="SMALL SWING LOW", color="accent", phase=2),
                        dict(kind="hline", y=0.65, x0=16, label="SMALL SWING 50%", color="accent", dashed=True,
                             phase=2),
                        dict(kind="point", at=27, where="low", label="SAME PRICE", phase=3)],
                 segs=[
                     dict(upto=23, phase=1, label="A BIG SWING",
                          say="Here's the biggest weakness of this idea. Illustrative only. Measure the big swing, "
                              "from the lowest low, and its halfway line sits down here."),
                     dict(upto=23, phase=2, label="OR A SMALL SWING?",
                          say="But you could also measure the last small swing, from the most recent low. Its "
                              "halfway line is much higher."),
                     dict(upto=28, phase=3, label="PREMIUM OR DISCOUNT?",
                          say="Now price pulls back to here. On the small swing, that's discount. On the big swing, "
                              "it's still premium. Same price, opposite answer."),
                     dict(upto=34, phase=3, label="PICK A RULE FIRST",
                          say="So decide which swing you measure before price gets there, and write it down. For "
                              "example, always the last swing that broke structure. Then test that rule."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with these levels.", show=None),
                dict(say="One: changing the swing after the fact, until the chart agrees with you.",
                     show="1. Picking the swing afterwards"),
                dict(say="Two: buying in discount while the bigger trend is clearly down. Cheap can get cheaper.",
                     show="2. Buying discount in a downtrend"),
                dict(say="Three: treating the OTE zone as a wall. It's a zone where some traders act, not a level "
                         "that must hold.", show="3. Treating the zone as a wall"),
                dict(say="Four: using a stop that's too tight, inside the zone. If price only needs to dip a little "
                         "deeper, you're out for nothing.", show="4. A stop inside the zone"),
                dict(say="And five: measuring an unfinished swing, while price is still making new highs or lows.",
                     show="5. Measuring an unfinished swing"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A retracement checklist",
                 nodes=[("Bias?", "Up or down, and why"), ("Swing?", "Your written rule"),
                        ("Levels?", "50%, 62%, 79%"), ("Signal?", "A reaction, or a limit"),
                        ("Plan?", "Stop beyond swing")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, what's your bias, up or down, and what is it "
                                      "based on? Structure, the bigger trend, or both?"),
                     dict(upto=1, say="Second, which swing are you measuring? Use the rule you wrote down, not the "
                                      "one that looks best today."),
                     dict(upto=2, say="Third, mark the levels: equilibrium, and the 62 and 79 percent lines."),
                     dict(upto=3, say="Fourth, decide how you'll enter: a limit order in the zone, or waiting for a "
                                      "reaction, like a strong candle turning back up."),
                     dict(upto=4, say="And fifth, the plan: a stop beyond the swing's far end, a size that fits your "
                                      "risk, and a target."),
                     dict(upto=4, note="Write the swing rule down first.",
                          say="Practise on past charts, and keep notes on how often price respected the zone, and "
                              "how often it ran through. Then a demo account, before real money."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You expect higher prices. Where do you look to buy?",
                          options=["In premium, above 50%", "In discount, below 50%", "Exactly at the high"],
                          answer=1,
                          pattern=dict(path=_PD_PATH, noise=0.015, upto=18, phase=1, reveal_upto=18,
                                       reveal_phase=2,
                                       marks=[dict(_PD_HI, phase=1), dict(_PD_LO, phase=1), dict(_PD_EQ, phase=1),
                                              dict(_PD_DISC, phase=2), dict(_PD_DTXT, phase=2)])),
                     dict(text="By the usual convention, the OTE zone is which retracement?",
                          options=["20% to 38%", "38% to 50%", "62% to 79%"], answer=2, tag="OTE CONVENTION"),
                     dict(text="Swing low 100, swing high 110. Where is the 62% retracement?",
                          options=["106.20", "103.80", "102.10"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You expect higher prices. Where do you look to buy? A, in "
                             "premium, above 50 percent. B, in discount, below 50 percent. Or C, exactly at the "
                             "high.",
                          "The answer is B, in discount, below 50 percent.",
                          "A buyer wants a relatively cheap price within the swing. Discount is the lower half, "
                          "below equilibrium.") +
                       _q(1, "Question two. By the usual convention, the optimal trade entry zone is which "
                             "retracement? A, 20 to 38 percent. B, 38 to 50 percent. Or C, 62 to 79 percent.",
                          "The answer is C, 62 to 79 percent.",
                          "Remember, it's a convention. Some tools show 61.8 and 78.6 percent, and none of these "
                          "levels has to hold.") +
                       _q(2, "Question three. These are example numbers. A swing runs from 100 to 110. Where is the "
                             "62 percent retracement? A, 106.20. B, 103.80. Or C, 102.10.",
                          "The answer is B, 103.80.",
                          "62 percent of the 10 dollar swing is 6.20. 110 minus 6.20 is 103.80. 102.10 is the 79 "
                          "percent level.")),
                 ),
            dict(id="summary", fixed=True, chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Every level is measured from one swing, from its low to its high, or high to low.",
                     show="Measure from one clear swing"),
                dict(say="Equilibrium is the 50 percent line. Premium is above it, discount below it.",
                     show="50% = equilibrium. Premium above."),
                dict(say="Buyers look to act in discount, sellers in premium.", show="Buy discount, sell premium"),
                dict(say="The OTE zone is a 62 to 79 percent retracement, a convention, not a law.",
                     show="OTE: 62% to 79%, a convention"),
                dict(say="Deeper entries get better prices and miss more trades. And the swing you pick changes "
                         "everything, so write your rule down.", show="Write your swing rule down"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll look at session ranges: the Asia, London and New York "
                         "sessions, and how traders mark their highs and lows.",
                     show="Next: Session Ranges"),
                dict(say="It's in the Smart Money and Order Flow playlist. Practice by measuring ten finished "
                         "swings on past charts, and marking their 50, 62 and 79 percent levels.",
                     show="Practice: measure 10 past swings"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-49  (topics 354, 355, 356)
    "b49_session_ranges": dict(
        code="B-49", track="B", topics=[354, 355, 356], playlist=SMART_MONEY,
        title="Session Ranges: Asia, London, New York",
        titles=["Trading Sessions Explained: Asia, London and New York Session Ranges for Beginners",
                "How to Mark the Asia Range, London High and Low, and New York Session Levels",
                "Session Ranges in Eastern Time: Rough Windows, Daylight Saving and How Traders Use Them"],
        thumb=("SESSION", "RANGES", "ASIA LDN NY"), thumb_tag="SMART MONEY 9",
        thumb_setup="orb", panel_tag="SMART MONEY\nlesson 9",
        level="Smart Money & Order Flow - lesson 9", seo_setup="orb",
        extra_tags=["trading sessions", "asia session range", "london session", "new york session",
                    "forex sessions eastern time", "session high and low", "london new york overlap",
                    "smart money concepts"],
        hashtags=["#tradingsessions", "#londonsession", "#smartmoney", "#tradingforbeginners"],
        summary=("Lesson 9 of the Smart Money & Order Flow playlist. Learn the three main trading sessions, Asia, "
                 "London and New York, with rough, commonly used windows in Eastern Time, why those windows shift "
                 "with daylight saving, and why definitions vary between traders and platforms. See how to mark "
                 "a session range, how each session often behaves, a worked example with example numbers, a "
                 "messy day of false breaks, mistakes and a practice routine. Check your own platform's session "
                 "settings. Not financial advice."),
        objectives=["Why trading sessions matter",
                    "Rough session windows in Eastern Time",
                    "Daylight saving, and why definitions vary",
                    "How to mark a session range",
                    "How sessions often behave, with example numbers",
                    "A messy day, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="ONE DAY, THREE SESSIONS", noise=0.012,
                 path=_SE_PATH,
                 marks=[dict(m, phase=1) for m in _SE_SPLIT],
                 segs=[
                     dict(upto=12, phase=1,
                          say="Some markets trade almost around the clock. But the hours are not all the same. "
                              "For long stretches, price barely moves."),
                     dict(upto=22, phase=1,
                          say="Then a new group of traders wakes up, and the market suddenly comes alive."),
                     dict(upto=34, phase=1,
                          say="In this lesson you'll learn the three main trading sessions, Asia, London and New "
                              "York, how to mark their highs and lows, and why traders watch them."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why sessions matter at all, in a market that trades nearly all day.",
                     show="Why sessions matter"),
                dict(say="Then rough session windows in Eastern Time, and why they shift with daylight saving.",
                     show="Rough windows in Eastern Time"),
                dict(say="Next, how to mark a session range on your chart, step by step.",
                     show="Marking a session range"),
                dict(say="Then how each session often behaves, with a worked example and example numbers.",
                     show="How sessions behave, with numbers"),
                dict(say="And finally, a messy day, common mistakes, a practice routine, and a quiz.",
                     show="A messy day, mistakes, a quiz"),
            ]),
            dict(id="why", chapter="Why sessions matter", kind="cards", heading="Why sessions matter", segs=[
                dict(say="Let's start with the why.", show=None),
                dict(say="Markets like currencies, and many futures, trade nearly 24 hours on weekdays. But "
                         "trading is not spread evenly across those hours.", show="Nearly 24 hours, but not even"),
                dict(say="Activity rises when big financial centres open, like Tokyo, London and New York, and "
                         "fades when they close.", show="Activity follows the big centres"),
                dict(say="A session is simply the block of hours when one of those regions is most active.",
                     show="SESSION: one region's busy hours"),
                dict(say="Currency markets usually pause over the weekend, from Friday evening to Sunday evening "
                         "Eastern Time. So each new week starts with the Asia session.",
                     show="Weekends: the week starts in Asia"),
                dict(say="More traders usually means more volume and bigger moves. Fewer traders usually means "
                         "quieter, narrower price action.", show="More traders, usually bigger moves"),
                dict(say="The high and low of each session become levels that many traders can see. That's why "
                         "session ranges matter for the liquidity ideas in this playlist.",
                     show="Session highs and lows: visible levels"),
            ]),
            dict(id="times", chapter="Rough session windows", kind="compare", fixed=True,
                 heading="Rough windows, Eastern Time",
                 cols=["", "Rough window (ET)", "Often described as"],
                 rows=[["Asia (Tokyo)", "About 7 PM to 4 AM", "Quieter, often a tighter range"],
                       ["London", "About 3 AM to noon", "Busier, often sets a direction"],
                       ["New York", "About 8 AM to 5 PM", "Busy, many US reports come out"],
                       ["London + New York", "About 8 AM to noon", "Often the busiest hours"],
                       ["US stocks, regular", "9:30 AM to 4 PM", "The opening bell matters"]],
                 segs=[
                     dict(rows=0, say="Here are rough windows that many traders use, in Eastern Time, New York "
                                      "time. They're approximate, and different sources draw them a little "
                                      "differently."),
                     dict(rows=1, say="The Asia session, often called the Tokyo session, runs roughly from 7 in the "
                                      "evening to about 4 in the morning. It's often the quietest."),
                     dict(rows=2, say="London runs roughly from 3 in the morning to around noon. It's often busier, "
                                      "and sometimes sets the direction for the day."),
                     dict(rows=3, say="New York runs roughly from 8 in the morning to about 5 in the afternoon. Many "
                                      "US economic reports come out in the morning."),
                     dict(rows=4, say="London and New York overlap for a few hours, roughly 8 in the morning to "
                                      "noon. Many traders see that as the busiest stretch."),
                     dict(rows=5, say="And US stocks have their own regular hours, 9:30 in the morning to 4 in the "
                                      "afternoon. Check your exchange and broker for the current details."),
                 ]),
            dict(id="dst", chapter="Daylight saving", kind="cards", fixed=True, heading="Daylight saving",
                 segs=[
                     dict(say="These windows move, because clocks change in different places on different dates.",
                          show=None),
                     dict(say="The United States changes its clocks on the second Sunday in March, and the first "
                              "Sunday in November.", show="US: 2nd Sunday of March, 1st of November"),
                     dict(say="The UK changes on the last Sunday in March, and the last Sunday in October.",
                          show="UK: last Sunday of March and of October"),
                     dict(say="So for a few weeks in March, and for about a week at the end of October, London "
                              "and New York are only 4 hours apart instead of 5.",
                          show="A few weeks a year: 4 hours apart, not 5"),
                     dict(say="Japan doesn't use daylight saving at all. So in Eastern Time, the Tokyo session "
                              "starts an hour later in the summer than in the winter.",
                          show="Japan: no daylight saving"),
                     dict(say="Your charting platform may handle this for you, or it may not. Check its session "
                              "and time zone settings, so your boxes are drawn where you think.",
                          show="Check your platform's settings"),
                 ]),
            dict(id="sess_chart", chapter="On a chart, step by step", kind="pattern", noise=0.012, path=_SE_PATH,
                 panel=["Asia range", "London opens", "London high", "New York opens", "The whole day"],
                 marks=[dict(m, phase=1) for m in _SE_SPLIT] +
                       [dict(_SE_AZONE, phase=1), dict(_SE_AHI, phase=1), dict(_SE_ALO, phase=1),
                        dict(_SE_LHI, phase=3),
                        dict(kind="point", at=25, where="high", label="NY HIGH", phase=4)],
                 segs=[
                     dict(upto=12, phase=1, step=0,
                          say="Here's an illustrative example, one day squeezed into a few dozen candles. During "
                              "Asia, price moves sideways in a tight range. Mark its high and its low."),
                     dict(upto=15, phase=2, step=1,
                          say="When London opens, activity picks up. Here, price breaks above the Asia high."),
                     dict(upto=22, phase=3, step=2,
                          say="London pushes higher and makes its own high, another level to mark."),
                     dict(upto=26, phase=4, step=3,
                          say="New York opens, and the busiest hours begin. Price pushes above the London high to "
                              "the high of the day."),
                     dict(upto=34, phase=4, step=4,
                          say="Then it falls back. In this simplified chart each session gets its own block. In "
                              "real markets, London and New York overlap for a few hours."),
                 ]),
            dict(id="mark", chapter="Marking a session range", kind="flow", heading="Marking a session range",
                 nodes=[("Pick times", "Your written window"), ("Find high", "Highest wick"),
                        ("Find low", "Lowest wick"), ("Draw box", "From open to close"),
                        ("Extend", "Lines to the right")],
                 segs=[
                     dict(upto=0, say="Here's how to mark a session range. First, pick the session window you'll "
                                      "use, write it down, and keep it the same every day."),
                     dict(upto=1, say="Second, find the highest price inside that window. Use the wick, not the "
                                      "body."),
                     dict(upto=2, say="Third, find the lowest price inside that window, again using the wick."),
                     dict(upto=3, say="Fourth, draw a box from the start of the session to its end, between that "
                                      "high and low. Many platforms have a session tool that does this for you."),
                     dict(upto=4, say="And fifth, extend the high and the low to the right, so you can see them "
                                      "later in the day."),
                     dict(upto=4, note="Same window, every day.",
                          say="A session range is only finished when the session ends. Until then, the high or the "
                              "low can still change."),
                 ]),
            dict(id="character", chapter="How sessions often behave", kind="compare",
                 heading="How sessions often behave",
                 cols=["", "Asia", "London", "New York"],
                 rows=[["Activity", "Often lower", "Often rising", "Often highest early"],
                       ["Range", "Often tighter", "Often wider", "Often wide"],
                       ["Common idea", "Builds a range", "Breaks or sweeps Asia", "Continues or reverses"],
                       ["Watch for", "Thin, slow moves", "Fast first hours", "Scheduled US news"]],
                 segs=[
                     dict(rows=0, say="Here's how traders often describe each session. These are tendencies, not "
                                      "rules. Every market and every day is different."),
                     dict(rows=1, say="Activity is often lower in Asia for markets centred on Europe and the US, "
                                      "rises into London, and is often highest in the first hours of New York."),
                     dict(rows=2, say="So the Asia range is often tighter, and London and New York ranges are "
                                      "often wider."),
                     dict(rows=3, say="A common idea is that Asia builds a range, London breaks out of it or runs "
                                      "one side of it, and New York either continues the move or reverses it."),
                     dict(rows=4, say="And each has its own warning sign: slow, thin moves in Asia, fast opening "
                                      "hours in London, and scheduled US news in New York."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.012, path=_SE_PATH,
                 panel=["Asia 100 to 102", "Range: 2.00", "London high 106.50", "Day high 108", "Asia = 25%"],
                 marks=[dict(m, phase=1) for m in _SE_SPLIT] +
                       [dict(_SE_AZONE, phase=1), dict(_SE_AHI, label="ASIA HIGH 102", phase=1),
                        dict(_SE_ALO, label="ASIA LOW 100", phase=1),
                        dict(_SE_LHI, label="LONDON HIGH 106.50", phase=3),
                        dict(kind="hline", y=0.76, x0=24, label="DAY HIGH 108", color="target", dashed=True,
                             phase=4)],
                 segs=[
                     dict(upto=12, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers, not a real market. The Asia "
                              "session ranges from a low of 100 to a high of 102."),
                     dict(upto=12, phase=2, step=1,
                          say="So the Asia range is 102 minus 100, which is 2 dollars."),
                     dict(upto=22, phase=3, step=2,
                          say="London breaks out and makes a high of 106.50. That's 4.50 above the Asia high."),
                     dict(upto=26, phase=4, step=3,
                          say="New York pushes on to 108, the high of the day."),
                     dict(upto=34, phase=5, step=4,
                          say="The whole day ranged from 100 to 108, which is 8 dollars. The Asia range was 2 of "
                              "those 8, so just 25 percent of the day's range. That's the quiet session in numbers."),
                     dict(upto=34, phase=5, step=4,
                          say="Comparing ranges like this on many past days tells you what's normal for your "
                              "market. Then an unusually wide Asia range stands out as a warning."),
                 ]),
            dict(id="uses", chapter="How traders use them", kind="cards", heading="How traders use them",
                 segs=[
                     dict(say="So what do traders actually do with session ranges?", show=None),
                     dict(say="They use the highs and lows as reference levels, like the previous day's high and "
                              "low, but on a smaller scale.", show="As reference levels"),
                     dict(say="Some trade breakouts of the Asia range during London, with the same rules as any "
                              "range breakout.", show="Breakouts of the Asia range"),
                     dict(say="Others watch for a run beyond a session high or low that quickly fails. That's the "
                              "sweep idea, and it's the next lesson.", show="Runs beyond a level that fail"),
                     dict(say="Many also use sessions to choose when to trade at all, and simply stay out during "
                              "the quietest hours.", show="Choosing when to trade at all"),
                     dict(say="None of these is a strategy on its own. A session level tells you where to look, not "
                              "what will happen.", show="Where to look, not what will happen"),
                 ]),
            dict(id="define", chapter="Definitions vary", kind="cards", heading="Definitions vary", segs=[
                dict(say="Here's something that confuses many beginners.", show=None),
                dict(say="There's no single official start and end for these sessions. Different books, websites "
                         "and platforms use different hours.", show="No single official definition"),
                dict(say="Some traders measure the Asia range over the whole session. Others use only a few "
                         "hours, for example 8 PM to midnight Eastern Time.", show="Whole session, or a few hours"),
                dict(say="Some use the London open window only, the first few hours, rather than the full "
                         "session.", show="Full session, or just the open"),
                dict(say="Futures and stock markets also have their own official trading hours, which are not the "
                         "same as these rough session blocks.", show="Exchanges have their own hours"),
                dict(say="None of these is the right one. What matters is that you pick one definition, write it "
                         "down, and test it the same way every day.", show="Pick one, write it down, keep it"),
            ]),
            dict(id="messy", chapter="A messy day", kind="pattern", noise=0.012, path=_SE_FAIL,
                 marks=[dict(m, y=0.28, phase=1) if m["kind"] == "text" else dict(m, y0=0.25, phase=1)
                        for m in _SE_SPLIT] +
                       [dict(_SE_AZONE, phase=1), dict(_SE_AHI, phase=1), dict(_SE_ALO, phase=1),
                        dict(kind="arrow", at=13, where="high", text="BACK INSIDE", dx=-6, dy=0.10, color="stop",
                             phase=2),
                        dict(kind="arrow", at=24, where="low", text="BACK INSIDE", dx=5, dy=0.10, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=12, phase=1, label="THE SAME ASIA RANGE",
                          say="Now an honest example of a messy day. Illustrative only. Asia builds the same tight "
                              "range."),
                     dict(upto=19, phase=2, label="LONDON FAILS UP",
                          say="London breaks above the Asia high, and breakout buyers jump in. Then price falls "
                              "straight back inside the range."),
                     dict(upto=28, phase=3, label="NEW YORK FAILS DOWN",
                          say="New York breaks below the Asia low, and breakout sellers jump in. Then price comes "
                              "back inside again."),
                     dict(upto=34, phase=3, label="NO DIRECTION",
                          say="Some days have no real direction at all. Holidays, thin markets and big news can all "
                              "do this. Session levels don't stop a day from being a mess."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with sessions.", show=None),
                dict(say="One: using a different session window every day, depending on which one looks best.",
                     show="1. Changing the window every day"),
                dict(say="Two: forgetting daylight saving, and drawing the boxes an hour off for weeks.",
                     show="2. Forgetting daylight saving"),
                dict(say="Three: marking the session range before the session has ended.",
                     show="3. Marking an unfinished range"),
                dict(say="Four: believing a session always does the same thing, like London always reversing "
                         "Asia. Tendencies are not rules.", show="4. Treating tendencies as rules"),
                dict(say="And five: trading every session, all day and night. Tired traders make worse decisions. "
                         "Pick the hours that fit your life.", show="5. Trading every session"),
            ]),
            dict(id="routine", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Settings", "Time zone, sessions"), ("Define", "Write the windows"),
                        ("Mark", "20 past days"), ("Measure", "Range sizes"), ("Review", "What was normal?")],
                 segs=[
                     dict(upto=0, say="Here's a simple practice routine. First, check your platform's time zone and "
                                      "session settings."),
                     dict(upto=1, say="Second, write down the windows you'll use for Asia, London and New York."),
                     dict(upto=2, say="Third, go back twenty days on a past chart, and mark each session's high and "
                                      "low."),
                     dict(upto=3, say="Fourth, write down the size of each range, and whether the next session broke "
                                      "it, ran it and came back, or stayed inside."),
                     dict(upto=4, say="And fifth, review. What's a normal Asia range for your market? What happened "
                                      "on the days it was unusually wide or narrow?"),
                     dict(upto=4, note="Measure first, trade later.",
                          say="This takes an hour or two, and it teaches you more than any rule. Then practise on a "
                              "demo account before trading real money."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which session is often the quietest, with a tighter range?",
                          options=["Asia", "London", "New York"], answer=0,
                          pattern=dict(path=_SE_PATH, noise=0.012, upto=34, phase=1, reveal_upto=34,
                                       reveal_phase=2,
                                       marks=[dict(m, phase=1) for m in _SE_SPLIT] +
                                             [dict(_SE_AZONE, phase=2)])),
                     dict(text="Roughly when do London and New York overlap, in Eastern Time?",
                          options=["7 PM to midnight", "8 AM to noon", "1 PM to 5 PM"], answer=1,
                          tag="SESSION TIMES"),
                     dict(text="Asia range 100 to 102, day range 100 to 108. What share was Asia?",
                          options=["25%", "50%", "2%"], answer=0, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which session is often the quietest, with a tighter range? "
                             "A, Asia. B, London. Or C, New York.",
                          "The answer is A, Asia.",
                          "For many markets centred on Europe and the US, the Asia session is often the quietest. "
                          "Often, not always.") +
                       _q(1, "Question two. Roughly when do the London and New York sessions overlap, in Eastern "
                             "Time? A, 7 PM to midnight. B, 8 AM to noon. Or C, 1 PM to 5 PM.",
                          "The answer is B, roughly 8 AM to noon.",
                          "These are rough windows. They shift around daylight saving changes, and sources draw "
                          "them a little differently.") +
                       _q(2, "Question three. These are example numbers. The Asia range runs from 100 to 102, and "
                             "the whole day from 100 to 108. What share of the day's range was Asia? A, 25 percent. "
                             "B, 50 percent. Or C, 2 percent.",
                          "The answer is A, 25 percent.",
                          "The Asia range is 2 dollars, and the day's range is 8. 2 divided by 8 is a quarter, or "
                          "25 percent.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Sessions are the busy hours of the big regions: Asia, London and New York.",
                     show="Asia, London, New York"),
                dict(say="Rough Eastern Time windows: Asia about 7 PM to 4 AM, London about 3 AM to noon, New York "
                         "about 8 AM to 5 PM.", show="Rough ET windows, not exact rules"),
                dict(say="Daylight saving shifts them, and definitions vary. Check your platform, and pick one "
                         "definition.", show="Check settings. Pick one definition."),
                dict(say="Mark each session's high and low with wicks, once the session has finished.",
                     show="Mark finished highs and lows"),
                dict(say="Session levels tell you where to look, not what will happen.",
                     show="Where to look, not what happens"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll use these levels: session liquidity, and the sweep and reclaim "
                         "of a session high or low.", show="Next: Session Sweep and Reclaim"),
                dict(say="It's in the Smart Money and Order Flow playlist. Practice by marking the Asia high and "
                         "low on twenty past days, and noting what London did with them.",
                     show="Practice: mark 20 Asia ranges"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-50  (topics 357, 358)
    "b50_session_liquidity_sweep_reclaim": dict(
        code="B-50", track="B", topics=[357, 358], playlist=SMART_MONEY,
        title="Session Liquidity, Sweep and Reclaim",
        titles=["Session Liquidity Explained: Sweep and Reclaim of the Asia High and Low",
                "How to Trade a Session Sweep and Reclaim: Entry, Stop, Target and Failures",
                "Asia Range Sweep in London: Session Liquidity for Beginners, With Example Numbers"],
        thumb=("SESSION", "SWEEP", "& RECLAIM"), thumb_tag="SMART MONEY 10",
        thumb_setup="sweep", panel_tag="SMART MONEY\nlesson 10",
        level="Smart Money & Order Flow - lesson 10", seo_setup="sweep",
        extra_tags=["session liquidity", "asia range sweep", "liquidity sweep", "sweep and reclaim",
                    "london session sweep", "stop hunt", "session high and low", "smart money concepts"],
        hashtags=["#liquiditysweep", "#sessionliquidity", "#smartmoney", "#tradingforbeginners"],
        summary=("Lesson 10 of the Smart Money & Order Flow playlist. Learn why stop orders tend to gather beyond "
                 "session highs and lows, how a sweep runs through them, and why traders wait for a reclaim, a "
                 "close back inside the range, before acting. See the rules, a worked example with example "
                 "numbers, how to pick a target, the bearish mirror, a sweep that turns into a real breakdown, "
                 "when to skip, and a checklist. Not financial advice."),
        objectives=["What session liquidity means",
                    "A sweep vs a real breakout",
                    "Sweep and reclaim, step by step",
                    "Entry, stop and target with example numbers",
                    "The bearish mirror, and a sweep that fails",
                    "When to skip, a checklist, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A BREAK THAT DIDN'T LAST", noise=0.012,
                 path=_SR_PATH,
                 marks=[dict(m, phase=1) for m in _SR_SPLIT] + [dict(_SR_LOW, phase=2)],
                 segs=[
                     dict(upto=12, phase=2,
                          say="All night, price stays inside a tight range during the Asia session. Its low is "
                              "clear for everyone to see."),
                     dict(upto=14, phase=2,
                          say="London opens, and price drops straight through that low. It looks like a "
                              "breakdown."),
                     dict(upto=32, phase=2,
                          say="Then it snaps back inside and rallies all day. In this lesson you'll learn this "
                              "sweep and reclaim of a session level: why it happens, how traders plan it, and when "
                              "it fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what session liquidity means, and where stop orders tend to sit.",
                     show="Session liquidity"),
                dict(say="Then how a sweep differs from a real breakout.", show="Sweep vs real breakout"),
                dict(say="Next, the sweep and reclaim step by step, with clear rules.",
                     show="Sweep and reclaim, step by step"),
                dict(say="Then a worked example with example numbers, and how to choose a target.",
                     show="A worked example, and targets"),
                dict(say="And finally, the bearish mirror, a sweep that fails, when to skip, and a quiz.",
                     show="A mirror, a failure, skips, a quiz"),
            ]),
            dict(id="liquidity", chapter="Session liquidity", kind="cards", heading="Session liquidity", segs=[
                dict(say="Let's start with the idea.", show=None),
                dict(say="Liquidity means orders waiting to be filled. Stop losses are orders too: a sell stop "
                         "turns into a sell order when price reaches it.", show="Stops are waiting orders"),
                dict(say="A session high or low is a level everyone can see. Traders who bought near the Asia low "
                         "often put their stops just below it.", show="Session lows: stops just below"),
                dict(say="Breakout traders may also place orders just beyond it, ready to sell if the low breaks.",
                     show="Breakout orders sit there too"),
                dict(say="So beyond a clear session high or low, there's often a pool of orders. Traders call that "
                         "session liquidity.", show="SESSION LIQUIDITY: orders beyond the level"),
                dict(say="Nobody can see those orders on a normal chart. It's a reasonable guess based on where "
                         "people usually put stops, not something you can confirm.",
                     show="A reasonable guess, not a fact"),
            ]),
            dict(id="vs", chapter="Sweep vs real breakout", kind="compare", heading="Sweep vs real breakout",
                 cols=["", "Sweep", "Real breakout"],
                 rows=[["Beyond the level", "Briefly, a wick or one candle", "Closes and stays beyond"],
                       ["Next candles", "Close back inside", "Keep going"],
                       ["The range", "Price returns into it", "Price leaves it behind"],
                       ["Trade idea", "Reverse after the reclaim", "Follow the breakout"]],
                 segs=[
                     dict(rows=0, say="A sweep and a real breakout start exactly the same way: price trades beyond "
                                      "the session level."),
                     dict(rows=1, say="A sweep goes beyond it only briefly, often with one candle or a wick. A real "
                                      "breakout closes beyond it, and stays there."),
                     dict(rows=2, say="After a sweep, the next candles close back inside. After a real breakout, "
                                      "they keep going."),
                     dict(rows=3, say="So a sweep returns into the session range, and a breakout leaves it behind."),
                     dict(rows=4, say="The trade ideas are opposite. And you only find out which one you have after "
                                      "the reclaim, or the lack of one."),
                 ]),
            dict(id="sweep_chart", chapter="Sweep, step by step", kind="pattern", noise=0.012, path=_SR_PATH,
                 panel=["Asia range", "London sweeps", "The reclaim", "Entry, stop", "Move away"],
                 marks=[dict(m, phase=1) for m in _SR_SPLIT] +
                       [dict(_SR_ZONE, phase=1), dict(_SR_LOW, phase=1), dict(_SR_HIGH, phase=1),
                        dict(_SR_STOPS, phase=1, until=2),
                        dict(kind="arrow", at=13, where="low", text="SWEEP", dx=4, dy=0.10, color="accent",
                             phase=2),
                        dict(kind="arrow", at=14, where="close", text="RECLAIM", dx=5, dy=0.14, color="up",
                             phase=3),
                        dict(kind="hline", y=0.53, x0=13, x1=24, label="ENTRY", color="entry", phase=4),
                        dict(kind="hline", y=0.43, x0=12, x1=24, label="STOP", color="stop", phase=4)],
                 segs=[
                     dict(upto=12, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. Asia builds a tight range. Stops "
                              "are probably waiting just below its low."),
                     dict(upto=14, phase=2, step=1,
                          say="London opens, and one candle drops below the Asia low, hitting those stops. It "
                              "still closes below the level."),
                     dict(upto=15, phase=3, step=2,
                          say="The very next candle closes back above the Asia low. That's the reclaim, the most "
                              "important part. Sellers who broke out are now trapped."),
                     dict(upto=15, phase=4, step=3,
                          say="The entry comes on the reclaim close. The stop goes just below the sweep's low. If "
                              "price goes back there, the idea is wrong."),
                     dict(upto=32, phase=4, step=4,
                          say="In this example price moved away quickly, through the Asia high and higher during "
                              "New York. It won't always go this smoothly."),
                 ]),
            dict(id="rules", chapter="The rules", kind="flow", heading="The rules, step by step",
                 nodes=[("Level", "Finished session H/L"), ("Sweep", "Trades beyond it"),
                        ("Reclaim", "Close back inside"), ("Entry", "On the reclaim"),
                        ("Stop", "Beyond the sweep")],
                 segs=[
                     dict(upto=0, say="Here are the rules. First, the level: the high or low of a finished session, "
                                      "like the Asia range, marked before the next session opens."),
                     dict(upto=1, say="Second, price must actually trade beyond it. Stopping just short is not a "
                                      "sweep."),
                     dict(upto=2, say="Third, a candle must close back inside the range, within one or two candles. "
                                      "No reclaim, no trade."),
                     dict(upto=3, say="Fourth, the entry: on the close of the reclaim candle, or on a small pullback "
                                      "after it."),
                     dict(upto=4, say="And fifth, the stop goes just beyond the sweep's extreme, with a small buffer."),
                     dict(upto=4, note="No reclaim, no trade.",
                          say="Some traders add one more rule: the sweep must happen within a set time window, like "
                              "the first hours of London or New York. Decide that before, not after."),
                 ]),
            dict(id="timing", chapter="When sweeps happen", kind="cards", heading="When sweeps tend to happen",
                 segs=[
                     dict(say="Timing matters a lot for this idea.", show=None),
                     dict(say="Sweeps of the Asia range are often watched in the first hours of London, when "
                              "activity jumps.", show="Asia levels: early London"),
                     dict(say="Sweeps of the London high or low are often watched around the New York open, when "
                              "activity jumps again.", show="London levels: around the New York open"),
                     dict(say="The previous day's high and low are watched too. They're bigger levels, and may hold "
                              "more stops.", show="The previous day's high and low"),
                     dict(say="For stocks and stock index futures, many traders also watch the minutes around the "
                              "opening bell, when a burst of orders can run the levels nearby.",
                          show="Around the stock market open"),
                     dict(say="Scheduled news can sweep both sides of a range within minutes. That's chaos, not a "
                              "setup.", show="News can sweep both sides"),
                     dict(say="The exact windows vary between traders, as you saw with session times. Pick yours, "
                              "write it down, and test it.", show="Pick your window and test it"),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.012, path=_SR_PATH,
                 panel=["Asia 100 to 101.20", "Sweep to 99.40", "Buy 100.30", "Stop 99.30", "Target 102.30 (2R)"],
                 marks=[dict(m, phase=1) for m in _SR_SPLIT] +
                       [dict(_SR_ZONE, phase=1), dict(_SR_LOW, label="ASIA LOW 100", phase=1),
                        dict(_SR_HIGH, label="ASIA HIGH 101.20", phase=1),
                        dict(kind="point", at=13, where="low", label="99.40", phase=2),
                        dict(kind="hline", y=0.53, x0=13, label="BUY 100.30", color="entry", phase=3),
                        dict(kind="hline", y=0.43, x0=12, label="STOP 99.30", color="stop", phase=4),
                        dict(kind="hline", y=0.73, x0=13, label="TARGET 102.30", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=12, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers, not a real trade. The Asia "
                              "range runs from 100 up to 101.20."),
                     dict(upto=14, phase=2, step=1,
                          say="In early London, a candle drops to 99.40, below the Asia low, and closes below 100."),
                     dict(upto=15, phase=3, step=2,
                          say="The next candle closes back inside, at 100.30. That's the reclaim, and the trader "
                              "buys there, at 100.30."),
                     dict(upto=15, phase=4, step=3,
                          say="The stop goes 10 cents below the sweep low, at 99.30. The risk is 100.30 minus "
                              "99.30, which is 1 dollar per share. Risking 100 dollars, that's 100 shares."),
                     dict(upto=15, phase=5, step=4,
                          say="A 2 R target is 2 dollars above the entry, at 102.30. That's beyond the Asia high, "
                              "where buy stops may be waiting."),
                     dict(upto=32, phase=5, step=4,
                          say="In this example price reached 102.30, about 200 dollars before costs. If it had "
                              "fallen back to 99.30, the loss would have been about 100 dollars, plus costs."),
                 ]),
            dict(id="targets", chapter="Choosing a target", kind="compare", fixed=True,
                 heading="Choosing a target",
                 cols=["", "Price", "Reward", "In R"],
                 rows=[["Asia high", "101.20", "0.90", "0.9 R"],
                       ["2R target", "102.30", "2.00", "2 R"],
                       ["Trail the rest", "Moves up", "Open", "Varies"]],
                 segs=[
                     dict(rows=0, say="Where should the target go? Same example numbers: entry 100.30, risk 1 "
                                      "dollar."),
                     dict(rows=1, say="The other side of the range, the Asia high at 101.20, is a natural first "
                                      "target. But it's only 90 cents away. That's 0.9 R, less than the risk."),
                     dict(rows=2, say="A 2 R target at 102.30 sits beyond the Asia high, where the next pool of "
                                      "stops may be. More reward, but less likely to be reached."),
                     dict(rows=3, say="Some traders take part off at the first level and trail a stop on the rest. "
                                      "Whatever you choose, decide it before the entry, and check that the reward "
                                      "is worth the risk after costs."),
                 ]),
            dict(id="bear", chapter="The bearish mirror", kind="pattern", dir="bear", noise=0.012, path=_SR_PATH,
                 marks=[dict(m, phase=1) for m in _SR_SPLIT] +
                       [dict(_SR_ZONE, phase=1), dict(_SR_LOW, phase=1), dict(_SR_STOPS, phase=1, until=2),
                        dict(kind="arrow", at=13, where="low", text="SWEEP", dx=4, dy=0.10, color="accent",
                             phase=2),
                        dict(kind="arrow", at=14, where="close", text="RECLAIM", dx=5, dy=0.14, color="down",
                             phase=3)],
                 segs=[
                     dict(upto=12, phase=1, label="THE ASIA HIGH",
                          say="The bearish version is the mirror image. Illustrative only. Buy stops gather just "
                              "above the Asia high."),
                     dict(upto=14, phase=2, label="SWEEP ABOVE",
                          say="London pushes above the high, and the buy stops are hit."),
                     dict(upto=15, phase=3, label="RECLAIM BELOW",
                          say="Then a candle closes back below the level. That's the bearish reclaim, and the short "
                              "entry."),
                     dict(upto=32, phase=3, label="REVERSAL DOWN",
                          say="The stop goes above the sweep high, and the target below. Everything else works the "
                              "same, just flipped."),
                 ]),
            dict(id="failed", chapter="When the sweep fails", kind="pattern", noise=0.012, path=_SR_FAIL,
                 marks=[dict(m, phase=1) for m in _SR_FSPLIT] +
                       [dict(_SR_LOW, phase=1),
                        dict(kind="hline", y=0.53, x0=13, x1=30, label="BUY", color="entry", phase=2),
                        dict(kind="hline", y=0.43, x0=12, x1=30, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=18, where="low", text="REAL BREAKDOWN", dx=-6, dy=0.08, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=14, phase=1, label="A SWEEP?",
                          say="Now an honest example of a sweep that fails. Illustrative only. London drops below "
                              "the Asia low, just like before."),
                     dict(upto=16, phase=2, label="RECLAIM, BUY",
                          say="A candle closes back above the level, and the trader buys, with the stop below the "
                              "sweep low."),
                     dict(upto=19, phase=3, label="BACK BELOW",
                          say="But the bounce is tiny. Sellers push price back below the Asia low, and then below "
                              "the sweep low. The stop is hit."),
                     dict(upto=30, phase=3, label="A REAL BREAKDOWN",
                          say="It was the start of a real move down. The planned loss was 1 R. Buying every new "
                              "poke lower, hoping for another sweep, would have been far worse."),
                 ]),
            dict(id="manage", chapter="Managing the trade", kind="cards", heading="Managing the trade", segs=[
                dict(say="Once you're in a session sweep trade, how do you manage it?", show=None),
                dict(say="Watch the first few candles. A real reversal usually moves away from the level quickly. "
                         "If price just sits on the Asia low, the idea is getting weaker.",
                     show="It should move away quickly"),
                dict(say="Expect a second test sometimes. A small dip back toward the level is common, so don't "
                         "tighten the stop too early, or a fine trade becomes a small loss.",
                     show="Don't tighten the stop too early"),
                dict(say="Keep an eye on the clock. If the session you planned around ends and nothing has "
                         "happened, many traders simply close the trade.", show="The session ends? Rethink it"),
                dict(say="Know what's coming. If a big report is due in the next hour, decide in advance whether "
                         "you'll stay in or step aside.", show="Check the news calendar"),
                dict(say="And if price closes back beyond the sweep's extreme, there's nothing left to manage. The "
                         "stop did its job, and the trade is over.", show="Beyond the extreme: it's over"),
            ]),
            dict(id="skip", chapter="When to skip", kind="cards", heading="When to skip", segs=[
                dict(say="Here's when many traders leave a session sweep alone.", show=None),
                dict(say="When there's no reclaim. A move below the Asia low that stays below is a breakdown.",
                     show="No reclaim"),
                dict(say="When the session range is unusually wide. The stop gets big, and the other side may be "
                         "too far away.", show="An unusually wide session range"),
                dict(say="When it happens outside your written time window.", show="Outside your time window"),
                dict(say="When big scheduled news is due, or has just come out.", show="Around big news"),
                dict(say="And when the bigger trend is pushing hard against the reversal.",
                     show="A strong trend against you"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with session sweeps.", show=None),
                dict(say="One: buying while price is still below the level, hoping it's a sweep. Wait for the "
                         "reclaim close.", show="1. Buying before the reclaim"),
                dict(say="Two: using a session range that isn't finished yet.", show="2. An unfinished range"),
                dict(say="Three: placing the stop inside the sweep, where a second poke will hit it.",
                     show="3. A stop inside the sweep"),
                dict(say="Four: trading a target that's smaller than the risk without noticing.",
                     show="4. A target smaller than the risk"),
                dict(say="And five: calling every failed breakout a sweep after the fact. If the level wasn't "
                         "marked beforehand, it doesn't count.", show="5. Labelling it after the move"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A session sweep checklist",
                 nodes=[("Level?", "Finished, marked"), ("Window?", "Inside your hours"),
                        ("Sweep?", "Traded beyond"), ("Reclaim?", "Closed back inside"),
                        ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, is the session level finished, and was it "
                                      "marked before price got there?"),
                     dict(upto=1, say="Second, is this happening inside your written time window, with no big news "
                                      "due?"),
                     dict(upto=2, say="Third, did price actually trade beyond the level?"),
                     dict(upto=3, say="Fourth, did a candle close back inside within one or two candles?"),
                     dict(upto=4, say="And fifth, is the plan complete? A stop beyond the sweep, a size that fits "
                                      "your risk, and a target that's worth it."),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Practise on past charts first. Mark twenty Asia ranges, and note which were swept and "
                              "reclaimed, and which broke for real. Then a demo account."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="London dropped below the Asia low. What do you need before a long entry?",
                          options=["Nothing, buy now", "A close back above the low", "A second drop lower"],
                          answer=1,
                          pattern=dict(path=_SR_PATH, noise=0.012, upto=14, phase=1, reveal_upto=15,
                                       reveal_phase=2,
                                       marks=[dict(m, phase=1) for m in _SR_SPLIT] +
                                             [dict(_SR_LOW, phase=1),
                                              dict(kind="arrow", at=14, where="close", text="RECLAIM", dx=5,
                                                   dy=0.14, color="up", phase=2)])),
                     dict(text="Where do sell stops often gather in a session range?",
                          options=["Just below the session low", "In the middle", "Just above the low"], answer=0,
                          tag="WHERE ARE THE STOPS?"),
                     dict(text="Buy 100.30, stop 99.30, Asia high 101.20. What is that target in R?",
                          options=["0.9 R", "1.2 R", "2 R"], answer=0, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. London dropped below the Asia low. What do you need before a "
                             "long entry? A, nothing, buy now. B, a close back above the low. Or C, a second drop "
                             "lower.",
                          "The answer is B, a close back above the low.",
                          "The reclaim is what separates a sweep from a real breakdown. No reclaim, no trade.") +
                       _q(1, "Question two. Where do sell stops often gather in a session range? A, just below the "
                             "session low. B, in the middle. Or C, just above the low.",
                          "The answer is A, just below the session low.",
                          "Traders who bought near the low often put their stops just below it. Remember, that's a "
                          "reasonable guess. You can't see the orders.") +
                       _q(2, "Question three. These are example numbers. You buy at 100.30 with a stop at 99.30. The "
                             "Asia high is at 101.20. What is that target in R? A, 0.9 R. B, 1.2 R. Or C, 2 R.",
                          "The answer is A, 0.9 R.",
                          "The risk is 1 dollar. The reward to 101.20 is 90 cents. 0.90 divided by 1 is 0.9 R, less "
                          "than the risk.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Stops often gather just beyond clear session highs and lows. That's session liquidity.",
                     show="Stops gather beyond session levels"),
                dict(say="A sweep trades beyond the level, then closes back inside. That close is the reclaim.",
                     show="Sweep, then reclaim"),
                dict(say="No reclaim, no trade. The stop goes beyond the sweep's extreme.",
                     show="No reclaim, no trade"),
                dict(say="Check the target in R before you enter. The other side of the range may be too close.",
                     show="Check the target in R"),
                dict(say="Some sweeps become real breakouts. The stop keeps that a small, planned loss.",
                     show="Some fail. Keep losses small."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll step back and look at the limits of all this: what "
                         "invalidates a liquidity idea, and what smart money concepts can and can't tell you.",
                     show="Next: Invalidation and SMC Limits"),
                dict(say="It's in the Smart Money and Order Flow playlist. Practice by finding twenty session "
                         "sweeps on past charts, and noting which were reclaimed and which broke.",
                     show="Practice: find 20 past session sweeps"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-51  (topics 359, 360)
    "b51_liquidity_invalidation_smc_limits": dict(
        code="B-51", track="B", topics=[359, 360], playlist=SMART_MONEY,
        title="Liquidity Invalidation and the Limits of SMC",
        titles=["When a Liquidity Idea Is Wrong: Invalidation and the Limits of Smart Money Concepts",
                "Smart Money Concepts, Honestly: Hindsight Bias, Survivorship Bias and How to Test",
                "Can You See Institutional Intent on a Chart? The Limits of SMC for Beginners"],
        thumb=("THE LIMITS", "OF SMART", "MONEY"), thumb_tag="SMART MONEY 11",
        thumb_setup="fakeout", panel_tag="SMART MONEY\nlesson 11",
        level="Smart Money & Order Flow - lesson 11", seo_setup="fakeout",
        extra_tags=["smart money concepts limits", "smc honest review", "liquidity invalidation",
                    "hindsight bias trading", "survivorship bias trading", "how to backtest a strategy",
                    "institutional order flow", "smc for beginners"],
        hashtags=["#smartmoney", "#backtesting", "#tradingpsychology", "#tradingforbeginners"],
        summary=("Lesson 11 of the Smart Money & Order Flow playlist, an honest look at the limits of smart money "
                 "concepts. Learn what invalidates a liquidity idea, by price and by time, why institutional "
                 "intent can't be seen on a chart, how hindsight bias and survivorship bias make chart examples "
                 "look better than they are, and how to test an idea on past charts with written rules, every "
                 "signal counted and costs included. Not financial advice."),
        objectives=["What an invalidation point is",
                    "What invalidates sweeps, gaps and swing levels",
                    "Why intent can't be seen on a chart",
                    "Hindsight bias and survivorship bias",
                    "How to test an idea on past charts",
                    "What SMC can still offer, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="PERFECT, IN HINDSIGHT", noise=0.012,
                 path=_SR_PATH,
                 marks=[dict(_SR_LOW, phase=1),
                        dict(kind="arrow", at=13, where="low", text="SWEEP", dx=4, dy=0.10, color="accent",
                             phase=2)],
                 segs=[
                     dict(upto=32, phase=1,
                          say="Here's the kind of chart you see shared online all the time. A level, a sweep, a "
                              "reclaim, and a clean rally."),
                     dict(upto=32, phase=2,
                          say="It looks like someone knew exactly what the market was going to do. But you're "
                              "seeing it after the fact, and you're only seeing this one."),
                     dict(upto=32, phase=2,
                          say="In this lesson, an honest one: what proves a liquidity idea wrong, what a chart can't "
                              "tell you, and how to test these ideas before you trust them."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the invalidation point, and what invalidates the ideas from this playlist.",
                     show="Invalidation points"),
                dict(say="Then why the intent of big institutions can't be seen on a chart.",
                     show="Why intent can't be seen"),
                dict(say="Next, two biases that make chart examples look better than they are.",
                     show="Hindsight and survivorship bias"),
                dict(say="Then a simple way to test an idea on past charts, with an example log.",
                     show="How to test on past charts"),
                dict(say="And finally, what these concepts can still offer, a quiz, and a summary.",
                     show="What's useful, a quiz, a summary"),
            ]),
            dict(id="what_inv", chapter="What is invalidation?", kind="cards", heading="What is invalidation?",
                 segs=[
                     dict(say="Let's start with the most useful word in this lesson.", show=None),
                     dict(say="An invalidation point is the price, or the event, that proves your idea wrong.",
                          show="INVALIDATION: what proves you wrong"),
                     dict(say="You decide it before you enter. Not during the trade, and not after.",
                          show="Decide it before the entry"),
                     dict(say="It's usually where your stop goes. If price gets there, the reason for the trade is "
                              "gone, so you're out.", show="It's usually where the stop goes"),
                     dict(say="If you can't say what would prove the idea wrong, you don't have an idea yet. You "
                              "have a hope.", show="No invalidation? Just a hope"),
                     dict(say="And invalidation isn't only about price. An idea can also expire with time, if the "
                              "move you expected simply doesn't happen.", show="Ideas can expire with time"),
                 ]),
            dict(id="table", chapter="What invalidates what", kind="compare", heading="What invalidates what",
                 cols=["", "The idea", "Invalidated when"],
                 rows=[["Sweep", "Run the stops, then reverse", "Price closes back beyond the sweep"],
                       ["No reclaim", "A sweep needs a close back", "No close inside within 1-2 candles"],
                       ["Imbalance", "The gap may hold", "Price closes through the whole gap"],
                       ["Discount buy", "The up swing continues", "Price breaks the swing low"],
                       ["Any idea", "Something should happen soon", "Nothing happens in your time limit"]],
                 segs=[
                     dict(rows=0, say="Here's what invalidates the main ideas in this playlist."),
                     dict(rows=1, say="A sweep idea says the stops were run, and price will reverse. It's wrong if "
                                      "price closes back beyond the sweep's extreme."),
                     dict(rows=2, say="It's also wrong if there's no reclaim at all. If price stays beyond the level "
                                      "for a candle or two, that's a breakout, not a sweep."),
                     dict(rows=3, say="An imbalance idea says the gap may hold. It's wrong when price closes through "
                                      "the whole gap."),
                     dict(rows=4, say="A discount buy says the up swing will continue. It's wrong when price breaks "
                                      "the swing low."),
                     dict(rows=5, say="And any idea is wrong if nothing happens within the time you allowed. Waiting "
                                      "forever is not a plan."),
                 ]),
            dict(id="accept", chapter="Acceptance beyond a level", kind="pattern", noise=0.012, path=_INV_PATH,
                 panel=["Level marked", "Below the level", "No reclaim", "Retest from below", "Idea is dead"],
                 marks=[dict(_INV_LOWS, phase=1),
                        dict(kind="arrow", at=22, where="low", text="SWEEP?", dx=-5, dy=0.10, color="accent",
                             phase=2),
                        dict(kind="arrow", at=26, where="high", text="RETEST FROM BELOW", dx=5, dy=0.14,
                             color="stop", phase=4)],
                 segs=[
                     dict(upto=20, phase=1, step=0,
                          say="Here's what invalidation by price looks like. Illustrative only. Equal lows, marked "
                              "in advance. Stops are probably waiting below."),
                     dict(upto=23, phase=2, step=1,
                          say="Price drops below the lows. Is it a sweep? Maybe. A sweep trader waits for a close "
                              "back above."),
                     dict(upto=25, phase=3, step=2,
                          say="But the close back above never comes. The next candles stay below the level. "
                              "Sellers are accepting the lower prices."),
                     dict(upto=27, phase=4, step=3,
                          say="Price rises back toward the old lows, but only touches them from below and turns "
                              "down. Old support is acting as resistance."),
                     dict(upto=35, phase=5, step=4,
                          say="The sweep idea is dead. A trader who waited for the reclaim never entered. A trader "
                              "who bought early took a planned loss, or should have."),
                 ]),
            dict(id="time", chapter="Invalidation by time", kind="cards", heading="Invalidation by time",
                 segs=[
                     dict(say="Now the quieter kind of invalidation: time.", show=None),
                     dict(say="A sweep and reclaim usually expects price to move away quickly. If it just sits on "
                              "the level for a long time, the idea is getting weaker.",
                          show="It should move away quickly"),
                     dict(say="So some traders set a time limit, for example a fixed number of candles. If the move "
                              "hasn't started by then, they exit.", show="A written time limit"),
                     dict(say="Session ideas expire with the session. A plan built on the London open may not make "
                              "sense late in New York.", show="Session ideas expire with the session"),
                     dict(say="A time exit is usually a small loss or a small win. That's fine. It frees your money "
                              "and your attention.", show="A time exit is usually small"),
                     dict(say="Like every rule, write your time limit down before the trade, and test it on past "
                              "charts.", show="Write it down, then test it"),
                 ]),
            dict(id="intent", chapter="Intent can't be seen", kind="cards", heading="Intent can't be seen",
                 segs=[
                     dict(say="Now the biggest limit of smart money concepts.", show=None),
                     dict(say="A normal chart shows prices, and maybe volume. It doesn't show who traded, or why.",
                          show="A chart shows prices, not people"),
                     dict(say="The same big candle could be a fund buying, a news headline, a burst of stop orders, "
                              "or many small traders reacting at once.", show="Many causes, one candle"),
                     dict(say="Large firms trade across many markets and venues, split orders up, and hedge. One "
                              "chart shows only a small part of that.", show="One chart is a small part"),
                     dict(say="So when someone says institutions swept the lows to fill their orders, that's a story "
                              "that fits the chart. It can't be checked from the chart.",
                          show="A story that fits, not a fact"),
                     dict(say="The useful part survives without the story: stops tend to gather at obvious levels, "
                              "and price often reacts there. You can test that.",
                          show="The levels can be tested. Intent can't."),
                 ]),
            dict(id="hindsight", chapter="Hindsight bias", kind="pattern", noise=0.012, path=_HB_PATH,
                 marks=[dict(m, phase=2) for m in _HB_LINES] +
                       [dict(kind="point", at=21, where="low", label="TURNED HERE", phase=3)],
                 segs=[
                     dict(upto=35, phase=1, label="A CHOPPY CHART",
                          say="Now hindsight bias. Here's an illustrative chart. Up, down, up again. Nothing "
                              "special."),
                     dict(upto=35, phase=2, label="DRAW EVERY LEVEL",
                          say="Afterwards, draw every level a smart money trader might use: an old high, a gap, a "
                              "swing low, a 50 percent line, a session low."),
                     dict(upto=35, phase=3, label="ONE OF THEM WORKED",
                          say="Price turned right at one of them, the session low. Afterwards, it looks like perfect "
                              "analysis."),
                     dict(upto=35, phase=3, label="BUT WHICH ONE, BEFORE?",
                          say="But price ran straight through the others. With enough lines on a chart, one of "
                              "them will always look right afterwards. Only levels marked beforehand count."),
                 ]),
            dict(id="survivor", chapter="Survivorship bias", kind="cards", heading="Survivorship bias", segs=[
                dict(say="The second bias is about which examples you get to see.", show=None),
                dict(say="Survivorship bias means looking only at the cases that survived, the ones that worked, "
                         "and forgetting the ones that didn't.", show="Only the winners get seen"),
                dict(say="Online, perfect sweep and gap examples get shared. The ones that failed rarely do.",
                     show="Failed examples rarely get shared"),
                dict(say="Teaching charts, including the ones on this channel, are chosen to show an idea clearly. "
                         "That's why we always show failures too.", show="Teaching charts are chosen, too"),
                dict(say="And winning traders tell their stories. Traders who quietly lost money with the same "
                         "method usually don't.", show="Losers rarely tell their stories"),
                dict(say="Your own memory does this too. You remember the trade that worked perfectly, and quietly "
                         "forget the five that didn't. A written journal fixes that.",
                     show="Your memory keeps the winners too"),
                dict(say="So whenever you see a great example, ask one question: how many times did this look "
                         "the same, and fail?", show="Ask: how often did it fail?"),
            ]),
            dict(id="story_test", chapter="Story vs test", kind="compare", heading="A story vs a test",
                 cols=["", "A story", "A test"],
                 rows=[["Levels drawn", "After the move", "Before the move"],
                       ["Examples", "The best ones", "Every signal"],
                       ["Losses", "Left out", "Counted"],
                       ["Costs", "Ignored", "Included"],
                       ["Rules", "Change to fit", "Written and fixed"],
                       ["Result", "A feeling", "Numbers you can check"]],
                 segs=[
                     dict(rows=0, say="Here's the difference between a story about a method and a test of it."),
                     dict(rows=1, say="In a story, the levels are drawn after the move. In a test, they're drawn "
                                      "before price gets there."),
                     dict(rows=2, say="A story shows the best examples. A test records every signal the rules "
                                      "produce."),
                     dict(rows=3, say="A story leaves out the losses. A test counts every one."),
                     dict(rows=4, say="A story ignores commissions, spreads and slippage. A test includes them."),
                     dict(rows=5, say="In a story, the rules quietly change to fit each chart. In a test, they're "
                                      "written down and stay fixed."),
                     dict(rows=6, say="And a story gives you a feeling. A test gives you numbers you can check."),
                 ]),
            dict(id="how_test", chapter="How to test it", kind="flow", heading="How to test an idea",
                 nodes=[("Write rules", "Level, trigger, stop"), ("Pick dates", "Random, not chosen"),
                        ("Bar by bar", "Hide the future"), ("Log all", "Every signal"),
                        ("Count", "R, with costs")],
                 segs=[
                     dict(upto=0, say="Here's a simple way to test any idea from this playlist. First, write the "
                                      "rules: which levels, what trigger, where the stop and target go, and a time "
                                      "limit."),
                     dict(upto=1, say="Second, pick the dates in advance, for example the last few months, not the "
                                      "days you remember as good."),
                     dict(upto=2, say="Third, go through the chart bar by bar, with the future hidden. Many "
                                      "platforms have a replay mode for this."),
                     dict(upto=3, say="Fourth, log every signal your rules produce, even the ugly ones you'd rather "
                                      "skip."),
                     dict(upto=4, say="And fifth, count the results in R, with realistic costs taken off every "
                                      "trade."),
                     dict(upto=4, note="Rules first. Every signal counts.",
                          say="Then do the same thing on a demo account, live, for a few weeks. Past charts are "
                              "easier than real time."),
                 ]),
            dict(id="log", chapter="An example test log", kind="cards", fixed=True,
                 heading="An example test log", segs=[
                     dict(say="Here's how to read a test log. These are made-up numbers to show the maths, not the "
                              "result of any real method.", show="MADE-UP NUMBERS, NOT A REAL RESULT"),
                     dict(say="Say your rules gave 30 signals. 12 reached the 2 R target, and 18 hit the stop for "
                              "minus 1 R.", show="30 signals: 12 at +2R, 18 at -1R"),
                     dict(say="12 times 2 is 24 R. Minus 18 R for the losses leaves 6 R, before costs.",
                          show="24R - 18R = +6R before costs"),
                     dict(say="Now take off costs of 0.1 R per trade. 30 trades times 0.1 is 3 R. That leaves 3 R, "
                              "or 0.1 R per trade.", show="Costs 30 x 0.1R = 3R.  Left: +3R"),
                     dict(say="Now change just two results. If 10 had reached the target and 20 had lost, that's "
                              "20 R minus 20 R, minus 3 R of costs: minus 3 R.",
                          show="Two results change: 20R - 20R - 3R = -3R"),
                     dict(say="So 30 trades is far too few to trust. A small edge can disappear with a couple of "
                              "trades, or with costs. Test more, and be careful with the conclusions.",
                          show="30 trades is far too few"),
                 ]),
            dict(id="useful", chapter="What SMC can offer", kind="cards", heading="What SMC can still offer",
                 segs=[
                     dict(say="So is all of this useless? No. Here's a balanced view.", show=None),
                     dict(say="It focuses your attention on obvious levels, like equal highs, session ranges and "
                              "swing points, where many orders tend to sit.", show="Focus on obvious levels"),
                     dict(say="It pushes you to think about where other traders' stops are, and where your own "
                              "stop shouldn't be.", show="Think about where stops sit"),
                     dict(say="Much of it overlaps with older ideas: support and resistance, supply and demand, and "
                              "failed breakouts, with new names.", show="Much of it is older ideas, renamed"),
                     dict(say="Used with written rules, a clear invalidation and a stop, its levels can be tested "
                              "like anything else.", show="With rules and stops, it can be tested"),
                     dict(say="What it can't do is read minds, or tell you what will happen next. Nothing on a chart "
                              "can.", show="It can't read minds"),
                 ]),
            dict(id="flags", chapter="Red flags", kind="cards", heading="Red flags to watch for", segs=[
                dict(say="When you learn this material from anyone, including this channel, watch for these red "
                         "flags.", show=None),
                dict(say="Claims to know exactly what banks or institutions are doing, and why.",
                     show="Claims to know what banks are doing"),
                dict(say="Examples that are always perfect, with no losing trades shown.",
                     show="Only perfect examples, no losses"),
                dict(say="Words like high probability, with no numbers or tests behind them.",
                     show="'High probability', with no tests"),
                dict(say="Rules that change after every loss, so the method can never be wrong.",
                     show="Rules that change after each loss"),
                dict(say="And pressure to pay for signals or courses to get the real secret. There's no secret. "
                         "There's testing and risk control.", show="Pay for 'the secret'? There is none"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price broke the lows and never closed back above. The sweep idea is...",
                          options=["It's invalidated", "It's stronger now", "Buy more, lower"], answer=0,
                          pattern=dict(path=_INV_PATH, noise=0.012, upto=27, phase=1, reveal_upto=35,
                                       reveal_phase=2,
                                       marks=[dict(_INV_LOWS, phase=1),
                                              dict(kind="arrow", at=26, where="high", text="RETEST FROM BELOW",
                                                   dx=5, dy=0.14, color="stop", phase=2)])),
                     dict(text="Can a normal price chart show you institutional intent?",
                          options=["Yes, in the wicks", "Yes, in the gaps", "No, only prices and volume"],
                          answer=2, tag="WHAT A CHART SHOWS"),
                     dict(text="12 wins at +2R, 18 losses at -1R, costs 0.1R each. Total?",
                          options=["+6R", "+3R", "-3R"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price broke below the equal lows and never closed back above "
                             "them. Then it retested them from below. What happened to the sweep idea? A, it's "
                             "invalidated. B, it's stronger now. Or C, buy more, lower.",
                          "The answer is A, it's invalidated.",
                          "A sweep needs a reclaim. Price stayed below and old support turned into resistance. The "
                          "idea is gone, and so is the reason to be in the trade.") +
                       _q(1, "Question two. Can a normal price chart show you institutional intent? A, yes, in the "
                             "wicks. B, yes, in the gaps. Or C, no, only prices and volume.",
                          "The answer is C, no. It shows prices, and maybe volume.",
                          "Intent is a story that may fit the chart. The levels and reactions are what you can "
                          "actually test.") +
                       _q(2, "Question three. These are made-up example numbers. A test log shows 12 trades at plus "
                             "2 R, 18 trades at minus 1 R, and costs of 0.1 R on each of the 30 trades. What's the "
                             "total? A, plus 6 R. B, plus 3 R. Or C, minus 3 R.",
                          "The answer is B, plus 3 R.",
                          "24 R minus 18 R is 6 R. Costs are 30 times 0.1, which is 3 R. 6 minus 3 leaves 3 R.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Every idea needs an invalidation point, by price or by time, decided before the entry.",
                     show="Decide invalidation before entry"),
                dict(say="A sweep with no reclaim, a gap closed through, or a broken swing ends the idea.",
                     show="No reclaim? Gap broken? It's over."),
                dict(say="A chart shows prices, not intent. Stories about institutions can't be checked.",
                     show="A chart can't show intent"),
                dict(say="Hindsight and survivorship bias make examples look better than they are.",
                     show="Beware hindsight and survivorship"),
                dict(say="Test with written rules, every signal, and costs, on past charts and then a demo.",
                     show="Rules, every signal, costs, demo"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next, a new series starts: the ShinobiMaster Breakout Method, the channel owner's own "
                         "method. The first lesson is The Breakout Method: Key Levels.",
                     show="Next: The Breakout Method"),
                dict(say="It uses simple written rules you can test exactly the way this lesson showed. Like "
                         "everything here, test it on past charts and a demo first. It's not a promise.",
                     show="Written rules you can test yourself"),
                dict(say="Thanks for watching, and see you in the first lesson of the new series.",
                     show="See you next time"),
            ]),
        ]),
}
