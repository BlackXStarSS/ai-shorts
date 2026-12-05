"""lessons_part_a12.py - A-59 to A-64 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

SMART = "Smart Money & Order Flow"
BEYOND = "Markets Beyond the Chart"

# ---------------------------------------------------------------- diagram helpers
# Volume profiles and TPO (market profile) letters are drawn on a pattern scene with NO candles (upto=0):
# zone marks = sideways volume bars, text marks = prices, volumes and TPO letters.
# The path only sets the picture size (30 slots wide, x from -1 to 35).
_FLAT = [[0, 0.45], [29, 0.55]]


def _vp(levels, vols, yf, half, scale, colors=None, phase=1, until=None, x0=2.4):
    """Sideways volume bars (zone marks). colors: {price: colour}, default muted."""
    out = []
    for p, v in zip(levels, vols):
        y = yf(p)
        m = dict(kind="zone", y0=round(y - half, 4), y1=round(y + half, 4), x0=x0, x1=round(x0 + v * scale, 3),
                 color=(colors or {}).get(p, "muted"), phase=phase)
        if until:
            m["until"] = until
        out.append(m)
    return out


def _vp_text(levels, vols, yf, scale, x0=2.4, numbers=True, phase=1):
    """Price labels on the left, and the volume number at the end of each bar."""
    out = []
    for p, v in zip(levels, vols):
        y = yf(p)
        out.append(dict(kind="text", x=0.9, y=y, text=str(p), color="muted", size=21, phase=phase))
        if numbers:
            out.append(dict(kind="text", x=round(x0 + v * scale + 0.5, 3), y=y, text=str(v), color="text", size=21,
                            ha="left", phase=phase))
    return out


def _tpo(rows, yf, phases, colors=None, x0=3.6, dx=2.0, size=24):
    """TPO letters, collapsed to the left of each price row. rows: {price: "ABD"}, phases: {letter: phase}."""
    out = []
    for p, letters in rows.items():
        out.append(dict(kind="text", x=0.9, y=yf(p), text=str(p), color="muted", size=21, phase=1))
        for i, ch in enumerate(letters):
            out.append(dict(kind="text", x=round(x0 + i * dx, 2), y=yf(p), text=ch,
                            color=(colors or {}).get(ch, "text"), size=size, phase=phases[ch]))
    return out


# ---------------------------------------------------------------- A-59 shapes
# Session chart: rotation in a band 0.46-0.56 (candles 3-22), a fast 2-candle jump to 0.72 (candle 24),
# then a new area 0.66-0.72.
_SESS_PATH = [[0, 0.40], [3, 0.52], [5, 0.46], [8, 0.55], [10, 0.47], [13, 0.56], [15, 0.48], [18, 0.54], [20, 0.50],
              [22, 0.53], [24, 0.72], [26, 0.66], [29, 0.70]]
# Volume at price, example numbers: rows 101-106, total 200. 104 = 60 = 30% (the busiest row).
_L6 = [106, 105, 104, 103, 102, 101]
_V6 = [10, 30, 60, 50, 30, 20]


def _y6(p):
    return round(0.22 + (p - 101) * 0.11, 4)


_VP6_BASE = _vp_text(_L6, _V6, _y6, 0.33)
_VP6_MARKS = (_VP6_BASE + _vp(_L6, _V6, _y6, 0.045, 0.33, until=2) +
              _vp(_L6, _V6, _y6, 0.045, 0.33, colors={104: "accent"}, phase=2) +
              [dict(kind="text", x=29, y=_y6(104), text="MOST VOLUME", color="accent", size=22, phase=2),
               dict(kind="text", x=29, y=_y6(106), text="LITTLE TRADING", color="muted", size=22, phase=3),
               dict(kind="text", x=29, y=_y6(101), text="LITTLE TRADING", color="muted", size=22, phase=3)])
# TPO letters, four 30-minute periods: A 102-105, B 103-106, C 101-104, D 104-105.
# Counts: 106:1, 105:3, 104:4, 103:3, 102:2, 101:1 = 14 letters. Most time = 104.
_TPO6_ROWS = {106: "B", 105: "ABD", 104: "ABCD", 103: "ABC", 102: "AC", 101: "C"}
_TPO6_MARKS = (_tpo(_TPO6_ROWS, _y6, dict(A=1, B=2, C=3, D=4)) +
               [dict(kind="text", x=22, y=0.77, text="A: 102 to 105", color="muted", size=21, ha="left", phase=1),
                dict(kind="text", x=22, y=0.66, text="B: 103 to 106", color="muted", size=21, ha="left", phase=2),
                dict(kind="text", x=22, y=0.55, text="C: 101 to 104", color="muted", size=21, ha="left", phase=3),
                dict(kind="text", x=22, y=0.44, text="D: 104 to 105", color="muted", size=21, ha="left", phase=4)] +
               [dict(kind="text", x=13, y=_y6(p), text=str(len(s)), color="accent", size=22, phase=5)
                for p, s in _TPO6_ROWS.items()] +
               [dict(kind="zone", y0=round(_y6(104) - 0.045, 4), y1=round(_y6(104) + 0.045, 4), x0=2.6, x1=14.2,
                     color="accent", phase=6),
                dict(kind="text", x=17.5, y=_y6(104), text="MOST TIME", color="accent", size=22, phase=6)])

# ---------------------------------------------------------------- A-60 shapes
# 9-row profile, example numbers, total 100: POC 104 (24). Value area (one row at a time):
# 24 -> +103 (18) = 42 -> +105 (16) = 58 -> +102 (12) = 70 = 70%. VA = 102 to 105.
_L9 = [108, 107, 106, 105, 104, 103, 102, 101, 100]
_V9 = [2, 5, 10, 16, 24, 18, 12, 8, 5]


def _y9(p):
    return round(0.18 + (p - 100) * 0.08, 4)


_VA_COL = {105: "level", 103: "level", 102: "level", 104: "accent"}
_VP9_BASE = _vp_text(_L9, _V9, _y9, 0.85, x0=2.4)
_VP9_MARKS = (_VP9_BASE + _vp(_L9, _V9, _y9, 0.034, 0.85, until=2) +
              _vp(_L9, _V9, _y9, 0.034, 0.85, colors={104: "accent"}, phase=2, until=3) +
              _vp(_L9, _V9, _y9, 0.034, 0.85, colors=_VA_COL, phase=3) +
              [dict(kind="text", x=29.5, y=_y9(104), text="POC 104", color="accent", size=22, phase=2),
               dict(kind="text", x=29.5, y=_y9(105), text="VAH 105", color="level", size=22, phase=4),
               dict(kind="text", x=29.5, y=_y9(102), text="VAL 102", color="level", size=22, phase=4),
               dict(kind="text", x=29.5, y=_y9(107), text="70 OF 100", color="level", size=22, phase=5)])
# Double distribution for volume nodes: HVN 102 (18) and 106 (15), LVN 104 (3).
_VN = [4, 11, 15, 10, 3, 9, 18, 12, 5]
_VN_BASE = _vp_text(_L9, _VN, _y9, 0.85, x0=2.4)
_VN_MARKS = (_VN_BASE + _vp(_L9, _VN, _y9, 0.034, 0.85, until=2) +
             _vp(_L9, _VN, _y9, 0.034, 0.85, colors={102: "up", 106: "up"}, phase=2, until=3) +
             _vp(_L9, _VN, _y9, 0.034, 0.85, colors={102: "up", 106: "up", 104: "down"}, phase=3) +
             [dict(kind="text", x=28.5, y=_y9(106), text="HVN", color="up", size=22, phase=2),
              dict(kind="text", x=28.5, y=_y9(102), text="HVN (POC)", color="up", size=22, phase=2),
              dict(kind="text", x=28.5, y=_y9(104), text="LVN", color="down", size=22, phase=3)])
# A level plan for the next day: VAH 105 = 0.60, POC 104 = 0.52, VAL 102 = 0.36 (y = 0.20 + (P - 100) * 0.08).
# Opens inside value (0.55), VAL area holds twice (lows 0.37 at 9, 0.365 at 13), rotates up to 0.59 at 23.
_PLAN_PATH = [[0, 0.55], [3, 0.58], [6, 0.47], [9, 0.37], [11, 0.43], [13, 0.365], [17, 0.50], [19, 0.47],
              [23, 0.59], [26, 0.55], [29, 0.58]]
_PLAN_LINES = [dict(kind="hline", y=0.60, label="VAH 105", dashed=True, phase=1),
               dict(kind="hline", y=0.52, label="POC 104", color="accent", phase=1),
               dict(kind="hline", y=0.36, label="VAL 102", dashed=True, phase=1)]
# Failure: a buy near VAL (0.40) with a stop at 0.32; price breaks VAL, low 0.30 at candle 14 hits the stop.
_FAIL60_PATH = [[0, 0.55], [3, 0.58], [6, 0.47], [9, 0.37], [11, 0.43], [14, 0.30], [16, 0.33], [19, 0.24],
                [22, 0.28], [25, 0.20], [28, 0.23]]

# ---------------------------------------------------------------- A-61 shapes
# TPO day: A 100-103, B 102-104, C 104-108 (fast), D 107-109, E 107-109. 18 letters.
# Singles inside the profile: 105, 106 (only C). Buying tail: 100, 101 (only A). IB (A + B) = 100 to 104.
_TPO10_ROWS = {109: "DE", 108: "CDE", 107: "CDE", 106: "C", 105: "C", 104: "BC", 103: "AB", 102: "AB", 101: "A",
               100: "A"}


def _y10(p):
    return round(0.14 + (p - 100) * 0.075, 4)


_LEG10 = [("A: 100 to 103", 0.78, 1), ("B: 102 to 104", 0.68, 2), ("C: 104 to 108", 0.58, 3),
          ("D: 107 to 109", 0.48, 4), ("E: 107 to 109", 0.38, 5)]
_TPO10_MARKS = (_tpo(_TPO10_ROWS, _y10, dict(A=1, B=2, C=3, D=4, E=5)) +
                [dict(kind="text", x=22, y=y, text=t, color="muted", size=21, ha="left", phase=ph)
                 for t, y, ph in _LEG10] +
                [dict(kind="zone", y0=0.48, y1=0.625, x0=2.6, x1=4.8, color="accent", phase=6),
                 dict(kind="text", x=12, y=0.5525, text="SINGLE PRINTS", color="accent", size=22, phase=6),
                 dict(kind="zone", y0=0.105, y1=0.25, x0=2.6, x1=4.8, color="up", phase=7),
                 dict(kind="text", x=12, y=0.1775, text="BUYING TAIL", color="up", size=22, phase=7)])
_TPO10_IB = (_tpo(_TPO10_ROWS, _y10, dict(A=1, B=1, C=1, D=1, E=1)) +
             [dict(kind="text", x=22, y=y, text=t, color="muted", size=21, ha="left", phase=1) for t, y, _ in _LEG10] +
             [dict(kind="zone", y0=0.105, y1=0.475, x0=2.6, x1=6.8, color="level", phase=2),
              dict(kind="text", x=14, y=0.29, text="IB = A + B", color="level", size=22, phase=2),
              dict(kind="text", x=14, y=0.22, text="100 TO 104", color="level", size=22, phase=3),
              dict(kind="text", x=14, y=0.6275, text="RANGE EXTENSION", color="up", size=22, phase=4)])
# IB on 5-minute candles: first hour = candles 0-11 (high 0.55 at 2, low 0.40 at 8), then a range extension up
# (pullback low 0.58 at 16 holds above the IB high), to 0.80.
_IB_PATH = [[0, 0.47], [2, 0.55], [4, 0.42], [6, 0.53], [8, 0.40], [10, 0.50], [11, 0.48], [14, 0.62], [16, 0.58],
            [19, 0.72], [21, 0.68], [24, 0.80], [27, 0.76], [29, 0.79]]
_IB_ZONE = dict(kind="zone", y0=0.40, y1=0.55, x0=-0.5, x1=11.5, label="FIRST HOUR = IB", color="level", phase=1)
# Failed extension: high 0.60 at candle 13, back inside the IB by candle 15, down to the IB low and below.
_IBF_PATH = [[0, 0.47], [2, 0.55], [4, 0.42], [6, 0.53], [8, 0.40], [10, 0.50], [11, 0.49], [13, 0.60], [15, 0.52],
             [17, 0.45], [20, 0.41], [22, 0.47], [25, 0.37], [28, 0.35]]

# ---------------------------------------------------------------- A-62 shapes
# VAH = 0.60. Rejection: spike high 0.66 at 13, back inside at 14 (low 0.55).
_REJ_PATH = [[0, 0.42], [3, 0.50], [5, 0.46], [8, 0.56], [10, 0.52], [12, 0.58], [13, 0.66], [14, 0.55], [16, 0.57],
             [19, 0.47], [22, 0.50], [25, 0.42]]
_REJ_MARKS = [dict(kind="hline", y=0.60, label="VAH", dashed=True, phase=1),
              dict(kind="arrow", at=13, where="high", text="POKES ABOVE", dx=-5, dy=0.06, color="accent", phase=2),
              dict(kind="arrow", at=14, where="low", text="BACK INSIDE", dx=-5, dy=0.20, color="down", phase=3)]
# Acceptance: above VAH from candle 12; pullback lows 0.62, 0.63, 0.64 all stay above 0.60.
_ACC_PATH = [[0, 0.42], [3, 0.50], [5, 0.46], [8, 0.56], [10, 0.52], [12, 0.64], [14, 0.62], [16, 0.67], [18, 0.63],
             [20, 0.68], [22, 0.64], [25, 0.74], [28, 0.70], [30, 0.78]]
# Rotation inside value: VAH 0.62, POC 0.50, VAL 0.38.
_ROT_PATH = [[0, 0.50], [3, 0.61], [6, 0.52], [9, 0.39], [12, 0.48], [15, 0.62], [18, 0.51], [21, 0.385], [24, 0.50],
             [27, 0.61], [29, 0.56]]
# Worked plan: y = 0.60 + (P - 105) * 0.10. VAH 105.00 = 0.60, rejection high 105.60 = 0.66, sell 104.80 = 0.58,
# stop 105.80 = 0.68, POC 104.00 = 0.50, VAL 102.00 = 0.30. Low 0.49 at candle 19 reaches the POC; later low 0.44
# (103.40) stays above the VAL.
_WP_PATH = [[0, 0.42], [3, 0.50], [5, 0.46], [8, 0.56], [10, 0.52], [12, 0.58], [13, 0.66], [14, 0.55], [16, 0.57],
            [19, 0.49], [22, 0.53], [25, 0.44], [28, 0.47]]
# Failure: looks like a rejection (back to 0.57), then price returns above and the 0.68 stop is hit (0.70 at 20).
_RF_PATH = [[0, 0.42], [3, 0.50], [5, 0.46], [8, 0.56], [10, 0.52], [12, 0.58], [13, 0.66], [14, 0.57], [16, 0.64],
            [18, 0.62], [20, 0.70], [22, 0.66], [25, 0.76]]

# ---------------------------------------------------------------- A-63 shapes
# Planned support 0.40. Price falls into it (low 0.405 at 14), a higher low 0.415 at 17, then rises.
# Buy 0.45, stop 0.38 (0.07 risk), 2R target 0.59 - reached (0.62 at 26); pullback low 0.49 at 22 stays above the stop.
_CONF_PATH = [[0, 0.70], [3, 0.62], [5, 0.66], [9, 0.48], [11, 0.52], [14, 0.405], [16, 0.44], [17, 0.415],
              [20, 0.52], [22, 0.49], [26, 0.62], [29, 0.60]]
# Failure: same arrival, buy 0.45, then a low of 0.35 at candle 20 hits the 0.38 stop.
_OFF_PATH = [[0, 0.70], [3, 0.62], [5, 0.66], [9, 0.48], [11, 0.52], [14, 0.405], [16, 0.46], [18, 0.43], [20, 0.35],
             [23, 0.30], [26, 0.34], [29, 0.27]]

# ---------------------------------------------------------------- A-64 shapes (VSA)
# No demand: a rally, then candle 14 = narrow UP bar (0.66 -> 0.675, range <= 0.02) on low volume, then a fall.
_ND_PATH = [[0, 0.30], [3, 0.42], [5, 0.38], [8, 0.55], [10, 0.51], [13, 0.66], [14, 0.675], [15, 0.68], [17, 0.62],
            [20, 0.54], [22, 0.57], [25, 0.45]]
_ND_VOL = [[11, 1.3], [12, 1.3], [13, 1.4], [14, 0.3]]
_ND_MARKS = [dict(kind="arrow", at=14, where="high", text="NO DEMAND?", dx=4.5, dy=0.06, color="accent", phase=2)]
# No supply: a pullback in an uptrend, candle 12 = narrow DOWN bar (0.50 -> 0.488) on low volume, then a rise.
_NS_PATH = [[0, 0.30], [3, 0.45], [5, 0.40], [8, 0.62], [11, 0.50], [12, 0.488], [13, 0.48], [16, 0.62], [19, 0.58],
            [22, 0.72], [25, 0.68], [27, 0.76]]
_NS_VOL = [[9, 1.3], [10, 1.3], [12, 0.3]]
# Stopping volume: a fall, very high volume at the low (candles 14-16, low 0.25 at 15), a low-volume test at 18
# (low 0.33, above 0.25), then a rise.
_SV_PATH = [[0, 0.75], [3, 0.66], [5, 0.70], [9, 0.50], [11, 0.54], [14, 0.36], [15, 0.25], [16, 0.38], [18, 0.33],
            [21, 0.45], [23, 0.40], [26, 0.52], [29, 0.50]]
_SV_VOL = [[14, 1.6], [15, 3.0], [16, 2.4], [18, 0.35]]

LESSONS = {
    # ------------------------------------------------------------------ A-59  (topics 374, 375)
    "a59_volume_profile_market_profile": dict(
        code="A-59", track="A", topics=[374, 375], playlist=SMART,
        title="Volume Profile and Market Profile",
        titles=["Volume Profile and Market Profile Explained for Beginners (With a Worked Example)",
                "What Is a Volume Profile? Market Profile and TPO Letters, Simply Explained",
                "Volume at Price vs Time at Price: Volume Profile and Market Profile (Full Lesson)"],
        thumb=("VOLUME", "PROFILE", "EXPLAINED"), thumb_tag="SMART MONEY 17",
        thumb_setup="chop_filter", panel_tag="SMART MONEY\nlesson 17",
        level="Smart Money & Order Flow - lesson 17", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("Kagels Trading - Market Profile, TPO charts and value area",
                  "https://kagels-trading.com/blog/market-profile/"),
                 ("CrossTrade - Market Profile and TPO", "https://crosstrade.io/learn/technical-indicators/market-profile-tpo"),
                 ("TradingView - Session Volume Profile script notes (value area method)",
                  "https://www.tradingview.com/script/niaUzHtv/")],
        extra_tags=["volume profile", "market profile", "tpo chart", "volume at price", "volume profile explained",
                    "market profile for beginners", "time price opportunity", "order flow trading",
                    "auction market theory"],
        hashtags=["#volumeprofile", "#marketprofile", "#orderflow", "#daytrading"],
        summary=("Lesson 17 of Smart Money & Order Flow at the ShinobiMaster Trading Academy. Learn the difference "
                 "between volume over time and volume at price, build a small volume profile by hand from example "
                 "numbers, then see how market profile prints TPO letters to measure time at each price. Compare "
                 "the two tools, read the shape of a profile, and learn the settings and data limits that change "
                 "what you see. Illustrative examples only. Not financial advice."),
        objectives=["Volume over time vs volume at price",
                    "How a volume profile is built, with example numbers",
                    "Market profile and TPO letters, step by step",
                    "Volume profile vs market profile, side by side",
                    "Reading the shape of a profile",
                    "Settings, honest limits, a practice routine and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="AN EXAMPLE PRICE CHART", path=_SESS_PATH,
                 noise=0.012, volume=True, marks=[],
                 segs=[
                     dict(upto=12, phase=1,
                          say="A normal chart tells you when price traded, one candle after another. It doesn't "
                              "tell you where most of the trading actually happened."),
                     dict(upto=24, phase=1,
                          say="Look at this illustrative example. For most of the session, price rotates in the "
                              "same band. Then it jumps away in just a couple of candles."),
                     dict(upto=30, phase=1,
                          say="Welcome back to Smart Money and Order Flow. In this lesson you'll learn two tools "
                              "that turn the chart on its side and show where the market did its business: the "
                              "volume profile and the market profile."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the difference between volume over time, which you already know, and volume at "
                         "price.", show="Volume over time vs volume at price"),
                dict(say="Then how a volume profile is built, with a small table of example numbers.",
                     show="Building a profile, with example numbers"),
                dict(say="Next, market profile: the letters, called TPOs, that measure time at each price.",
                     show="Market profile and TPO letters"),
                dict(say="Then the two tools side by side, and how to read the shape of a profile.",
                     show="Side by side, and reading the shape"),
                dict(say="And finally, the settings that change the picture, honest limits, a practice routine, "
                         "and a quiz.", show="Settings, limits, practice, and a quiz"),
            ]),
            dict(id="sideways", chapter="Over time vs at price", kind="cards", heading="Over time vs at price",
                 segs=[
                     dict(say="Let's start with the volume you already know.", show=None),
                     dict(say="Normal volume bars sit under the chart. Each bar shows how much traded during one "
                              "candle, one slice of time.", show="Volume bars: how much traded in each candle"),
                     dict(say="They answer one question: when was the market busy? Busy after the open, quiet "
                              "at lunch, and so on.", show="They answer: WHEN was it busy?"),
                     dict(say="A volume profile adds up the same trades in a different way. It shows how much "
                              "traded at each price, no matter when it happened.",
                          show="Volume profile: how much traded at each PRICE"),
                     dict(say="So it's drawn sideways. Price runs up the side, and each horizontal bar shows the "
                              "volume traded at that price.", show="Drawn sideways: one bar per price row"),
                     dict(say="Market profile asks a related question: how much time did the market spend at each "
                              "price? We'll get to that in a moment.",
                          show="Market profile: how much TIME at each price"),
                 ]),
            dict(id="build", chapter="Building a profile", kind="flow", heading="How a volume profile is built",
                 nodes=[("Pick range", "Session, week or swing"), ("Split rows", "Price rows, same size"),
                        ("Add volume", "Volume in each row"), ("Draw bars", "One bar per row"),
                        ("Read it", "Long or short bars")],
                 segs=[
                     dict(upto=0, say="Here's how a volume profile is built. First, you pick the stretch of data "
                                      "to measure. It can be one session, a whole week, or one swing that you "
                                      "select."),
                     dict(upto=1, say="Second, the price range is split into rows of the same size. A row might be "
                                      "one tick, one point, or a few points tall. Your platform picks a size, and "
                                      "you can usually change it."),
                     dict(upto=2, say="Third, every trade is added to the row where it happened. Buying or selling "
                                      "doesn't matter here. It's simply the total number of shares or contracts "
                                      "traded at that price."),
                     dict(upto=3, say="Fourth, each row's total becomes a horizontal bar. The more volume, the "
                                      "longer the bar."),
                     dict(upto=4, say="And fifth, you read the shape: where the bars are long, and where they're "
                                      "short. Your platform does all of this in a split second, but knowing the "
                                      "steps helps you understand what you're looking at."),
                 ]),
            dict(id="table", chapter="Volume at price, by hand", kind="compare", fixed=True,
                 heading="Volume at price (example numbers)",
                 cols=["Price row", "Volume traded", "Share of the total"],
                 rows=[["106", "10", "5%"], ["105", "30", "15%"], ["104", "60", "30%"], ["103", "50", "25%"],
                       ["102", "30", "15%"], ["101", "20", "10%"]],
                 segs=[
                     dict(rows=0, say="Let's build one by hand. These are example numbers for one made-up session, "
                                      "with prices split into one-point rows from 101 up to 106."),
                     dict(rows=1, say="At 106, the top row, only 10 contracts traded. The whole session traded 200, "
                                      "so that's 5 percent."),
                     dict(rows=2, say="At 105, 30 contracts traded, or 15 percent."),
                     dict(rows=3, say="At 104, 60 contracts. That's 30 percent of all the volume, the biggest row "
                                      "by far."),
                     dict(rows=4, say="At 103, 50 contracts, or 25 percent."),
                     dict(rows=5, say="At 102, 30 contracts, another 15 percent."),
                     dict(rows=6, say="And at 101, the bottom row, 20 contracts, or 10 percent. Check the maths: "
                                      "10, 30, 60, 50, 30 and 20 add up to 200 contracts."),
                 ]),
            dict(id="drawn", chapter="The profile, drawn", kind="pattern", fixed=True, heading="THE SAME TABLE AS A PROFILE",
                 path=_FLAT, marks=_VP6_MARKS,
                 segs=[
                     dict(upto=0, phase=1,
                          say="Here's the same table drawn as a volume profile. Each bar is one price row, and its "
                              "length is the volume traded there. It's an illustrative example with made-up "
                              "numbers."),
                     dict(upto=0, phase=2,
                          say="The longest bar is at 104, with 60 of the 200 contracts. That's where the most "
                              "business was done in this session. In the next lesson you'll see that it has a "
                              "special name."),
                     dict(upto=0, phase=3,
                          say="The short bars at the top and the bottom show prices where little trading happened. "
                              "Price visited them, but the market didn't stay there or trade much."),
                     dict(upto=0, phase=3,
                          say="Long bars and short bars are the whole language of a profile. Long means busy. Short "
                              "means quiet."),
                 ]),
            dict(id="mp", chapter="Market profile and TPOs", kind="cards", fixed=True,
                 heading="Market profile and TPOs", segs=[
                     dict(say="Now the second tool, market profile.", show=None),
                     dict(say="Market profile was developed by Peter Steidlmayer at the Chicago Board of Trade, in "
                              "the 1980s.", show="Developed at the Chicago Board of Trade, 1980s"),
                     dict(say="It splits the session into time periods, usually 30 minutes each, and gives every "
                              "period a letter: A for the first, B for the second, and so on.",
                          show="30-minute periods, each with a letter: A, B, C..."),
                     dict(say="In each period, its letter is printed at every price that traded during that period. "
                              "Each letter is called a TPO, short for time price opportunity.",
                          show="TPO = time price opportunity = one letter"),
                     dict(say="Stack the letters up sideways and you get a shape, just like a volume profile. But "
                              "this shape measures time at price, not volume.",
                          show="The letters stack into a shape: TIME at price"),
                     dict(say="Most platforms let you change the period length. 30 minutes is the classic setting, "
                              "and the one we'll use in these lessons.", show="Period length is a setting"),
                 ]),
            dict(id="tpo", chapter="Building TPO letters", kind="pattern", fixed=True, heading="TPO LETTERS (EXAMPLE)",
                 path=_FLAT, marks=_TPO6_MARKS,
                 segs=[
                     dict(upto=0, phase=1,
                          say="Here's a tiny example with four 30-minute periods, using example prices. Period A "
                              "trades from 102 up to 105, so an A is printed at 102, 103, 104 and 105."),
                     dict(upto=0, phase=2,
                          say="Period B trades from 103 up to 106. Its letters go into each of those rows, next to "
                              "the A's."),
                     dict(upto=0, phase=3, say="Period C trades lower, from 101 to 104."),
                     dict(upto=0, phase=4, say="And period D only trades between 104 and 105."),
                     dict(upto=0, phase=5,
                          say="Now count the letters in each row. 104 has four. 103 and 105 have three each. 102 "
                              "has two, and 101 and 106 have one each. That's 14 letters in total."),
                     dict(upto=0, phase=6,
                          say="So the market spent the most time at 104. In our volume example, the busiest row was "
                              "also 104. Real sessions often line up like that, but not always."),
                 ]),
            dict(id="vs", chapter="Volume vs market profile", kind="compare", heading="Volume profile vs market profile",
                 cols=["", "Volume profile", "Market profile (TPO)"],
                 rows=[["Measures", "Volume traded at each price", "Time spent at each price"],
                       ["Built from", "The size of every trade", "Letters, one per time period"],
                       ["Needs", "Good volume data", "Only prices and times"],
                       ["Busiest price", "The row with most volume", "The row with most letters"],
                       ["Shows well", "Where size changed hands", "How the day unfolded"]],
                 segs=[
                     dict(rows=0, say="Let's put the two tools side by side."),
                     dict(rows=1, say="Volume profile measures how much traded at each price. Market profile "
                                      "measures how much time the market spent at each price."),
                     dict(rows=2, say="Volume profile is built from the size of every trade. Market profile is "
                                      "built from letters, one for each time period."),
                     dict(rows=3, say="That matters in some markets. Volume profile needs good volume data. Market "
                                      "profile only needs prices and times, so it still works where volume data "
                                      "is weak."),
                     dict(rows=4, say="Both have a busiest price: the row with the most volume, or the row with the "
                                      "most letters."),
                     dict(rows=5, say="And they tell slightly different stories. Volume shows where the most size "
                                      "changed hands. The letters also show the order of the day, which period went "
                                      "where."),
                     dict(rows=5, say="Some traders use both together, and many use only one. Neither is better in "
                                      "every market."),
                 ]),
            dict(id="shape", chapter="Reading the shape", kind="cards", heading="Reading the shape", segs=[
                dict(say="The shape of a profile gives you a quick summary of the session.", show=None),
                dict(say="A fat, rounded shape, wide in the middle and thin at both ends, is often called a bell "
                         "or D shape. It suggests balance: buyers and sellers mostly agreed on a fair area.",
                     show="Fat middle, thin ends: balance"),
                dict(say="A long, thin profile with no fat middle suggests a trending session. Price kept moving "
                         "and didn't stay anywhere for long.", show="Long and thin: a trending session"),
                dict(say="A shape that's fat at the top and thin below looks like the letter P. Fat at the bottom, "
                         "it looks like a small b. Most of the business was done at one end.",
                     show="P shape or b shape: business at one end"),
                dict(say="Two fat areas with a thin gap between them is called a double distribution. The market "
                         "accepted one area, moved quickly, then accepted another.",
                     show="Two fat areas: a double distribution"),
                dict(say="These are descriptions, not signals. A shape tells you what happened. It doesn't tell "
                         "you what happens next.", show="Descriptions, not signals"),
            ]),
            dict(id="onchart", chapter="Profiles on a price chart", kind="pattern", heading="AN EXAMPLE SESSION",
                 path=_SESS_PATH, noise=0.012,
                 marks=[dict(kind="zone", y0=0.45, y1=0.57, x0=2.5, x1=22.5, label="MOST TRADING HERE",
                             color="level", phase=2),
                        dict(kind="arrow", at=23, where="high", text="FAST: LITTLE TRADING", dx=-6, dy=0.20,
                             color="accent", phase=3),
                        dict(kind="zone", y0=0.64, y1=0.74, x0=23.5, x1=29.5, label="NEW AREA?", color="up",
                             phase=4)],
                 segs=[
                     dict(upto=24, phase=1,
                          say="Now back to a normal price chart, an illustrative example. You can often see where a "
                              "session spent its time even before you load a profile."),
                     dict(upto=24, phase=2,
                          say="For most of the session, the candles overlap inside this band. A volume profile of "
                              "this day would have its long bars here."),
                     dict(upto=26, phase=3,
                          say="Then price jumps up in two quick candles. A profile would show only short bars at "
                              "those prices, because the market moved through them without trading much."),
                     dict(upto=30, phase=4,
                          say="After the jump, price starts building a new area higher up. If it stays there, the "
                              "profile's bars will start to grow at the new prices too."),
                 ]),
            dict(id="settings", chapter="Settings change it", kind="cards", heading="Settings change the picture",
                 segs=[
                     dict(say="Before you trust any profile, check its settings.", show=None),
                     dict(say="The range. A session profile covers one day. A composite profile covers many days. "
                              "A fixed range profile covers only the candles you select.",
                          show="Range: session, composite or fixed range"),
                     dict(say="The row size. Wide rows give a smooth shape. Tiny rows can give a jagged one, full "
                              "of small peaks and gaps that mean very little.",
                          show="Row size: wide = smooth, tiny = jagged"),
                     dict(say="The session hours. For futures, a profile that includes the overnight hours can look "
                              "very different from one that covers only the day session.",
                          show="Session hours: overnight included or not?"),
                     dict(say="And the data itself. Where your volume comes from changes the profile. We'll come "
                              "back to that in the limits chapter.", show="Data: where does the volume come from?"),
                     dict(say="Write your settings down, and keep them the same whenever you study past charts.",
                          show="Write settings down. Keep them the same."),
                 ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="Honest limits", segs=[
                dict(say="Now the honest part.", show=None),
                dict(say="A profile is history. It shows where trading happened, not where price will go next.",
                     show="History, not a forecast"),
                dict(say="Volume data isn't equal everywhere. Futures trade on one exchange, so their volume is "
                         "fairly complete. Stocks trade on many venues, and spot forex has no central exchange at "
                         "all.", show="Volume data quality differs by market"),
                dict(say="On spot forex, many platforms show tick volume, which counts price changes, not real "
                         "volume. That's one reason some forex traders prefer market profile, because time at "
                         "price needs no volume.", show="Spot forex: often tick volume, not real volume"),
                dict(say="Profiles can also make every price look meaningful. If you mark every little bump, "
                         "nothing stands out.", show="Too many marked levels = no levels"),
                dict(say="And nothing works every time. Treat profile areas like any support or resistance: places "
                         "to watch, tested on past charts first.", show="Areas to watch. Test them first."),
            ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Load", "A session profile"), ("Mark", "The busiest row"), ("Note", "The thin areas"),
                        ("Compare", "The TPO shape"), ("Review", "The next day")],
                 segs=[
                     dict(upto=0, say="Here's a routine you can practise without risking any money. Open a past "
                                      "day on any chart, and load a session volume profile."),
                     dict(upto=1, say="Mark the busiest price row, the longest bar."),
                     dict(upto=2, say="Note the thin areas, where price moved quickly with little trading."),
                     dict(upto=3, say="If your platform has market profile, load that too, and compare the two "
                                      "shapes. Do they agree on the busiest area?"),
                     dict(upto=4, say="Then step forward to the next day, and watch how price behaves when it "
                                      "reaches those prices. Write down what happened."),
                     dict(upto=4, note="Do this on 20 past days before drawing conclusions.",
                          say="Do this for twenty past days before you draw any conclusions, and then practise in "
                              "a demo account."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A volume profile shows how much volume traded at each...",
                          options=["Time period", "Price", "Exchange"], answer=1, tag="VOLUME PROFILE"),
                     dict(text="In market profile, one TPO letter means...",
                          options=["One trade", "Price traded in one period", "One contract"], answer=1,
                          tag="WHAT IS A TPO?"),
                     dict(text="Example: 60 of 200 contracts traded at 104. What share is that?",
                          options=["6%", "30%", "60%"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A volume profile shows how much volume traded at each what? "
                             "A, time period. B, price. Or C, exchange.",
                          "The answer is B, price.",
                          "Normal volume bars show volume over time. A volume profile turns that sideways and shows "
                          "volume at each price.") +
                       _q(1, "Question two. In market profile, what does one TPO letter mean? A, one trade. B, a "
                             "price that traded during one time period. Or C, one contract.",
                          "The answer is B.",
                          "Each period prints its letter at every price it traded. The letters measure time at "
                          "price, not the number of trades or contracts.") +
                       _q(2, "Question three, with example numbers. 60 of a session's 200 contracts traded at 104. "
                             "What share of the volume is that? A, 6 percent. B, 30 percent. Or C, 60 percent.",
                          "The answer is B, 30 percent.",
                          "60 divided by 200 is 0.3, which is 30 percent. In that example, 104 was the busiest "
                          "row.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Normal volume shows when the market was busy. A volume profile shows where, price by "
                         "price.", show="Volume bars = when. Volume profile = where."),
                dict(say="A profile is built by adding up the volume traded in each price row, and drawing it "
                         "sideways.", show="Add volume per price row, draw it sideways"),
                dict(say="Market profile prints a letter, a TPO, for every price each time period traded. It "
                         "measures time at price.", show="Market profile: TPO letters = time at price"),
                dict(say="Fat areas mean the market did a lot of business there. Thin areas mean it moved through "
                         "quickly.", show="Fat = busy. Thin = moved through fast."),
                dict(say="Settings and data quality change the picture, and a profile is history, not a forecast.",
                     show="Check settings. History, not a forecast."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Smart Money and Order Flow lesson, we'll name the key parts of a profile: the "
                         "point of control, the value area, and high and low volume nodes, with a worked example.",
                     show="Next: POC, Value Area and Volume Nodes"),
                dict(say="Every lesson is in the Smart Money and Order Flow playlist. Try the practice routine on a "
                         "few past days before you watch it.", show="All lessons: the Smart Money & Order Flow playlist"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you in lesson 18"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-60  (topics 376, 377, 378, 379)
    "a60_poc_value_area_nodes": dict(
        code="A-60", track="A", topics=[376, 377, 378, 379], playlist=SMART,
        title="POC, Value Area and Volume Nodes",
        titles=["Point of Control, Value Area, VAH and VAL Explained (Volume Profile Worked Example)",
                "How the Value Area Is Calculated: POC, 70% Rule of Thumb, High and Low Volume Nodes",
                "Volume Profile Levels for Beginners: POC, Value Area, HVN and LVN"],
        thumb=("POC &", "VALUE AREA", "EXPLAINED"), thumb_tag="SMART MONEY 18",
        thumb_setup="sr_bounce", panel_tag="SMART MONEY\nlesson 18",
        level="Smart Money & Order Flow - lesson 18", seo_setup="sr_bounce",
        facts_checked="2026-12-05",
        sources=[("TradingView - Session Volume Profile script notes (value area method)",
                  "https://www.tradingview.com/script/niaUzHtv/"),
                 ("Kagels Trading - Market Profile, point of control and value area",
                  "https://kagels-trading.com/blog/market-profile/")],
        extra_tags=["point of control", "value area", "value area high", "value area low", "volume profile poc",
                    "high volume node", "low volume node", "how to calculate value area", "volume profile trading"],
        hashtags=["#volumeprofile", "#pointofcontrol", "#orderflow", "#daytrading"],
        summary=("Lesson 18 of Smart Money & Order Flow at the ShinobiMaster Trading Academy. Learn the point of "
                 "control (the price with the most volume), how the value area is worked out step by step from a "
                 "table of example numbers (about 70% of the volume is the common convention), the value area high "
                 "and low, and high and low volume nodes. Then see how traders build a level plan from them, and "
                 "how those levels fail. Illustrative examples only. Not financial advice."),
        objectives=["The point of control: the price with the most volume",
                    "The value area, worked out step by step",
                    "Why about 70%, and why platforms differ",
                    "High volume nodes and low volume nodes",
                    "A level plan for the next session",
                    "How it fails, common mistakes, practice and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="AN EXAMPLE VOLUME PROFILE", path=_FLAT,
                 marks=_vp(_L9, _V9, _y9, 0.034, 0.85),
                 segs=[
                     dict(upto=0, phase=1,
                          say="A volume profile shows how much traded at each price. But traders don't just stare "
                              "at the bars. They pull a few key levels out of them."),
                     dict(upto=0, phase=1,
                          say="The busiest price. The area where most of the trading happened. And the busy and "
                              "quiet spots in between."),
                     dict(upto=0, phase=1,
                          say="In this lesson you'll learn the point of control, the value area, and high and low "
                              "volume nodes, and you'll work out a value area yourself, step by step."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the point of control, the single busiest price.", show="The point of control (POC)"),
                dict(say="Then the value area, worked out by hand from a table of example numbers.",
                     show="The value area, step by step"),
                dict(say="Next, why traders use about 70 percent, and why two platforms can disagree.",
                     show="Why about 70%, and why platforms differ"),
                dict(say="Then high and low volume nodes, the busy and quiet spots in a profile.",
                     show="High and low volume nodes"),
                dict(say="And finally, a level plan, an honest failure, common mistakes, practice, and a quiz.",
                     show="A plan, a failure, mistakes, and a quiz"),
            ]),
            dict(id="terms", chapter="Key terms", kind="cards", heading="Key terms", segs=[
                dict(say="Let's start with the words.", show=None),
                dict(say="The point of control, or POC, is the price row with the most volume in the profile.",
                     show="POC: the price row with the most volume"),
                dict(say="The value area is the range of prices around the POC where most of the volume traded. "
                         "The usual convention is about 70 percent.", show="VALUE AREA: about 70% of the volume"),
                dict(say="Its top edge is the value area high, or VAH. Its bottom edge is the value area low, or "
                         "VAL.", show="VAH = top edge. VAL = bottom edge."),
                dict(say="A high volume node is a peak in the profile: a price area where a lot of trading "
                         "happened.", show="HVN: a busy peak in the profile"),
                dict(say="A low volume node is a valley: a price area where very little traded, often because "
                         "price moved through it quickly.", show="LVN: a quiet valley in the profile"),
                dict(say="The same ideas work with market profile letters. There, the POC is the row with the most "
                         "letters.", show="Same ideas with TPO letters"),
            ]),
            dict(id="profile", chapter="The example profile", kind="pattern", fixed=True,
                 heading="EXAMPLE PROFILE: 100 CONTRACTS", path=_FLAT, marks=_VP9_BASE + _vp(_L9, _V9, _y9, 0.034, 0.85),
                 segs=[
                     dict(upto=0, phase=1,
                          say="Here's our example: one made-up session, with nine one-point price rows from 100 to "
                              "108. It's an illustrative example with simple numbers."),
                     dict(upto=0, phase=1,
                          say="The number at the end of each bar is the volume traded in that row. I chose numbers "
                              "that add up to exactly 100 contracts, so every number is also a percentage."),
                     dict(upto=0, phase=1,
                          say="From the top: 2, 5, 10, 16, 24, 18, 12, 8 and 5. Add them up, and you get 100."),
                 ]),
            dict(id="poc", chapter="Finding the POC", kind="cards", fixed=True, heading="Finding the POC", segs=[
                dict(say="Finding the point of control is the easy part.", show=None),
                dict(say="Look for the longest bar. In our example, that's 104, with 24 contracts, or 24 percent "
                         "of the session.", show="Example: 104 has 24 of 100 = the POC"),
                dict(say="Many traders see the POC as the price the market treated as most fair that session. "
                         "Buyers and sellers were both happy to trade there.", show="Often read as the 'fairest' price"),
                dict(say="If two rows tie for the most volume, platforms use a rule to pick one, for example the "
                         "row closer to the middle of the range. Check how yours does it.",
                     show="A tie? Your platform's rule decides"),
                dict(say="A POC from a past session that price hasn't traded at since is sometimes called a naked "
                         "or virgin POC. Some traders mark these as levels to watch.",
                     show="Untouched old POC = 'naked POC'"),
            ]),
            dict(id="steps", chapter="Value area, step by step", kind="compare", fixed=True,
                 heading="Building the value area (example)",
                 cols=["", "Compare the next rows", "Running total"],
                 rows=[["Start", "POC 104: 24", "24"],
                       ["Step 1", "105 (16) vs 103 (18): add 103", "24 + 18 = 42"],
                       ["Step 2", "105 (16) vs 102 (12): add 105", "42 + 16 = 58"],
                       ["Step 3", "106 (10) vs 102 (12): add 102", "58 + 12 = 70"],
                       ["Stop", "70 of 100 = 70%", "Value area: 102 to 105"]],
                 segs=[
                     dict(rows=0, say="Now the value area. Here's a simple method, worked by hand with our example "
                                      "numbers. The goal is to collect 70 of the 100 contracts, starting from the "
                                      "POC."),
                     dict(rows=1, say="Start at the POC, 104, with 24 contracts."),
                     dict(rows=2, say="Step one. Look at the row just above, and the row just below. 105 has 16. "
                                      "103 has 18. 103 is bigger, so add it. The total is now 42."),
                     dict(rows=3, say="Step two. Now the rows next to our area are 105, with 16, and 102, with 12. "
                                      "105 is bigger, so add it. The total is 58."),
                     dict(rows=4, say="Step three. Now compare 106, with 10, against 102, with 12. 102 wins. The "
                                      "total is 70."),
                     dict(rows=5, say="70 out of 100 is 70 percent, so we stop. The value area runs from 102 up to "
                                      "105. The value area high is 105, and the value area low is 102."),
                 ]),
            dict(id="vadrawn", chapter="The value area, drawn", kind="pattern", fixed=True,
                 heading="POC AND VALUE AREA (EXAMPLE)", path=_FLAT, marks=_VP9_MARKS,
                 segs=[
                     dict(upto=0, phase=1, say="Here's the same profile again."),
                     dict(upto=0, phase=2, say="The point of control, at 104, is the longest bar."),
                     dict(upto=0, phase=3,
                          say="Now the value area: the POC plus the three rows we added, 103, 105 and 102."),
                     dict(upto=0, phase=4,
                          say="Its top edge, 105, is the value area high. Its bottom edge, 102, is the value area "
                              "low."),
                     dict(upto=0, phase=5,
                          say="Those four rows hold 70 of the 100 contracts. The rows outside the value area hold "
                              "the other 30."),
                 ]),
            dict(id="why70", chapter="Why about 70 percent?", kind="cards", fixed=True,
                 heading="Why about 70 percent?", segs=[
                     dict(say="So why 70 percent? It's a convention, not a law of nature.", show=None),
                     dict(say="It comes from the early market profile work. It's roughly the share of a bell-shaped "
                              "curve that sits within one standard deviation of the middle, which is about 68 "
                              "percent.", show="Close to one standard deviation (~68%)"),
                     dict(say="Most platforms use 70 percent by default. Many let you change it, and some traders "
                              "use 68, or other values.", show="Most platforms: 70% by default"),
                     dict(say="The method also varies. Some platforms compare two rows at a time on each side, "
                              "instead of one. Some use TPO letters instead of volume.",
                          show="Methods differ: 1 row or 2 rows at a time"),
                     dict(say="So two platforms can show slightly different value areas for the same day. That's "
                              "normal. Pick one setting, and keep it.", show="Small differences are normal"),
                 ]),
            dict(id="nodes", chapter="High and low volume nodes", kind="cards", heading="High and low volume nodes",
                 segs=[
                     dict(say="Now the busy and quiet spots inside a profile.", show=None),
                     dict(say="A high volume node, or HVN, is a peak. The market traded a lot there, so many "
                              "traders treat it as an area price accepted.", show="HVN: lots of trading = accepted"),
                     dict(say="When price comes back to a high volume node, it often slows down and moves around "
                              "for a while, because many traders are happy to do business there.",
                          show="At an HVN, price often slows down"),
                     dict(say="A low volume node, or LVN, is a valley. Price moved through it quickly, so little "
                              "trading happened there.", show="LVN: little trading = moved through fast"),
                     dict(say="When price returns to a low volume node, it often either moves through it quickly "
                              "again, or turns away from it. Some traders use LVNs as edges between two busy "
                              "areas.", show="At an LVN: a fast move through, or a turn"),
                     dict(say="These are tendencies, not rules. Sometimes price stalls in a quiet area, and slices "
                              "straight through a busy one.", show="Tendencies, not rules"),
                 ]),
            dict(id="nodesdrawn", chapter="Nodes on a profile", kind="pattern", heading="VOLUME NODES (EXAMPLE)",
                 path=_FLAT, marks=_VN_MARKS,
                 segs=[
                     dict(upto=0, phase=1,
                          say="Here's a different illustrative session, with two fat areas and a thin gap between "
                              "them. A shape like this is called a double distribution."),
                     dict(upto=0, phase=2,
                          say="The two peaks are high volume nodes: one around 106, and one around 102. The lower "
                              "one is the biggest bar, so it's also this session's POC."),
                     dict(upto=0, phase=3,
                          say="Between them, at 104, there's a valley with very little volume. That's a low volume "
                              "node. Price went through it quickly on its way from one busy area to the other."),
                     dict(upto=0, phase=3,
                          say="Notice that the POC here isn't in the middle of the range at all. A profile with two "
                              "humps has a lot more to tell you than its POC alone."),
                 ]),
            dict(id="use", chapter="How traders use them", kind="cards", heading="How traders use them", segs=[
                dict(say="So how do traders actually use these levels?", show=None),
                dict(say="Before the session, many mark the previous day's POC, value area high and value area "
                         "low, next to other levels like yesterday's high and low.",
                     show="Mark yesterday's POC, VAH and VAL"),
                dict(say="Then they watch where today opens. Inside yesterday's value area, or outside it? We'll "
                         "look at that idea properly in a later lesson.", show="Where does today open: inside or out?"),
                dict(say="The value area edges are often treated like the edges of a range. The POC is often "
                         "treated like the middle of the range.", show="VAH and VAL = range edges. POC = middle."),
                dict(say="Low volume nodes can mark places where a move might travel quickly, and high volume "
                         "nodes places where it might slow down.", show="LVN = fast zone. HVN = slow zone."),
                dict(say="None of these levels is a reason to trade on its own. They're places to plan around, "
                         "with a stop, a target and a position size.", show="Places to plan around, not signals"),
            ]),
            dict(id="plan", chapter="A level plan", kind="pattern", heading="THE NEXT SESSION (EXAMPLE)",
                 path=_PLAN_PATH, noise=0.012,
                 marks=_PLAN_LINES + [
                     dict(kind="arrow", at=13, where="low", text="VAL HOLDS", dx=4, dy=0.05, color="up", phase=2),
                     dict(kind="arrow", at=23, where="high", text="BACK UP TO VAH", dx=-4, dy=0.10, color="up",
                          phase=3)],
                 segs=[
                     dict(upto=1, phase=1,
                          say="Here's an illustrative next session, with yesterday's levels from our worked "
                              "example: VAH 105, POC 104, and VAL 102."),
                     dict(upto=7, phase=1,
                          say="Today opens inside yesterday's value area, between the POC and the VAH. Then price "
                              "drops through the POC."),
                     dict(upto=17, phase=2,
                          say="It reaches the value area low twice, and both times buyers push it back up. A trader "
                              "with a plan might have looked for a long here, with a stop below the VAL."),
                     dict(upto=30, phase=3,
                          say="Price then rotates back up through the POC, towards the value area high, the other "
                              "edge of yesterday's value. That's the range idea in action."),
                 ]),
            dict(id="fail", chapter="When the levels fail", kind="pattern", heading="WHEN THE VAL BREAKS (EXAMPLE)",
                 path=_FAIL60_PATH, noise=0.012,
                 marks=_PLAN_LINES + [
                     dict(kind="hline", y=0.40, x0=9, x1=16, label="BUY NEAR VAL", color="entry", phase=2),
                     dict(kind="hline", y=0.32, x0=9, x1=16, label="STOP", color="stop", phase=2),
                     dict(kind="arrow", at=14, where="low", text="STOPPED OUT", dx=5, dy=0.10, color="down", phase=3)],
                 segs=[
                     dict(upto=10, phase=1,
                          say="Now an honest failure, also illustrative. The same levels, and price drops to the "
                              "value area low again."),
                     dict(upto=12, phase=2,
                          say="A trader buys near the VAL, with a stop below it, just like before."),
                     dict(upto=15, phase=3,
                          say="But this time sellers keep going. Price breaks below the value area low and hits the "
                              "stop. A small, planned loss."),
                     dict(upto=29, phase=3,
                          say="And price keeps falling, away from yesterday's value. Levels from a profile are areas "
                              "to watch, not walls. The stop is what protects you when they break."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes with these levels.", show=None),
                dict(say="One: treating the POC like a magnet that price must return to. Sometimes it does, and "
                         "sometimes it never comes back.", show="1. Thinking price MUST return to the POC"),
                dict(say="Two: trusting a value area without checking the settings, like the session hours, the "
                         "row size, and the percentage.", show="2. Not checking the profile settings"),
                dict(say="Three: marking every small bump as a node. Only clear peaks and valleys matter.",
                     show="3. Marking every bump as a node"),
                dict(say="Four: buying or selling at a level with no stop, because the level looks strong.",
                     show="4. Trading a level with no stop"),
                dict(say="And five: ignoring the bigger picture. A value area edge inside a strong trend is much "
                         "less likely to hold than one in a quiet, sideways market.",
                     show="5. Ignoring the trend around the level"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Choose", "A past session"), ("Mark", "POC, VAH, VAL"), ("Find", "Clear HVNs, LVNs"),
                        ("Watch", "The next session"), ("Record", "Held, broke, ignored")],
                 segs=[
                     dict(upto=0, say="Here's a routine to practise, with no money at risk. Choose a past session "
                                      "on a chart that shows a volume profile."),
                     dict(upto=1, say="Mark the POC, the value area high and the value area low. If you like, check "
                                      "one value area by hand, the way we just did."),
                     dict(upto=2, say="Find one or two clear high volume nodes and low volume nodes. Ignore the "
                                      "small bumps."),
                     dict(upto=3, say="Then step through the next session, one candle at a time, and watch what "
                                      "price does at each level."),
                     dict(upto=4, say="Write down whether each level held, broke, or was ignored. After twenty "
                                      "sessions you'll have your own honest picture, before you ever trade it."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Example rows: 103 = 18, 104 = 24, 105 = 16 contracts. Which row is the POC?",
                          options=["103", "104", "105"], answer=1, tag="FIND THE POC"),
                     dict(text="By the common convention, the value area holds about...",
                          options=["50% of the volume", "70% of the volume", "90% of the volume"], answer=1,
                          tag="VALUE AREA"),
                     dict(text="A quiet valley between two busy areas of a profile is a...",
                          options=["High volume node", "Point of control", "Low volume node"], answer=2,
                          pattern=dict(path=_FLAT, upto=0, phase=1, reveal_upto=0, reveal_phase=3,
                                       marks=_VN_MARKS)),
                 ],
                 segs=(_q(0, "Quiz time. Question one, with example numbers. 103 traded 18 contracts, 104 traded "
                             "24, and 105 traded 16. Which row is the point of control? A, 103. B, 104. Or C, 105.",
                          "The answer is B, 104.",
                          "The point of control is simply the row with the most volume. 24 is more than 18 or 16.") +
                       _q(1, "Question two. By the common convention, the value area holds about how much of the "
                             "volume? A, 50 percent. B, 70 percent. Or C, 90 percent.",
                          "The answer is B, about 70 percent.",
                          "70 percent is the usual default. Some platforms and traders use slightly different "
                          "values or methods, so check your settings.") +
                       _q(2, "Question three. A quiet valley between two busy areas of a profile is called what? "
                             "A, a high volume node. B, the point of control. Or C, a low volume node.",
                          "The answer is C, a low volume node.",
                          "Little traded there, usually because price moved through quickly. The busy peaks on "
                          "either side are high volume nodes.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The point of control is the price row with the most volume.",
                     show="POC = the row with the most volume"),
                dict(say="The value area is built outwards from the POC, adding the bigger neighbouring row each "
                         "time, until it holds about 70 percent of the volume.",
                     show="Value area: grow from the POC to about 70%"),
                dict(say="Its edges are the value area high and the value area low.", show="VAH and VAL are its edges"),
                dict(say="High volume nodes are busy peaks where price often slows. Low volume nodes are quiet "
                         "valleys price often moves through fast.", show="HVN = busy peak. LVN = quiet valley."),
                dict(say="They're areas to plan around, with a stop, because they can and do break.",
                     show="Plan around them. Always use a stop."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Smart Money and Order Flow lesson, we'll look at single prints and the "
                         "initial balance, two ideas from auction theory.",
                     show="Next: Single Prints and Initial Balance"),
                dict(say="Every lesson is in the Smart Money and Order Flow playlist. Try working out one value area "
                         "by hand before then.", show="All lessons: the Smart Money & Order Flow playlist"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you in lesson 19"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-61  (topics 380, 381)
    "a61_single_prints_initial_balance": dict(
        code="A-61", track="A", topics=[380, 381], playlist=SMART,
        title="Single Prints and Initial Balance in Auction Theory",
        titles=["Single Prints and Initial Balance Explained (Market Profile and Auction Theory)",
                "What Are Single Prints, Tails and the Initial Balance? Market Profile for Beginners",
                "Initial Balance and Range Extension: Auction Market Theory With TPO Examples"],
        thumb=("SINGLE PRINTS", "& INITIAL", "BALANCE"), thumb_tag="SMART MONEY 19",
        thumb_setup="orb", panel_tag="SMART MONEY\nlesson 19",
        level="Smart Money & Order Flow - lesson 19", seo_setup="orb",
        extra_tags=["single prints", "initial balance", "market profile", "auction market theory", "tpo chart",
                    "range extension", "buying tail", "initial balance breakout", "market profile day types"],
        hashtags=["#marketprofile", "#auctiontheory", "#orderflow", "#daytrading"],
        summary=("Lesson 19 of Smart Money & Order Flow at the ShinobiMaster Trading Academy. Learn the basic idea "
                 "of auction market theory, then read single prints and tails in a TPO profile built letter by "
                 "letter from example prices. See how the initial balance (the first two 30-minute periods, the "
                 "first hour) and range extensions describe a day, work through example numbers, and look at an "
                 "honest failed extension. Illustrative examples only. Not financial advice."),
        objectives=["The market as an auction: balance and imbalance",
                    "TPO letters, single prints and tails",
                    "How traders read single prints",
                    "The initial balance and range extensions",
                    "Day types and IB example numbers",
                    "A failed extension, mistakes, practice and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="AN EXAMPLE MORNING", path=_IB_PATH,
                 noise=0.012, marks=[],
                 segs=[
                     dict(upto=12, phase=1,
                          say="Every session starts with a first hour. On some days, price stays inside that early "
                              "range almost all day."),
                     dict(upto=22, phase=1,
                          say="On other days, like this illustrative example, price breaks out and races away, "
                              "leaving thin, fast areas behind it."),
                     dict(upto=30, phase=1,
                          say="In this lesson you'll learn two ideas from auction theory that help describe days "
                              "like this: single prints, and the initial balance."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the basic idea of the market as an auction.", show="The market as an auction"),
                dict(say="Then a quick reminder of TPO letters, and what single prints and tails are.",
                     show="TPO letters, single prints and tails"),
                dict(say="Next, how traders read single prints, with a worked example.",
                     show="Reading single prints, with an example"),
                dict(say="Then the initial balance, range extensions, and day types.",
                     show="Initial balance and range extensions"),
                dict(say="And finally, example numbers, an honest failure, mistakes, practice, and a quiz.",
                     show="Numbers, a failure, practice, and a quiz"),
            ]),
            dict(id="auction", chapter="The market as an auction", kind="cards", heading="The market as an auction",
                 segs=[
                     dict(say="Market profile comes with a way of thinking about the market, called auction market "
                              "theory.", show=None),
                     dict(say="The idea is that the market works like an auction. Price moves up to look for "
                              "sellers, and down to look for buyers.", show="Price moves to find the other side"),
                     dict(say="When both sides agree on a fair area, price rotates around it. That's called "
                              "balance.", show="Agreement = balance: price rotates"),
                     dict(say="When one side becomes much more eager, price moves quickly to a new area. That's "
                              "called imbalance, and it's what a trend looks like.",
                          show="One side more eager = imbalance: price moves"),
                     dict(say="Single prints and the initial balance are two clues about which of these is "
                              "happening. Let's see how.", show="Single prints and the IB are clues"),
                     dict(say="The market doesn't announce any of this. These are ways of describing what traders "
                              "see, not laws.", show="A way of describing, not a law"),
                 ]),
            dict(id="tporecap", chapter="TPO letters, briefly", kind="cards", fixed=True,
                 heading="TPO letters, briefly", segs=[
                     dict(say="A quick reminder of how TPO letters work.", show=None),
                     dict(say="The session is split into 30-minute periods. Each period gets a letter: A, B, C, "
                              "and so on.", show="30-minute periods: A, B, C..."),
                     dict(say="For stock index futures, many traders start the letters at the 9:30 AM Eastern "
                              "Time open. So A is 9:30 to 10:00, and B is 10:00 to 10:30.",
                          show="Index futures: A = 9:30-10:00 AM ET"),
                     dict(say="In each period, its letter is printed at every price that traded. Stack them up, "
                              "and you see where the market spent its time.",
                          show="Letters stack up: time at each price"),
                     dict(say="Your platform may start the letters at a different time, or use a different period "
                              "length. Check it, and stay consistent.", show="Check your platform's start time"),
                 ]),
            dict(id="singles", chapter="What is a single print?", kind="cards", heading="What is a single print?",
                 segs=[
                     dict(say="Now single prints.", show=None),
                     dict(say="A single print is a price row in a TPO profile with only one letter in it.",
                          show="SINGLE PRINT: a row with only one letter"),
                     dict(say="It means only one time period traded at that price. Usually, price moved through "
                              "it quickly, in one direction.", show="One period only: a fast move"),
                     dict(say="Single prints in the middle of a profile often separate two busier areas, like a "
                              "bridge between them.", show="In the middle: a bridge between two areas"),
                     dict(say="Single prints at the very top or bottom are called a tail. A tail at the low is a "
                              "buying tail. A tail at the high is a selling tail.",
                          show="At the end: a tail (buying or selling)"),
                     dict(say="You see single prints clearly on a TPO profile. On a candle chart, they usually "
                              "look like one fast, strong candle.", show="On candles: one fast, strong candle"),
                 ]),
            dict(id="singlesdrawn", chapter="Single prints, drawn", kind="pattern", fixed=True,
                 heading="SINGLE PRINTS (EXAMPLE)", path=_FLAT, marks=_TPO10_MARKS,
                 segs=[
                     dict(upto=0, phase=1,
                          say="Here's an illustrative day in TPO letters, with example prices from 100 to 109. "
                              "Period A trades from 100 to 103."),
                     dict(upto=0, phase=2, say="Period B trades from 102 to 104."),
                     dict(upto=0, phase=3,
                          say="Then period C breaks out. It moves fast, from 104 all the way up to 108, in a single "
                              "half hour."),
                     dict(upto=0, phase=4, say="Period D trades from 107 to 109."),
                     dict(upto=0, phase=5,
                          say="And period E stays up there too, from 107 to 109. The market has built a new, busier "
                              "area higher up."),
                     dict(upto=0, phase=6,
                          say="Now look at 105 and 106. Only one letter, a C, was printed there. Those are single "
                              "prints. Price went through them once, fast, and didn't come back that day."),
                     dict(upto=0, phase=7,
                          say="And at the very bottom, 100 and 101 only have an A. Single prints at the end of a "
                              "profile are a tail. This one, at the low, is a buying tail. Buyers stepped in, and "
                              "price left quickly."),
                 ]),
            dict(id="read", chapter="Reading single prints", kind="cards", heading="Reading single prints", segs=[
                dict(say="So what do traders read into single prints?", show=None),
                dict(say="They're a sign of initiative. One side was eager enough to move price fast, without much "
                         "two-way trade.", show="A sign of one side acting with urgency"),
                dict(say="Some traders watch single prints as possible support or resistance, if price comes back "
                         "to them later.", show="Possible support or resistance later"),
                dict(say="Others watch whether they get filled in. If price returns and trades there for a while, "
                         "the singles disappear, and that urgency has faded.",
                     show="'Filled in' = the urgency has faded"),
                dict(say="A tail at the low suggests buyers rejected those prices quickly. A tail at the high "
                         "suggests sellers did.", show="Tails: a quick rejection at an extreme"),
                dict(say="None of these is a signal by itself. They add context to the levels you already have.",
                     show="Context, not a signal"),
            ]),
            dict(id="ib", chapter="The initial balance", kind="cards", fixed=True, heading="The initial balance",
                 segs=[
                     dict(say="Now the initial balance, or IB.", show=None),
                     dict(say="In market profile, the initial balance is the range of the first two periods, A and "
                              "B. With 30-minute periods, that's the first hour.",
                          show="IB = periods A + B = the first hour"),
                     dict(say="For stock index futures, it's often measured from 9:30 to 10:30 AM Eastern Time, as "
                              "in the futures lessons.", show="Index futures: often 9:30 - 10:30 AM ET"),
                     dict(say="The idea is that the first hour shows where the early traders set the day's first "
                              "range.", show="The first hour sets an early range"),
                     dict(say="When price later trades beyond the IB high or the IB low, that's called a range "
                              "extension. One side pushed past the early range.", show="Beyond the IB = range extension"),
                     dict(say="Many traders use the IB as a reference all day: is price inside it, outside it, "
                              "and how far outside?", show="A reference for the whole day"),
                 ]),
            dict(id="ibdrawn", chapter="The IB in the letters", kind="pattern", fixed=True,
                 heading="INITIAL BALANCE (EXAMPLE)", path=_FLAT, marks=_TPO10_IB,
                 segs=[
                     dict(upto=0, phase=1, say="Here's the same example day again, with all the letters."),
                     dict(upto=0, phase=2,
                          say="The initial balance is the range of the first two periods, A and B together."),
                     dict(upto=0, phase=3,
                          say="A traded as low as 100, and B traded as high as 104. So the initial balance runs from "
                              "100 to 104, a range of 4 points."),
                     dict(upto=0, phase=4,
                          say="Then period C pushed above the IB high. That's a range extension up, and on its way "
                              "it left the single prints behind."),
                 ]),
            dict(id="days", chapter="Day types and the IB", kind="compare", heading="Day types and the IB",
                 cols=["Day type", "Initial balance", "What happens after it"],
                 rows=[["Normal day", "Wide", "Little or no range extension"],
                       ["Normal variation", "Medium", "Extends on one side"],
                       ["Trend day", "Often narrow", "Keeps extending one way"],
                       ["Neutral day", "Any width", "Extends on both sides"]],
                 segs=[
                     dict(rows=0, say="Market profile traders often describe a day by what happens after the "
                                      "initial balance. Here are four common labels."),
                     dict(rows=1, say="A normal day has a wide IB, and price barely goes beyond it. The first hour "
                                      "already found most of the day's range."),
                     dict(rows=2, say="A normal variation day extends beyond the IB on one side, often by a modest "
                                      "amount."),
                     dict(rows=3, say="A trend day often starts with a narrow IB, then keeps extending in one "
                                      "direction, leaving single prints behind. Our letter example looks a bit like "
                                      "this."),
                     dict(rows=4, say="A neutral day extends on both sides of the IB, up and down, and often ends "
                                      "near the middle."),
                     dict(rows=4, say="One honest warning: you only really know what type of day it was once it's "
                                      "over. Use these as descriptions, not predictions."),
                 ]),
            dict(id="ibchart", chapter="The IB on a price chart", kind="pattern", heading="AN EXAMPLE MORNING",
                 path=_IB_PATH, noise=0.012,
                 marks=[_IB_ZONE,
                        dict(kind="arrow", at=14, where="high", text="RANGE EXTENSION", dx=-3, dy=0.15,
                             color="up", phase=2),
                        dict(kind="arrow", at=16, where="low", text="HOLDS ABOVE THE IB", dx=4.5, dy=0.12,
                             color="up", phase=3)],
                 segs=[
                     dict(upto=12, phase=1,
                          say="Now the same idea on a normal price chart, an illustrative example with 5 minute "
                              "candles. The first twelve candles are the first hour, so their high and low make "
                              "the initial balance."),
                     dict(upto=15, phase=2,
                          say="Just after the first hour, price breaks above the IB high. That's a range extension "
                              "up."),
                     dict(upto=17, phase=3,
                          say="The pullback holds above the old IB high. Price is being accepted above the first "
                              "hour's range, at least for now."),
                     dict(upto=30, phase=3,
                          say="And the day keeps extending. On a TPO chart, a move like this would often leave "
                              "single prints behind it."),
                 ]),
            dict(id="numbers", chapter="The IB in points", kind="cards", fixed=True, heading="The IB in points",
                 segs=[
                     dict(say="Now some example numbers, with made-up futures prices.", show=None),
                     dict(say="Say the first hour, 9:30 to 10:30 Eastern Time, makes a high of 5,020 and a low of "
                              "5,008.", show="Example IB: 5,008 to 5,020"),
                     dict(say="That's an initial balance of 12 points.", show="IB range: 12 points"),
                     dict(say="Some traders mark multiples of the IB as reference levels. If the day extends up "
                              "from the low of 5,008, a day range of one and a half times the IB, 18 points, "
                              "would reach 5,026.", show="1.5 x IB = 18 points: 5,026"),
                     dict(say="Twice the IB, 24 points, would reach 5,032.", show="2 x IB = 24 points: 5,032"),
                     dict(say="These are reference marks, not targets the market has to reach. Many days never get "
                              "there, and some go much further.", show="Reference marks, not promises"),
                     dict(say="And always turn points into money before you trade. The contract's value per point "
                              "decides what those 12 points really mean for your account.",
                          show="Turn points into dollars first"),
                 ]),
            dict(id="fail", chapter="When it fails", kind="pattern", heading="A FAILED EXTENSION (EXAMPLE)",
                 path=_IBF_PATH, noise=0.012,
                 marks=[_IB_ZONE,
                        dict(kind="arrow", at=13, where="high", text="BREAKS THE IB HIGH", dx=-4, dy=0.18,
                             color="up", phase=2),
                        dict(kind="hline", y=0.565, x0=11.5, x1=20, label="BUY", color="entry", phase=2),
                        dict(kind="hline", y=0.475, x0=11.5, x1=20, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=15, where="high", text="BACK INSIDE", dx=4, dy=0.15, color="down",
                             phase=3),
                        dict(kind="arrow", at=17, where="low", text="STOP HIT", dx=-4, dy=0.10, color="down",
                             phase=4)],
                 segs=[
                     dict(upto=12, phase=1,
                          say="Now an honest failure, also illustrative. The same kind of first hour, and the same "
                              "initial balance."),
                     dict(upto=14, phase=2,
                          say="Price breaks above the IB high, and a trader buys the breakout, with a stop back "
                              "inside the range."),
                     dict(upto=16, phase=3,
                          say="But the move doesn't hold. Within a few candles, price is back inside the initial "
                              "balance."),
                     dict(upto=18, phase=4, say="The stop is hit. A small, planned loss."),
                     dict(upto=29, phase=4,
                          say="And price goes on to test the other side of the IB. Failed extensions like this are "
                              "common. It's one reason many traders wait to see whether price is accepted outside "
                              "the IB before they act."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are common mistakes with these ideas.", show=None),
                dict(say="One: using the wrong start time. If your letters start at the wrong time, your initial "
                         "balance is wrong too.", show="1. The wrong start time for the IB"),
                dict(say="Two: buying every break of the IB high, or selling every break of the IB low. Many range "
                         "extensions fail and come back inside.", show="2. Trading every IB break"),
                dict(say="Three: expecting every single print to be filled in, or to hold. Some do, and some "
                         "don't.", show="3. Expecting singles to fill, or to hold"),
                dict(say="Four: naming the day type too early. You only know it was a trend day once the day is "
                         "over.", show="4. Naming the day type too early"),
                dict(say="And five: forgetting about news. A big report during the first hour can make the IB "
                         "unusually wide.", show="5. Forgetting the news calendar"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Load", "A past session"), ("Mark", "IB high and low"), ("Find", "Singles and tails"),
                        ("Watch", "Any extensions"), ("Record", "What happened")],
                 segs=[
                     dict(upto=0, say="Here's a practice routine for past charts. Load a TPO chart, or a 30 minute "
                                      "candle chart, of a past session."),
                     dict(upto=1, say="Mark the high and low of the first hour. That's your initial balance."),
                     dict(upto=2, say="Find any single prints and tails, the rows with only one letter."),
                     dict(upto=3, say="Watch the rest of the day. Did price extend beyond the IB? On one side, on "
                                      "both sides, or not at all?"),
                     dict(upto=4, say="Record what happened, and what price did when it came back to the single "
                                      "prints. Twenty sessions will teach you more than any rule."),
                     dict(upto=4, note="Past charts first, then a demo account.",
                          say="Practise on past charts first, then on a demo account, before you ever use real "
                              "money."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A row in a TPO profile with only one letter is called a...",
                          options=["Single print", "Point of control", "Value area"], answer=0,
                          pattern=dict(path=_FLAT, upto=0, phase=5, reveal_upto=0, reveal_phase=6,
                                       marks=_TPO10_MARKS)),
                     dict(text="In market profile, the initial balance is the range of...",
                          options=["The first two periods", "The whole day", "The last hour"], answer=0,
                          tag="INITIAL BALANCE"),
                     dict(text="Example: IB high 5,020, IB low 5,008. How big is the IB?",
                          options=["8 points", "12 points", "20 points"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A row in a TPO profile with only one letter in it is called "
                             "what? A, a single print. B, the point of control. Or C, the value area.",
                          "The answer is A, a single print.",
                          "Only one time period traded at that price, usually because price moved through it "
                          "quickly.") +
                       _q(1, "Question two. In market profile, the initial balance is the range of what? A, the "
                             "first two periods. B, the whole day. Or C, the last hour.",
                          "The answer is A, the first two periods.",
                          "With 30 minute periods, periods A and B make the first hour of the session.") +
                       _q(2, "Question three, with example numbers. The IB high is 5,020 and the IB low is 5,008. "
                             "How big is the initial balance? A, 8 points. B, 12 points. Or C, 20 points.",
                          "The answer is B, 12 points.",
                          "5,020 minus 5,008 is 12. Then turn those 12 points into dollars for your contract "
                          "before you plan a trade.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Auction theory sees the market moving to find the other side: rotating in balance, moving "
                         "fast in imbalance.", show="Balance = rotation. Imbalance = movement."),
                dict(say="A single print is a TPO row with only one letter. Price moved through it quickly.",
                     show="Single print = one letter = a fast move"),
                dict(say="Single prints at the end of a profile are a tail, a quick rejection of those prices.",
                     show="Tail = singles at the extreme"),
                dict(say="The initial balance is the range of the first two periods, the first hour. Trading beyond "
                         "it is a range extension.", show="IB = first hour. Beyond it = extension."),
                dict(say="Extensions often fail. Wait for acceptance, plan in dollars, and always use a stop.",
                     show="Extensions can fail: plan and use a stop"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Smart Money and Order Flow lesson, we'll look at acceptance, rejection and "
                         "auction rotation: how to tell whether the market really wants a new price.",
                     show="Next: Acceptance, Rejection and Rotation"),
                dict(say="Every lesson is in the Smart Money and Order Flow playlist. Mark the initial balance on a "
                         "few past sessions before then.", show="All lessons: the Smart Money & Order Flow playlist"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you in lesson 20"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-62  (topics 382, 383)
    "a62_acceptance_rejection_rotation": dict(
        code="A-62", track="A", topics=[382, 383], playlist=SMART,
        title="Acceptance, Rejection and Auction Rotation",
        titles=["Acceptance vs Rejection in Trading: Auction Market Theory and Value Area Rotation",
                "How to Tell if Price Is Accepted or Rejected at a Level (Auction Theory for Beginners)",
                "Auction Rotation Explained: Value Area Edges, the POC and a Worked Trade Plan"],
        thumb=("ACCEPTANCE", "VS REJECTION", "EXPLAINED"), thumb_tag="SMART MONEY 20",
        thumb_setup="fakeout", panel_tag="SMART MONEY\nlesson 20",
        level="Smart Money & Order Flow - lesson 20", seo_setup="fakeout",
        extra_tags=["acceptance and rejection", "auction market theory", "value area rotation", "market profile",
                    "volume profile trading", "value area high", "failed auction", "balance and imbalance",
                    "order flow trading"],
        hashtags=["#auctiontheory", "#volumeprofile", "#orderflow", "#daytrading"],
        summary=("Lesson 20 of Smart Money & Order Flow at the ShinobiMaster Trading Academy. Learn what acceptance "
                 "(time and volume spent at a price) and rejection (a quick move away) look like on candles and "
                 "profiles, test a simple written acceptance rule with example numbers, and see how price rotates "
                 "between the edges of value. Then work through a trade plan with reward-to-risk in R, and an "
                 "honest example where rejection turns into acceptance. Illustrative examples only. Not financial "
                 "advice."),
        objectives=["Acceptance and rejection: what they mean",
                    "How each looks on a chart",
                    "A simple acceptance rule, with example numbers",
                    "Auction rotation inside the value area",
                    "Where today opens compared with yesterday's value",
                    "A worked plan, a failure, mistakes and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="AN EXAMPLE PRICE CHART", path=_REJ_PATH,
                 noise=0.012, marks=[dict(kind="hline", y=0.60, dashed=True, phase=1)],
                 segs=[
                     dict(upto=13, phase=1,
                          say="Price climbs to a level and pushes above it. Is this the start of a new move, or a "
                              "false start?"),
                     dict(upto=16, phase=1,
                          say="In this illustrative example, the answer comes fast. Price can't stay up there, and "
                              "drops straight back."),
                     dict(upto=25, phase=1,
                          say="In this lesson you'll learn how auction traders tell the difference: acceptance, "
                              "rejection, and the rotation that happens in between."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what acceptance and rejection mean.", show="Acceptance and rejection"),
                dict(say="Then what each one looks like on a chart.", show="How each looks on a chart"),
                dict(say="Next, a simple written rule for acceptance, tested with example numbers.",
                     show="A simple acceptance rule"),
                dict(say="Then auction rotation, and why the open compared with yesterday's value matters.",
                     show="Rotation, and where today opens"),
                dict(say="And finally, a worked trade plan, an honest failure, mistakes, practice, and a quiz.",
                     show="A plan, a failure, practice, and a quiz"),
            ]),
            dict(id="terms", chapter="Key terms", kind="cards", heading="Key terms", segs=[
                dict(say="Let's start with the words.", show=None),
                dict(say="Acceptance means the market spends time and does business at a price. Price stays there, "
                         "and volume builds.", show="ACCEPTANCE: time and volume at a price"),
                dict(say="Rejection means the market visits a price and quickly leaves it. Little time, and little "
                         "volume.", show="REJECTION: a quick move away"),
                dict(say="Rotation means price moving back and forth inside an area, from one edge towards the "
                         "other.", show="ROTATION: back and forth inside an area"),
                dict(say="Balance is when price rotates around a fair area. Imbalance is when it moves away to find "
                         "a new one.", show="BALANCE vs IMBALANCE"),
                dict(say="We'll use the value area from the volume profile lessons: the area around the busiest "
                         "price, holding about 70 percent of the volume.", show="Value area: about 70% of the volume"),
            ]),
            dict(id="accept", chapter="Acceptance: time + volume", kind="cards", heading="Acceptance: time + volume",
                 segs=[
                     dict(say="So how do you know price is being accepted at a new level?", show=None),
                     dict(say="Time. Price stays beyond the level for a while, instead of snapping back. Several "
                              "candles close there.", show="Time: price stays, and closes there"),
                     dict(say="Volume. Trading builds at the new prices. On a profile, new bars grow there.",
                          show="Volume: the profile grows at the new prices"),
                     dict(say="Two-way trade. Price moves up and down around the new area, with buyers and sellers "
                              "both active.", show="Two-way trade around the new area"),
                     dict(say="Traders use simple rules of thumb for this, like two half-hour closes beyond the "
                              "level, or a full hour spent beyond it. None is official. Pick one, and test it.",
                          show="Rules of thumb: e.g. two half-hour closes"),
                     dict(say="Acceptance doesn't mean price will keep going. It means the market is willing to do "
                              "business there, for now.", show="Accepted = business is being done, for now"),
                     dict(say="And the timeframe matters. A level can be accepted on a five minute chart and "
                              "rejected on the daily chart. Decide in advance which timeframe your rule uses.",
                          show="Decide which timeframe your rule uses"),
                 ]),
            dict(id="reject", chapter="Rejection: a quick exit", kind="cards", heading="Rejection: a quick exit",
                 segs=[
                     dict(say="Rejection is the opposite.", show=None),
                     dict(say="Price pushes beyond a level, but it can't stay. It snaps back quickly, often within "
                              "one or two candles.", show="Price pokes beyond, then snaps back"),
                     dict(say="On a candle chart, it often looks like a long wick sticking out beyond the level.",
                          show="On candles: a long wick beyond the level"),
                     dict(say="On a TPO profile, it can leave a tail: single prints at the extreme.",
                          show="On a TPO profile: a tail"),
                     dict(say="On a volume profile, the rejected prices show only short bars, because little traded "
                              "there.", show="On a volume profile: short bars"),
                     dict(say="A rejection says the market didn't want those prices, at least for now. It's a clue, "
                              "not a promise that price will reverse.", show="A clue, not a promise"),
                     dict(say="Why does it matter? Because it shows where the other side was waiting. If sellers "
                              "pushed price back from an area once, many traders expect them to defend it again, "
                              "until price proves otherwise.", show="It shows where the other side was waiting"),
                 ]),
            dict(id="rejchart", chapter="Rejection, on a chart", kind="pattern", heading="REJECTION (EXAMPLE)",
                 path=_REJ_PATH, noise=0.012, marks=_REJ_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's rejection on an illustrative chart. The dashed line is the value area high "
                              "from the previous session."),
                     dict(upto=14, phase=2, say="Price rallies, and pokes above it."),
                     dict(upto=15, phase=3,
                          say="But within one candle, it's back inside the value area. The market visited those "
                              "higher prices, and refused to stay."),
                     dict(upto=25, phase=3,
                          say="Price then rotates back down inside value. Notice how little time it spent above the "
                              "line."),
                 ]),
            dict(id="accchart", chapter="Acceptance, on a chart", kind="pattern", heading="ACCEPTANCE (EXAMPLE)",
                 path=_ACC_PATH, noise=0.012, volume=True,
                 marks=[dict(kind="hline", y=0.60, label="VAH", dashed=True, phase=1),
                        dict(kind="arrow", at=12, where="high", text="CLOSES ABOVE", dx=-4, dy=0.12, color="up",
                             phase=2),
                        dict(kind="zone", y0=0.61, y1=0.70, x0=11.5, x1=22.5, label="TIME ABOVE VAH", color="up",
                             phase=3)],
                 segs=[
                     dict(upto=11, phase=1,
                          say="Now acceptance, on another illustrative chart, with volume bars underneath. The same "
                              "kind of level: the value area high."),
                     dict(upto=13, phase=2, say="Price breaks above, and this time the candle closes above the line."),
                     dict(upto=23, phase=3,
                          say="Then the important part. Price stays up there. Candle after candle closes above the "
                              "level, and the pullbacks hold above it. Time and volume are building at the new "
                              "prices."),
                     dict(upto=31, phase=3,
                          say="Here, price later moves higher. It could also have stalled. Acceptance tells you the "
                              "market is doing business up there, not how far it will go."),
                 ]),
            dict(id="rule", chapter="A simple acceptance rule", kind="compare", fixed=True,
                 heading="An acceptance rule (example numbers)",
                 cols=["", "Day 1", "Day 2"],
                 rows=[["The level (VAH)", "105.00", "105.00"],
                       ["Period C closes at", "105.40, above", "105.30, above"],
                       ["Period D closes at", "105.80, above", "104.60, back inside"],
                       ["Two closes above?", "Yes", "No"],
                       ["Read (this rule)", "Accepted above value", "Rejected, back in value"]],
                 segs=[
                     dict(rows=0, say="Let's turn that into a rule you can test. This is an example rule with "
                                      "example numbers, not an official definition. The rule: two 30-minute "
                                      "periods in a row must close above the value area high."),
                     dict(rows=1, say="On both days, the value area high is 105.00."),
                     dict(rows=2, say="On day 1, period C closes at 105.40, above the level. On day 2, period C "
                                      "closes at 105.30, also above."),
                     dict(rows=3, say="Now period D. On day 1, it closes at 105.80, still above. On day 2, it closes "
                                      "at 104.60, back inside the value area."),
                     dict(rows=4, say="So day 1 passes the test, with two closes above. Day 2 fails, with only one."),
                     dict(rows=5, say="Under this rule, day 1 is accepted above value, and day 2 is a rejection back "
                                      "into value. A written rule keeps you from guessing, and you can check it on "
                                      "past charts."),
                 ]),
            dict(id="rotation", chapter="Auction rotation", kind="cards", heading="Auction rotation", segs=[
                dict(say="Now rotation.", show=None),
                dict(say="When price is in balance, it tends to rotate: up towards one edge of value, then back "
                         "down towards the other.", show="Rotation: edge to edge inside value"),
                dict(say="The point of control often sits in the middle of that rotation, and price may cross it "
                         "many times.", show="Price often crosses the POC again and again"),
                dict(say="Each edge is a test. If price is rejected at the edge, it may rotate back. If it's "
                         "accepted beyond the edge, the balance may be ending.", show="At each edge: rejected or accepted?"),
                dict(say="Rotation days can feel slow and choppy. Breakouts often fail on them, because the market "
                         "keeps returning to the middle.", show="Rotation days: many breakouts fail"),
                dict(say="And rotation doesn't last forever. Every balance ends at some point, and the move away "
                         "from it is often fast.", show="Every balance ends sometime"),
            ]),
            dict(id="rotchart", chapter="Rotation inside value", kind="pattern", heading="ROTATION (EXAMPLE)",
                 path=_ROT_PATH, noise=0.012,
                 marks=[dict(kind="hline", y=0.62, label="VAH", dashed=True, phase=1),
                        dict(kind="hline", y=0.50, label="POC", color="accent", phase=1),
                        dict(kind="hline", y=0.38, label="VAL", dashed=True, phase=1),
                        dict(kind="arrow", at=15, where="high", text="REJECTED AT VAH", dx=5, dy=0.06, color="down",
                             phase=2),
                        dict(kind="arrow", at=21, where="low", text="REJECTED AT VAL", dx=-5, dy=0.04, color="up",
                             phase=3)],
                 segs=[
                     dict(upto=10, phase=1,
                          say="Here's rotation on an illustrative chart, with the value area high, the POC, and the "
                              "value area low."),
                     dict(upto=16, phase=2,
                          say="Price climbs from the low edge to the high edge, and gets rejected there."),
                     dict(upto=22, phase=3,
                          say="Then it falls back through the POC to the value area low, and gets rejected there "
                              "too."),
                     dict(upto=30, phase=3,
                          say="And it climbs again. Edge to edge, through the middle. That's what balance looks "
                              "like, and it lasts until one side becomes more eager."),
                     dict(upto=30, phase=3,
                          say="Notice that the pushes towards each edge don't need to reach it exactly. Value area "
                              "edges are zones, like any support or resistance. Price can stop a little short, or "
                              "poke a little beyond, and still be rejected."),
                 ]),
            dict(id="open", chapter="Where today opens", kind="compare", heading="Where today opens",
                 cols=["Today opens", "Often watched for", "Watch out for"],
                 rows=[["Inside yesterday's value", "Rotation inside value", "A break of either edge"],
                       ["Above value, accepted", "A move higher, away from value", "A slow drift back inside"],
                       ["Above value, rejected", "A move back through value", "A second push up"],
                       ["Below value", "The same ideas, upside down", "Fast moves both ways"]],
                 segs=[
                     dict(rows=0, say="Auction traders often start the day by asking where price opens compared "
                                      "with yesterday's value area."),
                     dict(rows=1, say="If it opens inside yesterday's value, many traders expect rotation inside "
                                      "that area, at least at first. But either edge can break."),
                     dict(rows=2, say="If it opens above value and is accepted there, the market may be moving to a "
                                      "higher area. Watch out for a slow drift back inside."),
                     dict(rows=3, say="If it opens above value but is rejected and comes back inside, some traders "
                                      "watch for a move back through the value area, sometimes all the way to the "
                                      "other edge."),
                     dict(rows=4, say="Below value, it's the same ideas, upside down. These are tendencies people "
                                      "watch for, not rules, so test them on your own market before you rely on "
                                      "them."),
                 ]),
            dict(id="plan", chapter="A worked plan", kind="pattern", fixed=True, path=_WP_PATH, noise=0.012,
                 panel=["Reject above VAH", "Sell 104.80", "Stop 105.80: 1.00", "POC 104.00: 0.8R",
                        "VAL 102.00: 2.8R"],
                 marks=[dict(kind="hline", y=0.60, label="VAH 105.00", dashed=True, phase=1),
                        dict(kind="hline", y=0.50, label="POC 104.00", color="accent", phase=1),
                        dict(kind="hline", y=0.30, label="VAL 102.00", dashed=True, phase=1),
                        dict(kind="arrow", at=13, where="high", text="REJECTED", dx=-4, dy=0.08, color="down",
                             phase=2),
                        dict(kind="hline", y=0.58, x0=13, label="SELL 104.80", color="entry", phase=3),
                        dict(kind="hline", y=0.68, x0=13, label="STOP 105.80", color="stop", phase=4)],
                 segs=[
                     dict(upto=13, phase=1, step=0,
                          say="Now a worked plan with example numbers, on an illustrative chart. Yesterday's value "
                              "area high is 105.00, the POC is 104.00, and the value area low is 102.00."),
                     dict(upto=15, phase=2, step=0,
                          say="Price pokes above the value area high to 105.60, then falls straight back inside. "
                              "That's a rejection."),
                     dict(upto=15, phase=3, step=1,
                          say="A trader plans a short, a sell, once price is back inside value, at 104.80."),
                     dict(upto=15, phase=4, step=2,
                          say="The stop goes above the rejection high, at 105.80. That's a risk of 1.00 per share "
                              "or unit."),
                     dict(upto=15, phase=4, step=3,
                          say="The first target is the POC, 104.00. That's a reward of only 0.80, or 0.8 R, which "
                              "means 0.8 times the risk. Less reward than risk. Many traders would skip that."),
                     dict(upto=15, phase=4, step=4,
                          say="A target at the value area low, 102.00, is 2.80 away, or 2.8 R. The far edge of "
                              "value is the classic rotation target."),
                     dict(upto=28, phase=4, step=4,
                          say="In this example, price reaches the POC, then stalls well above the value area low. "
                              "So the plan needs an answer for that too, like taking part of the trade off at the "
                              "POC. Decide it before you enter."),
                 ]),
            dict(id="fail", chapter="When rejection fails", kind="pattern", heading="REJECTION BECOMES ACCEPTANCE",
                 path=_RF_PATH, noise=0.012,
                 marks=[dict(kind="hline", y=0.60, label="VAH", dashed=True, phase=1),
                        dict(kind="hline", y=0.58, x0=13, label="SELL", color="entry", phase=1),
                        dict(kind="hline", y=0.68, x0=13, label="STOP", color="stop", phase=1),
                        dict(kind="arrow", at=16, where="high", text="BACK ABOVE", dx=-5, dy=0.10, color="up",
                             phase=2),
                        dict(kind="arrow", at=20, where="high", text="STOP HIT", dx=-3, dy=0.06, color="down",
                             phase=3)],
                 segs=[
                     dict(upto=15, phase=1,
                          say="Now an honest failure, also illustrative. Price pokes above the value area high and "
                              "drops back inside. It looks like a rejection, and the same kind of short is taken."),
                     dict(upto=18, phase=2,
                          say="But price doesn't keep falling. It turns, and climbs back above the value area high."),
                     dict(upto=21, phase=3,
                          say="It moves above the rejection high and hits the stop. A small, planned loss."),
                     dict(upto=25, phase=3,
                          say="What looked like rejection became acceptance. That happens often. It's exactly why "
                              "the stop sits beyond the rejection high, and why one trade never proves anything."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes.", show=None),
                dict(say="One: calling acceptance after a single candle. One close beyond a level is a start, not "
                         "acceptance.", show="1. Calling acceptance after one candle"),
                dict(say="Two: treating every wick as a rejection. Wicks happen all the time. Look for a quick move "
                         "away from an important level.", show="2. Treating every wick as a rejection"),
                dict(say="Three: expecting rotation in a trend. When price is accepted outside value, fading every "
                         "move back towards the middle can get expensive.", show="3. Expecting rotation in a trend"),
                dict(say="Four: changing your rule after the fact, so the chart fits your idea.",
                     show="4. Changing the rule after the fact"),
                dict(say="And five: taking trades with poor reward compared with risk, just because the level "
                         "looks good.", show="5. Ignoring reward vs risk"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Mark", "Yesterday's value"), ("Note", "Today's open"), ("Apply", "Your written rule"),
                        ("Label", "Accepted or rejected"), ("Review", "What came next")],
                 segs=[
                     dict(upto=0, say="Here's a practice routine. On a past chart, mark the previous session's value "
                                      "area high, POC and value area low."),
                     dict(upto=1, say="Note where the next session opens: inside value, above it, or below it."),
                     dict(upto=2, say="Each time price reaches an edge, apply one written acceptance rule, for "
                                      "example two half-hour closes beyond it."),
                     dict(upto=3, say="Label each test: accepted, or rejected."),
                     dict(upto=4, say="Then note what happened next. After twenty sessions, you'll know how your rule "
                                      "behaves on your market, before you ever trade it with real money."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price pokes above the line, then quickly falls back. This is called...",
                          options=["Acceptance", "Rejection", "Rotation"], answer=1,
                          pattern=dict(path=_REJ_PATH, noise=0.012, upto=16, phase=1, reveal_upto=16,
                                       reveal_phase=3, marks=_REJ_MARKS)),
                     dict(text="Price stays above a level for hours, and volume builds there. That suggests...",
                          options=["Acceptance", "Rejection", "A tail"], answer=0, tag="TIME AND VOLUME"),
                     dict(text="Example: sell 104.80, stop 105.80, target 104.00. Reward to risk?",
                          options=["0.8R", "1.8R", "2.8R"], answer=0, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price pokes above the line, then quickly falls back. What is "
                             "this called? A, acceptance. B, rejection. Or C, rotation.",
                          "The answer is B, rejection.",
                          "The market visited the higher prices and left them quickly, with little time spent "
                          "there.") +
                       _q(1, "Question two. Price stays above a level for hours, and volume builds there. What does "
                             "that suggest? A, acceptance. B, rejection. Or C, a tail.",
                          "The answer is A, acceptance.",
                          "Time and volume at a price are the signs of acceptance. It doesn't say how far price "
                          "will go next.") +
                       _q(2, "Question three, with example numbers. You sell at 104.80, with a stop at 105.80 and a "
                             "target at 104.00. What's the reward to risk? A, 0.8 R. B, 1.8 R. Or C, 2.8 R.",
                          "The answer is A, 0.8 R.",
                          "The risk is 1.00 and the reward is 0.80, so 0.8 R. A target at 102.00 would be 2.8 R.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Acceptance is time and volume at a price. Rejection is a quick move away from it.",
                     show="Acceptance = time + volume. Rejection = quick exit."),
                dict(say="Write down a rule for acceptance, like two half-hour closes beyond a level, and test it.",
                     show="Use a written, tested acceptance rule"),
                dict(say="In balance, price rotates between the edges of value, often through the POC.",
                     show="Balance: rotation edge to edge"),
                dict(say="Where today opens compared with yesterday's value gives useful context, not a forecast.",
                     show="The open vs yesterday's value = context"),
                dict(say="Check reward against risk before every trade, and keep the stop beyond the rejection.",
                     show="Check R. Stop beyond the rejection."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Smart Money and Order Flow lesson, the last one in this section, we'll look at "
                         "using order flow only as confirmation, and at the limits of the data behind it.",
                     show="Next: Order Flow Confirmation and Data Limits"),
                dict(say="Every lesson is in the Smart Money and Order Flow playlist. Try your acceptance rule on a "
                         "few past sessions first.", show="All lessons: the Smart Money & Order Flow playlist"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you in lesson 21"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-63  (topics 384, 385)
    "a63_order_flow_confirmation_limits": dict(
        code="A-63", track="A", topics=[384, 385], playlist=SMART,
        title="Order Flow Confirmation and Data Limits",
        titles=["How to Use Order Flow as Confirmation (Not a Signal): Delta, Absorption and Data Limits",
                "Order Flow for Beginners: Confirm a Planned Level, and Know the Limits of Your Data",
                "Order Flow Confirmation Explained: Delta Worked Example, Data Feeds and History Limits"],
        thumb=("ORDER FLOW", "CONFIRMATION", "& ITS LIMITS"), thumb_tag="SMART MONEY 21",
        thumb_setup="sweep", panel_tag="SMART MONEY\nlesson 21",
        level="Smart Money & Order Flow - lesson 21", seo_setup=None,
        extra_tags=["order flow trading", "order flow confirmation", "delta trading", "absorption order flow",
                    "footprint chart", "time and sales", "tick volume forex", "order flow data", "smart money concepts"],
        hashtags=["#orderflow", "#daytrading", "#futurestrading", "#smartmoney"],
        summary=("Lesson 21 of Smart Money & Order Flow at the ShinobiMaster Trading Academy, and the last lesson of "
                 "the section. Learn to use order flow only as confirmation at a level you planned in advance: what "
                 "absorption and a turn in delta look like, with a worked delta example in numbers. Then the honest "
                 "data limits: different feeds and markets, how trades are classified and grouped, and how little "
                 "history many platforms keep. Ends with a recap of the whole section. Illustrative examples only. "
                 "Not financial advice."),
        objectives=["What order flow shows, in plain words",
                    "Plan first, flow second: a step-by-step process",
                    "Absorption and delta, with example numbers",
                    "When there's no confirmation, and when flow is wrong",
                    "Data limits: feeds, aggregation and history",
                    "A recap of the Smart Money & Order Flow section, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="AN EXAMPLE PRICE CHART", path=_CONF_PATH,
                 noise=0.012, marks=[dict(kind="hline", y=0.40, dashed=True, phase=1)],
                 segs=[
                     dict(upto=14, phase=1,
                          say="Price is falling towards a level you marked before the session. This is the moment "
                              "many traders open their order flow tools."),
                     dict(upto=18, phase=1,
                          say="Used well, order flow can help you decide whether to take the trade you already "
                              "planned. Used badly, it turns every flicker into a reason to click."),
                     dict(upto=30, phase=1,
                          say="In this last lesson of the Smart Money and Order Flow section, you'll learn how to use "
                              "order flow only as confirmation, and the honest limits of the data behind it."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what order flow shows, in plain words.", show="What order flow shows"),
                dict(say="Then a simple process: plan first, flow second.", show="Plan first, flow second"),
                dict(say="Next, what confirmation looks like, with a worked delta example in numbers.",
                     show="Confirmation, with a delta example"),
                dict(say="Then the three big data limits: the feed, how the data is put together, and how much "
                         "history you get.", show="Data limits: feed, aggregation, history"),
                dict(say="And finally, an honest failure, common mistakes, a recap of the whole section, and a "
                         "quiz.", show="A failure, mistakes, a section recap, a quiz"),
            ]),
            dict(id="what", chapter="What order flow shows", kind="cards", heading="What order flow shows", segs=[
                dict(say="First, a quick reminder of what order flow is.", show=None),
                dict(say="Order flow means looking at the actual trades and orders behind each candle, not just the "
                         "candle's shape.", show="Order flow: the trades behind each candle"),
                dict(say="Time and sales lists every trade: its time, price and size. The order book, or depth of "
                         "market, shows waiting buy and sell orders near the price.",
                     show="Time and sales, and the order book"),
                dict(say="A footprint chart shows, inside each candle, how much traded at each price, split into "
                         "buying and selling.", show="Footprint: the volume inside each candle"),
                dict(say="Delta is aggressive buying minus aggressive selling. A buyer who takes the ask price "
                         "counts as buying. A seller who hits the bid counts as selling.",
                     show="DELTA = aggressive buys minus aggressive sells"),
                dict(say="That's a lot of detail, and it moves fast. Which is exactly why it works best as a final "
                         "check, not as the whole plan.", show="Lots of detail: best as a final check"),
            ]),
            dict(id="process", chapter="Plan first, flow second", kind="flow", heading="Plan first, flow second",
                 nodes=[("Plan", "Levels before the open"), ("Wait", "Price reaches a level"),
                        ("Check", "Does flow agree?"), ("Act", "Planned entry and stop"),
                        ("Or skip", "No agreement, no trade")],
                 segs=[
                     dict(upto=0, say="Here's the order that keeps order flow useful. First, the plan. Before the "
                                      "session, you mark your levels: from structure, from a volume profile, or "
                                      "from yesterday's range."),
                     dict(upto=1, say="Second, you wait. Nothing happens until price actually reaches one of your "
                                      "levels. You don't read order flow in the middle of nowhere."),
                     dict(upto=2, say="Third, at the level, you check whether the order flow agrees with your idea. "
                                      "For a long at support, you want to see selling dry up, and buying start to "
                                      "win."),
                     dict(upto=3, say="Fourth, if it agrees, you act, with the entry, stop and size you planned "
                                      "before. The flow doesn't change your risk."),
                     dict(upto=4, say="And fifth, if it doesn't agree, you skip. No confirmation, no trade. That "
                                      "step is the one that protects your account."),
                 ]),
            dict(id="confirm", chapter="What confirmation means", kind="cards", heading="What confirmation means",
                 segs=[
                     dict(say="So what does confirmation at a support level actually look like?", show=None),
                     dict(say="Selling slows down. Price may still dip, but each push lower brings less and less "
                              "selling.", show="Selling slows down"),
                     dict(say="Absorption. Sellers keep hitting the bid, but price stops falling. Someone is buying "
                              "everything they sell.", show="Absorption: heavy selling, price stops falling"),
                     dict(say="Delta turns. Bars with more aggressive selling give way to bars with more aggressive "
                              "buying.", show="Delta turns from negative to positive"),
                     dict(say="Price agrees too: a higher low, or a close back above the level. Order flow without "
                              "price agreeing is just noise.", show="Price agrees: a higher low, or a close above"),
                     dict(say="For a short at resistance, it's all the same ideas, upside down.",
                          show="At resistance: the same, upside down"),
                 ]),
            dict(id="delta", chapter="Delta, by hand", kind="compare", fixed=True,
                 heading="Delta at support (example numbers)",
                 cols=["Bar (example)", "Buys at the ask", "Sells at the bid", "Delta"],
                 rows=[["Bar 1", "300", "500", "-200"], ["Bar 2", "350", "600", "-250"],
                       ["Bar 3", "520", "400", "+120"], ["Bar 4", "610", "380", "+230"],
                       ["All four bars", "1,780", "1,880", "-100"]],
                 segs=[
                     dict(rows=0, say="Let's work an example by hand. Four 5 minute bars arrive at a planned support "
                                      "level. These are example numbers, in contracts."),
                     dict(rows=1, say="Bar 1. 300 contracts were bought at the ask, and 500 sold at the bid. Delta "
                                      "is 300 minus 500, which is minus 200. Sellers are in control."),
                     dict(rows=2, say="Bar 2 tests the level. 350 bought, 600 sold. Delta is minus 250, the most "
                                      "selling yet. But price doesn't break the level. That's possible absorption."),
                     dict(rows=3, say="Bar 3. 520 bought, 400 sold. Delta is plus 120. Buyers are now the more "
                                      "aggressive side."),
                     dict(rows=4, say="Bar 4. 610 bought, 380 sold. Delta is plus 230. Buying is growing, and price "
                                      "is lifting off the level."),
                     dict(rows=5, say="Now add up all four. 1,780 bought and 1,880 sold, so the total delta is still "
                                      "minus 100. The turn shows up bar by bar, not in the total. The order of the "
                                      "numbers matters more than any one number."),
                 ]),
            dict(id="chart", chapter="Confirmation at a level", kind="pattern", heading="CONFIRMATION (EXAMPLE)",
                 path=_CONF_PATH, noise=0.012,
                 marks=[dict(kind="hline", y=0.40, label="PLANNED SUPPORT", dashed=True, phase=1),
                        dict(kind="arrow", at=14, where="low", text="SELLING STALLS", dx=-4, dy=0.10,
                             color="accent", phase=2, until=4),
                        dict(kind="arrow", at=17, where="low", text="DELTA TURNS UP", dx=4.5, dy=0.08,
                             color="up", phase=3, until=4),
                        dict(kind="hline", y=0.45, x0=17, label="BUY", color="entry", phase=4),
                        dict(kind="hline", y=0.38, x0=17, label="STOP", color="stop", phase=4),
                        dict(kind="hline", y=0.59, x0=17, label="2R TARGET", color="target", dashed=True, phase=5)],
                 segs=[
                     dict(upto=14, phase=1,
                          say="Now the same idea on an illustrative price chart. The level was planned before the "
                              "session. Price falls towards it."),
                     dict(upto=15, phase=2,
                          say="Price reaches the support zone. In the order flow, heavy selling hits the bid, but "
                              "price stops falling. That's the absorption from our example."),
                     dict(upto=18, phase=3,
                          say="Price makes a slightly higher low, and the delta turns positive. Price and flow now "
                              "agree."),
                     dict(upto=18, phase=4,
                          say="Only now does the planned trade go on: a buy, with the stop below the level, exactly "
                              "where it was planned before the session."),
                     dict(upto=18, phase=5, say="The target is twice the risk, at 2 R."),
                     dict(upto=30, phase=5,
                          say="In this example, price reaches the target. But remember, order flow can improve your "
                              "timing at best. It doesn't turn a trade into a winner."),
                 ]),
            dict(id="noconfirm", chapter="No confirmation, no trade", kind="cards",
                 heading="No confirmation, no trade", segs=[
                     dict(say="Now the other side. What if the flow doesn't agree?", show=None),
                     dict(say="Price reaches your level, but selling keeps getting stronger, and every small bounce "
                              "is sold right away.", show="Selling keeps growing at the level"),
                     dict(say="Delta stays deeply negative, and price keeps making new lows through the zone.",
                          show="Delta stays negative, with new lows"),
                     dict(say="That's not confirmation. The plan says: skip the trade, or wait for a new setup.",
                          show="No confirmation = no trade"),
                     dict(say="Skipping can feel like missing out. But a skipped trade costs nothing, and a forced "
                              "one can cost a lot.", show="A skipped trade costs nothing"),
                     dict(say="Write the skipped trades in your journal too. Over time, they show whether your "
                              "confirmation rule is actually helping.", show="Journal the skipped trades too"),
                 ]),
            dict(id="feeds", chapter="Data limit 1: the feed", kind="cards", heading="Data limit 1: the feed",
                 segs=[
                     dict(say="Now the data limits. Order flow is only as good as the data behind it.", show=None),
                     dict(say="Futures trade on one central exchange, so a good futures feed sees nearly every trade "
                              "in that contract.", show="Futures: one exchange, fairly complete data"),
                     dict(say="US stocks trade on many exchanges, plus off-exchange venues. Your feed combines them, "
                              "but some of that volume is hard to read as buying or selling.",
                          show="Stocks: many venues, some off-exchange"),
                     dict(say="Spot forex has no central exchange at all. A broker's volume covers only its own "
                              "customers, or it's tick volume, a count of price changes.",
                          show="Spot forex: no central exchange"),
                     dict(say="Crypto trades on many separate exchanges. Each one shows only its own order flow.",
                          show="Crypto: each exchange shows only its own"),
                     dict(say="And even in one market, data vendors filter and time-stamp trades differently. Two "
                              "feeds can show different numbers for the same bar.", show="Different feeds, different numbers"),
                 ]),
            dict(id="aggregation", chapter="Data limit 2: aggregation", kind="cards",
                 heading="Data limit 2: aggregation", segs=[
                     dict(say="The second limit is how the data is put together.", show=None),
                     dict(say="Buy or sell is a label, not a fact. Most platforms count a trade at the ask as a buy "
                              "and at the bid as a sell. Trades in between need a rule, and platforms use different "
                              "ones.", show="Buy or sell? A classification rule"),
                     dict(say="Aggregation. One big order can fill as many small trades. Some feeds group them back "
                              "together and some don't, which changes how big the trades look.",
                          show="One big order can look like many small ones"),
                     dict(say="Settings. The row size in a footprint, the bar length, and the session hours all "
                              "change the numbers you see.", show="Row size, bar length and hours matter"),
                     dict(say="Speed. Order flow tools need fast, live data. A delayed or overloaded feed shows you "
                              "the past, not the present.", show="A slow feed shows the past"),
                     dict(say="So only compare numbers from the same platform, with the same settings.",
                          show="Compare only like with like"),
                 ]),
            dict(id="history", chapter="Data limit 3: history", kind="cards", heading="Data limit 3: history",
                 segs=[
                     dict(say="The third limit is history.", show=None),
                     dict(say="Many platforms keep detailed tick data for only a limited time. You might get months "
                              "of it, not years.", show="Tick history is often limited"),
                     dict(say="That makes testing hard. A rule you can only check on a few weeks of data is an easy "
                              "way to fool yourself.", show="Short history = easy to fool yourself"),
                     dict(say="Footprint patterns are also hard to write down as clear rules, so they're hard to "
                              "test fairly at all.", show="Hard to turn into clear rules"),
                     dict(say="So be careful with any order flow claim, including your own. Test what you can, keep "
                              "notes, and keep your size small while you learn.", show="Test what you can. Keep size small."),
                 ]),
            dict(id="markets", chapter="Order flow data by market", kind="compare", heading="Order flow data by market",
                 cols=["Market", "Where it trades", "Order flow data"],
                 rows=[["Futures", "One central exchange", "Usually the most complete"],
                       ["US stocks", "Many venues, some off-exchange", "Combined, with gaps"],
                       ["Spot forex", "No central exchange", "Broker or tick volume only"],
                       ["Crypto", "Many separate exchanges", "Each exchange is different"]],
                 segs=[
                     dict(rows=0, say="Here's the same idea as a table, in general terms. Check your own data "
                                      "provider for the details."),
                     dict(rows=1, say="Futures trade on one central exchange, so their order flow data is usually "
                                      "the most complete."),
                     dict(rows=2, say="US stocks trade on many venues, some of them off-exchange. You see a combined "
                                      "picture, with gaps."),
                     dict(rows=3, say="Spot forex has no central exchange, so there's no true market-wide volume. You "
                                      "see your broker's flow, or tick volume."),
                     dict(rows=4, say="And crypto trades on many separate exchanges, each with its own order flow. "
                                      "That's one reason many order flow traders focus on futures."),
                 ]),
            dict(id="fail", chapter="When the flow is wrong", kind="pattern", heading="WHEN THE FLOW IS WRONG",
                 path=_OFF_PATH, noise=0.012,
                 marks=[dict(kind="hline", y=0.40, label="PLANNED SUPPORT", dashed=True, phase=1),
                        dict(kind="hline", y=0.45, x0=15, label="BUY", color="entry", phase=2),
                        dict(kind="hline", y=0.38, x0=15, label="STOP", color="stop", phase=2),
                        dict(kind="arrow", at=20, where="low", text="STOP HIT", dx=-5, dy=0.10, color="down",
                             phase=3)],
                 segs=[
                     dict(upto=15, phase=1,
                          say="Now an honest failure, also illustrative. Price reaches the same kind of planned "
                              "support."),
                     dict(upto=17, phase=2,
                          say="Selling slows, delta turns positive, and price bounces. Everything on the checklist "
                              "agrees, so the planned buy goes on."),
                     dict(upto=21, phase=3,
                          say="Then a new wave of selling arrives. Price breaks below the level and hits the stop. "
                              "A small, planned loss."),
                     dict(upto=30, phase=3,
                          say="The flow was right for a few minutes, and then it changed. That's normal. "
                              "Confirmation can't see the next big order coming. Only the stop protects you from "
                              "that."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common order flow mistakes.", show=None),
                dict(say="One: watching order flow all day, with no levels. Without a plan, every flicker looks like "
                         "a signal.", show="1. Watching flow with no levels"),
                dict(say="Two: moving the stop because the flow looks strong. The stop comes from the plan, not "
                         "from the footprint.", show="2. Moving the stop because flow looks strong"),
                dict(say="Three: treating forex or crypto volume as if it were the whole market.",
                     show="3. Treating partial data as the whole market"),
                dict(say="Four: reading too much into one big trade. You never know why it happened, or whether it "
                         "was hedged somewhere else.", show="4. Reading too much into one big trade"),
                dict(say="And five: believing order flow shows what big players are planning. It shows what traded, "
                         "nothing more.", show="5. Thinking it shows anyone's plan"),
            ]),
            dict(id="section", chapter="Section recap", kind="cards", heading="The section, in one page", segs=[
                dict(say="This is the last lesson of the Smart Money and Order Flow section, so let's look back at "
                         "the whole section.", show=None),
                dict(say="Liquidity: many traders' stops and orders gather beyond obvious highs and lows, and price "
                         "often visits them.", show="Liquidity gathers beyond obvious highs and lows"),
                dict(say="Fair value gaps and order blocks: zones left behind by fast, one-sided moves, which traders "
                         "mark as possible reaction areas.", show="FVGs and order blocks: zones from fast moves"),
                dict(say="Volume profile and market profile: where the market did its business, with the point of "
                         "control, the value area, and volume nodes.", show="Profiles: POC, value area and nodes"),
                dict(say="Auction ideas: single prints, the initial balance, acceptance, rejection and rotation.",
                     show="Auction ideas: IB, singles, acceptance"),
                dict(say="And order flow: a final check at a planned level, with honest data limits.",
                     show="Order flow: a final check, with limits"),
                dict(say="Every one of these tools describes where trading happened, or might happen. None of them "
                         "removes risk. Your stop and your position size still come first.",
                     show="None removes risk. Stop and size come first."),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="In the plan-first approach, when do you check order flow?",
                          options=["Before marking any levels", "When price reaches a planned level",
                                   "All day, on every candle"], answer=1, tag="WHEN TO CHECK"),
                     dict(text="Example: 350 bought at the ask, 600 sold at the bid. What is the delta?",
                          options=["+250", "-250", "950"], answer=1, tag="EXAMPLE NUMBERS"),
                     dict(text="Why can spot forex volume be misleading?",
                          options=["No central exchange", "It is always delayed", "It only trades at night"],
                          answer=0, tag="DATA LIMITS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In the plan-first approach, when do you check order flow? A, "
                             "before marking any levels. B, when price reaches a planned level. Or C, all day, on "
                             "every candle.",
                          "The answer is B.",
                          "Levels come first. Order flow is a final check when price arrives at one of them, and "
                          "no confirmation means no trade.") +
                       _q(1, "Question two, with example numbers. 350 contracts were bought at the ask, and 600 sold "
                             "at the bid. What is the delta? A, plus 250. B, minus 250. Or C, 950.",
                          "The answer is B, minus 250.",
                          "Delta is aggressive buying minus aggressive selling. 350 minus 600 is minus 250. 950 is "
                          "the total volume, not the delta.") +
                       _q(2, "Question three. Why can spot forex volume be misleading? A, there's no central "
                             "exchange. B, it's always delayed. Or C, it only trades at night.",
                          "The answer is A.",
                          "With no central exchange, a broker only sees its own customers, or shows tick volume. "
                          "That's not the whole market.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Plan your levels first. Check order flow only when price reaches one of them.",
                     show="Levels first, flow second"),
                dict(say="Confirmation means selling slows, absorption appears, delta turns, and price agrees.",
                     show="Absorption, a delta turn, and price agreeing"),
                dict(say="No confirmation means no trade. And confirmed trades can still lose.",
                     show="No confirmation = no trade. Losses still happen."),
                dict(say="Data differs between feeds and markets, platforms classify and group trades differently, "
                         "and history is often short.", show="Feeds, aggregation and history all have limits"),
                dict(say="Keep your stop and size from the plan, whatever the flow looks like.",
                     show="The plan sets the stop and the size"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next in this track, we start a new playlist, Markets Beyond the Chart, with Volume Spread "
                         "Analysis, or VSA: reading volume and the size of each bar together.",
                     show="Next: Volume Spread Analysis (VSA)"),
                dict(say="All the Smart Money and Order Flow lessons stay together in their own playlist, so you can "
                         "rewatch the whole section in order.", show="Rewatch: the Smart Money & Order Flow playlist"),
                dict(say="Thanks for watching this section, and see you in the next lesson.",
                     show="See you in Markets Beyond the Chart"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-64  (topic 515)
    "a64_volume_spread_analysis": dict(
        code="A-64", track="A", topics=[515], playlist=BEYOND,
        title="Volume Spread Analysis (VSA)",
        titles=["Volume Spread Analysis (VSA) Explained for Beginners: No Demand, No Supply, Stopping Volume",
                "VSA Trading Explained Honestly: Effort vs Result, Bar by Bar (Beyond the Chart Lesson 1)",
                "How to Read Volume and Spread Together: Volume Spread Analysis With Examples"],
        thumb=("VOLUME", "SPREAD", "ANALYSIS"), thumb_tag="LESSON 1",
        thumb_setup="impulse", panel_tag="BEYOND THE CHART\nlesson 1",
        level="Markets Beyond the Chart - lesson 1", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("LuxAlgo - Volume Spread Analysis: definition and history",
                  "https://www.luxalgo.com/library/concept/volume-spread-analysis/"),
                 ("NEPSE Trading education - VSA: volume, spread and intent",
                  "https://stockeducation.nepsetrading.com/learn/tat-vsa")],
        extra_tags=["volume spread analysis", "vsa trading", "no demand bar", "no supply bar", "stopping volume",
                    "wyckoff effort vs result", "volume analysis", "tom williams vsa", "how to read volume"],
        hashtags=["#vsa", "#volumeanalysis", "#wyckoff", "#learntotrade"],
        summary=("Lesson 1 of Markets Beyond the Chart at the ShinobiMaster Trading Academy. Learn Volume Spread "
                 "Analysis (VSA), the approach Tom Williams developed from Richard Wyckoff's ideas: read each bar's "
                 "volume, spread (its range) and close against recent bars, and ask whether the result matched the "
                 "effort. Work through one bar with example numbers, then see no demand, no supply and stopping "
                 "volume on illustrative charts, and finish with the honest limits of the method. Not financial "
                 "advice."),
        objectives=["Where VSA comes from: Wyckoff and Tom Williams",
                    "Volume, spread and close: the three things VSA reads",
                    "Effort vs result, with a worked example in numbers",
                    "No demand and no supply bars",
                    "Stopping volume and the test",
                    "Context, honest limits, practice and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="AN EXAMPLE PRICE CHART", path=_SV_PATH,
                 noise=0.012, volume=True, vol=_SV_VOL, marks=[],
                 segs=[
                     dict(upto=14, phase=1,
                          say="Every candle comes with a volume bar underneath it. Most traders glance at it, and "
                              "move on."),
                     dict(upto=17, phase=1,
                          say="But look at this illustrative example. As price falls into the low, volume suddenly "
                              "explodes. And then price stops falling."),
                     dict(upto=30, phase=1,
                          say="Welcome to Markets Beyond the Chart, a new series about ideas that go beyond basic "
                              "price action. In this first lesson: Volume Spread Analysis, or VSA, a way of reading "
                              "volume and price together, bar by bar."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, where VSA comes from, and the older idea it's built on.", show="Where VSA comes from"),
                dict(say="Then the three things VSA reads on every bar: volume, spread and close.",
                     show="Volume, spread and close"),
                dict(say="Next, effort versus result, with a worked example in numbers.",
                     show="Effort vs result, in numbers"),
                dict(say="Then three classic VSA bars: no demand, no supply, and stopping volume.",
                     show="No demand, no supply, stopping volume"),
                dict(say="And finally, context, honest limits, a practice routine, and a quiz.",
                     show="Context, limits, practice, and a quiz"),
            ]),
            dict(id="history", chapter="Where VSA comes from", kind="cards", heading="Where VSA comes from", segs=[
                dict(say="First, a little history.", show=None),
                dict(say="In the early twentieth century, Richard Wyckoff studied how big operators moved prices, "
                         "and how price and volume behaved together.", show="Richard Wyckoff: price and volume together"),
                dict(say="One of his ideas was effort versus result. Volume is the effort. The price move is the "
                         "result. The two should roughly match.", show="Wyckoff: effort (volume) vs result (move)"),
                dict(say="Much later, Tom Williams, a British trader who had worked in a trading syndicate, built "
                         "on Wyckoff's ideas and developed Volume Spread Analysis.",
                     show="Tom Williams built VSA on Wyckoff's ideas"),
                dict(say="VSA tries to read the activity of large professional traders from each bar's volume, "
                         "spread and close.", show="Goal: read professional activity, bar by bar"),
                dict(say="Wyckoff is also known for other ideas, like phases of accumulation and distribution. We'll "
                         "stay with effort versus result here, because that's the part VSA uses most directly.",
                     show="VSA uses Wyckoff's effort vs result most"),
                dict(say="Keep one thing in mind from the start. Nobody can see anyone's intentions on a chart. VSA "
                         "is an interpretation, not a window into anyone's mind.", show="An interpretation, not mind reading"),
            ]),
            dict(id="three", chapter="Volume, spread and close", kind="cards", heading="Volume, spread and close",
                 segs=[
                     dict(say="VSA looks at three things on every bar.", show=None),
                     dict(say="Volume: how much traded during the bar.", show="VOLUME: how much traded"),
                     dict(say="Spread: the bar's range, from its high to its low. A wide spread is a big bar. A "
                              "narrow spread is a small one.", show="SPREAD: the range, from high to low"),
                     dict(say="Close: where the bar closes within its range. Near the high, in the middle, or near "
                              "the low.", show="CLOSE: near the high, the middle, or the low?"),
                     dict(say="Each one is judged against recent bars, not on its own. High volume means high "
                              "compared with the last few bars.", show="Always compared with recent bars"),
                     dict(say="So for every bar, a VSA trader asks three quick questions. Compared with the last ten "
                              "or twenty bars, is the volume high, average or low? Is the bar wide or narrow? And "
                              "did it close high, in the middle, or low?", show="Three questions for every bar"),
                     dict(say="One note: this spread isn't the bid ask spread you pay a broker. In VSA, it simply "
                              "means the size of the bar.", show="Not the bid-ask spread: the bar's size"),
                 ]),
            dict(id="anatomy", chapter="Spread and close", kind="anatomy", heading="Spread and close",
                 candles=[dict(o=0.22, h=0.86, l=0.18, c=0.80, name="WIDE BAR"),
                          dict(o=0.48, h=0.58, l=0.45, c=0.55, name="NARROW BAR"),
                          dict(o=0.72, h=0.74, l=0.12, c=0.50, name="CLOSE OFF LOW")],
                 segs=[
                     dict(upto=1, tags=["range"],
                          say="Here are three illustrative bars. The first is a wide bar: a big spread, from its "
                              "high down to its low."),
                     dict(upto=1, tags=["range", "close"],
                          say="It closes near its high. On an up bar, a close near the high shows buyers were still "
                              "in control at the end of the bar."),
                     dict(upto=2, tags=["1:range"],
                          say="The second bar has a narrow spread. Not much happened, whatever the volume was."),
                     dict(upto=3, tags=["2:lower wick", "2:close"],
                          say="The third bar fell a long way, but closed well off its low, near the middle. "
                              "Something stopped the fall during the bar. VSA traders pay close attention to bars "
                              "like this, especially when volume is very high."),
                 ]),
            dict(id="effort", chapter="Effort vs result", kind="cards", heading="Effort vs result", segs=[
                dict(say="Now the core idea: effort versus result.", show=None),
                dict(say="If volume is high and the bar is wide, in the direction of the move, effort and result "
                         "agree. The move looks healthy, for now.", show="High volume + wide bar: they agree"),
                dict(say="If volume is high but the bar is narrow, there's a lot of effort and little result. "
                         "Something may be absorbing that effort.", show="High volume + narrow bar: absorption?"),
                dict(say="If volume is low and price still moves easily, there's little effort. It may mean the "
                         "other side simply isn't there.", show="Low volume + a move: no one in the way?"),
                dict(say="And if volume is low on a small bar, at the top of a rally or the bottom of a dip, there "
                         "may be little interest. That's where no demand and no supply come from.",
                     show="Low volume + small bar: little interest"),
                dict(say="The question VSA keeps asking is simple. Did the result match the effort? And if not, "
                         "why not?", show="Did the result match the effort?"),
            ]),
            dict(id="numbers", chapter="Reading one bar", kind="compare", fixed=True,
                 heading="Reading one bar (example numbers)",
                 cols=["", "This bar", "Compared with recent bars"],
                 rows=[["Volume", "2,400", "2.4x the 1,000 average: high"],
                       ["Spread", "50.00 - 49.20 = 0.80", "0.4x the 2.00 average: narrow"],
                       ["Close", "49.80", "75% of the way up the bar"],
                       ["Read", "High effort, small result", "Possible absorption, after a fall"]],
                 segs=[
                     dict(rows=0, say="Let's read one bar with example numbers. Imagine the last ten bars averaged "
                                      "1,000 contracts of volume, and a spread of 2.00 points."),
                     dict(rows=1, say="This bar trades 2,400 contracts. 2,400 divided by 1,000 is 2.4, so volume is "
                                      "2.4 times the average. That's high effort."),
                     dict(rows=2, say="Its high is 50.00 and its low is 49.20, a spread of 0.80. That's only 0.4 "
                                      "times the average spread of 2.00. A narrow bar."),
                     dict(rows=3, say="It closes at 49.80. That's 0.60 above the low, out of a 0.80 range, so 75 "
                                      "percent of the way up the bar."),
                     dict(rows=4, say="So: lots of effort, a small result, and a close in the upper part of the bar. "
                                      "If this came after a fall, a VSA trader would ask whether buyers were "
                                      "absorbing the selling. It's a question to investigate, not a signal."),
                 ]),
            dict(id="nodemand", chapter="No demand", kind="pattern", heading="NO DEMAND (EXAMPLE)", path=_ND_PATH,
                 noise=0.012, volume=True, vol=_ND_VOL, marks=_ND_MARKS,
                 segs=[
                     dict(upto=14, phase=1,
                          say="Here's no demand on an illustrative chart, with volume underneath. Price has been "
                              "rallying on healthy, wide up bars."),
                     dict(upto=15, phase=2,
                          say="Then this bar. It's an up bar, but its spread is narrow, and its volume is lower than "
                              "the bars before it. Price edged higher, but few buyers joined in."),
                     dict(upto=15, phase=2,
                          say="VSA calls this no demand. In an uptrend, it can be an early sign that buyers are "
                              "losing interest, especially near resistance."),
                     dict(upto=25, phase=2,
                          say="In this example, price turns down soon after. But no demand bars also appear in "
                              "healthy uptrends, and often nothing follows. That's why VSA traders wait for "
                              "confirmation, like the next bar closing lower."),
                 ]),
            dict(id="nosupply", chapter="No supply", kind="pattern", heading="NO SUPPLY (EXAMPLE)", path=_NS_PATH,
                 noise=0.012, volume=True, vol=_NS_VOL,
                 marks=[dict(kind="arrow", at=12, where="high", text="NO SUPPLY?", dx=3, dy=0.30, color="accent",
                             phase=2)],
                 segs=[
                     dict(upto=12, phase=1,
                          say="No supply is the mirror image. Here, an illustrative uptrend pulls back."),
                     dict(upto=13, phase=2,
                          say="This down bar has a narrow spread, and its volume is lower than the bars before it. "
                              "Price dipped, but few sellers took part."),
                     dict(upto=13, phase=2,
                          say="VSA calls this no supply. In an uptrend, it can suggest the pullback is running out "
                              "of sellers."),
                     dict(upto=28, phase=2,
                          say="Here, price rises after it. Again, it's a clue that needs the right background, an "
                              "uptrend, and a confirming bar after it. It's not a buy signal by itself."),
                 ]),
            dict(id="stopping", chapter="Stopping volume", kind="pattern", heading="STOPPING VOLUME (EXAMPLE)",
                 path=_SV_PATH, noise=0.012, volume=True, vol=_SV_VOL,
                 marks=[dict(kind="arrow", at=15, where="high", text="VERY HIGH VOLUME", dx=5, dy=0.25,
                             color="accent", phase=2, until=3),
                        dict(kind="arrow", at=18, where="high", text="LOW-VOLUME TEST", dx=2, dy=0.30, color="up",
                             phase=3)],
                 segs=[
                     dict(upto=15, phase=1,
                          say="Now stopping volume, on another illustrative chart. Price falls hard, bar after bar."),
                     dict(upto=17, phase=2,
                          say="Then, at the low, volume explodes, far above anything before it. Price stops "
                              "falling, and the next bar closes well up. Heavy selling met heavy buying."),
                     dict(upto=17, phase=2,
                          say="VSA calls this stopping volume: in its interpretation, professional buying soaking up "
                              "the panic selling."),
                     dict(upto=19, phase=3,
                          say="A few bars later, price dips again on low volume, and holds above the low. VSA calls "
                              "that a test. Sellers had a chance to push it lower, and few showed up."),
                     dict(upto=30, phase=3,
                          say="In this example, price then rises. On another chart, a second wave of selling could "
                              "just as easily break the low. Stopping volume can stop a fall for a few bars, or for "
                              "months."),
                 ]),
            dict(id="names", chapter="More VSA names", kind="cards", heading="More VSA names", segs=[
                dict(say="VSA has many more named bars. Here are three you'll hear about often.", show=None),
                dict(say="An upthrust: price pushes above a recent high, then closes near its low, often on a wide "
                         "bar. It can trap eager buyers.", show="UPTHRUST: pushes up, closes near the low"),
                dict(say="A test: a dip into an earlier selling area on low volume, checking whether sellers are "
                         "still there.", show="TEST: a low-volume dip to check for sellers"),
                dict(say="A climax: a very wide bar on huge volume at the end of a long move, which can mark "
                         "exhaustion.", show="CLIMAX: huge volume at the end of a move"),
                dict(say="Different VSA teachers use slightly different names and rules. Focus on the logic, effort "
                         "versus result, rather than the labels.", show="Names vary. Focus on effort vs result."),
            ]),
            dict(id="context", chapter="Context comes first", kind="cards", heading="Context comes first", segs=[
                dict(say="Here's the part beginners often skip: context comes first.", show=None),
                dict(say="The same bar means different things in different places. A no demand bar near resistance "
                         "in a weak market matters more than one in the middle of a strong rally.",
                     show="Same bar, different place, different meaning"),
                dict(say="So VSA traders start with the background. Is the bigger trend up, down or sideways? Where "
                         "are the key levels?", show="Start with the trend and key levels"),
                dict(say="Then they look for a group of clues, not one bar. A signal bar, then a test, then price "
                         "confirming.", show="A group of clues, not one bar"),
                dict(say="And they wait for the next bar or two to confirm. If the next bar does the opposite of "
                         "what you expected, the read was wrong.", show="The next bars confirm, or cancel"),
                dict(say="A useful habit is to say your read in one plain sentence. In an uptrend, near resistance, "
                         "a no demand bar, waiting for a lower close. If you can't say it simply, skip it.",
                     show="Say the read in one sentence, or skip it"),
                dict(say="This is where VSA fits with what you may already know: support and resistance, trends and "
                         "market structure.", show="VSA adds to levels, trend and structure"),
            ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="Honest limits", segs=[
                dict(say="Now the honest limits.", show=None),
                dict(say="VSA is subjective. Wide, narrow, high and low all depend on what you compare with, so two "
                         "traders can read the same bar differently.", show="Subjective: two traders, two readings"),
                dict(say="It depends on good volume data. On spot forex, platforms often show tick volume, which is "
                         "only a rough stand-in for real volume.", show="It needs good volume data"),
                dict(say="It's easy in hindsight. On a finished chart, the important bars look obvious. In real "
                         "time, most bars mean nothing at all.", show="Easy in hindsight, hard in real time"),
                dict(say="Talk of professional or smart money is an interpretation. Nobody knows who traded, or why, "
                         "from one bar.", show="'Smart money' is an interpretation"),
                dict(say="And no method works every time. Test VSA ideas on past charts, write down your rules, then "
                         "practise in a demo account before using real money. This is education, not financial "
                         "advice.", show="Test first. Education, not advice."),
            ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Choose", "Past chart with volume"), ("Context", "Trend and levels"),
                        ("Spot", "One clear VSA bar"), ("Predict", "What should follow?"), ("Check", "The next bars")],
                 segs=[
                     dict(upto=0, say="Here's a practice routine. Choose a past chart in a market with real volume, "
                                      "like a futures contract or a large stock, and turn on the volume bars."),
                     dict(upto=1, say="Before looking at single bars, write down the context: the trend, and the "
                                      "nearest key levels."),
                     dict(upto=2, say="Find one clear example of a bar we covered: no demand, no supply, or stopping "
                                      "volume. Hide everything to the right of it."),
                     dict(upto=3, say="Write down what VSA would expect next, and what would prove that read wrong."),
                     dict(upto=4, say="Then reveal the next few bars, and record the result. After thirty examples, "
                                      "you'll have an honest idea of how useful it is on your market."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="After a rally, this up bar has a narrow spread and low volume. VSA calls it...",
                          options=["No demand", "No supply", "Stopping volume"], answer=0,
                          pattern=dict(path=_ND_PATH, noise=0.012, volume=True, vol=_ND_VOL, upto=15, phase=1,
                                       reveal_upto=15, reveal_phase=2, marks=_ND_MARKS)),
                     dict(text="Example: average volume 1,000. This bar trades 2,400. How many times the average?",
                          options=["0.4x", "2.4x", "24x"], answer=1, tag="EXAMPLE NUMBERS"),
                     dict(text="Which older idea is VSA built on?",
                          options=["Wyckoff's effort vs result", "Fibonacci ratios", "Moving average crossovers"],
                          answer=0, tag="WHERE IT COMES FROM"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. After a rally, this up bar has a narrow spread and low volume. "
                             "What does VSA call it? A, no demand. B, no supply. Or C, stopping volume.",
                          "The answer is A, no demand.",
                          "Price edged up, but few buyers took part. No supply is the mirror image, on a down bar "
                          "in a pullback.") +
                       _q(1, "Question two, with example numbers. The recent bars averaged 1,000 contracts of "
                             "volume. This bar trades 2,400. How many times the average is that? A, 0.4 times. B, "
                             "2.4 times. Or C, 24 times.",
                          "The answer is B, 2.4 times.",
                          "2,400 divided by 1,000 is 2.4. In VSA, that counts as high volume, high effort.") +
                       _q(2, "Question three. Which older idea is VSA built on? A, Wyckoff's effort versus result. B, "
                             "Fibonacci ratios. Or C, moving average crossovers.",
                          "The answer is A.",
                          "Tom Williams built VSA on Richard Wyckoff's ideas, especially comparing the effort, "
                          "volume, with the result, the price move.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="VSA was developed by Tom Williams, building on Richard Wyckoff's ideas.",
                     show="Tom Williams, building on Wyckoff"),
                dict(say="It reads three things on each bar, compared with recent bars: volume, spread and close.",
                     show="Volume, spread and close, vs recent bars"),
                dict(say="The core question is effort versus result. Did the move match the volume?",
                     show="Effort vs result"),
                dict(say="No demand, no supply and stopping volume are classic examples, but each needs context and "
                         "confirmation.", show="No demand, no supply, stopping volume"),
                dict(say="It's subjective, it needs good volume data, and it's far easier in hindsight. Test it "
                         "first.", show="Subjective and hindsight-prone. Test it."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Markets Beyond the Chart lesson, we'll look at two classic drawing tools: Gann "
                         "angles and Andrews' Pitchfork.", show="Next: Gann Angles and Andrews' Pitchfork"),
                dict(say="Every lesson in this series is in the Markets Beyond the Chart playlist, in order.",
                     show="All lessons: the Markets Beyond the Chart playlist"),
                dict(say="Thanks for watching, and see you in lesson two.", show="See you in lesson 2"),
            ]),
        ]),
}
