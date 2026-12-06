"""
strategy_patterns.py - collects the chart-pattern STRATEGY Shorts (posted with the "Post Chart Strategy Now" button) from strategy_part_*.py.
Format and rules: strategy_tools.py.  Used by make_short.py.

Every entry makes TWO Shorts: the bullish one (posts first) and its mirror, the bearish one.
ORDER = posting order of all Shorts in the series.
"""
from strategy_part_1 import PATTERNS as _S1  # noqa: E402  1-13 classic chart patterns
from strategy_part_2 import PATTERNS as _S2  # noqa: E402  14-26 triangles, retests, traps, other strategies

PATTERNS = {}
for _part in (_S1, _S2):
    for _k, _v in _part.items():
        if _k in PATTERNS:
            raise ValueError("Strategy pattern key used twice: " + _k)
        PATTERNS[_k] = _v

SHORTS = {}                       # Short id -> (pattern key, "bull" | "bear")
for _k in sorted(PATTERNS, key=lambda k: PATTERNS[k]["order"]):
    for _i, _d in enumerate(("bull", "bear")):
        _sid = PATTERNS[_k]["ids"][_i]
        if _sid in SHORTS:
            raise ValueError("Strategy Short id used twice: " + _sid)
        SHORTS[_sid] = (_k, _d)
ORDER = list(SHORTS)              # posting order: 1 bull, 1 bear, 2 bull, 2 bear ...
