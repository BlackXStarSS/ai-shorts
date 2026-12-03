"""lessons_part_b1.py - B-04, B-05, B-06, B-07, B-08, B-09 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

# ---------------------------------------------------------------- shared waypoint paths (illustrative only)
# A clean uptrend: swing low, then higher highs (HH) and higher lows (HL). dir="bear" mirrors it into a downtrend.
UPTREND = [[0, 0.26], [2, 0.14], [6, 0.40], [9, 0.27], [13, 0.55], [16, 0.41], [20, 0.70], [23, 0.56],
           [27, 0.86], [30, 0.74], [32, 0.80]]
UPTREND_MARKS = [
    dict(kind="point", at=6, where="high", label=["HIGH", "LOW"], phase=2),
    dict(kind="point", at=13, where="high", label=["HH", "LL"], phase=2),
    dict(kind="point", at=20, where="high", label=["HH", "LL"], phase=2),
    dict(kind="point", at=27, where="high", label=["HH", "LL"], phase=2),
    dict(kind="point", at=2, where="low", label=["LOW", "HIGH"], phase=3),
    dict(kind="point", at=9, where="low", label=["HL", "LH"], phase=3),
    dict(kind="point", at=16, where="low", label=["HL", "LH"], phase=3),
    dict(kind="point", at=23, where="low", label=["HL", "LH"], phase=3),
    dict(kind="point", at=30, where="low", label=["HL", "LH"], phase=3),
    dict(kind="hline", y=0.74, x0=29, label=["LAST HIGHER LOW", "LAST LOWER HIGH"], dashed=True, phase=4),
]
# An uptrend that stops making higher highs, then breaks its last higher low.
TREND_BREAK = [[0, 0.22], [3, 0.10], [7, 0.40], [10, 0.28], [14, 0.60], [17, 0.45], [21, 0.74], [24, 0.54],
               [27, 0.66], [31, 0.36], [33, 0.42]]
# Swings in a sideways range: no clear sequence of higher or lower swings.
SWINGS = [[0, 0.45], [3, 0.28], [7, 0.70], [11, 0.33], [15, 0.64], [19, 0.24], [23, 0.58], [25, 0.50]]
RANGE_PATH = [[0, 0.50], [3, 0.30], [7, 0.70], [11, 0.31], [15, 0.68], [19, 0.29], [23, 0.71], [27, 0.32],
              [30, 0.52]]
# B-05: wide swings that get tighter and tighter (compression), then a fast move up (expansion).
COIL = [[0, 0.12], [6, 0.72], [10, 0.34], [14, 0.66], [17, 0.42], [20, 0.61], [22, 0.47], [24, 0.58], [26, 0.50],
        [28, 0.555], [29, 0.52], [32, 0.90], [34, 0.86]]
COIL_MARKS = [
    dict(kind="seg", x0=6, y0=0.72, x1=30, y1=0.54, color="level", phase=2),
    dict(kind="seg", x0=10, y0=0.34, x1=30, y1=0.53, color="level", phase=2),
    dict(kind="text", x=10, y=0.82, text="WIDE SWINGS", color="muted", phase=3),
    dict(kind="text", x=27, y=0.67, text="TIGHT", color="accent", phase=3),
    dict(kind="arrow", at=32, where="high", text="EXPANSION", dx=5.5, dy=-0.12, color="up", phase=4),
]
# B-05: a strong move, a sideways pause (consolidation), then the move continues.
CONSOL = [[0, 0.10], [6, 0.60], [9, 0.46], [12, 0.62], [15, 0.47], [18, 0.61], [21, 0.46], [24, 0.62], [27, 0.48],
          [30, 0.85], [32, 0.82]]
# B-05: compression, a break up that fails, then a fast move down.
COIL_FAIL = [[0, 0.62], [4, 0.30], [8, 0.72], [12, 0.40], [16, 0.66], [19, 0.46], [22, 0.61], [25, 0.50],
             [27, 0.57], [29, 0.53], [31, 0.68], [33, 0.52], [36, 0.22], [38, 0.26]]
# B-06: a range breakout that never comes back for a retest.
RUNAWAY = [[0, 0.30], [3, 0.50], [6, 0.32], [9, 0.50], [12, 0.31], [15, 0.50], [18, 0.33], [20, 0.47],
           [22, 0.62], [25, 0.75], [26, 0.71], [29, 0.88], [31, 0.85]]
# B-07: an uptrend whose pullbacks stop near the previous swing high (old high = new support).
PULL = [[0, 0.15], [5, 0.45], [9, 0.33], [14, 0.62], [18, 0.47], [23, 0.80], [27, 0.66], [31, 0.92], [33, 0.88]]
# B-07: a normal-looking pullback that turns into a break of structure.
PULL_FAIL = [[0, 0.20], [5, 0.50], [9, 0.36], [14, 0.70], [18, 0.52], [22, 0.80], [26, 0.62], [28, 0.70],
             [33, 0.30], [35, 0.34]]
# B-08: a range under resistance (0.60), a break above that closes outside, then a reversal back down.
# dir="bear" mirrors it into a bear trap below support (0.40).
TRAP = [[0, 0.35], [3, 0.60], [6, 0.38], [9, 0.60], [12, 0.37], [15, 0.60], [18, 0.40], [21, 0.58], [22, 0.67],
        [23, 0.70], [25, 0.58], [28, 0.36], [31, 0.22], [33, 0.26]]
TRAP_MARKS = [
    dict(kind="hline", y=0.60, x0=2, label=["RESISTANCE", "SUPPORT"], dashed=True, phase=1),
    dict(kind="arrow", at=23, where="high", text=["BREAKOUT?", "BREAKDOWN?"], dx=-6.0, dy=-0.05, color="accent",
         phase=2),
    dict(kind="text", x=29, y=0.70, text=["TRAPPED BUYERS", "TRAPPED SELLERS"], color="stop", phase=3),
    dict(kind="text", x=36.5, y=0.30, text=["SELL-OFF", "SQUEEZE UP"], color="accent", phase=4),
]
# B-09: an uptrend whose breaks of the swing highs are breaks of structure (BOS) in the trend direction.
BOS_MARKS = [
    dict(kind="seg", x0=6, y0=0.40, x1=12, y1=0.40, color="level", dashed=True, phase=2),
    dict(kind="text", x=9, y=0.445, text=["BOS", "BOS"], color="accent", size=22, phase=2),
    dict(kind="seg", x0=13, y0=0.55, x1=19, y1=0.55, color="level", dashed=True, phase=3),
    dict(kind="text", x=16.5, y=0.595, text=["BOS", "BOS"], color="accent", size=22, phase=3),
    dict(kind="seg", x0=20, y0=0.70, x1=26, y1=0.70, color="level", dashed=True, phase=3),
    dict(kind="text", x=23.5, y=0.745, text=["BOS", "BOS"], color="accent", size=22, phase=3),
]
# B-09: uptrend -> first break of the last higher low (CHoCH) -> lower high -> break in the new direction (BOS).
REV = [[0, 0.30], [3, 0.18], [7, 0.46], [10, 0.34], [14, 0.66], [17, 0.52], [21, 0.84], [26, 0.42], [30, 0.64],
       [34, 0.24], [36, 0.29]]
REV_MARKS = [
    dict(kind="point", at=14, where="high", label=["HH", "LL"], phase=2),
    dict(kind="point", at=21, where="high", label=["HH", "LL"], phase=2),
    dict(kind="point", at=10, where="low", label=["HL", "LH"], phase=2),
    dict(kind="point", at=17, where="low", label=["HL", "LH"], phase=2),
    dict(kind="seg", x0=17, y0=0.52, x1=26, y1=0.52, color="accent", dashed=True, phase=3),
    dict(kind="text", x=20, y=0.47, text=["CHoCH", "CHoCH"], color="accent", phase=3),
    dict(kind="point", at=30, where="high", label=["LH", "HL"], color="accent", phase=4),
    dict(kind="seg", x0=26, y0=0.42, x1=34, y1=0.42, color="down", dashed=True, phase=5),
    dict(kind="text", x=28.5, y=0.37, text=["BOS", "BOS"], color="down", phase=5),
    dict(kind="point", at=34, where="low", label=["LL", "HH"], color="down", phase=5),
]
# B-09: a CHoCH that fails - the uptrend recovers and makes a new higher high.
FAKE_CHOCH = [[0, 0.25], [3, 0.14], [7, 0.42], [10, 0.30], [14, 0.62], [17, 0.48], [21, 0.76], [25, 0.42],
              [29, 0.70], [31, 0.62], [34, 0.90], [36, 0.86]]

LESSONS = {
    # ------------------------------------------------------------------ B-04  (topics 214-218)
    "b04_market_structure": dict(
        code="B-04", track="B", topics=[214, 215, 216, 217, 218], playlist=PRICE_ACTION,
        title="Market Structure: Highs, Lows and Swings",
        titles=["Market Structure Explained: Higher Highs, Higher Lows, Lower Highs, Lower Lows",
                "How to Read Market Structure and Swing Points (Full Beginner Lesson)",
                "Market Structure for Beginners: Swing Highs, Swing Lows and the Trend"],
        thumb=("MARKET", "STRUCTURE", "EXPLAINED"), thumb_tag="FULL LESSON",
        thumb_setup="structure", panel_tag="PRICE ACTION\nlesson 4",
        level="Price Action Masterclass - lesson 4", seo_setup="structure",
        extra_tags=["market structure", "higher highs higher lows", "lower highs lower lows", "swing highs and lows",
                    "how to read market structure", "uptrend and downtrend", "trend structure trading",
                    "price action for beginners"],
        hashtags=["#marketstructure", "#priceaction", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 4 of the Price Action Masterclass. Learn what market structure is, how to find swing "
                 "highs and swing lows, and how higher highs, higher lows, lower highs and lower lows show you "
                 "the trend. Includes an uptrend, a downtrend and a range, a worked example with example "
                 "numbers, what it looks like when structure starts to break, common mistakes and a quiz."),
        objectives=["What market structure is, and why traders read it",
                    "How to find swing highs and swing lows",
                    "Higher highs and higher lows in an uptrend",
                    "Lower highs and lower lows in a downtrend",
                    "Ranges, and a worked example with example numbers",
                    "When structure starts to break, mistakes and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=UPTREND, marks=UPTREND_MARKS[:9],
                 heading="AN UPTREND, STEP BY STEP", segs=[
                     dict(upto=14, phase=1,
                          say="Is this market going up, going down, or going nowhere? It sounds like a simple "
                              "question, but many beginners get it wrong."),
                     dict(upto=33, phase=1,
                          say="You don't need an indicator to answer it. The answer is already on the chart, in "
                              "the highs and the lows that price leaves behind."),
                     dict(upto=33, phase=3,
                          say="Traders call this market structure. Here, each high is higher than the last, and "
                              "each low is higher than the last. That's an uptrend."),
                     dict(upto=33, phase=3,
                          say="In this lesson you'll learn how to find swing highs and swing lows, how to label "
                              "them, and how to read the trend from them, on any chart and any timeframe."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what market structure is, and why almost every price action trader reads it.",
                     show="What market structure is"),
                dict(say="Second, how to find swing highs and swing lows, the turning points that structure is "
                         "built from.", show="Swing highs and swing lows"),
                dict(say="Then the four labels: higher highs and higher lows in an uptrend, lower highs and lower "
                         "lows in a downtrend.", show="HH, HL, LH and LL"),
                dict(say="We'll look at ranges, where there is no clear structure, and work through an example "
                         "with simple example numbers.", show="Ranges, plus a worked example"),
                dict(say="And finally, what it looks like when structure starts to break, the common mistakes, "
                         "and a short quiz.", show="When structure breaks, mistakes, a quiz"),
            ]),
            dict(id="what", chapter="What is market structure?", kind="cards", heading="What is market structure?",
                 segs=[
                     dict(say="Let's start with the idea.", show=None),
                     dict(say="Price never moves in a straight line. It moves in waves: up a little, down a little, "
                              "then up again.", show="Price moves in waves, not straight lines"),
                     dict(say="Every wave leaves a turning point behind. A turning point at the top is a swing "
                              "high. A turning point at the bottom is a swing low.",
                          show="Each wave leaves a swing high or swing low"),
                     dict(say="Market structure is simply the pattern those swing points make, when you compare "
                              "each one with the one before it.", show="STRUCTURE: how each swing compares"),
                     dict(say="Is each high higher than the last? Is each low higher than the last? Or are they "
                              "getting lower? Those two questions tell you the trend.",
                          show="Higher or lower than the last one?"),
                     dict(say="Structure matters because it tells you which side is in control. Buyers push the "
                              "swings up. Sellers push them down.", show="It shows who is in control"),
                     dict(say="And it's the base for many later lessons: pullbacks, breakouts, and trend reversals "
                              "all start with reading the swings.", show="The base for pullbacks, breaks, reversals"),
                 ]),
            dict(id="swings", chapter="Swing highs and swing lows", kind="pattern", path=SWINGS,
                 heading="SWING HIGHS AND SWING LOWS",
                 marks=[dict(kind="point", at=7, where="high", label="SWING HIGH", phase=2),
                        dict(kind="point", at=15, where="high", label="SWING HIGH", phase=2),
                        dict(kind="point", at=23, where="high", label="SWING HIGH", phase=2),
                        dict(kind="point", at=3, where="low", label="SWING LOW", phase=3),
                        dict(kind="point", at=11, where="low", label="SWING LOW", phase=3),
                        dict(kind="point", at=19, where="low", label="SWING LOW", phase=3)],
                 segs=[
                     dict(upto=26, phase=1,
                          say="Here's an illustrative example chart, made from made-up data. Price swings up and "
                              "down several times."),
                     dict(upto=26, phase=2,
                          say="A swing high is a candle whose high sticks up above the candles around it. Price "
                              "rose to it, then turned down. The circles mark the clear ones."),
                     dict(upto=26, phase=3,
                          say="A swing low is the opposite: a candle whose low sits below the candles around it. "
                              "Price fell to it, then turned back up."),
                     dict(upto=26, phase=3,
                          say="A common rule is that a swing high needs at least two lower highs on each side of "
                              "it. A swing low needs at least two higher lows on each side."),
                     dict(upto=26, phase=3,
                          say="Notice the tiny wiggles in between. Most traders ignore them, and only count the "
                              "clear, obvious turns that anyone could spot."),
                     dict(upto=26, phase=3,
                          say="One more detail: you can only confirm a swing after a few more candles have formed. "
                              "The newest turn on the chart is never certain yet."),
                 ]),
            dict(id="uptrend", chapter="Higher highs and higher lows", kind="pattern", path=UPTREND,
                 marks=UPTREND_MARKS, heading="UPTREND: HH + HL", segs=[
                     dict(upto=12, phase=1,
                          say="Now let's label swings in an uptrend. This is another illustrative example. Price "
                              "makes a low, then rallies to a first high."),
                     dict(upto=33, phase=1,
                          say="From there, price keeps climbing in waves: a rally, a pullback, then another rally."),
                     dict(upto=33, phase=2,
                          say="Each new rally pushes above the previous swing high. Each one is a higher high, "
                              "written H H."),
                     dict(upto=33, phase=3,
                          say="Each pullback stops above the previous swing low. Each one is a higher low, written "
                              "H L. Buyers step in earlier every time."),
                     dict(upto=33, phase=3,
                          say="Higher highs and higher lows together are the definition of an uptrend. You need "
                              "both. A single higher high on its own is not enough."),
                     dict(upto=33, phase=4,
                          say="Now look at the dashed line. That's the last higher low. As long as price stays "
                              "above it, the uptrend structure is still in place."),
                     dict(upto=33, phase=4,
                          say="If price closed below it, the pattern of higher lows would be broken. That doesn't "
                              "mean the trend has reversed, but it's the first serious warning."),
                 ]),
            dict(id="downtrend", chapter="Lower highs and lower lows", kind="pattern", path=UPTREND, dir="bear",
                 marks=UPTREND_MARKS, heading="DOWNTREND: LH + LL", segs=[
                     dict(upto=12, phase=1,
                          say="A downtrend is the same picture, flipped upside down. Price makes a high, then drops "
                              "to a first low."),
                     dict(upto=33, phase=1,
                          say="Then it keeps falling in waves: a drop, a bounce, then another drop."),
                     dict(upto=33, phase=2,
                          say="Each new drop pushes below the previous swing low. Each one is a lower low, written "
                              "L L."),
                     dict(upto=33, phase=3,
                          say="Each bounce stops below the previous swing high. Each one is a lower high, written "
                              "L H. Sellers step in earlier every time."),
                     dict(upto=33, phase=3,
                          say="Lower highs and lower lows together are the definition of a downtrend."),
                     dict(upto=33, phase=4,
                          say="Here the key level is the last lower high. While price stays below it, sellers are "
                              "still in control of the structure."),
                     dict(upto=33, phase=4,
                          say="A close above it would be the first warning that the downtrend is weakening."),
                 ]),
            dict(id="compare", chapter="Uptrend, downtrend or range", kind="compare",
                 heading="Uptrend, downtrend or range",
                 cols=["", "Uptrend", "Downtrend", "Range"],
                 rows=[["Highs", "Higher highs", "Lower highs", "About the same"],
                       ["Lows", "Higher lows", "Lower lows", "About the same"],
                       ["In control", "Buyers", "Sellers", "Neither side"],
                       ["Key level", "Last higher low", "Last lower high", "Range high and low"],
                       ["Many traders", "Look for buys", "Look for sells", "Wait, or trade the edges"]],
                 segs=[
                     dict(rows=0, say="So every market is in one of three states. Here they are side by side."),
                     dict(rows=1, say="The highs. Rising in an uptrend, falling in a downtrend, and roughly level in a "
                                      "range."),
                     dict(rows=2, say="The lows. The same story. Rising, falling, or roughly level."),
                     dict(rows=3, say="Who's in control. Buyers in an uptrend, sellers in a downtrend, and neither side "
                                      "in a range."),
                     dict(rows=4, say="The key level to watch. In an uptrend, the last higher low. In a downtrend, the "
                                      "last lower high. In a range, its top and bottom."),
                     dict(rows=5, say="And what many traders do. In an uptrend, they mostly look for buys. In a "
                                      "downtrend, mostly sells. In a range, they wait, or trade the edges carefully."),
                     dict(rows=5, say="This doesn't tell you when to enter. It tells you which direction to favour, "
                                      "and which direction is fighting the market."),
                 ]),
            dict(id="range", chapter="When there is no trend", kind="pattern", path=RANGE_PATH,
                 heading="A RANGE: NO CLEAR STRUCTURE",
                 marks=[dict(kind="zone", y0=0.66, y1=0.72, label="RANGE HIGH", phase=2),
                        dict(kind="zone", y0=0.28, y1=0.34, label="RANGE LOW", phase=2),
                        dict(kind="point", at=15, where="high", label="LH", phase=3),
                        dict(kind="point", at=23, where="high", label="HH", phase=3),
                        dict(kind="point", at=11, where="low", label="HL", phase=3),
                        dict(kind="point", at=19, where="low", label="LL", phase=3)],
                 segs=[
                     dict(upto=31, phase=1,
                          say="Not every chart is trending. In this illustrative example, price keeps swinging up "
                              "and down between the same two areas."),
                     dict(upto=31, phase=2,
                          say="The highs are roughly level, and so are the lows. That's a range, which you met in "
                              "the support and resistance lesson."),
                     dict(upto=31, phase=3,
                          say="If you try to label these swings, you get a mix: a lower high, then a higher high, "
                              "a higher low, then a lower low. There's no clean sequence."),
                     dict(upto=31, phase=3,
                          say="A mixed sequence like this is the chart telling you that neither side is in charge. "
                              "Trend trades inside it get stopped out often."),
                     dict(upto=31, phase=3,
                          say="It's perfectly fine to call a chart unclear and move on. Not every chart needs a "
                              "trade."),
                 ]),
            dict(id="example", chapter="Worked example", kind="compare", fixed=True,
                 heading="Worked example (example numbers)",
                 cols=["Swing", "Price", "Compared with", "Label"],
                 rows=[["Swing low", "$100", "the start", "First low"],
                       ["Swing high", "$110", "the start", "First high"],
                       ["Swing low", "$104", "above $100", "Higher low"],
                       ["Swing high", "$115", "above $110", "Higher high"],
                       ["Swing low", "$108", "above $104", "Higher low"],
                       ["Swing high", "$113", "below $115", "Lower high"]],
                 segs=[
                     dict(rows=0, say="Let's label a sequence of swings together, using simple example numbers. "
                                      "These are not real prices."),
                     dict(rows=2, say="Price makes a swing low at one hundred dollars, then rallies to a swing high "
                                      "at one hundred and ten. These are our starting points."),
                     dict(rows=3, say="The next pullback stops at one hundred and four. That's above one hundred, so "
                                      "it's a higher low."),
                     dict(rows=4, say="The next rally reaches one hundred and fifteen. That's above one hundred and "
                                      "ten, so it's a higher high. We now have an uptrend."),
                     dict(rows=5, say="The next pullback stops at one hundred and eight, above one hundred and four. "
                                      "Another higher low. The last higher low is now one hundred and eight."),
                     dict(rows=6, say="But the next rally only reaches one hundred and thirteen, which is below one "
                                      "hundred and fifteen. That's a lower high, the first sign that buyers are "
                                      "getting weaker."),
                     dict(rows=6, say="If price then falls to one hundred and six, below the last higher low at one "
                                      "hundred and eight, it has made a lower low. The uptrend structure is broken."),
                     dict(rows=6, say="Notice the method. Each swing is only ever compared with the swing of the same "
                                      "type before it: highs with highs, and lows with lows."),
                 ]),
            dict(id="method", chapter="How to mark structure", kind="flow", heading="How to mark structure",
                 nodes=[("Pick a timeframe", "One chart at a time"), ("Find swings", "Clear turns only"),
                        ("Label them", "HH, HL, LH, LL"), ("Read the trend", "Up, down or range"),
                        ("Mark the key level", "What would break it?")],
                 segs=[
                     dict(upto=0, say="Here's a routine you can use on any chart. First, pick one timeframe, and "
                                      "stay on it while you label. Mixing timeframes is a fast way to get confused."),
                     dict(upto=1, say="Second, find the clear swing highs and swing lows. If you have to squint to "
                                      "see a turn, leave it out."),
                     dict(upto=2, say="Third, label each swing by comparing it with the previous swing of the same "
                                      "type: higher high or lower high, higher low or lower low."),
                     dict(upto=3, say="Fourth, read the result. Mostly higher highs and higher lows is an uptrend. "
                                      "Mostly lower highs and lower lows is a downtrend. A mix is a range."),
                     dict(upto=4, say="Fifth, mark the level that would break the pattern: the last higher low in an "
                                      "uptrend, or the last lower high in a downtrend."),
                     dict(upto=4, note="The key level tells you when your view is wrong.",
                          say="That last level is the most useful one. It tells you, ahead of time, the price where "
                              "your view of the trend would be wrong."),
                 ]),
            dict(id="timeframes", chapter="Big swings and small swings", kind="cards",
                 heading="Big swings and small swings", segs=[
                     dict(say="Here's something that confuses almost everyone at first.", show=None),
                     dict(say="Inside every big swing, there are smaller swings. A single higher low on the daily "
                              "chart might contain a whole downtrend on the five minute chart.",
                          show="Big swings contain smaller swings"),
                     dict(say="So the same market can be in an uptrend and a downtrend at the same time, on "
                              "different timeframes. Both can be true.", show="Up on one timeframe, down on another"),
                     dict(say="Traders often call the big, obvious swings the major structure, and the small swings "
                              "inside them the minor structure.", show="Major swings vs minor swings"),
                     dict(say="The bigger swings usually matter more, because more traders see them and they cover "
                              "more time.", show="Bigger swings usually matter more"),
                     dict(say="A simple habit: label the higher timeframe first, then zoom in. We'll go deeper on "
                              "this in the multi-timeframe lesson.", show="Label the higher timeframe first"),
                 ]),
            dict(id="break", chapter="When structure starts to break", kind="pattern", path=TREND_BREAK,
                 heading="WHEN STRUCTURE STARTS TO BREAK",
                 marks=[dict(kind="point", at=14, where="high", label="HH", phase=2),
                        dict(kind="point", at=21, where="high", label="HH", phase=2),
                        dict(kind="point", at=17, where="low", label="HL", phase=2),
                        dict(kind="point", at=24, where="low", label="HL", phase=2),
                        dict(kind="point", at=27, where="high", label="LH", color="accent", phase=3),
                        dict(kind="hline", y=0.54, x0=23, label="LAST HIGHER LOW", dashed=True, phase=4),
                        dict(kind="point", at=31, where="low", label="LL", color="down", phase=5)],
                 segs=[
                     dict(upto=25, phase=1,
                          say="Trends don't last forever. In this illustrative example, price is making higher "
                              "highs and higher lows, a normal uptrend."),
                     dict(upto=28, phase=2,
                          say="The labels confirm it. Two higher highs, and two higher lows. Then price rallies "
                              "again."),
                     dict(upto=28, phase=3,
                          say="Then a rally fails to reach the last high. That's a lower high. On its own it's only "
                              "a warning, because uptrends often pause."),
                     dict(upto=28, phase=4,
                          say="Now the level to watch is the last higher low. If buyers are still in control, they "
                              "should defend it."),
                     dict(upto=34, phase=4,
                          say="Here they don't. Price falls hard, straight through the dashed line."),
                     dict(upto=34, phase=5,
                          say="That new swing low is a lower low. The pattern of higher lows is gone, so the "
                              "uptrend structure is broken."),
                     dict(upto=34, phase=5,
                          say="A break like this does not promise a new downtrend. Price can also move sideways, or "
                              "recover. But a trader buying the uptrend now has a clear reason to step aside."),
                     dict(upto=34, phase=5,
                          say="Traders have names for these breaks, like break of structure and change of character. "
                              "We'll cover them properly in lesson nine of this series."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the structure mistakes beginners make most often.", show=None),
                dict(say="One: counting every tiny wiggle as a swing. You end up with a messy chart and a trend that "
                         "changes every few candles.", show="1. Counting every tiny wiggle"),
                dict(say="Two: comparing the wrong things. Compare highs with highs, and lows with lows. A high is "
                         "never compared with a low.", show="2. Comparing highs with lows"),
                dict(say="Three: calling a new trend after one swing. One higher high inside a downtrend is not an "
                         "uptrend yet. You need the lows to change too.", show="3. Calling a trend from one swing"),
                dict(say="Four: mixing timeframes while you label. Choose one, finish it, then look at another.",
                     show="4. Mixing timeframes"),
                dict(say="Five: labelling the newest swing too early. It isn't confirmed until price has clearly "
                         "moved away from it.", show="5. Labelling the newest swing too early"),
                dict(say="And six: forcing a trend onto a range. If the labels are mixed, the honest answer is no "
                         "clear trend.", show="6. Forcing a trend onto a range"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's how to practise reading structure without risking any money.", show=None),
                dict(say="Open a past chart and scroll back, so you can't see what happened next.",
                     show="1. Scroll back on a past chart"),
                dict(say="Mark the five or six clearest swing points, and label each one: higher high, higher low, "
                         "lower high or lower low.", show="2. Label the clearest swings"),
                dict(say="Write down your verdict: uptrend, downtrend or range, and the key level that would break "
                         "it.", show="3. Write the trend and the key level"),
                dict(say="Move forward candle by candle. Each time a new swing is confirmed, label it and update "
                         "your verdict.", show="4. Move forward, update the labels"),
                dict(say="Do this on ten charts, and reading structure will start to feel automatic.",
                     show="5. Repeat on 10 charts"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The newest swing low is above the swing low before it. What is it?",
                          options=["A lower low", "A higher low", "A lower high"], answer=1,
                          pattern=dict(path=UPTREND, marks=UPTREND_MARKS[:8] + [
                              dict(kind="point", at=30, where="low", label="?", phase=1)],
                              upto=33, phase=3, reveal_upto=33, reveal_phase=3)),
                     dict(text="What defines an uptrend?",
                          options=["Higher highs and higher lows", "Higher highs and lower lows",
                                   "Lower highs and lower lows"], answer=0, tag="DEFINE IT"),
                     dict(text="Price just closed below the last higher low. What does that tell you?",
                          options=["The uptrend got stronger", "The uptrend structure is broken",
                                   "Nothing at all"], answer=1,
                          pattern=dict(path=TREND_BREAK, marks=[
                              dict(kind="hline", y=0.54, x0=23, label="LAST HIGHER LOW", dashed=True, phase=1)],
                              upto=34, phase=1, reveal_upto=34, reveal_phase=1)),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The newest swing low, marked with a question mark, is above "
                             "the swing low before it. What is it? A, a lower low. B, a higher low. Or C, a lower "
                             "high.",
                          "The answer is B, a higher low.",
                          "It's a low, and it's higher than the previous low, so it's a higher low. Compare lows "
                          "with lows, and highs with highs.") +
                       _q(1, "Question two. What defines an uptrend? A, higher highs and higher lows. B, higher highs "
                             "and lower lows. Or C, lower highs and lower lows.",
                          "The answer is A.",
                          "An uptrend needs both: rising highs and rising lows. Higher highs with lower lows means "
                          "price is swinging wider, not trending.") +
                       _q(2, "Question three. Price just closed below the last higher low. What does that tell you? "
                             "A, the uptrend got stronger. B, the uptrend structure is broken. Or C, nothing at all.",
                          "The answer is B.",
                          "The pattern of higher lows has been broken. That doesn't promise a downtrend, but the "
                          "uptrend can no longer be taken for granted.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Price moves in waves, and every wave leaves a swing high or a swing low behind.",
                     show="Waves leave swing highs and swing lows"),
                dict(say="Higher highs and higher lows make an uptrend. Lower highs and lower lows make a downtrend.",
                     show="HH + HL = up. LH + LL = down."),
                dict(say="A mix of labels, with level highs and lows, is a range, and it's fine to sit out.",
                     show="Mixed labels = range"),
                dict(say="Compare highs with highs and lows with lows, and only count clear swings.",
                     show="Highs vs highs, lows vs lows"),
                dict(say="Watch the key level: the last higher low in an uptrend, the last lower high in a "
                         "downtrend.", show="Watch the last higher low or lower high"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll look at consolidation, compression and expansion: "
                         "what happens when price stops trending and starts to coil.",
                     show="Next: Consolidation, Compression, Expansion"),
                dict(say="You'll find every lesson in the Price Action Masterclass playlist. Practise labelling the "
                         "swings on three past charts before you watch it.", show="Practice: label 3 past charts"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-05  (topics 220, 234)
    "b05_consolidation_compression": dict(
        code="B-05", track="B", topics=[220, 234], playlist=PRICE_ACTION,
        title="Consolidation, Compression and Expansion",
        titles=["Consolidation, Compression and Expansion Explained: How Markets Coil Before They Move",
                "Consolidation in Trading: Ranges, Tight Price Action and Breakouts (Full Lesson)",
                "Compression and Expansion for Beginners: Why Quiet Markets Get Loud"],
        thumb=("COMPRESSION", "& EXPANSION", "EXPLAINED"), thumb_tag="FULL LESSON",
        thumb_setup="flag", panel_tag="PRICE ACTION\nlesson 5",
        level="Price Action Masterclass - lesson 5", seo_setup=None,
        extra_tags=["consolidation trading", "compression and expansion", "price compression", "volatility "
                    "contraction", "tight range breakout", "sideways market", "range trading",
                    "price action for beginners"],
        hashtags=["#consolidation", "#priceaction", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 5 of the Price Action Masterclass. Learn what consolidation is, how compression shows up "
                 "as smaller and smaller swings, and why expansion, a fast and wide move, often follows. "
                 "Includes illustrative charts, a worked example with example numbers, an honest failed "
                 "expansion, a simple plan, common mistakes and a practice quiz."),
        objectives=["What consolidation, compression and expansion mean",
                    "Why markets pause after a strong move",
                    "How to spot compression: smaller and smaller swings",
                    "What expansion looks like, including volume",
                    "A worked example with example numbers",
                    "Failed expansions, a simple plan, mistakes and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=COIL, marks=COIL_MARKS[:2],
                 heading="QUIET, THEN LOUD", segs=[
                     dict(upto=12, phase=1,
                          say="Markets don't move all the time. Often they go quiet, and the candles get smaller and "
                              "smaller, as if price is holding its breath."),
                     dict(upto=30, phase=1,
                          say="Look how the swings in this illustrative example get tighter and tighter. Buyers and "
                              "sellers are squeezing price into a smaller space."),
                     dict(upto=35, phase=2,
                          say="And then, suddenly, price bursts out with big, fast candles."),
                     dict(upto=35, phase=2,
                          say="Quiet, then loud. In this lesson you'll learn the three words traders use for this "
                              "cycle: consolidation, compression and expansion, and how to read them honestly, "
                              "including when the burst goes the wrong way."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the three key words, and how they fit together.",
                     show="Consolidation, compression, expansion"),
                dict(say="Second, why markets pause after a strong move, and what is happening during the pause.",
                     show="Why markets pause"),
                dict(say="Then how to spot compression, and what expansion looks like, including volume.",
                     show="How to spot compression and expansion"),
                dict(say="We'll work through an example with simple example numbers, and look honestly at an "
                         "expansion that fails.", show="A worked example and a failed expansion"),
                dict(say="And finally, a simple plan, the common mistakes, and a short quiz.",
                     show="A simple plan, mistakes, and a quiz"),
            ]),
            dict(id="terms", chapter="Three key words", kind="cards", heading="Three key words", segs=[
                dict(say="Let's start with the words.", show=None),
                dict(say="Consolidation means price moving sideways for a while, inside a fairly clear area, "
                         "instead of trending. It's a pause.", show="CONSOLIDATION: price pauses, moving sideways"),
                dict(say="Compression is a special kind of consolidation, where the swings keep getting smaller. "
                         "The range is shrinking.", show="COMPRESSION: the swings keep getting smaller"),
                dict(say="Expansion is the opposite. Candles get bigger and price travels much further in a short "
                         "time. The range is growing.", show="EXPANSION: big candles, price travels far"),
                dict(say="These three often follow each other in a cycle. A move, a pause, a squeeze, and then a "
                         "new move.", show="Move, pause, squeeze, new move"),
                dict(say="One honest warning before we start. The cycle tells you a bigger move may be coming. It "
                         "does not tell you which direction it will go.", show="It hints WHEN, not which WAY"),
            ]),
            dict(id="consolidation", chapter="Consolidation", kind="pattern", path=CONSOL,
                 heading="CONSOLIDATION",
                 marks=[dict(kind="zone", y0=0.45, y1=0.63, x0=5.5, x1=27.5, label="CONSOLIDATION", phase=3),
                        dict(kind="arrow", at=30, where="high", text="MOVE CONTINUES", dx=5.0, dy=-0.12,
                             color="up", phase=4)],
                 segs=[
                     dict(upto=7, phase=1,
                          say="Here's an illustrative example of consolidation. It starts with a strong move up."),
                     dict(upto=28, phase=2,
                          say="Then price stops trending. It drifts down, back up, and down again, staying inside "
                              "roughly the same area."),
                     dict(upto=28, phase=3,
                          say="That sideways area is the consolidation. Its top acts like resistance and its bottom "
                              "acts like support, just like the ranges you've already met."),
                     dict(upto=28, phase=3,
                          say="Inside it, the swing labels from the market structure lesson get mixed. Neither side "
                              "is making progress."),
                     dict(upto=33, phase=4,
                          say="In this example, price eventually breaks out of the top and the move continues. A "
                              "pause inside a trend that ends with the trend continuing is often called a "
                              "continuation."),
                     dict(upto=33, phase=4,
                          say="But consolidations can also end the other way, with a break of the bottom. That "
                              "possibility is always on the table."),
                 ]),
            dict(id="why", chapter="Why markets pause", kind="cards", heading="Why markets pause", segs=[
                dict(say="So why does price stop and move sideways after a strong move?", show=None),
                dict(say="Profit taking. Traders who caught the move sell to lock in gains, which slows the move "
                         "down.", show="Early traders take profits"),
                dict(say="New traders arrive. Others who missed the move start buying the dips, which stops price "
                         "from falling far.", show="Latecomers buy the dips"),
                dict(say="Big orders fill slowly. As you saw in the supply and demand lesson, large traders often "
                         "build positions in pieces, during quiet periods.", show="Big orders fill in pieces"),
                dict(say="Waiting for news. Before a big report or a central bank decision, many traders simply "
                         "wait, and price goes quiet.", show="Traders wait for news"),
                dict(say="And the time of day. Many markets are quieter around lunch time or late in the session, "
                         "when fewer traders are active.", show="Quiet times of day"),
                dict(say="In every case, buyers and sellers are roughly in balance for a while. Consolidation is "
                         "what balance looks like on a chart.", show="Consolidation = balance on the chart"),
            ]),
            dict(id="compression", chapter="Compression", kind="pattern", path=COIL, marks=COIL_MARKS, volume=True,
                 heading="COMPRESSION", segs=[
                     dict(upto=11, phase=1,
                          say="Now compression. In this illustrative example, price rallies, then swings back and "
                              "forth."),
                     dict(upto=30, phase=1,
                          say="Watch the size of each swing. The first one is big. The next is smaller. Then smaller "
                              "again."),
                     dict(upto=30, phase=2,
                          say="If you draw a line across the highs and another across the lows, they point towards "
                              "each other. Each high is a little lower, and each low is a little higher."),
                     dict(upto=30, phase=3,
                          say="Wide swings at the start, tight swings at the end. Buyers and sellers are both "
                              "giving less ground. That's compression."),
                     dict(upto=30, phase=3,
                          say="Look at the volume bars underneath. Volume is the number of shares or contracts "
                              "traded. During compression it often shrinks, because fewer traders are active."),
                     dict(upto=30, phase=3,
                          say="Some traders measure this with indicators, but you don't need one. Smaller candles "
                              "and smaller swings are visible on a plain price chart."),
                 ]),
            dict(id="expansion", chapter="Expansion", kind="pattern", path=COIL, marks=COIL_MARKS, volume=True,
                 vol=[[30, 2.2], [31, 2.6], [32, 2.2]], heading="EXPANSION", segs=[
                     dict(upto=30, phase=3,
                          say="Here's the same compression. Price is squeezed into a very small area."),
                     dict(upto=35, phase=3,
                          say="Then it breaks out. Big candles, one after another, travelling further in a few "
                              "candles than in the whole squeeze."),
                     dict(upto=35, phase=4,
                          say="That's expansion. And notice the volume bars jump at the same time. More traders are "
                              "joining in."),
                     dict(upto=35, phase=4,
                          say="Why does this happen? During the squeeze, many traders place orders just outside the "
                              "tight area: breakout buy orders above, and stop losses on both sides."),
                     dict(upto=35, phase=4,
                          say="When price finally pushes out, those orders are triggered together, and they push "
                              "price even further. Quiet markets tend to be followed by louder ones."),
                     dict(upto=35, phase=4,
                          say="Tends to, not must. Some compressions just fade into more chop, and some expansions "
                              "reverse quickly. We'll look at one of those shortly."),
                 ]),
            dict(id="cycle", chapter="The cycle side by side", kind="compare", heading="The cycle side by side",
                 cols=["", "Consolidation", "Compression", "Expansion"],
                 rows=[["Looks like", "Sideways area", "Shrinking swings", "Big, fast move"],
                       ["Candles", "Mixed sizes", "Small, overlapping", "Large bodies"],
                       ["Volume", "Often average", "Often low", "Often high"],
                       ["Balance", "Roughly even", "Very tight", "One side wins"],
                       ["Many traders", "Trade the edges", "Mark the edges, wait", "Manage risk, don't chase"]],
                 segs=[
                     dict(rows=0, say="Let's put the three side by side."),
                     dict(rows=1, say="What it looks like. Consolidation is a sideways area. Compression is a "
                                      "sideways area that keeps shrinking. Expansion is a big, fast move."),
                     dict(rows=2, say="The candles. Mixed sizes in a consolidation, small and overlapping in "
                                      "compression, and large bodies in expansion."),
                     dict(rows=3, say="Volume. These are tendencies, not rules. Volume is often low during compression, "
                                      "and often jumps during expansion."),
                     dict(rows=4, say="The balance between buyers and sellers. Roughly even, then very tight, then one "
                                      "side clearly wins."),
                     dict(rows=5, say="And what many traders do. Some trade the edges of a wide consolidation. In "
                                      "compression they mark the edges and wait. In expansion, they manage risk "
                                      "instead of chasing big candles."),
                 ]),
            dict(id="example", chapter="Worked example", kind="compare", fixed=True,
                 heading="Worked example (example numbers)",
                 cols=["", "High / entry", "Low / stop", "Size / risk"],
                 rows=[["Swing 1", "$110", "$100", "$10"],
                       ["Swing 2", "$109", "$102", "$7"],
                       ["Swing 3", "$108", "$104", "$4"],
                       ["Swing 4", "$107", "$105", "$2"],
                       ["Tight plan", "Buy $107.10", "Stop $104.90", "Risk $2.20"],
                       ["Wide plan", "Buy $110.10", "Stop $99.90", "Risk $10.20"]],
                 segs=[
                     dict(rows=0, say="Let's measure a compression with simple example numbers. These are not real "
                                      "prices."),
                     dict(rows=1, say="The first swing runs from one hundred up to one hundred and ten. That's a ten "
                                      "dollar swing."),
                     dict(rows=2, say="The next swing runs from one hundred and two to one hundred and nine. Seven "
                                      "dollars. The high is lower, and the low is higher."),
                     dict(rows=4, say="Then four dollars, from one hundred and four to one hundred and eight. Then just "
                                      "two dollars, from one hundred and five to one hundred and seven. Ten, seven, "
                                      "four, two. That's compression."),
                     dict(rows=5, say="Here's why traders care. A plan to buy just above the tight area, at one hundred "
                                      "and seven ten, with a stop just below it, at one hundred and four ninety, risks "
                                      "two dollars and twenty cents per share."),
                     dict(rows=6, say="The same idea from the first, wide swing, buying at one hundred and ten ten with "
                                      "a stop at ninety nine ninety, would risk ten dollars and twenty cents per share."),
                     dict(rows=6, say="With an example risk of one hundred dollars per trade, that's about forty five "
                                      "shares for the tight plan, and only nine shares for the wide plan. Both lose "
                                      "the same amount if they're wrong."),
                     dict(rows=6, say="The catch: a tight stop is also easier to hit. One fake break out of the squeeze "
                                      "can stop you out before the real move starts."),
                 ]),
            dict(id="direction", chapter="Which way will it break?", kind="cards", heading="Which way will it break?",
                 segs=[
                     dict(say="This is the question everyone asks, so let's be honest about it.", show=None),
                     dict(say="Nobody knows for sure. A compression can break up or down, and the chart alone can't "
                              "tell you which.", show="Nobody knows for sure"),
                     dict(say="There are clues. A compression inside a clear uptrend breaks upward more often than "
                              "one fighting the trend, but not every time.", show="Clue: the bigger trend"),
                     dict(say="Where it sits matters too. A squeeze pressing against resistance, with higher and "
                              "higher lows, shows buyers leaning on that level.", show="Clue: which edge is being pressed"),
                     dict(say="Scheduled news can decide it. A squeeze right before a big report often breaks the "
                              "moment the news comes out, in either direction.", show="Clue: scheduled news"),
                     dict(say="So the honest approach is to plan for both sides, and let price show you the "
                              "direction, instead of guessing before it happens.", show="Plan both sides. Let price decide."),
                 ]),
            dict(id="failed", chapter="When expansion fails", kind="pattern", path=COIL_FAIL,
                 heading="A FAILED EXPANSION",
                 marks=[dict(kind="seg", x0=8, y0=0.72, x1=30, y1=0.546, color="level", phase=2),
                        dict(kind="seg", x0=12, y0=0.40, x1=30, y1=0.538, color="level", phase=2),
                        dict(kind="arrow", at=31, where="high", text="BREAKS UP...", dx=4.0, dy=0.10,
                             color="up", phase=3),
                        dict(kind="arrow", at=36, where="low", text="...THEN FAILS", dx=4.5, dy=-0.12,
                             color="down", phase=4)],
                 segs=[
                     dict(upto=30, phase=1,
                          say="Now the part many lessons skip. Here's another illustrative example: a clean "
                              "compression, just like before."),
                     dict(upto=30, phase=2,
                          say="Lower highs, higher lows, and lines pointing towards each other. A textbook squeeze."),
                     dict(upto=32, phase=3,
                          say="Price pops above the upper line. Traders who buy every break jump in here."),
                     dict(upto=39, phase=3,
                          say="But the move has no follow-through. Price falls back into the squeeze, then keeps "
                              "falling, well below its lows."),
                     dict(upto=39, phase=4,
                          say="The real expansion was down. Anyone who bought the first pop, with no stop, is now "
                              "losing badly. Anyone with a stop below the squeeze took a small, planned loss."),
                     dict(upto=39, phase=4,
                          say="This happens often enough that you should expect it. A failed break is one of the "
                              "most common traps in trading, and it gets its own lesson in this series."),
                 ]),
            dict(id="plan", chapter="A simple plan", kind="flow", heading="A simple compression plan",
                 nodes=[("Spot it", "Swings getting smaller"), ("Mark edges", "Top and bottom"),
                        ("Wait", "A close outside"), ("Plan risk", "Stop back inside"),
                        ("Manage", "Exit if it fails")],
                 segs=[
                     dict(upto=0, say="Here's a simple way to approach compression. First, spot it: at least three "
                                      "swings, each one smaller than the last."),
                     dict(upto=1, say="Second, mark the edges: the top and the bottom of the tight area. These are the "
                                      "levels the breakout has to clear."),
                     dict(upto=2, say="Third, wait for a candle to close outside the area. A wick poking out is not "
                                      "enough. Many traders also wait for a retest, which we cover in the next lesson."),
                     dict(upto=3, say="Fourth, plan the risk before you enter. A common choice is a stop back inside "
                                      "the squeeze, beyond the opposite edge or the last swing."),
                     dict(upto=4, say="Fifth, manage it. If price falls back inside and breaks the other way, the idea "
                                      "is wrong, and you get out as planned."),
                     dict(upto=4, note="Paper trade it first. This is a teaching idea, not a complete system.",
                          say="Treat this as a teaching idea, not a complete system. Practise it on past charts and "
                              "in a demo account before any real money is involved."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with consolidation and compression.",
                     show=None),
                dict(say="One: guessing the direction early, and buying or selling inside the squeeze before it "
                         "breaks.", show="1. Guessing the direction early"),
                dict(say="Two: chasing the expansion. By the time a huge candle has finished, a lot of the move may "
                         "already be gone, and your stop would be far away.", show="2. Chasing the big candle"),
                dict(say="Three: calling any sideways movement compression. If the swings aren't getting smaller, "
                         "it's just a range.", show="3. Calling any range compression"),
                dict(say="Four: ignoring the news calendar. A squeeze before a big report can explode in either "
                         "direction in seconds.", show="4. Ignoring scheduled news"),
                dict(say="And five: trading every little squeeze on a tiny timeframe. Small squeezes produce lots of "
                         "false breaks.", show="5. Trading every tiny squeeze"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's how to train your eye, without risking any money.", show=None),
                dict(say="Scroll back on a past chart and find five places where price paused after a strong move.",
                     show="1. Find 5 pauses after strong moves"),
                dict(say="For each one, ask: was it a plain consolidation, or did the swings shrink into a "
                         "compression?", show="2. Consolidation or compression?"),
                dict(say="Mark the top and bottom, then move the chart forward. Which way did it break, and how far "
                         "did it go?", show="3. Mark the edges, move forward"),
                dict(say="Write down how many broke with the bigger trend, how many broke against it, and how many "
                         "failed first.", show="4. Count: with trend, against, failed"),
                dict(say="After twenty examples, you'll have your own honest statistics, which are worth more than "
                         "any rule of thumb.", show="5. Build your own statistics"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Each swing is smaller than the one before. What is this called?",
                          options=["Expansion", "Compression", "A downtrend"], answer=1,
                          pattern=dict(path=COIL, marks=COIL_MARKS[:2], upto=30, phase=2,
                                       reveal_upto=30, reveal_phase=2)),
                     dict(text="Price is in a tight compression. Which way will it break?",
                          options=["Always up", "Always down", "Nobody knows for sure"], answer=2,
                          tag="WHICH WAY?"),
                     dict(text="Example: buy at $107.10, stop at $104.90. What is the risk per share?",
                          options=["$2.20", "$7.00", "$10.20"], answer=0, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Each swing is smaller than the one before. What is this "
                             "called? A, expansion. B, compression. Or C, a downtrend.",
                          "The answer is B, compression.",
                          "Lower highs and higher lows squeeze price into a smaller and smaller area. That shrinking "
                          "range is compression.") +
                       _q(1, "Question two. Price is in a tight compression. Which way will it break? A, always up. "
                             "B, always down. Or C, nobody knows for sure.",
                          "The answer is C.",
                          "Compression hints that a bigger move may be coming, not which way. The bigger trend is a "
                          "clue, but you still plan for both sides.") +
                       _q(2, "Question three. These are example numbers. You buy at one hundred and seven ten, with a "
                             "stop at one hundred and four ninety. What is the risk per share? A, two dollars twenty. "
                             "B, seven dollars. Or C, ten dollars twenty.",
                          "The answer is A, two dollars and twenty cents.",
                          "One hundred and seven ten minus one hundred and four ninety is two dollars and twenty "
                          "cents. A tight squeeze allows a tighter stop, but that stop is also easier to hit.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Consolidation is a pause, with price moving sideways in a clear area.",
                     show="Consolidation = a sideways pause"),
                dict(say="Compression is a consolidation where the swings keep getting smaller.",
                     show="Compression = shrinking swings"),
                dict(say="Expansion is the big, fast move that often follows, frequently with higher volume.",
                     show="Expansion = the big move that often follows"),
                dict(say="The squeeze hints that a move may be coming, but not which way. Plan for both sides.",
                     show="It hints when, not which way"),
                dict(say="Wait for a close outside, keep the stop planned, and expect some breaks to fail.",
                     show="Wait for a close. Expect some to fail."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll look at what happens when price leaves the range: "
                         "breakouts, retests, and the support and resistance flip.",
                     show="Next: Breakouts, Retests and the S/R Flip"),
                dict(say="Every lesson is in the Price Action Masterclass playlist. Find five compressions on past "
                         "charts before you watch it.", show="Practice: find 5 compressions"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-06  (topics 221, 222, 209)
    "b06_breakouts_retests_flip": dict(
        code="B-06", track="B", topics=[221, 222, 209], playlist=PRICE_ACTION,
        title="Breakouts, Retests and the S/R Flip",
        titles=["Breakouts, Retests and the Support Resistance Flip Explained",
                "What Is a Breakout and a Retest? Old Resistance Becomes New Support (Full Lesson)",
                "Breakouts for Beginners: Real Breaks, Retests and Role Reversal"],
        thumb=("BREAKOUT", "RETEST", "& THE FLIP"), thumb_tag="FULL LESSON",
        thumb_setup="sr_flip", panel_tag="PRICE ACTION\nlesson 6",
        level="Price Action Masterclass - lesson 6", seo_setup="sr_flip",
        extra_tags=["breakout trading", "breakout and retest", "support resistance flip", "role reversal trading",
                    "old resistance becomes support", "how to trade breakouts", "retest of support",
                    "price action for beginners"],
        hashtags=["#breakout", "#priceaction", "#tradingforbeginners", "#supportandresistance"],
        summary=("Lesson 6 of the Price Action Masterclass. Learn what a real breakout is, what a retest is, and "
                 "why old resistance often becomes new support (and old support new resistance). Includes "
                 "bullish and bearish chart examples, the three things that can happen after a breakout, a "
                 "worked example with example numbers, an honest losing retest, a checklist, mistakes and a quiz. "
                 "The full trading setup is in the Breakout and Retest Masterclass."),
        objectives=["What a breakout is, and why a close matters more than a wick",
                    "What a retest is, and why traders wait for one",
                    "The support and resistance flip, and why it happens",
                    "The three things that can happen after a breakout",
                    "A worked example with example numbers, and a losing retest",
                    "A checklist, common mistakes and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, say="A ceiling that held price down for days suddenly breaks. What happens next?"),
                     dict(phase=2, say="Often, the most interesting part isn't the breakout itself. It's what price "
                                       "does when it comes back to that old ceiling."),
                     dict(phase=3, say="Sometimes the old ceiling turns into a new floor. Traders call this the "
                                       "support and resistance flip."),
                     dict(phase=3, say="In this lesson you'll learn what a real breakout is, what a retest is, why "
                                       "the flip happens, and, just as important, how breakouts fail."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a breakout is, and why the candle close matters more than the wick.",
                     show="What a breakout is: close vs wick"),
                dict(say="Second, what a retest is, and why many traders wait for one.", show="What a retest is"),
                dict(say="Third, the support and resistance flip, with a bullish and a bearish example.",
                     show="The S/R flip, both directions"),
                dict(say="Then the three things that can happen after a breakout, and a worked example with simple "
                         "example numbers.", show="Three outcomes, plus a worked example"),
                dict(say="And finally, a losing retest, a checklist, the common mistakes and a quiz.",
                     show="A losing trade, a checklist, and a quiz"),
            ]),
            dict(id="terms", chapter="Key terms", kind="cards", heading="Key terms", segs=[
                dict(say="Let's start with the words.", show=None),
                dict(say="A breakout happens when price moves through a clear level, like the top of a range or a "
                         "resistance level, and closes beyond it.", show="BREAKOUT: price closes beyond a level"),
                dict(say="A breakout can go either way. Breaking up through resistance is a bullish breakout. "
                         "Breaking down through support is often called a breakdown.",
                     show="Up through resistance, or down through support"),
                dict(say="A retest is when price comes back to the level it just broke, to test it from the other "
                         "side.", show="RETEST: price returns to the broken level"),
                dict(say="The flip is what traders hope to see on that retest: old resistance now acting as "
                         "support, or old support now acting as resistance.", show="FLIP: the level changes its role"),
                dict(say="And follow-through means price keeps moving in the breakout direction after the break. "
                         "No follow-through is a warning sign.", show="FOLLOW-THROUGH: the move keeps going"),
            ]),
            dict(id="real", chapter="What makes a real breakout", kind="cards", heading="What makes a real breakout",
                 segs=[
                     dict(say="Not every poke through a level is a real breakout. Here's what traders look for.",
                          show=None),
                     dict(say="A close, not just a wick. A wick through the level only shows that price visited "
                              "there. A candle body closing beyond it shows that price stayed there.",
                          show="✓  A candle BODY closes beyond the level"),
                     dict(say="A strong candle. A large body with a small wick says one side pushed hard. A tiny "
                              "candle drifting over the line is much less convincing.",
                          show="✓  A strong candle, not a slow drift"),
                     dict(say="A clear level. The more obvious the level was, and the more times it was tested, the "
                              "more traders are watching the break.", show="✓  A clear, well-tested level"),
                     dict(say="Volume, if your market shows it. A breakout with rising volume suggests many traders "
                              "are joining in. This is a clue, not a rule.", show="✓  Often, rising volume"),
                     dict(say="And context. A break in the direction of the bigger trend usually has better odds than "
                              "one fighting it.", show="✓  The bigger trend agrees"),
                 ]),
            dict(id="bull", chapter="A bullish breakout and retest", kind="chart", setup="breakout_retest",
                 dir="bull", segs=[
                     dict(phase=1, say="Let's watch one happen. This is an illustrative example chart, not a real "
                                       "trade. Price is moving sideways in a range, with a clear range high."),
                     dict(phase=2, say="A strong candle closes above the range high. That's the breakout. Some "
                                       "traders buy right here, but the level hasn't proven anything yet."),
                     dict(phase=3, say="Price pulls back to the old range high. That's the retest. The wick dips "
                                       "into the level, but the candle closes back above it."),
                     dict(phase=3, say="This is the flip in action. The old ceiling is now acting as a floor, "
                                       "because buyers defended it."),
                     dict(phase=4, say="A confirmation candle closes higher. Traders using a retest strategy often "
                                       "enter around here."),
                     dict(phase=5, say="The stop goes below the retest low, where the flip would be proven wrong. "
                                       "The target in this example is two times the risk."),
                     dict(phase=6, say="Here price follows through. The full rules for trading this setup are in "
                                       "the Breakout and Retest Masterclass on this channel."),
                 ]),
            dict(id="flip", chapter="The support and resistance flip", kind="chart", setup="sr_flip", dir="bull",
                 panel=["Resistance", "Break", "Flip", "Entry", "Stop + target"], segs=[
                     dict(phase=1, say="Now the flip on its own. In this illustrative example, price is pushed down "
                                       "from the same level twice. That's resistance."),
                     dict(phase=2, say="Then buyers break it. A strong candle closes above the level."),
                     dict(phase=3, say="Price comes back down to the old resistance, and this time it bounces. The "
                                       "label changes: what was resistance is now support."),
                     dict(phase=4, say="The entry comes as price moves away from the flipped level."),
                     dict(phase=5, say="The stop goes just below the flip. If price closes back under the level, the "
                                       "flip has failed, and so has the idea."),
                     dict(phase=6, say="In this example the flip held. Remember, this is one example. Flips fail too, "
                                       "and we'll see one shortly."),
                 ]),
            dict(id="why", chapter="Why the flip happens", kind="cards", heading="Why the flip happens", segs=[
                dict(say="Why would an old ceiling turn into a floor? There are a few reasons, and they're all "
                         "about people.", show=None),
                dict(say="Traders who missed the breakout. They watched price run away without them, and many are "
                         "waiting to buy if it comes back to the level.", show="Missed buyers wait at the level"),
                dict(say="Sellers who got trapped. Traders who sold at resistance are now losing. Many will buy back "
                         "to exit near break even when price returns.", show="Trapped sellers buy back to exit"),
                dict(say="Breakout buyers adding more. Traders already long may add to their position if the level "
                         "holds.", show="Breakout buyers add on the retest"),
                dict(say="And everyone watches the same line. Because the level was so obvious, many orders "
                         "cluster around it.", show="Everyone is watching the same level"),
                dict(say="All of those buy orders arrive at the same price. That's why the flip often works, and why "
                         "it fails when those buyers don't show up.", show="Buyers show up = flip. They don't = fail."),
            ]),
            dict(id="bear", chapter="The bearish flip", kind="chart", setup="sr_flip", dir="bear",
                 panel=["Support", "Breakdown", "Flip", "Entry", "Stop + target"], segs=[
                     dict(phase=1, say="The flip works the other way too. Here, price bounces from the same support "
                                       "level twice."),
                     dict(phase=2, say="Then sellers break it, and a strong candle closes below the level. That's a "
                                       "breakdown."),
                     dict(phase=3, say="Price bounces back up to the old support, and stalls there. Old support is "
                                       "now acting as resistance."),
                     dict(phase=4, say="The short entry comes as price moves back down, away from the level."),
                     dict(phase=5, say="The stop goes just above the flip, and the target is planned before entering."),
                     dict(phase=6, say="Same idea, flipped upside down. Old floor, new ceiling."),
                 ]),
            dict(id="outcomes", chapter="Three things that can happen", kind="compare",
                 heading="After a breakout, three things can happen",
                 cols=["", "What price does", "What it means"],
                 rows=[["1. Retest holds", "Comes back, level flips", "Buyers defended it"],
                       ["2. No retest", "Runs away, never returns", "Strong demand, no entry"],
                       ["3. Failure", "Falls back inside", "The breakout was a trap"]],
                 segs=[
                     dict(rows=0, say="After a breakout, there are really only three things price can do. You need to "
                                      "be ready for all of them."),
                     dict(rows=1, say="One: price comes back, retests the level, and the level flips. This is the "
                                      "outcome retest traders are waiting for."),
                     dict(rows=2, say="Two: price runs away and never comes back to the level. If you waited for a "
                                      "retest, you simply miss this one."),
                     dict(rows=3, say="Three: the breakout fails. Price falls back inside the old range, and anyone "
                                      "who bought the break is trapped."),
                     dict(rows=3, say="Waiting for a retest helps you avoid many of the failures, but it costs you some "
                                      "of the runaways. No method catches every move."),
                 ]),
            dict(id="runaway", chapter="When there is no retest", kind="pattern", path=RUNAWAY,
                 heading="NO RETEST, NO TRADE",
                 marks=[dict(kind="hline", y=0.50, x0=2, label="RANGE HIGH", dashed=True, phase=1),
                        dict(kind="arrow", at=22, where="high", text="BREAKOUT", dx=-4.0, dy=0.15, color="up",
                             phase=2),
                        dict(kind="point", at=26, where="low", label="NO RETEST", color="accent", phase=3)],
                 segs=[
                     dict(upto=20, phase=1,
                          say="Here's outcome two in an illustrative example. Price is in a range, below a clear "
                              "range high."),
                     dict(upto=23, phase=2,
                          say="It breaks out with strong candles. A retest trader marks the level and waits."),
                     dict(upto=32, phase=3,
                          say="But price never comes back. The first pullback stops far above the old range high, "
                              "and the move keeps going."),
                     dict(upto=32, phase=3,
                          say="Is that a mistake? No. Following your rules means some good moves will happen "
                              "without you. That's the price of avoiding many bad ones."),
                     dict(upto=32, phase=3,
                          say="Chasing it now, far from the level, would mean a much wider stop or a worse entry. "
                              "Letting it go is a perfectly good decision."),
                 ]),
            dict(id="loss", chapter="A retest that fails", kind="chart", setup="breakout_retest", dir="bull",
                 fail=True, segs=[
                     dict(phase=1, say="Now outcome three, and an honest losing trade. Again, a range with a clear "
                                       "range high."),
                     dict(phase=2, say="A strong breakout candle closes above it."),
                     dict(phase=3, say="Price comes back, and the retest looks fine. The candle closes back above the "
                                       "level."),
                     dict(phase=4, say="A confirmation candle closes higher, and a retest trader enters long."),
                     dict(phase=5, say="The stop is below the retest low, and the target is two R."),
                     dict(phase=6, say="This time buyers don't follow through. Price falls back through the level and "
                                       "hits the stop. The flip failed."),
                     dict(phase=6, say="This is a normal, planned loss of one R. The retest improves your odds, but it "
                                       "never makes a trade certain. That's why the stop is decided first."),
                 ]),
            dict(id="example", chapter="Worked example", kind="compare", fixed=True,
                 heading="Worked example (example numbers)",
                 cols=["", "Retest entry", "Chasing the breakout"],
                 rows=[["Entry", "$50.80", "$51.20"],
                       ["Stop", "$49.80", "$49.80"],
                       ["Risk per share", "$1.00", "$1.40"],
                       ["Target", "$52.80", "$52.80"],
                       ["Reward per share", "$2.00", "$1.60"],
                       ["Reward vs risk", "2R", "About 1.1R"]],
                 segs=[
                     dict(rows=0, say="Let's compare two traders with simple example numbers. These are not real "
                                      "prices. Resistance is at fifty dollars, and a breakout candle closes at fifty "
                                      "one twenty."),
                     dict(rows=1, say="The chaser buys that close at fifty one twenty. The retest trader waits, and "
                                      "buys at fifty eighty, after price retests the level and a confirmation candle "
                                      "closes there."),
                     dict(rows=2, say="Both put their stop at forty nine eighty, just below the retest low, where the "
                                      "flip would be proven wrong."),
                     dict(rows=3, say="So the retest trader risks one dollar per share. The chaser risks one dollar and "
                                      "forty cents."),
                     dict(rows=5, say="Both aim for the same target, at fifty two eighty. That's two dollars of reward "
                                      "for the retest trader, but only one dollar sixty for the chaser."),
                     dict(rows=6, say="Two dollars on one dollar of risk is two R. One sixty on one forty is only "
                                      "about one point one R. Same chart, same target, a very different trade."),
                     dict(rows=6, say="Of course, the chaser does get filled in the runaway cases, and the retest "
                                      "trader doesn't. There's always a trade-off."),
                 ]),
            dict(id="checklist", chapter="A breakout checklist", kind="flow", heading="A breakout checklist",
                 nodes=[("Clear level?", "Tested 2+ times"), ("Real break?", "Strong body close"),
                        ("Retest?", "Back to the level"), ("Flip?", "Closes on the new side"),
                        ("Plan?", "Entry, stop, target")],
                 segs=[
                     dict(upto=0, say="Here's a checklist to run through before you treat a breakout as real. First, "
                                      "was the level clear, tested at least twice?"),
                     dict(upto=1, say="Second, was the break real: a strong candle body closing beyond the level, not "
                                      "just a wick?"),
                     dict(upto=2, say="Third, if you trade retests, did price come back to the level, or did it run "
                                      "away?"),
                     dict(upto=3, say="Fourth, did the level flip? On the retest, candles should close on the new side "
                                      "of the level, not back inside."),
                     dict(upto=4, say="Fifth, is there a plan: where you enter, where the stop goes, and where you take "
                                      "profit, all decided before you click."),
                     dict(upto=4, note="Full rules: the Breakout and Retest Masterclass.",
                          say="If you want the complete rules for trading this, step by step, watch the Breakout and "
                              "Retest Masterclass in this playlist."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the breakout mistakes beginners make most often.", show=None),
                dict(say="One: treating a wick as a breakout. Wait for the body to close beyond the level.",
                     show="1. Treating a wick as a breakout"),
                dict(say="Two: chasing the big candle, far from the level, with a wide stop and a poor reward to "
                         "risk.", show="2. Chasing far from the level"),
                dict(say="Three: expecting the retest to hit the exact line. Levels are zones. Price can dip a "
                         "little into the level and still hold.", show="3. Expecting the exact line"),
                dict(say="Four: ignoring a failed flip. If price closes back inside the range, the breakout idea "
                         "is wrong. Exit as planned.", show="4. Ignoring a failed flip"),
                dict(say="Five: trading breakouts out of tiny, choppy ranges. Those levels mean very little.",
                     show="5. Breakouts from tiny, choppy ranges"),
                dict(say="And six: forgetting the news calendar. Big reports can push price through a level and "
                         "straight back.", show="6. Forgetting the news calendar"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A wick pokes above resistance, but the candle closes below it. Is it a breakout?",
                          options=["Yes, a strong one", "Not yet, there's no close above", "Yes, sell it"],
                          answer=1, tag="WICK OR CLOSE?"),
                     dict(text="Price broke above resistance and came back to it. What is the old resistance now "
                               "expected to act as?",
                          options=["Support", "Resistance again", "Nothing"], answer=0,
                          chart=dict(setup="sr_flip", dir="bull", phase=3)),
                     dict(text="After a breakout, price falls back inside the range. What happened?",
                          options=["The breakout failed", "The flip worked", "The trend got stronger"], answer=0,
                          tag="WHAT HAPPENED?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A wick pokes above resistance, but the candle closes below it. "
                             "Is it a breakout? A, yes, a strong one. B, not yet, there's no close above. Or C, yes, "
                             "so sell it.",
                          "The answer is B, not yet.",
                          "A wick only shows that price visited the area. Without a candle body closing above the "
                          "level, there's no breakout yet.") +
                       _q(1, "Question two. Price broke above resistance and came back to it. What is the old "
                             "resistance now expected to act as? A, support. B, resistance again. Or C, nothing.",
                          "The answer is A, support.",
                          "That's the support and resistance flip. Old resistance often acts as new support on the "
                          "retest, although it can fail.") +
                       _q(2, "Question three. After a breakout, price falls back inside the range. What happened? A, "
                             "the breakout failed. B, the flip worked. Or C, the trend got stronger.",
                          "The answer is A, the breakout failed.",
                          "Closing back inside the range means the level didn't hold from the other side. Traders who "
                          "bought the break are now trapped, which is the topic of lesson eight.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A breakout is a candle closing beyond a clear level. A wick alone isn't enough.",
                     show="Breakout = a body close beyond the level"),
                dict(say="A retest is price coming back to the broken level, to test it from the other side.",
                     show="Retest = back to the broken level"),
                dict(say="The flip is old resistance becoming support, or old support becoming resistance.",
                     show="Flip: old ceiling, new floor (and back)"),
                dict(say="After a breakout, price can retest and flip, run away, or fail. Be ready for all three.",
                     show="Retest, runaway, or failure"),
                dict(say="Waiting for the retest improves the reward to risk, but no method catches every move.",
                     show="Patience costs some moves, saves others"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn pullbacks and trend continuation: how to tell "
                         "a healthy pause from the end of a trend.", show="Next: Pullbacks and Trend Continuation"),
                dict(say="It's in the Price Action Masterclass playlist, along with the full Breakout and Retest "
                         "Masterclass. Find five flips on past charts before you watch it.",
                     show="Practice: find 5 flips on past charts"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-07  (topics 223, 227)
    "b07_pullbacks_continuation": dict(
        code="B-07", track="B", topics=[223, 227], playlist=PRICE_ACTION,
        title="Pullbacks and Trend Continuation",
        titles=["Pullbacks and Trend Continuation Explained: Healthy Dips vs Real Reversals",
                "How to Trade Pullbacks in a Trend (Full Beginner Lesson)",
                "Pullback Trading for Beginners: Where Pullbacks Stop and When They Fail"],
        thumb=("PULLBACKS", "& TREND", "CONTINUATION"), thumb_tag="FULL LESSON",
        thumb_setup="flag", panel_tag="PRICE ACTION\nlesson 7",
        level="Price Action Masterclass - lesson 7", seo_setup="flag",
        extra_tags=["pullback trading", "trend continuation", "how to trade pullbacks", "buy the dip",
                    "trend following", "bull flag", "pullback vs reversal", "price action for beginners"],
        hashtags=["#pullback", "#priceaction", "#tradingforbeginners", "#trendtrading"],
        summary=("Lesson 7 of the Price Action Masterclass. Learn what a pullback is, how trends continue in "
                 "waves, where pullbacks often stop, how to tell a healthy pullback from a warning sign, and how "
                 "to measure pullback depth with example numbers. Includes the bull flag, a simple entry routine, "
                 "an honest pullback that turns into a reversal, common mistakes and a quiz."),
        objectives=["What a pullback is, and how trends continue",
                    "Pullbacks in an uptrend and in a downtrend",
                    "Healthy pullbacks vs warning signs",
                    "Where pullbacks often stop, and how deep they go",
                    "The bull flag, and a simple entry routine",
                    "A pullback that fails, mistakes and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=PULL, heading="AN UPTREND IN WAVES",
                 marks=[dict(kind="point", at=9, where="low", label="PULLBACK", color="accent", phase=2),
                        dict(kind="point", at=18, where="low", label="PULLBACK", color="accent", phase=2),
                        dict(kind="point", at=27, where="low", label="PULLBACK", color="accent", phase=2)],
                 segs=[
                     dict(upto=15, phase=1,
                          say="You spot a strong uptrend, but every time you want to buy, price has already run "
                              "away. And when it finally drops, you're scared it's the end of the trend."),
                     dict(upto=34, phase=1,
                          say="Look at this illustrative example. The trend doesn't go straight up. It moves in "
                              "waves: up, a little down, then up again."),
                     dict(upto=34, phase=2,
                          say="Those little dips are called pullbacks. They're where many trend traders look for "
                              "their entries."),
                     dict(upto=34, phase=2,
                          say="In this lesson you'll learn what pullbacks are, where they tend to stop, and how to "
                              "tell a healthy pullback from one that's turning into a reversal."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a pullback is, and what trend continuation means.",
                     show="Pullbacks and trend continuation"),
                dict(say="Then pullbacks in an uptrend and in a downtrend, and how to tell a healthy pullback from a "
                         "warning sign.", show="Healthy pullbacks vs warning signs"),
                dict(say="We'll look at where pullbacks often stop, and measure how deep they go with example "
                         "numbers.", show="Where they stop, and how deep they go"),
                dict(say="Then the bull flag, and a simple routine for planning a pullback entry.",
                     show="The bull flag and an entry routine"),
                dict(say="And finally, an honest example of a pullback that fails, the common mistakes, and a quiz.",
                     show="A failed pullback, mistakes, and a quiz"),
            ]),
            dict(id="what", chapter="What is a pullback?", kind="cards", heading="What is a pullback?", segs=[
                dict(say="Let's start with the words.", show=None),
                dict(say="A pullback is a short move against the trend. In an uptrend, it's a dip. In a downtrend, "
                         "it's a bounce.", show="PULLBACK: a short move against the trend"),
                dict(say="Traders also call it a retracement, because price retraces, or gives back, part of the "
                         "last move.", show="Also called a RETRACEMENT"),
                dict(say="Trend continuation means the trend carries on after the pullback, with a new higher high "
                         "in an uptrend, or a new lower low in a downtrend.", show="CONTINUATION: the trend carries on"),
                dict(say="In market structure terms, the low of each pullback in an uptrend becomes the next higher "
                         "low. You met those in lesson four.", show="Each pullback low = the next higher low"),
                dict(say="Why do pullbacks happen? Early buyers take profits, and new buyers wait for a better price. "
                         "For a while, sellers win a little ground.", show="Profit taking, and buyers waiting"),
                dict(say="The key question is always the same: is this just a pause, or is the trend ending? This "
                         "whole lesson is about answering that.", show="A pause, or the end of the trend?"),
            ]),
            dict(id="up", chapter="Pullbacks in an uptrend", kind="pattern", path=PULL, heading="PULLBACKS IN AN UPTREND",
                 marks=[dict(kind="point", at=9, where="low", label="HL", phase=2),
                        dict(kind="point", at=18, where="low", label="HL", phase=2),
                        dict(kind="point", at=27, where="low", label="HL", phase=2),
                        dict(kind="seg", x0=5, y0=0.45, x1=20, y1=0.45, color="level", dashed=True, phase=3),
                        dict(kind="seg", x0=14, y0=0.62, x1=29, y1=0.62, color="level", dashed=True, phase=3),
                        dict(kind="point", at=31, where="high", label="HH", color="up", phase=4)],
                 segs=[
                     dict(upto=34, phase=1,
                          say="Here's the same illustrative uptrend. Let's look more closely at each pullback."),
                     dict(upto=34, phase=2,
                          say="Each pullback ends at a higher low. Buyers come back in before price gets anywhere "
                              "near the previous low. That's what a healthy uptrend looks like."),
                     dict(upto=34, phase=3,
                          say="Now look at the dashed lines. They're drawn at old swing highs. The later pullbacks "
                              "stop close to those old highs."),
                     dict(upto=34, phase=3,
                          say="That's the support and resistance flip from the last lesson. The old high, which was "
                              "resistance, acts as support on the way back down."),
                     dict(upto=34, phase=4,
                          say="And after each pullback, the trend continues to a new higher high. Pullback, higher "
                              "low, higher high. That's trend continuation."),
                 ]),
            dict(id="down", chapter="Pullbacks in a downtrend", kind="pattern", path=PULL, dir="bear",
                 heading="PULLBACKS IN A DOWNTREND",
                 marks=[dict(kind="point", at=9, where="low", label=["HL", "LH"], phase=2),
                        dict(kind="point", at=18, where="low", label=["HL", "LH"], phase=2),
                        dict(kind="point", at=27, where="low", label=["HL", "LH"], phase=2),
                        dict(kind="point", at=31, where="high", label=["HH", "LL"], color="down", phase=3)],
                 segs=[
                     dict(upto=34, phase=1,
                          say="In a downtrend, everything flips. The pullbacks are bounces, short rallies against "
                              "the falling trend."),
                     dict(upto=34, phase=2,
                          say="Each bounce ends at a lower high. Sellers return before price gets back to the "
                              "previous high."),
                     dict(upto=34, phase=3,
                          say="Then the trend continues to a new lower low. Bounces in a downtrend often stop near "
                              "old swing lows, which now act as resistance."),
                     dict(upto=34, phase=3,
                          say="Many beginners only think about buying dips. But the same idea works for selling "
                              "rallies in a downtrend, if your market and account allow going short."),
                 ]),
            dict(id="healthy", chapter="Healthy pullback or warning sign?", kind="compare",
                 heading="Healthy pullback or warning sign?",
                 cols=["", "Healthy pullback", "Warning sign"],
                 rows=[["Candles", "Smaller than the trend move", "Bigger than the trend move"],
                       ["Speed", "Slow, drifting", "Fast and sharp"],
                       ["Depth", "Gives back part of the move", "Gives back most of it"],
                       ["Structure", "Holds above the last higher low", "Breaks the last higher low"],
                       ["Volume", "Often lighter", "Often heavier"],
                       ["Next move", "Trend makes a new high", "Fails to make a new high"]],
                 segs=[
                     dict(rows=0, say="So how do you tell a healthy pullback from the start of a reversal? Here are six "
                                      "clues, for an uptrend."),
                     dict(rows=1, say="The candles. In a healthy pullback, the down candles are smaller than the up "
                                      "candles of the trend. Big down candles are a warning."),
                     dict(rows=2, say="Speed. Healthy pullbacks usually drift. Fast, sharp drops show sellers acting "
                                      "with urgency."),
                     dict(rows=3, say="Depth. A healthy pullback gives back part of the last move. Giving back most of "
                                      "it is a warning."),
                     dict(rows=4, say="Structure, the most important clue. A healthy pullback holds above the last "
                                      "higher low. Breaking it damages the uptrend."),
                     dict(rows=5, say="Volume, when your market shows it. Pullbacks on lighter volume are often "
                                      "calmer than pullbacks on heavy volume."),
                     dict(rows=6, say="And the next move. A healthy pullback leads to a new high. A failure to make a "
                                      "new high is a lower high, which you know is a warning."),
                     dict(rows=6, say="No single clue decides it. Traders look for several pointing the same way."),
                 ]),
            dict(id="where", chapter="Where pullbacks often stop", kind="cards", heading="Where pullbacks often stop",
                 segs=[
                     dict(say="Pullbacks don't stop at random. These are the places traders watch.", show=None),
                     dict(say="An old swing high, flipping into support. You just saw this on the chart.",
                          show="An old swing high, now support"),
                     dict(say="A rising trendline, drawn under the higher lows, from the trendlines lesson.",
                          show="A rising trendline"),
                     dict(say="A demand zone, the base where the last strong move began, from the supply and demand "
                              "lesson.", show="A demand zone"),
                     dict(say="A round number, like fifty or one hundred, where many orders tend to sit.",
                          show="A round number"),
                     dict(say="When two of these line up at the same price, for example an old high right on a "
                              "trendline, many traders give that area extra attention.",
                          show="Two reasons at one price = extra attention"),
                     dict(say="None of these is a promise. They're simply the places where a pullback has a reason "
                              "to stop, so that's where you look for signs of buyers returning.",
                          show="A reason to stop, not a promise"),
                 ]),
            dict(id="depth", chapter="How deep is the pullback?", kind="compare", fixed=True,
                 heading="How deep? (example numbers)",
                 cols=["", "Price", "Result"],
                 rows=[["Trend move", "$100 to $120", "A $20 move"],
                       ["Shallow pullback", "Down to $114", "Gives back 30%"],
                       ["Half pullback", "Down to $110", "Gives back 50%"],
                       ["Deep pullback", "Down to $104", "Gives back 80%"],
                       ["Plan after $114", "Buy $116, stop $113", "Risk $3 per share"],
                       ["2R target", "$116 + $6", "$122"]],
                 segs=[
                     dict(rows=0, say="Let's measure pullback depth with simple example numbers. These are not real "
                                      "prices."),
                     dict(rows=1, say="Price rallies from one hundred to one hundred and twenty dollars. That's a "
                                      "twenty dollar move."),
                     dict(rows=2, say="If it pulls back to one hundred and fourteen, it has given back six dollars. Six "
                                      "out of twenty is thirty percent. That's a shallow pullback."),
                     dict(rows=3, say="A pullback to one hundred and ten gives back ten dollars, half the move, or fifty "
                                      "percent."),
                     dict(rows=4, say="A pullback to one hundred and four gives back sixteen dollars, eighty percent of "
                                      "the move. That's deep, and it's much closer to breaking the trend."),
                     dict(rows=5, say="Say price bounces from one hundred and fourteen, and you plan to buy at one "
                                      "hundred and sixteen, with a stop at one hundred and thirteen, just below the "
                                      "pullback low. That's three dollars of risk per share."),
                     dict(rows=6, say="A two R target is six dollars above the entry, at one hundred and twenty two. "
                                      "That's just above the old high, so price would need to make a new higher high "
                                      "to get there."),
                     dict(rows=6, say="Some traders use tools like Fibonacci retracements to measure depth. The idea is "
                                      "the same: how much of the last move has price given back?"),
                 ]),
            dict(id="flag", chapter="The bull flag", kind="chart", setup="flag", dir="bull",
                 panel=["Flagpole", "Flag", "Breakout", "Entry", "Stop + target"], segs=[
                     dict(phase=1, say="One of the best-known pullback shapes is the flag. This is an illustrative "
                                       "example chart. First, a strong, fast move up. That's the flagpole."),
                     dict(phase=2, say="Then a pullback that drifts slightly down inside two parallel lines. That's "
                                       "the flag. The candles are small, and the drop is shallow."),
                     dict(phase=2, say="Notice how it ticks the healthy boxes: small candles, slow speed, and only a "
                                       "part of the move given back."),
                     dict(phase=3, say="Then price breaks out of the top of the flag. The trend is continuing."),
                     dict(phase=4, say="Flag traders often enter on that breakout."),
                     dict(phase=5, say="The stop goes below the flag's low, where the pullback idea would be wrong."),
                     dict(phase=6, say="Here it worked. In a downtrend, the same shape upside down is a bear flag. "
                                       "And flags fail too, like every pattern."),
                 ]),
            dict(id="routine", chapter="A pullback entry routine", kind="flow", heading="A pullback entry routine",
                 nodes=[("Trend?", "HH and HL"), ("Pullback", "Into a level"), ("Signal", "Buyers return"),
                        ("Stop", "Below the pullback low"), ("Target", "Planned first")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine for an uptrend. First, confirm the trend: higher highs "
                                      "and higher lows on your chart. No trend, no pullback trade."),
                     dict(upto=1, say="Second, wait for a pullback into one of those levels: an old high, a trendline, "
                                      "or a demand zone."),
                     dict(upto=2, say="Third, wait for a sign that buyers are back, like a rejection candle, or price "
                                      "breaking above the high of the last pullback candle."),
                     dict(upto=3, say="Fourth, put the stop below the pullback low. If price goes there, the higher low "
                                      "has failed, and so has the idea."),
                     dict(upto=4, say="Fifth, plan the target before you enter, for example the previous high, or a "
                                      "multiple of your risk."),
                     dict(upto=4, note="No trend, no level, no signal? No trade.",
                          say="If one step is missing, there's no trade. Waiting for all five is what keeps you out "
                              "of the pullbacks that turn into reversals."),
                 ]),
            dict(id="fail", chapter="When a pullback fails", kind="pattern", path=PULL_FAIL,
                 heading="A PULLBACK THAT FAILS",
                 marks=[dict(kind="point", at=26, where="low", label="PULLBACK", color="accent", phase=2),
                        dict(kind="hline", y=0.68, x0=27, label="ENTRY", color="entry", phase=3),
                        dict(kind="hline", y=0.60, x0=27, label="STOP", color="stop", phase=3),
                        dict(kind="hline", y=0.52, x0=17, label="LAST HIGHER LOW", dashed=True, phase=4),
                        dict(kind="point", at=33, where="low", label="LOWER LOW", color="down", phase=4)],
                 segs=[
                     dict(upto=27, phase=1,
                          say="Now an honest example of a pullback that fails. This is illustrative. The uptrend "
                              "looks healthy, with higher highs and higher lows."),
                     dict(upto=27, phase=2,
                          say="Price pulls back, and the dip stops above the last higher low. So far, a normal "
                              "pullback."),
                     dict(upto=29, phase=3,
                          say="Price bounces, and a trader following the routine buys, with a stop below the "
                              "pullback low."),
                     dict(upto=36, phase=3,
                          say="But the bounce fails. Price drops hard, straight through the stop."),
                     dict(upto=36, phase=4,
                          say="It doesn't stop there. It breaks the last higher low and makes a lower low. The "
                              "pullback turned into a reversal."),
                     dict(upto=36, phase=4,
                          say="The trader with a stop lost a small, planned amount. A trader without one, hoping the "
                              "trend would return, could have lost far more. This is why the stop comes first."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the pullback mistakes beginners make most often.", show=None),
                dict(say="One: buying dips with no trend. In a range or a downtrend, a dip is not a pullback. It may "
                         "just be the next leg down.", show="1. Buying dips with no uptrend"),
                dict(say="Two: buying too early, while the pullback is still falling fast. Wait for a sign that "
                         "buyers are back.", show="2. Catching a falling move"),
                dict(say="Three: no stop, because it's just a pullback. Every pullback can become a reversal.",
                     show="3. No stop, because it's just a dip"),
                dict(say="Four: adding more and more as price keeps falling. That turns a small loss into a big "
                         "one.", show="4. Adding to a losing position"),
                dict(say="Five: ignoring a broken higher low. When structure breaks, the pullback idea is over.",
                     show="5. Ignoring a broken higher low"),
                dict(say="And six: chasing the move after the pullback is over, far from the level, with a poor "
                         "reward to risk.", show="6. Chasing after the pullback ends"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's how to practise pullbacks without risking money.", show=None),
                dict(say="Find a clear trend on a past chart, and scroll back to the middle of it.",
                     show="1. Find a clear trend on a past chart"),
                dict(say="Mark every pullback, and note where it stopped: old high, trendline, zone, or nowhere "
                         "special.", show="2. Mark each pullback and where it stopped"),
                dict(say="Measure each one. How much of the last move did it give back?",
                     show="3. Measure the depth"),
                dict(say="Mark which pullbacks continued the trend and which broke structure, and look for "
                         "differences in the candles.", show="4. Continued or failed? Compare them."),
                dict(say="After twenty pullbacks, you'll have a feel for what healthy looks like on your market.",
                     show="5. Repeat for 20 pullbacks"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price is in an uptrend and dips back toward an old high. What is this dip?",
                          options=["A pullback", "A reversal", "A breakout"], answer=0,
                          pattern=dict(path=PULL, marks=[], upto=19, phase=1, reveal_upto=34, reveal_phase=1)),
                     dict(text="Which pullback looks healthiest in an uptrend?",
                          options=["Small candles, holding above the last higher low",
                                   "Huge red candles breaking the last higher low",
                                   "A fast drop through every support"], answer=0, tag="HEALTHY OR NOT?"),
                     dict(text="Price moves from $100 to $120, then pulls back to $110. How much of the move did it "
                               "give back?", options=["25%", "50%", "75%"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price is in an uptrend and dips back toward an old high. What "
                             "is this dip? A, a pullback. B, a reversal. Or C, a breakout.",
                          "The answer is A, a pullback.",
                          "A short move against the trend is a pullback. In this example, the trend went on to make "
                          "a new high afterwards.") +
                       _q(1, "Question two. Which pullback looks healthiest in an uptrend? A, small candles, holding "
                             "above the last higher low. B, huge red candles breaking the last higher low. Or C, a "
                             "fast drop through every support.",
                          "The answer is A.",
                          "Small candles and intact structure suggest a pause. Big, fast drops that break the last "
                          "higher low are warning signs.") +
                       _q(2, "Question three. These are example numbers. Price moves from one hundred to one hundred "
                             "and twenty, then pulls back to one hundred and ten. How much of the move did it give "
                             "back? A, twenty five percent. B, fifty percent. Or C, seventy five percent.",
                          "The answer is B, fifty percent.",
                          "The move was twenty dollars. The pullback gave back ten of them. Ten out of twenty is "
                          "half, or fifty percent.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A pullback is a short move against the trend. Continuation is the trend carrying on "
                         "afterwards.", show="Pullback = a short move against the trend"),
                dict(say="In an uptrend, each pullback should end at a higher low. In a downtrend, at a lower high.",
                     show="Pullbacks end at HL (up) or LH (down)"),
                dict(say="Healthy pullbacks are slow, shallow and keep the structure. Fast, deep, structure-breaking "
                         "drops are warnings.", show="Slow and shallow = healthy"),
                dict(say="Pullbacks often stop at old highs, trendlines, zones and round numbers.",
                     show="Old highs, trendlines, zones, round numbers"),
                dict(say="Wait for buyers to return, keep the stop below the pullback low, and remember pullbacks can "
                         "fail.", show="Signal first. Stop below. They can fail."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll study the traps: failed breakouts, bull traps and "
                         "bear traps, and how to avoid being caught in them.",
                     show="Next: Failed Breakouts, Bull and Bear Traps"),
                dict(say="It's in the Price Action Masterclass playlist. Mark twenty pullbacks on past charts before "
                         "you watch it.", show="Practice: mark 20 pullbacks"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-08  (topics 224, 225, 226)
    "b08_failed_breakouts_traps": dict(
        code="B-08", track="B", topics=[224, 225, 226], playlist=PRICE_ACTION,
        title="Failed Breakouts, Bull Traps and Bear Traps",
        titles=["Failed Breakouts, Bull Traps and Bear Traps Explained",
                "What Is a Bull Trap and a Bear Trap? How Fake Breakouts Catch Traders (Full Lesson)",
                "Fake Breakouts for Beginners: Spot the Trap Before It Catches You"],
        thumb=("BULL TRAP", "BEAR TRAP", "EXPLAINED"), thumb_tag="FULL LESSON",
        thumb_setup="fakeout", panel_tag="PRICE ACTION\nlesson 8",
        level="Price Action Masterclass - lesson 8", seo_setup="fakeout",
        extra_tags=["bull trap", "bear trap", "failed breakout", "fake breakout", "fakeout trading",
                    "false breakout", "stop hunt", "price action for beginners"],
        hashtags=["#bulltrap", "#beartrap", "#fakeout", "#priceaction"],
        summary=("Lesson 8 of the Price Action Masterclass. Learn what a failed breakout is, how bull traps and "
                 "bear traps catch traders, and why they happen. Includes pattern charts of a bull trap and a "
                 "bear trap, the fakeout and liquidity sweep setups, how a real breakout differs from a trap, a "
                 "worked example with example numbers, an honest losing trap trade, a checklist and a quiz."),
        objectives=["What a failed breakout is",
                    "Bull traps and bear traps, step by step",
                    "Why traps happen: stops, chasers and big orders",
                    "Fakeouts and liquidity sweeps on the chart",
                    "Real breakout vs trap, and a worked example",
                    "When the trap trade fails, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=TRAP, marks=TRAP_MARKS[:3],
                 heading="IT LOOKED LIKE A BREAKOUT", segs=[
                     dict(upto=24, phase=1,
                          say="Price pushes against the same ceiling again and again. Finally it breaks through, "
                              "and you buy."),
                     dict(upto=34, phase=2,
                          say="A few candles later, price is back below the ceiling. Then it keeps falling, right "
                              "through your stop."),
                     dict(upto=34, phase=3,
                          say="If that's happened to you, you're not alone. It's called a trap, and it catches "
                              "beginners and experienced traders alike."),
                     dict(upto=34, phase=3,
                          say="In this lesson you'll learn what failed breakouts, bull traps and bear traps are, why "
                              "they happen, and how to protect yourself from them."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the key words: failed breakout, bull trap and bear trap.",
                     show="Failed breakouts, bull traps, bear traps"),
                dict(say="Then a bull trap and a bear trap, step by step, and why traps happen in the first place.",
                     show="Both traps, and why they happen"),
                dict(say="We'll look at two related setups, the fakeout and the liquidity sweep.",
                     show="Fakeouts and liquidity sweeps"),
                dict(say="Then how a real breakout differs from a trap, with a worked example using example numbers.",
                     show="Real breakout vs trap, worked example"),
                dict(say="And finally, what happens when trading the trap goes wrong, a checklist, and a quiz.",
                     show="When it goes wrong, a checklist, a quiz"),
            ]),
            dict(id="terms", chapter="Key terms", kind="cards", heading="Key terms", segs=[
                dict(say="Let's start with the words.", show=None),
                dict(say="A failed breakout is a breakout that doesn't hold. Price closes beyond a level, then comes "
                         "back through it. Traders also call it a fakeout or a false breakout.",
                     show="FAILED BREAKOUT: breaks a level, then comes back"),
                dict(say="A bull trap is a failed breakout to the upside. Price breaks above resistance, buyers jump "
                         "in, then price reverses down and traps them.", show="BULL TRAP: fake break UP, traps buyers"),
                dict(say="A bear trap is the opposite: a failed break to the downside. Price breaks below support, "
                         "sellers jump in, then price reverses up and traps them.",
                     show="BEAR TRAP: fake break DOWN, traps sellers"),
                dict(say="Trapped means those traders are now losing, and many of them will have to exit. Their "
                         "exits can push price even further against them.", show="TRAPPED: losing, and forced to exit"),
                dict(say="You can only call it a trap afterwards. In the moment, a trap and a real breakout can look "
                         "exactly the same.", show="A trap is only clear afterwards"),
            ]),
            dict(id="bulltrap", chapter="The bull trap", kind="pattern", path=TRAP, marks=TRAP_MARKS,
                 heading="BULL TRAP", segs=[
                     dict(upto=21, phase=1,
                          say="Here's a bull trap in an illustrative example. Price has been rejected from the same "
                              "resistance level three times."),
                     dict(upto=24, phase=2,
                          say="Then strong candles close above it. It looks like a textbook breakout, and breakout "
                              "buyers pile in."),
                     dict(upto=26, phase=2,
                          say="But there's no follow-through. Within a few candles, price closes back below the old "
                              "resistance."),
                     dict(upto=26, phase=3,
                          say="Now everyone who bought the breakout is losing. They're trapped. Many have stop losses "
                              "just below the level, and those stops are sell orders."),
                     dict(upto=34, phase=4,
                          say="As those stops are hit, the selling feeds on itself, and price drops all the way to "
                              "the bottom of the range and beyond."),
                     dict(upto=34, phase=4,
                          say="Notice how fast it was. A failed move in one direction often turns into a strong move "
                              "in the other."),
                 ]),
            dict(id="beartrap", chapter="The bear trap", kind="pattern", path=TRAP, dir="bear", marks=TRAP_MARKS,
                 heading="BEAR TRAP", segs=[
                     dict(upto=21, phase=1,
                          say="A bear trap is the same story, upside down. In this illustrative example, price keeps "
                              "bouncing from the same support level."),
                     dict(upto=24, phase=2,
                          say="Then it breaks below support with strong candles. Sellers jump in, expecting a big "
                              "drop."),
                     dict(upto=26, phase=2,
                          say="Instead, price closes back above the old support."),
                     dict(upto=26, phase=3,
                          say="The new sellers are trapped. Their stop losses sit just above the level, and those "
                              "stops are buy orders."),
                     dict(upto=34, phase=4,
                          say="As they're forced out, their buying adds fuel, and price squeezes higher."),
                 ]),
            dict(id="why", chapter="Why traps happen", kind="cards", heading="Why traps happen", segs=[
                dict(say="So why do traps happen so often at obvious levels?", show=None),
                dict(say="Stop orders cluster there. Everyone can see the level, so stop losses and breakout orders "
                         "pile up just beyond it.", show="Stops and breakout orders pile up"),
                dict(say="Those orders are liquidity, meaning a lot of orders waiting at one price. A large trader "
                         "who wants to sell a big position needs plenty of buyers.",
                     show="Big traders need LIQUIDITY to fill"),
                dict(say="A breakout above resistance creates exactly that: a wave of buy orders. Some large sellers "
                         "use it to sell, which can stop the breakout in its tracks.",
                     show="Breakout buying can meet big selling"),
                dict(say="Chasers run out of fuel. When everyone who wanted to buy the breakout has bought, there's "
                         "no one left to push price higher.", show="Chasers run out of fuel"),
                dict(say="And news or thin markets can spike price through a level, then let it fall straight back.",
                     show="News spikes and thin markets"),
                dict(say="Nobody can see who is behind each order, so treat these as reasons, not certainties. The "
                         "practical lesson is simple: obvious levels attract traps.",
                     show="Obvious levels attract traps"),
            ]),
            dict(id="fakeout", chapter="Trading the other side", kind="chart", setup="fakeout", dir="bear",
                 panel=["Range", "Fake breakout", "Trap", "Entry", "Stop + target"], segs=[
                     dict(phase=1, say="Some traders try to trade traps, instead of just avoiding them. This is the "
                                       "fakeout setup, in an illustrative example. First, a clear range."),
                     dict(phase=2, say="Price breaks above the range high. Here, that's a fake breakout."),
                     dict(phase=3, say="The next candle can't stay up, and closes back inside. The breakout buyers "
                                       "are trapped."),
                     dict(phase=4, say="A fakeout trader enters short as price returns inside the range. Going short "
                                       "means selling first and buying back later, which not every account allows."),
                     dict(phase=5, say="The stop goes just above the trap high. The target is the other side of the "
                                       "range."),
                     dict(phase=6, say="In this example it worked. The trapped buyers' exits helped push price down."),
                 ]),
            dict(id="sweep", chapter="The liquidity sweep", kind="chart", setup="sweep", dir="bull",
                 panel=["Equal lows", "Sweep", "Reclaim", "Entry", "Stop + target"], segs=[
                     dict(phase=1, say="A close cousin of the bear trap is the liquidity sweep, sometimes called a stop "
                                       "hunt. Here, price makes two equal lows. Many traders put their sell stops just "
                                       "below them."),
                     dict(phase=2, say="One candle dips below the equal lows, triggering those stops. That's the "
                                       "sweep."),
                     dict(phase=3, say="But it closes back above the level. Price has reclaimed it. Often, the sweep "
                                       "shows only as a wick."),
                     dict(phase=4, say="Sweep traders enter long after the reclaim."),
                     dict(phase=5, say="The stop goes below the sweep low, the point that would prove the idea wrong."),
                     dict(phase=6, say="The lesson for you: if your stop sits exactly at an obvious level, it's easy to "
                                       "sweep. Many traders place it a little further away, and size the trade "
                                       "smaller to keep the same risk."),
                 ]),
            dict(id="real", chapter="Real breakout or trap?", kind="compare", heading="Real breakout or trap?",
                 cols=["", "More like a real breakout", "More like a trap"],
                 rows=[["The close", "Strong body, closes far beyond", "Wick, or closes barely beyond"],
                       ["Follow-through", "Next candles keep going", "Stalls right away"],
                       ["Back inside?", "Stays outside the level", "Closes back inside quickly"],
                       ["Volume", "Often rising", "Often fading"],
                       ["Trend", "Breaks with the bigger trend", "Breaks against it"],
                       ["Room", "Space to the next level", "Straight into a bigger level"]],
                 segs=[
                     dict(rows=0, say="You can't know for sure in the moment, but some clues tilt the odds. Let's "
                                      "compare."),
                     dict(rows=1, say="The close. Real breakouts often close with a strong body, well beyond the level. "
                                      "Traps often show a wick, or a close only just beyond it."),
                     dict(rows=2, say="Follow-through. A real breakout usually keeps going on the next candles. A trap "
                                      "stalls right away."),
                     dict(rows=3, say="Back inside. This is the biggest clue. A close back inside the old range, soon "
                                      "after the break, is the classic sign of a failed breakout."),
                     dict(rows=4, say="Volume. Rising volume supports a breakout. Fading volume suggests fewer traders "
                                      "believe it."),
                     dict(rows=5, say="The trend. Breakouts with the bigger trend tend to hold better. Breakouts against "
                                      "it fail more often."),
                     dict(rows=6, say="And room. A breakout straight into a bigger level, like a daily resistance, has "
                                      "little space to run, and often stalls there."),
                 ]),
            dict(id="example", chapter="Worked example", kind="compare", fixed=True,
                 heading="Worked example (example numbers)",
                 cols=["", "Breakout buyer", "Trap trader (short)"],
                 rows=[["Entry", "Buy $80.60", "Sell $79.50"],
                       ["Stop", "$79.70", "$81.00"],
                       ["Risk per share", "$0.90", "$1.50"],
                       ["Price falls to $77", "Stopped: -$0.90 (-1R)", "+$2.50 (about 1.7R)"],
                       ["No stop, held to $77", "-$3.60 (-4R)", "-"]],
                 segs=[
                     dict(rows=0, say="Let's put numbers on a bull trap. These are simple example numbers, not real "
                                      "prices. Resistance is at eighty dollars."),
                     dict(rows=1, say="A breakout candle closes at eighty sixty, and a breakout buyer buys there. Later, "
                                      "a candle closes back below the level at seventy nine fifty, and a trap trader "
                                      "sells short there."),
                     dict(rows=2, say="The buyer's stop is at seventy nine seventy, below the level. The trap trader's "
                                      "stop is at eighty one, just above the trap high."),
                     dict(rows=3, say="So the buyer risks ninety cents per share, and the trap trader risks one dollar "
                                      "fifty."),
                     dict(rows=4, say="Price then falls to seventy seven, the bottom of the range. The buyer is stopped "
                                      "out for a loss of ninety cents, one R. The trap trader gains two fifty, about "
                                      "one point seven R."),
                     dict(rows=5, say="Now imagine the buyer had no stop, and held all the way down to seventy seven. "
                                      "That's a loss of three dollars and sixty cents, four times the planned risk."),
                     dict(rows=5, say="The trap itself wasn't the disaster. A one R loss is normal. Holding with no stop "
                                      "turned it into a four R loss."),
                 ]),
            dict(id="trapfail", chapter="When the trap trade fails", kind="chart", setup="fakeout", dir="bull",
                 fail=True, panel=["Range", "Break below", "Back inside", "Entry", "Stop + target"], segs=[
                     dict(phase=1, say="Trading traps can fail too, and you should see what that looks like. Here's "
                                       "another illustrative range."),
                     dict(phase=2, step=1, label="2  BREAK BELOW",
                          say="Price breaks below the range low."),
                     dict(phase=3, step=2, label="3  BACK INSIDE",
                          say="It snaps back inside, so it looks like a bear trap, with sellers caught out."),
                     dict(phase=4, say="A fakeout trader buys, expecting a squeeze back up."),
                     dict(phase=5, say="The stop is below the low of the move, and the target is the top of the range."),
                     dict(phase=6, say="But this time the break was real. Price turns down again and hits the stop. "
                                       "The trader who tried to trade the trap is the one who got trapped."),
                     dict(phase=6, say="That's a normal, planned loss. Every approach in this course loses sometimes. "
                                       "The stop is what keeps a loss like this small."),
                 ]),
            dict(id="avoid", chapter="How to avoid traps", kind="flow", heading="How to avoid traps",
                 nodes=[("Wait for a close", "Not just a wick"), ("Watch the next candles", "Follow-through?"),
                        ("Check the context", "Trend and room"), ("Stop beyond", "Not right on the level"),
                        ("Back inside?", "Exit as planned")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine to avoid getting caught. First, wait for a candle to "
                                      "close beyond the level. A wick alone is not a breakout."),
                     dict(upto=1, say="Second, watch the next candles. Real breakouts usually keep going. Many traders "
                                      "also wait for a retest, as you learned two lessons ago."),
                     dict(upto=2, say="Third, check the context. Does the break agree with the bigger trend, and is "
                                      "there room before the next big level?"),
                     dict(upto=3, say="Fourth, place your stop a little beyond the level, not right on it, and size the "
                                      "position so the loss stays within your plan."),
                     dict(upto=4, say="Fifth, if price closes back inside the old range, accept that the breakout "
                                      "failed, and exit as planned. Don't wait and hope."),
                     dict(upto=4, note="You can't avoid every trap. You can keep every trap small.",
                          say="You can't avoid every trap. Nobody can. But you can make sure every trap costs you a "
                              "small, planned amount."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the trap mistakes beginners make most often.", show=None),
                dict(say="One: buying the very first tick through resistance, before any candle has closed.",
                     show="1. Buying before the candle closes"),
                dict(say="Two: holding a failed breakout and hoping. A close back inside is the market telling you "
                         "the idea is wrong.", show="2. Hoping a failed breakout recovers"),
                dict(say="Three: flipping to the other side out of anger, with no plan. Revenge trades are rarely "
                         "good trades.", show="3. Revenge trades in the other direction"),
                dict(say="Four: putting stops exactly at the obvious level, where they're easy to sweep.",
                     show="4. Stops exactly at the obvious level"),
                dict(say="And five: thinking every breakout is a trap. Many breakouts are real. The goal is to keep "
                         "losses small, not to fear every move.", show="5. Thinking every breakout is a trap"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price broke above resistance, then closed back below it. What is this?",
                          options=["A bull trap", "A bear trap", "A healthy pullback"], answer=0,
                          pattern=dict(path=TRAP, marks=TRAP_MARKS[:1], upto=27, phase=1, reveal_upto=34,
                                       reveal_phase=4)),
                     dict(text="Price broke below support, then closed back above it. Who is trapped?",
                          options=["Buyers", "Sellers", "Nobody"], answer=1,
                          pattern=dict(path=TRAP, dir="bear", marks=TRAP_MARKS[:1], upto=27, phase=1,
                                       reveal_upto=34, reveal_phase=4)),
                     dict(text="What limits the damage when a trap catches you?",
                          options=["A planned stop loss", "Adding more to the trade", "Waiting and hoping"], answer=0,
                          tag="PROTECT YOURSELF"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price broke above resistance, then closed back below it. What "
                             "is this? A, a bull trap. B, a bear trap. Or C, a healthy pullback.",
                          "The answer is A, a bull trap.",
                          "A failed breakout to the upside traps the buyers who bought the break. In this example, "
                          "price then fell hard.") +
                       _q(1, "Question two. Price broke below support, then closed back above it. Who is trapped? A, "
                             "buyers. B, sellers. Or C, nobody.",
                          "The answer is B, sellers.",
                          "That's a bear trap. Traders who sold the breakdown are now losing, and their exits are buy "
                          "orders that can push price higher.") +
                       _q(2, "Question three. What limits the damage when a trap catches you? A, a planned stop loss. "
                             "B, adding more to the trade. Or C, waiting and hoping.",
                          "The answer is A, a planned stop loss.",
                          "Traps happen to everyone. A planned stop keeps the loss small. Adding more or hoping can "
                          "turn a small loss into a large one.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A failed breakout breaks a level, then comes back through it.",
                     show="Failed breakout = breaks, then comes back"),
                dict(say="A bull trap catches buyers above resistance. A bear trap catches sellers below support.",
                     show="Bull trap = buyers. Bear trap = sellers."),
                dict(say="Traps happen at obvious levels, where stops and breakout orders pile up.",
                     show="Obvious levels attract traps"),
                dict(say="A close back inside soon after the break is the biggest warning sign.",
                     show="Back inside quickly = the biggest warning"),
                dict(say="You can't avoid every trap, but a planned stop keeps every one of them small.",
                     show="Plan the stop. Keep traps small."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn how trends end: trend reversals, break of "
                         "structure, and change of character.",
                     show="Next: Trend Reversal, BOS and CHoCH"),
                dict(say="It's in the Price Action Masterclass playlist. Find three bull traps and three bear traps "
                         "on past charts before you watch it.", show="Practice: find 3 bull and 3 bear traps"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-09  (topics 228, 229, 230)
    "b09_reversal_bos_choch": dict(
        code="B-09", track="B", topics=[228, 229, 230], playlist=PRICE_ACTION,
        title="Trend Reversal, Break of Structure and CHoCH",
        titles=["Break of Structure vs Change of Character (BOS vs CHoCH) Explained",
                "How Trends Reverse: Break of Structure and Change of Character (Full Lesson)",
                "BOS and CHoCH for Beginners: Spot a Trend Reversal Step by Step"],
        thumb=("BOS", "VS CHoCH", "EXPLAINED"), thumb_tag="FULL LESSON",
        thumb_setup="structure", panel_tag="PRICE ACTION\nlesson 9",
        level="Price Action Masterclass - lesson 9", seo_setup="structure",
        extra_tags=["break of structure", "change of character", "bos vs choch", "trend reversal",
                    "market structure trading", "how to spot a trend reversal", "smart money concepts",
                    "price action for beginners"],
        hashtags=["#marketstructure", "#breakofstructure", "#trendreversal", "#priceaction"],
        summary=("Lesson 9 of the Price Action Masterclass. Learn how trends reverse, using market structure. In "
                 "this course a break of structure (BOS) is a break in the direction of the trend, and a change of "
                 "character (CHoCH) is the first break against it. Definitions vary between methods, so we explain "
                 "both clearly. Includes bearish and bullish reversals, a worked example with example numbers, an "
                 "honest CHoCH that fails, a checklist, mistakes and a quiz."),
        objectives=["What a trend reversal is, in structure terms",
                    "Break of structure (BOS): a break with the trend",
                    "Change of character (CHoCH): the first break against it",
                    "From CHoCH to a new trend, step by step",
                    "A worked example, and a CHoCH that fails",
                    "A reversal checklist, mistakes and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=REV, marks=REV_MARKS[:4],
                 heading="HOW DOES A TREND END?", segs=[
                     dict(upto=22, phase=1,
                          say="Every trend ends eventually. The hard part is telling the difference between a trend "
                              "that's just resting, and a trend that's turning around."),
                     dict(upto=22, phase=2,
                          say="In this illustrative example, price is in a clear uptrend: higher highs and higher "
                              "lows."),
                     dict(upto=37, phase=2,
                          say="And then it isn't. The swings start pointing down instead."),
                     dict(upto=37, phase=2,
                          say="In this lesson you'll learn to read that change step by step, using two terms you'll "
                              "hear a lot: break of structure, and change of character."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a trend reversal is, in the language of market structure from lesson four.",
                     show="What a trend reversal is"),
                dict(say="Second, break of structure, B O S: a break in the direction of the trend.",
                     show="BOS: a break WITH the trend"),
                dict(say="Third, change of character, often written C H o C H: the first break against the trend.",
                     show="CHoCH: the first break AGAINST the trend"),
                dict(say="Then how a CHoCH can grow into a new trend, with a worked example using example numbers.",
                     show="From CHoCH to a new trend, worked example"),
                dict(say="And finally, an honest CHoCH that fails, a checklist, common mistakes and a quiz.",
                     show="A failed CHoCH, a checklist, and a quiz"),
            ]),
            dict(id="terms", chapter="Key terms", kind="cards", heading="Key terms", segs=[
                dict(say="Let's define the words carefully, because this is where most of the confusion comes from.",
                     show=None),
                dict(say="A trend reversal is when an uptrend turns into a downtrend, or a downtrend turns into an "
                         "uptrend. In structure terms, the swing labels flip.",
                     show="REVERSAL: the swing labels flip"),
                dict(say="A break of structure, or B O S, is when price closes beyond a swing point in the direction "
                         "of the trend. In an uptrend, a close above the last swing high.",
                     show="BOS: close beyond a swing, WITH the trend"),
                dict(say="A change of character, or CHoCH, is the first break of structure against the trend. In an "
                         "uptrend, the first close below the last higher low.",
                     show="CHoCH: the FIRST break AGAINST the trend"),
                dict(say="So a BOS says the trend is continuing. A CHoCH says the trend's character may be "
                         "changing. May be, not is.", show="BOS = continuing. CHoCH = may be changing."),
                dict(say="One honest note. Different methods and teachers use these words differently. These are "
                         "the definitions we use, consistently, in this course.",
                     show="Definitions vary. These are ours."),
            ]),
            dict(id="bos", chapter="Break of structure", kind="pattern", path=UPTREND, marks=BOS_MARKS,
                 heading="BOS: A BREAK WITH THE TREND", segs=[
                     dict(upto=33, phase=1,
                          say="Here's the uptrend from the market structure lesson again. This is an illustrative "
                              "example."),
                     dict(upto=33, phase=2,
                          say="The dashed line marks the first swing high. When price closes above it, that's a "
                              "break of structure, in the direction of the trend."),
                     dict(upto=33, phase=3,
                          say="And it happens again, and again. Every new higher high is a BOS. Each one tells you "
                              "buyers are still in control."),
                     dict(upto=33, phase=3,
                          say="In a downtrend it's the mirror image. Each close below the last swing low is a BOS to "
                              "the downside."),
                     dict(upto=33, phase=3,
                          say="A BOS on its own is not a buy signal. It simply confirms the trend. Many traders use "
                              "it to decide which direction to look for trades in, then wait for a pullback."),
                 ]),
            dict(id="choch", chapter="Change of character", kind="pattern", path=REV, marks=REV_MARKS,
                 heading="CHoCH: THE FIRST BREAK AGAINST", segs=[
                     dict(upto=22, phase=1,
                          say="Now the reversal. In this illustrative example, price is trending up."),
                     dict(upto=22, phase=2,
                          say="Higher highs and higher lows. The last higher low, marked here, is the level that "
                              "protects the uptrend."),
                     dict(upto=28, phase=2,
                          say="Then price drops hard from the last high."),
                     dict(upto=28, phase=3,
                          say="It closes below the last higher low. That's the first break of structure against the "
                              "uptrend: a change of character."),
                     dict(upto=28, phase=3,
                          say="It's a warning, not a verdict. Buyers failed to defend the level they had defended all "
                              "the way up. Something has changed."),
                     dict(upto=28, phase=3,
                          say="A buyer holding from the uptrend now has a reason to protect their profit, or exit. "
                              "But a CHoCH alone does not prove a downtrend has started."),
                 ]),
            dict(id="newtrend", chapter="From CHoCH to a new trend", kind="pattern", path=REV, marks=REV_MARKS,
                 heading="FROM CHoCH TO A NEW TREND", segs=[
                     dict(upto=28, phase=3,
                          say="Here's the same chart, right after the change of character. What would confirm a real "
                              "reversal?"),
                     dict(upto=31, phase=3,
                          say="First, watch the bounce. Price rallies, but stops well below the last high."),
                     dict(upto=31, phase=4,
                          say="That's a lower high. Now we have a lower low and a lower high, the first two pieces "
                              "of a downtrend."),
                     dict(upto=37, phase=4,
                          say="Then price falls again, below the low that the CHoCH made."),
                     dict(upto=37, phase=5,
                          say="That close is a break of structure, but now in the direction of the new downtrend. "
                              "It's a BOS down, and it makes a lower low."),
                     dict(upto=37, phase=5,
                          say="So the full sequence is: CHoCH, then a lower high, then a BOS in the new direction. "
                              "Each step adds evidence. None of them makes it certain."),
                 ]),
            dict(id="bull", chapter="A bullish reversal", kind="pattern", path=REV, dir="bear", marks=REV_MARKS,
                 heading="A BULLISH REVERSAL", segs=[
                     dict(upto=22, phase=2,
                          say="It works the same way at the bottom of a downtrend. Here, illustrative again, price "
                              "makes lower highs and lower lows."),
                     dict(upto=28, phase=3,
                          say="Then it closes above the last lower high. That's a bullish change of character, the "
                              "first break against the downtrend."),
                     dict(upto=31, phase=4,
                          say="The next pullback holds above the previous low. That's a higher low."),
                     dict(upto=37, phase=5,
                          say="Then price closes above the high that the CHoCH made. That's a BOS up, and a higher "
                              "high. The swings are now pointing up."),
                     dict(upto=37, phase=5,
                          say="Same steps, flipped: CHoCH, higher low, BOS. Learn one direction well, and you know "
                              "both."),
                 ]),
            dict(id="compare", chapter="BOS vs CHoCH", kind="compare", heading="BOS vs CHoCH",
                 cols=["", "BOS (with the trend)", "CHoCH (against it)"],
                 rows=[["Direction", "With the trend", "Against the trend"],
                       ["In an uptrend", "Close above the last high", "Close below the last higher low"],
                       ["In a downtrend", "Close below the last low", "Close above the last lower high"],
                       ["Tells you", "The trend continues", "The trend may be changing"],
                       ["How often", "Many times in a trend", "Once, at the first break"],
                       ["Many traders", "Look for pullback entries", "Protect profits, wait"]],
                 segs=[
                     dict(rows=0, say="Let's put the two side by side."),
                     dict(rows=1, say="Direction. A BOS breaks structure with the trend. A CHoCH breaks it against the "
                                      "trend."),
                     dict(rows=2, say="In an uptrend, a BOS is a close above the last swing high. A CHoCH is a close "
                                      "below the last higher low."),
                     dict(rows=3, say="In a downtrend, it's flipped. A BOS is a close below the last swing low. A CHoCH "
                                      "is a close above the last lower high."),
                     dict(rows=4, say="What it tells you. A BOS says the trend is continuing. A CHoCH says it may be "
                                      "changing."),
                     dict(rows=5, say="How often. You'll see many BOS in a healthy trend. The CHoCH is only the first "
                                      "break against it. After that, breaks in the new direction are BOS again."),
                     dict(rows=6, say="And what many traders do. After a BOS, they look for pullback entries with the "
                                      "trend. After a CHoCH, they protect profits and wait for more evidence."),
                 ]),
            dict(id="vary", chapter="Why definitions vary", kind="cards", heading="Why definitions vary", segs=[
                dict(say="If you watch other videos, you'll hear these terms used in different ways. Here's why that "
                         "happens, and how to handle it.", show=None),
                dict(say="Some traders call every break of a swing point a break of structure, in either direction, "
                         "and don't use CHoCH at all.", show="Some call every break a BOS"),
                dict(say="Some use market structure shift for the first break against the trend, sometimes with "
                         "extra conditions. That's the topic of the next lesson.",
                     show="Others say market structure shift"),
                dict(say="Some count a wick through the level. Others, like this course, need a candle to close "
                         "beyond it.", show="Wick or close? We use the close."),
                dict(say="And which swing counts depends on how big the swings are you're watching, and on the "
                         "timeframe.", show="It depends on the swings and the timeframe"),
                dict(say="None of these is the one true version. What matters is that you pick clear definitions, "
                         "write them down, and use them the same way every time.",
                     show="Pick clear rules. Use them consistently."),
            ]),
            dict(id="example", chapter="Worked example", kind="compare", fixed=True,
                 heading="Worked example (example numbers)",
                 cols=["Step", "Price", "What it means"],
                 rows=[["Higher low", "$100", "The level to watch"],
                       ["Higher high", "$120", "Uptrend intact"],
                       ["Drop to $97", "Closes below $100", "CHoCH"],
                       ["Bounce to $112", "Below $120", "Lower high"],
                       ["Close at $95", "Below $97", "BOS down"],
                       ["Long from $105", "Stop at $99.50", "Loss $5.50 per share"]],
                 segs=[
                     dict(rows=0, say="Let's walk through a reversal with simple example numbers. These are not real "
                                      "prices."),
                     dict(rows=2, say="Price is in an uptrend. The last higher low is at one hundred dollars, and the "
                                      "last higher high is at one hundred and twenty."),
                     dict(rows=3, say="Price drops to ninety seven, closing below one hundred. That's the first close "
                                      "below the last higher low: a CHoCH."),
                     dict(rows=4, say="It bounces to one hundred and twelve, which is below one hundred and twenty. "
                                      "That's a lower high."),
                     dict(rows=5, say="Then it closes at ninety five, below the ninety seven low made by the CHoCH. "
                                      "That's a BOS down. The structure now points down."),
                     dict(rows=6, say="Now think about a trader who bought at one hundred and five during the uptrend, "
                                      "with a stop at ninety nine fifty, just below the higher low."),
                     dict(rows=6, say="The CHoCH takes them out for a loss of five dollars and fifty cents per share. "
                                      "That stopped a small loss from becoming a much bigger one as the reversal "
                                      "played out."),
                     dict(rows=6, say="Notice that the stop sat right where the CHoCH would happen. Placing stops "
                                      "beyond the level that protects the trend is a common way to let structure tell "
                                      "you when you're wrong."),
                 ]),
            dict(id="failed", chapter="When a CHoCH fails", kind="pattern", path=FAKE_CHOCH,
                 heading="A CHoCH THAT FAILS",
                 marks=[dict(kind="point", at=17, where="low", label="HL", phase=1),
                        dict(kind="point", at=21, where="high", label="HH", phase=1),
                        dict(kind="seg", x0=17, y0=0.48, x1=25, y1=0.48, color="accent", dashed=True, phase=2),
                        dict(kind="text", x=19.5, y=0.435, text="CHoCH", color="accent", phase=2),
                        dict(kind="point", at=29, where="high", label="LH?", color="accent", phase=3),
                        dict(kind="point", at=34, where="high", label="NEW HH", color="up", phase=4)],
                 segs=[
                     dict(upto=22, phase=1,
                          say="Now an honest example of a change of character that goes nowhere. This is "
                              "illustrative. Price is in an uptrend."),
                     dict(upto=27, phase=2,
                          say="Price drops and closes below the last higher low. By our definition, that's a CHoCH."),
                     dict(upto=30, phase=3,
                          say="The bounce stalls below the last high. It looks like a lower high is forming, and a "
                              "trader who sold short on the CHoCH feels confident."),
                     dict(upto=37, phase=4,
                          say="But buyers come back. Price rallies straight through the old high and makes a new "
                              "higher high. The uptrend survived."),
                     dict(upto=37, phase=4,
                          say="That deep drop was just a big pullback. Anyone who treated the CHoCH as proof of a "
                              "downtrend took a loss, hopefully a small one, with a stop above the last high."),
                     dict(upto=37, phase=4,
                          say="This is why many traders wait for the next steps, a lower high and a BOS in the new "
                              "direction, and why even those can fail."),
                 ]),
            dict(id="checklist", chapter="A reversal checklist", kind="flow", heading="A reversal checklist",
                 nodes=[("Clear trend?", "Swings labelled"), ("Key level", "Last HL or LH"),
                        ("CHoCH", "A close through it"), ("New swing", "LH or HL forms"),
                        ("BOS", "New direction confirmed")],
                 segs=[
                     dict(upto=0, say="Here's a checklist for reading a possible reversal. First, was there a clear "
                                      "trend, with labelled swings? You can't reverse a trend that didn't exist."),
                     dict(upto=1, say="Second, mark the key level: the last higher low in an uptrend, or the last lower "
                                      "high in a downtrend."),
                     dict(upto=2, say="Third, wait for a candle to close through it. That's the change of character."),
                     dict(upto=3, say="Fourth, watch the next swing. In a bearish reversal, a lower high. In a bullish "
                                      "one, a higher low."),
                     dict(upto=4, say="Fifth, a break of structure in the new direction. Now the swings point the other "
                                      "way."),
                     dict(upto=4, note="More steps = more evidence. Never certainty.",
                          say="Each step adds evidence, and each step you wait for means a later entry. There's no "
                              "perfect answer. Decide in advance how much evidence you need, and write it down."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the reversal mistakes beginners make most often.", show=None),
                dict(say="One: calling a reversal on the first big red candle, before any structure has broken.",
                     show="1. Calling a top on one red candle"),
                dict(say="Two: treating a CHoCH as a certainty. It's an early warning, and some fail completely.",
                     show="2. Treating a CHoCH as certain"),
                dict(say="Three: using tiny swings. On a very small timeframe, you'll see a CHoCH every few minutes, "
                         "and most mean nothing.", show="3. Reading CHoCH on tiny swings"),
                dict(say="Four: mixing up the terms halfway through a chart. Decide what BOS and CHoCH mean to you, "
                         "and stick with it.", show="4. Switching definitions mid-chart"),
                dict(say="Five: ignoring the higher timeframe. A CHoCH on a five minute chart may just be a pullback "
                         "inside a daily uptrend.", show="5. Ignoring the higher timeframe"),
                dict(say="And six: trying to pick the exact top or bottom. Reversals are only clear afterwards. "
                         "Waiting for structure means giving up the first part of the move.",
                     show="6. Trying to catch the exact top"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="In an uptrend, price closes above the last swing high. In this course, what is that?",
                          options=["A break of structure (BOS)", "A change of character (CHoCH)", "A bear trap"],
                          answer=0,
                          pattern=dict(path=UPTREND, marks=BOS_MARKS[:1], upto=13, phase=2, reveal_upto=13,
                                       reveal_phase=2)),
                     dict(text="After higher highs and higher lows, price closes below the last higher low. What is "
                               "it?", options=["A BOS with the trend", "A CHoCH", "Nothing important"], answer=1,
                          pattern=dict(path=REV, marks=REV_MARKS[:5], upto=28, phase=3, reveal_upto=28,
                                       reveal_phase=3)),
                     dict(text="Does one CHoCH confirm a new downtrend?",
                          options=["Yes, every time", "No, it's an early warning", "It means buy more"], answer=1,
                          tag="CONFIRMED?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In an uptrend, price closes above the last swing high. In this "
                             "course, what is that called? A, a break of structure. B, a change of character. Or C, a "
                             "bear trap.",
                          "The answer is A, a break of structure, or BOS.",
                          "A close beyond a swing point in the direction of the trend is a BOS. It confirms the "
                          "uptrend is continuing.") +
                       _q(1, "Question two. After higher highs and higher lows, price closes below the last higher "
                             "low. What is it? A, a BOS with the trend. B, a CHoCH. Or C, nothing important.",
                          "The answer is B, a change of character.",
                          "It's the first break of structure against the uptrend. That's a CHoCH by our definition, "
                          "and an important warning.") +
                       _q(2, "Question three. Does one CHoCH confirm a new downtrend? A, yes, every time. B, no, it's "
                             "an early warning. Or C, it means buy more.",
                          "The answer is B, it's an early warning.",
                          "A CHoCH can fail, as you saw. Many traders wait for a lower high and a BOS in the new "
                          "direction, and even then, nothing is certain.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A reversal is when the swing labels flip: from higher highs and lows to lower ones, or the "
                         "other way round.", show="Reversal = the swing labels flip"),
                dict(say="In this course, a BOS is a close beyond a swing point in the direction of the trend.",
                     show="BOS = a break WITH the trend"),
                dict(say="A CHoCH is the first close through the key level against the trend.",
                     show="CHoCH = the first break AGAINST it"),
                dict(say="The usual sequence is CHoCH, then a new swing, then a BOS in the new direction. Each step "
                         "adds evidence.", show="CHoCH, new swing, BOS"),
                dict(say="Definitions vary between methods. Pick clear rules, and remember that every signal can "
                         "fail.", show="Clear rules. Every signal can fail."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll look at market structure shifts, and the difference "
                         "between internal and external structure.",
                     show="Next: Structure Shift, Internal vs External"),
                dict(say="It's in the Price Action Masterclass playlist. Find three reversals on past charts and label "
                         "the CHoCH and the BOS before you watch it.", show="Practice: label 3 reversals"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
}
