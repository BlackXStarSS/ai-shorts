"""lessons_part_b5.py - B-52, B-53, B-54, B-55 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

# The ShinobiMaster Two-Candle Range Breakout (the channel owner's own method; rules UPDATED Dec 5, 2026:
# 25% body rule, strong vs weaker breakout, Stop A close / wick-tip entry, Stop B = break of the breakout wick tip).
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


# Worked example, NQ / MNQ (tick 0.25 point). Zone = candles 2-3 (or 2-4, any colours; candle 1 = small red
# counter-candle in the lead-in). R 25,014  S 24,998.
# Breakout O 25,010 H 25,026 L 25,008 C 25,024 (71% of the body above R, upper wick 2 < 7 = STRONG).
# Retest O 25,024 H 25,025 L 25,013 C 25,018 (high stays below the tip 25,026). Next O 25,018 H 25,029 L 25,016
# C 25,027 breaks the tip. Stop A trade: entry 25,024 (close), stop 25,007, risk 17, target 25,041.
# Stop B trade: entry 25,026 (breakout tip), stop 25,012, risk 14, target 25,040.
# Mirror (SELL, red then green): R 25,022  S 25,006, breakout O 25,010 H 25,012 L 24,994 C 24,996,
# retest O 24,996 H 25,007 L 24,995 C 25,002, next L 24,991 breaks 24,994. Stop A: entry 24,996, stop 25,013,
# target 24,979.  Stop B: entry 24,994, stop 25,008, risk 14, target 24,980.
_NQ = [(24988, 25003, 24986, 25002), (25002, 25003.5, 24999.5, 25000), (25000, 25012, 24998, 25010),
       (25010, 25014, 25000, 25002), (25002, 25011, 25001, 25010), (25010, 25026, 25008, 25024),
       (25024, 25025, 25013, 25018), (25018, 25029, 25016, 25027), (25027, 25036, 25025, 25034),
       (25034, 25043, 25031, 25041)]
_NQ_B, _NQ_S = 24975.0, 70.0
_NQ_PATH = _path(_NQ, _NQ_B, _NQ_S)


def _yq(p):                      # NQ BUY scenes
    return round((p - _NQ_B) / _NQ_S, 5)


def _yqb(p):                     # NQ SELL scenes (mirror prices)
    return round(1 - (p - _NQ_B) / _NQ_S, 5)


# Gold example, GC / MGC (tick $0.10). Zone = candles 2-3 (candle 1 = small red counter-candle). R 2,999.0  S 2,993.0.
# Breakout O 2,996.0 H 3,004.0 L 2,995.5 C 3,003.0 (57% above R, upper wick 1.0 < 3.5 = STRONG).
# Retest O 3,003.0 H 3,003.5 L 2,998.8 C 3,001.0 (red, high below the tip 3,004.0); next H 3,006.0 breaks the tip.
# Stop A: entry 3,003.0, stop 2,995.1, risk 7.9, target 3,010.9.  Stop B: entry 3,004.0, stop 2,998.4, risk 5.6,
# target 3,009.6.  Mirror (SELL, green then red): R 3,007.0  S 3,001.0, breakout O 3,004.0 H 3,004.5 L 2,996.0
# C 2,997.0 (57% below S), retest O 2,997.0 H 3,001.2 L 2,996.5 C 2,999.0 (green), next L 2,994.0 breaks 2,996.0.
# Stop A: entry 2,997.0, stop 3,004.9, target 2,989.1.  Stop B: entry 2,996.0, stop 3,001.6, risk 5.6, target 2,990.4.
_GC = [(2990.0, 2996.5, 2989.0, 2996.0), (2996.0, 2996.5, 2994.8, 2995.5), (2995.5, 2998.0, 2993.0, 2994.0),
       (2994.0, 2999.0, 2993.5, 2997.5), (2997.5, 2998.5, 2995.0, 2996.0), (2996.0, 3004.0, 2995.5, 3003.0),
       (3003.0, 3003.5, 2998.8, 3001.0), (3001.0, 3006.0, 3000.5, 3005.5), (3005.5, 3009.0, 3004.5, 3008.5),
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



# Wick-poke chart (B-52 "Not a breakout"): same zone as _NQ, candle 4 wicks to 25,019 but closes 25,008 (inside),
# candle 7 is the real breakout O 25,011 H 25,025 C 25,023 (9 of 12 points above R = 75%), candle 8 retests
# (low 25,013.5, high 25,024 below the tip 25,025), candle 9 breaks the tip.
_WK = [(24988, 24995, 24986, 24993), (24993, 25002, 24991, 25000), (25000, 25012, 24998, 25010),
       (25010, 25014, 25000, 25002), (25002, 25019, 25001, 25008), (25008, 25010, 25003, 25004),
       (25004, 25012, 25003.5, 25011), (25011, 25025, 25010, 25023), (25023, 25024, 25013.5, 25019),
       (25019, 25029, 25018, 25027)]
_WK_PATH = _path(_WK, _NQ_B, _NQ_S)

# Big candles (anatomy, 0..1): a 3-candle zone = tweezer top (green + red, matching highs) + a small inside green.
# R = the matching high 0.85, S = candle 0 low 0.18.
_ZONE3 = [dict(o=0.25, h=0.85, l=0.18, c=0.72, name="GREEN"),
          dict(o=0.72, h=0.85, l=0.30, c=0.36, name="RED"),
          dict(o=0.38, h=0.55, l=0.33, c=0.50, name="INSIDE")]

_B52 = dict(
    code="B-52", track="B", topics=[416, 417, 418], playlist=TWO_CANDLE,
    title="The Two-Candle Range",
    titles=["The Two-Candle Range: ShinobiMaster Breakout Method, Lesson 1 (NQ, MNQ and Gold)",
            "How to Draw a 2-3 Candle Range Zone for Breakout Trading on the 15-Minute Chart",
            "ShinobiMaster Two-Candle Range Breakout Explained: BUY and SELL Setups"],
    thumb=("THE TWO", "CANDLE", "RANGE"), thumb_tag="TWO-CANDLE 1",
    thumb_setup="breakout_retest", panel_tag="TWO-CANDLE\nlesson 1",
    level="ShinobiMaster Two-Candle Method - lesson 1", seo_setup="breakout_retest",
    extra_tags=["two candle range", "two candle breakout", "range breakout strategy", "15 minute chart strategy",
                "NQ futures strategy", "MNQ day trading", "gold futures day trading", "breakout and retest",
                "ShinobiMaster method"],
    hashtags=["#twocandlerange", "#nqfutures", "#daytrading", "#priceaction"],
    summary=("Lesson 1 of the ShinobiMaster Two-Candle Method, the channel owner's own breakout method for "
             "15-minute NQ, MNQ, GC and MGC charts. Learn how two or three side-by-side candles, in any colours, build a "
             "range zone: R is the highest wick and S is the lowest wick. See BUY and SELL "
             "examples with two- and three-candle zones, with example numbers. The method has not been independently "
             "backtested, so test it on past charts or a demo first. Education only, not financial advice."),
    objectives=["What the ShinobiMaster Two-Candle Method is, and the 7 lessons",
                "Which candles count: any colour, but not a doji",
                "How R and S come from the highest and lowest wick",
                "BUY setups with 2- and 3-candle zones",
                "SELL setups with 2- and 3-candle zones",
                "Why a wick alone is not a breakout, plus a quiz"],
    scenes=[
        dict(id="intro", chapter="Intro", kind="pattern", fixed=True, path=_NQ_PATH,
             marks=[dict(kind="text", x=_X(2), y=_yq(24994), text="1", size=26, phase=2),
                    dict(kind="text", x=_X(3), y=_yq(24996), text="2", size=26, phase=2),
                    dict(kind="text", x=_X(4), y=_yq(24997), text="3", size=26, phase=2),
                    dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R", phase=3),
                    dict(kind="hline", y=_yq(24998), x0=_X(2) - 1.2, label="S", phase=3),
                    dict(kind="text", x=_X(5) - 2.4, y=_yq(25022), text="BREAKOUT", color="up", size=22,
                         ha="right", phase=4)],
             segs=_agg([
                 dict(upto=6, phase=1, label="AN EXAMPLE 15-MINUTE CHART",
                      say="Two or three candles, side by side. That's all this method needs to draw its levels, "
                          "and their colours don't matter."),
                 dict(upto=15, phase=2, label="AN EXAMPLE 15-MINUTE CHART",
                      say="Welcome to the ShinobiMaster Two-Candle Range Breakout. This is the channel's own "
                          "signature method, built for the 15-minute chart on Nasdaq and gold futures."),
                 dict(upto=15, phase=3, label="AN EXAMPLE 15-MINUTE CHART",
                      say="The highest wick of the zone becomes resistance, and the lowest wick becomes support. "
                          "Then you wait for price to break out of that small box."),
                 dict(upto=18, phase=4, label="AN EXAMPLE 15-MINUTE CHART",
                      say="This is lesson one of seven. Today: how to build the range zone, and how buys and sells "
                          "look with two- and three-candle zones."),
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
            dict(say="Next, how to find resistance and support from the zone's wicks, and why those levels "
                     "never move.", show="R and S from the zone's wicks"),
            dict(say="Then four examples: buys and sells, with two- and three-candle zones.",
                 show="BUY and SELL, 2- and 3-candle zones"),
            dict(say="And finally, the most common mistake, a wick that pokes through a level, plus a "
                     "three-question quiz.", show="Wick-only breaks, and a quiz"),
        ]),
        dict(id="series", chapter="The 7-lesson series", kind="cards", fixed=True, heading="The 7-lesson series",
             segs=[
                 dict(say="This series teaches one method, step by step. Here are the seven lessons.", show=None),
                 dict(say="Lesson one, today: the range zone. Lesson two: the twenty five percent body rule, "
                          "and the two Stop A entries.", show="1. The range   2. The 25% rule and two entries"),
                 dict(say="Lesson three: the retest and the Stop B trigger. Lesson four: stop placement and the "
                          "tick buffer.", show="3. Retest + Stop B trigger   4. Stops"),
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
                      say="Under the updated rule, a range zone can use any colours. But a doji has zero body, "
                          "so it can't be part of the zone."),
                 dict(upto=3, tags=[],
                      say="So two greens side by side can make a zone, and so can two reds, or a mix. You just "
                          "need two or three candles with real bodies, back to back."),
             ]),
        dict(id="rs_candles", chapter="R and S", kind="anatomy", heading="R and S from the wicks",
             candles=_ZONE3, segs=[
                 dict(upto=3, tags=[],
                      say="Here's a zone of three candles: a green and a red with matching highs, called a "
                          "tweezer top, then a small candle inside them. Any colours work."),
                 dict(upto=3, tags=["0:high", "1:high", "2:high"],
                      say="Look at the three highs, the tips of the upper wicks. The first two reach the same "
                          "price. That shared high is the highest wick of the zone, so it becomes resistance, called R."),
                 dict(upto=3, tags=["0:low", "1:low", "2:low"],
                      say="Now the three lows. The first green candle's wick reaches lowest. The lowest wick of "
                          "the zone becomes support, called S."),
                 dict(upto=3, tags=["1:high", "0:low"],
                      say="Notice that R and S can come from different candles. You always use the wicks, not the "
                          "bodies. Highest wick on top, lowest wick at the bottom."),
             ]),
        dict(id="build", chapter="Building the range", kind="pattern", fixed=True, path=_NQ_PATH,
             panel=["The zone", "R = highest wick", "S = lowest wick", "Levels frozen", "Inside is fine"],
             marks=[dict(kind="text", x=_X(2), y=_yq(24994), text="1", size=24, phase=1),
                    dict(kind="text", x=_X(3), y=_yq(24996), text="2", size=24, phase=1,
                         until=5),
                    dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=2),
                    dict(kind="hline", y=_yq(24998), x0=_X(2) - 1.2, label="S 24,998", phase=3),
                    dict(kind="text", x=_X(4), y=_yq(25018), text="INSIDE", color="muted", size=20, phase=5)],
             segs=_agg([
                 dict(upto=12, phase=1, step=0,
                      say="Now on a chart. This is an illustrative example with example numbers, not a real "
                          "trade. On the 15-minute chart, two side-by-side candles form the zone. Here one is green and one is red."),
                 dict(upto=12, phase=2, step=1,
                      say="The first candle's high is 25,012. The second candle's high is 25,014. The higher one "
                          "wins, so R is 25,014."),
                 dict(upto=12, phase=3, step=2,
                      say="The first candle's low is 24,998. The second candle's low is 25,000. The lower one wins, "
                          "so S is 24,998."),
                 dict(upto=12, phase=4, step=3,
                      say="Once the zone candles have closed, the levels are frozen. You don't redraw them when new "
                          "candles arrive. That keeps the plan simple and honest."),
                 dict(upto=15, phase=5, step=4,
                      say="The next candle stays inside the range. That's fine. Later candles may stay inside as "
                          "long as they like. You just wait."),
                 dict(upto=15, phase=5, step=4,
                      say="And there's no fixed time of day. Any two or three side-by-side candles, in any colours, can make a range."),
             ])),
        dict(id="two_trades", chapter="Two trade types", kind="cards", fixed=True, heading="Two trade types",
             segs=[
                 dict(say="First, a quick preview of the trade itself. Lessons two to four explain each part.",
                      show=None),
                 dict(say="The breakout: for a buy, a green candle closes above R with at least a quarter of its "
                          "body above R. For a sell, a red candle closes below S with at least a quarter below S.",
                      show="Breakout: 25%+ of the body beyond the level"),
                 dict(say="Then you use one of two trade types. In a Stop A trade, a strong breakout is entered at "
                          "its close. A weaker one is entered only if price breaks the breakout candle's wick tip.",
                      show="Stop A: close (strong) or wick tip (weaker)"),
                 dict(say="In a Stop B trade, you wait for the next candle to retest the level with its wick. Then "
                          "you enter only when a later candle breaks the breakout candle's wick tip.",
                      show="Stop B: retest, then a break of the tip"),
                 dict(say="Both use a stop 3 to 5 ticks beyond a wick, and both aim for a one-to-one target from "
                          "the actual entry: the same distance as the risk.", show="Stop 3-5 ticks beyond   Target 1:1"),
                 dict(say="And you pick A or B before the trade, then never switch once you're in.",
                      show="Pick A or B first. Never switch."),
             ]),
        dict(id="buy_gr", chapter="BUY: 3-candle zone", kind="pattern", fixed=True, path=_NQ_PATH,
             panel=["3-candle zone", "R 25,014", "Breakout 71%", "Retest", "Stop B: tip break"],
             marks=[dict(kind="text", x=_X(2), y=_yq(24994), text="1", size=24, phase=1),
                    dict(kind="text", x=_X(3), y=_yq(24996), text="2", size=24, phase=1),
                    dict(kind="text", x=_X(4), y=_yq(24997), text="3", size=24, phase=1),
                    dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=2),
                    dict(kind="hline", y=_yq(24998), x0=_X(2) - 1.2, label="S 24,998", phase=2, until=5),
                    dict(kind="zone", y0=_yq(25014), y1=_yq(25024), x0=_X(5) + 0.95, x1=_X(5) + 1.85, color="up",
                         phase=3),
                    dict(kind="text", x=_X(5) - 1.6, y=_yq(25021), text="71%", color="up", size=22, ha="right",
                         phase=3),
                    dict(kind="text", x=_X(6), y=_yq(25010), text="RETEST", size=20, phase=4),
                    dict(kind="hline", y=_yq(25026), x0=_X(5) - 1, label="ENTRY 25,026 (TIP)", color="entry",
                         phase=5),
                    dict(kind="hline", y=_yq(25012), x0=_X(6) - 1, label="STOP 25,012", color="stop", phase=5),
                    dict(kind="hline", y=_yq(25040), x0=_X(5) - 1, label="TARGET 25,040", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=15, phase=1, step=0,
                      say="First example: a buy with a three-candle zone. A green and a red make a dark-cloud-style "
                          "pair, and a small green sits inside. Example numbers, Nasdaq futures, 15-minute chart."),
                 dict(upto=15, phase=2, step=1,
                      say="R is 25,014, the red candle's high, the highest wick of all three. For a buy, R is the "
                          "level that matters. S stays on the chart as the other edge of the range."),
                 dict(upto=18, phase=3, step=2,
                      say="Now a green candle opens at 25,010 and closes at 25,024. Its body is 14 points, and 10 "
                          "of them are above R. That's 71 percent, well over a quarter, so it's a valid breakout. "
                          "Its high, the wick tip, is 25,026."),
                 dict(upto=21, phase=4, step=3,
                      say="The very next candle dips back with its wick to 25,013, just below R, and closes at "
                          "25,018, back above R. That's a retest. It's a red candle, and that's fine."),
                 dict(upto=24, phase=5, step=4,
                      say="This trader chose a Stop B trade. A buy stop waits at the breakout candle's tip, "
                          "25,026. The next candle trades up to 25,029, so the order fills. Stop 4 ticks below the "
                          "retest low, 25,012. Target one-to-one, 25,040."),
                 dict(upto=30, phase=5, step=4,
                      say="Here, price reaches the target. Fourteen points of risk, fourteen points of reward. On "
                          "another day, it could hit the stop instead."),
             ])),
        dict(id="buy_rg", chapter="BUY: 2-candle zone", kind="pattern", fixed=True, path=_GC_PATH,
             panel=["2-candle zone", "R 2,999.0", "Breakout 57%", "Stop A trade", "Target 1:1"],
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
                      say="Second example: a buy on gold futures, with example prices. This time the zone is just "
                          "two candles: a red, then a green that engulfs its body, a bullish engulfing pair."),
                 dict(upto=12, phase=2, step=1,
                      say="The green candle's high, 2,999, is the highest wick, so that's R. The red candle's low, "
                          "2,993, is the lowest wick, so that's S."),
                 dict(upto=18, phase=3, step=2,
                      say="A green candle opens at 2,996 and closes at 3,003. Its body is 7 dollars, and 4 of "
                          "them are above R. That's 57 percent, and its upper wick is only 1 dollar. A strong "
                          "breakout."),
                 dict(upto=18, phase=4, step=3,
                      say="This trader chose a Stop A trade. A strong breakout is entered at its close, 3,003. The "
                          "breakout candle's low is 2,995.5, and the stop goes 4 ticks below it, at 2,995.1."),
                 dict(upto=18, phase=5, step=4,
                      say="The risk is 7.9 dollars per ounce, so the one-to-one target is 7.9 above the entry, at "
                          "3,010.9."),
                 dict(upto=30, phase=5, step=4,
                      say="The next candle pulls back to R, but the stop holds, and later price reaches the "
                          "target. A Stop A trader simply stays in, whatever the next candle does."),
             ])),
        dict(id="sell_rg", chapter="SELL: 3-candle zone", kind="pattern", fixed=True, path=_NQ_PATH,
             dir="bear",
             panel=["3-candle zone", "S 25,006", "Breakout 71%", "Stop A trade", "Target 1:1"],
             marks=[dict(kind="text", x=_X(2), y=_yqb(25024.5), text="1", size=24, phase=1),
                    dict(kind="text", x=_X(3), y=_yqb(25022.5), text="2", size=24, phase=1),
                    dict(kind="text", x=_X(4), y=_yqb(25021.5), text="3", size=24, phase=1),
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
                 dict(upto=15, phase=1, step=0,
                      say="Now selling. Third example, Nasdaq futures again with example numbers. This zone has "
                          "three candles: a red and a green like a piercing line, then a small red inside them."),
                 dict(upto=15, phase=2, step=1,
                      say="The first red candle's high, 25,022, is the highest wick, so that's R. The green candle's "
                          "low, 25,006, is the lowest wick, so that's S. For a sell, S is the level that matters."),
                 dict(upto=18, phase=3, step=2,
                      say="A red candle opens at 25,010 and closes at 24,996. Its body is 14 points, and 10 of "
                          "them are below S. That's 71 percent, with a lower wick of just 2 points: a strong sell "
                          "breakout."),
                 dict(upto=18, phase=4, step=3,
                      say="A Stop A trade on a strong breakout: sell at the breakout close, 24,996. The breakout candle's high is "
                          "25,012, so the stop goes 4 ticks above it, at 25,013. That's 17 points of risk."),
                 dict(upto=18, phase=5, step=4,
                      say="One-to-one means the target is 17 points below the entry, at 24,979."),
                 dict(upto=30, phase=5, step=4,
                      say="Price bounces back up to S on the next candle, then falls to the target. It's the buy "
                          "example, flipped upside down."),
             ])),
        dict(id="sell_gr", chapter="SELL: 2-candle zone", kind="pattern", fixed=True, path=_GC_PATH,
             dir="bear",
             panel=["2-candle zone", "S 3,001.0", "Breakout 57%", "Retest (green)", "Stop B: tip break"],
             marks=[dict(kind="text", x=_X(2), y=_ygb(3007.7), text="1", size=24, phase=1),
                    dict(kind="text", x=_X(3), y=_ygb(3007.2), text="2", size=24, phase=1),
                    dict(kind="hline", y=_ygb(3007.0), x0=_X(2) - 1.2, label="R 3,007.0", phase=2, until=5),
                    dict(kind="hline", y=_ygb(3001.0), x0=_X(2) - 1.2, label="S 3,001.0", phase=2),
                    dict(kind="zone", y0=_ygb(3001.0), y1=_ygb(2997.0), x0=_X(5) + 0.95, x1=_X(5) + 1.85,
                         color="down", phase=3),
                    dict(kind="text", x=_X(5) - 1.6, y=_ygb(2999.0), text="57%", color="down", size=22,
                         ha="right", phase=3),
                    dict(kind="text", x=_X(6), y=_ygb(3002.6), text="RETEST", size=20, phase=4),
                    dict(kind="hline", y=_ygb(2996.0), x0=_X(5) - 1, label="ENTRY 2,996.0 (TIP)", color="entry",
                         phase=5),
                    dict(kind="hline", y=_ygb(3001.6), x0=_X(6) - 1, label="STOP 3,001.6", color="stop", phase=5),
                    dict(kind="hline", y=_ygb(2990.4), x0=_X(5) - 1, label="TARGET 2,990.4", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=12, phase=1, step=0,
                      say="Last example: a sell on gold, with a two-candle zone: a green, then a red that engulfs it, a bearish engulfing pair."),
                 dict(upto=12, phase=2, step=1,
                      say="The green candle's high, 3,007, is R. The red candle's low, 3,001, is S."),
                 dict(upto=18, phase=3, step=2,
                      say="A red candle opens at 3,004 and closes at 2,997. Its body is 7 dollars, and 4 of them "
                          "are below S. 57 percent, so it counts. Its low, the wick tip, is 2,996."),
                 dict(upto=21, phase=4, step=3,
                      say="The next candle is green. Its wick climbs to 3,001.2, just above S, and it closes at "
                          "2,999, back below S. That's a retest, and the colour of the candle doesn't matter."),
                 dict(upto=24, phase=5, step=4,
                      say="A Stop B trade: a sell stop at the breakout tip, 2,996. The next candle falls to 2,994, "
                          "so it fills. Stop 4 ticks above the retest high, 3,001.6. Risk 5.6, so the target is "
                          "2,990.4."),
                 dict(upto=30, phase=5, step=4,
                      say="Price falls and reaches the target. Two directions, two zone sizes, same rules."),
             ])),
        dict(id="buy_vs_sell", chapter="BUY vs SELL", kind="compare", heading="BUY vs SELL",
             cols=["", "BUY", "SELL"],
             rows=[["The range", "2-3 candles, any colours", "2-3 candles, any colours"],
                   ["Breakout candle", "GREEN, closes above R", "RED, closes below S"],
                   ["Body rule", "25%+ of the body above R", "25%+ of the body below S"],
                   ["Retest", "Low reaches R or lower", "High reaches S or higher"],
                   ["Stop A", "Below the breakout low", "Above the breakout high"],
                   ["Stop B", "Below the retest low", "Above the retest high"]],
             segs=[
                 dict(rows=0, say="Let's put buying and selling side by side. They're mirror images."),
                 dict(rows=1, say="The range is built the same way for both: two or three side-by-side candles, in "
                                  "any colours."),
                 dict(rows=2, say="A buy needs a green breakout candle closing above R. A sell needs a red one "
                                  "closing below S."),
                 dict(rows=3, say="For a buy, at least a quarter of the body must be above R. For a sell, at "
                                  "least a quarter must be below S. Wicks are not counted."),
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
                 dict(text="Zone highs: 25,012, 25,014 and 25,011. Where is R?",
                      options=["25,012", "25,014", "25,013"], answer=1, tag="EXAMPLE NUMBERS"),
                 dict(text="A wick pokes above R, but the candle closes inside. Breakout?",
                      options=["Yes, the wick broke R", "No, a wick alone isn't one", "Only if it's green"],
                      answer=1, tag="WICK ONLY"),
                 dict(text="Can two red candles in a row make a range?",
                      options=["No, one must be green", "Yes, any colours work", "Only for SELL setups"],
                      answer=1, tag="ANY COLOURS"),
             ],
             segs=(_q(0, "Quiz time. Question one, with example numbers. A three-candle zone has highs of 25,012, "
                         "25,014 and 25,011. Where is R? A, 25,012. B, 25,014. Or C, 25,013.",
                      "The answer is B, 25,014.",
                      "R is the highest wick of the zone, with two candles or three. You never take an average, "
                      "and you never use the bodies.") +
                   _q(1, "Question two. A wick pokes above R, but the candle closes back inside the range. Is that "
                         "a breakout? A, yes, the wick broke R. B, no, a wick alone isn't a breakout. Or C, only "
                         "if the candle is green.",
                      "The answer is B.",
                      "A breakout needs a close beyond the level, with at least a quarter of the body beyond it. "
                      "A wick alone never counts.") +
                   _q(2, "Question three. Can two red candles in a row make a range? A, no, one must be green. "
                         "B, yes, any colours work. Or C, only for sell setups.",
                      "The answer is B, any colours work.",
                      "Under the updated rule, two or three side-by-side candles with real bodies make a range zone, "
                      "whatever their colours, for buys and for sells.")),
             ),
        dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
            dict(say="Let's recap lesson one.", show=None),
            dict(say="The method uses 15-minute candles on NQ, MNQ, GC and MGC.", show="15-minute chart, NQ MNQ GC MGC"),
            dict(say="A range zone is two or three side-by-side candles, in any colours. A doji doesn't "
                     "count.", show="2-3 candles, any colours"),
            dict(say="R is the highest wick of the zone, and S is the lowest wick. Once drawn, they're frozen.",
                 show="R = highest wick   S = lowest wick"),
            dict(say="A buy needs a green candle closing above R, a sell a red candle closing below S. A wick "
                     "alone is never a breakout.", show="A wick alone is not a breakout"),
            dict(say="And it's untested by anyone independent, so practise on past charts and a demo first.",
                 show="Test it first. Not financial advice."),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson, the twenty five percent body rule and two entries: how to measure the "
                     "breakout body, and when Stop A enters at the close or at the wick tip.",
                 show="Next: The 25% Body Rule and Two Entries"),
            dict(say="It's in the ShinobiMaster Two-Candle Method playlist. For practice, mark twenty range "
                     "zones on past 15-minute charts.", show="Practice: mark 20 ranges on past charts"),
            dict(say="Thanks for watching, and see you in lesson two.", show="See you in lesson two"),
        ]),
    ])


# B-53 charts.
# Candidates chart: same zone as _NQ (R 25,014, S 24,998). Candle 4: O 25,002 C 25,017, 3 of 15 points above R = 20%
# (NOT valid), candle 5 falls back inside. Candle 7: O 25,008 C 25,024, 10 of 16 points above R = 62.5% (valid).
# Mirror (SELL): R 25,022, S 25,006; weak red O 25,018 C 25,003 (20% below S); valid red O 25,012 C 24,996 (62.5%).
_FC = [(24988, 24995, 24986, 24993), (24993, 25002, 24991, 25000), (25000, 25012, 24998, 25010),
       (25010, 25014, 25000, 25002), (25002, 25019, 25001, 25017), (25017, 25018, 25005, 25007),
       (25007, 25011, 25005, 25008), (25008, 25026, 25007, 25024), (25024, 25030, 25022, 25028),
       (25028, 25034, 25026, 25032)]
_FC_PATH = _path(_FC, _NQ_B, _NQ_S)
# Weaker breakout, small body (rules Example 3): inside candle ends at 25,006, breakout O 25,006 H 25,020 L 25,004
# C 25,018 (4 of 12 points above R = 33%). Next candle H 25,024 breaks the tip. Stop A: buy stop 25,020, stop 25,003,
# risk 17, target 25,037 (candle 8, high 25,039). Mirror (SELL): S 25,006, breakout O 25,014 H 25,016 L 25,000
# C 25,002 (33% below S), next low 24,996. Stop A: sell stop 25,000, stop 25,017, risk 17, target 24,983.
_WB = [(24988, 24995, 24986, 24993), (24993, 25002, 24991, 25000), (25000, 25012, 24998, 25010),
       (25010, 25014, 25000, 25002), (25002, 25008, 25001, 25006), (25006, 25020, 25004, 25018),
       (25018, 25024, 25016, 25022), (25022, 25030, 25020, 25028), (25028, 25039, 25026, 25036),
       (25036, 25042, 25034, 25040)]
_WB_PATH = _path(_WB, _NQ_B, _NQ_S)
# Weaker breakout, long wick (rules Example 4), taller scale (base 24,975, scale 85): breakout O 25,010 H 25,030
# L 25,008 C 25,022 (8 of 12 above R = 67%, but upper wick 8 >= half the body 6). Next candle H 25,033 breaks the tip.
# Stop A: buy stop 25,030, stop 25,007, risk 23 (92 ticks), target 25,053 (last candle, high 25,056).
_LW = [(24988, 24995, 24986, 24993), (24993, 25002, 24991, 25000), (25000, 25012, 24998, 25010),
       (25010, 25014, 25000, 25002), (25002, 25011, 25001, 25010), (25010, 25030, 25008, 25022),
       (25022, 25033, 25018, 25031), (25031, 25042, 25029, 25040), (25040, 25050, 25038, 25048),
       (25048, 25056, 25046, 25054)]
_LW_B, _LW_S = 24975.0, 85.0
_LW_PATH = _path(_LW, _LW_B, _LW_S)


def _yl(p):
    return round((p - _LW_B) / _LW_S, 5)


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
    title="The 25% Body Rule and Two Entries",
    titles=["The 25% Body Rule for Breakout Candles: ShinobiMaster Two-Candle Method, Lesson 2",
            "Strong vs Weaker Breakouts: Enter at the Close or at the Wick Tip? (NQ, MNQ, Gold)",
            "How to Measure a Breakout Candle Body (25% Rule) and Pick the Right Entry"],
    thumb=("THE 25%", "BODY", "RULE"), thumb_tag="TWO-CANDLE 2",
    thumb_setup="body_close", panel_tag="TWO-CANDLE\nlesson 2",
    level="ShinobiMaster Two-Candle Method - lesson 2", seo_setup="breakout_retest",
    extra_tags=["25 percent body rule", "breakout candle body", "candle close breakout", "breakout entry",
                "wick tip entry", "buy stop entry", "strong breakout candle", "two candle range",
                "ShinobiMaster method"],
    hashtags=["#breakouttrading", "#nqfutures", "#daytrading", "#priceaction"],
    summary=("Lesson 2 of the ShinobiMaster Two-Candle Method. Learn the 25% body rule: a breakout candle must "
             "close beyond the range with at least a quarter of its real body outside, wicks excluded. Then learn "
             "strong versus weaker breakouts, and the two Stop A entries: at the close of a strong breakout, or "
             "with a stop order at the wick tip of a weaker one. Buy and sell examples with example numbers. The "
             "method has not been independently backtested. Education only, not financial advice."),
    objectives=["The 25% body rule, and why wicks don't count",
                "How to measure the body above R or below S",
                "Strong vs weaker breakouts, and the wick guide",
                "Strong breakout: Stop A enters at the close",
                "Weaker breakout: a stop order at the wick tip",
                "No break, no trade, mistakes, and a quiz"],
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
                      say="This one is different. Most of its body is above R. Today you'll learn the twenty five "
                          "percent body rule, which tells these two candles apart."),
                 dict(upto=24, phase=5, label="AN EXAMPLE 15-MINUTE CHART",
                      say="This is lesson two of the ShinobiMaster Two-Candle Method. Today: the body rule, strong "
                          "and weaker breakouts, and the two ways a Stop A trade gets in."),
             ])),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan.", show=None),
            dict(say="First, the twenty five percent body rule, and why the wicks are left out.",
                 show="The 25% body rule"),
            dict(say="Then how to measure it with simple maths, for buys and for sells.",
                 show="Measuring it, BUY and SELL"),
            dict(say="Next, how to tell a strong breakout from a weaker one.",
                 show="Strong vs weaker breakouts"),
            dict(say="Then the two Stop A entries: at the close of a strong breakout, or at the wick tip of a "
                     "weaker one, for buys and sells.", show="Close entry vs wick-tip entry"),
            dict(say="And finally, what happens when the tip never breaks, common mistakes, and a quiz.",
                 show="No break, mistakes and a quiz"),
        ]),
        dict(id="recap", chapter="Lesson 1 recap", kind="cards", heading="Lesson 1 recap", segs=[
            dict(say="A quick recap of lesson one, so we start on the same page.", show=None),
            dict(say="We use the 15-minute chart on NQ, MNQ, GC and MGC futures.",
                 show="15-minute chart: NQ, MNQ, GC, MGC"),
            dict(say="Two or three side-by-side candles, in any colours, make the range zone.",
                 show="2-3 candles, any colours"),
            dict(say="R is the highest wick of the zone, and S is the lowest wick. Then the levels stay frozen.",
                 show="R = highest wick   S = lowest wick"),
            dict(say="And a wick poking through a level is not a breakout. Today we'll see exactly what is.",
                 show="A wick alone is not a breakout"),
        ]),
        dict(id="rule", chapter="The 25% body rule", kind="cards", fixed=True, heading="The 25% body rule",
             segs=[
                 dict(say="Here is the rule, word for word. The channel owner updated it, so this replaces any "
                          "older version you may have seen.", show=None),
                 dict(say="For a buy, a green candle must close above R, with at least twenty five percent of its "
                          "real body above R.", show="BUY: green close above R, 25%+ of body above"),
                 dict(say="For a sell, a red candle must close below S, with at least twenty five percent of its "
                          "real body below S.", show="SELL: red close below S, 25%+ of body below"),
                 dict(say="The real body is the box between the open and the close. The wicks are not part of "
                          "it, so a long wick can't help a weak candle pass.", show="Real body only. Wicks excluded."),
                 dict(say="At least twenty five percent means exactly a quarter counts too. Anything under a "
                          "quarter is not a breakout, and there's no trade.", show="Under 25% = no trade"),
                 dict(say="The idea: a candle that closes with a real part of its body outside the range shows "
                          "one side pushed through, not just leaned on the line.", show="Body outside = a real push"),
             ]),
        dict(id="math", chapter="Measuring the body", kind="cards", fixed=True, heading="Measuring the body",
             segs=[
                 dict(say="Now the maths. It's just one division. These are example numbers.", show=None),
                 dict(say="For a buy: take the close, minus whichever is higher, the open or R. Then divide by the "
                          "whole body, the close minus the open.", show="BUY: (close - higher of open, R) / body"),
                 dict(say="Example: R is 25,014. The candle opens at 25,010 and closes at 25,024. The part above R "
                          "is 10 points. The body is 14 points. 10 divided by 14 is about 71 percent. Valid.",
                      show="10 / 14 = 71%  ->  valid"),
                 dict(say="Another: open 25,006, close 25,018. 4 points above R, out of a 12 point body. That's 33 "
                          "percent. Still valid, because it's at least a quarter.", show="4 / 12 = 33%  ->  valid"),
                 dict(say="And: open 25,006, close 25,016. Only 2 of 10 points are above R. 20 percent, under a "
                          "quarter. Not a breakout, no trade.", show="2 / 10 = 20%  ->  no trade"),
                 dict(say="For a sell, flip it: the lower of the open and S, minus the close, divided by the body. "
                          "If the candle opens already beyond the level, the whole body is outside.",
                      show="SELL: (lower of open, S - close) / body"),
             ]),
        dict(id="buy_25", chapter="BUY: weak vs valid", kind="pattern", fixed=True, path=_FC_PATH,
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
                      say="Only 3 of its 15 points are above R. That's 20 percent, under a quarter. It closed above "
                          "R, but it fails the body rule. No breakout, no trade."),
                 dict(upto=21, phase=3, step=2,
                      say="And look what happens next. Price falls straight back into the range. The rule kept "
                          "you out of that one."),
                 dict(upto=24, phase=4, step=3,
                      say="Later, a green candle opens at 25,008 and closes at 25,024. 10 of its 16 points are "
                          "above R, which is 62.5 percent."),
                 dict(upto=30, phase=5, step=4,
                      say="Well over a quarter, so this is a valid breakout. From here, the trade plan begins."),
             ])),
        dict(id="sell_25", chapter="SELL: weak vs valid", kind="pattern", fixed=True, path=_FC_PATH, dir="bear",
             marks=_fc_marks(False),
             panel=["The range", "Close below S", "Only 20%: no", "62.5% below S", "Valid breakout"],
             segs=_agg([
                 dict(upto=12, phase=1, step=0,
                      say="Now the sell side. Here the range has S at 25,006, and we watch for red candles "
                          "closing below it."),
                 dict(upto=15, phase=2, step=1,
                      say="A red candle opens at 25,018 and closes at 25,003, below S."),
                 dict(upto=15, phase=3, step=2,
                      say="But only 3 of its 15 points are below S. 20 percent, under a quarter. It fails the body "
                          "rule, so it's not a sell breakout."),
                 dict(upto=24, phase=4, step=3,
                      say="Price drifts back inside. Then a red candle opens at 25,012 and closes at 24,996. 10 of "
                          "its 16 points are below S, 62.5 percent."),
                 dict(upto=30, phase=5, step=4,
                      say="That passes. Same rule, same maths, just upside down."),
             ])),
        dict(id="strength", chapter="Strong or weaker?", kind="compare", fixed=True,
             heading="Strong or weaker breakout?",
             cols=["", "STRONG", "WEAKER"],
             rows=[["Body outside", "50% or more", "25% to under 50%"],
                   ["Breakout-side wick", "Shorter than half the body", "Half the body or longer"],
                   ["Needs", "Both of the above", "Either one is enough"],
                   ["Stop A entry", "At the breakout close", "Stop order at the wick tip"],
                   ["Stop A stop", "3-5 ticks beyond other wick", "3-5 ticks beyond other wick"]],
             segs=[
                 dict(rows=0, say="Once the breakout is valid, the next question is: how strong is it? The answer "
                                  "decides where a Stop A trade gets in."),
                 dict(rows=1, say="A strong breakout has half or more of the body outside the level. A weaker one "
                                  "has between a quarter and half."),
                 dict(rows=2, say="Then the wick on the breakout side: the upper wick for a buy, the lower wick for a "
                                  "sell. In these lessons, a small wick is shorter than half the body. Half the body "
                                  "or longer is a long wick. That's our working guide for the owner's small or long "
                                  "wick."),
                 dict(rows=3, say="Strong needs both: half or more outside, and a small wick. Weaker needs only one "
                                  "warning sign: less than half outside, or a long wick."),
                 dict(rows=4, say="On a strong breakout, Stop A enters at the close. On a weaker one, Stop A uses a "
                                  "stop order at the wick tip: the high for a buy, the low for a sell."),
                 dict(rows=5, say="The stop is the same for both: 3 to 5 ticks beyond the breakout candle's other "
                                  "wick. Below its low for a buy, above its high for a sell."),
             ]),
        dict(id="close_entry", chapter="Strong: at the close", kind="pattern", fixed=True, path=_NQ_PATH,
             panel=["Strong breakout", "Entry 25,024", "Stop 25,007", "Target 25,041", "Stay in"],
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
                      say="Here's a strong breakout, our worked example. Open 25,010, close 25,024, 71 percent of "
                          "the body above R. The upper wick is only 2 points, less than half the 14 point body."),
                 dict(upto=18, phase=2, step=1,
                      say="So a Stop A trade buys at the breakout candle's close, 25,024."),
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
        dict(id="tip_buy", chapter="Weaker: wick tip BUY", kind="pattern", fixed=True, path=_WB_PATH,
             panel=["Breakout 33%", "Weaker", "Buy stop 25,020", "Next candle fills", "Target 25,037"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="zone", y0=_yq(25006), y1=_yq(25014), x0=_X(5) + 0.95, x1=_X(5) + 1.85,
                         color="muted", phase=2),
                    dict(kind="zone", y0=_yq(25014), y1=_yq(25018), x0=_X(5) + 0.95, x1=_X(5) + 1.85, color="up",
                         phase=2),
                    dict(kind="text", x=_X(5) - 1.6, y=_yq(25012), text="33%", color="up", size=22, ha="right",
                         phase=2),
                    dict(kind="text", x=_X(5) - 1.6, y=_yq(25022), text="WICK TIP", color="accent", size=19,
                         ha="right", phase=3),
                    dict(kind="hline", y=_yq(25020), x0=_X(5) - 1, label="ENTRY 25,020", color="entry", phase=3),
                    dict(kind="hline", y=_yq(25003), x0=_X(5) - 1, label="STOP 25,003", color="stop", phase=4),
                    dict(kind="hline", y=_yq(25037), x0=_X(5) - 1, label="TARGET 25,037", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=15, phase=1, step=0,
                      say="Now a weaker breakout, with example numbers. Same range, R at 25,014. The candle before "
                          "the breakout closes at 25,006, inside the range."),
                 dict(upto=18, phase=2, step=1,
                      say="The green breakout candle opens at 25,006 and closes at 25,018. Only 4 of its 12 points "
                          "are above R. That's 33 percent: valid, but under half. A weaker breakout."),
                 dict(upto=18, phase=3, step=2,
                      say="So a Stop A trader does not buy the close. They place a buy stop order at the candle's "
                          "wick tip, its high of 25,020. They're only in if price breaks it."),
                 dict(upto=21, phase=4, step=3,
                      say="The next candle trades up to 25,024, so the order fills at 25,020. The stop goes 4 ticks "
                          "below the breakout low of 25,004, at 25,003. That's 17 points, or 34 dollars on MNQ and "
                          "340 on NQ."),
                 dict(upto=27, phase=5, step=4,
                      say="The one-to-one target is measured from the actual entry: 25,020 plus 17 is 25,037. Here, "
                          "price reaches it. On other days, it won't."),
             ])),
        dict(id="tip_sell", chapter="Weaker: wick tip SELL", kind="pattern", fixed=True, path=_WB_PATH,
             dir="bear",
             panel=["Breakout 33%", "Weaker", "Sell stop 25,000", "Next candle fills", "Target 24,983"],
             marks=[dict(kind="hline", y=_yqb(25006), x0=_X(2) - 1.2, label="S 25,006", phase=1),
                    dict(kind="zone", y0=_yqb(25014), y1=_yqb(25006), x0=_X(5) + 0.95, x1=_X(5) + 1.85,
                         color="muted", phase=2),
                    dict(kind="zone", y0=_yqb(25006), y1=_yqb(25002), x0=_X(5) + 0.95, x1=_X(5) + 1.85,
                         color="down", phase=2),
                    dict(kind="text", x=_X(5) - 1.6, y=_yqb(25008), text="33%", color="down", size=22, ha="right",
                         phase=2),
                    dict(kind="text", x=_X(5) - 1.6, y=_yqb(24998), text="WICK TIP", color="accent", size=19,
                         ha="right", phase=3),
                    dict(kind="hline", y=_yqb(25000), x0=_X(5) - 1, label="ENTRY 25,000", color="entry", phase=3),
                    dict(kind="hline", y=_yqb(25017), x0=_X(5) - 1, label="STOP 25,017", color="stop", phase=4),
                    dict(kind="hline", y=_yqb(24983), x0=_X(5) - 1, label="TARGET 24,983", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=15, phase=1, step=0,
                      say="And the same weaker breakout as a sell. Here S is 25,006, and the candle before the "
                          "breakout closes at 25,014, inside the range."),
                 dict(upto=18, phase=2, step=1,
                      say="The red breakout candle opens at 25,014 and closes at 25,002. Only 4 of its 12 points "
                          "are below S, 33 percent. Weaker."),
                 dict(upto=18, phase=3, step=2,
                      say="A Stop A trader places a sell stop at the candle's low, its wick tip, 25,000."),
                 dict(upto=21, phase=4, step=3,
                      say="The next candle falls to 24,996, so the sell stop fills at 25,000. The stop goes 4 ticks "
                          "above the breakout high of 25,016, at 25,017. Again 17 points of risk."),
                 dict(upto=27, phase=5, step=4,
                      say="The target is 17 points below the entry, at 24,983, and here price reaches it. The buy, "
                          "flipped upside down."),
             ])),
        dict(id="long_wick", chapter="Weaker: a long wick", kind="pattern", fixed=True, path=_LW_PATH,
             panel=["Breakout 67%", "Long upper wick", "Buy stop 25,030", "Risk 23 points", "Target 25,053"],
             marks=[dict(kind="hline", y=_yl(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="zone", y0=_yl(25014), y1=_yl(25022), x0=_X(5) + 0.95, x1=_X(5) + 1.85, color="up",
                         phase=2),
                    dict(kind="text", x=_X(5) - 1.6, y=_yl(25017), text="67%", color="up", size=22, ha="right",
                         phase=2),
                    dict(kind="text", x=_X(5) - 1.6, y=_yl(25029), text="LONG WICK", color="stop", size=19,
                         ha="right", phase=3),
                    dict(kind="hline", y=_yl(25030), x0=_X(5) - 1, label="ENTRY 25,030", color="entry", phase=4),
                    dict(kind="hline", y=_yl(25007), x0=_X(5) - 1, label="STOP 25,007", color="stop", phase=4),
                    dict(kind="hline", y=_yl(25053), x0=_X(5) - 1, label="TARGET 25,053", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=15, phase=1, step=0,
                      say="A breakout can also be weaker because of its wick. Example numbers again, with R at "
                          "25,014."),
                 dict(upto=18, phase=2, step=1,
                      say="This green candle opens at 25,010 and closes at 25,022. 8 of its 12 points are above R, "
                          "67 percent. That's more than half."),
                 dict(upto=18, phase=3, step=2,
                      say="But its high is 25,030, so the upper wick is 8 points. That's more than half the body, "
                          "which is 6. Sellers pushed price back down from the top. So it counts as weaker."),
                 dict(upto=21, phase=4, step=3,
                      say="Stop A uses a buy stop at the tip, 25,030. The next candle reaches 25,033 and fills it. "
                          "The stop is 4 ticks below the low, 25,007. That's 23 points, 92 ticks: 46 dollars on MNQ, "
                          "460 on NQ."),
                 dict(upto=30, phase=5, step=4,
                      say="The target is 23 points above the entry, at 25,053. Price gets there in this example, "
                          "but notice the bigger risk and the longer trip. A long wick costs you."),
             ])),
        dict(id="no_break", chapter="No break, no trade", kind="cards", fixed=True, heading="No break, no trade",
             segs=[
                 dict(say="A wick-tip order is a promise to enter only if price proves itself. So what if it "
                          "never does?", show=None),
                 dict(say="If price never trades through the wick tip, the order never fills. No break, no trade. "
                          "You don't chase it with a market order.", show="Tip never broken = no trade"),
                 dict(say="The channel owner has not set a time limit for that order. Many traders cancel it if "
                          "price closes back inside the range first.", show="No official time limit"),
                 dict(say="Decide your own cancel rule before the trade, write it down, and test it on past "
                          "charts. Don't make it up while the order is waiting.", show="Pick your cancel rule first"),
                 dict(say="One more thing. Stop orders can fill a little worse than their price in a fast market. "
                          "That's called slippage, and it makes the real risk slightly bigger.",
                      show="Stop orders can slip"),
                 dict(say="And as always, you pick Stop A or Stop B before the trade, and never switch once you're "
                          "in.", show="Pick A or B first. Never switch."),
             ]),
        dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
            dict(say="Here are the mistakes people make most with the body rule and the entry.", show=None),
            dict(say="One: measuring with the wicks. The body rule uses the real body only.",
                 show="1. Measuring with the wicks"),
            dict(say="Two: judging before the candle closes. Until it closes, you don't know where the body "
                     "will end, so you can't know if it passes.", show="2. Judging before the close"),
            dict(say="Three: rounding up. If only twenty percent of the body is outside, it's not a breakout, "
                     "however strong it looks.", show="3. Rounding a weak candle up"),
            dict(say="Four: buying the close of a weaker breakout. Less than half outside, or a long wick, means "
                     "the Stop A entry is the wick tip.", show="4. Close entry on a weaker one"),
            dict(say="And five: forgetting the colour. A buy breakout must be green, and a sell breakout must "
                     "be red.", show="5. Wrong colour for the breakout"),
        ]),
        dict(id="honest", chapter="Test it first", kind="cards", fixed=True, heading="Test it first", segs=[
            dict(say="The honest part, every lesson.", show=None),
            dict(say="This method has not been independently backtested. The body rule is a filter, not a "
                     "promise that the breakout will work.", show="Not independently backtested"),
            dict(say="With a one-to-one target, you need to win more than half your trades, after fees and "
                     "slippage, to come out ahead.", show="1:1 needs a win rate above 50% after costs"),
            dict(say="Practise measuring the body and the wick on twenty past breakouts, then try it in a demo "
                     "account. This is education, not financial advice.", show="Past charts, then demo. Not advice."),
        ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="R is 25,014. Open 25,006, close 25,016. Valid buy breakout?",
                      options=["Yes, it closed above R", "No, only 20% is above R", "Yes, if the wick is long"],
                      answer=1, tag="EXAMPLE NUMBERS"),
                 dict(text="33% of the body is above R, small wick. Where does Stop A enter?",
                      options=["At the breakout close", "Buy stop at the wick tip", "At R"],
                      answer=1, tag="WEAKER BREAKOUT"),
                 dict(text="71% above R, upper wick 2 points, body 14. Stop A entry?",
                      options=["At the breakout close", "At the wick tip", "No trade"],
                      answer=0, tag="STRONG BREAKOUT"),
             ],
             segs=(_q(0, "Quiz time. Question one, with example numbers. R is 25,014. A green candle opens at "
                         "25,006 and closes at 25,016. Is it a valid buy breakout? A, yes, it closed above R. B, "
                         "no, only 20 percent is above R. Or C, yes, if the wick is long.",
                      "The answer is B.",
                      "The part above R is 25,016 minus 25,014, which is 2. The body is 10. 2 divided by 10 is 20 "
                      "percent, under a quarter. No trade.") +
                   _q(1, "Question two. 33 percent of the body is above R, and the upper wick is small. Where does a "
                         "Stop A trade enter? A, at the breakout close. B, with a buy stop at the wick tip. Or C, "
                         "at R.",
                      "The answer is B, the wick tip.",
                      "33 percent passes the body rule, but it's under half, so the breakout is weaker. A weaker "
                      "breakout is entered only if price breaks the candle's high.") +
                   _q(2, "Question three. 71 percent of the body is above R, the upper wick is 2 points, and the "
                         "body is 14 points. Where does Stop A enter? A, at the breakout close. B, at the wick tip. "
                         "Or C, no trade.",
                      "The answer is A, the breakout close.",
                      "Half or more of the body is outside, and the wick is shorter than half the body. That's a "
                      "strong breakout, entered at its close.")),
             ),
        dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
            dict(say="Let's recap lesson two.", show=None),
            dict(say="A buy breakout is a green candle closing above R, with at least a quarter of its real body "
                     "above R. A sell breakout is the mirror, below S.", show="Breakout: 25%+ of the body outside"),
            dict(say="Under a quarter is not a breakout. Measure the body only, and only after the candle has "
                     "closed.", show="Under 25% = no trade"),
            dict(say="A strong breakout has half or more of its body outside and a small wick. Stop A enters at "
                     "its close.", show="Strong: Stop A at the close"),
            dict(say="A weaker breakout has less than half outside, or a long wick. Stop A uses a stop order at "
                     "the wick tip. No break, no trade.", show="Weaker: stop order at the wick tip"),
            dict(say="And test it all on past charts and a demo first.", show="Test first. Not financial advice."),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson: retest variants and the next-candle trigger. What a retest is, and how a "
                     "Stop B trade gets in when a later candle breaks the breakout candle's tip.",
                 show="Next: Retest Variants and the Next-Candle Trigger"),
            dict(say="It's in the ShinobiMaster Two-Candle Method playlist. For practice, measure the body and the "
                     "wick of twenty breakout candles on past charts.", show="Practice: measure 20 breakouts"),
            dict(say="Thanks for watching, and see you in lesson three.", show="See you in lesson three"),
        ]),
    ])


# B-54 charts (same zone as _NQ: R 25,014, S 24,998; same breakout O 25,010 H 25,026 L 25,008 C 25,024, tip 25,026).
# _RI: the retest candle (O 25,024 H 25,025 L 25,009 C 25,012) closes back INSIDE the range. Any-close Stop B: buy stop
# 25,026, stop 25,008 - the next candles (H 25,015, H 25,010) never break the tip: no fill. Stop A (25,007) is hit.
_RI = _NQ[:6] + [(25024, 25025, 25009, 25012), (25012, 25015, 25004, 25007), (25007, 25010, 25000, 25002)]
_RI_PATH = _path(_RI, _NQ_B, _NQ_S)
# _NT: valid retest (same as _NQ), then the tip 25,026 is never broken: H 25,023, then a close back inside (25,010).
_NT = _NQ[:7] + [(25018, 25023, 25014, 25016), (25016, 25019, 25008, 25010), (25010, 25013, 25003, 25005)]
_NT_PATH = _path(_NT, _NQ_B, _NQ_S)
# _NR: the next candle MISSES (O 25,024 H 25,033 L 25,019 C 25,031; low stays above R). Candle 8 comes back later
# (low 25,013). Stop A trade (strong breakout): entry 25,024, stop 25,007, target 25,041 (last candle, high 25,043).
_NR = _NQ[:6] + [(25024, 25033, 25019, 25031), (25031, 25032, 25020, 25023), (25023, 25025, 25013, 25019),
                 (25019, 25032, 25018, 25030), (25030, 25038, 25028, 25036), (25036, 25043, 25034, 25041)]
_NR_PATH = _path(_NR, _NQ_B, _NQ_S)

_B54 = dict(
    code="B-54", track="B", topics=[423, 424, 425], playlist=TWO_CANDLE,
    title="Retest Variants and the Next-Candle Trigger",
    titles=["Breakout Retest Rules and the Stop B Wick-Tip Trigger: ShinobiMaster Two-Candle Method (Lesson 3)",
            "What Counts as a Retest? Retest Variants Explained for Breakout Traders (NQ, MNQ, Gold)",
            "After the Retest: Enter When Price Breaks the Breakout Candle's Wick Tip"],
    thumb=("THE", "RETEST", "TRIGGER"), thumb_tag="TWO-CANDLE 3",
    thumb_setup="breakout_retest", panel_tag="TWO-CANDLE\nlesson 3",
    level="ShinobiMaster Two-Candle Method - lesson 3", seo_setup="breakout_retest",
    extra_tags=["breakout retest", "retest entry", "what is a retest", "retest candle", "breakout and retest rules",
                "buy stop entry", "NQ futures retest", "two candle range", "ShinobiMaster method"],
    hashtags=["#breakoutandretest", "#nqfutures", "#daytrading", "#priceaction"],
    summary=("Lesson 3 of the ShinobiMaster Two-Candle Method. Learn what counts as a retest: the very next "
             "candle after the breakout comes back to the broken level with its wick, and its colour doesn't "
             "matter. Then the Stop B trigger: a stop order at the breakout candle's wick tip, filled only when a "
             "later candle breaks it, with the stop beyond the retest wick. See the open close question, what "
             "happens when the tip never breaks, and when no retest comes. Not independently backtested. "
             "Education only, not financial advice."),
    objectives=["What a retest is in this method, for buys and sells",
                "Why the retest candle's colour doesn't matter",
                "The Stop B trigger: a break of the breakout tip",
                "Where the retest must close: safer vs any close",
                "Tip never broken, or no retest: no Stop B trade",
                "Other traders' variants, mistakes and a quiz"],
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
                          "method, and the trigger that gets a Stop B trade in after it."),
                 dict(upto=21, phase=3, label="AN EXAMPLE 15-MINUTE CHART",
                      say="We'll also look fairly at how other traders handle retests, so you can see the "
                          "difference clearly. This is lesson three of seven."),
             ])),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan.", show=None),
            dict(say="First, the exact definition of a retest, for buys and for sells.", show="What a retest is"),
            dict(say="Then why the colour of the retest candle doesn't matter.", show="Colour doesn't matter"),
            dict(say="Next, the Stop B trigger: a stop order at the breakout candle's wick tip, filled only when a "
                     "later candle breaks it.", show="The Stop B wick-tip trigger"),
            dict(say="Then an open question, where the retest must close, and what happens when the tip never "
                     "breaks.", show="The close question, and no break"),
            dict(say="And finally, no retest at all, other traders' variants, and a quiz.",
                 show="No retest, variants and a quiz"),
        ]),
        dict(id="recap", chapter="Recap: lessons 1 and 2", kind="cards", heading="Recap: lessons 1 and 2", segs=[
            dict(say="A quick recap first.", show=None),
            dict(say="Two or three side-by-side candles, in any colours, make the range zone. R is the "
                     "highest wick, S the lowest wick.", show="2-3 candle zone. R and S from the wicks."),
            dict(say="A buy breakout is a green candle closing above R with at least a quarter of its body above R. "
                     "A sell breakout is the mirror, a red candle below S.", show="Breakout: 25%+ of the body outside"),
            dict(say="In a Stop A trade, a strong breakout is entered at its close, and a weaker one at its wick "
                     "tip. Today is about the Stop B trade, which waits for the retest.",
                 show="Stop A: close or tip. Today: Stop B."),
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
        dict(id="buy_retest", chapter="BUY: retest + trigger", kind="pattern", fixed=True, path=_NQ_PATH,
             panel=["Breakout", "Next candle", "Low 25,013", "Buy stop 25,026", "Filled + target"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="text", x=_X(5) - 1.6, y=_yq(25027), text="TIP", color="accent", size=19,
                         ha="right", phase=1),
                    dict(kind="text", x=_X(6) + 0.4, y=_yq(25008), text="LOW 25,013", size=19, phase=3),
                    dict(kind="hline", y=_yq(25026), x0=_X(5) - 1, label="ENTRY 25,026", color="entry", phase=4),
                    dict(kind="hline", y=_yq(25012), x0=_X(6) - 1, label="STOP 25,012", color="stop", phase=4),
                    dict(kind="hline", y=_yq(25040), x0=_X(5) - 1, label="TARGET 25,040", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="Here's the ShinobiMaster retest on our worked example. An illustrative example with "
                          "example numbers. The breakout candle closed at 25,024, and its high, the wick tip, is "
                          "25,026."),
                 dict(upto=21, phase=2, step=1,
                      say="Now the very next candle. It opens at 25,024, and falls back toward R. Its high, 25,025, "
                          "stays just under the tip."),
                 dict(upto=21, phase=3, step=2,
                      say="Its low is 25,013, one point below R. The wick reached the level, so it's a retest. It "
                          "closes at 25,018, back above R. This candle is red, and that's fine."),
                 dict(upto=21, phase=4, step=3,
                      say="Now the Stop B trigger. You place a buy stop at the breakout candle's tip, 25,026. Your "
                          "stop will be 4 ticks below the retest low, at 25,012. You are not in yet."),
                 dict(upto=24, phase=5, step=4,
                      say="The next candle trades up to 25,029, through the tip, so the order fills at 25,026. Risk "
                          "14 points, 56 ticks: 28 dollars on MNQ, 280 on NQ. The one-to-one target is 25,040."),
                 dict(upto=30, phase=5, step=4,
                      say="In this example price reaches the target. Fourteen points risked, fourteen gained, "
                          "before fees. On another day, it could be a loss."),
             ])),
        dict(id="sell_retest", chapter="SELL: colour won't matter", kind="pattern", fixed=True, path=_GC_PATH,
             dir="bear",
             panel=["Breakout", "Next candle: green", "High 3,001.2", "Sell stop 2,996.0", "Filled + target"],
             marks=[dict(kind="hline", y=_ygb(3001.0), x0=_X(2) - 1.2, label="S 3,001.0", phase=1),
                    dict(kind="text", x=_X(6), y=_ygb(3002.7), text="HIGH 3,001.2", size=19, phase=3),
                    dict(kind="hline", y=_ygb(2996.0), x0=_X(5) - 1, label="ENTRY 2,996.0", color="entry",
                         phase=4),
                    dict(kind="hline", y=_ygb(3001.6), x0=_X(6) - 1, label="STOP 3,001.6", color="stop", phase=4),
                    dict(kind="hline", y=_ygb(2990.4), x0=_X(5) - 1, label="TARGET 2,990.4", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="Now a sell, on gold, with example prices. The red breakout candle closed at 2,997, below "
                          "S at 3,001. Its low, the wick tip, is 2,996."),
                 dict(upto=21, phase=2, step=1,
                      say="The next candle is green. Some traders would say a green candle can't be a sell retest. "
                          "In this method, it can."),
                 dict(upto=21, phase=3, step=2,
                      say="Its high is 3,001.2, just above S. The wick reached the level. That's all that matters, "
                          "not the colour. It closes at 2,999, back below S."),
                 dict(upto=21, phase=4, step=3,
                      say="A Stop B trader places a sell stop at the breakout tip, 2,996, with the stop 4 ticks "
                          "above the retest high, at 3,001.6."),
                 dict(upto=30, phase=5, step=4,
                      say="The next candle falls to 2,994 and fills the order. Risk 5.6 dollars, so the target is "
                          "2,990.4, and here price reaches it. That's 56 dollars of risk on MGC, 560 on GC."),
             ])),
        dict(id="trigger", chapter="The Stop B trigger", kind="cards", fixed=True, heading="The Stop B trigger",
             segs=[
                 dict(say="Let's write the Stop B rule out in full. The channel owner updated it, so this replaces "
                          "any older version.", show=None),
                 dict(say="Step one: a valid breakout. Step two: the very next candle retests the level with its "
                          "wick.", show="1. Breakout   2. Next-candle retest"),
                 dict(say="Step three: put a stop order at the breakout candle's wick tip. For a buy, its high. "
                          "For a sell, its low.", show="3. Stop order at the BREAKOUT tip"),
                 dict(say="Step four: you're in only when a later candle breaks that tip. Your stop goes 3 to 5 "
                          "ticks beyond the retest candle's wick.", show="4. Filled on a break. Stop: retest wick"),
                 dict(say="The target is one-to-one from your actual entry. And stop orders can fill a little "
                          "worse in a fast market. That's slippage.", show="Target 1:1 from the real entry"),
                 dict(say="If the tip never breaks, there's no trade. The owner set no time limit. Many traders "
                          "cancel if price closes back inside the range first. Decide your own cancel rule before "
                          "the trade, and test it.", show="No break = no trade. Own cancel rule."),
             ]),
        dict(id="close_q", chapter="Where must it close?", kind="compare", fixed=True,
             heading="Where must the retest candle end?",
             cols=["", "Safer version", "Any-close version"],
             rows=[["BUY: it closes", "Back above R", "Anywhere"],
                   ["SELL: it closes", "Back below S", "Anywhere"],
                   ["Close back inside", "No Stop B order", "Stop order at the tip"],
                   ["Fewer trades?", "Yes", "No"],
                   ["Official rule?", "Not decided", "Not decided"]],
             segs=[
                 dict(rows=0, say="Now an honest open question. For a Stop B trade, where must the retest candle "
                                  "close? The channel owner has not decided this rule, so here are both versions."),
                 dict(rows=1, say="The safer version: for a buy, the retest candle must close back above R. Some "
                                  "traders accept any close."),
                 dict(rows=2, say="For a sell, the safer version needs a close back below S. Again, some traders "
                                  "accept any close."),
                 dict(rows=3, say="So if the retest candle closes back inside the range, the safer version places "
                                  "no Stop B order. The any-close version still places the order at the tip."),
                 dict(rows=4, say="The safer version gives fewer trades. It skips candles that show the level may "
                                  "not be holding."),
                 dict(rows=5, say="Neither version is the official rule. If you test this method, test both on the "
                                  "same past charts, and write down which one you use."),
             ]),
        dict(id="inside", chapter="A close back inside", kind="pattern", fixed=True, path=_RI_PATH,
             panel=["Breakout", "Retest low 25,009", "Closes 25,012", "Any-close order", "Never filled"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="text", x=_X(6), y=_yq(25005.5), text="INSIDE", color="stop", size=19,
                         phase=3),
                    dict(kind="hline", y=_yq(25026), x0=_X(5) - 1, label="BUY STOP 25,026", color="entry",
                         phase=4),
                    dict(kind="text", x=_X(7) + 0.4, y=_yq(25019.5), text="NO FILL", color="muted", size=19,
                         phase=5)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="Here's what that looks like. An illustrative example. Same range, same breakout candle, "
                          "closing at 25,024, with its tip at 25,026."),
                 dict(upto=21, phase=2, step=1,
                      say="The next candle falls hard. Its low is 25,009, well below R, so the wick did reach the "
                          "level. It is a retest."),
                 dict(upto=21, phase=3, step=2,
                      say="But it closes at 25,012, back inside the range, below R. With the safer version, there "
                          "is no Stop B trade here."),
                 dict(upto=21, phase=4, step=3,
                      say="With the any-close version, a trader places a buy stop at the tip, 25,026, with a stop "
                          "4 ticks below the retest low, at 25,008."),
                 dict(upto=27, phase=5, step=4,
                      say="The next two candles fall to 25,004 and 25,000. The tip is never broken, so the order "
                          "never fills. No break, no trade. A Stop A trade bought at the close, 25,024, is stopped "
                          "at 25,007. One example proves nothing, but it shows how the trigger can keep you out."),
             ])),
        dict(id="never_broken", chapter="Tip never broken", kind="pattern", fixed=True, path=_NT_PATH,
             panel=["Valid retest", "Buy stop 25,026", "High 25,023", "Back inside", "No trade"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="text", x=_X(6), y=_yq(25009.5), text="RETEST", size=19, phase=1),
                    dict(kind="hline", y=_yq(25026), x0=_X(5) - 1, label="BUY STOP 25,026", color="entry",
                         phase=2),
                    dict(kind="text", x=_X(7), y=_yq(25030), text="NO FILL", color="muted", size=19, phase=3),
                    dict(kind="text", x=_X(8) + 0.6, y=_yq(25004), text="INSIDE", color="stop", size=19,
                         phase=4)],
             segs=_agg([
                 dict(upto=21, phase=1, step=0,
                      say="Now a valid retest where the trigger never comes. Same breakout, and the next candle "
                          "retests R and closes back above it at 25,018."),
                 dict(upto=21, phase=2, step=1,
                      say="The Stop B trader places a buy stop at the breakout tip, 25,026, and waits."),
                 dict(upto=24, phase=3, step=2,
                      say="The next candle only reaches 25,023, three points short of the tip. The order doesn't "
                          "fill. You are not in a trade."),
                 dict(upto=27, phase=4, step=3,
                      say="Then a candle closes at 25,010, back inside the range. Many traders would cancel the "
                          "order here. The owner set no time limit, so that's your own rule to decide and test."),
                 dict(upto=30, phase=5, step=4,
                      say="Price keeps falling. No break, no trade, no loss. On other days, the tip breaks later "
                          "and a skipped trade would have won. That's the cost of waiting for proof."),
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
                      say="A Stop A trader on this strong breakout is already in from the close, 25,024, with the "
                          "stop at 25,007. Nothing changes. They simply stay in the trade."),
                 dict(upto=21, phase=4, step=3,
                      say="A Stop B trader has no trade. This candle even trades above the tip, 25,026, but the rule "
                          "needed a retest first, and it didn't come. No entry, no loss, no chasing."),
                 dict(upto=27, phase=5, step=4,
                      say="Two candles later, price does come back to R. For a Stop B trader, that's too late. "
                          "Only the very next candle counts."),
                 dict(upto=36, phase=5, step=4,
                      say="And the Stop A trade reaches its target at 25,041. On another day, it could have hit "
                          "the stop instead."),
             ])),
        dict(id="later_var", chapter="Variants: other traders", kind="cards", fixed=True,
             heading="Variants: other traders", segs=[
                 dict(say="Now the variants. These are how some other traders handle retests. They are not the "
                          "ShinobiMaster rule.", show=None),
                 dict(say="Some traders don't give up when the next candle misses. They wait for any later candle "
                          "to come back to the level, and enter after that.",
                      show="Some wait for ANY later retest"),
                 dict(say="Some buy with a limit order right at R, so they're filled the moment price touches it, "
                          "before the retest candle even closes.", show="Some use a limit order at R"),
                 dict(say="Others want an extra confirmation candle that closes away from the level, like the style "
                          "in our breakout and retest masterclass.", show="Some wait for a confirmation close"),
                 dict(say="The upside: more trades or a better price. The downside: the longer you wait, the staler "
                          "the signal, and a limit order at R can fill on a breakout that's failing.",
                      show="Each one trades something off"),
                 dict(say="The ShinobiMaster rule: a retest on the very next candle, then a break of the breakout "
                          "candle's tip. No retest, or no break, means no Stop B trade.",
                      show="ShinobiMaster: retest, then tip break"),
             ]),
        dict(id="decide", chapter="The decision path", kind="flow", heading="The decision path",
             nodes=[("Breakout", "25%+ body outside"), ("A or B?", "Pick before the trade"),
                    ("Next candle", "Wick back to level?"), ("Yes", "B: stop at the tip"),
                    ("No", "A stays, B none")],
             segs=[
                 dict(upto=0, say="Let's put it all in one path. It starts with a valid breakout candle."),
                 dict(upto=1, say="Before anything else, you've already picked your trade type, A or B. You never "
                                  "switch after that."),
                 dict(upto=2, say="Then you watch the very next candle. Does its wick come back to the broken level?"),
                 dict(upto=3, say="If yes, a Stop B trader puts a stop order at the breakout candle's tip, and is in "
                                  "only when a later candle breaks it. With the safer version, only if the retest "
                                  "closed back on the breakout side."),
                 dict(upto=4, say="If no, a Stop A trade just carries on, and a Stop B trader has no trade. Then you "
                                  "wait for the next range zone."),
             ]),
        dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
            dict(say="Here are the retest mistakes that cost people the most.", show=None),
            dict(say="One: waiting two or three candles for a retest. In this method, only the very next candle "
                     "counts.", show="1. Counting a late retest"),
            dict(say="Two: insisting on a certain colour. A red or a green retest candle both count.",
                 show="2. Requiring a certain colour"),
            dict(say="Three: buying before the tip breaks. A Stop B trade is in only when a later candle trades "
                     "through the breakout candle's tip.", show="3. Entering before the tip breaks"),
            dict(say="Four: putting the order at the retest candle's high instead of the breakout candle's tip. "
                     "The trigger is the breakout candle's wick.", show="4. Using the wrong candle's tip"),
            dict(say="And five: switching from Stop A to Stop B, or back, after you're in. Pick one before the "
                     "trade.", show="5. Switching A and B mid-trade"),
        ]),
        dict(id="honest", chapter="Test it first", kind="cards", fixed=True, heading="Test it first", segs=[
            dict(say="And the honest part.", show=None),
            dict(say="None of these retest rules has been independently backtested, the ShinobiMaster version or "
                     "the variants.", show="Not independently backtested"),
            dict(say="Every version aims for one-to-one, so you'd need a win rate above fifty percent after fees "
                     "to make money.", show="1:1 needs a win rate above 50% after costs"),
            dict(say="Mark twenty past breakouts, note whether the next candle retested and whether the tip broke, "
                     "then compare. Then demo. This is education, not financial advice.",
                 show="Past charts, then demo. Not advice."),
        ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="R is 25,014. The next candle's low is 25,013 and it's red. Retest?",
                      options=["No, it must be green", "Yes, the wick reached R", "No, the body must reach R"],
                      answer=1, tag="EXAMPLE NUMBERS"),
                 dict(text="After a valid retest, where does the Stop B order go?",
                      options=["The breakout candle's tip", "The retest candle's low", "Exactly at R"],
                      answer=0, tag="STOP B TRIGGER"),
                 dict(text="A retest came, but no later candle breaks the tip. What now?",
                      options=["Buy at market anyway", "No break, no trade", "Switch to Stop A"],
                      answer=1, tag="NO BREAK"),
             ],
             segs=(_q(0, "Quiz time. Question one, with example numbers. R is 25,014. The next candle after the "
                         "breakout has a low of 25,013, and it's red. Is it a retest? A, no, it must be green. B, "
                         "yes, the wick reached R. Or C, no, the body must reach R.",
                      "The answer is B.",
                      "A buy retest only needs the next candle's low at or below R. The wick is enough, and the "
                      "colour doesn't matter.") +
                   _q(1, "Question two. After a valid retest, where does the Stop B entry order go? A, at the "
                         "breakout candle's wick tip. B, at the retest candle's low. Or C, exactly at R.",
                      "The answer is A, the breakout candle's tip.",
                      "For a buy, a buy stop at the breakout candle's high. For a sell, a sell stop at its low. The "
                      "retest candle's wick is where the stop loss goes, not the entry.") +
                   _q(2, "Question three. A retest came, but no later candle breaks the tip. What now? A, buy at "
                         "market anyway. B, no break, no trade. Or C, switch to a Stop A trade.",
                      "The answer is B.",
                      "The order only fills if price breaks the tip. You never chase, and you never switch trade "
                      "types.")),
             ),
        dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
            dict(say="Let's recap lesson three.", show=None),
            dict(say="A retest is the very next candle coming back to the broken level with its wick. For a buy, "
                     "its low reaches R. For a sell, its high reaches S. Any colour.",
                 show="Retest: the next candle's wick, any colour"),
            dict(say="Then a Stop B trade puts a stop order at the breakout candle's wick tip, and is in only when "
                     "a later candle breaks it.", show="Stop B: enter on a break of the tip"),
            dict(say="The stop goes 3 to 5 ticks beyond the retest candle's wick. The target is one-to-one from the "
                     "actual entry.", show="Stop: beyond the retest wick. 1:1."),
            dict(say="Closing back on the breakout side is the safer version. No retest, or no break, means no "
                     "Stop B trade.", show="No retest or no break = no trade"),
            dict(say="Other traders use different retest styles. Test before you trust any of them.",
                 show="Variants exist. Test first."),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson: stop placement and the tick buffer. Stop A against Stop B, with real "
                     "dollar risk on MNQ and NQ.", show="Next: Stop Placement and the Tick Buffer"),
            dict(say="It's in the ShinobiMaster Two-Candle Method playlist. For practice, check twenty past "
                     "breakouts: did the next candle retest, and did the tip break?",
                 show="Practice: retest? Tip broken?"),
            dict(say="Thanks for watching, and see you in lesson four.", show="See you in lesson four"),
        ]),
    ])


# B-55 charts.
# Zoomed sweep chart (base 25,000, scale 45): breakout O 25,010 H 25,026 L 25,008 C 25,024, retest O 25,024 H 25,025
# L 25,013 C 25,018, then O 25,018 H 25,029 L 25,016 C 25,027 breaks the tip (Stop B filled at 25,026), then a sweep
# candle O 25,027 H 25,028 L 25,012.5 C 25,020 (2 ticks under the retest low, 2 ticks above the 4-tick stop 25,012),
# then up to 25,042 (Stop B target 25,040 reached).
_SW = [(25006, 25011, 25005, 25010), (25010, 25026, 25008, 25024), (25024, 25025, 25013, 25018),
       (25018, 25029, 25016, 25027), (25027, 25028, 25012.5, 25020), (25020, 25033, 25019, 25031),
       (25031, 25042, 25029, 25040)]
_SW_PATH = _path(_SW, 25000.0, 45.0)


def _ys(p):
    return round((p - 25000.0) / 45.0, 5)


# Honest loss: _NQ up to the retest, then O 25,018 H 25,027 L 25,016 C 25,017 (breaks the tip: Stop B filled 25,026),
# then O 25,017 H 25,019 L 25,009 C 25,011 (hits Stop B 25,012), then O 25,011 H 25,013 L 25,004 C 25,006
# (hits Stop A 25,007), then O 25,006 H 25,008 L 25,001 C 25,003.
_LS = _NQ[:7] + [(25018, 25027, 25016, 25017), (25017, 25019, 25009, 25011), (25011, 25013, 25004, 25006),
                 (25006, 25008, 25001, 25003)]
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
             "the breakout candle's other wick, and the Stop B trade, with the stop beyond the retest candle's wick. "
             "Worked example numbers show 17 versus 14 points of risk, or $34 versus $28 on MNQ, plus a gold "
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
                          "another risks 28. The difference is where the entry and the stop go."),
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
            dict(say="The range is a zone of two or three side-by-side candles, in any colours. R is the highest wick, "
                     "S the lowest.", show="2-3 candle zone. R and S from the wicks."),
            dict(say="The breakout candle closes beyond the level with at least a quarter of its body outside.",
                 show="Breakout: 25%+ of the body outside"),
            dict(say="A Stop A trade enters at the close of a strong breakout, or at the wick tip of a weaker one.",
                 show="A: close (strong) or tip (weaker)"),
            dict(say="A Stop B trade waits for the next candle to retest the level, then enters when a later "
                     "candle breaks the breakout candle's wick tip.", show="B: retest, then a break of the tip"),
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
                      say="First, the stop beyond the breakout candle's other wick. Our worked example, with example "
                          "numbers, a strong breakout. For a buy, that's the breakout candle's low: 25,008."),
                 dict(upto=18, phase=2, step=1,
                      say="The stop goes 4 ticks, one point, below it: 25,007."),
                 dict(upto=18, phase=3, step=2,
                      say="On this strong breakout, the Stop A entry is the close, 25,024. On a weaker one, it would "
                          "be the wick tip, with the same stop."),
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
             panel=["Retest low", "Minus 4 ticks", "Entry 25,026", "Risk 14 points", "MNQ $28, NQ $280"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="text", x=_X(6), y=_yq(25009.5), text="LOW 25,013", size=19, phase=1),
                    dict(kind="hline", y=_yq(25012), x0=_X(6) - 1, label="STOP B 25,012", color="stop", phase=2),
                    dict(kind="hline", y=_yq(25026), x0=_X(5) - 1, label="ENTRY 25,026 (TIP)", color="entry",
                         phase=3),
                    dict(kind="hline", y=_yq(25040), x0=_X(5) - 1, label="TARGET 25,040", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=21, phase=1, step=0,
                      say="Now the stop beyond the retest wick. The retest candle's low is 25,013."),
                 dict(upto=21, phase=2, step=1,
                      say="The stop goes 4 ticks below it: 25,012."),
                 dict(upto=24, phase=3, step=2,
                      say="The Stop B entry is a buy stop at the breakout candle's tip, 25,026. Here the next "
                          "candle breaks it, so the trade is filled at 25,026."),
                 dict(upto=24, phase=4, step=3,
                      say="From 25,026 down to 25,012 is 14 points, which is 56 ticks."),
                 dict(upto=24, phase=5, step=4,
                      say="On MNQ that's 28 dollars per contract. On NQ, 280 dollars. The one-to-one target is "
                          "14 points up from the actual entry, at 25,040."),
                 dict(upto=30, phase=5, step=4,
                      say="The logic here: the retest showed buyers defending R. If price breaks below that "
                          "retest wick, the defence has failed."),
             ])),
        dict(id="a_vs_b", chapter="Stop A vs Stop B", kind="compare", fixed=True, heading="Stop A vs Stop B",
             cols=["", "Stop A trade", "Stop B trade"],
             rows=[["Entry", "25,024 (strong: the close)", "25,026 (breakout tip)"],
                   ["Stop", "25,007 (4 ticks under low)", "25,012 (4 ticks under retest)"],
                   ["Risk", "17 points = 68 ticks", "14 points = 56 ticks"],
                   ["Risk per MNQ", "$34", "$28"],
                   ["Risk per NQ", "$340", "$280"],
                   ["Target 1:1", "25,041", "25,040"]],
             segs=[
                 dict(rows=0, say="Here are the two trades side by side, with the same example numbers."),
                 dict(rows=1, say="Stop A enters this strong breakout at the close, 25,024. Stop B waits for the "
                                  "retest, then enters when price breaks the breakout tip, 25,026."),
                 dict(rows=2, say="Stop A sits 4 ticks below the breakout low, at 25,007. Stop B sits 4 ticks "
                                  "below the retest low, at 25,012."),
                 dict(rows=3, say="So Stop A risks 17 points, and Stop B risks 14. Stop B pays a slightly higher "
                                  "price, but its stop is much closer."),
                 dict(rows=4, say="On one MNQ contract, that's 34 dollars against 28."),
                 dict(rows=5, say="On one NQ contract, 340 dollars against 280."),
                 dict(rows=6, say="And because both use one-to-one from the actual entry, the targets differ: "
                                  "25,041 for Stop A, and 25,040 for Stop B. All before fees."),
             ]),
        dict(id="gold_sell", chapter="Gold SELL: both stops", kind="pattern", fixed=True, path=_GC_PATH,
             dir="bear",
             panel=["S 3,001.0", "Stop A 3,004.9", "Stop B 3,001.6", "A: 79 ticks", "B: 56 ticks"],
             marks=[dict(kind="hline", y=_ygb(3001.0), x0=_X(2) - 1.2, label="S 3,001.0", phase=1),
                    dict(kind="hline", y=_ygb(2997.0), x0=_X(5) - 1, label="A ENTRY 2,997.0", color="entry",
                         phase=2),
                    dict(kind="hline", y=_ygb(3004.9), x0=_X(5) - 1, label="STOP A 3,004.9", color="stop",
                         phase=2),
                    dict(kind="hline", y=_ygb(2996.0), x0=_X(6) - 1, label="B ENTRY 2,996.0", color="entry",
                         dashed=True, phase=3),
                    dict(kind="hline", y=_ygb(3001.6), x0=_X(6) - 1, label="STOP B 3,001.6", color="stop",
                         dashed=True, phase=3)],
             segs=_agg([
                 dict(upto=18, phase=1, step=0,
                      say="Now a sell, on gold, with example prices. The red breakout candle closed at 2,997, below "
                          "S at 3,001. For a sell, stops go above the wicks."),
                 dict(upto=18, phase=2, step=1,
                      say="Stop A: 57 percent of the body is below S, with a small lower wick, so it's strong. "
                          "Entry at the close, 2,997. The high is 3,004.5, plus 4 ticks, 40 cents, puts the stop at "
                          "3,004.9."),
                 dict(upto=24, phase=3, step=2,
                      say="Stop B: the retest candle's high is 3,001.2. Plus 4 ticks puts the stop at 3,001.6. The "
                          "entry is a sell stop at the breakout low, 2,996, filled when the next candle breaks it."),
                 dict(upto=24, phase=4, step=3,
                      say="Stop A risks 7.9 dollars per ounce, which is 79 ticks. That's 79 dollars on MGC, and "
                          "790 dollars on GC."),
                 dict(upto=30, phase=5, step=4,
                      say="Stop B risks 5.6 dollars per ounce, or 56 ticks. That's 56 dollars on MGC, and 560 "
                          "dollars on GC. Same idea as the buy, flipped."),
             ])),
        dict(id="tradeoffs", chapter="The trade-offs", kind="cards", fixed=True, heading="The trade-offs",
             segs=[
            dict(say="So is the smaller stop better? Not automatically. Each one gives something up.", show=None),
            dict(say="Stop A gives you a trade on every valid breakout, retest or not, and more room for price to "
                     "wiggle.", show="A: a trade every time, more room"),
            dict(say="But the risk is bigger, so each loss costs more, and the target is further away.",
                 show="A: bigger risk, further target"),
            dict(say="Stop B usually risks less, because its stop sits near the level. In our example, 14 points "
                     "against 17.", show="B: usually a smaller risk"),
            dict(say="But you only get a trade when the retest comes and the tip breaks, and a stop close to the "
                     "level can be hit by ordinary noise.", show="B: fewer trades, easier to tag"),
            dict(say="Some traders keep the dollar risk the same instead. With an example limit of 60 dollars a "
                     "trade, Stop A allows one MNQ contract, 34 dollars. Stop B allows two, 56 dollars. Even one "
                     "NQ would be too big for that limit. Size comes from the stop.",
                 show="$60 limit: A = 1 MNQ ($34)   B = 2 MNQ ($56)"),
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
             panel=["Retest low 25,013", "No-buffer stop", "4-tick stop", "Sweep to 25,012.5", "Target 25,040"],
             marks=[dict(kind="hline", y=_ys(25014), x0=-0.6, label="R 25,014", phase=1),
                    dict(kind="hline", y=_ys(25013), x0=_X(2) - 1, label="NO BUFFER 25,013", color="muted",
                         dashed=True, phase=2),
                    dict(kind="hline", y=_ys(25012), x0=_X(2) - 1, label="STOP B 25,012", color="stop", phase=3),
                    dict(kind="hline", y=_ys(25026), x0=_X(1) - 1, label="ENTRY 25,026", color="entry", phase=3),
                    dict(kind="text", x=_X(4) + 1.4, y=_ys(25009.2), text="SWEEP", color="accent", size=19,
                         phase=4),
                    dict(kind="hline", y=_ys(25040), x0=_X(1) - 1, label="TARGET 25,040", color="target",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=9, phase=1, step=0,
                      say="Here's a sweep, zoomed in. An illustrative example. The retest candle's low is 25,013, "
                          "just under R."),
                 dict(upto=9, phase=2, step=1,
                      say="Imagine a stop placed exactly at that low, 25,013, with no buffer."),
                 dict(upto=12, phase=3, step=2,
                      say="The Stop B rule puts it 4 ticks lower instead, at 25,012. The next candle breaks the "
                          "breakout tip, so the trade is filled at 25,026."),
                 dict(upto=15, phase=4, step=3,
                      say="Then a candle dips to 25,012.5. That's 2 ticks below the retest low, so the no-buffer "
                          "stop is hit. But it's 2 ticks above the 4-tick stop, so that one survives."),
                 dict(upto=21, phase=5, step=4,
                      say="Then price turns up and reaches the target at 25,040. Two ticks made the difference "
                          "here. On another day, the sweep could go further and hit both."),
             ])),
        dict(id="no_switch", chapter="Pick one. Never switch.", kind="cards", fixed=True,
             heading="Pick one. Never switch.", segs=[
                 dict(say="Now the rule that holds it all together.", show=None),
                 dict(say="You pick Stop A or Stop B before the trade. Not after you see what the next candle "
                          "does.", show="Choose A or B BEFORE the trade"),
                 dict(say="Once you're in, you never switch, and you never move the stop.",
                      show="Never switch. Never move the stop."),
                 dict(say="Here's why. Say you're in a Stop B trade at 25,026, and you get nervous and move the "
                          "stop out to Stop A's 25,007. Your planned 14 point loss just became 19 points.",
                      show="Widen B to A: 14 points becomes 19"),
                 dict(say="Or you're in a Stop A trade, a retest comes, and you tighten to Stop B. Now a normal "
                          "sweep can stop you out of a trade your plan was happy to hold.",
                      show="Tighten A to B: swept out early"),
                 dict(say="Switching turns a tested plan into a guess. Your test results only mean something if "
                          "you trade the same way every time.", show="Same rules every time"),
             ]),
        dict(id="loss", chapter="An honest loss", kind="pattern", fixed=True, path=_LS_PATH,
             panel=["Stop B trade", "Entry 25,026", "Falls to 25,009", "B: minus 14 points", "A hit too"],
             marks=[dict(kind="hline", y=_yq(25014), x0=_X(2) - 1.2, label="R 25,014", phase=1),
                    dict(kind="hline", y=_yq(25026), x0=_X(5) - 1, label="ENTRY 25,026", color="entry", phase=1),
                    dict(kind="hline", y=_yq(25012), x0=_X(6) - 1, label="STOP B 25,012", color="stop", phase=1),
                    dict(kind="hline", y=_yq(25007), x0=_X(5) - 1, label="STOP A 25,007", color="stop",
                         dashed=True, phase=5)],
             segs=_agg([
                 dict(upto=24, phase=1, step=0,
                      say="Now an honest loss, because stops exist for a reason. The same Stop B trade: the next "
                          "candle breaks the tip, so you're filled at 25,026, with the stop at 25,012."),
                 dict(upto=24, phase=2, step=1,
                      say="Everything followed the rules. A valid range, a 71 percent breakout, a retest that "
                          "closed back above R, and a break of the tip."),
                 dict(upto=27, phase=3, step=2,
                      say="But the next candle falls to 25,009, through the stop at 25,012."),
                 dict(upto=27, phase=4, step=3,
                      say="The trade loses 14 points. That's 28 dollars on MNQ, or 280 on NQ, plus fees. In a fast "
                          "market, a stop order can also fill a little worse than the stop price. That's called "
                          "slippage."),
                 dict(upto=33, phase=5, step=4,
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
                 dict(text="A Stop B trade risks 14 points on one MNQ contract. Dollar risk?",
                      options=["$14", "$28", "$280"], answer=1, tag="MNQ: $2 A POINT"),
                 dict(text="You're in a Stop A trade and a retest comes. Switch to Stop B?",
                      options=["Yes, tighter is better", "No, never switch", "Only if it's green"],
                      answer=1, tag="NEVER SWITCH"),
             ],
             segs=(_q(0, "Quiz time. Question one, with example numbers. On an NQ buy, the breakout candle's low is "
                         "25,008, and you use a 4-tick buffer. Where is Stop A? A, 25,007. B, 25,004. Or C, "
                         "25,007.75.",
                      "The answer is A, 25,007.",
                      "One NQ tick is 0.25 points, so 4 ticks is one full point. 25,008 minus 1 is 25,007.") +
                   _q(1, "Question two. A Stop B trade risks 14 points on one MNQ contract. What's the dollar "
                         "risk? A, 14 dollars. B, 28 dollars. Or C, 280 dollars.",
                      "The answer is B, 28 dollars.",
                      "MNQ is worth 2 dollars per point, so 14 points is 28 dollars, before fees. 280 dollars would "
                      "be one NQ contract.") +
                   _q(2, "Question three. You're in a Stop A trade, and a retest comes. Should you switch to Stop B? "
                         "A, yes, tighter is better. B, no, never switch. Or C, only if the retest is green.",
                      "The answer is B, never switch.",
                      "You pick A or B before the trade and keep it. Switching mid-trade changes the risk you "
                      "planned and makes your testing meaningless.")),
             ),
        dict(id="summary", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
            dict(say="Let's recap lesson four.", show=None),
            dict(say="Stop A goes 3 to 5 ticks beyond the breakout candle's other wick. Stop B goes 3 to 5 ticks "
                     "beyond the retest candle's wick.", show="A: breakout wick   B: retest wick"),
            dict(say="In the worked example, that's 17 points against 14, or 34 dollars against 28 on MNQ.",
                 show="17 vs 14 points   MNQ $34 vs $28"),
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
