"""lessons_part_b4.py - B-22, B-23, B-24, B-25, B-27, B-28 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

# ---------------------------------------------------------------- shared pattern shapes (bull versions)
# B-22: broadening formation (megaphone). Highs 4/13/23 rise along (4,0.60)-(23,0.76); lows 8/18/28 fall along
# (8,0.40)-(28,0.26). Then a bounce from the lower line.
_BROAD_PATH = [[0, 0.50], [4, 0.60], [8, 0.40], [13, 0.68], [18, 0.33], [23, 0.76], [28, 0.26], [33, 0.52],
               [35, 0.47]]
_BROAD_UP = dict(kind="seg", x0=2, y0=0.583, x1=26, y1=0.785, color="level")
_BROAD_LO = dict(kind="seg", x0=6, y0=0.414, x1=30, y1=0.246, color="level")
# B-22: diamond top (dir="bear" gives the diamond bottom). Upper-left (6,0.62)-(19,0.80), lower-left through
# (9,0.50) and (16,0.42), lower-right through (22,0.44) and (28,0.52), upper-right (19,0.80)-(31,0.64).
# Candle 32 closes at 0.55, below the lower-right line (0.573 there), then price falls.
_DIA_PATH = [[0, 0.25], [6, 0.62], [9, 0.50], [13, 0.72], [16, 0.42], [19, 0.80], [22, 0.44], [25, 0.72],
             [28, 0.52], [30, 0.64], [32, 0.55], [35, 0.40], [37, 0.45], [42, 0.28]]
_DIA_SEGS = [dict(kind="seg", x0=6, y0=0.62, x1=19, y1=0.80, color="level"),
             dict(kind="seg", x0=9, y0=0.50, x1=18.3, y1=0.394, color="level"),
             dict(kind="seg", x0=18.3, y0=0.391, x1=33, y1=0.587, color="level"),
             dict(kind="seg", x0=19, y0=0.80, x1=31, y1=0.64, color="level")]
# B-23: V bottom (dir="bear" gives the V top). Lower highs at 6 (0.75) and 12 (0.60), sharp low at 17 (0.22),
# candle 20 closes at 0.62 above the last lower high, higher low at 24 (0.53), candle 26 closes at 0.58.
_V_PATH = [[0, 0.82], [4, 0.70], [6, 0.75], [10, 0.55], [12, 0.60], [17, 0.22], [20, 0.62], [21, 0.66],
           [24, 0.53], [26, 0.58], [31, 0.84], [33, 0.78], [37, 0.92]]
# B-23: island top (dir="bear" gives the island bottom). Candle 13 closes at 0.50 (high <= 0.535); candle 14
# gaps up (low >= 0.59); island 14-19 (lows >= 0.59, high 0.72 at 17); candle 19 low >= 0.635; candle 20 gaps
# down (high <= 0.55). Empty space: left 0.545-0.58, right 0.56-0.625.
_ISL_PATH = [[0, 0.22], [6, 0.38], [9, 0.33], [13, 0.50], [14, 0.64, "gap"], [17, 0.72], [19, 0.67],
             [20, 0.50, "gap"], [25, 0.34], [27, 0.40], [33, 0.16]]
_ISL_GAPS = [dict(kind="zone", y0=0.545, y1=0.58, x0=12.6, x1=14.4, color="accent"),
             dict(kind="zone", y0=0.56, y1=0.625, x0=18.6, x1=20.4, color="accent")]
# B-24: measured move up (dir="bear" gives the measured move down). A = 0.20 (candle 3), B = 0.50 (13),
# pause down to C = 0.38 (19), candle 21 closes at 0.44, D = C + (B - A) = 0.68 (candle 30).
_MM_PATH = [[0, 0.24], [3, 0.20], [13, 0.50], [15, 0.43], [16, 0.46], [19, 0.38], [21, 0.44], [30, 0.68],
            [34, 0.60]]
_MM_MARKS = [dict(kind="point", at=3, where="low", label="A"),
             dict(kind="point", at=13, where="high", label="B"),
             dict(kind="point", at=19, where="low", label="C"),
             dict(kind="measure", x=14.5, y0=0.20, y1=0.50, label="LEG 1", color="muted"),
             dict(kind="measure", x=31.5, y0=0.38, y1=0.68, label="LEG 2 = LEG 1"),
             dict(kind="hline", y=0.68, x0=20, label="ROUGH TARGET", color="target", dashed=True)]
# B-25: bump and run reversal top (dir="bear" gives the bottom). Lead-in line through the lows at 6 (0.27) and
# 12 (0.34), slope 0.011667: 0.41 at 18, 0.597 at 34, 0.644 at 37, 0.655 at 38. Bump to 0.80 at 24, back to the
# line at 34 (0.60), bounce to 0.67 (36), candle 37 closes 0.66 (above), candle 38 closes 0.56 (below).
_BARR_PATH = [[0, 0.20], [4, 0.30], [6, 0.27], [10, 0.37], [12, 0.34], [16, 0.44], [18, 0.42], [24, 0.80],
              [27, 0.68], [29, 0.72], [34, 0.60], [36, 0.67], [37, 0.66], [38, 0.56], [44, 0.30]]
_BARR_LINE = dict(kind="seg", x0=4, y0=0.2467, x1=41, y1=0.6783, color="level")
_BARR_BUMP = dict(kind="seg", x0=18, y0=0.42, x1=27, y1=0.68, color="muted", dashed=True)
# B-25: Adam and Eve double bottom (dir="bear" gives the top). Adam = sharp low 0.30 at 11, neckline 0.58 at
# 14, Eve = wide rounded low 0.32 at 22, close above the neckline at 31 (>= 0.595), retest low 0.59 at 33,
# height 0.58 - 0.30 = 0.28 -> rough target 0.86 (reached at 38).
_AE_PATH = [[0, 0.82], [6, 0.56], [8, 0.62], [11, 0.30], [14, 0.58], [17, 0.45], [19, 0.37], [22, 0.32],
            [25, 0.35], [27, 0.42], [30, 0.55], [31, 0.64], [33, 0.59], [38, 0.86]]
_AE_NECK = dict(kind="hline", y=0.58, x0=13, label="NECKLINE")
# B-27: opening range on 5-minute candles. First 6 candles (30 minutes) span 0.50-0.60 (high at 1, low at 3);
# candles 6-12 stay inside (max 0.59); candle 13 closes above 0.60; retest low exactly 0.60 at 15.
# Example prices: price = 90 + 20 * y  ->  0.50 = 100, 0.55 = 101, 0.60 = 102, 0.70 = 104, 0.74 = 104.80.
_ORB_PATH = [[0, 0.54], [1, 0.60], [3, 0.50], [5, 0.56], [8, 0.585], [10, 0.53], [12, 0.555], [13, 0.66],
             [15, 0.60], [16, 0.63], [22, 0.74]]
_ORB_ZONE = dict(kind="zone", y0=0.50, y1=0.60, x0=-0.5, x1=5.5, label="OPENING RANGE")
# B-27: initial balance on 5-minute candles. First 12 candles (one hour) span 0.42-0.62; candles 12-22 stay
# inside (max 0.595); candle 23 closes above 0.62 (>= 0.635); retest low 0.625 at 25; one IB width (0.20)
# above the IB high = 0.82 (reached at 32).
_IB_PATH = [[0, 0.50], [2, 0.62], [5, 0.42], [8, 0.60], [11, 0.45], [14, 0.58], [18, 0.48], [22, 0.56],
            [23, 0.68], [25, 0.625], [32, 0.82]]
_IB_ZONE = dict(kind="zone", y0=0.42, y1=0.62, x0=-0.5, x1=11.5, label="INITIAL BALANCE")
_IB_TEXT = dict(kind="text", x=5.5, y=0.385, text="FIRST HOUR", color="muted", size=20)
# B-28: yesterday = candles 0-15 (high 0.60 at 9, low 0.32 at 12), today = 16-34. Today stays below 0.595 until
# candle 25 closes above 0.60 (>= 0.615); retest low 0.605 at 27; rally to 0.82. dir="bear" = low breakdown.
# Example prices for the worked example: price = 50 + 20 * (y - 0.60) -> 0.595 = 49.90, 0.605 = 50.10,
# 0.62 = 50.40, 0.67 = 51.40.
_PDH_PATH = [[0, 0.40], [3, 0.55], [6, 0.35], [9, 0.60], [12, 0.32], [15, 0.48], [16, 0.50], [19, 0.57],
             [21, 0.52], [24, 0.56], [25, 0.66], [27, 0.605], [34, 0.82]]
_PDH_LINE = dict(kind="hline", y=0.60, x0=9, label=["YESTERDAY'S HIGH", "YESTERDAY'S LOW"])
_PDL_LINE = dict(kind="hline", y=0.32, x0=12, label=["YESTERDAY'S LOW", "YESTERDAY'S HIGH"], dashed=True,
                 color="muted")
_DAY_MARKS = [dict(kind="seg", x0=15.5, y0=0.24, x1=15.5, y1=0.86, color="muted", dashed=True),
              dict(kind="text", x=7.5, y=0.25, text="YESTERDAY", color="muted", size=20),
              dict(kind="text", x=25, y=0.25, text="TODAY", color="muted", size=20)]
_DAY_MARKS_BEAR = [dict(kind="seg", x0=15.5, y0=0.14, x1=15.5, y1=0.76, color="muted", dashed=True),
                   dict(kind="text", x=7.5, y=0.75, text="YESTERDAY", color="muted", size=20),
                   dict(kind="text", x=25, y=0.75, text="TODAY", color="muted", size=20)]
# B-28: fakeout - candle 25 closes above 0.60 (0.62), 26 pokes to 0.64, 27-28 close back inside, then lower.
_PDH_FAKE = [[0, 0.40], [3, 0.55], [6, 0.35], [9, 0.60], [12, 0.32], [15, 0.48], [16, 0.50], [19, 0.57],
             [21, 0.52], [24, 0.56], [25, 0.62], [26, 0.64], [28, 0.53], [29, 0.55], [34, 0.36]]

LESSONS = {
    # ------------------------------------------------------------------ B-22  (topics 198, 199, 200)
    "b22_broadening_formations_diamonds": dict(
        code="B-22", track="B", topics=[198, 199, 200], playlist=PRICE_ACTION,
        title="Broadening Formations and Diamonds",
        titles=["Broadening Formations and Diamond Patterns Explained for Beginners",
                "Diamond Top and Diamond Bottom: How Traders Read Them (Price Action Lesson)",
                "Megaphone Pattern and Diamond Reversal: Entry, Stop, Target and Failures"],
        thumb=("BROADENING", "& DIAMOND", "PATTERNS"), thumb_tag="FULL LESSON",
        thumb_setup="structure", panel_tag="PRICE ACTION\nlesson 22",
        level="Price Action Masterclass - lesson 22", seo_setup=None,
        extra_tags=["broadening formation", "megaphone pattern", "diamond top", "diamond bottom",
                    "diamond pattern trading", "broadening wedge", "chart patterns for beginners",
                    "reversal patterns", "price action for beginners"],
        hashtags=["#chartpatterns", "#diamondpattern", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 22 of the Price Action Masterclass. Learn the broadening formation, also called the "
                 "megaphone, where highs get higher and lows get lower, and the diamond top and diamond bottom, "
                 "which widen first and then narrow. See how traders identify them, where they enter, where the "
                 "stop goes, and how a target can be planned, with example numbers. Includes an honest failed "
                 "diamond, common mistakes, a checklist and a quiz."),
        objectives=["What a broadening formation (megaphone) is",
                    "How traders trade its edges, with example numbers",
                    "What a diamond top and a diamond bottom are",
                    "Where the entry, stop and target can go",
                    "A failed diamond, and the most common mistakes",
                    "A checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A RANGE THAT KEEPS WIDENING", noise=0.02,
                 path=_BROAD_PATH,
                 marks=[dict(_BROAD_UP, phase=2), dict(_BROAD_LO, phase=2)],
                 segs=[
                     dict(upto=19, phase=1,
                          say="Most ranges get calmer over time. But sometimes the opposite happens. Each swing "
                              "goes higher than the last, and each drop goes lower."),
                     dict(upto=29, phase=2,
                          say="Draw a line over the highs and another under the lows, and they spread apart like "
                              "a megaphone. Traders call this a broadening formation."),
                     dict(upto=36, phase=2,
                          say="In this lesson you'll learn how to read it, and its close cousin, the diamond, "
                              "including how traders plan a trade, and what it looks like when these patterns "
                              "fail."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a broadening formation is, and why it tells you the market is nervous.",
                     show="What a broadening formation is"),
                dict(say="Then how traders trade its edges, with a worked example using example numbers.",
                     show="Trading the edges, with example numbers"),
                dict(say="Next, the diamond top and the diamond bottom, which widen first and then narrow.",
                     show="Diamond tops and diamond bottoms"),
                dict(say="We'll plan an entry, a stop and a target on a diamond, step by step.",
                     show="Entry, stop and target on a diamond"),
                dict(say="And finally, a diamond that fails, common mistakes, a checklist, and a quiz.",
                     show="A failed diamond, mistakes, and a quiz"),
            ]),
            dict(id="what_broad", chapter="What is broadening?", kind="cards",
                 heading="What is a broadening formation?", segs=[
                     dict(say="Let's start with the definition.", show=None),
                     dict(say="A broadening formation is a pattern where price makes higher highs and lower lows at "
                              "the same time. The swings get bigger and bigger.",
                          show="Higher highs AND lower lows"),
                     dict(say="If you draw a line over the highs and a line under the lows, the two lines move "
                              "apart. That's why many traders call it a megaphone.",
                          show="Two lines that spread apart = megaphone"),
                     dict(say="It's the opposite of a triangle. In a triangle the lines come together and price "
                              "gets quieter. Here they move apart and price gets wilder.",
                          show="The opposite of a triangle"),
                     dict(say="You need at least two higher highs and two lower lows before you can draw it. "
                              "Many traders like to see three touches on at least one of the lines.",
                          show="Needs 2 higher highs and 2 lower lows"),
                     dict(say="Names vary. Some books call it a broadening top or bottom, depending on the trend "
                              "before it. The shape is what matters.", show="Names vary. The shape matters."),
                 ]),
            dict(id="broad_chart", chapter="Megaphone, step by step", kind="pattern", noise=0.02,
                 path=_BROAD_PATH,
                 panel=["Swing 1", "Higher high", "Lower low", "Draw the lines", "Edge reaction"],
                 marks=[dict(kind="point", at=4, where="high", label="H1", phase=1),
                        dict(kind="point", at=8, where="low", label="L1", phase=1),
                        dict(kind="point", at=13, where="high", label="H2", phase=2),
                        dict(kind="point", at=18, where="low", label="L2", phase=3),
                        dict(kind="point", at=23, where="high", label="H3", phase=4),
                        dict(_BROAD_UP, phase=4), dict(_BROAD_LO, phase=4),
                        dict(kind="arrow", at=28, where="low", text="LOWER LINE", dx=5, dy=0.10, color="accent",
                             phase=5)],
                 segs=[
                     dict(upto=9, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. Price swings up to a high, then "
                              "down to a low. Nothing special yet."),
                     dict(upto=14, phase=2, step=1,
                          say="The next rally goes above the first high. On its own, that looks like the start of "
                              "an uptrend."),
                     dict(upto=19, phase=3, step=2,
                          say="But then price drops below the first low. Now we have a higher high and a lower low. "
                              "Buyers and sellers are both pushing further than before."),
                     dict(upto=24, phase=4, step=3,
                          say="Another higher high appears. Now you can draw a rising line over the highs and a "
                              "falling line under the lows. The megaphone is visible."),
                     dict(upto=36, phase=5, step=4,
                          say="Price falls to the lower line and bounces. In a broadening formation, the edges can "
                              "act as rough turning points, but they move every time a new swing forms."),
                 ]),
            dict(id="why", chapter="Why it forms", kind="cards", heading="Why it forms", segs=[
                dict(say="What is the market telling you with this shape?", show=None),
                dict(say="Wider swings usually mean more uncertainty. Traders disagree about value, and they react "
                         "strongly to every piece of news.", show="Wider swings = more uncertainty"),
                dict(say="Each breakout above a high pulls in buyers, and then fails. Each break below a low pulls "
                         "in sellers, and then fails too.", show="Breakouts on both sides keep failing"),
                dict(say="That's why broadening formations often trap breakout traders. A break of the last high "
                         "is just the next swing, until proven otherwise.",
                     show="Breakout traders get trapped often"),
                dict(say="They tend to appear around tops, during news-heavy periods, or when the bigger trend is "
                         "losing its direction.", show="Common near tops and in nervous markets"),
                dict(say="For a beginner, the most useful message is simple. Risk is higher here, so position "
                         "size usually needs to be smaller.", show="Higher risk = smaller position"),
            ]),
            dict(id="how_trade", chapter="Edge trade or breakout?", kind="compare",
                 heading="Edge trade or breakout?",
                 cols=["", "Trade the edges", "Wait for a breakout"],
                 rows=[["Idea", "The swings keep reversing", "One side finally wins"],
                       ["Entry", "Rejection near a line", "A close beyond a line, then a retest"],
                       ["Stop", "Beyond the swing at the edge", "Back inside the pattern"],
                       ["Target", "The middle, or the other edge", "Next level, or a measured move"],
                       ["Main risk", "The edge breaks for real", "Another failed breakout"]],
                 segs=[
                     dict(rows=0, say="Traders usually handle a broadening formation in one of two ways."),
                     dict(rows=1, say="Edge traders bet that the swings keep reversing. Breakout traders wait for "
                                      "one side to finally win."),
                     dict(rows=2, say="Edge traders look for a rejection candle near a line. Breakout traders want "
                                      "a close beyond a line, and often a retest."),
                     dict(rows=3, say="The edge trader's stop goes beyond the swing at the edge. The breakout "
                                      "trader's idea is wrong if price falls back inside the pattern."),
                     dict(rows=4, say="Edge traders often aim for the middle of the pattern first, or the other "
                                      "edge. Breakout traders aim for the next level, or a rough measured move."),
                     dict(rows=5, say="Each has a main risk. The edge can break for real, or the breakout can fail "
                                      "like all the ones before it. Neither approach is safe."),
                 ]),
            dict(id="broad_worked", chapter="Worked example: edges", kind="pattern", fixed=True, noise=0.02,
                 path=[[0, 0.50], [4, 0.60], [8, 0.42], [13, 0.68], [18, 0.36], [24, 0.76], [29, 0.30],
                       [31, 0.35], [37, 0.62]],
                 panel=["Low near 30", "Buy 35", "Stop 29, risk 6", "Size: 50 shares", "Target 47 (2R)"],
                 marks=[dict(kind="seg", x0=2, y0=0.584, x1=30, y1=0.808, color="level"),
                        dict(kind="seg", x0=6, y0=0.432, x1=32, y1=0.276, color="level"),
                        dict(kind="point", at=29, where="low", label="LOW 30", phase=1),
                        dict(kind="hline", y=0.35, x0=29, label="BUY 35", color="entry", phase=2),
                        dict(kind="hline", y=0.29, x0=29, label="STOP 29", color="stop", phase=3),
                        dict(kind="hline", y=0.47, x0=29, label="TARGET 47", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=30, phase=1, step=0,
                          say="Let's put example numbers on an edge trade. These are made-up teaching numbers, not "
                              "a real trade. Price drops to the lower line and makes a low near 30."),
                     dict(upto=32, phase=2, step=1,
                          say="A candle rejects the line and closes higher. The trader buys on the close of the "
                              "next strong candle, at 35."),
                     dict(upto=32, phase=3, step=2,
                          say="The stop goes just below the low, at 29. So the risk is 35 minus 29, which is 6 per "
                              "share."),
                     dict(upto=32, phase=4, step=3,
                          say="Risking 300 dollars on the trade, the size is 300 divided by 6, which is 50 shares."),
                     dict(upto=32, phase=5, step=4,
                          say="The first target is the middle of the pattern, near 47. That's 12 above the entry, "
                              "or 2 times the risk, so 2 R."),
                     dict(upto=38, phase=5, step=4,
                          say="In this example price reached 47 and kept going. But in a broadening formation, the "
                              "lower line can also break for real. That's why the stop was planned first."),
                 ]),
            dict(id="what_dia", chapter="What is a diamond?", kind="cards", heading="What is a diamond?", segs=[
                dict(say="Now the diamond.", show=None),
                dict(say="A diamond is a pattern that first widens like a megaphone, then narrows like a triangle. "
                         "The outline looks like a diamond lying on its side.",
                     show="Widens first, then narrows"),
                dict(say="A diamond top can form after an uptrend. It's a possible reversal down. A diamond bottom "
                         "can form after a downtrend, and is a possible reversal up.",
                     show="Top: after an uptrend. Bottom: after a downtrend."),
                dict(say="It has four lines. Two on the left that spread apart, and two on the right that come "
                         "together.", show="Four lines: two spread, two narrow"),
                dict(say="The pattern is complete when price closes beyond one of the two right-hand lines, in the "
                         "direction of the expected reversal.", show="Complete on a close beyond a right line"),
                dict(say="Diamonds are not common, and drawing them takes judgement. Two traders often draw the "
                         "lines slightly differently, so be honest with yourself.",
                     show="Not common. Drawing takes judgement."),
            ]),
            dict(id="dia_chart", chapter="Diamond top, step by step", kind="pattern", noise=0.02,
                 path=_DIA_PATH,
                 panel=["Uptrend", "Widening", "Narrowing", "Close below", "Follow-through"],
                 marks=[dict(_DIA_SEGS[0], phase=2), dict(_DIA_SEGS[1], phase=2),
                        dict(_DIA_SEGS[2], phase=3), dict(_DIA_SEGS[3], phase=3),
                        dict(kind="arrow", at=32, where="low", text="CLOSE BELOW", dx=-6, dy=0.16, color="down",
                             phase=4)],
                 segs=[
                     dict(upto=7, phase=1, step=0,
                          say="Here's an illustrative diamond top. First, there's an uptrend. Without a trend "
                              "before it, there's nothing to reverse."),
                     dict(upto=20, phase=2, step=1,
                          say="Then the swings widen. Higher highs and lower lows, just like a megaphone. Buyers "
                              "still reach new highs, but the drops are getting deeper."),
                     dict(upto=31, phase=3, step=2,
                          say="Next the swings narrow. Each high is lower, and each low is higher. The market is "
                              "calming down and making up its mind."),
                     dict(upto=33, phase=4, step=3,
                          say="Then a candle closes below the lower right line. That's the signal many traders "
                              "wait for. The diamond top is complete."),
                     dict(upto=43, phase=5, step=4,
                          say="Here the move down followed through. Sometimes price retests the broken line "
                              "first, and sometimes it doesn't come back at all."),
                 ]),
            dict(id="dia_bottom", chapter="The diamond bottom", kind="pattern", dir="bear", noise=0.02,
                 path=_DIA_PATH,
                 marks=[dict(_DIA_SEGS[0], phase=1), dict(_DIA_SEGS[1], phase=1),
                        dict(_DIA_SEGS[2], phase=1), dict(_DIA_SEGS[3], phase=1),
                        dict(kind="arrow", at=32, where="low", text="CLOSE ABOVE", dx=-6, dy=0.16, color="up",
                             phase=2)],
                 segs=[
                     dict(upto=31, phase=1, label="AFTER A DOWNTREND",
                          say="The diamond bottom is the mirror image. Price falls, then the swings widen, then "
                              "they narrow."),
                     dict(upto=31, phase=1, label="AFTER A DOWNTREND",
                          say="Sellers are losing control. They still push price lower at first, but the bounces "
                              "get bigger, and then the market settles."),
                     dict(upto=33, phase=2, label="CLOSE ABOVE",
                          say="The pattern is complete when price closes above the upper right line."),
                     dict(upto=43, phase=2, label="RALLY",
                          say="Everything you learn about the diamond top works here too. Just flip the picture "
                              "upside down: buy instead of sell, stop below instead of above."),
                 ]),
            dict(id="dia_worked", chapter="Worked example: diamond", kind="pattern", fixed=True, noise=0.02,
                 path=_DIA_PATH,
                 panel=["Close below: 55", "Sell 55", "Stop 65, risk 10", "Size: 20 shares", "Target 35 (2R)"],
                 marks=[dict(_DIA_SEGS[0], phase=1), dict(_DIA_SEGS[1], phase=1),
                        dict(_DIA_SEGS[2], phase=1), dict(_DIA_SEGS[3], phase=1),
                        dict(kind="hline", y=0.55, x0=30, label="SELL 55", color="entry", phase=2),
                        dict(kind="hline", y=0.65, x0=29, label="STOP 65", color="stop", phase=3),
                        dict(kind="hline", y=0.35, x0=30, label="TARGET 35", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=33, phase=1, step=0,
                          say="Now example numbers on the diamond top. These are made-up teaching numbers. A candle "
                              "closes below the lower right line, at 55."),
                     dict(upto=33, phase=2, step=1,
                          say="A breakout trader sells on that close, at 55."),
                     dict(upto=33, phase=3, step=2,
                          say="The last lower high inside the diamond is 64, so the stop goes just above it, at "
                              "65. The risk is 65 minus 55, which is 10 per share."),
                     dict(upto=33, phase=4, step=3,
                          say="Risking 200 dollars, the size is 200 divided by 10, which is 20 shares."),
                     dict(upto=33, phase=5, step=4,
                          say="A 2 R target is 2 times 10, which is 20 below the entry. 55 minus 20 is 35."),
                     dict(upto=43, phase=5, step=4,
                          say="Here price reached 35. Some traders also project the widest part of the diamond "
                              "from the break, but that distance is often large. Treat it as a rough guide, not a "
                              "promise."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.02,
                 path=[[0, 0.25], [6, 0.62], [9, 0.50], [13, 0.72], [16, 0.42], [19, 0.80], [22, 0.44],
                       [25, 0.72], [28, 0.52], [30, 0.64], [32, 0.55], [34, 0.52], [40, 0.90]],
                 marks=[dict(_DIA_SEGS[0], phase=1), dict(_DIA_SEGS[1], phase=1),
                        dict(_DIA_SEGS[2], phase=1), dict(_DIA_SEGS[3], phase=1),
                        dict(kind="hline", y=0.65, x0=29, x1=41, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=32, where="low", text="BREAK BELOW", dx=-6, dy=0.16,
                             color="down", phase=2),
                        dict(kind="arrow", at=38, where="high", text="BACK ABOVE", dx=-7, dy=0.05,
                             color="stop", phase=3)],
                 segs=[
                     dict(upto=31, phase=1, label="A DIAMOND TOP?",
                          say="Now an honest example of a diamond that fails. Again, illustrative only. The "
                              "widening and narrowing look just like before."),
                     dict(upto=33, phase=2, label="BREAK BELOW",
                          say="Price closes below the lower right line, and a trader sells with a stop above the "
                              "last lower high."),
                     dict(upto=35, phase=2, label="BREAK BELOW",
                          say="But there's very little follow-through. The candles after the break are small, "
                              "and sellers don't push."),
                     dict(upto=41, phase=3, label="FAILED",
                          say="Then buyers take over. Price climbs back through the lines and hits the stop. The "
                              "uptrend continues."),
                     dict(upto=41, phase=3, label="FAILED",
                          say="That's a planned loss, and it's part of trading patterns. A weak break with no "
                              "follow-through is a warning. A fast move back inside means the idea is wrong."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with these patterns.", show=None),
                dict(say="One: seeing a diamond in every messy range. If you have to bend the lines to make it fit, "
                         "it probably isn't one.", show="1. Forcing a diamond onto any range"),
                dict(say="Two: chasing every break of a megaphone's high. Inside a broadening formation, those "
                         "breaks fail often.", show="2. Chasing every new high or low"),
                dict(say="Three: using normal position size. Wider swings need wider stops, so the size should "
                         "usually be smaller.", show="3. Normal size in a wild market"),
                dict(say="Four: trading the diamond before it's complete. Until price closes beyond a right-hand "
                         "line, it's only a possible diamond.", show="4. Trading before the close beyond"),
                dict(say="And five: treating the projected target as a promise. Price often stops short, so plan "
                         "where you take profit before you enter.", show="5. Treating the target as a promise"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A diamond and megaphone checklist",
                 nodes=[("Trend?", "Before the pattern"), ("Shape?", "Lines drawn honestly"),
                        ("Complete?", "A real close beyond"), ("Stop?", "Beyond the last swing"),
                        ("Size?", "Smaller if wide")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, was there a clear trend before the pattern? "
                                      "Reversal patterns need something to reverse."),
                     dict(upto=1, say="Second, can you draw the lines without forcing them? Two clear swings on "
                                      "each line, at least."),
                     dict(upto=2, say="Third, is the pattern complete? For a diamond, that's a real close beyond a "
                                      "right-hand line, not just a wick."),
                     dict(upto=3, say="Fourth, where does the stop go? Beyond the last swing that would prove the "
                                      "idea wrong."),
                     dict(upto=4, say="And fifth, is the size right? If the stop is wide, the position must be "
                                      "smaller, so the loss stays within your plan."),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, there's no trade. Wild patterns reward patience more than "
                              "speed."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Higher highs and lower lows, with lines spreading apart. What is it?",
                          options=["A broadening formation", "A symmetrical triangle", "A bull flag"], answer=0,
                          pattern=dict(path=_BROAD_PATH, noise=0.02, upto=29, phase=1, reveal_upto=29,
                                       reveal_phase=1, marks=[dict(_BROAD_UP, phase=1),
                                                              dict(_BROAD_LO, phase=1)])),
                     dict(text="Widens, then narrows, after an uptrend. When is it complete?",
                          options=["At the highest high", "On a close below the lower right line",
                                   "When the lines touch"], answer=1,
                          pattern=dict(path=_DIA_PATH, noise=0.02, upto=31, phase=1, reveal_upto=34,
                                       reveal_phase=2,
                                       marks=[dict(_DIA_SEGS[0], phase=1), dict(_DIA_SEGS[1], phase=1),
                                              dict(_DIA_SEGS[2], phase=1), dict(_DIA_SEGS[3], phase=1),
                                              dict(kind="arrow", at=32, where="low", text="CLOSE BELOW", dx=-7,
                                                   dy=0.16, color="down", phase=2)])),
                     dict(text="Sell at 55, stop at 65. What is the risk per share?",
                          options=["5", "10", "15"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price makes higher highs and lower lows, and the lines "
                             "spread apart. What is it? A, a broadening formation. B, a symmetrical triangle. Or C, "
                             "a bull flag.",
                          "The answer is A, a broadening formation.",
                          "The swings get wider, so the lines move apart like a megaphone. A triangle is the "
                          "opposite: the lines come together.") +
                       _q(1, "Question two. This pattern widens and then narrows, after an uptrend. When is it "
                             "complete? A, at the highest high. B, on a close below the lower right line. Or C, "
                             "when the lines touch.",
                          "The answer is B, on a close below the lower right line.",
                          "Until that close, it's only a possible diamond top. The close is what completes it.") +
                       _q(2, "Question three. These are example numbers. You sell at 55, with a stop at 65. What is "
                             "the risk per share? A, 5. B, 10. Or C, 15.",
                          "The answer is B, 10.",
                          "65 minus 55 is 10. Your position size comes from that number and your risk limit.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A broadening formation makes higher highs and lower lows. Its lines spread apart like a "
                         "megaphone.", show="Megaphone: higher highs AND lower lows"),
                dict(say="It signals uncertainty. Breakouts inside it often fail, so risk is higher and size "
                         "should be smaller.", show="Uncertain market: smaller size"),
                dict(say="A diamond widens first, then narrows. A top forms after an uptrend, a bottom after a "
                         "downtrend.", show="Diamond: widens, then narrows"),
                dict(say="It's complete on a close beyond a right-hand line. The stop goes beyond the last swing.",
                     show="Complete on a close. Stop beyond the swing."),
                dict(say="Targets are rough guides, and these patterns can fail. Plan the loss before the trade.",
                     show="Targets are guides. Plan the loss first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn V-shaped reversals and island reversals, "
                         "where the market turns around fast.", show="Next: V-Shaped and Island Reversals"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding one megaphone and one "
                         "diamond on past charts.", show="Practice: 1 megaphone and 1 diamond"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-23  (topics 201, 202)
    "b23_v_shaped_island_reversals": dict(
        code="B-23", track="B", topics=[201, 202], playlist=PRICE_ACTION,
        title="V-Shaped and Island Reversals",
        titles=["V-Shaped Reversal and Island Reversal Patterns Explained for Beginners",
                "How to Read Fast Reversals: V Bottoms, V Tops and Island Reversals",
                "Island Reversal and V-Shaped Reversal: Entry, Stop, Target and Failed Examples"],
        thumb=("V-SHAPED", "& ISLAND", "REVERSALS"), thumb_tag="FULL LESSON",
        thumb_setup="structure", panel_tag="PRICE ACTION\nlesson 23",
        level="Price Action Masterclass - lesson 23", seo_setup="structure",
        extra_tags=["v shaped reversal", "v bottom pattern", "island reversal", "island reversal pattern",
                    "gap reversal", "reversal patterns", "chart patterns for beginners", "price action for beginners"],
        hashtags=["#islandreversal", "#chartpatterns", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 23 of the Price Action Masterclass. Learn the V-shaped reversal, where a trend turns "
                 "around sharply with almost no pause, and the island reversal, where a group of candles is cut "
                 "off by a gap on each side. See how traders confirm them, where they enter, where the stop "
                 "goes and how a target is planned, with example numbers. Includes an island that fails, common "
                 "mistakes, a practice routine and a quiz."),
        objectives=["What a V-shaped reversal is, top and bottom",
                    "How traders confirm a V before acting",
                    "What an island reversal is, and how to spot the two gaps",
                    "Entry, stop and target with example numbers",
                    "An island reversal that fails",
                    "Common mistakes, practice, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A TURN WITH NO WARNING", noise=0.02,
                 path=_V_PATH,
                 segs=[
                     dict(upto=18, phase=1,
                          say="Most reversals take time. Price slows down, builds a base, and tests a level a few "
                              "times. But some turns happen almost instantly."),
                     dict(upto=27, phase=1,
                          say="Price falls hard, and then rallies just as hard, with almost no pause at the "
                              "bottom. The chart looks like the letter V."),
                     dict(upto=38, phase=1,
                          say="In this lesson you'll learn the V-shaped reversal and the island reversal, two "
                              "fast turning patterns, how traders confirm them, and how they fail."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a V-shaped reversal is, at a bottom and at a top.",
                     show="V-shaped reversals, bottom and top"),
                dict(say="Then how traders confirm a V, because the turn itself is almost impossible to catch.",
                     show="How traders confirm a V"),
                dict(say="Next, the island reversal, a group of candles cut off by two gaps.",
                     show="Island reversals and their two gaps"),
                dict(say="We'll plan entries, stops and targets with example numbers for both.",
                     show="Entry, stop and target with numbers"),
                dict(say="And finally, an island that fails, common mistakes, a practice routine, and a quiz.",
                     show="A failed island, mistakes, and a quiz"),
            ]),
            dict(id="what_v", chapter="What is a V reversal?", kind="cards", heading="What is a V reversal?",
                 segs=[
                     dict(say="Let's define it.", show=None),
                     dict(say="A V-shaped reversal is a sharp turn in price. A strong move one way is followed "
                              "right away by a strong move the other way.", show="A sharp move, then a sharp reversal"),
                     dict(say="A V bottom forms after a fall and turns up. A V top forms after a rally and turns "
                              "down. Some traders call the top an inverted V.",
                          show="V bottom turns up. V top turns down."),
                     dict(say="The key feature is what's missing. There's no base, no double bottom, no slow "
                              "rounding. Price just turns.", show="No base, no retest, no slow turn"),
                     dict(say="V reversals often come with a surprise: news, a big report, or sellers simply "
                              "running out after a panic.", show="Often news, or a panic that runs out"),
                     dict(say="That makes them hard to trade. You only know it was a V after price has already "
                              "moved a long way from the low.", show="You only see the V after the move"),
                 ]),
            dict(id="v_chart", chapter="A V bottom, step by step", kind="pattern", noise=0.02, path=_V_PATH,
                 panel=["Downtrend", "Sharp low", "Break of LH", "Higher low", "New uptrend"],
                 marks=[dict(kind="point", at=6, where="high", label="LH", phase=1),
                        dict(kind="point", at=12, where="high", label="LH", phase=1),
                        dict(kind="point", at=17, where="low", label="LOW", phase=2),
                        dict(kind="hline", y=0.60, x0=11, label="LAST LOWER HIGH", dashed=True, phase=3),
                        dict(kind="point", at=24, where="low", label="HL", phase=4)],
                 segs=[
                     dict(upto=13, phase=1, step=0,
                          say="Here's an illustrative V bottom, not a real market. Price is falling, with lower "
                              "highs. The downtrend is clear."),
                     dict(upto=18, phase=2, step=1,
                          say="The fall speeds up into a sharp low. At this point, nothing tells you it's the low. "
                              "Many sharp falls just keep falling."),
                     dict(upto=21, phase=3, step=2,
                          say="Then buyers rush in. Within a few candles, price closes above the last lower high. "
                              "That's the first real sign that the downtrend is broken."),
                     dict(upto=25, phase=4, step=3,
                          say="Price pulls back, but holds well above the low. That's a higher low, the first "
                              "building block of a new uptrend."),
                     dict(upto=38, phase=5, step=4,
                          say="From here, the new uptrend continues. Looking back, it's a perfect V. But in real "
                              "time, the safer information came after the low, not at it."),
                 ]),
            dict(id="v_confirm", chapter="Confirming a V", kind="flow", heading="Confirming a V",
                 nodes=[("Sharp move", "Into a level?"), ("Strong turn", "Big candles back"),
                        ("Break LH", "Close beyond it"), ("Pullback", "Holds above low"),
                        ("Plan", "Entry, stop, target")],
                 segs=[
                     dict(upto=0, say="Because you can't know the turn in advance, traders use a step by step "
                                      "confirmation. First, notice the sharp move, and whether it ran into a known "
                                      "level, like support."),
                     dict(upto=1, say="Second, watch for a strong turn. Big candles in the new direction, not small "
                                      "drifting ones."),
                     dict(upto=2, say="Third, wait for a close beyond the last lower high. In the market structure "
                                      "lesson, you saw that this breaks the downtrend."),
                     dict(upto=3, say="Fourth, look for the first pullback, and see whether it holds well away from "
                                      "the extreme low."),
                     dict(upto=4, say="Only then plan the trade: where you enter, where you're wrong, and where "
                                      "you take profit."),
                     dict(upto=4, note="Confirm first. Catching the exact low is luck.",
                          say="You will miss the first part of the move. That's the price of confirmation, and "
                              "it's usually worth paying."),
                 ]),
            dict(id="v_worked", chapter="Worked example: V", kind="pattern", fixed=True, noise=0.02,
                 path=_V_PATH,
                 panel=["Lower high 60", "Higher low 53", "Buy 58", "Stop 52, risk 6", "Target 70 (2R)"],
                 marks=[dict(kind="hline", y=0.60, x0=11, x1=22, label="LH 60", dashed=True, phase=1),
                        dict(kind="point", at=24, where="low", label="HL 53", phase=2),
                        dict(kind="hline", y=0.58, x0=24, label="BUY 58", color="entry", phase=3),
                        dict(kind="hline", y=0.52, x0=24, label="STOP 52", color="stop", phase=4),
                        dict(kind="hline", y=0.70, x0=24, label="TARGET 70", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=21, phase=1, step=0,
                          say="Let's add example numbers. These are made-up teaching numbers, not a real trade. "
                              "The last lower high was at 60, and price has closed above it."),
                     dict(upto=25, phase=2, step=1,
                          say="Price pulls back and makes a higher low at 53, far above the sharp low."),
                     dict(upto=27, phase=3, step=2,
                          say="A strong candle closes at 58 as price turns up from the higher low. The trader "
                              "buys there, at 58."),
                     dict(upto=27, phase=4, step=3,
                          say="The stop goes just below the higher low, at 52. The risk is 58 minus 52, which is "
                              "6 per share. Risking 300 dollars, that's 300 divided by 6, or 50 shares."),
                     dict(upto=27, phase=5, step=4,
                          say="A 2 R target is 2 times 6, which is 12 above the entry. 58 plus 12 is 70."),
                     dict(upto=38, phase=5, step=4,
                          say="In this example, price reached 70. Notice the entry came long after the low. The "
                              "trader gave up the first part of the move, in exchange for a clear stop."),
                 ]),
            dict(id="what_island", chapter="What is an island?", kind="cards",
                 heading="What is an island reversal?", segs=[
                     dict(say="Now the second pattern: the island reversal.", show=None),
                     dict(say="Remember, a gap is an empty space between two candles, where no trading happened. "
                              "We covered gaps in the gaps lesson earlier in this series.",
                          show="Gap = an empty space between candles"),
                     dict(say="An island reversal has two gaps. Price gaps in the direction of the trend, trades "
                              "for a while, and then gaps back the other way.",
                          show="Two gaps: one in, one out"),
                     dict(say="The candles in between are left alone, like an island, with empty space on both "
                              "sides.", show="The candles between them = the island"),
                     dict(say="An island top forms after a rally, with a gap up and then a gap down. An island "
                              "bottom forms after a fall, with a gap down and then a gap up.",
                          show="Top: gap up, then gap down. Bottom: mirror."),
                     dict(say="The island can be one candle, or many. What matters is that both gaps stay open, "
                              "and that the second gap traps the traders who joined during the island.",
                          show="Both gaps open. Island traders trapped."),
                 ]),
            dict(id="isl_chart", chapter="Island top, step by step", kind="pattern", noise=0.02, path=_ISL_PATH,
                 panel=["Uptrend", "Gap up", "The island", "Gap down", "Follow-through"],
                 marks=[dict(_ISL_GAPS[0], phase=2),
                        dict(kind="arrow", at=14, where="low", text="GAP UP", dx=-5, dy=0.14, color="accent",
                             phase=2),
                        dict(kind="text", x=16.5, y=0.79, text="ISLAND", color="accent", size=24, phase=3),
                        dict(_ISL_GAPS[1], phase=4),
                        dict(kind="arrow", at=20, where="high", text="GAP DOWN", dx=5, dy=0.12, color="down",
                             phase=4)],
                 segs=[
                     dict(upto=14, phase=1, step=0,
                          say="Here's an illustrative island top. Price is in an uptrend, and buyers are "
                              "confident."),
                     dict(upto=15, phase=2, step=1,
                          say="Then the market opens with a gap up. The shaded area is the gap. Buyers are so "
                              "keen that no trading happens in between."),
                     dict(upto=20, phase=3, step=2,
                          say="For a few candles, price trades up here, above the gap. New buyers join, expecting "
                              "the rally to continue."),
                     dict(upto=21, phase=4, step=3,
                          say="Then price gaps down, below those candles. Now there's an empty space on both sides. "
                              "The candles in between are the island."),
                     dict(upto=34, phase=4, step=4,
                          say="Everyone who bought on the island is now holding a loss. As they sell, the move "
                              "down can speed up. In this example, it did."),
                 ]),
            dict(id="isl_bottom", chapter="The island bottom", kind="pattern", dir="bear", noise=0.02,
                 path=_ISL_PATH,
                 marks=[dict(_ISL_GAPS[0], phase=1), dict(_ISL_GAPS[1], phase=2),
                        dict(kind="text", x=16.5, y=0.79, text="ISLAND", color="accent", size=24, phase=1),
                        dict(kind="arrow", at=20, where="high", text="GAP UP", dx=5, dy=0.12, color="up",
                             phase=2)],
                 segs=[
                     dict(upto=20, phase=1, label="GAP DOWN, ISLAND",
                          say="The island bottom is the mirror image. After a fall, price gaps down, and trades for "
                              "a while below the gap."),
                     dict(upto=21, phase=2, label="GAP UP",
                          say="Then it gaps up, above those candles. The sellers who joined on the island are now "
                              "trapped."),
                     dict(upto=34, phase=2, label="RALLY",
                          say="Everything in this lesson works for the island bottom too. Just flip it: buy "
                              "instead of sell, and put the stop below instead of above."),
                 ]),
            dict(id="isl_worked", chapter="Worked example: island", kind="pattern", fixed=True, noise=0.02,
                 path=[[0, 0.22], [6, 0.38], [9, 0.33], [13, 0.50], [14, 0.64, "gap"], [17, 0.72], [19, 0.67],
                       [20, 0.50, "gap"], [25, 0.34], [27, 0.40], [33, 0.16]],
                 panel=["Gap down: 50", "Sell 50", "Stop 65, risk 15", "Size: 20 shares", "Target 20 (2R)"],
                 marks=[dict(_ISL_GAPS[0], phase=1), dict(_ISL_GAPS[1], phase=1),
                        dict(kind="hline", y=0.50, x0=20, label="SELL 50", color="entry", phase=2),
                        dict(kind="hline", y=0.65, x0=20, label="STOP 65", color="stop", phase=3),
                        dict(kind="hline", y=0.20, x0=20, label="TARGET 20", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=21, phase=1, step=0,
                          say="Now example numbers on the island top. These are made-up teaching numbers. The gap "
                              "down candle closes at 50."),
                     dict(upto=21, phase=2, step=1,
                          say="A trader sells on that close, at 50."),
                     dict(upto=21, phase=3, step=2,
                          say="The idea is wrong if price fills the gap and climbs back into the island. So the "
                              "stop goes above the gap, at 65. The risk is 65 minus 50, which is 15 per share."),
                     dict(upto=21, phase=4, step=3,
                          say="Risking 300 dollars, the size is 300 divided by 15, which is 20 shares. A wide stop "
                              "means a small position."),
                     dict(upto=21, phase=5, step=4,
                          say="A 2 R target is 2 times 15, which is 30 below the entry. 50 minus 30 is 20."),
                     dict(upto=34, phase=5, step=4,
                          say="Here price reached 20. A stop above the island's high, near 73, would have meant a "
                              "risk of 23. Gaps make stops wide, so size matters even more."),
                 ]),
            dict(id="compare", chapter="V vs island", kind="compare", heading="V reversal vs island reversal",
                 cols=["", "V-shaped reversal", "Island reversal"],
                 rows=[["Shape", "A sharp turn, like a V", "Candles cut off by two gaps"],
                       ["Needs gaps?", "No", "Yes, one on each side"],
                       ["Common in", "Any market, often after news", "Markets that gap, like stocks"],
                       ["Confirmed by", "A break of the last swing", "The second gap staying open"],
                       ["Wrong if", "Price breaks the extreme again", "The second gap fills"]],
                 segs=[
                     dict(rows=0, say="Let's put the two patterns side by side."),
                     dict(rows=1, say="A V is a sharp turn. An island is a group of candles cut off by two gaps."),
                     dict(rows=2, say="A V doesn't need gaps. An island needs one gap on each side."),
                     dict(rows=3, say="V reversals can appear in any market. Islands are most common where markets "
                                      "gap, like stocks and indexes that close overnight. Markets that trade almost "
                                      "around the clock gap much less often."),
                     dict(rows=4, say="A V is confirmed by a break of the last swing. An island is confirmed while "
                                      "the second gap stays open."),
                     dict(rows=5, say="And each has a clear point where it's wrong. For a V, a new extreme. For an "
                                      "island, a fill of the second gap."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.02,
                 path=[[0, 0.22], [6, 0.38], [9, 0.33], [13, 0.50], [14, 0.64, "gap"], [17, 0.72], [19, 0.67],
                       [20, 0.50, "gap"], [22, 0.46], [28, 0.72], [34, 0.88]],
                 marks=[dict(_ISL_GAPS[0], phase=1), dict(_ISL_GAPS[1], phase=1),
                        dict(kind="hline", y=0.65, x0=20, x1=35, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=26, where="high", text="GAP FILLED", dx=-6, dy=0.16, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=21, phase=1, label="AN ISLAND TOP?",
                          say="Now an honest example of an island that fails. Again, illustrative only. Gap up, a "
                              "few candles, gap down. It looks just like the textbook."),
                     dict(upto=23, phase=2, label="SELL, STOP ABOVE",
                          say="A trader sells, with a stop above the gap. Price dips a little further, and it "
                              "looks good."),
                     dict(upto=29, phase=3, label="GAP FILLED",
                          say="But buyers come back. Price climbs straight through the empty space, fills the gap, "
                              "and hits the stop."),
                     dict(upto=35, phase=3, label="FAILED",
                          say="The uptrend continues. The loss was planned, and the stop did its job. Patterns "
                              "are only tendencies, and this is what the other side of a tendency looks like."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with fast reversals.", show=None),
                dict(say="One: trying to catch the exact low or high. Buying a sharp fall because it must turn "
                         "soon is how many accounts get hurt.", show="1. Trying to catch the exact turn"),
                dict(say="Two: calling every bounce a V. Most sharp moves only pause before they continue.",
                     show="2. Calling every bounce a V"),
                dict(say="Three: counting a gap that's already filled. An island needs both gaps to stay open.",
                     show="3. Counting gaps that already filled"),
                dict(say="Four: using a normal position size with a wide stop. Fast markets need smaller size.",
                     show="4. Normal size with a wide stop"),
                dict(say="Five: ignoring the news. Big news can create the reversal, and more news can undo it, "
                         "so know what's on the calendar.", show="5. Ignoring the news behind the move"),
                dict(say="And six: forgetting that gaps can also jump past your stop. The loss can be bigger "
                         "than planned, so keep your risk modest.", show="6. Forgetting gaps can jump stops"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's how to practise, without risking money.", show=None),
                dict(say="On past daily charts of stocks or indexes, find five sharp V turns and five islands.",
                     show="1. Find 5 V turns and 5 islands"),
                dict(say="For each V, mark the last swing before the turn. Where was the first real "
                         "confirmation?", show="2. Mark the first confirmation"),
                dict(say="For each island, mark both gaps. Did the second gap stay open, or fill?",
                     show="3. Second gap: open or filled?"),
                dict(say="Write down where your entry and stop would have been, and the risk in R.",
                     show="4. Note the entry, stop and R"),
                dict(say="Then count what happened. Your own notes beat any rule of thumb.",
                     show="5. Count your own results"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A sharp fall, then a sharp rally with no base. What is it?",
                          options=["A rounding bottom", "A V-shaped reversal", "A rectangle"], answer=1,
                          pattern=dict(path=_V_PATH, noise=0.02, upto=31, phase=1, reveal_upto=38,
                                       reveal_phase=1, marks=[])),
                     dict(text="A gap up, a few candles, then a gap down. What is it?",
                          options=["An island top", "A bull flag", "A double bottom"], answer=0,
                          pattern=dict(path=_ISL_PATH, noise=0.02, upto=21, phase=1, reveal_upto=34,
                                       reveal_phase=2,
                                       marks=[dict(_ISL_GAPS[0], phase=1), dict(_ISL_GAPS[1], phase=1),
                                              dict(kind="text", x=16.5, y=0.79, text="ISLAND", color="accent",
                                                   size=24, phase=2)])),
                     dict(text="Sell at 50, stop at 65, risk 300 dollars. How many shares?",
                          options=["15", "20", "30"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price falls sharply, then rallies sharply, with no base at "
                             "the bottom. What is it? A, a rounding bottom. B, a V-shaped reversal. Or C, a "
                             "rectangle.",
                          "The answer is B, a V-shaped reversal.",
                          "A rounding bottom turns slowly. A V turns sharply, with almost no pause at the low.") +
                       _q(1, "Question two. Price gaps up, trades for a few candles, then gaps down. What is it? A, "
                             "an island top. B, a bull flag. Or C, a double bottom.",
                          "The answer is A, an island top.",
                          "The candles between the two gaps are cut off, like an island. The buyers who joined "
                          "there are now trapped.") +
                       _q(2, "Question three. These are example numbers. You sell at 50, with a stop at 65, and you "
                             "risk 300 dollars. How many shares? A, 15. B, 20. Or C, 30.",
                          "The answer is B, 20 shares.",
                          "The risk per share is 65 minus 50, which is 15. 300 divided by 15 is 20.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A V-shaped reversal is a sharp turn with no base. You only see it clearly after the "
                         "move.", show="V: a sharp turn with no base"),
                dict(say="Traders confirm a V with a close beyond the last swing, and a pullback that holds.",
                     show="Confirm: break the swing, hold the pullback"),
                dict(say="An island reversal is a group of candles cut off by a gap on each side.",
                     show="Island: candles between two gaps"),
                dict(say="The island idea is wrong if the second gap fills. Gaps make stops wide, so size "
                         "smaller.", show="Wrong if the gap fills. Size smaller."),
                dict(say="Both patterns can fail. Confirm first, plan the loss, and keep your risk small.",
                     show="Confirm first. Plan the loss."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn measured moves: how a first leg can give a "
                         "rough idea of the size of a second leg.", show="Next: Measured Moves"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding five V turns and five "
                         "islands on past charts.", show="Practice: 5 V turns and 5 islands"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-24  (topics 203, 204)
    "b24_measured_moves": dict(
        code="B-24", track="B", topics=[203, 204], playlist=PRICE_ACTION,
        title="Measured Moves",
        titles=["Measured Moves Explained: Measured Move Up and Measured Move Down for Beginners",
                "How to Use the Measured Move for Price Targets (Full Price Action Lesson)",
                "Measured Move Trading: Leg 1, Pause, Leg 2, with Entry, Stop and Honest Failures"],
        thumb=("MEASURED", "MOVES", "EXPLAINED"), thumb_tag="FULL LESSON",
        thumb_setup="impulse", panel_tag="PRICE ACTION\nlesson 24",
        level="Price Action Masterclass - lesson 24", seo_setup=None,
        extra_tags=["measured move", "measured move up", "measured move down", "price targets",
                    "how to set a profit target", "ABCD pattern", "leg 1 leg 2", "price action for beginners"],
        hashtags=["#measuredmove", "#priceaction", "#tradingforbeginners", "#profittarget"],
        summary=("Lesson 24 of the Price Action Masterclass. Learn the measured move up and the measured move "
                 "down: a first leg, a pause, and a second leg that is often compared with the first. See how to "
                 "mark the points, project a rough target, enter and place a stop, with example numbers. "
                 "Includes a second leg that falls short, common mistakes, a practice routine and a quiz."),
        objectives=["What a measured move is: leg 1, pause, leg 2",
                    "The measured move up and the measured move down",
                    "How to measure and project a rough target",
                    "Entry, stop and target with example numbers",
                    "A second leg that falls short",
                    "Common mistakes, practice, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="HOW FAR COULD IT GO?", noise=0.02,
                 path=_MM_PATH,
                 marks=[dict(_MM_MARKS[3], phase=2), dict(_MM_MARKS[4], phase=3)],
                 segs=[
                     dict(upto=20, phase=1,
                          say="Every trader asks the same question after entering. How far could this move go? "
                              "Nobody knows for sure. But there are rough guides."),
                     dict(upto=20, phase=2,
                          say="One of the oldest is simple. Measure the first leg of a move, and use that size "
                              "as a rough guess for the next leg."),
                     dict(upto=35, phase=3,
                          say="It's called the measured move. In this lesson you'll learn how to draw it, how "
                              "traders use it for entries, stops and targets, and why it's a guide, not a "
                              "promise."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a measured move is: a first leg, a pause, and a second leg.",
                     show="Leg 1, pause, leg 2"),
                dict(say="Then the measured move up and the measured move down, step by step.",
                     show="Measured move up and down"),
                dict(say="Next, how to measure it, and how to project a rough target.",
                     show="How to measure and project"),
                dict(say="We'll walk through a worked example with an entry, a stop and a target.",
                     show="A worked example with numbers"),
                dict(say="And finally, a second leg that falls short, common mistakes, practice, and a quiz.",
                     show="A failed leg, mistakes, and a quiz"),
            ]),
            dict(id="what", chapter="What is a measured move?", kind="cards", heading="What is a measured move?",
                 segs=[
                     dict(say="Let's define it.", show=None),
                     dict(say="A measured move is a trend move in three parts. A first leg, a pause against the "
                              "trend, and then a second leg in the same direction as the first.",
                          show="Three parts: leg 1, pause, leg 2"),
                     dict(say="The idea is that the second leg is often roughly similar in size to the first. "
                              "So the first leg gives you a rough guess for where the second might end.",
                          show="Leg 2 is often similar to leg 1"),
                     dict(say="Traders often label the points A, B, C and D. A is the start, B is the end of the "
                              "first leg, C is the end of the pause, and D is the projected end.",
                          show="Points: A, B, C, and the projected D"),
                     dict(say="You'll hear other names too, like the ABCD pattern, or a leg-to-leg move. Rules "
                              "and definitions vary between traders and books.",
                          show="Also called ABCD. Definitions vary."),
                     dict(say="You already met this idea in the double top lesson, where the pattern's height was "
                              "projected from the neckline. Same thinking, different shape.",
                          show="Same idea as a pattern's height target"),
                 ]),
            dict(id="mm_up", chapter="Measured move up", kind="pattern", noise=0.02, path=_MM_PATH,
                 panel=["Leg 1: A to B", "Pause: B to C", "Leg 2 starts", "Copy leg 1", "Rough target"],
                 marks=[dict(_MM_MARKS[0], phase=1), dict(_MM_MARKS[1], phase=1),
                        dict(_MM_MARKS[2], phase=2), dict(_MM_MARKS[3], phase=4),
                        dict(_MM_MARKS[4], phase=5), dict(_MM_MARKS[5], phase=5)],
                 segs=[
                     dict(upto=14, phase=1, step=0,
                          say="Here's an illustrative measured move up, not a real market. Price rallies from a "
                              "low, point A, to a high, point B. That's the first leg."),
                     dict(upto=20, phase=2, step=1,
                          say="Then it pauses. Price pulls back, but only part of the way, and makes a higher low. "
                              "That's point C."),
                     dict(upto=22, phase=3, step=2,
                          say="Buyers return, and a strong candle pushes up from C. The second leg may be "
                              "starting."),
                     dict(upto=22, phase=4, step=3,
                          say="Now measure the first leg, from A up to B. That distance is the size of leg one."),
                     dict(upto=35, phase=5, step=4,
                          say="Copy the same distance up from C. That gives a rough target, point D. In this "
                              "example, price reached it, then pulled back."),
                 ]),
            dict(id="pause", chapter="A healthy pause", kind="cards", heading="What a healthy pause looks like",
                 segs=[
                     dict(say="The pause in the middle tells you a lot. Here's what traders like to see.",
                          show=None),
                     dict(say="It gives back only part of the first leg. If the pause erases most of the first "
                              "leg, the trend may be in trouble.", show="It gives back only part of leg 1"),
                     dict(say="It holds above point A. In a measured move up, a fall below A breaks the idea "
                              "completely.", show="It stays above A (below A in a fall)"),
                     dict(say="It's calmer than the leg before it. Smaller candles and lighter volume suggest "
                              "a rest, not a reversal.", show="Smaller candles, lighter volume"),
                     dict(say="It often looks like a pattern you know: a flag, a small range, or a pullback to a "
                              "support level.", show="Often a flag, a range or a pullback"),
                     dict(say="And it ends with a sign that buyers are back, such as a strong candle, or a break "
                              "above the pause's last small high.", show="It ends with a clear sign of strength"),
                 ]),
            dict(id="mm_down", chapter="Measured move down", kind="pattern", dir="bear", noise=0.02,
                 path=_MM_PATH,
                 marks=[dict(_MM_MARKS[0], phase=1), dict(_MM_MARKS[1], phase=1), dict(_MM_MARKS[2], phase=1),
                        dict(_MM_MARKS[3], phase=2), dict(_MM_MARKS[4], phase=3), dict(_MM_MARKS[5], phase=3)],
                 segs=[
                     dict(upto=22, phase=1, label="LEG 1 AND PAUSE",
                          say="The measured move down is the mirror image. Price falls from A to B. Then it "
                              "bounces part of the way, to C, a lower high."),
                     dict(upto=22, phase=2, label="MEASURE LEG 1",
                          say="Measure the first leg, from A down to B."),
                     dict(upto=35, phase=3, label="PROJECT FROM C",
                          say="Then copy that distance down from C. That's the rough target for the second leg."),
                     dict(upto=35, phase=3, label="PROJECT FROM C",
                          say="The same rules apply in reverse. The bounce should stay below A, and it should look "
                              "calmer than the fall before it."),
                 ]),
            dict(id="how", chapter="How to measure", kind="flow", heading="How to measure, step by step",
                 nodes=[("Mark A", "Start of leg 1"), ("Mark B", "End of leg 1"), ("Mark C", "End of pause"),
                        ("Measure", "B minus A"), ("Project", "C plus the leg")],
                 segs=[
                     dict(upto=0, say="Here's the process, step by step. First, mark A, the clear swing where the "
                                      "first leg starts."),
                     dict(upto=1, say="Second, mark B, the swing where the first leg ends and the pause begins."),
                     dict(upto=2, say="Third, wait for C. You only know C after price has turned away from it, "
                                      "so never project from a pause that's still going."),
                     dict(upto=3, say="Fourth, measure the first leg. In a move up, that's B minus A."),
                     dict(upto=4, say="Fifth, add that distance to C for a move up, or subtract it from C for a "
                                      "move down. That's the rough target."),
                     dict(upto=4, note="Use the same points every time: wicks or closes.",
                          say="Choose whether you measure from wicks or from closes, and do it the same way "
                              "every time. Switching to get a nicer number teaches you nothing."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.02, path=_MM_PATH,
                 panel=["A 20, B 50: leg 30", "C 38", "Buy 44", "Stop 36, risk 8", "Target 68 (3R)"],
                 marks=[dict(kind="point", at=3, where="low", label="A 20", phase=1),
                        dict(kind="point", at=13, where="high", label="B 50", phase=1),
                        dict(kind="measure", x=14.5, y0=0.20, y1=0.50, label="30", color="muted", phase=1),
                        dict(kind="point", at=19, where="low", label="C 38", phase=2),
                        dict(kind="hline", y=0.44, x0=19, label="BUY 44", color="entry", phase=3),
                        dict(kind="hline", y=0.36, x0=19, label="STOP 36", color="stop", phase=4),
                        dict(kind="hline", y=0.68, x0=19, label="TARGET 68", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=14, phase=1, step=0,
                          say="Let's use example numbers. These are made-up teaching numbers, not a real trade. "
                              "The first leg runs from A at 20 to B at 50. That's a leg of 30."),
                     dict(upto=20, phase=2, step=1,
                          say="The pause pulls back to C at 38. It gave back only part of the first leg, and it "
                              "held well above A."),
                     dict(upto=22, phase=3, step=2,
                          say="A strong candle closes at 44 as price turns up from C. The trader buys there, at "
                              "44."),
                     dict(upto=22, phase=4, step=3,
                          say="The stop goes just below C, at 36. The risk is 44 minus 36, which is 8 per share. "
                              "Risking 200 dollars, that's 200 divided by 8, or 25 shares."),
                     dict(upto=22, phase=5, step=4,
                          say="The measured target is C plus the first leg: 38 plus 30 is 68. From the entry, "
                              "that's 24 of reward for 8 of risk, or 3 R."),
                     dict(upto=35, phase=5, step=4,
                          say="Here price reached 68. But many second legs stop short. Some traders take part of "
                              "the position off earlier, so they don't depend on the full target."),
                 ]),
            dict(id="entries", chapter="Where to enter", kind="compare", heading="Where to enter",
                 cols=["", "As price turns from C", "On a break of the pause"],
                 rows=[["When", "A strong candle away from C", "A close above the pause's small high"],
                       ["Good side", "Tighter stop, more reward", "More proof the pause is over"],
                       ["Bad side", "Less proof, more false starts", "A later entry, less reward"],
                       ["Stop", "Just beyond C", "Just beyond C, or the break"]],
                 segs=[
                     dict(rows=0, say="There are two common places to enter a measured move."),
                     dict(rows=1, say="You can enter as price turns away from C, on a strong candle. Or you can "
                                      "wait for a close above the pause's last small high."),
                     dict(rows=2, say="The early entry gives a tighter stop and more reward. The later entry gives "
                                      "more proof that the pause is really over."),
                     dict(rows=3, say="The downside of the early entry is more false starts. The downside of the "
                                      "later entry is less reward left to the target."),
                     dict(rows=4, say="Either way, the idea is wrong if price breaks back beyond C. That's where "
                                      "the stop usually goes. Pick one method, and test it on past charts."),
                 ]),
            dict(id="guide", chapter="A rough guide only", kind="cards", heading="A rough guide, not a promise",
                 segs=[
                     dict(say="Let's be honest about what a measured move can and can't do.", show=None),
                     dict(say="It's a rule of thumb, not a law. Markets don't know where your points A, B and C "
                              "are.", show="A rule of thumb, not a law"),
                     dict(say="The second leg often stops short of the target, and sometimes it goes much "
                              "further. Equal legs are a tendency, not a rule.",
                          show="Leg 2 can stop short, or overshoot"),
                     dict(say="Two traders can pick different swing points, and get different targets. That's "
                              "why some treat the target as a zone, not one exact price.",
                          show="Different points, different targets"),
                     dict(say="On long-term charts, some traders measure the legs in percent instead of price "
                              "points, because a move of 10 means more at 20 than at 200.",
                          show="Long charts: some measure in percent"),
                     dict(say="So use it to plan, not to hope. If a key level sits before the target, many traders "
                              "plan to take profit there instead.", show="A level before the target? Plan for it."),
                 ]),
            dict(id="failed", chapter="When leg 2 falls short", kind="pattern", noise=0.02,
                 path=[[0, 0.24], [3, 0.20], [13, 0.50], [15, 0.43], [16, 0.46], [19, 0.38], [21, 0.44],
                       [25, 0.55], [29, 0.33], [33, 0.26]],
                 marks=[dict(_MM_MARKS[0], phase=1), dict(_MM_MARKS[1], phase=1), dict(_MM_MARKS[2], phase=1),
                        dict(_MM_MARKS[5], phase=1),
                        dict(kind="hline", y=0.36, x0=19, x1=34, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=25, where="high", text="STALLS", dx=-5, dy=0.14, color="accent",
                             phase=3),
                        dict(kind="arrow", at=29, where="low", text="BELOW C", dx=-5, dy=0.14, color="stop",
                             phase=4)],
                 segs=[
                     dict(upto=22, phase=1, label="LEG 1, PAUSE, TURN",
                          say="Now an honest example where the measured move doesn't work. Illustrative only. "
                              "Leg one, a pause, and a turn up from C. Everything looks the same."),
                     dict(upto=22, phase=2, label="BUY, STOP BELOW C",
                          say="A trader buys, with a stop below C, and a target at the measured level."),
                     dict(upto=26, phase=3, label="STALLS",
                          say="The second leg starts, but it stalls far below the target. The candles get small, "
                              "and buyers lose interest."),
                     dict(upto=30, phase=4, label="STOPPED OUT",
                          say="Then price falls back below C and hits the stop. The measured move idea is gone."),
                     dict(upto=34, phase=4, label="STOPPED OUT",
                          say="That's a planned loss of one R. It's why the stop and the size come first, and the "
                              "target comes last. A target you never reach doesn't protect you."),
                 ]),
            dict(id="decisions", chapter="Using it in a plan", kind="cards", heading="Using it in a plan", segs=[
                dict(say="So how do traders actually use measured moves in a plan?", show=None),
                dict(say="As a reward check before the trade. If the measured target is closer than your stop is "
                         "far, the trade may not be worth it.", show="Check reward against risk first"),
                dict(say="As a place to take some profit. Many traders take part of the position off near the "
                         "target, and manage the rest.", show="Take some profit near the target"),
                dict(say="As a warning sign. If price reaches the target quickly and then stalls, the move may "
                         "be tired.", show="Fast to target, then stalling = caution"),
                dict(say="Combined with levels. A measured target that lines up with resistance or a supply zone "
                         "gets more attention.", show="Target + a level = more attention"),
                dict(say="And with the higher timeframe. A measured move with the bigger trend usually makes more "
                         "sense than one against it.", show="With the higher timeframe trend"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with measured moves.", show=None),
                dict(say="One: projecting from C before C is finished. If the pause keeps going, your target "
                         "keeps moving.", show="1. Projecting before C is finished"),
                dict(say="Two: holding for the exact target, and watching a good profit turn into a loss when "
                         "price stops short.", show="2. Holding for the exact target"),
                dict(say="Three: picking points to get a nicer number. Use the clear swings, every time.",
                     show="3. Picking points to fit a wish"),
                dict(say="Four: ignoring a deep pause. If the pause erases most of the first leg, the trend may "
                         "be changing.", show="4. Ignoring a pause that's too deep"),
                dict(say="And five: no stop. A measured move is only an idea until price proves it. If C breaks, "
                         "you want to be out.", show="5. No stop beyond C"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's how to practise, without risking money.", show=None),
                dict(say="Scroll back on a past chart, and find ten clear trend moves with a pause in the middle.",
                     show="1. Find 10 moves with a pause"),
                dict(say="Mark A, B and C, and project D, before you move the chart forward.",
                     show="2. Mark A, B, C and project D"),
                dict(say="Move forward. Did the second leg stop short, reach the target, or go further?",
                     show="3. Short, reached, or beyond?"),
                dict(say="Write down where a stop below C would have been, and the reward in R.",
                     show="4. Note the stop and the reward in R"),
                dict(say="After ten examples, you'll have your own sense of how reliable this rough guide is.",
                     show="5. Learn from your own results"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Where does the measured target get projected from?",
                          options=["From point A", "From point B", "From point C"], answer=2,
                          pattern=dict(path=_MM_PATH, noise=0.02, upto=22, phase=1, reveal_upto=35,
                                       reveal_phase=2,
                                       marks=[dict(_MM_MARKS[0], phase=1), dict(_MM_MARKS[1], phase=1),
                                              dict(_MM_MARKS[2], phase=1), dict(_MM_MARKS[3], phase=1),
                                              dict(_MM_MARKS[4], phase=2), dict(_MM_MARKS[5], phase=2)])),
                     dict(text="A is 20, B is 50, C is 38. What is the rough measured target?",
                          options=["60", "68", "80"], answer=1, tag="EXAMPLE NUMBERS"),
                     dict(text="A falling version: A, B, then a bounce to C. What is it?",
                          options=["A measured move down", "A double bottom", "A V bottom"], answer=0,
                          pattern=dict(path=_MM_PATH, dir="bear", noise=0.02, upto=22, phase=1, reveal_upto=35,
                                       reveal_phase=2,
                                       marks=[dict(_MM_MARKS[0], phase=1), dict(_MM_MARKS[1], phase=1),
                                              dict(_MM_MARKS[2], phase=1), dict(_MM_MARKS[4], phase=2)])),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In a measured move, where does the target get projected "
                             "from? A, from point A. B, from point B. Or C, from point C.",
                          "The answer is C, from point C.",
                          "You measure the first leg, from A to B, and then copy that distance from C, the end of "
                          "the pause.") +
                       _q(1, "Question two. These are example numbers. A is 20, B is 50, and C is 38. What is the "
                             "rough measured target? A, 60. B, 68. Or C, 80.",
                          "The answer is B, 68.",
                          "The first leg is 50 minus 20, which is 30. Then 38 plus 30 is 68. A rough guide, not a "
                          "promise.") +
                       _q(2, "Question three. Price falls from A to B, then bounces to C. What could this be? A, a "
                             "measured move down. B, a double bottom. Or C, a V bottom.",
                          "The answer is A, a measured move down.",
                          "A first leg down, a bounce that stays below A, and then a possible second leg down.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A measured move has three parts: a first leg, a pause, and a second leg in the same "
                         "direction.", show="Leg 1, pause, leg 2"),
                dict(say="Measure the first leg from A to B, then copy it from C to get a rough target.",
                     show="Measure A to B. Copy it from C."),
                dict(say="A healthy pause gives back only part of the first leg, and looks calmer than it.",
                     show="A healthy pause is partial and calm"),
                dict(say="The stop usually goes beyond C, and the size comes from that distance.",
                     show="Stop beyond C. Size from the stop."),
                dict(say="Second legs often stop short or overshoot. It's a rough guide, never a promise.",
                     show="A rough guide, never a promise"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn two patterns with memorable names: the bump "
                         "and run reversal, and the Adam and Eve double bottom.", show="Next: Bump and Run, Adam and Eve"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by marking ten measured moves on "
                         "past charts.", show="Practice: mark 10 measured moves"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-25  (topics 205, 206)
    "b25_bump_run_adam_eve": dict(
        code="B-25", track="B", topics=[205, 206], playlist=PRICE_ACTION,
        title="Bump and Run, Adam and Eve",
        titles=["Bump and Run Reversal and Adam and Eve Double Bottom Explained for Beginners",
                "Bump and Run Reversal Pattern: Lead-In, Bump and Run (Price Action Lesson)",
                "Adam and Eve Double Bottom: How Traders Read It, With Entry, Stop and Failures"],
        thumb=("BUMP & RUN", "ADAM & EVE", "PATTERNS"), thumb_tag="FULL LESSON",
        thumb_setup="trendline", panel_tag="PRICE ACTION\nlesson 25",
        level="Price Action Masterclass - lesson 25", seo_setup="trendline",
        extra_tags=["bump and run reversal", "bump and run pattern", "adam and eve double bottom",
                    "adam and eve pattern", "double bottom", "reversal patterns", "chart patterns for beginners",
                    "price action for beginners"],
        hashtags=["#chartpatterns", "#doublebottom", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 25 of the Price Action Masterclass. Learn the bump and run reversal, where a calm trend "
                 "turns into a steep bump and then breaks its original trendline, and the Adam and Eve double "
                 "bottom, where a sharp low is followed by a wide, rounded low. Names and definitions vary, so we "
                 "keep the rules general. Includes entries, stops and targets with example numbers, a failed "
                 "pattern, common mistakes, a checklist and a quiz."),
        objectives=["What a bump and run reversal is: lead-in, bump, run",
                    "How traders use the lead-in trendline",
                    "What an Adam and Eve double bottom is",
                    "The four Adam and Eve combinations",
                    "Entry, stop and target with example numbers",
                    "A failed pattern, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A TREND THAT GETS TOO EXCITED", noise=0.02,
                 path=_BARR_PATH,
                 marks=[dict(_BARR_LINE, phase=1)],
                 segs=[
                     dict(upto=19, phase=1,
                          say="Price climbs calmly along a trendline. Then, suddenly, it takes off, far too fast, "
                              "far above the line."),
                     dict(upto=39, phase=1,
                          say="When the excitement fades, price falls back to the old trendline and breaks "
                              "through it. Traders call this a bump and run reversal."),
                     dict(upto=45, phase=1,
                          say="In this lesson you'll learn it, and a double bottom with a memorable name, the Adam "
                              "and Eve. You'll see how traders plan them, and how they fail."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the bump and run reversal, and its three parts: the lead-in, the bump, and the run.",
                     show="Bump and run: lead-in, bump, run"),
                dict(say="Then how traders use the original trendline to time the trade.",
                     show="Using the lead-in trendline"),
                dict(say="Next, the Adam and Eve double bottom, and the four combinations of sharp and round lows.",
                     show="Adam and Eve, and its combinations"),
                dict(say="We'll plan both with example numbers: entry, stop and target.",
                     show="Entry, stop and target with numbers"),
                dict(say="And finally, a failed pattern, common mistakes, a checklist, and a quiz.",
                     show="A failed pattern, mistakes, and a quiz"),
            ]),
            dict(id="what_barr", chapter="What is bump and run?", kind="cards", heading="What is a bump and run?",
                 segs=[
                     dict(say="Let's define it. One honest note first: these pattern names were popularised in "
                              "chart pattern books, and definitions vary from author to author.",
                          show="Names and definitions vary"),
                     dict(say="In general terms, a bump and run reversal starts with a lead-in. Price trends at a "
                              "calm, steady angle, and you can draw a trendline under it.",
                          show="1. LEAD-IN: a calm trend with a trendline"),
                     dict(say="Then comes the bump. Price speeds up and climbs much more steeply, far away from "
                              "the trendline. Excitement and chasing take over.",
                          show="2. BUMP: a much steeper climb"),
                     dict(say="Eventually the bump runs out of buyers. Price falls back toward the lead-in "
                              "trendline.", show="The bump fades back to the line"),
                     dict(say="Then the run. Price breaks below the lead-in trendline, and a move down can "
                              "follow. That break is what completes the pattern.",
                          show="3. RUN: a break of the lead-in line"),
                     dict(say="There's also a bottom version. A calm downtrend, a steep plunge, and then a break "
                              "above the falling trendline.", show="Bottom version: the mirror image"),
                 ]),
            dict(id="barr_chart", chapter="Bump and run, step by step", kind="pattern", noise=0.02,
                 path=_BARR_PATH,
                 panel=["Lead-in", "Bump", "Back to the line", "Break below", "Run"],
                 marks=[dict(_BARR_LINE, phase=1),
                        dict(kind="text", x=9, y=0.47, text="LEAD-IN", color="muted", size=22, phase=1),
                        dict(_BARR_BUMP, phase=2),
                        dict(kind="point", at=24, where="high", label="BUMP", phase=2),
                        dict(kind="point", at=34, where="low", phase=3),
                        dict(kind="arrow", at=38, where="low", text="BREAK", dx=-6, dy=0.16, color="down",
                             phase=4)],
                 segs=[
                     dict(upto=19, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. In the lead-in, price rises at a "
                              "steady angle. A trendline connects the rising lows."),
                     dict(upto=25, phase=2, step=1,
                          say="Then the bump. Price climbs far more steeply, maybe twice as fast or more, and "
                              "pulls far away from the line. Late buyers are chasing."),
                     dict(upto=35, phase=3, step=2,
                          say="The bump tops out, and price falls back. It reaches the old lead-in trendline. "
                              "Some buyers defend it, and there's a small bounce."),
                     dict(upto=39, phase=4, step=3,
                          say="Then a candle closes clearly below the lead-in trendline. The pattern is complete. "
                              "The calm trend that started it all is now broken."),
                     dict(upto=45, phase=5, step=4,
                          say="That's the run. Here price kept falling. In real charts, it may also bounce back to "
                              "retest the broken line from below before moving on."),
                 ]),
            dict(id="barr_bottom", chapter="The bottom version", kind="pattern", dir="bear", noise=0.02,
                 path=_BARR_PATH,
                 marks=[dict(_BARR_LINE, phase=1), dict(_BARR_BUMP, phase=1),
                        dict(kind="arrow", at=38, where="low", text="BREAK ABOVE", dx=-6, dy=0.16, color="up",
                             phase=2)],
                 segs=[
                     dict(upto=35, phase=1, label="LEAD-IN AND PLUNGE",
                          say="The bottom version is the mirror image. A calm downtrend, then a steep plunge far "
                              "below the falling trendline, often on fear and bad news."),
                     dict(upto=39, phase=2, label="BREAK ABOVE",
                          say="Price recovers back to the line, and then closes above it."),
                     dict(upto=45, phase=2, label="RUN UP",
                          say="That's the bottom version's run, up this time. Same logic, just flipped: buy instead "
                              "of sell, and the stop goes below instead of above."),
                 ]),
            dict(id="barr_worked", chapter="Worked example: bump", kind="pattern", fixed=True, noise=0.02,
                 path=_BARR_PATH,
                 panel=["Close below: 56", "Sell 56", "Stop 68, risk 12", "Size: 20 shares", "Target 32 (2R)"],
                 marks=[dict(_BARR_LINE, phase=1),
                        dict(kind="hline", y=0.56, x0=37, label="SELL 56", color="entry", phase=2),
                        dict(kind="hline", y=0.68, x0=35, label="STOP 68", color="stop", phase=3),
                        dict(kind="hline", y=0.32, x0=37, label="TARGET 32", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=39, phase=1, step=0,
                          say="Let's add example numbers. These are made-up teaching numbers, not a real trade. A "
                              "candle closes below the lead-in trendline at 56."),
                     dict(upto=39, phase=2, step=1,
                          say="A trader sells on that close, at 56."),
                     dict(upto=39, phase=3, step=2,
                          say="The small bounce before the break topped out at 67, so the stop goes just above it, "
                              "at 68. The risk is 68 minus 56, which is 12 per share."),
                     dict(upto=39, phase=4, step=3,
                          say="Risking 240 dollars, the size is 240 divided by 12, which is 20 shares."),
                     dict(upto=39, phase=5, step=4,
                          say="A 2 R target is 2 times 12, which is 24 below the entry. 56 minus 24 is 32."),
                     dict(upto=45, phase=5, step=4,
                          say="In this example, price reached 32. Some traders also look at where the bump "
                              "started as a rough area, but no target is a promise."),
                 ]),
            dict(id="what_ae", chapter="What is Adam and Eve?", kind="cards", heading="What is Adam and Eve?",
                 segs=[
                     dict(say="Now the second pattern. Again, the name comes from chart pattern books, and "
                              "traders define it in slightly different ways.", show="Another name that varies"),
                     dict(say="Adam and Eve is a kind of double bottom. In the double top lesson, you saw two lows "
                              "at about the same level, with a neckline between them.",
                          show="A type of double bottom"),
                     dict(say="The difference is the shape of the two lows. Adam is the first low. It's sharp and "
                              "narrow, like a V, often with a long lower wick.", show="ADAM: a sharp, narrow first low"),
                     dict(say="Eve is the second low. It's wide and rounded, like a bowl, and takes longer to "
                              "form.", show="EVE: a wide, rounded second low"),
                     dict(say="Just like any double bottom, it's only complete when price closes above the "
                              "neckline, the high between the two lows.", show="Complete on a close above the neckline"),
                     dict(say="And there's a top version, often called an Adam and Eve double top: a sharp high, "
                              "then a rounded high.", show="Top version: sharp high, then round high"),
                 ]),
            dict(id="ae_chart", chapter="Adam and Eve, step by step", kind="pattern", noise=0.015, path=_AE_PATH,
                 panel=["Downtrend", "Adam: sharp", "Neckline", "Eve: rounded", "Close above"],
                 marks=[dict(kind="point", at=11, where="low", label="ADAM", phase=2),
                        dict(_AE_NECK, phase=3),
                        dict(kind="point", at=22, where="low", label="EVE", phase=4),
                        dict(kind="arrow", at=31, where="high", text="CLOSE ABOVE", dx=-6, dy=0.12, color="up",
                             phase=5)],
                 segs=[
                     dict(upto=9, phase=1, step=0,
                          say="Here's an illustrative example. First, a downtrend. A bottom pattern needs a fall "
                              "before it."),
                     dict(upto=13, phase=2, step=1,
                          say="Price drops fast into a sharp low, and snaps back just as fast. That narrow, pointed "
                              "low is Adam."),
                     dict(upto=15, phase=3, step=2,
                          say="The rally stalls at a high. That high becomes the neckline."),
                     dict(upto=30, phase=4, step=3,
                          say="Then price drifts down again, slowly this time. It forms a wide, rounded low near "
                              "the first one, and curves back up. That's Eve."),
                     dict(upto=32, phase=5, step=4,
                          say="A candle closes above the neckline. Now the Adam and Eve double bottom is complete."),
                     dict(upto=39, phase=5, step=4,
                          say="Here price came back to retest the neckline, held, and rallied. The slow, rounded "
                              "Eve suggests that selling dried up gradually."),
                 ]),
            dict(id="combos", chapter="Four combinations", kind="compare", heading="Four combinations",
                 cols=["", "First low", "Second low"],
                 rows=[["Adam and Adam", "Sharp and narrow", "Sharp and narrow"],
                       ["Adam and Eve", "Sharp and narrow", "Wide and rounded"],
                       ["Eve and Adam", "Wide and rounded", "Sharp and narrow"],
                       ["Eve and Eve", "Wide and rounded", "Wide and rounded"]],
                 segs=[
                     dict(rows=0, say="Some pattern books go one step further, and name four combinations of sharp "
                                      "and rounded lows."),
                     dict(rows=1, say="Adam and Adam: two sharp, narrow lows."),
                     dict(rows=2, say="Adam and Eve: a sharp first low, then a rounded second low. That's the one "
                                      "we just drew."),
                     dict(rows=3, say="Eve and Adam: a rounded first low, then a sharp second low."),
                     dict(rows=4, say="And Eve and Eve: two wide, rounded lows."),
                     dict(rows=4, say="For a beginner, the names matter less than the rule they all share. It's a "
                                      "double bottom, and it's only complete on a close above the neckline."),
                 ]),
            dict(id="ae_worked", chapter="Worked example: Adam & Eve", kind="pattern", fixed=True, noise=0.015,
                 path=_AE_PATH,
                 panel=["Neckline 58", "Buy 60 on retest", "Stop 55, risk 5", "Size: 50 shares", "Target 70 (2R)"],
                 marks=[dict(kind="hline", y=0.58, x0=13, label="NECKLINE 58", phase=1),
                        dict(kind="hline", y=0.60, x0=32, label="BUY 60", color="entry", phase=2),
                        dict(kind="hline", y=0.55, x0=32, label="STOP 55", color="stop", phase=3),
                        dict(kind="hline", y=0.70, x0=32, label="TARGET 70", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=32, phase=1, step=0,
                          say="Now example numbers. These are made-up teaching numbers. The neckline is at 58, "
                              "Adam's low is 30, and price has just closed above the neckline."),
                     dict(upto=34, phase=2, step=1,
                          say="Price comes back to retest the old neckline. The trader has a buy order at 60, "
                              "and it fills."),
                     dict(upto=34, phase=3, step=2,
                          say="The stop goes at 55, below the retest and back under the neckline. The risk is 60 "
                              "minus 55, which is 5 per share."),
                     dict(upto=34, phase=4, step=3,
                          say="Risking 250 dollars, the size is 250 divided by 5, which is 50 shares."),
                     dict(upto=34, phase=5, step=4,
                          say="A first target at 2 R is 2 times 5, which is 10 above the entry. 60 plus 10 is 70."),
                     dict(upto=39, phase=5, step=4,
                          say="The pattern's height is 58 minus 30, which is 28. Projected up from the neckline, "
                              "58 plus 28 gives a rough area near 86. Here price got there, but treat it as a "
                              "rough guide, not a promise."),
                 ]),
            dict(id="compare", chapter="Bump and run vs Adam & Eve", kind="compare",
                 heading="Bump and run vs Adam and Eve",
                 cols=["", "Bump and run", "Adam and Eve"],
                 rows=[["Type", "A reversal after a runaway trend", "A double bottom (or top)"],
                       ["Key line", "The lead-in trendline", "The neckline"],
                       ["Complete when", "A close beyond the trendline", "A close beyond the neckline"],
                       ["Stop", "Beyond the last bounce", "Beyond the retest, or the lows"],
                       ["Wrong if", "Price climbs back above the line", "Price falls back below the lows"]],
                 segs=[
                     dict(rows=0, say="Let's line the two patterns up side by side."),
                     dict(rows=1, say="The bump and run is a reversal after a trend that ran too far, too fast. Adam "
                                      "and Eve is a special kind of double bottom, or double top."),
                     dict(rows=2, say="The bump and run's key line is the lead-in trendline. For Adam and Eve, it's "
                                      "the neckline."),
                     dict(rows=3, say="Both are complete only on a close beyond that line. Not a wick, a close."),
                     dict(rows=4, say="The stop usually goes beyond the last bounce for the bump and run, and beyond "
                                      "the retest, or the lows, for Adam and Eve."),
                     dict(rows=5, say="And each has a point where the idea is clearly wrong. That's where you want "
                                      "to be out, with a small, planned loss."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="pattern", noise=0.015,
                 path=[[0, 0.82], [6, 0.56], [8, 0.62], [11, 0.30], [14, 0.58], [17, 0.45], [19, 0.37],
                       [22, 0.32], [25, 0.35], [27, 0.42], [30, 0.55], [31, 0.61], [32, 0.63], [36, 0.45],
                       [37, 0.48], [41, 0.24]],
                 marks=[_AE_NECK,
                        dict(kind="hline", y=0.54, x0=31, x1=42, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=36, where="low", text="BACK BELOW", dx=-6, dy=0.14, color="stop",
                             phase=3),
                        dict(kind="arrow", at=41, where="low", text="NEW LOW", dx=-6, dy=0.10, color="down",
                             phase=4)],
                 segs=[
                     dict(upto=32, phase=1, label="ADAM, EVE, BREAK",
                          say="Now an honest example of an Adam and Eve that fails. Illustrative only. A sharp "
                              "low, a rounded low, and a close above the neckline."),
                     dict(upto=33, phase=2, label="BUY THE BREAK",
                          say="A trader buys the break, with a stop below the neckline area."),
                     dict(upto=37, phase=3, label="BACK BELOW",
                          say="But the breakout has no follow-through. Price falls back below the neckline, and "
                              "the stop is hit."),
                     dict(upto=42, phase=4, label="FAILED",
                          say="Then it breaks below both lows. The downtrend continues. What looked like a bottom "
                              "was just a pause."),
                     dict(upto=42, phase=4, label="FAILED",
                          say="The loss was small because it was planned. A breakout that falls straight back "
                              "inside is one of the clearest warnings a pattern can give you."),
                 ]),
            dict(id="context", chapter="Where they show up", kind="cards", heading="Where they show up", segs=[
                dict(say="Both of these patterns are reversal patterns, so where they appear matters a lot.",
                     show=None),
                dict(say="A bump and run top usually comes after a long, steady climb that suddenly speeds up. "
                         "The steep part, the bump, is what traders watch for.",
                     show="Bump and run: after a calm trend speeds up"),
                dict(say="Adam and Eve bottoms usually form after a clear downtrend, near an area of support.",
                     show="Adam & Eve: after a downtrend, near support"),
                dict(say="In the middle of a choppy range, the same shapes appear by chance all the time. There, "
                         "they mean very little.", show="Inside chop, the shapes mean little"),
                dict(say="A higher timeframe check helps. If the bigger trend is still strong, a small reversal "
                         "shape is often just a pause.", show="Check the bigger trend first"),
                dict(say="And names and exact rules for both patterns differ between traders and books, so treat "
                         "them as ideas to study, not fixed laws.", show="Names and rules vary: study, don't worship"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with these patterns.", show=None),
                dict(say="One: selling the bump while it's still climbing. A steep rally can stay steep much "
                         "longer than you expect.", show="1. Selling a bump that's still rising"),
                dict(say="Two: drawing the lead-in line after the fact, to make the break look perfect. Draw it "
                         "early, and don't redraw it.", show="2. Redrawing the lead-in line"),
                dict(say="Three: arguing about names. Whether it's Adam or Eve matters much less than the close "
                         "above the neckline.", show="3. Arguing about names, not closes"),
                dict(say="Four: buying before the neckline breaks. Two lows are only a possible double bottom.",
                     show="4. Buying before the neckline breaks"),
                dict(say="And five: forgetting that patterns fail. Every plan needs a stop, and a size that keeps "
                         "the loss small.", show="5. No stop, or too big a size"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A checklist for both patterns",
                 nodes=[("Trend?", "Something to reverse"), ("Key line?", "Drawn in advance"),
                        ("Close?", "Beyond the line"), ("Stop?", "Where it's wrong"),
                        ("Size?", "Risk / stop distance")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, is there a trend to reverse? Both patterns "
                                      "need one."),
                     dict(upto=1, say="Second, did you draw the key line in advance? The lead-in trendline, or the "
                                      "neckline."),
                     dict(upto=2, say="Third, has a candle actually closed beyond that line?"),
                     dict(upto=3, say="Fourth, where is the idea wrong? That's where the stop goes."),
                     dict(upto=4, say="And fifth, does the size fit your risk? Divide the money you're willing to "
                                      "lose by the stop distance."),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, wait. There will always be another chart."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A calm trend, then a steep climb far above the line. What part is this?",
                          options=["The lead-in", "The bump", "The run"], answer=1,
                          pattern=dict(path=_BARR_PATH, noise=0.02, upto=25, phase=1, reveal_upto=25,
                                       reveal_phase=2,
                                       marks=[dict(_BARR_LINE, phase=1),
                                              dict(kind="point", at=24, where="high", label="BUMP", phase=2)])),
                     dict(text="A sharp first low, then a wide, rounded second low. What is it?",
                          options=["Eve and Adam", "Adam and Eve", "Adam and Adam"], answer=1,
                          pattern=dict(path=_AE_PATH, noise=0.015, upto=31, phase=1, reveal_upto=31,
                                       reveal_phase=2,
                                       marks=[_AE_NECK,
                                              dict(kind="point", at=11, where="low", label="ADAM", phase=2),
                                              dict(kind="point", at=22, where="low", label="EVE", phase=2)])),
                     dict(text="Buy at 60, stop at 55, risk 250 dollars. How many shares?",
                          options=["25", "50", "60"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A calm trend, then a steep climb far above the trendline. "
                             "Which part of the bump and run is this? A, the lead-in. B, the bump. Or C, the run.",
                          "The answer is B, the bump.",
                          "The lead-in is the calm part. The bump is the steep climb. The run only starts after "
                          "price breaks the lead-in line.") +
                       _q(1, "Question two. A sharp first low, then a wide, rounded second low. What is it? A, Eve "
                             "and Adam. B, Adam and Eve. Or C, Adam and Adam.",
                          "The answer is B, Adam and Eve.",
                          "Adam is the sharp low, and Eve is the rounded one. And it's only complete on a close "
                          "above the neckline.") +
                       _q(2, "Question three. These are example numbers. You buy at 60, with a stop at 55, and you "
                             "risk 250 dollars. How many shares? A, 25. B, 50. Or C, 60.",
                          "The answer is B, 50 shares.",
                          "The risk per share is 60 minus 55, which is 5. 250 divided by 5 is 50.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A bump and run has three parts: a calm lead-in, a steep bump, and a run after the "
                         "lead-in line breaks.", show="Bump and run: lead-in, bump, run"),
                dict(say="It's complete on a close beyond the lead-in trendline, not while the bump is rising.",
                     show="Complete on a close beyond the line"),
                dict(say="Adam and Eve is a double bottom with a sharp first low and a rounded second low.",
                     show="Adam: sharp low. Eve: rounded low."),
                dict(say="It's complete on a close above the neckline. The height gives a rough guide, not a "
                         "promise.", show="Neckline close. Height = a rough guide."),
                dict(say="Names and definitions vary. The closes, the stop and the size are what really matter.",
                     show="Closes, stops and size matter most"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we move to intraday strategies: opening range and "
                         "initial balance breakouts.", show="Next: Opening Range and Initial Balance"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by finding one bump and run and "
                         "one Adam and Eve on past charts.", show="Practice: 1 bump and run, 1 Adam and Eve"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-27  (topics 303, 304)
    "b27_opening_range_initial_balance": dict(
        code="B-27", track="B", topics=[303, 304], playlist=PRICE_ACTION,
        title="Opening Range and Initial Balance Breakouts",
        titles=["Opening Range Breakout and Initial Balance Breakout Explained for Beginners",
                "How to Trade the Opening Range Breakout (ORB): Entry, Stop and Target",
                "Initial Balance Breakout Explained: The First Hour of the Trading Day"],
        thumb=("OPENING", "RANGE", "BREAKOUTS"), thumb_tag="FULL LESSON",
        thumb_setup="orb", panel_tag="PRICE ACTION\nlesson 27",
        level="Price Action Masterclass - lesson 27", seo_setup="orb",
        extra_tags=["opening range breakout", "ORB strategy", "initial balance", "initial balance breakout",
                    "first hour of trading", "market open strategy", "day trading for beginners",
                    "intraday breakout"],
        hashtags=["#openingrangebreakout", "#daytrading", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 27 of the Price Action Masterclass. Learn the opening range breakout and the initial "
                 "balance breakout: how traders mark the high and low of the first minutes or the first hour "
                 "of the session, how they enter on a break or a retest, where the stop goes, and how a target "
                 "can be planned, with example numbers. Window lengths differ by trader and market. Includes a "
                 "failed breakout, filters, common mistakes and a quiz."),
        objectives=["What the opening range is, and common windows",
                    "The opening range breakout, step by step",
                    "Stops and targets, with example numbers",
                    "What the initial balance is",
                    "The initial balance breakout",
                    "A failed breakout, filters, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="orb", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, say="The first minutes after a market opens are often the busiest of the day. "
                                       "Orders from overnight news all arrive at once."),
                     dict(phase=1, say="Many day traders don't trade those minutes at all. They watch, and mark "
                                       "the high and the low. That box is called the opening range."),
                     dict(phase=2, say="In this lesson you'll learn the opening range breakout, and its bigger "
                                       "cousin, the initial balance breakout, including how to plan the risk and "
                                       "what a failed breakout looks like."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what the opening range is, and the common window lengths traders use.",
                     show="The opening range and its windows"),
                dict(say="Then the opening range breakout, step by step, with a break and a retest.",
                     show="The opening range breakout"),
                dict(say="Next, where the stop and target can go, with a worked example using example numbers.",
                     show="Stops and targets, with numbers"),
                dict(say="Then the initial balance: the first hour of the session, and its breakout.",
                     show="The initial balance breakout"),
                dict(say="And finally, a failed breakout, useful filters, common mistakes, and a quiz.",
                     show="A failed breakout, filters, and a quiz"),
            ]),
            dict(id="what_or", chapter="What is the opening range?", kind="cards", fixed=True,
                 heading="What is the opening range?", segs=[
                     dict(say="Let's define it.", show=None),
                     dict(say="The opening range is the highest and the lowest price of the first few minutes "
                              "after the regular session opens.", show="OPENING RANGE: high and low of the open"),
                     dict(say="Traders pick a fixed window. Common choices are the first 5, 15 or 30 minutes. "
                              "There's no official length. It differs by trader, and by market.",
                          show="Common windows: 5, 15 or 30 minutes"),
                     dict(say="For US stocks, the regular session opens at 9:30 in the morning, Eastern Time. So "
                              "a 30 minute opening range would run from 9:30 to 10:00.",
                          show="US stocks: from 9:30 a.m. Eastern Time"),
                     dict(say="If you live outside the US, your local time for that open shifts when daylight "
                              "saving changes. Always check the exchange's current hours.",
                          show="Local times shift with daylight saving"),
                     dict(say="The idea behind it: once the opening rush settles, a break beyond that box can "
                              "show which side is in control for the next part of the day. It's a tendency, not "
                              "a rule.", show="A break may show who's in control"),
                 ]),
            dict(id="orb_chart", chapter="ORB, step by step", kind="chart", setup="orb", dir="bull",
                 panel=["Opening range", "Breakout", "Retest", "Entry", "Stop + 2R target"], segs=[
                     dict(phase=1, say="Here's an illustrative opening range breakout, not a real trade. This "
                                       "example uses a 30 minute window. The box shows the high and low of those "
                                       "first 30 minutes."),
                     dict(phase=1, say="While the range is forming, the plan is simple: wait. No trades until the "
                                       "window is finished and both edges are marked."),
                     dict(phase=2, say="Later, a strong candle closes above the opening range high. That's the "
                                       "breakout."),
                     dict(phase=3, say="Just like the breakout and retest setup, patient traders don't chase. They "
                                       "wait for price to come back to the broken edge."),
                     dict(phase=4, say="The retest holds, and the entry comes on the next strong candle."),
                     dict(phase=5, say="The stop goes below the retest, and the target is 2 R above the entry."),
                     dict(phase=6, say="In this example, price reached the target. Next, let's look at the choices "
                                       "you have to make before you trade one."),
                 ]),
            dict(id="windows", chapter="Choosing the window", kind="compare", heading="Choosing the window",
                 cols=["", "5 minutes", "15 minutes", "30 minutes"],
                 rows=[["Range size", "Usually small", "In between", "Usually larger"],
                       ["Signal comes", "Very early", "In between", "Later"],
                       ["False breaks", "Tend to be more", "In between", "Tend to be fewer"],
                       ["Stop size", "Usually tighter", "In between", "Usually wider"]],
                 segs=[
                     dict(rows=0, say="Which window should you use? Each has trade-offs. These are tendencies, not "
                                      "rules."),
                     dict(rows=1, say="A short window, like 5 minutes, usually gives a small range. A longer one, "
                                      "like 30 minutes, usually gives a larger range."),
                     dict(rows=2, say="The short window gives a signal very early. The long window makes you wait "
                                      "longer."),
                     dict(rows=3, say="Early signals tend to include more false breaks, because the opening rush "
                                      "is still going. Longer windows tend to filter some of them out, but never "
                                      "all."),
                     dict(rows=4, say="And the stop follows the range. A small range usually means a tighter stop, "
                                      "and a larger range a wider one. Pick one window, and test it before you "
                                      "trust it."),
                 ]),
            dict(id="stops", chapter="Stops and targets", kind="cards", heading="Stops and targets", segs=[
                dict(say="Once you have a breakout, where do the stop and the target go? Traders use a few common "
                         "choices.", show=None),
                dict(say="Stop option one: the other side of the range. It's wide, but price has to travel all "
                         "the way across the box to hit it.", show="Stop 1: the other side of the range"),
                dict(say="Stop option two: the middle of the range. Tighter, and if price falls back that far, the "
                         "breakout has clearly lost its strength.", show="Stop 2: the middle of the range"),
                dict(say="Stop option three: just beyond the retest, if you entered on a retest.",
                     show="Stop 3: just beyond the retest"),
                dict(say="For targets, some traders use a fixed multiple of the risk, like 2 R. Others project the "
                         "range's height from the broken edge.", show="Target: 2 R, or the range height"),
                dict(say="And because this is a day trade, many traders simply close the trade before the session "
                         "ends, whatever happens.", show="Day trade: out before the close"),
            ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015,
                 path=_ORB_PATH,
                 panel=["Range 100 to 102", "Close above 102", "Buy 102 on retest", "Stop 101, risk 1",
                        "Target 104 (2R)"],
                 marks=[dict(_ORB_ZONE, phase=1),
                        dict(kind="text", x=2.5, y=0.475, text="FIRST 30 MIN", color="muted", size=20, phase=1),
                        dict(kind="hline", y=0.60, x0=5.5, label="HIGH 102", dashed=True, phase=1, until=3),
                        dict(kind="arrow", at=13, where="high", text="CLOSE ABOVE", dx=-5, dy=0.12, color="up",
                             phase=2, until=3),
                        dict(kind="hline", y=0.60, x0=13, label="BUY 102", color="entry", phase=3),
                        dict(kind="hline", y=0.55, x0=13, label="STOP 101", color="stop", phase=4),
                        dict(kind="hline", y=0.70, x0=13, label="TARGET 104", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=6, phase=1, step=0,
                          say="Let's put example numbers on it. These are made-up teaching numbers, on 5 minute "
                              "candles. In the first 30 minutes, the high is 102 and the low is 100."),
                     dict(upto=13, phase=1, step=0,
                          say="For a while, price stays inside the range. No breakout, no trade."),
                     dict(upto=14, phase=2, step=1,
                          say="Then a candle closes above 102. That's the breakout. The trader doesn't chase it."),
                     dict(upto=16, phase=3, step=2,
                          say="Price dips back to the old high at 102, and the trader's buy order at 102 fills on "
                              "the retest."),
                     dict(upto=16, phase=4, step=3,
                          say="The stop goes at the middle of the range, 101. The risk is 102 minus 101, which is "
                              "1 per share. Risking 100 dollars, that's 100 shares."),
                     dict(upto=16, phase=5, step=4,
                          say="A 2 R target is 2 times 1, which is 2 above the entry. 102 plus 2 is 104. That also "
                              "happens to be the range height, 2, projected up from the high."),
                     dict(upto=23, phase=5, step=4,
                          say="In this example, price reached 104. If it had fallen back to 101 instead, the loss "
                              "would have been about 100 dollars, as planned, plus any costs."),
                 ]),
            dict(id="what_ib", chapter="What is initial balance?", kind="cards",
                 heading="What is the initial balance?", segs=[
                     dict(say="Now the initial balance.", show=None),
                     dict(say="The initial balance is the high and low of the first hour of the regular trading "
                              "session, in many markets. It's a bigger version of the opening range.",
                          show="INITIAL BALANCE: high and low of hour one"),
                     dict(say="The term comes from Market Profile, a way of studying where a market spends its "
                              "time during the day.", show="A term from Market Profile"),
                     dict(say="For US stocks and US stock index futures, many traders measure it from 9:30 to "
                              "10:30 in the morning, Eastern Time, even though futures trade almost around the "
                              "clock.", show="Often 9:30 to 10:30 a.m. Eastern Time"),
                     dict(say="Definitions differ. Some traders use a different window, or a different session. "
                              "Check what your market and your charting platform use.",
                          show="Windows differ. Check your market."),
                     dict(say="The idea is similar. The first hour shows where buyers and sellers first agree. A "
                              "move beyond it, called range extension, can show one side taking control.",
                          show="A move beyond it = range extension"),
                 ]),
            dict(id="ib_chart", chapter="IB breakout, step by step", kind="pattern", noise=0.015, path=_IB_PATH,
                 panel=["First hour", "Inside the IB", "Close above", "Retest", "Range extension"],
                 marks=[dict(_IB_ZONE, phase=1), dict(_IB_TEXT, phase=1),
                        dict(kind="hline", y=0.62, x0=11.5, label="IB HIGH", dashed=True, phase=2),
                        dict(kind="arrow", at=23, where="high", text="BREAKOUT", dx=-5, dy=0.12, color="up",
                             phase=3),
                        dict(kind="point", at=25, where="low", label="RETEST", phase=4),
                        dict(kind="measure", x=33.5, y0=0.62, y1=0.82, label="1x IB", color="muted", phase=5)],
                 segs=[
                     dict(upto=12, phase=1, step=0,
                          say="Here's an illustrative example on 5 minute candles. The first 12 candles make up "
                              "the first hour. Their high and low form the initial balance."),
                     dict(upto=23, phase=2, step=1,
                          say="For the next hour or so, price stays inside it. That's common. Many days spend a "
                              "lot of time inside the first hour's range."),
                     dict(upto=24, phase=3, step=2,
                          say="Then a strong candle closes above the initial balance high. That's the breakout."),
                     dict(upto=26, phase=4, step=3,
                          say="Price comes back to the old high and holds. Traders who wait for a retest look for "
                              "their entry here, with a stop back inside the range."),
                     dict(upto=33, phase=5, step=4,
                          say="Here price extended by about one full initial balance width. Some traders use that "
                              "as a rough target, but it's a guide, not a promise."),
                 ]),
            dict(id="or_vs_ib", chapter="Opening range vs IB", kind="compare",
                 heading="Opening range vs initial balance",
                 cols=["", "Opening range", "Initial balance"],
                 rows=[["Window", "Often 5 to 30 minutes", "Often the first hour"],
                       ["Range size", "Usually smaller", "Usually larger"],
                       ["Signal comes", "Earlier in the day", "Later in the day"],
                       ["Stop size", "Usually tighter", "Usually wider"],
                       ["Common in", "Stocks and futures day trading", "Futures, Market Profile traders"]],
                 segs=[
                     dict(rows=0, say="Let's compare the two."),
                     dict(rows=1, say="The opening range uses a short window, often 5 to 30 minutes. The initial "
                                      "balance is often the first hour."),
                     dict(rows=2, say="So the opening range is usually smaller, and the initial balance usually "
                                      "larger."),
                     dict(rows=3, say="The opening range gives a signal earlier in the day. The initial balance "
                                      "makes you wait longer."),
                     dict(rows=4, say="A smaller range usually means a tighter stop. A bigger range usually means a "
                                      "wider stop, and a smaller position."),
                     dict(rows=5, say="Both are used by day traders. The initial balance is especially popular with "
                                      "futures traders who use Market Profile. The logic is the same: a box, a "
                                      "break, and a plan."),
                 ]),
            dict(id="failed", chapter="When it fails", kind="chart", setup="orb", dir="bull", fail=True,
                 panel=["Opening range", "Breakout", "Retest", "Entry", "Stop + 2R target"], segs=[
                     dict(phase=1, say="Breakouts from the opening range fail too. Here's an honest example. "
                                       "Illustrative only."),
                     dict(phase=2, say="Price breaks above the range high with a strong close, just like before."),
                     dict(phase=3, say="It comes back to retest the edge."),
                     dict(phase=4, say="The entry triggers on the next candle."),
                     dict(phase=5, say="The stop and target are set before anything else."),
                     dict(phase=6, say="But buyers don't follow through. Price falls back into the range and hits "
                                       "the stop."),
                     dict(phase=6, say="That's a small, planned loss. On many days, price breaks out of the opening "
                                       "range on both sides at different times. That's why the stop matters more "
                                       "than the signal."),
                 ]),
            dict(id="filters", chapter="Useful filters", kind="cards", heading="Useful filters", segs=[
                dict(say="Traders often add filters, to skip the weakest breakouts. Here are some common ones.",
                     show=None),
                dict(say="The higher timeframe trend. A break in the direction of the daily trend tends to make "
                         "more sense than one against it.", show="With the higher timeframe trend"),
                dict(say="The size of the range. A range that's huge compared with normal days means a wide stop. "
                         "A tiny one can mean a quiet, choppy day.", show="Range too big or too small? Careful."),
                dict(say="Big scheduled news. An economic report or an earnings release can blow straight "
                         "through any range. Know the calendar.", show="Check the news calendar first"),
                dict(say="Nearby levels. If yesterday's high sits just above the range, the breakout may run "
                         "into it quickly. That's the topic of the next lesson.",
                     show="Is a key level close by?"),
                dict(say="And volume. A break on rising volume tends to be more convincing than one on "
                         "falling volume. No filter is perfect.", show="Volume on the break"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with these breakouts.", show=None),
                dict(say="One: trading inside the window. If you trade before the range has finished forming, "
                         "there's no range yet.", show="1. Trading before the window ends"),
                dict(say="Two: changing the window every day to fit the chart. Pick one, and stick with it.",
                     show="2. Changing the window every day"),
                dict(say="Three: chasing a huge breakout candle. The stop ends up far away, and the reward gets "
                         "small.", show="3. Chasing a huge breakout candle"),
                dict(say="Four: taking every break, on both sides, all day long. Many traders allow themselves "
                         "one or two attempts at most.", show="4. Taking every break, all day"),
                dict(say="And five: forgetting costs. Day trades are small moves, so commissions and the spread "
                         "matter more than you think.", show="5. Forgetting costs on small moves"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="cards", fixed=True, heading="A practice routine", segs=[
                dict(say="Here's how to practise, without risking money.", show=None),
                dict(say="Choose one market and one window, for example a 15 minute opening range.",
                     show="1. One market, one window"),
                dict(say="On twenty past days, mark the range high and low before you look at the rest of the "
                         "day.", show="2. Mark the range on 20 past days"),
                dict(say="Note which side broke first, whether it retested, and whether a 2 R target or the stop "
                         "came first.", show="3. Which side? Retest? Target or stop?"),
                dict(say="Do the same with the first hour, the initial balance, and compare the two.",
                     show="4. Repeat with the first hour"),
                dict(say="Then try it in a demo account, live, before risking real money.",
                     show="5. Then demo, live, before real money"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="When can you mark the opening range high and low?",
                          options=["Right at the open", "After the window has finished", "At the close"], answer=1,
                          chart=dict(setup="orb", dir="bull", phase=1)),
                     dict(text="In many markets, the initial balance is the high and low of\u2026",
                          options=["The first hour", "The last hour", "The previous day"], answer=0,
                          pattern=dict(path=_IB_PATH, noise=0.015, upto=12, phase=1, reveal_upto=12,
                                       reveal_phase=2, marks=[dict(_IB_ZONE, phase=2), dict(_IB_TEXT, phase=2)])),
                     dict(text="Range 100 to 102. Buy 102, stop 101. Where is a 2R target?",
                          options=["103", "104", "106"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. When can you mark the opening range high and low? A, right "
                             "at the open. B, after the window has finished. Or C, at the close.",
                          "The answer is B, after the window has finished.",
                          "Until the window ends, the high and low can still change. Mark them only once the "
                          "range is complete.") +
                       _q(1, "Question two. In many markets, the initial balance is the high and low of what? A, "
                             "the first hour. B, the last hour. Or C, the previous day.",
                          "The answer is A, the first hour.",
                          "It's the first hour of the regular session in many markets, though some traders define "
                          "it differently.") +
                       _q(2, "Question three. These are example numbers. The range is 100 to 102. You buy at 102 "
                             "with a stop at 101. Where is a 2 R target? A, 103. B, 104. Or C, 106.",
                          "The answer is B, 104.",
                          "The risk is 1 per share. 2 R is 2, so 102 plus 2 is 104.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The opening range is the high and low of the first minutes of the session. Common "
                         "windows are 5, 15 or 30 minutes.", show="Opening range: first 5, 15 or 30 minutes"),
                dict(say="The initial balance is the high and low of the first hour in many markets.",
                     show="Initial balance: often the first hour"),
                dict(say="Wait for the window to finish, then for a close beyond an edge. A retest can give a "
                         "tighter stop.", show="Wait for the window, then a close"),
                dict(say="Stops go at the other side, the middle, or beyond the retest. Size comes from the stop.",
                     show="Plan the stop first. Size from it."),
                dict(say="Windows differ by trader and market, and breakouts fail often. Test before you trust it.",
                     show="Windows differ. Test before trusting."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn previous day high and low breakouts, using "
                         "yesterday's levels to plan today.", show="Next: Previous Day High and Low Breakouts"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by marking twenty opening ranges "
                         "on past days.", show="Practice: mark 20 opening ranges"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-28  (topics 305, 306)
    "b28_previous_day_high_low": dict(
        code="B-28", track="B", topics=[305, 306], playlist=PRICE_ACTION,
        title="Previous Day High and Low Breakouts",
        titles=["Previous Day High and Low Breakouts Explained for Beginners",
                "How to Trade a Break of Yesterday's High or Low (Breakout vs Fakeout)",
                "Previous Day High and Low Strategy: Breakout, Retest, Stop and Target"],
        thumb=("YESTERDAY'S", "HIGH & LOW", "BREAKOUTS"), thumb_tag="FULL LESSON",
        thumb_setup="breakout_retest", panel_tag="PRICE ACTION\nlesson 28",
        level="Price Action Masterclass - lesson 28", seo_setup="breakout_retest",
        extra_tags=["previous day high", "previous day low", "previous day high and low strategy",
                    "PDH PDL", "breakout vs fakeout", "day trading levels", "breakout and retest",
                    "price action for beginners"],
        hashtags=["#daytrading", "#breakout", "#priceaction", "#tradingforbeginners"],
        summary=("Lesson 28 of the Price Action Masterclass. Learn why many traders mark yesterday's high and low, "
                 "how a break of the previous day high or low can be traded, how to tell a breakout from a "
                 "fakeout, and how a retest can give a clearer entry and stop, with example numbers. Includes a "
                 "failed retest, common mistakes, a checklist and a quiz."),
        objectives=["What the previous day high and low are",
                    "How to mark them before the session",
                    "Breakouts above the high and below the low",
                    "Breakout vs fakeout, and the retest",
                    "A worked example with example numbers",
                    "A failed retest, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="YESTERDAY STILL MATTERS", noise=0.015,
                 path=_PDH_PATH,
                 marks=_DAY_MARKS + [dict(_PDH_LINE, phase=1)],
                 segs=[
                     dict(upto=16, phase=1,
                          say="Before the market opens, many day traders do the same simple thing. They mark "
                              "yesterday's high and yesterday's low on their chart."),
                     dict(upto=25, phase=1,
                          say="Those two prices are some of the most watched levels of the day. When price breaks "
                              "one of them, a lot of traders notice at the same time."),
                     dict(upto=35, phase=1,
                          say="In this lesson you'll learn how traders use previous day high and low breakouts, "
                              "how to tell a real breakout from a fakeout, and how to plan the risk."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what the previous day high and low are, and why traders watch them.",
                     show="What they are, and why they matter"),
                dict(say="Then how to mark them before the session starts.", show="How to mark them"),
                dict(say="Next, breakouts above the high and below the low, step by step.",
                     show="Breakouts above the high and below the low"),
                dict(say="Then breakout versus fakeout, the retest, and a worked example with example numbers.",
                     show="Breakout vs fakeout, and a worked example"),
                dict(say="And finally, a failed retest, common mistakes, a checklist, and a quiz.",
                     show="A failed retest, mistakes, and a quiz"),
            ]),
            dict(id="what", chapter="Yesterday's high and low", kind="cards",
                 heading="Yesterday's high and low", segs=[
                     dict(say="Let's define them.", show=None),
                     dict(say="The previous day high is the highest price the market traded yesterday. The "
                              "previous day low is the lowest. Traders often shorten them to P D H and P D L.",
                          show="PDH = yesterday's high. PDL = yesterday's low."),
                     dict(say="They matter because they're shared. Almost every trader can see them, so orders "
                              "and stops tend to gather around them.", show="Everyone can see them"),
                     dict(say="Above yesterday's high, there are often stop orders from people who sold short. "
                              "Below yesterday's low, stops from people who bought.",
                          show="Stops often sit just beyond them"),
                     dict(say="So a break of one of these levels can trigger a burst of orders. Sometimes that "
                              "starts a real move. Sometimes it's a quick spike that reverses.",
                          show="A break can start a move, or a spike"),
                     dict(say="They act like the support and resistance levels you learned at the start of this "
                              "series, just with a fresh date on them every day.",
                          show="Support and resistance with a date"),
                 ]),
            dict(id="marking", chapter="Marking the levels", kind="flow", heading="Marking the levels",
                 nodes=[("Pick session", "Regular or full day"), ("Find high", "Yesterday's top"),
                        ("Find low", "Yesterday's bottom"), ("Extend", "Lines into today"),
                        ("Note open", "Above, inside, below")],
                 segs=[
                     dict(upto=0, say="Here's how to mark them, step by step. First, decide which session you use. "
                                      "For stocks, many traders use the regular session only. For futures, some "
                                      "use the full day. Be consistent."),
                     dict(upto=1, say="Second, find yesterday's highest price. A daily chart makes this easy."),
                     dict(upto=2, say="Third, find yesterday's lowest price."),
                     dict(upto=3, say="Fourth, draw both as horizontal lines, and extend them into today, on the "
                                      "timeframe you trade."),
                     dict(upto=4, say="Fifth, before the open, note where price is. Above yesterday's high, inside "
                                      "yesterday's range, or below the low. That changes how you read the day."),
                     dict(upto=4, note="Mark them before the open, not after the move.",
                          say="Do this before the session starts. Levels you draw after the move always look "
                              "better than they really were."),
                 ]),
            dict(id="pdh_chart", chapter="Breaking yesterday's high", kind="pattern", noise=0.015, path=_PDH_PATH,
                 panel=["Yesterday", "Today: below", "Close above", "Retest", "Follow-through"],
                 marks=_DAY_MARKS + [dict(_PDH_LINE, phase=1),
                                     dict(kind="arrow", at=25, where="high", text="CLOSE ABOVE", dx=-5, dy=0.12,
                                          color="up", phase=3),
                                     dict(kind="point", at=27, where="low", label="RETEST", phase=4)],
                 segs=[
                     dict(upto=16, phase=1, step=0,
                          say="Here's an illustrative example, not a real market. On the left is yesterday. Its "
                              "highest point is marked as yesterday's high."),
                     dict(upto=25, phase=2, step=1,
                          say="Today, price rises toward that level, but stays below it for a while. Sellers "
                              "defend it at first."),
                     dict(upto=26, phase=3, step=2,
                          say="Then a strong candle closes above yesterday's high. Buyers have broken the level, "
                              "and short sellers' stops above it may add fuel."),
                     dict(upto=28, phase=4, step=3,
                          say="Price pulls back and retests the broken level from above. Old resistance acting as "
                              "new support, just like the support and resistance flip."),
                     dict(upto=35, phase=5, step=4,
                          say="The retest holds, and price trends higher for the rest of the day. That's the "
                              "picture traders hope for. It doesn't always happen."),
                 ]),
            dict(id="pdl_chart", chapter="Breaking yesterday's low", kind="pattern", dir="bear", noise=0.015,
                 path=_PDH_PATH,
                 marks=_DAY_MARKS_BEAR + [dict(_PDH_LINE, phase=1),
                                          dict(kind="arrow", at=25, where="high", text="CLOSE BELOW", dx=-5,
                                               dy=0.12, color="down", phase=2)],
                 segs=[
                     dict(upto=25, phase=1, label="BELOW YESTERDAY'S LOW?",
                          say="The previous day low breakout is the mirror image. Today, price falls toward "
                              "yesterday's low and pauses above it."),
                     dict(upto=26, phase=2, label="CLOSE BELOW",
                          say="Then a candle closes below yesterday's low. Stops from buyers below the level may "
                              "add to the selling."),
                     dict(upto=35, phase=2, label="RETEST AND FALL",
                          say="Price retests the broken low from below, and then falls. Everything about the high "
                              "breakout works here too, just flipped."),
                 ]),
            dict(id="bo_vs_fake", chapter="Breakout vs fakeout", kind="compare", heading="Breakout vs fakeout",
                 cols=["", "Real breakout", "Fakeout"],
                 rows=[["The close", "Clearly beyond the level", "Back inside soon after"],
                       ["Follow-through", "More candles in that direction", "Little or none"],
                       ["Retest", "Holds the level", "Falls back through it"],
                       ["Volume", "Often rises on the break", "Often fades after the spike"],
                       ["What to do", "Manage the trade to plan", "Exit fast, small loss"]],
                 segs=[
                     dict(rows=0, say="Not every break is real. A fakeout, also called a false breakout, pokes "
                                      "beyond the level and then snaps back. Here's how they tend to differ."),
                     dict(rows=1, say="A real breakout closes clearly beyond the level. A fakeout gets back inside "
                                      "soon after."),
                     dict(rows=2, say="A real breakout usually gets follow-through: more candles in the same "
                                      "direction. A fakeout gets little or none."),
                     dict(rows=3, say="On a retest, a real breakout tends to hold the level. A fakeout falls back "
                                      "through it."),
                     dict(rows=4, say="Volume often rises on a real break, and fades after a fake spike. Often, not "
                                      "always."),
                     dict(rows=5, say="And the response is different. With a real breakout, you manage the trade "
                                      "to your plan. With a fakeout, you get out fast, with a small loss."),
                 ]),
            dict(id="fake_chart", chapter="A fakeout on the chart", kind="pattern", noise=0.015, path=_PDH_FAKE,
                 marks=_DAY_MARKS + [dict(_PDH_LINE, phase=1),
                                     dict(kind="arrow", at=26, where="high", text="POKES ABOVE", dx=-5, dy=0.12,
                                          color="accent", phase=2),
                                     dict(kind="arrow", at=28, where="low", text="BACK INSIDE", dx=4, dy=0.14,
                                          color="stop", phase=3)],
                 segs=[
                     dict(upto=25, phase=1, label="APPROACHING THE HIGH",
                          say="Here's an illustrative fakeout. Price climbs toward yesterday's high again."),
                     dict(upto=27, phase=2, label="A CLOSE ABOVE",
                          say="A candle closes above the level, and the next one pushes a little higher. Breakout "
                              "buyers jump in."),
                     dict(upto=29, phase=3, label="BACK INSIDE",
                          say="But there's no follow-through. Price falls back below yesterday's high and closes "
                              "inside yesterday's range. The breakout has failed."),
                     dict(upto=35, phase=3, label="FAKEOUT",
                          say="Then it slides toward yesterday's low. Traders who chased the break are trapped. "
                              "Some traders even trade the fakeout itself, which we covered in the traps lesson."),
                 ]),
            dict(id="entries", chapter="Three ways to enter", kind="compare", heading="Three ways to enter",
                 cols=["", "Break", "Close", "Retest"],
                 rows=[["Trigger", "Price trades through", "A candle closes beyond", "Price returns and holds"],
                       ["Speed", "Fastest", "In between", "Slowest"],
                       ["Fakeouts", "Catches the most", "Filters some", "Filters more"],
                       ["Missed moves", "Fewest", "Some", "Most"]],
                 segs=[
                     dict(rows=0, say="There are three common ways to enter a break of yesterday's high or low."),
                     dict(rows=1, say="You can enter as soon as price trades through the level, when a candle closes "
                                      "beyond it, or when price comes back to retest it and holds."),
                     dict(rows=2, say="Entering on the break is the fastest. The retest is the slowest."),
                     dict(rows=3, say="The trade-off: the faster entry gets caught by the most fakeouts. Waiting "
                                      "for a close, or a retest, tends to filter out more of them."),
                     dict(rows=4, say="But the retest also misses the most moves, because strong breaks often never "
                                      "come back. There's no perfect choice. Pick one, and test it."),
                 ]),
            dict(id="worked", chapter="Worked example", kind="pattern", fixed=True, noise=0.015, path=_PDH_PATH,
                 panel=["High 50.00", "Retest 50.10", "Buy 50.40", "Stop 49.90", "Target 51.40 (2R)"],
                 marks=_DAY_MARKS + [dict(kind="hline", y=0.60, x0=9, label="HIGH 50.00", phase=1, until=3),
                                     dict(kind="point", at=27, where="low", label="50.10", phase=2),
                                     dict(kind="hline", y=0.62, x0=24, label="BUY 50.40", color="entry",
                                          phase=3),
                                     dict(kind="hline", y=0.595, x0=24, label="STOP 49.90", color="stop",
                                          phase=4),
                                     dict(kind="hline", y=0.67, x0=24, label="TARGET 51.40", color="target",
                                          dashed=True, phase=5)],
                 segs=[
                     dict(upto=26, phase=1, step=0,
                          say="Let's use example numbers. These are made-up teaching numbers, not a real trade. "
                              "Yesterday's high is 50 dollars, and today a candle has closed above it."),
                     dict(upto=28, phase=2, step=1,
                          say="Price pulls back and retests the level, with a low of 50.10. The old high is "
                              "holding as support."),
                     dict(upto=28, phase=3, step=2,
                          say="The trader places a buy order at 50.40, so it only fills if price turns back up "
                              "from the retest."),
                     dict(upto=29, phase=4, step=3,
                          say="The stop goes at 49.90, back inside yesterday's range, below the retest. The risk "
                              "is 50.40 minus 49.90, which is 50 cents. Risking 100 dollars, that's 100 divided "
                              "by 0.50, or 200 shares."),
                     dict(upto=29, phase=5, step=4,
                          say="A 2 R target is 2 times 50 cents, which is 1 dollar above the entry. 50.40 plus 1 "
                              "is 51.40."),
                     dict(upto=35, phase=5, step=4,
                          say="In this example, price reached 51.40. If it had closed back below 50 and hit the "
                              "stop, the loss would have been about 100 dollars, plus costs."),
                 ]),
            dict(id="context", chapter="Where today opens", kind="cards", heading="Where today opens", segs=[
                dict(say="Where price opens today, compared with yesterday's range, changes how traders read these "
                         "levels.", show=None),
                dict(say="If price opens inside yesterday's range, both levels are in play. Many traders wait to "
                         "see which one breaks first.", show="Open inside: both levels in play"),
                dict(say="If price opens with a gap above yesterday's high, that high may act as support if price "
                         "comes back down to it.", show="Gap above: the high may become support"),
                dict(say="If price gaps below yesterday's low, that low may act as resistance on the way back up.",
                     show="Gap below: the low may become resistance"),
                dict(say="If yesterday's range was huge, the levels are far apart, and a break may take most of "
                         "the day. If it was tiny, breaks happen quickly and often fail.",
                     show="Huge or tiny ranges behave differently"),
                dict(say="And these levels work best together with the bigger picture: the daily trend, and "
                         "nearby levels from earlier days.", show="Combine with the daily trend"),
            ]),
            dict(id="failed", chapter="When the retest fails", kind="pattern", noise=0.015,
                 path=[[0, 0.40], [3, 0.55], [6, 0.35], [9, 0.60], [12, 0.32], [15, 0.48], [16, 0.50],
                       [19, 0.57], [21, 0.52], [24, 0.56], [25, 0.66], [27, 0.605], [29, 0.64], [32, 0.54],
                       [36, 0.40]],
                 marks=_DAY_MARKS + [dict(_PDH_LINE, phase=1),
                                     dict(kind="hline", y=0.595, x0=24, x1=37, label="STOP", color="stop",
                                          phase=2),
                                     dict(kind="arrow", at=32, where="low", text="BACK BELOW", dx=-5, dy=0.14,
                                          color="stop", phase=3)],
                 segs=[
                     dict(upto=28, phase=1, label="BREAK AND RETEST",
                          say="Now an honest example where the retest fails. Illustrative only. Price breaks "
                              "yesterday's high and comes back to retest it, just like before."),
                     dict(upto=30, phase=2, label="BUY, STOP INSIDE",
                          say="A trader buys the bounce, with a stop back inside yesterday's range."),
                     dict(upto=33, phase=3, label="BACK BELOW",
                          say="But the bounce is weak. Price falls back through the level and hits the stop."),
                     dict(upto=37, phase=3, label="FAILED",
                          say="That's a planned loss. A breakout that falls back inside yesterday's range often "
                              "means the buyers weren't strong enough. The stop protected the account."),
                 ]),
            dict(id="sessions", chapter="Which high and low?", kind="cards", heading="Which high and low?",
                 segs=[
                     dict(say="Before you mark yesterday's levels, you have to decide which hours count as "
                              "yesterday.", show=None),
                     dict(say="For stocks, most traders use the regular session, the hours when the main exchange "
                              "is open. Moves before the open or after the close are often left out.",
                          show="Stocks: often the regular session only"),
                     dict(say="Markets that trade almost all day, like many futures and currencies, have two "
                              "choices: the full twenty four hour day, or only the main daytime session.",
                          show="Futures and forex: full day or main session"),
                     dict(say="The two choices can give quite different levels. Neither is wrong, but you need to "
                              "pick one and use it every day.", show="Pick one definition and stick to it"),
                     dict(say="Check how your charting platform builds its daily candle, because that decides "
                              "where its high and low come from.", show="Check how your platform builds the day"),
                     dict(say="Many traders also watch the previous week's high and low, which work the same way on "
                              "a bigger scale. They get their own lesson in the futures section.",
                          show="Previous week high and low: same idea, bigger"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with these levels.", show=None),
                dict(say="One: marking the levels after the move. Mark them before the open, every day.",
                     show="1. Marking the levels after the move"),
                dict(say="Two: buying a wick that pokes above the high. A wick is not a close.",
                     show="2. Treating a wick as a breakout"),
                dict(say="Three: putting the stop exactly at the level, where a normal retest will hit it. Use a "
                         "small buffer.", show="3. A stop right on the level"),
                dict(say="Four: holding on after price closes back inside yesterday's range. That's often the "
                         "clearest sign the breakout failed.", show="4. Holding after a close back inside"),
                dict(say="And five: trading every break of every level. Wait for the setups that match your "
                         "plan, and accept that you'll miss some.", show="5. Trading every single break"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A previous day level checklist",
                 nodes=[("Marked?", "Before the open"), ("Context?", "Open, trend, range"),
                        ("Close?", "Beyond the level"), ("Entry?", "Break, close or retest"),
                        ("Plan?", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist. First, did you mark yesterday's high and low "
                                      "before the open?"),
                     dict(upto=1, say="Second, what's the context? Where did price open, what's the daily trend, "
                                      "and how big was yesterday's range?"),
                     dict(upto=2, say="Third, has a candle actually closed beyond the level?"),
                     dict(upto=3, say="Fourth, which entry are you using: the break, the close, or the retest? "
                                      "Decide in advance."),
                     dict(upto=4, say="And fifth, is the plan complete? A stop back inside the range, a size "
                                      "that fits your risk, and a target."),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, there's no trade. Yesterday's levels will be there again "
                              "tomorrow, with new dates."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price closed above yesterday's high, then fell back inside. What is it?",
                          options=["A real breakout", "A fakeout", "A gap fill"], answer=1,
                          pattern=dict(path=_PDH_FAKE, noise=0.015, upto=27, phase=1, reveal_upto=35,
                                       reveal_phase=2,
                                       marks=_DAY_MARKS + [dict(_PDH_LINE, phase=1),
                                                           dict(kind="arrow", at=28, where="low",
                                                                text="BACK INSIDE", dx=4, dy=0.14, color="stop",
                                                                phase=2)])),
                     dict(text="After a break of yesterday's high, where does the retest happen?",
                          options=["At yesterday's low", "At yesterday's high", "At today's open"], answer=1,
                          pattern=dict(path=_PDH_PATH, noise=0.015, upto=26, phase=1, reveal_upto=29,
                                       reveal_phase=2,
                                       marks=_DAY_MARKS + [dict(_PDH_LINE, phase=1),
                                                           dict(kind="point", at=27, where="low",
                                                                label="RETEST", phase=2)])),
                     dict(text="Buy 50.40, stop 49.90. What is a 2R target?",
                          options=["50.90", "51.40", "52.40"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price closed above yesterday's high, then quickly fell back "
                             "inside yesterday's range. What is it? A, a real breakout. B, a fakeout. Or C, a gap "
                             "fill.",
                          "The answer is B, a fakeout.",
                          "A break that can't hold and closes back inside is a false breakout. Exit fast, with a "
                          "small loss.") +
                       _q(1, "Question two. After price breaks above yesterday's high, where does a retest happen? "
                             "A, at yesterday's low. B, at yesterday's high. Or C, at today's open.",
                          "The answer is B, at yesterday's high.",
                          "Price returns to the broken level. If old resistance holds as new support, that's the "
                          "retest.") +
                       _q(2, "Question three. These are example numbers. You buy at 50.40 with a stop at 49.90. "
                             "What is a 2 R target? A, 50.90. B, 51.40. Or C, 52.40.",
                          "The answer is B, 51.40.",
                          "The risk is 50 cents. 2 R is 1 dollar, so 50.40 plus 1 is 51.40.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Yesterday's high and low are widely watched levels, and stops tend to gather beyond "
                         "them.", show="Widely watched. Stops sit beyond them."),
                dict(say="Mark them before the open, and note where today opens: above, inside or below.",
                     show="Mark before the open. Note the open."),
                dict(say="A real breakout closes beyond the level and follows through. A fakeout snaps back "
                         "inside.", show="Breakout follows through. Fakeout snaps back."),
                dict(say="You can enter on the break, the close, or the retest. Each has trade-offs.",
                     show="Break, close or retest: pick one"),
                dict(say="Keep the stop back inside yesterday's range, size from it, and accept small losses.",
                     show="Stop inside the range. Size from it."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn trendline and channel breakouts: what "
                         "happens when price breaks out of a sloping line.", show="Next: Trendline and Channel Breakouts"),
                dict(say="It's in the Price Action Masterclass playlist. Practice by marking yesterday's high and "
                         "low on twenty past days.", show="Practice: mark PDH and PDL on 20 days"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
}
