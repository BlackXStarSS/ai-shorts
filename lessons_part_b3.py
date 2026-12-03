"""lessons_part_b3.py - B-16 to B-21 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

# ---------------------------------------------------------------- shared pattern shapes (bull versions)
# B-16: ascending triangle (dir="bear" gives the descending triangle). Flat top 0.70 (peaks 6, 15, 24), rising
# lows 10 (0.45), 19 (0.535), 27 (0.61) -> line 0.4312 at x=8, 0.6382 at x=30. Breakout 30, retest 33,
# height 0.70 - 0.45 = 0.25 -> rough target 0.95 (reached at 39)
_ASC_PATH = [[0, 0.20], [6, 0.70], [10, 0.45], [15, 0.70], [19, 0.535], [24, 0.70], [27, 0.61], [30, 0.79],
             [33, 0.71], [39, 0.95], [41, 0.90]]
_ASC_VOL = [[6, 1.3], [15, 1.0], [24, 0.7], [27, 0.6], [29, 1.9], [30, 2.2]]
_ASC_MARKS = [dict(kind="hline", y=0.70, x0=5, label=["FLAT TOP", "FLAT BOTTOM"], phase=1),
              dict(kind="seg", x0=8, y0=0.4312, x1=30, y1=0.6382, label=["RISING LOWS", "FALLING HIGHS"],
                   phase=1)]
# B-16: symmetrical triangle. Upper line 0.7878 at x=5 -> 0.5933 at x=30, lower line 0.4122 at x=9 -> 0.5756
# at x=30. Breakout at 29, retest 32, widest height about 0.36 -> rough target about 0.96
_SYM_PATH = [[0, 0.22], [6, 0.78], [10, 0.42], [15, 0.71], [19, 0.49], [23, 0.648], [26, 0.544], [29, 0.69],
             [32, 0.59], [38, 0.97], [40, 0.92]]
_SYM_MARKS = [dict(kind="seg", x0=5, y0=0.7878, x1=30, y1=0.5933, phase=1),
              dict(kind="seg", x0=9, y0=0.4122, x1=30, y1=0.5756, phase=1),
              dict(kind="text", x=17, y=0.80, text="LOWER HIGHS", color="level", phase=1, until=2),
              dict(kind="text", x=20, y=0.40, text="HIGHER LOWS", color="level", phase=1, until=2)]

# B-17: bull flag (dir="bear" gives the bear flag). Pole 3 (0.26) -> 9 (0.66), flag highs 9/13/17 on a line
# 0.6641 at x=8.5 -> 0.5544 at x=22, lows 11/15/19 on a parallel line 0.5841 at x=10.5 -> 0.4906 at x=22.
# Breakout around 20-21 (line ~0.57), pole 0.40 -> rough target about 0.98 (reached at 31)
_FLAG_PATH = [[0, 0.22], [3, 0.26], [9, 0.66], [11, 0.58], [13, 0.6275], [15, 0.5475], [17, 0.595], [19, 0.515],
              [22, 0.72], [24, 0.665], [31, 0.98], [33, 0.93]]
_FLAG_VOL = [[4, 1.6], [5, 1.8], [6, 1.8], [7, 1.6], [8, 1.4], [10, 0.5], [12, 0.45], [14, 0.4], [16, 0.4],
             [18, 0.35], [20, 1.6], [21, 2.0]]
_FLAG_MARKS = [dict(kind="seg", x0=8.5, y0=0.6641, x1=22, y1=0.5544, phase=1),
               dict(kind="seg", x0=10.5, y0=0.5841, x1=22, y1=0.4906, phase=1)]
# B-17: bull pennant (dir="bear" gives the bear pennant). Same pole; highs 9/13/17 on 0.6625 (x=8.5) -> 0.595
# (x=22), lows 11/15/19 on 0.5381 (x=10.5) -> 0.5813 (x=22). Breakout around 20-21
_PEN_PATH = [[0, 0.22], [3, 0.26], [9, 0.66], [11, 0.54], [13, 0.64], [15, 0.555], [17, 0.62], [19, 0.57],
             [22, 0.76], [24, 0.72], [31, 0.98], [33, 0.94]]
_PEN_MARKS = [dict(kind="seg", x0=8.5, y0=0.6625, x1=22, y1=0.595, phase=1),
              dict(kind="seg", x0=10.5, y0=0.5381, x1=22, y1=0.5813, phase=1)]

# B-18: rising wedge (dir="bear" gives the falling wedge). Highs 6/14/22 on a line 0.632 (x=5) -> 0.824 (x=29),
# lows 9/17/25 on a steeper line 0.38 (x=8) -> 0.80 (x=29); they would meet near x=31. Close below the lower
# line at about x=28, rough target = the start of the wedge (0.40, reached at 38)
_RW_PATH = [[0, 0.30], [6, 0.64], [9, 0.40], [14, 0.704], [17, 0.56], [22, 0.768], [25, 0.72], [27, 0.79],
            [31, 0.55], [33, 0.62], [38, 0.40], [40, 0.44]]
_RW_VOL = [[6, 1.4], [14, 1.1], [22, 0.7], [25, 0.6], [27, 0.5], [28, 1.9], [29, 2.1]]
_RW_MARKS = [dict(kind="seg", x0=5, y0=0.632, x1=29, y1=0.824, phase=1),
             dict(kind="seg", x0=8, y0=0.38, x1=29, y1=0.80, phase=1)]
# B-18: a rising CHANNEL (parallel lines, slope 0.01875) to compare with the wedge
_CH_PATH = [[0, 0.20], [5, 0.45], [8, 0.35], [13, 0.60], [16, 0.50], [21, 0.75], [24, 0.65], [29, 0.90],
            [31, 0.84]]
_CH_MARKS = [dict(kind="seg", x0=4, y0=0.4313, x1=31, y1=0.9375, phase=1),
             dict(kind="seg", x0=7, y0=0.3312, x1=31, y1=0.7812, phase=1)]

# B-19: continuation rectangle (dir="bear" gives the bearish one). Tops 6/13/20/27 at 0.55, bottoms 9/16/23 at
# 0.38 (height 0.17). Close above at about 30-31, retest 34 (0.565), rough target 0.72
_RECT_PATH = [[0, 0.12], [6, 0.55], [9, 0.38], [13, 0.55], [16, 0.38], [20, 0.55], [23, 0.38], [27, 0.55],
              [29, 0.46], [32, 0.66], [34, 0.565], [40, 0.80], [42, 0.76]]
_RECT_VOL = [[6, 1.3], [13, 0.9], [20, 0.7], [27, 0.6], [30, 1.9], [31, 2.2]]
_RECT_MARKS = [dict(kind="zone", y0=0.38, y1=0.55, x0=5.5, x1=28.5, color="level", phase=1),
               dict(kind="hline", y=0.55, x0=5.5, label=["RESISTANCE", "SUPPORT"], phase=1),
               dict(kind="hline", y=0.38, x0=5.5, label=["SUPPORT", "RESISTANCE"], phase=1)]
# B-19: reversal rectangle (bull = a rectangle BOTTOM after a downtrend; dir="bear" gives a rectangle top).
# Bottoms 6/13/20 at 0.42, tops 9/16/23 at 0.58, a higher low at 26, close above at ~27-28, retest 31
_RREV_PATH = [[0, 0.88], [6, 0.42], [9, 0.58], [13, 0.42], [16, 0.58], [20, 0.42], [23, 0.58], [26, 0.47],
              [29, 0.70], [31, 0.595], [37, 0.80], [39, 0.76]]
_RREV_MARKS = [dict(kind="zone", y0=0.42, y1=0.58, x0=5.5, x1=27.5, color="level", phase=1),
               dict(kind="hline", y=0.58, x0=5.5, label=["RESISTANCE", "SUPPORT"], phase=1),
               dict(kind="hline", y=0.42, x0=5.5, label=["SUPPORT", "RESISTANCE"], phase=1)]

# B-20: cup and handle (dir="bear" gives the inverse). Rounded cup from the left rim (x=4, 0.75) down to 0.45
# (x=14) and back to the right rim (x=24, 0.745); handle dips to 0.65 (x=28); close above the rim (0.75) at
# about 30, retest 33, depth 0.30 -> rough target about 1.05 (reached at 39)
_CUP = [[4, 0.75], [6, 0.642], [8, 0.558], [10, 0.498], [12, 0.462], [14, 0.45], [16, 0.462], [18, 0.498],
        [20, 0.558], [22, 0.642], [24, 0.745]]
_CUP_PATH = [[0, 0.48]] + _CUP + [[26, 0.665], [27, 0.695], [28, 0.65], [31, 0.83], [33, 0.765], [39, 1.06],
                                  [41, 1.01]]
_CUP_VOL = [[2, 1.4], [4, 1.3], [10, 0.6], [12, 0.5], [14, 0.4], [16, 0.5], [20, 1.0], [22, 1.1], [26, 0.5],
            [28, 0.45], [29, 1.6], [30, 2.2], [31, 1.8]]
_CUP_MARKS = [dict(kind="hline", y=0.75, x0=3, label="RIM", phase=1),
              dict(kind="text", x=14, y=0.37, text="CUP", color="level", phase=1),
              dict(kind="text", x=26.5, y=0.56, text="HANDLE", color="level", phase=1)]

# B-21: rounding bottom (dir="bear" gives the rounding top). A slow saucer from 0.68 (x=3) down to 0.36 (x=16)
# and back to 0.68 (x=29); resistance at 0.68, close above at about 30, retest 33, depth 0.32 -> measured
# target 1.00, which this example stops short of (0.93 at 39)
_SAUCER = [[5, 0.5891], [7, 0.5134], [9, 0.4528], [11, 0.4073], [13, 0.377], [16, 0.36], [19, 0.377],
           [21, 0.4073], [23, 0.4528], [25, 0.5134], [27, 0.5891]]
_RB_PATH = [[0, 0.86], [3, 0.68]] + _SAUCER + [[29, 0.68], [31, 0.77], [33, 0.70], [39, 0.93], [41, 0.89]]
_RB_VOL = [[0, 1.5], [2, 1.4], [4, 1.2], [8, 0.7], [12, 0.45], [16, 0.35], [20, 0.5], [24, 0.8], [27, 1.1],
           [30, 2.0], [31, 1.8]]
_RB_MARKS = [dict(kind="hline", y=0.68, x0=2.5, label=["RESISTANCE", "SUPPORT"], phase=1),
             dict(kind="text", x=16, y=0.29, text=["ROUNDED BASE", "ROUNDED TOP"], color="level", phase=1)]

LESSONS = {
    # ------------------------------------------------------------------ B-16  (topics 183, 184, 185)
    "b16_triangles_ascending_descending_symmetrical": dict(
        code="B-16", track="B", topics=[183, 184, 185], playlist=PRICE_ACTION,
        title="Triangles: Ascending, Descending, Symmetrical",
        titles=["Triangle Chart Patterns Explained: Ascending, Descending and Symmetrical",
                "How to Trade Triangle Patterns for Beginners (Full Price Action Lesson)",
                "Ascending vs Descending vs Symmetrical Triangles: Breakout, Retest and Failures"],
        thumb=("TRIANGLE", "PATTERNS", "EXPLAINED"), thumb_tag="FULL LESSON",
        thumb_setup="breakout_retest", panel_tag="PRICE ACTION\nlesson 16",
        level="Price Action Masterclass - lesson 16", seo_setup="breakout_retest",
        extra_tags=["triangle pattern", "ascending triangle", "descending triangle", "symmetrical triangle",
                    "triangle breakout", "chart patterns for beginners", "continuation patterns",
                    "breakout and retest", "price action for beginners"],
        hashtags=["#trianglepattern", "#chartpatterns", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 16 of the Price Action Masterclass. Learn the three triangle patterns step by step: the "
                 "ascending triangle, the descending triangle and the symmetrical triangle. See how to draw the "
                 "two converging lines, how traders enter on the breakout or the retest, where the stop goes, and "
                 "how the measured move works as a rough guide. Includes a worked example with example numbers, "
                 "an honest failed breakout, a checklist and a quiz."),
        objectives=["What a triangle is, and the three main types",
                    "How to draw the two lines correctly",
                    "Ascending, descending and symmetrical, step by step",
                    "Entry on the break or the retest, and the stop",
                    "The measured move and a worked example with numbers",
                    "A failed triangle, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="PRICE GETS SQUEEZED", noise=0.02,
                 path=_SYM_PATH, marks=_SYM_MARKS,
                 segs=[
                     dict(upto=24, phase=0,
                          say="Watch the swings on this chart. Each high is a little lower than the last one, and "
                              "each low is a little higher. Price is being squeezed into a smaller and smaller "
                              "space."),
                     dict(upto=27, phase=1,
                          say="Draw a line over the highs and another under the lows, and you get a shape traders "
                              "call a triangle."),
                     dict(upto=41, phase=1,
                          say="Sooner or later, price has to break out of that squeeze. In this lesson you'll learn "
                              "the three kinds of triangle, how traders trade the breakout, and what it looks like "
                              "when a triangle fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a triangle actually is, and how to draw its two lines.",
                     show="What a triangle is, and how to draw it"),
                dict(say="Second, the three types: ascending, descending and symmetrical.",
                     show="Ascending, descending, symmetrical"),
                dict(say="Then how traders enter, on the breakout or on the retest, and where the stop goes.",
                     show="Entry on the break or the retest"),
                dict(say="We'll look at the measured move, and a worked example with example numbers.",
                     show="The measured move, with example numbers"),
                dict(say="And finally, a triangle that fails, common mistakes, a checklist, and a quiz.",
                     show="A failed triangle, a checklist, and a quiz"),
            ]),
            dict(id="what", chapter="What is a triangle?", kind="cards", heading="What is a triangle?", segs=[
                dict(say="Let's start with the definition.", show=None),
                dict(say="A triangle is a pattern where price swings between two lines that move closer together. "
                         "The swings get smaller as the pattern goes on.",
                     show="TRIANGLE: two lines that move closer together"),
                dict(say="It's a kind of consolidation, a pause where buyers and sellers are both waiting. You met "
                         "that idea in the consolidation lesson. A triangle is a pause with a shape.",
                     show="A pause where the swings get smaller"),
                dict(say="Each triangle needs at least two touches on the top line and two on the bottom line. "
                         "Fewer than that, and you're guessing at the shape.",
                     show="At least 2 touches on each line"),
                dict(say="The point where the two lines would meet is called the apex. Many breakouts happen "
                         "before price gets there.", show="APEX: where the two lines would meet"),
                dict(say="A triangle doesn't tell you the future. It tells you that price is coiling, and it "
                         "gives you clear lines to plan around when the breakout comes.",
                     show="It shows a squeeze, not the future"),
            ]),
            dict(id="draw", chapter="How to draw a triangle", kind="flow", heading="How to draw a triangle",
                 nodes=[("Find swings", "Clear highs and lows"), ("Top line", "Through 2+ highs"),
                        ("Bottom line", "Through 2+ lows"), ("Name it", "Flat or sloped?"),
                        ("Extend", "Toward the apex")],
                 segs=[
                     dict(upto=0, say="Here's how to draw one, step by step. First, find the clear swing highs and "
                                      "swing lows. If the swings are messy and hard to see, skip the chart."),
                     dict(upto=1, say="Second, draw the top line through at least two swing highs."),
                     dict(upto=2, say="Third, draw the bottom line through at least two swing lows. Use wicks or "
                                      "bodies, but use the same choice for both lines."),
                     dict(upto=3, say="Fourth, look at the slope of each line. That tells you which kind of triangle "
                                      "you're looking at, as you'll see in a moment."),
                     dict(upto=4, say="Fifth, extend both lines to the right, toward the apex. That shows you where "
                                      "a breakout would have to happen."),
                     dict(upto=4, note="Draw the lines before the breakout, not after.",
                          say="And just like with trendlines, draw them before the breakout. Lines drawn after the "
                              "fact always look perfect, and teach you nothing."),
                 ]),
            dict(id="ascending", chapter="The ascending triangle", kind="pattern", noise=0.02, volume=True,
                 path=_ASC_PATH, vol=_ASC_VOL,
                 panel=["Uptrend", "Flat top", "Rising lows", "Close above", "Retest"],
                 marks=[dict(kind="hline", y=0.70, x0=5, label="FLAT TOP", phase=2),
                        dict(kind="seg", x0=8, y0=0.4312, x1=30, y1=0.6382, label="RISING LOWS", phase=3),
                        dict(kind="arrow", at=30, where="high", text="CLOSE ABOVE", dx=-7, dy=0.12, color="up",
                             phase=4),
                        dict(kind="arrow", at=33, where="low", text="RETEST", dx=6, dy=0.22, color="accent",
                             phase=5)],
                 segs=[
                     dict(upto=6, phase=1,
                          say="Let's build the first type. This is an illustrative example, not a real market. "
                              "Price is rising, and then it reaches a high."),
                     dict(upto=25, phase=2,
                          say="Price comes back to that same high again and again. Sellers are defending one flat "
                              "level. That's the flat top of an ascending triangle."),
                     dict(upto=28, phase=3,
                          say="But each pullback stops higher than the last. Buyers are stepping in sooner every "
                              "time, so the lows rise toward the flat top. Notice the volume getting quieter too."),
                     dict(upto=31, phase=4,
                          say="Finally a candle closes above the flat top, on a jump in volume. That's the breakout. "
                              "An ascending triangle often forms in an uptrend, and many traders see it as a sign "
                              "the trend may continue."),
                     dict(upto=42, phase=5,
                          say="Here, price comes back to retest the old flat top from above, holds it, and moves "
                              "on. Old resistance has become support, just like the flip you learned earlier."),
                 ]),
            dict(id="descending", chapter="The descending triangle", kind="pattern", dir="bear", noise=0.02,
                 volume=True, path=_ASC_PATH, vol=_ASC_VOL, marks=_ASC_MARKS + [
                     dict(kind="arrow", at=30, where="high", text="CLOSE BELOW", dx=-7, dy=0.12, color="down",
                          phase=2)],
                 segs=[
                     dict(upto=28, phase=1, label="FLAT BOTTOM",
                          say="The descending triangle is the mirror image. Price keeps falling to the same flat "
                              "low, so buyers are defending one level. But each bounce is weaker, so the highs keep "
                              "falling."),
                     dict(upto=28, phase=1, label="FALLING HIGHS",
                          say="Sellers are getting more aggressive with every swing, pushing down on a floor that "
                              "has held so far."),
                     dict(upto=31, phase=2, label="CLOSE BELOW",
                          say="When a candle closes below the flat bottom, the descending triangle has broken down. "
                              "It often forms in a downtrend, and many traders read it as a sign the fall may "
                              "continue."),
                     dict(upto=42, phase=2, label="RETEST AND FALL",
                          say="Here, the old floor is retested from below and acts as resistance. Everything you "
                              "learn about the ascending triangle works here too. Just flip it upside down."),
                 ]),
            dict(id="symmetrical", chapter="The symmetrical triangle", kind="pattern", noise=0.02, path=_SYM_PATH,
                 marks=_SYM_MARKS + [
                     dict(kind="arrow", at=29, where="high", text="CLOSE ABOVE", dx=-3, dy=0.2, color="up",
                          phase=2),
                     dict(kind="arrow", at=32, where="low", text="RETEST", dx=4, dy=0.16, color="accent", phase=3)],
                 segs=[
                     dict(upto=27, phase=1, label="BOTH LINES SLOPE",
                          say="The third type is the symmetrical triangle. Here neither line is flat. The highs "
                              "fall and the lows rise, so both lines slope toward each other."),
                     dict(upto=27, phase=1, label="NO CLEAR SIDE",
                          say="This one is more neutral. Buyers and sellers are both giving ground. Many traders "
                              "treat the trend before it as a mild hint, but they wait for the breakout to show the "
                              "direction."),
                     dict(upto=30, phase=2, label="CLOSE ABOVE",
                          say="Here, a candle closes above the upper line. Because the top line slopes down, the "
                              "breakout level gets lower over time. Always read the line where price is now."),
                     dict(upto=41, phase=3, label="RETEST AND RALLY",
                          say="Price retests the broken line and moves higher. In another example, the same shape "
                              "could just as easily break down. That's why the break, not the shape, sets the "
                              "direction."),
                 ]),
            dict(id="compare", chapter="The three types", kind="compare", heading="The three types",
                 cols=["", "Ascending", "Descending", "Symmetrical"],
                 rows=[["Top line", "Flat", "Falls", "Falls"],
                       ["Bottom line", "Rises", "Flat", "Rises"],
                       ["Who is pushing?", "Buyers", "Sellers", "Neither, yet"],
                       ["Usual tendency", "Break up, often", "Break down, often", "Either way"],
                       ["Wrong if", "Back inside, below lows", "Back inside, above highs", "Back inside"]],
                 segs=[
                     dict(rows=0, say="Let's line the three types up side by side."),
                     dict(rows=1, say="The top line is flat in an ascending triangle, and slopes down in the other "
                                      "two."),
                     dict(rows=2, say="The bottom line rises in the ascending and symmetrical triangles, and is flat "
                                      "in the descending one."),
                     dict(rows=3, say="That tells you who is pushing. Rising lows mean buyers are pressing. Falling "
                                      "highs mean sellers are pressing. In a symmetrical triangle, neither side has "
                                      "shown its hand yet."),
                     dict(rows=4, say="So ascending triangles break up more often than down, and descending ones "
                                      "break down more often. But that's only a tendency. Any triangle can break "
                                      "the other way."),
                     dict(rows=5, say="And each idea is wrong if price breaks out and then falls back inside, "
                                      "especially if it then breaks the opposite line."),
                 ]),
            dict(id="entries", chapter="Break or retest?", kind="compare", heading="Break or retest?",
                 cols=["", "Enter on the break", "Wait for the retest"],
                 rows=[["When", "A candle closes outside the line", "Price returns to the broken line"],
                       ["Good side", "You don't miss fast moves", "A tighter stop, a clearer signal"],
                       ["Bad side", "More false breakouts", "Many moves never come back"],
                       ["Stop", "Back inside the triangle", "Beyond the retest low or high"]],
                 segs=[
                     dict(rows=0, say="Now, how do traders actually get in? There are two common ways."),
                     dict(rows=1, say="You can enter on the break, when a candle closes outside the line. Or you can "
                                      "wait for price to come back and retest the broken line."),
                     dict(rows=2, say="Entering on the break means you won't miss the fast moves. Waiting for the "
                                      "retest usually gives a tighter stop and a clearer signal that the level holds."),
                     dict(rows=3, say="The downside of the break is that triangles produce plenty of false "
                                      "breakouts. The downside of the retest is that many strong moves never come "
                                      "back."),
                     dict(rows=4, say="Either way, the stop goes where the idea is wrong: back inside the triangle, "
                                      "below the last swing low for a long, or beyond the retest. We covered this "
                                      "in detail in the breakout and retest lessons."),
                 ]),
            dict(id="measure", chapter="The measured move", kind="pattern", noise=0.02, path=_ASC_PATH,
                 marks=_ASC_MARKS + [
                     dict(kind="measure", x=11.5, y0=0.70, y1=0.45, label="HEIGHT", color="muted", phase=2),
                     dict(kind="measure", x=37, y0=0.70, y1=0.95, label="SAME HEIGHT", phase=3),
                     dict(kind="hline", y=0.95, x0=29, label="ROUGH TARGET", color="target", dashed=True,
                          phase=3)],
                 segs=[
                     dict(upto=28, phase=2, label="MEASURE THE HEIGHT",
                          say="For a first target, many traders use the measured move. Measure the height of the "
                              "triangle at its widest part, near the start, from the top line to the bottom line."),
                     dict(upto=31, phase=3, label="PROJECT IT",
                          say="Then project that same distance from the breakout point. Up for an upside breakout, "
                              "down for a downside one."),
                     dict(upto=42, phase=3, label="A ROUGH GUIDE",
                          say="In this illustrative example, price got there. But it's a rough guide, not a "
                              "promise. Price often stops short, and sometimes goes further."),
                     dict(upto=42, phase=3, label="A ROUGH GUIDE",
                          say="It's most useful before the trade. If the rough target is not much further away "
                              "than your stop, the trade may not be worth taking."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.02,
                 path=[[0, 0.25], [6, 0.70], [10, 0.45], [15, 0.70], [19, 0.535], [24, 0.70], [27, 0.606],
                       [30, 0.78], [33, 0.705], [39, 0.95], [41, 0.90]],
                 panel=["Top 80, low 72", "Last low 77", "Buy 80, stop 76", "Target 88", "Result"],
                 marks=[dict(kind="hline", y=0.70, x0=5, label="RESISTANCE 80", phase=1),
                        dict(kind="point", at=10, where="low", label="72", phase=1),
                        dict(kind="point", at=27, where="low", label="77", phase=2),
                        dict(kind="hline", y=0.575, x0=28, x1=40, label="STOP 76", color="stop", phase=3),
                        dict(kind="measure", x=12.5, y0=0.70, y1=0.45, label="8", color="muted", phase=4),
                        dict(kind="hline", y=0.95, x0=28, label="TARGET 88", color="target", phase=4)],
                 segs=[
                     dict(upto=28, phase=1, step=0,
                          say="Let's put example numbers on an ascending triangle. These are made-up teaching "
                              "numbers, not a real trade. The flat top is at 80, and the first low, at the widest "
                              "part, is 72."),
                     dict(upto=28, phase=2, step=1,
                          say="The lows rise from there, and the last low before the breakout is at 77."),
                     dict(upto=34, phase=3, step=2,
                          say="Price closes above 80, then pulls back to about 80 and holds. A trader buys at 80, "
                              "with the stop at 76, just below that last low. The risk is 80 minus 76, which is 4 "
                              "per share."),
                     dict(upto=34, phase=3, step=2,
                          say="Risking 200 dollars on the trade, the size is 200 divided by 4, which is 50 shares."),
                     dict(upto=34, phase=4, step=3,
                          say="The height is 80 minus 72, which is 8. Added to the breakout at 80, that gives a "
                              "rough target of 88. A reward of 8 for a risk of 4 is 2 R."),
                     dict(upto=42, phase=4, step=4,
                          say="In this example, price reached 88, for a gain of 8 times 50, or 400 dollars. If it "
                              "had fallen back to 76 instead, the loss would have been the planned 200 dollars."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.02,
                 path=[[0, 0.20], [6, 0.70], [10, 0.45], [15, 0.70], [19, 0.535], [24, 0.70], [27, 0.61],
                       [29, 0.76], [32, 0.56], [37, 0.32], [39, 0.37]],
                 marks=_ASC_MARKS + [
                     dict(kind="arrow", at=29, where="high", text="BREAKS ABOVE", dx=-8, dy=0.1, color="up",
                          phase=2),
                     dict(kind="arrow", at=33, where="low", text="BREAKS THE RISING LINE", dx=-9, dy=0.2,
                          color="stop", phase=3)],
                 segs=[
                     dict(upto=28, phase=1, label="LOOKS CLEAN",
                          say="Now an honest failure. Illustrative again. Here's an ascending triangle that looks "
                              "just as clean as the first one: a flat top and rising lows."),
                     dict(upto=30, phase=2, label="BREAKOUT?",
                          say="Price pokes above the flat top, and some traders buy the first candle out."),
                     dict(upto=34, phase=3, label="FAILED",
                          say="But there's no follow-through. Price falls back inside the triangle, and then breaks "
                              "below the rising lows. The breakout has failed."),
                     dict(upto=40, phase=3, label="FAILED",
                          say="Failed triangles can move fast, because the traders who bought the breakout all "
                              "want out at once. A stop below the last low keeps that a small, planned loss."),
                     dict(upto=40, phase=3, label="FAILED",
                          say="This is also why some traders wait for the retest. Here there was no retest that "
                              "held, so a patient trader simply never got in."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the triangle mistakes beginners make most often.", show=None),
                dict(say="One: drawing a triangle from just one touch on each line. Two touches on each line is "
                         "the minimum.", show="1. Too few touches on the lines"),
                dict(say="Two: trading inside the triangle. As the swings shrink, there's less and less room for a "
                         "trade to work.", show="2. Trading inside the squeeze"),
                dict(say="Three: chasing the first wick through the line. Wait for a candle to close outside.",
                     show="3. Chasing a wick, not a close"),
                dict(say="Four: assuming an ascending triangle must break up. It's a tendency, not a rule.",
                     show="4. Treating the tendency as a rule"),
                dict(say="Five: redrawing the lines after a false break, so the triangle seems to still be there.",
                     show="5. Redrawing the lines after a break"),
                dict(say="And six: forgetting the bigger picture. A triangle right under a big daily resistance "
                         "level has a harder job.", show="6. Ignoring the higher timeframe"),
            ]),
            dict(id="checklist", chapter="A triangle checklist", kind="flow", heading="A triangle checklist",
                 nodes=[("Two lines?", "2+ touches each"), ("Which type?", "Flat or sloped"),
                        ("Close outside?", "Not just a wick"), ("Entry?", "Break or retest"),
                        ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, can you draw two clear lines, each with at "
                                      "least two touches?"),
                     dict(upto=1, say="Second, which type is it? A flat top, a flat bottom, or both lines sloping?"),
                     dict(upto=2, say="Third, has a candle actually closed outside the line, not just poked a wick "
                                      "through it?"),
                     dict(upto=3, say="Fourth, have you decided in advance whether you enter on the break or wait "
                                      "for the retest?"),
                     dict(upto=4, say="And fifth, do you have the full plan: a stop where the idea is wrong, a "
                                      "position size, and a rough target that's worth the risk?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, there's no trade yet. Waiting is a decision too."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A flat top and rising lows. Which triangle is this?",
                          options=["Ascending", "Descending", "Symmetrical"], answer=0,
                          pattern=dict(path=_ASC_PATH, noise=0.02, upto=28, phase=1, reveal_upto=31, reveal_phase=2,
                                       marks=_ASC_MARKS + [
                                           dict(kind="arrow", at=30, where="high", text="CLOSE ABOVE", dx=-7,
                                                dy=0.12, color="up", phase=2)])),
                     dict(text="Which triangle is this?",
                          options=["Ascending", "Descending", "Symmetrical"], answer=1,
                          pattern=dict(path=_ASC_PATH, dir="bear", noise=0.02, upto=28, phase=1, reveal_upto=28,
                                       reveal_phase=1,
                                       marks=[dict(kind="hline", y=0.70, x0=5, label="FLAT BOTTOM", phase=1),
                                              dict(kind="seg", x0=8, y0=0.4312, x1=30, y1=0.6382,
                                                   label="FALLING HIGHS", phase=1)])),
                     dict(text="Flat top 80, widest low 72. The rough measured target is\u2026",
                          options=["88", "80", "72"], answer=0, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. This pattern has a flat top and rising lows. Which triangle is "
                             "it? A, ascending. B, descending. Or C, symmetrical.",
                          "The answer is A, an ascending triangle.",
                          "A flat top with rising lows is an ascending triangle. Buyers are stepping in higher each "
                          "time, and here price closed above the flat top.") +
                       _q(1, "Question two. Which triangle is this? A, ascending. B, descending. Or C, symmetrical.",
                          "The answer is B, a descending triangle.",
                          "A flat bottom with falling highs is a descending triangle. Sellers are pressing on a "
                          "floor that has held so far.") +
                       _q(2, "Question three. These are example numbers. An ascending triangle has a flat top at 80, "
                             "and its widest low is 72. Price breaks out at 80. What is the rough measured target? "
                             "A, 88. B, 80. Or C, 72.",
                          "The answer is A, 88.",
                          "The height is 80 minus 72, which is 8. Added to the breakout at 80, that's 88. Remember, "
                          "it's a rough guide, not a promise.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A triangle is a squeeze between two lines that move closer together, with at least two "
                         "touches on each line.", show="A squeeze between two converging lines"),
                dict(say="Ascending: a flat top and rising lows. Descending: a flat bottom and falling highs. "
                         "Symmetrical: both lines sloping in.", show="Flat top, flat bottom, or both sloping"),
                dict(say="Ascending triangles tend to break up and descending ones down, but only as a tendency. "
                         "The close outside the line decides.", show="The close outside the line decides"),
                dict(say="Traders enter on the break or the retest, with the stop back inside the triangle.",
                     show="Break or retest. Stop back inside."),
                dict(say="The measured move is a rough guide, and a fall back inside is a warning that the breakout "
                         "is failing.", show="Rough target. Back inside = warning."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn flags and pennants, short pauses after a "
                         "strong move.", show="Next: Flags and Pennants"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding one triangle of each "
                         "type on past charts.", show="Practice: one triangle of each type"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-17  (topics 186, 187, 188, 189)
    "b17_flags_pennants": dict(
        code="B-17", track="B", topics=[186, 187, 188, 189], playlist=PRICE_ACTION,
        title="Flags and Pennants",
        titles=["Bull Flag, Bear Flag and Pennant Patterns Explained for Beginners",
                "How to Trade Flags and Pennants (Full Price Action Lesson)",
                "Flags vs Pennants: Flagpole, Breakout, Stop and Honest Failed Examples"],
        thumb=("FLAGS &", "PENNANTS", "EXPLAINED"), thumb_tag="FULL LESSON",
        thumb_setup="flag", panel_tag="PRICE ACTION\nlesson 17",
        level="Price Action Masterclass - lesson 17", seo_setup="flag",
        extra_tags=["bull flag", "bear flag", "bull pennant", "bear pennant", "flag pattern", "pennant pattern",
                    "continuation patterns", "chart patterns for beginners", "price action for beginners"],
        hashtags=["#bullflag", "#chartpatterns", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 17 of the Price Action Masterclass. Learn the four classic pause patterns: the bull flag, "
                 "the bear flag, the bull pennant and the bear pennant. See the flagpole, the difference between a "
                 "flag and a pennant, what makes a pattern cleaner, how traders enter on the breakout, where the "
                 "stop goes, and the measured move as a rough guide. Includes a worked example with example "
                 "numbers, an honest failed flag, a checklist and a quiz."),
        objectives=["What a flagpole, a flag and a pennant are",
                    "Bull and bear flags, step by step",
                    "Bull and bear pennants, and how they differ from flags",
                    "How traders enter, and where the stop goes",
                    "The measured move and a worked example with numbers",
                    "A failed flag, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A PAUSE AFTER A SPRINT", noise=0.015,
                 path=_FLAG_PATH, marks=_FLAG_MARKS,
                 segs=[
                     dict(upto=10, phase=0,
                          say="Price shoots up in a few strong candles. Then, instead of reversing, it just drifts "
                              "a little lower, quietly, like a runner catching their breath."),
                     dict(upto=20, phase=1,
                          say="That small, calm drift after a sharp move is what traders call a flag. Its cousin, "
                              "with lines that squeeze together, is called a pennant."),
                     dict(upto=34, phase=1,
                          say="In this lesson you'll learn bull and bear flags, bull and bear pennants, how traders "
                              "enter them, where the stop goes, and what it looks like when a flag fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the three parts: the flagpole, the flag, and the breakout.",
                     show="The flagpole, the flag, the breakout"),
                dict(say="Second, bull flags and bear flags, step by step.", show="Bull flags and bear flags"),
                dict(say="Third, bull and bear pennants, and how a pennant differs from a flag.",
                     show="Bull and bear pennants"),
                dict(say="Then the entry, the stop, the measured move, and a worked example with example numbers.",
                     show="Entry, stop, target, with example numbers"),
                dict(say="And finally, a flag that fails, common mistakes, a checklist, and a quiz.",
                     show="A failed flag, a checklist, and a quiz"),
            ]),
            dict(id="what", chapter="What is a flag?", kind="cards", heading="What is a flag?", segs=[
                dict(say="Let's start with the parts.", show=None),
                dict(say="Every flag starts with a flagpole: a sharp, fast move in one direction, usually a few "
                         "big candles in a row.", show="FLAGPOLE: a sharp, fast move"),
                dict(say="Then comes the flag itself: a short, calm pause that drifts slightly against the move, "
                         "between two roughly parallel lines.", show="FLAG: a calm drift between parallel lines"),
                dict(say="It's a continuation pattern. The idea is that the move paused to rest, and may continue "
                         "in the same direction when the pause ends.", show="A CONTINUATION pattern: pause, then go"),
                dict(say="The story is simple. Early traders take some profit, so price drifts back. But new "
                         "sellers aren't strong enough to push it far.", show="Profit taking, but no real selling"),
                dict(say="And just like every pattern in this series, it's only a flag once price breaks out of it. "
                         "Before that, it's just a pullback.", show="No breakout yet = just a pullback"),
                dict(say="Flags and pennants show up on every timeframe, from one minute charts to weekly charts. "
                         "The shape is the same. Only the size and the time it takes change.",
                     show="Any timeframe: same shape, different size"),
            ]),
            dict(id="bull", chapter="The bull flag", kind="pattern", noise=0.015, volume=True, path=_FLAG_PATH,
                 vol=_FLAG_VOL, panel=["Flagpole", "Flag", "Quiet volume", "Close above", "Follow-through"],
                 marks=[dict(kind="arrow", at=6, where="low", text="FLAGPOLE", dx=5, dy=0.12, color="accent",
                             phase=1)] +
                       [dict(m, phase=2) for m in _FLAG_MARKS] +
                       [dict(kind="text", x=14, y=0.71, text="FLAG", color="level", phase=2),
                        dict(kind="arrow", at=21, where="low", text="CLOSE ABOVE", dx=5, dy=0.15, color="up",
                             phase=4)],
                 segs=[
                     dict(upto=10, phase=1,
                          say="Let's build a bull flag. This is an illustrative example, not a real market. First, "
                              "the flagpole: a strong rally, candle after candle, on heavy volume."),
                     dict(upto=20, phase=2,
                          say="Then the flag. Price drifts gently lower between two parallel lines, sloping against "
                              "the rally. The pullback is small compared with the pole."),
                     dict(upto=20, phase=3,
                          say="Look at the volume during the flag. It's much quieter. That's what many traders like "
                              "to see: the pullback is just a rest, not heavy selling."),
                     dict(upto=22, phase=4,
                          say="Then a candle closes above the upper line of the flag, and volume picks up again. "
                              "That's the breakout."),
                     dict(upto=34, phase=5,
                          say="In this example, the rally continued. A bull flag is a pause inside an uptrend, and "
                              "many traders read the breakout as the trend getting going again."),
                 ]),
            dict(id="bear", chapter="The bear flag", kind="pattern", dir="bear", noise=0.015, volume=True,
                 path=_FLAG_PATH, vol=_FLAG_VOL,
                 marks=[dict(kind="arrow", at=6, where="low", text="FLAGPOLE", dx=5, dy=0.12, color="accent",
                             phase=1)] + _FLAG_MARKS +
                       [dict(kind="arrow", at=21, where="low", text="CLOSE BELOW", dx=5, dy=0.15, color="down",
                             phase=2)],
                 segs=[
                     dict(upto=20, phase=1, label="POLE AND FLAG",
                          say="The bear flag is the mirror image. A sharp drop forms the pole. Then price drifts "
                              "slightly higher, between two parallel lines, on quiet volume."),
                     dict(upto=20, phase=1, label="A WEAK BOUNCE",
                          say="That small bounce is buyers catching their breath, or sellers taking a little profit. "
                              "It doesn't get far."),
                     dict(upto=22, phase=2, label="CLOSE BELOW",
                          say="When a candle closes below the lower line, the bear flag has broken down, and the fall "
                              "may continue."),
                     dict(upto=34, phase=2, label="FOLLOW-THROUGH",
                          say="Everything you learn about the bull flag works here too, just upside down. A bear "
                              "flag is a pause inside a downtrend."),
                 ]),
            dict(id="pennant", chapter="The bull pennant", kind="pattern", noise=0.015, path=_PEN_PATH,
                 marks=[dict(m, phase=2) for m in _PEN_MARKS] +
                       [dict(kind="arrow", at=21, where="low", text="CLOSE ABOVE", dx=5, dy=0.15, color="up",
                             phase=3)],
                 segs=[
                     dict(upto=10, phase=1, label="A FLAGPOLE",
                          say="Now the pennant. It starts the same way, with a sharp flagpole."),
                     dict(upto=20, phase=2, label="LINES SQUEEZE IN",
                          say="But the pause looks different. The highs get a little lower, and the lows get a "
                              "little higher, so the two lines come together, like a tiny symmetrical triangle."),
                     dict(upto=22, phase=3, label="CLOSE ABOVE",
                          say="Then a candle closes above the upper line, in the direction of the pole. That's a bull "
                              "pennant breakout."),
                     dict(upto=34, phase=3, label="FOLLOW-THROUGH",
                          say="So a pennant is a small triangle that comes right after a flagpole. Without the pole, "
                              "it's just a triangle, like the ones in the last lesson."),
                     dict(upto=34, phase=3, label="FOLLOW-THROUGH",
                          say="Pennants are usually small and short. If the squeeze lasts much longer than the pole "
                              "took to form, many traders stop calling it a pennant and treat it as an ordinary "
                              "triangle."),
                 ]),
            dict(id="bearpennant", chapter="The bear pennant", kind="pattern", dir="bear", noise=0.015,
                 path=_PEN_PATH,
                 marks=_PEN_MARKS + [dict(kind="arrow", at=21, where="low", text="CLOSE BELOW", dx=5, dy=0.15,
                                          color="down", phase=2)],
                 segs=[
                     dict(upto=20, phase=1, label="POLE, THEN SQUEEZE",
                          say="The bear pennant is the same idea after a sharp drop. The pole points down, and then "
                              "price squeezes between two lines that come together."),
                     dict(upto=22, phase=2, label="CLOSE BELOW",
                          say="A candle closes below the lower line, and the fall may continue."),
                     dict(upto=34, phase=2, label="FOLLOW-THROUGH",
                          say="In this illustrative example it did. But as always, a pattern only shows what might "
                              "happen. The breakout candle and your plan matter more than the name."),
                 ]),
            dict(id="compare", chapter="Flag vs pennant", kind="compare", heading="Flag vs pennant",
                 cols=["", "Flag", "Pennant"],
                 rows=[["Starts with", "A sharp flagpole", "A sharp flagpole"],
                       ["Shape of the pause", "Two parallel lines", "Two lines that come together"],
                       ["Slope", "Drifts against the pole", "Mostly sideways, narrowing"],
                       ["Breakout", "Usually with the pole", "Usually with the pole"],
                       ["Wrong if", "Price breaks the other side", "Price breaks the other side"]],
                 segs=[
                     dict(rows=0, say="Let's compare the two shapes."),
                     dict(rows=1, say="Both start with a sharp flagpole. No pole, no flag, and no pennant."),
                     dict(rows=2, say="The difference is the pause. A flag sits between two parallel lines. A "
                                      "pennant sits between two lines that come together."),
                     dict(rows=3, say="A flag usually drifts against the pole, down in a bull flag and up in a bear "
                                      "flag. A pennant mostly moves sideways while it narrows."),
                     dict(rows=4, say="Both are continuation patterns, so the breakout is more often in the direction "
                                      "of the pole. That's a tendency, not a promise."),
                     dict(rows=5, say="And both are wrong if price breaks out the other side, against the pole. In "
                                      "practice, many traders trade them in the same way."),
                 ]),
            dict(id="quality", chapter="What makes it cleaner", kind="cards", heading="What makes it cleaner", segs=[
                dict(say="Not every pause after a big move is a good flag. Here are the clues traders look for.",
                     show=None),
                dict(say="A real flagpole. A sharp, fast move that stands out clearly from the candles before it.",
                     show="\u2713  A clear, sharp flagpole"),
                dict(say="A shallow pause. Many traders get wary if the flag gives back more than about half of "
                         "the pole. That's a rule of thumb, not a law.", show="\u2713  A shallow pullback"),
                dict(say="A short pause. Flags are brief compared with the pole. One that drags on for a long time "
                         "is more likely a range, or a reversal.", show="\u2713  Short compared with the pole"),
                dict(say="Quiet volume in the flag, and heavier volume on the breakout, if your chart shows volume.",
                     show="\u2713  Quiet flag, louder breakout"),
                dict(say="And the direction of the bigger trend. A bull flag inside a strong daily uptrend has more "
                         "going for it than one fighting it.", show="\u2713  With the bigger trend"),
            ]),
            dict(id="entry", chapter="Entry, stop and target", kind="chart", setup="flag", dir="bull",
                 panel=["Flagpole", "Flag", "Breakout", "Entry", "Stop + 2R target"], segs=[
                     dict(phase=1, say="Now let's see how traders enter. This is another illustrative chart. First, "
                                       "the flagpole."),
                     dict(phase=2, say="Then the flag: a tight, calm channel drifting against the pole."),
                     dict(phase=3, say="A strong candle breaks out of the flag. Unlike with many other breakouts, "
                                       "flag traders often enter on this break, because strong flags often don't "
                                       "come back for a retest."),
                     dict(phase=4, say="On this channel's version of the setup, the entry is on the breakout "
                                       "candle."),
                     dict(phase=5, say="The stop goes just below the low of the flag. If price falls back below the "
                                       "whole flag, the idea is wrong. The first target is two R."),
                     dict(phase=6, say="In this example, price follows through. A retest entry is possible too, but "
                                       "you'll often miss the strongest flags if you wait for one."),
                 ]),
            dict(id="measure", chapter="The measured move", kind="pattern", noise=0.015, path=_FLAG_PATH,
                 marks=_FLAG_MARKS + [
                     dict(kind="measure", x=1.5, y0=0.26, y1=0.66, label="POLE", color="muted", phase=2),
                     dict(kind="measure", x=29, y0=0.58, y1=0.98, label="SAME LENGTH", phase=3),
                     dict(kind="hline", y=0.98, x0=21, label="ROUGH TARGET", color="target", dashed=True,
                          phase=3)],
                 segs=[
                     dict(upto=20, phase=2, label="MEASURE THE POLE",
                          say="For a rough target, traders measure the flagpole, from where the sharp move started "
                              "to the top of the pole."),
                     dict(upto=22, phase=3, label="PROJECT IT",
                          say="Then they project that same length from the breakout point. That's the measured "
                              "move for a flag or a pennant."),
                     dict(upto=34, phase=3, label="A ROUGH GUIDE",
                          say="In this illustrative example, price got there. Often it won't. Treat it as a rough "
                              "guide, and many traders take some profit earlier, at a fixed multiple of R."),
                     dict(upto=34, phase=3, label="A ROUGH GUIDE",
                          say="Because flagpoles can be long, the measured target can look very tempting. Plan the "
                              "trade around your stop and a realistic first target, not around the most hopeful "
                              "number on the chart."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015,
                 path=[[0, 0.24], [3, 0.26], [9, 0.66], [11, 0.56], [13, 0.6267], [15, 0.5267], [17, 0.5933],
                       [19, 0.4933], [23, 0.72], [25, 0.68], [31, 0.78], [33, 0.74]],
                 panel=["Pole 40 to 52", "Flag low 47", "Buy 49, stop 46", "Target 55", "Result"],
                 marks=[dict(kind="point", at=3, where="low", label="40", phase=1),
                        dict(kind="point", at=9, where="high", label="52", phase=1),
                        dict(kind="seg", x0=8.5, y0=0.6642, x1=22, y1=0.5517, phase=2),
                        dict(kind="point", at=19, where="low", label="47", phase=2),
                        dict(kind="hline", y=0.56, x0=21, x1=33, label="BUY 49", color="entry", phase=3),
                        dict(kind="hline", y=0.46, x0=21, x1=33, label="STOP 46", color="stop", phase=3),
                        dict(kind="hline", y=0.76, x0=21, x1=33, label="TARGET 55", color="target", phase=4)],
                 segs=[
                     dict(upto=10, phase=1, step=0,
                          say="Now example numbers on a bull flag. These are made-up teaching numbers, not a real "
                              "trade. The flagpole runs from 40 up to 52."),
                     dict(upto=20, phase=2, step=1,
                          say="Price drifts down in a calm flag. The lowest point of the flag is 47."),
                     dict(upto=22, phase=3, step=2,
                          say="A candle closes above the upper line, and a trader buys at 49. The stop goes just "
                              "below the flag low, at 46. So the risk is 49 minus 46, which is 3 per share."),
                     dict(upto=22, phase=3, step=2,
                          say="Risking 300 dollars, the size is 300 divided by 3, which is 100 shares."),
                     dict(upto=22, phase=4, step=3,
                          say="This trader takes a two R target: 49 plus twice 3, which is 55. The measured move "
                              "would be the pole of 12 added to 49, or 61, but that's a far more hopeful target."),
                     dict(upto=34, phase=4, step=4,
                          say="In this example, price reached 55, for a gain of 6 times 100, or 600 dollars. If it "
                              "had dropped to 46 instead, the loss would have been the planned 300 dollars."),
                 ]),
            dict(id="failed", chapter="When a flag fails", kind="pattern", noise=0.015,
                 path=[[0, 0.22], [3, 0.26], [9, 0.66], [11, 0.58], [13, 0.6275], [15, 0.5475], [17, 0.595],
                       [19, 0.515], [21, 0.62], [24, 0.45], [29, 0.30], [31, 0.34]],
                 marks=_FLAG_MARKS + [
                     dict(kind="arrow", at=21, where="high", text="BREAKS OUT", dx=4, dy=0.05, color="up", phase=2),
                     dict(kind="hline", y=0.50, x0=18, x1=31, label="STOP", color="stop", phase=2),
                     dict(kind="arrow", at=24, where="low", text="BELOW THE FLAG", dx=-8, dy=0.12, color="stop",
                          phase=3)],
                 segs=[
                     dict(upto=20, phase=1, label="LOOKS LIKE A FLAG",
                          say="Now an honest failure. Illustrative again. A sharp pole, then a calm drift. It looks "
                              "just like a textbook bull flag."),
                     dict(upto=22, phase=2, label="BREAKOUT",
                          say="A candle closes above the upper line, and a trader buys, with the stop just below the "
                              "flag low."),
                     dict(upto=25, phase=3, label="FAILED",
                          say="But the buying dries up at once. Price falls back through the flag and below its low. "
                              "The stop is hit."),
                     dict(upto=32, phase=3, label="FAILED",
                          say="Price then gives back most of the pole. A failed flag can be a sign the move is over. "
                              "That's why the stop goes below the flag, so the loss stays small and planned."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the flag and pennant mistakes beginners make most often.", show=None),
                dict(say="One: calling every pullback a flag. Without a sharp pole first, it's just a pullback.",
                     show="1. No real flagpole"),
                dict(say="Two: buying inside the flag, before the breakout, hoping it will work.",
                     show="2. Buying before the breakout"),
                dict(say="Three: trusting deep or long flags. A pause that gives back most of the pole, or drags on, "
                         "is a different story.", show="3. Deep or long, drawn-out flags"),
                dict(say="Four: chasing a breakout that has already run far from the flag. The stop gets wide, "
                         "and the reward shrinks.", show="4. Chasing far from the flag"),
                dict(say="Five: treating the measured move as a promise, and giving back a good profit waiting "
                         "for it.", show="5. The target as a promise"),
                dict(say="And six: trading flags against the bigger trend. A bull flag in a falling market has a "
                         "harder job.", show="6. Against the bigger trend"),
            ]),
            dict(id="checklist", chapter="A flag checklist", kind="flow", heading="A flag checklist",
                 nodes=[("Pole?", "Sharp and clear"), ("Pause?", "Short and shallow"),
                        ("Shape?", "Flag or pennant"), ("Close out?", "With the pole"),
                        ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, is there a sharp, clear flagpole?"),
                     dict(upto=1, say="Second, is the pause short and shallow compared with the pole?"),
                     dict(upto=2, say="Third, can you draw it clearly: parallel lines for a flag, or lines that come "
                                      "together for a pennant?"),
                     dict(upto=3, say="Fourth, has a candle closed outside the pattern, in the direction of the pole?"),
                     dict(upto=4, say="And fifth, is your plan ready: the stop beyond the other side of the pattern, "
                                      "the position size, and a realistic target?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, there's no trade. Another flag will come along."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A sharp rally, then a calm drift lower between parallel lines. What is it?",
                          options=["A bull flag", "A bear flag", "A double top"], answer=0,
                          pattern=dict(path=_FLAG_PATH, noise=0.015, upto=20, phase=1, reveal_upto=23,
                                       reveal_phase=2,
                                       marks=_FLAG_MARKS + [
                                           dict(kind="arrow", at=21, where="low", text="CLOSE ABOVE", dx=5,
                                                dy=0.15, color="up", phase=2)])),
                     dict(text="Which pattern is this?",
                          options=["A bull pennant", "A bear pennant", "A bull flag"], answer=1,
                          pattern=dict(path=_PEN_PATH, dir="bear", noise=0.015, upto=22, phase=1, reveal_upto=22,
                                       reveal_phase=1, marks=_PEN_MARKS)),
                     dict(text="You buy this bull flag breakout. Where does the stop usually go?",
                          options=["Below the flag low", "Above the pole top", "No stop needed"], answer=0,
                          pattern=dict(path=_FLAG_PATH, noise=0.015, upto=22, phase=1, reveal_upto=22,
                                       reveal_phase=2,
                                       marks=_FLAG_MARKS + [
                                           dict(kind="hline", y=0.50, x0=17, x1=30, label="STOP", color="stop",
                                                phase=2)])),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A sharp rally, then a calm drift lower between two parallel "
                             "lines. What is it? A, a bull flag. B, a bear flag. Or C, a double top.",
                          "The answer is A, a bull flag.",
                          "A sharp pole up, then a small, calm pullback between parallel lines, is a bull flag. "
                          "Here a candle closed above the upper line.") +
                       _q(1, "Question two. Which pattern is this? A, a bull pennant. B, a bear pennant. Or C, a bull "
                             "flag.",
                          "The answer is B, a bear pennant.",
                          "A sharp drop forms the pole, then price squeezes between two lines that come together. "
                          "That's a bear pennant.") +
                       _q(2, "Question three. You buy this bull flag breakout. Where does the stop usually go? A, "
                             "below the flag low. B, above the top of the pole. Or C, no stop is needed.",
                          "The answer is A, below the flag low.",
                          "If price falls back below the whole flag, the idea is wrong. A stop just below the flag "
                          "low keeps the loss small and planned.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Flags and pennants are short pauses after a sharp move, called the flagpole.",
                     show="A short pause after a sharp flagpole"),
                dict(say="A flag pauses between parallel lines. A pennant pauses between lines that come together.",
                     show="Flag: parallel. Pennant: narrowing."),
                dict(say="Bull versions follow a sharp rally, bear versions a sharp drop. The breakout tends to "
                         "follow the pole, but not always.", show="The breakout tends to follow the pole"),
                dict(say="Traders often enter on the breakout, with the stop beyond the other side of the pattern.",
                     show="Enter on the break. Stop beyond the pattern."),
                dict(say="The measured move uses the pole's length, and it's only a rough guide.",
                     show="Measured move = the pole. Rough only."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn rising and falling wedges, and how they "
                         "differ from channels and triangles.", show="Next: Rising and Falling Wedges"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding five flags and five "
                         "pennants on past charts.", show="Practice: 5 flags and 5 pennants"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-18  (topics 190, 191)
    "b18_rising_falling_wedges": dict(
        code="B-18", track="B", topics=[190, 191], playlist=PRICE_ACTION,
        title="Rising and Falling Wedges",
        titles=["Rising Wedge and Falling Wedge Patterns Explained for Beginners",
                "How to Trade Rising and Falling Wedges (Full Price Action Lesson)",
                "Wedge vs Channel vs Triangle: How to Read Rising and Falling Wedges"],
        thumb=("RISING &", "FALLING", "WEDGES"), thumb_tag="FULL LESSON",
        thumb_setup="trendline", panel_tag="PRICE ACTION\nlesson 18",
        level="Price Action Masterclass - lesson 18", seo_setup="trendline",
        extra_tags=["rising wedge", "falling wedge", "wedge pattern", "rising wedge pattern",
                    "falling wedge pattern", "wedge vs channel", "reversal patterns",
                    "chart patterns for beginners", "price action for beginners"],
        hashtags=["#risingwedge", "#chartpatterns", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 18 of the Price Action Masterclass. Learn the rising wedge and the falling wedge step by "
                 "step: how to draw the two lines, how a wedge differs from a channel and a triangle, the usual "
                 "bias of each wedge as a tendency rather than a rule, how traders enter on the break, where the "
                 "stop goes and how to think about targets. Includes a worked example with example numbers, an "
                 "honest failed wedge, a checklist and a quiz."),
        objectives=["What a wedge is, rising and falling",
                    "How a wedge differs from a channel and a triangle",
                    "The usual bias of each wedge, as a tendency",
                    "How traders enter, and where the stop goes",
                    "Targets and a worked example with numbers",
                    "A failed wedge, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="RISING, BUT TIRING", noise=0.015,
                 path=_RW_PATH, marks=_RW_MARKS,
                 segs=[
                     dict(upto=28, phase=0,
                          say="This market is still going up. New highs, new higher lows. But look closely. Each "
                              "push higher is smaller than the one before."),
                     dict(upto=28, phase=1,
                          say="Draw a line over the highs and one under the lows, and both lines slope up, while "
                              "they squeeze together. Traders call that a rising wedge."),
                     dict(upto=41, phase=1,
                          say="Wedges can warn that a move is running out of steam. In this lesson you'll learn "
                              "rising and falling wedges, how they differ from channels and triangles, how traders "
                              "trade them, and how they fail."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a wedge is, in its rising and falling versions.",
                     show="Rising and falling wedges"),
                dict(say="Second, how to tell a wedge apart from a channel and a triangle, because they're easy to "
                         "mix up.", show="Wedge vs channel vs triangle"),
                dict(say="Third, the usual bias of each wedge, and why it's only a tendency.",
                     show="The usual bias, as a tendency"),
                dict(say="Then entries, stops, targets, and a worked example with example numbers.",
                     show="Entry, stop, target, with example numbers"),
                dict(say="And finally, a wedge that fails, common mistakes, a checklist, and a quiz.",
                     show="A failed wedge, a checklist, and a quiz"),
            ]),
            dict(id="what", chapter="What is a wedge?", kind="cards", heading="What is a wedge?", segs=[
                dict(say="Let's start with the definition.", show=None),
                dict(say="A wedge is a pattern where price moves between two trendlines that slope in the same "
                         "direction, and come closer together.", show="WEDGE: two lines, same direction, narrowing"),
                dict(say="In a rising wedge, both lines slope up, but the lower line is steeper. Price keeps "
                         "rising, with less and less room.", show="RISING WEDGE: both up, the lows steeper"),
                dict(say="In a falling wedge, both lines slope down, and the upper line is steeper. Price keeps "
                         "falling, but the drops get smaller.", show="FALLING WEDGE: both down, the highs steeper"),
                dict(say="The story is about effort and result. The trend still moves, but each push gains less "
                         "ground. The side in control is getting tired.", show="Each push gains less ground"),
                dict(say="As always, the wedge only matters once price breaks out of it with a real close. Before "
                         "that, the trend is still the trend.", show="It matters only after a real close outside"),
                dict(say="Wedges usually take longer to form than flags or pennants, and you want at least two "
                         "clear touches on each line, ideally three, before you trust the shape.",
                     show="2+ touches per line, ideally 3"),
            ]),
            dict(id="rising", chapter="The rising wedge", kind="pattern", noise=0.015, volume=True,
                 path=_RW_PATH, vol=_RW_VOL,
                 panel=["Rising highs", "Steeper lows", "Fading volume", "Close below", "Follow-through"],
                 marks=[dict(_RW_MARKS[0], phase=1), dict(_RW_MARKS[1], phase=2),
                        dict(kind="arrow", at=29, where="low", text="CLOSE BELOW", dx=-6, dy=0.2, color="down",
                             phase=4)],
                 segs=[
                     dict(upto=23, phase=1,
                          say="Let's build a rising wedge. This is an illustrative example, not a real market. The "
                              "highs keep rising, so the upper line slopes up."),
                     dict(upto=26, phase=2,
                          say="The lows rise too, but faster. So the lower line is steeper, and the two lines come "
                              "together. Buyers are still winning, but each rally adds less."),
                     dict(upto=28, phase=3,
                          say="Notice the volume fading as the wedge narrows. Fewer traders are joining the move, "
                              "which many traders treat as a warning."),
                     dict(upto=30, phase=4,
                          say="Then a candle closes below the lower line, on a jump in volume. The rising wedge has "
                              "broken down."),
                     dict(upto=41, phase=5,
                          say="Here, price falls back toward where the wedge started. After an uptrend, a rising "
                              "wedge breakdown is often read as a sign the trend may be turning, or at least "
                              "pausing."),
                 ]),
            dict(id="falling", chapter="The falling wedge", kind="pattern", dir="bear", noise=0.015, volume=True,
                 path=_RW_PATH, vol=_RW_VOL,
                 marks=_RW_MARKS + [dict(kind="arrow", at=29, where="low", text="CLOSE ABOVE", dx=-6, dy=0.2,
                                         color="up", phase=2)],
                 segs=[
                     dict(upto=28, phase=1, label="BOTH LINES DOWN",
                          say="The falling wedge is the mirror image. Price keeps falling, so both lines slope "
                              "down, but the drops get smaller and the lines squeeze together."),
                     dict(upto=28, phase=1, label="SELLERS TIRING",
                          say="Sellers are still in charge, but each new low gains less ground. Volume often fades "
                              "here too."),
                     dict(upto=30, phase=2, label="CLOSE ABOVE",
                          say="When a candle closes above the upper line, the falling wedge has broken out "
                              "upward."),
                     dict(upto=41, phase=2, label="FOLLOW-THROUGH",
                          say="In this example, price climbs back toward the start of the wedge. After a "
                              "downtrend, many traders read a falling wedge breakout as a possible turn higher."),
                 ]),
            dict(id="channel", chapter="Wedge or channel?", kind="pattern", noise=0.015, path=_CH_PATH,
                 marks=_CH_MARKS + [dict(kind="text", x=22, y=0.42, text="PARALLEL = CHANNEL", color="level",
                                         phase=2)],
                 segs=[
                     dict(upto=32, phase=1, label="A RISING CHANNEL",
                          say="Now compare that with this chart. Price is also rising between two lines. But look "
                              "at the spacing. The lines stay the same distance apart."),
                     dict(upto=32, phase=2, label="NOT A WEDGE",
                          say="Parallel lines make a channel, which you learned in the trendlines lesson. Each push "
                              "up gains about as much as the last one. Nothing is tiring yet."),
                     dict(upto=32, phase=2, label="NOT A WEDGE",
                          say="So here's the test. Are the lines parallel? Then it's a channel. Are they coming "
                              "together, both sloping the same way? Then it's a wedge."),
                 ]),
            dict(id="compare", chapter="Wedge, channel, triangle", kind="compare",
                 heading="Wedge, channel or triangle?",
                 cols=["", "Channel", "Triangle", "Wedge"],
                 rows=[["The lines", "Parallel", "Come together", "Come together"],
                       ["The slopes", "Same direction", "Opposite, or one flat", "Same direction"],
                       ["The story", "A steady trend", "A squeeze, a pause", "A tiring trend"],
                       ["Usual tendency", "With the slope", "Often with the trend", "Often against the slope"]],
                 segs=[
                     dict(rows=0, say="These three shapes are easy to mix up, so let's put them side by side."),
                     dict(rows=1, say="In a channel, the lines are parallel. In a triangle and a wedge, they come "
                                      "together."),
                     dict(rows=2, say="In a channel and a wedge, both lines slope the same way. In a triangle, they "
                                      "slope in opposite directions, or one of them is flat."),
                     dict(rows=3, say="So a channel shows a steady trend. A triangle shows a squeeze. And a wedge "
                                      "shows a trend that's still moving, but tiring."),
                     dict(rows=4, say="That's why their tendencies differ. Channels are often traded with the slope. "
                                      "Wedges are often watched for a break against the slope. Tendencies only, "
                                      "never rules."),
                 ]),
            dict(id="bias", chapter="The usual bias", kind="cards", heading="The usual bias", segs=[
                dict(say="Let's be careful and honest about what a wedge tells you.", show=None),
                dict(say="Rising wedges are usually described as bearish. They tend to break down more often than "
                         "up, because the buyers are tiring.", show="Rising wedge: tends to break DOWN"),
                dict(say="Falling wedges are usually described as bullish. They tend to break up more often than "
                         "down, because the sellers are tiring.", show="Falling wedge: tends to break UP"),
                dict(say="Context changes the meaning. A rising wedge after a long uptrend may warn of a reversal. "
                         "A rising wedge that forms as a bounce inside a downtrend may lead to the downtrend "
                         "continuing.", show="After a trend = reversal. In a pullback = continuation."),
                dict(say="But you'll hear different claims online about how often wedges work. Treat any number "
                         "you hear with caution. Your own testing on your own market matters more.",
                     show="Ignore hit-rate claims. Test it yourself."),
                dict(say="And in every case, the breakout decides. A rising wedge that breaks up is simply a "
                         "rising wedge that broke up.", show="The breakout decides, not the bias"),
            ]),
            dict(id="volume", chapter="Volume clues", kind="cards", heading="Volume clues", segs=[
                dict(say="If your chart shows volume, it can add a few useful clues to a wedge.", show=None),
                dict(say="In many wedges, volume fades as the lines come together. Fewer traders are willing to "
                         "push the trend further.", show="Volume often fades inside the wedge"),
                dict(say="A clear jump in volume on the breakout candle makes the break more convincing, because "
                         "more traders are taking part.", show="A jump in volume on the break helps"),
                dict(say="A breakout on very light volume deserves extra caution. It can be a few orders in a quiet "
                         "market, and it snaps back more easily.", show="A quiet breakout = extra caution"),
                dict(say="Volume is a clue, not a rule. Some markets, like spot forex, don't have one "
                         "central volume figure. The close outside the wedge is what counts.",
                     show="A clue, not a rule. The close counts."),
            ]),
            dict(id="entries", chapter="How traders enter", kind="flow", heading="How traders enter",
                 nodes=[("Draw it", "Two lines, 2+ touches"), ("Wait", "Close outside"),
                        ("Enter", "Break or retest"), ("Stop", "Beyond the last swing"),
                        ("Target", "Wedge start, or R")],
                 segs=[
                     dict(upto=0, say="Here's how traders usually approach a wedge. First, draw both lines, each "
                                      "through at least two swing points."),
                     dict(upto=1, say="Second, wait for a candle to close outside the wedge. Wedges can stay "
                                      "narrow for a long time, and early guesses get run over."),
                     dict(upto=2, say="Third, enter. Some traders enter on the close of the break. Others wait for a "
                                      "small pullback toward the broken line, or toward the last swing, to hold."),
                     dict(upto=3, say="Fourth, the stop. For a rising wedge breakdown, it usually goes above the last "
                                      "swing high inside the wedge. For a falling wedge, below the last swing low."),
                     dict(upto=4, say="Fifth, the target. A common rough guide is the start of the wedge, where it "
                                      "first began. Many traders also use a simple R multiple for a first target."),
                     dict(upto=4, note="Close outside first. Stop beyond the last swing.",
                          say="Notice that a sloped line keeps moving. Always read the line's value where price is "
                              "now, not where it was when you drew it."),
                 ]),
            dict(id="target", chapter="Where it might go", kind="pattern", noise=0.015, path=_RW_PATH,
                 marks=_RW_MARKS + [
                     dict(kind="point", at=9, where="low", label="WEDGE START", phase=2),
                     dict(kind="hline", y=0.40, x0=26, label="ROUGH TARGET", color="target", dashed=True,
                          phase=3)],
                 segs=[
                     dict(upto=30, phase=1, label="THE BREAK",
                          say="Let's look at targets. Here, price has closed below the rising wedge."),
                     dict(upto=30, phase=2, label="WHERE IT STARTED",
                          say="Many traders look back to where the wedge began, the first swing low inside it. "
                              "That's the rough area price might return to."),
                     dict(upto=41, phase=3, label="A ROUGH GUIDE",
                          say="In this illustrative example, price got there. Often it stops earlier, at an old "
                              "support level along the way. So plan a first target you'd be happy with, and treat "
                              "the rest as a bonus."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015,
                 path=[[0, 0.30], [6, 0.64], [9, 0.40], [14, 0.704], [17, 0.56], [22, 0.768], [25, 0.72],
                       [27, 0.78], [28, 0.70], [30, 0.60], [32, 0.65], [35, 0.49], [38, 0.56]],
                 panel=["Wedge start 70", "Last high 89", "Sell 85, stop 90", "Target 75", "Result"],
                 marks=_RW_MARKS + [
                     dict(kind="point", at=9, where="low", label="70", phase=1),
                     dict(kind="point", at=27, where="high", label="89", phase=2),
                     dict(kind="hline", y=0.70, x0=27, x1=38, label="SELL 85", color="entry", phase=3),
                     dict(kind="hline", y=0.80, x0=27, x1=38, label="STOP 90", color="stop", phase=3),
                     dict(kind="hline", y=0.50, x0=27, x1=38, label="TARGET 75", color="target", phase=4)],
                 segs=[
                     dict(upto=27, phase=1, step=0,
                          say="Now example numbers on a rising wedge. These are made-up teaching numbers, not a real "
                              "trade. The wedge started from a low at 70."),
                     dict(upto=28, phase=2, step=1,
                          say="The last swing high inside the wedge is 89."),
                     dict(upto=29, phase=3, step=2,
                          say="A candle closes below the lower line at 85, and a trader sells short there. The stop "
                              "goes just above the last high, at 90. The risk is 90 minus 85, which is 5 per share."),
                     dict(upto=29, phase=3, step=2,
                          say="Risking 200 dollars, the size is 200 divided by 5, which is 40 shares."),
                     dict(upto=29, phase=4, step=3,
                          say="The first target is two R: 85 minus twice 5, which is 75. The start of the wedge, at "
                              "70, is a further rough area, but not a promise."),
                     dict(upto=39, phase=4, step=4,
                          say="In this example, price reached 75, for a gain of 10 times 40, or 400 dollars. If it had "
                              "climbed back to 90 instead, the loss would have been the planned 200 dollars."),
                 ]),
            dict(id="failed", chapter="When a wedge fails", kind="pattern", noise=0.015,
                 path=[[0, 0.30], [6, 0.64], [9, 0.40], [14, 0.704], [17, 0.56], [22, 0.768], [25, 0.72],
                       [27, 0.79], [29, 0.72], [31, 0.86], [35, 0.98], [37, 0.95]],
                 marks=_RW_MARKS + [
                     dict(kind="arrow", at=29, where="low", text="BREAKS DOWN", dx=3, dy=0.14, color="down",
                          phase=2),
                     dict(kind="arrow", at=31, where="high", text="BACK ABOVE BOTH LINES", dx=-12, dy=0.06,
                          color="stop", phase=3)],
                 segs=[
                     dict(upto=28, phase=1, label="A RISING WEDGE",
                          say="Now an honest failure. Illustrative again. A clean rising wedge, with fading pushes "
                              "higher."),
                     dict(upto=30, phase=2, label="BREAKDOWN?",
                          say="Price closes below the lower line, and some traders sell short."),
                     dict(upto=32, phase=3, label="FAILED",
                          say="But sellers can't follow through. Price snaps straight back, and then closes above "
                              "both lines. The breakdown has failed."),
                     dict(upto=38, phase=3, label="FAILED",
                          say="The uptrend carries on, and the short sellers are stopped out above the last high. "
                              "The bias said down, but the market said up. The stop is what keeps that a small, "
                              "planned loss."),
                     dict(upto=38, phase=3, label="FAILED",
                          say="When a break snaps back inside this quickly, many traders treat it as information, "
                              "not bad luck. Trapped sellers buying back can push price up hard, as you saw in the "
                              "failed breakouts lesson."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the wedge mistakes beginners make most often.", show=None),
                dict(say="One: calling a channel a wedge. If the lines are parallel, it's a channel.",
                     show="1. Calling a channel a wedge"),
                dict(say="Two: shorting a rising wedge just because it's a rising wedge, before any break.",
                     show="2. Trading the bias before the break"),
                dict(say="Three: drawing lines through only one touch each, or forcing them through candles.",
                     show="3. Too few touches, forced lines"),
                dict(say="Four: reading a sloped line at the wrong place. Check the line's value at the current "
                         "candle.", show="4. Reading the line at the wrong place"),
                dict(say="Five: trusting hit-rate numbers from the internet instead of your own testing.",
                     show="5. Trusting online hit rates"),
                dict(say="And six: no stop. A failed wedge can move fast in the other direction.",
                     show="6. No stop beyond the last swing"),
            ]),
            dict(id="checklist", chapter="A wedge checklist", kind="flow", heading="A wedge checklist",
                 nodes=[("Same slope?", "Both up or down"), ("Narrow?", "Not parallel"),
                        ("Context?", "Trend or pullback"), ("Close out?", "A real close"),
                        ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, do both lines slope the same way, both up or "
                                      "both down?"),
                     dict(upto=1, say="Second, are they really coming together, not running parallel like a "
                                      "channel?"),
                     dict(upto=2, say="Third, what's the context? A wedge after a long trend, or a wedge as a "
                                      "pullback inside a trend?"),
                     dict(upto=3, say="Fourth, has a candle actually closed outside the wedge?"),
                     dict(upto=4, say="And fifth, is your plan ready: the stop beyond the last swing, the size, and "
                                      "a first target that's worth the risk?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, there's no trade. A missed wedge costs nothing."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Both lines slope up and come together. What is this?",
                          options=["A rising wedge", "A falling wedge", "A bull flag"], answer=0,
                          pattern=dict(path=_RW_PATH, noise=0.015, upto=28, phase=1, reveal_upto=30, reveal_phase=2,
                                       marks=_RW_MARKS + [
                                           dict(kind="arrow", at=29, where="low", text="CLOSE BELOW", dx=-6,
                                                dy=0.2, color="down", phase=2)])),
                     dict(text="A falling wedge. Which break do many traders watch for?",
                          options=["A break up, out of the wedge", "A break down", "No break at all"], answer=0,
                          pattern=dict(path=_RW_PATH, dir="bear", noise=0.015, upto=28, phase=1, reveal_upto=30,
                                       reveal_phase=2,
                                       marks=_RW_MARKS + [
                                           dict(kind="arrow", at=29, where="low", text="CLOSE ABOVE", dx=-6,
                                                dy=0.2, color="up", phase=2)])),
                     dict(text="Two rising lines that stay parallel. What is this?",
                          options=["A rising channel", "A rising wedge", "A pennant"], answer=0,
                          pattern=dict(path=_CH_PATH, noise=0.015, upto=32, phase=1, reveal_upto=32, reveal_phase=1,
                                       marks=_CH_MARKS)),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Both lines slope up, and they come together. What is this? A, "
                             "a rising wedge. B, a falling wedge. Or C, a bull flag.",
                          "The answer is A, a rising wedge.",
                          "Both lines slope up and the lows rise faster, so the lines narrow. Here a candle closed "
                          "below the lower line.") +
                       _q(1, "Question two. This is a falling wedge. Which break do many traders watch for? A, a break "
                             "up, out of the wedge. B, a break down. Or C, no break at all.",
                          "The answer is A, a break up.",
                          "Falling wedges tend to break up more often than down, as the sellers tire. But that's "
                          "only a tendency, so the close outside the wedge still decides.") +
                       _q(2, "Question three. Two rising lines stay parallel. What is this? A, a rising channel. B, a "
                             "rising wedge. Or C, a pennant.",
                          "The answer is A, a rising channel.",
                          "Parallel lines make a channel. A wedge needs lines that come together, both sloping the "
                          "same way.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A wedge has two lines sloping the same way and coming together. Rising wedges slope up, "
                         "falling wedges slope down.", show="Same slope, narrowing lines"),
                dict(say="Parallel lines are a channel. Lines sloping opposite ways are a triangle.",
                     show="Parallel = channel. Opposite = triangle."),
                dict(say="Rising wedges tend to break down, and falling wedges tend to break up. Only tendencies. "
                         "The close outside decides.", show="Tendencies only. The close decides."),
                dict(say="Traders enter on the break or a small pullback, with the stop beyond the last swing.",
                     show="Stop beyond the last swing"),
                dict(say="The start of the wedge is a rough target area, and failed wedges can move fast the other "
                         "way.", show="Wedge start = rough target. Failures are fast."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn rectangles, and how they can lead to a "
                         "continuation or a reversal.", show="Next: Rectangles"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding three rising wedges, "
                         "three falling wedges and three channels on past charts.",
                     show="Practice: 3 of each, wedges and channels"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-19  (topics 192, 193)
    "b19_rectangles_continuation_reversal": dict(
        code="B-19", track="B", topics=[192, 193], playlist=PRICE_ACTION,
        title="Rectangles: Continuation and Reversal",
        titles=["Rectangle Chart Pattern Explained: Continuation and Reversal Rectangles",
                "How to Trade Rectangle Patterns for Beginners (Full Price Action Lesson)",
                "Rectangle Pattern: Breakout, Retest, Measured Move and Failed Breakouts"],
        thumb=("RECTANGLE", "PATTERNS", "EXPLAINED"), thumb_tag="FULL LESSON",
        thumb_setup="breakout_retest", panel_tag="PRICE ACTION\nlesson 19",
        level="Price Action Masterclass - lesson 19", seo_setup="breakout_retest",
        extra_tags=["rectangle pattern", "rectangle chart pattern", "continuation rectangle",
                    "reversal rectangle", "range breakout", "trading range", "breakout and retest",
                    "chart patterns for beginners", "price action for beginners"],
        hashtags=["#rectanglepattern", "#chartpatterns", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 19 of the Price Action Masterclass. Learn the rectangle pattern, a flat box between "
                 "support and resistance, and how it can lead to a continuation of the trend or a reversal. See "
                 "how to draw it, which clues hint at the direction, how traders trade the breakout and the "
                 "retest, where the stop goes, and the measured move as a rough guide. Includes a worked example "
                 "with example numbers, an honest failed breakout, common mistakes and a quiz."),
        objectives=["What a rectangle is, and how it relates to a range",
                    "How to draw one, step by step",
                    "Continuation rectangles, bullish and bearish",
                    "Reversal rectangles, and the clues to watch",
                    "Breakout, retest, stop and a worked example",
                    "A failed breakout, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A BOX ON THE CHART", noise=0.015,
                 path=_RECT_PATH, marks=_RECT_MARKS,
                 segs=[
                     dict(upto=6, phase=0,
                          say="Price climbs, and then it stops. Not a crash, not a reversal. It just starts moving "
                              "sideways."),
                     dict(upto=28, phase=1,
                          say="It bounces between the same ceiling and the same floor, again and again, drawing a "
                              "box on the chart. Traders call that a rectangle."),
                     dict(upto=43, phase=1,
                          say="Sooner or later, price leaves the box. In this lesson you'll learn how to tell a "
                              "rectangle that continues the trend from one that reverses it, how to trade the "
                              "breakout, and what a failed one looks like."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a rectangle is, and how it connects to the ranges you already know.",
                     show="What a rectangle is"),
                dict(say="Second, how to draw one properly.", show="How to draw one"),
                dict(say="Then continuation rectangles and reversal rectangles, and the clues that hint at the "
                         "direction.", show="Continuation vs reversal, and the clues"),
                dict(say="After that, the breakout, the retest, the stop, the measured move, and a worked example "
                         "with example numbers.", show="Entry, stop, target, with example numbers"),
                dict(say="And finally, a failed breakout, common mistakes, and a quiz.",
                     show="A failed breakout, mistakes, and a quiz"),
            ]),
            dict(id="what", chapter="What is a rectangle?", kind="cards", heading="What is a rectangle?", segs=[
                dict(say="Let's start with the definition.", show=None),
                dict(say="A rectangle is a pause where price moves sideways between a flat resistance level above "
                         "and a flat support level below.", show="RECTANGLE: sideways between two flat levels"),
                dict(say="If that sounds like a range, you're right. In the consolidation and breakout lessons, you "
                         "learned how ranges form and how they break. A rectangle is the chart pattern name for a "
                         "clean range.", show="A rectangle = a clean, well-defined range"),
                dict(say="What makes it a pattern is the trend around it. You look at the move before the box, and "
                         "ask whether price leaves the box with that trend, or against it.",
                     show="The trend before the box gives it meaning"),
                dict(say="If price breaks out in the same direction as the trend before it, it's a continuation "
                         "rectangle.", show="Same direction = CONTINUATION"),
                dict(say="If it breaks out the other way, it's a reversal rectangle. You only know which one it is "
                         "after the breakout.", show="Opposite direction = REVERSAL"),
            ]),
            dict(id="draw", chapter="How to draw a rectangle", kind="flow", heading="How to draw a rectangle",
                 nodes=[("The box", "Sideways swings"), ("Top line", "2+ similar highs"),
                        ("Bottom line", "2+ similar lows"), ("Check it", "Roughly flat, clear"),
                        ("Mark it", "Before the break")],
                 segs=[
                     dict(upto=0, say="Here's how to draw one. First, find a stretch where price has stopped "
                                      "trending and is swinging sideways."),
                     dict(upto=1, say="Second, draw the top line across at least two highs at about the same level."),
                     dict(upto=2, say="Third, draw the bottom line across at least two lows at about the same level."),
                     dict(upto=3, say="Fourth, check that both lines are roughly flat, and that the box is wide enough "
                                      "to matter. A tiny box that only lasts a few candles is just noise."),
                     dict(upto=4, say="Fifth, mark the box before price breaks out, so you're ready for either "
                                      "direction."),
                     dict(upto=4, note="If the lines slope, it's a channel, a triangle or a wedge.",
                          say="If the lines clearly slope, it's not a rectangle. It's one of the shapes from the "
                              "earlier lessons: a channel, a triangle, or a wedge."),
                 ]),
            dict(id="continuation", chapter="Continuation rectangle", kind="pattern", noise=0.015, volume=True,
                 path=_RECT_PATH, vol=_RECT_VOL,
                 panel=["Uptrend", "The box", "Quieter volume", "Close above", "Retest"],
                 marks=[dict(m, phase=2) for m in _RECT_MARKS] +
                       [dict(kind="arrow", at=31, where="high", text="CLOSE ABOVE", dx=-8, dy=0.14, color="up",
                             phase=4),
                        dict(kind="arrow", at=34, where="low", text="RETEST", dx=-2, dy=0.26, color="accent",
                             phase=5)],
                 segs=[
                     dict(upto=7, phase=1,
                          say="Let's build a continuation rectangle. This is an illustrative example, not a real "
                              "market. First, there's an uptrend."),
                     dict(upto=28, phase=2,
                          say="Then price moves sideways, bouncing between resistance above and support below. "
                              "Here the box has four touches on top and three on the bottom."),
                     dict(upto=28, phase=3,
                          say="Volume often gets quieter inside the box, as buyers and sellers wait. That's normal "
                              "for any pause."),
                     dict(upto=32, phase=4,
                          say="Then a candle closes above resistance, on a jump in volume. Price has left the box in "
                              "the same direction as the trend before it. That's a continuation."),
                     dict(upto=43, phase=5,
                          say="Here, price comes back to retest the top of the box from above, holds it, and moves "
                              "on. Old resistance has become new support."),
                 ]),
            dict(id="bearcont", chapter="The bearish version", kind="pattern", dir="bear", noise=0.015,
                 path=_RECT_PATH, marks=_RECT_MARKS + [
                     dict(kind="arrow", at=31, where="high", text="CLOSE BELOW", dx=-8, dy=0.14, color="down",
                          phase=2)],
                 segs=[
                     dict(upto=28, phase=1, label="DOWNTREND, THEN A BOX",
                          say="The bearish continuation rectangle is the same idea in a downtrend. Price falls, then "
                              "pauses in a flat box."),
                     dict(upto=32, phase=2, label="CLOSE BELOW",
                          say="When a candle closes below support, price has left the box in the direction of the "
                              "downtrend. The fall may continue."),
                     dict(upto=43, phase=2, label="RETEST AND FALL",
                          say="And just as before, the broken level is often retested from the other side. Old "
                              "support becomes new resistance."),
                 ]),
            dict(id="reversal", chapter="Reversal rectangle", kind="pattern", noise=0.015, path=_RREV_PATH,
                 marks=[dict(m, phase=2) for m in _RREV_MARKS] + [
                     dict(kind="point", at=26, where="low", label="HIGHER LOW", phase=3),
                     dict(kind="arrow", at=28, where="high", text="CLOSE ABOVE", dx=-7, dy=0.15, color="up",
                          phase=4)],
                 segs=[
                     dict(upto=7, phase=1, label="A DOWNTREND",
                          say="Now a reversal rectangle. Here the trend before the box is down. Price falls hard, "
                              "then stops falling."),
                     dict(upto=24, phase=2, label="THE BOX",
                          say="It moves sideways between a flat floor and a flat ceiling. Sellers can't push it any "
                              "lower, and buyers can't yet push it higher."),
                     dict(upto=27, phase=3, label="A CLUE",
                          say="Look at this last dip. It turns back up before reaching the floor. A higher low near "
                              "the end of the box is a small clue that buyers are getting stronger."),
                     dict(upto=30, phase=4, label="CLOSE ABOVE",
                          say="Then a candle closes above the ceiling. Price has left the box against the old "
                              "downtrend. That's a reversal rectangle, sometimes called a rectangle bottom."),
                     dict(upto=40, phase=4, label="RETEST AND RALLY",
                          say="Flip it upside down and you get a rectangle top: an uptrend, a box, and a break down "
                              "through support. Same idea, opposite direction."),
                 ]),
            dict(id="compare", chapter="Continuation vs reversal", kind="compare",
                 heading="Continuation vs reversal",
                 cols=["", "Continuation", "Reversal"],
                 rows=[["Trend before", "Up for a bullish break", "Down for a bullish break"],
                       ["Breakout", "With the old trend", "Against the old trend"],
                       ["Common clue", "Dips get bought quickly", "Higher lows near the floor"],
                       ["Stop idea", "Back inside the box", "Back inside the box"],
                       ["You know which", "Only after the close out", "Only after the close out"]],
                 segs=[
                     dict(rows=0, say="Let's compare the two."),
                     dict(rows=1, say="For a bullish break, a continuation rectangle comes after an uptrend. A "
                                      "reversal rectangle comes after a downtrend."),
                     dict(rows=2, say="So a continuation breaks out with the old trend, and a reversal breaks out "
                                      "against it."),
                     dict(rows=3, say="Clues can help. In a continuation, dips inside the box are often bought "
                                      "quickly. Before a reversal, you may see higher lows near the floor, or lower "
                                      "highs near the ceiling."),
                     dict(rows=4, say="The stop idea is the same for both. If price breaks out and then falls back "
                                      "inside the box, the breakout is in doubt."),
                     dict(rows=5, say="And here's the honest part. You only know which kind it was after price "
                                      "closes outside the box. Rectangles in a trend tend to continue more often, "
                                      "but that's a tendency, not a rule."),
                 ]),
            dict(id="clues", chapter="Clues to the direction", kind="cards", heading="Clues to the direction", segs=[
                dict(say="Since the box itself is flat, traders look for clues about which way it may break.",
                     show=None),
                dict(say="The trend before the box. A box inside a strong trend is more often a pause than a turn.",
                     show="1. The trend before the box"),
                dict(say="Where the swings turn. Higher lows inside the box hint at buyers getting stronger. Lower "
                         "highs hint at sellers.", show="2. Higher lows or lower highs inside"),
                dict(say="Where candles close. If most candles close near the top of the box, buyers may be "
                         "pressing on resistance.", show="3. Where most candles close"),
                dict(say="Volume on the breakout. A close outside the box on rising volume is more convincing than "
                         "a quiet drift.", show="4. Volume on the breakout"),
                dict(say="And the higher timeframe. A box sitting right under big daily resistance has a harder "
                         "job breaking up.", show="5. The higher timeframe"),
                dict(say="None of these clues decides the trade. They just tell you which breakout to watch most "
                         "closely. The close outside the box still decides.", show="Clues help. The close decides."),
            ]),
            dict(id="trade", chapter="Trading the breakout", kind="chart", setup="breakout_retest", dir="bull",
                 panel=["Range", "Breakout", "Retest", "Entry", "Stop + 2R target"], segs=[
                     dict(phase=1, say="Here's how many traders trade a rectangle breakout. This is an illustrative "
                                       "chart. First, the box, with clear touches on both sides."),
                     dict(phase=2, say="A strong candle closes outside the box. Not just a wick, a real close."),
                     dict(phase=3, say="Instead of chasing, a careful trader waits for price to come back and retest "
                                       "the broken level."),
                     dict(phase=4, say="The retest holds, and a confirmation candle closes back in the breakout "
                                       "direction. That's the entry."),
                     dict(phase=5, say="The stop goes just beyond the retest, and the first target is two R. This is "
                                       "the same breakout and retest method from the masterclass, applied to a "
                                       "rectangle."),
                     dict(phase=6, say="In this example, price follows through. Some traders enter on the first "
                                       "close outside instead, and accept a wider stop. Both are valid if you test "
                                       "them."),
                 ]),
            dict(id="measure", chapter="The measured move", kind="pattern", noise=0.015, path=_RECT_PATH,
                 marks=_RECT_MARKS + [
                     dict(kind="measure", x=11, y0=0.38, y1=0.55, label="HEIGHT", color="muted", phase=2),
                     dict(kind="measure", x=37, y0=0.55, y1=0.72, label="SAME HEIGHT", phase=3),
                     dict(kind="hline", y=0.72, x0=29, label="ROUGH TARGET", color="target", dashed=True,
                          phase=3)],
                 segs=[
                     dict(upto=28, phase=2, label="MEASURE THE BOX",
                          say="The measured move for a rectangle is simple. Measure the height of the box, from "
                              "support up to resistance."),
                     dict(upto=32, phase=3, label="PROJECT IT",
                          say="Then project that same height from the breakout level, in the direction of the "
                              "break."),
                     dict(upto=43, phase=3, label="A ROUGH GUIDE",
                          say="In this illustrative example, price got there and kept going. Other times it stops "
                              "short. It's a rough guide for planning, not a promise."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015,
                 path=[[0, 0.12], [6, 0.55], [9, 0.38], [13, 0.55], [16, 0.38], [20, 0.55], [23, 0.38], [27, 0.55],
                       [29, 0.46], [32, 0.66], [34, 0.5217], [40, 0.80], [42, 0.76]],
                 panel=["Box 54 to 60", "Retest: buy 60", "Stop 58, risk 2", "Target 66", "Result"],
                 marks=[dict(kind="zone", y0=0.38, y1=0.55, x0=5.5, x1=28.5, color="level", phase=1),
                        dict(kind="hline", y=0.55, x0=5.5, label="60", phase=1),
                        dict(kind="hline", y=0.38, x0=5.5, label="54", phase=1),
                        dict(kind="point", at=34, where="low", label="59", phase=2),
                        dict(kind="hline", y=0.4933, x0=30, x1=42, label="STOP 58", color="stop", phase=3),
                        dict(kind="hline", y=0.72, x0=30, label="TARGET 66", color="target", phase=4)],
                 segs=[
                     dict(upto=28, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers, not a real trade. After an "
                              "uptrend, price moves sideways in a box between 54 and 60."),
                     dict(upto=35, phase=2, step=1,
                          say="A candle closes above 60. Then price comes back, dips to 59, and holds. A trader buys "
                              "at 60 as price returns to the old resistance."),
                     dict(upto=35, phase=3, step=2,
                          say="The stop goes at 58, below the retest low and back inside the box. The risk is 60 "
                              "minus 58, which is 2 per share. Risking 200 dollars, that's 100 shares."),
                     dict(upto=35, phase=4, step=3,
                          say="The box is 60 minus 54, which is 6 high. Projected up from 60, that's a rough target "
                              "of 66. A reward of 6 for a risk of 2 is 3 R."),
                     dict(upto=43, phase=4, step=4,
                          say="In this example, price reached 66, for a gain of 6 times 100, or 600 dollars. If it "
                              "had fallen back to 58, the loss would have been the planned 200 dollars."),
                 ]),
            dict(id="failed", chapter="When the breakout fails", kind="pattern", noise=0.015,
                 path=[[0, 0.12], [6, 0.55], [9, 0.38], [13, 0.55], [16, 0.38], [20, 0.55], [23, 0.38], [27, 0.55],
                       [29, 0.46], [31, 0.62], [34, 0.47], [37, 0.36], [40, 0.25], [42, 0.29]],
                 marks=_RECT_MARKS + [
                     dict(kind="arrow", at=31, where="high", text="BREAKS OUT", dx=-8, dy=0.12, color="up",
                          phase=2),
                     dict(kind="arrow", at=33, where="high", text="BACK INSIDE", dx=6, dy=0.1, color="accent",
                          phase=3),
                     dict(kind="arrow", at=38, where="low", text="BELOW SUPPORT", dx=-9, dy=0.1, color="stop",
                          phase=4)],
                 segs=[
                     dict(upto=28, phase=1, label="A CLEAN BOX",
                          say="Now an honest failure. Illustrative again. Same uptrend, same clean box."),
                     dict(upto=32, phase=2, label="BREAKOUT",
                          say="A candle closes above resistance, and some traders buy right away."),
                     dict(upto=34, phase=3, label="BACK INSIDE",
                          say="But within a couple of candles, price is back inside the box. That's the first "
                              "warning. A breakout that can't stay outside is in trouble."),
                     dict(upto=39, phase=4, label="FAILED",
                          say="Then price falls through support. The upside breakout has failed, and the box has "
                              "turned into a rectangle top instead."),
                     dict(upto=43, phase=4, label="FAILED",
                          say="This is the failed breakout trap from the earlier lesson. A stop back inside the box "
                              "keeps the loss small, and waiting for a retest would have kept a patient trader out "
                              "entirely."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the rectangle mistakes beginners make most often.", show=None),
                dict(say="One: guessing the direction before the breakout. The box is neutral until price leaves "
                         "it.", show="1. Guessing before the breakout"),
                dict(say="Two: drawing a box with only one touch on a side. You need at least two highs and two "
                         "lows.", show="2. Too few touches"),
                dict(say="Three: trading tiny boxes. If the box is narrow compared with normal candles, costs and "
                         "noise eat the trade.", show="3. Boxes that are too small"),
                dict(say="Four: buying a wick through resistance, not a close.", show="4. Trading a wick, not a close"),
                dict(say="Five: holding on after price falls back inside the box, hoping the breakout comes back.",
                     show="5. Ignoring the return inside the box"),
                dict(say="And six: forgetting that a long box can break either way. Plan both scenarios before "
                         "the break.", show="6. Planning only one direction"),
            ]),
            dict(id="checklist", chapter="A rectangle checklist", kind="flow", heading="A rectangle checklist",
                 nodes=[("Clean box?", "2+ touches each"), ("Trend?", "What came before"),
                        ("Clues?", "Lows, closes, volume"), ("Close out?", "Not just a wick"),
                        ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, is it a clean box, with at least two touches "
                                      "on the top and two on the bottom?"),
                     dict(upto=1, say="Second, what was the trend before the box? That tells you whether a breakout "
                                      "would be a continuation or a reversal."),
                     dict(upto=2, say="Third, what do the clues say: higher lows or lower highs, where candles close, "
                                      "and the higher timeframe?"),
                     dict(upto=3, say="Fourth, has a candle actually closed outside the box?"),
                     dict(upto=4, say="And fifth, is your plan ready: break or retest entry, a stop back inside the "
                                      "box, a position size, and a rough target worth the risk?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, there's no trade yet. The box will still be there tomorrow."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Uptrend, a flat box, then a close above. Continuation or reversal?",
                          options=["Continuation", "Reversal", "Neither"], answer=0,
                          pattern=dict(path=_RECT_PATH, noise=0.015, upto=32, phase=1, reveal_upto=32,
                                       reveal_phase=2,
                                       marks=_RECT_MARKS + [
                                           dict(kind="arrow", at=31, where="high", text="CLOSE ABOVE", dx=-8,
                                                dy=0.14, color="up", phase=2)])),
                     dict(text="After a downtrend, price breaks up out of this box. What is it?",
                          options=["A reversal rectangle", "A continuation rectangle", "A bear flag"], answer=0,
                          pattern=dict(path=_RREV_PATH, noise=0.015, upto=30, phase=1, reveal_upto=30,
                                       reveal_phase=1, marks=_RREV_MARKS)),
                     dict(text="Box from 54 to 60, breakout up at 60. The rough target is\u2026",
                          options=["66", "60", "54"], answer=0, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. An uptrend, then a flat box, then a close above the box. Is "
                             "this a continuation or a reversal? A, continuation. B, reversal. Or C, neither.",
                          "The answer is A, a continuation.",
                          "Price left the box in the same direction as the trend before it, so it's a continuation "
                          "rectangle.") +
                       _q(1, "Question two. After a downtrend, price breaks up out of this box. What is it? A, a "
                             "reversal rectangle. B, a continuation rectangle. Or C, a bear flag.",
                          "The answer is A, a reversal rectangle.",
                          "The breakout went against the old downtrend, so the box marked a turn. That's a "
                          "reversal rectangle, or rectangle bottom.") +
                       _q(2, "Question three. These are example numbers. A box runs from 54 to 60, and price breaks "
                             "out up at 60. What is the rough measured target? A, 66. B, 60. Or C, 54.",
                          "The answer is A, 66.",
                          "The box is 60 minus 54, which is 6 high. Added to 60, that's 66. A rough guide, not a "
                          "promise.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A rectangle is a clean range: sideways between flat support and flat resistance, with at "
                         "least two touches on each.", show="A clean range between two flat levels"),
                dict(say="A breakout with the old trend is a continuation. A breakout against it is a reversal.",
                     show="With the trend = continuation. Against = reversal."),
                dict(say="Clues like higher lows, closing positions and volume help, but the close outside the box "
                         "decides.", show="Clues help. The close decides."),
                dict(say="Traders enter on the close out or the retest, with the stop back inside the box.",
                     show="Stop back inside the box"),
                dict(say="The measured move projects the box's height. A return inside the box is a warning.",
                     show="Height = rough target. Back inside = warning."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn the cup and handle, and the inverse cup and "
                         "handle.", show="Next: Cup and Handle"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by marking five rectangles on past "
                         "charts and noting which way each one broke.", show="Practice: 5 rectangles, which way?"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-20  (topics 194, 195)
    "b20_cup_handle": dict(
        code="B-20", track="B", topics=[194, 195], playlist=PRICE_ACTION,
        title="Cup and Handle (and Inverse)",
        titles=["Cup and Handle Pattern Explained for Beginners (and the Inverse Cup and Handle)",
                "How to Trade the Cup and Handle (Full Price Action Lesson)",
                "Cup and Handle vs Inverse Cup and Handle: Rim, Handle, Breakout and Failures"],
        thumb=("CUP AND", "HANDLE", "EXPLAINED"), thumb_tag="FULL LESSON",
        thumb_setup="breakout_retest", panel_tag="PRICE ACTION\nlesson 20",
        level="Price Action Masterclass - lesson 20", seo_setup="breakout_retest",
        extra_tags=["cup and handle", "cup and handle pattern", "inverse cup and handle", "rounded bottom",
                    "breakout trading", "chart patterns for beginners", "continuation patterns",
                    "price action for beginners"],
        hashtags=["#cupandhandle", "#chartpatterns", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 20 of the Price Action Masterclass. Learn the cup and handle and the inverse cup and "
                 "handle step by step: the rounded base, the rim, the handle and the breakout. See what volume "
                 "can add, what makes the pattern cleaner, how traders enter on the break or the retest, where "
                 "the stop goes, and how the measured move works as a rough guide. Includes a worked example with "
                 "example numbers, an honest failed pattern, common mistakes and a quiz."),
        objectives=["The parts: the cup, the rim and the handle",
                    "How to draw it, and what makes it cleaner",
                    "Volume as a clue",
                    "The inverse cup and handle",
                    "Entry, stop, target and a worked example",
                    "A failed pattern, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A SLOW, ROUND TURN", noise=0.012,
                 path=_CUP_PATH, marks=_CUP_MARKS,
                 segs=[
                     dict(upto=25, phase=0,
                          say="Price slides down, slowly, then curves back up just as slowly, to where it started. "
                              "Not a sharp V, but a smooth, rounded bowl."),
                     dict(upto=29, phase=1,
                          say="Then it dips a little, rests, and pushes through the old high. Traders call this a "
                              "cup and handle."),
                     dict(upto=42, phase=1,
                          say="In this lesson you'll learn how to read the cup and handle and its upside-down "
                              "version, how traders enter and manage it, and what it looks like when it fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the three parts: the cup, the rim, and the handle.",
                     show="The cup, the rim and the handle"),
                dict(say="Second, how to draw it, and what makes one cleaner than another.",
                     show="How to draw it, and what makes it cleaner"),
                dict(say="Then volume clues, and the inverse cup and handle.", show="Volume, and the inverse pattern"),
                dict(say="After that, the entry, the stop, the measured move, and a worked example with example "
                         "numbers.", show="Entry, stop, target, with example numbers"),
                dict(say="And finally, a pattern that fails, common mistakes, and a quiz.",
                     show="A failed pattern, mistakes, and a quiz"),
            ]),
            dict(id="what", chapter="What is cup and handle?", kind="cards", heading="What is a cup and handle?",
                 segs=[
                     dict(say="Let's start with the parts.", show=None),
                     dict(say="The cup is a rounded dip, shaped like a U. Price falls from a high, slows down, "
                              "turns, and climbs back to about the same high.", show="CUP: a rounded, U-shaped dip"),
                     dict(say="The rim is the level at the top of the cup, the old high on both sides. It acts as "
                              "resistance.", show="RIM: the high on both sides of the cup"),
                     dict(say="The handle is a small, shallow pullback just under the rim, on the right side. "
                              "Often it looks like a small flag or a short drift.",
                     show="HANDLE: a small pullback under the rim"),
                     dict(say="It's usually described as a bullish continuation pattern, forming during an uptrend. "
                              "The rounded base shows sellers slowly losing control.",
                          show="Usually a bullish continuation pattern"),
                     dict(say="And as always, it's only complete when price closes above the rim. Before that, "
                              "it's just a rounded dip with a pause.", show="Complete only on a close above the rim"),
                 ]),
            dict(id="draw", chapter="How to draw it", kind="flow", heading="How to draw it",
                 nodes=[("Trend?", "Up before it"), ("The cup", "Rounded, a U"), ("The rim", "Line at the highs"),
                        ("The handle", "Small, upper part"), ("Mark it", "Before the break")],
                 segs=[
                     dict(upto=0, say="Here's how to spot one, step by step. First, check for an uptrend before the "
                                      "pattern. The cup and handle is a pause in a rising market."),
                     dict(upto=1, say="Second, find the cup: a rounded dip, not a sharp V. The turn at the bottom "
                                      "should take some time."),
                     dict(upto=2, say="Third, draw the rim, a line across the highs on both sides of the cup. They "
                                      "don't have to match exactly, just be close."),
                     dict(upto=3, say="Fourth, look for the handle: a small pullback that stays in the upper part of "
                                      "the cup, near the rim."),
                     dict(upto=4, say="Fifth, mark the rim before the breakout, so you know exactly which close "
                                      "would complete the pattern."),
                     dict(upto=4, note="Rounded cup, small handle, close above the rim.",
                          say="If the handle drops deep into the cup, or the cup is a sharp V, many traders skip "
                              "it. The shape tells a different story."),
                 ]),
            dict(id="anatomy", chapter="Step by step", kind="pattern", noise=0.012, volume=True, path=_CUP_PATH,
                 vol=_CUP_VOL, panel=["Left rim", "Rounded cup", "Right rim", "Handle", "Close above"],
                 marks=[dict(kind="point", at=4, where="high", label="LEFT RIM", phase=1),
                        dict(kind="text", x=14, y=0.37, text="CUP", color="level", phase=2),
                        dict(kind="hline", y=0.75, x0=3, label="RIM", phase=3),
                        dict(kind="text", x=26.5, y=0.56, text="HANDLE", color="level", phase=4),
                        dict(kind="arrow", at=30, where="high", text="CLOSE ABOVE", dx=-8, dy=0.16, color="up",
                             phase=5)],
                 segs=[
                     dict(upto=5, phase=1,
                          say="Let's build one. This is an illustrative example, not a real market. Price rises and "
                              "makes a high. That's the left side of the rim."),
                     dict(upto=15, phase=2,
                          say="Then price drifts down, slowly, and the candles get smaller near the bottom. Volume "
                              "dries up. Sellers are running out of energy."),
                     dict(upto=25, phase=3,
                          say="Price curves back up to about the same high. The cup is complete, and the line across "
                              "both highs is the rim, the level to beat."),
                     dict(upto=29, phase=4,
                          say="Just under the rim, price dips a little, on quiet volume. That's the handle, a last "
                              "pause where some early buyers take profit."),
                     dict(upto=31, phase=5,
                          say="Then a candle closes above the rim, on a jump in volume. Now the cup and handle is "
                              "complete."),
                     dict(upto=42, phase=5,
                          say="Here, price retests the rim from above, holds, and moves on. Retests like this are "
                              "common, but they don't always happen. Some breakouts never look back."),
                 ]),
            dict(id="volume", chapter="Volume clues", kind="cards", heading="Volume clues", segs=[
                dict(say="Volume plays a big part in how traders describe this pattern.", show=None),
                dict(say="In the classic description, volume fades as price drifts down into the bottom of the cup.",
                     show="Volume fades into the bottom of the cup"),
                dict(say="It often picks up as price climbs the right side, as buyers come back.",
                     show="It picks up on the way back up"),
                dict(say="It's usually quiet again in the handle. A calm handle suggests the pullback is just a "
                         "rest, not heavy selling.", show="A quiet handle"),
                dict(say="And a clear jump in volume on the breakout above the rim makes the break more convincing.",
                     show="A jump in volume on the breakout"),
                dict(say="But volume is a clue, not a rule. A breakout on light volume can still work, and a loud "
                         "one can still fail. The close above the rim decides.", show="A clue, not a rule"),
            ]),
            dict(id="inverse", chapter="The inverse pattern", kind="pattern", dir="bear", noise=0.012, volume=True,
                 path=_CUP_PATH, vol=_CUP_VOL, marks=[
                     _CUP_MARKS[0], dict(_CUP_MARKS[1], y=0.62), dict(_CUP_MARKS[2], y=0.56),
                     dict(kind="arrow", at=30, where="high", text="CLOSE BELOW", dx=-8, dy=0.16, color="down",
                          phase=2)],
                 segs=[
                     dict(upto=25, phase=1, label="AN UPSIDE-DOWN CUP",
                          say="The inverse cup and handle is the same shape, upside down. Price rises in a slow, "
                              "rounded arc, and then falls back to the same low."),
                     dict(upto=29, phase=1, label="A SMALL HANDLE",
                          say="Just above that low, price bounces a little. That's the handle, pointing up this time."),
                     dict(upto=31, phase=2, label="CLOSE BELOW",
                          say="When a candle closes below the rim, the low on both sides, the inverse pattern is "
                              "complete. It's usually described as bearish."),
                     dict(upto=42, phase=2, label="FOLLOW-THROUGH",
                          say="In this illustrative example, the fall continued. Everything you learn about the "
                              "normal pattern applies here too, just flipped."),
                 ]),
            dict(id="compare", chapter="Normal vs inverse", kind="compare", heading="Normal vs inverse",
                 cols=["", "Cup and handle", "Inverse"],
                 rows=[["Forms in", "Usually an uptrend", "Usually a downtrend"],
                       ["The cup", "A rounded U", "A rounded upside-down U"],
                       ["The handle", "A small dip under the rim", "A small bounce above the rim"],
                       ["Complete when", "A close above the rim", "A close below the rim"],
                       ["Wrong if", "Back below the handle low", "Back above the handle high"]],
                 segs=[
                     dict(rows=0, say="Here are the two side by side."),
                     dict(rows=1, say="The normal pattern usually forms in an uptrend. The inverse usually forms in a "
                                      "downtrend."),
                     dict(rows=2, say="The normal cup is a rounded U. The inverse cup is a rounded hump, an "
                                      "upside-down U."),
                     dict(rows=3, say="The handle is a small dip under the rim in the normal pattern, and a small "
                                      "bounce above the rim in the inverse."),
                     dict(rows=4, say="The normal pattern completes on a close above the rim. The inverse on a close "
                                      "below it."),
                     dict(rows=5, say="And each idea is in trouble if price breaks back through the handle the wrong "
                                      "way. That's where many traders put the stop."),
                 ]),
            dict(id="quality", chapter="What makes it cleaner", kind="cards", heading="What makes it cleaner", segs=[
                dict(say="Here are the clues traders look for in a cleaner cup and handle.", show=None),
                dict(say="A rounded U, not a sharp V. A slow turn shows a gradual change, rather than one sudden "
                         "spike.", show="\u2713  A rounded U, not a sharp V"),
                dict(say="A cup that isn't too deep. A dip that wipes out most of the uptrend before it is a weaker "
                         "story.", show="\u2713  A cup that isn't too deep"),
                dict(say="A handle in the upper part of the cup. Many traders want it in the top third, or at "
                         "least the top half. That's a rule of thumb.", show="\u2713  A handle near the rim"),
                dict(say="A handle that's short compared with the cup. A long, drawn-out handle starts to look "
                         "like a new range.", show="\u2713  A short handle"),
                dict(say="And an uptrend before the pattern, ideally on the higher timeframe too.",
                     show="\u2713  An uptrend before it"),
            ]),
            dict(id="entries", chapter="Entry and stop", kind="flow", heading="Entry and stop",
                 nodes=[("Close above", "The rim breaks"), ("Or retest", "Rim holds as support"),
                        ("Stop", "Below the handle"), ("Target", "Cup depth, rough"), ("Check R", "Worth the risk?")],
                 segs=[
                     dict(upto=0, say="Here's how traders usually trade it. Some enter on the close above the rim, so "
                                      "they don't miss a fast move."),
                     dict(upto=1, say="Others wait for a retest: price comes back to the rim and holds it as support. "
                                      "That often allows a tighter stop, but many moves never come back."),
                     dict(upto=2, say="The stop usually goes below the low of the handle. If price falls back through "
                                      "the handle, the breakout idea is in serious doubt."),
                     dict(upto=3, say="For a rough target, traders use the depth of the cup, projected up from the "
                                      "rim. You'll see that next."),
                     dict(upto=4, say="And before entering, check the reward against the risk. If the stop is far "
                                      "away compared with the target, skip it."),
                     dict(upto=4, note="Close above the rim, stop below the handle.",
                          say="A small, tight handle helps here. It keeps the stop close to the entry, which keeps "
                              "the position size sensible."),
                 ]),
            dict(id="measure", chapter="The measured move", kind="pattern", noise=0.012, path=_CUP_PATH,
                 marks=_CUP_MARKS + [
                     dict(kind="measure", x=14, y0=0.75, y1=0.45, label="DEPTH", color="muted", phase=2),
                     dict(kind="measure", x=37, y0=0.75, y1=1.05, label="SAME DEPTH", phase=3),
                     dict(kind="hline", y=1.05, x0=30, label="ROUGH TARGET", color="target", dashed=True,
                          phase=3)],
                 segs=[
                     dict(upto=29, phase=2, label="MEASURE THE CUP",
                          say="The measured move works like the others in this series. Measure the depth of the cup, "
                              "from the rim down to the bottom."),
                     dict(upto=31, phase=3, label="PROJECT IT",
                          say="Then project that same distance up from the rim, where the breakout happens."),
                     dict(upto=42, phase=3, label="A ROUGH GUIDE",
                          say="In this illustrative example, price got there. Real moves often stop short, so many "
                              "traders take some profit earlier and treat the full target as a rough guide only."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.012,
                 path=[[0, 0.48]] + _CUP + [[26, 0.675], [27, 0.70], [28, 0.66], [31, 0.83], [33, 0.755],
                                            [40, 1.06], [42, 1.0]],
                 panel=["Rim 50, bottom 40", "Handle low 47", "Buy 50, stop 46", "Target 60", "Result"],
                 marks=[dict(kind="hline", y=0.75, x0=3, label="RIM 50", phase=1),
                        dict(kind="point", at=14, where="low", label="40", phase=1),
                        dict(kind="point", at=28, where="low", label="47", phase=2),
                        dict(kind="hline", y=0.63, x0=29, x1=42, label="STOP 46", color="stop", phase=3),
                        dict(kind="measure", x=16.5, y0=0.75, y1=0.45, label="10", color="muted", phase=4),
                        dict(kind="hline", y=1.05, x0=29, label="TARGET 60", color="target", phase=4)],
                 segs=[
                     dict(upto=25, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers, not a real trade. The rim is "
                              "at 50, and the bottom of the cup is at 40."),
                     dict(upto=29, phase=2, step=1,
                          say="The handle dips to 47. That's in the upper third of the cup, which many traders like "
                              "to see."),
                     dict(upto=34, phase=3, step=2,
                          say="Price closes above 50, then comes back to about 50 and holds. A trader buys at 50, "
                              "with the stop at 46, just below the handle low. The risk is 4 per share."),
                     dict(upto=34, phase=3, step=2,
                          say="Risking 200 dollars, the size is 200 divided by 4, which is 50 shares."),
                     dict(upto=34, phase=4, step=3,
                          say="The cup is 50 minus 40, which is 10 deep. Projected up from 50, that gives a rough "
                              "target of 60. A reward of 10 for a risk of 4 is 2.5 R."),
                     dict(upto=43, phase=4, step=4,
                          say="In this example, price reached 60, for a gain of 10 times 50, or 500 dollars. If it had "
                              "fallen back to 46, the loss would have been the planned 200 dollars."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.012,
                 path=[[0, 0.48]] + _CUP + [[26, 0.665], [27, 0.695], [28, 0.65], [30, 0.79], [33, 0.62],
                                            [37, 0.50], [39, 0.53]],
                 marks=[_CUP_MARKS[0],
                     dict(kind="hline", y=0.63, x0=27, x1=39, label="STOP", color="stop", phase=1),
                     dict(kind="arrow", at=30, where="high", text="BREAKS OUT", dx=-8, dy=0.14, color="up",
                          phase=2),
                     dict(kind="arrow", at=33, where="high", text="BELOW THE HANDLE", dx=5, dy=0.06, color="stop",
                          phase=3)],
                 segs=[
                     dict(upto=29, phase=1, label="LOOKS GOOD",
                          say="Now an honest failure. Illustrative again. A rounded cup, a small handle, and a stop "
                              "planned below the handle low."),
                     dict(upto=31, phase=2, label="BREAKOUT",
                          say="A candle closes above the rim, and a trader buys."),
                     dict(upto=34, phase=3, label="FAILED",
                          say="But there's no follow-through. Price slips back under the rim, and then below the "
                              "handle low. The stop is hit."),
                     dict(upto=40, phase=3, label="FAILED",
                          say="Price keeps falling into the cup. A pattern can look perfect and still fail. The "
                              "planned stop keeps that a small, known loss instead of a big one."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with this pattern.", show=None),
                dict(say="One: buying inside the handle, before the rim breaks. That's guessing.",
                     show="1. Buying before the rim breaks"),
                dict(say="Two: calling a sharp V a cup. A V-shaped bounce tells a different story.",
                     show="2. Calling a sharp V a cup"),
                dict(say="Three: accepting a deep handle. If the handle drops far into the cup, the pattern is "
                         "much weaker.", show="3. A handle that's too deep"),
                dict(say="Four: no uptrend before it. Without a trend to continue, it's just a rounded dip.",
                     show="4. No uptrend before the pattern"),
                dict(say="Five: a stop far away, below the whole cup. That makes the risk huge for the same "
                         "target.", show="5. A stop far below the whole cup"),
                dict(say="And six: treating the measured move as a promise, and giving back profits waiting for "
                         "it.", show="6. The target as a promise"),
            ]),
            dict(id="checklist", chapter="A cup and handle checklist", kind="flow",
                 heading="A cup and handle checklist",
                 nodes=[("Uptrend?", "Before the cup"), ("Rounded?", "U, not V"), ("Handle?", "Small, near the rim"),
                        ("Close above?", "Not just a wick"), ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, was there an uptrend before the cup, or a "
                                      "downtrend for the inverse?"),
                     dict(upto=1, say="Second, is the cup rounded, a U rather than a sharp V?"),
                     dict(upto=2, say="Third, is the handle small and short, and does it stay near the rim?"),
                     dict(upto=3, say="Fourth, has a candle actually closed above the rim, not just poked a wick "
                                      "through it?"),
                     dict(upto=4, say="And fifth, is your plan ready: break or retest entry, a stop below the handle, "
                                      "a position size, and a rough target worth the risk?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, there's no trade yet. Flip every step for the inverse pattern."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="What is the small dip on the right, just under the rim?",
                          options=["The handle", "The cup", "The rim"], answer=0,
                          pattern=dict(path=_CUP_PATH, noise=0.012, upto=29, phase=1, reveal_upto=29, reveal_phase=2,
                                       marks=[dict(kind="hline", y=0.75, x0=3, label="RIM", phase=1),
                                              dict(kind="text", x=26.5, y=0.56, text="HANDLE", color="level",
                                                   phase=2)])),
                     dict(text="Which pattern is this?",
                          options=["A cup and handle", "An inverse cup and handle", "A double bottom"], answer=1,
                          pattern=dict(path=_CUP_PATH, dir="bear", noise=0.012, upto=31, phase=1, reveal_upto=31,
                                       reveal_phase=1,
                                       marks=[dict(kind="hline", y=0.75, x0=3, label="RIM", phase=1)])),
                     dict(text="Rim 50, cup bottom 40, breakout at 50. The rough target is\u2026",
                          options=["60", "50", "45"], answer=0, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. What is the small dip on the right, just under the rim? A, the "
                             "handle. B, the cup. Or C, the rim.",
                          "The answer is A, the handle.",
                          "The handle is a small, quiet pullback just under the rim, after the cup is complete.") +
                       _q(1, "Question two. Which pattern is this? A, a cup and handle. B, an inverse cup and handle. "
                             "Or C, a double bottom.",
                          "The answer is B, an inverse cup and handle.",
                          "A rounded hump, a small bounce above the low, and then a close below the rim. It's the "
                          "cup and handle upside down.") +
                       _q(2, "Question three. These are example numbers. The rim is at 50, the bottom of the cup is "
                             "at 40, and price breaks out at 50. What is the rough target? A, 60. B, 50. Or C, 45.",
                          "The answer is A, 60.",
                          "The cup is 50 minus 40, which is 10 deep. Added to the rim at 50, that's 60. A rough "
                          "guide, not a promise.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A cup and handle is a rounded U-shaped dip, back to the rim, then a small handle just "
                         "under it.", show="A rounded cup, a rim, a small handle"),
                dict(say="It's complete on a close above the rim. Volume often fades into the cup, rises on the "
                         "right side, and jumps on the breakout.", show="Complete on a close above the rim"),
                dict(say="The inverse is the same shape upside down, and completes on a close below the rim.",
                     show="Inverse: the mirror image"),
                dict(say="Traders enter on the break or the retest, with the stop below the handle.",
                     show="Stop below the handle"),
                dict(say="The cup's depth gives a rough target. Patterns fail, so plan the stop first.",
                     show="Depth = rough target. Plan the stop first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn rounding tops and rounding bottoms, the "
                         "slowest turns on the chart.", show="Next: Rounding Tops and Bottoms"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding three cups with handles "
                         "on past charts, and checking where each handle sat.", show="Practice: find 3 cups"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-21  (topics 196, 197)
    "b21_rounding_tops_bottoms": dict(
        code="B-21", track="B", topics=[196, 197], playlist=PRICE_ACTION,
        title="Rounding Tops and Bottoms",
        titles=["Rounding Bottom and Rounding Top Patterns Explained for Beginners",
                "How to Trade Rounding Bottoms and Rounding Tops (Full Price Action Lesson)",
                "Saucer Bottom vs Rounding Top: Slow Reversals, Volume and Honest Failures"],
        thumb=("ROUNDING", "TOPS AND", "BOTTOMS"), thumb_tag="FULL LESSON",
        thumb_setup="sr_flip", panel_tag="PRICE ACTION\nlesson 21",
        level="Price Action Masterclass - lesson 21", seo_setup="sr_flip",
        extra_tags=["rounding bottom", "rounding top", "saucer bottom", "saucer pattern", "reversal patterns",
                    "rounding bottom pattern", "chart patterns for beginners", "price action for beginners"],
        hashtags=["#roundingbottom", "#chartpatterns", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 21 of the Price Action Masterclass. Learn the rounding bottom, also called a saucer, and "
                 "the rounding top: slow, gradual turns that can take a long time to form. See how they differ "
                 "from a cup and handle and a sharp V, what volume can add, how traders wait for the close beyond "
                 "the key level, where the stop goes, and why the measured move is only a rough guide. Includes a "
                 "worked example with example numbers, an honest failed pattern, a checklist and a quiz."),
        objectives=["What rounding bottoms and rounding tops are",
                    "How they differ from a cup and handle and a V",
                    "Volume as a clue during a slow turn",
                    "Why patience matters with slow patterns",
                    "Entry, stop, target and a worked example",
                    "A failed pattern, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="THE SLOWEST TURN", noise=0.012,
                 path=_RB_PATH, marks=_RB_MARKS,
                 segs=[
                     dict(upto=16, phase=0,
                          say="Some turns on a chart are sudden. This one isn't. Price falls, but the drops get "
                              "smaller and smaller, until it barely moves at all."),
                     dict(upto=29, phase=1,
                          say="Then, just as slowly, it starts to climb, curving back up toward where the slide "
                              "began. Traders call this a rounding bottom, or a saucer."),
                     dict(upto=42, phase=1,
                          say="In this lesson you'll learn rounding bottoms and rounding tops, how to tell them "
                              "apart from similar shapes, how to trade them patiently, and how they fail."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a rounding bottom and a rounding top are.", show="Rounding bottoms and tops"),
                dict(say="Second, how they differ from the cup and handle, and from a sharp V-shaped turn.",
                     show="Rounding vs cup and handle vs V"),
                dict(say="Then volume clues, and why patience matters so much with slow patterns.",
                     show="Volume, and patience"),
                dict(say="After that, the entry, the stop, the target, and a worked example with example numbers.",
                     show="Entry, stop, target, with example numbers"),
                dict(say="And finally, a pattern that fails, common mistakes, a checklist, and a quiz.",
                     show="A failed pattern, a checklist, and a quiz"),
            ]),
            dict(id="what", chapter="What is a rounding bottom?", kind="cards", heading="What is a rounding bottom?",
                 segs=[
                     dict(say="Let's start with the definition.", show=None),
                     dict(say="A rounding bottom is a slow, gradual turn from a downtrend to an uptrend. On the chart "
                              "it looks like a saucer or a wide bowl.", show="ROUNDING BOTTOM: a slow, saucer turn"),
                     dict(say="The story is a gradual handover. Sellers slowly lose interest, price goes quiet near "
                              "the bottom, and then buyers slowly take over.",
                          show="Sellers fade, it goes quiet, buyers return"),
                     dict(say="The key level is the high where the rounding began, on the left side. That's the "
                              "resistance price has to get back above.",
                          show="Key level: where the slide began"),
                     dict(say="A rounding top is the mirror image: a slow arc from an uptrend to a downtrend, with "
                              "the key level at the low where it began.",
                          show="ROUNDING TOP: the slow turn from up to down"),
                     dict(say="As with every pattern in this series, the shape alone isn't enough. It completes when "
                              "price closes beyond the key level.", show="Complete on a close beyond the key level"),
                     dict(say="Some traders draw a curved line along the lows to see the shape more clearly. That's "
                              "fine as a visual aid, but the trade decisions still come from the flat key level.",
                          show="A curve helps you see it. The level decides."),
                 ]),
            dict(id="anatomy", chapter="Step by step", kind="pattern", noise=0.012, volume=True, path=_RB_PATH,
                 vol=_RB_VOL, panel=["Downtrend", "Slowing down", "Quiet bottom", "Slow climb", "Close above"],
                 marks=[dict(_RB_MARKS[0], phase=2), dict(_RB_MARKS[1], phase=3),
                        dict(kind="arrow", at=30, where="high", text="CLOSE ABOVE", dx=-8, dy=0.12, color="up",
                             phase=5)],
                 segs=[
                     dict(upto=4, phase=1,
                          say="Let's build one. This is an illustrative example, not a real market. First, a "
                              "downtrend, on heavy volume."),
                     dict(upto=11, phase=2,
                          say="Then the drops start to shrink. Each candle moves less than the one before. Mark the "
                              "level where the slide began. That's the resistance to watch."),
                     dict(upto=20, phase=3,
                          say="Near the bottom, price goes quiet. Small candles, little volume. Neither side is "
                              "doing much. This part can last a long time."),
                     dict(upto=29, phase=4,
                          say="Then price starts to climb, slowly at first, and volume grows with it. The right "
                              "side of the saucer mirrors the left."),
                     dict(upto=31, phase=5,
                          say="Finally, a candle closes above the resistance, on a jump in volume. Now the rounding "
                              "bottom is complete."),
                     dict(upto=42, phase=5,
                          say="Here, price retests the old resistance from above and moves higher. As always, that "
                              "retest is common, but it doesn't always happen."),
                 ]),
            dict(id="volume", chapter="Volume clues", kind="cards", heading="Volume clues", segs=[
                dict(say="Volume is one of the most useful clues with rounding patterns.", show=None),
                dict(say="In the classic description, the volume bars draw their own bowl. Heavier at the start, "
                         "very light at the bottom, and heavier again on the way back up.",
                     show="Volume often forms its own bowl"),
                dict(say="Light volume at the bottom shows the selling has dried up. Nobody is in a hurry.",
                     show="Light volume at the bottom = selling dried up"),
                dict(say="Rising volume on the right side suggests buyers are slowly returning.",
                     show="Rising volume on the right side"),
                dict(say="And a jump in volume on the break above the key level makes the break more convincing.",
                     show="A jump in volume on the breakout"),
                dict(say="For a rounding top, many traders watch for the same story flipped: activity fading at "
                         "the top, then picking up as price rolls over. But volume is a clue, not a rule.",
                     show="A clue, not a rule"),
            ]),
            dict(id="top", chapter="The rounding top", kind="pattern", dir="bear", noise=0.012, volume=True,
                 path=_RB_PATH, vol=_RB_VOL, marks=[_RB_MARKS[0], dict(_RB_MARKS[1], y=0.55),
                     dict(kind="arrow", at=30, where="high", text="CLOSE BELOW", dx=-8, dy=0.12, color="down",
                          phase=2)],
                 segs=[
                     dict(upto=29, phase=1, label="A SLOW ARC",
                          say="Here's the rounding top. After an uptrend, the rallies get smaller, price goes quiet "
                              "at the top, and then it slowly starts to slide."),
                     dict(upto=29, phase=1, label="THE KEY LEVEL",
                          say="The key level is the low where the arc began. Buyers have defended it so far."),
                     dict(upto=31, phase=2, label="CLOSE BELOW",
                          say="When a candle closes below that level, the rounding top is complete, and the trend "
                              "may be turning down."),
                     dict(upto=42, phase=2, label="FOLLOW-THROUGH",
                          say="In this illustrative example, the fall continued after a retest from below. Rounding "
                              "tops can be harder to spot in real time, because the slow turn looks like a calm "
                              "pause at first."),
                 ]),
            dict(id="compare", chapter="Rounding, cup or V?", kind="compare", heading="Rounding, cup or V?",
                 cols=["", "Rounding bottom", "Cup and handle", "V-shaped turn"],
                 rows=[["Shape", "A wide, slow saucer", "A U, then a handle", "A sharp point"],
                       ["Trend before", "Usually down", "Usually up", "Either"],
                       ["Usual role", "A reversal", "A continuation", "A fast reversal"],
                       ["Speed", "Slow", "Medium", "Fast"],
                       ["Key level", "Where the slide began", "The rim", "Often unclear"]],
                 segs=[
                     dict(rows=0, say="These three shapes can look alike, so let's compare them."),
                     dict(rows=1, say="A rounding bottom is a wide, slow saucer. A cup and handle is a U with a small "
                                      "handle on the right. A V-shaped turn is a sharp point."),
                     dict(rows=2, say="A rounding bottom usually comes after a downtrend. A cup and handle usually "
                                      "forms during an uptrend."),
                     dict(rows=3, say="So a rounding bottom is usually read as a reversal, and a cup and handle as a "
                                      "continuation. A V is a fast reversal, which we'll cover in a later lesson."),
                     dict(rows=4, say="The rounding bottom is the slowest of the three. It can take many candles, "
                                      "and on daily or weekly charts, a long time."),
                     dict(rows=5, say="And each has a key level to watch. For a V, the level is often unclear, which "
                                      "is one reason sharp turns are harder to trade."),
                 ]),
            dict(id="patience", chapter="Slow turns need patience", kind="cards",
                 heading="Slow turns need patience", segs=[
                     dict(say="Rounding patterns test your patience more than any other pattern in this series.",
                          show=None),
                     dict(say="You can't know where the bottom is while it's happening. The quiet middle part often "
                              "looks like nothing at all.", show="You can't see the bottom in real time"),
                     dict(say="Many traders try to buy the lowest point, and end up buying several times as price "
                              "drifts lower. Waiting for the key level avoids that guesswork.",
                          show="Don't try to buy the exact low"),
                     dict(say="These patterns are often clearer on higher timeframes, like daily or weekly charts, "
                              "where the slow turn has room to show itself.",
                          show="Often clearer on higher timeframes"),
                     dict(say="And because they're slow, the right side can stall and roll over before it reaches "
                              "the key level. A saucer is not complete until the close above.",
                          show="It can still roll over before the level"),
                     dict(say="A practical tip: set a price alert just beyond the key level, and then step away. You "
                              "don't need to watch every quiet candle in the middle of the saucer.",
                          show="Set an alert at the level, then wait"),
                 ]),
            dict(id="entries", chapter="Entry and stop", kind="flow", heading="Entry and stop",
                 nodes=[("Mark level", "Where it began"), ("Wait", "Close beyond it"), ("Enter", "Break or retest"),
                        ("Stop", "Beyond a swing"), ("Target", "Depth, or R")],
                 segs=[
                     dict(upto=0, say="Here's a simple way traders approach it. First, mark the key level, where the "
                                      "slow slide began."),
                     dict(upto=1, say="Second, wait for a candle to close beyond that level. Not inside the saucer, "
                                      "not at the bottom."),
                     dict(upto=2, say="Third, enter on that close, or wait for a retest of the level from the other "
                                      "side."),
                     dict(upto=3, say="Fourth, place the stop beyond a recent swing on the right side of the saucer. "
                                      "A stop below the whole bowl is usually far too wide."),
                     dict(upto=4, say="Fifth, the target. Some traders use the depth of the saucer as a rough guide, "
                                      "others a simple R multiple. Either way, plan it before you enter."),
                     dict(upto=4, note="Wait for the close beyond the level.",
                          say="The waiting is the strategy. With slow patterns, the trade only starts at the very "
                              "end."),
                 ]),
            dict(id="measure", chapter="The measured move", kind="pattern", noise=0.012, path=_RB_PATH,
                 marks=_RB_MARKS + [
                     dict(kind="measure", x=10, y0=0.68, y1=0.36, label="DEPTH", color="muted", phase=2),
                     dict(kind="measure", x=36, y0=0.68, y1=1.00, label="SAME DEPTH", phase=3),
                     dict(kind="hline", y=1.00, x0=30, label="ROUGH TARGET", color="target", dashed=True,
                          phase=3)],
                 segs=[
                     dict(upto=29, phase=2, label="MEASURE THE DEPTH",
                          say="The measured move for a rounding bottom uses the depth of the saucer, from the key "
                              "level down to the lowest point."),
                     dict(upto=31, phase=3, label="PROJECT IT",
                          say="Then project that same distance up from the key level after the breakout."),
                     dict(upto=42, phase=3, label="IT STOPPED SHORT",
                          say="Look at this illustrative example. Price rallied nicely, but stopped short of the "
                              "measured target. That's very common, which is why many traders take profit at a "
                              "closer, planned level."),
                     dict(upto=42, phase=3, label="IT STOPPED SHORT",
                          say="Deep, slow saucers can give very large measured targets. Check the chart to the left "
                              "for old support and resistance levels along the way, because price often reacts there "
                              "first."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.012,
                 path=[[0, 0.86], [3, 0.68]] + _SAUCER[:7] + [[21, 0.43], [23, 0.52], [25, 0.665], [27, 0.64],
                                                             [29, 0.68], [30, 0.72], [32, 0.80], [34, 0.75],
                                                             [39, 0.97], [41, 0.92]],
                 panel=["Level 30, low 22", "Swing low 29", "Buy 31, stop 28", "2R target 37", "Result"],
                 marks=[dict(kind="hline", y=0.68, x0=2.5, label="LEVEL 30", phase=1),
                        dict(kind="point", at=16, where="low", label="22", phase=1),
                        dict(kind="point", at=27, where="low", label="29", phase=2),
                        dict(kind="hline", y=0.72, x0=29, x1=41, label="BUY 31", color="entry", phase=3),
                        dict(kind="hline", y=0.60, x0=29, x1=41, label="STOP 28", color="stop", phase=3),
                        dict(kind="hline", y=0.96, x0=29, x1=41, label="TARGET 37", color="target", phase=4)],
                 segs=[
                     dict(upto=26, phase=1, step=0,
                          say="Now example numbers on a rounding bottom. These are made-up teaching numbers, not a "
                              "real trade. The key level is 30, and the lowest point of the saucer is 22."),
                     dict(upto=29, phase=2, step=1,
                          say="On the right side, price makes a small swing low at 29, just under the level."),
                     dict(upto=31, phase=3, step=2,
                          say="Then a candle closes above the level, at 31, and a trader buys on that close. The stop "
                              "goes at 28, below the swing low. The risk is 31 minus 28, which is 3 per share."),
                     dict(upto=31, phase=3, step=2,
                          say="Risking 150 dollars, the size is 150 divided by 3, which is 50 shares."),
                     dict(upto=31, phase=4, step=3,
                          say="This trader takes a two R target: 31 plus twice 3, which is 37. The full measured move "
                              "would be 30 plus the depth of 8, or 38, a little further."),
                     dict(upto=42, phase=4, step=4,
                          say="In this example, price reached 37, for a gain of 6 times 50, or 300 dollars. If it had "
                              "dropped back to 28, the loss would have been the planned 150 dollars."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.012,
                 path=[[0, 0.86], [3, 0.68]] + _SAUCER[:7] + [[21, 0.43], [23, 0.52], [25, 0.62], [27, 0.58],
                                                             [29, 0.68], [31, 0.74], [34, 0.54], [38, 0.45],
                                                             [40, 0.48]],
                 marks=[_RB_MARKS[0],
                        dict(kind="hline", y=0.56, x0=26, x1=40, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=31, where="high", text="CLOSES ABOVE", dx=-8, dy=0.12, color="up",
                             phase=2),
                        dict(kind="arrow", at=34, where="low", text="STOP HIT", dx=3, dy=0.18, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=29, phase=1, label="A NICE SAUCER",
                          say="Now an honest failure. Illustrative again. A slow, neat saucer, curving back up to the "
                              "key level."),
                     dict(upto=32, phase=2, label="BREAKOUT",
                          say="A candle closes above the level, and a trader buys, with the stop below the last "
                              "swing on the right side."),
                     dict(upto=35, phase=3, label="FAILED",
                          say="But the buyers can't hold it. Price slips back below the level, and then through the "
                              "stop."),
                     dict(upto=41, phase=3, label="FAILED",
                          say="The slow turn simply wasn't finished, and price fell back into the saucer. A planned "
                              "stop turns that into a small, known loss. Many traders would only look again after a "
                              "new, clean break."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with rounding patterns.", show=None),
                dict(say="One: trying to buy the exact bottom of the saucer. Nobody can see it in real time.",
                     show="1. Trying to buy the exact bottom"),
                dict(say="Two: calling any slow drift a rounding bottom. It needs a downtrend before it, and a "
                         "clear turn.", show="2. Calling every drift a saucer"),
                dict(say="Three: entering before the close beyond the key level.",
                     show="3. Entering before the key level breaks"),
                dict(say="Four: putting the stop below the whole saucer, which makes the risk huge.",
                     show="4. A stop below the whole saucer"),
                dict(say="Five: running out of patience and forcing a trade in the quiet middle part.",
                     show="5. Forcing trades in the quiet middle"),
                dict(say="And six: treating the measured move as a promise. As you saw, price often stops short.",
                     show="6. The target as a promise"),
            ]),
            dict(id="checklist", chapter="A rounding checklist", kind="flow", heading="A rounding checklist",
                 nodes=[("Trend?", "Down before a bottom"), ("Slow turn?", "Saucer, not V"),
                        ("Key level?", "Marked in advance"), ("Close beyond?", "A real close"),
                        ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, was there a clear trend before the pattern? "
                                      "Down before a rounding bottom, up before a rounding top."),
                     dict(upto=1, say="Second, is it really a slow, rounded turn, not a sharp V?"),
                     dict(upto=2, say="Third, have you marked the key level where the turn began?"),
                     dict(upto=3, say="Fourth, has a candle actually closed beyond that level?"),
                     dict(upto=4, say="And fifth, is your plan ready: a stop beyond a recent swing, a size, and a "
                                      "target worth the risk?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, there's no trade yet. Slow patterns reward slow, patient "
                              "traders."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A slow, saucer-shaped turn after a downtrend. What is it?",
                          options=["A rounding bottom", "A rounding top", "A bear flag"], answer=0,
                          pattern=dict(path=_RB_PATH, noise=0.012, upto=29, phase=1, reveal_upto=29,
                                       reveal_phase=1, marks=_RB_MARKS)),
                     dict(text="Which pattern is this?",
                          options=["A rounding bottom", "A rounding top", "A cup and handle"], answer=1,
                          pattern=dict(path=_RB_PATH, dir="bear", noise=0.012, upto=31, phase=1, reveal_upto=31,
                                       reveal_phase=1, marks=[_RB_MARKS[0], dict(_RB_MARKS[1], y=0.55)])),
                     dict(text="What completes this rounding bottom?",
                          options=["A close above the key level", "The lowest candle", "Any green candle"],
                          answer=0,
                          pattern=dict(path=_RB_PATH, noise=0.012, upto=29, phase=1, reveal_upto=31, reveal_phase=2,
                                       marks=_RB_MARKS[:1] + [
                                           dict(kind="arrow", at=30, where="high", text="CLOSE ABOVE", dx=-8,
                                                dy=0.12, color="up", phase=2)])),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A slow, saucer-shaped turn after a downtrend. What is it? A, a "
                             "rounding bottom. B, a rounding top. Or C, a bear flag.",
                          "The answer is A, a rounding bottom.",
                          "A slow, rounded turn from down to up, like a saucer, is a rounding bottom.") +
                       _q(1, "Question two. Which pattern is this? A, a rounding bottom. B, a rounding top. Or C, a "
                             "cup and handle.",
                          "The answer is B, a rounding top.",
                          "A slow arc from up to down, and a close below the level where it began. That's a "
                          "rounding top.") +
                       _q(2, "Question three. What completes this rounding bottom? A, a close above the key level. B, "
                             "the lowest candle. Or C, any green candle.",
                          "The answer is A, a close above the key level.",
                          "Nobody can see the bottom in real time. The close above the level where the slide began "
                          "is what completes the pattern.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A rounding bottom is a slow saucer turn from down to up. A rounding top is the slow turn "
                         "from up to down.", show="Slow saucer turns, up or down"),
                dict(say="The key level is where the turn began. The pattern completes on a close beyond it.",
                     show="Complete on a close beyond the key level"),
                dict(say="Volume often draws its own bowl: heavy, quiet, then heavy again.",
                     show="Volume: heavy, quiet, heavy again"),
                dict(say="Don't guess the bottom. Wait for the level, and keep the stop beyond a recent swing.",
                     show="Don't guess the bottom. Wait."),
                dict(say="The measured move is rough, and often falls short. Slow patterns can still fail.",
                     show="Rough targets. Patterns still fail."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn broadening formations and diamonds.",
                     show="Next: Broadening Formations and Diamonds"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding two rounding bottoms and "
                         "two rounding tops on daily or weekly charts.", show="Practice: 2 bottoms, 2 tops"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
}
