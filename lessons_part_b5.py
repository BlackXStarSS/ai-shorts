"""lessons_part_b5.py - B-52, B-53, B-54, B-55 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

# The ShinobiMaster Two-Candle Range Breakout (the channel owner's own method; rules confirmed Dec 4, 2026).
TWO_CANDLE = "ShinobiMaster Two-Candle Method"

# ---------------------------------------------------------------- exact candles for the pattern scenes
# Every big candle below is drawn from THREE waypoints (low, high, close) and the segs merge them with
# agg=3, so every drawn candle has exactly the open / high / low / close written here (open = previous close).
# Candle k is drawn at x = 3k + 1; "upto" = 3 x (number of candles shown). Checked over 300 random seeds.
# Bear scenes use the same path with dir="bear" (a mirror image); their mark y values use _yb().


def _path(cands, base, scale):
    out = []
    for k, (o, h, l, c) in enumerate(cands):
        out += [[3 * k, round((l - base) / scale, 6)], [3 * k + 1, round((h - base) / scale, 6)],
                [3 * k + 2, round((c - base) / scale, 6)]]
    return out


def _X(k):
    return 3 * k + 1


# Worked example, NQ / MNQ (tick 0.25 point). BUY: green then red. R 25,014  S 24,998.
# Breakout O 25,010 H 25,026 L 25,008 C 25,024 (71% of the body above R). Retest O 25,024 H 25,027 L 25,013 C 25,018.
# Stop A trade: entry 25,024, stop 25,007, risk 17, target 25,041.  Stop B trade: entry 25,018, stop 25,012, risk 6,
# target 25,024.  Mirror (SELL, red then green): R 25,022  S 25,006, breakout O 25,010 H 25,012 L 24,994 C 24,996,
# retest O 24,996 H 25,007 L 24,993 C 25,002. Stop A: entry 24,996, stop 25,013, target 24,979.
# Stop B: entry 25,002, stop 25,008, target 24,996.
_NQ = [(24988, 24995, 24986, 24993), (24993, 25002, 24991, 25000), (25000, 25012, 24998, 25010),
       (25010, 25014, 25000, 25002), (25002, 25011, 25001, 25010), (25010, 25026, 25008, 25024),
       (25024, 25027, 25013, 25018), (25018, 25030, 25016, 25028), (25028, 25036, 25026, 25034),
       (25034, 25043, 25031, 25041)]
_NQ_B, _NQ_S = 24975.0, 70.0
_NQ_PATH = _path(_NQ, _NQ_B, _NQ_S)


def _yq(p):                      # NQ BUY scenes
    return round((p - _NQ_B) / _NQ_S, 5)


def _yqb(p):                     # NQ SELL scenes (mirror prices)
    return round(1 - (p - _NQ_B) / _NQ_S, 5)


# Gold example, GC / MGC (tick $0.10). BUY: red then green. R 2,999.0  S 2,993.0.
# Breakout O 2,996.0 H 3,004.0 L 2,995.5 C 3,003.0 (57% above R). Retest O 3,003.0 H 3,004.5 L 2,998.8 C 3,001.0 (red).
# Stop A: entry 3,003.0, stop 2,995.1, risk 7.9, target 3,010.9.  Stop B: entry 3,001.0, stop 2,998.4, risk 2.6,
# target 3,003.6.  Mirror (SELL, green then red): R 3,007.0  S 3,001.0, breakout O 3,004.0 H 3,004.5 L 2,996.0
# C 2,997.0 (57% below S), retest O 2,997.0 H 3,001.2 L 2,995.5 C 2,999.0 (green).
# Stop A: entry 2,997.0, stop 3,004.9, target 2,989.1.  Stop B: entry 2,999.0, stop 3,001.6, target 2,996.4.
_GC = [(2990.0, 2992.5, 2989.0, 2992.0), (2992.0, 2996.0, 2991.5, 2995.5), (2995.5, 2998.0, 2993.0, 2994.0),
       (2994.0, 2999.0, 2993.5, 2997.5), (2997.5, 2998.5, 2995.0, 2996.0), (2996.0, 3004.0, 2995.5, 3003.0),
       (3003.0, 3004.5, 2998.8, 3001.0), (3001.0, 3006.0, 3000.5, 3005.5), (3005.5, 3009.0, 3004.5, 3008.5),
       (3008.5, 3012.0, 3007.5, 3011.5)]
_GC_B, _GC_S = 2985.0, 30.0
_GC_PATH = _path(_GC, _GC_B, _GC_S)


def _yg(p):
    return round((p - _GC_B) / _GC_S, 5)


def _ygb(p):
    return round(1 - (p - _GC_B) / _GC_S, 5)


def _bold(lesson):
    """Draw the coloured part of every body bar 4 times, so the 'outside the level' share is easy to see."""
    for sc in lesson["scenes"]:
        if sc.get("marks"):
            out = []
            for m in sc["marks"]:
                out += [m] * (4 if m.get("kind") == "zone" and m.get("color") in ("up", "down") else 1)
            sc["marks"] = out
    return lesson


def _agg(segs):
    return [dict(s, agg=3) for s in segs]



# Wick-poke chart (B-52 "Not a breakout"): same pair as _NQ, candle 4 wicks to 25,019 but closes 25,008 (inside),
# candle 7 is the real breakout O 25,011 C 25,023 (9 of 12 points above R = 75%), candle 8 retests (low 25,013.5).
_WK = [(24988, 24995, 24986, 24993), (24993, 25002, 24991, 25000), (25000, 25012, 24998, 25010),
       (25010, 25014, 25000, 25002), (25002, 25019, 25001, 25008), (25008, 25010, 25003, 25004),
       (25004, 25012, 25003.5, 25011), (25011, 25025, 25010, 25023), (25023, 25026, 25013.5, 25019),
       (25019, 25029, 25018, 25027)]
_WK_PATH = _path(_WK, _NQ_B, _NQ_S)

# Big candles (anatomy, 0..1): the NQ pair scaled with (p - 24,995) / 22.
_PAIR = [dict(o=0.227, h=0.773, l=0.136, c=0.682, name="GREEN"),
         dict(o=0.682, h=0.864, l=0.227, c=0.318, name="RED")]

_B52 = dict(
    code="B-52", track="B", topics=[416, 417, 418], playlist=TWO_CANDLE,
    title="The Two-Candle Range",
    titles=["The Two-Candle Range: ShinobiMaster Breakout Method, Lesson 1 (NQ, MNQ and Gold)",
            "How to Draw a Two-Candle Range for Breakout Trading on the 15-Minute Chart",
            "ShinobiMaster Two-Candle Range Breakout Explained: BUY and SELL Setups"],
    thumb=("THE TWO", "CANDLE", "RANGE"), thumb_tag="TWO-CANDLE 1",
    thumb_setup="breakout_retest", panel_tag="TWO-CANDLE\nlesson 1",
    level="ShinobiMaster Two-Candle Method - lesson 1", seo_setup="breakout_retest",
    extra_tags=["two candle range", "two candle breakout", "range breakout strategy", "15 minute chart strategy",
                "NQ futures strategy", "MNQ day trading", "gold futures day trading", "breakout and retest",
                "ShinobiMaster method"],
    hashtags=["#twocandlerange", "#nqfutures", "#daytrading", "#priceaction"],
    summary=("Lesson 1 of the ShinobiMaster Two-Candle Method, the channel owner's own breakout method for "
             "15-minute NQ, MNQ, GC and MGC charts. Learn how two back-to-back candles, one green and one red in "
             "either order, build a range: R is the highest wick and S is the lowest wick. See BUY and SELL "
             "examples in both candle orders, with example numbers. The method has not been independently "
             "backtested, so test it on past charts or a demo first. Education only, not financial advice."),
    objectives=["What the ShinobiMaster Two-Candle Method is, and the 7 lessons",
                "Which candles count: green, red, and why a doji doesn't",
                "How R and S come from the highest and lowest wick",
                "BUY setups with green-red and red-green pairs",
                "SELL setups with both candle orders",
                "Why a wick alone is not a breakout, plus a quiz"],
    scenes=[
        dict(id="intro", chapter="Intro", kind="pattern", fixed=True, path=_NQ_PATH,
             marks=[dict(kind="text", x=_X(2), y=_yq(24994), text="1", size=26, phase=2),
                    dict(kind="text", x=_X(3), y=_yq(24996), text="2", size=26, phase=2),
                    dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R", phase=3),
                    dict(kind="hline", y=_yq(24998), x0=_X(2) - 1.2, label="S", phase=3),
                    dict(kind="text", x=_X(5) - 2.4, y=_yq(25022), text="BREAKOUT", color="up", size=22,
                         ha="right", phase=4)],
             segs=_agg([
                 dict(upto=6, phase=1, label="AN EXAMPLE 15-MINUTE CHART",
                      say="Two candles. That's all this method needs to draw its levels. One green candle and one "
                          "red candle, side by side."),
                 dict(upto=12, phase=2, label="AN EXAMPLE 15-MINUTE CHART",
                      say="Welcome to the ShinobiMaster Two-Candle Range Breakout. This is the channel's own "
                          "signature method, built for the 15-minute chart on Nasdaq and gold futures."),
                 dict(upto=12, phase=3, label="AN EXAMPLE 15-MINUTE CHART",
                      say="The highest wick of the pair becomes resistance, and the lowest wick becomes support. "
                          "Then you wait for price to break out of that small box."),
                 dict(upto=18, phase=4, label="AN EXAMPLE 15-MINUTE CHART",
                      say="This is lesson one of seven. Today: how to build the range, and how buys and sells "
                          "look in both candle orders."),
                 dict(upto=30, phase=4, label="AN EXAMPLE 15-MINUTE CHART",
                      say="One honest note first. This is the channel owner's personal method. It has not been "
                          "independently backtested, so treat it as something to study and test, not a promise."),
             ])),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan for this lesson.", show=None),
            dict(say="First, a quick map of the whole seven-lesson series, so you know where everything fits.",
                 show="The 7 lessons of this series"),
            dict(say="Then which candles count for a range, and why a candle with no body doesn't.",
                 show="Which candles count"),
            dict(say="Next, how to find resistance and support from the two wicks, and why those levels "
                     "never move.", show="R and S from the two wicks"),
            dict(say="Then four examples: buys and sells, with both candle orders.",
                 show="BUY and SELL, both candle orders"),
            dict(say="And finally, the most common mistake, a wick that pokes through a level, plus a "
                     "three-question quiz.", show="Wick-only breaks, and a quiz"),
        ]),
        dict(id="series", chapter="The 7-lesson series", kind="cards", fixed=True, heading="The 7-lesson series",
             segs=[
                 dict(say="This series teaches one method, step by step. Here are the seven lessons.", show=None),
                 dict(say="Lesson one, today: the two-candle range. Lesson two: the fifty percent body rule, and "
                          "where the entry goes.", show="1. The range   2. The 50% body rule and entries"),
                 dict(say="Lesson three: the retest and the next candle. Lesson four: stop placement and the tick "
                          "buffer.", show="3. The retest   4. Stops and the tick buffer"),
                 dict(say="Lesson five: the one-to-one target and setups that fail. Lesson six: missed entries "
                          "and no-trade examples.", show="5. The 1:1 target   6. Missed and no-trade"),
                 dict(say="And lesson seven: an EMA and VWAP combo, and a filter that uses a higher timeframe.",
                      show="7. EMA/VWAP combo and the higher timeframe"),
             ]),
        dict(id="markets", chapter="Chart and markets", kind="cards", fixed=True, heading="Chart and markets",
             segs=[
                 dict(say="The method uses one chart setting and four markets.", show=None),
                 dict(say="The chart is 15-minute candles. Each candle shows fifteen minutes of trading.",
                      show="15-minute candles"),
                 dict(say="The Nasdaq contracts are NQ, the E-mini Nasdaq 100, and MNQ, the Micro, one tenth "
                          "the size. Both move in ticks of 0.25 points.", show="NQ and MNQ: tick 0.25 points"),
                 dict(say="On NQ, one full point is worth 20 dollars, so one tick is 5 dollars. On MNQ, one "
                          "point is 2 dollars, and one tick is 50 cents.",
                      show="NQ $20 a point   MNQ $2 a point"),
                 dict(say="The gold contracts are GC and MGC, the Micro gold. Gold moves in ticks of 10 cents. "
                          "A one dollar move is worth 100 dollars on GC and 10 dollars on MGC.",
                      show="GC $100 per $1   MGC $10 per $1"),
                 dict(say="Contract details can change, so check CME Group's contract pages for the current "
                          "specs before you trade any of them.", show="Check CME for current specs"),
             ]),
        dict(id="candles", chapter="Which candles count", kind="anatomy", heading="Which candles count",
             candles=[dict(o=0.25, h=0.85, l=0.15, c=0.75, name="GREEN"),
                      dict(o=0.75, h=0.85, l=0.15, c=0.25, name="RED"),
                      dict(o=0.50, h=0.80, l=0.20, c=0.50, name="DOJI")],
             segs=[
                 dict(upto=1, tags=["open", "close"],
                      say="A green candle closes higher than it opened. Buyers won those fifteen minutes."),
                 dict(upto=2, tags=["1:open", "1:close"],
                      say="A red candle closes lower than it opened. Sellers won those fifteen minutes."),
                 dict(upto=3, tags=["2:body"],
                      say="And this one is a doji. It closes right where it opened, so it has no real body. It's "
                          "neither green nor red."),
                 dict(upto=3, tags=["2:body"],
                      say="A range needs one green and one red candle. A doji with zero body is neither, so it "
                          "can't be part of the pair."),
                 dict(upto=3, tags=[],
                      say="Two greens in a row don't make a range either, and neither do two reds. You need one "
                          "of each, back to back."),
             ]),
        dict(id="rs_candles", chapter="R and S", kind="anatomy", heading="R and S from two wicks",
             candles=_PAIR, segs=[
                 dict(upto=2, tags=[],
                      say="Here's a green candle, and right after it a red candle. Back to back, one of each. "
                          "That's a valid pair."),
                 dict(upto=2, tags=["0:high", "1:high"],
                      say="Look at the two highs, the tips of the upper wicks. The red candle's wick reaches a "
                          "little higher. The highest wick of the two becomes resistance, called R."),
                 dict(upto=2, tags=["0:low", "1:low"],
                      say="Now the two lows. The green candle's wick reaches lower. The lowest wick of the two "
                          "becomes support, called S."),
                 dict(upto=2, tags=["0:high", "1:high", "0:low", "1:low"],
                      say="Notice that R and S can come from different candles. You always use the wicks, not the "
                          "bodies. Highest wick on top, lowest wick at the bottom."),
             ]),
        dict(id="build", chapter="Building the range", kind="pattern", fixed=True, path=_NQ_PATH,
             panel=["The pair", "R = highest wick", "S = lowest wick", "Levels frozen", "Inside is fine"],
             marks=[dict(kind="text", x=_X(2), y=_yq(24994), text="GREEN", color="up", size=20, phase=1),
                    dict(kind="text", x=_X(3), y=_yq(24996), text="RED", color="down", size=20, phase=1,
                         until=5),
                    dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=2),
                    dict(kind="hline", y=_yq(24998), x0=_X(2) - 1.2, label="S 24,998", phase=3),
                    dict(kind="text", x=_X(4), y=_yq(25018), text="INSIDE", color="muted", size=20, phase=5)],
             segs=_agg([
                 dict(upto=12, phase=1, step=0,
                      say="Now on a chart. This is an illustrative example with example numbers, not a real "
                          "trade. On the 15-minute chart, a green candle is followed by a red candle."),
                 dict(upto=12, phase=2, step=1,
                      say="The green candle's high is 25,012. The red candle's high is 25,014. The higher one "
                          "wins, so R is 25,014."),
                 dict(upto=12, phase=3, step=2,
                      say="The green candle's low is 24,998. The red candle's low is 25,000. The lower one wins, "
                          "so S is 24,998."),
                 dict(upto=12, phase=4, step=3,
                      say="Once both candles have closed, the levels are frozen. You don't redraw them when new "
                          "candles arrive. That keeps the plan simple and honest."),
                 dict(upto=15, phase=5, step=4,
                      say="The next candle stays inside the range. That's fine. Later candles may stay inside as "
                          "long as they like. You just wait."),
                 dict(upto=15, phase=5, step=4,
                      say="And there's no fixed time of day. Any green and red pair can make a range."),
             ])),
        dict(id="two_trades", chapter="Two trade types", kind="cards", fixed=True, heading="Two trade types",
             segs=[
                 dict(say="First, a quick preview of the trade itself. Lessons two to four explain each part.",
                      show=None),
                 dict(say="The breakout: for a buy, a green candle closes above R with at least half of its body "
                          "above R. For a sell, a red candle closes below S with at least half its body below S.",
                      show="Breakout: 50%+ of the body beyond the level"),
                 dict(say="Then you use one of two trade types. In a Stop A trade, you enter at the breakout "
                          "candle's close, with the stop just beyond the breakout candle's wick.",
                      show="Stop A trade: enter at the breakout close"),
                 dict(say="In a Stop B trade, you wait for the next candle to retest the level with its wick, "
                          "enter at that retest candle's close, and put the stop just beyond its wick.",
                      show="Stop B trade: enter at the retest close"),
                 dict(say="Both use a buffer of 3 to 5 ticks beyond the wick, and both aim for a one-to-one "
                          "target: the same distance as the risk.", show="Stop 3-5 ticks beyond   Target 1:1"),
                 dict(say="And you pick A or B before the trade, then never switch once you're in.",
                      show="Pick A or B first. Never switch."),
             ]),
        dict(id="buy_gr", chapter="BUY: green, then red", kind="pattern", fixed=True, path=_NQ_PATH,
             panel=["Green + red pair", "R 25,014", "Breakout 71%", "Retest", "Stop B trade"],
             marks=[dict(kind="text", x=_X(2), y=_yq(24994), text="1", size=24, phase=1),
                    dict(kind="text", x=_X(3), y=_yq(24996), text="2", size=24, phase=1),
                    dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=2),
                    dict(kind="hline", y=_yq(24998), x0=_X(2) - 1.2, label="S 24,998", phase=2, until=5),
                    dict(kind="zone", y0=_yq(25014), y1=_yq(25024), x0=_X(5) + 0.95, x1=_X(5) + 1.85, color="up",
                         phase=3),
                    dict(kind="text", x=_X(5) - 1.6, y=_yq(25021), text="71%", color="up", size=22, ha="right",
                         phase=3),
                    dict(kind="text", x=_X(6), y=_yq(25010), text="RETEST", size=20, phase=4),
                    dict(kind="hline", y=_yq(25018), x0=_X(6) - 1, label="ENTRY 25,018", color="entry", phase=5),
                    dict(kind="hline", y=_yq(25012), x0=_X(6) - 1, label="STOP 25,012", color="stop", phase=5),
                    dict(kind="hline", y=_yq(25024), x0=_X(6) - 1, label="TARGET 25,024", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=12, phase=1, step=0,
                      say="First example: a buy, green candle first, red candle second. Same example numbers, "
                          "Nasdaq futures on the 15-minute chart."),
                 dict(upto=15, phase=2, step=1,
                      say="R is 25,014, the red candle's high. For a buy, R is the level that matters. S stays "
                          "on the chart as the other edge of the range."),
                 dict(upto=18, phase=3, step=2,
                      say="Now a green candle opens at 25,010 and closes at 25,024. Its body is 14 points, and 10 "
                          "of them are above R. That's 71 percent, more than half, so it's a valid breakout."),
                 dict(upto=21, phase=4, step=3,
                      say="The very next candle dips back with its wick to 25,013, just below R, and closes at "
                          "25,018, back above R. That's a retest. It's a red candle, and that's fine."),
                 dict(upto=21, phase=5, step=4,
                      say="This trader chose a Stop B trade. Entry at the retest close, 25,018. Stop 4 ticks "
                          "below the retest low, at 25,012. Target one-to-one, at 25,024."),
                 dict(upto=30, phase=5, step=4,
                      say="Here, price reaches the target. Six points of risk, six points of reward. On another "
                          "day, it could hit the stop instead."),
             ])),
        dict(id="buy_rg", chapter="BUY: red, then green", kind="pattern", fixed=True, path=_GC_PATH,
             panel=["Red + green pair", "R 2,999.0", "Breakout 57%", "Stop A trade", "Target 1:1"],
             marks=[dict(kind="text", x=_X(2), y=_yg(2992.3), text="1", size=24, phase=1),
                    dict(kind="text", x=_X(3), y=_yg(2992.8), text="2", size=24, phase=1),
                    dict(kind="hline", y=_yg(2999.0), x0=_X(2) - 1.2, label="R 2,999.0", phase=2),
                    dict(kind="hline", y=_yg(2993.0), x0=_X(2) - 1.2, label="S 2,993.0", phase=2, until=4),
                    dict(kind="zone", y0=_yg(2999.0), y1=_yg(3003.0), x0=_X(5) + 0.95, x1=_X(5) + 1.85, color="up",
                         phase=3),
                    dict(kind="text", x=_X(5) - 1.6, y=_yg(3001.0), text="57%", color="up", size=22, ha="right",
                         phase=3),
                    dict(kind="hline", y=_yg(3003.0), x0=_X(5) - 1, label="ENTRY 3,003.0", color="entry",
                         phase=4),
                    dict(kind="hline", y=_yg(2995.1), x0=_X(5) - 1, label="STOP 2,995.1", color="stop", phase=4),
                    dict(kind="hline", y=_yg(3010.9), x0=_X(5) - 1, label="TARGET 3,010.9", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=12, phase=1, step=0,
                      say="Second example: a buy on gold futures, with example prices. This time the red candle "
                          "comes first, and the green candle second. The order doesn't matter."),
                 dict(upto=12, phase=2, step=1,
                      say="The green candle's high, 2,999, is the highest wick, so that's R. The red candle's low, "
                          "2,993, is the lowest wick, so that's S."),
                 dict(upto=18, phase=3, step=2,
                      say="A green candle opens at 2,996 and closes at 3,003. Its body is 7 dollars, and 4 of "
                          "them are above R. That's 57 percent. More than half, so it counts."),
                 dict(upto=18, phase=4, step=3,
                      say="This trader chose a Stop A trade: entry at the breakout close, 3,003. The breakout "
                          "candle's low is 2,995.5, and the stop goes 4 ticks below it, at 2,995.1."),
                 dict(upto=18, phase=5, step=4,
                      say="The risk is 7.9 dollars per ounce, so the one-to-one target is 7.9 above the entry, at "
                          "3,010.9."),
                 dict(upto=30, phase=5, step=4,
                      say="The next candle pulls back to R, but the stop holds, and later price reaches the "
                          "target. A Stop A trader simply stays in, whatever the next candle does."),
             ])),
        dict(id="sell_rg", chapter="SELL: red, then green", kind="pattern", fixed=True, path=_NQ_PATH,
             dir="bear",
             panel=["Red + green pair", "S 25,006", "Breakout 71%", "Stop A trade", "Target 1:1"],
             marks=[dict(kind="text", x=_X(2), y=_yqb(25024.5), text="1", size=24, phase=1),
                    dict(kind="text", x=_X(3), y=_yqb(25022.5), text="2", size=24, phase=1),
                    dict(kind="hline", y=_yqb(25022), x0=_X(2) - 1.2, label="R 25,022", phase=2, until=4),
                    dict(kind="hline", y=_yqb(25006), x0=_X(2) - 1.2, label="S 25,006", phase=2),
                    dict(kind="zone", y0=_yqb(25006), y1=_yqb(24996), x0=_X(5) + 0.95, x1=_X(5) + 1.85,
                         color="down", phase=3),
                    dict(kind="text", x=_X(5) - 1.6, y=_yqb(24999), text="71%", color="down", size=22,
                         ha="right", phase=3),
                    dict(kind="hline", y=_yqb(24996), x0=_X(5) - 1, label="ENTRY 24,996", color="entry",
                         phase=4),
                    dict(kind="hline", y=_yqb(25013), x0=_X(5) - 1, label="STOP 25,013", color="stop", phase=4),
                    dict(kind="hline", y=_yqb(24979), x0=_X(5) - 1, label="TARGET 24,979", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=12, phase=1, step=0,
                      say="Now selling. Third example, Nasdaq futures again with example numbers. Here a red "
                          "candle comes first, then a green candle."),
                 dict(upto=12, phase=2, step=1,
                      say="The red candle's high, 25,022, is the highest wick, so that's R. The green candle's "
                          "low, 25,006, is the lowest wick, so that's S. For a sell, S is the level that matters."),
                 dict(upto=18, phase=3, step=2,
                      say="A red candle opens at 25,010 and closes at 24,996. Its body is 14 points, and 10 of "
                          "them are below S. That's 71 percent, so it's a valid sell breakout."),
                 dict(upto=18, phase=4, step=3,
                      say="A Stop A trade: sell at the breakout close, 24,996. The breakout candle's high is "
                          "25,012, so the stop goes 4 ticks above it, at 25,013. That's 17 points of risk."),
                 dict(upto=18, phase=5, step=4,
                      say="One-to-one means the target is 17 points below the entry, at 24,979."),
                 dict(upto=30, phase=5, step=4,
                      say="Price bounces back up to S on the next candle, then falls to the target. It's the buy "
                          "example, flipped upside down."),
             ])),
        dict(id="sell_gr", chapter="SELL: green, then red", kind="pattern", fixed=True, path=_GC_PATH,
             dir="bear",
             panel=["Green + red pair", "S 3,001.0", "Breakout 57%", "Retest (green)", "Stop B trade"],
             marks=[dict(kind="text", x=_X(2), y=_ygb(3007.7), text="1", size=24, phase=1),
                    dict(kind="text", x=_X(3), y=_ygb(3007.2), text="2", size=24, phase=1),
                    dict(kind="hline", y=_ygb(3007.0), x0=_X(2) - 1.2, label="R 3,007.0", phase=2, until=5),
                    dict(kind="hline", y=_ygb(3001.0), x0=_X(2) - 1.2, label="S 3,001.0", phase=2),
                    dict(kind="zone", y0=_ygb(3001.0), y1=_ygb(2997.0), x0=_X(5) + 0.95, x1=_X(5) + 1.85,
                         color="down", phase=3),
                    dict(kind="text", x=_X(5) - 1.6, y=_ygb(2999.0), text="57%", color="down", size=22,
                         ha="right", phase=3),
                    dict(kind="text", x=_X(6), y=_ygb(3002.6), text="RETEST", size=20, phase=4),
                    dict(kind="hline", y=_ygb(2999.0), x0=_X(6) - 1, label="ENTRY 2,999.0", color="entry",
                         phase=5),
                    dict(kind="hline", y=_ygb(3001.6), x0=_X(6) - 1, label="STOP 3,001.6", color="stop", phase=5),
                    dict(kind="hline", y=_ygb(2996.4), x0=_X(6) - 1, label="TARGET 2,996.4", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=12, phase=1, step=0,
                      say="Last example: a sell on gold, with the green candle first and the red candle second."),
                 dict(upto=12, phase=2, step=1,
                      say="The green candle's high, 3,007, is R. The red candle's low, 3,001, is S."),
                 dict(upto=18, phase=3, step=2,
                      say="A red candle opens at 3,004 and closes at 2,997. Its body is 7 dollars, and 4 of them "
                          "are below S. 57 percent, so it counts."),
                 dict(upto=21, phase=4, step=3,
                      say="The next candle is green. Its wick climbs to 3,001.2, just above S, and it closes at "
                          "2,999, back below S. That's a retest, and the colour of the candle doesn't matter."),
                 dict(upto=21, phase=5, step=4,
                      say="A Stop B trade: sell at the retest close, 2,999. Stop 4 ticks above the retest high, "
                          "at 3,001.6. The risk is 2.6, so the target is 2.6 below, at 2,996.4."),
                 dict(upto=30, phase=5, step=4,
                      say="Price falls and reaches the target. Two directions, two candle orders, same rules."),
             ])),
        dict(id="buy_vs_sell", chapter="BUY vs SELL", kind="compare", heading="BUY vs SELL",
             cols=["", "BUY", "SELL"],
             rows=[["The range", "Green + red, either order", "Green + red, either order"],
                   ["Breakout candle", "GREEN, closes above R", "RED, closes below S"],
                   ["Body rule", "50%+ of the body above R", "50%+ of the body below S"],
                   ["Retest", "Low reaches R or lower", "High reaches S or higher"],
                   ["Stop A", "Below the breakout low", "Above the breakout high"],
                   ["Stop B", "Below the retest low", "Above the retest high"]],
             segs=[
                 dict(rows=0, say="Let's put buying and selling side by side. They're mirror images."),
                 dict(rows=1, say="The range is built the same way for both. One green and one red candle, in "
                                  "either order."),
                 dict(rows=2, say="A buy needs a green breakout candle closing above R. A sell needs a red one "
                                  "closing below S."),
                 dict(rows=3, say="For a buy, at least half the body must be above R. For a sell, at least half "
                                  "must be below S. Wicks are not counted."),
                 dict(rows=4, say="A retest is the very next candle coming back to the broken level with its "
                                  "wick. Its colour doesn't matter."),
                 dict(rows=5, say="The Stop A trade puts the stop 3 to 5 ticks beyond the breakout candle's wick."),
                 dict(rows=6, say="And the Stop B trade puts it a few ticks beyond the retest candle's wick. "
                                  "We'll compare those two stops in detail in lesson four."),
             ]),
        dict(id="wick_only", chapter="Not a breakout", kind="pattern", fixed=True, path=_WK_PATH,
             panel=["The range", "Wick through R", "Closes inside", "Real breakout", "Then the retest"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="hline", y=_yq(24998), x0=_X(2) - 1.2, label="S 24,998", phase=1),
                    dict(kind="text", x=_X(4), y=_yq(25023), text="WICK ONLY", color="stop", size=20, phase=2),
                    dict(kind="text", x=_X(4), y=_yq(24997), text="NO", color="stop", size=24, phase=3),
                    dict(kind="zone", y0=_yq(25014), y1=_yq(25023), x0=_X(7) + 0.95, x1=_X(7) + 1.85, color="up",
                         phase=4),
                    dict(kind="text", x=_X(7) - 1.6, y=_yq(25020), text="75%", color="up", size=22, ha="right",
                         phase=4),
                    dict(kind="text", x=_X(8), y=_yq(25010), text="RETEST", size=20, phase=5)],
             segs=_agg([
                 dict(upto=12, phase=1, step=0,
                      say="Now the most common mistake. The same range again: R at 25,014, S at 24,998."),
                 dict(upto=15, phase=2, step=1,
                      say="The next candle's wick shoots up to 25,019, above R. Many beginners jump in here."),
                 dict(upto=15, phase=3, step=2,
                      say="But look at the close: 25,008, back inside the range. A wick poking through R is not "
                          "a breakout. Only the close and the body count. No trade."),
                 dict(upto=24, phase=4, step=3,
                      say="A few candles later, a green candle opens at 25,011 and closes at 25,023. 9 of its 12 "
                          "points of body are above R. That's 75 percent, a real breakout."),
                 dict(upto=30, phase=5, step=4,
                      say="And the next candle's wick dips to 25,013.5, below R, so it's also a retest. The rules "
                          "turned a messy chart into one clear signal."),
             ])),
        dict(id="honest", chapter="Test it before you trust", kind="cards", fixed=True,
             heading="Test it before you trust it", segs=[
                 dict(say="Before you use this method, here are the honest facts.", show=None),
                 dict(say="This is the channel owner's own method. It has not been independently backtested, so "
                          "nobody can tell you how often it wins.", show="Not independently backtested"),
                 dict(say="It aims for a one-to-one target. That means you need to win more than half of your "
                          "trades, after fees and slippage, just to make money.",
                      show="1:1 needs a win rate above 50% after costs"),
                 dict(say="So test it first. Go back on past 15-minute charts and mark twenty ranges, breakouts "
                          "and retests. Then try it in a demo account.", show="Test on past charts, then a demo"),
                 dict(say="Futures use leverage, so keep the risk on each trade small.",
                      show="Futures are leveraged. Keep risk small."),
                 dict(say="And this video is education only. It's not financial advice, and no one can "
                          "guarantee profits with any method.", show="Education only. Not financial advice."),
             ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="Green high 25,012, red high 25,014. Where is R?",
                      options=["25,012", "25,014", "25,013"], answer=1, tag="EXAMPLE NUMBERS"),
                 dict(text="A wick pokes above R, but the candle closes inside. Breakout?",
                      options=["Yes, the wick broke R", "No, a wick alone isn't one", "Only if it's green"],
                      answer=1, tag="WICK ONLY"),
                 dict(text="Can a red candle, then a green candle, make a range?",
                      options=["No, green must be first", "Yes, either order works", "Only for SELL setups"],
                      answer=1, tag="CANDLE ORDER"),
             ],
             segs=(_q(0, "Quiz time. Question one, with example numbers. The green candle's high is 25,012, and "
                         "the red candle's high is 25,014. Where is R? A, 25,012. B, 25,014. Or C, 25,013.",
                      "The answer is B, 25,014.",
                      "R is the highest wick of the two candles. You never take an average, and you never use "
                      "the bodies.") +
                   _q(1, "Question two. A wick pokes above R, but the candle closes back inside the range. Is that "
                         "a breakout? A, yes, the wick broke R. B, no, a wick alone isn't a breakout. Or C, only "
                         "if the candle is green.",
                      "The answer is B.",
                      "A breakout needs a close beyond the level, with at least half the body beyond it. A wick "
                      "alone never counts.") +
                   _q(2, "Question three. Can a red candle followed by a green candle make a range? A, no, the "
                         "green must come first. B, yes, either order works. Or C, only for sell setups.",
                      "The answer is B, either order works.",
                      "Any back-to-back pair of one green and one red candle makes a range, for buys and for "
                      "sells.")),
             ),
        dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
            dict(say="Let's recap lesson one.", show=None),
            dict(say="The method uses 15-minute candles on NQ, MNQ, GC and MGC.", show="15-minute chart, NQ MNQ GC MGC"),
            dict(say="A range is two back-to-back candles, one green and one red, in either order. A doji doesn't "
                     "count.", show="One green + one red, either order"),
            dict(say="R is the highest wick of the two, and S is the lowest wick. Once drawn, they're frozen.",
                 show="R = highest wick   S = lowest wick"),
            dict(say="A buy needs a green candle closing above R, a sell a red candle closing below S. A wick "
                     "alone is never a breakout.", show="A wick alone is not a breakout"),
            dict(say="And it's untested by anyone independent, so practise on past charts and a demo first.",
                 show="Test it first. Not financial advice."),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson, the fifty percent body rule and entry variants: how to measure the "
                     "breakout body, and where different traders enter.",
                 show="Next: The 50% Body Rule and Entry Variants"),
            dict(say="It's in the ShinobiMaster Two-Candle Method playlist. For practice, mark twenty two-candle "
                     "ranges on past 15-minute charts.", show="Practice: mark 20 ranges on past charts"),
            dict(say="Thanks for watching, and see you in lesson two.", show="See you in lesson two"),
        ]),
    ])


# B-53 charts.
# Candidates chart: same pair as _NQ (R 25,014, S 24,998). Candle 4: O 25,002 C 25,017, 3 of 15 points above R = 20%
# (NOT valid), candle 5 falls back inside. Candle 7: O 25,008 C 25,024, 10 of 16 points above R = 62.5% (valid).
# Mirror (SELL): R 25,022, S 25,006; weak red O 25,018 C 25,003 (20% below S); valid red O 25,012 C 24,996 (62.5%).
_FC = [(24988, 24995, 24986, 24993), (24993, 25002, 24991, 25000), (25000, 25012, 24998, 25010),
       (25010, 25014, 25000, 25002), (25002, 25019, 25001, 25017), (25017, 25018, 25005, 25007),
       (25007, 25011, 25005, 25008), (25008, 25026, 25007, 25024), (25024, 25030, 25022, 25028),
       (25028, 25034, 25026, 25032)]
_FC_PATH = _path(_FC, _NQ_B, _NQ_S)
# _NQ plus one more candle (O 25,041 H 25,048 L 25,038 C 25,046) for the wick-tip variant.
# BUY wick tip: entry 25,026 (breakout high), stop 25,007, risk 19 points, target 25,045.
# SELL wick tip (mirror): entry 24,994 (breakout low), stop 25,013, risk 19 points, target 24,975 (last low 24,972).
_NQX_PATH = _path(_NQ + [(25041, 25048, 25038, 25046)], _NQ_B, _NQ_S)


def _fc_marks(bull):
    q = _yq if bull else _yqb
    lv = (25014, 25002, 25017, 25008, 25024) if bull else (25006, 25018, 25003, 25012, 24996)
    side = "up" if bull else "down"
    return [dict(kind="hline", y=q(lv[0]), x0=_X(2) - 1.2, label=("R 25,014" if bull else "S 25,006"), phase=1),
            dict(kind="zone", y0=q(lv[1]), y1=q(lv[0]), x0=_X(4) + 0.95, x1=_X(4) + 1.85, color="muted", phase=2),
            dict(kind="zone", y0=q(lv[0]), y1=q(lv[2]), x0=_X(4) + 0.95, x1=_X(4) + 1.85, color=side, phase=2),
            dict(kind="text", x=_X(4) - 1.5, y=q(lv[0] + (6 if bull else -6)), text="20%", color=side, size=22,
                 ha="right", phase=2),
            dict(kind="text", x=_X(4), y=q(lv[0] + (8 if bull else -8)), text="NO", color="stop", size=24,
                 phase=3),
            dict(kind="zone", y0=q(lv[3]), y1=q(lv[0]), x0=_X(7) + 0.95, x1=_X(7) + 1.85, color="muted", phase=4),
            dict(kind="zone", y0=q(lv[0]), y1=q(lv[4]), x0=_X(7) + 0.95, x1=_X(7) + 1.85, color=side, phase=4),
            dict(kind="text", x=_X(7) - 1.5, y=q(lv[0] + (6 if bull else -6)), text="62.5%", color=side, size=22,
                 ha="right", phase=4),
            dict(kind="text", x=_X(7), y=q(lv[4] + (5 if bull else -5)), text="YES", color="up", size=24, phase=5)]


_B53 = dict(
    code="B-53", track="B", topics=[419, 420, 421, 422], playlist=TWO_CANDLE,
    title="The 50% Body Rule and Entry Variants",
    titles=["The 50% Body Rule for Breakout Candles: ShinobiMaster Two-Candle Method, Lesson 2",
            "Breakout Close vs Wick-Tip Entry: Where to Enter a Range Breakout (NQ, MNQ, Gold)",
            "How to Measure a Breakout Candle Body (50% Rule) and Choose Your Entry"],
    thumb=("THE 50%", "BODY", "RULE"), thumb_tag="TWO-CANDLE 2",
    thumb_setup="body_close", panel_tag="TWO-CANDLE\nlesson 2",
    level="ShinobiMaster Two-Candle Method - lesson 2", seo_setup="breakout_retest",
    extra_tags=["50 percent body rule", "breakout candle body", "candle close breakout", "breakout entry",
                "wick tip entry", "buy stop entry", "NQ futures breakout", "two candle range", "ShinobiMaster method"],
    hashtags=["#breakouttrading", "#nqfutures", "#daytrading", "#priceaction"],
    summary=("Lesson 2 of the ShinobiMaster Two-Candle Method. Learn the 50% body rule: a breakout candle must "
             "close beyond the range with at least half of its real body outside, wicks excluded. See how to "
             "measure it for buys and sells with example numbers, then compare the ShinobiMaster entry at the "
             "breakout close with the wick-tip entry some other traders use. The method has not been "
             "independently backtested. Education only, not financial advice."),
    objectives=["The 50% body rule, and why wicks don't count",
                "How to measure the body above R or below S",
                "A weak breakout vs a valid one, for buys and sells",
                "The ShinobiMaster entry: at the breakout close",
                "The wick-tip entry other traders use, buy and sell",
                "Honest pros and cons, mistakes, and a quiz"],
    scenes=[
        dict(id="intro", chapter="Intro", kind="pattern", fixed=True, path=_FC_PATH, marks=_fc_marks(True),
             segs=_agg([
                 dict(upto=12, phase=1, label="AN EXAMPLE 15-MINUTE CHART",
                      say="Price closes above resistance. Is that a breakout? Not always. In this method, it "
                          "depends on how much of the candle's body made it past the line."),
                 dict(upto=15, phase=2, label="AN EXAMPLE 15-MINUTE CHART",
                      say="This candle closed above R, but only a small part of its body is above the line. Most "
                          "of it is still inside the range."),
                 dict(upto=24, phase=4, label="AN EXAMPLE 15-MINUTE CHART",
                      say="This one is different. Most of its body is above R. That's what the fifty percent body "
                          "rule is all about."),
                 dict(upto=24, phase=5, label="AN EXAMPLE 15-MINUTE CHART",
                      say="This is lesson two of the ShinobiMaster Two-Candle Method. Today: the body rule, and "
                          "where to enter, including an entry style other traders use."),
             ])),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan.", show=None),
            dict(say="First, the fifty percent body rule, and why the wicks are left out.",
                 show="The 50% body rule"),
            dict(say="Then how to measure it with simple maths, for buys and for sells.",
                 show="Measuring it, BUY and SELL"),
            dict(say="Next, the ShinobiMaster entry, at the breakout candle's close.",
                 show="Entry at the breakout close"),
            dict(say="Then a different entry some traders use, at the tip of the breakout candle's wick, for "
                     "buys and sells.", show="The wick-tip variant"),
            dict(say="And finally, honest pros and cons, common mistakes, and a quiz.",
                 show="Pros, cons, mistakes and a quiz"),
        ]),
        dict(id="recap", chapter="Lesson 1 recap", kind="cards", heading="Lesson 1 recap", segs=[
            dict(say="A quick recap of lesson one, so we start on the same page.", show=None),
            dict(say="We use the 15-minute chart on NQ, MNQ, GC and MGC futures.",
                 show="15-minute chart: NQ, MNQ, GC, MGC"),
            dict(say="Two back-to-back candles, one green and one red, in either order, make the range.",
                 show="One green + one red, either order"),
            dict(say="R is the highest wick of the two, and S is the lowest wick. Then the levels stay frozen.",
                 show="R = highest wick   S = lowest wick"),
            dict(say="And a wick poking through a level is not a breakout. Today we'll see exactly what is.",
                 show="A wick alone is not a breakout"),
        ]),
        dict(id="rule", chapter="The 50% body rule", kind="cards", fixed=True, heading="The 50% body rule",
             segs=[
                 dict(say="Here is the rule, word for word.", show=None),
                 dict(say="For a buy, a green candle must close above R, with at least fifty percent of its real "
                          "body above R.", show="BUY: green close above R, 50%+ of body above"),
                 dict(say="For a sell, a red candle must close below S, with at least fifty percent of its real "
                          "body below S.", show="SELL: red close below S, 50%+ of body below"),
                 dict(say="The real body is the box between the open and the close. The wicks are not part of "
                          "it, so a long wick can't help a weak candle pass.", show="Real body only. Wicks excluded."),
                 dict(say="At least fifty percent means exactly half counts too. Forty nine percent does not.",
                      show="Exactly 50% counts. 49% does not."),
                 dict(say="The idea is simple: a candle that closes mostly outside the range shows that one side "
                          "really pushed through, not just leaned on the line.", show="Mostly outside = a real push"),
             ]),
        dict(id="math", chapter="Measuring the body", kind="cards", fixed=True, heading="Measuring the body",
             segs=[
                 dict(say="Now the maths. It's just one division. These are example numbers.", show=None),
                 dict(say="For a buy: take the close, minus whichever is higher, the open or R. Then divide by the "
                          "whole body, the close minus the open.", show="BUY: (close - higher of open, R) / body"),
                 dict(say="Example: R is 25,014. The candle opens at 25,010 and closes at 25,024. The part above R "
                          "is 25,024 minus 25,014, which is 10 points.", show="25,024 - 25,014 = 10 points above R"),
                 dict(say="The whole body is 25,024 minus 25,010, which is 14 points. 10 divided by 14 is about 71 "
                          "percent. Valid.", show="10 / 14 = 71%  ->  valid"),
                 dict(say="For a sell, flip it: the lower of the open and S, minus the close, divided by the body. "
                          "With S at 25,006, an open of 25,010 and a close of 24,996, that's 10 out of 14 again, "
                          "71 percent.", show="SELL: (lower of open, S - close) / body"),
                 dict(say="And if the candle opens already beyond the level, the whole body is outside. That's one "
                          "hundred percent.", show="Opens beyond the level? 100% outside"),
             ]),
        dict(id="buy_50", chapter="BUY: weak vs valid", kind="pattern", fixed=True, path=_FC_PATH,
             marks=_fc_marks(True),
             panel=["The range", "Close above R", "Only 20%: no", "62.5% above R", "Valid breakout"],
             segs=_agg([
                 dict(upto=12, phase=1, step=0,
                      say="Let's see it on a chart. An illustrative example with example numbers. The range is "
                          "built, with R at 25,014."),
                 dict(upto=15, phase=2, step=1,
                      say="A green candle opens at 25,002 and closes at 25,017, above R. The bar beside it shows "
                          "the body: grey for the part inside the range, green for the part above R."),
                 dict(upto=15, phase=3, step=2,
                      say="Only 3 of its 15 points are above R. That's 20 percent. It closed above R, but it fails "
                          "the body rule. No breakout."),
                 dict(upto=21, phase=3, step=2,
                      say="And look what happens next. Price falls straight back into the range. The rule kept "
                          "you out of that one."),
                 dict(upto=24, phase=4, step=3,
                      say="Later, a green candle opens at 25,008 and closes at 25,024. 10 of its 16 points are "
                          "above R, which is 62.5 percent."),
                 dict(upto=30, phase=5, step=4,
                      say="More than half, so this is a valid breakout. From here, the trade plan begins."),
             ])),
        dict(id="sell_50", chapter="SELL: weak vs valid", kind="pattern", fixed=True, path=_FC_PATH, dir="bear",
             marks=_fc_marks(False),
             panel=["The range", "Close below S", "Only 20%: no", "62.5% below S", "Valid breakout"],
             segs=_agg([
                 dict(upto=12, phase=1, step=0,
                      say="Now the sell side. Here the range has S at 25,006, and we watch for red candles "
                          "closing below it."),
                 dict(upto=15, phase=2, step=1,
                      say="A red candle opens at 25,018 and closes at 25,003, below S."),
                 dict(upto=15, phase=3, step=2,
                      say="But only 3 of its 15 points are below S. 20 percent. It fails the body rule, so it's "
                          "not a sell breakout."),
                 dict(upto=24, phase=4, step=3,
                      say="Price drifts back inside. Then a red candle opens at 25,012 and closes at 24,996. 10 of "
                          "its 16 points are below S, 62.5 percent."),
                 dict(upto=30, phase=5, step=4,
                      say="That passes. Same rule, same maths, just upside down."),
             ])),
        dict(id="entries", chapter="Two entry styles", kind="compare", heading="Two entry styles",
             cols=["", "Breakout close", "Wick tip (variant)"],
             rows=[["Used by", "ShinobiMaster, Stop A trade", "Some other traders"],
                   ["BUY entry", "The breakout candle's close", "The breakout candle's high"],
                   ["SELL entry", "The breakout candle's close", "The breakout candle's low"],
                   ["How it fills", "At the close", "Stop order, if price gets there"],
                   ["Risk, same stop", "Smaller", "Larger"]],
             segs=[
                 dict(rows=0, say="Once the breakout is valid, where do you get in? Here are two styles side by "
                                  "side."),
                 dict(rows=1, say="The first is the ShinobiMaster entry for a Stop A trade, at the breakout close. "
                                  "The second is a variant some other traders use: the wick tip."),
                 dict(rows=2, say="For a buy, the close entry uses the price where the breakout candle closed. The "
                                  "wick-tip entry uses the candle's high, the top of its upper wick."),
                 dict(rows=3, say="For a sell, the close entry again uses the close. The wick-tip entry uses the "
                                  "candle's low, the bottom of its lower wick."),
                 dict(rows=4, say="The close entry is taken when the candle closes. The wick-tip entry is usually a "
                                  "stop order that fills only if price trades past the tip."),
                 dict(rows=5, say="With the same stop below the breakout candle, entering at the tip means more "
                                  "distance to the stop, so more risk per contract."),
             ]),
        dict(id="close_entry", chapter="Entry at the close", kind="pattern", fixed=True, path=_NQ_PATH,
             panel=["Valid breakout", "Entry 25,024", "Stop 25,007", "Target 25,041", "Stay in"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="zone", y0=_yq(25014), y1=_yq(25024), x0=_X(5) + 0.95, x1=_X(5) + 1.85, color="up",
                         phase=1),
                    dict(kind="text", x=_X(5) - 1.6, y=_yq(25021), text="71%", color="up", size=22, ha="right",
                         phase=1),
                    dict(kind="hline", y=_yq(25024), x0=_X(5) - 1, label="ENTRY 25,024", color="entry", phase=2),
                    dict(kind="hline", y=_yq(25007), x0=_X(5) - 1, label="STOP 25,007", color="stop", phase=3),
                    dict(kind="hline", y=_yq(25041), x0=_X(5) - 1, label="TARGET 25,041", color="target",
                         dashed=True, phase=4)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="Here's the ShinobiMaster entry, using our worked example. This is the breakout candle "
                          "from lesson one: open 25,010, close 25,024, 71 percent above R."),
                 dict(upto=18, phase=2, step=1,
                      say="In a Stop A trade, you buy at the breakout candle's close, 25,024. The body, not the "
                          "wick tip."),
                 dict(upto=18, phase=3, step=2,
                      say="The stop goes 4 ticks, one point, below the breakout candle's low of 25,008. That's "
                          "25,007, a risk of 17 points."),
                 dict(upto=18, phase=4, step=3,
                      say="The one-to-one target is 17 points above the entry: 25,041. On MNQ, 17 points is 34 "
                          "dollars of risk per contract. On NQ, it's 340 dollars."),
                 dict(upto=30, phase=4, step=4,
                      say="The next candle dips back toward R, but stays above the stop, and price later reaches "
                          "the target. A Stop A trade stays in whether or not a retest comes."),
             ])),
        dict(id="wick_buy", chapter="Wick-tip entry: BUY", kind="pattern", fixed=True, path=_NQX_PATH,
             panel=["Valid breakout", "Buy stop 25,026", "Same stop 25,007", "Risk 19 points", "Target 25,045"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="text", x=_X(5) - 1.6, y=_yq(25027), text="WICK TIP", color="accent", size=20,
                         ha="right", phase=2),
                    dict(kind="hline", y=_yq(25026), x0=_X(5) - 1, label="ENTRY 25,026", color="entry", phase=2),
                    dict(kind="hline", y=_yq(25007), x0=_X(5) - 1, label="STOP 25,007", color="stop", phase=3),
                    dict(kind="hline", y=_yq(25045), x0=_X(5) - 1, label="TARGET 25,045", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="Now the bullish wick-tip variant. This is not the ShinobiMaster rule. It's how some "
                          "other traders enter, and it's worth understanding fairly."),
                 dict(upto=18, phase=2, step=1,
                      say="Instead of buying at the close, they place a buy stop order at the tip of the breakout "
                          "candle's upper wick, here 25,026. They only get in if price keeps rising past it."),
                 dict(upto=21, phase=3, step=2,
                      say="On the next candle, price reaches 25,027, so the order fills at 25,026, before slippage. "
                          "Then that same candle dips to 25,013. The stop is the same, 25,007."),
                 dict(upto=21, phase=4, step=3,
                      say="That makes the risk 19 points instead of 17. On MNQ that's 38 dollars per contract, "
                          "instead of 34."),
                 dict(upto=33, phase=5, step=4,
                      say="A one-to-one target is now 19 points above, at 25,045, so price has to travel further. "
                          "Here it gets there. On other days, it might not."),
             ])),
        dict(id="wick_sell", chapter="Wick-tip entry: SELL", kind="pattern", fixed=True, path=_NQX_PATH,
             dir="bear",
             panel=["Valid breakout", "Sell stop 24,994", "Same stop 25,013", "Risk 19 points", "Target 24,975"],
             marks=[dict(kind="hline", y=_yqb(25006), x0=_X(2) - 1.2, label="S 25,006", phase=1),
                    dict(kind="text", x=_X(5) - 1.6, y=_yqb(24993), text="WICK TIP", color="accent", size=20,
                         ha="right", phase=2),
                    dict(kind="hline", y=_yqb(24996), x0=_X(5) - 1, label="CLOSE 24,996", color="muted", phase=2),
                    dict(kind="hline", y=_yqb(24994), x0=_X(5) - 1, label="ENTRY 24,994", color="entry", phase=2),
                    dict(kind="hline", y=_yqb(25013), x0=_X(5) - 1, label="STOP 25,013", color="stop", phase=3),
                    dict(kind="hline", y=_yqb(24975), x0=_X(5) - 1, label="TARGET 24,975", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="And the bearish wick-tip variant, using the sell example. The red breakout candle "
                          "opened at 25,010 and closed at 24,996, 71 percent below S."),
                 dict(upto=18, phase=2, step=1,
                      say="Wick-tip traders place a sell stop at the bottom of its lower wick, 24,994. The "
                          "ShinobiMaster entry would be the close, 24,996, shown in grey."),
                 dict(upto=21, phase=3, step=2,
                      say="The next candle trades down to 24,993, so the sell stop fills at 24,994. The stop is "
                          "4 ticks above the breakout candle's high, at 25,013."),
                 dict(upto=21, phase=4, step=3,
                      say="That's 19 points of risk, against 17 for the close entry. Two extra points per "
                          "contract, on every trade."),
                 dict(upto=33, phase=5, step=4,
                      say="The target is 19 points below, at 24,975, and here price reaches it. Same idea as the "
                          "buy, flipped."),
             ])),
        dict(id="pros_cons", chapter="Honest pros and cons", kind="cards", heading="Honest pros and cons", segs=[
            dict(say="So which entry is better? Honestly, nobody knows for this method, because neither one has "
                     "been independently tested. Here are the trade-offs.", show=None),
            dict(say="The close entry gives a better price and a smaller risk with the same stop. You know your "
                     "entry the moment the candle closes.", show="Close: better price, smaller risk"),
            dict(say="Its downside: you're in even if the very next candle turns against you.",
                 show="Close: in, even if price turns at once"),
            dict(say="The wick-tip entry only fills if price keeps moving your way, which some traders see as "
                     "extra proof of strength.", show="Wick tip: fills only if price keeps going"),
            dict(say="Its downside: a worse price, more risk, a target further away, and stop orders can slip in "
                     "a fast market. Some winners never fill at all.", show="Wick tip: worse price, can slip or miss"),
            dict(say="The ShinobiMaster rule is the close. If you want to try the variant, test both on the same "
                     "past charts and compare the results.", show="ShinobiMaster rule: enter at the close"),
        ]),
        dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
            dict(say="Here are the mistakes people make most with the body rule and the entry.", show=None),
            dict(say="One: measuring with the wicks. The rule uses the real body only.",
                 show="1. Measuring with the wicks"),
            dict(say="Two: entering before the candle closes. Until it closes, you don't know where the body "
                     "will end, so you can't know if it passes.", show="2. Entering before the candle closes"),
            dict(say="Three: rounding up. If only forty percent of the body is outside, it's not a breakout, "
                     "however strong it looks.", show="3. Rounding a weak candle up"),
            dict(say="Four: mixing entry styles from trade to trade. Pick one, and keep it the same, so your "
                     "results mean something.", show="4. Switching entry styles"),
            dict(say="And five: forgetting the colour. A buy breakout must be green, and a sell breakout must "
                     "be red.", show="5. Wrong colour for the breakout"),
        ]),
        dict(id="honest", chapter="Test it first", kind="cards", fixed=True, heading="Test it first", segs=[
            dict(say="The honest part, every lesson.", show=None),
            dict(say="This method has not been independently backtested. The body rule is a filter, not a "
                     "promise that the breakout will work.", show="Not independently backtested"),
            dict(say="With a one-to-one target, you need to win more than half your trades, after fees and "
                     "slippage, to come out ahead.", show="1:1 needs a win rate above 50% after costs"),
            dict(say="Practise measuring the body on twenty past breakouts, then try it in a demo account. This "
                     "is education, not financial advice.", show="Past charts, then demo. Not advice."),
        ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="R is 25,014. Open 25,010, close 25,020. Valid buy breakout?",
                      options=["Yes, 60% is above R", "No, only 40% is above R", "Only with a long wick"],
                      answer=0, tag="EXAMPLE NUMBERS"),
                 dict(text="Exactly half of the body is above R. Does it count?",
                      options=["Yes, at least 50% counts", "No, it must be over 50%", "Only on gold"],
                      answer=0, tag="50% RULE"),
                 dict(text="In a ShinobiMaster Stop A trade, where is the entry?",
                      options=["At the breakout close", "At the breakout wick tip", "At R"],
                      answer=0, tag="ENTRY"),
             ],
             segs=(_q(0, "Quiz time. Question one, with example numbers. R is 25,014. A green candle opens at "
                         "25,010 and closes at 25,020. Is it a valid buy breakout? A, yes, 60 percent is above R. "
                         "B, no, only 40 percent is above R. Or C, only with a long wick.",
                      "The answer is A.",
                      "The part above R is 25,020 minus 25,014, which is 6. The body is 10. 6 divided by 10 is 60 "
                      "percent, more than half.") +
                   _q(1, "Question two. Exactly half of the body is above R. Does it count? A, yes, at least fifty "
                         "percent counts. B, no, it must be over fifty percent. Or C, only on gold.",
                      "The answer is A.",
                      "The rule says at least fifty percent, so exactly half passes. It's the same for every market.") +
                   _q(2, "Question three. In a ShinobiMaster Stop A trade, where is the entry? A, at the breakout "
                         "candle's close. B, at the breakout candle's wick tip. Or C, at R.",
                      "The answer is A, the breakout close.",
                      "The wick tip is a variant other traders use. The ShinobiMaster Stop A trade enters at the "
                      "close of the breakout candle.")),
             ),
        dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
            dict(say="Let's recap lesson two.", show=None),
            dict(say="A buy breakout is a green candle closing above R, with at least half its real body above R.",
                 show="BUY: green, 50%+ of the body above R"),
            dict(say="A sell breakout is a red candle closing below S, with at least half its body below S.",
                 show="SELL: red, 50%+ of the body below S"),
            dict(say="Measure the body only, never the wicks, and only after the candle has closed.",
                 show="Body only, after the close"),
            dict(say="The ShinobiMaster Stop A entry is the breakout close. The wick tip is another trader's "
                     "variant, with more risk.", show="Entry: the close. Wick tip = a variant"),
            dict(say="And test it all on past charts and a demo first.", show="Test first. Not financial advice."),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson: retest variants and the next-candle trigger. What a retest is, and what "
                     "to do when it doesn't come.", show="Next: Retest Variants and the Next-Candle Trigger"),
            dict(say="It's in the ShinobiMaster Two-Candle Method playlist. For practice, measure the body of "
                     "twenty breakout candles on past charts.", show="Practice: measure 20 breakout bodies"),
            dict(say="Thanks for watching, and see you in lesson three.", show="See you in lesson three"),
        ]),
    ])


# B-54 charts (same pair as _NQ: R 25,014, S 24,998; same breakout O 25,010 H 25,026 L 25,008 C 25,024).
# _RI: the retest candle (O 25,024 H 25,025 L 25,009 C 25,012) closes back INSIDE the range. Any-close Stop B:
# entry 25,012, stop 25,008, risk 4, target 25,016 - next candle (H 25,015, L 25,004) hits that stop and Stop A (25,007).
_RI = _NQ[:6] + [(25024, 25025, 25009, 25012), (25012, 25015, 25004, 25007), (25007, 25010, 25000, 25002)]
_RI_PATH = _path(_RI, _NQ_B, _NQ_S)
# _NR: the next candle MISSES (O 25,024 H 25,033 L 25,019 C 25,031; low stays above R). Candle 8 comes back later
# (low 25,013). Stop A trade: entry 25,024, stop 25,007, target 25,041 (reached by the last candle, high 25,043).
# Later-retest variant: entry 25,019, stop 25,012, risk 7, target 25,026.
# Mirror (SELL): miss candle O 24,996 H 25,001 L 24,987 C 24,989; Stop A: entry 24,996, stop 25,013, target 24,979.
_NR = _NQ[:6] + [(25024, 25033, 25019, 25031), (25031, 25032, 25020, 25023), (25023, 25025, 25013, 25019),
                 (25019, 25032, 25018, 25030), (25030, 25038, 25028, 25036), (25036, 25043, 25034, 25041)]
_NR_PATH = _path(_NR, _NQ_B, _NQ_S)

_B54 = dict(
    code="B-54", track="B", topics=[423, 424, 425], playlist=TWO_CANDLE,
    title="Retest Variants and the Next-Candle Trigger",
    titles=["Breakout Retest Rules: The Next-Candle Retest in the ShinobiMaster Two-Candle Method (Lesson 3)",
            "What Counts as a Retest? Retest Variants Explained for Breakout Traders (NQ, MNQ, Gold)",
            "No Retest After the Breakout? What to Do Next, Step by Step"],
    thumb=("THE", "RETEST", "RULES"), thumb_tag="TWO-CANDLE 3",
    thumb_setup="breakout_retest", panel_tag="TWO-CANDLE\nlesson 3",
    level="ShinobiMaster Two-Candle Method - lesson 3", seo_setup="breakout_retest",
    extra_tags=["breakout retest", "retest entry", "what is a retest", "retest candle", "breakout and retest rules",
                "NQ futures retest", "two candle range", "ShinobiMaster method"],
    hashtags=["#breakoutandretest", "#nqfutures", "#daytrading", "#priceaction"],
    summary=("Lesson 3 of the ShinobiMaster Two-Candle Method. Learn what counts as a retest: the very next "
             "candle after the breakout comes back to the broken level with its wick, and its colour doesn't "
             "matter. See the Stop B entry at the retest close, the open question of where the retest must close, "
             "and what happens when no retest comes. Variants other traders use are explained fairly. Not "
             "independently backtested. Education only, not financial advice."),
    objectives=["What a retest is in this method, for buys and sells",
                "Why the retest candle's colour doesn't matter",
                "The Stop B entry at the retest close",
                "Where the retest must close: safer vs any close",
                "Variants: an extra confirmation, or a later retest",
                "No retest: Stop A stays in, Stop B has no trade"],
    scenes=[
        dict(id="intro", chapter="Intro", kind="pattern", fixed=True, path=_NQ_PATH,
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R", phase=1),
                    dict(kind="hline", y=_yq(24998), x0=_X(2) - 1.2, label="S", phase=1),
                    dict(kind="text", x=_X(5) - 1.6, y=_yq(25028), text="BREAKOUT", color="up", size=20,
                         ha="right", phase=2),
                    dict(kind="text", x=_X(6), y=_yq(25010), text="RETEST?", size=20, phase=3)],
             segs=_agg([
                 dict(upto=15, phase=1, label="AN EXAMPLE 15-MINUTE CHART",
                      say="The breakout has happened. Now comes the question that decides a lot of trades: what "
                          "does the very next candle do?"),
                 dict(upto=18, phase=2, label="AN EXAMPLE 15-MINUTE CHART",
                      say="Does it come back and touch the level it just broke? Or does it race away and never "
                          "look back?"),
                 dict(upto=21, phase=3, label="AN EXAMPLE 15-MINUTE CHART",
                      say="In this lesson you'll learn exactly what counts as a retest in the ShinobiMaster "
                          "method, what to do when it comes, and what to do when it doesn't."),
                 dict(upto=21, phase=3, label="AN EXAMPLE 15-MINUTE CHART",
                      say="We'll also look fairly at how other traders handle retests, so you can see the "
                          "difference clearly. This is lesson three of seven."),
             ])),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan.", show=None),
            dict(say="First, the exact definition of a retest, for buys and for sells.", show="What a retest is"),
            dict(say="Then why the colour of the retest candle doesn't matter.", show="Colour doesn't matter"),
            dict(say="Next, the Stop B entry, and an open question: where must the retest candle close?",
                 show="The Stop B entry, and the close question"),
            dict(say="Then two variants other traders use: an extra confirmation candle, and a later retest.",
                 show="Other traders' variants"),
            dict(say="And finally, what happens when there's no retest at all, plus a quiz.",
                 show="No retest, mistakes and a quiz"),
        ]),
        dict(id="recap", chapter="Recap: lessons 1 and 2", kind="cards", heading="Recap: lessons 1 and 2", segs=[
            dict(say="A quick recap first.", show=None),
            dict(say="Two back-to-back candles, one green and one red, in either order, make the range. R is the "
                     "highest wick, S the lowest wick.", show="Green + red pair. R and S from the wicks."),
            dict(say="A buy breakout is a green candle closing above R with at least half its body above R. A sell "
                     "breakout is the mirror, a red candle below S.", show="Breakout: 50%+ of the body outside"),
            dict(say="In a Stop A trade, you enter at the breakout close. Today is about the Stop B trade, which "
                     "waits for the retest.", show="Stop A: breakout close. Today: Stop B."),
        ]),
        dict(id="what", chapter="What is a retest?", kind="cards", fixed=True, heading="What is a retest?", segs=[
            dict(say="Here's the ShinobiMaster definition.", show=None),
            dict(say="A retest is the very next candle after the breakout candle, coming back to the broken level "
                     "with its wick.", show="The VERY NEXT candle after the breakout"),
            dict(say="For a buy, the retest candle's low must be at or below R. Touching R exactly counts.",
                 show="BUY: its low is at or below R"),
            dict(say="For a sell, the retest candle's high must be at or above S.",
                 show="SELL: its high is at or above S"),
            dict(say="The wick is enough. The body doesn't have to reach the level.",
                 show="The wick is enough"),
            dict(say="And the colour of the retest candle does not matter. It can be green or red.",
                 show="Its colour does NOT matter"),
            dict(say="Only the next candle counts. The second or third candle after the breakout is not a "
                     "retest in this method.", show="Only the next candle counts"),
        ]),
        dict(id="buy_retest", chapter="BUY: the retest", kind="pattern", fixed=True, path=_NQ_PATH,
             panel=["Breakout", "Next candle", "Low 25,013", "Entry 25,018", "Stop + target"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="text", x=_X(6), y=_yq(25010), text="LOW 25,013", size=19, phase=3),
                    dict(kind="hline", y=_yq(25018), x0=_X(6) - 1, label="ENTRY 25,018", color="entry", phase=4),
                    dict(kind="hline", y=_yq(25012), x0=_X(6) - 1, label="STOP 25,012", color="stop", phase=5),
                    dict(kind="hline", y=_yq(25024), x0=_X(6) - 1, label="TARGET 25,024", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="Here's the ShinobiMaster retest after the breakout, on our worked example. An "
                          "illustrative example with example numbers. The breakout candle closed at 25,024."),
                 dict(upto=21, phase=2, step=1,
                      say="Now the very next candle. It opens at 25,024, and falls back toward R."),
                 dict(upto=21, phase=3, step=2,
                      say="Its low is 25,013, one point below R. The wick reached the level, so it's a retest. "
                          "This candle is red, and that's fine."),
                 dict(upto=21, phase=4, step=3,
                      say="It closes at 25,018, back above R. In a Stop B trade, you buy at this close, 25,018."),
                 dict(upto=21, phase=5, step=4,
                      say="The stop goes 4 ticks below the retest low, at 25,012. That's 6 points of risk, so the "
                          "one-to-one target is 25,024."),
                 dict(upto=30, phase=5, step=4,
                      say="In this example price reaches the target on the next candle. Six points risked, six "
                          "points gained, before fees."),
             ])),
        dict(id="sell_retest", chapter="SELL: colour won't matter", kind="pattern", fixed=True, path=_GC_PATH,
             dir="bear",
             panel=["Breakout", "Next candle: green", "High 3,001.2", "Entry 2,999.0", "Stop + target"],
             marks=[dict(kind="hline", y=_ygb(3001.0), x0=_X(2) - 1.2, label="S 3,001.0", phase=1),
                    dict(kind="text", x=_X(6), y=_ygb(3002.7), text="HIGH 3,001.2", size=19, phase=3),
                    dict(kind="hline", y=_ygb(2999.0), x0=_X(6) - 1, label="ENTRY 2,999.0", color="entry",
                         phase=4),
                    dict(kind="hline", y=_ygb(3001.6), x0=_X(6) - 1, label="STOP 3,001.6", color="stop", phase=5),
                    dict(kind="hline", y=_ygb(2996.4), x0=_X(6) - 1, label="TARGET 2,996.4", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="Now a sell, on gold, with example prices. The red breakout candle closed at 2,997, below "
                          "S at 3,001."),
                 dict(upto=21, phase=2, step=1,
                      say="The next candle is green. Some traders would say a green candle can't be a sell retest. "
                          "In this method, it can."),
                 dict(upto=21, phase=3, step=2,
                      say="Its high is 3,001.2, just above S. The wick reached the level. That's all that matters, "
                          "not the colour."),
                 dict(upto=21, phase=4, step=3,
                      say="It closes at 2,999, back below S. A Stop B trader sells at that close."),
                 dict(upto=30, phase=5, step=4,
                      say="Stop 4 ticks above the retest high, at 3,001.6. The risk is 2.6, so the target is "
                          "2,996.4, and here price reaches it."),
             ])),
        dict(id="close_q", chapter="Where must it close?", kind="compare", fixed=True,
             heading="Where must the retest close?",
             cols=["", "Safer version", "Any-close version"],
             rows=[["BUY retest close", "Back above R", "Anywhere"],
                   ["SELL retest close", "Back below S", "Anywhere"],
                   ["Close back inside", "No Stop B trade", "Stop B trade taken"],
                   ["Fewer trades?", "Yes", "No"],
                   ["Official rule?", "Not decided", "Not decided"]],
             segs=[
                 dict(rows=0, say="Now an honest open question. For a Stop B trade, where must the retest candle "
                                  "close? The channel owner has not decided this rule, so here are both versions."),
                 dict(rows=1, say="The safer version: for a buy, the retest candle must close back above R. Some "
                                  "traders accept any close."),
                 dict(rows=2, say="For a sell, the safer version needs a close back below S. Again, some traders "
                                  "accept any close."),
                 dict(rows=3, say="So if the retest candle closes back inside the range, the safer version takes no "
                                  "Stop B trade. The any-close version still enters."),
                 dict(rows=4, say="The safer version gives fewer trades. It skips candles that show the level may "
                                  "not be holding."),
                 dict(rows=5, say="Neither version is the official rule. If you test this method, test both on the "
                                  "same past charts, and write down which one you use."),
             ]),
        dict(id="inside", chapter="A close back inside", kind="pattern", fixed=True, path=_RI_PATH,
             panel=["Breakout", "Retest low 25,009", "Closes 25,012", "Two versions", "What happened"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="text", x=_X(6), y=_yq(25005.5), text="INSIDE", color="stop", size=19,
                         phase=3),
                    dict(kind="hline", y=_yq(25012), x0=_X(6) - 1, label="ENTRY 25,012", color="entry",
                         phase=4),
                    dict(kind="hline", y=_yq(25008), x0=_X(6) - 1, label="STOP 25,008", color="stop",
                         phase=4)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="Here's what that looks like. An illustrative example. Same range, same breakout candle, "
                          "closing at 25,024."),
                 dict(upto=21, phase=2, step=1,
                      say="The next candle falls hard. Its low is 25,009, well below R, so the wick did reach the "
                          "level. It is a retest."),
                 dict(upto=21, phase=3, step=2,
                      say="But it closes at 25,012, back inside the range, below R. With the safer version, there "
                          "is no Stop B trade here."),
                 dict(upto=21, phase=4, step=3,
                      say="With the any-close version, a trader buys at 25,012, with a stop 4 ticks below the low, "
                          "at 25,008. Risk 4 points, target 25,016."),
                 dict(upto=24, phase=4, step=4,
                      say="In this example, the next candle drops to 25,004. The any-close trade is stopped out, "
                          "and so is a Stop A trade, at 25,007. One example proves nothing, but it shows why "
                          "some traders prefer the safer version."),
             ])),
        dict(id="confirm_var", chapter="Variant: extra candle", kind="pattern", fixed=True, path=_NQX_PATH,
             panel=["Retest", "Wait one more", "Confirmation", "Entry 25,028", "Risk 16 points"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="text", x=_X(6), y=_yq(25010), text="RETEST", size=19, phase=1),
                    dict(kind="text", x=_X(7), y=_yq(25033), text="CONFIRM", color="accent", size=19, phase=3),
                    dict(kind="hline", y=_yq(25018), x0=_X(6) - 1, label="B ENTRY 25,018", color="muted",
                         phase=2),
                    dict(kind="hline", y=_yq(25028), x0=_X(7) - 1, label="VARIANT 25,028", color="entry",
                         phase=4),
                    dict(kind="hline", y=_yq(25012), x0=_X(6) - 1, label="STOP 25,012", color="stop", phase=5)],
             segs=_agg([
                 dict(upto=21, phase=1, step=0,
                      say="Now the first variant: retest before confirmation. This is not the ShinobiMaster rule. "
                          "Some traders treat the retest as a warning, not yet a signal."),
                 dict(upto=21, phase=2, step=1,
                      say="Where a Stop B trader buys at the retest close, 25,018, these traders wait for one more "
                          "candle."),
                 dict(upto=24, phase=3, step=2,
                      say="They want a confirmation candle that closes in the breakout direction, away from the "
                          "level. Here, it closes at 25,028. That's the style taught in our breakout and retest "
                          "masterclass."),
                 dict(upto=24, phase=4, step=3,
                      say="They buy at 25,028. Others go the opposite way, and use a limit order right at R, so "
                          "they're filled the moment price touches it, before the candle even closes."),
                 dict(upto=33, phase=5, step=4,
                      say="With the stop at 25,012, the confirmation entry risks 16 points, against 6 for Stop B. "
                          "More proof, but a worse price. The ShinobiMaster rule is the retest candle's close."),
             ])),
        dict(id="no_retest", chapter="No retest: BUY", kind="pattern", fixed=True, path=_NR_PATH,
             panel=["Breakout", "Next low 25,019", "No retest", "Stop A: stay in", "Stop B: no trade"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="text", x=_X(6) + 0.9, y=_yq(25016), text="MISSED", color="stop", size=19, phase=2),
                    dict(kind="hline", y=_yq(25024), x0=_X(5) - 1, label="A: ENTRY 25,024", color="entry",
                         phase=3),
                    dict(kind="hline", y=_yq(25007), x0=_X(5) - 1, label="A: STOP 25,007", color="stop", phase=3),
                    dict(kind="hline", y=_yq(25041), x0=_X(5) - 1, label="A: TARGET 25,041", color="target",
                         dashed=True, phase=3),
                    dict(kind="text", x=_X(8), y=_yq(25009.5), text="TOO LATE", color="muted", size=19, phase=5)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="What if the retest never comes? Same breakout, closing at 25,024. An illustrative "
                          "example again."),
                 dict(upto=21, phase=2, step=1,
                      say="The next candle keeps rising. Its low is 25,019, five points above R. The wick never "
                          "reached the level. There is no retest."),
                 dict(upto=21, phase=3, step=2,
                      say="A Stop A trader is already in from the breakout close, 25,024, with the stop at 25,007. "
                          "Nothing changes. They simply stay in the trade."),
                 dict(upto=21, phase=4, step=3,
                      say="A Stop B trader has no trade. The rule needed the very next candle to retest, and it "
                          "didn't. No entry, no loss, no chasing."),
                 dict(upto=27, phase=5, step=4,
                      say="Two candles later, price does come back to R. For a Stop B trader, that's too late. "
                          "Only the very next candle counts."),
                 dict(upto=36, phase=5, step=4,
                      say="And the Stop A trade reaches its target at 25,041. On another day, it could have hit "
                          "the stop instead."),
             ])),
        dict(id="no_retest_sell", chapter="No retest: SELL", kind="pattern", fixed=True, path=_NR_PATH,
             dir="bear",
             panel=["Breakout", "Next high 25,001", "No retest", "Stop A: stay in", "Stop B: no trade"],
             marks=[dict(kind="hline", y=_yqb(25006), x0=_X(2) - 1.2, label="S 25,006", phase=1),
                    dict(kind="text", x=_X(6) + 0.9, y=_yqb(25004), text="MISSED", color="stop", size=19, phase=2),
                    dict(kind="hline", y=_yqb(24996), x0=_X(5) - 1, label="A: ENTRY 24,996", color="entry",
                         phase=3),
                    dict(kind="hline", y=_yqb(25013), x0=_X(5) - 1, label="A: STOP 25,013", color="stop", phase=3),
                    dict(kind="hline", y=_yqb(24979), x0=_X(5) - 1, label="A: TARGET 24,979", color="target",
                         dashed=True, phase=3)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="The same thing for a sell. The red breakout candle closed at 24,996, below S at 25,006."),
                 dict(upto=21, phase=2, step=1,
                      say="The next candle keeps falling. Its high is 25,001, five points below S. No retest."),
                 dict(upto=21, phase=3, step=2,
                      say="The Stop A trader stays in, short from 24,996, stop 25,013, target 24,979."),
                 dict(upto=36, phase=4, step=3,
                      say="The Stop B trader has no trade, even when price comes back to S two candles later."),
             ])),
        dict(id="later_var", chapter="Variant: later retest", kind="cards", fixed=True,
             heading="Variant: a later retest", segs=[
                 dict(say="That brings us to the second variant: the next-candle trigger when the retest misses.",
                      show=None),
                 dict(say="Some traders don't give up when the next candle misses. They keep waiting for any "
                          "later candle to come back to the level, and enter then.",
                      show="Some traders wait for ANY later retest"),
                 dict(say="In the buy example, they would buy at that later candle's close, 25,019, with a stop "
                          "at 25,012, risking 7 points.", show="Example: buy 25,019, stop 25,012"),
                 dict(say="Others enter on a later candle that breaks the high of the candle that missed. There are "
                          "many versions.", show="Others use a later candle's break"),
                 dict(say="The upside: more trades. The downside: the longer you wait, the more the market can "
                          "change, and the less the original breakout means.", show="More trades, but a staler signal"),
                 dict(say="The ShinobiMaster rule is simple. No retest on the next candle: a Stop A trade stays "
                          "in, and a Stop B trade doesn't happen.", show="ShinobiMaster: next candle only"),
             ]),
        dict(id="decide", chapter="The decision path", kind="flow", heading="The decision path",
             nodes=[("Breakout", "50%+ body outside"), ("A or B?", "Pick before the trade"),
                    ("Next candle", "Wick back to level?"), ("Yes", "B: enter at close"),
                    ("No", "A stays, B none")],
             segs=[
                 dict(upto=0, say="Let's put it all in one path. It starts with a valid breakout candle."),
                 dict(upto=1, say="Before anything else, you've already picked your trade type, A or B. You never "
                                  "switch after that."),
                 dict(upto=2, say="Then you watch the very next candle. Does its wick come back to the broken level?"),
                 dict(upto=3, say="If yes, a Stop B trader enters at that candle's close. With the safer version, "
                                  "only if it closes back on the breakout side."),
                 dict(upto=4, say="If no, a Stop A trade just carries on, and a Stop B trader has no trade. Then you "
                                  "wait for the next two-candle range."),
             ]),
        dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
            dict(say="Here are the retest mistakes that cost people the most.", show=None),
            dict(say="One: waiting two or three candles for a retest. In this method, only the very next candle "
                     "counts.", show="1. Counting a late retest"),
            dict(say="Two: insisting on a certain colour. A red or a green retest candle both count.",
                 show="2. Requiring a certain colour"),
            dict(say="Three: entering before the retest candle closes. The Stop B entry is at its close.",
                 show="3. Entering before the close"),
            dict(say="Four: not deciding where the retest must close. Pick the safer version or any close, and "
                     "stick to it.", show="4. No fixed close rule"),
            dict(say="And five: switching from Stop A to Stop B, or back, after you're in. Pick one before the "
                     "trade.", show="5. Switching A and B mid-trade"),
        ]),
        dict(id="honest", chapter="Test it first", kind="cards", fixed=True, heading="Test it first", segs=[
            dict(say="And the honest part.", show=None),
            dict(say="None of these retest rules has been independently backtested, the ShinobiMaster version or "
                     "the variants.", show="Not independently backtested"),
            dict(say="Every version aims for one-to-one, so you'd need a win rate above fifty percent after fees "
                     "to make money.", show="1:1 needs a win rate above 50% after costs"),
            dict(say="Mark twenty past breakouts, note whether the next candle retested, and compare. Then demo. "
                     "This is education, not financial advice.", show="Past charts, then demo. Not advice."),
        ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="R is 25,014. The next candle's low is 25,013 and it's red. Retest?",
                      options=["No, it must be green", "Yes, the wick reached R", "No, the body must reach R"],
                      answer=1, tag="EXAMPLE NUMBERS"),
                 dict(text="The next candle misses. You planned a Stop B trade. What now?",
                      options=["Wait for a later retest", "No trade", "Switch to a Stop A trade"],
                      answer=1, tag="NO RETEST"),
                 dict(text="\"The retest must close above R.\" Official rule?",
                      options=["Yes, always", "No, it's the safer version", "Only for sells"],
                      answer=1, tag="CLOSE RULE"),
             ],
             segs=(_q(0, "Quiz time. Question one, with example numbers. R is 25,014. The next candle after the "
                         "breakout has a low of 25,013, and it's red. Is it a retest? A, no, it must be green. B, "
                         "yes, the wick reached R. Or C, no, the body must reach R.",
                      "The answer is B.",
                      "A buy retest only needs the next candle's low at or below R. The wick is enough, and the "
                      "colour doesn't matter.") +
                   _q(1, "Question two. The next candle misses the level, and you planned a Stop B trade. What now? "
                         "A, wait for a later retest. B, no trade. Or C, switch to a Stop A trade.",
                      "The answer is B, no trade.",
                      "Waiting for a later retest is another trader's variant, and you never switch trade types. "
                      "No retest on the next candle means no Stop B trade.") +
                   _q(2, "Question three. The retest candle must close back above R. Is that the official rule? A, yes, "
                         "always. B, no, it's the safer version. Or C, only for sells.",
                      "The answer is B.",
                      "That close rule has not been decided. Closing back on the breakout side is the safer "
                      "version, and some traders accept any close.")),
             ),
        dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
            dict(say="Let's recap lesson three.", show=None),
            dict(say="A retest is the very next candle coming back to the broken level with its wick. For a buy, "
                     "its low reaches R. For a sell, its high reaches S.", show="Retest: the next candle's wick"),
            dict(say="Its colour doesn't matter.", show="Any colour"),
            dict(say="A Stop B trade enters at the retest close. Closing back on the breakout side is the safer "
                     "version. Some accept any close.", show="Stop B: enter at the retest close"),
            dict(say="No retest: a Stop A trade stays in, and a Stop B trade doesn't happen.",
                 show="No retest: A stays in, B no trade"),
            dict(say="Waiting for confirmation or a later retest are other traders' variants. Test before you "
                     "trust any of them.", show="Variants exist. Test first."),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson: stop placement and the tick buffer. Stop A against Stop B, with real "
                     "dollar risk on MNQ and NQ.", show="Next: Stop Placement and the Tick Buffer"),
            dict(say="It's in the ShinobiMaster Two-Candle Method playlist. For practice, check twenty past "
                     "breakouts: did the next candle retest?", show="Practice: did the next candle retest?"),
            dict(say="Thanks for watching, and see you in lesson four.", show="See you in lesson four"),
        ]),
    ])


# B-55 charts.
# Zoomed sweep chart (base 25,000, scale 35): breakout O 25,010 H 25,026 L 25,008 C 25,024, retest O 25,024 H 25,027
# L 25,013 C 25,018, then a sweep candle O 25,018 H 25,021 L 25,012.5 C 25,020 (2 ticks under the retest low, 2 ticks
# above the 4-tick stop at 25,012), then up to 25,026 (Stop B target 25,024 reached).
_SW = [(25006, 25011, 25005, 25010), (25010, 25026, 25008, 25024), (25024, 25027, 25013, 25018),
       (25018, 25021, 25012.5, 25020), (25020, 25026, 25019, 25025), (25025, 25031, 25023, 25029)]
_SW_PATH = _path(_SW, 25000.0, 35.0)


def _ys(p):
    return round((p - 25000.0) / 35.0, 5)


# Honest loss: _NQ up to the retest, then O 25,018 H 25,020 L 25,009 C 25,012 (hits Stop B 25,012),
# then O 25,012 H 25,014 L 25,004 C 25,007 (hits Stop A 25,007), then O 25,007 H 25,009 L 25,001 C 25,003.
_LS = _NQ[:7] + [(25018, 25020, 25009, 25012), (25012, 25014, 25004, 25007), (25007, 25009, 25001, 25003)]
_LS_PATH = _path(_LS, _NQ_B, _NQ_S)

_B55 = dict(
    code="B-55", track="B", topics=[426, 427, 428], playlist=TWO_CANDLE,
    title="Stop Placement and the Tick Buffer",
    titles=["Stop Loss Placement for Breakout Trades: Stop A vs Stop B and the Tick Buffer (Lesson 4)",
            "Where to Put Your Stop: Breakout Candle vs Retest Wick, With NQ, MNQ and Gold Examples",
            "Why a 3-5 Tick Stop Buffer? Wick Sweeps Explained for Futures Traders"],
    thumb=("STOP A", "VS", "STOP B"), thumb_tag="TWO-CANDLE 4",
    thumb_setup="sweep", panel_tag="TWO-CANDLE\nlesson 4",
    level="ShinobiMaster Two-Candle Method - lesson 4", seo_setup="breakout_retest",
    extra_tags=["stop loss placement", "where to put stop loss", "tick buffer", "stop hunt wick", "wick sweep",
                "MNQ risk per trade", "gold futures stop loss", "two candle range", "ShinobiMaster method"],
    hashtags=["#stoploss", "#nqfutures", "#riskmanagement", "#daytrading"],
    summary=("Lesson 4 of the ShinobiMaster Two-Candle Method. Compare the Stop A trade, with the stop beyond "
             "the breakout candle's wick, and the Stop B trade, with the stop beyond the retest candle's wick. "
             "Worked example numbers show 17 versus 6 points of risk, or $34 versus $12 on MNQ, plus a gold "
             "example. Learn why the stop sits 3 to 5 ticks beyond the wick, why you pick A or B before the "
             "trade and never switch, and see an honest loss. Not independently backtested. Education only."),
    objectives=["Ticks, and what a 3-5 tick buffer costs",
                "The Stop A trade: stop beyond the breakout wick",
                "The Stop B trade: stop beyond the retest wick",
                "Stop A vs Stop B in points and dollars, BUY and SELL",
                "Why the buffer: wick sweeps",
                "Pick one, never switch, an honest loss, and a quiz"],
    scenes=[
        dict(id="intro", chapter="Intro", kind="pattern", fixed=True, path=_NQ_PATH,
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R", phase=1),
                    dict(kind="hline", y=_yq(25012), x0=_X(6) - 1, label="STOP B", color="stop", phase=2),
                    dict(kind="hline", y=_yq(25007), x0=_X(5) - 1, label="STOP A", color="stop", dashed=True,
                         phase=3)],
             segs=_agg([
                 dict(upto=21, phase=1, label="AN EXAMPLE 15-MINUTE CHART",
                      say="Same setup, same breakout, same direction. But one trader risks 34 dollars, and "
                          "another risks 12. The only difference is where the stop goes."),
                 dict(upto=21, phase=2, label="AN EXAMPLE 15-MINUTE CHART",
                      say="One stop sits just below the retest candle's wick."),
                 dict(upto=21, phase=3, label="AN EXAMPLE 15-MINUTE CHART",
                      say="The other sits just below the breakout candle's wick, further away."),
                 dict(upto=21, phase=3, label="AN EXAMPLE 15-MINUTE CHART",
                      say="This is lesson four of the ShinobiMaster Two-Candle Method: stop placement, and the "
                          "small buffer of ticks that sits beyond every stop."),
             ])),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan.", show=None),
            dict(say="First, ticks, and what a buffer of 3 to 5 ticks means in points and dollars.",
                 show="Ticks and the 3-5 tick buffer"),
            dict(say="Then the two stops: beyond the breakout candle, and beyond the retest candle.",
                 show="Stop A and Stop B"),
            dict(say="Next, both trades side by side, in points and dollars, for buys and sells.",
                 show="Side by side, BUY and SELL"),
            dict(say="Then why the buffer exists: wick sweeps.", show="Why the buffer: wick sweeps"),
            dict(say="And finally, why you never switch, an honest losing trade, and a quiz.",
                 show="Never switch, a loss, and a quiz"),
        ]),
        dict(id="recap", chapter="Recap: lessons 1 to 3", kind="cards", heading="Recap: lessons 1 to 3", segs=[
            dict(say="A quick recap.", show=None),
            dict(say="The range is a green and a red candle, back to back, in either order. R is the highest wick, "
                     "S the lowest.", show="Green + red pair. R and S from the wicks."),
            dict(say="The breakout candle closes beyond the level with at least half its body outside.",
                 show="Breakout: 50%+ of the body outside"),
            dict(say="A Stop A trade enters at the breakout close. A Stop B trade enters at the close of the "
                     "retest candle, the very next candle, if it comes back to the level.",
                 show="A: breakout close   B: retest close"),
        ]),
        dict(id="ticks", chapter="Ticks and the buffer", kind="cards", fixed=True, heading="Ticks and the buffer",
             segs=[
                 dict(say="A tick is the smallest step a futures price can move. The buffer is measured in ticks.",
                      show=None),
                 dict(say="The rule: the stop goes 3 to 5 ticks beyond the wick. Below it for a buy, above it for "
                          "a sell.", show="Stop: 3-5 ticks beyond the wick"),
                 dict(say="On NQ and MNQ, one tick is 0.25 points. So 3 to 5 ticks is 0.75 to 1.25 points. Four "
                          "ticks is exactly one point.", show="NQ / MNQ: 3-5 ticks = 0.75 to 1.25 points"),
                 dict(say="In dollars per contract, that buffer is 1.50 to 2.50 dollars on MNQ, and 15 to 25 "
                          "dollars on NQ.", show="MNQ $1.50-$2.50   NQ $15-$25"),
                 dict(say="On gold, GC and MGC, one tick is 10 cents. So 3 to 5 ticks is 30 to 50 cents per ounce.",
                      show="GC / MGC: 3-5 ticks = $0.30 to $0.50"),
                 dict(say="That's 3 to 5 dollars per contract on MGC, and 30 to 50 dollars on GC. Our examples use "
                          "4 ticks. Check CME for current contract specs.", show="MGC $3-$5   GC $30-$50"),
             ]),
        dict(id="stop_a", chapter="Stop A trade: BUY", kind="pattern", fixed=True, path=_NQ_PATH,
             panel=["Breakout low", "Minus 4 ticks", "Entry 25,024", "Risk 17 points", "MNQ $34, NQ $340"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="text", x=_X(5) + 0.3, y=_yq(25004.5), text="LOW 25,008", size=19, phase=1),
                    dict(kind="hline", y=_yq(25007), x0=_X(5) - 1, label="STOP A 25,007", color="stop", phase=2),
                    dict(kind="hline", y=_yq(25024), x0=_X(5) - 1, label="ENTRY 25,024", color="entry", phase=3),
                    dict(kind="hline", y=_yq(25041), x0=_X(5) - 1, label="TARGET 25,041", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="First, the stop beyond the breakout candle's extreme. Our worked example, with example "
                          "numbers. For a buy, the extreme that matters is the breakout candle's low: 25,008."),
                 dict(upto=18, phase=2, step=1,
                      say="The stop goes 4 ticks, one point, below it: 25,007."),
                 dict(upto=18, phase=3, step=2,
                      say="The Stop A entry is the breakout close, 25,024."),
                 dict(upto=18, phase=4, step=3,
                      say="From 25,024 down to 25,007 is 17 points. That's 68 ticks of risk."),
                 dict(upto=18, phase=5, step=4,
                      say="On MNQ, 17 points times 2 dollars is 34 dollars per contract. On NQ, times 20, it's 340 "
                          "dollars. The one-to-one target is 25,041."),
                 dict(upto=30, phase=5, step=4,
                      say="The logic: if price falls all the way back below the breakout candle, the breakout has "
                          "clearly failed."),
             ])),
        dict(id="stop_b", chapter="Stop B trade: BUY", kind="pattern", fixed=True, path=_NQ_PATH,
             panel=["Retest low", "Minus 4 ticks", "Entry 25,018", "Risk 6 points", "MNQ $12, NQ $120"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="text", x=_X(6), y=_yq(25009.5), text="LOW 25,013", size=19, phase=1),
                    dict(kind="hline", y=_yq(25012), x0=_X(6) - 1, label="STOP B 25,012", color="stop", phase=2),
                    dict(kind="hline", y=_yq(25018), x0=_X(6) - 1, label="ENTRY 25,018", color="entry", phase=3),
                    dict(kind="hline", y=_yq(25024), x0=_X(6) - 1, label="TARGET 25,024", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=21, phase=1, step=0,
                      say="Now the stop beyond the retest wick. The retest candle's low is 25,013."),
                 dict(upto=21, phase=2, step=1,
                      say="The stop goes 4 ticks below it: 25,012."),
                 dict(upto=21, phase=3, step=2,
                      say="The Stop B entry is the retest close, 25,018."),
                 dict(upto=21, phase=4, step=3,
                      say="From 25,018 down to 25,012 is 6 points, which is 24 ticks."),
                 dict(upto=21, phase=5, step=4,
                      say="On MNQ that's 12 dollars per contract. On NQ, 120 dollars. The one-to-one target is "
                          "6 points up, at 25,024."),
                 dict(upto=30, phase=5, step=4,
                      say="The logic here: the retest showed buyers defending R. If price breaks below that "
                          "retest wick, the defence has failed."),
             ])),
        dict(id="a_vs_b", chapter="Stop A vs Stop B", kind="compare", fixed=True, heading="Stop A vs Stop B",
             cols=["", "Stop A trade", "Stop B trade"],
             rows=[["Entry", "25,024 (breakout close)", "25,018 (retest close)"],
                   ["Stop", "25,007 (4 ticks under low)", "25,012 (4 ticks under low)"],
                   ["Risk", "17 points = 68 ticks", "6 points = 24 ticks"],
                   ["Risk per MNQ", "$34", "$12"],
                   ["Risk per NQ", "$340", "$120"],
                   ["Target 1:1", "25,041", "25,024"]],
             segs=[
                 dict(rows=0, say="Here are the two trades side by side, with the same example numbers."),
                 dict(rows=1, say="Stop A enters at the breakout close, 25,024. Stop B waits and enters at the "
                                  "retest close, 25,018."),
                 dict(rows=2, say="Stop A sits 4 ticks below the breakout low, at 25,007. Stop B sits 4 ticks "
                                  "below the retest low, at 25,012."),
                 dict(rows=3, say="So Stop A risks 17 points, and Stop B risks 6."),
                 dict(rows=4, say="On one MNQ contract, that's 34 dollars against 12."),
                 dict(rows=5, say="On one NQ contract, 340 dollars against 120."),
                 dict(rows=6, say="And because both use one-to-one, the targets differ too: 25,041 for Stop A, and "
                                  "25,024 for Stop B. All before fees."),
             ]),
        dict(id="gold_sell", chapter="Gold SELL: both stops", kind="pattern", fixed=True, path=_GC_PATH,
             dir="bear",
             panel=["S 3,001.0", "Stop A 3,004.9", "Stop B 3,001.6", "A: 79 ticks", "B: 26 ticks"],
             marks=[dict(kind="hline", y=_ygb(3001.0), x0=_X(2) - 1.2, label="S 3,001.0", phase=1),
                    dict(kind="hline", y=_ygb(2997.0), x0=_X(5) - 1, label="A ENTRY 2,997.0", color="entry",
                         phase=2),
                    dict(kind="hline", y=_ygb(3004.9), x0=_X(5) - 1, label="STOP A 3,004.9", color="stop",
                         phase=2),
                    dict(kind="hline", y=_ygb(2999.0), x0=_X(6) - 1, label="B ENTRY 2,999.0", color="entry",
                         dashed=True, phase=3),
                    dict(kind="hline", y=_ygb(3001.6), x0=_X(6) - 1, label="STOP B 3,001.6", color="stop",
                         dashed=True, phase=3)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="Now a sell, on gold, with example prices. The red breakout candle closed at 2,997, below "
                          "S at 3,001. For a sell, stops go above the wicks."),
                 dict(upto=18, phase=2, step=1,
                      say="Stop A: the breakout candle's high is 3,004.5. Plus 4 ticks, 40 cents, puts the stop at "
                          "3,004.9. Entry at the close, 2,997."),
                 dict(upto=21, phase=3, step=2,
                      say="Stop B: the retest candle's high is 3,001.2. Plus 4 ticks puts the stop at 3,001.6. "
                          "Entry at the retest close, 2,999."),
                 dict(upto=21, phase=4, step=3,
                      say="Stop A risks 7.9 dollars per ounce, which is 79 ticks. That's 79 dollars on MGC, and "
                          "790 dollars on GC."),
                 dict(upto=30, phase=5, step=4,
                      say="Stop B risks 2.6 dollars per ounce, or 26 ticks. That's 26 dollars on MGC, and 260 "
                          "dollars on GC. Same idea as the buy, flipped."),
             ])),
        dict(id="tradeoffs", chapter="The trade-offs", kind="cards", fixed=True, heading="The trade-offs",
             segs=[
            dict(say="So is the smaller stop better? Not automatically. Each one gives something up.", show=None),
            dict(say="Stop A gives you a trade on every valid breakout, retest or not, and more room for price to "
                     "wiggle.", show="A: a trade every time, more room"),
            dict(say="But the risk is bigger, so each loss costs more, and the target is further away.",
                 show="A: bigger risk, further target"),
            dict(say="Stop B risks much less, and its target is closer.", show="B: smaller risk, closer target"),
            dict(say="But you only get a trade when the retest comes, and a stop close to the level can be hit by "
                     "ordinary noise.", show="B: fewer trades, easier to tag"),
            dict(say="Some traders keep the dollar risk the same instead. With an example limit of 50 dollars a "
                     "trade, Stop A allows one MNQ contract, 34 dollars. Stop B allows four, 48 dollars. Even one "
                     "NQ would be too big for that limit. Size comes from the stop.",
                 show="$50 limit: A = 1 MNQ ($34)   B = 4 MNQ ($48)"),
            dict(say="Neither has been independently tested, so nobody can tell you which wins more often. That's "
                     "what your own testing is for.", show="Untested: test both yourself"),
        ]),
        dict(id="why_buffer", chapter="Why a buffer?", kind="cards", heading="Why a buffer?", segs=[
            dict(say="Why not put the stop right at the wick? Because of wick sweeps.", show=None),
            dict(say="Many traders put their stops at the same obvious place, right at a recent low or high.",
                 show="Stops gather at obvious wicks"),
            dict(say="Price often pokes just a few ticks past that wick, triggers those stops, and then turns "
                     "back. That quick poke is called a sweep.", show="A SWEEP: a quick poke past the wick"),
            dict(say="A small buffer gives your stop some room, so a tiny poke doesn't knock you out.",
                 show="The buffer gives a little room"),
            dict(say="But a bigger buffer also means a bigger risk. The method settles on 3 to 5 ticks as the "
                     "middle ground.", show="Too big = more risk. Rule: 3-5 ticks"),
            dict(say="No buffer can stop every sweep. Sometimes price runs right through it. The buffer helps, "
                     "it doesn't protect you completely.", show="It helps. It can't stop every sweep."),
        ]),
        dict(id="sweep", chapter="A wick sweep", kind="pattern", fixed=True, path=_SW_PATH,
             panel=["Retest low 25,013", "No-buffer stop", "4-tick stop", "Sweep to 25,012.5", "Target 25,024"],
             marks=[dict(kind="hline", y=_ys(25014), x0=-0.6, label="R 25,014", phase=1),
                    dict(kind="hline", y=_ys(25013), x0=_X(2) - 1, label="NO BUFFER 25,013", color="muted",
                         dashed=True, phase=2),
                    dict(kind="hline", y=_ys(25012), x0=_X(2) - 1, label="STOP B 25,012", color="stop", phase=3),
                    dict(kind="hline", y=_ys(25018), x0=_X(2) - 1, label="ENTRY 25,018", color="entry", phase=3),
                    dict(kind="text", x=_X(3) + 1.4, y=_ys(25010.6), text="SWEEP", color="accent", size=19,
                         phase=4),
                    dict(kind="hline", y=_ys(25024), x0=_X(2) - 1, label="TARGET 25,024", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=9, phase=1, step=0,
                      say="Here's a sweep, zoomed in. An illustrative example. The retest candle's low is 25,013, "
                          "just under R."),
                 dict(upto=9, phase=2, step=1,
                      say="Imagine a stop placed exactly at that low, 25,013, with no buffer."),
                 dict(upto=9, phase=3, step=2,
                      say="The Stop B rule puts it 4 ticks lower instead, at 25,012. Entry at the retest close, "
                          "25,018."),
                 dict(upto=12, phase=4, step=3,
                      say="The next candle dips to 25,012.5. That's 2 ticks below the retest low, so the no-buffer "
                          "stop is hit. But it's 2 ticks above the 4-tick stop, so that one survives."),
                 dict(upto=18, phase=5, step=4,
                      say="Then price turns up and reaches the target at 25,024. Two ticks made the difference "
                          "here. On another day, the sweep could go further and hit both."),
             ])),
        dict(id="no_switch", chapter="Pick one. Never switch.", kind="cards", fixed=True,
             heading="Pick one. Never switch.", segs=[
                 dict(say="Now the rule that holds it all together.", show=None),
                 dict(say="You pick Stop A or Stop B before the trade. Not after you see what the next candle "
                          "does.", show="Choose A or B BEFORE the trade"),
                 dict(say="Once you're in, you never switch, and you never move the stop.",
                      show="Never switch. Never move the stop."),
                 dict(say="Here's why. Say you're in a Stop B trade at 25,018, and you get nervous and move the "
                          "stop out to Stop A's 25,007. Your planned 6 point loss just became 11 points.",
                      show="Widen B to A: 6 points becomes 11"),
                 dict(say="Or you're in a Stop A trade, a retest comes, and you tighten to Stop B. Now a normal "
                          "sweep can stop you out of a trade your plan was happy to hold.",
                      show="Tighten A to B: swept out early"),
                 dict(say="Switching turns a tested plan into a guess. Your test results only mean something if "
                          "you trade the same way every time.", show="Same rules every time"),
             ]),
        dict(id="loss", chapter="An honest loss", kind="pattern", fixed=True, path=_LS_PATH,
             panel=["Stop B trade", "Entry 25,018", "Falls to 25,009", "B: minus 6 points", "A hit too"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="hline", y=_yq(25018), x0=_X(6) - 1, label="ENTRY 25,018", color="entry", phase=1),
                    dict(kind="hline", y=_yq(25012), x0=_X(6) - 1, label="STOP B 25,012", color="stop", phase=1),
                    dict(kind="hline", y=_yq(25007), x0=_X(5) - 1, label="STOP A 25,007", color="stop",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=21, phase=1, step=0,
                      say="Now an honest loss, because stops exist for a reason. The same Stop B trade: buy at "
                          "25,018, stop at 25,012."),
                 dict(upto=21, phase=2, step=1,
                      say="Everything followed the rules. A valid range, a 71 percent breakout, and a retest that "
                          "closed back above R."),
                 dict(upto=24, phase=3, step=2,
                      say="But the next candle falls to 25,009, through the stop at 25,012."),
                 dict(upto=24, phase=4, step=3,
                      say="The trade loses 6 points. That's 12 dollars on MNQ, or 120 on NQ, plus fees. In a fast "
                          "market, a stop order can also fill a little worse than the stop price. That's called "
                          "slippage."),
                 dict(upto=30, phase=5, step=4,
                      say="Price keeps falling and hits Stop A at 25,007 too. A Stop A trader loses 17 points, 34 "
                          "dollars on MNQ. Small, planned losses like these are part of every method."),
             ])),
        dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
            dict(say="Here are the stop mistakes to avoid.", show=None),
            dict(say="One: no buffer, with the stop right on the wick, where sweeps hunt.",
                 show="1. No buffer at all"),
            dict(say="Two: a huge buffer, which quietly makes every loss bigger.", show="2. A huge buffer"),
            dict(say="Three: measuring from the body instead of the wick. The stop goes beyond the wick.",
                 show="3. Measuring from the body"),
            dict(say="Four: moving the stop, or switching between A and B, once you're in.",
                 show="4. Moving the stop or switching"),
            dict(say="And five: not converting points to dollars. Know your risk in dollars before you enter, and "
                     "size it so one loss stays small.", show="5. Not knowing the dollar risk"),
        ]),
        dict(id="honest", chapter="Test it first", kind="cards", fixed=True, heading="Test it first", segs=[
            dict(say="And the honest part.", show=None),
            dict(say="This method, with either stop, has not been independently backtested.",
                 show="Not independently backtested"),
            dict(say="Both trade types aim for one-to-one. You'd need a win rate above fifty percent, after fees "
                     "and slippage, to make money.", show="1:1 needs a win rate above 50% after costs"),
            dict(say="Test Stop A and Stop B separately on past charts, then in a demo. Education only, not "
                     "financial advice.", show="Past charts, then demo. Not advice."),
        ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="NQ buy. Breakout low 25,008, 4-tick buffer. Where is Stop A?",
                      options=["25,007", "25,004", "25,007.75"], answer=0, tag="EXAMPLE NUMBERS"),
                 dict(text="A Stop B trade risks 6 points on one MNQ contract. Dollar risk?",
                      options=["$6", "$12", "$120"], answer=1, tag="MNQ: $2 A POINT"),
                 dict(text="You're in a Stop A trade and a retest comes. Switch to Stop B?",
                      options=["Yes, tighter is better", "No, never switch", "Only if it's green"],
                      answer=1, tag="NEVER SWITCH"),
             ],
             segs=(_q(0, "Quiz time. Question one, with example numbers. On an NQ buy, the breakout candle's low is "
                         "25,008, and you use a 4-tick buffer. Where is Stop A? A, 25,007. B, 25,004. Or C, "
                         "25,007.75.",
                      "The answer is A, 25,007.",
                      "One NQ tick is 0.25 points, so 4 ticks is one full point. 25,008 minus 1 is 25,007.") +
                   _q(1, "Question two. A Stop B trade risks 6 points on one MNQ contract. What's the dollar risk? "
                         "A, 6 dollars. B, 12 dollars. Or C, 120 dollars.",
                      "The answer is B, 12 dollars.",
                      "MNQ is worth 2 dollars per point, so 6 points is 12 dollars, before fees. 120 dollars would "
                      "be one NQ contract.") +
                   _q(2, "Question three. You're in a Stop A trade, and a retest comes. Should you switch to Stop B? "
                         "A, yes, tighter is better. B, no, never switch. Or C, only if the retest is green.",
                      "The answer is B, never switch.",
                      "You pick A or B before the trade and keep it. Switching mid-trade changes the risk you "
                      "planned and makes your testing meaningless.")),
             ),
        dict(id="summary", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
            dict(say="Let's recap lesson four.", show=None),
            dict(say="Stop A goes 3 to 5 ticks beyond the breakout candle's wick. Stop B goes 3 to 5 ticks beyond "
                     "the retest candle's wick.", show="A: breakout wick   B: retest wick"),
            dict(say="In the worked example, that's 17 points against 6, or 34 dollars against 12 on MNQ.",
                 show="17 vs 6 points   MNQ $34 vs $12"),
            dict(say="The buffer gives room for small wick sweeps, without making the risk much bigger.",
                 show="3-5 ticks: room for sweeps"),
            dict(say="Pick A or B before the trade. Never switch, and never move the stop.",
                 show="Pick first. Never switch."),
            dict(say="And test both on past charts and a demo before risking real money.",
                 show="Test first. Not financial advice."),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson: the one-to-one target and failed setups. What one-to-one really demands "
                     "from your win rate, and what failure looks like.",
                 show="Next: The 1:1 Target and Failed Setups"),
            dict(say="It's in the ShinobiMaster Two-Candle Method playlist. For practice, work out Stop A and Stop B "
                     "in points and dollars on ten past setups.", show="Practice: A and B on 10 past setups"),
            dict(say="Thanks for watching, and see you in lesson five.", show="See you in lesson five"),
        ]),
    ])


LESSONS = {"b52_two_candle_range": _bold(_B52), "b53_fifty_pct_body_rule_entry": _bold(_B53),
           "b54_retest_variants_next_candle": _bold(_B54),
           "b55_stop_placement_tick_buffer": _bold(_B55)}
