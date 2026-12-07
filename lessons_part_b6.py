"""lessons_part_b6.py - B-56 .. B-58 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

# ShinobiMaster Two-Candle Range Breakout, lessons 5-7 (B-56, B-57, B-58). Rules UPDATED Dec 5, 2026
# (TWO_CANDLE_RULES.md): breakout = at least 25% of the real body beyond R/S. STRONG (50%+ outside and a
# breakout-side wick shorter than half the body) -> Stop A enters at the close. WEAKER (25% to under 50%, or a
# long wick) -> Stop A enters with a stop order at the breakout candle's wick tip (owner update Dec 7: on a LONG-WICK
# breakout the Stop A entry is the BODY TOP / BOTTOM instead - a stop order there after a dip back into the body, or a
# limit order there; the weak-body case keeps the wick tip). Stop B: after the retest, a stop
# order at the BREAKOUT candle's wick tip; stop 3-5 ticks beyond the retest candle's wick. Target 2:1 (owner, Dec 7
# 2026: reward = 2 x risk) from the actual entry. No break of the tip = no trade. About half of the trade charts
# draw the level as a grey ZONE BOX around the sideways base candles with a dashed middle line (_wzone, _ezone).
#
# Two kinds of chart below:
#  1. Waypoint charts in 0..1 units (R = 0.60, S = 0.40; dir="bear" flips the picture). Their breakout candle
#     opens 0.50 and closes 0.78 (64% of the body above R, upper wick at most 0.035 = a STRONG breakout, so
#     Stop A enters at the close). Checked over 400 random seeds with the real patterns.build().
#  2. EXACT-candle charts for every Stop B / wick-tip scene: each candle is drawn from THREE waypoints (low,
#     high, close) and the segs merge them with agg=3, so every drawn candle has exactly the NQ example prices
#     written below (open = previous close). Candle k is drawn at x = 3k + 1; "upto" = 3 x candles shown.
#     Checked over 400 random seeds: every merged candle matches its O/H/L/C to 0.01 point.

TC = "ShinobiMaster Breakout Method"
_HIDDEN = dict(o=0.5, h=0.5, l=0.5, c=0.5)   # never shown (upto <= 4): keeps the 4th name clear of the corner note


def _rs(x0=5.6, ph=1, touches=(6, 9, 11)):
    """The key level (owner update Dec 7, 2026): one line at 0.60, R on BUY charts (S on dir="bear" charts, where the
    label swaps automatically), starting at the first touch, plus circles on the wicks that touch it."""
    return [dict(kind="hline", y=0.60, x0=x0, label=["R", "S"], phase=ph)] + \
        [dict(kind="point", at=k, where="high", phase=ph) for k in touches]


def _wzone(ph=1):
    """Owner, Dec 7 2026: the level drawn as a grey ZONE BOX around the sideways base candles (6-13), with a dashed
    line through the middle (only a marker). Box top = R on BUY charts; on dir="bear" charts the box bottom = S."""
    return [dict(kind="zone", y0=0.44, y1=0.60, x0=5.5, x1=14.5, color="muted", phase=ph),
            dict(kind="hline", y=0.52, x0=5.5, x1=13.3, color="muted", dashed=True, phase=ph),
            dict(kind="text", x=9.5, y=0.65, text=["ZONE TOP = R", "ZONE BOTTOM = S"], color="muted", size=19,
                 phase=ph)]


# Lead-in shared by the waypoint BUY charts: a trend move up (candle 3 always closes red, a small counter-candle),
# then a sideways range under R = 0.60 whose wicks touch R on candles 6, 9 and 11 (no candle before 14 goes above R).
_LEAD = [[0, 0.06], [2, 0.26], [3, 0.20], [4, 0.17], [6, 0.60], [7, 0.47], [9, 0.60], [10, 0.47], [11, 0.60],
         [12, 0.46], [13, 0.50]]
# BUY, Stop A trade (strong breakout, entry at the close), no retest, 2:1 target (1.38) hit on candle 24: the final
# run is 5 candles (19 -> 24), normal-size candles.
# Breakout = candle 14 (opens 0.50, closes 0.78).


def _lead_w(n):
    """_LEAD with 3, 2 or 1 touches of R = 0.60: n=2 lowers the candle 9 peak, n=1 also the candle 11 peak."""
    out = [list(p) for p in _LEAD]
    for p in out:
        if (n <= 2 and p[0] == 9) or (n == 1 and p[0] == 11):
            p[1] = 0.53 if p[0] == 9 else 0.54
    return out


_BUY_A = _LEAD + [[14, 0.78], [15, 0.86], [16, 0.80], [18, 1.00], [19, 0.95], [24, 1.42]]
# Failed BUY, Stop A trade (strong breakout): breakout 14, candle 15 goes higher (no retest), candle 17 hits the stop.
_FAIL_A = _lead_w(1) + [[14, 0.78], [15, 0.84], [16, 0.62], [17, 0.44], [18, 0.52], [20, 0.36], [22, 0.46],
           [24, 0.40]]

_BUY_A_MARKS = _rs() + [
    dict(kind="text", x=8.5, y=0.40, text="RANGE", color="muted", size=20, phase=1),
    dict(kind="point", at=14, where="high", label="STRONG BREAKOUT", phase=2),
    dict(kind="hline", y=0.78, x0=13.6, label="ENTRY", color="entry", phase=3),
    dict(kind="hline", y=0.48, x0=13.6, label="STOP A", color="stop", phase=3),
    dict(kind="hline", y=1.38, x0=13.6, label="2:1 TARGET", color="target", dashed=True, phase=4),
    dict(kind="measure", x=25.5, y0=0.48, y1=0.78, label="RISK", phase=4),
    dict(kind="measure", x=25.5, y0=0.78, y1=1.38, label="REWARD", phase=4),
]
_FAIL_A_MARKS = _rs(touches=(6,)) + [
    dict(kind="point", at=14, where="high", label="STRONG BREAKOUT", circle=False, phase=2),
    dict(kind="hline", y=0.78, x0=13.6, label="ENTRY", color="entry", phase=2),
    dict(kind="hline", y=0.48, x0=13.6, label="STOP A", color="stop", phase=2),
    dict(kind="hline", y=1.38, x0=13.6, label="2:1 TARGET", color="target", dashed=True, phase=2),
    dict(kind="point", at=17, where="low", label="STOP HIT", color="stop", phase=4),
]

# ---- exact-candle charts (NQ example prices; BUY coordinates, dir="bear" draws the mirror SELL)
_EB, _ES = 24975.0, 70.0


def _path(cands):
    out = []
    for k, (o, h, l, c) in enumerate(cands):
        out += [[3 * k, round((l - _EB) / _ES, 6)], [3 * k + 1, round((h - _EB) / _ES, 6)],
                [3 * k + 2, round((c - _EB) / _ES, 6)]]
    return out


def _y(p):
    return round((p - _EB) / _ES, 5)


def _X(k):
    return 3 * k + 1


def _agg(segs):
    return [dict(sg, agg=3) for sg in segs]


def _rsx(until=99, touches=(5, 7, 9)):
    """The key level on the exact-candle charts: R = 25,014 (S = 25,006 on the dir="bear" mirror), touched by the
    wicks of the candles in touches (circles; () = the range-high / range-low way, no circles). The line starts at
    candle 5."""
    return [dict(kind="hline", y=_y(25014), x0=_X(5) - 1.2, label=["R", "S"], phase=1, until=until)] + \
        [dict(kind="point", at=_X(k), where="high", phase=1) for k in touches]


def _ezone(until=99, bo=11, x1=None, ph=1):
    """Owner, Dec 7 2026: the key level as a grey ZONE BOX (24,999 - 25,014) around the base candles from candle 6,
    with a dashed middle line (only a marker, it ends before the breakout candle bo). Box top = R 25,014; on
    dir="bear" charts the box bottom = S."""
    x0, x1 = _X(6) - 0.6, (_X(bo) + 0.6 if x1 is None else x1)
    return [dict(kind="zone", y0=_y(24999), y1=_y(25014), x0=x0, x1=x1, color="muted", phase=ph, until=until),
            dict(kind="hline", y=_y(25006.5), x0=x0, x1=min(_X(bo) - 1.2, x1), color="muted", dashed=True,
                 phase=ph, until=until),
            dict(kind="text", x=_X(7) + 1, y=_y(25017.75), text=["ZONE TOP = R", "ZONE BOTTOM = S"], color="muted",
                 size=19, phase=ph, until=until)]


# Key level (owner update Dec 7, 2026): candles 0-4 = a trend move up (candle 2 = a small red counter-candle), candles
# 5-10 = a sideways range under R 25,014, whose wicks touch R on candles 5, 7 and 9. Candle 11 = the breakout.
_PRE = [(24958, 24967, 24956, 24965), (24965, 24976, 24963, 24974), (24974, 24975.5, 24969, 24971),
        (24971, 24989, 24970, 24987), (24987, 25001, 24985, 24999), (24999, 25014, 24997, 25011),
        (25011, 25012, 25001, 25003), (25003, 25014, 25002, 25010), (25010, 25011, 25000, 25004),
        (25004, 25014, 25000, 25002), (25002, 25011, 25001, 25010)]


def _pre(n):
    """_PRE with 3, 2 or 1 touches of R (owner, Dec 7: 1 touch is enough). n=2: touches 5 and 9; n=1: touch 5."""
    c = list(_PRE)
    if n <= 2:
        c[7], c[8] = (25003, 25008, 25002, 25007), (25007, 25009, 25000, 25004)
    if n == 1:
        c[9] = (25004, 25007, 25000, 25002)
    return c


_BO = (25010, 25026, 25008, 25024)     # strong breakout (71% above R, 2-point upper wick)
_RT = (25024, 25025, 25013, 25018)     # retest: low 25,013 <= R, closes above R, high below the tip 25,026
_FILL = (25018, 25029, 25016, 25027)   # breaks the breakout tip 25,026 -> Stop B buy stop filled
# Stop B BUY that wins: entry 25,026, stop 25,012, risk 14, 2:1 target 25,054 (hit by candle 18, high 25,056; the
# run after the fill is 5 candles, one small red).
_SB_C = _pre(2) + [_BO, _RT, _FILL, (25027, 25034, 25025, 25032), (25032, 25041, 25030, 25039),
                   (25039, 25043, 25036, 25038), (25038, 25047, 25037, 25045), (25045, 25056, 25044, 25054)]
# Stop B that fails (drawn as a SELL with dir="bear"): filled at the tip, then candle 15 falls through the stop.
_FB_C = _PRE + [_BO, _RT, _FILL, (25027, 25028, 25016, 25020), (25020, 25022, 25009, 25012.5)]
# Late on a Stop B trade (drawn as a SELL): the tip breaks on candle 13, you arrive at the close of candle 14.
_LB_C = _pre(1) + [_BO, _RT, _FILL, (25027, 25036, 25025, 25034), (25034, 25038, 25030, 25036)]
# Weaker breakout whose wick tip never breaks (Example 3 candle): O 25,006 H 25,020 L 25,004 C 25,018 = 33%.
_TN_C = _PRE[:10] + [(25002, 25009, 25001, 25006), (25006, 25020, 25004, 25018), (25018, 25019, 25011, 25015),
                    (25015, 25016, 25008, 25011), (25011, 25013, 25004, 25007), (25007, 25010, 25001, 25004)]
_SB, _FB, _LB, _TN = _path(_SB_C), _path(_FB_C), _path(_LB_C), _path(_TN_C)

_SB_MARKS = _rsx(until=4, touches=(5, 9)) + [
    dict(kind="point", at=_X(11), where="high", label="BREAKOUT TIP", phase=2),
    dict(kind="point", at=3 * 12, where="low", phase=3, until=5),
    dict(kind="arrow", at=3 * 12, where="low", text="RETEST", dx=3.6, dy=-0.10, color="accent", phase=3, until=5),
    dict(kind="hline", y=_y(25026), x0=_X(11) - 0.8, label="BUY STOP AT TIP", color="entry", dashed=True,
         phase=4, until=5),
    dict(kind="hline", y=_y(25012), x0=_X(12) - 0.8, label="STOP B", color="stop", phase=4),
    dict(kind="hline", y=_y(25026), x0=_X(11) - 0.8, label="ENTRY", color="entry", phase=5),
    dict(kind="hline", y=_y(25054), x0=_X(11) - 0.8, label="2:1 TARGET", color="target", dashed=True, phase=5),
    dict(kind="point", at=_X(18), where="high", label="2:1 HIT", color="target", phase=6),
]
_FB_MARKS = _ezone(until=3, x1=_X(12) + 0.6) + [
    dict(kind="point", at=_X(11), where="high", label="BREAKOUT TIP", phase=2),
    dict(kind="point", at=3 * 12, where="low", phase=3, until=4),
    dict(kind="arrow", at=3 * 12, where="low", text="RETEST", dx=3.6, dy=-0.10, color="accent", phase=3, until=4),
    dict(kind="hline", y=_y(25026), x0=_X(11) - 0.8, label=["BUY STOP", "SELL STOP"], color="entry", dashed=True,
         phase=3, until=4),
    dict(kind="hline", y=_y(25012), x0=_X(12) - 0.8, label="STOP B", color="stop", phase=3),
    dict(kind="hline", y=_y(25026), x0=_X(11) - 0.8, label="ENTRY", color="entry", phase=4),
    dict(kind="hline", y=_y(25054), x0=_X(11) - 0.8, label="2:1 TARGET", color="target", dashed=True, phase=4),
    dict(kind="point", at=3 * 15, where="low", label="STOP HIT", color="stop", phase=5),
]
_LB_MARKS = _rsx(until=4, touches=(5,)) + [
    dict(kind="point", at=_X(11), where="high", label="BREAKOUT TIP", circle=False, phase=2),
    dict(kind="point", at=3 * 12, where="low", phase=3, until=4),
    dict(kind="arrow", at=3 * 12, where="low", text="RETEST", dx=3.6, dy=-0.10, color="accent", phase=3, until=4),
    dict(kind="hline", y=_y(25026), x0=_X(11) - 0.8, label="TIP BROKEN", color="entry", dashed=True, phase=4),
    dict(kind="arrow", at=3 * 14 + 2, where="close", text="YOU ARRIVE", dx=2.4, dy=-0.24, color="accent", phase=5),
    dict(kind="text", x=_X(15) + 0.5, y=_y(24990), text="NO TRADE", color="stop", size=30, phase=6),
]
_TN_MARKS = _ezone() + [
    dict(kind="point", at=_X(11), where="high", label="WEAKER BREAKOUT", phase=2),
    dict(kind="hline", y=_y(25020), x0=_X(11) - 0.8, label="BUY STOP AT TIP", color="entry", dashed=True, phase=3),
    dict(kind="text", x=_X(14) + 1.0, y=_y(24991), text="NO BREAK = NO TRADE", color="stop", size=28, phase=4),
    dict(kind="text", x=0.0, y=_y(25031), text="", phase=99),   # never drawn: adds headroom under the heading
]

# ---- B-57 charts
# Late on a Stop A BUY (strong breakout): breakout 14 closes 0.78; candles 15-16 run away; you arrive at candle 16.
_LATE_A = _LEAD + [[14, 0.78], [15, 0.88], [16, 0.97], [17, 0.90], [18, 1.02], [19, 0.98], [24, 1.42]]
_LATE_A_MARKS = _wzone() + [   # the range-high way, drawn as a zone box (box top = R)
    dict(kind="point", at=14, where="high", label="STRONG BREAKOUT", circle=False, phase=2),
    dict(kind="hline", y=0.78, x0=13.6, label="PLANNED ENTRY", color="entry", phase=2),
    dict(kind="hline", y=0.48, x0=13.6, label="STOP A", color="stop", phase=2),
    dict(kind="hline", y=1.38, x0=13.6, label="2:1 TARGET", color="target", dashed=True, phase=2),
    dict(kind="arrow", at=16, where="close", text="YOU ARRIVE", dx=4.2, dy=-0.05, color="accent", phase=3),
]
_NO_RETEST_MARKS = _rs() + [
    dict(kind="point", at=14, where="high", label="STRONG BREAKOUT", phase=2),
    dict(kind="arrow", at=15, where="low", text="NO RETEST", dx=4.5, dy=0.04, color="accent", phase=3),
    dict(kind="text", x=26.5, y=0.72, text="STOP B:\nNO TRADE", color="stop", size=26, phase=4),
]

# Mark it before, not after (B-57), exact candles: a move up, ONE high at 25,014 (candle 5, a valid 1-touch level),
# a pullback, then a big green candle 10 closes above that high. Valid only if the line was marked BEFORE candle 10.
_OT_C = _PRE[:5] + [(24999, 25014, 24997, 25010), (25010, 25011, 25000, 25002), (25002, 25004, 24993, 24995),
                    (24995, 25000, 24991, 24999), (24999, 25005, 24997, 25004), (25004, 25026, 25003, 25024),
                    (25024, 25031, 25022, 25029), (25029, 25030, 25023, 25025), (25025, 25036, 25024, 25034)]
_ONE_TOUCH = _path(_OT_C)
_ONE_TOUCH_MARKS = [
    dict(kind="hline", y=_y(25014), x0=_X(5) - 1.2, label="R (1 TOUCH)", phase=1),
    dict(kind="point", at=_X(5), where="high", phase=1),
    dict(kind="point", at=_X(10), where="high", label="BREAKOUT", circle=False, phase=2),
    dict(kind="text", x=_X(10), y=_y(24985), text="LINE DRAWN BEFORE? ELSE NO TRADE", color="stop", size=24,
         phase=3),
]

# ---- B-58 charts
_EMA_C, _VWAP_C = "#a78bfa", "#e879f9"


def _line(pts, color, label=None, ph=1):
    """A drawn indicator-style line (illustration only, not calculated from the candles)."""
    out = [dict(kind="seg", x0=a[0], y0=a[1], x1=b[0], y1=b[1], color=color, phase=ph)
           for a, b in zip(pts, pts[1:])]
    if label:
        out[-1]["label"] = label
    return out


# BUY above a rising EMA-style line (line stays under every candle low; checked over 400 seeds).
_EMA_BUY = [[0, 0.12], [2, 0.32], [3, 0.26], [4, 0.24]] + _lead_w(2)[4:] + [[14, 0.78], [15, 0.86], [16, 0.80], [18, 1.12], [20, 1.00], [22, 1.06], [24, 0.98]]
_EMA_BUY_LINE = [(0, 0.04), (6, 0.16), (11, 0.32), (16, 0.46), (24, 0.72)]
# A SELL breakout (support S 0.55 touched by the lows of candles 7 and 10 after a move up; red breakout 14 closes
# 0.44) while price is still above a rising line. Stop A (0.62) is hit on candle 17.
_EMA_SELL = [[0, 0.20], [2, 0.38], [3, 0.32], [4, 0.30], [6, 0.66], [7, 0.55], [9, 0.68], [10, 0.55], [12, 0.64],
             [13, 0.60], [14, 0.44], [15, 0.40], [16, 0.58], [17, 0.72], [19, 0.86], [21, 0.80], [23, 0.94]]
_EMA_SELL_LINE = [(0, 0.08), (8, 0.28), (14, 0.36), (24, 0.62)]
# SELL below a VWAP-style line: _BUY_A drawn with dir="bear" (bull-coordinate line under every low).
_VW_LINE = [(0, -0.04), (4, 0.10), (10, 0.36), (16, 0.44), (24, 0.62)]
# Multi-timeframe: 32 fifteen-minute candles = 8 one-hour bars. With 30 candles the last hour is still
# forming and looks green; once candles 30-31 close, that hour closes red (checked over 400 seeds).
_MTF = [[0, 0.20], [2, 0.26], [3, 0.24], [5, 0.32], [7, 0.30], [9, 0.40], [11, 0.37], [13, 0.45], [15, 0.42],
        [17, 0.50], [19, 0.47], [21, 0.55], [23, 0.52], [25, 0.58], [27, 0.60], [28, 0.66], [29, 0.70], [30, 0.58],
        [31, 0.50]]

_EMA_BUY_MARKS = _rs(touches=(6, 11)) + _line(_EMA_BUY_LINE, _EMA_C, "EMA", 1) + [
    dict(kind="text", x=4.0, y=0.03, text="EMA-STYLE LINE (DRAWN)", color=_EMA_C, size=18, phase=1),
    dict(kind="point", at=14, where="high", label="BREAKOUT", phase=2),
    dict(kind="text", x=8.0, y=0.80, text="FILTER: BUY OK", color="target", size=28, phase=3),
]
_EMA_SELL_MARKS = [dict(kind="hline", y=0.55, x0=6.6, label="S", phase=1),
                   dict(kind="point", at=7, where="low", phase=1), dict(kind="point", at=10, where="low", phase=1)] + \
    _line(_EMA_SELL_LINE, _EMA_C, None, 1) + [
    dict(kind="text", x=7.0, y=0.10, text="EMA-STYLE LINE (DRAWN)", color=_EMA_C, size=18, phase=1),
    dict(kind="point", at=14, where="low", label="SELL BREAKOUT", phase=2),
    dict(kind="text", x=20.5, y=0.28, text="FILTER: SKIP", color="stop", size=28, phase=2),
    dict(kind="hline", y=0.62, x0=13.6, x1=19.5, label="STOP A", color="stop", dashed=True, phase=3),
]
_VW_MARKS = _wzone() + _line(_VW_LINE, _VWAP_C, "VWAP", 1) + [
    dict(kind="point", at=14, where="high", label="STRONG SELL", phase=2),
    dict(kind="hline", y=0.78, x0=13.6, label="ENTRY", color="entry", phase=3),
    dict(kind="hline", y=0.48, x0=13.6, label="STOP A", color="stop", phase=3),
    dict(kind="hline", y=1.38, x0=13.6, label="2:1 TARGET", color="target", dashed=True, phase=3),
]
_MTF_MARKS = [
    dict(kind="zone", y0=0.40, y1=0.68, x0=23.5, x1=27.5, label="CLOSED", color="target", phase=2),
    dict(kind="zone", y0=0.45, y1=0.80, x0=27.5, x1=31.5, label="FORMING", color="accent", phase=2, until=3),
    dict(kind="zone", y0=0.45, y1=0.80, x0=27.5, x1=31.5, label="NOW CLOSED RED", color="stop", phase=3),
]

LESSONS = {
    # ------------------------------------------------------------------ B-56  (topics 429, 430, 431)
    "b56_one_to_one_target_failed": dict(
        code="B-56", track="B", topics=[429, 430, 431], playlist=TC,
        title="The 2:1 Target and Failed Setups",
        titles=["The 2:1 Target and Failed Setups | ShinobiMaster Breakout Method (Lesson 5)",
                "2:1 Reward-to-Risk on NQ, MNQ and Gold: Worked BUY and SELL Examples",
                "Two-Candle Range Breakout: 2:1 Targets, Break-Even Win Rate and Losing Trades"],
        thumb=("THE 2:1", "TARGET", "+ FAILED SETUPS"),
        thumb_tag="TWO-CANDLE 5",
        thumb_setup="breakout_retest",
        panel_tag="TWO-CANDLE\nlesson 5",
        level="ShinobiMaster Breakout Method - lesson 5",
        seo_setup="breakout_retest",
        extra_tags=["2:1 reward to risk", "two to one target trading", "two candle range breakout",
                    "nq futures breakout strategy", "mnq day trading", "gold futures breakout",
                    "break even win rate", "failed breakout trade", "shinobimaster breakout method"],
        hashtags=["#daytrading", "#futurestrading", "#riskmanagement", "#priceaction"],
        summary=("Lesson 5 of the ShinobiMaster Breakout Method. You learn how the 2:1 target (reward = 2 x risk) is worked out for "
                 "the Stop A and Stop B trade under the updated rules, always measured from the actual entry: the "
                 "close for a strong breakout, the wick tip for a weak-body breakout or a Stop B trade, the body top or "
                 "bottom after a long wick. Example numbers "
                 "on NQ, MNQ, GC and MGC, for BUYs and SELLs. "
                 "We show why a 2:1 target needs a win rate above 33.3% once costs are included, and walk through "
                 "a failed BUY and a failed SELL honestly. The method has not been independently backtested; "
                 "test it on past charts or a demo account first. Education only, not financial advice."),
        objectives=["What a 2:1 reward-to-risk target means",
                    "2:1 from the actual entry: close, tip or body top",
                    "A worked BUY and a mirrored SELL on NQ and MNQ",
                    "A gold example on GC and MGC",
                    "Why break-even is 33.3% before costs and higher after",
                    "A failed BUY and a failed SELL, and why losses are normal"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="One trade, one plan",
                 path=_BUY_A, noise=0.02, marks=_BUY_A_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Every trade in the ShinobiMaster Breakout Method has its exit decided before you "
                              "click. Here's an illustrative example, made-up prices, with the key level drawn in: resistance, touched three times."),
                     dict(upto=15, phase=2,
                          say="A green candle breaks out above R, with most of its body outside the range and only "
                              "a small upper wick. That's a strong breakout."),
                     dict(upto=15, phase=3,
                          say="So this Stop A trade enters at its close, and the stop sits a few ticks under its low. "
                              "Now one question is left. Where do you take profit?"),
                     dict(upto=25, phase=4,
                          say="The answer is the two to one target. The reward is twice the size of the risk. In "
                              "this lesson you'll learn the maths, the real break-even win rate, and what failed "
                              "setups look like."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="This is lesson five of the ShinobiMaster Breakout Method. Here's the plan.", show=None),
                dict(say="First, what two to one reward-to-risk means, in plain words.",
                     show="What a 2:1 target means"),
                dict(say="Then the maths for both trade types, Stop A and Stop B, always measured from your actual "
                         "entry, with a worked BUY example.", show="2:1 from the actual entry, Stop A and Stop B"),
                dict(say="The same example mirrored for a SELL, weaker breakouts, and gold.",
                     show="A SELL, weaker breakouts, and gold"),
                dict(say="Then the honest part: why two to one needs a win rate above a third once costs "
                         "are counted.", show="Break-even: 33.3% before costs, more after"),
                dict(say="And finally a failed BUY and a failed SELL, because losing trades are part of every "
                         "method.", show="A failed BUY and a failed SELL"),
            ]),
            dict(id="oneone", chapter="What 2:1 means", kind="risk", fixed=True,
                 rows=["Entry: $100.00", "Stop: $99.00",
                       "Risk: $1.00 = 1R", "2:1 target: $100 + $2 = $102.00",
                       "BUY: target = entry + 2 x (entry - stop)", "SELL: target = entry - 2 x (stop - entry)"],
                 segs=[
                     dict(stage=0, rows=0,
                          say="In the earlier lessons you learned the four-chart trend check, the key level, the 25 percent body rule, "
                              "strong and weaker breakouts, the retest, and where Stop A and Stop B go. Now, the "
                              "target."),
                     dict(stage=2, rows=3,
                          say="Simple example numbers first. You buy at one hundred dollars, with a stop at ninety "
                              "nine. The distance from entry to stop is your risk, one dollar. We call it one R."),
                     dict(stage=4, rows=4,
                          say="A two to one target sits twice that distance on the other side: one hundred and two. "
                              "Win, and you make two R. Lose, and you lose one R."),
                     dict(stage=4, rows=6,
                          say="For a BUY, the target is the entry plus twice the risk. For a SELL, the stop is above, "
                              "so the target is the entry minus twice the risk. Always measure from your actual entry price. "
                              "These prices are before fees."),
                 ]),
            dict(id="buyex", chapter="Worked BUY example", kind="anatomy", fixed=True,
                 heading="Worked BUY on NQ / MNQ",
                 candles=[dict(o=0.25, h=0.60, l=0.20, c=0.50, name="TOUCH 1"),
                          dict(o=0.50, h=0.60, l=0.25, c=0.30, name="TOUCH 2"),
                          dict(o=0.50, h=0.90, l=0.45, c=0.85, name="BREAKOUT"),
                          dict(o=0.85, h=0.875, l=0.575, c=0.70, name="RETEST"),
                          dict(o=0.70, h=0.975, l=0.65, c=0.925, name="")],
                 segs=[
                     dict(upto=2, tags=["0:high", "1:high"],
                          say="Now the worked example from the owner's rules, on NQ or MNQ, with example numbers. "
                              "R is 25,014, a resistance the wicks touched at least once. Here are two of those "
                              "touches."),
                     dict(upto=3, tags=["2:body", "2:close"],
                          say="A later green candle opens at 25,010 and closes at 25,024. Its body is 14 points, "
                              "and 10 of those are above R. That's about 71 percent, well over the 25 percent "
                              "minimum."),
                     dict(upto=3, tags=["2:upper wick"],
                          say="Its high is 25,026, so the upper wick is only 2 points, less than half of the "
                              "14-point body. Half or more outside, plus a small wick: a strong breakout."),
                     dict(upto=3, tags=["2:close", "2:low"],
                          say="Stop A trade on a strong breakout: entry at the close, 25,024. The breakout low is "
                              "25,008, and 4 ticks below is 25,007. The risk is 17 points, or 68 ticks, so the two "
                              "to one target is 25,024 plus 34, which is 25,058."),
                     dict(upto=4, tags=["3:low", "3:high"],
                          say="Stop B trade. The next candle dips to 25,013, at or below R, so it's a retest. It "
                              "closes at 25,018, back above R, and its high, 25,025, stays under the breakout tip."),
                     dict(upto=4, tags=["2:high", "3:low"],
                          say="Now you place a buy stop at the breakout candle's wick tip, 25,026. Stop B goes 4 "
                              "ticks under the retest low, at 25,012."),
                     dict(upto=5, tags=["4:high"],
                          say="The next candle trades up to 25,029 and breaks the tip, so the order fills at "
                              "25,026. The risk is 14 points, or 56 ticks, and the target is 25,026 plus 28, which "
                              "is 25,054."),
                 ]),
            dict(id="buytable", chapter="BUY: Stop A vs Stop B", kind="compare", fixed=True,
                 heading="Worked BUY - example numbers",
                 cols=["", "Stop A trade (strong)", "Stop B trade"],
                 rows=[["Entry", "25,024 (breakout close)", "25,026 (breakout wick tip)"],
                       ["Stop", "25,007 (4 ticks under 25,008)", "25,012 (4 ticks under 25,013)"],
                       ["Risk", "17 points = 68 ticks", "14 points = 56 ticks"],
                       ["2:1 target", "25,024 + 34 = 25,058", "25,026 + 28 = 25,054"],
                       ["Risk, 1 MNQ", "17 x $2 = $34", "14 x $2 = $28"],
                       ["Risk, 1 NQ", "17 x $20 = $340", "14 x $20 = $280"]],
                 segs=[
                     dict(rows=0, say="Here are the same numbers side by side. Remember, you pick one trade type "
                                      "before the trade, and you never switch."),
                     dict(rows=3, say="Stop A enters at the strong breakout's close, with a stop under the breakout "
                                      "candle: 17 points of risk. Stop B waits for the retest, then buys the break of "
                                      "the breakout tip, with a stop under the retest candle: 14 points."),
                     dict(rows=4, say="Each target is two risks away from its own actual entry. 25,058 for Stop A, "
                                      "and 25,054 for Stop B."),
                     dict(rows=6, say="MNQ is two dollars per point, and NQ is twenty. So one MNQ risks 34 or 28 "
                                      "dollars, and one NQ risks 340 or 280. Check the CME contract page for current "
                                      "specs."),
                 ]),
            dict(id="buychart", chapter="Stop B on a chart", kind="pattern", heading="A BUY, Stop B trade",
                 path=_SB, noise=0.02, marks=_SB_MARKS, fixed=True,
                 segs=_agg([
                     dict(upto=33, phase=1,
                          say="Here's the same Stop B trade on an illustrative chart, using the example numbers. "
                              "First a move up, then a range whose wicks touch the frozen R line twice."),
                     dict(upto=36, phase=2,
                          say="A green breakout candle closes above R, with most of its body outside. Mark its wick "
                              "tip, the high. That price matters for Stop B."),
                     dict(upto=39, phase=3,
                          say="The very next candle comes back and its wick reaches R. That's the retest. Its "
                              "colour doesn't matter, and here it closes back above R, the safer version."),
                     dict(upto=39, phase=4,
                          say="After the retest closes, a buy stop goes at the breakout tip, and Stop B goes a few "
                              "ticks under the retest wick. You are not in yet. No break, no trade."),
                     dict(upto=42, phase=5,
                          say="The next candle breaks the tip, and the order fills. The target is two risks above "
                              "that fill."),
                     dict(upto=57, phase=6,
                          say="A few candles later, price reaches the target, and the trade is over."),
                 ])),
            dict(id="sellex", chapter="Worked SELL example", kind="anatomy", fixed=True,
                 heading="Worked SELL - the mirror",
                 candles=[dict(o=0.80, h=0.85, l=0.45, c=0.55, name="TOUCH 1"),
                          dict(o=0.55, h=0.80, l=0.45, c=0.75, name="TOUCH 2"),
                          dict(o=0.55, h=0.60, l=0.15, c=0.20, name="BREAKOUT"),
                          dict(o=0.20, h=0.475, l=0.175, c=0.35, name="RETEST"),
                          dict(o=0.35, h=0.40, l=0.075, c=0.125, name="")],
                 segs=[
                     dict(upto=2, tags=["0:low", "1:low"],
                          say="Now the SELL, an exact mirror, with example numbers. For a sell, the level is support: "
                              "S is 24,998, a price the lower wicks touched at least once."),
                     dict(upto=3, tags=["2:body", "2:close"],
                          say="A red candle opens at 25,002 and closes at 24,988. Its body is 14 points, and 10 of "
                              "them are below S. About 71 percent."),
                     dict(upto=3, tags=["2:lower wick"],
                          say="Its low is 24,986, so the lower wick is only 2 points, less than half the body. For "
                              "a SELL, that's the breakout-side wick. So this is a strong SELL breakout."),
                     dict(upto=3, tags=["2:close", "2:high"],
                          say="Stop A trade. Sell at the close, 24,988. The breakout high is 25,004, and 4 ticks "
                              "above that is 25,005. The risk is 17 points, and the target is below: 24,988 minus "
                              "34 is 24,954."),
                     dict(upto=4, tags=["3:high", "3:close"],
                          say="Stop B trade. The next candle's high is 24,999, at or above S, so it's a retest. "
                              "It's green, and that's fine. It closes at 24,994, back below S, and its low stays "
                              "above the breakout tip."),
                     dict(upto=5, tags=["2:low", "4:low"],
                          say="A sell stop waits at the breakout tip, 24,986, and the next candle fills it. Stop B "
                              "goes 4 ticks above the retest high, at 25,000."),
                     dict(upto=5, tags=["4:low"],
                          say="The risk is 14 points, and the target is 24,986 minus 28, which is 24,958. Direction "
                              "changes. The maths doesn't."),
                 ]),
            dict(id="weaker", chapter="Weaker breakouts", kind="compare", fixed=True,
                 heading="Weaker breakouts - example numbers",
                 cols=["", "Weak body (33%)", "Long wick (8 pts)"],
                 rows=[["Breakout candle", "O 25,006  H 25,020  C 25,018", "O 25,010  H 25,030  C 25,022"],
                       ["Stop A entry", "25,020, buy stop at the tip", "25,022, the body top"],
                       ["Stop A", "25,003 (4 ticks under 25,004)", "25,007 (4 ticks under 25,008)"],
                       ["Risk", "17 points = 68 ticks", "15 points = 60 ticks"],
                       ["2:1 target", "25,020 + 34 = 25,054", "25,022 + 30 = 25,052"],
                       ["Risk, 1 MNQ / 1 NQ", "$34 / $340", "$30 / $300"]],
                 segs=[
                     dict(rows=0, say="Now weaker breakouts. Same range, R at 25,014. A breakout is weaker when only "
                                      "25 to under 50 percent of the body is outside, or when the breakout-side wick "
                                      "is half the body or longer."),
                     dict(rows=1, say="Left: a green candle from 25,006 to 25,018. Only 4 of its 12 points are above "
                                      "R, 33 percent. Right: 67 percent is above R, but the upper wick is 8 points, "
                                      "more than half the body."),
                     dict(rows=2, say="Left, Stop A places a buy stop at the wick tip. Right, the long wick moves the entry "
                                      "to the body top: a buy stop after a dip, or a buy limit. No fill, no trade."),
                     dict(rows=5, say="The stop is still under the breakout low, and the target is measured from your "
                                      "actual entry: 25,054 and 25,052."),
                     dict(rows=6, say="One more thing. Stop orders can fill a little worse in fast markets. That's "
                                      "called slippage. If the left order fills at 25,020 and a half, the risk is 17 "
                                      "and a half points, and the target becomes 25,055.5."),
                 ]),
            dict(id="gold", chapter="A gold example", kind="cards", fixed=True, heading="Gold: GC and MGC",
                 page=6, segs=[
                     dict(say="Now gold futures, with example numbers, not real prices. Gold moves in ticks of ten "
                              "cents.", show=None),
                     dict(say="The key level, a resistance touched at least once, is R at 3,002.8.",
                          show="Key level: R = 3,002.8"),
                     dict(say="A green candle opens at 3,002.0, closes at 3,004.8, and its high is 3,005.2. Its "
                              "body is 2.8, and 2.0 of it is above R, about 71 percent. The upper wick, 0.4, is "
                              "small. A strong breakout.", show="Strong breakout: 71% above R, 0.4 wick"),
                     dict(say="Stop A trade on a strong breakout, so the entry is the close, 3,004.8. The breakout "
                              "low is 3,001.6, and 4 ticks below is 3,001.2.", show="Entry 3,004.8   Stop A 3,001.2"),
                     dict(say="The risk is 3.6 dollars per ounce, which is 36 ticks. The two to one target is "
                              "3,004.8 plus 7.2, which is 3,012.0.", show="Risk 3.6 = 36 ticks   Target 3,012.0"),
                     dict(say="GC is 100 ounces, so each tick is 10 dollars: 36 ticks is 360 dollars. MGC is 10 "
                              "ounces, one dollar per tick: 36 dollars. Check CME for current specs.",
                          show="GC: 36 x $10 = $360   MGC: 36 x $1 = $36"),
                 ]),
            dict(id="breakeven", chapter="Break-even win rate", kind="compare", fixed=True,
                 heading="Break-even with a 2:1 target",
                 cols=["1 MNQ", "Win / loss", "Break-even win rate"],
                 rows=[["Stop A, no costs", "+$68 / -$34", "34 / 102 = 33.3%"],
                       ["Stop A, $2 costs", "+$66 / -$36", "36 / 102 = about 35%"],
                       ["Stop B, no costs", "+$56 / -$28", "28 / 84 = 33.3%"],
                       ["Stop B, $2 costs", "+$54 / -$30", "30 / 84 = about 36%"]],
                 segs=[
                     dict(rows=0, say="Now the honest maths. With no costs, a win is twice a loss, so you must win a "
                                      "third of your trades to break even."),
                     dict(rows=1, say="The Stop A trade on one MNQ: win 68 dollars, or lose 34. Break even at 33.3 "
                                      "percent."),
                     dict(rows=2, say="Now add a made-up round number of 2 dollars per round trip for commission and "
                                      "fees. Real costs depend on your broker. A win nets 66, a loss costs 36. Divide "
                                      "the loss by the win plus the loss: about 35 percent."),
                     dict(rows=4, say="The Stop B trade, with 14 points of risk: win 54, lose 30. That's about 36 "
                                      "percent. The same cost hurts more when the risk is smaller."),
                     dict(rows=4, say="Any slippage pushes it higher still. So this method only makes money if it "
                                      "wins clearly more than a third of the time, after costs. Nobody has proven that it "
                                      "does."),
                 ]),
            dict(id="failbuy", chapter="A failed BUY", kind="pattern", heading="A failed BUY (Stop A trade)",
                 path=_FAIL_A, noise=0.02, marks=_FAIL_A_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Now the part every honest lesson needs: setups that fail. Here's an illustrative "
                              "BUY with made-up prices, and the frozen R, touched once."),
                     dict(upto=15, phase=2,
                          say="A strong breakout closes above R. This trader picked a Stop A trade, so on a strong "
                              "breakout the entry is the close. The stop is under the breakout low, and the target "
                              "two risks above."),
                     dict(upto=16, phase=3,
                          say="The next candle goes higher and doesn't retest. With a Stop A trade, you simply stay "
                              "in."),
                     dict(upto=18, phase=4,
                          say="Then sellers take over. Price falls back through R and into the range, and hits "
                              "the stop. The trade loses one R, about 17 points in our NQ example."),
                     dict(upto=25, phase=4,
                          say="Price kept falling afterwards. The stop did its job: it kept the loss small and "
                              "planned."),
                 ]),
            dict(id="failsell", chapter="A failed SELL", kind="pattern", heading="A failed SELL (Stop B trade)",
                 path=_FB, noise=0.02, dir="bear", marks=_FB_MARKS, fixed=True,
                 segs=_agg([
                     dict(upto=33, phase=1,
                          say="And a failed SELL, again an illustrative chart. After a drop, price goes sideways. "
                              "Here S is the bottom of a grey zone box around that range."),
                     dict(upto=36, phase=2,
                          say="A red candle closes below S with most of its body outside the range. A valid SELL "
                              "breakout. Its wick tip is the low."),
                     dict(upto=39, phase=3,
                          say="This trader picked a Stop B trade. The next candle's wick reaches back up to S and "
                              "it closes below. So a sell stop goes at the breakout low, with Stop B just above the "
                              "retest wick."),
                     dict(upto=42, phase=4,
                          say="The next candle breaks the breakout low, and the sell stop fills. The target is two "
                              "risks below that fill."),
                     dict(upto=48, phase=5,
                          say="But price turns and rallies through the stop. The trade loses one R, like 14 points "
                              "in our example, plus costs. Every rule was followed, and it still lost. That's a "
                              "normal loss, not a mistake."),
                 ])),
            dict(id="normal", chapter="Losses are normal", kind="cards", fixed=True,
                 heading="Losses are part of the plan", segs=[
                     dict(say="Let's be very clear about losing trades.", show=None),
                     dict(say="A failed setup is not proof that you did something wrong. If you followed the rules "
                              "and kept the planned stop, a loss is a normal result.",
                          show="Rules followed + planned loss = a normal trade"),
                     dict(say="Losses also come in groups. In a simple simulation with a 55 percent win rate, nearly "
                              "two out of three runs of 100 trades had five or more losses in a row.",
                          show="Example: 55% win rate, 5 losses in a row is common"),
                     dict(say="So keep the risk per trade small. A losing streak should hurt, not end your account.",
                          show="Small risk per trade survives streaks"),
                     dict(say="This method has not been independently backtested. Nobody knows its real win rate "
                              "yet, including on your market and your hours.",
                          show="Not independently backtested. Win rate unknown."),
                     dict(say="So test it on past charts or a demo account first, and count your results honestly. "
                              "This is education only, not financial advice.",
                          show="Test on past charts or demo first"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common 2:1 mistakes", page=6,
                 segs=[
                     dict(say="Here are the mistakes that break the two to one plan.", show=None),
                     dict(say="Measuring from the wrong price. Measure from your actual entry: the close, the wick tip, "
                              "or the body top after a long wick, and your real fill if there was slippage.",
                          show="1. Not measuring from the actual entry"),
                     dict(say="Moving the stop when price gets close to it. The ShinobiMaster rule is simple: never "
                              "move the stop mid-trade.", show="2. Moving the stop mid-trade"),
                     dict(say="Switching trade types. You chose Stop A or Stop B before the trade. You don't switch "
                              "to the other one halfway through.", show="3. Switching between Stop A and Stop B"),
                     dict(say="Stretching the target because the trade feels strong. Some traders use bigger "
                              "targets. That's not the ShinobiMaster rule, which is two to one.",
                          show="4. Stretching the target past 2:1"),
                     dict(say="And forgetting costs. A two to one method winning exactly a third of the time loses "
                              "money once fees are paid.", show="5. Forgetting fees and slippage"),
                 ]),
            dict(id="practice", chapter="Practice routine", kind="flow", heading="Practise the 2:1 maths",
                 nodes=[("Find level", "Touch or range edge"), ("Breakout", "25%+ body? Strong?"),
                        ("Pick A or B", "Before the trade"), ("Write prices", "Entry, stop, target"),
                        ("Log result", "Win or loss, in R")],
                 segs=[
                     dict(upto=0, say="A practice routine for past charts. Find a key level on a fifteen-minute "
                                      "chart, a price touched at least once or the range high or low, and mark R or S."),
                     dict(upto=1, say="Find the breakout candle. Check that at least a quarter of its body is "
                                      "outside, and whether it's strong or weaker. That decides the entry price."),
                     dict(upto=2, say="Decide Stop A or Stop B before you look further right. Cover the future "
                                      "candles if you need to."),
                     dict(upto=3, say="Write down the entry, the stop and the two to one target, in points, ticks "
                                      "and dollars. For a wick-tip entry, also write whether the tip ever broke."),
                     dict(upto=4, say="Then reveal the next candles and record the result in R, after example costs. "
                                      "Fifty setups give you a first idea of the win rate. Not proof."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="SELL, Stop B trade: filled at the tip 24,986, stop 25,000. Where is the 2:1 target?",
                          options=["24,958", "25,014", "24,972"], answer=0, tag="2:1 SELL"),
                     dict(text="With a 2:1 target, what win rate do you need to break even after costs?",
                          options=["Exactly 33.3%", "More than 33.3%", "About 50%"], answer=1, tag="BREAK-EVEN"),
                     dict(text="Your BUY hit its stop, exactly as planned. What should you do?",
                          options=["Move the stop lower next time it gets close", "Take the planned loss and log it",
                                   "Switch to a Stop B trade"], answer=1,
                          pattern=dict(path=_FAIL_A, noise=0.02, marks=_FAIL_A_MARKS, upto=18, phase=4,
                                       reveal_upto=25, reveal_phase=4)),
                 ],
                 segs=(
                     _q(0, "Time for the quiz. Question one. A SELL, Stop B trade. The sell stop at the breakout tip "
                           "filled at 24,986, and the stop is 25,000. Where is the two to one target? A, 24,958. B, "
                           "25,014. Or C, 24,972.",
                        "The answer is A, 24,958.",
                        "The risk is 25,000 minus 24,986, which is 14 points. For a SELL, the target is two risks "
                        "below the actual entry: 24,986 minus 28 is 24,958.")
                     + _q(1, "Question two. With a two to one target, what win rate do you need to break even after "
                             "costs? A, exactly 33.3 percent. B, more than 33.3 percent. Or C, about fifty percent.",
                          "The answer is B, more than 33.3 percent.",
                          "33.3 percent only breaks even before costs. Fees and slippage make every win a little "
                          "smaller and every loss a little bigger, so you need more than a third.")
                     + _q(2, "Question three. Your BUY hit its stop, exactly as planned. What should you do? A, move "
                             "the stop lower next time it gets close. B, take the planned loss and log it. Or C, "
                             "switch to a Stop B trade.",
                          "The answer is B.",
                          "A planned loss is a normal result. Moving the stop and switching trade types both break "
                          "the ShinobiMaster rules. Log it, and look at your results over many trades.")
                 )),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", fixed=True, segs=[
                dict(say="Let's sum up.", show=None),
                dict(say="Two to one means the reward is twice the risk.",
                     show="2:1: reward = 2 x risk"),
                dict(say="For a BUY, the target is the entry plus twice the risk. For a SELL, the entry minus twice it.",
                     show="BUY: entry + 2 x risk.  SELL: entry - 2 x risk."),
                dict(say="Always measure from the actual entry: the close, the wick tip, or the body top after a "
                         "long wick.", show="Measure from the actual entry: close, tip or body"),
                dict(say="Break-even is 33.3 percent before costs, and higher after costs, especially with small "
                         "stops.", show="Break-even: 33.3% before costs, more after"),
                dict(say="And failed setups are normal. Keep the planned stop, take the loss, and test the method on "
                         "past charts before risking money.", show="Losses are normal. Never move the stop."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, Missed Entries and No-Trade Examples, you'll learn what to do when "
                         "you're late, and when to skip a setup completely.",
                     show="Next: Missed Entries and No-Trade Examples"),
                dict(say="All the lessons in this series are in the ShinobiMaster Breakout Method playlist.",
                     show="Playlist: ShinobiMaster Breakout Method"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ B-57  (topics 432, 433)
    "b57_missed_entries_no_trade": dict(
        code="B-57", track="B", topics=[432, 433], playlist=TC,
        title="Missed Entries and No-Trade Examples",
        titles=["Missed Entries and No-Trade Examples | ShinobiMaster Breakout Method (Lesson 6)",
                "Don't Chase the Breakout: Missed Entries and When to Skip a Trade",
                "Two-Candle Range Breakout: 7 No-Trade Examples Every Beginner Should Know"],
        thumb=("MISSED IT?", "DON'T", "CHASE"),
        thumb_tag="TWO-CANDLE 6",
        thumb_setup="fakeout",
        panel_tag="TWO-CANDLE\nlesson 6",
        level="ShinobiMaster Breakout Method - lesson 6",
        seo_setup="breakout_retest",
        extra_tags=["missed entry trading", "dont chase breakouts", "no trade setup", "when not to trade",
                    "two candle range breakout", "nq futures day trading", "mnq breakout strategy",
                    "trading discipline", "shinobimaster breakout method"],
        hashtags=["#daytrading", "#futurestrading", "#tradingdiscipline", "#priceaction"],
        summary=("Lesson 6 of the ShinobiMaster Breakout Method, updated for the new rules. You learn what 'late' "
                 "means for a close entry (strong breakout) and for a wick-tip stop order (weak-body breakout and Stop "
                 "B), and the body-top entry after a long wick, with example numbers that show why chasing breaks the 2:1 plan. Then the no-trade examples: "
                 "no clear level, a level drawn after the breakout, a wick-only break, a body under 25% outside, no retest on a Stop B "
                 "trade, a wick tip that never breaks, and news release minutes. Education only, not financial advice."),
        objectives=["What a missed entry is, and why chasing breaks the plan",
                    "Chasing in numbers: what happens to risk and reward",
                    "Late with a wick-tip stop order: what really counts",
                    "No level, late lines, wick-only, under-25% examples",
                    "No retest, a tip that never breaks, and news minutes",
                    "A no-trade checklist to use before every trade"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="You were five minutes late",
                 path=_LATE_A, noise=0.02, marks=_LATE_A_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="You step away for a coffee. While you're gone, your setup appears. Here's an "
                              "illustrative chart, made-up prices: a sideways range in a grey zone box, R at its top."),
                     dict(upto=15, phase=2,
                          say="A strong green candle breaks out above R, with most of its body outside and a small "
                              "wick. So the Stop A plan was to buy at its close, with the stop under its low and a "
                              "two to one target above."),
                     dict(upto=17, phase=3,
                          say="But you get back two candles later. Price is already far above the planned entry. "
                              "It feels like the trade is leaving without you."),
                     dict(upto=17, phase=4,
                          say="This lesson is about that moment, and about all the setups you should skip. "
                              "Knowing when not to trade is part of the ShinobiMaster method too."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="This is lesson six of the ShinobiMaster Breakout Method. Here's the plan.", show=None),
                dict(say="First, missed entries, and the simple rule for them: don't chase.",
                     show="Missed entries: the don't-chase rule"),
                dict(say="We'll put numbers on chasing, so you can see exactly what it does to your risk.",
                     show="Chasing in numbers"),
                dict(say="Then what late means with a wick-tip stop order, for weak-body breakouts and Stop B trades.",
                     show="Late with a wick-tip stop order"),
                dict(say="After that, eight no-trade examples, including a body under 25 percent and a wick tip "
                         "that never breaks.", show="Eight no-trade examples"),
                dict(say="And to finish, a checklist you can run before every trade, and a short quiz.",
                     show="A no-trade checklist and a quiz"),
            ]),
            dict(id="missed", chapter="What a missed entry is", kind="cards", heading="What is a missed entry?",
                 segs=[
                     dict(say="Let's define it first. Under the updated rules, there are three kinds of entry.",
                          show=None),
                     dict(say="On a strong breakout, the Stop A entry is the breakout candle's close. One price, at "
                              "one moment.", show="Strong breakout, Stop A: at the close"),
                     dict(say="On a weak-body breakout, and on every Stop B trade, the entry is a stop order at the "
                              "breakout candle's wick tip. You're in only when price breaks it.",
                          show="Weak body or Stop B: stop order at the tip"),
                     dict(say="After a long wick, Stop A enters at the body top: a stop order after a dip, or a "
                              "limit. If price never comes back, no trade.", show="Long wick, Stop A: at the body top"),
                     dict(say="So a missed entry means two things. The planned close came and went, or price broke "
                              "the tip before your order was working.", show="Missed: the close passed, or the tip broke"),
                     dict(say="Good news about the stop order: once it's placed in time, you don't need to click at "
                              "the right second. The order waits for you.", show="A stop order waits for you"),
                     dict(say="Either way, the ShinobiMaster rule is short: don't chase. If price is already far "
                              "from the planned entry, you skip the trade.", show="The rule: don't chase. Skip it."),
                 ]),
            dict(id="chase", chapter="Chasing in numbers", kind="compare", fixed=True,
                 heading="Chasing a BUY - example numbers",
                 cols=["", "Planned (Stop A)", "Chased, late"],
                 rows=[["Entry", "25,024 (breakout close)", "25,036 (two candles later)"],
                       ["Stop A", "25,007", "25,007 (same stop)"],
                       ["Risk", "17 points", "29 points"],
                       ["Room to target", "34 points (to 25,058)", "22 points (to 25,058)"],
                       ["1 MNQ: risk / room", "$34 / $68", "$58 / $44"]],
                 segs=[
                     dict(rows=0, say="Let's use the worked strong BUY from the earlier lessons, with example "
                                      "numbers on NQ or MNQ. Strong breakout, so Stop A enters at the close."),
                     dict(rows=1, say="The plan was to buy at the breakout close, 25,024. You arrive late, and "
                                      "price is now 25,036."),
                     dict(rows=3, say="The stop still belongs under the breakout candle, at 25,007. From your late "
                                      "price, that's 29 points of risk instead of 17."),
                     dict(rows=4, say="And the two to one target is still 25,058. Only 22 points away. You'd be "
                                      "risking 29 points to make 22."),
                     dict(rows=5, say="On one MNQ, that's 58 dollars of risk for 44 dollars of room. The trade you "
                                      "planned was two to one. The trade you chased is not."),
                     dict(rows=5, say="You might think: just move the stop or the target to fit the new price. But "
                                      "that's a new trade the rules don't allow. Stops come from candles, not from "
                                      "where you happen to be."),
                 ]),
            dict(id="lateb", chapter="Late on a Stop B trade", kind="pattern", fixed=True,
                 heading="Late on a Stop B SELL", path=_LB, noise=0.02, dir="bear", marks=_LB_MARKS,
                 segs=_agg([
                     dict(upto=33, phase=1,
                          say="Now a SELL on an illustrative chart, made-up prices. After a drop, a lower wick "
                              "touches S once."),
                     dict(upto=36, phase=2,
                          say="A red candle closes below S, with most of its body outside. A Stop B trader marks "
                              "its wick tip, the low, and waits for the retest."),
                     dict(upto=39, phase=3,
                          say="The next candle's wick comes back up to S, and it closes below. Right after that "
                              "close, the sell stop should go at the breakout tip."),
                     dict(upto=42, phase=4,
                          say="But you weren't there, so no order was working. The next candle breaks the tip. A "
                              "trader with the order in place is now short. You are not."),
                     dict(upto=45, phase=5,
                          say="You arrive one candle later, and price is already well below the tip. Selling now "
                              "would be at market, far from the planned entry, with the same stop above the retest."),
                     dict(upto=48, phase=6,
                          say="That's chasing. The risk is bigger and the room to the target is smaller. The tip "
                              "broke before your order was working, so for you there's no trade."),
                     dict(upto=48, phase=6,
                          say="But notice the opposite case. If you arrive after the retest and the tip has not "
                              "broken yet, you're not late. You can still place the order, unless your own cancel "
                              "rule says otherwise."),
                 ])),
            dict(id="farrule", chapter="How far is too far?", kind="cards", heading="How far is too far?", segs=[
                dict(say="A fair question is: how far from the entry counts as far?", show=None),
                dict(say="The written ShinobiMaster rules don't give a number of ticks. They say: if price is "
                         "already far from the planned entry, skip.", show="The rules give no tick number"),
                dict(say="The simplest way to follow it: if you can't get the entry you planned, the close or the "
                         "wick-tip order, you don't enter at all.", show="Simplest: no planned entry, no trade"),
                dict(say="Some traders allow a small personal limit, like a couple of ticks of difference. That's "
                         "a personal variant you'd have to test. It is not the ShinobiMaster rule.",
                     show="A tick limit is a variant, not the rule"),
                dict(say="A stop order can fill a little worse than its price in a fast market. That's slippage, "
                         "and it's normal. Arriving a candle or two late is not slippage. It's a different trade.",
                     show="Slippage is normal. Late is not."),
                dict(say="And remember, there's always another level, another range and another breakout. Missing one "
                         "trade costs you nothing.", show="Another setup will come"),
            ]),
            dict(id="list", chapter="No-trade examples", kind="cards", heading="Eight no-trade examples", page=4,
                 segs=[
                     dict(say="Now the no-trade examples. If any of these is true, there's no trade.", show=None),
                     dict(say="One. There's no clear level: no price the wicks touched, and no clear range high or "
                              "low, before the breakout.", show="1. No clear level"),
                     dict(say="Two. You only drew the line after the breakout candle, or moved it to fit. Levels "
                              "are marked first, then frozen.", show="2. Level drawn after the breakout"),
                     dict(say="Three. Only a wick pokes through R or S, but the candle closes back inside.",
                          show="3. A wick-only break"),
                     dict(say="Four. The breakout candle closes outside, but less than 25 percent of its body is "
                              "beyond the level.", show="4. Breakout body under 25% outside"),
                     dict(say="Five. You chose a Stop B trade, and the very next candle does not retest the level.",
                          show="5. Stop B trade, but no retest"),
                     dict(say="Six. Your wick-tip stop order is waiting, on a weak-body breakout or a Stop B trade, "
                              "and price never breaks the tip. No break, no trade.",
                          show="6. The wick tip never breaks"),
                     dict(say="Seven, a safety habit rather than a written rule: the minutes around a big "
                              "scheduled news release.", show="7. News release minutes"),
                     dict(say="And eight. The four timeframes are not aligned with your trade.",
                          show="8. Timeframes not aligned"),
                 ]),
            dict(id="onetouch", chapter="Mark it before, not after", kind="pattern", heading="Mark the level first",
                 path=_ONE_TOUCH, noise=0.02, marks=_ONE_TOUCH_MARKS,
                 segs=_agg([
                     dict(upto=21, phase=1,
                          say="Here's an illustrative chart, made-up prices. Price moves up, touches a high once, and "
                              "pulls back. One touch is enough, so that high can be R."),
                     dict(upto=33, phase=2,
                          say="Later, a big green candle closes above that high, with most of its body above it. A "
                              "valid breakout, if the line was already on your chart."),
                     dict(upto=33, phase=3,
                          say="That's the catch. If you only find the line after the big candle, you're drawing it "
                              "to fit the trade. A level marked after the breakout means no trade."),
                     dict(upto=42, phase=3,
                          say="The same goes for a messy chart where you can't point to one clear touched price, or "
                              "a clear range high or low, before the breakout. If you can't name the level, skip it."),
                 ])),
            dict(id="weak", chapter="Wick-only, weak bodies", kind="anatomy", fixed=True,
                 heading="Wick-only and too-weak breaks",
                 candles=[dict(o=0.25, h=0.60, l=0.20, c=0.50, name="TOUCH 1"),
                          dict(o=0.50, h=0.60, l=0.25, c=0.30, name="TOUCH 2"),
                          dict(o=0.30, h=0.775, l=0.25, c=0.40, name="WICK ONLY"),
                          dict(o=0.40, h=0.675, l=0.375, c=0.65, name="UNDER 25%"), _HIDDEN],
                 segs=[
                     dict(upto=2, tags=["0:high", "1:high"],
                          say="Back to our worked example numbers. R is 25,014, the resistance two wicks touched."),
                     dict(upto=3, tags=["2:high", "2:close"],
                          say="This green candle's wick reaches 25,021, well above R. But it closes at 25,006, back "
                              "inside the range. A wick poking through R is not a breakout. No trade."),
                     dict(upto=4, tags=["3:open", "3:close"],
                          say="The next candle opens at 25,006 and closes at 25,016, above R. Its body is 10 "
                              "points, but only 2 points are above R. That's 20 percent."),
                     dict(upto=4, tags=["3:body"],
                          say="The updated rule needs at least 25 percent of the body beyond the level. 20 percent "
                              "is under that, so this is not a breakout at all. No trade, for Stop A and Stop B."),
                     dict(upto=4, tags=["3:open", "3:close"],
                          say="Compare a body with 4 of its 12 points above R. That's 33 percent: enough for a "
                              "weaker breakout, with the entry at the wick tip. Closing outside isn't the whole test."),
                 ]),
            dict(id="tipnever", chapter="The tip never breaks", kind="pattern", fixed=True,
                 heading="No break = no trade", path=_TN, noise=0.02, marks=_TN_MARKS,
                 segs=_agg([
                     dict(upto=33, phase=1,
                          say="Now a new no-trade case, on an illustrative chart with the example numbers. The same "
                              "key level, R at 25,014, the zone top."),
                     dict(upto=36, phase=2,
                          say="A green candle opens at 25,006 and closes at 25,018, with a high of 25,020. Only 4 of "
                              "its 12 points are above R, 33 percent. A weaker breakout."),
                     dict(upto=36, phase=3,
                          say="So Stop A does not buy the close. A buy stop goes at the wick tip, 25,020. A Stop B "
                              "trader would use the same tip after a retest."),
                     dict(upto=48, phase=4,
                          say="The next candles never trade above 25,020. Price drifts back into the range. The "
                              "order never fills, so there is no trade, and no loss either."),
                     dict(upto=48, phase=4,
                          say="The owner has not set a time limit for an unfilled order. No break, no trade. Many "
                              "traders cancel it if price closes back inside the range first. Decide your own cancel "
                              "rule before the trade, and test it."),
                 ])),
            dict(id="noretest", chapter="No retest, no Stop B", kind="pattern",
                 heading="No retest = no Stop B trade", path=_BUY_A, noise=0.02, dir="bear",
                 marks=_NO_RETEST_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's an illustrative SELL chart, made-up prices. After a drop, a sideways range "
                              "sits on S, touched three times."),
                     dict(upto=15, phase=2,
                          say="A strong red candle closes below S with most of its body outside. A valid SELL "
                              "breakout."),
                     dict(upto=16, phase=3,
                          say="Now look at the very next candle. It keeps falling. Its high never comes back up to "
                              "S. There's no retest."),
                     dict(upto=25, phase=4,
                          say="If you chose a Stop B trade, there is no trade, even though price then falls a long "
                              "way. A Stop A trader would already be in. That's the trade-off you accepted when "
                              "you picked your type."),
                     dict(upto=25, phase=4,
                          say="Don't switch to Stop A after the fact, and don't sell later. Watching a move go "
                              "without you is part of following rules."),
                 ]),
            dict(id="news", chapter="News minutes", kind="cards", heading="News release minutes", segs=[
                dict(say="Now the news. This one is not in the written ShinobiMaster rules. It's a safety habit "
                         "that many traders use, and we suggest it.", show="A safety habit, not a written rule"),
                dict(say="Big scheduled reports, like the US jobs report or inflation data, are usually released "
                         "at 8:30 AM Eastern Time. Interest rate decisions usually come in the afternoon.",
                     show="Big reports: often 8:30 AM ET"),
                dict(say="In the minutes around a release, price can jump through R or S and snap back. Spreads "
                         "can widen, and stops can fill worse than planned.",
                     show="Jumps, wide spreads, worse stop fills"),
                dict(say="On a fifteen-minute chart, one news candle can be huge. It can make a range or a breakout "
                         "that doesn't mean much.", show="One news candle can distort the range"),
                dict(say="So check an economic calendar before your session. Many traders stand aside for a few "
                         "minutes before and after a big release.", show="Check the calendar before you start"),
                dict(say="Release times and dates change, so always check the calendar itself, not your memory.",
                     show="Times change. Check, don't guess."),
            ]),
            dict(id="tradeskip", chapter="Trade or skip?", kind="compare", heading="Trade or skip?", fixed=True,
                 cols=["Situation", "Stop A trader", "Stop B trader"],
                 rows=[["Strong breakout", "Enter at the close", "Wait for the retest"],
                       ["Weaker breakout", "Wick tip; long wick: body top", "Wait for the retest"],
                       ["Retest, closes back", "Keep the plan, no switching", "Stop order at the breakout tip"],
                       ["No retest", "Stay in with Stop A", "No trade"],
                       ["Tip never breaks", "No trade (weak body)", "No trade"],
                       ["Tip broke, no order yet", "Skip, don't chase", "Skip, don't chase"]],
                 segs=[
                     dict(rows=0, say="Let's put it together. Here's what each trade type does in common "
                                      "situations."),
                     dict(rows=1, say="A strong breakout, and you're on time. The Stop A trader enters at the close. "
                                      "The Stop B trader waits."),
                     dict(rows=2, say="A weaker breakout. The Stop A trader uses the wick tip, or the body top after a long "
                                      "wick. The Stop B trader still waits for the retest."),
                     dict(rows=3, say="The next candle retests and closes back on the breakout side, the safer "
                                      "version we teach. Now the Stop B trader places a stop order at the breakout "
                                      "tip."),
                     dict(rows=4, say="If the next candle doesn't retest, the Stop A trader stays with the Stop A "
                                      "plan, and the Stop B trader has no trade."),
                     dict(rows=5, say="If a wick-tip order never fills, there's no trade for either."),
                     dict(rows=6, say="And if the tip broke before your order was working, both skip. No chasing. "
                                      "A body under 25 percent, or big news coming, means no trade for anyone."),
                 ]),
            dict(id="checklist", chapter="Before you click", kind="flow", fixed=True, heading="Before you click",
                 nodes=[("Aligned?", "4H, 1H, 30M, 15M"), ("Level?", "Marked before"),
                        ("Breakout?", "25%+ body outside"), ("Entry?", "Close, tip, body"),
                        ("On time?", "Tip unbroken, news clear")],
                 segs=[
                     dict(upto=0, say="Here's a checklist for every trade. First, are the 4-hour, 1-hour, 30-minute and "
                                      "15-minute trends all aligned with it?"),
                     dict(upto=1, say="Is there a real key level, "
                                      "marked before the breakout: a price touched at least once, or the range high or low?"),
                     dict(upto=2, say="Is the breakout valid, with at least 25 percent of the body outside, not just "
                                      "a wick? And is it strong or weaker?"),
                     dict(upto=3, say="Did you choose Stop A or Stop B before the trade, and do you know the entry? "
                                      "The close on a strong Stop A, the wick tip, or the body top after a long wick."),
                     dict(upto=4, say="Are you on time? For a close entry, at that close. For a stop order, before "
                                      "price breaks the tip. If not, skip."),
                     dict(upto=4, say="And is the calendar clear? If any answer is no, there is no trade. A skipped "
                                      "trade costs nothing."),
                 ]),
            dict(id="practice", chapter="Practice routine", kind="cards", heading="Practice on past charts", segs=[
                dict(say="Here's how to practise this on past charts.", show=None),
                dict(say="Scroll back on a fifteen-minute chart of NQ, MNQ, GC or MGC, and hide the candles to the "
                         "right.", show="Hide the future candles"),
                dict(say="Step forward one candle at a time. Each time price goes sideways under or over a price, "
                         "ask: is there a touched price, or a clear range high or low?", show="Step forward one candle at a time"),
                dict(say="When a candle closes outside, work out the body percentage and the wick before you look "
                         "further. Under 25, strong, or weaker?", show="Body %: under 25, strong, or weaker?"),
                dict(say="Write trade or skip, with one word for the reason. For a wick-tip order, also note whether "
                         "the tip ever broke. Count your skips as well as your trades.",
                     show="Log trade or skip, and why"),
                dict(say="This method has not been independently backtested, so this practice is how you start to "
                         "learn whether it suits you. Use a demo account before any real money.",
                     show="Not backtested. Practise first, then demo."),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Strong breakout, Stop A BUY planned. You arrive two candles late, far above the entry. "
                               "What now?",
                          options=["Buy now with the same stop", "Skip the trade",
                                   "Buy now and move the stop up"], answer=1,
                          pattern=dict(path=_LATE_A, noise=0.02, marks=_LATE_A_MARKS, upto=17, phase=3,
                                       reveal_upto=17, reveal_phase=4)),
                     dict(text="R is 25,014. A green candle opens at 25,004 and closes at 25,016. Valid breakout?",
                          options=["Yes, it closed above R", "No, only about 17% of the body is above R",
                                   "Yes, if the next candle is green"], answer=1, tag="25% RULE"),
                     dict(text="Stop B: the retest closed two candles ago, but the breakout tip has NOT broken yet. "
                               "Too late?",
                          options=["Yes, the trade is gone", "No, you can still place the stop order at the tip",
                                   "Enter at market right now"], answer=1, tag="STOP B"),
                 ],
                 segs=(
                     _q(0, "Quiz time. Question one. A strong breakout, and you planned a Stop A BUY at its close. "
                           "But you arrive two candles late, and price is far above the planned entry. What now? A, buy now with the same stop. B, skip "
                           "the trade. Or C, buy now and move the stop up.",
                        "The answer is B. Skip it.",
                        "With the same stop, the risk is much bigger and the room to the target is smaller. Moving the "
                        "stop makes a new trade the rules don't allow. Don't chase.")
                     + _q(1, "Question two. R is 25,014. A green candle opens at 25,004 and closes at 25,016. Is it a "
                             "valid breakout? A, yes, it closed above R. B, no, only about 17 percent of the body is "
                             "above R. Or C, yes, if the next candle is green.",
                          "The answer is B.",
                          "The body is 12 points, from 25,004 to 25,016. Only 2 points are above R. That's about 17 "
                          "percent, and the rule needs at least 25. So there's no trade.")
                     + _q(2, "Question three. You chose a Stop B trade. The retest candle closed two candles ago, but "
                             "price has not broken the breakout tip yet. Are you too late? A, yes, the trade is gone. "
                             "B, no, you can still place the stop order at the tip. Or C, enter at market right now.",
                          "The answer is B.",
                          "The Stop B entry is a stop order at the breakout tip, and the owner set no time limit. "
                          "Until the tip breaks, you're not late. Just follow the cancel rule you decided before "
                          "the trade, and never enter at market.")
                 )),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's sum up.", show=None),
                dict(say="A strong Stop A entry is the breakout close. Miss that close, and the trade is gone.",
                     show="Strong Stop A: missed the close? It's gone."),
                dict(say="A wick-tip stop order is only late if the tip broke before your order was working.",
                     show="Stop order: late only if the tip already broke"),
                dict(say="Don't chase. A late entry makes the risk bigger and the reward smaller.",
                     show="Don't chase: bigger risk, smaller reward"),
                dict(say="No clear level, a line drawn after the breakout, a wick-only break, a body under 25 "
                         "percent, no retest, or a tip that never breaks: no trade.",
                     show="No level, late line, wick, under 25%, no retest, no break"),
                dict(say="And check the news calendar. Skipping a trade costs nothing.",
                     show="Check the calendar. Skipping is free."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, EMA and VWAP Combo and the Multi-Timeframe Filter, we'll look at "
                         "the four-chart trend rule, and optional filters some traders add.",
                     show="Next: EMA/VWAP Combo and Multi-Timeframe Filter"),
                dict(say="Find every lesson in the ShinobiMaster Breakout Method playlist.",
                     show="Playlist: ShinobiMaster Breakout Method"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ B-58  (topics 434, 435)
    "b58_ema_vwap_combo_multi_timeframe": dict(
        code="B-58", track="B", topics=[434, 435], playlist=TC,
        title="EMA/VWAP Combo and the Multi-Timeframe Filter",
        titles=["EMA/VWAP Combo and Multi-Timeframe Filter | ShinobiMaster Breakout Method (Lesson 7)",
                "The 4-Timeframe Trend Rule: 4H, 1H, 30M and 15M Aligned, Plus Optional EMA and VWAP Filters",
                "Why Unclosed Bars Repaint: Multi-Timeframe Filters Explained for Beginners"],
        thumb=("4 CHARTS", "ALIGNED", "+ EMA/VWAP"),
        thumb_tag="TWO-CANDLE 7",
        thumb_setup="breakout_retest",
        panel_tag="TWO-CANDLE\nlesson 7",
        level="ShinobiMaster Breakout Method - lesson 7",
        seo_setup="breakout_retest",
        extra_tags=["ema filter trading", "vwap filter", "ema vwap strategy", "multi timeframe analysis",
                    "repainting indicator", "look ahead bias", "closed bar", "two candle range breakout",
                    "shinobimaster breakout method"],
        hashtags=["#daytrading", "#futurestrading", "#vwap", "#priceaction"],
        summary=("Lesson 7, the last lesson of the ShinobiMaster Breakout Method series (updated rules). The core "
                 "trend rule: trade only when the 4-hour, 1-hour, 30-minute and 15-minute charts all trend the same "
                 "way, judged by price structure (higher highs and higher lows, or lower highs and lower lows). EMA and "
                 "VWAP filters are optional add-ons, not part of the owner's core rules. "
                 "You see how a simple EMA or VWAP filter works on a BUY and a SELL, why higher timeframes must be read "
                 "on CLOSED candles, and how unclosed bars repaint and create look-ahead in testing. "
                 "Ends with a recap of the whole method. Not independently backtested; education only."),
        objectives=["Core rules vs optional filters: the clear line",
                    "An EMA filter on a BUY and on a SELL",
                    "A VWAP filter, and the EMA + VWAP combo",
                    "The core rule: 4H, 1H, 30M and 15M trends aligned",
                    "Why unclosed bars repaint and look ahead",
                    "How to test a filter fairly, and a recap of the series"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="An optional extra check",
                 path=_EMA_BUY, noise=0.02, marks=_EMA_BUY_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Many traders like to add one more check before they take a breakout. Here's an "
                              "illustrative chart, made-up prices, with a moving-average style line drawn in."),
                     dict(upto=16, phase=2,
                          say="The breakout follows the ShinobiMaster rules. But price is also above a rising line. "
                              "Does that make it a better trade?"),
                     dict(upto=25, phase=3,
                          say="Maybe, maybe not. In this last lesson of the series, you'll learn the method's "
                              "four-chart trend rule, how optional EMA and VWAP filters work, and how to test them "
                              "honestly."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="This is lesson seven, the final lesson of the ShinobiMaster Breakout Method.", show=None),
                dict(say="First, the clear line between the owner's core rules and optional filters.",
                     show="Core rules vs optional filters"),
                dict(say="Then an EMA filter on a BUY and on a SELL, and a VWAP filter.",
                     show="EMA and VWAP filters, BUY and SELL"),
                dict(say="We'll combine them, and talk honestly about what filters cost you.",
                     show="The combo, and the cost of filters"),
                dict(say="Then the core trend rule: the 4-hour, 1-hour, 30-minute and 15-minute charts must all "
                         "agree, read on closed bars only.", show="The core rule: 4 charts aligned"),
                dict(say="And we finish with a fair way to test a filter, and a recap of the whole method.",
                     show="Testing fairly, and a series recap"),
            ]),
            dict(id="core", chapter="Core rules vs add-ons", kind="compare", heading="Core rules vs add-ons",
                 fixed=True,
                 cols=["", "Core rules", "Optional filters"],
                 rows=[["What", "4 charts aligned, level, 25%, Stop A/B", "EMA, VWAP"],
                       ["Who decided", "The channel owner", "You, after your own testing"],
                       ["Required?", "Yes, every trade", "No, an add-on to test"],
                       ["Target", "2:1", "Still 2:1, filters don't change it"],
                       ["Effect", "Defines the trade", "Removes some trades"]],
                 segs=[
                     dict(rows=0, say="Let's draw a clear line first."),
                     dict(rows=1, say="The core rules are what you've learned in this series: the 4-hour, 1-hour, "
                                      "30-minute and 15-minute trends aligned, the key level, the "
                                      "breakout with at least 25 percent of the body outside, strong or weaker, and "
                                      "Stop A or Stop B."),
                     dict(rows=2, say="Those come from the channel owner. EMA and VWAP filters do "
                                      "not. They're optional extras, not part of the owner's core rules."),
                     dict(rows=3, say="So a filter is never required. It's an optional add-on that some traders test, "
                                      "and keep only if their own records support it."),
                     dict(rows=5, say="A filter never changes the entry, the stop or the two to one target. The close "
                                      ", the wick tip or the body top stays the same. A filter only does one thing: it removes some "
                                      "trades."),
                 ]),
            dict(id="brief", chapter="EMA and VWAP in brief", kind="cards", heading="EMA and VWAP in brief",
                 segs=[
                     dict(say="A quick reminder of the two tools. Both were covered in their own lessons.",
                          show=None),
                     dict(say="An EMA, or exponential moving average, is an average of recent closes that gives "
                              "more weight to the newest ones. You choose a length, like 20 or 50 candles.",
                          show="EMA: an average of closes, newest weigh more"),
                     dict(say="A rising EMA is often read as a sign that price has been moving up on average.",
                          show="Rising EMA: price rising on average"),
                     dict(say="VWAP is the volume-weighted average price of the session. It resets each session, "
                              "and your platform setting decides which session it uses.",
                          show="VWAP: session average price, by volume"),
                     dict(say="Both lines are built from past prices. They follow price. They don't predict it.",
                          show="Both follow price. Neither predicts."),
                     dict(say="On our charts the lines are drawn by hand, as illustrations, not calculated from "
                              "the candles.", show="Our lines are drawn illustrations"),
                 ]),
            dict(id="emabuy", chapter="EMA filter: a BUY", kind="pattern", heading="EMA filter on a BUY",
                 path=_EMA_BUY, noise=0.02, marks=_EMA_BUY_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's an example filter rule some traders test: only take BUYs when price is above "
                              "a rising EMA. The chart is illustrative, with a drawn EMA-style line."),
                     dict(upto=15, phase=2,
                          say="A sideways range touches R twice, and a green candle breaks out above R with "
                              "most of its "
                              "body outside and a small wick. The core rules say this is a valid, strong BUY."),
                     dict(upto=15, phase=3,
                          say="Now the filter check, at the breakout close. Price is above the line, and the line "
                              "is rising. So the filter agrees. The trade goes ahead exactly as the core rules say: "
                              "Stop A at the close, or Stop B after a retest, with the two to one target."),
                     dict(upto=25, phase=3,
                          say="Here it worked out. But one chart proves nothing. A filter is only worth keeping if "
                              "it helps across many trades."),
                 ]),
            dict(id="emasell", chapter="EMA filter: a SELL", kind="pattern", heading="EMA filter on a SELL",
                 path=_EMA_SELL, noise=0.02, marks=_EMA_SELL_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="The mirror rule for SELLs: only take SELLs when price is below a falling EMA. Here's "
                              "another illustrative chart. Price is above a rising line."),
                     dict(upto=15, phase=2,
                          say="A red candle closes below S with most of its body outside. The core rules see a "
                              "valid SELL. But price is still above a rising line, so this filter says skip."),
                     dict(upto=24, phase=3,
                          say="In this example, price turns back up and would have hit a Stop A stop. The filter "
                              "saved one loss here."),
                     dict(upto=24, phase=3,
                          say="Be careful with that conclusion. On another day, the same filter skips a SELL that "
                              "would have won. Only a count over many setups tells you which happens more often."),
                 ]),
            dict(id="vwap", chapter="VWAP filter", kind="pattern", heading="VWAP filter on a SELL",
                 path=_BUY_A, noise=0.02, dir="bear", marks=_VW_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="A VWAP filter works the same way. An example rule: only take BUYs above VWAP, and "
                              "only take SELLs below it. Here's an illustrative chart with a drawn VWAP-style line."),
                     dict(upto=15, phase=2,
                          say="A red candle breaks out below S, with most of its body outside and a small lower "
                              "wick. A strong SELL. Price is below the VWAP-style line, so the filter allows it."),
                     dict(upto=15, phase=3,
                          say="The trade is planned with the normal rules. On a strong breakout, a Stop A trade "
                              "enters at the close, with the stop above the breakout high and a two to one target "
                              "below."),
                     dict(upto=25, phase=3,
                          say="Here price reaches the target. Remember that the VWAP line moves during the "
                              "session, so you read it at the breakout close, not later."),
                 ]),
            dict(id="combo", chapter="The combo filter", kind="compare", heading="EMA + VWAP combo (example rule)",
                 cols=["Price", "EMA", "The combo rule says"],
                 rows=[["Above VWAP", "Rising", "BUYs allowed, SELLs skipped"],
                       ["Below VWAP", "Falling", "SELLs allowed, BUYs skipped"],
                       ["Above VWAP", "Falling", "They disagree: skip both"],
                       ["Below VWAP", "Rising", "They disagree: skip both"]],
                 segs=[
                     dict(rows=0, say="Some traders combine both. Here's one example combo rule you could test. "
                                      "Both checks are read at the breakout candle's close."),
                     dict(rows=1, say="Price above VWAP, and the EMA rising: BUYs are allowed, SELLs are skipped."),
                     dict(rows=2, say="Price below VWAP, and the EMA falling: SELLs are allowed, BUYs are skipped."),
                     dict(rows=4, say="When the two disagree, this rule skips both directions. On a weaker breakout "
                                      "or a Stop B trade, you still read the filter at the breakout close, and only "
                                      "place the order if it passes."),
                     dict(rows=4, say="That's stricter, so you'll take fewer trades. Whether fewer trades means "
                                      "better results is exactly what you'd have to test. Again, this combo is not "
                                      "part of the ShinobiMaster core rules."),
                 ]),
            dict(id="cost", chapter="The cost of filters", kind="cards", heading="What filters cost you", segs=[
                dict(say="Filters sound safe, so let's be honest about their costs.", show=None),
                dict(say="Every filter removes trades. Some of the removed trades would have been winners.",
                     show="Filters also remove winners"),
                dict(say="Fewer trades also means a smaller sample. It takes longer to learn anything reliable "
                         "from your results.", show="Fewer trades = slower, weaker evidence"),
                dict(say="If you keep adding filters until past charts look perfect, you've probably fitted the "
                         "past, not found an edge. That's called overfitting.", show="Too many filters = overfitting"),
                dict(say="Settings matter too. A 20 EMA and a 50 EMA give different answers, so choose one before "
                         "testing, and don't keep changing it.", show="Pick the settings before you test"),
                dict(say="So add one filter at a time, and only keep it if it helps on charts it was not tuned on.",
                     show="One filter at a time. Test it fairly."),
            ]),
            dict(id="htf", chapter="The 4-timeframe rule", kind="cards", fixed=True, heading="The 4-chart trend rule", segs=[
                dict(say="Now the most important check in this lesson. This one is not optional. It's a core rule "
                         "from the channel owner.", show=None),
                dict(say="Before any Stop A or Stop B trade, check the trend on four charts: the 4-hour, the 1-hour, "
                         "the 30-minute and the 15-minute.", show="Check 4H, 1H, 30M and 15M"),
                dict(say="Judge each trend by price structure. An uptrend makes higher highs and higher lows. A "
                         "downtrend makes lower highs and lower lows.",
                     show="Up: higher highs/lows. Down: lower highs/lows"),
                dict(say="BUY only if all four charts are uptrends. SELL only if all four are downtrends.",
                     show="BUY: all 4 up.  SELL: all 4 down."),
                dict(say="If even one chart disagrees, or is sideways or unclear, there is no trade. The setup itself "
                         "is still found and traded on the 15-minute chart.", show="One disagrees or unclear = no trade"),
                dict(say="And the key word is closed. You read each chart's highs and lows from finished candles "
                         "only. Here's why.", show="The key word: CLOSED"),
            ]),
            dict(id="mtfchart", chapter="Closed vs unclosed bar", kind="pattern",
                 heading="Why the unclosed bar lies", path=_MTF, noise=0.02, marks=_MTF_MARKS,
                 segs=[
                     dict(upto=30, phase=1,
                          say="Here are illustrative fifteen-minute candles. Every group of four is one hour. The "
                              "last hour has only two finished candles so far."),
                     dict(upto=30, phase=2, agg=4,
                          say="Now the same chart as one-hour candles, one of the four charts you check. The last bar "
                              "is still forming, and right now it looks like a strong push higher."),
                     dict(upto=32, phase=3, agg=4,
                          say="Thirty minutes later, the hour finishes. Price fell, and the same bar closes red."),
                     dict(upto=32, phase=3, agg=4,
                          say="Reading the forming bar said a strong push up, BUYs fine. That answer changed "
                              "later. Changing like this is called repainting. The closed bar never changes."),
                 ]),
            dict(id="whichhour", chapter="Which hour counts?", kind="compare", fixed=True,
                 heading="Which 1-hour candle counts?",
                 cols=["Close at", "Last closed hour", "Why"],
                 rows=[["10:15", "9:00 to 10:00", "10:00 to 11:00 is still forming"],
                       ["10:45", "9:00 to 10:00", "Still forming until 11:00"],
                       ["11:00", "10:00 to 11:00", "It just closed, at 11:00"],
                       ["11:30", "10:00 to 11:00", "11:00 to 12:00 is still forming"]],
                 segs=[
                     dict(rows=0, say="Let's make the timing exact, with example times. Each hourly candle closes "
                                      "on the hour."),
                     dict(rows=1, say="If your fifteen-minute breakout closes at 10:15, the 10 o'clock hour isn't "
                                      "finished. The last closed one-hour candle is 9:00 to 10:00."),
                     dict(rows=2, say="At 10:45 it's the same. 9:00 to 10:00 is still the last closed hour."),
                     dict(rows=3, say="At 11:00, the 10:00 to 11:00 candle has just closed, so now you use that one."),
                     dict(rows=4, say="And at 11:30, it's still 10:00 to 11:00. Simple rule: use the most recent hour "
                                      "that has already ended. The same goes for the 4-hour and 30-minute charts."),
                 ]),
            dict(id="lookahead", chapter="Repainting, look-ahead", kind="cards", heading="Repainting and look-ahead",
                 segs=[
                     dict(say="Why does this matter so much? Two reasons.", show=None),
                     dict(say="Live, an unclosed bar keeps changing. Your filter can say yes, and then no, after you "
                              "already entered.", show="Live: the unclosed bar keeps changing"),
                     dict(say="On past charts, it's worse. The hourly bar you see is the finished one. It already "
                              "includes candles from after your entry.", show="Past charts: you see the finished bar"),
                     dict(say="That's look-ahead. Your test secretly uses information you couldn't have had at the "
                              "time, so results look better than they would be live.",
                          show="Look-ahead: using the future by accident"),
                     dict(say="Some indicators and higher-timeframe tools on trading platforms can show values "
                              "that repaint. Check how yours handles unclosed bars.",
                          show="Check if your tools repaint"),
                     dict(say="The fix is simple: only ever read higher-timeframe candles that had closed before "
                              "your fifteen-minute entry.", show="Fix: only closed higher-timeframe bars"),
                 ]),
            dict(id="testing", chapter="Testing a filter fairly", kind="flow", heading="Test a filter fairly",
                 nodes=[("Core rules", "Log every setup"), ("Add filter", "One, settings fixed"),
                        ("Same charts", "Mark pass or skip"), ("Compare", "Win rate, R, count"),
                        ("Decide", "Keep or drop")],
                 segs=[
                     dict(upto=0, say="Here's a fair way to test a filter on past charts. First, log every setup "
                                      "with the core rules only: the result in R, after example costs."),
                     dict(upto=1, say="Then add one filter, with its settings chosen before you start."),
                     dict(upto=2, say="Go through the same setups, and mark each one pass or skip, using only "
                                      "closed bars and values known at the breakout close."),
                     dict(upto=3, say="Compare the two groups: number of trades, win rate, and total R after costs."),
                     dict(upto=4, say="Then check it on a fresh set of charts. Keep the filter only if it still "
                                      "helps there. Then demo trade it before any real money."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="BUY setup. 4H, 1H and 30M are uptrends, but 15M is sideways. Trade it?",
                          options=["Yes, 3 of 4 is enough", "No, all four must be uptrends",
                                   "Only as a Stop B trade"], answer=1, tag="4 CHARTS"),
                     dict(text="Your 15-minute breakout closes at 10:30. Which 1-hour candle should the filter use?",
                          options=["10:00 to 11:00", "9:00 to 10:00", "11:00 to 12:00"], answer=1, tag="CLOSED BAR"),
                     dict(text="Filter: SELLs only below a falling EMA. This SELL breakout is above a rising EMA. "
                               "What does the filter say?",
                          options=["Take the SELL", "Skip it", "Take a BUY instead"], answer=1,
                          pattern=dict(path=_EMA_SELL, noise=0.02, marks=_EMA_SELL_MARKS, upto=15, phase=1,
                                       reveal_upto=24, reveal_phase=3)),
                 ],
                 segs=(
                     _q(0, "Quiz time. Question one. A BUY setup. The 4-hour, 1-hour and 30-minute charts are "
                           "uptrends, but the 15-minute chart is sideways. Do you trade it? A, yes, three of four is "
                           "enough. B, no, all four must be uptrends. Or C, only as a Stop B trade.",
                        "The answer is B.",
                        "A BUY needs higher highs and higher lows on all four charts. One sideways or unclear chart "
                        "means the timeframes are not aligned, so there's no trade, Stop A or Stop B.")
                     + _q(1, "Question two. Your fifteen-minute breakout closes at 10:30. Which one-hour candle should "
                             "a closed-bar filter use? A, 10:00 to 11:00. B, 9:00 to 10:00. Or C, 11:00 to 12:00.",
                          "The answer is B, 9:00 to 10:00.",
                          "At 10:30, the 10 o'clock hour is still forming, and 11:00 to 12:00 hasn't started. The "
                          "last hour that has closed is 9:00 to 10:00.")
                     + _q(2, "Question three. Your filter says: SELLs only below a falling EMA. This SELL breakout "
                             "closes above a rising EMA. What does the filter say? A, take the SELL. B, skip it. Or "
                             "C, take a BUY instead.",
                          "The answer is B, skip it.",
                          "The breakout is valid by the core rules, but the filter's condition isn't met, so the "
                          "filter skips it. A filter never turns a SELL signal into a BUY.")
                 )),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's sum up this lesson.", show=None),
                dict(say="The core rule: BUY only if the 4-hour, 1-hour, 30-minute and 15-minute charts all make "
                         "higher highs and higher lows. SELL only if all four make lower highs and lower lows.",
                     show="Core: 4H, 1H, 30M, 15M all aligned"),
                dict(say="EMA and VWAP filters are optional. They're not part of the owner's core rules.",
                     show="EMA and VWAP: optional, not core rules"),
                dict(say="A filter only removes trades. It never changes the entry, stop or two to one target.",
                     show="Filters remove trades, nothing else"),
                dict(say="Read every filter at the breakout close, with values known at that moment.",
                     show="Read filters at the breakout close"),
                dict(say="Higher timeframes are read on closed bars only. Unclosed bars repaint and look ahead.",
                     show="Closed bars only. Unclosed bars repaint."),
                dict(say="And test one filter at a time, on fresh charts, before trusting it.",
                     show="One filter at a time, tested fairly"),
            ]),
            dict(id="recap", chapter="Series recap", kind="cards", heading="The whole method in one minute",
                 fixed=True, page=4,
                 segs=[
                     dict(say="And since this is the last lesson of the series, here's the whole ShinobiMaster "
                              "Breakout Method in one minute.", show=None),
                     dict(say="First, the 4-hour, 1-hour, 30-minute and 15-minute trends must all agree: all "
                              "uptrends for a buy, all downtrends for a sell.",
                          show="1. Trend: 4H, 1H, 30M, 15M aligned"),
                     dict(say="On the fifteen-minute chart, find a key level: a price the wicks touched at least "
                              "once, or the high or low of the sideways range before the breakout.",
                          show="2. Key level: a touch, or the range edge"),
                     dict(say="It's resistance, R, for a buy, and support, S, for a sell. The level is frozen.",
                          show="3. BUY: R.  SELL: S.  Frozen."),
                     dict(say="A breakout candle must close outside with at least 25 percent of its body beyond R "
                              "or S. A wick alone doesn't count.", show="4. Breakout: 25%+ of the body outside"),
                     dict(say="Strong breakout, Stop A buys or sells the close. Weak body, or any Stop B trade "
                              "after the retest: a stop order at the breakout wick tip. Long wick, Stop A: the body "
                              "top or bottom. No fill, no trade.",
                          show="5. Strong: close. Weak body or B: tip. Long wick: body"),
                     dict(say="Pick Stop A, the Strong breakout, or Stop B, the Break and Retest, before the trade, "
                              "and never switch. Target two to one from the "
                              "actual entry, remembering stop orders can slip, and never move the stop.",
                          show="6. A or B, 2:1 from the actual entry"),
                     dict(say="Late, unclear, or news coming? Skip it. And remember, this method hasn't been "
                              "independently backtested. Test it on past charts first.",
                          show="7. When in doubt, no trade. Test it first."),
                 ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="That's the end of the ShinobiMaster Breakout Method series. Your next step: practise it "
                         "on past charts, then on a demo account, and keep an honest record.",
                     show="Practise on past charts, then demo"),
                dict(say="To keep each loss small and handle losing streaks, continue with the Risk and Trading "
                         "Psychology playlist.", show="Next: the Risk & Trading Psychology playlist"),
                dict(say="This is education only, not financial advice. Thanks for watching the whole series, and "
                         "see you in the next lesson.", show="Thanks for watching the series"),
            ]),
        ],
    ),
}


def _hold_runs(lesson):
    """Owner, Dec 7 2026: with the 2:1 target the final run into the target may be 2-8 candles. The exact-candle
    charts draw it candle by candle, so a never-drawn line (phase 99) inside the last candle keeps
    patterns.shorten_runs (2-5 only) from re-drawing it."""
    for sc in lesson["scenes"]:
        tg = [m for m in sc.get("marks") or [] if m.get("kind") == "hline" and m.get("color") == "target"]
        if sc.get("kind") == "pattern" and tg and any(sg.get("agg") == 3 for sg in sc.get("segs", [])):
            sc["marks"] = list(sc["marks"]) + [dict(kind="hline", y=tg[0]["y"], x0=sc["path"][-3][0] + 0.5,
                                                    phase=99)]
    return lesson


for _les in LESSONS.values():
    _hold_runs(_les)
