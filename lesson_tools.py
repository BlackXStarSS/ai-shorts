"""
lesson_tools.py - small helpers shared by the lesson files (lessons_course.py, lessons_part_*.py).
"""

START_HERE = "Start Here: Trading From Zero"
PRICE_ACTION = "Price Action Masterclass"
RISK = "Risk & Trading Psychology"


def _q(i, ask, answer, explain):
    """The four quiz segments for one question (ask, 5 s thinking time, answer, explanation)."""
    return [dict(q=i, stage="ask", say=ask), dict(q=i, stage="think", say=""),
            dict(q=i, stage="answer", say=answer), dict(q=i, stage="explain", say=explain)]
