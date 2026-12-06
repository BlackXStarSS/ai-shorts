"""
candle_patterns.py - collects the candlestick pattern Shorts (topics 061-176) from candle_part_*.py.
Format and rules: candle_tools.py.  Used by make_short.py.
"""
from candle_part_single import PATTERNS as _P1  # noqa: E402  061-084 single candles
from candle_part_two import PATTERNS as _P2  # noqa: E402  085-111 two candles
from candle_part_multi1 import PATTERNS as _P3  # noqa: E402  112-133 three+ candles
from candle_part_multi2 import PATTERNS as _P4  # noqa: E402  134-154 three+ candles
from candle_part_context import PATTERNS as _P5  # noqa: E402  155-176 context and variations
from candle_part_extra import PATTERNS as _P6  # noqa: E402  528+ added later (post after 176)

PATTERNS = {}
for _part in (_P1, _P2, _P3, _P4, _P5, _P6):
    for _k, _v in _part.items():
        if _k in PATTERNS:
            raise ValueError("Candle pattern id used twice: " + _k)
        PATTERNS[_k] = _v
ORDER = sorted(PATTERNS, key=lambda k: PATTERNS[k]["topic"])     # posting order = topic order
