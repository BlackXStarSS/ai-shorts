"""
strategy_tools.py - helpers for the chart-pattern STRATEGY Shorts (posted with the "Post Chart Strategy Now" button, added Dec 6, 2026).

Every pattern is plain data (see strategy_part_*.py) written ONCE in its BULLISH form. The bearish Short is
the exact mirror picture (make_short.py flips the chart), so one entry makes two Shorts:
    ids=("sp_double_bottom", "sp_double_top"), names=("Double Bottom", "Double Top")

The owner's trade rules (the same for every pattern):
  * ENTRY  = wait for the RETEST: after the breakout candle closes beyond the pattern line (the "trigger"),
             the next candle comes back to the line with a wick and closes back on the breakout side.
             The entry is that close (owner's rule, Dec 6 2026). The corridor bounce, island gap, V-shape,
             wedge break-and-retest and Wolfe Wave keep the breakout-close entry (make_short.SP_NO_RETEST).
  * STOP   = beyond the last swing of the pattern (a few ticks past it).
  * TARGET = the MEASURED MOVE: the pattern's height, added from the breakout level.
  * The final run into the target is 2-5 candles, mostly the trade's colour with 1-2 small candles the
    other way (done by Chart.trade in make_short.py).

Pattern keys
  order    posting order of the series (1, 2, 3 ...). The bullish Short posts first, then the bearish one.
  ids      (bullish id, bearish id)        names (bullish name, bearish name)    say  spoken names (optional)
  role     "reversal" | "continuation" | "trap"
  path     waypoints [(x, y, tag, name), ...]  x = candle number (0, 1, 2 ...), y = price in units
           (1 unit = one chart "span"). tag "pk" = that candle's HIGH is exactly y, "tr" = its LOW is y,
           "" = its CLOSE is y. name = a short label used by the other keys. Candles between two waypoints
           never go past either of them (so a "pk" really is the highest point of its swing).
  lines    [dict(...), ...] the pattern's lines (drawn in step 2):
             dict(h="NAME", x0="NAME", label=(bull, bear), trigger=True/False, role=..., cap_to=...)
                 a horizontal line at waypoint NAME's level.
             dict(seg=("A", "B"), end="NAME" | "bo", role=..., cap_to=..., trigger=..., color="level"|"accent")
                 a straight line through two waypoints, drawn to NAME or a little past the breakout ("bo").
           role "upper" / "lower": no candle crosses the line (from its first point to cap_to; default:
           the breakout for trigger lines, else the line's end). Exactly one line has trigger=True, unless:
  trigger  dict(candle_high="NAME") / dict(candle_low="NAME"), label=(bull, bear)): the trigger is the
           high / low of that waypoint's candle (corridor bounce, island gap line).
  stop     waypoint NAME - the stop goes a few ticks beyond it.
  height   ("A", "B")         = the distance between two waypoints
           ("gap", "NAME")    = the distance between the upper and lower role lines at NAME's candle
           ("trigline", "NAME") = the distance from the trigger line (at NAME's candle) to NAME
           ("trig", "NAME")   = the distance from the trigger level to NAME
  target_base  optional waypoint NAME: measure the move from there instead of from the breakout
               (the corridor: from the touch of the lower line, so the target is the upper line).
  approach number of candles from the last waypoint to the breakout candle (default 2).
  labels   [("NAME", (bull text, bear text)), ...] short swing labels (LS, HEAD, RS, 1, 2, 3 ...).
  arc      ["A", "B", ...] waypoints joined by a curve drawn under them (cup, saucer, Eve).
  box      ("A", "B") a box around the candles from A to B (consolidation).
  island   ("A", "B") the island: the leg into A opens with a gap, the candles A..B stay below the gap,
           and the breakout candle gaps back (gap_break=True).
  step2    the step-2 label, e.g. "2  THE NECKLINE"     step3 optional step-3 label
  hook, p1, p2, p3, p4 (optional), stop_say, height_say: spoken lines. A value may be a (bull, bear) pair.
           {name} / {say} / {a_say} = this Short's spoken name; DIRS words like {beyond}, {side},
           {opp}, {wick}, {edge}, {dir}, {move} work too.
  tags     extra YouTube tags.
  check    function(W) -> list of broken shape rules (use rules(...)); W gives the real candles:
           W.hi(name), W.lo(name), W.cl(name), W.v(name) (= high for pk, low for tr, close otherwise),
           W.x(name), W.slope(a, b) (price change per candle between two waypoints' values).
"""


def rules(*pairs):
    """rules((ok, "message"), ...) -> the messages of the rules that are broken."""
    return [m for ok, m in pairs if not ok]


def near(a, b, tol):
    return abs(a - b) <= tol + 1e-9


def article(name):
    return ("an " if name[:1].lower() in "aeiou" else "a ") + name
