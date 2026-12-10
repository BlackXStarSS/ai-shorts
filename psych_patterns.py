"""All psychology & risk Shorts, in posting order (data: psych_part_1.py, psych_part_2.py)."""
from psych_tools import check_all

try:
    from psych_part_1 import TOPICS as _P1
except ImportError:
    _P1 = []
try:
    from psych_part_2 import TOPICS as _P2
except ImportError:
    _P2 = []

TOPICS = {tp["pid"]: tp for tp in _P1 + _P2}
ORDER = [tp["pid"] for tp in _P1 + _P2]
PROBLEMS = check_all(_P1 + _P2)
