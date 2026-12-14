#!/usr/bin/env python3
"""
make_long.py - builds ONE long-form (16:9, 1920x1080) lesson for the ShinobiMaster Trading Academy.

Pipeline:  lesson script (built in, optional free AI rewrite) -> natural voice per segment ->
           scene-by-scene animated video (charts, cards, risk maths, quiz) -> one MP4 with chapters.

Outputs (folder output_long/):
  long.mp4        the lesson (10-15 minutes)
  thumbnail.jpg   1280x720 thumbnail
  captions.srt    subtitles (also burned into the video)
  metadata.json   title, description with chapters, tags, length, script source

  python make_long.py            make the lesson (LESSON env picks which one)
  python make_long.py save       remember the uploaded lesson in content/registry.json

Every chart is an ILLUSTRATIVE example (generated price data), not a real trade. Example account
numbers in the risk chapter are round teaching numbers, clearly labelled as examples.
"""
import datetime
import hashlib
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import textwrap
import time
import urllib.error
import wave

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.patheffects as pe  # noqa: E402
from matplotlib.patches import Rectangle, FancyBboxPatch  # noqa: E402

import make_short as ms  # noqa: E402  (shared chart builders, voice, AI helper, colours)
import registry  # noqa: E402
import patterns  # noqa: E402  (waypoint pattern charts + big labelled candles)

# ----------------------------------------------------------------- settings
LW, LH, FPS = 1920, 1080, 24
LONG_OUT = os.environ.get("LONG_OUT", "output_long")
CARD = 1.6          # chapter title card at the start of each chapter (s)
THINK = 5.0         # quiz thinking time (s)
MIN_SECONDS = 600   # long lessons must be at least 10 minutes (warning, never padded)
PANEL_BG = "#121a2a"
BG, TEXT, MUTED, ACCENT = ms.BG, ms.TEXT, ms.MUTED, ms.ACCENT
UP, DN = ms.UP, ms.DN
ENTRY_C, STOP_C, TARGET_C, LEVEL = ms.ENTRY_C, ms.STOP_C, ms.TARGET_C, ms.LEVEL
CHANNEL = ms.CHANNEL
SOURCE = {"text": "built-in script"}

# ================================================================ lessons
# A lesson is data: a list of scenes. Scene kinds:
#   cards : heading + bullets that appear one by one   (segs: say, show)
#   chart : animated candles from a make_short builder  (segs: say, phase [, candles, ops, label])
#   risk  : price ladder + position-size maths           (segs: say, stage, rows)
#   quiz  : multiple choice with thinking time            (segs: say, q, stage = ask|think|answer|explain)
#           a question with no chart/ladder shows a big "?" picture instead
#   compare: a table that fills in row by row             (cols, rows; segs: say, rows = rows shown)
#   flow  : boxes joined by arrows, lit up one by one     (nodes; segs: say, upto = box index)
#   pattern: a price chart drawn from waypoints (any chart pattern) - see patterns.py
#   anatomy: a few big labelled candles / OHLC bars        - see patterns.py
# "fixed": True keeps the exact wording (numbers, answers) - the AI never rewrites those scenes.

BR_STEPS = ["Range", "Breakout", "Retest", "Entry", "Stop + 2R target"]

LESSONS = {
    "breakout_retest_masterclass": dict(
        title="Breakout and Retest Masterclass",
        titles=[
            "Breakout and Retest Masterclass: Full Beginner Guide",
            "How to Trade Breakout and Retest: Entry, Stop and Target (Full Lesson)",
            "Breakout and Retest Strategy Explained Step by Step",
        ],
        thumb=("BREAKOUT", "& RETEST", "MASTERCLASS"),
        thumb_tag="FULL LESSON",
        level="Price Action Masterclass - beginner",
        playlist="Price Action Masterclass", track="B", code="B-26", topics=[302],
        thumb_setup="breakout_retest", panel_tag="FULL LESSON\nfrom zero",
        seo_setup="breakout_retest",
        extra_tags=["breakout and retest masterclass", "breakout and retest strategy", "breakout retest",
                    "how to trade breakouts", "trading for beginners full course"],
        hashtags=["#breakoutandretest", "#priceaction", "#tradingforbeginners", "#daytrading"],
        summary=("A complete beginner-friendly lesson on the breakout and retest setup: how to find a clean "
                 "range, what counts as a real breakout, how the retest works, where to enter, where the "
                 "stop goes and how to set a two R target. Includes a bullish and a bearish example, two "
                 "failed setups, position sizing with example numbers, common mistakes and a practice quiz."),
        objectives=["The key terms: range, breakout, retest, confirmation, stop loss and R",
                    "The 5 rules of the setup, in order",
                    "When the setup works well, and when to skip it",
                    "A bullish and a bearish example, candle by candle",
                    "Failed setups and an honest losing trade",
                    "Stop placement, position size and the 2R target",
                    "Common mistakes, plus a 3-question practice quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull",
                 panel_mode="title", segs=[
                     dict(phase=1, say="Most traders lose money on breakouts for one simple reason. They buy the "
                                       "first big candle, and then watch price snap right back against them."),
                     dict(phase=2, say="In this lesson you'll learn a calmer way to trade breakouts. Instead of "
                                       "chasing, you wait for price to come back and prove the level."),
                     dict(phase=3, say="It's called the breakout and retest. By the end of this video you'll know "
                                       "how to find it, where to enter, where your stop goes, and where to take profit."),
                     dict(phase=5, say="We'll start from zero, so even if you've never placed a trade before, "
                                       "you can follow every step."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, the key words, so the rest of the lesson makes sense.",
                     show="Key terms: range, breakout, retest, R"),
                dict(say="Second, the five rules of the setup, in the order they happen on the chart.",
                     show="The 5 rules of the setup"),
                dict(say="Third, when this setup works well, and when you should skip it completely.",
                     show="When to trade it, and when to skip it"),
                dict(say="Then we'll walk through a bullish example and a bearish example, candle by candle.",
                     show="A bullish and a bearish example"),
                dict(say="We'll also look at trades that fail, because every setup loses sometimes, and you "
                         "need to know what that looks like.", show="Failed setups and a losing trade"),
                dict(say="Finally, stop placement, position size, the most common mistakes, and a short quiz "
                         "to test yourself.", show="Risk, mistakes and a practice quiz"),
            ]),
            dict(id="terms", chapter="Key terms", kind="cards", heading="Key terms", page=4, segs=[
                dict(say="Before we look at any charts, let's learn seven words you'll hear in this lesson.", show=None),
                dict(say="A range is a period where price moves sideways between a clear ceiling and a clear "
                         "floor. Buyers and sellers are roughly balanced.",
                     show="RANGE: price moving sideways between a ceiling and a floor"),
                dict(say="The range high is the ceiling, the area price keeps failing to break above. The range "
                         "low is the floor, the area price keeps bouncing up from.",
                     show="RANGE HIGH and LOW: the ceiling and the floor"),
                dict(say="A breakout happens when a candle closes outside the range. Not just a wick poking "
                         "through, but the body of the candle closing beyond the level.",
                     show="BREAKOUT: a candle BODY closes outside the range"),
                dict(say="A retest is when price comes back to the level it just broke, to check whether that "
                         "level will now hold from the other side.",
                     show="RETEST: price comes back to the broken level"),
                dict(say="A confirmation candle rejects the retest and closes back in the breakout direction. "
                         "It's your signal to enter.",
                     show="CONFIRMATION: the candle that rejects the level"),
                dict(say="A stop loss is the price where you accept the idea was wrong, and exit with a small, "
                         "planned loss.", show="STOP LOSS: where you exit if you're wrong"),
                dict(say="And R is the amount you risk on one trade. If you risk one dollar per share, one R is "
                         "one dollar. A two R target means aiming to make twice what you risk.",
                     show="R: the amount you risk. 2R = twice your risk"),
            ]),
            dict(id="rules", chapter="The 5 rules", kind="cards", heading="The 5 rules", segs=[
                dict(say="Now the setup itself. There are five rules, and they always happen in this order.", show=None),
                dict(say="Rule one: find a clean range. You want price bouncing between the same high and the "
                         "same low, with at least two touches on each side. Draw a box around it.",
                     show="1. A clean range, 2+ touches on each side"),
                dict(say="Rule two: wait for a strong breakout. A candle closes beyond the range with a solid "
                         "body. A long wick with a tiny body doesn't count.",
                     show="2. A strong candle BODY closes beyond the range"),
                dict(say="Rule three: wait for the retest. Price pulls back to the level it broke. In a bullish "
                         "setup, the old range high should now act as support. Price can dip into the level, "
                         "but it should not close back inside the range.",
                     show="3. Price retests the broken level, and it holds"),
                dict(say="Rule four: enter on confirmation. When a candle rejects the level and closes back in "
                         "the breakout direction, that's your entry. Long for a bullish breakout, short for a "
                         "bearish one.", show="4. Enter on the confirmation candle"),
                dict(say="Rule five: plan the exit before you enter. Your stop goes just beyond the retest "
                         "wick. Your first target is two times the distance between your entry and your stop.",
                     show="5. Stop beyond the retest wick, target 2R"),
                dict(say="If any rule is missing, there is no trade. That discipline is the whole point of this "
                         "setup.", show="A rule is missing? No trade."),
            ]),
            dict(id="conditions", chapter="When to trade it", kind="cards", heading="When it works best", segs=[
                dict(say="This setup doesn't work on every chart. Here's how to tell a good chart from a bad one.",
                     show=None),
                dict(say="It works best when the range is clear and easy to see. If you have to squint to find "
                         "the levels, other traders can't see them either, and the level won't matter much.",
                     show="✓  Clear, obvious range levels"),
                dict(say="It also helps when the breakout comes with momentum: a big candle that clearly closes "
                         "outside, instead of a slow drift over the line.", show="✓  A breakout with real momentum"),
                dict(say="Many traders also check a higher timeframe. A bullish breakout inside a bigger uptrend "
                         "is often cleaner than one fighting the main trend.", show="✓  The bigger trend agrees"),
                dict(say="Skip it when the range is tiny or messy, with candles overlapping and long wicks in "
                         "both directions. That's chop, and breakouts out of chop fail often.",
                     show="✗  Skip tiny, choppy ranges"),
                dict(say="Be careful right before major news, like an interest rate decision or a jobs report. "
                         "Price can jump through a level and come straight back.",
                     show="✗  Be careful around big news"),
                dict(say="And skip it when the stop would have to be so far away that the trade risks more than "
                         "your plan allows.", show="✗  Skip it if the stop is too far away"),
            ]),
            dict(id="bull", chapter="Bullish example", kind="chart", setup="breakout_retest", dir="bull", segs=[
                dict(phase=1, say="Let's put it all together with a bullish example. Remember, this chart is an "
                                  "illustrative example, not a real trade."),
                dict(phase=1, say="First, the range. Price moves sideways and touches both the high and the low "
                                  "more than once. We mark the range high, because for a bullish breakout, that's "
                                  "the level that matters."),
                dict(phase=2, say="Now the breakout. A strong candle closes clearly above the range high, and the "
                                  "next candles keep going. This is where many traders chase. We don't. We wait."),
                dict(phase=3, say="Price pulls back to the old range high. Look at the retest candle. Its wick "
                                  "dips into the level, but it closes back above. The old ceiling is now acting "
                                  "as a floor."),
                dict(phase=4, say="Next comes confirmation. This candle closes higher, away from the level. "
                                  "That's our signal, and we enter long at its close."),
                dict(phase=5, say="Before anything else, we set the exit. The stop goes just below the retest "
                                  "candle's low. If price gets back there, the breakout has failed, and we want out."),
                dict(phase=5, say="The target is two R. We measure the distance from the entry down to the stop, "
                                  "double it, and place the target that far above the entry."),
                dict(phase=6, say="In this example, price follows through and reaches the target. The trade made "
                                  "two times what was risked. But not every trade ends like this, and we'll look "
                                  "at the losing ones shortly."),
            ]),
            dict(id="bear", chapter="Bearish example", kind="chart", setup="breakout_retest", dir="bear", segs=[
                dict(phase=1, say="Now the same setup in the other direction: a bearish example. Everything is "
                                  "simply flipped upside down."),
                dict(phase=1, say="Again we start with a clean range, and this time we focus on the range low, "
                                  "the floor."),
                dict(phase=2, say="A strong candle closes below the range low. The floor has broken. Instead of "
                                  "selling right away, we wait for the retest."),
                dict(phase=3, say="Price bounces back up to the old range low. The retest candle pokes into the "
                                  "level, but closes back below it. The old floor is now acting as a ceiling."),
                dict(phase=4, say="The confirmation candle closes lower, away from the level, and we enter short."),
                dict(phase=5, say="The stop goes just above the retest candle's high, and the target is two R "
                                  "below the entry."),
                dict(phase=6, say="Price continues lower and reaches the target. Same rules, same discipline, "
                                  "just in the other direction."),
            ]),
            dict(id="fakeout", chapter="A failed breakout", kind="chart", setup="fakeout", dir="bear",
                 panel=["Range", "Close above the high", "Falls back inside", "No retest held = no trade"], segs=[
                     dict(phase=1, say="Now the part most lessons skip: setups that fail. Here is a range, and a "
                                       "breakout that looks exciting at first."),
                     dict(phase=2, say="A candle closes above the range high. A trader who chases buys right here."),
                     dict(phase=3, say="But look what happens next. Price can't stay above the level. Instead of "
                                       "a retest that holds, the candles fall back inside the range."),
                     dict(phase=3, candles=6, ops=3, step=3, label="WHAT HAPPENED NEXT",
                          say="Anyone who bought that breakout is now losing, and price runs all the way back "
                              "across the range. The retest never held, so our rules never gave an entry. "
                              "We simply stayed out."),
                     dict(phase=3, candles=6, ops=3, step=4, label="WHAT HAPPENED NEXT",
                          say="This is why we wait for the retest. It costs a little speed, but it filters out "
                              "many of these traps."),
                 ]),
            dict(id="loss", chapter="A losing trade", kind="chart", setup="breakout_retest", dir="bull", fail=True,
                 segs=[
                     dict(phase=1, say="Even when every rule is followed, a trade can still lose. Let's look at one "
                                       "honestly."),
                     dict(phase=2, say="A clean range, and a strong breakout candle closing above the range high."),
                     dict(phase=3, say="Price pulls back, and the retest holds. The candle closes back above the level."),
                     dict(phase=4, say="A confirmation candle closes higher, so we enter long, exactly by the rules."),
                     dict(phase=5, say="The stop goes just below the retest low, and the target at two R."),
                     dict(phase=6, say="This time, price turns around and falls through our stop. The trade loses "
                                       "one R. No hoping, and no moving the stop."),
                     dict(phase=6, say="This is normal. No setup wins every time. The goal is to keep every loss "
                                       "small and planned, so the winners can do the heavy lifting."),
                 ]),
            dict(id="risk", chapter="Risk and position size", kind="risk", fixed=True,
                 rows=["Example account: $10,000", "Risk per trade: 1% = $100", "Entry: $100.00",
                       "Stop: $99.00", "Risk per share: $1.00 = 1R", "Size: $100 ÷ $1.00 = 100 shares",
                       "Target 2R: $102.00 → +$200", "Stopped out: −$100 (−1R)",
                       "Break-even win rate at 2R: about 1 in 3"],
                 segs=[
                     dict(stage=0, rows=0, say="Let's talk about risk, because this is what keeps you in the game. "
                                               "We'll use simple example numbers only, to show the math."),
                     dict(stage=0, rows=2, say="Say you have an example account of ten thousand dollars, and your "
                                               "rule is to risk one percent per trade. That's one hundred dollars."),
                     dict(stage=1, rows=3, say="You plan to buy at one hundred dollars."),
                     dict(stage=2, rows=5, say="The retest low is just above ninety nine dollars, so your stop goes "
                                               "at ninety nine. That's a risk of one dollar per share, and that one "
                                               "dollar is your one R."),
                     dict(stage=3, rows=6, say="To find your position size, divide the dollars you're willing to "
                                               "lose by the risk per share. One hundred dollars divided by one "
                                               "dollar is one hundred shares."),
                     dict(stage=4, rows=8, say="Your two R target is two dollars above the entry, at one hundred "
                                               "and two. If it's hit, this example trade makes two hundred dollars. "
                                               "If the stop is hit, it loses one hundred."),
                     dict(stage=4, rows=9, say="Here's why two R matters. If you win one trade and lose two, you're "
                                               "back to break even. So with a two R target, you need to be right "
                                               "only about one time in three just to break even, before fees and "
                                               "slippage."),
                     dict(stage=4, rows=9, say="Notice the size came from the stop, not the other way around. "
                                               "Decide where you're wrong first, then size the trade so being "
                                               "wrong only costs what your plan allows."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", page=6, segs=[
                dict(say="Here are the mistakes that trip up most beginners with this setup.", show=None),
                dict(say="Chasing the breakout candle. If you buy the big candle, your stop has to be far away, and "
                         "you have no proof the level will hold.", show="1. Chasing the breakout candle"),
                dict(say="Counting a wick as a breakout. A wick through the level is not a close. Wait for the "
                         "candle body to close beyond it.", show="2. Treating a wick as a breakout"),
                dict(say="Entering before the retest confirms. Price touching the level is not enough. Wait for "
                         "the candle that rejects it.", show="3. Entering before confirmation"),
                dict(say="Moving the stop when price gets close to it. The stop is your plan. Moving it turns a "
                         "small loss into a big one.", show="4. Moving the stop"),
                dict(say="Trading every range. Tiny, choppy ranges produce a lot of fake breakouts, so be picky.",
                     show="5. Trading tiny, choppy ranges"),
                dict(say="And risking too much. Even a great setup loses sometimes, so keep each loss small "
                         "enough that a losing streak doesn't hurt your account.",
                     show="6. Risking too much per trade"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price just broke out above the range high with strong candles. What should you do?",
                          options=["Buy right now", "Wait for a retest of the range high",
                                   "Sell, it went up too far"], answer=1,
                          chart=dict(setup="breakout_retest", dir="bull", phase=2)),
                     dict(text="You're entering long on the confirmation candle. Where does the stop go?",
                          options=["Just below the retest candle's low", "Right under your entry price",
                                   "At the bottom of the range"], answer=0,
                          chart=dict(setup="breakout_retest", dir="bull", phase=4)),
                     dict(text="Entry is $100 and the stop is $99. Where is the 2R target?",
                          options=["$101", "$102", "$104"], answer=1, ladder=True),
                 ],
                 segs=[
                     dict(q=0, stage="ask", say="Time for a quick quiz. Question one. Price just broke out above "
                                                "the range high with strong candles. What should you do? A, buy "
                                                "right now. B, wait for a retest of the range high. Or C, sell, "
                                                "because it went up too far."),
                     dict(q=0, stage="think", say=""),
                     dict(q=0, stage="answer", say="The answer is B. Wait for the retest."),
                     dict(q=0, stage="explain", say="Buying right away means chasing, with no proof the level will "
                                                    "hold. Selling fights the breakout. The setup only gives an "
                                                    "entry after the retest holds."),
                     dict(q=1, stage="ask", say="Question two. You're entering long on the confirmation candle. "
                                                "Where does your stop go? A, just below the retest candle's low. "
                                                "B, right under your entry price. Or C, at the bottom of the range."),
                     dict(q=1, stage="think", say=""),
                     dict(q=1, stage="answer", say="The answer is A."),
                     dict(q=1, stage="explain", say="Just below the retest low is where the idea is proven wrong. "
                                                    "Right under the entry is so tight that normal wiggles will stop "
                                                    "you out. The bottom of the range is much further away, so the "
                                                    "position would have to be smaller for the same risk."),
                     dict(q=2, stage="ask", say="Question three. Your entry is one hundred, and your stop is ninety "
                                                "nine. Where is the two R target? A, one hundred and one. B, one "
                                                "hundred and two. Or C, one hundred and four."),
                     dict(q=2, stage="think", say=""),
                     dict(q=2, stage="answer", say="The answer is B, one hundred and two."),
                     dict(q=2, stage="explain", say="The risk is one point, from one hundred down to ninety nine. "
                                                    "Two R is twice that, so two points above the entry, which is "
                                                    "one hundred and two."),
                 ]),
            dict(id="summary", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap the whole setup in one minute.", show=None),
                dict(say="Find a clean range, with a clear high and a clear low.", show="1. A clean range"),
                dict(say="Wait for a strong candle body to close beyond the range.", show="2. A strong body close beyond"),
                dict(say="Let price come back, retest the level, and hold.", show="3. The retest holds"),
                dict(say="Enter on the confirmation candle, in the breakout direction.",
                     show="4. Enter on confirmation"),
                dict(say="Put your stop just beyond the retest wick, and aim for two R.",
                     show="5. Stop beyond the retest wick, target 2R"),
                dict(say="And size every trade so a loss stays small and planned. If any rule is missing, skip it.",
                     show="Small, planned risk. A rule missing = no trade."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", fixed=True, segs=[
                dict(say="Your homework: open a chart, go back in time, and find ten breakout and retest setups. "
                         "Mark the range, the breakout, the retest, the entry, the stop and the target. Practice "
                         "on old charts or a demo account before risking real money.",
                     show="Homework: find 10 setups on past charts"),
                dict(say="In the next lesson, we'll go deeper into fake breakouts, and how to tell them apart "
                         "from real ones.", show="Next: fake breakouts vs real breakouts"),
                dict(say="This video is education only, not financial advice. Trading involves risk of loss. The "
                         "charts are illustrative examples, not real trades, and the script and voice were made "
                         "with AI.", show="Education only. Not financial advice."),
                dict(say="If this helped, subscribe, and check the playlist for the next lesson. Thanks for watching.",
                     show="Subscribe for the next lesson"),
            ]),
        ],
    ),
}
from lessons_course import COURSE_LESSONS  # noqa: E402  (Start Here + Price Action course lessons)

LESSONS.update(COURSE_LESSONS)


def _code_key(lid):
    c = LESSONS[lid].get("code", "Z-999")
    return (c[0], int(c.split("-")[1]))


LESSON_ORDER = sorted(LESSONS, key=_code_key)
# Mixed weekly order for the 3 PM lesson (weekday in Indianapolis time):
#   A = Start Here and beginner-to-advanced theory (Mon, Wed, Fri)
#   B = price action and strategies                (Tue, Thu, Sat)
#   C = risk, psychology and testing               (Sun)
# If today's track has no new lesson ready, another track's next lesson is used.
TRACK_BY_DAY = ["A", "B", "A", "B", "A", "B", "C"]
TRACK_NAMES = {"A": "Start Here / theory", "B": "Price action & strategies", "C": "Risk & psychology"}


# ================================================================ helpers
def fmt_ts(sec):
    sec = int(sec)
    h, m, s = sec // 3600, (sec % 3600) // 60, sec % 60
    return (str(h) + ":" + str(m).zfill(2) if h else str(m)) + ":" + str(s).zfill(2)


def srt_ts(sec):
    ms_ = int(round(sec * 1000))
    h, ms_ = divmod(ms_, 3600000)
    m, ms_ = divmod(ms_, 60000)
    s, ms_ = divmod(ms_, 1000)
    return str(h).zfill(2) + ":" + str(m).zfill(2) + ":" + str(s).zfill(2) + "," + str(ms_).zfill(3)


def words(text):
    return len(text.split())


def estimate_seconds(lesson, wps=2.75):
    """Rough length before rendering: speech + sentence gaps + chapter cards + quiz thinking time."""
    t = 0.0
    for sc in lesson["scenes"]:
        t += CARD
        for sg in sc["segs"]:
            t += THINK if sg.get("stage") == "think" else words(sg["say"]) / wps + ms.GAP
    return t


def trade_levels(D):
    lv = {}
    for o in D["ops"]:
        if o["kind"] != "hline":
            continue
        lab = o.get("label")
        if isinstance(lab, str):
            if lab in ("ENTRY", "STOP"):
                lv[lab.lower()] = (o["y"], o["x0"])
            elif lab.startswith("TARGET"):
                lv["target"] = (o["y"], o["x0"])
        elif isinstance(lab, tuple) and lab[0].startswith("RANGE"):
            lv["level"] = (o["y"], o["x0"])
    return lv


def validate_chart(D, setup_id, direction, fail):
    """Trading-accuracy checks (PDF section 11). Returns a list of problems (empty = valid)."""
    bad = []
    C, bull = D["C"], direction == "bull"
    sgn = 1 if bull else -1
    lv = trade_levels(D)
    if setup_id == "breakout_retest":
        if not all(k in lv for k in ("entry", "stop", "target", "level")):
            return ["missing levels"]
        e, s_, t = lv["entry"][0], lv["stop"][0], lv["target"][0]
        if not (sgn * (e - s_) > 0 and sgn * (t - e) > 0):
            bad.append("stop/target on the wrong side")
        if abs(abs(t - e) - 2 * abs(e - s_)) > 1e-6 * max(1.0, abs(e)):
            bad.append("target is not 2R")
        i_en = int(round(lv["entry"][1] + 0.4))
        level = lv["level"][0]
        closes = C[:i_en, 3]
        if not np.any(sgn * (closes - level) > 0):
            bad.append("no candle closed beyond the range")
        after = C[i_en + 1:]
        if fail:
            if not np.any(sgn * (s_ - (after[:, 2] if bull else after[:, 1])) >= 0):
                bad.append("losing example never reaches the stop")
        else:
            if not np.any(sgn * ((after[:, 1] if bull else after[:, 2]) - t) >= -1e-9):
                bad.append("winning example never reaches the target")
            if np.any(sgn * (s_ - (after[:, 2] if bull else after[:, 1])) >= 0):
                bad.append("winning example touches the stop first")
    elif setup_id == "fakeout":
        level = lv.get("level", (None,))[0]
        if level is None:
            return ["missing level"]
        # bear-mirrored fakeout = fake breakout ABOVE the range high that falls back inside
        out = -sgn
        if not np.any(out * (C[:, 3] - level) > 0):
            bad.append("no close beyond the range")
        if fail:
            # losing example: price must still close back inside first; it may leave again later (that's the loss)
            first_out = next((i for i in range(len(C)) if out * (C[i, 3] - level) > 0), None)
            if first_out is None or not np.any(out * (C[first_out + 1:, 3] - level) < 0):
                bad.append("price never closed back inside")
        elif not out * (C[-1, 3] - level) < 0:
            bad.append("price did not fall back inside")
    return bad


def chart_for(setup_id, direction, fail, seed):
    """Build a validated chart; tries new seeds until every rule check passes."""
    setup = ms.SETUPS[setup_id]
    for k in range(40):
        D = ms.make_chart_data(setup, np.random.default_rng(seed + k), direction, fail=fail)
        if not validate_chart(D, setup_id, direction, fail):
            rv = list(D["reveal"])
            rv[5] = rv[4]          # lesson pacing: draw stop+target first, then play the outcome
            D["reveal"] = rv
            return D
    raise RuntimeError("Could not build a valid " + setup_id + " example - refusing to teach a wrong chart.")


# ================================================================ optional AI rewrite
PAIRS = [("above", "below"), ("long", "short"), ("bullish", "bearish"), ("higher", "lower"),
         ("ceiling", "floor"), ("buy", "sell")]


NUMBER_WORDS = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "hundred",
                "thousand", "percent", "twice", "double"]


def _facts_ok(orig, new):
    o, n = orig.lower(), new.lower()
    for num in re.findall(r"\d+", o):
        if num not in n:
            return False
    for w_ in NUMBER_WORDS:           # spoken numbers ("two R", "one percent") must survive too
        if re.search(r"\b" + w_ + r"\b", o) and not re.search(r"\b" + w_ + r"\b", n):
            return False
    for a, b in PAIRS:
        for x, y in ((a, b), (b, a)):
            if re.search(r"\b" + x + r"\b", o) and not re.search(r"\b" + y + r"\b", o) \
                    and re.search(r"\b" + y + r"\b", n):
                return False
    return True


def ai_rewrite(lesson):
    """Rewrites the narration of each scene with the free AI, keeping every fact. Fixed scenes
    (numbers, quiz answers, disclaimer) are never rewritten. Any problem -> built-in text."""
    key = (os.environ.get("AI_API_KEY") or "").strip()
    if not key or (os.environ.get("LONG_AI") or "1").strip().lower() in ("0", "no", "off", "false"):
        return 0, 0
    base = ((os.environ.get("AI_BASE_URL") or "").strip() or ms.AI_DEFAULT_BASE).rstrip("/")
    model = (os.environ.get("AI_MODEL") or "").strip() or ms.AI_DEFAULT_MODEL
    done = tried = 0
    for sc in lesson["scenes"]:
        if sc.get("fixed"):
            continue
        lines = [sg["say"] for sg in sc["segs"]]
        tried += 1
        prompt = ("Rewrite each line of this narration from a YouTube trading lesson (chapter: " + sc["chapter"] +
                  "). Keep EVERY fact, number, direction word and the order exactly the same; only change the "
                  "wording so it sounds fresh and natural when spoken. Each new line must be about the same "
                  "length as the original. Plain spoken English for beginners, no hype, no profit promises.\n"
                  "Return ONLY a JSON object: {\"lines\": [one string per original line]}.\n\n" +
                  json.dumps(lines, indent=1))
        for attempt in range(2):
            try:
                txt = ms._chat(base, key, model, prompt)
                data = json.loads(re.search(r"\{.*\}", txt, re.S).group(0))
                new = [re.sub(r"\s+", " ", str(x)).strip() for x in data["lines"]]
                if len(new) != len(lines):
                    raise ValueError("wrong number of lines")
                for a, b in zip(lines, new):
                    if not 0.6 * words(a) <= words(b) <= 1.5 * words(a) + 3:
                        raise ValueError("a line changed length too much")
                    if ms.BANNED.search(b) or "{" in b or not _facts_ok(a, b):
                        raise ValueError("a line changed the facts or broke the content rules")
                if not 0.85 <= sum(map(words, new)) / max(1, sum(map(words, lines))) <= 1.25:
                    raise ValueError("chapter length changed too much")
                for sg, b in zip(sc["segs"], new):
                    sg["say"] = b
                done += 1
                break
            except urllib.error.HTTPError as e:
                wait = 20
                try:
                    wait = int(float(e.headers.get("retry-after") or 20)) + 1
                except Exception:
                    pass
                print("AI rewrite (" + sc["id"] + ") HTTP", e.code, "- waiting", wait, "s")
                if e.code in (400, 401, 403, 404):
                    return done, tried
                time.sleep(min(wait, 60))
            except Exception as e:
                print("AI rewrite (" + sc["id"] + ") attempt", attempt + 1, "failed:", e)
        time.sleep(6)      # the free tier counts tokens per minute; space the calls out
    return done, tried


# ================================================================ drawing
def _default_steps(setup_id):
    """Panel steps for a chart scene with no panel list: taken from that setup's own step labels."""
    if setup_id == "breakout_retest":
        return BR_STEPS
    labels = ms.SETUPS[setup_id]["labels"]
    out = []
    for k in range(1, 6):
        lab = labels.get(k)
        if lab is None:
            continue
        if isinstance(lab, tuple):
            lab = tuple(re.sub(r"^\d+\s+", "", x).title() for x in lab)
        else:
            lab = re.sub(r"^\d+\s+", "", lab).title()
        out.append(lab)
    return out or BR_STEPS


def esc(t):
    """Matplotlib treats a pair of $ signs as maths; escape them so prices show as text."""
    return t.replace("$", r"\$")


def _pick(t, bull):
    return t if isinstance(t, str) else (t[0] if bull else t[1])


def draw_ladder(ax, stage, numbers=True):
    """Price ladder for the risk chapter and the maths quiz question (example numbers)."""
    ax.cla()
    ax.set_facecolor(BG)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
    ax.set_xlim(0, 10)
    ax.set_ylim(98.4, 102.7)
    ax.grid(True, color=ms.GRID, lw=1.2, axis="y")
    tag = dict(fontsize=26, fontweight="bold", va="center", ha="left")

    def line(y, c, text, dashed=False):
        ax.hlines(y, 0.6, 6.4, colors=c, lw=4, linestyles="--" if dashed else "-")
        ax.text(6.7, y, esc(text), color=c, **tag)

    if stage >= 1:
        line(100, ENTRY_C, "ENTRY  $100" if numbers else "ENTRY")
    if stage >= 2:
        ax.fill_between([0.6, 6.4], 99, 100, color=STOP_C, alpha=0.18)
        line(99, STOP_C, "STOP  $99  (−1R)" if numbers else "STOP  (−1R)")
        ax.annotate("", xy=(1.4, 99.05), xytext=(1.4, 99.95),
                    arrowprops=dict(arrowstyle="<->", color=STOP_C, lw=3))
        ax.text(1.65, 99.5, esc("1R = $1") if numbers else "1R", color=STOP_C, fontsize=24, fontweight="bold", va="center")
    if stage >= 3:
        line(101, TARGET_C, "1R  $101" if numbers else "1R", dashed=True)
    if stage >= 4:
        ax.fill_between([0.6, 6.4], 100, 102, color=TARGET_C, alpha=0.12)
        line(102, TARGET_C, "TARGET  $102  (+2R)" if numbers else "TARGET  (+2R)")
        ax.annotate("", xy=(3.6, 101.95), xytext=(3.6, 100.05),
                    arrowprops=dict(arrowstyle="<->", color=TARGET_C, lw=3))
        ax.text(3.85, 101.5, esc("2R = $2") if numbers else "2R", color=TARGET_C, fontsize=24, fontweight="bold",
                va="center", bbox=dict(boxstyle="round,pad=0.2", fc=BG, ec="none", alpha=0.9))
    ax.text(0.98, 0.015, "Example numbers only", transform=ax.transAxes, color=MUTED, fontsize=18,
            ha="right", va="bottom")


class LongCanvas:
    """The 1920x1080 frame: header, chart or cards, side panel, captions, progress bar, disclaimer."""

    def __init__(self, lesson):
        self.fig = fig = plt.figure(figsize=(LW / 100, LH / 100), dpi=100, facecolor=BG)
        self.lesson = lesson
        self.ax = fig.add_axes([0.025, 0.215, 0.625, 0.69])
        self.panel = fig.add_axes([0.67, 0.215, 0.31, 0.69])
        self.full = fig.add_axes([0.06, 0.205, 0.88, 0.70])
        for a in (self.panel, self.full):
            a.set_axis_off()
        stroke = [pe.withStroke(linewidth=7, foreground="black")]
        self.h_chap = fig.text(0.025, 0.955, "", color=ACCENT, fontsize=30, fontweight="bold", va="center")
        self.h_title = fig.text(0.934, 0.955, lesson["title"].upper(), color=MUTED, fontsize=20, fontweight="bold",
                                va="center", ha="right")
        self._head_size = {}
        ms.add_watermark(fig, 1 - (24 + 76) / LW, 0.952 - 38 / LH, 76)   # top-right, next to the lesson title
        self.cap = fig.text(0.5, 0.115, "", color=TEXT, fontsize=36, fontweight="bold", ha="center",
                            va="center", linespacing=1.2, path_effects=stroke)
        fig.text(0.015, 0.028, "Education only - not financial advice  ·  Charts are illustrative examples",
                 color=MUTED, fontsize=15, va="center")
        if CHANNEL:
            fig.text(0.985, 0.028, CHANNEL, color=TEXT, fontsize=17, fontweight="bold", va="center", ha="right")
        fig.add_artist(Rectangle((0, 0), 1, 0.008, transform=fig.transFigure, color="#1f2937", zorder=1))
        self.bar = Rectangle((0, 0), 0, 0.008, transform=fig.transFigure, color=ACCENT, zorder=2)
        fig.add_artist(self.bar)
        self.card = plt.figure(figsize=(LW / 100, LH / 100), dpi=100, facecolor=BG)

    # ----- side panel helpers
    def _panel_box(self):
        p = self.panel
        p.cla(); p.set_axis_off(); p.set_xlim(0, 1); p.set_ylim(0, 1)
        p.add_patch(FancyBboxPatch((0.0, 0.0), 1.0, 1.0, boxstyle="round,pad=0,rounding_size=0.03",
                                   fc=PANEL_BG, ec="#273349", lw=2, transform=p.transAxes))
        return p

    def _steps(self, steps, cur):
        p = self._panel_box()
        p.text(0.07, 0.92, "THE STEPS", color=MUTED, fontsize=22, fontweight="bold", va="center")
        y = 0.80
        for i, s_ in enumerate(steps):
            if i < cur:
                mark, col, w = "✓", TARGET_C, "bold"
            elif i == cur:
                mark, col, w = "▶", ACCENT, "bold"
            else:
                mark, col, w = "•", MUTED, "normal"
            txt = "\n".join(textwrap.wrap(s_, 18))
            p.text(0.07, y, mark, color=col, fontsize=28, fontweight="bold", va="top")
            p.text(0.19, y, esc(txt), color=TEXT if i <= cur else MUTED, fontsize=28, fontweight=w, va="top",
                   linespacing=1.15)
            y -= 0.075 * (txt.count("\n") + 1) + 0.06

    def _title_panel(self):
        p = self._panel_box()
        p.text(0.5, 0.62, "\n".join(self.lesson["thumb"]), color=TEXT, fontsize=44, fontweight="bold",
               ha="center", va="center", linespacing=1.15)
        p.text(0.5, 0.25, self.lesson.get("panel_tag", "FULL LESSON\nfrom zero"), color=ACCENT, fontsize=28,
               fontweight="bold", ha="center", va="center", linespacing=1.2)

    # ----- scene painters
    def paint(self, scene, st, caption, prog):
        kind = st[0]
        bull = scene.get("dir", "bull") == "bull"
        chart_kind = kind in ("chart", "risk", "quiz") or (kind == "pattern" and bool(scene.get("panel")))
        self.ax.set_visible(chart_kind)
        self.panel.set_visible(chart_kind)
        self.full.set_visible(not chart_kind)
        if kind == "chart":
            _, k, ops, label, step = st
            ms.draw_chart(self.ax, scene["_D"], k, ops, label)
            if scene.get("panel_mode") == "title":
                self._title_panel()
            else:
                steps = scene.get("panel") or _default_steps(scene["setup"])
                self._steps([_pick(x, bull) for x in steps], step)
        elif kind == "cards":
            self._cards(scene, st)
        elif kind == "compare":
            self._compare(scene, st)
        elif kind == "pattern":
            _, k, ph, style, agg, label, step = st
            target = self.ax if chart_kind else self.full
            lab = label or (scene.get("heading") if not chart_kind else None)
            patterns.draw(target, scene["_P"], k, ph, style, agg, lab, scene)
            if chart_kind:
                self._steps([_pick(x, bull) for x in scene["panel"]], step)
        elif kind == "anatomy":
            _, upto, tags = st
            patterns.draw_anatomy(self.full, scene, upto, list(tags), scene.get("heading"))
        elif kind == "flow":
            self._flow(scene, st)
        elif kind == "risk":
            _, stage, nrows = st
            draw_ladder(self.ax, stage)
            p = self._panel_box()
            p.text(0.07, 0.93, "EXAMPLE NUMBERS ONLY", color=ACCENT, fontsize=22, fontweight="bold", va="center")
            y = 0.85
            for j, r_ in enumerate(scene["rows"][:nrows]):
                txt = "\n".join(textwrap.wrap(r_, 30))
                last = j == nrows - 1
                p.text(0.07, y, esc(txt), color=ACCENT if last else TEXT, fontsize=21, fontweight="bold",
                       va="top", linespacing=1.15)
                y -= 0.056 * (txt.count("\n") + 1) + 0.024
        elif kind == "quiz":
            self._quiz(scene, st)
        head = str(scene["_n"]) + ".  " + scene["chapter"].upper()
        if head not in self._head_size:          # measured once per chapter name
            rend = self.fig.canvas.get_renderer()
            limit = self.h_title.get_window_extent(renderer=rend).x0 - 30
            size = 30
            self.h_chap.set_text(head)
            while size > 18:
                self.h_chap.set_fontsize(size)
                if self.h_chap.get_window_extent(renderer=rend).x1 <= limit:
                    break
                size -= 1
            self._head_size[head] = size
        self.h_chap.set_fontsize(self._head_size[head])
        self.h_chap.set_text(head)
        self.cap.set_text(esc("\n".join(textwrap.wrap(caption, 62)[:2])))
        self.bar.set_width(prog)

    def _cards(self, scene, st):
        _, upto = st
        f = self.full
        f.cla(); f.set_axis_off(); f.set_xlim(0, 1); f.set_ylim(0, 1)
        f.text(0.0, 0.95, scene["heading"].upper(), color=ACCENT, fontsize=50, fontweight="bold", va="center")
        f.hlines(0.875, 0.0, 0.12, colors=ACCENT, lw=6)
        shown = [i for i, sg in enumerate(scene["segs"][:upto + 1]) if sg.get("show")]
        page = scene.get("page", 7)
        if shown:
            first = (len(shown) - 1) // page * page
            shown = shown[first:]
        y = 0.78
        for i in shown:
            txt = "\n".join(textwrap.wrap(scene["segs"][i]["show"], 58))
            cur = i == upto
            f.text(0.0, y, esc(txt), color=ACCENT if cur else TEXT, fontsize=40, fontweight="bold" if cur else "normal",
                   va="top", linespacing=1.2, alpha=1.0 if cur else 0.85)
            y -= 0.088 * (txt.count("\n") + 1) + 0.035

    def _heading(self, f, text):
        f.cla(); f.set_axis_off(); f.set_xlim(0, 1); f.set_ylim(0, 1)
        f.text(0.0, 0.95, esc(text.upper()), color=ACCENT, fontsize=50, fontweight="bold", va="center")
        f.hlines(0.875, 0.0, 0.12, colors=ACCENT, lw=6)

    def _compare(self, scene, st):
        """Table that fills in row by row; the newest row is highlighted."""
        _, nrows = st
        f = self.full
        self._heading(f, scene["heading"])
        cols, rows = scene["cols"], scene["rows"]
        ncol = len(cols)
        lab_w = 0.24 if ncol <= 3 else 0.20
        val_w = (1.0 - lab_w) / (ncol - 1)
        xs = [0.0, lab_w] + [lab_w + val_w * k for k in range(1, ncol - 1)]
        widths = [lab_w] + [val_w] * (ncol - 1)
        fs = 29 if ncol <= 3 else 25
        top, rh = 0.81, min(0.13, 0.80 / (len(rows) + 1))

        def wrap(t, w, bold=False):
            return "\n".join(textwrap.wrap(t, max(8, int(w * 1690 / (fs * (0.82 if bold else 0.74)))))[:2])

        f.add_patch(Rectangle((0, top - rh), 1.0, rh, color="#1d2a44", zorder=1))
        for k, c in enumerate(cols):
            if c:
                f.text(xs[k] + 0.012, top - rh / 2, esc(c.upper()), color=ACCENT, fontsize=fs + 1,
                       fontweight="bold", va="center", zorder=3)
        for r in range(min(nrows, len(rows))):
            y = top - rh * (r + 2)
            cur = r == nrows - 1
            f.add_patch(Rectangle((0, y), 1.0, rh, color=("#2a3550" if cur else (PANEL_BG if r % 2 else BG)),
                                  zorder=1))
            for k, val in enumerate(rows[r]):
                bold = cur or k == 0
                f.text(xs[k] + 0.012, y + rh / 2, esc(wrap(val, widths[k] - 0.025, bold)),
                       color=(TEXT if k else (ACCENT if cur else MUTED)), fontsize=fs,
                       fontweight="bold" if bold else "normal", va="center", linespacing=1.0, zorder=3)
        f.hlines([top - rh * (r + 1) for r in range(min(nrows, len(rows)) + 1)], 0, 1, colors="#273349", lw=1.5)

    def _flow(self, scene, st):
        """Boxes joined by arrows; boxes appear one by one and the current one is highlighted."""
        _, upto, note = st
        f = self.full
        self._heading(f, scene["heading"])
        nodes = scene["nodes"]
        n = len(nodes)
        gap = 0.045
        w = (1.0 - gap * (n - 1)) / n
        y0, h = 0.34, 0.40
        for i, (title, sub) in enumerate(nodes):
            if i > upto:
                break
            x = i * (w + gap)
            cur = i == upto
            f.add_patch(FancyBboxPatch((x, y0), w, h, boxstyle="round,pad=0,rounding_size=0.02",
                                       fc="#2a3550" if cur else PANEL_BG, ec=ACCENT if cur else "#273349",
                                       lw=4 if cur else 2, zorder=2))
            tt = "\n".join(textwrap.wrap(title.upper(), 10 if n <= 4 else 9))
            f.text(x + w / 2, y0 + h * 0.70, esc(tt), color=ACCENT if cur else TEXT, fontsize=34 if n <= 4 else 31,
                   fontweight="bold", ha="center", va="center", linespacing=1.05, zorder=3)
            st_ = "\n".join(textwrap.wrap(sub, 15 if n <= 4 else 13))
            f.text(x + w / 2, y0 + h * 0.30, esc(st_), color=TEXT, fontsize=29 if n <= 4 else 26,
                   ha="center", va="center", linespacing=1.1, zorder=3)
            if i > 0:
                f.annotate("", xy=(x - 0.006, y0 + h / 2), xytext=(x - gap + 0.006, y0 + h / 2),
                           arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=4, mutation_scale=34), zorder=4)
        if note:
            f.text(0.5, 0.17, esc("\n".join(textwrap.wrap(note, 60)[:2])), color=ACCENT, fontsize=38,
                   fontweight="bold", ha="center", va="center", linespacing=1.15)

    def _quiz_picture(self, q, stage):
        ax = self.ax
        ax.cla(); ax.set_axis_off(); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
        reveal = stage in ("answer", "explain")
        ax.add_patch(FancyBboxPatch((0.08, 0.1), 0.84, 0.8, boxstyle="round,pad=0,rounding_size=0.04",
                                    fc=PANEL_BG, ec="#273349", lw=2))
        if reveal:
            ax.text(0.5, 0.62, "ABC"[q["answer"]], color=TARGET_C, fontsize=230, fontweight="bold",
                    ha="center", va="center")
            ans = "\n".join(textwrap.wrap(q["options"][q["answer"]], 30)[:2])
            ax.text(0.5, 0.25, esc(ans), color=TEXT, fontsize=34, fontweight="bold", ha="center", va="center",
                    linespacing=1.15)
        else:
            ax.text(0.5, 0.56, "?", color=ACCENT, fontsize=300, fontweight="bold", ha="center", va="center")
            ax.text(0.5, 0.2, esc(q.get("tag", "YOUR CALL")), color=MUTED, fontsize=30, fontweight="bold",
                    ha="center", va="center")

    def _quiz(self, scene, st):
        _, qi, stage, count = st
        q = scene["questions"][qi]
        if q.get("ladder"):
            draw_ladder(self.ax, 2 if stage in ("ask", "think") else 4, numbers=True)
            if stage in ("ask", "think"):
                self.ax.text(6.7, 102, "TARGET  ?", color=TARGET_C, fontsize=26, fontweight="bold", va="center")
        elif q.get("pattern"):
            qp, D = q["pattern"], scene["_Q"][qi]
            rv = stage in ("answer", "explain")
            k = int(qp.get("reveal_upto" if rv else "upto", D["n"]))
            ph = int(qp.get("reveal_phase" if rv else "phase", 1))
            patterns.draw(self.ax, D, k, ph, qp.get("style", "candles"), 1, None, qp)
        elif not q.get("chart"):
            self._quiz_picture(q, stage)
        else:
            D = scene["_Q"][qi]
            ph = q["chart"]["phase"]
            ms.draw_chart(self.ax, D, D["reveal"][ph], ph, None)
        p = self._panel_box()
        p.text(0.07, 0.93, "QUESTION " + str(qi + 1) + " OF " + str(len(scene["questions"])), color=ACCENT,
               fontsize=22, fontweight="bold", va="center")
        qt = "\n".join(textwrap.wrap(q["text"], 24))
        p.text(0.07, 0.85, esc(qt), color=TEXT, fontsize=27, fontweight="bold", va="top", linespacing=1.15)
        y = 0.85 - 0.068 * (qt.count("\n") + 1) - 0.06
        reveal = stage in ("answer", "explain")
        for i, opt in enumerate(q["options"]):
            ok = i == q["answer"]
            col = TARGET_C if (reveal and ok) else (MUTED if reveal else TEXT)
            mark = "✓ " if (reveal and ok) else ""
            txt = "\n".join(textwrap.wrap(mark + "ABC"[i] + ")  " + opt, 26))
            p.text(0.07, y, esc(txt), color=col, fontsize=25, fontweight="bold", va="top", linespacing=1.15)
            y -= 0.062 * (txt.count("\n") + 1) + 0.03
        if stage == "think":
            self.ax.text(0.5, 0.86, "THINK...  " + str(count), transform=self.ax.transAxes, color=ACCENT,
                         fontsize=64, fontweight="bold", ha="center", va="center", zorder=20,
                         bbox=dict(boxstyle="round,pad=0.4", fc=BG, ec=ACCENT, lw=3, alpha=0.92))

    def chapter_card(self, n, chapter):
        """Chapter title card. Long titles shrink to fit, then split onto two lines - never off screen."""
        f = self.card
        f.clf()
        ms.add_watermark(f, 0.5 - 70 / LW, 0.74, 140)                    # chapter cards: logo above "CHAPTER n"
        title = chapter.upper()
        r = f.canvas.get_renderer()
        max_w = LW * 0.90

        def width(text, size):
            t = f.text(0, 0, text, fontsize=size, fontweight="bold")
            w = t.get_window_extent(renderer=r).width
            t.remove()
            return w

        size, lines = 84, [title]
        while size > 60 and width(title, size) > max_w:
            size -= 4
        if width(title, size) > max_w:              # still too wide: two lines
            words = title.split()
            best = None
            for k in range(1, len(words)):
                a, b = " ".join(words[:k]), " ".join(words[k:])
                wmax = max(width(a, 76), width(b, 76))
                if best is None or wmax < best[0]:
                    best = (wmax, [a, b])
            lines, size = best[1], 76
            while size > 44 and max(width(x, size) for x in lines) > max_w:
                size -= 4
        two = len(lines) == 2
        f.text(0.5, 0.67 if two else 0.60, "CHAPTER " + str(n), color=MUTED, fontsize=34, fontweight="bold",
               ha="center", va="center")
        f.text(0.5, 0.50 if two else 0.48, "\n".join(lines), color=TEXT, fontsize=size, fontweight="bold",
               ha="center", va="center", linespacing=1.1)
        f.add_artist(Rectangle((0.44, 0.31 if two else 0.39), 0.12, 0.008, transform=f.transFigure, color=ACCENT))
        f.text(0.5, 0.12, self.lesson["title"].upper(), color=MUTED, fontsize=22, fontweight="bold",
               ha="center", va="center")
        f.canvas.draw()
        return np.asarray(f.canvas.buffer_rgba())[:, :, :3].tobytes()

    def rgb(self):
        self.fig.canvas.draw()
        return np.asarray(self.fig.canvas.buffer_rgba())[:, :, :3].tobytes()

    def close(self):
        plt.close(self.fig); plt.close(self.card)


# ================================================================ what is on screen, per moment
def state_fn(scene):
    kind = scene["kind"]
    segs = scene["segs"]
    if kind == "chart":
        D = scene["_D"]
        rv, n = D["reveal"], D["n"]
        setup = ms.SETUPS[scene["setup"]]

        def target(sg):
            c = sg.get("candles", sg["phase"])
            return rv[c]

        def fn(i, tin, dur):
            sg = segs[i]
            prev = target(segs[i - 1]) if i else 0
            goal = target(sg)
            prog = min(1.0, tin / max(dur * 0.85, 0.01))
            k = int(round(prev + (goal - prev) * prog)) if goal > prev else goal
            ops = sg.get("ops", sg["phase"])
            label = sg.get("label") or ("RESULT" if sg["phase"] >= 6 else setup["labels"].get(sg["phase"]))
            if isinstance(label, tuple):
                label = label[0] if scene["dir"] == "bull" else label[1]
            step = sg.get("step", min(sg["phase"], 6) - 1)
            return ("chart", k, ops, label, step)
        return fn
    if kind == "cards":
        return lambda i, tin, dur: ("cards", i)
    if kind == "compare":
        return lambda i, tin, dur: ("compare", segs[i]["rows"])
    if kind == "pattern":
        n_c = scene["_P"]["n"]
        ups, phs, last_u, last_p = [], [], 0, 1
        for sg in segs:
            last_u = int(sg.get("upto", last_u if ups else n_c))
            last_p = int(sg.get("phase", last_p))
            ups.append(last_u); phs.append(last_p)
        style0 = scene.get("style", "candles")

        def fn(i, tin, dur):
            sg = segs[i]
            prev = ups[i - 1] if i else 0
            goal = ups[i]
            prog = min(1.0, tin / max(dur * 0.85, 0.01))
            k = int(round(prev + (goal - prev) * prog)) if goal > prev else goal
            step = int(sg.get("step", max(0, phs[i] - 1)))
            return ("pattern", k, phs[i], sg.get("style", style0), int(sg.get("agg", 1)), sg.get("label") or "", step)
        return fn
    if kind == "anatomy":
        return lambda i, tin, dur: ("anatomy", int(segs[i].get("upto", 1)), tuple(segs[i].get("tags", [])))
    if kind == "flow":
        return lambda i, tin, dur: ("flow", segs[i]["upto"], segs[i].get("note", ""))
    if kind == "risk":
        return lambda i, tin, dur: ("risk", segs[i]["stage"], segs[i]["rows"])
    if kind == "quiz":
        def fn(i, tin, dur):
            sg = segs[i]
            count = max(1, int(math.ceil(THINK - tin))) if sg["stage"] == "think" else 0
            return ("quiz", sg["q"], sg["stage"], count)
        return fn
    raise ValueError("unknown scene kind " + kind)


CHANNEL_INVITE = dict(say="If you want to learn more, check out the ShinobiMaster channel for the full course and "
                          "daily Shorts.", show="Want more? Check out the channel")


# owner (Dec 7, 2026): "fully AI on long" - lessons never use the owner's recordings (intro/sign-off);
# the AI voice reads the whole lesson like before. Set the repo Variable LESSON_OWN_VOICE=1 to bring them back.
def _lesson_own(name):
    if (os.environ.get("LESSON_OWN_VOICE") or "").strip() != "1":
        return None
    return ms.own_file(name)


def add_channel_invite(scenes):
    """Owner's rule (Dec 6, 2026): every lesson ends with thanks + an invite to the channel. Lessons already end
    with "Thanks for watching", so one closing card is added after it (once).
    When the owner has recorded his own sign-off (my_voice/signoff.*), that recording is the closing line
    instead (it already says thanks + check out the channel), and when he has recorded an intro
    (my_voice/intro.*), it is the very first line of the lesson."""
    last = scenes[-1] if scenes else None
    if not last or not last.get("segs") or "check out the shinobimaster channel" in last["segs"][-1]["say"].lower():
        return scenes
    if _lesson_own("intro") and scenes[0].get("segs"):
        # the intro line borrows the picture settings of the line it comes before (candles shown, step, rows),
        # so the opening chapter's chart / cards / table behave exactly as before - just with the intro first
        first = dict(scenes[0]["segs"][0])
        first.update(say=ms.own_text("intro"), show="ShinobiMaster Trading Academy", own="intro")
        first.pop("stage", None) if first.get("stage") == "think" else None
        scenes[0]["segs"].insert(0, first)
    if _lesson_own("signoff"):
        # his sign-off already says "Thanks for watching": drop the lesson's own last thanks line so it isn't
        # said twice in a row (only when that line is nothing but a thank-you / see-you line)
        tail = last["segs"][-1]["say"].strip().lower()
        if re.match(r"^thank(s| you) for watching\b", tail) and len(tail.split()) <= 14 and len(last["segs"]) > 1:
            last["segs"].pop()
        else:
            # the thank-you is the END of a longer line ("... check the playlist. Thanks for watching."):
            # keep the line, cut only its closing thank-you sentence
            sg = last["segs"][-1]
            cut = re.sub(r"\s*(This is education only, not financial advice\.\s*)?Thank(s| you) for watching[^.!?]*[.!?]\s*$",
                         lambda m_: " " + m_.group(1).strip() if m_.group(1) else "", sg["say"]).strip()
            if cut != sg["say"].strip() and len(cut.split()) >= 4:
                sg["say"] = cut
        last["segs"].append(dict(say=ms.own_text("signoff"), show="Want more? Check out the channel", own="signoff"))
        return scenes
    if not re.search(r"thank(s| you) for watching", " ".join(sg["say"] for sg in last["segs"]), re.I):
        last["segs"].append(dict(say="Thanks for watching.", show="Thanks for watching!"))
    last["segs"].append(dict(CHANNEL_INVITE))
    return scenes


def prepare(lesson, seed):
    scenes = json.loads(json.dumps(lesson["scenes"]))      # deep copy, the lesson data stays untouched
    scenes = add_channel_invite(scenes)
    for n, sc in enumerate(scenes, 1):
        sc["_n"] = n
        if sc["kind"] == "chart":
            sc["_D"] = chart_for(sc["setup"], sc["dir"], sc.get("fail", False), seed + 100 * n)
        if sc["kind"] == "pattern":
            sc.update(patterns.shorten_runs(sc, seed + 100 * n))     # entry -> target in 1-3 candles
            sc["_P"] = patterns.build(sc, seed + 100 * n)
        if sc["kind"] == "quiz":
            sc["_Q"] = []
            for j, q in enumerate(sc["questions"]):
                c = q.get("chart")
                if q.get("pattern"):
                    q["pattern"] = patterns.shorten_runs(q["pattern"], seed + 100 * n + 10 * j)
                    sc["_Q"].append(patterns.build(q["pattern"], seed + 100 * n + 10 * j))
                else:
                    sc["_Q"].append(chart_for(c["setup"], c["dir"], False, seed + 100 * n + 10 * j) if c else None)
    return scenes


# ================================================================ voice, render, assemble
# ================================================================ the owner's own voice (Dec 6, 2026)
# Put your recordings in the repo folder   my_voice/<lesson id>/   one file per chapter:
#     01.m4a, 02.m4a, 03.m4a ...   (phone voice memos are fine: .m4a .mp3 .wav .aac .ogg .webm .mp4 .caf)
# Read every line of the chapter's script (the script pack) and pause about ONE second between lines.
# The run finds those pauses, so every line lands on its own picture and caption. If a chapter file is
# missing, the whole lesson uses the AI voice (it never mixes two voices) and the run page says which file.
# A narrated lesson is never reworded by the AI, so your words and the captions always match.
VOICE_DIR = os.environ.get("MY_VOICE_DIR") or "my_voice"
VOICE_EXTS = (".m4a", ".mp3", ".wav", ".aac", ".ogg", ".oga", ".opus", ".webm", ".mp4", ".caf", ".flac")
NARRATION = {"on": False, "note": ""}


def narration_files(lesson_id, n_chapters):
    """({chapter number: file}, [missing chapter numbers]) - or (None, None) when the lesson has no folder."""
    folder = os.path.join(VOICE_DIR, lesson_id)
    if not os.path.isdir(folder):
        return None, None
    found = {}
    for fn in sorted(os.listdir(folder)):
        stem, ext = os.path.splitext(fn)
        m = re.match(r"^\D*0*(\d{1,2})\D*$", stem)
        if ext.lower() in VOICE_EXTS and m:
            found.setdefault(int(m.group(1)), os.path.join(folder, fn))
    missing = [n for n in range(1, n_chapters + 1) if n not in found]
    return found, missing


def to_wav(src, dst):
    """Any phone recording -> 44.1 kHz mono 16-bit WAV, with low rumble removed and the loudness evened out."""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vn", "-ac", "1", "-ar", "44100",
                    "-sample_fmt", "s16", "-af", "highpass=f=80,loudnorm=I=-16:TP=-1.5:LRA=11", dst], check=True)


def read_wav(path):
    with wave.open(path) as w:
        rate, ch, width = w.getframerate(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(w.getnframes())
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    return x, rate


def write_wav(path, x, rate=44100):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes(np.clip(x, -32768, 32767).astype(np.int16).tobytes())


def find_pauses(x, rate, min_gap=0.35):
    """Quiet stretches inside a recording: [(start s, end s), ...], plus where speech starts and ends."""
    hop = int(rate * 0.02)
    n = len(x) // hop
    if n < 5:
        return [], 0.0, len(x) / rate
    fr = x[:n * hop].reshape(n, hop)
    db = 20 * np.log10(np.sqrt((fr ** 2).mean(axis=1)) + 1e-6)
    floor, loud = np.percentile(db, 10), np.percentile(db, 90)
    thr = max(floor + 6.0, floor + 0.35 * (loud - floor))
    quiet = db < thr
    talk = np.where(~quiet)[0]
    if not len(talk):
        return [], 0.0, len(x) / rate
    t_on, t_off = talk[0] * hop / rate, (talk[-1] + 1) * hop / rate
    gaps, i = [], talk[0]
    while i <= talk[-1]:
        if quiet[i]:
            j = i
            while j <= talk[-1] and quiet[j]:
                j += 1
            if (j - i) * hop / rate >= min_gap:
                gaps.append((i * hop / rate, j * hop / rate))
            i = j
        else:
            i += 1
    return gaps, t_on, t_off


def cut_points(gaps, t_on, t_off, n_lines, weights):
    """Where to cut one chapter recording into n_lines pieces. Uses the n_lines-1 longest pauses (the owner
    pauses between lines); if there aren't enough clear pauses, cuts by word count, snapped to the nearest
    pause. Returns ([cut times], "pauses" | "words")."""
    if n_lines <= 1:
        return [], "pauses"
    if len(gaps) >= n_lines - 1:
        best = sorted(sorted(gaps, key=lambda g: g[1] - g[0], reverse=True)[:n_lines - 1])
        cuts = [(a + b) / 2 for a, b in best]
        pieces = [b - a for a, b in zip([t_on] + cuts, cuts + [t_off])]
        if min(pieces) >= 0.4:
            return cuts, "pauses"
    tot = float(sum(weights)) or 1.0
    cuts, acc = [], 0.0
    for w in weights[:-1]:
        acc += w
        t = t_on + (t_off - t_on) * acc / tot
        near = [((a + b) / 2) for a, b in gaps if abs((a + b) / 2 - t) <= 1.5]
        cuts.append(min(near, key=lambda c: abs(c - t)) if near else t)
    for k in range(1, len(cuts)):                    # never two cuts in the same place
        cuts[k] = max(cuts[k], cuts[k - 1] + 0.4)
    return cuts, "words"


def narrated_scene_audio(scene, work, src):
    """The owner's recording of one chapter, split into one piece per spoken line (quiz thinking time and
    the chapter card stay silent, made here). The one-time intro / sign-off lines are not in the chapter
    recording: they use my_voice/intro.* and my_voice/signoff.*. Returns (durations, chapter wav, how)."""
    wav = os.path.join(work, scene["id"] + "_mine.wav")
    to_wav(src, wav)
    x, rate = read_wav(wav)
    speak = [i for i, sg in enumerate(scene["segs"])
             if sg.get("stage") != "think" and sg["say"].strip() and not sg.get("own")]
    gaps, t_on, t_off = find_pauses(x, rate)
    cuts, how = cut_points(gaps, t_on, t_off, len(speak), [max(1, len(scene["segs"][i]["say"].split())) for i in speak])
    edges = [max(0.0, t_on - 0.15)] + cuts + [min(len(x) / rate, t_off + 0.35)]
    pieces = {i: x[int(a * rate):int(b * rate)] for i, a, b in zip(speak, edges, edges[1:])}
    out, durs = [np.zeros(int(CARD * rate), dtype=np.float32)], []
    for i, sg in enumerate(scene["segs"]):
        if i in pieces:
            p = np.concatenate([pieces[i], np.zeros(int(0.25 * rate), dtype=np.float32)])   # a short breath
        elif sg.get("own") and ms.own_clip(sg["own"], work):                    # the one-time intro / sign-off
            p, _ = read_wav(ms.own_clip(sg["own"], work)[0])
        else:
            p = np.zeros(int(THINK * rate), dtype=np.float32)
        out.append(p)
        durs.append(len(p) / rate)
    full = os.path.join(work, scene["id"] + "_voice.wav")
    write_wav(full, np.concatenate(out), rate)
    return durs, full, how


def check_narration(lesson_id, scenes):
    """{chapter number: file} when the owner recorded EVERY chapter of this lesson, else None (AI voice)."""
    found, missing = narration_files(lesson_id, len(scenes))
    if found is None:
        return None
    if missing:
        NARRATION["note"] = ("Your voice was NOT used: " + VOICE_DIR + "/" + lesson_id + "/ is missing chapter "
                             "file(s) " + ", ".join("%02d" % n for n in missing) + " - the AI voice was used.")
        print("::warning::" + NARRATION["note"])
        return None
    NARRATION["on"] = True
    return found


def script_pack(lesson_id, seed=1):
    """The exact lines to read for each chapter (what make_long.py will show and caption), for the owner."""
    scenes = prepare(json.loads(json.dumps(LESSONS[lesson_id])), seed)
    out = []
    for n, sc in enumerate(scenes, 1):
        lines = [sg["say"] for sg in sc["segs"] if sg.get("stage") != "think" and sg["say"].strip() and not sg.get("own")]
        quiz = any(sg.get("stage") == "think" for sg in sc["segs"])
        out.append(dict(file="%02d" % n, chapter=sc["chapter"], lines=lines, quiz=quiz))
    return out


def make_scene_audio(scene, work, src=None):
    if src:                                          # the owner's own recording of this chapter
        durs, full, how = narrated_scene_audio(scene, work, src)
        print("Chapter", scene["_n"], "- your voice (" + ("split at your pauses" if how == "pauses" else
                                                          "split by word count: pause longer between lines") + ")")
        return durs, full
    durs, parts = [], []
    card = os.path.join(work, scene["id"] + "_card.wav")
    ms._silence(card, CARD)
    parts.append(card)
    for i, sg in enumerate(scene["segs"]):
        path = os.path.join(work, scene["id"] + "_" + str(i) + ".wav")
        if sg.get("stage") == "think" or not sg["say"].strip():
            ms._silence(path, THINK)
            durs.append(THINK)
        elif sg.get("own") and ms.own_clip(sg["own"], work):                # the owner's recorded intro / sign-off
            clip, secs = ms.own_clip(sg["own"], work)
            parts.append(clip)
            durs.append(secs)
            continue
        else:
            durs.append(ms.tts_segment(sg["say"], path))
        parts.append(path)
    full = os.path.join(work, scene["id"] + "_voice.wav")
    with wave.open(full, "wb") as out:
        out.setnchannels(1); out.setsampwidth(2); out.setframerate(44100)
        for p in parts:
            with wave.open(p) as w:
                out.writeframes(w.readframes(w.getnframes()))
    return durs, full


def captions_for(scene, durs):
    """(start, end, text) relative to the scene start; timed by text length within each segment."""
    tl, t0 = [], CARD
    for sg, dur in zip(scene["segs"], durs):
        if sg["say"].strip() and sg.get("stage") != "think":
            chunks = ms.chunk_words(sg["say"], 9)
            speech = max(dur - ms.GAP, 0.5)
            total = sum(len(c) for c in chunks)
            t = t0
            for c in chunks:
                dt = speech * len(c) / total
                tl.append((t, t + dt, c)); t += dt
        t0 += dur
    return tl


def render_scene(canvas, scene, durs, audio, out_path, t_start, t_total):
    fn = state_fn(scene)
    starts = np.cumsum([0.0] + durs[:-1]) + CARD
    tl = captions_for(scene, durs)
    nframes = int(round((CARD + sum(durs)) * FPS))
    card_frame = canvas.chapter_card(scene["_n"], scene["chapter"])
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", str(LW) + "x" + str(LH), "-r", str(FPS), "-i", "-", "-i", audio,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
           "-af", "apad", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-shortest", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    last, frame = None, None
    for f in range(nframes):
        t = f / FPS
        if t < CARD:
            proc.stdin.write(card_frame)
            continue
        i = max(0, int(np.searchsorted(starts, t, side="right") - 1))
        st = fn(i, t - starts[i], durs[i])
        cap = next((c for a, b, c in tl if a <= t < b), "")
        prog = round((t_start + t) / t_total * 400) / 400
        key = (st, cap, prog)
        if key != last:      # only redraw when something on screen changed
            canvas.paint(scene, st, cap, prog)
            frame = canvas.rgb()
            last = key
        proc.stdin.write(frame)
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg failed on " + scene["id"])
    return nframes / FPS


def concat(parts, out_path, work):
    lst = os.path.join(work, "scenes.txt")
    with open(lst, "w") as fh:
        for p in parts:
            fh.write("file '" + os.path.abspath(p) + "'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out_path], check=True)


# ================================================================ thumbnail + metadata
def make_thumbnail(lesson, seed, path):
    fig = plt.figure(figsize=(12.8, 7.2), dpi=100, facecolor=BG)
    ax = fig.add_axes([0.56, 0.08, 0.42, 0.80])
    D = chart_for(lesson.get("thumb_setup", "breakout_retest"), "bull", False, seed + 7)
    C, n = D["C"], D["n"]
    lv = trade_levels(D)
    if "level" not in lv:      # e.g. a support line: the first dashed level on the chart
        dl = [o for o in D["ops"] if o["kind"] == "hline" and o.get("dashed")]
        if dl:
            lv["level"] = (dl[0]["y"], dl[0]["x0"])
    ax.set_facecolor(BG); ax.set_axis_off()
    ax.set_xlim(-1, n + 1); ax.set_ylim(D["ylo"], D["yhi"])
    x = np.arange(n)
    col = np.where(C[:, 3] >= C[:, 0], UP, DN)
    ax.vlines(x, C[:, 2], C[:, 1], colors=col, lw=3)
    ax.bar(x, np.maximum(np.abs(C[:, 3] - C[:, 0]), D["span"] * 0.015), bottom=np.minimum(C[:, 0], C[:, 3]),
           width=0.7, color=col)
    if "level" in lv:
        ax.hlines(lv["level"][0], -0.5, n, colors=LEVEL, lw=5, linestyles="--")
    if "entry" in lv and "target" in lv:
        ax.hlines(lv["entry"][0], lv["entry"][1], n, colors=ENTRY_C, lw=4)
        ax.hlines(lv["target"][0], lv["entry"][1], n, colors=TARGET_C, lw=4)
        i_rt = int(round(lv["entry"][1] + 0.4)) - 1
        if lesson.get("thumb_circle", True) and 0 <= i_rt < n:
            ax.scatter([i_rt], [C[i_rt, 2]], s=2600, facecolors="none", edgecolors=ACCENT, lw=6)
    t1, t2, t3 = lesson["thumb"]
    stroke = [pe.withStroke(linewidth=10, foreground="black")]
    # the two big lines shrink until they end before the chart (it starts at 56% of the width)
    rend = fig.canvas.get_renderer()
    room = (0.545 - 0.04) * fig.get_figwidth() * fig.dpi

    def width(text, size):
        t = fig.text(0, 0, text, fontsize=size, fontweight="bold", path_effects=stroke)
        w = t.get_window_extent(renderer=rend).width
        t.remove()
        return w

    big = 74
    while big > 40 and max(width(t1, big), width(t2, big)) > room:
        big -= 2
    tag_size = 50
    while tag_size > 30 and width(t3, tag_size) + 30 > room:
        tag_size -= 2
    fig.text(0.04, 0.78, t1, color=TEXT, fontsize=big, fontweight="bold", va="center", path_effects=stroke)
    fig.text(0.04, 0.58, t2, color=ACCENT, fontsize=big, fontweight="bold", va="center", path_effects=stroke)
    fig.text(0.04, 0.37, t3, color=BG, fontsize=tag_size, fontweight="bold", va="center",
             bbox=dict(boxstyle="round,pad=0.3", fc=ACCENT, ec="none"))
    fig.text(0.04, 0.17, lesson.get("thumb_tag", "FULL LESSON"), color=TEXT, fontsize=32, fontweight="bold",
             va="center", path_effects=stroke)
    png = path + ".png"
    fig.savefig(png, dpi=100, facecolor=BG)
    plt.close(fig)
    from PIL import Image
    Image.open(png).convert("RGB").save(path, "JPEG", quality=90)
    os.remove(png)


# ---- owner (Dec 6, 2026): "a lot of tags on every Short and video". Every lesson's Tags box is filled right
# up to YouTube's 500-character limit with RELEVANT tags (title, lesson tags, its playlist's topic, then the
# channel's general tags). Hashtags are filled up to 15, the safe ceiling (YouTube ignores all past 60).
LESSON_TAGS = ["trading course", "full trading course", "trading lesson", "trading tutorial", "trading explained",
               "learn to trade step by step", "free trading course", "trading for beginners", "trading academy",
               "shinobimaster"]
PLAYLIST_TAGS = [   # (words in the playlist name, tags)
    (("forex",), ["forex", "forex trading", "forex for beginners", "forex trading for beginners", "currency trading",
                  "fx trading", "pips", "lot size", "eurusd", "forex strategy", "forex course", "forex explained"]),
    (("start here",), ["trading basics", "how the stock market works", "stock market for beginners",
                       "investing vs trading", "how to start trading", "beginner trader"]),
    (("price action",), ["price action strategy", "support and resistance", "chart patterns", "breakout and retest",
                         "market structure", "trend trading", "price action course"]),
    (("risk", "psychology"), ["risk management", "trading psychology", "position sizing", "stop loss",
                              "trading discipline", "trading mindset", "risk of ruin"]),
    (("candlestick",), ["candlestick patterns", "how to read candlestick charts", "candlestick patterns for beginners",
                        "japanese candlesticks"]),
    (("indicator",), ["trading indicators", "moving average", "rsi", "macd", "vwap", "atr", "bollinger bands",
                      "best trading indicators"]),
    (("futures",), ["futures trading", "futures for beginners", "nq futures", "es futures", "micro futures",
                    "gold futures", "tick value", "futures margin"]),
    (("commodit",), ["commodities", "commodity trading", "commodities for beginners", "gold", "crude oil",
                     "natural gas", "silver", "corn", "soybeans", "wheat", "cot report", "contango"]),
    (("stock indices",), ["stock market", "stock indices", "s&p 500", "nasdaq 100", "dow jones", "russell 2000",
                          "spy", "qqq", "vix", "index trading", "index funds", "market breadth"]),
    (("smart money", "order flow"), ["smart money concepts", "order flow", "liquidity", "order blocks",
                                     "fair value gap", "volume profile"]),
    (("advanced methods", "harmonic", "elliott", "wyckoff"), ["harmonic patterns", "elliott wave", "wyckoff method",
                                                      "fibonacci", "advanced trading", "wolfe wave"]),
    (("options",), ["options trading", "options for beginners", "covered calls", "iron condor", "pairs trading"]),
    (("two-candle", "two candle"), ["two candle strategy", "range breakout", "nq futures", "gold futures",
                                     "shinobimaster method", "15 minute strategy"]),
    (("pro lab", "automation", "markets beyond"), ["algorithmic trading", "pine script", "trading automation",
                                                   "backtesting", "trading bot"]),
]
LESSON_HASHTAGS = ["#tradingcourse", "#tradingforbeginners", "#daytrading", "#priceaction", "#technicalanalysis",
                   "#tradingstrategy", "#learntotrade", "#tradingeducation", "#stockmarket", "#futurestrading"]


def _playlist_tags(lesson):
    pl = (lesson.get("playlist") or "").lower()
    out = []
    for words, tags in PLAYLIST_TAGS:
        if any(w in pl for w in words):
            out += tags
    return out


def build_tags(lesson, title=None):
    s = ms.SEO.get(lesson.get("seo_setup") or "", {"tags": []})
    tt = ms.title_tag(title or lesson.get("title"))
    return ms.fill_tags([tt] if tt else [], lesson["extra_tags"], s["tags"], _playlist_tags(lesson), LESSON_TAGS,
                        ms.COMMON_TAGS, ms.MORE_TAGS)


def build_hashtags(lesson):
    """The lesson's own hashtags first, then its topic's and the channel's, up to 15 (the safe ceiling)."""
    pl = (lesson.get("playlist") or "").lower()
    topic = (["#forex", "#forextrading"] if "forex" in pl else ["#commodities", "#gold", "#crudeoil"] if "commodit" in pl
             else ["#stockmarket", "#sp500", "#nasdaq"] if "stock indices" in pl else ["#futures"] if "futures" in pl else [])
    out = []
    for h in list(lesson.get("hashtags") or []) + topic + LESSON_HASHTAGS:
        if h not in out:
            out.append(h)
    return out[:15]


def pick_title(lesson, avoid):
    avoid = {a.lower() for a in avoid}
    fresh = [t for t in lesson["titles"] if t.lower() not in avoid]
    return random.choice(fresh or lesson["titles"])[:100]


def pick_lesson(entries):
    want = (os.environ.get("LESSON") or "").strip()
    if want and want != "next":
        if want not in LESSONS:
            raise SystemExit("Unknown lesson '" + want + "'. Choose one of: " + ", ".join(LESSON_ORDER))
        return want
    posted = {e.get("lesson") for e in entries if e.get("kind") == "long" and e.get("youtube_id")}
    today = TRACK_BY_DAY[registry.service_day().weekday()]
    for track in [today] + [t for t in "ABC" if t != today]:
        lid = next_in_track(track, posted)
        if lid:
            if track != today:
                print("No new", TRACK_NAMES[today], "lesson ready today - using", TRACK_NAMES[track], "instead.")
            return lid
    return None


# Owner (Dec 6, 2026): these series post ONLY with the "Post Series Lesson Now" button (series-now.yml),
# never in the daily 3 PM lesson. Key = the button's "series" choice, value = the lessons' playlist.
MANUAL_SERIES = {"forex": "Forex Trading: Beginner to Advanced", "commodities": "Commodities Trading",
                 "indices": "Stock Indices Trading", "futures": "Futures Trading"}
EXCLUSIVE = {"forex", "commodities", "indices"}   # every lesson in these playlists is button-only


def series_of(lesson):
    """The button series a lesson belongs to ('' = a normal daily lesson). New series lessons carry
    series="..."; the forex lessons are matched by their playlist. The advanced futures add-on shares the
    Futures Trading playlist with daily lessons, so only lessons marked series="futures" are button-only."""
    s = lesson.get("series")
    if s in MANUAL_SERIES:
        return s
    for key in EXCLUSIVE:
        if lesson.get("playlist") == MANUAL_SERIES[key]:
            return key
    return ""


def is_manual(lesson):
    return bool(series_of(lesson))


def series_pick(entries):
    """The button: SERIES=forex and LESSON=auto -> the next forex lesson not posted yet, in course order.
    LESSON=<id> -> that lesson. A lesson that is already on YouTube is never posted twice (a 10-minute
    lesson posted again would be a duplicate video). Returns (lesson id, None) or (None, reason)."""
    series = (os.environ.get("SERIES") or "").strip().lower()
    playlist = MANUAL_SERIES.get(series)
    if not playlist:
        return None, "Unknown series '" + series + "'. Choose one of: " + ", ".join(MANUAL_SERIES)
    ids = [lid for lid in LESSON_ORDER if series_of(LESSONS[lid]) == series]
    posted = {e.get("lesson") for e in entries if e.get("kind") == "long" and e.get("youtube_id")}
    want = (os.environ.get("LESSON") or "auto").strip()
    if want in ("", "auto", "next"):
        for lid in ids:
            if lid not in posted:
                return lid, None
        return None, "Every " + series + " lesson is already on YouTube - nothing posted."
    if want not in ids:
        return None, "'" + want + "' is not a " + series + " lesson. Choose auto or one of: " + ", ".join(ids)
    if want in posted:
        return None, LESSONS[want]["code"] + " is already on YouTube - not posted twice. Choose auto for the next one."
    return want, None


def next_in_track(track, posted):
    """The next unposted lesson of a track, strictly in course order. Lessons written ahead of time
    (for example the fact-checked futures lessons A-41..A-53) wait until every earlier lesson of their
    track exists, so the course never jumps ahead and comes back later. Button-only series are skipped."""
    expected = 1
    for lid in LESSON_ORDER:
        les = LESSONS[lid]
        if les.get("track", "B") != track or is_manual(les):
            continue
        num = int(les.get("code", track + "-999").split("-")[1])
        if num != expected:
            return None                      # a lesson in between isn't written yet - wait for it
        expected = num + 1
        if lid not in posted:
            return lid
    return None


FACT_MAX_DAYS = int(os.environ.get("FACT_MAX_DAYS") or 180)


def facts_status(lesson):
    """Lessons with real-world details (contract specs, rules) carry facts_checked='YYYY-MM-DD' and
    sources. If the check is older than FACT_MAX_DAYS, the lesson uploads as PRIVATE for a review."""
    fc = lesson.get("facts_checked")
    if not fc:
        return "", False
    try:
        age = (registry.local_now().date() - datetime.date.fromisoformat(fc)).days
    except ValueError:
        return "Facts check date is not a valid date: " + str(fc), True
    if age > FACT_MAX_DAYS:
        return ("Facts were last checked " + str(age) + " days ago (" + fc + ") - this lesson uploads as PRIVATE so "
                "the details can be re-checked before it goes public."), True
    return "Facts checked on " + fc + " (" + str(age) + " days ago).", False


def sources_text(lesson):
    src = lesson.get("sources") or []
    if not src:
        return ""
    lines = ["Details checked on " + str(lesson.get("facts_checked", "?")) + " against:"]
    for name, url in src[:6]:
        lines.append("• " + name + ": " + url)
    lines.append("Contract details, hours and rules can change. Always check the exchange or your broker for "
                 "the current version.")
    return "\n".join(lines) + "\n\n"


def long_key():
    return registry.long_key()


def write_meta(obj):
    with open(os.path.join(LONG_OUT, "metadata.json"), "w") as fh:
        json.dump(obj, fh, indent=2)


# ================================================================ main
def main():
    os.makedirs(LONG_OUT, exist_ok=True)
    work = os.path.join(LONG_OUT, "_work")
    os.makedirs(work, exist_ok=True)
    entries = registry.load()
    key = long_key()
    if registry.already_posted(entries, key):
        write_meta({"skipped": True, "message": "Today's long lesson was already posted."})
        print("Already posted today - skipped.")
        return
    if key and not registry.is_due("long"):
        # GitHub sometimes starts a timer run hours off; never post the lesson before 3 PM
        write_meta({"skipped": True, "message": "Too early for " + key + " (due 3 PM) - nothing posted."})
        print("Too early - skipped.")
        return
    start = (os.environ.get("LONG_START") or "").strip()          # e.g. 2026-12-07: timer waits until then
    today = registry.service_day().strftime("%Y-%m-%d")
    if registry.scheduled() and start and today < start:
        write_meta({"skipped": True, "final": True, "key": key,
                    "message": "The 3 PM lesson timer starts on " + start + " - nothing posted today."})
        print("Timer starts on", start, "- skipped.")
        return
    if (os.environ.get("SERIES") or "").strip():          # the "Post Series Lesson Now" button
        lesson_id, why = series_pick(entries)
        if lesson_id is None:
            write_meta({"skipped": True, "message": why})
            print(why)
            return
    else:
        lesson_id = pick_lesson(entries)
    if lesson_id is None:
        write_meta({"skipped": True, "final": True, "key": key,
                    "message": "No new lesson is ready today - every written lesson has been posted. Upload the "
                               "next lesson batch."})
        print("All lessons already posted - nothing to do.")
        return
    lesson = json.loads(json.dumps(LESSONS[lesson_id]))
    facts_note, facts_stale = facts_status(lesson)
    if facts_note:
        print(facts_note)
    seed = int(os.environ.get("SEED") or random.SystemRandom().randrange(10**9))
    print("Lesson:", lesson_id, "| estimated", round(estimate_seconds(lesson) / 60, 1), "min | seed", seed)

    mine = check_narration(lesson_id, lesson["scenes"])     # the owner's own voice, if he recorded this lesson
    if mine:
        print("Your own voice: all", len(lesson["scenes"]), "chapters found in", VOICE_DIR + "/" + lesson_id)
        SOURCE["text"] = "built-in script, narrated by the channel owner"   # never reworded: captions = his words
    else:
        done, tried = ai_rewrite(lesson)
        model = (os.environ.get("AI_MODEL") or "").strip() or ms.AI_DEFAULT_MODEL
        SOURCE["text"] = ("AI rewrite (" + model + ") for " + str(done) + " of " + str(tried) + " chapters, "
                          "built-in for the rest") if done else "built-in script"
    print("Script:", SOURCE["text"])

    scenes = prepare(lesson, seed)
    voices = []
    for sc in scenes:
        voices.append(make_scene_audio(sc, work, (mine or {}).get(sc["_n"])))
    lens = [round((CARD + sum(d)) * FPS) / FPS for d, _ in voices]
    total = sum(lens)
    print("Narration ready:", fmt_ts(total))

    canvas = LongCanvas(lesson)
    parts, starts, t0, srt = [], [], 0.0, []
    for sc, (durs, audio) in zip(scenes, voices):
        out = os.path.join(work, "scene_" + str(sc["_n"]).zfill(2) + ".mp4")
        print("Rendering chapter", sc["_n"], "-", sc["chapter"])
        secs = render_scene(canvas, sc, durs, audio, out, t0, total)
        for a, b, c in captions_for(sc, durs):
            srt.append((t0 + a, t0 + b, c))
        starts.append(t0)
        parts.append(out)
        t0 += secs
    canvas.close()
    mp4 = os.path.join(LONG_OUT, "long.mp4")
    concat(parts, mp4, work)

    with open(os.path.join(LONG_OUT, "captions.srt"), "w") as fh:
        for i, (a, b, c) in enumerate(srt, 1):
            fh.write(str(i) + "\n" + srt_ts(a) + " --> " + srt_ts(b) + "\n" + c + "\n\n")
    make_thumbnail(lesson, seed, os.path.join(LONG_OUT, "thumbnail.jpg"))

    chapters = [(fmt_ts(st), sc["chapter"]) for st, sc in zip(starts, scenes)]
    title = pick_title(lesson, [ms.strip_search(t) for t in registry.recent_titles(entries)])
    disclaimer = ("Educational content only - not financial advice. Trading involves risk of loss.\n"
                  "The charts are illustrative examples, not real trades. Example account numbers are for "
                  "teaching only.\n" + ("Narrated by ShinobiMaster. Script written with AI help." if mine else
                                         "Script and voice made with AI." +
                                         (" Intro and sign-off recorded by ShinobiMaster."
                                          if _lesson_own("intro") or _lesson_own("signoff") else "")))
    if NARRATION["note"]:
        print(NARRATION["note"])
    desc = (lesson["summary"] + "\n\nIn this lesson:\n" + "\n".join("• " + o for o in lesson["objectives"]) +
            "\n\nCHAPTERS\n" + "\n".join(a + " " + b for a, b in chapters) +
            "\n\nPractice on past charts or a demo account before risking real money.\n\n" + sources_text(lesson) +
            disclaimer + "\n\n" + " ".join(build_hashtags(lesson)))
    tags = build_tags(lesson, title)
    text_all = " ".join(sg["say"] for sc in scenes for sg in sc["segs"])
    meta = {
        "kind": "long", "lesson": lesson_id, "title": ms.search_title(title, lesson.get("playlist"), 100),
        "description": desc[:4900],
        "tags": tags, "tags_text": ", ".join(tags), "hashtags": " ".join(build_hashtags(lesson)),
        "chapters": [{"time": a, "title": b} for a, b in chapters],
        "seconds": round(total, 1), "minutes": round(total / 60, 1), "words": words(text_all),
        "script": SOURCE["text"], "voice": ("ShinobiMaster (own voice)" if mine else
                                            ", ".join(sorted(ms.VOICE_USED)) or "none"),
        "seed": seed, "key": key, "playlist": lesson.get("level"),
        "facts_checked": lesson.get("facts_checked"), "facts_stale": facts_stale, "facts_note": facts_note,
        "playlist_name": lesson.get("playlist"), "code": lesson.get("code"), "track": lesson.get("track"),
        "script_hash": hashlib.sha1(text_all.encode()).hexdigest()[:16],
        "too_short": total < MIN_SECONDS,
        "created_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    write_meta(meta)
    shutil.rmtree(work, ignore_errors=True)
    print("Done:", mp4, "(" + fmt_ts(total) + ")")
    if meta["too_short"]:
        print("::warning::The lesson came out under 10 minutes (" + fmt_ts(total) + "). Add teaching content "
              "to the lesson instead of padding it.")


# ================================================================ registry (kind = long)
def save_registry():
    mp = os.path.join(LONG_OUT, "metadata.json")
    if not os.path.exists(mp):
        print("No lesson was made - nothing to remember.")
        return
    with open(mp) as fh:
        meta = json.load(fh)
    if meta.get("skipped"):
        if meta.get("final") and meta.get("key"):
            registry.record_skip(meta["key"], meta.get("message", "nothing to post"), LONG_OUT)
        else:
            print("Nothing new to remember.")
        return
    up = {}
    upp = os.path.join(LONG_OUT, "upload.json")
    if os.path.exists(upp):
        with open(upp) as fh:
            up = json.load(fh)
    entry = {"date": meta.get("created_utc"), "key": meta.get("key"), "kind": "long",
             "lesson": meta.get("lesson"), "title": meta.get("title"), "script": meta.get("script"),
             "script_hash": meta.get("script_hash"), "seed": meta.get("seed"), "seconds": meta.get("seconds"),
             "youtube_id": up.get("youtube_id"), "privacy": up.get("privacy"),
             "run": os.environ.get("GITHUB_RUN_NUMBER")}
    registry.commit_entry(entry, "registry: long " + str(entry["lesson"]) + " " + str(entry["key"] or "manual"),
                          LONG_OUT)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "save":
        save_registry()
    elif len(sys.argv) > 2 and sys.argv[1] == "script":
        # python make_long.py script <lesson id>  -> the lines to read for your own voice, one file per chapter
        lid = sys.argv[2]
        if lid not in LESSONS:
            raise SystemExit("Unknown lesson '" + lid + "'.")
        print("Your voice for:", LESSONS[lid].get("code"), LESSONS[lid]["title"])
        print("Save each chapter as its own recording in  " + VOICE_DIR + "/" + lid + "/  (01.m4a, 02.m4a ...).")
        print("Pause about ONE second between lines. Every chapter is needed, or the AI voice is used.\n")
        for ch in script_pack(lid):
            print("=== FILE " + ch["file"] + "  -  " + ch["chapter"])
            for k, line in enumerate(ch["lines"], 1):
                print("  " + str(k) + ". " + line)
            if ch["quiz"]:
                print("  (quiz: read each question, its answer and the explanation - the thinking pause is "
                      "added for you)")
            print()
    else:
        main()
