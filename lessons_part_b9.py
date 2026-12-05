"""lessons_part_b9.py - B-41, B-42, B-43, B-44, B-45, B-46 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

SMART_MONEY = "Smart Money & Order Flow"

# ---------------------------------------------------------------- shared pattern shapes
# Notes on the engine (patterns.build): a PEAK waypoint is that candle's exact high, a TROUGH its exact low,
# a waypoint on a straight run closes exactly at its y. Peak/trough candles close 0.012-0.045 inside their
# extreme. Every shape below was checked over 300 random seeds in Python before use.

# B-41: a range with equal highs (0.72, 0.72, 0.715) and equal lows (0.40, 0.405, 0.41). Nothing goes beyond.
_EQ_RANGE = [[0, 0.55], [3, 0.72], [7, 0.40], [11, 0.72], [15, 0.405], [19, 0.715], [23, 0.41], [26, 0.56]]
# B-41: swings in an uptrend. Highs 0.45 (4), 0.58 (11), 0.70 (18); lows 0.36 (7), 0.48 (14), 0.60 (21).
_SWINGS = [[0, 0.25], [4, 0.45], [7, 0.36], [11, 0.58], [14, 0.48], [18, 0.70], [21, 0.60], [25, 0.68]]
# B-41 worked example. Example prices: price = 100 + 10 * (y - 0.50).
# Equal highs 0.70 (10) = 102.00 and 0.705 (17) = 102.05; pullback low 0.47 (14) = 99.70; higher low 0.50 (21)
# = 100.00; candle 22 closes 0.55 = 100.50 (always green); stop 0.49 = 99.90; 2R target 0.67 = 101.70.
# After the entry no low reaches 0.49, candle 28 peaks at 0.695 (>= target), and nothing reaches 0.70.
_EQH_WIN = [[0, 0.30], [4, 0.52], [6, 0.44], [10, 0.70], [14, 0.47], [17, 0.705], [21, 0.50], [22, 0.55],
            [28, 0.695], [30, 0.64], [33, 0.68]]
# B-41 failed: same start, a weak bounce to 0.61 (25), then the stop (0.49) is hit by candle 29 at the latest.
_EQH_FAIL = [[0, 0.30], [4, 0.52], [6, 0.44], [10, 0.70], [14, 0.47], [17, 0.705], [21, 0.50], [22, 0.55],
             [25, 0.61], [29, 0.44], [31, 0.48], [34, 0.36]]
_EQH_MARKS = [dict(kind="hline", y=0.70, x0=9, label="EQUAL HIGHS 102", phase=1),
              dict(kind="point", at=10, where="high", phase=1),
              dict(kind="point", at=17, where="high", phase=1),
              dict(kind="text", x=13.5, y=0.78, text="BUY-SIDE LIQUIDITY", color="accent", size=21, phase=1)]

# B-42: a range with equal highs 0.70 (3, 11) and equal lows 0.42 (7) / 0.425 (15). Candle 21 sweeps to 0.74,
# candle 22 closes back below at 0.66 (always red), then a drop to a low of 0.45 at 28 (never back to 0.76, never
# below 0.42). Example prices: price = 50 + 5 * (y - 0.70) -> 0.42 = 48.60, 0.46 = 48.80, 0.66 = 49.80,
# 0.70 = 50.00, 0.74 = 50.20, 0.76 = 50.30.
_SWP = [[0, 0.55], [3, 0.70], [7, 0.42], [11, 0.70], [15, 0.425], [20, 0.64], [21, 0.74], [22, 0.66], [28, 0.45],
        [30, 0.50], [33, 0.44]]
# B-42 failed: same until 22, then price climbs back through 0.76 by candle 27 (a stop run) and keeps going.
_SWP_RUN = [[0, 0.55], [3, 0.70], [7, 0.42], [11, 0.70], [15, 0.425], [20, 0.64], [21, 0.74], [22, 0.66],
            [24, 0.62], [27, 0.82], [29, 0.78], [32, 0.90]]
# B-42: two-sided sweep - candle 20 sweeps the lows (0.38), candle 22 sweeps the highs (0.74), then back inside.
_SWP_TWO = [[0, 0.55], [3, 0.70], [7, 0.42], [11, 0.70], [15, 0.425], [19, 0.60], [20, 0.38], [21, 0.52],
            [22, 0.74], [23, 0.62], [25, 0.55], [28, 0.60]]
_SWP_EQ = [dict(kind="hline", y=0.70, x0=2, label="EQUAL HIGHS", phase=1),
           dict(kind="hline", y=0.42, x0=6, label="EQUAL LOWS", color="muted", phase=1)]

# B-43: a dealing range. Range low 0.30 (3), base candles 5-6 = zone 0.42-0.46 (5 peaks at 0.46, 6 dips to
# 0.42), range high 0.72 (9). Pullback: minor low 0.55 (11) = inducement, minor high 0.63 (13); candles 14-16
# trade below 0.55; trough 0.45 at 17 inside the zone (no revisit of the zone between 8 and 16); candle 18
# closes 0.50 (always green); rally to 0.69 at 24 (>= 0.68 target, never 0.72); no low under 0.41 after 18.
# Example prices: price = 100 + 10 * (y - 0.50) -> 0.30 = 98.00, 0.41 = 99.10, 0.42 = 99.20, 0.45 = 99.50,
# 0.46 = 99.60, 0.50 = 100.00, 0.55 = 100.50, 0.68 = 101.80, 0.72 = 102.20.
_IE = [[0, 0.35], [3, 0.30], [5, 0.46], [6, 0.42], [9, 0.72], [11, 0.55], [13, 0.63], [17, 0.45], [18, 0.50],
       [24, 0.69], [26, 0.64], [28, 0.67]]
# B-43 failed: same until 18, a weak bounce to 0.53 (20), then through the zone; a low <= 0.41 by candle 23.
_IE_FAIL = [[0, 0.35], [3, 0.30], [5, 0.46], [6, 0.42], [9, 0.72], [11, 0.55], [13, 0.63], [17, 0.45], [18, 0.50],
            [20, 0.53], [23, 0.38], [25, 0.42], [28, 0.30]]
_IE_RANGE = [dict(kind="hline", y=0.72, x0=8, label="RANGE HIGH", phase=1),
             dict(kind="hline", y=0.30, x0=2, label="RANGE LOW", phase=1)]
_IE_ZONE = dict(kind="zone", y0=0.42, y1=0.46, x0=4.5, x1=30, color="entry")
_IE_ZTXT = dict(kind="text", x=16, y=0.385, text="ZONE", color="entry", size=21)
# B-43: trendline liquidity. Lows 0.32 (5), 0.37 (10), 0.42 (15) on a line of slope 0.01 per candle (drawn
# 0.012 lower so no candle pokes through it); candle 22 breaks far below the line (low 0.36).
_TL = [[0, 0.22], [3, 0.36], [5, 0.32], [8, 0.46], [10, 0.37], [13, 0.53], [15, 0.42], [18, 0.62], [22, 0.36],
       [24, 0.46], [26, 0.42]]

# B-44: a bullish fair value gap at candles 10-11-12. Candle 10 closes 0.43 (always green, high 0.434-0.465),
# candle 11 is the big green displacement (peak 0.64), candle 12 dips to exactly 0.56 (trough). Gap: candle 10
# high (<= 0.465) up to 0.56. Candles 13-16 stay above 0.56; price returns into the gap (low 0.54 at 19), never
# below 0.42 afterwards, and rallies to 0.86 at 26.
# Example prices: price = 100 + 10 * (y - 0.50) -> 0.38 = 98.80, 0.42 = 99.20, 0.465 = 99.65, 0.54 = 100.40,
# 0.56 = 100.60, 0.72 = 102.20, 0.84 = 103.40.
_FVG = [[0, 0.62], [3, 0.52], [5, 0.57], [9, 0.38], [10, 0.43], [11, 0.64], [12, 0.56], [14, 0.66], [16, 0.72],
        [19, 0.54], [20, 0.60], [26, 0.86], [28, 0.80], [30, 0.84]]
# B-44 failed -> inverse FVG: candle 20 closes at 0.42, below the whole gap; retest from below to 0.50 at 25.
_FVG_FAIL = [[0, 0.62], [3, 0.52], [5, 0.57], [9, 0.38], [10, 0.43], [11, 0.64], [12, 0.56], [14, 0.66],
             [16, 0.72], [19, 0.54], [20, 0.42], [22, 0.34], [25, 0.50], [29, 0.30]]
_FVG_ZONE = dict(kind="zone", y0=0.465, y1=0.56, x0=9.6, x1=31, color="accent")
# B-44 BPR: bearish FVG at 6-7-8 (candle 6 low >= 0.585, candle 8 high exactly 0.50), bullish FVG at 11-12-13
# (candle 11 high <= 0.495, candle 13 low exactly 0.58). Overlap (BPR) = 0.50-0.58 exactly. Retest low 0.56 at 20.
_BPR = [[0, 0.74], [2, 0.78], [5, 0.66], [6, 0.62], [7, 0.40], [8, 0.50], [10, 0.38], [11, 0.46], [12, 0.70],
        [13, 0.58], [15, 0.68], [17, 0.74], [20, 0.56], [21, 0.62], [26, 0.82]]

# B-45: bullish order block. Swing high 0.66 (5); candles 9 and 10 are red (9 closes exactly 0.52, 10 opens at
# 0.52 and dips to exactly 0.44); 11 and 12 are green displacement candles, 12 closes 0.70 above the swing high
# (break of structure); peak 0.76 at 13. Order block (open to low) = 0.44-0.52, untouched by candles 12-16,
# revisited at 18 (low 0.50); no low under 0.42 afterwards; rally to 0.86 at 25.
# Example prices: price = 100 + 10 * (y - 0.50) -> 0.22 = 97.20, 0.24 = 97.40, 0.42 = 99.20, 0.44 = 99.40,
# 0.48 = 99.80, 0.50 = 100.00, 0.52 = 100.20, 0.54 = 100.40, 0.66 = 101.60, 0.72 = 102.20, 0.76 = 102.60.
_OB = [[0, 0.50], [5, 0.66], [8, 0.60], [9, 0.52], [10, 0.44], [11, 0.56], [12, 0.70], [13, 0.76], [16, 0.62],
       [18, 0.50], [19, 0.56], [25, 0.86], [27, 0.80], [29, 0.84]]
# B-45 failed -> breaker: same until 18, candle 21 closes below 0.44 (low 0.38), low 0.34 at 23, rally back
# into the old block to 0.48 at 26 (never 0.54 again), then down to 0.22 at 30.
_OB_BRK = [[0, 0.50], [5, 0.66], [8, 0.60], [9, 0.52], [10, 0.44], [11, 0.56], [12, 0.70], [13, 0.76], [16, 0.62],
           [18, 0.50], [19, 0.55], [21, 0.38], [23, 0.34], [26, 0.48], [30, 0.22]]
_OB_ZONE = dict(kind="zone", y0=0.44, y1=0.52, x0=9.6, x1=31, color="up")

# B-46: bearish mitigation block. High 0.70 (4), swing low exactly 0.50 (8), lower high 0.64 (11) that never
# reaches 0.70. Candle 10 closes exactly 0.58, so the last up candle (11) opens at 0.58 and peaks at exactly 0.64:
# block (open to high) = 0.58-0.64. Candle 12 is red; candle 14 closes 0.44, below the swing low (break). Candles
# 13-18 stay under 0.58; candle 19 rallies into the block (high 0.61); nothing reaches 0.66 afterwards; a low
# of 0.42 or less comes after candle 19 (down to 0.30 at 24).
# Example prices: price = 100 + 10 * (y - 0.50) -> 0.42 = 99.20, 0.50 = 100.00, 0.58 = 100.80, 0.61 = 101.10,
# 0.64 = 101.40, 0.66 = 101.60, 0.70 = 102.00.
_MIT = [[0, 0.40], [4, 0.70], [8, 0.50], [10, 0.58], [11, 0.64], [12, 0.54], [14, 0.44], [16, 0.40], [18, 0.50],
        [19, 0.61], [24, 0.30]]
# B-46 failed: same until 19, then price climbs through 0.66 by candle 23 and keeps going.
_MIT_FAIL = [[0, 0.40], [4, 0.70], [8, 0.50], [10, 0.58], [11, 0.64], [12, 0.54], [14, 0.44], [16, 0.40],
             [18, 0.50], [19, 0.61], [20, 0.57], [23, 0.72], [26, 0.80]]
_MIT_ZONE = dict(kind="zone", y0=0.58, y1=0.64, x0=10.6, x1=26, color="down")
# B-46: bullish rejection block (noise 0.01). Swing low with a lower wick: candle 9 dips to exactly 0.42 and closes
# 0.012-0.045 above it (always red). Candles 11-16 stay above 0.43; candle 17 returns into the wick area (low
# exactly 0.43); candle 18 closes 0.50 (always green); no low under 0.41 afterwards; rally to 0.74 at 24.
# Example prices: price = 50 + 5 * (y - 0.50) -> 0.41 = 49.55, 0.42 = 49.60, 0.43 = 49.65, 0.50 = 50.00,
# 0.68 = 50.90.
_REJ = [[0, 0.75], [3, 0.66], [5, 0.70], [9, 0.42], [10, 0.50], [13, 0.62], [17, 0.43], [18, 0.50], [24, 0.74],
        [26, 0.70], [28, 0.72]]
_REJ_ZONE = dict(kind="zone", y0=0.42, y1=0.445, x0=8.6, x1=29, color="up")

LESSONS = {
    # ------------------------------------------------------------------ B-41  (topics 332-335)
    "b41_buy_sell_side_liquidity": dict(
        code="B-41", track="B", topics=[332, 333, 334, 335], playlist=SMART_MONEY,
        title="Buy-Side and Sell-Side Liquidity, Equal Highs and Lows",
        titles=["Buy-Side and Sell-Side Liquidity Explained for Beginners (Equal Highs and Lows)",
                "How to Mark Equal Highs and Equal Lows Objectively: Liquidity Pools on a Chart",
                "Smart Money Concepts Lesson 1: Where Liquidity Sits, Honestly Explained"],
        thumb=("BUY-SIDE &", "SELL-SIDE", "LIQUIDITY"), thumb_tag="SMART MONEY 1",
        thumb_setup="sweep", panel_tag="SMART MONEY\nlesson 1",
        level="Smart Money & Order Flow - lesson 1", seo_setup="sweep",
        extra_tags=["buy side liquidity", "sell side liquidity", "equal highs and lows", "liquidity pools",
                    "smart money concepts for beginners", "liquidity in trading", "stop losses above highs",
                    "relative equal highs", "price action for beginners"],
        hashtags=["#smartmoneyconcepts", "#liquidity", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 1 of the Smart Money & Order Flow playlist. Learn what buy-side and sell-side liquidity "
                 "mean, why orders gather above highs and below lows, and how to mark equal highs and equal lows "
                 "with a simple, objective tolerance rule. Includes a worked example with entry, stop and a target "
                 "below the liquidity, a trade that fails, honest limits of smart money ideas, a checklist and a "
                 "quiz."),
        objectives=["What smart money concepts are, and what they are not",
                    "Buy-side and sell-side liquidity, side by side",
                    "How to mark equal highs and lows objectively",
                    "Which liquidity pools tend to matter more",
                    "A worked example with numbers, and a failed one",
                    "Honest limits, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="WHERE DO THE ORDERS WAIT?", noise=0.015,
                 path=_EQ_RANGE,
                 marks=[dict(kind="hline", y=0.72, x0=2, label="EQUAL HIGHS", phase=2),
                        dict(kind="hline", y=0.40, x0=6, label="EQUAL LOWS", phase=3),
                        dict(kind="text", x=13, y=0.79, text="BUY-SIDE LIQUIDITY ABOVE", color="accent", size=21,
                             phase=3),
                        dict(kind="text", x=13, y=0.33, text="SELL-SIDE LIQUIDITY BELOW", color="accent", size=21,
                             phase=3)],
                 segs=[
                     dict(upto=12, phase=1,
                          say="Welcome to Smart Money and Order Flow, a new section of the ShinobiMaster Trading "
                              "Academy. Look at this illustrative chart. Price stops at the same high, twice."),
                     dict(upto=20, phase=2,
                          say="Highs at almost the same price are called equal highs. Many traders treat them as a "
                              "ceiling, and that's exactly why orders pile up just above them."),
                     dict(upto=27, phase=3,
                          say="The same happens below equal lows. Traders call these waiting orders liquidity. "
                              "Buy-side liquidity sits above highs, and sell-side liquidity sits below lows."),
                     dict(upto=27, phase=3,
                          say="One honest note before we start. Smart money concepts are a popular way to describe "
                              "price. They are not proof of what big institutions are doing. Nobody outside those "
                              "firms can see their orders."),
                     dict(upto=27, phase=3,
                          say="So treat these ideas as labels for what you see. Today: where liquidity tends to sit, "
                              "and how to mark it objectively."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what smart money concepts are, and just as important, what they are not.",
                     show="Smart money concepts: what they are, and aren't"),
                dict(say="Then buy-side and sell-side liquidity, side by side.",
                     show="Buy-side vs sell-side liquidity"),
                dict(say="Next, how to mark equal highs and equal lows with a simple rule, so two traders would "
                         "mark the same levels.", show="Marking equal highs and lows objectively"),
                dict(say="Then which pools of liquidity tend to matter more, and a worked example with numbers.",
                     show="Stronger pools, and a worked example"),
                dict(say="And finally, a trade that fails, the honest limits, a checklist and a quiz.",
                     show="A failure, the limits, a checklist, a quiz"),
            ]),
            dict(id="smc", chapter="A word on smart money", kind="cards", heading="A word on smart money", segs=[
                dict(say="Let's start with the name itself.", show=None),
                dict(say="Smart money usually means large, professional traders: funds, banks and big trading "
                         "firms. Smart money concepts are a set of chart ideas about how their orders might show "
                         "up in price.", show="SMART MONEY: large, professional traders"),
                dict(say="Here's the honest part. A chart shows prices and volume. It does not show who placed "
                         "the orders, or why. Any story about institutions is a guess.",
                     show="A chart doesn't show WHO traded"),
                dict(say="Many of these ideas overlap with things you may already know, like support and "
                         "resistance, stop placement and breakouts. Some are simply new names for old ideas.",
                     show="Often new names for older ideas"),
                dict(say="So we'll use them the way a careful trader would: as rules you can mark, test on past "
                         "charts, and throw away if they don't help your results.",
                     show="Mark it, test it, keep it only if it helps"),
            ]),
            dict(id="liquidity", chapter="Where orders wait", kind="cards", heading="Where orders wait", segs=[
                dict(say="Now, what is liquidity in this context?", show=None),
                dict(say="Liquidity here means orders waiting at a price. A large trader needs plenty of them, "
                         "because a big order can only be filled if someone takes the other side.",
                     show="LIQUIDITY: orders waiting to be filled"),
                dict(say="Above an obvious high, there are usually buy orders. Short sellers have their stop "
                         "losses there, and a stop on a short position is an order to buy.",
                     show="Above highs: shorts' stops are BUY orders"),
                dict(say="Breakout traders add more. Many place buy stop orders just above the high, so they get "
                         "in if price breaks out.", show="Plus breakout traders' buy stops"),
                dict(say="Below an obvious low, it's the mirror. Buyers have their stop losses there, which are "
                         "sell orders, and breakdown traders add sell stops of their own.",
                     show="Below lows: longs' stops are SELL orders"),
                dict(say="That's why traders call the area above highs buy-side liquidity, and the area below "
                         "lows sell-side liquidity. The name tells you which kind of order is waiting.",
                     show="The name = the type of order waiting"),
            ]),
            dict(id="sides", chapter="Buy-side vs sell-side", kind="compare", heading="Buy-side vs sell-side",
                 cols=["", "Buy-side liquidity", "Sell-side liquidity"],
                 rows=[["Where", "Above highs", "Below lows"],
                       ["Orders waiting", "Buy stops, breakout buys", "Sell stops, breakdown sells"],
                       ["Whose stops", "Short sellers' stops", "Buyers' stops"],
                       ["Short form", "BSL", "SSL"],
                       ["Who may want them", "Big sellers need buyers", "Big buyers need sellers"],
                       ["Once taken", "That pool is used up", "That pool is used up"]],
                 segs=[
                     dict(rows=0, say="Here are the two sides of liquidity, side by side."),
                     dict(rows=1, say="Where. Buy-side liquidity sits above highs. Sell-side liquidity sits below "
                                      "lows."),
                     dict(rows=2, say="What's waiting. Above highs, buy stops and breakout buy orders. Below lows, "
                                      "sell stops and breakdown sell orders."),
                     dict(rows=3, say="Whose stops. Above highs, mostly the stops of short sellers. Below lows, "
                                      "mostly the stops of buyers."),
                     dict(rows=4, say="You'll often see the short forms B S L and S S L written on charts."),
                     dict(rows=5, say="The theory says a large seller may want buy-side liquidity, because those "
                                      "buy orders can absorb a big sell order. And a large buyer may want the "
                                      "sell orders below lows. It's a theory, not something you can check."),
                     dict(rows=6, say="And once price trades through a pool, those orders are filled. That pool is "
                                      "used up, and traders look for the next one."),
                 ]),
            dict(id="swings", chapter="Liquidity on a chart", kind="pattern", noise=0.015, path=_SWINGS,
                 panel=["Swing highs: BSL", "Swing lows: SSL", "Each high is taken", "Next pool"],
                 marks=[dict(kind="point", at=4, where="high", label="BSL", phase=1),
                        dict(kind="point", at=11, where="high", label="BSL", phase=1),
                        dict(kind="point", at=18, where="high", label="BSL", phase=1),
                        dict(kind="point", at=7, where="low", label="SSL", phase=2),
                        dict(kind="point", at=14, where="low", label="SSL", phase=2),
                        dict(kind="point", at=21, where="low", label="SSL", phase=2),
                        dict(kind="hline", y=0.45, x0=4, x1=11, color="muted", dashed=True, phase=3),
                        dict(kind="hline", y=0.58, x0=11, x1=18, color="muted", dashed=True, phase=3),
                        dict(kind="hline", y=0.70, x0=18, label="NEXT BSL", dashed=True, phase=4)],
                 segs=[
                     dict(upto=19, phase=1, step=0,
                          say="Here's an illustrative uptrend. Every swing high is a place where buy-side "
                              "liquidity can gather, so we mark each one B S L."),
                     dict(upto=22, phase=2, step=1,
                          say="Every swing low is a place where sell-side liquidity can gather. Buyers in this "
                              "trend often put their stops just under these lows, so we mark them S S L."),
                     dict(upto=22, phase=3, step=2,
                          say="Notice what an uptrend does. Each new high trades through the old high, and runs "
                              "the buy stops sitting above it. A trend is a series of pools being taken."),
                     dict(upto=26, phase=4, step=3,
                          say="So the most recent high is the next obvious pool above, and the most recent low is "
                              "the pool buyers are protecting. Those two levels are where traders focus."),
                 ]),
            dict(id="equal", chapter="Equal highs and lows", kind="cards", heading="Equal highs and lows", segs=[
                dict(say="Some pools are bigger than others, and equal highs and lows are the classic example.",
                     show=None),
                dict(say="Equal highs are two or more swing highs at almost the same price. Equal lows are two "
                         "or more swing lows at almost the same price.",
                     show="EQUAL HIGHS / LOWS: 2+ swings at about one price"),
                dict(say="They rarely match to the cent. That's why you'll also hear relative equal highs, "
                         "meaning close enough to look like one level.", show="'Relative equal' = close enough"),
                dict(say="Why do they attract orders? Because they look like a strong ceiling or floor. More "
                         "traders sell under the highs, and more traders put their stops just above them.",
                     show="They look strong, so stops cluster there"),
                dict(say="Every extra touch adds more orders on the far side. That's fuel waiting beyond the "
                         "level, not a forecast that it will break.",
                     show="More touches = more fuel, not a forecast"),
            ]),
            dict(id="mark", chapter="Marking it objectively", kind="flow", heading="Marking it objectively",
                 nodes=[("Swings", "Clear highs, lows"), ("Tolerance", "Set it first"), ("Touches", "Two or more"),
                        ("Untaken", "Not traded through"), ("Label", "EQH or EQL")],
                 segs=[
                     dict(upto=0, say="Objective means two traders would mark the same levels. Here's a simple "
                                      "routine. First, find clear swing points."),
                     dict(upto=0, say="One common rule: a swing high is a candle whose high is above the highs of "
                                      "the two candles on each side. A swing low is the mirror."),
                     dict(upto=1, say="Second, decide your tolerance before you look. That's how close two swings "
                                      "must be to count as equal."),
                     dict(upto=2, say="Third, count the touches. Two swings within the tolerance make equal highs or "
                                      "lows. Three make a more obvious level."),
                     dict(upto=3, say="Fourth, check it's still untaken. If price has already traded through it, "
                                      "those orders are filled, and the level is history."),
                     dict(upto=4, say="Fifth, label it, E Q H for equal highs or E Q L for equal lows, and write the "
                                      "price down before the session starts."),
                     dict(upto=4, note="Same rules every time, written down.",
                          say="The exact rule matters less than using the same rule every time. That's what lets "
                              "you test it honestly later."),
                 ]),
            dict(id="tolerance", chapter="How equal is equal?", kind="cards", fixed=True,
                 heading="How equal is equal?", segs=[
                     dict(say="Let's make the tolerance concrete, with example numbers only.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Say the candles on your chart are usually about 1 dollar from high to low. A simple "
                              "tolerance is a tenth of that, so 10 cents.",
                          show="Typical candle about $1. Tolerance: 10 cents"),
                     dict(say="Two highs at 102.00 and 102.05 are 5 cents apart. That's inside 10 cents, so they "
                              "count as equal highs.", show="102.00 and 102.05: 5 cents apart = EQUAL"),
                     dict(say="Two highs at 102.00 and 102.40 are 40 cents apart. That's outside the tolerance. "
                              "They're two separate highs, not one level.",
                          show="102.00 and 102.40: 40 cents apart = NOT equal"),
                     dict(say="On a quiet chart where candles are only 20 cents tall, the same tenth gives a "
                              "2 cent tolerance. The rule grows and shrinks with the chart.",
                          show="Quiet chart: 20 cent candles, 2 cent tolerance"),
                     dict(say="Some traders use the average true range for this, which is the average size of "
                              "recent candles. Either way, pick it in advance and keep it.",
                          show="Pick the tolerance in advance, keep it"),
                 ]),
            dict(id="strength", chapter="Stronger vs weaker pools", kind="compare",
                 heading="Stronger vs weaker pools", cols=["", "Often stronger", "Often weaker"],
                 rows=[["Timeframe", "Daily or 4-hour swings", "Tiny 1-minute swings"],
                       ["Touches", "Three clean touches", "One swing"],
                       ["Visibility", "Obvious to everyone", "Found only by squinting"],
                       ["Session levels", "Yesterday's high or low", "A random midday wiggle"],
                       ["Status", "Untaken", "Already traded through"]],
                 segs=[
                     dict(rows=0, say="Not every pool is equal. Here's how traders tend to rank them. These are "
                                      "tendencies, not rules."),
                     dict(rows=1, say="Timeframe. Highs and lows on the daily or four-hour chart are seen by far "
                                      "more traders than a tiny swing on a one-minute chart."),
                     dict(rows=2, say="Touches. Three clean touches usually gather more stops than a single swing."),
                     dict(rows=3, say="Visibility. If you have to squint to find the level, few others will have "
                                      "stops there."),
                     dict(rows=4, say="Session levels. Yesterday's high and low, the session high and low, and the "
                                      "opening range edges are watched by many traders."),
                     dict(rows=5, say="And status. An untaken level still has its orders. A level price already "
                                      "traded through has been used up."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015, path=_EQH_WIN,
                 panel=["Equal highs 102", "Higher low 100", "Buy 100.50", "Stop 99.90", "Target 101.70 (2R)"],
                 marks=_EQH_MARKS + [
                     dict(kind="point", at=21, where="low", label="100.00", phase=2),
                     dict(kind="hline", y=0.55, x0=22, label="BUY 100.50", color="entry", phase=3),
                     dict(kind="hline", y=0.49, x0=22, label="STOP 99.90", color="stop", phase=4),
                     dict(kind="hline", y=0.67, x0=22, label="TARGET 101.70", color="target", dashed=True,
                          phase=5)],
                 segs=[
                     dict(upto=19, phase=1, step=0,
                          say="Now a worked example with made-up teaching numbers, not a real trade. Price makes "
                              "two highs, at 102.00 and 102.05. Inside our 10 cent tolerance, so these are equal "
                              "highs, with buy-side liquidity above."),
                     dict(upto=22, phase=2, step=1,
                          say="Price pulls back and holds at 100.00, above the last low at 99.70. That's a higher "
                              "low, so the uptrend is still in place."),
                     dict(upto=23, phase=3, step=2,
                          say="The next candle closes higher, at 100.50. The trader buys there, using a pullback "
                              "entry like the ones in the pullback lessons. The new part is the target."),
                     dict(upto=23, phase=4, step=3,
                          say="The stop goes 10 cents below the higher low, at 99.90. The risk is 100.50 minus "
                              "99.90, which is 60 cents per share. With 100 shares, that's 60 dollars at risk."),
                     dict(upto=23, phase=5, step=4,
                          say="The target is 2 R: two times 60 cents is 1.20, so 101.70. That sits below the equal "
                              "highs at 102, so the trade doesn't need price to reach the liquidity itself."),
                     dict(upto=34, phase=5, step=4,
                          say="In this example price rallies to 101.70, a gain of 120 dollars before costs. Notice it "
                              "never quite reached 102. Targets just before a pool are often easier to fill."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.015, path=_EQH_FAIL,
                 marks=_EQH_MARKS + [
                     dict(kind="hline", y=0.55, x0=22, x1=33, label="BUY", color="entry", phase=2),
                     dict(kind="hline", y=0.49, x0=22, x1=33, label="STOP", color="stop", phase=2),
                     dict(kind="arrow", at=29, where="low", text="STOPPED", dx=-5, dy=0.10, color="stop",
                          phase=3)],
                 segs=[
                     dict(upto=21, phase=1, label="SAME START",
                          say="Now an honest example of the same idea failing. Illustrative only. Equal highs above, "
                              "and a pullback that looks like a higher low."),
                     dict(upto=23, phase=2, label="BUY, STOP BELOW",
                          say="The trader buys on the same kind of candle, with the stop just below the low, aiming "
                              "for the liquidity above."),
                     dict(upto=30, phase=3, label="NO LIQUIDITY RUN",
                          say="But the bounce is weak. Price never gets near the equal highs. It drops back through "
                              "the low and hits the stop."),
                     dict(upto=35, phase=3, label="1R LOSS",
                          say="Liquidity above a high is not a promise that price will go there. The loss was the "
                              "planned 1 R, and the stop did its job."),
                 ]),
            dict(id="own_stop", chapter="Your own stop", kind="cards", heading="Your own stop", segs=[
                dict(say="There's a second use for all this: deciding where your own stop goes.", show=None),
                dict(say="If your stop sits exactly where everyone else's does, a quick poke through the level "
                         "can take you out, even if your idea was right.",
                     show="The most obvious spot gets hit most"),
                dict(say="Some traders add a buffer beyond the pool, and trade a smaller size so the risk stays "
                         "the same.", show="A buffer beyond, with a smaller size"),
                dict(say="Others place the stop where the idea is clearly wrong, not where it merely looks "
                         "neat. That might be beyond a bigger swing.", show="Stop where the idea is wrong"),
                dict(say="Whatever you choose, the size comes from the stop distance and your risk per trade, "
                         "never the other way round.", show="Size from the stop, not the other way"),
            ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="Honest limits", segs=[
                dict(say="Before the checklist, let's be clear about the limits.", show=None),
                dict(say="Nobody can see the stop orders. We infer that they're there because of where traders "
                         "usually put them. That's a reasonable guess, not a fact.",
                     show="Stops are inferred, not seen"),
                dict(say="Liquidity tells you where price might be drawn, not when, and not whether. Price can "
                         "ignore a pool for weeks.", show="Where, maybe. Not when, not whether."),
                dict(say="Levels get taken and price keeps going. A pool being hit can be the start of a strong "
                         "move, not a turning point. We'll go deeper on that soon.",
                     show="Taken levels can keep going"),
                dict(say="And it's easy to mark pools after the fact. A level only counts if you marked it before "
                         "price got there.", show="Marked before, or it doesn't count"),
                dict(say="Nothing here works every time. Test your rules on past charts, then in a demo account, "
                         "before any real money. This is education, not financial advice.",
                     show="Test first. Not financial advice."),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A liquidity checklist",
                 nodes=[("Swings", "Marked by rule"), ("Equal?", "Within tolerance"), ("Untaken?", "Still there"),
                        ("Strength?", "Timeframe, touches"), ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a short checklist. First, are your swing highs and lows marked by a "
                                      "rule, not by feel?"),
                     dict(upto=1, say="Second, are the equal highs or lows really within your tolerance?"),
                     dict(upto=2, say="Third, is the pool still untaken, with no trading through it yet?"),
                     dict(upto=3, say="Fourth, how strong is it? Think about the timeframe, the number of touches, "
                                      "and whether it's a session level."),
                     dict(upto=4, say="And fifth, is the trade plan complete? An entry from a tested setup, a stop "
                                      "where the idea is wrong, a size that fits, and a target."),
                     dict(upto=4, note="Liquidity is a map, not a signal.",
                          say="Practise on past charts: mark the pools first, then scroll forward and note which ones "
                              "were reached, which were ignored, and which broke and kept going."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Where does buy-side liquidity sit on this chart?",
                          options=["Just above the equal highs", "Just below the equal lows",
                                   "In the middle of the range"], answer=0,
                          pattern=dict(path=_EQ_RANGE, noise=0.015, upto=27, phase=1, reveal_upto=27,
                                       reveal_phase=2,
                                       marks=[dict(kind="hline", y=0.72, x0=2, label="EQUAL HIGHS", phase=1),
                                              dict(kind="hline", y=0.40, x0=6, label="EQUAL LOWS", phase=1),
                                              dict(kind="text", x=13, y=0.79, text="BUY-SIDE LIQUIDITY",
                                                   color="accent", size=21, phase=2)])),
                     dict(text="Tolerance 10 cents. Are highs at 102.00 and 102.40 equal highs?",
                          options=["Yes", "No, they are 40 cents apart", "Only on a daily chart"], answer=1,
                          tag="EXAMPLE NUMBERS"),
                     dict(text="Buy 100.50, stop 99.90. What is a 2R target?",
                          options=["101.10", "101.70", "102.30"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Where does buy-side liquidity sit on this chart? A, just "
                             "above the equal highs. B, just below the equal lows. Or C, in the middle of the range.",
                          "The answer is A, just above the equal highs.",
                          "Short sellers' stops and breakout buy orders gather above the highs. Below the lows is "
                          "sell-side liquidity.") +
                       _q(1, "Question two. These are example numbers. Your tolerance is 10 cents. Are highs at "
                             "102.00 and 102.40 equal highs? A, yes. B, no, they are 40 cents apart. Or C, only on a "
                             "daily chart.",
                          "The answer is B.",
                          "40 cents is outside the 10 cent tolerance, so they're two separate highs. The timeframe "
                          "doesn't change your rule.") +
                       _q(2, "Question three. You buy at 100.50, with a stop at 99.90. What is a 2 R target? A, "
                             "101.10. B, 101.70. Or C, 102.30.",
                          "The answer is B, 101.70.",
                          "The risk is 60 cents. Two times 60 cents is 1.20, and 100.50 plus 1.20 is 101.70.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Smart money concepts are a popular way to describe price, not proof of what "
                         "institutions are doing.", show="A way to describe price, not proof"),
                dict(say="Buy-side liquidity sits above highs. Sell-side liquidity sits below lows.",
                     show="BSL above highs, SSL below lows"),
                dict(say="Equal highs and lows are swings within a tolerance you pick in advance.",
                     show="Equal = within your written tolerance"),
                dict(say="Untaken, obvious, higher timeframe pools tend to matter more.",
                     show="Untaken, obvious, bigger timeframe"),
                dict(say="Liquidity is a map, not a promise. Price can ignore it, or take it and keep going. "
                         "Keep losses planned and small.", show="A map, not a promise"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll see what happens when price reaches these pools: Liquidity "
                         "Sweeps and Stop Runs.", show="Next: Liquidity Sweeps and Stop Runs"),
                dict(say="It's in the Smart Money and Order Flow playlist. Practise by marking ten equal highs or "
                         "lows on past charts before you look at what came next.",
                     show="Practice: mark 10 equal highs or lows"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-42  (topics 336, 337)
    "b42_liquidity_sweeps_stop_runs": dict(
        code="B-42", track="B", topics=[336, 337], playlist=SMART_MONEY,
        title="Liquidity Sweeps and Stop Runs",
        titles=["Liquidity Sweeps vs Stop Runs Explained: How to Tell Them Apart (Beginner Lesson)",
                "How to Measure a Liquidity Sweep Objectively: Depth, Time and the Close",
                "Stop Run or Sweep? A Short Trade Example with Entry, Stop and Target"],
        thumb=("SWEEP", "OR STOP", "RUN?"), thumb_tag="SMART MONEY 2",
        thumb_setup="sweep", panel_tag="SMART MONEY\nlesson 2",
        level="Smart Money & Order Flow - lesson 2", seo_setup="sweep",
        extra_tags=["liquidity sweep", "stop run", "stop hunt", "liquidity grab", "sweep vs breakout",
                    "smart money concepts for beginners", "equal highs sweep", "price action for beginners"],
        hashtags=["#liquiditysweep", "#stoprun", "#smartmoneyconcepts", "#tradingforbeginners"],
        summary=("Lesson 2 of the Smart Money & Order Flow playlist. Learn the difference between a liquidity "
                 "sweep, where price takes the orders beyond a level and comes back, and a stop run, where the "
                 "triggered stops fuel a move that keeps going. See how to measure a sweep objectively by depth, "
                 "time and close, a short trade example with entry, stop and target, a sweep that turns into a "
                 "stop run, two-sided sweeps, timeframes, honest limits, a checklist and a quiz."),
        objectives=["What a liquidity sweep and a stop run are",
                    "Three ways price can behave beyond a level",
                    "Measuring a sweep: depth, time and the close",
                    "A short trade example with example numbers",
                    "When a sweep becomes a stop run, and two-sided sweeps",
                    "Timeframes, honest limits, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="THROUGH THE LEVEL. NOW WHAT?", noise=0.015,
                 path=_SWP,
                 marks=_SWP_EQ + [
                     dict(kind="arrow", at=21, where="high", text="STOPS HIT", dx=-6, dy=-0.07, color="accent",
                          phase=2),
                     dict(kind="arrow", at=22, where="high", text="BACK BELOW", dx=6, dy=0.03, color="down",
                          phase=3)],
                 segs=[
                     dict(upto=20, phase=1,
                          say="Here's an illustrative chart with equal highs. In the last lesson you'd have marked "
                              "the buy-side liquidity sitting above them."),
                     dict(upto=22, phase=2,
                          say="Now price pushes above. The buy stops are hit, and breakout buyers jump in. This is "
                              "the moment every trader has to answer one question."),
                     dict(upto=23, phase=3,
                          say="Was that a sweep, a quick grab of the orders before price turns? Or a stop run, where "
                              "those orders become fuel for a bigger move?"),
                     dict(upto=34, phase=3,
                          say="In this lesson you'll learn to tell them apart with rules, not feelings: how far, how "
                              "long, and where the candle closes. And as always, honestly, including when it "
                              "fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, clear definitions of a sweep and a stop run.", show="Sweep vs stop run: definitions"),
                dict(say="Then the three ways price tends to behave once it gets beyond a level.",
                     show="Three ways it plays out"),
                dict(say="Next, how to measure a sweep objectively, and a short trade example with numbers.",
                     show="Measuring it, and a short example"),
                dict(say="Then a sweep that turns into a stop run, and sweeps on both sides of a range.",
                     show="When it fails, and two-sided sweeps"),
                dict(say="And finally, timeframes, honest limits, a checklist and a quiz.",
                     show="Timeframes, limits, checklist, quiz"),
            ]),
            dict(id="define", chapter="Two words, two outcomes", kind="cards", heading="Two words, two outcomes",
                 segs=[
                     dict(say="These two words get mixed up a lot online, so let's define them for this course.",
                          show=None),
                     dict(say="A liquidity sweep is a move beyond an obvious high or low that fills the orders "
                              "waiting there, and then returns back inside the level quickly.",
                          show="SWEEP: beyond the level, then back inside"),
                     dict(say="A stop run is a move through a level that triggers the stops, and keeps going. The "
                              "stop orders become fuel for the move instead of the end of it.",
                          show="STOP RUN: through the level, and keeps going"),
                     dict(say="Both start in exactly the same way. Price trades beyond the level. The difference "
                              "only shows up in the candles that come after.",
                          show="Same start. Different ending."),
                     dict(say="You'll also hear stop hunt or liquidity grab. They usually describe the sweep. They "
                              "suggest someone did it on purpose, which no chart can prove.",
                          show="'Stop hunt' suggests intent. Charts can't show it."),
                 ]),
            dict(id="three", chapter="Three ways it plays out", kind="compare",
                 heading="Three ways it plays out", cols=["", "What you see", "What it suggests"],
                 rows=[["Wick sweep", "Wick beyond, body closes inside", "Orders taken, little follow-through"],
                       ["Close and reclaim", "Closes beyond, next closes inside", "A failed break, a slower sweep"],
                       ["Stop run", "Closes beyond and keeps going", "The stops fuelled a real move"]],
                 segs=[
                     dict(rows=0, say="Once price gets beyond a level, it usually does one of three things."),
                     dict(rows=1, say="One, a wick sweep. The candle's wick pokes beyond the level, but its body "
                                      "closes back inside. The orders were taken in a single candle."),
                     dict(rows=2, say="Two, close and reclaim. A candle closes beyond the level, so it looks like a "
                                      "breakout. Then the next candle or two close back inside. It's a slower sweep."),
                     dict(rows=3, say="Three, a stop run. A candle closes beyond the level, and the next candles keep "
                                      "going. The triggered stops pushed price further, and the level breaks for "
                                      "real."),
                     dict(rows=3, say="The first two are reversal ideas. The third is a continuation idea. That's "
                                      "why waiting for the close matters so much."),
                 ]),
            dict(id="chart", chapter="A sweep, step by step", kind="pattern", noise=0.015, path=_SWP,
                 panel=["Equal highs", "Price goes above", "Close back below", "Moves away", "Toward the lows"],
                 marks=_SWP_EQ + [
                     dict(kind="arrow", at=21, where="high", text="SWEEP", dx=-4, dy=0.10, color="accent", phase=2),
                     dict(kind="arrow", at=22, where="high", text="RECLAIM", dx=6, dy=0.03, color="down",
                          phase=3),
                     dict(kind="text", x=13, y=0.36, text="SELL-SIDE LIQUIDITY", color="muted", size=20,
                          phase=5)],
                 segs=[
                     dict(upto=20, phase=1, step=0,
                          say="Here's a sweep of the highs, step by step. Illustrative only. Two highs at the same "
                              "price, so buy-side liquidity is waiting above."),
                     dict(upto=22, phase=2, step=1,
                          say="A candle pushes above the equal highs. Short sellers' stops are triggered, and "
                              "breakout buyers jump in. On its own, this tells you nothing yet."),
                     dict(upto=23, phase=3, step=2,
                          say="The next candle closes back below the level. That's the reclaim. The buyers above "
                              "the high are now trapped in a losing trade."),
                     dict(upto=26, phase=4, step=3,
                          say="Then price moves away from the level, quickly. That follow-through is what you want "
                              "to see after a sweep."),
                     dict(upto=29, phase=5, step=4,
                          say="Many traders then look at the other side of the range. The equal lows below hold "
                              "sell-side liquidity, a natural area for a target."),
                 ]),
            dict(id="measure", chapter="Measuring a sweep", kind="flow", heading="Measuring a sweep",
                 nodes=[("Level", "Marked before"), ("Depth", "How far beyond"), ("Time", "Candles beyond"),
                        ("Close", "Back inside?"), ("Follow", "Moves away?")],
                 segs=[
                     dict(upto=0, say="To call it a sweep objectively, measure five things. First, the level must be "
                                      "marked before price got there."),
                     dict(upto=1, say="Second, depth: how far beyond the level did price go? A small poke is "
                                      "typical of a sweep. A huge move beyond looks more like a run."),
                     dict(upto=2, say="Third, time: how many candles stayed beyond? One or two fits a sweep. Many "
                                      "candles beyond the level fit a breakout."),
                     dict(upto=3, say="Fourth, the close. A candle must close back inside the level. Without that "
                                      "close, you don't have a sweep, only a level that's being broken."),
                     dict(upto=4, say="Fifth, follow-through. After the close back inside, price should move away "
                                      "from the level, not sit on it."),
                     dict(upto=4, note="Write your limits for depth and time.",
                          say="Write your own limits for depth and time before you test. Then every chart gets "
                              "judged by the same rules."),
                 ]),
            dict(id="numbers", chapter="Depth and time in numbers", kind="cards", fixed=True,
                 heading="Depth and time, in numbers", segs=[
                     dict(say="Here's one way to write those limits, with example numbers only.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Say a typical candle on your chart is 40 cents from high to low. One simple rule: a "
                              "sweep goes no more than half a typical candle beyond the level, so 20 cents.",
                          show="Typical candle 40 cents. Max depth: 20 cents"),
                     dict(say="And it closes back inside within two candles.",
                          show="Back inside within 2 candles"),
                     dict(say="Equal highs at 50.00, a high of 50.20, and a close back at 49.80 on the next candle. "
                              "20 cents deep, one candle beyond. That fits the rule.",
                          show="50.00 level, high 50.20, close 49.80: a sweep"),
                     dict(say="Equal highs at 50.00, and price closes at 50.90, then 51.20. 90 cents beyond, and "
                              "still going. By your rule, that's a stop run, not a sweep.",
                          show="Closes 50.90, then 51.20: a stop run"),
                     dict(say="These limits are a starting point to test, not magic numbers. Adjust them only "
                              "after testing, and never in the middle of a trade.",
                          show="Test the limits. Don't change them mid-trade."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015, path=_SWP,
                 panel=["Equal highs 50", "Sweep to 50.20", "Sell 49.80", "Stop 50.30", "Target 48.80 (2R)"],
                 marks=[dict(kind="hline", y=0.70, x0=2, label="EQUAL HIGHS 50.00", phase=1),
                        dict(kind="hline", y=0.42, x0=6, label="EQUAL LOWS 48.60", color="muted", phase=1),
                        dict(kind="point", at=21, where="high", label="50.20", phase=2),
                        dict(kind="hline", y=0.66, x0=22, label="SELL 49.80", color="entry", phase=3),
                        dict(kind="hline", y=0.76, x0=22, label="STOP 50.30", color="stop", phase=4),
                        dict(kind="hline", y=0.46, x0=22, label="TARGET 48.80", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=20, phase=1, step=0,
                          say="Now a short trade, with made-up teaching numbers, not a real trade. Equal highs at "
                              "50.00, and equal lows at 48.60."),
                     dict(upto=22, phase=2, step=1,
                          say="A candle trades above the highs, to 50.20. That's 20 cents deep, inside our limit."),
                     dict(upto=23, phase=3, step=2,
                          say="The next candle closes back below the level, at 49.80. That's the reclaim, and the "
                              "trader sells short there, at 49.80."),
                     dict(upto=23, phase=4, step=3,
                          say="The stop goes 10 cents above the sweep high, at 50.30. The risk is 50.30 minus 49.80, "
                              "which is 50 cents per share. Risking 100 dollars, that's 200 shares."),
                     dict(upto=23, phase=5, step=4,
                          say="The 2 R target is two times 50 cents below the entry, so 48.80. That's just above the "
                              "equal lows at 48.60, the sell-side liquidity on the other side of the range."),
                     dict(upto=34, phase=5, step=4,
                          say="In this example price fell to 48.80, a gain of 1 dollar per share, or 200 dollars "
                              "before costs. If it had gone back to 50.30, the loss would have been about 100 "
                              "dollars, plus costs."),
                 ]),
            dict(id="run", chapter="When it's a stop run", kind="pattern", noise=0.015, path=_SWP_RUN,
                 marks=_SWP_EQ + [
                     dict(kind="hline", y=0.66, x0=22, x1=33, label="SELL", color="entry", phase=2),
                     dict(kind="hline", y=0.76, x0=22, x1=33, label="STOP", color="stop", phase=2),
                     dict(kind="arrow", at=27, where="high", text="STOP RUN", dx=-5, dy=0.08, color="stop",
                          phase=3)],
                 segs=[
                     dict(upto=22, phase=1, label="A SWEEP?",
                          say="Now an honest example of the same setup failing. Illustrative only. Price trades above "
                              "the equal highs, just like before."),
                     dict(upto=23, phase=2, label="RECLAIM, SELL",
                          say="A candle closes back below, and the trader sells short, with the stop above the sweep "
                              "high."),
                     dict(upto=28, phase=3, label="BACK ABOVE",
                          say="But sellers can't push price away from the level. Within a few candles, buyers drive "
                              "it back above the sweep high. The stop is hit."),
                     dict(upto=33, phase=3, label="A STOP RUN",
                          say="This time the stops above the highs fuelled a real move up. The planned loss was 1 R. "
                              "Shorting again and again on the way up is how a small loss becomes a big one."),
                 ]),
            dict(id="clues", chapter="Sweep vs stop run clues", kind="compare", heading="Sweep vs stop run clues",
                 cols=["", "Leans sweep", "Leans stop run"],
                 rows=[["The close", "Back inside fast", "Holds beyond the level"],
                       ["Depth", "A small poke", "Far beyond, big candles"],
                       ["After the close", "Moves away quickly", "Stalls near the level"],
                       ["Bigger trend", "Against the break", "With the break"],
                       ["Room", "Room back into the range", "Open space beyond"]],
                 segs=[
                     dict(rows=0, say="So what tends to separate the two? Here are some clues. Clues, not proof."),
                     dict(rows=1, say="The close. A sweep closes back inside quickly. A stop run holds beyond the "
                                      "level, close after close."),
                     dict(rows=2, say="Depth. A sweep is usually a small poke. A stop run often travels far beyond, "
                                      "with big candles."),
                     dict(rows=3, say="After the close back inside. A real sweep moves away quickly. If price stalls "
                                      "right at the level, like in the failed example, the sweep idea is weakening."),
                     dict(rows=4, say="The bigger trend. A break in the direction of the higher timeframe trend is "
                                      "more likely to keep going."),
                     dict(rows=5, say="And room. If there's open space beyond the level, with no nearby higher "
                                      "timeframe high, a run has room to travel."),
                 ]),
            dict(id="two_sided", chapter="Two-sided sweeps", kind="pattern", noise=0.015, path=_SWP_TWO,
                 marks=_SWP_EQ + [
                     dict(kind="arrow", at=20, where="low", text="SWEEP LOW", dx=-4, dy=0.10, color="accent",
                          phase=2),
                     dict(kind="arrow", at=22, where="high", text="SWEEP HIGH", dx=-4, dy=0.10, color="accent",
                          phase=3)],
                 segs=[
                     dict(upto=19, phase=1, label="A CLEAN RANGE",
                          say="Sometimes price sweeps both sides. Here's an illustrative range, with equal highs "
                              "and equal lows."),
                     dict(upto=21, phase=2, label="LOWS SWEPT",
                          say="First, a sharp drop below the lows. Sell stops are hit, and breakdown sellers get "
                              "in. Then it snaps back."),
                     dict(upto=23, phase=3, label="HIGHS SWEPT",
                          say="Two candles later, a sharp rally above the highs. Buy stops are hit. Both sides have "
                              "been taken."),
                     dict(upto=28, phase=3, label="BACK IN THE MIDDLE",
                          say="And price settles back in the middle. This often happens around big news or a "
                              "session open. Traders who chased either move lost, and many skip these moments "
                              "entirely."),
                 ]),
            dict(id="timeframes", chapter="Sweeps and timeframes", kind="cards", fixed=True, heading="Sweeps and timeframes",
                 segs=[
                     dict(say="One more thing that confuses beginners: the timeframe.", show=None),
                     dict(say="A sweep on a 1-minute chart might be five candles beyond the level. On a 15-minute "
                              "chart, that's one candle with a long wick.",
                          show="1-minute run = 15-minute wick"),
                     dict(say="And a clean stop run on a 5-minute chart might be just a sweep on the daily chart, "
                              "if the daily candle closes back inside.", show="A 5-minute run can be a daily sweep"),
                     dict(say="So decide which timeframe defines your level, and judge the close on that same "
                              "timeframe.", show="Level and close: the same timeframe"),
                     dict(say="Many traders mark the level on a higher timeframe, then use a lower one only to "
                              "time the entry. That's fine, as long as the rule is written down.",
                          show="Level on a higher TF, entry on a lower"),
                 ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="Honest limits", segs=[
                dict(say="Here are the honest limits of everything in this lesson.", show=None),
                dict(say="You only know it was a sweep after the close back inside. Before that, every sweep "
                         "looks exactly like the start of a stop run.", show="You only know after the close"),
                dict(say="Some sweeps close back inside, and then the level breaks anyway, a few candles later, "
                         "like in the failed example.", show="Reclaims can still fail"),
                dict(say="Levels get swept and keep going. On some days, every level breaks. A stop keeps that a "
                         "small, planned loss.", show="Levels get swept and keep going"),
                dict(say="Nobody can see who caused it. The same footprint can come from one big order, or just "
                         "a burst of stops.", show="Same footprint, unknown cause"),
                dict(say="Test your depth and time rules on past charts, then in a demo, before risking real "
                         "money. This is education, not financial advice.", show="Test first. Not financial advice."),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A sweep checklist",
                 nodes=[("Level?", "Marked before"), ("Depth?", "Within your limit"), ("Close?", "Back inside"),
                        ("Clues?", "Trend, room, speed"), ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's the checklist. First, was the level marked before price got there?"),
                     dict(upto=1, say="Second, was the move beyond it within your depth and time limits?"),
                     dict(upto=2, say="Third, did a candle close back inside, on the timeframe that defines the "
                                      "level?"),
                     dict(upto=3, say="Fourth, do the clues lean sweep? The bigger trend, the room, and how fast "
                                      "price moved away."),
                     dict(upto=4, say="And fifth, is the plan complete? A stop beyond the sweep extreme, a size from "
                                      "your risk, and a target, often the liquidity on the other side."),
                     dict(upto=4, note="No close back inside, no sweep trade.",
                          say="Practise on past charts. Mark the level, then label every move beyond it as a wick "
                              "sweep, a close and reclaim, or a stop run, and see what came next."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price went above the equal highs, then this candle closed back below. What is it so "
                               "far?", options=["A possible sweep", "A confirmed breakout", "A stop run"], answer=0,
                          pattern=dict(path=_SWP, noise=0.015, upto=22, phase=1, reveal_upto=23, reveal_phase=2,
                                       marks=[dict(kind="hline", y=0.70, x0=2, label="EQUAL HIGHS", phase=1),
                                              dict(kind="arrow", at=22, where="high", text="BACK BELOW", dx=6,
                                                   dy=0.03, color="down", phase=2)])),
                     dict(text="A candle closes far above the highs, and the next three keep going. Most likely?",
                          options=["A wick sweep", "A stop run", "A close and reclaim"], answer=1,
                          tag="SWEEP OR RUN?"),
                     dict(text="Sell 49.80, stop 50.30. What is a 2R target?",
                          options=["49.30", "48.80", "48.30"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price went above the equal highs, and then a candle closed back "
                             "below. What is it so far? A, a possible sweep. B, a confirmed breakout. Or C, a stop run.",
                          "The answer is A, a possible sweep.",
                          "A close back inside is what a sweep needs. It's only possible so far, because the next "
                          "candles still have to move away from the level.") +
                       _q(1, "Question two. A candle closes far above the highs, and the next three candles keep "
                             "going. What's most likely? A, a wick sweep. B, a stop run. Or C, a close and reclaim.",
                          "The answer is B, a stop run.",
                          "Closing beyond the level and continuing is the stop run pattern. The triggered stops "
                          "became fuel, not a turning point.") +
                       _q(2, "Question three. These are example numbers. You sell short at 49.80, with a stop at "
                             "50.30. What is a 2 R target? A, 49.30. B, 48.80. Or C, 48.30.",
                          "The answer is B, 48.80.",
                          "The risk is 50 cents. Two times 50 cents is 1 dollar, and for a short, the target is "
                          "below the entry: 49.80 minus 1 is 48.80.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A sweep goes beyond a level and comes back inside. A stop run goes through and keeps "
                         "going.", show="Sweep comes back. Stop run keeps going."),
                dict(say="Both start the same way. The close tells you which one you have.",
                     show="The close decides"),
                dict(say="Measure depth, time, the close and the follow-through, with limits you wrote down "
                         "before.", show="Depth, time, close, follow-through"),
                dict(say="Judge the close on the timeframe that defines your level.",
                     show="Same timeframe for level and close"),
                dict(say="Sweeps can still fail and become stop runs. The stop keeps it a small, planned loss.",
                     show="Sweeps fail too. Keep losses small."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll sort liquidity into two kinds: Internal and External "
                         "Liquidity, Pools and Inducement.",
                     show="Next: Internal and External Liquidity"),
                dict(say="It's in the Smart Money and Order Flow playlist. Practise by labelling twenty moves beyond "
                         "a level on past charts: wick sweep, close and reclaim, or stop run.",
                     show="Practice: label 20 moves beyond a level"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-43  (topics 338-341)
    "b43_internal_external_liquidity": dict(
        code="B-43", track="B", topics=[338, 339, 340, 341], playlist=SMART_MONEY,
        title="Internal and External Liquidity, Pools and Inducement",
        titles=["Internal vs External Liquidity Explained for Beginners (Smart Money Concepts)",
                "Liquidity Pools and Inducement: How to Mark Them Objectively on a Chart",
                "What Is Inducement in Trading? Dealing Ranges, Liquidity Pools and a Worked Example"],
        thumb=("INTERNAL VS", "EXTERNAL", "LIQUIDITY"), thumb_tag="SMART MONEY 3",
        thumb_setup="structure", panel_tag="SMART MONEY\nlesson 3",
        level="Smart Money & Order Flow - lesson 3", seo_setup="sweep",
        extra_tags=["internal liquidity", "external liquidity", "liquidity pools", "inducement trading",
                    "dealing range", "trendline liquidity", "smart money concepts for beginners",
                    "price action for beginners"],
        hashtags=["#smartmoneyconcepts", "#liquidity", "#inducement", "#tradingforbeginners"],
        summary=("Lesson 3 of the Smart Money & Order Flow playlist. Learn what a dealing range is, the difference "
                 "between internal liquidity inside the range and external liquidity beyond it, what liquidity "
                 "pools and trendline liquidity are, and what traders mean by inducement. Includes an objective "
                 "marking routine, a worked example with entry, stop and target, a trade that fails, honest "
                 "limits, a checklist and a quiz."),
        objectives=["What a dealing range is, and how to mark it",
                    "Internal vs external liquidity",
                    "Liquidity pools and trendline liquidity",
                    "What inducement means, step by step",
                    "A worked example with numbers, and a failed one",
                    "Honest limits, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="INSIDE OR OUTSIDE?", noise=0.015, path=_IE,
                 marks=_IE_RANGE + [
                     dict(kind="point", at=11, where="low", label="INSIDE", phase=2),
                     dict(kind="point", at=13, where="high", label="INSIDE", phase=2)],
                 segs=[
                     dict(upto=10, phase=1,
                          say="Here's an illustrative chart. Price rallies from a clear low to a clear high. Those "
                              "two points frame the range price is trading in right now."),
                     dict(upto=14, phase=2,
                          say="Then price pulls back, and makes a few smaller swings inside that range. Each one "
                              "has its own little pool of stop orders."),
                     dict(upto=29, phase=2,
                          say="Traders call the pools inside the range internal liquidity, and the pools beyond its "
                              "high and low external liquidity. In this lesson you'll learn both, plus liquidity "
                              "pools and a tricky idea called inducement."),
                     dict(upto=29, phase=2,
                          say="As always in this section, these are interpretations of a chart, not facts about "
                              "what big traders are doing. We'll mark them with rules, and test them honestly."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the dealing range, the frame for everything else.", show="The dealing range"),
                dict(say="Then internal and external liquidity, side by side and on a chart.",
                     show="Internal vs external liquidity"),
                dict(say="Next, liquidity pools, including the stops that gather under trendlines.",
                     show="Liquidity pools and trendlines"),
                dict(say="Then inducement, step by step, and a worked example with numbers.",
                     show="Inducement, and a worked example"),
                dict(say="And finally, a failed example, the honest limits, a checklist and a quiz.",
                     show="A failure, limits, checklist, quiz"),
            ]),
            dict(id="range", chapter="The dealing range", kind="cards", heading="The dealing range", segs=[
                dict(say="Let's start with the frame.", show=None),
                dict(say="A dealing range is the most recent clear swing high and swing low that contain the "
                         "current price, on the timeframe you're using.",
                     show="DEALING RANGE: latest swing high + swing low"),
                dict(say="In an uptrend, it's usually the low the last rally started from, and the high that "
                         "rally reached.", show="Uptrend: rally low to rally high"),
                dict(say="To keep it objective, use the same swing rule as before: a high with lower highs on "
                         "both sides, a low with higher lows on both sides.",
                     show="Use the same swing rule every time"),
                dict(say="When price closes beyond either end, the old range is finished. You mark a new one "
                         "from the new swings.", show="A close beyond = draw a new range"),
                dict(say="A daily dealing range and a five-minute dealing range can be completely different. "
                         "Always say which timeframe you mean.", show="Always name the timeframe"),
            ]),
            dict(id="compare", chapter="Internal vs external", kind="compare", heading="Internal vs external",
                 cols=["", "Internal liquidity", "External liquidity"],
                 rows=[["Where", "Inside the dealing range", "Beyond the range high or low"],
                       ["Examples", "Minor swing highs and lows", "The range high and range low"],
                       ["Size", "Usually smaller pools", "Usually bigger, more obvious"],
                       ["Often seen as", "A stop along the way", "The bigger destination"],
                       ["When taken", "Range stays in place", "Range ends, new one starts"]],
                 segs=[
                     dict(rows=0, say="Here are the two kinds side by side."),
                     dict(rows=1, say="Where. Internal liquidity sits inside the dealing range. External liquidity "
                                      "sits beyond its high or its low."),
                     dict(rows=2, say="Examples. Internal means the minor swing highs and lows inside the range. "
                                      "External means the range high and the range low themselves."),
                     dict(rows=3, say="Size. Internal pools are usually smaller. External pools are more obvious, so "
                                      "more traders have stops there."),
                     dict(rows=4, say="Many traders see internal pools as stops along the way, and external pools "
                                      "as the bigger destination."),
                     dict(rows=5, say="And when external liquidity is taken, with a close beyond, the dealing range "
                                      "is finished and a new one begins. In the market structure lessons, that's a "
                                      "break of structure."),
                 ]),
            dict(id="ie_chart", chapter="Liquidity on the chart", kind="pattern", noise=0.015, path=_IE,
                 panel=["Dealing range", "External: beyond", "Internal: inside", "Inside gets taken"],
                 marks=[dict(kind="hline", y=0.72, x0=8, label="EXTERNAL BSL", phase=1),
                        dict(kind="hline", y=0.30, x0=2, label="EXTERNAL SSL", phase=1),
                        dict(kind="point", at=11, where="low", label="INTERNAL", phase=3),
                        dict(kind="point", at=13, where="high", label="INTERNAL", phase=3),
                        dict(kind="arrow", at=16, where="low", text="INTERNAL TAKEN", dx=-5, dy=0.16,
                             color="accent", phase=4)],
                 segs=[
                     dict(upto=10, phase=1, step=0,
                          say="Here it is on an illustrative chart. The rally low and the rally high frame the "
                              "dealing range."),
                     dict(upto=10, phase=2, step=1,
                          say="Beyond the high sits external buy-side liquidity. Beyond the low sits external "
                              "sell-side liquidity. These are the big, obvious pools."),
                     dict(upto=14, phase=3, step=2,
                          say="During the pullback, price makes a minor low and a minor high inside the range. "
                              "Those are internal liquidity, smaller pools."),
                     dict(upto=17, phase=4, step=3,
                          say="Then price drops through the minor low, taking that internal pool. The dealing range "
                              "is still intact, because neither end has been taken."),
                 ]),
            dict(id="idea", chapter="A popular idea", kind="cards", heading="A popular idea, honestly", segs=[
                dict(say="There's a popular idea built on these two words. Let's look at it carefully.",
                     show=None),
                dict(say="The idea says price tends to move between the two. After taking external liquidity, it "
                         "often pulls back into the range. After taking internal liquidity, it often heads for "
                         "the external pools.", show="Internal to external, and back"),
                dict(say="Part of that is simply what ranges and trends do. Price swings, and every swing passes "
                         "through some pool or other.", show="Partly just how swings work"),
                dict(say="It gives you a useful question: where is the next obvious pool, and is it inside or "
                         "outside the range? That helps with targets.", show="Useful question: where's the next pool?"),
                dict(say="But it isn't a law. Price can take a pool and keep going, or turn before it gets "
                         "anywhere near one.", show="A tendency, not a law"),
            ]),
            dict(id="pools", chapter="Liquidity pools", kind="cards", heading="Liquidity pools", segs=[
                dict(say="Now, liquidity pools.", show=None),
                dict(say="A liquidity pool is an area where several reasons for stop orders sit close together. "
                         "The more reasons, the bigger the pool is likely to be.",
                     show="POOL: several stop reasons in one area"),
                dict(say="Equal highs and lows, which you can mark with a tolerance rule.",
                     show="Equal highs and equal lows"),
                dict(say="Session levels, like yesterday's high and low, and the session or opening range "
                         "edges.", show="Session highs and lows"),
                dict(say="Old swing highs and lows on a higher timeframe, and round numbers.",
                     show="Higher timeframe swings, round numbers"),
                dict(say="And trendlines. When a trendline has several clean touches, many traders put their "
                         "stops just beyond it. Let's look at that one on a chart.",
                     show="Trendlines with several touches"),
            ]),
            dict(id="trendline", chapter="Trendline liquidity", kind="pattern", noise=0.015, path=_TL,
                 marks=[dict(kind="seg", x0=5, y0=0.308, x1=22, y1=0.478, color="level", phase=1),
                        dict(kind="point", at=5, where="low", phase=1),
                        dict(kind="point", at=10, where="low", phase=1),
                        dict(kind="point", at=15, where="low", phase=1),
                        dict(kind="text", x=16, y=0.30, text="STOPS UNDER THE LINE", color="accent", size=21,
                             phase=2),
                        dict(kind="arrow", at=22, where="low", text="ALL AT ONCE", dx=4, dy=0.10, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=19, phase=1, label="THREE TOUCHES",
                          say="Here's an illustrative uptrend with a rising trendline. Price touches it three times, "
                              "and each touch makes the line look stronger."),
                     dict(upto=19, phase=2, label="STOPS BELOW",
                          say="Buyers at each touch tend to put their stops just under the line. So a pool of sell "
                              "stops builds up all along it."),
                     dict(upto=23, phase=3, label="LINE BREAKS",
                          say="When price finally breaks the line, many of those stops trigger together. That's why "
                              "trendline breaks are often fast."),
                     dict(upto=27, phase=3, label="SWEEP OR RUN?",
                          say="What comes next can be a sweep and a recovery, or a stop run lower. The line tells "
                              "you where the orders are, not which one you'll get."),
                 ]),
            dict(id="inducement", chapter="What is inducement?", kind="cards", heading="What is inducement?",
                 segs=[
                     dict(say="Now the trickiest word in this lesson: inducement.", show=None),
                     dict(say="To induce means to tempt. Inducement is an obvious minor swing that tempts traders "
                              "to enter early, before price reaches the area a patient trader is waiting for.",
                          show="INDUCEMENT: a swing that tempts early entries"),
                     dict(say="In an uptrend pullback, it's often the first minor low. Early buyers buy there, "
                              "with stops just below it.", show="Often the first minor low in a pullback"),
                     dict(say="The idea is that their stops become liquidity. Price drops through the minor low, "
                              "takes those stops, and only then reaches the deeper zone.",
                          show="Their stops become the liquidity"),
                     dict(say="So some traders wait for the inducement to be taken before they consider a trade "
                              "at the deeper zone.", show="Some wait for it to be taken first"),
                     dict(say="You'll see it shortened to I D M on charts. Like every term here, it's a label you "
                              "can only confirm after the fact.", show="'IDM' on charts. Confirmed only after."),
                 ]),
            dict(id="idm_chart", chapter="Inducement, step by step", kind="pattern", noise=0.015, path=_IE,
                 panel=["Range and zone", "Minor low = IDM", "IDM taken", "Zone reached", "Reaction"],
                 marks=_IE_RANGE + [
                     dict(_IE_ZONE, phase=1), dict(_IE_ZTXT, phase=1),
                     dict(kind="point", at=11, where="low", label="IDM", phase=2),
                     dict(kind="arrow", at=16, where="low", text="IDM TAKEN", dx=-5, dy=0.16, color="accent",
                          phase=3),
                     dict(kind="point", at=17, where="low", color="entry", phase=4)],
                 segs=[
                     dict(upto=10, phase=1, step=0,
                          say="Here's inducement on an illustrative chart. The dealing range, and a zone near the "
                              "bottom: the base where the rally started, like the demand zones you may know from "
                              "the supply and demand lessons."),
                     dict(upto=13, phase=2, step=1,
                          say="Price pulls back and makes a minor low, well above the zone. That's the inducement. "
                              "Early buyers step in here."),
                     dict(upto=17, phase=3, step=2,
                          say="Then price drops through the minor low. The early buyers' stops are hit. The "
                              "inducement has been taken."),
                     dict(upto=18, phase=4, step=3,
                          say="And price reaches the zone. This is the area the patient trader marked in advance."),
                     dict(upto=24, phase=4, step=4,
                          say="In this example, buyers step in and price rallies back toward the range high. Next, "
                              "the same chart with numbers."),
                 ]),
            dict(id="mark", chapter="Marking it objectively", kind="flow", heading="Marking it objectively",
                 nodes=[("Range", "Swing rule"), ("External", "Both ends"), ("Internal", "Minor swings"),
                        ("IDM", "First minor swing"), ("Zone", "Marked before")],
                 segs=[
                     dict(upto=0, say="Here's a routine so you mark the same things every time. First, the dealing "
                                      "range, using your swing rule on one named timeframe."),
                     dict(upto=1, say="Second, mark both ends as external liquidity: buy-side above the high, "
                                      "sell-side below the low."),
                     dict(upto=2, say="Third, mark the minor swings inside the range as internal liquidity."),
                     dict(upto=3, say="Fourth, if you use inducement, define it: for example, the first minor swing "
                                      "of the pullback, on the same timeframe."),
                     dict(upto=4, say="Fifth, mark your zone before price gets there, with a written reason, like "
                                      "the base the last rally started from."),
                     dict(upto=4, note="All five marked before the trade.",
                          say="If you can only find the inducement after price has reversed, it doesn't count. "
                              "Everything gets marked first."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015, path=_IE,
                 panel=["Zone 99.20-99.60", "IDM 100.50 taken", "Buy 100.00", "Stop 99.10", "Target 101.80 (2R)"],
                 marks=[dict(kind="hline", y=0.72, x0=8, label="RANGE HIGH 102.20", phase=1),
                        dict(_IE_ZONE, phase=1), dict(_IE_ZTXT, text="ZONE 99.20-99.60", phase=1),
                        dict(kind="point", at=11, where="low", label="IDM", phase=2),
                        dict(kind="hline", y=0.50, x0=18, label="BUY 100.00", color="entry", phase=3),
                        dict(kind="hline", y=0.41, x0=18, label="STOP 99.10", color="stop", phase=4),
                        dict(kind="hline", y=0.68, x0=18, label="TARGET 101.80", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=10, phase=1, step=0,
                          say="Now example numbers, made up for teaching, not a real trade. The zone is 99.20 to "
                              "99.60, and the range high is 102.20, with external buy-side liquidity above it."),
                     dict(upto=18, phase=2, step=1,
                          say="Price pulls back, makes a minor low at 100.50, then drops through it. The inducement "
                              "is taken, and price dips into the zone, to 99.50."),
                     dict(upto=19, phase=3, step=2,
                          say="The next candle closes back up, at 100.00. The trader buys there, at 100.00."),
                     dict(upto=19, phase=4, step=3,
                          say="The stop goes 10 cents below the zone, at 99.10. The risk is 100.00 minus 99.10, which "
                              "is 90 cents per share. Risking 90 dollars, that's 100 shares."),
                     dict(upto=19, phase=5, step=4,
                          say="The 2 R target is two times 90 cents above the entry: 1.80, so 101.80. That's below "
                              "the range high at 102.20, so price doesn't need to reach the external pool itself."),
                     dict(upto=29, phase=5, step=4,
                          say="In this example price rallied to 101.80, a gain of 180 dollars before costs. If it had "
                              "dropped to 99.10, the loss would have been about 90 dollars, plus costs."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.015, path=_IE_FAIL,
                 marks=_IE_RANGE + [
                     dict(_IE_ZONE, phase=1), dict(_IE_ZTXT, phase=1),
                     dict(kind="point", at=11, where="low", label="IDM", phase=1),
                     dict(kind="hline", y=0.50, x0=18, x1=28, label="BUY", color="entry", phase=2),
                     dict(kind="hline", y=0.41, x0=18, x1=28, label="STOP", color="stop", phase=2),
                     dict(kind="point", at=23, where="low", color="stop", phase=3)],
                 segs=[
                     dict(upto=18, phase=1, label="IDM TAKEN, ZONE",
                          say="Now an honest example of the same idea failing. Illustrative only. The inducement is "
                              "taken, and price reaches the zone, just like before."),
                     dict(upto=19, phase=2, label="BUY, STOP BELOW",
                          say="The trader buys on the close back up, with the stop below the zone."),
                     dict(upto=24, phase=3, label="THROUGH THE ZONE",
                          say="But the bounce is small. Price drops straight through the zone, and the stop is hit."),
                     dict(upto=29, phase=3, label="EXTERNAL SSL",
                          say="Price was heading for the external sell-side liquidity below the range low all along. "
                              "Taking the inducement didn't make the zone hold. The loss was the planned 1 R."),
                 ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="Honest limits", segs=[
                dict(say="Here are the honest limits of these ideas.", show=None),
                dict(say="Internal, external and inducement all depend on which swings you call the range. Two "
                         "traders with different rules will mark different levels.",
                     show="Different rules, different labels"),
                dict(say="Inducement is very easy to see after the move, and much harder before it. That's why "
                         "it has to be defined and marked first.", show="Easy after, hard before"),
                dict(say="Taking a minor low doesn't make the next zone hold. Levels get swept and price keeps "
                         "going, as you just saw.", show="Taken liquidity can keep going"),
                dict(say="Nobody can see the stop orders, or who placed them. These are reasonable guesses based "
                         "on where traders usually put stops.", show="Reasonable guesses, not facts"),
                dict(say="Test your definitions on past charts, then in a demo, before risking real money. This "
                         "is education, not financial advice.", show="Test first. Not financial advice."),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A liquidity map checklist",
                 nodes=[("Range?", "Named timeframe"), ("External?", "Both ends"), ("Internal?", "Minor swings"),
                        ("Taken?", "Which pools"), ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's the checklist. First, is the dealing range marked by your swing rule, "
                                      "on a named timeframe?"),
                     dict(upto=1, say="Second, are both ends marked as external liquidity?"),
                     dict(upto=2, say="Third, are the minor swings inside marked as internal liquidity, including "
                                      "any inducement you use?"),
                     dict(upto=3, say="Fourth, which pools have already been taken, and which are still waiting?"),
                     dict(upto=4, say="And fifth, is the plan complete? A zone marked in advance, a stop where the "
                                      "idea is wrong, a size from your risk, and a target before the next pool."),
                     dict(upto=4, note="A map first. A trade only with a plan.",
                          say="Practise on past charts. Mark the map, then scroll forward one candle at a time and "
                              "write down which pool price took next."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The pool above the range high is which kind of liquidity?",
                          options=["Internal", "External", "Inducement"], answer=1,
                          pattern=dict(path=_IE, noise=0.015, upto=14, phase=1, reveal_upto=14, reveal_phase=2,
                                       marks=[dict(kind="hline", y=0.72, x0=8, label="RANGE HIGH", phase=1),
                                              dict(kind="hline", y=0.30, x0=2, label="RANGE LOW", phase=1),
                                              dict(kind="text", x=15, y=0.79, text="EXTERNAL BSL", color="accent",
                                                   size=21, phase=2)])),
                     dict(text="What is inducement?",
                          options=["The range high", "A minor swing that tempts early entries",
                                   "A guaranteed reversal point"], answer=1, tag="WHAT IS IT?"),
                     dict(text="Buy 100.00, stop 99.10. What is a 2R target?",
                          options=["100.90", "101.80", "102.70"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The pool above the range high is which kind of liquidity? A, "
                             "internal. B, external. Or C, inducement.",
                          "The answer is B, external.",
                          "The range high and range low are the ends of the dealing range. Liquidity beyond them is "
                          "external. The minor swings inside are internal.") +
                       _q(1, "Question two. What is inducement? A, the range high. B, a minor swing that tempts early "
                             "entries. Or C, a guaranteed reversal point.",
                          "The answer is B.",
                          "Inducement is an obvious minor swing that tempts early entries, so its stops can become "
                          "liquidity. Nothing on a chart is a guaranteed reversal point.") +
                       _q(2, "Question three. These are example numbers. You buy at 100.00, with a stop at 99.10. "
                             "What is a 2 R target? A, 100.90. B, 101.80. Or C, 102.70.",
                          "The answer is B, 101.80.",
                          "The risk is 90 cents. Two times 90 cents is 1.80, and 100.00 plus 1.80 is 101.80.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The dealing range is the latest swing high and swing low on your timeframe.",
                     show="Dealing range: latest swing high and low"),
                dict(say="External liquidity sits beyond the range. Internal liquidity sits inside it.",
                     show="External beyond, internal inside"),
                dict(say="Pools are areas where several stop reasons cluster, like equal lows, session levels and "
                         "trendlines.", show="Pools: several reasons in one area"),
                dict(say="Inducement is a minor swing that tempts early entries. Define it and mark it first.",
                     show="Inducement: define it, mark it first"),
                dict(say="These are interpretations. Taken liquidity can keep going, so keep every loss planned "
                         "and small.", show="Interpretations. Keep losses small."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll look at one of the most popular internal liquidity ideas: Fair "
                         "Value Gaps, Inverse FVGs and BPRs.", show="Next: Fair Value Gaps, Inverse FVGs, BPRs"),
                dict(say="It's in the Smart Money and Order Flow playlist. Practise by drawing the dealing range on "
                         "ten past charts, and marking every internal and external pool.",
                     show="Practice: map 10 dealing ranges"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-44  (topics 342-344)
    "b44_fair_value_gaps": dict(
        code="B-44", track="B", topics=[342, 343, 344], playlist=SMART_MONEY,
        title="Fair Value Gaps, Inverse FVGs and BPRs",
        titles=["Fair Value Gaps Explained for Beginners: The Three-Candle FVG, Step by Step",
                "Inverse FVG and Balanced Price Range (BPR) Explained Honestly",
                "How to Mark a Fair Value Gap Objectively, with Entry, Stop and Target"],
        thumb=("FAIR VALUE", "GAPS", "EXPLAINED"), thumb_tag="SMART MONEY 4",
        thumb_setup="impulse", panel_tag="SMART MONEY\nlesson 4",
        level="Smart Money & Order Flow - lesson 4", seo_setup="impulse",
        extra_tags=["fair value gap", "fvg trading", "inverse fvg", "balanced price range", "bpr trading",
                    "imbalance in trading", "smart money concepts for beginners", "price action for beginners"],
        hashtags=["#fairvaluegap", "#fvg", "#smartmoneyconcepts", "#tradingforbeginners"],
        summary=("Lesson 4 of the Smart Money & Order Flow playlist. Learn the three-candle fair value gap: how to "
                 "mark bullish and bearish FVGs objectively, filter them by size, and what the midpoint means. "
                 "Includes a worked example with entry, stop and target, a failed trade that turns the gap into an "
                 "inverse FVG, the balanced price range where two opposite gaps overlap, honest limits, a "
                 "checklist and a quiz."),
        objectives=["What a fair value gap is, in plain English",
                    "The three-candle rule, bullish and bearish",
                    "Size filters, the midpoint, and filled gaps",
                    "A worked example with entry, stop and target",
                    "Inverse FVGs and balanced price ranges",
                    "Honest limits, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="WHAT IS THAT EMPTY SPACE?", noise=0.015,
                 path=_FVG,
                 marks=[dict(_FVG_ZONE, x1=16.5, phase=2),
                        dict(kind="arrow", at=11, where="high", text="ONE FAST CANDLE", dx=-5, dy=0.12,
                             color="accent", phase=1)],
                 segs=[
                     dict(upto=13, phase=1,
                          say="Look at this illustrative chart. Price drops to a low, and then one big candle shoots "
                              "straight up."),
                     dict(upto=13, phase=2,
                          say="Now look at the candles on either side of it. Their wicks don't overlap. There's a "
                              "small empty space where price only moved one way. Traders call it a fair value gap."),
                     dict(upto=17, phase=2,
                          say="Fair value gaps are one of the most popular ideas in smart money concepts. Many "
                              "traders watch them as areas price may come back to."),
                     dict(upto=17, phase=2,
                          say="In this lesson you'll learn the exact three-candle rule, how to trade it with a plan, "
                              "and two related ideas: the inverse FVG and the balanced price range. Honestly, "
                              "including when it fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a fair value gap is, in plain English.", show="What a fair value gap is"),
                dict(say="Then the three-candle rule, for bullish and bearish gaps.",
                     show="The three-candle rule"),
                dict(say="Next, size filters, the midpoint, and what filled means.",
                     show="Size, the midpoint, and filled gaps"),
                dict(say="Then a worked example with numbers, and a trade that fails.",
                     show="A worked example, and a failure"),
                dict(say="And finally, inverse FVGs, balanced price ranges, the limits, a checklist and a quiz.",
                     show="Inverse FVGs, BPRs, limits, quiz"),
            ]),
            dict(id="what", chapter="What is a fair value gap?", kind="cards", heading="What is a fair value gap?",
                 segs=[
                     dict(say="Let's start with the idea.", show=None),
                     dict(say="A fair value gap, or F V G, is a price area that one fast candle moved through so "
                              "quickly that the candles before and after it never overlap there.",
                          show="FVG: an area one fast candle skipped"),
                     dict(say="It's also called an imbalance. The story is that buyers or sellers were so eager "
                              "that very little trading happened at those prices.",
                          show="Also called an imbalance"),
                     dict(say="Unlike a normal gap between sessions, there's no empty space on the chart between "
                              "two candles. The big middle candle covers it. The gap is between its neighbours.",
                          show="Not a session gap: the middle candle covers it"),
                     dict(say="The popular theory says price often returns to these areas later, and sometimes "
                              "reacts there. It's a theory to test, not a rule.",
                          show="Theory: price may return. Test it."),
                 ]),
            dict(id="anatomy", chapter="The three-candle rule", kind="anatomy", heading="Bullish FVG",
                 candles=[dict(o=0.18, h=0.36, l=0.12, c=0.32, name="1"),
                          dict(o=0.32, h=0.82, l=0.28, c=0.78, name="2"),
                          dict(o=0.78, h=0.92, l=0.56, c=0.86, name="3")],
                 segs=[
                     dict(upto=1, tags=["0:high"],
                          say="Here's the exact rule, with three big illustrative candles. Start with candle one, "
                              "and note its high."),
                     dict(upto=2, tags=["0:high", "1:body"],
                          say="Candle two is the big, fast candle. Its body moves strongly up. This candle is often "
                              "called the displacement candle."),
                     dict(upto=3, tags=["0:high", "2:low"],
                          say="Now candle three. Note its low. If candle three's low is above candle one's high, "
                              "there's a bullish fair value gap."),
                     dict(upto=3, tags=["0:high", "2:low"],
                          say="The gap is the space between those two prices: from candle one's high up to candle "
                              "three's low. Only candle two traded there."),
                     dict(upto=3, tags=["0:high", "2:low"],
                          say="A bearish gap is the mirror. Candle three's high is below candle one's low, after a "
                              "big down candle. The gap runs from candle three's high up to candle one's low."),
                 ]),
            dict(id="bull_bear", chapter="Bullish vs bearish", kind="compare", heading="Bullish vs bearish FVG",
                 cols=["", "Bullish FVG", "Bearish FVG"],
                 rows=[["Middle candle", "Big up candle", "Big down candle"],
                       ["The rule", "Candle 3 low above candle 1 high", "Candle 3 high below candle 1 low"],
                       ["Gap from", "Candle 1 high", "Candle 3 high"],
                       ["Gap to", "Candle 3 low", "Candle 1 low"],
                       ["Often watched as", "Possible support", "Possible resistance"]],
                 segs=[
                     dict(rows=0, say="Here are the two versions side by side."),
                     dict(rows=1, say="The middle candle. A bullish gap needs a big up candle. A bearish gap needs a "
                                      "big down candle."),
                     dict(rows=2, say="The rule. Bullish: candle three's low is above candle one's high. Bearish: "
                                      "candle three's high is below candle one's low."),
                     dict(rows=3, say="The bottom of the gap. Bullish: candle one's high. Bearish: candle three's high."),
                     dict(rows=4, say="The top of the gap. Bullish: candle three's low. Bearish: candle one's low."),
                     dict(rows=5, say="And how traders watch them. A bullish gap below price is often watched as "
                                      "possible support. A bearish gap above price as possible resistance."),
                 ]),
            dict(id="mark", chapter="Marking it objectively", kind="flow", heading="Marking an FVG",
                 nodes=[("Three", "Candles in a row"), ("Rule", "No wick overlap"), ("Box", "Edge to edge"),
                        ("Size", "Big enough?"), ("Status", "Untouched?")],
                 segs=[
                     dict(upto=0, say="Here's the routine. First, look at three candles in a row, with a big candle "
                                      "in the middle."),
                     dict(upto=1, say="Second, apply the rule with wicks, not bodies. Candle one's wick and candle "
                                      "three's wick must not overlap."),
                     dict(upto=2, say="Third, draw a box from one edge of the gap to the other, and extend it to the "
                                      "right."),
                     dict(upto=3, say="Fourth, check the size. Tiny gaps appear all the time and mean very little. "
                                      "Set a minimum size before you start."),
                     dict(upto=4, say="Fifth, check the status. Has price come back into the box yet? An untouched "
                                      "gap is the one traders usually watch."),
                     dict(upto=4, note="Wicks decide. Size and status filter.",
                          say="Many charting platforms have free tools that draw these boxes automatically. Check "
                              "the tool uses the same rule you do."),
                 ]),
            dict(id="size", chapter="Size, midpoint, filled", kind="cards", fixed=True,
                 heading="Size, midpoint and filled", segs=[
                     dict(say="Three more details, with example numbers only.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Size. Say your candles are usually about 1 dollar tall. One simple filter: only "
                              "count gaps at least a third of that, about 33 cents.",
                          show="Typical candle $1. Minimum gap: about 33 cents"),
                     dict(say="The midpoint. Halfway through the gap is called the midpoint, or consequent "
                              "encroachment. A gap from 99.50 to 100.50 has its midpoint at 100.00.",
                          show="Gap 99.50 to 100.50: midpoint 100.00"),
                     dict(say="Some traders enter at the near edge of the gap, some at the midpoint, and some "
                              "wait for a candle to close away from it. Pick one and keep it.",
                          show="Edge, midpoint, or a close: pick one"),
                     dict(say="Filled. When price trades all the way through the gap, it's called filled. Once "
                              "filled, most traders stop treating it as a fresh gap.",
                          show="Traded all the way through = filled"),
                 ]),
            dict(id="matter", chapter="Which gaps matter more", kind="cards", heading="Which gaps matter more?",
                 segs=[
                     dict(say="Even after the size filter, you'll find plenty of gaps. Traders who use them tend to "
                              "prefer a few kinds.", show=None),
                     dict(say="Gaps created by a move that broke structure, like a close above the last swing high. "
                              "That's a sign the move had real force.", show="Gaps from a move that broke structure"),
                     dict(say="Gaps that formed right after a sweep of liquidity, where the fast move started.",
                          show="Gaps right after a liquidity sweep"),
                     dict(say="Gaps in the direction of the higher timeframe trend, rather than against it.",
                          show="Gaps with the bigger trend"),
                     dict(say="And the first time price returns. Each later visit tends to matter less, because "
                              "more of the gap has already traded.", show="The first return, not the fifth"),
                     dict(say="These are preferences to test, not rules. Write down which ones you use, so your "
                              "results can tell you if they help.", show="Preferences to test, not rules"),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015, path=_FVG,
                 panel=["Gap to 100.60", "Back into the gap", "Buy 100.60", "Stop 99.20", "Target 103.40 (2R)"],
                 marks=[dict(_FVG_ZONE, phase=1),
                        dict(kind="point", at=12, where="low", phase=1),
                        dict(kind="point", at=9, where="low", label="98.80", phase=1),
                        dict(kind="hline", y=0.56, x0=17, label="BUY 100.60", color="entry", phase=3),
                        dict(kind="hline", y=0.42, x0=17, label="STOP 99.20", color="stop", phase=4),
                        dict(kind="hline", y=0.84, x0=17, label="TARGET 103.40", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=17, phase=1, step=0,
                          say="Now example numbers, made up for teaching, not a real trade. After a low at 98.80, a "
                              "bullish gap forms. It runs from candle one's high, a little under 99.70, up to "
                              "candle three's low, at 100.60."),
                     dict(upto=17, phase=2, step=1,
                          say="Price rallies away, and the gap is untouched. The trader plans a limit buy order at "
                              "the top edge of the gap, 100.60, before price comes back."),
                     dict(upto=20, phase=3, step=2,
                          say="Price pulls back into the gap, dipping to 100.40. The limit order fills at 100.60."),
                     dict(upto=20, phase=4, step=3,
                          say="The stop goes below the whole gap, at 99.20. The risk is 100.60 minus 99.20, which is "
                              "1.40 per share. With 100 shares, that's 140 dollars at risk."),
                     dict(upto=20, phase=5, step=4,
                          say="The 2 R target is two times 1.40 above the entry: 2.80, so 103.40."),
                     dict(upto=31, phase=5, step=4,
                          say="In this example price rallied to 103.40, a gain of 280 dollars before costs. If it had "
                              "fallen to 99.20, the loss would have been about 140 dollars, plus costs."),
                 ]),
            dict(id="inverse", chapter="Inverse FVGs", kind="cards", heading="The inverse FVG", segs=[
                dict(say="Now, what happens when a gap doesn't hold?", show=None),
                dict(say="If a candle body closes all the way through a bullish gap, to below its bottom, the gap "
                         "has failed as support.", show="A body closes through the whole gap"),
                dict(say="Some traders then flip it. The old bullish gap is now watched as possible resistance. "
                         "That flipped gap is called an inverse fair value gap, or I F V G.",
                     show="INVERSE FVG: the failed gap, flipped"),
                dict(say="It's the same idea as support turning into resistance, which you may know from the "
                         "breakout and retest lessons, applied to a gap.", show="Like support becoming resistance"),
                dict(say="Use a close, not a wick. A wick through the gap that closes back inside is just a deep "
                         "fill, not an inverse FVG.", show="A close through it, not just a wick"),
            ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.015, path=_FVG_FAIL,
                 marks=[dict(_FVG_ZONE, phase=1, until=3),
                        dict(_FVG_ZONE, color="stop", phase=3),
                        dict(kind="hline", y=0.56, x0=17, x1=30, label="BUY", color="entry", phase=1),
                        dict(kind="hline", y=0.42, x0=17, x1=30, label="STOP", color="stop", phase=1),
                        dict(kind="arrow", at=20, where="close", text="CLOSES BELOW", dx=-6, dy=0.16,
                             color="stop", phase=2, until=3),
                        dict(kind="arrow", at=25, where="high", text="INVERSE FVG", dx=3, dy=0.20, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=20, phase=1, label="BUY IN THE GAP",
                          say="Now an honest example of the same trade failing. Illustrative only. Price pulls back "
                              "into the gap, and the limit buy fills."),
                     dict(upto=21, phase=2, label="STOPPED",
                          say="But there's no bounce. A big red candle closes below the whole gap, and the stop is "
                              "hit. The planned loss was 1 R."),
                     dict(upto=26, phase=3, label="NOW RESISTANCE?",
                          say="Later, price rallies back up into the old gap from below, and stalls. The failed "
                              "bullish gap is now acting like resistance. That's the inverse FVG."),
                     dict(upto=30, phase=3, label="INVERSE FVG",
                          say="Gaps get filled and price keeps going. The stop below the gap is what turned a wrong "
                              "idea into a small, planned loss."),
                 ]),
            dict(id="bpr", chapter="Balanced price range", kind="cards", heading="Balanced price range", segs=[
                dict(say="One more term: the balanced price range.", show=None),
                dict(say="Sometimes price drops fast and leaves a bearish gap, then rallies fast through the same "
                         "prices and leaves a bullish gap.", show="A bearish gap, then a bullish gap"),
                dict(say="Where the two gaps overlap, price has now moved fast in both directions. That overlap "
                         "is called a balanced price range, or B P R.", show="BPR: where the two gaps overlap"),
                dict(say="To mark it, draw both gaps, then box only the overlapping part. If they don't overlap, "
                         "there's no B P R.", show="Box only the overlap"),
                dict(say="Traders who use it watch it like a gap: an area price may come back to and react at, "
                         "in the direction of the most recent move.", show="Watched like a gap"),
            ]),
            dict(id="bpr_chart", chapter="A BPR on a chart", kind="pattern", noise=0.015, path=_BPR,
                 marks=[dict(kind="zone", y0=0.50, y1=0.585, x0=5.6, x1=27, color="stop", phase=1, until=3),
                        dict(kind="zone", y0=0.495, y1=0.58, x0=10.6, x1=27, color="up", phase=2, until=3),
                        dict(kind="zone", y0=0.50, y1=0.58, x0=10.6, x1=27, color="accent", phase=3),
                        dict(kind="text", x=20, y=0.45, text="BPR = THE OVERLAP", color="accent", size=21,
                             phase=3)],
                 segs=[
                     dict(upto=10, phase=1, label="BEARISH GAP",
                          say="Here's an illustrative example. Price drops fast. The three candles around the big "
                              "red candle leave a bearish gap, the red box."),
                     dict(upto=15, phase=2, label="BULLISH GAP",
                          say="Then price rallies fast through the same area, leaving a bullish gap, the green box. "
                              "The two boxes overlap."),
                     dict(upto=17, phase=3, label="THE OVERLAP",
                          say="The overlap of the two gaps is the balanced price range."),
                     dict(upto=27, phase=3, label="A RETEST",
                          say="In this example, price came back into it and pushed higher. It could just as easily "
                              "have gone straight through. The B P R is an area to watch, not a promise."),
                 ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="Honest limits", segs=[
                dict(say="Here are the honest limits.", show=None),
                dict(say="Fair value gaps are everywhere. On a busy chart you'll find dozens every day. Most are "
                         "noise, which is why size and location filters matter.",
                     show="They're everywhere. Filter hard."),
                dict(say="The name sounds like price is drawn back to fill them. Many are never revisited, and "
                         "many are filled and price keeps going.", show="Many never return, many fail"),
                dict(say="A gap only shows that price moved fast. It doesn't show who traded, or why.",
                     show="Fast movement, not who or why"),
                dict(say="Different platforms and timeframes give different gaps. A gap on the 5-minute chart may "
                         "not exist on the hourly chart.", show="Different timeframe, different gaps"),
                dict(say="Test your exact rule on past charts, then in a demo. This is education, not financial "
                         "advice.", show="Test first. Not financial advice."),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="An FVG checklist",
                 nodes=[("Rule?", "Wicks don't overlap"), ("Size?", "Above your minimum"),
                        ("Fresh?", "Not filled yet"), ("Context?", "With the trend"), ("Plan?", "Stop beyond gap")],
                 segs=[
                     dict(upto=0, say="Here's the checklist. First, does the three-candle rule hold, using wicks?"),
                     dict(upto=1, say="Second, is the gap bigger than your minimum size?"),
                     dict(upto=2, say="Third, is it fresh, with price not yet trading all the way through it?"),
                     dict(upto=3, say="Fourth, the context. Is it in the direction of the recent move and the higher "
                                      "timeframe trend?"),
                     dict(upto=4, say="And fifth, the plan. The entry rule, a stop beyond the whole gap, a size from "
                                      "your risk, and a target."),
                     dict(upto=4, note="A gap is an area, not a signal.",
                          say="Practise by marking every gap on a past chart that passes your filters, then count "
                              "how many were revisited, how many held, and how many failed."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A bullish FVG is the space between which two prices?",
                          options=["Candle 1 high and candle 3 low", "Candle 1 low and candle 3 high",
                                   "Candle 2 open and close"], answer=0, tag="THE THREE-CANDLE RULE"),
                     dict(text="A body closed below the whole bullish gap. What do some traders now call it?",
                          options=["A BPR", "An inverse FVG", "A fresh FVG"], answer=1,
                          pattern=dict(path=_FVG_FAIL, noise=0.015, upto=21, phase=1, reveal_upto=26,
                                       reveal_phase=2,
                                       marks=[dict(_FVG_ZONE, phase=1, until=2), dict(_FVG_ZONE, color="stop",
                                                                                      phase=2)])),
                     dict(text="Buy 100.60, stop 99.20. What is a 2R target?",
                          options=["102.00", "103.40", "104.80"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A bullish fair value gap is the space between which two prices? "
                             "A, candle one's high and candle three's low. B, candle one's low and candle three's "
                             "high. Or C, candle two's open and close.",
                          "The answer is A.",
                          "In a bullish gap, candle three's low is above candle one's high. The space between them "
                          "is the gap.") +
                       _q(1, "Question two. A candle body closed below the whole bullish gap. What do some traders now "
                             "call it? A, a B P R. B, an inverse F V G. Or C, a fresh F V G.",
                          "The answer is B, an inverse F V G.",
                          "The gap failed as support, so it's flipped and watched as possible resistance. That's the "
                          "inverse fair value gap.") +
                       _q(2, "Question three. These are example numbers. You buy at 100.60, with a stop at 99.20. What "
                             "is a 2 R target? A, 102.00. B, 103.40. Or C, 104.80.",
                          "The answer is B, 103.40.",
                          "The risk is 1.40. Two times 1.40 is 2.80, and 100.60 plus 2.80 is 103.40.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A fair value gap is the space between candle one and candle three that only the big "
                         "middle candle traded through.", show="FVG: the space only candle 2 traded"),
                dict(say="Bullish: candle three's low above candle one's high. Bearish: the mirror.",
                     show="Bullish: C3 low above C1 high"),
                dict(say="Filter by size, note the midpoint, and treat filled gaps as used.",
                     show="Size filter, midpoint, filled = used"),
                dict(say="A gap that's closed through can flip into an inverse FVG. Two overlapping opposite gaps "
                         "form a B P R.", show="Inverse FVG and BPR"),
                dict(say="Gaps get filled and price keeps going. Keep the stop beyond the whole gap, and the loss "
                         "planned.", show="Gaps fail too. Stop beyond the gap."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll look at the candle just before the fast move: Order Blocks and "
                         "Breaker Blocks.", show="Next: Order Blocks and Breaker Blocks"),
                dict(say="It's in the Smart Money and Order Flow playlist. Practise by marking twenty fair value gaps "
                         "on past charts, and noting which ones held.", show="Practice: mark 20 gaps on past charts"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-45  (topics 345, 346)
    "b45_order_blocks_breakers": dict(
        code="B-45", track="B", topics=[345, 346], playlist=SMART_MONEY,
        title="Order Blocks and Breaker Blocks",
        titles=["Order Blocks Explained for Beginners: How to Mark Them Objectively",
                "Breaker Blocks Explained: When an Order Block Fails and Flips",
                "Order Block and Breaker Block Trades with Entry, Stop and Target (Honest Lesson)"],
        thumb=("ORDER", "BLOCKS &", "BREAKERS"), thumb_tag="SMART MONEY 5",
        thumb_setup="sr_flip", panel_tag="SMART MONEY\nlesson 5",
        level="Smart Money & Order Flow - lesson 5", seo_setup="sr_flip",
        extra_tags=["order block", "order blocks trading", "breaker block", "bullish order block",
                    "bearish order block", "smart money concepts for beginners", "failed order block",
                    "price action for beginners"],
        hashtags=["#orderblock", "#breakerblock", "#smartmoneyconcepts", "#tradingforbeginners"],
        summary=("Lesson 5 of the Smart Money & Order Flow playlist. Learn what an order block is, the last "
                 "opposite candle before a strong move that breaks structure, and how to mark it with clear "
                 "rules. Then see what happens when an order block fails and flips into a breaker block. Includes "
                 "a long example with an order block and a short example with a breaker, both with entry, stop "
                 "and target, honest limits, a checklist and a quiz."),
        objectives=["What an order block is, and the theory behind it",
                    "How to mark one objectively, step by step",
                    "Bullish vs bearish order blocks",
                    "An order block trade with example numbers",
                    "When it fails: the breaker block, with numbers",
                    "Honest limits, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="THE CANDLE BEFORE THE MOVE", noise=0.015,
                 path=_OB,
                 marks=[dict(kind="hline", y=0.66, x0=4, x1=14, label="SWING HIGH", color="muted", dashed=True,
                             phase=1),
                        dict(kind="arrow", at=10, where="high", text="LAST RED CANDLE", dx=-5, dy=0.24,
                             color="accent", phase=2),
                        dict(_OB_ZONE, x1=20, phase=3)],
                 segs=[
                     dict(upto=10, phase=1,
                          say="Here's an illustrative chart. Price dips with a couple of red candles, under a swing "
                              "high."),
                     dict(upto=14, phase=2,
                          say="Then two big green candles blast through the swing high. Look at the last red candle "
                              "just before that move."),
                     dict(upto=19, phase=3,
                          say="Traders call it an order block. Later, when price comes back to it, many of them watch "
                              "for a reaction."),
                     dict(upto=19, phase=3,
                          say="In this lesson you'll learn exactly how to mark an order block, how to plan a trade "
                              "from one, and what happens when it fails and turns into a breaker block."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what an order block is, and the theory behind the name.",
                     show="What an order block is"),
                dict(say="Then how to mark one objectively, step by step, for bullish and bearish moves.",
                     show="Marking it, bullish and bearish"),
                dict(say="Next, a trade from an order block, with example numbers.",
                     show="An order block trade, with numbers"),
                dict(say="Then what happens when it fails: the breaker block, also with numbers.",
                     show="The breaker block, with numbers"),
                dict(say="And finally, the honest limits, a checklist and a quiz.", show="Limits, checklist, quiz"),
            ]),
            dict(id="what", chapter="What is an order block?", kind="cards", heading="What is an order block?",
                 segs=[
                     dict(say="Let's start with the definition used in this course.", show=None),
                     dict(say="A bullish order block is the last down candle before a strong up move that breaks "
                              "structure, meaning it closes above a recent swing high.",
                          show="BULLISH OB: last down candle before the move"),
                     dict(say="A bearish order block is the mirror: the last up candle before a strong down move "
                              "that closes below a recent swing low.",
                          show="BEARISH OB: last up candle before a drop"),
                     dict(say="The theory says a large trader built a big position around that candle, and may have "
                              "orders left there. So when price returns, it may react.",
                          show="Theory: unfilled orders may be left there"),
                     dict(say="Nobody can check that. What you can check is simpler: where the strong move "
                              "started. That's all an order block really marks.",
                          show="What you CAN see: where the move started"),
                     dict(say="If you know supply and demand zones, this will feel familiar. An order block is a "
                              "narrower, one-candle version of a demand or supply zone.",
                          show="A one-candle demand or supply zone"),
                 ]),
            dict(id="anatomy", chapter="Spot the candle", kind="anatomy", heading="Bullish order block",
                 candles=[dict(o=0.66, h=0.69, l=0.52, c=0.55, name="1"),
                          dict(o=0.55, h=0.58, l=0.40, c=0.45, name="OB"),
                          dict(o=0.45, h=0.74, l=0.43, c=0.71, name="3"),
                          dict(o=0.71, h=0.95, l=0.68, c=0.91, name="4")],
                 segs=[
                     dict(upto=2, tags=[],
                          say="Here are four big illustrative candles. Two red candles push price down."),
                     dict(upto=4, tags=["2:body", "3:body"],
                          say="Then two big green candles. This strong, one-sided move is called displacement."),
                     dict(upto=4, tags=["1:open", "1:low"],
                          say="The order block is the last red candle before the green ones. Many traders mark it "
                              "from its open down to its low."),
                     dict(upto=4, tags=["1:high", "1:low"],
                          say="Others use the whole candle, from its high to its low. Neither is right or wrong. "
                              "Pick one, and use it every time."),
                 ]),
            dict(id="mark", chapter="Marking it objectively", kind="flow", heading="Marking an order block",
                 nodes=[("Move", "Strong, one-sided"), ("Break", "Closes past swing"), ("Candle", "Last opposite"),
                        ("Box", "Open to low"), ("Status", "Untouched?")],
                 segs=[
                     dict(upto=0, say="Here's the routine. First, find a strong move: big candles in one direction, "
                                      "often leaving a fair value gap behind."),
                     dict(upto=1, say="Second, the move must break structure, with a candle closing beyond a recent "
                                      "swing high or low. No break, no order block."),
                     dict(upto=2, say="Third, step back to the last candle of the opposite colour before the move "
                                      "started. That's the order block."),
                     dict(upto=3, say="Fourth, draw a box. In this course, from the candle's open to its low for a "
                                      "bullish block, or open to high for a bearish one."),
                     dict(upto=4, say="Fifth, check the status. Untouched since it formed? Then it's still fresh."),
                     dict(upto=4, note="No break of structure, no order block.",
                          say="A block becomes invalid when a candle body closes beyond its far side. We'll see "
                              "what happens then in a moment."),
                 ]),
            dict(id="bull_bear", chapter="Bullish vs bearish", kind="compare", heading="Bullish vs bearish OB",
                 cols=["", "Bullish order block", "Bearish order block"],
                 rows=[["The candle", "Last down candle", "Last up candle"],
                       ["Before", "A strong move up", "A strong move down"],
                       ["Must break", "Above a swing high", "Below a swing low"],
                       ["Box", "Open to low", "Open to high"],
                       ["Invalid when", "A body closes below it", "A body closes above it"]],
                 segs=[
                     dict(rows=0, say="Here are both versions side by side."),
                     dict(rows=1, say="The candle. Bullish: the last down candle. Bearish: the last up candle."),
                     dict(rows=2, say="What comes after. A strong move up for bullish, a strong move down for bearish."),
                     dict(rows=3, say="The break. The move must close above a swing high, or below a swing low."),
                     dict(rows=4, say="The box. Open to low for bullish. Open to high for bearish."),
                     dict(rows=5, say="And when it's invalid. A candle body closing beyond the far side of the box. "
                                      "Then it's no longer an order block."),
                 ]),
            dict(id="bear", chapter="The bearish mirror", kind="pattern", dir="bear", noise=0.015, path=_OB,
                 marks=[dict(kind="hline", y=0.66, x0=4, x1=14, label="SWING LOW", color="muted", dashed=True,
                             phase=1),
                        dict(kind="arrow", at=10, where="low", text="LAST GREEN CANDLE", dx=7, dy=0.12,
                             color="accent", phase=2),
                        dict(_OB_ZONE, color="down", phase=3),
                        dict(kind="text", x=25, y=0.40, text="BEARISH ORDER BLOCK", color="down", size=21,
                             phase=3)],
                 segs=[
                     dict(upto=10, phase=1, label="A SWING LOW",
                          say="Here's the bearish version, the mirror image. Illustrative only. Price lifts with a "
                              "couple of green candles, above a recent swing low."),
                     dict(upto=14, phase=2, label="DROP THROUGH IT",
                          say="Then two big red candles drop through the swing low. That's the break of structure. "
                              "The last green candle before the drop is the bearish order block."),
                     dict(upto=19, phase=3, label="BOX: OPEN TO HIGH",
                          say="The box runs from that candle's open up to its high. When price rallies back into it, "
                              "traders watch for sellers."),
                     dict(upto=30, phase=3, label="SELLERS RETURN",
                          say="In this example, sellers did step in, and price fell again. The stop for a short would "
                              "sit above the box, and everything else works the same, just flipped."),
                 ]),
            dict(id="better", chapter="Better blocks", kind="cards", heading="Which blocks matter more?", segs=[
                dict(say="Even with these rules, you'll find many blocks. Traders who use them tend to prefer a "
                         "few kinds.", show=None),
                dict(say="Blocks followed by a fair value gap. The gap shows the move away was fast and one-sided.",
                     show="Followed by a fair value gap"),
                dict(say="Blocks that formed right after a liquidity sweep, like a dip below equal lows before the "
                         "move up.", show="Formed right after a sweep"),
                dict(say="Blocks in the direction of the higher timeframe trend.", show="With the bigger trend"),
                dict(say="Fresh blocks. The first return tends to matter more than the third or fourth.",
                     show="Fresh: the first return"),
                dict(say="And a sensible size. A huge block means a huge stop, so a smaller position for the same "
                         "risk. Some traders skip blocks that are too tall.", show="A sensible size, not a huge stop"),
            ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015, path=_OB,
                 panel=["Block 99.40-100.20", "Back to the block", "Buy 100.20", "Stop 99.20", "Target 102.20 (2R)"],
                 marks=[dict(kind="hline", y=0.66, x0=4, x1=14, label="SWING HIGH 101.60", color="muted",
                             dashed=True, phase=1),
                        dict(_OB_ZONE, phase=1),
                        dict(kind="text", x=15, y=0.40, text="ORDER BLOCK", color="up", size=21, phase=1),
                        dict(kind="hline", y=0.52, x0=17, label="BUY 100.20", color="entry", phase=3),
                        dict(kind="hline", y=0.42, x0=17, label="STOP 99.20", color="stop", phase=4),
                        dict(kind="hline", y=0.72, x0=17, label="TARGET 102.20", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=14, phase=1, step=0,
                          say="Now example numbers, made up for teaching, not a real trade. The last red candle opens "
                              "at 100.20 and dips to 99.40. Then price breaks above the swing high at 101.60."),
                     dict(upto=17, phase=2, step=1,
                          say="So the order block runs from 99.40 to 100.20. Price peaks and starts to pull back "
                              "toward it. The trader places a limit buy at the top of the block, 100.20."),
                     dict(upto=19, phase=3, step=2,
                          say="Price dips into the block, to 100.00, and the order fills at 100.20."),
                     dict(upto=19, phase=4, step=3,
                          say="The stop goes 20 cents below the block, at 99.20. The risk is 1 dollar per share. "
                              "Risking 100 dollars, that's 100 shares."),
                     dict(upto=19, phase=5, step=4,
                          say="The 2 R target is 2 dollars above the entry, at 102.20."),
                     dict(upto=30, phase=5, step=4,
                          say="In this example price rallied to 102.20, a gain of 200 dollars before costs. If it had "
                              "dropped to 99.20, the loss would have been about 100 dollars, plus costs."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.015, path=_OB_BRK,
                 marks=[dict(_OB_ZONE, phase=1, until=3),
                        dict(_OB_ZONE, color="stop", phase=3),
                        dict(kind="hline", y=0.52, x0=17, x1=30, label="BUY", color="entry", phase=1),
                        dict(kind="hline", y=0.42, x0=17, x1=30, label="STOP", color="stop", phase=1),
                        dict(kind="arrow", at=21, where="low", text="CLOSES BELOW", dx=-6, dy=0.10, color="stop",
                             phase=2)],
                 segs=[
                     dict(upto=19, phase=1, label="BUY AT THE BLOCK",
                          say="Now an honest example of the same trade failing. Illustrative only. Price comes back "
                              "to the order block, and the limit buy fills."),
                     dict(upto=22, phase=2, label="STOPPED",
                          say="But the bounce is tiny. A red candle closes below the whole block, and the stop is "
                              "hit. The planned loss was 1 R."),
                     dict(upto=24, phase=3, label="THE BLOCK FAILED",
                          say="The order block is now invalid. Buyers who trusted it are trapped. And that failed "
                              "block has a new name."),
                 ]),
            dict(id="breaker", chapter="The breaker block", kind="cards", heading="The breaker block", segs=[
                dict(say="Let's define it.", show=None),
                dict(say="A breaker block is an order block that failed. Price closed through it, and now the "
                         "same box is watched from the other side.", show="BREAKER: a failed order block, flipped"),
                dict(say="A failed bullish block becomes a bearish breaker. If price rallies back up into it, some "
                         "traders look for a short.", show="Failed bullish OB = bearish breaker"),
                dict(say="A failed bearish block becomes a bullish breaker, watched as possible support.",
                     show="Failed bearish OB = bullish breaker"),
                dict(say="The logic is the same as support turning into resistance. Buyers trapped in the failed "
                         "block may sell to get out when price returns.", show="Like support turning into resistance"),
                dict(say="Many definitions add one more condition: before failing, the move took out a previous "
                         "high or low. In our example it did, by making a new high first.",
                     show="Often: a new high or low came first"),
            ]),
            dict(id="brk_worked", chapter="Breaker example", kind="pattern", fixed=True, noise=0.015,
                 path=_OB_BRK,
                 panel=["Block fails", "Back into it", "Sell 99.40", "Stop 100.40", "Target 97.40 (2R)"],
                 marks=[dict(_OB_ZONE, color="stop", phase=1),
                        dict(kind="text", x=6, y=0.38, text="BREAKER 99.40-100.20", color="stop", size=21,
                             phase=1, until=3),
                        dict(kind="hline", y=0.44, x0=24, label="SELL 99.40", color="entry", phase=3),
                        dict(kind="hline", y=0.54, x0=24, label="STOP 100.40", color="stop", phase=4),
                        dict(kind="hline", y=0.24, x0=24, label="TARGET 97.40", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=24, phase=1, step=0,
                          say="Now the breaker, with example numbers. The block from 99.40 to 100.20 has failed. "
                              "Price closed below it and fell to 98.40."),
                     dict(upto=24, phase=2, step=1,
                          say="The trader now watches the same box as possible resistance, and plans a limit sell at "
                              "its bottom edge, 99.40."),
                     dict(upto=27, phase=3, step=2,
                          say="Price rallies back up into the box, to 99.80. The limit sell fills at 99.40."),
                     dict(upto=27, phase=4, step=3,
                          say="The stop goes 20 cents above the box, at 100.40. The risk is 1 dollar per share, so "
                              "100 shares risks 100 dollars."),
                     dict(upto=27, phase=5, step=4,
                          say="For a short, the 2 R target is 2 dollars below the entry, at 97.40."),
                     dict(upto=31, phase=5, step=4,
                          say="In this example price fell to 97.40, a gain of 200 dollars before costs. It could just "
                              "as easily have rallied through the box. Then the loss would have been about 100 "
                              "dollars, plus costs."),
                 ]),
            dict(id="compare", chapter="Order block vs breaker", kind="compare", heading="Order block vs breaker",
                 cols=["", "Order block", "Breaker block"],
                 rows=[["Starts as", "Last candle before a move", "An order block"],
                       ["What happened", "Price moved away from it", "Price closed through it"],
                       ["Watched as", "Same side as the move", "The opposite side"],
                       ["Trapped traders", "Those who sold into it", "Those who bought the block"],
                       ["Invalid when", "Body closes through it", "Body closes back through it"]],
                 segs=[
                     dict(rows=0, say="Here's how the two compare."),
                     dict(rows=1, say="An order block is the last candle before a strong move. A breaker starts as an "
                                      "order block."),
                     dict(rows=2, say="With an order block, price moved away from it. With a breaker, price closed "
                                      "through it."),
                     dict(rows=3, say="So an order block is watched on the same side as the move. A breaker is watched "
                                      "from the opposite side."),
                     dict(rows=4, say="The story of who's trapped flips too. For a breaker, it's the traders who "
                                      "bought the failed bullish block."),
                     dict(rows=5, say="And both become invalid the same way: a candle body closing back through the "
                                      "box. Then the idea is finished."),
                 ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="Honest limits", segs=[
                dict(say="Here are the honest limits.", show=None),
                dict(say="Almost every move starts after some opposite candle. Without the break of structure "
                         "rule, you'd find an order block before every wiggle.",
                     show="Without rules, they're everywhere"),
                dict(say="Different traders mark different candles and different edges. Your results depend on "
                         "your exact rules, so write them down.", show="Different rules, different blocks"),
                dict(say="Blocks get broken and price keeps going. A breaker can fail too, and then it's just a "
                         "level that didn't hold twice.", show="Blocks and breakers both fail"),
                dict(say="The story about institutions leaving orders can't be checked from a chart. Judge the "
                         "idea by tested results, not by the story.", show="Judge results, not the story"),
                dict(say="Test on past charts, then in a demo, before real money. This is education, not "
                         "financial advice.", show="Test first. Not financial advice."),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="An order block checklist",
                 nodes=[("Break?", "Structure broken"), ("Candle?", "Last opposite"), ("Fresh?", "Untouched"),
                        ("Context?", "Trend, liquidity"), ("Plan?", "Stop beyond box")],
                 segs=[
                     dict(upto=0, say="Here's the checklist. First, did the move close beyond a swing, breaking "
                                      "structure?"),
                     dict(upto=1, say="Second, is the box drawn on the last opposite candle, with your usual edges?"),
                     dict(upto=2, say="Third, is it fresh, or has price already come back to it?"),
                     dict(upto=3, say="Fourth, the context. Does it agree with the higher timeframe trend? Did the "
                                      "move start after a liquidity sweep?"),
                     dict(upto=4, say="And fifth, the plan. An entry, a stop beyond the whole box, a size from your "
                                      "risk, and a target."),
                     dict(upto=4, note="If a body closes through it, it's not a block any more.",
                          say="Practise on past charts. Mark every block that passes your rules, and every breaker "
                              "after a failure, then record what happened when price returned."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which candle is the bullish order block?",
                          options=["The first big green candle", "The last red candle before the move",
                                   "The highest candle"], answer=1,
                          pattern=dict(path=_OB, noise=0.015, upto=14, phase=1, reveal_upto=14, reveal_phase=2,
                                       marks=[dict(kind="hline", y=0.66, x0=4, x1=14, color="muted", dashed=True,
                                                   phase=1),
                                              dict(kind="arrow", at=10, where="low", text="ORDER BLOCK", dx=5,
                                                   dy=0.14, color="accent", phase=2)])),
                     dict(text="A bullish order block fails: a body closes below it. What is it now?",
                          options=["A bearish breaker", "A fresh order block", "A bullish breaker"], answer=0,
                          tag="WHAT IS IT NOW?"),
                     dict(text="Short 99.40, stop 100.40. What is a 2R target?",
                          options=["98.40", "97.40", "96.40"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which candle is the bullish order block? A, the first big green "
                             "candle. B, the last red candle before the move. Or C, the highest candle.",
                          "The answer is B.",
                          "A bullish order block is the last down candle before the strong move up that broke "
                          "structure.") +
                       _q(1, "Question two. A bullish order block fails, and a candle body closes below it. What is it "
                             "now? A, a bearish breaker. B, a fresh order block. Or C, a bullish breaker.",
                          "The answer is A, a bearish breaker.",
                          "The failed bullish block is now watched from below, as possible resistance. That's a "
                          "bearish breaker.") +
                       _q(2, "Question three. These are example numbers. You sell short at 99.40, with a stop at "
                             "100.40. What is a 2 R target? A, 98.40. B, 97.40. Or C, 96.40.",
                          "The answer is B, 97.40.",
                          "The risk is 1 dollar. Two times 1 is 2, and for a short, 99.40 minus 2 is 97.40.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="An order block is the last opposite candle before a strong move that breaks structure.",
                     show="OB: last opposite candle before the move"),
                dict(say="Mark it with fixed edges, like open to low for a bullish block.",
                     show="Fixed edges, every time"),
                dict(say="It's invalid when a candle body closes beyond its far side.",
                     show="A body through it = invalid"),
                dict(say="A failed order block can flip into a breaker, watched from the other side.",
                     show="Breaker: a failed block, flipped"),
                dict(say="Both are interpretations, and both fail. Keep every stop beyond the box, and every loss "
                         "planned.", show="Both fail. Stop beyond the box."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll look at two more block types: Mitigation and Rejection Blocks.",
                     show="Next: Mitigation and Rejection Blocks"),
                dict(say="It's in the Smart Money and Order Flow playlist. Practise by marking ten order blocks on "
                         "past charts, with the break of structure rule.", show="Practice: mark 10 order blocks"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-46  (topics 347, 348)
    "b46_mitigation_rejection_blocks": dict(
        code="B-46", track="B", topics=[347, 348], playlist=SMART_MONEY,
        title="Mitigation and Rejection Blocks",
        titles=["Mitigation Blocks Explained for Beginners (and How They Differ from Breakers)",
                "Rejection Blocks Explained: Trading the Wick Area, Honestly",
                "Mitigation Block and Rejection Block Trades with Entry, Stop and Target"],
        thumb=("MITIGATION &", "REJECTION", "BLOCKS"), thumb_tag="SMART MONEY 6",
        thumb_setup="sr_flip", panel_tag="SMART MONEY\nlesson 6",
        level="Smart Money & Order Flow - lesson 6", seo_setup="sr_flip",
        extra_tags=["mitigation block", "rejection block", "breaker vs mitigation block", "failure swing",
                    "wick rejection", "smart money concepts for beginners", "order block types",
                    "price action for beginners"],
        hashtags=["#mitigationblock", "#rejectionblock", "#smartmoneyconcepts", "#tradingforbeginners"],
        summary=("Lesson 6 of the Smart Money & Order Flow playlist. Learn the mitigation block, the last candle of "
                 "a failed swing that didn't take the previous high or low, and how it differs from a breaker. Then "
                 "learn the rejection block, the wick area at a swing high or low. Includes a short example and a "
                 "long example with entry, stop and target, a mitigation block that fails, objective marking "
                 "rules, honest limits, a checklist and a quiz."),
        objectives=["What 'mitigation' means, in plain English",
                    "The mitigation block, step by step",
                    "Mitigation block vs breaker block",
                    "A mitigation short with example numbers, and a failure",
                    "The rejection block and its wick area, with numbers",
                    "Honest limits, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A SWING THAT FALLS SHORT", noise=0.015,
                 path=_MIT,
                 marks=[dict(kind="hline", y=0.70, x0=3, x1=14, label="HIGH", color="muted", dashed=True, phase=1),
                        dict(kind="arrow", at=11, where="high", text="FALLS SHORT", dx=5, dy=0.05,
                             color="accent", phase=1),
                        dict(kind="hline", y=0.50, x0=7, x1=16, label="LOW", color="muted", dashed=True, phase=2),
                        dict(_MIT_ZONE, phase=3)],
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's an illustrative chart. Price makes a high, pulls back, then rallies again. But "
                              "this time it falls short of the old high."),
                     dict(upto=15, phase=2,
                          say="Then it drops and closes below the last low. The buyers from that failed rally are now "
                              "losing."),
                     dict(upto=20, phase=3,
                          say="When price comes back up to where they bought, some of them may sell just to get out "
                              "near break-even. Traders call that area a mitigation block."),
                     dict(upto=20, phase=3,
                          say="In this lesson you'll learn the mitigation block, how it differs from a breaker, and a "
                              "second idea, the rejection block. Both with rules, numbers, and an honest failure."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what mitigation means, in plain English.", show="What 'mitigation' means"),
                dict(say="Then the mitigation block, step by step, and how it differs from a breaker.",
                     show="Mitigation block vs breaker"),
                dict(say="Next, a short trade example with numbers, and one that fails.",
                     show="A worked example and a failure"),
                dict(say="Then the rejection block, the wick area at a swing, with a long example.",
                     show="The rejection block, with numbers"),
                dict(say="And finally, the honest limits, a checklist and a quiz.", show="Limits, checklist, quiz"),
            ]),
            dict(id="mitigate", chapter="What 'mitigate' means", kind="cards", heading="What 'mitigate' means",
                 segs=[
                     dict(say="Let's start with the word.", show=None),
                     dict(say="To mitigate means to reduce something bad. In trading, mitigating a position means "
                              "getting out of a losing trade with a smaller loss, or at break-even.",
                          show="MITIGATE: reduce a loss, or exit near break-even"),
                     dict(say="Picture traders who bought a rally, then watched price fall well below their entry. "
                              "Many of them just want their money back.", show="Trapped buyers want out"),
                     dict(say="If price returns to their entry, some of them sell to exit. That selling can slow or "
                              "stop the rally, at least for a while.", show="Their exits can add selling"),
                     dict(say="That's the theory behind the mitigation block. It's a story about trapped traders, "
                              "and like every story in this section, a chart can't prove it.",
                          show="A story about trapped traders, not proof"),
                 ]),
            dict(id="define", chapter="The mitigation block", kind="cards", heading="The mitigation block", segs=[
                dict(say="Now the definition used in this course.", show=None),
                dict(say="A bearish mitigation block forms when price makes a high, then a lower high that fails "
                         "to reach it, and then closes below the swing low between them.",
                     show="High, lower high, then a close below the low"),
                dict(say="The block is the last up candle of that failed lower high, marked from its open up to "
                         "its high.", show="BLOCK: last up candle of the failed swing"),
                dict(say="A bullish mitigation block is the mirror: a low, a higher low that fails to go lower, "
                         "then a close above the swing high.", show="Bullish: low, higher low, close above"),
                dict(say="The key word is failed. The swing didn't take the old high, so the liquidity above it "
                         "was never swept.", show="The old high was NOT taken"),
            ]),
            dict(id="mit_chart", chapter="Mitigation, step by step", kind="pattern", noise=0.015, path=_MIT,
                 panel=["A high", "Lower high", "Close below low", "Mark the block", "Price returns"],
                 marks=[dict(kind="hline", y=0.70, x0=3, x1=14, label="HIGH", color="muted", dashed=True, phase=1),
                        dict(kind="point", at=11, where="high", label="LOWER HIGH", phase=2),
                        dict(kind="hline", y=0.50, x0=7, x1=16, label="SWING LOW", color="muted", dashed=True,
                             phase=3),
                        dict(_MIT_ZONE, phase=4),
                        dict(kind="arrow", at=19, where="high", text="BACK TO THE BLOCK", dx=4, dy=0.10,
                             color="down", phase=5)],
                 segs=[
                     dict(upto=9, phase=1, step=0,
                          say="Here it is step by step, on an illustrative chart. Price makes a high, then pulls "
                              "back to a swing low."),
                     dict(upto=12, phase=2, step=1,
                          say="The next rally stops below the old high. That's a lower high, a failed swing."),
                     dict(upto=15, phase=3, step=2,
                          say="Then price drops and a candle closes below the swing low. Structure has broken to the "
                              "downside."),
                     dict(upto=15, phase=4, step=3,
                          say="Now mark the last up candle of the failed rally, from its open to its high. That box is "
                              "the bearish mitigation block."),
                     dict(upto=20, phase=5, step=4,
                          say="Later, price rallies back up into the box. This is where trapped buyers might exit, and "
                              "where some traders look for a short."),
                 ]),
            dict(id="vs_breaker", chapter="Mitigation vs breaker", kind="compare",
                 heading="Mitigation block vs breaker", cols=["", "Breaker block", "Mitigation block"],
                 rows=[["The swing", "Took the old high first", "Fell short of the old high"],
                       ["Liquidity", "Swept above the high", "Not swept"],
                       ["Then", "Closes below the swing low", "Closes below the swing low"],
                       ["The block", "The failed order block", "Last up candle of the failed swing"],
                       ["Watched as", "Resistance, from below", "Resistance, from below"]],
                 segs=[
                     dict(rows=0, say="These two get confused a lot, so here they are side by side, in the bearish "
                                      "version."),
                     dict(rows=1, say="The swing. With a breaker, price first takes the old high, making a higher high. "
                                      "With a mitigation block, the swing falls short of the old high."),
                     dict(rows=2, say="So with a breaker, the buy-side liquidity above the high was swept. With a "
                                      "mitigation block, it wasn't."),
                     dict(rows=3, say="After that, both close below the swing low. Structure breaks the same way."),
                     dict(rows=4, say="The box. For a breaker, the failed order block. For a mitigation block, the "
                                      "last up candle of the failed swing."),
                     dict(rows=5, say="And both are watched the same way, as possible resistance when price returns "
                                      "from below. The difference is only in how the swing failed."),
                 ]),
            dict(id="mark", chapter="Marking it objectively", kind="flow", heading="Marking a mitigation block",
                 nodes=[("High", "Swing rule"), ("Lower high", "Old high untaken"), ("Break", "Close below low"),
                        ("Box", "Open to high"), ("Status", "Untouched?")],
                 segs=[
                     dict(upto=0, say="Here's the routine for the bearish version. First, mark a swing high with your "
                                      "usual swing rule."),
                     dict(upto=1, say="Second, a lower high must form, and it must not trade above the first high. If "
                                      "it does, you're looking at a possible breaker instead."),
                     dict(upto=2, say="Third, a candle must close below the swing low between the two highs."),
                     dict(upto=3, say="Fourth, box the last up candle of the lower high, from its open to its high."),
                     dict(upto=4, say="Fifth, check it's untouched. The first return is the one traders usually "
                                      "watch."),
                     dict(upto=4, note="No close below the low, no mitigation block.",
                          say="Invalid when a candle body closes above the top of the box."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015, path=_MIT,
                 panel=["Block 100.80-101.40", "Back into it", "Sell 100.80", "Stop 101.60", "Target 99.20 (2R)"],
                 marks=[dict(kind="hline", y=0.70, x0=3, x1=14, label="HIGH 102.00", color="muted", dashed=True,
                             phase=1),
                        dict(kind="hline", y=0.50, x0=7, x1=16, label="LOW 100.00", color="muted", dashed=True,
                             phase=1),
                        dict(_MIT_ZONE, phase=1),
                        dict(kind="hline", y=0.58, x0=19, label="SELL 100.80", color="entry", phase=3),
                        dict(kind="hline", y=0.66, x0=19, label="STOP 101.60", color="stop", phase=4),
                        dict(kind="hline", y=0.42, x0=19, label="TARGET 99.20", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=15, phase=1, step=0,
                          say="Now example numbers, made up for teaching, not a real trade. The high is 102.00, and "
                              "the lower high stops at 101.40. Then price closes below the low at 100.00."),
                     dict(upto=19, phase=2, step=1,
                          say="The last up candle of the lower high opened at 100.80. So the block runs from 100.80 to "
                              "101.40. The trader plans a limit sell at its bottom edge, 100.80."),
                     dict(upto=20, phase=3, step=2,
                          say="Price rallies back into the block, to 101.10, and the order fills at 100.80."),
                     dict(upto=20, phase=4, step=3,
                          say="The stop goes 20 cents above the block, at 101.60. The risk is 80 cents per share. With "
                              "100 shares, that's 80 dollars at risk."),
                     dict(upto=20, phase=5, step=4,
                          say="The 2 R target is two times 80 cents below the entry: 1.60, so 99.20."),
                     dict(upto=25, phase=5, step=4,
                          say="In this example price fell to 99.20, a gain of 160 dollars before costs. If it had "
                              "rallied to 101.60, the loss would have been about 80 dollars, plus costs."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.015, path=_MIT_FAIL,
                 marks=[dict(kind="hline", y=0.70, x0=3, x1=14, label="HIGH", color="muted", dashed=True, phase=1),
                        dict(_MIT_ZONE, phase=1),
                        dict(kind="hline", y=0.58, x0=19, x1=26, label="SELL", color="entry", phase=2),
                        dict(kind="hline", y=0.66, x0=19, x1=26, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=23, where="high", text="STOPPED", dx=-5, dy=0.06, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=19, phase=1, label="SAME SETUP",
                          say="Now an honest example of the same setup failing. Illustrative only. A lower high, a "
                              "close below the low, and price coming back to the block."),
                     dict(upto=20, phase=2, label="SELL, STOP ABOVE",
                          say="The limit sell fills at the bottom of the block, with the stop above it."),
                     dict(upto=24, phase=3, label="STRAIGHT THROUGH",
                          say="But the trapped buyers aren't the only ones there. New buyers push price up through "
                              "the block, and the stop is hit."),
                     dict(upto=27, phase=3, label="NEW HIGHS",
                          say="Price goes on to take the old high. The block failed, the planned loss was 1 R, and "
                              "there's nothing more to do with this idea."),
                 ]),
            dict(id="rejection", chapter="The rejection block", kind="cards", heading="The rejection block", segs=[
                dict(say="Now the second idea in this lesson: the rejection block.", show=None),
                dict(say="A rejection block is the wick area of the candle that made a swing high or a swing low. "
                         "Long wicks show price went there and was pushed back.",
                     show="REJECTION BLOCK: the wick area at a swing"),
                dict(say="For a bullish rejection block at a swing low, mark from the wick's low up to the bottom "
                         "of the candle's body.", show="Bullish: wick low up to the body"),
                dict(say="For a bearish one at a swing high, mark from the top of the body up to the wick's high.",
                     show="Bearish: body top up to the wick high"),
                dict(say="The idea is that if price returns into that wick area, it may be rejected again. If it "
                         "closes beyond the wick's extreme, the idea has failed.",
                     show="Back into the wick? Beyond it? Failed."),
            ]),
            dict(id="rej_anatomy", chapter="Wicks at a swing low", kind="anatomy", heading="Bullish rejection block",
                 candles=[dict(o=0.82, h=0.86, l=0.55, c=0.60, name="1"),
                          dict(o=0.60, h=0.66, l=0.18, c=0.56, name="LOW"),
                          dict(o=0.56, h=0.82, l=0.50, c=0.78, name="3")],
                 segs=[
                     dict(upto=1, tags=[],
                          say="Here are three big illustrative candles. Price falls into a low."),
                     dict(upto=2, tags=["1:lower wick"],
                          say="The middle candle makes the swing low. Look at its long lower wick. Price dipped far "
                              "below the body, and buyers pushed it back up."),
                     dict(upto=3, tags=["1:low", "1:body"],
                          say="The rejection block runs from the wick's low up to the bottom of the body. That's the "
                              "area price was rejected from."),
                     dict(upto=3, tags=["1:low", "1:body"],
                          say="The stop for a long idea usually goes just below the wick's low. That's the line that "
                              "says the rejection didn't hold."),
                 ]),
            dict(id="rej_mark", chapter="Marking a rejection block", kind="flow",
                 heading="Marking a rejection block",
                 nodes=[("Swing", "Swing rule"), ("Wick", "Long vs body"), ("Box", "Wick to body"),
                        ("Return", "Into the wick"), ("Invalid", "Close beyond")],
                 segs=[
                     dict(upto=0, say="Here's a routine for the bullish version. First, find a swing low with your "
                                      "usual swing rule."),
                     dict(upto=1, say="Second, check the wick. One simple rule: the lower wick must be at least as "
                                      "long as the candle's body. A short wick isn't much of a rejection."),
                     dict(upto=2, say="Third, draw the box from the wick's low up to the bottom of the body."),
                     dict(upto=3, say="Fourth, wait for price to come back into the wick area. Many traders then want "
                                      "a candle to close back up before they act."),
                     dict(upto=4, say="Fifth, the idea is invalid if a candle closes below the wick's low. That's also "
                                      "where the stop goes, with a small buffer."),
                     dict(upto=4, note="The wick's extreme is the line in the sand.",
                          say="For a bearish rejection block at a swing high, flip every step: the upper wick, from "
                              "the top of the body up to the wick's high."),
                 ]),
            dict(id="rej_worked", chapter="Rejection example", kind="pattern", fixed=True, noise=0.01, path=_REJ,
                 panel=["Wick low 49.60", "Back into the wick", "Buy 50.00", "Stop 49.55", "Target 50.90 (2R)"],
                 marks=[dict(_REJ_ZONE, phase=1),
                        dict(kind="point", at=9, where="low", label="49.60", phase=1, until=4),
                        dict(kind="point", at=17, where="low", label="49.65", phase=2, until=4),
                        dict(kind="hline", y=0.50, x0=18, label="BUY 50.00", color="entry", phase=3),
                        dict(kind="hline", y=0.41, x0=18, label="STOP 49.55", color="stop", phase=4),
                        dict(kind="hline", y=0.68, x0=18, label="TARGET 50.90", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=13, phase=1, step=0,
                          say="Now a long example with made-up teaching numbers, not a real trade. The swing low "
                              "candle's wick dips to 49.60. The wick area is the rejection block."),
                     dict(upto=18, phase=2, step=1,
                          say="Later, price comes back down into the wick area, to 49.65, but doesn't go below the "
                              "wick's low."),
                     dict(upto=19, phase=3, step=2,
                          say="The next candle closes higher, at 50.00. The trader buys there, at 50.00."),
                     dict(upto=19, phase=4, step=3,
                          say="The stop goes 5 cents below the wick's low, at 49.55. The risk is 45 cents per share. "
                              "Risking 90 dollars, that's 200 shares."),
                     dict(upto=19, phase=5, step=4,
                          say="The 2 R target is two times 45 cents, 90 cents above the entry, so 50.90."),
                     dict(upto=29, phase=5, step=4,
                          say="In this example price rallied to 50.90, a gain of 180 dollars before costs. Had it "
                              "dropped to 49.55, the loss would have been about 90 dollars, plus costs."),
                 ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="Honest limits", segs=[
                dict(say="Here are the honest limits of both ideas.", show=None),
                dict(say="The stories about trapped buyers and rejected prices can't be seen on a chart. Only the "
                         "shapes can.", show="Stories can't be seen. Shapes can."),
                dict(say="Definitions vary a lot between educators. Some swap the names, or add extra rules. Use "
                         "one written definition, and test that.", show="Definitions vary. Write yours down."),
                dict(say="Blocks get broken and price keeps going, like in the failed example. A good-looking "
                         "block can fail on the very first touch.", show="Blocks fail, even on the first touch"),
                dict(say="Wick areas are often small, so the stop is tight. Tight stops get hit by normal noise "
                         "more often.", show="Small zones, tight stops, more noise"),
                dict(say="Test on past charts, then in a demo, before real money. This is education, not financial "
                         "advice.", show="Test first. Not financial advice."),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A block checklist",
                 nodes=[("Type?", "Mitigation or wick"), ("Rules?", "All conditions met"), ("Fresh?", "First return"),
                        ("Context?", "Trend, liquidity"), ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's the checklist. First, which block is it? A mitigation block from a "
                                      "failed swing, or a rejection block at a wick?"),
                     dict(upto=1, say="Second, are all the conditions met? For a mitigation block, the old high "
                                      "untaken and a close below the low."),
                     dict(upto=2, say="Third, is this the first return to the block?"),
                     dict(upto=3, say="Fourth, the context. Does it agree with the higher timeframe? Is there "
                                      "liquidity to aim for on the other side?"),
                     dict(upto=4, say="And fifth, the plan. An entry rule, a stop beyond the block, a size from your "
                                      "risk, and a target."),
                     dict(upto=4, note="All five, or no trade.",
                          say="Practise on past charts. Label every failed swing as a breaker or a mitigation block, "
                              "and note what price did on the first return."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The lower high failed to reach the old high, then price closed below the low. Which "
                               "block is this?", options=["A breaker block", "A mitigation block",
                                                         "A rejection block"], answer=1,
                          pattern=dict(path=_MIT, noise=0.015, upto=15, phase=1, reveal_upto=15, reveal_phase=2,
                                       marks=[dict(kind="hline", y=0.70, x0=3, x1=14, color="muted", dashed=True,
                                                   phase=1),
                                              dict(kind="hline", y=0.50, x0=7, x1=16, color="muted", dashed=True,
                                                   phase=1),
                                              dict(_MIT_ZONE, phase=2)])),
                     dict(text="Where does a bullish rejection block sit?",
                          options=["From the wick low up to the body", "Above the swing high",
                                   "In the middle of the range"], answer=0, tag="THE WICK AREA"),
                     dict(text="Short 100.80, stop 101.60. What is a 2R target?",
                          options=["100.00", "99.20", "98.40"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The lower high failed to reach the old high, and then price "
                             "closed below the low. Which block is this? A, a breaker block. B, a mitigation block. Or "
                             "C, a rejection block.",
                          "The answer is B, a mitigation block.",
                          "The swing failed without taking the old high, so the liquidity above it wasn't swept. "
                          "That's a mitigation block, not a breaker.") +
                       _q(1, "Question two. Where does a bullish rejection block sit? A, from the wick low up to the "
                             "body. B, above the swing high. Or C, in the middle of the range.",
                          "The answer is A.",
                          "A bullish rejection block is the lower wick area of the candle that made the swing low.") +
                       _q(2, "Question three. These are example numbers. You sell short at 100.80, with a stop at "
                             "101.60. What is a 2 R target? A, 100.00. B, 99.20. Or C, 98.40.",
                          "The answer is B, 99.20.",
                          "The risk is 80 cents. Two times 80 cents is 1.60, and 100.80 minus 1.60 is 99.20.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="To mitigate means to reduce a loss. The theory is about trapped traders exiting near "
                         "break-even.", show="Mitigate: exit with a smaller loss"),
                dict(say="A mitigation block is the last candle of a failed swing that didn't take the old high or "
                         "low, after a break of structure.", show="Failed swing, old high untaken"),
                dict(say="A breaker took the old high first. A mitigation block didn't.",
                     show="Breaker swept it. Mitigation didn't."),
                dict(say="A rejection block is the wick area at a swing, with the stop beyond the wick.",
                     show="Rejection block: the wick area"),
                dict(say="All of these are interpretations, and they fail. Keep every loss planned and small.",
                     show="Interpretations. Keep losses small."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll look closely at the fast moves that create all these blocks and "
                         "gaps: Displacement and Imbalance.", show="Next: Displacement and Imbalance"),
                dict(say="It's in the Smart Money and Order Flow playlist. Practise by finding ten failed swings on "
                         "past charts, and labelling each one.", show="Practice: label 10 failed swings"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
}
