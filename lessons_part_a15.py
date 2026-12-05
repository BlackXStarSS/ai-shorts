"""lessons_part_a15.py - A-82 to A-86 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

ADVANCED = "Advanced Methods: Harmonics, Elliott & Wyckoff"

# Shared sources for the harmonic lessons (ratios checked 2026-12-05).
_SRC_CARNEY = ("Harmonic Trader - pattern definitions (Scott M. Carney)",
               "https://harmonictrader.com/harmonic-patterns/gartley-pattern/")
_SRC_ABCD = ("Harmonic Trader - AB=CD pattern", "https://harmonictrader.com/harmonic-patterns/abcd-pattern/")
_SRC_BABY = ("BabyPips - ABCD and three-drive patterns", "https://www.babypips.com/learn/forex/the-abcd-and-the-three-drive")
_SRC_FTMO3 = ("FTMO Academy - Three Drives pattern", "https://academy.ftmo.com/en/trading-glossary/three-drives")


# ------------------------------------------------------------------ chart helpers
# Every harmonic chart is built from example PRICES. _y() maps a price into the 0..1 chart space with
# a fixed range (lo..hi), so the waypoint candles really sit at the example prices and the drawn legs
# have exactly the ratios the narration gives (all checked in Python before writing).
def _y(p, lo, hi):
    return round(0.08 + 0.84 * (p - lo) / (hi - lo), 4)


def _legs(pts, names, lo, hi, lead, tail, pphase, lphase, ratios=(), color="accent", room=True):
    """A waypoint path through the named swing points, plus point labels, leg lines and dashed ratio lines.
    pts/lead/tail: [(candle, price)]. pphase/lphase: the phase each point label / leg line appears.
    ratios: [(i, j, text, phase)] = a dashed line from point i to point j with the ratio written on it."""
    full = list(lead) + list(pts) + list(tail)
    path = [[x, _y(p, lo, hi)] for x, p in full]
    marks = []
    for i, ((x, p), nm) in enumerate(zip(pts, names)):
        k = len(lead) + i
        nb = full[k - 1][1] if k > 0 else full[k + 1][1]
        marks.append(dict(kind="point", at=x, where="low" if p < nb else "high", label=nm, phase=pphase[i]))
    for i in range(len(pts) - 1):
        (x0, p0), (x1, p1) = pts[i], pts[i + 1]
        marks.append(dict(kind="seg", x0=x0, y0=_y(p0, lo, hi), x1=x1, y1=_y(p1, lo, hi), color=color,
                          phase=lphase[i]))
    for r in ratios:                # (i, j, text, phase[, where along the line the text sits, 0..1])
        a, b, txt, ph = r[:4]
        f = r[4] if len(r) > 4 else 0.5
        (x0, p0), (x1, p1) = pts[a], pts[b]
        y0, y1 = _y(p0, lo, hi), _y(p1, lo, hi)
        marks.append(dict(kind="seg", x0=x0, y0=y0, x1=x1, y1=y1, color="muted", dashed=True, phase=ph))
        marks.append(dict(kind="text", x=round(x0 + (x1 - x0) * f, 2), y=round(y0 + (y1 - y0) * f, 4), text=txt,
                          color="text", size=22, phase=ph))
    if room:                       # invisible mark: extra headroom so top labels stay clear of the heading
        marks.append(dict(kind="text", x=0, y=1.06, text=" ", phase=1))
    return path, marks


def _hl(price, lo, hi, label, color, phase, x0=None, dashed=False, until=None):
    m = dict(kind="hline", y=_y(price, lo, hi), label=label, color=color, phase=phase, dashed=dashed)
    if x0 is not None:
        m["x0"] = x0
    if until is not None:
        m["until"] = until
    return m


def _zone(p0, p1, lo, hi, label, phase, x0, x1=None, color="level"):
    m = dict(kind="zone", y0=_y(p0, lo, hi), y1=_y(p1, lo, hi), label=label, color=color, phase=phase, x0=x0)
    if x1 is not None:
        m["x1"] = x1
    return m


# ------------------------------------------------------------------ A-82 data (example numbers)
# Bullish ABCD (classic): A 300 -> B 200 (AB = 100). C = 200 + 0.618 x 100 = 261.8 (BC = 61.8 = 0.618 AB).
# D = C - AB = 161.8, so CD = 100 = AB, and CD / BC = 100 / 61.8 = 1.618 (the reciprocal of 0.618).
# Alternate: C at 0.786 -> 278.6, D = 178.6, CD / BC = 100 / 78.6 = 1.272.
_AB_LO, _AB_HI = 140, 310
_AB_PTS = [(3, 300), (9, 200), (13, 261.8), (19, 161.8)]
_AB_PATH, _AB_MARKS = _legs(
    _AB_PTS, ["A 300", "B 200", "C 261.8", "D 161.8"], _AB_LO, _AB_HI,
    lead=[(0, 286)], tail=[(24, 205), (27, 196), (30, 214)],
    pphase=[1, 1, 2, 3], lphase=[1, 2, 3],
    ratios=[(0, 2, "0.618", 4), (1, 3, "1.618", 5)])
# The trade (A-82): zone 158-166 around D, entry 168, stop 152 (16), target 1 = 0.382 of CD = 200.0,
# target 2 = 0.618 of CD = 223.6.
_AB_TRADE = [dict(m, phase=1) for m in _AB_MARKS if m["kind"] != "text" or m["text"] == " "] + [
    _zone(158, 166, _AB_LO, _AB_HI, "ZONE 158-166", 1, x0=20, x1=26),
    _hl(168, _AB_LO, _AB_HI, "ENTRY 168", "entry", 2, x0=19),
    _hl(152, _AB_LO, _AB_HI, "STOP 152", "stop", 2, x0=19, dashed=True),
    _hl(200, _AB_LO, _AB_HI, "T1 200 (0.382 CD)", "target", 3, x0=19),
    _hl(223.6, _AB_LO, _AB_HI, "T2 223.6 (0.618 CD)", "target", 3, x0=19),
]
_AB_TRADE = [m for m in _AB_TRADE if not (m["kind"] == "seg" and m.get("dashed"))]

# Bullish Three Drives: each drive = 100, each correction = 0.618 of the drive = 61.8, and each new drive
# = 1.618 x the correction before it (100 / 61.8 = 1.618).
# 300 -> 200 (drive 1), up to 261.8, -> 161.8 (drive 2), up to 223.6, -> 123.6 (drive 3).
_TD_LO, _TD_HI = 110, 310
_TD_PTS = [(1, 300), (6, 200), (9, 261.8), (14, 161.8), (17, 223.6), (22, 123.6)]
_TD_PATH, _TD_MARKS = _legs(
    _TD_PTS, ["", "DRIVE 1", "", "DRIVE 2", "", "DRIVE 3"], _TD_LO, _TD_HI,
    lead=[(0, 292)], tail=[(28, 182), (31, 170), (34, 186)],
    pphase=[1, 1, 2, 2, 3, 3], lphase=[1, 2, 2, 3, 3],
    ratios=[(1, 2, "0.618", 4), (3, 4, "0.618", 4)])
_TD_MARKS = [m for m in _TD_MARKS if not (m["kind"] == "point" and not m["label"])]
_TD_MARKS += [_zone(118, 129, _TD_LO, _TD_HI, "ZONE", 5, x0=23, x1=29)]

# ------------------------------------------------------------------ A-83 data (example numbers)
# Bullish Gartley: X 100, A 200 (XA = 100). B = 200 - 0.618 x 100 = 138.2. C = 183.2 (BC = 45 = 0.728 of AB 61.8).
# D = 200 - 0.786 x 100 = 121.4. CD = 61.8 = AB (AB=CD), CD / BC = 61.8 / 45 = 1.373.
# Zone: 0.786 XA 121.4, AB=CD 121.4, 1.272 x BC from C = 126.0 -> zone 119-126.
# Trade: entry 124. T1 = 0.382 of CD = 145.0, T2 = 0.618 of CD = 159.6.
_GA_LO, _GA_HI = 90, 210
_GA_PTS = [(4, 100), (11, 200), (16, 138.2), (21, 183.2), (28, 121.4)]
_GA_PATH, _GA_MARKS = _legs(
    _GA_PTS, ["X 100", "A 200", "B 138.2", "C 183.2", "D 121.4"], _GA_LO, _GA_HI,
    lead=[(0, 128)], tail=[(33, 146), (36, 141), (38, 148)],
    pphase=[1, 1, 2, 3, 4], lphase=[1, 2, 3, 4],
    ratios=[(0, 2, "0.618", 2), (0, 4, "0.786", 5)])
_GA_TRADE = [dict(m, phase=1) for m in _GA_MARKS if not (m["kind"] == "seg" and m.get("dashed"))
             and not (m["kind"] == "text" and m["text"] != " ")] + [
    _zone(119, 126, _GA_LO, _GA_HI, "ZONE 119-126", 1, x0=29, x1=35),
    _hl(124, _GA_LO, _GA_HI, "ENTRY 124", "entry", 2, x0=29),
    _hl(110, _GA_LO, _GA_HI, "TIGHT STOP 110", "stop", 3, x0=29, dashed=True),
    _hl(99, _GA_LO, _GA_HI, "WIDE STOP 99", "stop", 3, x0=29, dashed=True),
    _hl(145, _GA_LO, _GA_HI, "T1 145 (0.382 CD)", "target", 4, x0=29),
    _hl(159.6, _GA_LO, _GA_HI, "T2 159.6 (0.618 CD)", "target", 4, x0=29),
]

# Bullish Bat: X 100, A 200. B = 150 (0.50 of XA). C = 175 (BC = 25 = 0.50 of AB 50).
# D = 200 - 0.886 x 100 = 111.4. CD = 63.6 = 1.272 x AB, CD / BC = 63.6 / 25 = 2.544.
_BA_LO, _BA_HI = 90, 210
_BA_PTS = [(4, 100), (11, 200), (16, 150), (20, 175), (28, 111.4)]
_BA_PATH, _BA_MARKS = _legs(
    _BA_PTS, ["X 100", "A 200", "B 150", "C 175", "D 111.4"], _BA_LO, _BA_HI,
    lead=[(0, 126)], tail=[(33, 133), (36, 128), (38, 136)],
    pphase=[1, 1, 2, 3, 4], lphase=[1, 2, 3, 4],
    ratios=[(0, 2, "0.50", 2), (0, 4, "0.886", 5)])
_BA_MARKS += [_hl(100, _BA_LO, _BA_HI, "X: THE LINE IN THE SAND", "stop", 6, x0=24, dashed=True)]

# ------------------------------------------------------------------ A-84 data (example numbers)
# Extension levels of XA (X 100, A 200), measured down from A: 1.27 -> 73, 1.414 -> 58.6, 1.618 -> 38.2.
# Bullish Butterfly: B 121.4 (0.786 XA), C 170 (BC 48.6 = 0.618 of AB 78.6), D 73 (1.27 XA).
# CD = 97: CD / BC = 1.996 (about 2.0), CD / AB = 1.234. BC x 2.0 from C = 72.8 -> zone 70-76.
# Trade: entry 77, stop 66 (11), T1 = 0.382 CD = 110.1, T2 = 0.618 CD = 132.9.
_BF_LO, _BF_HI = 55, 210
_BF_PTS = [(4, 100), (11, 200), (17, 121.4), (21, 170), (29, 73)]
_BF_PATH, _BF_MARKS = _legs(
    _BF_PTS, ["X 100", "A 200", "B 121.4", "C 170", "D 73"], _BF_LO, _BF_HI,
    lead=[(0, 128)], tail=[(34, 111), (37, 102), (39, 107)],
    pphase=[1, 1, 2, 3, 4], lphase=[1, 2, 3, 4],
    ratios=[(0, 2, "0.786", 2), (1, 4, "1.27 XA", 5, 0.72)])
_BF_MARKS += [_hl(100, _BF_LO, _BF_HI, "X LEVEL", "muted", 5, x0=4, dashed=True)]
_BF_TRADE = [dict(m, phase=1) for m in _BF_MARKS if not (m["kind"] == "seg" and m.get("dashed"))
             and not (m["kind"] == "text" and m["text"] != " ") and m["kind"] != "hline"] + [
    _zone(70, 76, _BF_LO, _BF_HI, "ZONE 70-76", 1, x0=30, x1=36),
    _hl(77, _BF_LO, _BF_HI, "ENTRY 77", "entry", 2, x0=30),
    _hl(66, _BF_LO, _BF_HI, "STOP 66", "stop", 2, x0=30, dashed=True),
    _hl(110.1, _BF_LO, _BF_HI, "T1 110.1 (0.382 CD)", "target", 3, x0=30),
    _hl(132.9, _BF_LO, _BF_HI, "T2 132.9 (0.618 CD)", "target", 3, x0=30),
]

# Bullish Crab: B 138.2 (0.618 XA), C 190 (BC 51.8 = 0.838 of AB 61.8), D 38.2 (1.618 XA).
# CD = 151.8: CD / BC = 2.931 (inside 2.24 - 3.618).
_CR_LO, _CR_HI = 25, 210
_CR_PTS = [(4, 100), (10, 200), (14, 138.2), (18, 190), (29, 38.2)]
_CR_PATH, _CR_MARKS = _legs(
    _CR_PTS, ["X 100", "A 200", "B 138.2", "C 190", "D 38.2"], _CR_LO, _CR_HI,
    lead=[(0, 125)], tail=[(34, 88), (37, 79), (39, 92)],
    pphase=[1, 1, 2, 3, 4], lphase=[1, 2, 3, 4],
    ratios=[(0, 2, "0.618", 2), (1, 4, "1.618 XA", 5, 0.72)])
_CR_MARKS += [_hl(100, _CR_LO, _CR_HI, "X LEVEL", "muted", 5, x0=4, dashed=True)]

# Bullish Deep Crab: B 111.4 (0.886 XA), C 150 (BC 38.6 = 0.436 of AB 88.6), D 38.2 (1.618 XA).
# CD = 111.8: CD / BC = 2.896, CD / AB = 1.262.
_DC_PTS = [(4, 100), (10, 200), (16, 111.4), (20, 150), (29, 38.2)]
_DC_PATH, _DC_MARKS = _legs(
    _DC_PTS, ["X 100", "A 200", "B 111.4", "C 150", "D 38.2"], _CR_LO, _CR_HI,
    lead=[(0, 124)], tail=[(34, 84), (37, 76), (39, 88)],
    pphase=[1, 1, 2, 3, 4], lphase=[1, 2, 3, 4],
    ratios=[(0, 2, "0.886", 2), (1, 4, "1.618 XA", 5, 0.72)])

# ------------------------------------------------------------------ A-85 data (example numbers)
# Bullish Shark (X-A-B-C-D labels; Carney's own labels are O-X-A-B-C): X 100, A 150, B 130, C 160, D 100.
# C = 1.5 x AB beyond A ((160 - 130) / 20). CD / BC = 60 / 30 = 2.0. D = 1.0 of XC (60 / 60).
# Zone: 0.886 XC = 106.84, 1.13 XC = 92.2; CD 1.618 BC = 111.46, 2.24 BC = 92.8 -> overlap 92.8 to 106.8.
# Trade: entry 104, stop 91 (13). T1 = 0.382 CD = 122.9 (1.46R), T2 = 0.618 CD = 137.1 (2.54R).
_SH_LO, _SH_HI = 85, 168
_SH_PTS = [(4, 100), (10, 150), (14, 130), (19, 160), (28, 100)]
_SH_PATH, _SH_MARKS = _legs(
    _SH_PTS, ["X 100", "A 150", "B 130", "C 160", "D 100"], _SH_LO, _SH_HI,
    lead=[(0, 118)], tail=[(33, 124), (36, 118), (38, 126)],
    pphase=[1, 1, 2, 3, 4], lphase=[1, 2, 3, 4],
    ratios=[(1, 3, "1.5 AB", 3, 0.45)])
_SH_MARKS += [_hl(150, _SH_LO, _SH_HI, "A LEVEL", "muted", 3, x0=10, dashed=True),
              _zone(92.8, 106.8, _SH_LO, _SH_HI, None, 5, x0=22, x1=34),
              dict(kind="text", x=34.5, y=_y(88.5, _SH_LO, _SH_HI), text="ZONE 92.8-106.8", color="level", size=22,
                   phase=5)]
_SH_TRADE = [dict(m, phase=1) for m in _SH_MARKS if m["kind"] in ("point", "seg", "zone") and not m.get("dashed")
             or m["kind"] == "text" and m["text"] in (" ", "ZONE 92.8-106.8")] + [
    _hl(104, _SH_LO, _SH_HI, "ENTRY 104", "entry", 2, x0=29),
    _hl(91, _SH_LO, _SH_HI, "STOP 91", "stop", 2, x0=29, dashed=True),
    _hl(122.9, _SH_LO, _SH_HI, "T1 122.9 (0.382 CD)", "target", 3, x0=29),
    _hl(137.1, _SH_LO, _SH_HI, "T2 137.1 (0.618 CD)", "target", 3, x0=29),
]

# Bullish Cypher: X 100, A 200, B 150 (0.50 XA), C 230 (XC = 130 = 1.30 x XA, inside 1.272 - 1.414),
# D = 230 - 0.786 x 130 = 127.8. Trade: entry 131, stop 113 (below 0.886 XC = 114.8, 18 risk),
# T1 = 0.382 CD = 166.8 (about 2R), T2 = 0.618 CD = 191.0 (about 3.3R).
_CY_LO, _CY_HI = 85, 240
_CY_PTS = [(4, 100), (10, 200), (14, 150), (20, 230), (29, 127.8)]
_CY_PATH, _CY_MARKS = _legs(
    _CY_PTS, ["X 100", "A 200", "B 150", "C 230", "D 127.8"], _CY_LO, _CY_HI,
    lead=[(0, 122)], tail=[(34, 168), (37, 158), (39, 170)],
    pphase=[1, 1, 2, 3, 4], lphase=[1, 2, 3, 4],
    ratios=[(0, 2, "0.50", 2), (0, 3, "XC = 1.30 XA", 3, 0.45), (0, 4, "", 5)])
_CY_MARKS = [m for m in _CY_MARKS if not (m["kind"] == "text" and m["text"] == "")]
_CY_MARKS += [_hl(200, _CY_LO, _CY_HI, "A LEVEL", "muted", 3, x0=10, dashed=True),
              dict(kind="text", x=23.5, y=_y(108, _CY_LO, _CY_HI), text="D = 0.786 XC", color="text", size=22,
                   phase=5)]
_CY_TRADE = [dict(m, phase=1) for m in _CY_MARKS if m["kind"] in ("point", "seg") and not m.get("dashed")
             or m.get("text") == " "] + [
    _zone(124, 131, _CY_LO, _CY_HI, "ZONE 124-131", 1, x0=30, x1=36),
    _hl(131, _CY_LO, _CY_HI, "ENTRY 131", "entry", 2, x0=30),
    _hl(113, _CY_LO, _CY_HI, "STOP 113", "stop", 2, x0=30, dashed=True),
    _hl(166.8, _CY_LO, _CY_HI, "T1 166.8 (0.382 CD)", "target", 3, x0=30),
    _hl(191, _CY_LO, _CY_HI, "T2 191 (0.618 CD)", "target", 3, x0=30),
]

# ------------------------------------------------------------------ A-86 data (example numbers)
# Same Gartley as A-83 (X 100, A 200, B 138.2, C 183.2, D 121.4), now with an older swing low at 120 on the left.
# Tolerance example: +/- 0.03 around a ratio. B 0.588-0.648 -> 141.2 to 135.2. D 0.756-0.816 -> 124.4 to 118.4.
# Confluence: 0.786 XA = 121.4, AB=CD = 121.4, 1.272 BC = 125.96, old swing low 120 -> zone 119-126.
# (1.618 BC = 110.4 is far from the cluster, so it is left out.)
# Trade: entry 124, stop 110 (just beyond the 0.886 level 111.4, 14 risk), 7 shares = $98, T1 145 = 1.5R.
_IV_LO, _IV_HI = 85, 210
_IV_PTS = [(9, 100), (16, 200), (21, 138.2), (26, 183.2), (33, 121.4)]
_IV_LEAD = [(0, 150), (3, 120), (6, 139)]
_IV_NAMES = ["X 100", "A 200", "B 138.2", "C 183.2", "D 121.4"]
# Failure: a bounce to 140, then price falls through the stop (110) and X (100), to 88.
_IV_PATH, _IV_MARKS = _legs(_IV_PTS, _IV_NAMES, _IV_LO, _IV_HI, lead=_IV_LEAD,
                            tail=[(36, 140), (41, 88), (42, 92)], pphase=[1] * 5, lphase=[1] * 4)
_IV_FAIL = _IV_MARKS + [
    _zone(119, 126, _IV_LO, _IV_HI, None, 1, x0=31, x1=40),
    _hl(124, _IV_LO, _IV_HI, "ENTRY 124", "entry", 2, x0=34),
    _hl(110, _IV_LO, _IV_HI, "STOP 110", "stop", 2, x0=34, dashed=True),
    _hl(100, _IV_LO, _IV_HI, "X 100", "muted", 3, x0=9, dashed=True),
    dict(kind="arrow", at=40, where="low", text="INVALIDATED", dx=-7.0, dy=0.10, color="down", phase=4),
]
# Success version with the confluence levels.
_CF_PATH, _CF_MARKS = _legs(_IV_PTS, _IV_NAMES, _IV_LO, _IV_HI, lead=_IV_LEAD,
                            tail=[(38, 147), (41, 141)], pphase=[1] * 5, lphase=[1] * 4)
_CF_MARKS += [
    _hl(120, _IV_LO, _IV_HI, "OLD LOW 120", "muted", 2, x0=3, dashed=True),
    _hl(121.4, _IV_LO, _IV_HI, "121.4: 0.786 + AB=CD", "level", 3, x0=27),
    _hl(126, _IV_LO, _IV_HI, "126: 1.272 BC", "level", 4, x0=27),
    _zone(119, 126, _IV_LO, _IV_HI, None, 5, x0=30, x1=40, color="accent"),
    dict(kind="text", x=25.5, y=_y(112, _IV_LO, _IV_HI), text="ZONE 119-126", color="accent", size=22, phase=5),
]
_IV_INTRO = [m for m in _IV_MARKS if m["kind"] == "seg" or m.get("text") == " "]


LESSONS = {
    # ------------------------------------------------------------------ A-82  (topics 492, 500)
    "a82_abcd_three_drives": dict(
        code="A-82", track="A", topics=[492, 500], playlist=ADVANCED,
        title="ABCD and Three Drives",
        titles=["ABCD Pattern and Three Drives Pattern Explained: Harmonic Trading Basics With Real Maths",
                "AB=CD and Three Drives for Traders: Ratios, Entry, Stop and Targets (Advanced Lesson 1)",
                "Harmonic Patterns, Honestly: The ABCD and Three Drives, Step by Step"],
        thumb=("ABCD &", "THREE DRIVES", "EXPLAINED"), thumb_tag="ADVANCED 1",
        thumb_setup="impulse", panel_tag="ADVANCED\nlesson 1",
        level="Advanced Methods - lesson 1", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[_SRC_ABCD, _SRC_BABY, _SRC_FTMO3,
                 ("LuxAlgo Library - ABCD", "https://www.luxalgo.com/library/concept/abcd/")],
        extra_tags=["abcd pattern", "ab=cd pattern", "three drives pattern", "harmonic patterns explained",
                    "harmonic trading for beginners", "fibonacci patterns", "potential reversal zone",
                    "abcd pattern trading", "advanced technical analysis"],
        hashtags=["#harmonicpatterns", "#abcdpattern", "#technicalanalysis", "#learntotrade"],
        summary=("Lesson 1 of Advanced Methods: Harmonics, Elliott & Wyckoff at the ShinobiMaster Trading Academy. "
                 "Learn how harmonic traders measure legs with Fibonacci ratios, then the two simplest harmonic "
                 "shapes: the ABCD (AB=CD) and the Three Drives. Every ratio is worked out from example numbers, "
                 "followed by a planned trade with a completion zone, a stop, targets at retracements of the CD leg "
                 "and a position size. These methods are subjective and rule-heavy, so we cover honestly how they "
                 "fail. Includes a quiz. Not financial advice."),
        objectives=["What a harmonic pattern is, and its honest limits",
                    "How to measure a leg as a Fibonacci ratio",
                    "The ABCD: classic and alternate ratios",
                    "Three Drives: three pushes and two corrections",
                    "A planned trade: zone, confirmation, stop, targets",
                    "How these patterns fail, practice and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", fixed=True, heading="AN EXAMPLE PRICE CHART",
                 path=_AB_PATH, marks=[m for m in _AB_MARKS if m["kind"] != "point" and m.get("color") != "muted"
                                       and m["kind"] != "text" or m.get("text") == " "],
                 noise=0.015, segs=[
                     dict(upto=31, phase=1,
                          say="Price falls, bounces, then falls again by almost exactly the same distance, and turns. "
                              "Harmonic traders measure swings like these with Fibonacci ratios, and plan for them."),
                     dict(upto=31, phase=3,
                          say="Welcome to Advanced Methods, a new playlist on harmonics, Elliott Wave and Wyckoff. These "
                              "are subjective, rule-heavy methods. Study them critically, and test everything."),
                     dict(upto=31, phase=3,
                          say="Today you'll learn the two simplest harmonic shapes, the ABCD and the Three Drives, with "
                              "every ratio worked out by hand, and an honest look at how they fail."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a harmonic pattern is, and why you should be careful with it.",
                     show="What harmonic patterns are"),
                dict(say="Then how to measure one swing as a ratio of another.", show="Measuring legs as ratios"),
                dict(say="Next, the ABCD pattern, with its classic and alternate ratios, worked out on a chart.",
                     show="The ABCD pattern, step by step"),
                dict(say="Then the Three Drives pattern: three pushes, and two corrections.",
                     show="The Three Drives pattern"),
                dict(say="And finally, a planned trade with a stop and targets, how these patterns fail, a practice "
                         "routine, and a quiz.", show="A planned trade, failures, and a quiz"),
            ]),
            dict(id="whatis", chapter="What harmonics are", kind="cards", heading="What harmonic patterns are",
                 segs=[
                     dict(say="Let's start with the idea.", show=None),
                     dict(say="A harmonic pattern is a zigzag of price swings, where each swing has a set size compared "
                              "with the swing before it. Each swing is called a leg.",
                          show="A zigzag of legs with set size ratios"),
                     dict(say="The sizes are measured with Fibonacci ratios, like zero point six one eight, the same "
                              "numbers you may know from Fibonacci retracements.",
                          show="Measured with Fibonacci ratios"),
                     dict(say="The idea goes back to H. M. Gartley in the nineteen thirties. Later traders, especially "
                              "Scott Carney, gave each pattern exact ratio rules.",
                          show="Gartley (1930s), exact ratios later (Carney)"),
                     dict(say="The goal is to mark a completion zone: an area where the last leg might end and price "
                              "might turn. Some traders call it the potential reversal zone.",
                          show="Goal: a COMPLETION ZONE where price may turn"),
                     dict(say="Be clear about one thing from the start. The ratios are just measurements. Markets don't "
                              "have to respect them, and often don't.",
                          show="Measurements, not laws of the market"),
                 ]),
            dict(id="measure", chapter="Measuring a leg", kind="cards", fixed=True,
                 heading="Measuring a leg (example numbers)", segs=[
                     dict(say="Every harmonic rule compares one leg with another. Here's how, with example numbers.",
                          show=None),
                     dict(say="Price falls from three hundred to two hundred. That leg is one hundred points long.",
                          show="Leg 1: 300 down to 200 = 100 points"),
                     dict(say="Then price bounces to two hundred sixty one point eight. That leg is sixty one point "
                              "eight points.", show="Leg 2: 200 up to 261.8 = 61.8 points"),
                     dict(say="Divide the second leg by the first. Sixty one point eight divided by one hundred is zero "
                              "point six one eight.", show="61.8 ÷ 100 = 0.618"),
                     dict(say="Below one, the second leg is a retracement: it gave back part of the first leg. Above "
                              "one, it's an extension: it went further than the first leg.",
                          show="Under 1 = retracement. Over 1 = extension."),
                 ]),
            dict(id="abcd", chapter="The ABCD pattern", kind="cards", heading="The ABCD pattern", segs=[
                dict(say="The simplest harmonic shape is the ABCD, also written A B equals C D.", show=None),
                dict(say="It has four points and three legs. In a bullish ABCD, price falls from A to B.",
                     show="Bullish: A falls to B"),
                dict(say="Then it bounces from B to C, but doesn't get back above A.",
                     show="B bounces to C, below A"),
                dict(say="Then it falls again from C to D. The idea is that the C to D leg is about the same size as "
                         "the A to B leg. That's where the name comes from.", show="C falls to D: CD ≈ AB"),
                dict(say="Many traders also like the two legs to take a similar number of candles. That's called time "
                         "symmetry.", show="Time symmetry: similar number of candles"),
                dict(say="A bearish ABCD is the mirror image. Price rallies A to B, dips to C, then rallies again to D, "
                         "where traders look for a possible short.", show="Bearish = mirror image, short at D"),
            ]),
            dict(id="abcdrules", chapter="ABCD ratio rules", kind="compare", fixed=True,
                 heading="ABCD ratio rules (common versions)",
                 cols=["", "BC as a ratio of AB", "CD as a ratio of BC"],
                 rows=[["Classic", "0.618", "1.618"], ["Alternate", "0.786", "1.272"],
                       ["Allowed range", "about 0.382 to 0.886", "about 1.13 to 2.618"],
                       ["Main idea", "C stays below A", "CD ≈ AB (or 1.272 × AB)"]],
                 segs=[
                     dict(rows=0, say="Here are the ratio rules most sources use for the ABCD. Common versions differ a "
                                      "little, so treat these as typical values, not laws."),
                     dict(rows=1, say="In the classic version, C retraces zero point six one eight of the A B leg. Then C "
                                      "D is one point six one eight times the B C leg."),
                     dict(rows=2, say="In the alternate version, C retraces deeper, to zero point seven eight six. Then C "
                                      "D is one point two seven two times B C."),
                     dict(rows=3, say="Notice they're pairs. A shallower bounce needs a bigger multiple for C D to match A "
                                      "B, and a deeper bounce needs a smaller one."),
                     dict(rows=4, say="The main idea is simple: C stays below A, and C D ends up about the same size as A "
                                      "B. Some versions also accept an extended C D, one point two seven two times A B."),
                 ]),
            dict(id="abcdchart", chapter="ABCD on a chart", kind="pattern", fixed=True,
                 heading="A BULLISH ABCD (EXAMPLE)", path=_AB_PATH, marks=_AB_MARKS, noise=0.015,
                 segs=[
                     dict(upto=10, phase=1,
                          say="Here's an illustrative chart, made-up data with example numbers. Price falls from A at "
                              "three hundred to B at two hundred. The A B leg is one hundred points."),
                     dict(upto=14, phase=2,
                          say="Then it bounces to C, at two hundred sixty one point eight. That's the classic zero point "
                              "six one eight retracement."),
                     dict(upto=20, phase=3,
                          say="Then price falls from C to D, at one hundred sixty one point eight. The C D leg is "
                              "exactly one hundred points, the same as A B."),
                     dict(upto=20, phase=4,
                          say="The dashed lines show the ratios. B C is zero point six one eight of A B. Both legs down "
                              "also take six candles: time symmetry."),
                     dict(upto=20, phase=5,
                          say="And C D is one point six one eight times B C. Two measurements point to the same price. "
                              "That agreement is what harmonic traders look for."),
                     dict(upto=31, phase=5,
                          say="Here, price turns up from D. Remember, this chart was made to show the idea neatly. On "
                              "real charts, price often runs straight through D."),
                 ]),
            dict(id="findd", chapter="Working out D", kind="compare", fixed=True,
                 heading="Projecting D (example numbers)",
                 cols=["", "Calculation", "Result"],
                 rows=[["AB leg", "300 − 200", "100 points"], ["C (0.618 of AB)", "200 + (100 × 0.618)", "261.8"],
                       ["D (CD = AB)", "261.8 − 100", "161.8"], ["Check: CD ÷ BC", "100 ÷ 61.8", "1.618"],
                       ["Alternate C at 0.786", "C 278.6, D 278.6 − 100", "D 178.6 (CD = 1.272 BC)"]],
                 segs=[
                     dict(rows=0, say="Here's the key skill: projecting D before price gets there. Same example numbers."),
                     dict(rows=1, say="The A B leg is three hundred minus two hundred: one hundred points."),
                     dict(rows=2, say="C retraces zero point six one eight of that, so C is two hundred plus sixty one "
                                      "point eight: two hundred sixty one point eight."),
                     dict(rows=3, say="Once C is in place, you project D by measuring one hundred points down from C. "
                                      "That gives one hundred sixty one point eight."),
                     dict(rows=4, say="Check it with the second rule. C D of one hundred, divided by B C of sixty one "
                                      "point eight, is one point six one eight. Both rules agree."),
                     dict(rows=5, say="If C had reached zero point seven eight six instead, D would be one hundred seventy "
                                      "eight point six. And remember, C is only known after price turns from it."),
                 ]),
            dict(id="drives", chapter="The Three Drives", kind="cards", heading="The Three Drives pattern", segs=[
                dict(say="Now the second pattern: the Three Drives.", show=None),
                dict(say="It's three pushes in the same direction, each one making a new low in a bullish version, or a "
                         "new high in a bearish one.", show="Three pushes, each a new low (bullish)"),
                dict(say="Between the drives, there are two corrections, which are bounces against the trend.",
                     show="Two corrections between the drives"),
                dict(say="The idea is exhaustion. Each push still makes progress, but the trend is running out of "
                         "sellers, and after the third drive, price may turn.",
                     show="The idea: the trend is getting tired"),
                dict(say="A bearish Three Drives is the mirror image: three pushes up to new highs, and a possible short "
                         "after the third.", show="Bearish: three pushes up"),
            ]),
            dict(id="drivesrules", chapter="Three Drives ratios", kind="compare", fixed=True,
                 heading="Three Drives ratios (common versions)",
                 cols=["", "Common rule", "Our example"],
                 rows=[["Each correction", "0.618 to 0.786 of the drive before", "61.8 of 100 = 0.618"],
                       ["Drives 2 and 3", "1.272 to 1.618 of the correction before", "100 ÷ 61.8 = 1.618"],
                       ["Symmetry", "Similar sizes and candle counts", "Drives of 100 each"],
                       ["Drive ends", "Each a new low (bullish)", "200, 161.8, 123.6"]],
                 segs=[
                     dict(rows=0, say="Here are the ratio rules common versions use for the Three Drives, next to example "
                                      "numbers."),
                     dict(rows=1, say="Each correction retraces about zero point six one eight to zero point seven eight "
                                      "six of the drive before it. In our example, sixty one point eight out of one "
                                      "hundred."),
                     dict(rows=2, say="Drives two and three are about one point two seven two to one point six one eight "
                                      "times the correction before them. One hundred divided by sixty one point eight is "
                                      "one point six one eight."),
                     dict(rows=3, say="Traders also look for symmetry. Here, every drive is one hundred points."),
                     dict(rows=4, say="So the three drives end at two hundred, one hundred sixty one point eight, and one "
                                      "hundred twenty three point six. Each one is a new low."),
                 ]),
            dict(id="driveschart", chapter="Three Drives on a chart", kind="pattern", fixed=True,
                 heading="BULLISH THREE DRIVES (EXAMPLE)", path=_TD_PATH, marks=_TD_MARKS, noise=0.015,
                 segs=[
                     dict(upto=7, phase=1,
                          say="Here's another illustrative chart, with the same example numbers. Drive one falls from "
                              "three hundred to two hundred."),
                     dict(upto=15, phase=2,
                          say="A correction bounces to two hundred sixty one point eight. Then drive two falls to one "
                              "hundred sixty one point eight, another new low."),
                     dict(upto=23, phase=3,
                          say="A second correction reaches two hundred twenty three point six, and drive three falls to "
                              "one hundred twenty three point six."),
                     dict(upto=23, phase=4,
                          say="Each correction is zero point six one eight of the drive before it, and each drive is one "
                              "hundred points. The pattern is symmetrical."),
                     dict(upto=35, phase=5,
                          say="The third drive's zone can be projected once the second correction ends. Here, price "
                              "turns up from it. But a strong trend can easily make a fourth and fifth "
                              "drive. The pattern doesn't stop it."),
                 ]),
            dict(id="trade", chapter="Trading the zone", kind="pattern", fixed=True,
                 heading="PLANNING THE TRADE (EXAMPLE)", path=_AB_PATH, marks=_AB_TRADE, noise=0.015,
                 segs=[
                     dict(upto=20, phase=1,
                          say="Back to the ABCD. Harmonic traders don't treat D as one exact price. They draw a completion "
                              "zone around it. Here, one hundred fifty eight to one hundred sixty six, in example numbers."),
                     dict(upto=21, phase=2,
                          say="Reaching the zone is not a signal on its own. Many traders wait for a candle that rejects "
                              "the zone and closes back up. After that candle, the entry is one hundred sixty eight. The stop goes beyond the zone, at "
                              "one hundred fifty two. If price gets there, the pattern idea has failed."),
                     dict(upto=21, phase=3,
                          say="Targets are often set at retracements of the C D leg. Zero point three eight two of C D is "
                              "two hundred. Zero point six one eight of C D is two hundred twenty three point six."),
                     dict(upto=31, phase=3,
                          say="Here, price reaches the first target, and stalls below the second. Another time, it could "
                              "fall back through the stop. You plan for both."),
                 ]),
            dict(id="money", chapter="The trade in $", kind="cards", fixed=True,
                 heading="The trade in $ (example numbers)", segs=[
                     dict(say="Let's turn that plan into money, with example numbers. The account is ten thousand "
                              "dollars, and the rule is to risk one percent, which is one hundred dollars.",
                          show="Account $10,000 · risk 1% = $100"),
                     dict(say="Entry one hundred sixty eight, stop one hundred fifty two. That's sixteen dollars of risk "
                              "per share.", show="Entry $168, stop $152 = $16 a share"),
                     dict(say="One hundred divided by sixteen is six point two five, so you round down to six shares, "
                              "risking ninety six dollars.", show="$100 ÷ $16 = 6.25 → 6 shares, risk $96"),
                     dict(say="Target one at two hundred is thirty two dollars above entry: two R, or one hundred "
                              "ninety two dollars.", show="T1 $200: +$32 = 2R → +$192"),
                     dict(say="Target two at two hundred twenty three point six is fifty five dollars sixty above entry. "
                              "That's about three point five R, or about three hundred thirty four dollars.",
                          show="T2 $223.60: +$55.60 ≈ 3.5R → ≈ +$334"),
                     dict(say="And if the zone fails, you lose about ninety six dollars, plus fees and slippage. The "
                              "pattern gave you the idea. Your risk rule decided the size.",
                          show="Stop hit: −$96 plus fees and slippage"),
                 ]),
            dict(id="fail", chapter="How they fail", kind="cards", heading="How these patterns fail", segs=[
                dict(say="Now the honest part. These patterns fail often, and in predictable ways.", show=None),
                dict(say="Hindsight. On an old chart, it's easy to find the perfect ABCD. In real time, you don't know "
                         "where C is until price has already turned from it.",
                     show="Hindsight: C is only known after the fact"),
                dict(say="Seeing patterns that aren't there. Every chart is full of zigzags. If you look hard enough, "
                         "something always fits.", show="Every chart has zigzags. Something fits."),
                dict(say="Strong trends run through the zone. A third drive can become a fourth, and D can be just a "
                         "pause on the way down.", show="Strong trends run straight through"),
                dict(say="Loose ratios. If you accept any ratio from zero point three eight to zero point eight nine, "
                         "nearly every bounce qualifies, and the pattern means very little.",
                     show="Ratios too loose = everything qualifies"),
                dict(say="Nothing works every time. That's why the stop beyond the zone matters more than the pattern.",
                     show="The stop matters more than the pattern"),
            ]),
            dict(id="practice", chapter="Practice routine", kind="cards", heading="Practice routine", segs=[
                dict(say="Here's a practice routine that tests these patterns honestly.", show=None),
                dict(say="Write your rules first: which ratios count, and how wide the completion zone is.",
                     show="1. Write the ratio rules first"),
                dict(say="Use bar replay on past charts, so you can't see the future. Mark A, B and C only when they "
                         "are clearly finished.", show="2. Bar replay: hide the future"),
                dict(say="Project D, or the third drive, before price gets there. Write down the zone, the stop and the "
                         "targets.", show="3. Project the zone in advance"),
                dict(say="Step forward and record every result, including the ones that ran straight through.",
                     show="4. Record every result, hits and misses"),
                dict(say="After fifty or more patterns, you'll know whether they help you. Then demo trade before any "
                         "real money. This is not financial advice.", show="5. 50+ patterns, then demo first"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A falls from 300 to 200, then C is at 261.8. In a classic ABCD, where is D?",
                          options=["200", "161.8", "123.6"], answer=1, tag="PROJECT D"),
                     dict(text="In the classic ABCD, BC is 0.618 of AB. CD is about what multiple of BC?",
                          options=["0.618", "1.272", "1.618"], answer=2, tag="RECIPROCAL"),
                     dict(text="Price reaches the completion zone. What do many traders wait for?",
                          options=["A confirmation candle", "A second zone", "Nothing, buy the touch"], answer=0,
                          tag="CONFIRMATION"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price falls from three hundred to two hundred, then bounces to C "
                             "at two hundred sixty one point eight. In a classic ABCD, where is D? A, two hundred. B, one "
                             "hundred sixty one point eight. Or C, one hundred twenty three point six.",
                          "The answer is B, one hundred sixty one point eight.",
                          "C D is about the same size as A B, which is one hundred points. Two hundred sixty one point "
                          "eight minus one hundred is one hundred sixty one point eight.") +
                       _q(1, "Question two. In the classic ABCD, B C is zero point six one eight of A B. C D is about what "
                             "multiple of B C? A, zero point six one eight. B, one point two seven two. Or C, one point six "
                             "one eight.",
                          "The answer is C, one point six one eight.",
                          "A shallow zero point six one eight bounce pairs with a one point six one eight extension. A "
                          "deeper zero point seven eight six bounce pairs with one point two seven two.") +
                       _q(2, "Question three. Price reaches the completion zone. What do many traders wait for before "
                             "entering? A, a confirmation candle. B, a second zone. Or C, nothing, they buy the first touch.",
                          "The answer is A, a confirmation candle.",
                          "A zone is only an area to watch. A candle that rejects it shows that buyers are at least "
                          "showing up. It still doesn't guarantee anything, so the stop stays in place.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Harmonic patterns measure each leg as a Fibonacci ratio of another, to mark a completion "
                         "zone.", show="Legs measured as ratios → a completion zone"),
                dict(say="In an ABCD, C retraces part of A B, and C D is about the same size as A B. Zero point six one "
                         "eight pairs with one point six one eight.", show="ABCD: CD ≈ AB. 0.618 pairs with 1.618."),
                dict(say="Three Drives is three pushes with two corrections, each correction around zero point six one "
                         "eight to zero point seven eight six.", show="Three Drives: 3 pushes, 2 corrections"),
                dict(say="Wait for confirmation in the zone, put the stop beyond it, and aim for retracements of the C D "
                         "leg.", show="Confirm, stop beyond the zone, CD targets"),
                dict(say="They're subjective and easy to fit in hindsight. Test them on past charts and on demo first.",
                     show="Subjective: test before you trust"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we add a fifth point, X, and meet two classic five-point patterns: the "
                         "Gartley and the Bat.", show="Next: Gartley and Bat Patterns"),
                dict(say="Every lesson in this series is in the Advanced Methods playlist: Harmonics, Elliott and "
                         "Wyckoff.", show="All lessons: the Advanced Methods playlist"),
                dict(say="Thanks for watching, and see you in lesson two.", show="See you in lesson 2"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-83  (topics 493, 494)
    "a83_gartley_bat": dict(
        code="A-83", track="A", topics=[493, 494], playlist=ADVANCED,
        title="Gartley and Bat Patterns",
        titles=["Gartley and Bat Harmonic Patterns Explained: Ratios, Entry, Stop and Targets",
                "Gartley vs Bat Pattern: How to Tell Them Apart, With Worked Numbers (Advanced Lesson 2)",
                "The Gartley 0.786 and the Bat 0.886, Explained Honestly for Traders"],
        thumb=("GARTLEY", "& BAT", "PATTERNS"), thumb_tag="ADVANCED 2",
        thumb_setup="sr_bounce", panel_tag="ADVANCED\nlesson 2",
        level="Advanced Methods - lesson 2", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[_SRC_CARNEY,
                 ("Harmonic Trader - Bat pattern", "https://harmonictrader.com/harmonic-patterns/bat-pattern/"),
                 ("TradingView - Gartley, Bat, Butterfly, Crab and Shark ratios",
                  "https://www.tradingview.com/chart/BTCUSD/Q7SmkxM8-Harmonic-patterns-Gartley-Bat-Butterfly-Crab-and-Shark/")],
        extra_tags=["gartley pattern", "bat pattern", "gartley vs bat", "harmonic patterns explained",
                    "gartley 222", "0.786 retracement", "0.886 retracement", "xabcd pattern",
                    "harmonic trading strategy"],
        hashtags=["#harmonicpatterns", "#gartley", "#technicalanalysis", "#learntotrade"],
        summary=("Lesson 2 of Advanced Methods: Harmonics, Elliott & Wyckoff at the ShinobiMaster Trading Academy. "
                 "Learn the five-point X-A-B-C-D structure and two classic harmonic patterns: the Gartley (B at 0.618 "
                 "of XA, D at 0.786) and the Bat (B at 0.382 to 0.50, D at 0.886), with every ratio worked out from "
                 "example numbers. Then plan a trade at the completion zone with confirmation, compare a wide and a "
                 "tight stop in R, and see honestly how these patterns fail. Includes a quiz. Not financial advice."),
        objectives=["The five-point X-A-B-C-D structure",
                    "The Gartley's ratio rules, worked by hand",
                    "The Bat's ratio rules, worked by hand",
                    "How to tell a Gartley from a Bat",
                    "A planned trade: zone, confirmation, two stop choices",
                    "How they fail, a practice routine and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", fixed=True, heading="AN EXAMPLE PRICE CHART",
                 path=_GA_PATH, marks=[dict(m, phase=1) for m in _GA_MARKS if m["kind"] == "seg"
                                       and not m.get("dashed") or m.get("text") == " "],
                 noise=0.015, segs=[
                     dict(upto=39, phase=1,
                          say="A big rally, a pullback, a smaller bounce, and a deeper pullback that stops before the "
                              "start of the rally. It's a shape you'll see on many charts."),
                     dict(upto=39, phase=1,
                          say="Harmonic traders give shapes like this exact ratio rules, and two of the best known are "
                              "the Gartley and the Bat."),
                     dict(upto=39, phase=1,
                          say="Welcome back to Advanced Methods. Today you'll learn both patterns, work out every ratio "
                              "by hand, tell them apart, plan a trade, and see honestly where they fail."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the five-point structure, X A B C D.", show="The five-point X-A-B-C-D structure"),
                dict(say="Then the Gartley's rules, and the Bat's rules, each worked out on a chart with example "
                         "numbers.", show="Gartley and Bat rules, worked by hand"),
                dict(say="Next, how to tell the two apart.", show="How to tell them apart"),
                dict(say="Then a planned trade at the completion zone, with two different stop choices.",
                     show="A planned trade, two stop choices"),
                dict(say="And finally, how these patterns fail, a practice routine, and a quiz.",
                     show="Failures, practice, and a quiz"),
            ]),
            dict(id="xabcd", chapter="Adding point X", kind="cards", heading="Five points: X, A, B, C, D", segs=[
                dict(say="The ABCD, the simplest harmonic shape, has four points. Most harmonic patterns add a fifth "
                         "point at the start, called X.", show=None),
                dict(say="X to A is the first big leg. Most of the other rules are measured against it, so the "
                         "X A leg matters most.", show="XA: the first big leg, the main ruler"),
                dict(say="Then A to B pulls back, B to C bounces, and C to D is the final leg. Inside, there's often an "
                         "ABCD pattern.", show="Then AB, BC and the final leg CD"),
                dict(say="A bullish pattern looks like the letter M. Price finishes at D, low on the chart, where "
                         "traders look for a possible long.", show="Bullish: an M shape, possible long at D"),
                dict(say="A bearish pattern is the mirror image, like a W, with a possible short at D.",
                     show="Bearish: a W shape, possible short at D"),
                dict(say="In both the Gartley and the Bat, D stays inside the X A leg. It doesn't go past X. If it "
                         "does, the pattern is broken.", show="Gartley and Bat: D stays inside XA"),
            ]),
            dict(id="gartleyrules", chapter="Gartley ratio rules", kind="compare", fixed=True,
                 heading="Gartley rules (common versions)",
                 cols=["Point", "Rule", "Measured against"],
                 rows=[["B", "0.618 retracement", "the XA leg"], ["C", "0.382 to 0.886 retracement", "the AB leg"],
                       ["D", "0.786 retracement", "the XA leg"], ["CD leg", "1.272 to 1.618 extension", "the BC leg"],
                       ["Also", "CD ≈ AB, and D must not pass X", "the ABCD inside"]],
                 segs=[
                     dict(rows=0, say="Here are the Gartley's rules. The pattern comes from H. M. Gartley's work in the "
                                      "nineteen thirties, but these exact ratios come from later traders, mainly Scott "
                                      "Carney."),
                     dict(rows=1, say="B retraces zero point six one eight of the X A leg. That's the most important rule "
                                      "for spotting a Gartley."),
                     dict(rows=2, say="C retraces between zero point three eight two and zero point eight eight six of A "
                                      "B. C must stay below A."),
                     dict(rows=3, say="D completes at the zero point seven eight six retracement of X A. That's the key "
                                      "level of the completion zone."),
                     dict(rows=4, say="The C D leg is usually one point two seven two to one point six one eight times B "
                                      "C."),
                     dict(rows=5, say="And many versions want C D about equal to A B, so the ABCD inside lands near the "
                                      "same price. D must not go past X."),
                 ]),
            dict(id="gartleychart", chapter="Gartley on a chart", kind="pattern", fixed=True,
                 heading="A BULLISH GARTLEY (EXAMPLE)", path=_GA_PATH, marks=_GA_MARKS, noise=0.015,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's an illustrative chart with example numbers. Price rallies from X at one hundred to "
                              "A at two hundred. The X A leg is one hundred points."),
                     dict(upto=17, phase=2,
                          say="Then it pulls back to B at one hundred thirty eight point two. That's the zero point six "
                              "one eight retracement of X A, the Gartley's B point."),
                     dict(upto=22, phase=3,
                          say="Price bounces to C at one hundred eighty three point two, staying below A."),
                     dict(upto=29, phase=4,
                          say="Then the final leg falls to D, at one hundred twenty one point four."),
                     dict(upto=29, phase=5,
                          say="That's the zero point seven eight six retracement of X A. And D is still well above X, so "
                              "the pattern is intact."),
                     dict(upto=39, phase=5,
                          say="Here, price turns up from D. This sketch was built to fit the rules exactly. Real "
                              "patterns are messier, and many never turn at all."),
                 ]),
            dict(id="gartleymath", chapter="Gartley by hand", kind="compare", fixed=True,
                 heading="Gartley by hand (example numbers)",
                 cols=["", "Calculation", "Result"],
                 rows=[["B (0.618 XA)", "200 − (100 × 0.618)", "138.2"], ["C check", "(183.2 − 138.2) ÷ 61.8", "0.728 of AB"],
                       ["D (0.786 XA)", "200 − (100 × 0.786)", "121.4"], ["AB = CD?", "AB 61.8, CD 183.2 − 121.4", "CD 61.8 = AB"],
                       ["CD ÷ BC", "61.8 ÷ 45", "1.373"]],
                 segs=[
                     dict(rows=0, say="Let's check every ratio by hand, with the same example numbers."),
                     dict(rows=1, say="B: two hundred minus sixty one point eight is one hundred thirty eight point two."),
                     dict(rows=2, say="C: the bounce from B to C is forty five points. Divided by the A B leg of sixty one "
                                      "point eight, that's about zero point seven three. Inside the allowed range."),
                     dict(rows=3, say="D: two hundred minus seventy eight point six is one hundred twenty one point four."),
                     dict(rows=4, say="The A B leg is sixty one point eight points, and the C D leg is also sixty one point "
                                      "eight. So A B equals C D lands at the same price as the zero point seven eight six."),
                     dict(rows=5, say="And C D divided by B C is about one point three seven, inside the one point two "
                                      "seven two to one point six one eight range. Every rule fits."),
                 ]),
            dict(id="batrules", chapter="Bat ratio rules", kind="compare", fixed=True,
                 heading="Bat rules (common versions)",
                 cols=["Point", "Rule", "Measured against"],
                 rows=[["B", "0.382 to 0.50 (below 0.618)", "the XA leg"], ["C", "0.382 to 0.886 retracement", "the AB leg"],
                       ["D", "0.886 retracement", "the XA leg"], ["CD leg", "1.618 to 2.618 extension", "the BC leg"],
                       ["Also", "CD often ≈ 1.272 × AB", "the ABCD inside"]],
                 segs=[
                     dict(rows=0, say="Now the Bat. Scott Carney described it in two thousand and one. It looks like a "
                                      "Gartley, but with a shallower B and a deeper D."),
                     dict(rows=1, say="B retraces less than zero point six one eight of X A, usually zero point three "
                                      "eight two to zero point five."),
                     dict(rows=2, say="C uses the same range as the Gartley: zero point three eight two to zero point "
                                      "eight eight six of A B."),
                     dict(rows=3, say="D completes deeper, at the zero point eight eight six retracement of X A, close to "
                                      "X."),
                     dict(rows=4, say="Because D travels further, the C D leg is longer: about one point six one eight to "
                                      "two point six one eight times B C."),
                     dict(rows=5, say="And C D is often about one point two seven two times A B. Again, D must not go "
                                      "past X."),
                 ]),
            dict(id="batchart", chapter="Bat on a chart", kind="pattern", fixed=True,
                 heading="A BULLISH BAT (EXAMPLE)", path=_BA_PATH, marks=_BA_MARKS, noise=0.015,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Another illustrative chart, with new example numbers. Same X A leg: from one hundred to "
                              "two hundred."),
                     dict(upto=17, phase=2,
                          say="This time, B is at one hundred fifty. That's exactly zero point five of X A. Shallower "
                              "than a Gartley's B."),
                     dict(upto=21, phase=3,
                          say="C bounces to one hundred seventy five. That's half of the A B leg, inside the range."),
                     dict(upto=29, phase=4,
                          say="Then the final leg falls a long way, to D at one hundred eleven point four."),
                     dict(upto=29, phase=5,
                          say="That's the zero point eight eight six retracement of X A, much closer to X than in the "
                              "Gartley."),
                     dict(upto=39, phase=6,
                          say="X is the line in the sand. Price can turn from here, as it does in this sketch. If it "
                              "falls clearly through X instead, the Bat is broken."),
                 ]),
            dict(id="batmath", chapter="Bat by hand", kind="compare", fixed=True,
                 heading="Bat by hand (example numbers)",
                 cols=["", "Calculation", "Result"],
                 rows=[["B", "(200 − 150) ÷ 100", "0.50 of XA"], ["C", "(175 − 150) ÷ 50", "0.50 of AB"],
                       ["D (0.886 XA)", "200 − (100 × 0.886)", "111.4"], ["CD ÷ AB", "(175 − 111.4) ÷ 50", "63.6 ÷ 50 = 1.272"],
                       ["CD ÷ BC", "63.6 ÷ 25", "2.544"]],
                 segs=[
                     dict(rows=0, say="Let's check the Bat by hand."),
                     dict(rows=1, say="B: price gave back fifty of the one hundred point X A leg. That's zero point five."),
                     dict(rows=2, say="C: the bounce is twenty five points, out of an A B leg of fifty. Also zero point "
                                      "five."),
                     dict(rows=3, say="D: two hundred minus eighty eight point six is one hundred eleven point four."),
                     dict(rows=4, say="The C D leg is sixty three point six points. Divided by the A B leg of fifty, that's "
                                      "one point two seven two."),
                     dict(rows=5, say="And divided by the B C leg of twenty five, it's about two point five four. Inside "
                                      "the one point six one eight to two point six one eight range."),
                 ]),
            dict(id="versus", chapter="Gartley vs Bat", kind="compare", fixed=True, heading="Gartley vs Bat",
                 cols=["", "Gartley", "Bat"],
                 rows=[["B point (of XA)", "0.618", "0.382 to 0.50"], ["D point (of XA)", "0.786", "0.886"],
                       ["CD vs BC", "1.272 to 1.618", "1.618 to 2.618"],
                       ["Room from D to X", "21.4% of XA", "11.4% of XA"]],
                 segs=[
                     dict(rows=0, say="Let's put them side by side."),
                     dict(rows=1, say="The B point is the main way to tell them apart. Zero point six one eight points to "
                                      "a Gartley. Zero point five or less points to a Bat."),
                     dict(rows=2, say="The Gartley's D is at zero point seven eight six. The Bat's D is deeper, at zero "
                                      "point eight eight six."),
                     dict(rows=3, say="The Bat's final leg is longer compared with the B C leg."),
                     dict(rows=4, say="And the room left before X is smaller for the Bat: about eleven percent of X A, "
                                      "against about twenty one percent for the Gartley. That changes where a stop can go."),
                 ]),
            dict(id="apart", chapter="Telling them apart", kind="cards", heading="Telling them apart", segs=[
                dict(say="In real time, it's rarely this tidy.", show=None),
                dict(say="Wait for B to finish first. Until price turns up from C, you don't know B's final ratio.",
                     show="You can only judge B once it's finished"),
                dict(say="If B lands at zero point five five, it's between the two. Some traders skip it. Others call it "
                         "whichever fits better. Either way, write your rule down first.",
                     show="B in between? Skip it, or follow a written rule"),
                dict(say="Use B to decide which D level to watch: zero point seven eight six for a Gartley, or zero point "
                         "eight eight six for a Bat.", show="B decides which D level you watch"),
                dict(say="And if price passes your D level, don't simply rename the pattern to fit. That's one of the "
                         "most common harmonic mistakes.", show="Don't rename the pattern after the fact"),
            ]),
            dict(id="trade", chapter="Trading the D zone", kind="pattern", fixed=True,
                 heading="PLANNING A GARTLEY TRADE (EXAMPLE)", path=_GA_PATH, marks=_GA_TRADE, noise=0.015,
                 segs=[
                     dict(upto=29, phase=1,
                          say="Back to the Gartley. The zero point seven eight six level and A B equals C D both point to "
                              "one hundred twenty one point four. A one point two seven two extension of B C gives about "
                              "one hundred twenty six. So the zone is one hundred nineteen to one hundred twenty six."),
                     dict(upto=30, phase=2,
                          say="Price reaches the zone, and a candle rejects it and closes at one hundred twenty four. "
                              "That's the entry, after confirmation, not at the first touch."),
                     dict(upto=30, phase=3,
                          say="There are two common stop choices. A wide stop just beyond X, at ninety nine. Or a tighter "
                              "stop at one hundred ten, below the zero point eight eight six level."),
                     dict(upto=30, phase=4,
                          say="Targets at retracements of C D: zero point three eight two of C D is one hundred forty "
                              "five, and zero point six one eight is about one hundred fifty nine point six."),
                     dict(upto=39, phase=4,
                          say="Here, price reaches target one and stalls. Now let's see what the two stops mean in money."),
                 ]),
            dict(id="stops", chapter="Two stops in R", kind="compare", fixed=True,
                 heading="Two stop choices (example numbers)",
                 cols=["", "Wide stop at 99", "Tight stop at 110"],
                 rows=[["Risk per share", "124 − 99 = $25", "124 − 110 = $14"],
                       ["Shares for $100 risk", "4 shares ($100)", "7 shares ($98)"],
                       ["T1 145 (+$21)", "0.84R = +$84", "1.5R = +$147"],
                       ["T2 159.6 (+$35.60)", "1.42R ≈ +$142", "2.54R ≈ +$249"],
                       ["The catch", "Hit less often", "Hit more often"]],
                 segs=[
                     dict(rows=0, say="Example numbers: a ten thousand dollar account, risking one percent, which is one "
                                      "hundred dollars per trade."),
                     dict(rows=1, say="With the wide stop, the risk is twenty five dollars a share. With the tight stop, "
                                      "fourteen."),
                     dict(rows=2, say="So you can buy four shares with the wide stop, or seven with the tight one."),
                     dict(rows=3, say="Target one is twenty one dollars above entry. With the wide stop, that's less than "
                                      "one R. With the tight stop, it's one and a half R."),
                     dict(rows=4, say="Target two is thirty five dollars sixty above entry: about one point four R with the "
                                      "wide stop, or about two point five R with the tight one."),
                     dict(rows=5, say="The catch: a tighter stop gets hit more often by normal noise. Neither choice is "
                                      "free. Check the reward to risk before you enter, and skip trades that don't meet "
                                      "your minimum."),
                 ]),
            dict(id="fail", chapter="How they fail", kind="cards", heading="How they fail", segs=[
                dict(say="Now the honest part. Gartleys and Bats fail often.", show=None),
                dict(say="Price runs straight through D, and through X. The trend simply continues. That's the most "
                         "common failure, and the reason for the stop.", show="Price runs through D and X"),
                dict(say="C keeps going above A. Then it was never a Gartley or a Bat, but other shapes may form, which "
                         "we'll meet later in this playlist.", show="C goes past A: no Gartley or Bat"),
                dict(say="Hindsight. Old charts are full of perfect examples, because the ones that failed are easy to "
                         "forget.", show="Hindsight hides the failures"),
                dict(say="Forcing the fit. Moving X or A to a different swing until the ratios work is seeing a pattern "
                         "that isn't there.", show="Moving points until it fits"),
                dict(say="No pattern works every time. Treat the zone as a place to pay attention, not a promise.",
                     show="A place to pay attention, not a promise"),
            ]),
            dict(id="practice", chapter="Practice routine", kind="cards", heading="Practice routine", segs=[
                dict(say="Here's a practice routine.", show=None),
                dict(say="Write your rules: the B ranges for each pattern, your tolerance, and your zone width.",
                     show="1. Write the ratio rules and tolerance"),
                dict(say="Use bar replay on past charts. Mark X, A and B only after they're clearly finished.",
                     show="2. Bar replay: mark points only once finished"),
                dict(say="Decide Gartley or Bat from B, project the D zone, and plan the entry, stop and targets before "
                         "price arrives.", show="3. Project the zone and plan first"),
                dict(say="Record every result, including the patterns that ran straight through X.",
                     show="4. Record every result"),
                dict(say="Test many patterns before you trust them, then demo trade first. This is not financial "
                         "advice.", show="5. Many patterns, then demo first"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="X is 100 and A is 200. Where is a Gartley's D (0.786 of XA)?",
                          options=["121.4", "138.2", "111.4"], answer=0, tag="GARTLEY D"),
                     dict(text="B retraced 0.50 of XA. Which pattern does that point to?",
                          options=["Gartley", "Bat", "Neither, B is too deep"], answer=1, tag="WHICH ONE?"),
                     dict(text="In a bullish Gartley or Bat, what breaks the pattern?",
                          options=["Price falls clearly past X", "Price touches D", "C stays below A"], answer=0,
                          tag="BROKEN?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. X is at one hundred, and A is at two hundred. Where is a Gartley's "
                             "D, at zero point seven eight six of X A? A, one hundred twenty one point four. B, one "
                             "hundred thirty eight point two. Or C, one hundred eleven point four.",
                          "The answer is A, one hundred twenty one point four.",
                          "Seventy eight point six percent of the one hundred point leg is seventy eight point six, "
                          "measured down from A at two hundred. One hundred eleven point four would be a Bat's D.") +
                       _q(1, "Question two. B retraced zero point five of X A. Which pattern does that point to? A, a "
                             "Gartley. B, a Bat. Or C, neither, B is too deep.",
                          "The answer is B, a Bat.",
                          "A Bat's B is usually zero point three eight two to zero point five. A Gartley's B is zero "
                          "point six one eight.") +
                       _q(2, "Question three. In a bullish Gartley or Bat, what breaks the pattern? A, price falls clearly "
                             "past X. B, price touches D. Or C, C stays below A.",
                          "The answer is A, price falls clearly past X.",
                          "In both patterns, D must stay inside the X A leg. Touching D is the plan, and C below A is "
                          "one of the rules.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Five-point patterns start with X. The X A leg is the main ruler for B and D.",
                     show="X-A-B-C-D: XA is the main ruler"),
                dict(say="Gartley: B at zero point six one eight of X A, D at zero point seven eight six.",
                     show="Gartley: B 0.618, D 0.786"),
                dict(say="Bat: B at zero point three eight two to zero point five, D at zero point eight eight six.",
                     show="Bat: B 0.382 to 0.50, D 0.886"),
                dict(say="Enter only after confirmation in the zone. Check the reward to risk of your stop choice before "
                         "you enter.", show="Confirm, then check R for your stop"),
                dict(say="If price falls clearly past X, the pattern is broken. Test on past charts and demo first.",
                     show="Past X = broken. Test first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, D goes beyond X, with the extension patterns: the Butterfly, the Crab and "
                         "the Deep Crab.", show="Next: Butterfly, Crab and Deep Crab"),
                dict(say="Every lesson in this series is in the Advanced Methods playlist: Harmonics, Elliott and "
                         "Wyckoff.", show="All lessons: the Advanced Methods playlist"),
                dict(say="Thanks for watching, and see you in lesson three.", show="See you in lesson 3"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-84  (topics 495, 496, 497)
    "a84_butterfly_crab_deep_crab": dict(
        code="A-84", track="A", topics=[495, 496, 497], playlist=ADVANCED,
        title="Butterfly, Crab and Deep Crab",
        titles=["Butterfly, Crab and Deep Crab Harmonic Patterns Explained: Ratios, Entry, Stop, Targets",
                "Harmonic Extension Patterns: The Butterfly 1.27 and the Crab 1.618 (Advanced Lesson 3)",
                "Crab vs Deep Crab vs Butterfly Pattern, Worked Out With Example Numbers"],
        thumb=("BUTTERFLY", "& CRAB", "PATTERNS"), thumb_tag="ADVANCED 3",
        thumb_setup="sweep", panel_tag="ADVANCED\nlesson 3",
        level="Advanced Methods - lesson 3", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("Harmonic Trader - Butterfly pattern", "https://harmonictrader.com/harmonic-patterns/butterfly-pattern/"),
                 ("Harmonic Trader - Crab pattern", "https://harmonictrader.com/harmonic-patterns/crab-pattern/"),
                 ("Harmonic Trader - Deep Crab pattern", "https://harmonictrader.com/harmonic-patterns/deep-crab-pattern/"),
                 ("Pineify - Crab and Deep Crab ratios", "https://pineify.app/tradingview/chart-patterns/crab")],
        extra_tags=["butterfly pattern", "crab pattern", "deep crab pattern", "harmonic patterns explained",
                    "butterfly harmonic pattern", "crab harmonic pattern", "1.618 extension", "1.27 extension",
                    "harmonic trading strategy"],
        hashtags=["#harmonicpatterns", "#crabpattern", "#technicalanalysis", "#learntotrade"],
        summary=("Lesson 3 of Advanced Methods: Harmonics, Elliott & Wyckoff at the ShinobiMaster Trading Academy. "
                 "Learn the harmonic extension patterns, where D finishes beyond X: the Butterfly (B at 0.786 of XA, D "
                 "at 1.27 to 1.618), the Crab (D at 1.618) and the Deep Crab (B at 0.886, D at 1.618). Every ratio is "
                 "worked out from example numbers, then a planned Butterfly trade with a zone, a stop and targets at "
                 "retracements of CD. We also cover honestly why buying into a sharp extension is risky. Includes a "
                 "quiz. Not financial advice."),
        objectives=["Retracement vs extension patterns",
                    "Extension levels of XA, worked by hand",
                    "The Butterfly: B 0.786, D 1.27",
                    "The Crab and the Deep Crab: D 1.618",
                    "A planned Butterfly trade with a stop and targets",
                    "Why extensions are risky, practice and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", fixed=True, heading="AN EXAMPLE PRICE CHART",
                 path=_CR_PATH, marks=[dict(m, phase=1) for m in _CR_MARKS if m["kind"] == "seg"
                                       and not m.get("dashed") or m.get("text") == " "],
                 noise=0.015, segs=[
                     dict(upto=40, phase=1,
                          say="Price rallies, pulls back, bounces, and then collapses far below where the whole move "
                              "started. Most traders would see only a breakdown."),
                     dict(upto=40, phase=1,
                          say="Some harmonic traders see a possible turning area there, measured as an extension of the "
                              "first leg. It's one of the most aggressive ideas in harmonic trading."),
                     dict(upto=40, phase=1,
                          say="Welcome back to Advanced Methods. Today: the Butterfly, the Crab and the Deep Crab, with "
                              "every ratio worked out, a planned trade, and an honest look at the risks."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the difference between retracement patterns and extension patterns.",
                     show="Retracement vs extension patterns"),
                dict(say="Then how to calculate extension levels of the X A leg, by hand.",
                     show="Extension levels, worked by hand"),
                dict(say="Next, the Butterfly, the Crab and the Deep Crab, each on a chart with example numbers.",
                     show="Butterfly, Crab and Deep Crab"),
                dict(say="Then a planned Butterfly trade, with a zone, a stop and targets.",
                     show="A planned trade with a stop and targets"),
                dict(say="And finally, why buying into a sharp extension is risky, a practice routine, and a quiz.",
                     show="The risks, practice, and a quiz"),
            ]),
            dict(id="extension", chapter="Beyond point X", kind="cards", heading="Retracement vs extension",
                 segs=[
                     dict(say="Harmonic patterns come in two families.", show=None),
                     dict(say="In retracement patterns, like the Gartley and the Bat, D stays inside the X A leg. It "
                              "finishes before X.", show="Retracement patterns: D stays inside XA"),
                     dict(say="In extension patterns, D goes beyond X. The final leg overshoots the start of the whole "
                              "pattern.", show="Extension patterns: D goes beyond X"),
                     dict(say="So D is measured as an extension of X A, like one point two seven or one point six one "
                              "eight times the X A leg, measured from A.", show="D = 1.27 or 1.618 × XA, measured from A"),
                     dict(say="This changes the stop. X is no longer a line in the sand, because price is already past "
                              "it. The stop has to go beyond the next extension level instead.",
                          show="X is no longer the line in the sand"),
                     dict(say="And it changes the feel. Buying while price is breaking to new lows takes nerve, and "
                              "it's exactly where trends often keep going.", show="Buying new lows: where trends continue"),
                 ]),
            dict(id="extmath", chapter="Extension levels", kind="compare", fixed=True,
                 heading="Extensions of XA (example numbers)",
                 cols=["", "Calculation (from A)", "Price"],
                 rows=[["XA leg", "X 100 to A 200", "100 points"], ["1.27 of XA", "200 − (100 × 1.27)", "73"],
                       ["1.414 of XA", "200 − (100 × 1.414)", "58.6"], ["1.618 of XA", "200 − (100 × 1.618)", "38.2"]],
                 segs=[
                     dict(rows=0, say="Let's calculate the extension levels, with example numbers."),
                     dict(rows=1, say="X is at one hundred and A at two hundred, so the X A leg is one hundred points."),
                     dict(rows=2, say="An extension is measured from A. One point two seven times one hundred is one hundred "
                                      "twenty seven. Two hundred minus one hundred twenty seven is seventy three, which "
                                      "is twenty seven points below X."),
                     dict(rows=3, say="One point four one four gives fifty eight point six."),
                     dict(rows=4, say="And one point six one eight gives thirty eight point two. That's far beyond X. These "
                                      "three numbers are the key levels for today's patterns."),
                 ]),
            dict(id="bfrules", chapter="Butterfly rules", kind="compare", fixed=True,
                 heading="Butterfly rules (common versions)",
                 cols=["Point", "Rule", "Measured against"],
                 rows=[["B", "0.786 retracement", "the XA leg"], ["C", "0.382 to 0.886 retracement", "the AB leg"],
                       ["D", "1.27 extension (some up to 1.618)", "the XA leg"],
                       ["CD leg", "about 1.618 to 2.24 extension", "the BC leg"]],
                 segs=[
                     dict(rows=0, say="First, the Butterfly. The general shape was described by Bryce Gilmore, and the exact "
                                      "ratios most people use come from Scott Carney."),
                     dict(rows=1, say="B retraces zero point seven eight six of X A. That deep B is the Butterfly's "
                                      "signature."),
                     dict(rows=2, say="C retraces zero point three eight two to zero point eight eight six of A B, staying "
                                      "below A."),
                     dict(rows=3, say="D completes at the one point two seven extension of X A. Some common versions accept "
                                      "up to one point six one eight."),
                     dict(rows=4, say="The C D leg is about one point six one eight to two point two four times B C. Sources "
                                      "differ a little here, so treat it as a range."),
                 ]),
            dict(id="bfchart", chapter="Butterfly on a chart", kind="pattern", fixed=True,
                 heading="A BULLISH BUTTERFLY (EXAMPLE)", path=_BF_PATH, marks=_BF_MARKS, noise=0.015,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's an illustrative chart, with example numbers. X at one hundred, A at two hundred."),
                     dict(upto=18, phase=2,
                          say="B pulls back to one hundred twenty one point four. That's the zero point seven eight six "
                              "retracement, deeper than a Gartley's B."),
                     dict(upto=22, phase=3,
                          say="C bounces to one hundred seventy. That's zero point six one eight of the A B leg."),
                     dict(upto=30, phase=4,
                          say="Then the final leg falls through X, all the way to D at seventy three."),
                     dict(upto=30, phase=5,
                          say="That's the one point two seven extension of X A. The C D leg is ninety seven points, about "
                              "two times B C. Two measurements cluster near seventy three."),
                     dict(upto=40, phase=5,
                          say="Here, price turns up from D, but only to a little above X. Even when an extension "
                              "pattern works, the bounce can be modest."),
                 ]),
            dict(id="crabrules", chapter="Crab rules", kind="compare", fixed=True,
                 heading="Crab vs Deep Crab (common versions)",
                 cols=["Point", "Crab", "Deep Crab"],
                 rows=[["B (of XA)", "0.382 to 0.618", "0.886"], ["C (of AB)", "0.382 to 0.886", "0.382 to 0.886"],
                       ["D (of XA)", "1.618 extension", "1.618 extension"],
                       ["CD (of BC)", "about 2.24 to 3.618", "about 2.24 to 3.618"]],
                 segs=[
                     dict(rows=0, say="Now the Crab, and its cousin the Deep Crab. Both were described by Scott Carney."),
                     dict(rows=1, say="The only difference is B. In the Crab, B retraces zero point three eight two to zero "
                                      "point six one eight of X A. In the Deep Crab, B goes much deeper, to zero point "
                                      "eight eight six."),
                     dict(rows=2, say="C uses the familiar range in both: zero point three eight two to zero point eight "
                                      "eight six of A B."),
                     dict(rows=3, say="D completes at the one point six one eight extension of X A in both. That's the "
                                      "defining level."),
                     dict(rows=4, say="Because D is so far away, the C D leg is very long: about two point two four to three "
                                      "point six one eight times B C. These are the most extreme of the common patterns."),
                 ]),
            dict(id="crabchart", chapter="Crab on a chart", kind="pattern", fixed=True,
                 heading="A BULLISH CRAB (EXAMPLE)", path=_CR_PATH, marks=_CR_MARKS, noise=0.015,
                 segs=[
                     dict(upto=11, phase=1,
                          say="An illustrative Crab, with example numbers. Same X A leg, from one hundred to two hundred."),
                     dict(upto=15, phase=2,
                          say="B is at one hundred thirty eight point two: the zero point six one eight retracement."),
                     dict(upto=19, phase=3,
                          say="C bounces high, to one hundred ninety. That's about zero point eight four of A B."),
                     dict(upto=30, phase=4,
                          say="Then price falls hard, through X, all the way to D at thirty eight point two."),
                     dict(upto=30, phase=5,
                          say="That's the one point six one eight extension of X A. The C D leg is one hundred fifty one "
                              "point eight points, about two point nine times B C."),
                     dict(upto=40, phase=5,
                          say="Crab completions are often sharp, in both directions. Here, price bounces quickly. "
                              "Another time, it keeps falling, and there's no X left to protect you."),
                 ]),
            dict(id="deepchart", chapter="The Deep Crab", kind="pattern", fixed=True,
                 heading="A BULLISH DEEP CRAB (EXAMPLE)", path=_DC_PATH, marks=_DC_MARKS, noise=0.015,
                 segs=[
                     dict(upto=17, phase=2,
                          say="And here's an illustrative Deep Crab. The difference is right here: B falls to one hundred "
                              "eleven point four, the zero point eight eight six retracement, almost back to X."),
                     dict(upto=21, phase=3,
                          say="C bounces to one hundred fifty, about zero point four four of A B."),
                     dict(upto=30, phase=5,
                          say="D completes at the same one point six one eight extension, thirty eight point two. The C D "
                              "leg is one hundred eleven point eight points, about two point nine times B C."),
                     dict(upto=40, phase=5,
                          say="So if B is very deep, many traders call it a Deep Crab. If B is shallower, a Crab. The D "
                              "level is the same."),
                 ]),
            dict(id="side", chapter="All three side by side", kind="compare", fixed=True,
                 heading="Our three examples (X 100, A 200)",
                 cols=["", "B (of XA)", "D (of XA)", "D price"],
                 rows=[["Butterfly", "0.786", "1.27", "73"], ["Crab", "0.618", "1.618", "38.2"],
                       ["Deep Crab", "0.886", "1.618", "38.2"]],
                 segs=[
                     dict(rows=0, say="Let's line up the three examples. Each one starts with the same X A leg, from one "
                                      "hundred to two hundred."),
                     dict(rows=1, say="The Butterfly has a deep B at zero point seven eight six, and D at one point two "
                                      "seven, which was seventy three."),
                     dict(rows=2, say="The Crab has B at zero point six one eight, and D at one point six one eight, which "
                                      "was thirty eight point two."),
                     dict(rows=3, say="The Deep Crab has a very deep B at zero point eight eight six, and the same D. So the "
                                      "B point tells you which D level to watch, just like with the Gartley and the Bat."),
                 ]),
            dict(id="trade", chapter="A Butterfly trade", kind="pattern", fixed=True,
                 heading="PLANNING A BUTTERFLY TRADE (EXAMPLE)", path=_BF_PATH, marks=_BF_TRADE, noise=0.015,
                 segs=[
                     dict(upto=30, phase=1,
                          say="Back to the Butterfly. The one point two seven extension is seventy three, and two times B C "
                              "from C gives seventy two point eight. So the zone is seventy to seventy six."),
                     dict(upto=31, phase=2,
                          say="A candle rejects the zone and closes at seventy seven: that's the entry. The stop goes "
                              "beyond the zone, at sixty six. Some traders go further, beyond the next extension level."),
                     dict(upto=31, phase=3,
                          say="Targets at retracements of the C D leg. Zero point three eight two of C D is about one "
                              "hundred ten point one. Zero point six one eight is about one hundred thirty two point nine."),
                     dict(upto=40, phase=3,
                          say="Here, price just reaches target one, then fades. Targets this far away look great on "
                              "paper, but price often gives only a small bounce."),
                 ]),
            dict(id="money", chapter="The trade in $", kind="cards", fixed=True,
                 heading="The trade in $ (example numbers)", segs=[
                     dict(say="Example numbers: a ten thousand dollar account, risking one percent, which is one hundred "
                              "dollars.", show="Account $10,000 · risk 1% = $100"),
                     dict(say="Entry seventy seven, stop sixty six. That's eleven dollars of risk per share.",
                          show="Entry $77, stop $66 = $11 a share"),
                     dict(say="One hundred divided by eleven is about nine point one, so nine shares, risking ninety "
                              "nine dollars.", show="$100 ÷ $11 ≈ 9.1 → 9 shares, risk $99"),
                     dict(say="Target one is thirty three dollars ten above entry. That's about three R, or about two "
                              "hundred ninety eight dollars.", show="T1 $110.10: +$33.10 ≈ 3R → ≈ +$298"),
                     dict(say="Target two is fifty five dollars ninety above entry, about five R. But a target that far "
                              "is reached less often, so many traders take part of the position off at target one.",
                          show="T2 $132.90: ≈ 5R, but reached less often"),
                     dict(say="And if the zone fails, the loss is about ninety nine dollars, plus fees and slippage. In "
                              "fast markets, slippage can make it bigger.", show="Stop hit: −$99, plus fees and slippage"),
                 ]),
            dict(id="risky", chapter="Why extensions are risky", kind="cards", heading="Why extensions are risky",
                 segs=[
                     dict(say="Now the honest part. Extension patterns carry extra risk.", show=None),
                     dict(say="You're buying while price makes new lows, or selling while it makes new highs. That's "
                              "where strong trends and breakouts happen.", show="Buying new lows = fighting the move"),
                     dict(say="The final leg is long and fast. Fast markets mean slippage, so your real loss can be "
                              "bigger than planned.", show="Fast legs → slippage, bigger losses"),
                     dict(say="If the one point six one eight fails, the next levels are far away. Moving the stop to "
                              "wait for them turns a small loss into a big one.", show="Never move the stop to the next level"),
                     dict(say="And hindsight is strong here. The dramatic reversals get shared. The ones that kept "
                              "falling are quietly forgotten.", show="The failures are quietly forgotten"),
                     dict(say="So size small, use a hard stop, and wait for confirmation. No pattern works every time.",
                          show="Size small, hard stop, confirmation"),
                 ]),
            dict(id="practice", chapter="Practice routine", kind="cards", heading="Practice routine", segs=[
                dict(say="Here's a practice routine for extension patterns.", show=None),
                dict(say="Write your rules: the B ranges, the D level for each pattern, and where your stop goes.",
                     show="1. Write the ratio and stop rules"),
                dict(say="On past charts with bar replay, label X, A, B and C only after each one is finished.",
                     show="2. Bar replay, label only finished points"),
                dict(say="Project the D zone before price gets there, and note how fast the final leg is moving.",
                     show="3. Project the zone, note the speed"),
                dict(say="Record every result, including the ones that kept going far past the zone.",
                     show="4. Record every result"),
                dict(say="Test many examples, then demo trade first. This is not financial advice.",
                     show="5. Many examples, then demo first"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="X is 100 and A is 200. Where is the 1.618 extension of XA?",
                          options=["161.8", "73", "38.2"], answer=2, tag="EXTENSION"),
                     dict(text="Which point tells a Crab from a Deep Crab?",
                          options=["B", "C", "D"], answer=0, tag="CRAB OR DEEP?"),
                     dict(text="Why is X no longer the stop in extension patterns?",
                          options=["D is already past X", "X is too close to A", "X is optional"], answer=0,
                          tag="WHERE'S THE STOP?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. X is at one hundred, and A is at two hundred. Where is the one point "
                             "six one eight extension of X A? A, one hundred sixty one point eight. B, seventy three. Or "
                             "C, thirty eight point two.",
                          "The answer is C, thirty eight point two.",
                          "One point six one eight times the one hundred point leg is one hundred sixty one point eight, "
                          "measured down from A at two hundred. Seventy three is the one point two seven extension.") +
                       _q(1, "Question two. Which point tells a Crab from a Deep Crab? A, point B. B, point C. Or C, point "
                             "D.",
                          "The answer is A, point B.",
                          "Both complete at the one point six one eight extension. The Deep Crab's B is much deeper, at "
                          "zero point eight eight six of X A.") +
                       _q(2, "Question three. Why is X no longer the stop in extension patterns? A, because D is already "
                             "past X. B, because X is too close to A. Or C, because X is optional.",
                          "The answer is A, because D is already past X.",
                          "Price has already broken X by the time it reaches D. So the stop goes beyond the zone, or "
                          "beyond the next extension level.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="In extension patterns, D goes beyond X, and is measured as an extension of X A from A.",
                     show="Extension patterns: D beyond X"),
                dict(say="Butterfly: B at zero point seven eight six, D at one point two seven, sometimes up to one point "
                         "six one eight.", show="Butterfly: B 0.786, D 1.27 (to 1.618)"),
                dict(say="Crab: B at zero point three eight two to zero point six one eight, and Deep Crab: B at zero "
                         "point eight eight six. Both complete at one point six one eight.",
                     show="Crab & Deep Crab: D 1.618, B decides which"),
                dict(say="Stops go beyond the zone, not at X. Wait for confirmation and size small.",
                     show="Stop beyond the zone, confirm, size small"),
                dict(say="These are the most aggressive common patterns. Test them on past charts and on demo first.",
                     show="Aggressive: test before you trust"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, C breaks beyond A, with two newer patterns: the Shark and the Cypher.",
                     show="Next: Shark and Cypher Patterns"),
                dict(say="Every lesson in this series is in the Advanced Methods playlist: Harmonics, Elliott and "
                         "Wyckoff.", show="All lessons: the Advanced Methods playlist"),
                dict(say="Thanks for watching, and see you in lesson four.", show="See you in lesson 4"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-85  (topics 498, 499)
    "a85_shark_cypher": dict(
        code="A-85", track="A", topics=[498, 499], playlist=ADVANCED,
        title="Shark and Cypher Patterns",
        titles=["Shark and Cypher Harmonic Patterns Explained: Ratios, Entry, Stop and Targets",
                "Shark vs Cypher Pattern: When C Breaks Past A (Advanced Lesson 4)",
                "Cypher 0.786 XC and the Shark 0.886 to 1.13, Worked Out With Example Numbers"],
        thumb=("SHARK", "& CYPHER", "PATTERNS"), thumb_tag="ADVANCED 4",
        thumb_setup="fakeout", panel_tag="ADVANCED\nlesson 4",
        level="Advanced Methods - lesson 4", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("Harmonic Trader - Shark pattern", "https://harmonictrader.com/harmonic-patterns/shark-pattern/"),
                 ("Pineify - Shark ratios and invalidation", "https://pineify.app/tradingview/chart-patterns/shark"),
                 ("TradingView - Cypher harmonic pattern drawing tool",
                  "https://www.tradingview.com/support/solutions/43000791680/"),
                 ("FTMO Academy - Cypher pattern", "https://academy.ftmo.com/en/trading-glossary/cypher")],
        extra_tags=["shark pattern", "cypher pattern", "shark harmonic pattern", "cypher harmonic pattern",
                    "harmonic patterns explained", "0.786 xc", "0.886 retracement", "harmonic trading strategy",
                    "advanced technical analysis"],
        hashtags=["#harmonicpatterns", "#cypherpattern", "#technicalanalysis", "#learntotrade"],
        summary=("Lesson 4 of Advanced Methods: Harmonics, Elliott & Wyckoff at the ShinobiMaster Trading Academy. "
                 "Learn two newer harmonic patterns where C breaks beyond A: the Shark (C at 1.13 to 1.618 of AB, D "
                 "at 0.886 to 1.13 of XC) and the Cypher (C at 1.272 to 1.414 of XA, D at 0.786 of XC). Every ratio "
                 "is worked out from example numbers, followed by a planned trade for each pattern with a zone, "
                 "confirmation, a stop and targets in R. We also cover why these definitions vary between sources, "
                 "and how they fail. Includes a quiz. Not financial advice."),
        objectives=["Why C breaking past A changes the pattern",
                    "The Shark's ratios and its wide zone",
                    "The Cypher's ratios, measured from X to C",
                    "A planned trade for each, in R",
                    "Shark vs Cypher side by side",
                    "How they fail, practice and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", fixed=True, heading="AN EXAMPLE PRICE CHART",
                 path=_CY_PATH, marks=[dict(m, phase=1) for m in _CY_MARKS if m["kind"] == "seg"
                                       and not m.get("dashed") or m.get("text") == " "],
                 noise=0.015, segs=[
                     dict(upto=40, phase=1,
                          say="Price rallies, pulls back, then breaks to a new high above the first peak. Then it "
                              "reverses, hard, and gives back most of the move."),
                     dict(upto=40, phase=1,
                          say="Most of the patterns in this playlist need C to stay below A. These two don't. They're "
                              "built around that breakout that fails."),
                     dict(upto=40, phase=1,
                          say="Welcome back to Advanced Methods. Today: the Shark and the Cypher, every ratio worked out, "
                              "a planned trade for each, and honestly, where they fall short."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why C breaking past A changes the whole pattern.", show="When C breaks past A"),
                dict(say="Then the Shark, with its ratios and its unusually wide zone.", show="The Shark and its wide zone"),
                dict(say="Next, the Cypher, which is measured from X to C.", show="The Cypher, measured from X to C"),
                dict(say="Then a planned trade for each, in R, and the two side by side.",
                     show="A planned trade for each, in R"),
                dict(say="And finally, how they fail, a practice routine, and a quiz.",
                     show="Failures, practice, and a quiz"),
            ]),
            dict(id="pasta", chapter="When C breaks past A", kind="cards", heading="When C breaks past A", segs=[
                dict(say="Let's start with what makes these two different.", show=None),
                dict(say="In the Gartley, Bat, Butterfly and Crab, C stays below A. In the Shark and the Cypher, C "
                         "breaks beyond A, to a new high in a bullish version.", show="Here, C breaks beyond A"),
                dict(say="So the B to C leg is a breakout. Then the C to D leg is the breakout failing, and price "
                         "falling back.", show="BC = a breakout. CD = it fails."),
                dict(say="Because the big swing is now X to C, both patterns measure D against the X C leg, not just X "
                         "A.", show="D is measured against XC"),
                dict(say="Both are newer. Scott Carney released the Shark in two thousand and eleven. The Cypher is "
                         "usually credited to Darren Oglesbee.", show="Shark: Carney, 2011. Cypher: Oglesbee."),
                dict(say="A warning about labels: Carney names the Shark's points O, X, A, B, C. Many charting tools use X, "
                         "A, B, C, D instead. We'll use X A B C D today. Always check which one a source uses.",
                     show="Shark labels differ: O-X-A-B-C vs X-A-B-C-D"),
            ]),
            dict(id="sharkrules", chapter="Shark ratio rules", kind="compare", fixed=True,
                 heading="Shark rules (X-A-B-C-D labels)",
                 cols=["Point", "Common rule", "Measured against"],
                 rows=[["B", "a pullback inside XA", "the XA leg"], ["C", "1.13 to 1.618 extension, past A", "the AB leg"],
                       ["D", "0.886 to 1.13", "the XC leg"], ["CD leg", "1.618 to 2.24 extension", "the BC leg"]],
                 segs=[
                     dict(rows=0, say="Here are the Shark's rules, written with X A B C D labels. Sources word them "
                                      "differently, so these are the common values."),
                     dict(rows=1, say="B is a pullback that stays inside the X A leg."),
                     dict(rows=2, say="C breaks past A, to one point one three to one point six one eight times the A B "
                                      "leg."),
                     dict(rows=3, say="D completes between zero point eight eight six and one point one three of the X C "
                                      "leg. Around one point zero, D is right back at X."),
                     dict(rows=4, say="And the C D leg is about one point six one eight to two point two four times B C. "
                                      "The zone is where the X C band and the B C band overlap."),
                 ]),
            dict(id="sharkchart", chapter="Shark on a chart", kind="pattern", fixed=True,
                 heading="A BULLISH SHARK (EXAMPLE)", path=_SH_PATH, marks=_SH_MARKS, noise=0.015,
                 segs=[
                     dict(upto=11, phase=1,
                          say="Here's an illustrative chart, with example numbers. Price rallies from X at one hundred to "
                              "A at one hundred fifty."),
                     dict(upto=15, phase=2,
                          say="Then it pulls back to B at one hundred thirty."),
                     dict(upto=20, phase=3,
                          say="Now the breakout. C reaches one hundred sixty, above A. The B C leg is thirty points, one "
                              "point five times the A B leg of twenty."),
                     dict(upto=29, phase=4,
                          say="Then the breakout fails. Price falls all the way to D at one hundred, right back to X."),
                     dict(upto=29, phase=5,
                          say="The zone is wide: ninety two point eight to one hundred six point eight. We'll work out "
                              "where that comes from next."),
                     dict(upto=39, phase=5,
                          say="Here, price bounces from D. Carney describes Shark reactions as often sharp but limited, "
                              "so targets tend to be modest, and the trade is managed actively."),
                 ]),
            dict(id="sharkmath", chapter="Shark by hand", kind="compare", fixed=True,
                 heading="Shark by hand (example numbers)",
                 cols=["", "Calculation", "Result"],
                 rows=[["C vs AB", "(160 − 130) ÷ (150 − 130)", "1.5 (inside 1.13 to 1.618)"],
                       ["XC band", "160 − (60 × 0.886) / (60 × 1.13)", "106.8 down to 92.2"],
                       ["BC band", "160 − (30 × 1.618) / (30 × 2.24)", "111.5 down to 92.8"],
                       ["Overlap = zone", "both bands agree", "92.8 to 106.8"],
                       ["D at 100", "CD 60 ÷ BC 30 / CD 60 ÷ XC 60", "2.0 and 1.0"]],
                 segs=[
                     dict(rows=0, say="Let's work out the Shark by hand."),
                     dict(rows=1, say="C: the B C leg is thirty, and the A B leg is twenty. Thirty divided by twenty is one "
                                      "point five."),
                     dict(rows=2, say="The X C leg is sixty points. Zero point eight eight six of it, measured down from C, "
                                      "is one hundred six point eight. One point one three of it is ninety two point two."),
                     dict(rows=3, say="The B C leg is thirty. One point six one eight times that, down from C, is about one "
                                      "hundred eleven point five. Two point two four times is ninety two point eight."),
                     dict(rows=4, say="The zone is where both bands overlap: ninety two point eight to one hundred six "
                                      "point eight. That's about a quarter of the X C leg. Very wide."),
                     dict(rows=5, say="D at one hundred fits both: C D is two times B C, and exactly one times X C."),
                 ]),
            dict(id="sharktrade", chapter="A Shark trade", kind="pattern", fixed=True,
                 heading="PLANNING A SHARK TRADE (EXAMPLE)", path=_SH_PATH, marks=_SH_TRADE, noise=0.015,
                 segs=[
                     dict(upto=29, phase=1,
                          say="Here's the Shark with its zone. A wide zone means you can't just buy the top of it. You "
                              "wait for price to show a reaction."),
                     dict(upto=30, phase=2,
                          say="A candle rejects the area near one hundred and closes at one hundred four. That's the "
                              "entry. The stop goes below the zone, at ninety one."),
                     dict(upto=30, phase=3,
                          say="Targets at retracements of C D: zero point three eight two is about one hundred twenty two "
                              "point nine, and zero point six one eight is about one hundred thirty seven point one."),
                     dict(upto=39, phase=3,
                          say="Here, price reaches the first target and stalls. That fits the idea of a short, sharp "
                              "reaction, but nothing guarantees even that much."),
                 ]),
            dict(id="cypherrules", chapter="Cypher ratio rules", kind="compare", fixed=True,
                 heading="Cypher rules (common versions)",
                 cols=["Point", "Common rule", "Measured against"],
                 rows=[["B", "0.382 to 0.618 retracement", "the XA leg"],
                       ["C", "1.272 to 1.414 extension (some 1.13)", "the XA leg, from X"],
                       ["D", "0.786 retracement", "the XC leg"], ["Also", "C breaks past A", "the A level"]],
                 segs=[
                     dict(rows=0, say="Now the Cypher's rules."),
                     dict(rows=1, say="B retraces zero point three eight two to zero point six one eight of the X A leg."),
                     dict(rows=2, say="C breaks past A. The distance from X to C is about one point two seven two to one "
                                      "point four one four times the X A leg. Some tools accept from one point one three."),
                     dict(rows=3, say="D completes at the zero point seven eight six retracement of the whole X C leg. "
                                      "That single level is the heart of the Cypher."),
                     dict(rows=4, say="So the Cypher is easy to describe: a failed breakout above A, and a deep pullback "
                                      "to zero point seven eight six of X C."),
                 ]),
            dict(id="cypherchart", chapter="Cypher on a chart", kind="pattern", fixed=True,
                 heading="A BULLISH CYPHER (EXAMPLE)", path=_CY_PATH, marks=_CY_MARKS, noise=0.015,
                 segs=[
                     dict(upto=11, phase=1,
                          say="Here's an illustrative Cypher, with example numbers. X at one hundred, A at two hundred."),
                     dict(upto=15, phase=2,
                          say="B pulls back to one hundred fifty, which is zero point five of X A."),
                     dict(upto=21, phase=3,
                          say="Then C breaks above A, to two hundred thirty. From X to C is one hundred thirty points: "
                              "one point three times the X A leg."),
                     dict(upto=30, phase=4,
                          say="Then the breakout fails, and price falls to D at one hundred twenty seven point eight."),
                     dict(upto=30, phase=5,
                          say="That's the zero point seven eight six retracement of the X C leg. Notice D is still above "
                              "X."),
                     dict(upto=40, phase=5,
                          say="Here, price turns up from D. In another example, the pullback keeps going to X or below, "
                              "and the pattern simply fails."),
                 ]),
            dict(id="cyphermath", chapter="Cypher by hand", kind="compare", fixed=True,
                 heading="Cypher by hand (example numbers)",
                 cols=["", "Calculation", "Result"],
                 rows=[["B", "(200 − 150) ÷ 100", "0.50 of XA"], ["C range", "100 + (100 × 1.272) to (100 × 1.414)",
                                                                    "227.2 to 241.4"],
                       ["C", "(230 − 100) ÷ 100", "1.30 of XA"], ["D (0.786 XC)", "230 − (130 × 0.786)", "127.8"]],
                 segs=[
                     dict(rows=0, say="Let's check the Cypher by hand."),
                     dict(rows=1, say="B: price gave back fifty of the one hundred point X A leg. Zero point five."),
                     dict(rows=2, say="C's allowed range: one point two seven two to one point four one four times X A, "
                                      "added to X. That's two hundred twenty seven point two to two hundred forty one "
                                      "point four."),
                     dict(rows=3, say="C at two hundred thirty is one hundred thirty points from X. That's one point three "
                                      "times X A. Inside the range."),
                     dict(rows=4, say="D: zero point seven eight six times one hundred thirty is about one hundred two point "
                                      "two. Two hundred thirty minus that is about one hundred twenty seven point eight."),
                 ]),
            dict(id="cyphertrade", chapter="A Cypher trade", kind="pattern", fixed=True,
                 heading="PLANNING A CYPHER TRADE (EXAMPLE)", path=_CY_PATH, marks=_CY_TRADE, noise=0.015,
                 segs=[
                     dict(upto=30, phase=1,
                          say="The Cypher's zone, in example numbers: one hundred twenty four to one hundred thirty one, "
                              "around the zero point seven eight six level."),
                     dict(upto=31, phase=2,
                          say="A candle rejects the zone and closes at one hundred thirty one: the entry. The stop goes at "
                              "one hundred thirteen, below the zero point eight eight six level of X C."),
                     dict(upto=31, phase=3,
                          say="Targets at retracements of C D: about one hundred sixty six point eight, and one hundred "
                              "ninety one."),
                     dict(upto=40, phase=3,
                          say="Here, price reaches the first target, then pulls back. The second target is never reached "
                              "in this example."),
                 ]),
            dict(id="inr", chapter="Both trades in R", kind="compare", fixed=True,
                 heading="Both trades in R (example numbers)",
                 cols=["", "Shark", "Cypher"],
                 rows=[["Entry / stop", "104 / 91", "131 / 113"], ["Risk per share", "$13", "$18"],
                       ["Shares for $100 risk", "7 shares ($91)", "5 shares ($90)"],
                       ["T1 (0.382 CD)", "122.9 ≈ 1.5R", "166.8 ≈ 2R"], ["T2 (0.618 CD)", "137.1 ≈ 2.5R", "191 ≈ 3.3R"]],
                 segs=[
                     dict(rows=0, say="Let's compare the two trades in R, with a one hundred dollar risk per trade, in "
                                      "example numbers."),
                     dict(rows=1, say="The Shark enters at one hundred four with a stop at ninety one. The Cypher enters at "
                                      "one hundred thirty one with a stop at one hundred thirteen."),
                     dict(rows=2, say="That's thirteen dollars of risk per share for the Shark, and eighteen for the Cypher."),
                     dict(rows=3, say="So seven shares for the Shark, risking ninety one dollars, and five for the Cypher, "
                                      "risking ninety."),
                     dict(rows=4, say="The first targets are about one and a half R, and about two R."),
                     dict(rows=5, say="The second targets are about two and a half R, and about three point three R. Those "
                                      "are reached less often. And if the stop is hit, you lose about one R plus costs."),
                 ]),
            dict(id="versus", chapter="Shark vs Cypher", kind="compare", fixed=True, heading="Shark vs Cypher",
                 cols=["", "Shark", "Cypher"],
                 rows=[["C measured as", "1.13 to 1.618 of AB", "1.272 to 1.414 of XA"],
                       ["D measured as", "0.886 to 1.13 of XC", "0.786 of XC"],
                       ["D compared with X", "Near X, above or below", "Above X"],
                       ["Zone", "Wide band", "One key level"]],
                 segs=[
                     dict(rows=0, say="Side by side."),
                     dict(rows=1, say="Both have C beyond A. The Shark measures C against A B. The Cypher measures it "
                                      "against X A."),
                     dict(rows=2, say="The Shark's D is zero point eight eight six to one point one three of X C. The "
                                      "Cypher's D is zero point seven eight six of X C."),
                     dict(rows=3, say="So the Shark's D is near X, and can go slightly past it. The Cypher's D stays above "
                                      "X."),
                     dict(rows=4, say="And the Shark's zone is a wide band, while the Cypher has one key level. Wider zones "
                                      "mean more patience before you enter."),
                 ]),
            dict(id="fail", chapter="How they fail", kind="cards", heading="How they fail", segs=[
                dict(say="Now the honest part.", show=None),
                dict(say="The breakout above A may not fail at all. If price keeps rising, there's no C yet, and no "
                         "pattern.", show="The breakout may simply keep going"),
                dict(say="Definitions vary. Different sources use different labels and ranges for these patterns, so "
                         "two traders can disagree on whether one even exists.", show="Definitions and labels vary"),
                dict(say="Wide ranges mean many shapes qualify. That makes it easy to see patterns that aren't really "
                         "there.", show="Wide ranges: easy to see false patterns"),
                dict(say="And hindsight makes the failed breakout look obvious. In real time, you don't know C is "
                         "finished until price has already fallen a long way.", show="C is only clear in hindsight"),
                dict(say="Nothing works every time. A hard stop and a small size come first.",
                     show="Hard stop and small size first"),
            ]),
            dict(id="practice", chapter="Practice routine", kind="cards", heading="Practice routine", segs=[
                dict(say="Here's a practice routine.", show=None),
                dict(say="Pick one labelling system and one set of ratios, and write them down.",
                     show="1. One labelling system, written rules"),
                dict(say="On past charts with bar replay, look for breakouts above a prior high that then fail.",
                     show="2. Bar replay: find failed breakouts"),
                dict(say="Project the D zone before price gets there, and plan the entry, stop and targets.",
                     show="3. Project the zone and plan first"),
                dict(say="Record every result, including breakouts that never failed.", show="4. Record every result"),
                dict(say="Test many examples, then demo trade first. This is not financial advice.",
                     show="5. Many examples, then demo first"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="What do the Shark and the Cypher have in common?",
                          options=["C breaks beyond A", "D goes far past X", "B is always 0.886"], answer=0,
                          tag="IN COMMON"),
                     dict(text="X is 100 and C is 230. Where is the Cypher's D (0.786 of XC)?",
                          options=["127.8", "150", "102.2"], answer=0, tag="CYPHER D"),
                     dict(text="Why does the Shark's wide zone call for patience?",
                          options=["Price can travel far inside it", "It's always exact", "It has no stop"], answer=0,
                          tag="WIDE ZONE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. What do the Shark and the Cypher have in common? A, C breaks beyond "
                             "A. B, D goes far past X. Or C, B is always zero point eight eight six.",
                          "The answer is A, C breaks beyond A.",
                          "That failed breakout is what sets both patterns apart from the Gartley, Bat, Butterfly and "
                          "Crab.") +
                       _q(1, "Question two. X is at one hundred, and C is at two hundred thirty. Where is the Cypher's D, "
                             "at zero point seven eight six of X C? A, one hundred twenty seven point eight. B, one hundred "
                             "fifty. Or C, one hundred two point two.",
                          "The answer is A, one hundred twenty seven point eight.",
                          "The X C leg is one hundred thirty points. Zero point seven eight six of it is about one hundred "
                          "two point two, measured down from C at two hundred thirty.") +
                       _q(2, "Question three. Why does the Shark's wide zone call for patience? A, because price can travel "
                             "far inside it. B, because it's always exact. Or C, because it has no stop.",
                          "The answer is A, because price can travel far inside it.",
                          "Buying the top of a wide zone can mean a big move against you before price reacts. Waiting "
                          "for a reaction candle helps, but nothing removes the risk.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="In the Shark and the Cypher, C breaks beyond A, and D is measured against the X C leg.",
                     show="C beyond A, D measured against XC"),
                dict(say="Shark: C at one point one three to one point six one eight of A B, D at zero point eight eight "
                         "six to one point one three of X C.", show="Shark: C 1.13-1.618 AB, D 0.886-1.13 XC"),
                dict(say="Cypher: C at one point two seven two to one point four one four of X A, D at zero point seven "
                         "eight six of X C.", show="Cypher: C 1.272-1.414 XA, D 0.786 XC"),
                dict(say="Labels and ranges vary between sources. Write down yours, and stick to them.",
                     show="Definitions vary: write yours down"),
                dict(say="Confirm in the zone, stop beyond it, and test on past charts and demo first.",
                     show="Confirm, stop beyond, test first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll tie the harmonic patterns together: Harmonic Invalidation and "
                         "Fibonacci Confluence.", show="Next: Invalidation and Fibonacci Confluence"),
                dict(say="Every lesson in this series is in the Advanced Methods playlist: Harmonics, Elliott and "
                         "Wyckoff.", show="All lessons: the Advanced Methods playlist"),
                dict(say="Thanks for watching, and see you in lesson five.", show="See you in lesson 5"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-86  (topics 511, 510)
    "a86_harmonic_invalidation_confluence": dict(
        code="A-86", track="A", topics=[511, 510], playlist=ADVANCED,
        title="Harmonic Invalidation and Fibonacci Confluence",
        titles=["Harmonic Pattern Invalidation and Fibonacci Confluence Explained (Tolerance, Zones, Stops)",
                "When Is a Harmonic Pattern Wrong? Ratio Tolerance and Invalidation (Advanced Lesson 5)",
                "Fibonacci Confluence Zones for Harmonic Patterns, Worked Out Honestly"],
        thumb=("HARMONIC", "INVALIDATION", "& CONFLUENCE"), thumb_tag="ADVANCED 5",
        thumb_setup="fakeout", panel_tag="ADVANCED\nlesson 5",
        level="Advanced Methods - lesson 5", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[_SRC_CARNEY, _SRC_ABCD,
                 ("Pineify - Harmonic pattern ratios and tolerance", "https://pineify.app/free-tools/harmonic-pattern-calculator"),
                 ("Pineify - Shark ratios and invalidation", "https://pineify.app/tradingview/chart-patterns/shark")],
        extra_tags=["harmonic pattern invalidation", "fibonacci confluence", "potential reversal zone",
                    "harmonic patterns explained", "fibonacci confluence zone", "harmonic trading stop loss",
                    "ratio tolerance", "prz trading", "advanced technical analysis"],
        hashtags=["#harmonicpatterns", "#fibonacci", "#technicalanalysis", "#learntotrade"],
        summary=("Lesson 5 of Advanced Methods: Harmonics, Elliott & Wyckoff at the ShinobiMaster Trading Academy. "
                 "Learn how much ratio tolerance to allow (worked out with example numbers), when a harmonic pattern "
                 "is broken before and after completion, and how to build a completion zone from Fibonacci confluence "
                 "plus other levels such as an old swing low. Then see a trade where the pattern fails and the planned "
                 "stop does its job, why too much confluence means nothing, and a written checklist. Includes a quiz. "
                 "Not financial advice."),
        objectives=["Why ratio rules need a tolerance",
                    "Tolerance worked out with example numbers",
                    "Invalidation: before and after D",
                    "Building a zone from Fibonacci confluence",
                    "A failed pattern, and a planned loss",
                    "Honest limits, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", fixed=True, heading="AN EXAMPLE PRICE CHART",
                 path=_IV_PATH, marks=_IV_INTRO, noise=0.015, segs=[
                     dict(upto=37, phase=1,
                          say="This pattern fits the rules. Every leg, every ratio. Price reaches the zone, and bounces."),
                     dict(upto=43, phase=1,
                          say="Then it falls straight through, as if the pattern was never there. That happens a lot. "
                              "The question is whether you planned for it."),
                     dict(upto=43, phase=1,
                          say="Welcome back to Advanced Methods. Today: how much ratio error to allow, when a harmonic "
                              "pattern is wrong, and how to build a zone from Fibonacci confluence, honestly."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why ratio rules need a tolerance, worked out with example numbers.",
                     show="Ratio tolerance, with example numbers"),
                dict(say="Then invalidation: how to tell that a pattern is broken, before and after D.",
                     show="Invalidation, before and after D"),
                dict(say="Next, building a completion zone from Fibonacci confluence and other levels.",
                     show="Building a zone from confluence"),
                dict(say="Then a failed pattern on a chart, and what the planned loss looks like.",
                     show="A failed pattern and a planned loss"),
                dict(say="And finally, honest limits, a checklist, and a quiz.", show="Limits, a checklist, and a quiz"),
            ]),
            dict(id="tolerance", chapter="Why tolerance", kind="cards", heading="Why rules need a tolerance", segs=[
                dict(say="Real swings almost never land on an exact ratio.", show=None),
                dict(say="A B point might retrace zero point six zero, or zero point six three, instead of exactly zero "
                         "point six one eight.", show="Real B points: 0.60, 0.63, not 0.618"),
                dict(say="So traders allow a tolerance: how far a measured ratio may be from the ideal one and still "
                         "count.", show="TOLERANCE: how much error still counts"),
                dict(say="There's no official tolerance. Charting tools and traders use different settings, so you "
                         "must choose one and write it down.", show="No official number: choose and write it down"),
                dict(say="Too tight, and you'll almost never find a pattern. Too loose, and nearly every zigzag "
                         "qualifies, so the pattern means very little.", show="Too tight = none. Too loose = everything."),
                dict(say="And keep the same tolerance on every chart. Loosening it after you've seen the result is "
                         "just fitting the past.", show="Same tolerance every time"),
            ]),
            dict(id="tolmath", chapter="Tolerance by hand", kind="compare", fixed=True,
                 heading="Tolerance ± 0.03 (example numbers)",
                 cols=["", "Ratio window", "Price (X 100, A 200)"],
                 rows=[["Gartley B", "0.588 to 0.648", "141.2 to 135.2"], ["Gartley D", "0.756 to 0.816", "124.4 to 118.4"],
                       ["Measured B at 140", "0.60", "Inside: still a Gartley"],
                       ["Measured B at 145", "0.55", "Outside: not a Gartley"]],
                 segs=[
                     dict(rows=0, say="Let's use an example tolerance of plus or minus zero point zero three, with X at one "
                                      "hundred and A at two hundred. This is an example setting, not a rule."),
                     dict(rows=1, say="A Gartley's B is ideally zero point six one eight. With the tolerance, anything from "
                                      "zero point five eight eight to zero point six four eight counts. In price, one "
                                      "hundred forty one point two down to one hundred thirty five point two."),
                     dict(rows=2, say="D is ideally zero point seven eight six. The window is zero point seven five six to "
                                      "zero point eight one six. In price, one hundred twenty four point four down to one "
                                      "hundred eighteen point four."),
                     dict(rows=3, say="If B turns at one hundred forty, that's zero point six zero. Inside the window, so "
                                      "it still counts as a Gartley."),
                     dict(rows=4, say="If B turns at one hundred forty five, that's zero point five five. Outside the "
                                      "window, and also too deep for a Bat. Under these rules, it's simply no trade."),
                 ]),
            dict(id="invalid", chapter="What invalidation is", kind="cards", heading="What invalidation is", segs=[
                dict(say="Now invalidation.", show=None),
                dict(say="Invalidation is the price, or event, that proves the pattern idea wrong. You decide it before "
                         "you trade.", show="INVALIDATION: what proves the idea wrong"),
                dict(say="Before D, a pattern can break while it's still forming. For example, if C runs past A in a "
                         "Gartley, it's no longer a Gartley.", show="Before D: the shape breaks a rule"),
                dict(say="After D, the pattern is broken when price moves clearly beyond the completion zone, and keeps "
                         "going.", show="After D: price runs clearly past the zone"),
                dict(say="Your stop should sit at, or just beyond, that point. Not at a random number, and not wherever "
                         "the loss feels comfortable.", show="The stop goes where the idea is wrong"),
                dict(say="And one more kind of invalidation: if price takes too long, or never reacts in the zone, many "
                         "traders simply cancel the plan.", show="No reaction in the zone? Cancel the plan."),
            ]),
            dict(id="bypattern", chapter="Invalidation by pattern", kind="compare", fixed=True,
                 heading="When is it broken? (common versions)",
                 cols=["Pattern", "Broken while forming", "Broken after D"],
                 rows=[["Gartley, Bat", "B or C past X or A", "Price clearly past X"],
                       ["Butterfly", "C past A", "Clearly past the 1.618 XA level"],
                       ["Crab, Deep Crab", "C past A", "Clearly past the 1.618 XA zone"],
                       ["Shark", "C fails to pass A", "Clearly past 1.13 of XC"],
                       ["Cypher", "C fails to pass A", "Price past X"]],
                 segs=[
                     dict(rows=0, say="Here's a summary of common invalidation points. Sources differ a little, so treat "
                                      "these as typical."),
                     dict(rows=1, say="Gartley and Bat: broken if B or C goes past X or A while forming, or if price falls "
                                      "clearly past X after D."),
                     dict(rows=2, say="Butterfly: broken if C goes past A. After D, many traders give up beyond the one "
                                      "point six one eight extension."),
                     dict(rows=3, say="Crab and Deep Crab: D is already at one point six one eight, so a clear move beyond "
                                      "that zone breaks it."),
                     dict(rows=4, say="The Shark needs C to break past A. After D, a clear move beyond one point one three of "
                                      "X C breaks it."),
                     dict(rows=5, say="And the Cypher also needs C past A. After D, price past X breaks it. Your stop goes "
                                      "at or before these points, never after them."),
                 ]),
            dict(id="failchart", chapter="A failed pattern", kind="pattern", fixed=True,
                 heading="A FAILED GARTLEY (EXAMPLE)", path=_IV_PATH, marks=_IV_FAIL, noise=0.015,
                 segs=[
                     dict(upto=34, phase=1,
                          say="Here's an illustrative Gartley with example numbers: X one hundred, A two hundred, and D "
                              "at one hundred twenty one point four. Price reaches the zone at D."),
                     dict(upto=36, phase=2,
                          say="A candle bounces, and the trader enters at one hundred twenty four. The stop is at one "
                              "hundred ten, just beyond the zero point eight eight six level."),
                     dict(upto=43, phase=3,
                          say="Then price turns down and falls through the stop, and then through X at one hundred."),
                     dict(upto=43, phase=4,
                          say="The pattern is invalidated. With seven shares and a fourteen dollar risk per share, the "
                              "loss is about ninety eight dollars, plus costs. Planned, sized, and survivable."),
                     dict(upto=43, phase=4,
                          say="Without the stop, the same trade keeps losing as price falls. The invalidation point is "
                              "what turns a failed pattern into a small, known loss."),
                 ]),
            dict(id="confluence", chapter="What confluence is", kind="cards", heading="What confluence is", segs=[
                dict(say="Now the second topic: confluence.", show=None),
                dict(say="Confluence means several separate reasons pointing to the same price area.",
                     show="CONFLUENCE: several reasons, one area"),
                dict(say="A harmonic zone is already Fibonacci confluence: an X A ratio, a B C extension, and an A B "
                         "equals C D measurement, clustered together.", show="Harmonic zone = Fibonacci confluence"),
                dict(say="Some traders add other kinds of level: an old swing high or low, a round number, or a level "
                         "from a higher timeframe.", show="Add other levels: old swings, round numbers"),
                dict(say="But be careful. Fibonacci ratios drawn on the same swings are closely related. Three ratios on "
                         "one swing are not three independent reasons.", show="Related ratios ≠ independent reasons"),
                dict(say="A level that comes from something else, like an old swing low, is usually a stronger "
                         "addition than one more ratio.", show="Different sources beat more ratios"),
            ]),
            dict(id="buildzone", chapter="Building the zone", kind="compare", fixed=True,
                 heading="Building a zone (example numbers)",
                 cols=["Level", "Calculation", "Price"],
                 rows=[["0.786 of XA", "200 − (100 × 0.786)", "121.4"], ["AB = CD", "183.2 − 61.8", "121.4"],
                       ["1.272 of BC", "183.2 − (45 × 1.272)", "126.0"], ["Old swing low", "from the chart, earlier",
                                                                          "120"],
                       ["1.618 of BC", "183.2 − (45 × 1.618)", "110.4 (too far, left out)"],
                       ["The zone", "the cluster", "119 to 126"]],
                 segs=[
                     dict(rows=0, say="Let's build a zone from the Gartley's example numbers: X one hundred, A two hundred, "
                                      "B one hundred thirty eight point two, C one hundred eighty three point two."),
                     dict(rows=1, say="The zero point seven eight six level of X A is one hundred twenty one point four."),
                     dict(rows=2, say="A B equals C D: C minus the sixty one point eight point A B leg is also one hundred "
                                      "twenty one point four."),
                     dict(rows=3, say="One point two seven two times the forty five point B C leg, measured down from C, is "
                                      "about one hundred twenty six."),
                     dict(rows=4, say="And an old swing low, from earlier on the chart, at one hundred twenty. That one comes "
                                      "from a different source."),
                     dict(rows=5, say="One point six one eight of B C gives about one hundred ten point four. That's far from "
                                      "the others, so it's left out. You don't need every level to agree."),
                     dict(rows=6, say="The cluster gives a zone from one hundred nineteen to one hundred twenty six. Narrow "
                                      "enough to plan around, wide enough for real price action."),
                 ]),
            dict(id="cfchart", chapter="Confluence on a chart", kind="pattern", fixed=True,
                 heading="CONFLUENCE ZONE (EXAMPLE)", path=_CF_PATH, marks=_CF_MARKS, noise=0.015,
                 segs=[
                     dict(upto=34, phase=1,
                          say="Here's the same Gartley on an illustrative chart, but in a version where it works."),
                     dict(upto=34, phase=2,
                          say="On the left, an old swing low at one hundred twenty. Price turned there before."),
                     dict(upto=34, phase=3,
                          say="The zero point seven eight six level and A B equals C D both land at one hundred twenty one "
                              "point four."),
                     dict(upto=34, phase=4,
                          say="And the one point two seven two extension of B C is at about one hundred twenty six."),
                     dict(upto=42, phase=5,
                          say="Together they make the zone, from one hundred nineteen to one hundred twenty six. Here, price "
                              "reacts from it. But as you just saw, the same zone can fail. Confluence raises interest, "
                              "not certainty."),
                 ]),
            dict(id="toomuch", chapter="Too much confluence", kind="cards", heading="Too much confluence", segs=[
                dict(say="There's a trap here.", show=None),
                dict(say="With enough tools, every price has confluence. Fibonacci levels, moving averages, pivots, round "
                         "numbers. Something always lines up.", show="Enough tools = confluence everywhere"),
                dict(say="So only count levels you marked before price arrived. Adding them afterwards is hindsight.",
                     show="Only count levels marked in advance"),
                dict(say="Limit yourself to a few kinds of level, and keep them the same on every chart.",
                     show="A few kinds of level, always the same"),
                dict(say="And confluence doesn't make a stop unnecessary. A zone with five reasons can still fail.",
                     show="Five reasons can still fail"),
            ]),
            dict(id="checklist", chapter="A checklist", kind="flow", heading="A harmonic checklist",
                 nodes=[("Rules", "Ratios + tolerance"), ("Valid?", "Not invalidated"), ("Zone", "Cluster, in advance"),
                        ("Confirm", "Reaction candle"), ("Risk", "Stop, size, R")],
                 segs=[
                     dict(upto=0, say="Let's put it together in a checklist. First, your written rules: the ratios for "
                                      "each pattern, and your tolerance."),
                     dict(upto=1, say="Second, check the pattern isn't already broken. Did C stay where it should? Are the "
                                      "ratios inside your window?"),
                     dict(upto=2, say="Third, build the zone before price gets there, from the cluster of levels."),
                     dict(upto=3, say="Fourth, wait for a reaction in the zone. A touch alone is not a signal."),
                     dict(upto=4, say="Fifth, place the stop at the invalidation point, size from your risk rule, and check "
                                      "the reward to risk before you enter."),
                     dict(upto=4, note="Any box fails? No trade.",
                          say="If any step fails, there's no trade. Skipping a trade costs nothing."),
                 ]),
            dict(id="money", chapter="The plan in $", kind="cards", fixed=True,
                 heading="The plan in $ (example numbers)", segs=[
                     dict(say="Here's the full plan for the Gartley zone, with example numbers. Account ten thousand "
                              "dollars, one percent risk, one hundred dollars.", show="Account $10,000 · risk 1% = $100"),
                     dict(say="Before entry: if price closes below one hundred eighteen point four, outside the D window, "
                              "before any reaction, the plan is cancelled.",
                          show="Close below $118.40 before entry → cancel"),
                     dict(say="Entry one hundred twenty four after a reaction candle. Stop one hundred ten, just beyond the "
                              "zero point eight eight six level. Fourteen dollars a share.",
                          show="Entry $124, stop $110 = $14 a share"),
                     dict(say="One hundred divided by fourteen is about seven point one, so seven shares, risking ninety "
                              "eight dollars.", show="$100 ÷ $14 ≈ 7.1 → 7 shares, risk $98"),
                     dict(say="Target one at one hundred forty five is twenty one dollars above entry: one and a half R, or "
                              "one hundred forty seven dollars.", show="T1 $145: +$21 = 1.5R → +$147"),
                     dict(say="If the stop is hit, the loss is about ninety eight dollars plus costs. You knew that number "
                              "before you entered.", show="Stop hit: −$98 plus costs, known in advance"),
                 ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="Honest limits of harmonics", segs=[
                dict(say="To close this part of the playlist, let's be honest about harmonic patterns as a whole.",
                     show=None),
                dict(say="They're subjective. Which swings count as X, A, B and C is a judgement call, and two traders "
                         "often disagree.", show="Which swings count? A judgement call"),
                dict(say="Hindsight makes them look better than they are. Perfect examples get shared. Failures get "
                         "forgotten.", show="Hindsight: failures get forgotten"),
                dict(say="Many patterns fail, and the evidence that they give an edge on their own is limited and mixed.",
                     show="Many fail. Evidence is limited and mixed."),
                dict(say="It's easy to see patterns that aren't there, especially with loose tolerance and lots of "
                         "confluence levels.", show="Easy to see patterns that aren't there"),
                dict(say="Used carefully, they're a way to mark areas and plan risk. Nothing more, and nothing works every "
                         "time.", show="A way to mark areas and plan risk"),
            ]),
            dict(id="practice", chapter="Practice routine", kind="cards", heading="Practice routine", segs=[
                dict(say="Here's a practice routine that brings it all together.", show=None),
                dict(say="Write your rules, your tolerance and your invalidation points for every pattern you trade.",
                     show="1. Rules, tolerance, invalidation in writing"),
                dict(say="Use bar replay on past charts, and mark zones before price arrives.",
                     show="2. Bar replay: zones marked in advance"),
                dict(say="Record every pattern, including the invalidated ones, and how big the losses were.",
                     show="3. Record every pattern and every loss"),
                dict(say="Compare patterns with confluence from different sources against patterns without it.",
                     show="4. Compare with and without confluence"),
                dict(say="After a large sample, decide honestly. Then demo trade first. This is not financial advice.",
                     show="5. Large sample, then demo first"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Your tolerance is ±0.03. B measures 0.55 of XA. Is it a Gartley?",
                          options=["Yes, close enough", "No, outside 0.588-0.648", "Yes, if D fits"], answer=1, tag="TOLERANCE"),
                     dict(text="Where should the stop go in a harmonic trade?",
                          options=["At the invalidation point", "Wherever feels comfortable", "Nowhere"], answer=0,
                          tag="WHERE'S THE STOP?"),
                     dict(text="Which adds the most independent confluence to a Fib zone?",
                          options=["One more ratio on the same swing", "An old swing low", "A bigger zone"], answer=1,
                          tag="CONFLUENCE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Your tolerance is plus or minus zero point zero three. B measures "
                             "zero point five five of X A. Is it a Gartley? A, yes, it's close enough. B, no, it's outside "
                             "zero point five eight eight to zero point six four eight. Or C, yes, if D fits.",
                          "The answer is B, no.",
                          "Zero point six one eight minus zero point zero three is zero point five eight eight. Zero point "
                          "five five is outside the window, so under these rules there's no Gartley, and no trade.") +
                       _q(1, "Question two. Where should the stop go in a harmonic trade? A, at the invalidation point. B, "
                             "wherever feels comfortable. Or C, nowhere.",
                          "The answer is A, at the invalidation point.",
                          "The stop belongs where the pattern idea is proven wrong. Then you size the position so that "
                          "loss fits your risk rule.") +
                       _q(2, "Question three. Which adds the most independent confluence to a Fibonacci zone? A, one more "
                             "ratio on the same swing. B, an old swing low. Or C, a bigger zone.",
                          "The answer is B, an old swing low.",
                          "Ratios on the same swing are closely related. A level from a different source, marked in "
                          "advance, is a more independent reason.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Real ratios are never exact, so choose a tolerance, write it down, and keep it the same.",
                     show="Choose a tolerance, keep it the same"),
                dict(say="Invalidation is what proves the idea wrong, before or after D. The stop goes there.",
                     show="Invalidation decides the stop"),
                dict(say="A harmonic zone is Fibonacci confluence. Levels from different sources, marked in advance, add "
                         "the most.", show="Confluence: different sources, in advance"),
                dict(say="Too much confluence means nothing, and any zone can fail.", show="Any zone can fail"),
                dict(say="Use the checklist, size from your risk rule, and test on past charts and demo first.",
                     show="Checklist, risk rule, test first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we move from harmonics to another classic method: Elliott Wave, impulse "
                         "and correction.", show="Next: Elliott Wave: Impulse and Correction"),
                dict(say="Every lesson in this series is in the Advanced Methods playlist: Harmonics, Elliott and "
                         "Wyckoff.", show="All lessons: the Advanced Methods playlist"),
                dict(say="Thanks for watching, and see you in lesson six.", show="See you in lesson 6"),
            ]),
        ]),
}
