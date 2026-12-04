"""
candle_tools.py - helpers for the candlestick pattern Shorts (topics 061-176).

A pattern is plain data (see candle_part_*.py). Candles are (open, high, low, close) in UNITS,
in the pattern's REAL orientation (a bearish pattern is written the way it looks on a chart):
  * 1 unit = one normal candle body. The first pattern candle opens at 0.
  * a gap is simply an open away from the previous close.
make_short.py turns the data into an animated Short:
  hook -> 1 context -> 2 the pattern -> 3 what it shows -> 4 confirmation -> 5 stop + target -> recap

Pattern keys
  topic    topic number from the course list (61-176) - also the posting order
  name     e.g. "Hammer"                       kind   "bull" | "bear" | "neutral"
  role     "reversal" | "continuation" | "indecision" | "trap"
  context  where it forms. bull: down, up, range, down_support, range_low, under_level
                           bear: up, down, range, up_resistance, range_high, above_level
           (neutral: any of them)
  level    only for under_level / above_level: the level in units (e.g. 1.5)
  candles  [(o, h, l, c), ...]
  marks    up to 2 arrows shown in step 3 (while the camera is zoomed in on the pattern):
           dict(candle=i, part="low"|"high"|"top"|"bottom"|"body"|"open"|"close", text="SHORT CAPS TEXT",
                dx=candles to the right (default: just right of the pattern, which is still empty; negative = left),
                dy=units (+ = up, default 0.9 away from the candle), color="accent"|"up"|"down")
  confirm  None = next candle closes beyond the pattern's extreme (bull: highest high, bear: lowest low)
           ("high", i) / ("low", i) = beyond that candle's high / low;  "none" = enter at the pattern's last close
  stop     None = beyond the pattern's other extreme;  ("low", i) / ("high", i) = beyond that candle
  rr       reward:risk for the target (default 2, like the channel's other Shorts)
  breaks   neutral only: "up" | "down" - which way price breaks afterwards (the narration must match)
  hooks    3 x (title 25-60 chars, spoken first line)
  p2, p3   spoken: the shape, then what it shows.   p1, p4, p5 optional (good defaults exist)
  tags     extra YouTube tags (optional)
  check    function(candles) -> list of broken shape rules (use rules(...) below). Must return [].
"""


def body(c):
    return abs(c[3] - c[0])


def rng(c):
    return c[1] - c[2]


def top(c):
    return max(c[0], c[3])


def bot(c):
    return min(c[0], c[3])


def mid(c):
    return (c[0] + c[3]) / 2.0


def upper(c):
    return c[1] - top(c)


def lower(c):
    return bot(c) - c[2]


def green(c):
    return c[3] > c[0]


def red(c):
    return c[3] < c[0]


def doji(c, pct=0.1):
    """Open and close (almost) equal: body no more than pct of the candle's range."""
    return body(c) <= pct * rng(c) + 1e-9


def inside(a, b):
    """Candle b's high and low are inside candle a's high and low."""
    return b[1] <= a[1] + 1e-9 and b[2] >= a[2] - 1e-9


def body_inside(a, b):
    """Candle b's body is inside candle a's body."""
    return top(b) <= top(a) + 1e-9 and bot(b) >= bot(a) - 1e-9


def engulfs(a, b):
    """Candle b's body covers candle a's whole body."""
    return top(b) >= top(a) - 1e-9 and bot(b) <= bot(a) + 1e-9 and body(b) > body(a)


def gap_up(a, b):
    """b's body starts above a's body (a candle-body gap)."""
    return bot(b) > top(a) + 1e-9


def gap_down(a, b):
    return top(b) < bot(a) - 1e-9


def rules(*pairs):
    """rules((ok, "message"), ...) -> the messages of the rules that are broken."""
    return [m for ok, m in pairs if not ok]
