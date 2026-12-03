"""lessons_part_b2.py - B-10 to B-15 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

# ---------------------------------------------------------------- shared pattern shapes (bull versions)
# B-10: an uptrend that shifts down (higher high, higher low, lower high, then a break of the last higher low)
_MSS_PATH = [[0, 0.18], [5, 0.45], [9, 0.33], [15, 0.72], [20, 0.52], [25, 0.64], [30, 0.36], [33, 0.46],
             [38, 0.22]]
# B-10: big external swings with smaller internal swings inside the pullback
_INT_EXT_PATH = [[0, 0.15], [6, 0.45], [10, 0.32], [17, 0.72], [20, 0.57], [22, 0.65], [25, 0.50], [27, 0.59],
                 [30, 0.45], [33, 0.63], [35, 0.59], [40, 0.84]]
# B-11: an uptrend whose last pullback is a small downtrend on the lower timeframe (show it with agg=4 too)
_MTF_PATH = [[0, 0.12], [7, 0.38], [11, 0.30], [20, 0.62], [25, 0.50], [32, 0.84], [35, 0.70], [37, 0.77],
             [40, 0.66], [42, 0.71], [45, 0.60], [48, 0.78], [50, 0.70], [56, 0.96]]
# B-12: uptrend with a clear higher low (the invalidation point), then continuation
_INV_PATH = [[0, 0.20], [6, 0.48], [10, 0.36], [17, 0.70], [22, 0.50], [26, 0.62], [30, 0.56], [36, 0.85]]
# B-12: a gap up (candle 17) that later fills back to the prior close (0.50)
_GAP_FILL_PATH = [[0, 0.30], [8, 0.45], [12, 0.38], [16, 0.50], [17, 0.70, "gap"], [20, 0.78], [27, 0.50],
                  [31, 0.62]]
# B-12: a breakaway gap up (candle 17) that never fills
_GAP_NOFILL_PATH = [[0, 0.25], [8, 0.40], [12, 0.33], [16, 0.42], [17, 0.62, "gap"], [21, 0.72], [24, 0.64],
                    [30, 0.88], [33, 0.80], [38, 0.95]]
# B-13: double top (dir="bear" gives the double bottom). Tops at 10 and 20, neckline 0.55, retest at 27,
# measured move 0.78 - 0.55 = 0.23 -> rough target 0.32 (reached at 33)
_DT_PATH = [[0, 0.22], [10, 0.78], [15, 0.55], [20, 0.77], [24, 0.49], [27, 0.555], [33, 0.30], [36, 0.36]]
_DT_VOL = [[10, 1.5], [20, 0.5], [23, 2.2], [24, 1.8]]
# B-14: triple top (dir="bear" gives the triple bottom). Tops at 8, 17, 26; neckline ~0.555; retest at 33;
# height ~0.215 -> rough target 0.34 (reached at 39)
_TT_PATH = [[0, 0.20], [8, 0.76], [12, 0.56], [17, 0.77], [21, 0.55], [26, 0.76], [30, 0.48], [33, 0.545],
            [39, 0.28]]
_TT_VOL = [[8, 1.5], [17, 1.1], [26, 0.5], [29, 1.6], [30, 2.2]]
# B-15: head and shoulders (dir="bear" gives the inverse). LS 8, head 19, RS 29; neckline through the lows at
# 12 (0.50) and 24 (0.52) -> 0.4933 at x=8, 0.5467 at x=40; retest at 36; height 0.82 - 0.512 = 0.308 ->
# rough target about 0.225 (reached at 42)
_HS_PATH = [[0, 0.20], [8, 0.64], [12, 0.50], [19, 0.82], [24, 0.52], [29, 0.66], [33, 0.44], [36, 0.535],
            [42, 0.19]]
_HS_VOL = [[8, 1.4], [19, 1.1], [29, 0.5], [31, 1.8], [32, 2.2]]

LESSONS = {
    # ------------------------------------------------------------------ B-10  (topics 231, 232)
    "b10_structure_shift_internal_external": dict(
        code="B-10", track="B", topics=[231, 232], playlist=PRICE_ACTION,
        title="Market Structure Shift: Internal vs External",
        titles=["Market Structure Shift Explained: Internal vs External Structure",
                "Internal vs External Market Structure (Full Price Action Lesson)",
                "What Is a Market Structure Shift? Big Swings, Small Swings and Honest Examples"],
        thumb=("STRUCTURE", "SHIFT", "INT vs EXT"), thumb_tag="FULL LESSON",
        thumb_setup="structure", panel_tag="PRICE ACTION\nlesson 10",
        level="Price Action Masterclass - lesson 10", seo_setup="structure",
        extra_tags=["market structure shift", "internal vs external structure", "internal structure",
                    "external structure", "MSS trading", "change of character", "break of structure",
                    "smart money concepts for beginners", "price action for beginners"],
        hashtags=["#marketstructure", "#priceaction", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 10 of the Price Action Masterclass. Learn what a market structure shift is, how it "
                 "relates to break of structure and change of character, and the difference between external "
                 "structure (the big swings) and internal structure (the smaller swings inside them). Includes "
                 "chart examples, a worked example with example numbers, an honest failed shift, a practice "
                 "routine and a quiz."),
        objectives=["What a market structure shift is",
                    "How it relates to BOS and CHoCH, and why names vary",
                    "External structure: the big swings",
                    "Internal structure: the smaller swings inside them",
                    "A worked example with example numbers",
                    "A failed shift, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="WHEN THE TREND SHIFTS", noise=0.025,
                 path=_MSS_PATH,
                 marks=[dict(kind="hline", y=0.52, x0=19, label="LAST HIGHER LOW", dashed=True, phase=2),
                        dict(kind="arrow", at=30, where="low", text="SHIFT", dx=4, dy=0.18, color="down",
                             phase=3)],
                 segs=[
                     dict(upto=20, phase=1,
                          say="A trend can look healthy for a long time, and then, in just a few candles, the "
                              "picture changes. Learning to spot that moment is a big step in reading price."),
                     dict(upto=26, phase=2,
                          say="Here price was making higher highs and higher lows. Then it failed to make a new "
                              "high. Now everyone is watching the last higher low."),
                     dict(upto=39, phase=3,
                          say="When price breaks it, many traders call that a market structure shift. In this "
                              "lesson you'll learn what that means, and how big swings and small swings tell "
                              "different stories."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, a quick recap of structure, and what a market structure shift actually is.",
                     show="What a market structure shift is"),
                dict(say="Second, how it relates to break of structure and change of character, and why traders "
                         "use different names for the same idea.", show="Shift vs BOS vs CHoCH, and the names"),
                dict(say="Then the big idea of this lesson: external structure, the big swings, and internal "
                         "structure, the smaller swings inside them.", show="External vs internal structure"),
                dict(say="We'll walk through a worked example with example numbers.",
                     show="A worked example with numbers"),
                dict(say="And finally, an honest failed shift, common mistakes, a practice routine and a quiz.",
                     show="A failed shift, mistakes, and a quiz"),
            ]),
            dict(id="recap", chapter="Quick recap: structure", kind="cards", heading="Quick recap: structure",
                 segs=[
                     dict(say="Let's quickly connect this to what you already know.", show=None),
                     dict(say="In the market structure lesson, you learned that an uptrend makes higher highs and "
                              "higher lows, and a downtrend makes lower highs and lower lows.",
                          show="Up: higher highs + higher lows"),
                     dict(say="A swing high is a peak with lower candles on both sides. A swing low is a dip with "
                              "higher candles on both sides.", show="Swings: peaks and dips"),
                     dict(say="In the last lesson, a break of structure, or BOS, was price breaking a swing in "
                              "the same direction as the trend. It says the trend is continuing.",
                          show="BOS: a break WITH the trend"),
                     dict(say="A change of character, or CHoCH, was the first break against the trend. It's an "
                              "early warning that the trend may be turning.", show="CHoCH: the first break AGAINST it"),
                     dict(say="Today we build on both ideas, and add one more question: which swings are we "
                              "actually looking at?", show="New question: which swings count?"),
                 ]),
            dict(id="what", chapter="What is a structure shift?", kind="cards",
                 heading="What is a structure shift?", segs=[
                     dict(say="So what is a market structure shift?", show=None),
                     dict(say="A market structure shift, often shortened to MSS, is the moment the pattern of "
                              "highs and lows flips from one direction to the other.",
                          show="MSS: the swing pattern flips direction"),
                     dict(say="In an uptrend, it usually means price makes a lower high, and then closes below "
                              "the last higher low.", show="Up to down: lower high, then a close below the HL"),
                     dict(say="In a downtrend it's the mirror: a higher low, and then a close above the last "
                              "lower high.", show="Down to up: higher low, then a close above the LH"),
                     dict(say="Many traders also want to see strength in the break, meaning large candles that "
                              "close clearly beyond the level, not just a thin wick poking through.",
                          show="A strong close, not just a wick"),
                     dict(say="A shift is a warning, not a promise. It tells you the old trend is in trouble. It "
                              "doesn't tell you how far the new move will go.", show="A warning, not a promise"),
                 ]),
            dict(id="example", chapter="A shift on the chart", kind="pattern", noise=0.025, path=_MSS_PATH,
                 panel=["Higher high", "Higher low", "Lower high", "Break of the HL", "Lower high again"],
                 marks=[dict(kind="point", at=15, where="high", label="HH", phase=1),
                        dict(kind="point", at=20, where="low", label="HL", phase=2),
                        dict(kind="hline", y=0.52, x0=19, label="LAST HL", dashed=True, phase=2),
                        dict(kind="point", at=25, where="high", label="LH", color="down", phase=3),
                        dict(kind="arrow", at=30, where="low", text="SHIFT", dx=4, dy=0.18, color="down",
                             phase=4),
                        dict(kind="point", at=33, where="high", color="down", phase=5)],
                 segs=[
                     dict(upto=16, phase=1,
                          say="Let's watch a shift happen, step by step. This is an illustrative example, not a "
                              "real market. Price is rising, and it has just made a new higher high."),
                     dict(upto=21, phase=2,
                          say="It pulls back and holds above the previous low. That's a higher low, and the "
                              "uptrend is still in good shape. We mark that low with a dashed line."),
                     dict(upto=26, phase=3,
                          say="Now the next rally stalls below the last high. That's a lower high. On its own "
                              "it's only a hint that buyers are getting tired."),
                     dict(upto=31, phase=4,
                          say="Then sellers push price down, and candles close below the last higher low. The "
                              "pattern of higher lows is broken. That's the market structure shift."),
                     dict(upto=39, phase=5,
                          say="Price bounces, makes another lower high, and falls again. Now we have lower highs "
                              "and lower lows, which is the start of a downtrend."),
                 ]),
            dict(id="names", chapter="BOS, CHoCH, MSS: the names", kind="compare",
                 heading="BOS, CHoCH, MSS: the names",
                 cols=["", "What it usually means", "What it tells you"],
                 rows=[["BOS", "A break WITH the trend", "The trend continues"],
                       ["CHoCH", "The first break AGAINST it", "An early warning"],
                       ["MSS", "The swing pattern flips", "The trend may be turning"],
                       ["Reversal", "A new trend is in place", "Confirmed after more swings"]],
                 segs=[
                     dict(rows=0, say="Different teachers use different names here, and that confuses a lot of "
                                      "beginners. So let's line them up."),
                     dict(rows=1, say="A break of structure is a break with the trend. In an uptrend, a new "
                                      "higher high. It says the trend is continuing."),
                     dict(rows=2, say="A change of character is the first break against the trend. It's an early "
                                      "warning."),
                     dict(rows=3, say="A market structure shift means the swing pattern has flipped. Some "
                                      "traders use it as another name for a change of character. Others only use "
                                      "it when the break comes with strong, fast candles."),
                     dict(rows=4, say="And a full reversal is confirmed later, once the new trend has made a few "
                                      "swings of its own."),
                     dict(rows=4, say="Don't get stuck on the labels. What matters is the question underneath: "
                                      "has price broken a swing that the trend needed to hold?"),
                 ]),
            dict(id="external", chapter="External structure", kind="cards", heading="External structure", segs=[
                dict(say="Now the second big idea of this lesson: external and internal structure.", show=None),
                dict(say="External structure is made of the big, obvious swings, the ones you can see when you "
                         "zoom out. Some traders call it swing structure or major structure.",
                     show="EXTERNAL: the big, obvious swings"),
                dict(say="In an uptrend, the external highs are the peaks that made new highs, and the external "
                         "lows are the lows that started those moves.", show="The swings that made the trend"),
                dict(say="External structure tells you the main trend on the timeframe you're watching. It "
                         "changes slowly, and it matters most.", show="It shows the main trend"),
                dict(say="Think of it like the walls of a house. As long as the walls stand, the house stands, "
                         "even if the furniture inside moves around.", show="Like the walls of a house"),
            ]),
            dict(id="internal", chapter="Internal structure", kind="cards", heading="Internal structure", segs=[
                dict(say="So what's the furniture inside?", show=None),
                dict(say="Internal structure is made of the smaller swings that form inside the big ones. For "
                         "example, the little highs and lows inside a pullback.",
                     show="INTERNAL: the smaller swings inside"),
                dict(say="During a pullback in an uptrend, the internal structure can look like a small "
                         "downtrend, with its own lower highs and lower lows.",
                     show="A pullback can be a small downtrend"),
                dict(say="That doesn't mean the big trend has changed. The big trend only changes if price "
                         "breaks an important external low.", show="The big trend only changes at external swings"),
                dict(say="Internal structure is useful for timing. When the small swings inside a pullback flip "
                         "back up, the pullback may be ending.", show="Internal swings help with timing"),
                dict(say="Methods describe this differently. Some call it minor and major structure, or swing "
                         "and internal structure. The idea is the same.", show="Names vary: minor vs major, etc."),
            ]),
            dict(id="int_ext_chart", chapter="Big swings vs small swings", kind="pattern", noise=0.02,
                 path=_INT_EXT_PATH,
                 marks=[dict(kind="point", at=6, where="high", label="EXT HIGH", phase=1),
                        dict(kind="point", at=10, where="low", label="EXT LOW", phase=1),
                        dict(kind="point", at=17, where="high", label="EXT HIGH", phase=1),
                        dict(kind="point", at=30, where="low", label="EXT LOW", phase=1),
                        dict(kind="point", at=22, where="high", label="int", color="accent", size=600, phase=2),
                        dict(kind="point", at=27, where="high", label="int", color="accent", size=600, phase=2),
                        dict(kind="point", at=25, where="low", label="int", color="accent", size=600, phase=2),
                        dict(kind="hline", y=0.59, x0=28, x1=36, color="accent", dashed=True,
                             label="INTERNAL SHIFT UP", phase=3),
                        dict(kind="hline", y=0.72, x0=16, dashed=True, label="EXTERNAL HIGH", phase=4)],
                 segs=[
                     dict(upto=31, phase=1, label="EXTERNAL SWINGS",
                          say="Here's an illustrative example. The big circles are the external swings. Price "
                              "makes a higher high, then pulls back to a low that is still above the last "
                              "external low."),
                     dict(upto=31, phase=2, label="INTERNAL SWINGS",
                          say="Now look inside that pullback. The small circles show internal swings: lower highs "
                              "and lower lows. Inside the pullback, it looks like a little downtrend."),
                     dict(upto=31, phase=2, label="INTERNAL SWINGS",
                          say="A beginner might panic here and think the trend is over. But no external low has "
                              "broken. The big picture is still an uptrend."),
                     dict(upto=35, phase=3, label="INTERNAL SHIFT",
                          say="Then price closes above the last internal lower high. The small structure has "
                              "shifted back up, which hints that the pullback may be finished."),
                     dict(upto=41, phase=4, label="EXTERNAL BREAK",
                          say="Finally price breaks the external high. That's a break of structure on the big "
                              "swings, and the uptrend continues."),
                 ]),
            dict(id="compare", chapter="Internal vs external", kind="compare", heading="Internal vs external",
                 cols=["", "External structure", "Internal structure"],
                 rows=[["Made of", "The big, obvious swings", "Smaller swings inside them"],
                       ["Shows", "The main trend", "What a pullback is doing"],
                       ["Changes", "Slowly", "Often"],
                       ["A break means", "The trend may be turning", "A pullback may be ending"],
                       ["Best used for", "Direction and bias", "Timing an entry"]],
                 segs=[
                     dict(rows=0, say="Let's put the two side by side."),
                     dict(rows=1, say="External structure is made of the big, obvious swings. Internal structure "
                                      "is made of the smaller swings inside them."),
                     dict(rows=2, say="External shows the main trend. Internal shows what a pullback or a range "
                                      "is doing right now."),
                     dict(rows=3, say="External structure changes slowly. Internal structure changes often, "
                                      "sometimes several times a day on short charts."),
                     dict(rows=4, say="So a break means different things. An external break says the trend may "
                                      "be turning. An internal break inside a pullback says the pullback may be "
                                      "ending."),
                     dict(rows=5, say="That's why many traders use external structure for direction, and "
                                      "internal structure only for timing."),
                 ]),
            dict(id="which", chapter="Which swings count?", kind="flow", heading="Which swings count?",
                 nodes=[("Zoom out", "See the big moves"), ("Mark external", "Highs + lows that broke"),
                        ("Look inside", "Small swings in pullbacks"), ("Pick a rule", "Closes, not wicks"),
                        ("Repeat it", "Same rule every time")],
                 segs=[
                     dict(upto=0, say="Here's a simple way to decide which swings count. First, zoom out until "
                                      "you can see the big moves clearly."),
                     dict(upto=1, say="Second, mark the external swings. In an uptrend, the highs that broke "
                                      "above earlier highs, and the lows those moves started from."),
                     dict(upto=2, say="Third, look inside the pullbacks between them. Those smaller swings are "
                                      "your internal structure."),
                     dict(upto=3, say="Fourth, choose a rule for what counts as a break. Many traders want a "
                                      "candle to close beyond the swing, not just a wick through it."),
                     dict(upto=4, say="Fifth, stay consistent. Use the same rule on every chart, so your notes "
                                      "actually mean something."),
                     dict(upto=4, note="Same chart + same rules = the same swings.",
                          say="If two people use the same clear rules, they should mark mostly the same swings. "
                              "If your swings change every time you look, your rules are too loose."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True,
                 noise=0.02,
                 path=[[0, 0.30], [5, 0.55], [9, 0.45], [15, 0.75], [20, 0.60], [25, 0.70], [29, 0.50],
                       [32, 0.56], [37, 0.22]],
                 panel=["Higher low: 104", "Close: 102", "Stop: 108", "Risk: 6 points",
                        "Target 90 (2R)"],
                 marks=[dict(kind="hline", y=0.60, x0=19, label="HL 104", dashed=True, phase=1),
                        dict(kind="point", at=25, where="high", label="LH 108", color="down", phase=1),
                        dict(kind="hline", y=0.55, x0=27, label="ENTRY 102", color="entry", phase=2),
                        dict(kind="hline", y=0.70, x0=25, label="STOP 108", color="stop", phase=3),
                        dict(kind="hline", y=0.25, x0=27, label="TARGET 90", color="target", phase=5)],
                 segs=[
                     dict(upto=26, phase=1, step=0,
                          say="Let's put example numbers on a shift. These are made-up teaching numbers, not a "
                              "real market. The last higher low is at 104, and price has just made a lower high "
                              "at 108."),
                     dict(upto=29, phase=2, step=1,
                          say="A candle closes at 102, below the higher low at 104. A trader who trades shifts "
                              "might plan a short entry at 102."),
                     dict(upto=29, phase=3, step=2,
                          say="Where does the idea become wrong? If price climbs back above the lower high at "
                              "108, the shift has failed. So the stop goes at 108."),
                     dict(upto=29, phase=3, step=3,
                          say="The risk is the distance from 102 to 108, which is 6 points. If this trader risks "
                              "300 dollars, the position size is 300 divided by 6, which is 50 shares."),
                     dict(upto=29, phase=5, step=4,
                          say="A target of two R means twice the risk: 2 times 6 is 12 points, so 102 minus 12 "
                              "gives a target of 90."),
                     dict(upto=38, phase=5, step=4,
                          say="In this example, price reached 90. But that's one example. Many shifts don't get "
                              "that far, which is why the stop is planned first."),
                 ]),
            dict(id="failed", chapter="When a shift fails", kind="pattern", noise=0.02,
                 path=[[0, 0.20], [6, 0.50], [10, 0.38], [16, 0.72], [21, 0.55], [25, 0.65], [29, 0.46],
                       [34, 0.69], [39, 0.86]],
                 marks=[dict(kind="hline", y=0.55, x0=20, label="LAST HL", dashed=True, phase=1),
                        dict(kind="hline", y=0.66, x0=25, label="STOP ABOVE LH", color="stop", phase=2),
                        dict(kind="arrow", at=29, where="low", text="SHIFT?", dx=-4, dy=0.2, color="down",
                             phase=2),
                        dict(kind="arrow", at=34, where="high", text="STOP HIT", dx=-4, dy=0.12, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=26, phase=1, label="LOWER HIGH",
                          say="Now an honest example of a shift that fails. Again, this is illustrative. The "
                              "uptrend makes a lower high, and we mark the last higher low."),
                     dict(upto=30, phase=2, label="SHIFT?",
                          say="Price closes below it. On paper, that's a market structure shift, and a trader "
                              "goes short with a stop above the lower high."),
                     dict(upto=35, phase=3, label="FAILED",
                          say="But sellers can't follow through. Buyers step back in, price climbs above the "
                              "lower high, and the stop is hit. That's a small, planned loss."),
                     dict(upto=40, phase=3, label="TREND RESUMES",
                          say="And then the uptrend carries on. Often this happens because the break was really "
                              "just a deep pullback on a higher timeframe, or a quick grab of the stops below "
                              "the low."),
                     dict(upto=40, phase=3, label="TREND RESUMES",
                          say="That's why the stop matters so much. A shift is a good reason to look closer, not "
                              "a reason to bet big."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with structure shifts.", show=None),
                dict(say="One: treating every internal break as a trend change. Small swings break all the time "
                         "inside pullbacks.", show="1. Every internal break = a reversal"),
                dict(say="Two: mixing up the swings. Decide which swings are external before price moves, not "
                         "after.", show="2. Choosing the swings after the fact"),
                dict(say="Three: counting a wick as a break. A thin wick through a low, followed by a close back "
                         "above it, is often a stop grab, not a shift.", show="3. Counting a wick as a break"),
                dict(say="Four: ignoring the higher timeframe. A shift on a five minute chart may be a normal "
                         "pullback on the daily chart.", show="4. Ignoring the higher timeframe"),
                dict(say="And five: entering without a plan. Know your stop, your size and your target before "
                         "you click anything.", show="5. No stop, size or target planned"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's a simple way to practise this without risking money.", show=None),
                dict(say="Open a past chart and scroll back, so you can't see what happens next.",
                     show="1. Scroll back on a past chart"),
                dict(say="Mark the external highs and lows in one color, using your close rule.",
                     show="2. Mark external swings in one color"),
                dict(say="Inside each pullback, mark the internal swings in a second color.",
                     show="3. Mark internal swings in another color"),
                dict(say="Move forward candle by candle. Each time a swing breaks, write down whether it was "
                         "internal or external, and what happened next.", show="4. Note each break: int or ext?"),
                dict(say="After twenty breaks, compare them. You'll see that external breaks usually lead to "
                         "bigger changes than internal ones.", show="5. Review 20 breaks"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="In an uptrend, which usually marks a market structure shift?",
                          options=["A new higher high", "A close below the last higher low",
                                   "A small doji candle"], answer=1,
                          pattern=dict(path=_MSS_PATH, noise=0.025, upto=26, phase=1, reveal_upto=31,
                                       reveal_phase=2,
                                       marks=[dict(kind="hline", y=0.52, x0=19, label="LAST HL", dashed=True,
                                                   phase=1),
                                              dict(kind="arrow", at=30, where="low", text="SHIFT", dx=4,
                                                   dy=0.18, color="down", phase=2)])),
                     dict(text="Small lower highs inside a pullback, while no external low breaks, show…",
                          options=["Internal structure", "A confirmed reversal", "External structure"],
                          answer=0, tag="INTERNAL OR EXTERNAL?"),
                     dict(text="Which structure is best for the main trend direction?",
                          options=["Internal structure", "External structure", "The last candle"],
                          answer=1, tag="DIRECTION"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In an uptrend, which of these usually marks a market "
                             "structure shift? A, a new higher high. B, a close below the last higher low. Or C, a "
                             "small doji candle.",
                          "The answer is B, a close below the last higher low.",
                          "The uptrend needed that higher low to hold. A close below it flips the pattern of "
                          "swings, which is the shift.") +
                       _q(1, "Question two. Price makes small lower highs and lower lows inside a pullback, but no "
                             "external low breaks. What is that? A, internal structure. B, a confirmed reversal. "
                             "Or C, external structure.",
                          "The answer is A, internal structure.",
                          "Those are the smaller swings inside the pullback. The big trend hasn't changed, because "
                          "no external low has broken.") +
                       _q(2, "Question three. Which structure is best for judging the main trend direction? A, "
                             "internal structure. B, external structure. Or C, the last candle.",
                          "The answer is B, external structure.",
                          "The big swings show the main trend. Internal structure is better used for timing, "
                          "once you know the direction.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A market structure shift is when the swing pattern flips. In an uptrend, a lower high "
                         "and then a close below the last higher low.", show="MSS: lower high, then a close below HL"),
                dict(say="BOS, CHoCH and MSS are names that vary between methods. Focus on which swing broke, "
                         "and how strongly.", show="Names vary. Which swing broke?"),
                dict(say="External structure is the big swings and shows the main trend. Internal structure is "
                         "the smaller swings inside them.", show="External = big swings. Internal = small."),
                dict(say="An internal break may end a pullback. An external break may end a trend.",
                     show="Internal break: pullback ends. External: trend."),
                dict(say="Shifts fail too, so plan the stop first and keep the risk small.",
                     show="Shifts fail. Plan the stop first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn multi-timeframe analysis: how to use a "
                         "higher timeframe for direction and a lower one for timing.",
                     show="Next: Multi-Timeframe Analysis"),
                dict(say="It's part of the Price Action Masterclass playlist. Practice by marking internal and "
                         "external swings on three past charts.", show="Practice: mark swings on 3 past charts"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-11  (topic 233)
    "b11_multi_timeframe": dict(
        code="B-11", track="B", topics=[233], playlist=PRICE_ACTION,
        title="Multi-Timeframe Analysis",
        titles=["Multi-Timeframe Analysis Explained: Top-Down Analysis for Beginners",
                "How to Use Multiple Timeframes in Trading (Full Price Action Lesson)",
                "Higher Timeframe for Direction, Lower Timeframe for Timing: Multi-Timeframe Trading"],
        thumb=("MULTI-TF", "ANALYSIS", "TOP-DOWN"), thumb_tag="FULL LESSON",
        thumb_setup="structure", panel_tag="PRICE ACTION\nlesson 11",
        level="Price Action Masterclass - lesson 11", seo_setup="structure",
        extra_tags=["multi timeframe analysis", "top down analysis", "multiple timeframe trading",
                    "higher timeframe bias", "how to choose timeframes", "timeframe alignment",
                    "price action for beginners", "day trading timeframes"],
        hashtags=["#multitimeframe", "#priceaction", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 11 of the Price Action Masterclass. Learn why one timeframe isn't enough, how the same "
                 "price data looks on a higher and a lower timeframe, the top-down flow from direction to levels "
                 "to timing, how to choose a set of timeframes for your style, what to do when timeframes "
                 "disagree, and a worked example with example numbers. Includes an honest failed example, a "
                 "checklist and a quiz."),
        objectives=["Why one timeframe isn't enough",
                    "The same market on a higher and a lower timeframe",
                    "The top-down flow: direction, levels, timing",
                    "How to choose your set of timeframes",
                    "A worked example with example numbers",
                    "When timeframes disagree, a failed trade, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="ONE MARKET, TWO VIEWS", noise=0.02,
                 path=_MTF_PATH,
                 segs=[
                     dict(upto=46, agg=4, label="HIGHER TIMEFRAME",
                          say="Look at this chart. Price is in a clear uptrend, with just a small dip at the end. "
                              "It's an illustrative example, not a real market."),
                     dict(upto=46, label="LOWER TIMEFRAME",
                          say="Now here's the same price data on a lower timeframe. Suddenly, the last part looks "
                              "like a downtrend. Which one is true?"),
                     dict(upto=46, label="LOWER TIMEFRAME",
                          say="Both are. They just answer different questions. In this lesson you'll learn how to "
                              "use several timeframes together, so they help you instead of confusing you."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why looking at just one timeframe can mislead you.",
                     show="Why one timeframe isn't enough"),
                dict(say="Second, how the same market looks on a higher and a lower timeframe.",
                     show="One market, two timeframes"),
                dict(say="Then the top-down flow: direction first, then levels, then timing.",
                     show="The top-down flow"),
                dict(say="We'll choose a set of timeframes for different trading styles, and walk through a worked "
                         "example with example numbers.", show="Choosing timeframes, and a worked example"),
                dict(say="And finally, what to do when timeframes disagree, an honest failed trade, common "
                         "mistakes, and a quiz.", show="Disagreements, a failed trade, and a quiz"),
            ]),
            dict(id="timeframe", chapter="What is a timeframe?", kind="cards", heading="What is a timeframe?",
                 segs=[
                     dict(say="Let's start with a quick reminder.", show=None),
                     dict(say="A timeframe is how much time each candle covers. On a five minute chart, every "
                              "candle shows five minutes of trading. On a daily chart, every candle is one day.",
                          show="TIMEFRAME: the time inside one candle"),
                     dict(say="Higher timeframes, like the weekly or the daily, show the big picture. Each candle "
                              "holds a lot of trading, so small noise gets smoothed out.",
                          show="Higher timeframe = the big picture"),
                     dict(say="Lower timeframes, like the fifteen minute or the five minute, show the details. You "
                              "see every small swing, but also a lot more noise.",
                          show="Lower timeframe = the details (and noise)"),
                     dict(say="A higher timeframe candle is simply several lower timeframe candles joined "
                              "together. One hourly candle holds twelve five minute candles.",
                          show="1 hourly candle = 12 five-minute candles"),
                 ]),
            dict(id="why", chapter="Why one timeframe isn't enough", kind="cards",
                 heading="Why one timeframe isn't enough", segs=[
                     dict(say="So why not just pick one timeframe and stick to it?", show=None),
                     dict(say="There's an old saying: you can't see the forest for the trees. A lower timeframe "
                              "shows you the trees. A higher one shows you the forest.",
                          show="Lower = the trees. Higher = the forest."),
                     dict(say="If you only watch the five minute chart, you might sell into what looks like a "
                              "downtrend, when really it's a small pullback in a big daily uptrend.",
                          show="A 5-minute downtrend can be a daily pullback"),
                     dict(say="If you only watch the daily chart, you know the direction, but your stop might "
                              "need to be very wide, because the daily swings are big.",
                          show="Daily only = wide stops"),
                     dict(say="Using both lets you take direction from the bigger picture, and plan a tighter, "
                              "more precise entry on the smaller one.",
                          show="Higher for direction. Lower for timing."),
                 ]),
            dict(id="two_views", chapter="Same market, two timeframes", kind="pattern", noise=0.02,
                 path=_MTF_PATH,
                 marks=[dict(kind="zone", y0=0.58, y1=0.64, x0=12, label="OLD HIGH = SUPPORT?", phase=2),
                        dict(kind="hline", y=0.71, x0=41, x1=52, color="accent", dashed=True,
                             label="LOWER TF SHIFT UP", phase=3)],
                 segs=[
                     dict(upto=46, agg=4, phase=1, label="HIGHER TIMEFRAME: 1 CANDLE = 4",
                          say="Here's an illustrative example. On the higher timeframe, each candle is made of "
                              "four lower timeframe candles. The trend is clearly up, and the last two red candles "
                              "are just a pullback."),
                     dict(upto=46, phase=1, label="LOWER TIMEFRAME",
                          say="Here's the same data, candle by candle. That pullback now has its own lower highs "
                              "and lower lows. Inside it, it's a small downtrend."),
                     dict(upto=46, phase=2, label="LOWER TIMEFRAME",
                          say="Notice where the pullback is going. Price is coming back to an old high. In the "
                              "support and resistance lesson, you saw how an old ceiling can become a new floor."),
                     dict(upto=50, phase=3, label="LOWER TIMEFRAME",
                          say="Then the lower timeframe turns. Price closes above its last lower high. The small "
                              "downtrend inside the pullback has shifted back up."),
                     dict(upto=56, agg=4, phase=3, label="HIGHER TIMEFRAME AGAIN",
                          say="Back on the higher timeframe, that was simply the pullback ending, and the uptrend "
                              "continuing. The lower timeframe helped with timing. The higher one gave direction."),
                 ]),
            dict(id="topdown", chapter="The top-down flow", kind="flow", heading="The top-down flow",
                 nodes=[("Higher TF", "Trend + direction"), ("Middle TF", "Key levels + zones"),
                        ("Lower TF", "Entry trigger"), ("Plan", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="The most common way to use several timeframes is called top-down analysis. "
                                      "You start high and work your way down."),
                     dict(upto=0, say="Step one, the higher timeframe. Is price making higher highs and higher "
                                      "lows, lower highs and lower lows, or moving sideways? That's your direction."),
                     dict(upto=1, say="Step two, the middle timeframe. Mark the key levels: support, resistance, "
                                      "supply and demand zones. These are the places where you want to act."),
                     dict(upto=2, say="Step three, the lower timeframe. Wait for price to reach one of your levels, "
                                      "then look for a trigger, like a small structure shift in your direction."),
                     dict(upto=3, say="Step four, the plan. Your stop, your position size and your target, decided "
                                      "before you enter."),
                     dict(upto=3, note="Direction from the top. Timing from the bottom.",
                          say="Notice the order. You never start on the five minute chart and then look for a "
                              "bigger picture that agrees with you. That's working backwards."),
                 ]),
            dict(id="choose", chapter="Choosing your timeframes", kind="compare", heading="Choosing your timeframes",
                 cols=["Style", "Higher TF", "Middle TF", "Lower TF"],
                 rows=[["Position / long swing", "Monthly", "Weekly", "Daily"],
                       ["Swing trading", "Weekly", "Daily", "4 hour"],
                       ["Day trading", "1 hour", "15 minute", "5 minute"],
                       ["Fast day trading", "15 minute", "5 minute", "1 minute"]],
                 segs=[
                     dict(rows=0, say="Which timeframes should you use? It depends on how long you want to hold a "
                                      "trade. Here are some common combinations, not fixed rules."),
                     dict(rows=1, say="Someone holding trades for weeks or months might use the monthly, the "
                                      "weekly and the daily charts."),
                     dict(rows=2, say="A swing trader holding for days might use the weekly, the daily and the "
                                      "four hour."),
                     dict(rows=3, say="A day trader might use the one hour, the fifteen minute and the five minute."),
                     dict(rows=4, say="And a very fast day trader might go down to the fifteen, five and one "
                                      "minute charts."),
                     dict(rows=4, say="A common guideline is a step of about four to six times between each "
                                      "timeframe. Steps that are too small show you nearly the same picture twice."),
                 ]),
            dict(id="jobs", chapter="One job per timeframe", kind="cards", heading="One job per timeframe", segs=[
                dict(say="A simple way to stay organised is to give each timeframe one job.", show=None),
                dict(say="The higher timeframe answers one question: which way should I lean? Up, down, or stay out?",
                     show="Higher TF: which way do I lean?"),
                dict(say="The middle timeframe answers: where would I act? Which level or zone is worth waiting "
                         "for?", show="Middle TF: where would I act?"),
                dict(say="The lower timeframe answers: when do I act? Has price shown a reaction at my level yet?",
                     show="Lower TF: when do I act?"),
                dict(say="If you catch yourself using the lower timeframe to change your mind about direction "
                         "every few minutes, you've mixed up the jobs.", show="Don't let the lower TF set direction"),
                dict(say="Three timeframes is plenty for most traders. More than that usually adds confusion, "
                         "not clarity.", show="Three timeframes is plenty"),
            ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.02,
                 path=[[0, 0.55], [6, 0.86], [10, 0.68], [13, 0.76], [17, 0.56], [19, 0.60], [22, 0.52],
                       [26, 0.66], [28, 0.62], [34, 0.88]],
                 panel=["Daily: uptrend", "1H zone: 50-51", "5m: close > 52", "Stop 49.50",
                        "Target 57 (2R)"],
                 marks=[dict(kind="zone", y0=0.50, y1=0.55, x0=14, phase=2),
                        dict(kind="text", x=31, y=0.525, text="1H ZONE 50-51", color="level", size=21, phase=2),
                        dict(kind="hline", y=0.60, x0=18, label="ENTRY 52", color="entry", phase=3),
                        dict(kind="hline", y=0.475, x0=20, label="STOP 49.50", color="stop", phase=4),
                        dict(kind="hline", y=0.85, x0=20, label="TARGET 57", color="target", phase=5)],
                 segs=[
                     dict(upto=12, phase=1, step=0, label="5 MINUTE CHART",
                          say="Let's walk through one example with made-up numbers. This is a teaching example, "
                              "not a real trade. Step one: on the daily chart, the trend is up."),
                     dict(upto=17, phase=2, step=1, label="5 MINUTE CHART",
                          say="Step two: on the one hour chart, there's a demand zone from 50 to 51. That's where "
                              "we would be interested in buying. Price is pulling back towards it."),
                     dict(upto=23, phase=2, step=1, label="5 MINUTE CHART",
                          say="On the five minute chart, the pullback has lower highs. The last lower high is at "
                              "52. Price dips into the zone, but we don't buy yet."),
                     dict(upto=26, phase=3, step=2, label="5 MINUTE CHART",
                          say="Step three: a five minute candle closes above 52. The small downtrend has shifted "
                              "up, right at the zone. The entry is 52."),
                     dict(upto=26, phase=4, step=3, label="5 MINUTE CHART",
                          say="Step four: the stop goes below the zone, at 49.50. The risk is 52 minus 49.50, "
                              "which is 2.50 per share. Risking 250 dollars, that's 250 divided by 2.50, or 100 "
                              "shares."),
                     dict(upto=26, phase=5, step=4, label="5 MINUTE CHART",
                          say="Two R is 2 times 2.50, which is 5. So the target is 52 plus 5, which is 57, close "
                              "to the recent high."),
                     dict(upto=35, phase=5, step=4, label="5 MINUTE CHART",
                          say="In this example, price reached the target. The daily chart gave the direction, the "
                              "hourly chart gave the place, and the five minute chart gave the timing."),
                 ]),
            dict(id="disagree", chapter="When timeframes disagree", kind="compare",
                 heading="When timeframes disagree",
                 cols=["Higher TF", "Lower TF", "What it often means"],
                 rows=[["Up", "Up", "Aligned: look for buys on pullbacks"],
                       ["Up", "Down", "A pullback: wait for the lower TF to turn"],
                       ["Down", "Up", "A bounce: buying is against the trend"],
                       ["Sideways", "Anything", "A range: trade the edges, or wait"]],
                 segs=[
                     dict(rows=0, say="Timeframes won't always agree. Here's how many traders read the common "
                                      "combinations."),
                     dict(rows=1, say="Higher up, lower up. The timeframes are aligned. Many traders look for buys "
                                      "on small pullbacks."),
                     dict(rows=2, say="Higher up, lower down. That's usually just a pullback. Instead of selling, "
                                      "many traders wait for the lower timeframe to turn back up at a level."),
                     dict(rows=3, say="Higher down, lower up. That's often a bounce inside a downtrend. Buying "
                                      "here means trading against the bigger trend, which is harder."),
                     dict(rows=4, say="And if the higher timeframe is sideways, you're in a range. Trade near the "
                                      "edges, or simply wait for a clearer picture."),
                     dict(rows=4, say="When you can't tell what the higher timeframe is doing, that's an answer "
                                      "too. No clear direction usually means no trade."),
                 ]),
            dict(id="failed", chapter="When it doesn't work", kind="pattern", noise=0.02,
                 path=[[0, 0.55], [6, 0.86], [10, 0.68], [13, 0.76], [17, 0.56], [19, 0.60], [22, 0.52],
                       [25, 0.66], [29, 0.48], [34, 0.28]],
                 marks=[dict(kind="zone", y0=0.50, y1=0.55, x0=14, phase=1),
                        dict(kind="text", x=6, y=0.45, text="HIGHER TF ZONE", color="level", size=21, phase=1),
                        dict(kind="hline", y=0.60, x0=18, label="ENTRY", color="entry", phase=2),
                        dict(kind="hline", y=0.475, x0=20, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=29, where="low", text="ZONE BREAKS", dx=-5, dy=0.2, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=23, phase=1, label="LOWER TIMEFRAME",
                          say="Now an honest example where everything lines up, and it still doesn't work. Again, "
                              "this is illustrative. The higher timeframe is up, and price reaches the zone."),
                     dict(upto=26, phase=2, label="LOWER TIMEFRAME",
                          say="The lower timeframe shifts up, and the entry triggers, with the stop below the zone."),
                     dict(upto=31, phase=3, label="LOWER TIMEFRAME",
                          say="But the rally fades. Sellers push price back down, straight through the zone, and "
                              "the stop is hit."),
                     dict(upto=35, phase=3, label="LOWER TIMEFRAME",
                          say="Sometimes the higher timeframe itself is starting to turn. A break of a strong "
                              "higher timeframe zone is important information for your next trade."),
                     dict(upto=35, phase=3, label="LOWER TIMEFRAME",
                          say="Multi-timeframe analysis improves your odds and your planning. It doesn't remove "
                              "losses. The stop and the position size still do the protecting."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the multi-timeframe mistakes beginners make most often.", show=None),
                dict(say="One: starting at the bottom. If you pick a trade on the one minute chart first, you'll "
                         "always find a bigger chart that seems to agree.", show="1. Starting on the lowest timeframe"),
                dict(say="Two: too many timeframes. Six charts will almost always disagree somewhere, and you'll "
                         "freeze.", show="2. Watching too many timeframes"),
                dict(say="Three: timeframes too close together, like the five and the three minute. They show "
                         "nearly the same thing.", show="3. Timeframes too close together"),
                dict(say="Four: using the higher timeframe stop on the lower timeframe entry without resizing. A "
                         "wider stop needs a smaller position.", show="4. A wider stop without a smaller size"),
                dict(say="And five: forgetting that the higher timeframe changes too. Check it again every day, "
                         "not just once.", show="5. Never re-checking the higher TF"),
            ]),
            dict(id="checklist", chapter="A top-down checklist", kind="flow", heading="A top-down checklist",
                 nodes=[("Trend?", "Higher TF direction"), ("Level?", "Middle TF zone"),
                        ("At the level?", "Price is there now"), ("Trigger?", "Lower TF shift"),
                        ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a checklist you can use before every trade. First, what direction "
                                      "does the higher timeframe show? If it's unclear, stop here."),
                     dict(upto=1, say="Second, which level or zone on the middle timeframe are you waiting for?"),
                     dict(upto=2, say="Third, is price actually at that level now? If not, set an alert and walk "
                                      "away."),
                     dict(upto=3, say="Fourth, has the lower timeframe given a trigger in your direction, like a "
                                      "small structure shift?"),
                     dict(upto=4, say="And fifth, do you know your stop, your size and your target?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, there's no trade yet. Waiting is a decision too."),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's how to practise this without risking money.", show=None),
                dict(say="Choose three timeframes for your style, using the table from earlier.",
                     show="1. Pick 3 timeframes for your style"),
                dict(say="On a past chart, write one word for the higher timeframe: up, down or sideways.",
                     show="2. Higher TF: up, down or sideways?"),
                dict(say="Mark two or three key zones on the middle timeframe.",
                     show="3. Mark 2 or 3 middle TF zones"),
                dict(say="Then use chart replay on the lower timeframe, and note every trigger at those zones, and "
                         "what happened next.", show="4. Replay the lower TF: note each trigger"),
                dict(say="Do this on ten different days, and compare the triggers that agreed with the higher "
                         "timeframe with those that didn't.", show="5. Compare aligned vs not aligned"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which timeframe should usually set your direction?",
                          options=["The higher timeframe", "The lowest timeframe", "Whichever looks best"],
                          answer=0, tag="DIRECTION"),
                     dict(text="The higher TF is up, but the lower TF is falling. This is often…",
                          options=["A new downtrend for sure", "A pullback in the uptrend", "A reason to sell"],
                          answer=1,
                          pattern=dict(path=_MTF_PATH, noise=0.02, upto=46, phase=1, reveal_upto=56,
                                       reveal_phase=1)),
                     dict(text="You trade the 5 minute chart. Which is a sensible higher timeframe?",
                          options=["The 4 minute", "The 1 hour", "The monthly"], answer=1, tag="PICK A TIMEFRAME"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which timeframe should usually set your direction? A, the "
                             "higher timeframe. B, the lowest timeframe. Or C, whichever looks best.",
                          "The answer is A, the higher timeframe.",
                          "The higher timeframe shows the big picture. The lower timeframe is for timing your "
                          "entry.") +
                       _q(1, "Question two. The higher timeframe is in an uptrend, but the lower timeframe is "
                             "falling, like on this chart. What is this often? A, a new downtrend for sure. B, a "
                             "pullback in the uptrend. Or C, a reason to sell.",
                          "The answer is B, a pullback in the uptrend.",
                          "Many traders wait for the lower timeframe to turn back up at a level, instead of selling "
                          "against the bigger trend. In this example, the uptrend continued.") +
                       _q(2, "Question three. You trade the five minute chart. Which is a sensible higher timeframe? "
                             "A, the four minute. B, the one hour. Or C, the monthly.",
                          "The answer is B, the one hour.",
                          "The four minute is too close to show anything new, and the monthly is far too big for "
                          "trades that last minutes. A step of about four to six times or more works well.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The same market can trend up on a higher timeframe and down on a lower one. Both can be "
                         "true at once.", show="Different timeframes, different stories"),
                dict(say="Work top-down: direction from the higher timeframe, levels from the middle, timing from "
                         "the lower.", show="Top-down: direction, levels, timing"),
                dict(say="Pick about three timeframes, with steps of about four to six times between them.",
                     show="About 3 timeframes, steps of 4 to 6x"),
                dict(say="When timeframes disagree, a lower timeframe move against the trend is often just a "
                         "pullback.", show="Against the higher TF = often a pullback"),
                dict(say="It improves your planning, but it doesn't remove losses. Plan the stop and the size "
                         "every time.", show="It doesn't remove losses. Plan the stop."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn structural invalidation and gap fills: "
                         "where a trade idea is proven wrong, and what happens to price gaps.",
                     show="Next: Structural Invalidation and Gap Fills"),
                dict(say="It's in the Price Action Masterclass playlist. Practice the top-down checklist on three "
                         "past charts first.", show="Practice: the checklist on 3 past charts"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-12  (topics 235, 236)
    "b12_invalidation_gap_fills": dict(
        code="B-12", track="B", topics=[235, 236], playlist=PRICE_ACTION,
        title="Structural Invalidation and Gap Fills",
        titles=["Structural Invalidation Explained: Where Your Trade Idea Is Wrong",
                "Gap Fills Explained: Why Some Gaps Fill and Others Don't (Price Action Lesson)",
                "Structural Invalidation and Gap Fills for Beginners: Stops, Gaps and Honest Examples"],
        thumb=("INVALIDATION", "& GAP", "FILLS"), thumb_tag="FULL LESSON",
        thumb_setup="structure", panel_tag="PRICE ACTION\nlesson 12",
        level="Price Action Masterclass - lesson 12", seo_setup="structure",
        extra_tags=["structural invalidation", "where to put a stop loss", "invalidation level", "gap fill",
                    "do gaps always fill", "gap trading", "breakaway gap", "price action for beginners"],
        hashtags=["#gapfill", "#priceaction", "#tradingforbeginners", "#stoploss"],
        summary=("Lesson 12 of the Price Action Masterclass. Learn what structural invalidation is, how to find "
                 "the point where a trade idea is proven wrong, and why stops belong beyond it. Then learn what a "
                 "gap fill is, the main gap types, and why some gaps fill while others never do. Includes worked "
                 "examples with example numbers, an unfilled gap, common mistakes and a quiz."),
        objectives=["What structural invalidation means",
                    "How to find the invalidation point, step by step",
                    "A worked stop example with example numbers",
                    "What a gap and a gap fill are",
                    "Gap types, and why some gaps never fill",
                    "Common mistakes, a checklist, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="WHERE IS THE IDEA WRONG?", noise=0.02,
                 path=_INV_PATH,
                 marks=[dict(kind="hline", y=0.50, x0=21, label="INVALIDATION", color="stop", dashed=True,
                             phase=2)],
                 segs=[
                     dict(upto=23, phase=1,
                          say="Before you take any trade, there's one question that matters more than where to "
                              "get in. Where would this idea be wrong?"),
                     dict(upto=23, phase=2,
                          say="That price is called the invalidation point. If price gets there, the structure "
                              "your trade was built on is broken."),
                     dict(upto=37, phase=2,
                          say="In this lesson you'll learn how to find it, why stops belong just beyond it, and "
                              "a second idea traders often talk about: gaps, and whether they fill."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what structural invalidation means, and how to find it step by step.",
                     show="Structural invalidation, step by step"),
                dict(say="Then a worked example, with example numbers, showing where the stop goes and why.",
                     show="A worked stop example with numbers"),
                dict(say="Second half: what a price gap is, and what traders mean by a gap fill.",
                     show="What a gap and a gap fill are"),
                dict(say="Then the main gap types, and an honest look at gaps that never fill.",
                     show="Gap types, and gaps that never fill"),
                dict(say="And finally, common mistakes, a checklist, and a quiz.", show="Mistakes, a checklist, and a quiz"),
            ]),
            dict(id="what_inv", chapter="What is invalidation?", kind="cards", heading="What is invalidation?",
                 segs=[
                     dict(say="Let's define it.", show=None),
                     dict(say="Every trade is based on an idea. For example: this uptrend will continue, so I'm "
                              "buying the pullback.", show="Every trade is built on an idea"),
                     dict(say="Structural invalidation is the price where the market structure behind that idea "
                              "breaks, so the idea no longer makes sense.",
                          show="INVALIDATION: where the structure breaks"),
                     dict(say="In an uptrend, the idea needs higher lows. So the last higher low is usually the "
                              "invalidation point. A close below it breaks the uptrend.",
                          show="Uptrend: below the last higher low"),
                     dict(say="In a downtrend, it's the mirror. The idea needs lower highs, so the last lower high "
                              "is usually the invalidation point.", show="Downtrend: above the last lower high"),
                     dict(say="For a range trade, it's the other side of the edge you're trading from. If you buy "
                              "near support, a clean break below support invalidates the idea.",
                          show="Range: beyond the edge you trade from"),
                 ]),
            dict(id="inv_chart", chapter="Invalidation on the chart", kind="pattern", noise=0.02, path=_INV_PATH,
                 marks=[dict(kind="point", at=17, where="high", label="HH", phase=1),
                        dict(kind="point", at=22, where="low", label="LAST HL", phase=2),
                        dict(kind="hline", y=0.50, x0=21, label="INVALIDATION", color="stop", dashed=True,
                             phase=3),
                        dict(kind="hline", y=0.46, x0=21, label="STOP + BUFFER", color="stop", phase=4)],
                 segs=[
                     dict(upto=18, phase=1, label="UPTREND",
                          say="Here's an illustrative example. Price is in an uptrend, and has just made a higher "
                              "high."),
                     dict(upto=23, phase=2, label="PULLBACK",
                          say="It pulls back and forms a higher low. A trader wants to buy, because the uptrend "
                              "still looks healthy."),
                     dict(upto=27, phase=3, label="INVALIDATION",
                          say="The invalidation point is that higher low. If price closes below it, the pattern "
                              "of higher lows is broken, and the reason for the trade is gone."),
                     dict(upto=27, phase=4, label="STOP + BUFFER",
                          say="Many traders put the stop a little beyond it, with a small buffer, so a normal wick "
                              "doesn't knock them out by a few cents."),
                     dict(upto=37, phase=4, label="IDEA STILL VALID",
                          say="Here the low held, and the trend continued. But the important part was decided "
                              "before the entry: where the idea would be wrong."),
                 ]),
            dict(id="vs_random", chapter="Structure stop vs random stop", kind="compare",
                 heading="Structure stop vs random stop",
                 cols=["", "Random stop", "Structure stop"],
                 rows=[["Placed at", "A round amount, like 1 dollar", "Just beyond the key swing"],
                       ["If it's hit", "Maybe just noise", "The idea is probably wrong"],
                       ["Stop size", "Fixed", "Set by the chart"],
                       ["Position size", "Often too big", "Adjusted to the stop distance"]],
                 segs=[
                     dict(rows=0, say="Let's compare a random stop with a structure stop."),
                     dict(rows=1, say="A random stop is placed at a round amount, like one dollar below the entry, "
                                      "no matter what the chart shows. A structure stop goes just beyond the key "
                                      "swing."),
                     dict(rows=2, say="When a random stop is hit, it may just be normal noise. When a structure stop "
                                      "is hit, it tells you something: the idea is probably wrong."),
                     dict(rows=3, say="A random stop has a fixed size. A structure stop has whatever size the chart "
                                      "needs."),
                     dict(rows=4, say="And that's why the position size must change. In the risk lessons, you "
                                      "learned that position size is your risk divided by the stop distance. A "
                                      "wider stop means a smaller position."),
                 ]),
            dict(id="find_inv", chapter="Finding invalidation", kind="flow", heading="Finding invalidation",
                 nodes=[("State the idea", "Trend? Range?"), ("Key swing", "What must hold?"),
                        ("Add a buffer", "Beyond the wicks"), ("Check the size", "Risk / stop distance"),
                        ("Too wide?", "Then skip it")],
                 segs=[
                     dict(upto=0, say="Here's how to find invalidation, step by step. First, say the idea out loud. "
                                      "For example: the uptrend continues from this pullback."),
                     dict(upto=1, say="Second, ask what must hold for that idea to stay true. In this case, the last "
                                      "higher low."),
                     dict(upto=2, say="Third, put the stop a small distance beyond it, past the recent wicks, so "
                                      "ordinary noise doesn't hit it."),
                     dict(upto=3, say="Fourth, work out the position size from that stop distance, so the loss at "
                                      "the stop stays within your risk limit."),
                     dict(upto=4, say="Fifth, if the stop is so far away that the position becomes tiny, or the "
                                      "target is closer than the stop, skip the trade."),
                     dict(upto=4, note="The chart sets the stop. Your risk sets the size.",
                          say="Notice that you never move the stop closer just to buy more shares. The chart "
                              "decides the stop. Your risk decides the size."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.02,
                 path=[[0, 0.25], [6, 0.55], [10, 0.42], [16, 0.80], [21, 0.35], [24, 0.47], [26, 0.43],
                       [33, 0.88]],
                 panel=["Higher low: 57", "Stop: 56.50", "Entry: 60", "Risk: 3.50", "Target 67 (2R)"],
                 marks=[dict(kind="point", at=21, where="low", label="HL 57", phase=1),
                        dict(kind="hline", y=0.325, x0=20, label="STOP 56.50", color="stop", phase=2),
                        dict(kind="hline", y=0.50, x0=20, label="ENTRY 60", color="entry", phase=3),
                        dict(kind="hline", y=0.85, x0=20, label="TARGET 67", color="target", phase=5)],
                 segs=[
                     dict(upto=22, phase=1, step=0,
                          say="Now with example numbers. These are made-up teaching numbers, not a real trade. "
                              "Price is in an uptrend, and has pulled back to a higher low at 57."),
                     dict(upto=22, phase=2, step=1,
                          say="The invalidation point is 57. With a buffer of 50 cents, the stop goes at 56.50."),
                     dict(upto=27, phase=3, step=2,
                          say="Price bounces. The trader places a buy order at 60, just above the small bounce "
                              "high, so the entry only triggers if buyers keep pushing."),
                     dict(upto=29, phase=3, step=3,
                          say="The risk per share is 60 minus 56.50, which is 3.50. Risking 350 dollars, the "
                              "position size is 350 divided by 3.50, which is 100 shares."),
                     dict(upto=29, phase=5, step=4,
                          say="A two R target is 2 times 3.50, which is 7, above the entry. 60 plus 7 is 67."),
                     dict(upto=34, phase=5, step=4,
                          say="In this example, price reached 67. If it had closed below 57 instead, the idea "
                              "would have been wrong, and the loss would have been about 350 dollars, as planned."),
                 ]),
            dict(id="what_gap", chapter="What is a gap?", kind="cards", heading="What is a gap?", segs=[
                dict(say="Now the second topic: gaps.", show=None),
                dict(say="A gap is an empty space on the chart. It happens when a candle opens well above or well "
                         "below where the previous candle ended, with no trading in between.",
                     show="GAP: an empty space between two candles"),
                dict(say="Gaps are most common on stock and index charts, because those markets close overnight. "
                         "News that comes out while the market is closed can make it open far away.",
                     show="Most common when a market closes overnight"),
                dict(say="Markets that trade almost around the clock, like major currency pairs, gap much less "
                         "often, usually only after a weekend.", show="24-hour markets gap less often"),
                dict(say="A gap up opens above the previous candle. A gap down opens below it.",
                     show="Gap up = opens higher. Gap down = lower."),
                dict(say="You'll see the basics of gaps in the Start Here gaps and volume lesson. Here we focus on "
                         "one question: does price come back to fill them?", show="Today's question: do gaps fill?"),
            ]),
            dict(id="gap_fill", chapter="What is a gap fill?", kind="pattern", fixed=True, noise=0.02,
                 path=_GAP_FILL_PATH,
                 marks=[dict(kind="zone", y0=0.555, y1=0.645, x0=15.6, x1=23, label="GAP", color="accent", phase=2),
                        dict(kind="hline", y=0.50, x0=12, label="PRIOR CLOSE 50", dashed=True, phase=3),
                        dict(kind="arrow", at=27, where="low", text="GAP FILLED", dx=-5, dy=0.22, color="target",
                             phase=4)],
                 segs=[
                     dict(upto=18, phase=1, label="GAP UP",
                          say="Here's an illustrative example with example numbers. The market closed at 50, "
                              "then opened the next session at about 53, leaving a gap of about 3 points."),
                     dict(upto=18, phase=2, label="GAP UP",
                          say="The shaded area is the gap: prices where no trading happened at all."),
                     dict(upto=22, phase=3, label="PRIOR CLOSE",
                          say="A gap fill means price later comes back and trades through that empty space, all "
                              "the way to where the previous session closed. Here, back to 50."),
                     dict(upto=28, phase=4, label="GAP FILLED",
                          say="And here it does. Price drifts back down and reaches 50. Traders say the gap is "
                              "filled. If price only gets part of the way, that's a partial fill."),
                     dict(upto=32, phase=4, label="GAP FILLED",
                          say="Some traders measure the gap from the previous close, others from the previous "
                              "high or low. Methods vary, so pick one and use it the same way every time."),
                 ]),
            dict(id="gap_types", chapter="Gap types", kind="compare", heading="Gap types",
                 cols=["", "Where it appears", "Fills?"],
                 rows=[["Common gap", "Inside a range, little news", "Often, fairly soon"],
                       ["Breakaway gap", "Breaks out of a range", "Often not for a long time"],
                       ["Runaway gap", "In the middle of a strong trend", "Often not soon"],
                       ["Exhaustion gap", "Late in a long trend", "Often, as the trend tires"]],
                 segs=[
                     dict(rows=0, say="Not all gaps are the same. Traders often sort them into four types. These "
                                      "are tendencies, not rules."),
                     dict(rows=1, say="A common gap appears inside a range, often without big news. These are the "
                                      "gaps that most often fill, sometimes within days."),
                     dict(rows=2, say="A breakaway gap jumps out of a range, often on news and high volume. It can "
                                      "start a new trend, and it may not fill for a long time."),
                     dict(rows=3, say="A runaway gap, also called a continuation gap, appears in the middle of a "
                                      "strong trend. It shows strong interest, and often doesn't fill soon."),
                     dict(rows=4, say="An exhaustion gap appears late in a long trend, as the last buyers or sellers "
                                      "rush in. It often fills as the trend runs out of steam."),
                     dict(rows=4, say="The trouble is that you often only know which type it was afterwards. So "
                                      "treat these as clues, never as certainties."),
                 ]),
            dict(id="no_fill", chapter="Gaps don't always fill", kind="pattern", noise=0.02, volume=True,
                 path=_GAP_NOFILL_PATH, vol=[[17, 3.0], [18, 1.8]],
                 marks=[dict(kind="hline", y=0.42, x0=10, label="PRIOR CLOSE", dashed=True, phase=1),
                        dict(kind="arrow", at=17, where="high", text="BREAKAWAY GAP", dx=-6, dy=0.15,
                             color="accent", phase=1),
                        dict(kind="text", x=29, y=0.52, text="NEVER FILLED", color="down", size=24, phase=3)],
                 segs=[
                     dict(upto=18, phase=1, label="GAP UP ON VOLUME",
                          say="Now the honest side. Here's an illustrative breakaway gap. Price jumps out of a "
                              "range, and volume is much higher than normal."),
                     dict(upto=25, phase=2, label="WAITING FOR A FILL?",
                          say="Price pulls back a little, and a trader who believes all gaps fill starts selling, "
                              "expecting price to drop back to the prior close."),
                     dict(upto=39, phase=3, label="NO FILL",
                          say="But price never comes back. Buyers hold the pullback, and the trend keeps going. "
                              "Selling against it would have been a losing trade."),
                     dict(upto=39, phase=3, label="NO FILL",
                          say="You'll often hear that gaps always fill. Some do, some fill months later, and some "
                              "never fill. A gap is a level to watch, not a target that price owes you."),
                 ]),
            dict(id="gap_plan", chapter="Using gaps in a plan", kind="cards", heading="Using gaps in a plan",
                 segs=[
                     dict(say="So how do traders actually use gaps?", show=None),
                     dict(say="As levels. The edge of a gap, and the prior close, often act like support or "
                              "resistance when price comes back to them.", show="Gap edges can act as levels"),
                     dict(say="As context. A gap in the direction of the higher timeframe trend, on high volume, "
                              "suggests strong interest.", show="A gap with the trend, on volume = strength"),
                     dict(say="As a warning. If price fills a gap up completely and closes below the prior close, "
                              "the buyers behind the gap have lost the fight. That can invalidate a bullish idea.",
                          show="A full fill can invalidate the gap idea"),
                     dict(say="So invalidation and gaps work together. If your idea is that the gap holds, your "
                              "invalidation is a clean fill.", show="Idea: gap holds. Invalid: gap fills."),
                     dict(say="And always check the news behind a gap. A gap on big company news behaves very "
                              "differently from a quiet one.", show="Check the news behind the gap"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with these two ideas.", show=None),
                dict(say="One: placing the stop exactly on the swing. Many stops sit there, and a quick wick can "
                         "hit them all. Use a small buffer.", show="1. A stop exactly on the swing"),
                dict(say="Two: moving the stop further away once price gets close. That turns a planned loss "
                         "into a bigger one.", show="2. Moving the stop when price gets close"),
                dict(say="Three: choosing a tight stop just to buy more shares, inside the structure, where "
                         "normal noise will hit it.", show="3. A tight stop inside the structure"),
                dict(say="Four: believing every gap must fill, and trading against strong breakaway gaps.",
                     show="4. Believing every gap must fill"),
                dict(say="And five: holding a trade over a weekend or an earnings report without thinking about "
                         "gaps. A gap can jump right past your stop, so the loss can be bigger than planned.",
                     show="5. Forgetting gaps can jump past stops"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's a simple way to practise, without risking money.", show=None),
                dict(say="On a past chart, find ten pullbacks in a trend, and mark the invalidation point for a "
                         "trade in the trend's direction.", show="1. Mark invalidation on 10 pullbacks"),
                dict(say="Add a small buffer, and write down how often price hit the stop.",
                     show="2. Add a buffer, count the stop hits"),
                dict(say="On a stock or index chart, find ten gaps. Label each one: common, breakaway, runaway or "
                         "exhaustion.", show="3. Find and label 10 gaps"),
                dict(say="Move forward and write down whether each gap filled, partly filled, or didn't fill.",
                     show="4. Filled, partly filled, or not?"),
                dict(say="Your own notes will teach you more than any rule you hear online.",
                     show="5. Trust your notes over slogans"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You buy a pullback in an uptrend. Where is the idea usually invalidated?",
                          options=["Below the last higher low", "Above the last high", "At the entry price"],
                          answer=0,
                          pattern=dict(path=_INV_PATH, noise=0.02, upto=27, phase=1, reveal_upto=27, reveal_phase=2,
                                       marks=[dict(kind="hline", y=0.50, x0=21, label="INVALIDATION", color="stop",
                                                   dashed=True, phase=2)])),
                     dict(text="Price returns to the prior close after a gap up. This is called…",
                          options=["A breakaway", "A gap fill", "A higher low"], answer=1,
                          pattern=dict(path=_GAP_FILL_PATH, noise=0.02, upto=22, phase=1, reveal_upto=28,
                                       reveal_phase=2,
                                       marks=[dict(kind="hline", y=0.50, x0=12, label="PRIOR CLOSE", dashed=True,
                                                   phase=1),
                                              dict(kind="arrow", at=27, where="low", text="GAP FILLED", dx=-5,
                                                   dy=0.22, color="target", phase=2)])),
                     dict(text="Do all gaps fill?", options=["Yes, always", "Yes, within a day", "No, some never fill"],
                          answer=2, tag="TRUE OR FALSE?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You buy a pullback in an uptrend. Where is the idea usually "
                             "invalidated? A, below the last higher low. B, above the last high. Or C, at the entry "
                             "price.",
                          "The answer is A, below the last higher low.",
                          "The uptrend needs higher lows. If price closes below the last one, the reason for the "
                          "trade is gone. The stop goes just beyond it, with a small buffer.") +
                       _q(1, "Question two. After a gap up, price comes back down to the prior close. What is this "
                             "called? A, a breakaway. B, a gap fill. Or C, a higher low.",
                          "The answer is B, a gap fill.",
                          "Price has traded back through the empty space to where the previous session closed.") +
                       _q(2, "Question three. Do all gaps fill? A, yes, always. B, yes, within a day. Or C, no, some "
                             "never fill.",
                          "The answer is C, no, some never fill.",
                          "Common gaps often fill, but strong breakaway and runaway gaps may not fill for a long "
                          "time, or ever. Treat a gap as a level to watch, not a promise.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Structural invalidation is the price where the structure behind your idea breaks.",
                     show="Invalidation: where the structure breaks"),
                dict(say="In an uptrend it's usually below the last higher low. In a downtrend, above the last lower "
                         "high.", show="Up: below the HL. Down: above the LH."),
                dict(say="Put the stop just beyond it with a small buffer, and size the position from that "
                         "distance.", show="Stop beyond it. Size from the distance."),
                dict(say="A gap fill is price returning through the empty space to the prior close.",
                     show="Gap fill: back to the prior close"),
                dict(say="Common gaps often fill. Breakaway and runaway gaps often don't. No gap has to fill.",
                     show="Some gaps fill. Some never do."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we start chart patterns with the double top and the "
                         "double bottom.", show="Next: Double Top and Double Bottom"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by marking invalidation on ten "
                         "past pullbacks first.", show="Practice: invalidation on 10 pullbacks"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-13  (topics 177, 178)
    "b13_double_top_bottom": dict(
        code="B-13", track="B", topics=[177, 178], playlist=PRICE_ACTION,
        title="Double Top and Double Bottom",
        titles=["Double Top and Double Bottom Chart Patterns Explained for Beginners",
                "How to Trade the Double Top and Double Bottom (Full Price Action Lesson)",
                "Double Top vs Double Bottom: Neckline, Measured Move and Failed Patterns"],
        thumb=("DOUBLE TOP", "& DOUBLE", "BOTTOM"), thumb_tag="FULL LESSON",
        thumb_setup="sr_flip", panel_tag="PRICE ACTION\nlesson 13",
        level="Price Action Masterclass - lesson 13", seo_setup="sr_flip",
        extra_tags=["double top", "double bottom", "double top pattern", "double bottom pattern",
                    "chart patterns for beginners", "neckline", "measured move", "reversal patterns",
                    "price action for beginners"],
        hashtags=["#doubletop", "#chartpatterns", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 13 of the Price Action Masterclass. Learn the double top and the double bottom step by "
                 "step: the two tests, the neckline, the close that confirms the pattern, volume clues, the "
                 "measured move as a rough guide, entry on the break or the retest, and a worked example with "
                 "example numbers. Includes an honest failed pattern, a checklist and a quiz."),
        objectives=["What a double top and a double bottom are",
                    "The neckline, and why the close below it matters",
                    "Volume clues that make the pattern clearer",
                    "The measured move, as a rough guide",
                    "A worked example with example numbers",
                    "A failed pattern, a checklist, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="TWO TRIES, NO BREAKOUT", noise=0.02,
                 path=_DT_PATH,
                 marks=[dict(kind="point", at=10, where="high", phase=1),
                        dict(kind="point", at=20, where="high", phase=2),
                        dict(kind="hline", y=0.55, x0=9, label="NECKLINE", phase=3)],
                 segs=[
                     dict(upto=11, phase=1,
                          say="Price rallies, hits a high, and pulls back. Nothing unusual about that."),
                     dict(upto=21, phase=2,
                          say="Then it rallies again, and stalls at almost exactly the same high. Buyers have "
                              "tried twice, and failed twice."),
                     dict(upto=34, phase=3,
                          say="When price then breaks the low between those two tops, traders call it a double "
                              "top. In this lesson you'll learn how to read it, and its mirror image, the double "
                              "bottom, honestly, including when it fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a double top and a double bottom actually are.",
                     show="What the two patterns are"),
                dict(say="Second, the neckline, and why a close beyond it is what completes the pattern.",
                     show="The neckline and the confirming close"),
                dict(say="Then volume clues, and the measured move, which is a rough guide for a target.",
                     show="Volume clues and the measured move"),
                dict(say="We'll walk through a worked example with example numbers.",
                     show="A worked example with numbers"),
                dict(say="And finally, a pattern that fails, common mistakes, a checklist, and a quiz.",
                     show="A failed pattern, a checklist, and a quiz"),
            ]),
            dict(id="what", chapter="What is a double top?", kind="cards", heading="What is a double top?", segs=[
                dict(say="Let's start with the definition.", show=None),
                dict(say="A double top is a reversal pattern that can form after an uptrend. Price makes two "
                         "highs at about the same level, with a dip in between.",
                     show="DOUBLE TOP: two highs at about the same level"),
                dict(say="It often looks like the letter M. The two peaks are the tops, and the low between them "
                         "is called the neckline.", show="Looks like an M. The middle low = neckline."),
                dict(say="The story is simple. Buyers pushed to a high and were turned back. They tried again, "
                         "and were turned back at the same place. Sellers are defending that level.",
                     show="Buyers fail twice at the same resistance"),
                dict(say="Here's the key point. Two tops alone are not a double top yet. Many uptrends pause "
                         "at a high and then keep going.", show="Two tops alone are NOT the pattern"),
                dict(say="The pattern is only complete when price closes below the neckline. Until then, it's "
                         "just a possible double top.", show="Complete only on a close below the neckline"),
            ]),
            dict(id="anatomy", chapter="A double top, step by step", kind="pattern", noise=0.02, volume=True,
                 path=_DT_PATH, vol=_DT_VOL,
                 panel=["Uptrend", "Top 1", "Neckline", "Top 2", "Close below"],
                 marks=[dict(kind="point", at=10, where="high", label="TOP 1", phase=2),
                        dict(kind="hline", y=0.55, x0=9, label="NECKLINE", phase=3),
                        dict(kind="point", at=20, where="high", label="TOP 2", phase=4),
                        dict(kind="arrow", at=24, where="low", text="CLOSE BELOW", dx=-5, dy=0.2, color="down",
                             phase=5)],
                 segs=[
                     dict(upto=9, phase=1,
                          say="Let's build one, step by step. This is an illustrative example, not a real market. "
                              "First, there's an uptrend. Without a trend to reverse, there's no reversal pattern."),
                     dict(upto=11, phase=2,
                          say="Price makes the first top, on fairly strong volume. The volume bars at the bottom "
                              "show how much trading happened in each candle."),
                     dict(upto=16, phase=3,
                          say="It pulls back to a low. That low becomes the neckline, the line the whole pattern "
                              "depends on."),
                     dict(upto=21, phase=4,
                          say="Price rallies to a second top, near the first one. Notice that volume is lighter "
                              "this time. Fewer buyers are joining in, which is a common warning sign."),
                     dict(upto=25, phase=5,
                          say="Then sellers take over, and a candle closes below the neckline, on a jump in volume. "
                              "Now the double top is complete."),
                 ]),
            dict(id="bottom", chapter="The double bottom", kind="pattern", dir="bear", noise=0.02, volume=True,
                 path=_DT_PATH, vol=_DT_VOL,
                 marks=[dict(kind="point", at=10, where="high", label=["TOP 1", "BOTTOM 1"], phase=1),
                        dict(kind="point", at=20, where="high", label=["TOP 2", "BOTTOM 2"], phase=1),
                        dict(kind="hline", y=0.55, x0=9, label="NECKLINE", phase=2),
                        dict(kind="arrow", at=24, where="low", text="CLOSE ABOVE", dx=-5, dy=0.2, color="up",
                             phase=3)],
                 segs=[
                     dict(upto=21, phase=1, label="TWO LOWS",
                          say="The double bottom is the mirror image. It can form after a downtrend. Price makes "
                              "two lows at about the same level, like the letter W."),
                     dict(upto=21, phase=2, label="NECKLINE",
                          say="The high between the two lows is the neckline. Sellers pushed down twice, and "
                              "buyers defended the same level twice."),
                     dict(upto=25, phase=3, label="CLOSE ABOVE",
                          say="The pattern is complete when price closes above the neckline. Here it happens on "
                              "rising volume, which suggests buyers are really stepping in."),
                     dict(upto=34, phase=3, label="RETEST AND RALLY",
                          say="Often, though not always, price comes back to retest the broken neckline from "
                              "above before moving on. Old resistance becoming new support, just like the "
                              "support and resistance flip."),
                     dict(upto=34, phase=3, label="RETEST AND RALLY",
                          say="Everything you learn about the double top in this lesson works for the double "
                              "bottom too. Just flip the picture upside down."),
                 ]),
            dict(id="compare", chapter="Double top vs double bottom", kind="compare",
                 heading="Double top vs double bottom",
                 cols=["", "Double top", "Double bottom"],
                 rows=[["Forms after", "An uptrend", "A downtrend"],
                       ["Shape", "M: two highs", "W: two lows"],
                       ["Neckline", "The low between the tops", "The high between the bottoms"],
                       ["Complete when", "A close below the neckline", "A close above the neckline"],
                       ["Wrong if", "Price breaks above the tops", "Price breaks below the bottoms"]],
                 segs=[
                     dict(rows=0, say="Let's line the two patterns up side by side."),
                     dict(rows=1, say="A double top forms after an uptrend. A double bottom forms after a "
                                      "downtrend."),
                     dict(rows=2, say="The double top looks like an M, with two highs. The double bottom looks like "
                                      "a W, with two lows."),
                     dict(rows=3, say="The neckline of a double top is the low between the tops. For a double "
                                      "bottom, it's the high between the bottoms."),
                     dict(rows=4, say="A double top is complete on a close below its neckline. A double bottom on a "
                                      "close above its neckline."),
                     dict(rows=5, say="And each has a clear point where the idea is wrong. If price breaks above "
                                      "the double top's highs, or below the double bottom's lows, the pattern has "
                                      "failed."),
                 ]),
            dict(id="strength", chapter="What makes it clearer", kind="cards", heading="What makes it clearer",
                 segs=[
                     dict(say="Not every double top or bottom is equally convincing. Here are the clues traders "
                              "look for.", show=None),
                     dict(say="A clear trend before it. A double top after a long uptrend means more than one "
                              "inside a messy range.", show="✓  A clear trend before it"),
                     dict(say="Two tests at about the same price. They don't need to match exactly, but they "
                              "should be close.", show="✓  Two tests at about the same price"),
                     dict(say="Some time between the tests. Two tops just two candles apart are really one "
                              "messy top.", show="✓  Some time between the two tests"),
                     dict(say="Lighter volume on the second test, and heavier volume on the neckline break.",
                          show="✓  Lighter volume on test 2, heavier on the break"),
                     dict(say="And a strong close beyond the neckline, not just a wick that pokes through and "
                              "snaps back.", show="✓  A strong close, not just a wick"),
                 ]),
            dict(id="measure", chapter="The measured move", kind="pattern", noise=0.02, path=_DT_PATH,
                 marks=[dict(kind="hline", y=0.55, x0=9, label="NECKLINE", phase=1),
                        dict(kind="measure", x=12.5, y0=0.78, y1=0.55, label="HEIGHT", color="muted", phase=1),
                        dict(kind="measure", x=34, y0=0.55, y1=0.32, label="SAME HEIGHT", phase=2),
                        dict(kind="hline", y=0.32, x0=26, label="ROUGH TARGET", color="target", dashed=True,
                             phase=2)],
                 segs=[
                     dict(upto=21, phase=1, label="MEASURE THE HEIGHT",
                          say="Many traders use a simple rule of thumb for a first target, called the measured "
                              "move. First, measure the height of the pattern, from the tops down to the "
                              "neckline."),
                     dict(upto=25, phase=2, label="PROJECT IT",
                          say="Then project that same distance down from the neckline. That gives a rough target "
                              "area for the move after the break."),
                     dict(upto=37, phase=2, label="A ROUGH GUIDE",
                          say="In this illustrative example, price reached it. But treat it as a rough guide, not "
                              "a promise. Price often stops short, and sometimes goes much further."),
                     dict(upto=37, phase=2, label="A ROUGH GUIDE",
                          say="It's also useful before the trade. If the measured target is closer than your stop "
                              "is far, the trade may not be worth taking."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.02,
                 path=[[0, 0.25], [10, 0.80], [15, 0.60], [20, 0.79], [24, 0.55], [27, 0.60], [33, 0.36],
                       [36, 0.42]],
                 panel=["Tops near 50", "Neckline 45", "Retest: sell 45", "Stop 47, risk 2", "Target 40"],
                 marks=[dict(kind="hline", y=0.80, x0=9, label="TOPS 50", dashed=True, phase=1),
                        dict(kind="hline", y=0.60, x0=9, label="NECKLINE 45", phase=2),
                        dict(kind="hline", y=0.68, x0=25, x1=36, label="STOP 47", color="stop", phase=4),
                        dict(kind="measure", x=12.5, y0=0.80, y1=0.60, label="5", color="muted", phase=5),
                        dict(kind="hline", y=0.40, x0=25, label="TARGET 40", color="target", phase=5)],
                 segs=[
                     dict(upto=21, phase=1, step=0,
                          say="Let's put example numbers on a double top. These are made-up teaching numbers, not "
                              "a real trade. The two tops are both near 50."),
                     dict(upto=21, phase=2, step=1,
                          say="The low between them, the neckline, is at 45."),
                     dict(upto=28, phase=2, step=2,
                          say="Price closes below 45, then comes back up to retest it from below. A trader who "
                              "waits for the retest might sell at 45."),
                     dict(upto=28, phase=4, step=3,
                          say="The stop goes above the retest, at 47. So the risk is 47 minus 45, which is 2 per "
                              "share. Risking 200 dollars, that's 200 divided by 2, or 100 shares."),
                     dict(upto=28, phase=5, step=4,
                          say="The pattern height is 50 minus 45, which is 5. Projected down from the neckline, "
                              "45 minus 5 gives a rough target of 40. That's a reward of 5 for a risk of 2, or 2.5 "
                              "R."),
                     dict(upto=37, phase=5, step=4,
                          say="In this example, price reached 40. Notice that a stop above the tops, at about 51, "
                              "would have meant a risk of 6 for a reward of 5. Where you enter changes the whole "
                              "trade."),
                 ]),
            dict(id="entries", chapter="Break or retest?", kind="compare",
                 heading="Break or retest?",
                 cols=["", "Enter on the break", "Wait for the retest"],
                 rows=[["When", "The close beyond the neckline", "Price returns to the neckline"],
                       ["Good side", "You don't miss fast moves", "A tighter stop, better reward"],
                       ["Bad side", "Often a wider stop", "Many moves never retest"],
                       ["Stop", "Beyond the second test, or the break", "Beyond the retest"]],
                 segs=[
                     dict(rows=0, say="There are two common ways to enter once the neckline breaks."),
                     dict(rows=1, say="You can enter on the break, when a candle closes beyond the neckline. Or you "
                                      "can wait for price to come back and retest the neckline."),
                     dict(rows=2, say="Entering on the break means you won't miss the fast moves. Waiting for the "
                                      "retest usually gives a tighter stop and a better reward for the risk."),
                     dict(rows=3, say="The downside of the break is often a wider stop. The downside of the retest "
                                      "is that many moves never come back, and you simply miss them."),
                     dict(rows=4, say="Neither is right or wrong. Pick one approach, write it in your plan, and test "
                                      "it on past charts, so you know how it behaves."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.02,
                 path=[[0, 0.25], [10, 0.76], [15, 0.56], [20, 0.75], [24, 0.59], [30, 0.90], [33, 0.84],
                       [38, 0.97]],
                 marks=[dict(kind="hline", y=0.56, x0=9, label="NECKLINE", phase=1),
                        dict(kind="hline", y=0.765, x0=9, label="TOPS", dashed=True, color="stop", phase=1),
                        dict(kind="arrow", at=24, where="low", text="NO CLOSE BELOW", dx=-5, dy=0.22,
                             color="accent", phase=2),
                        dict(kind="arrow", at=30, where="high", text="BREAKS ABOVE", dx=-6, dy=0.06,
                             color="stop", phase=3)],
                 segs=[
                     dict(upto=21, phase=1, label="TWO TOPS",
                          say="Now an honest example of a double top that fails. Again, illustrative only. Price "
                              "makes two tops at about the same level."),
                     dict(upto=21, phase=1, label="TWO TOPS",
                          say="An impatient trader sells right at the second top, expecting the pattern to work. "
                              "But remember, it isn't complete yet."),
                     dict(upto=25, phase=2, label="NO BREAK",
                          say="Price dips toward the neckline, but buyers step in, and it never closes below it."),
                     dict(upto=31, phase=3, label="FAILED",
                          say="Then price breaks above both tops. The pattern has failed, and the trend continues "
                              "up. The early seller is stopped out."),
                     dict(upto=39, phase=3, label="FAILED",
                          say="A failed double top can lead to a strong move the other way, because the traders "
                              "who sold early now have to buy back. That's why waiting for the close below the "
                              "neckline matters."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with these patterns.", show=None),
                dict(say="One: trading the pattern before it's complete. Two tops are not a double top until the "
                         "neckline breaks.", show="1. Trading before the neckline breaks"),
                dict(say="Two: seeing double tops everywhere. In a strong trend, small pauses at a high are normal.",
                     show="2. Seeing double tops in every pause"),
                dict(say="Three: ignoring the trend. A double top with no uptrend before it has nothing to "
                         "reverse.", show="3. No trend before the pattern"),
                dict(say="Four: treating the measured move as a promise, and holding on long after price has "
                         "stopped moving.", show="4. Treating the target as a promise"),
                dict(say="Five: no stop. If price climbs back above the tops, the idea is wrong. Be out "
                         "before that becomes a big loss.", show="5. No stop beyond the pattern"),
                dict(say="And six: ignoring the higher timeframe. A double top on a five minute chart can be "
                         "a tiny pause inside a strong daily uptrend, and those often fail.",
                     show="6. Ignoring the higher timeframe"),
            ]),
            dict(id="checklist", chapter="A double top checklist", kind="flow", heading="A double top checklist",
                 nodes=[("Trend?", "Up before a top"), ("Two tests?", "About the same level"),
                        ("Neckline?", "Marked in advance"), ("Close beyond?", "A real close"),
                        ("Plan?", "Entry, stop, target")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, was there a clear trend before the pattern? "
                                      "Up before a double top, down before a double bottom."),
                     dict(upto=1, say="Second, are there two clear tests at about the same level, with some time "
                                      "between them?"),
                     dict(upto=2, say="Third, have you marked the neckline before price gets there?"),
                     dict(upto=3, say="Fourth, has a candle actually closed beyond the neckline, not just poked a "
                                      "wick through it?"),
                     dict(upto=4, say="And fifth, do you have a plan: break or retest entry, a stop, a size, and a "
                                      "rough target that's worth the risk?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, there's no trade yet. The same checklist works for the double "
                              "bottom, just flipped."),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's how to practise, without risking money.", show=None),
                dict(say="Scroll back on a past chart and find five possible double tops and five possible double "
                         "bottoms.", show="1. Find 5 possible tops and 5 bottoms"),
                dict(say="For each one, mark the neckline before you move the chart forward.",
                     show="2. Mark the neckline first"),
                dict(say="Move forward. Did price close beyond the neckline, or did the pattern fail?",
                     show="3. Completed, or failed?"),
                dict(say="For the completed ones, check whether price reached the measured move, stopped short, "
                         "or went further.", show="4. Measured move: short, hit or beyond?"),
                dict(say="Count your results. Real numbers from your own charts beat any statistic you hear "
                         "online.", show="5. Count your own results"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Two tops have formed. Is the double top complete?",
                          options=["Yes, two tops is enough", "No, not until a close below the neckline",
                                   "Only if volume is high"], answer=1,
                          pattern=dict(path=_DT_PATH, noise=0.02, upto=21, phase=1, reveal_upto=25, reveal_phase=2,
                                       marks=[dict(kind="hline", y=0.55, x0=9, label="NECKLINE", phase=1),
                                              dict(kind="arrow", at=24, where="low", text="CLOSE BELOW", dx=-5,
                                                   dy=0.2, color="down", phase=2)])),
                     dict(text="Which pattern is this?",
                          options=["A double top", "A double bottom", "A trendline"], answer=1,
                          pattern=dict(path=_DT_PATH, dir="bear", noise=0.02, upto=25, phase=1, reveal_upto=25,
                                       reveal_phase=1,
                                       marks=[dict(kind="hline", y=0.55, x0=9, label="NECKLINE", phase=1)])),
                     dict(text="Tops at 50, neckline at 45. The rough measured target is…",
                          options=["40", "45", "55"], answer=0, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Two tops have formed at about the same level. Is the double "
                             "top complete? A, yes, two tops is enough. B, no, not until a close below the "
                             "neckline. Or C, only if volume is high.",
                          "The answer is B, not until a close below the neckline.",
                          "Many uptrends pause at a high and keep going. The close below the neckline is what "
                          "completes the pattern.") +
                       _q(1, "Question two. Which pattern is this? A, a double top. B, a double bottom. Or C, a "
                             "trendline.",
                          "The answer is B, a double bottom.",
                          "Two lows at about the same level after a downtrend, like a W, and a close above the "
                          "neckline.") +
                       _q(2, "Question three. These are example numbers. The tops are at 50 and the neckline is at "
                             "45. What is the rough measured target? A, 40. B, 45. Or C, 55.",
                          "The answer is A, 40.",
                          "The height is 50 minus 45, which is 5. Projected down from the neckline, 45 minus 5 is "
                          "40. Remember, it's a rough guide, not a promise.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A double top is two highs at about the same level after an uptrend. A double bottom is "
                         "two lows after a downtrend.", show="Top: M after an uptrend. Bottom: W."),
                dict(say="The neckline is the low between the tops, or the high between the bottoms.",
                     show="The neckline sits between the two tests"),
                dict(say="It's only complete on a close beyond the neckline. Lighter volume on the second test "
                         "and heavier volume on the break make it clearer.", show="Complete on a close. Volume helps."),
                dict(say="The measured move projects the pattern's height from the neckline. It's a rough guide, "
                         "not a promise.", show="Measured move = a rough guide"),
                dict(say="Patterns fail. If price breaks back beyond the tops or bottoms, the idea is wrong.",
                     show="Beyond the tops or bottoms = wrong"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn the triple top and the triple bottom, where "
                         "price tests a level three times.", show="Next: Triple Top and Triple Bottom"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding five double tops and "
                         "five double bottoms on past charts.", show="Practice: 5 double tops and 5 bottoms"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-14  (topics 179, 180)
    "b14_triple_top_bottom": dict(
        code="B-14", track="B", topics=[179, 180], playlist=PRICE_ACTION,
        title="Triple Top and Triple Bottom",
        titles=["Triple Top and Triple Bottom Chart Patterns Explained for Beginners",
                "How to Read a Triple Top and Triple Bottom (Full Price Action Lesson)",
                "Triple Top vs Double Top: Neckline, Measured Move and Failed Patterns"],
        thumb=("TRIPLE TOP", "& TRIPLE", "BOTTOM"), thumb_tag="FULL LESSON",
        thumb_setup="sr_flip", panel_tag="PRICE ACTION\nlesson 14",
        level="Price Action Masterclass - lesson 14", seo_setup="sr_flip",
        extra_tags=["triple top", "triple bottom", "triple top pattern", "triple bottom pattern",
                    "chart patterns for beginners", "neckline", "measured move", "reversal patterns",
                    "price action for beginners"],
        hashtags=["#tripletop", "#chartpatterns", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 14 of the Price Action Masterclass. Learn the triple top and the triple bottom: three "
                 "tests of the same level, the neckline, the confirming close, volume clues and the measured move "
                 "as a rough guide. A worked example with example numbers compares a break entry with a retest "
                 "entry. Includes an honest failed pattern, how a triple top differs from a plain range, a "
                 "checklist and a quiz."),
        objectives=["What a triple top and a triple bottom are",
                    "How they differ from a double top and a range",
                    "Is a third test a strong level or a tired one?",
                    "The neckline, volume and the measured move",
                    "A worked example: break entry vs retest entry",
                    "A failed pattern, a checklist, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="THREE TRIES", noise=0.02, path=_TT_PATH,
                 marks=[dict(kind="point", at=8, where="high", phase=1),
                        dict(kind="point", at=17, where="high", phase=1),
                        dict(kind="point", at=26, where="high", phase=2),
                        dict(kind="seg", x0=11, y0=0.56, x1=37, y1=0.55, label="NECKLINE", phase=3)],
                 segs=[
                     dict(upto=18, phase=1,
                          say="In the last lesson, buyers failed twice at the same high. But sometimes they try a "
                              "third time."),
                     dict(upto=27, phase=2,
                          say="Here, price reaches the same ceiling three times, and is turned back three times."),
                     dict(upto=40, phase=3,
                          say="When price then breaks the lows between those tops, traders call it a triple top. "
                              "Today you'll learn the triple top and the triple bottom, and how to tell them from "
                              "a simple range."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a triple top and a triple bottom are, and how they differ from the double "
                         "top.", show="The patterns, and how they differ"),
                dict(say="Second, an honest question: does a third test make a level stronger, or more tired?",
                     show="A strong level, or a tired one?"),
                dict(say="Then the neckline, volume clues, and the measured move as a rough guide.",
                     show="Neckline, volume, measured move"),
                dict(say="A worked example with example numbers, comparing a break entry with a retest entry.",
                     show="Worked example: break vs retest"),
                dict(say="And finally, a failed pattern, common mistakes, a checklist, and a quiz.",
                     show="A failed pattern, a checklist, and a quiz"),
            ]),
            dict(id="what", chapter="What is a triple top?", kind="cards", heading="What is a triple top?", segs=[
                dict(say="Let's define it.", show=None),
                dict(say="A triple top is a reversal pattern that can form after an uptrend. Price makes three "
                         "highs at about the same level, with two dips in between.",
                     show="TRIPLE TOP: three highs at about one level"),
                dict(say="The line through the two dips is the neckline. It can be flat, or slightly sloped.",
                     show="Neckline: the line through the two dips"),
                dict(say="The story: buyers push up to the same ceiling three times, and sellers turn them back "
                         "every time. Eventually, buyers give up.", show="Buyers fail three times"),
                dict(say="A triple bottom is the mirror image, after a downtrend. Three lows at about the same "
                         "level, and a neckline through the two rallies between them.",
                     show="TRIPLE BOTTOM: three lows, the mirror image"),
                dict(say="Just like the double top, the pattern is only complete when price closes beyond the "
                         "neckline. Three tops alone are just a range.", show="Complete only on a close beyond the neckline"),
            ]),
            dict(id="anatomy", chapter="A triple top, step by step", kind="pattern", noise=0.02, volume=True,
                 path=_TT_PATH, vol=_TT_VOL,
                 panel=["Uptrend", "Top 1", "Top 2", "Top 3", "Close below"],
                 marks=[dict(kind="point", at=8, where="high", label="1", phase=2),
                        dict(kind="point", at=17, where="high", label="2", phase=3),
                        dict(kind="seg", x0=11, y0=0.56, x1=37, y1=0.55, label="NECKLINE", phase=3),
                        dict(kind="point", at=26, where="high", label="3", phase=4),
                        dict(kind="arrow", at=30, where="low", text="CLOSE BELOW", dx=-5, dy=0.2, color="down",
                             phase=5)],
                 segs=[
                     dict(upto=7, phase=1,
                          say="Let's build one. This is an illustrative example, not a real market. It starts with "
                              "an uptrend."),
                     dict(upto=9, phase=2,
                          say="Price makes the first top and pulls back. At this point it's just a normal pause."),
                     dict(upto=18, phase=3,
                          say="It rallies to a second top near the first, and pulls back again. Now we can draw a "
                              "neckline through the two dips."),
                     dict(upto=27, phase=4,
                          say="A third rally stalls at the same level, on lighter volume. Buyers are losing "
                              "interest."),
                     dict(upto=31, phase=5,
                          say="Then a candle closes below the neckline, with a jump in volume. Now the triple top "
                              "is complete."),
                     dict(upto=40, phase=5,
                          say="Here, price retests the neckline from below, and then falls. A retest like this "
                              "is common, but it doesn't always happen."),
                 ]),
            dict(id="bottom", chapter="The triple bottom", kind="pattern", dir="bear", noise=0.02, volume=True,
                 path=_TT_PATH, vol=_TT_VOL,
                 marks=[dict(kind="point", at=8, where="high", label="1", phase=1),
                        dict(kind="point", at=17, where="high", label="2", phase=1),
                        dict(kind="point", at=26, where="high", label="3", phase=1),
                        dict(kind="seg", x0=11, y0=0.56, x1=37, y1=0.55, label="NECKLINE", phase=2),
                        dict(kind="arrow", at=30, where="low", text="CLOSE ABOVE", dx=-5, dy=0.2, color="up",
                             phase=3)],
                 segs=[
                     dict(upto=27, phase=1, label="THREE LOWS",
                          say="Here's the triple bottom, the same picture flipped. After a downtrend, price finds "
                              "the same floor three times."),
                     dict(upto=27, phase=2, label="NECKLINE",
                          say="The neckline runs through the two rally highs between the lows."),
                     dict(upto=31, phase=3, label="CLOSE ABOVE",
                          say="It completes when price closes above the neckline. A pickup in volume on the break "
                              "suggests real buying."),
                     dict(upto=40, phase=3, label="RETEST AND RALLY",
                          say="And here, the old neckline is retested from above, holds as support, and price "
                              "moves higher."),
                 ]),
            dict(id="compare", chapter="Double vs triple", kind="compare", heading="Double vs triple",
                 cols=["", "Double top", "Triple top"],
                 rows=[["Tests of the level", "Two", "Three"],
                       ["Neckline", "One low between", "A line through two lows"],
                       ["How common", "More common", "Less common"],
                       ["Takes", "Less time to form", "More time to form"],
                       ["Complete when", "A close below the neckline", "A close below the neckline"]],
                 segs=[
                     dict(rows=0, say="How is a triple top different from a double top?"),
                     dict(rows=1, say="The obvious part: two tests of the level, or three."),
                     dict(rows=2, say="A double top's neckline is the single low between the tops. A triple top's "
                                      "neckline is a line through two lows, so it may slope a little."),
                     dict(rows=3, say="Triple tops are less common. Often, what starts as a possible double top just "
                                      "turns into a range, and a third test appears."),
                     dict(rows=4, say="A triple top takes longer to form, so it often covers more time, and many "
                                      "traders see that as more meaningful."),
                     dict(rows=5, say="And the most important part is the same. Neither is complete until price "
                                      "closes below the neckline."),
                 ]),
            dict(id="strong_tired", chapter="Strong level or tired level?", kind="cards",
                 heading="Strong level or tired level?", segs=[
                     dict(say="Here's an honest puzzle about three tests.", show=None),
                     dict(say="One view says a level that turns price back three times is strong. Sellers keep "
                              "defending it.", show="View 1: three tests = a strong ceiling"),
                     dict(say="Another view, which you met in the supply and demand lesson, says every test uses up "
                              "some of the waiting orders. So a level tested again and again may be getting "
                              "weaker.", show="View 2: each test uses up orders"),
                     dict(say="Both can be true at different times. That's exactly why you don't guess at the third "
                              "top.", show="Both happen. So don't guess."),
                     dict(say="Instead, you let price decide. A close below the neckline says the sellers won. A "
                              "close above the tops says the buyers won.",
                          show="Below the neckline: sellers. Above the tops: buyers."),
                     dict(say="Until one of those happens, a triple top is really just a range, and range rules "
                              "apply.", show="Until then, it's a range"),
                 ]),
            dict(id="volume", chapter="Volume clues", kind="cards", heading="Volume clues", segs=[
                dict(say="Volume can add useful clues, if your chart shows it. Volume is how much trading happens "
                         "in each candle.", show=None),
                dict(say="In a classic triple top, volume is often heaviest on the first rally, and lighter on each "
                         "test after that. Fewer buyers are willing to pay those prices.",
                     show="Lighter volume on each new test"),
                dict(say="On the break of the neckline, a jump in volume suggests many traders are selling at "
                         "once, which makes the break more convincing.", show="Heavier volume on the break"),
                dict(say="For a triple bottom, it's the same idea: quieter tests of the lows, then busy trading "
                         "on the break above the neckline.", show="Triple bottom: quiet lows, busy break"),
                dict(say="But volume is a clue, not a rule. Plenty of patterns work without it, and some fail "
                         "with it. Let the close beyond the neckline make the final call.",
                     show="A clue, not a rule"),
            ]),
            dict(id="measure", chapter="The measured move", kind="pattern", noise=0.02, path=_TT_PATH,
                 marks=[dict(kind="seg", x0=11, y0=0.56, x1=37, y1=0.55, label="NECKLINE", phase=1),
                        dict(kind="measure", x=21.5, y0=0.77, y1=0.555, label="HEIGHT", color="muted", phase=1),
                        dict(kind="measure", x=40, y0=0.55, y1=0.34, label="SAME", phase=2),
                        dict(kind="hline", y=0.34, x0=31, x1=39.5, label="ROUGH TARGET", color="target",
                             dashed=True, phase=2)],
                 segs=[
                     dict(upto=27, phase=1, label="MEASURE THE HEIGHT",
                          say="The measured move works the same way as with the double top. Measure the height of "
                              "the pattern, from the tops down to the neckline."),
                     dict(upto=31, phase=2, label="PROJECT IT",
                          say="Then project that same distance down from the break of the neckline. That gives a "
                              "rough first target."),
                     dict(upto=40, phase=2, label="A ROUGH GUIDE",
                          say="In this illustrative example, price got there. But it's a rule of thumb, not a "
                              "promise. Many moves stop short of it, so some traders take part of the profit "
                              "earlier."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.02,
                 path=[[0, 0.22], [8, 0.80], [12, 0.56], [17, 0.80], [21, 0.56], [26, 0.79], [30, 0.48],
                       [33, 0.56], [39, 0.28]],
                 panel=["Tops 80, neck 74", "Target 68", "Break: 0.67R", "Retest: 3R", "Result"],
                 marks=[dict(kind="hline", y=0.80, x0=7, label="TOPS 80", dashed=True, phase=1),
                        dict(kind="hline", y=0.56, x0=11, label="NECKLINE 74", phase=1),
                        dict(kind="hline", y=0.32, x0=28, label="TARGET 68", color="target", phase=2),
                        dict(kind="hline", y=0.82, x0=27, x1=34, label="WIDE STOP 80.50", color="stop", dashed=True,
                             phase=3, until=4),
                        dict(kind="hline", y=0.64, x0=31, x1=38, label="STOP 76", color="stop", phase=4)],
                 segs=[
                     dict(upto=27, phase=1, step=0,
                          say="Let's work through example numbers. These are made-up teaching numbers, not a real "
                              "trade. The three tops are near 80, and the neckline is at 74."),
                     dict(upto=27, phase=2, step=1,
                          say="The height is 80 minus 74, which is 6. So the rough measured target is 74 minus 6, "
                              "which is 68."),
                     dict(upto=31, phase=3, step=2,
                          say="Option one: sell on the break. A candle closes near 73. With a stop above the tops at "
                              "80.50, the risk is 7.50, and the reward to 68 is only 5. That's about 0.67 R. Not "
                              "worth it."),
                     dict(upto=34, phase=4, step=3,
                          say="Option two: wait for a retest. Price comes back to 74 and stalls. Selling at 74 "
                              "with a stop at 76 risks 2 to make 6. That's 3 R."),
                     dict(upto=34, phase=4, step=3,
                          say="Risking 200 dollars with a stop distance of 2 means 100 shares. The loss at the stop "
                              "would be about 200 dollars, as planned."),
                     dict(upto=40, phase=4, step=4,
                          say="In this example, the retest came, and price reached 68. If it hadn't come back, the "
                              "patient trader would simply have missed the trade, and that's fine too."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.02, volume=True,
                 path=[[0, 0.22], [8, 0.74], [12, 0.56], [17, 0.75], [21, 0.58], [26, 0.74], [29, 0.62],
                       [33, 0.90], [36, 0.84], [40, 0.98]], vol=[[31, 2.2], [32, 1.8]],
                 marks=[dict(kind="hline", y=0.745, x0=7, label="RESISTANCE", dashed=True, color="stop", phase=1),
                        dict(kind="seg", x0=11, y0=0.56, x1=31, y1=0.58, label="NECKLINE", phase=1),
                        dict(kind="arrow", at=33, where="high", text="BREAKOUT UP", dx=-6, dy=0.06, color="up",
                             phase=2)],
                 segs=[
                     dict(upto=27, phase=1, label="THREE TOPS",
                          say="Now an honest failure. Illustrative again. Price tests the same ceiling three "
                              "times, and some traders are already selling, sure it's a triple top."),
                     dict(upto=30, phase=1, label="NO BREAK",
                          say="But the pullback after the third top is shallow. Price never gets close to the "
                              "neckline."),
                     dict(upto=34, phase=2, label="BREAKOUT",
                          say="Then buyers break through the ceiling on strong volume. The level that held three "
                              "times finally gives way, and the early sellers are stopped out."),
                     dict(upto=41, phase=2, label="BREAKOUT",
                          say="That's the other side of three tests. A level that has been hit again and again can "
                              "break, and when it does, the move can be fast. Always respect the stop."),
                 ]),
            dict(id="range", chapter="Triple top or just a range?", kind="cards",
                 heading="Triple top or just a range?", segs=[
                     dict(say="A triple top can look a lot like a range. So how do you tell them apart?", show=None),
                     dict(say="Context. A triple top forms after a clear uptrend. A range in the middle of nowhere, "
                              "with no trend before it, is just a range.", show="A trend before it, or not?"),
                     dict(say="Lower lows inside. If the dips between the tops are getting deeper, sellers are "
                              "gaining strength.", show="Deeper dips = sellers gaining"),
                     dict(say="In a triple bottom it works in reverse. If the rallies between the lows are "
                              "getting higher, buyers are gaining strength.", show="Higher rallies in a triple bottom = buyers"),
                     dict(say="The break decides. Until price closes beyond the neckline, treat it as a range and "
                              "use what you learned in the consolidation lesson.",
                          show="No break yet = treat it as a range"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with triple tops and bottoms.", show=None),
                dict(say="One: selling the third top before anything has broken. That's a guess, not a pattern.",
                     show="1. Selling the third top early"),
                dict(say="Two: calling any three touches a triple top, even with no trend before it.",
                     show="2. No trend before the pattern"),
                dict(say="Three: a stop that's far too wide for the target. Check the R before you enter.",
                     show="3. A stop too wide for the target"),
                dict(say="Four: forcing the neckline. If the dips are far apart in price, it may not be a clean "
                         "pattern at all.", show="4. Forcing a messy neckline"),
                dict(say="And five: forgetting that the third test can be the one that breaks the level the "
                         "other way.", show="5. Forgetting it can break the other way"),
            ]),
            dict(id="checklist", chapter="A triple top checklist", kind="flow", heading="A triple top checklist",
                 nodes=[("Trend?", "Up before a top"), ("Three tests?", "About one level"),
                        ("Neckline?", "Through the 2 dips"), ("Close beyond?", "A real close"),
                        ("Good R?", "Reward vs risk")],
                 segs=[
                     dict(upto=0, say="Here's the checklist. First, was there a clear trend before the pattern?"),
                     dict(upto=1, say="Second, are there three tests at about the same level, spread out in time?"),
                     dict(upto=2, say="Third, can you draw a clean neckline through the two dips, before the break?"),
                     dict(upto=3, say="Fourth, has a candle closed beyond the neckline?"),
                     dict(upto=4, say="And fifth, is the trade worth it? Compare the distance to your stop with the "
                                      "distance to the rough target. If the reward is smaller than the risk, wait "
                                      "for a retest or skip it."),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Five yeses, or no trade. Flip every step for the triple bottom."),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's how to practise, without risking money.", show=None),
                dict(say="On past charts, find any level that was tested three times.",
                     show="1. Find levels tested three times"),
                dict(say="Before moving forward, write down: was there a trend before it? Where is the neckline?",
                     show="2. Note the trend and the neckline"),
                dict(say="Move forward. Did price break the neckline, or break through the level instead?",
                     show="3. Neckline break, or level break?"),
                dict(say="For each break, work out the R for a break entry and for a retest entry.",
                     show="4. Work out the R both ways"),
                dict(say="After ten examples, you'll have your own honest picture of how these patterns behave.",
                     show="5. Review after 10 examples"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which pattern is forming here?",
                          options=["A double bottom", "A possible triple top", "A trendline bounce"], answer=1,
                          pattern=dict(path=_TT_PATH, noise=0.02, upto=28, phase=1, reveal_upto=31, reveal_phase=2,
                                       marks=[dict(kind="seg", x0=11, y0=0.56, x1=37, y1=0.55, label="NECKLINE",
                                                   phase=1),
                                              dict(kind="arrow", at=30, where="low", text="CLOSE BELOW", dx=-5,
                                                   dy=0.2, color="down", phase=2)])),
                     dict(text="A triple bottom is complete when price…",
                          options=["Makes a third low", "Closes above the neckline", "Closes below the lows"],
                          answer=1,
                          pattern=dict(path=_TT_PATH, dir="bear", noise=0.02, upto=27, phase=1, reveal_upto=31,
                                       reveal_phase=2,
                                       marks=[dict(kind="seg", x0=11, y0=0.56, x1=37, y1=0.55, label="NECKLINE",
                                                   phase=1),
                                              dict(kind="arrow", at=30, where="low", text="CLOSE ABOVE", dx=-5,
                                                   dy=0.2, color="up", phase=2)])),
                     dict(text="Entry 73, stop 80.50, target 68. About how many R?",
                          options=["About 0.67 R", "About 2 R", "About 3 R"], answer=0, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which pattern is forming here? A, a double bottom. B, a "
                             "possible triple top. Or C, a trendline bounce.",
                          "The answer is B, a possible triple top.",
                          "Three highs at about the same level after an uptrend. It only becomes a real triple top "
                          "when price closes below the neckline, like it does here.") +
                       _q(1, "Question two. A triple bottom is complete when price does what? A, makes a third low. "
                             "B, closes above the neckline. Or C, closes below the lows.",
                          "The answer is B, closes above the neckline.",
                          "Three lows alone are just a range. The close above the neckline completes it. A close "
                          "below the lows would mean the pattern failed.") +
                       _q(2, "Question three. These are example numbers. Entry at 73, stop at 80.50, and a target "
                             "of 68. About how many R is that? A, about 0.67 R. B, about 2 R. Or C, about 3 R.",
                          "The answer is A, about 0.67 R.",
                          "The risk is 80.50 minus 73, which is 7.50. The reward is 73 minus 68, which is 5. 5 "
                          "divided by 7.50 is about 0.67 R. The reward is smaller than the risk.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A triple top is three highs at about one level after an uptrend. A triple bottom is "
                         "three lows after a downtrend.", show="Three tests of one level, after a trend"),
                dict(say="The neckline runs through the two dips, or the two rallies, between the tests.",
                     show="Neckline: through the two dips"),
                dict(say="Until price closes beyond the neckline, it's just a range. A third test can hold, or it "
                         "can break.", show="No close beyond = just a range"),
                dict(say="The measured move is a rough guide. Always compare the reward with the risk, and "
                         "consider a retest entry.", show="Check the R. Consider the retest."),
                dict(say="If price breaks through the tops or bottoms instead, the pattern has failed. Respect "
                         "the stop.", show="Breaks the other way = failed"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn one of the best-known patterns of all: the "
                         "head and shoulders, and the inverse head and shoulders.",
                     show="Next: Head and Shoulders (and Inverse)"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding five levels tested "
                         "three times on past charts.", show="Practice: 5 levels tested three times"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-15  (topics 181, 182)
    "b15_head_and_shoulders": dict(
        code="B-15", track="B", topics=[181, 182], playlist=PRICE_ACTION,
        title="Head and Shoulders (and Inverse)",
        titles=["Head and Shoulders Pattern Explained: Neckline, Measured Move and Failures",
                "Inverse Head and Shoulders Explained for Beginners (Full Price Action Lesson)",
                "How to Read Head and Shoulders and Inverse Head and Shoulders Chart Patterns"],
        thumb=("H & S", "PATTERN", "+ INVERSE"), thumb_tag="FULL LESSON",
        thumb_setup="structure", panel_tag="PRICE ACTION\nlesson 15",
        level="Price Action Masterclass - lesson 15", seo_setup="structure",
        extra_tags=["head and shoulders", "inverse head and shoulders", "head and shoulders pattern",
                    "neckline", "measured move", "reversal chart patterns", "chart patterns for beginners",
                    "price action for beginners"],
        hashtags=["#headandshoulders", "#chartpatterns", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 15 of the Price Action Masterclass. Learn the head and shoulders and the inverse head and "
                 "shoulders step by step: the left shoulder, the head, the right shoulder, the neckline and the "
                 "close that completes the pattern. See how the pattern connects to market structure, what volume "
                 "can add, the measured move as a rough guide, and a worked example with example numbers. "
                 "Includes an honest failed pattern, a checklist and a quiz."),
        objectives=["The parts of a head and shoulders pattern",
                    "The neckline: flat or sloped",
                    "The inverse head and shoulders",
                    "How the pattern connects to market structure",
                    "The measured move and a worked example with numbers",
                    "A failed pattern, a checklist, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A PATTERN WITH A STORY", noise=0.02,
                 path=_HS_PATH,
                 marks=[dict(kind="point", at=8, where="high", phase=1),
                        dict(kind="point", at=19, where="high", phase=1),
                        dict(kind="point", at=29, where="high", phase=1),
                        dict(kind="seg", x0=8, y0=0.4933, x1=40, y1=0.5467, label="NECKLINE", phase=2)],
                 segs=[
                     dict(upto=30, phase=1,
                          say="A high, then a higher high, then a lower high. Three peaks, with the middle one "
                              "standing tallest."),
                     dict(upto=30, phase=2,
                          say="Traders say it looks like a head with a shoulder on each side, and the line under "
                              "it is called the neckline."),
                     dict(upto=43, phase=2,
                          say="It's one of the best-known chart patterns. In this lesson you'll learn how to read "
                              "the head and shoulders and its mirror image, the inverse, and why it doesn't always "
                              "work."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the parts of the pattern, step by step, and the neckline.",
                     show="The parts, and the neckline"),
                dict(say="Second, the inverse head and shoulders, the bullish mirror image.",
                     show="The inverse head and shoulders"),
                dict(say="Then how the pattern connects to the market structure you've already learned.",
                     show="How it connects to market structure"),
                dict(say="We'll look at volume, the measured move, and a worked example with example numbers.",
                     show="Volume, measured move, worked example"),
                dict(say="And finally, a failed pattern, common mistakes, a checklist, and a quiz.",
                     show="A failed pattern, a checklist, and a quiz"),
            ]),
            dict(id="what", chapter="What is head and shoulders?", kind="cards",
                 heading="What is head and shoulders?", segs=[
                     dict(say="Let's define the parts.", show=None),
                     dict(say="A head and shoulders is a reversal pattern that can form after an uptrend. It has "
                              "three peaks.", show="A reversal pattern with three peaks"),
                     dict(say="The left shoulder is a peak in the uptrend. The head is a higher peak after it. The "
                              "right shoulder is a lower peak, roughly level with the left one.",
                          show="Left shoulder, head, right shoulder"),
                     dict(say="The neckline is the line through the two lows between the peaks: the low after the "
                              "left shoulder, and the low after the head.",
                          show="Neckline: through the two lows"),
                     dict(say="The story is that buyers make one last push to a new high, the head, but can't "
                              "follow through. The right shoulder shows they're running out of strength.",
                          show="The right shoulder = buyers getting weaker"),
                     dict(say="Like every pattern in this series, it's only complete when price closes below the "
                              "neckline. Before that, it's a possible head and shoulders.",
                          show="Complete only on a close below the neckline"),
                 ]),
            dict(id="anatomy", chapter="Step by step", kind="pattern", noise=0.02,
                 volume=True, path=_HS_PATH, vol=_HS_VOL,
                 panel=["Left shoulder", "Head", "Right shoulder", "Neckline", "Close below"],
                 marks=[dict(kind="point", at=8, where="high", label="LS", phase=1),
                        dict(kind="point", at=19, where="high", label="HEAD", phase=2),
                        dict(kind="point", at=29, where="high", label="RS", phase=3),
                        dict(kind="seg", x0=8, y0=0.4933, x1=40, y1=0.5467, label="NECK", phase=4),
                        dict(kind="arrow", at=33, where="low", text="CLOSE BELOW", dx=-6, dy=0.2, color="down",
                             phase=5)],
                 segs=[
                     dict(upto=9, phase=1,
                          say="Let's build one, step by step. This is an illustrative example, not a real market. "
                              "In an uptrend, price makes a peak. That will become the left shoulder."),
                     dict(upto=20, phase=2,
                          say="After a pullback, buyers push to a new, higher peak. That's the head. So far, this "
                              "still looks like a healthy uptrend."),
                     dict(upto=30, phase=3,
                          say="Price pulls back again, then rallies to a lower peak, about level with the left "
                              "shoulder. That's the right shoulder, and volume is lighter on it."),
                     dict(upto=30, phase=4,
                          say="Now we draw the neckline through the two lows between the peaks. Here it slopes "
                              "up a little, which is common."),
                     dict(upto=34, phase=5,
                          say="Then a candle closes below the neckline, with a jump in volume. Now the head and "
                              "shoulders is complete."),
                     dict(upto=43, phase=5,
                          say="Here, price retests the neckline from below and then falls further. Retests like "
                              "this are common, but they don't always happen. Many breaks just keep going."),
                 ]),
            dict(id="neckline", chapter="The neckline: flat or sloped", kind="cards",
                 heading="The neckline: flat or sloped", segs=[
                     dict(say="The neckline deserves a closer look.", show=None),
                     dict(say="It's drawn through the two lows between the peaks, so it can be flat, slope up, or "
                              "slope down.", show="Flat, sloping up, or sloping down"),
                     dict(say="A sloped neckline means the break level changes over time. Always read the "
                              "neckline's value at the candle you're looking at, not where it started.",
                          show="Read the line where price is NOW"),
                     dict(say="Some traders see a neckline that slopes down as a sign of weaker buyers, because "
                              "the second low was lower than the first.",
                          show="Sloping down: the second low was lower"),
                     dict(say="Others prefer a flat neckline, simply because it's clearer, and there's less "
                              "argument about where it is.", show="Flat: the clearest to read"),
                     dict(say="Whatever the slope, draw it before the break, and don't redraw it afterwards to "
                              "make a break look cleaner.", show="Draw it first. Don't redraw it."),
                 ]),
            dict(id="inverse", chapter="The inverse pattern", kind="pattern", dir="bear", noise=0.02,
                 volume=True, path=_HS_PATH, vol=_HS_VOL,
                 marks=[dict(kind="point", at=8, where="high", label="LS", phase=1),
                        dict(kind="point", at=19, where="high", label="HEAD", phase=1),
                        dict(kind="point", at=29, where="high", label="RS", phase=1),
                        dict(kind="seg", x0=8, y0=0.4933, x1=40, y1=0.5467, label="NECK", phase=2),
                        dict(kind="arrow", at=33, where="low", text="CLOSE ABOVE", dx=-6, dy=0.2, color="up",
                             phase=3)],
                 segs=[
                     dict(upto=30, phase=1, label="THREE LOWS",
                          say="The inverse head and shoulders is the same pattern, upside down. It can form after a "
                              "downtrend. The head is the lowest low, with a higher low on each side."),
                     dict(upto=30, phase=2, label="NECKLINE",
                          say="The neckline runs through the two rally highs between the lows."),
                     dict(upto=34, phase=3, label="CLOSE ABOVE",
                          say="It completes when price closes above the neckline. Many traders want to see volume "
                              "pick up on that break, as a sign that buyers are really stepping in."),
                     dict(upto=43, phase=3, label="RETEST AND RALLY",
                          say="Here, the old neckline is retested from above, holds, and price moves higher. The "
                              "story is that sellers made one last push to a new low, and failed."),
                 ]),
            dict(id="compare", chapter="Normal vs inverse", kind="compare", heading="Normal vs inverse",
                 cols=["", "Head and shoulders", "Inverse"],
                 rows=[["Forms after", "An uptrend", "A downtrend"],
                       ["The head", "The highest peak", "The lowest low"],
                       ["Neckline", "Through the two lows", "Through the two highs"],
                       ["Complete when", "A close below the neckline", "A close above the neckline"],
                       ["Wrong if", "Price breaks above the head", "Price breaks below the head"]],
                 segs=[
                     dict(rows=0, say="Here are the two side by side."),
                     dict(rows=1, say="The normal pattern forms after an uptrend, and warns that it may be ending. "
                                      "The inverse forms after a downtrend."),
                     dict(rows=2, say="In the normal pattern, the head is the highest peak. In the inverse, it's the "
                                      "lowest low."),
                     dict(rows=3, say="The neckline runs through the two lows in the normal pattern, and through the "
                                      "two highs in the inverse."),
                     dict(rows=4, say="Each one completes with a close beyond the neckline: below for the normal "
                                      "pattern, above for the inverse."),
                     dict(rows=5, say="And each one is clearly wrong if price runs past the head. Many traders use "
                                      "the right shoulder for the stop, and treat a break past the head as full "
                                      "proof that the pattern failed."),
                 ]),
            dict(id="structure", chapter="It's really market structure", kind="cards",
                 heading="It's really market structure", segs=[
                     dict(say="Here's something that makes this pattern much easier to understand.", show=None),
                     dict(say="Look at it with the market structure lessons in mind. The head is the last higher "
                              "high of the uptrend.", show="The head = the last higher high"),
                     dict(say="The low after the head is a higher low. Then the right shoulder is a lower high. "
                              "That's the first warning, just like in the structure shift lesson.",
                          show="The right shoulder = a lower high"),
                     dict(say="And the neckline break is a close below that last higher low. That's a market "
                              "structure shift.", show="Neckline break = a structure shift"),
                     dict(say="So a head and shoulders isn't magic. It's a named picture of an uptrend failing to "
                              "make a new high, and then breaking its last higher low.",
                          show="A named picture of a trend failing"),
                     dict(say="That also tells you where the idea is invalidated: back above the right shoulder, "
                              "and certainly above the head.", show="Invalid above the right shoulder"),
                 ]),
            dict(id="volume", chapter="Volume clues", kind="cards", heading="Volume clues", segs=[
                dict(say="If your chart shows volume, it can add useful clues.", show=None),
                dict(say="In the classic description, volume is often strong on the left shoulder, a bit "
                         "weaker on the head, and weaker again on the right shoulder.",
                     show="Often lighter volume on each new peak"),
                dict(say="Fading volume on the rallies suggests fewer buyers are willing to chase higher prices.",
                     show="Fading rallies = fewer buyers"),
                dict(say="A jump in volume on the neckline break makes the break more convincing.",
                     show="Heavier volume on the break"),
                dict(say="For the inverse pattern, many traders pay extra attention to rising volume on the break "
                         "above the neckline.", show="Inverse: watch volume on the break"),
                dict(say="But volume is a clue, not a rule. The close beyond the neckline is what completes the "
                         "pattern.", show="A clue, not a rule"),
            ]),
            dict(id="measure", chapter="The measured move", kind="pattern", noise=0.02, path=_HS_PATH,
                 marks=[dict(kind="seg", x0=8, y0=0.4933, x1=40, y1=0.5467, label="NECK", phase=1),
                        dict(kind="measure", x=20.6, y0=0.82, y1=0.515, label="HEIGHT", color="muted", phase=1),
                        dict(kind="measure", x=41, y0=0.535, y1=0.225, label="SAME", phase=2),
                        dict(kind="hline", y=0.225, x0=33, x1=40.5, label="ROUGH TARGET", color="target",
                             dashed=True, phase=2)],
                 segs=[
                     dict(upto=30, phase=1, label="MEASURE THE HEIGHT",
                          say="The measured move works like it did for the double and triple tops. Measure from "
                              "the top of the head straight down to the neckline below it."),
                     dict(upto=34, phase=2, label="PROJECT IT",
                          say="Then project that same distance down from the point where price breaks the "
                              "neckline. That's a rough first target."),
                     dict(upto=43, phase=2, label="A ROUGH GUIDE",
                          say="In this illustrative example, price got there. Real moves often stop short, so "
                              "treat it as a rough guide for planning, not a promise."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.02,
                 path=[[0, 0.30], [8, 0.70], [12, 0.60], [19, 0.84], [24, 0.60], [29, 0.70], [33, 0.52],
                       [36, 0.60], [42, 0.33]],
                 panel=["Head 112", "Neckline 100", "Target 88", "Sell 100, stop 106", "Result"],
                 marks=[dict(kind="point", at=19, where="high", label="HEAD 112", phase=1),
                        dict(kind="point", at=29, where="high", label="RS 105", phase=1),
                        dict(kind="hline", y=0.60, x0=11, label="NECKLINE 100", phase=2),
                        dict(kind="measure", x=20.6, y0=0.84, y1=0.60, label="12", color="muted", phase=3),
                        dict(kind="hline", y=0.36, x0=31, label="TARGET 88", color="target", phase=3),
                        dict(kind="hline", y=0.72, x0=31, x1=40, label="STOP 106", color="stop", phase=4)],
                 segs=[
                     dict(upto=30, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers, not a real trade. The head "
                              "is at 112, and both shoulders are near 105."),
                     dict(upto=30, phase=2, step=1,
                          say="The neckline is flat at 100 in this example, to keep the maths simple."),
                     dict(upto=30, phase=3, step=2,
                          say="The height is 112 minus 100, which is 12. So the rough measured target is 100 minus "
                              "12, which is 88."),
                     dict(upto=37, phase=4, step=3,
                          say="Price closes below 100, then retests it from below. A trader sells at 100, with the "
                              "stop above the right shoulder at 106. The risk is 6 per share."),
                     dict(upto=37, phase=4, step=3,
                          say="The reward to 88 is 12, which is twice the risk, so 2 R. Risking 300 dollars with a "
                              "stop distance of 6 means 300 divided by 6, or 50 shares."),
                     dict(upto=43, phase=4, step=4,
                          say="In this example, price reached 88. But if it had climbed back above 106, the trade "
                              "would have been stopped out for a loss of about 300 dollars, as planned."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.02,
                 path=[[0, 0.20], [8, 0.62], [12, 0.50], [19, 0.80], [24, 0.52], [29, 0.65], [32, 0.55],
                       [38, 0.86], [42, 0.95]],
                 marks=[dict(kind="seg", x0=8, y0=0.4933, x1=36, y1=0.54, label="NECK", phase=1),
                        dict(kind="hline", y=0.80, x0=18, label="HEAD", dashed=True, color="stop", phase=1),
                        dict(kind="arrow", at=32, where="low", text="NO CLOSE BELOW", dx=-4, dy=0.24,
                             color="accent", phase=2),
                        dict(kind="arrow", at=38, where="high", text="ABOVE THE HEAD", dx=-7, dy=0.04,
                             color="stop", phase=3)],
                 segs=[
                     dict(upto=30, phase=1, label="LOOKS PERFECT",
                          say="Now an honest failure. Illustrative again. This one looks like a textbook head and "
                              "shoulders: two shoulders, a head, and a neat neckline."),
                     dict(upto=33, phase=2, label="NO BREAK",
                          say="Price drops toward the neckline, and some traders sell early. But it never closes "
                              "below the line. Buyers step in right there."),
                     dict(upto=39, phase=3, label="FAILED",
                          say="Then price rallies through the right shoulder, and then above the head. The pattern "
                              "has failed, and the uptrend carries on."),
                     dict(upto=43, phase=3, label="FAILED",
                          say="Failed patterns like this can be fast, because early sellers rush to buy back. Some "
                              "traders even watch for these failures as signals of their own. Either way, the "
                              "stop protects you."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with this pattern.", show=None),
                dict(say="One: selling the right shoulder before the neckline breaks. That's guessing.",
                     show="1. Selling before the neckline breaks"),
                dict(say="Two: seeing heads and shoulders in every wiggle. A real one needs a clear trend "
                         "before it, and clear peaks.", show="2. Seeing the pattern in every wiggle"),
                dict(say="Three: shoulders wildly out of balance. If the right shoulder is far above the left, "
                         "or the pattern is tiny, be careful.", show="3. Lopsided or tiny patterns"),
                dict(say="Four: redrawing the neckline after the fact, to make a break look cleaner.",
                     show="4. Redrawing the neckline"),
                dict(say="Five: treating the measured move as a promise, and moving the stop instead of taking "
                         "the loss.", show="5. The target as a promise, the stop moved"),
                dict(say="And six: ignoring the higher timeframe. A head and shoulders on a five minute chart may "
                         "be a small pullback in a strong daily uptrend.", show="6. Ignoring the higher timeframe"),
            ]),
            dict(id="checklist", chapter="The checklist", kind="flow",
                 heading="Head and shoulders checklist",
                 nodes=[("Trend?", "Up before it"), ("Three peaks?", "Head is highest"),
                        ("Neckline?", "Drawn in advance"), ("Close below?", "A real close"),
                        ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a checklist. First, was there a clear uptrend before the pattern, or a "
                                      "downtrend for the inverse?"),
                     dict(upto=1, say="Second, are there three clear peaks, with the head standing above both "
                                      "shoulders?"),
                     dict(upto=2, say="Third, did you draw the neckline before price got to it?"),
                     dict(upto=3, say="Fourth, has a candle actually closed beyond the neckline?"),
                     dict(upto=4, say="And fifth, do you have a full plan: entry on the break or the retest, a stop "
                                      "above the right shoulder, a size, and a target worth the risk?"),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="Five yeses, or no trade. Flip every step for the inverse pattern."),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's how to practise, without risking money.", show=None),
                dict(say="Scroll back on past charts and find five possible heads and shoulders, and five possible "
                         "inverse patterns.", show="1. Find 5 normal and 5 inverse"),
                dict(say="For each one, label the shoulders and the head, and draw the neckline before moving on.",
                     show="2. Label the parts, draw the neckline"),
                dict(say="Move forward. Did price close beyond the neckline, or did it run past the head?",
                     show="3. Completed, or failed?"),
                dict(say="For the completed ones, note how far price went compared with the measured move.",
                     show="4. Compare with the measured move"),
                dict(say="Keep your notes. After ten patterns, you'll know far more than any single example can "
                         "teach.", show="5. Review after 10 patterns"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="In this head and shoulders, which peak is the head?",
                          options=["The first peak", "The highest, middle peak", "The last peak"], answer=1,
                          pattern=dict(path=_HS_PATH, noise=0.02, upto=30, phase=1, reveal_upto=30, reveal_phase=2,
                                       marks=[dict(kind="point", at=19, where="high", label="HEAD", phase=2)])),
                     dict(text="Which pattern is this?",
                          options=["A head and shoulders", "An inverse head and shoulders", "A double top"],
                          answer=1,
                          pattern=dict(path=_HS_PATH, dir="bear", noise=0.02, upto=34, phase=1, reveal_upto=34,
                                       reveal_phase=1,
                                       marks=[dict(kind="seg", x0=8, y0=0.4933, x1=40, y1=0.5467, label="NECK",
                                                   phase=1)])),
                     dict(text="Head 112, neckline 100. The rough measured target is…",
                          options=["88", "100", "106"], answer=0, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In this head and shoulders pattern, which peak is the head? "
                             "A, the first peak. B, the highest, middle peak. Or C, the last peak.",
                          "The answer is B, the highest, middle peak.",
                          "The head is the highest peak, with a lower shoulder on each side. The last peak is the "
                          "right shoulder.") +
                       _q(1, "Question two. Which pattern is this? A, a head and shoulders. B, an inverse head and "
                             "shoulders. Or C, a double top.",
                          "The answer is B, an inverse head and shoulders.",
                          "Three lows after a downtrend, with the lowest in the middle, and a close above the "
                          "neckline.") +
                       _q(2, "Question three. These are example numbers. The head is at 112 and the neckline is at "
                             "100. What is the rough measured target? A, 88. B, 100. Or C, 106.",
                          "The answer is A, 88.",
                          "The height is 112 minus 100, which is 12. Projected down from the neckline, 100 minus "
                          "12 is 88. It's a rough guide, not a promise.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A head and shoulders has a left shoulder, a higher head, and a lower right shoulder, "
                         "after an uptrend.", show="Left shoulder, head, right shoulder"),
                dict(say="The neckline runs through the two lows between them. It's complete only on a close "
                         "below it.", show="Complete only on a close beyond the neckline"),
                dict(say="The inverse is the mirror image after a downtrend, and completes on a close above its "
                         "neckline.", show="Inverse: the mirror image"),
                dict(say="Underneath, it's market structure: a lower high, then a break of the last higher low.",
                     show="Underneath: a structure shift"),
                dict(say="The measured move is a rough guide. The pattern fails if price runs past the head, so "
                         "plan the stop first.", show="Measured move = rough. Plan the stop."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn triangles: ascending, descending and "
                         "symmetrical.", show="Next: Triangles"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding five normal and five "
                         "inverse patterns on past charts.", show="Practice: 5 normal and 5 inverse"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
}
