#!/usr/bin/env python3
"""
make_short.py - builds ONE vertical (1080x1920) AI short that teaches a price-action setup.
Fully automatic, $0.

Pipeline:  script -> AI voice -> animated candlestick chart -> captions -> MP4
Outputs:   output/short.mp4   and   output/metadata.json  (title, description, tags)

Setups:  breakout_retest, fakeout, sr_flip, trendline, flag, orb, sweep
Choose with env SETUP:
  SETUP=breakout_retest      -> that setup
  SETUP=rotate               -> next setup in the daily rotation (all except breakout_retest)
  (empty)                    -> random setup
DIRECTION=bull|bear forces a direction, otherwise it alternates by date.

FORMAT=lesson (default) teaches the setup; FORMAT=quiz asks 'target or stop?', counts down
3-2-1, then reveals. Quiz trades win QUIZ_WIN_RATE of the time (default 0.6) - losses are shown honestly.

Every chart is an ILLUSTRATIVE example (generated price data), not a real trade.
That is stated on screen and in the description.

Optional AI script writer: set AI_API_KEY, AI_BASE_URL, AI_MODEL for any
OpenAI-compatible free-tier API. Without them, built-in script lines are used.
"""
import asyncio
import datetime
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import textwrap
import urllib.request
import wave

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.patheffects as pe  # noqa: E402
from matplotlib.colors import to_rgba  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

# ----------------------------------------------------------------- settings
W, H, FPS = 1080, 1920, 24
OUT_DIR = os.environ.get("OUT_DIR", "output")
CHANNEL = (os.environ.get("CHANNEL_NAME") or "").strip()          # shown at the bottom, optional
VOICE = (os.environ.get("TTS_VOICE") or "en-US-AndrewNeural").strip()
TTS_RATE = (os.environ.get("TTS_RATE") or "+5%").strip()
GAP = 0.35                                                          # pause after each sentence (s)
COUNTDOWN = 3.0                                                     # silent 3-2-1 in quiz shorts (s)

BG, GRID, TEXT, MUTED = "#0b0f17", "#1a2130", "#ffffff", "#8b93a7"
UP, DN = "#26a69a", "#ef5350"
ACCENT, LEVEL = "#ffd400", "#f5a623"
ENTRY_C, STOP_C, TARGET_C = "#4fc3f7", "#ef5350", "#66bb6a"

PHASES = ["hook", "p1", "p2", "p3", "p4", "p5", "outro"]
STEPS = PHASES[1:6]

DIRS = {
    "bull": dict(beyond="above", edge="high", side="long", anti="short", move="higher", opp="below",
                 wick="low", wick_t="Lows", label="BULLISH", trend="uptrend", counter_trend="downtrend",
                 swing="lower high", dir="up", trapped="sellers", old_lvl="resistance",
                 base_lvl="support", stops="sell stops", flag="bull flag", flag_t="Bull Flag",
                 flip="Old resistance becomes new support."),
    "bear": dict(beyond="below", edge="low", side="short", anti="long", move="lower", opp="above",
                 wick="high", wick_t="Highs", label="BEARISH", trend="downtrend", counter_trend="uptrend",
                 swing="higher low", dir="down", trapped="buyers", old_lvl="support",
                 base_lvl="resistance", stops="buy stops", flag="bear flag", flag_t="Bear Flag",
                 flip="Old support becomes new resistance."),
}

OUTROS = [
    "Practice it on a demo first. Follow for a new setup every day.",
    "Save this and backtest it before you risk real money. Follow for more price action.",
    "This is education, not financial advice. Backtest it, then follow for the next setup.",
]


def fill(text, d):
    for k, v in d.items():
        text = text.replace("{" + k + "}", v)
    return text


# ===================================================================== charts
class Chart:
    """Builds candles + drawing instructions, always in the BULLISH orientation.
    Bearish versions are made by mirroring everything."""

    def __init__(self, nrng, span, start):
        self.r, self.s, self.p = nrng, span, start
        self.C, self.ops = [], []
        self.fail = False  # quiz: this trade hits the stop

    @property
    def i(self):
        return len(self.C)

    def u(self, a, b):
        return self.r.uniform(a, b) * self.s

    def bar(self, c, h=None, l=None, o=None, wick=(0.02, 0.08), cap_hi=None, cap_lo=None):
        o = self.p if o is None else o
        if h is None:
            h = max(o, c) + self.u(*wick)
        if l is None:
            l = min(o, c) - self.u(*wick)
        if cap_hi is not None:
            h = min(h, cap_hi)
        if cap_lo is not None:
            l = max(l, cap_lo)
        h, l = max(h, o, c), min(l, o, c)
        self.C.append([o, h, l, c])
        self.p = c
        return len(self.C) - 1

    def walk(self, target, n, noise=0.06, cap_hi=None, cap_lo=None, last_h=None, last_l=None):
        start, idx = self.p, None
        for k in range(1, n + 1):
            c = start + (target - start) * k / n
            if k < n:
                c += self.u(-noise, noise)
            ch = cap_hi(self.i) if callable(cap_hi) else cap_hi
            cl = cap_lo(self.i) if callable(cap_lo) else cap_lo
            if ch is not None:
                c = min(c, ch - 0.02 * self.s)
            if cl is not None:
                c = max(c, cl + 0.02 * self.s)
            idx = self.bar(c, h=last_h if k == n else None, l=last_l if k == n else None,
                           cap_hi=ch, cap_lo=cl)
        return idx

    def op(self, kind, phase, **kw):
        kw.update(kind=kind, phase=phase)
        self.ops.append(kw)

    def trade(self, entry, stop, i_en, target=None, target_label="TARGET 2R", n_follow=7):
        """Entry/stop/target lines + risk zones, then candles that run to the target."""
        target = entry + 2 * (entry - stop) if target is None else target
        x0 = i_en - 0.4
        self.op("hline", 4, y=entry, x0=x0, color=ENTRY_C, label="ENTRY")
        self.op("hline", 5, y=stop, x0=x0, color=STOP_C, label="STOP")
        self.op("hline", 5, y=target, x0=x0, color=TARGET_C, label=target_label)
        self.op("zone", 5, x0=x0, y0=entry, y1=target, color=TARGET_C, alpha=0.12)
        self.op("zone", 5, x0=x0, y0=entry, y1=stop, color=STOP_C, alpha=0.16)
        risk = entry - stop
        if self.fail:  # the trade does not work: small push, then through the stop
            for k, m in enumerate((0.30, 0.12, -0.35, -1.15, -1.45, -1.6)):
                self.bar(entry + m * risk, l=(stop - 0.3 * risk) if k == 3 else None)
            low = float(np.min(np.array(self.C)[i_en:, 2]))
            self.op("text", 6, x=self.i - 3, ty=low - 0.3 * self.s, text="STOPPED OUT", color=STOP_C)
        else:
            floor = entry - 0.3 * risk
            for k, goal in enumerate(np.linspace(self.p, target, n_follow + 1)[1:]):
                if k == n_follow - 1:
                    self.bar(target - 0.03 * self.s, h=target + 0.02 * self.s)
                else:
                    self.bar(goal + self.u(-0.07, 0.03), cap_lo=floor, cap_hi=target)
            self.op("text", 6, x=self.i - 3, ty=target + 0.3 * self.s, text="TARGET HIT", color=TARGET_C)
        return target


def range_candles(ch, nr, rl, rh, end_near):
    s = ch.s
    for i in range(nr):
        last = i >= nr - 2
        if last:
            goal = end_near
        elif i % 6 == 2:
            goal = rh - ch.u(0.04, 0.12)
        elif i % 6 == 5:
            goal = rl + ch.u(0.04, 0.12)
        else:
            goal = ch.r.uniform(rl + 0.2 * s, rh - 0.2 * s)
        o = ch.p
        c = o + (goal - o) * ch.r.uniform(0.55, 0.95)
        h = min(max(o, c) + ch.u(0.02, 0.10), rh)
        l = max(min(o, c) - ch.u(0.02, 0.10), rl)
        if i % 6 == 2 and not last:
            h = rh
        if i % 6 == 5 and not last:
            l = rl
        ch.bar(c, h=h, l=l)


def breakout_and_retest(ch, level):
    """Strong break above `level`, pullback, retest candle, confirmation candle."""
    s = ch.s
    i_bo = ch.i
    for close in (level + 0.28 * s, level + 0.40 * s, level + 0.46 * s):
        ch.bar(close, h=close + ch.u(0.02, 0.06), l=ch.p - 0.02 * s)
    for close in (level + 0.36 * s, level + 0.22 * s, level + 0.07 * s):
        ch.bar(close, h=ch.p + 0.03 * s, l=close - 0.03 * s)
    touch = level - 0.05 * s
    i_rt = ch.bar(level + 0.13 * s, h=level + 0.15 * s, l=touch)
    entry = level + 0.26 * s
    i_en = ch.bar(entry, h=entry + 0.03 * s, l=ch.p - 0.02 * s)
    return i_bo, i_rt, i_en, touch, entry, touch - 0.05 * s


# ---- 1. range breakout & retest
def build_breakout_retest(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    rl, rh = base - s / 2, base + s / 2
    ch = Chart(r, s, base + r.uniform(-0.25, 0.25) * s)
    ch.fail = fail
    nr = int(r.integers(14, 19))
    range_candles(ch, nr, rl, rh, end_near=rh - ch.u(0.10, 0.22))
    i_bo, i_rt, i_en, touch, entry, stop = breakout_and_retest(ch, rh)
    ch.op("box", 1, x0=-0.6, x1=nr - 0.4, y0=rl, y1=rh, color=LEVEL, label="RANGE", lx=0, ly=rh - 0.1 * s)
    ch.op("hline", 1, y=rh, x0=nr - 0.4, color=LEVEL, label=("RANGE HIGH", "RANGE LOW"), dashed=True, until=5)
    ch.op("arrow", 2, x=i_bo, y=ch.C[i_bo][3], tx=i_bo - 6, ty=ch.C[i_bo][3] + 0.45 * s, text="BREAKOUT")
    ch.op("circle", 3, x=i_rt, y=touch)
    ch.op("text", 3, x=i_rt + 0.6, ty=touch - 0.34 * s, text="RETEST", color=ACCENT, ha="left")
    ch.trade(entry, stop, i_en)
    return ch, [math.ceil(nr * 0.6), nr, i_bo + 3, i_rt + 1, i_en + 1, ch.i, ch.i]


# ---- 2. failed breakout (fakeout)
def build_fakeout(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    rl, rh = base - s / 2, base + s / 2
    ch = Chart(r, s, base + r.uniform(-0.2, 0.2) * s)
    ch.fail = fail
    nr = int(r.integers(14, 19))
    range_candles(ch, nr, rl, rh, end_near=rl + ch.u(0.12, 0.22))
    i_bo = ch.bar(rl - 0.12 * s, h=ch.p + 0.03 * s, l=rl - 0.16 * s)
    fake_low = rl - 0.24 * s
    i_tr = ch.bar(rl - 0.07 * s, h=rl - 0.03 * s, l=fake_low)
    entry = rl + 0.10 * s
    i_en = ch.bar(entry, h=entry + 0.03 * s, l=ch.p - 0.02 * s)
    stop = fake_low - 0.05 * s
    ch.op("box", 1, x0=-0.6, x1=nr - 0.4, y0=rl, y1=rh, color=LEVEL, label="RANGE", lx=0, ly=rh - 0.1 * s)
    ch.op("hline", 1, y=rl, x0=nr - 0.4, color=LEVEL, label=("RANGE LOW", "RANGE HIGH"), dashed=True, until=4)
    ch.op("arrow", 2, x=i_bo, y=rl - 0.16 * s, tx=i_bo - 6, ty=rl - 0.72 * s, text="FAKE BREAKOUT")
    ch.op("circle", 3, x=i_tr, y=fake_low)
    ch.op("text", 3, x=i_tr + 0.9, ty=fake_low - 0.28 * s, text=("TRAPPED SELLERS", "TRAPPED BUYERS"),
          color=ACCENT, ha="left")
    ch.trade(entry, stop, i_en, target=rh - 0.03 * s,
             target_label=("TARGET: RANGE HIGH", "TARGET: RANGE LOW"))
    return ch, [math.ceil(nr * 0.6), nr, i_bo + 1, i_tr + 1, i_en + 1, ch.i, ch.i]


# ---- 3. support / resistance flip
def build_sr_flip(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    R = base + 0.3 * s
    ch = Chart(r, s, R - 1.1 * s)
    ch.fail = fail
    ch.walk(R - 0.5 * s, 4, cap_hi=R)
    t1 = ch.walk(R - 0.06 * s, 3, cap_hi=R, last_h=R)
    ch.walk(R - 0.75 * s, 4, cap_hi=R - 0.1 * s)
    t2 = ch.walk(R - 0.08 * s, 4, cap_hi=R, last_h=R)
    ch.walk(R - 0.45 * s, 3, cap_hi=R - 0.1 * s)
    ch.walk(R - 0.15 * s, 2, cap_hi=R - 0.02 * s)
    i_bo, i_rt, i_en, touch, entry, stop = breakout_and_retest(ch, R)
    ch.op("hline", 1, y=R, x0=t1 - 0.6, color=LEVEL, dashed=True, until=5,
          labels=[(1, ("RESISTANCE", "SUPPORT")), (3, ("NOW SUPPORT", "NOW RESISTANCE"))])
    ch.op("circle", 1, x=t1, y=R, size=1300)
    ch.op("circle", 1, x=t2, y=R, size=1300)
    ch.op("arrow", 2, x=i_bo, y=ch.C[i_bo][3], tx=i_bo - 5, ty=ch.C[i_bo][3] + 0.55 * s, text="BREAK")
    ch.op("circle", 3, x=i_rt, y=touch)
    ch.op("text", 3, x=i_rt + 0.6, ty=touch - 0.34 * s, text="FLIP", color=ACCENT, ha="left")
    ch.trade(entry, stop, i_en)
    return ch, [t1 + 1, i_bo, i_bo + 3, i_rt + 1, i_en + 1, ch.i, ch.i]


# ---- 4. trendline break & retest
def build_trendline(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    m = -r.uniform(0.06, 0.08) * s
    y0 = base + 0.9 * s

    def line(x):
        return y0 + m * x

    def cap(x):
        return line(x) - 0.005 * s

    ch = Chart(r, s, line(0) - 0.35 * s)
    ch.fail = fail

    def to_line(n):
        j = ch.i + n - 1
        ch.walk(line(j) - ch.u(0.08, 0.14), n, cap_hi=cap, last_h=line(j))
        return j

    def down(n, depth):
        j = ch.i + n - 1
        ch.walk(line(j) - depth * s, n, cap_hi=cap)

    t1 = to_line(2)
    down(3, 0.80)
    t2 = to_line(3)
    down(3, 0.85)
    t3 = to_line(3)
    down(3, 0.70)
    ch.walk(line(ch.i + 1) - 0.15 * s, 2, cap_hi=cap)
    i_bo = ch.i
    for off in (0.25, 0.42):
        c = line(ch.i) + off * s
        ch.bar(c, h=c + ch.u(0.02, 0.06), l=ch.p - 0.02 * s)
    for off in (0.32, 0.20, 0.09):
        c = line(ch.i) + off * s
        ch.bar(c, h=ch.p + 0.03 * s, l=c - 0.03 * s)
    touch = line(ch.i) - 0.03 * s
    i_rt = ch.bar(line(ch.i) + 0.14 * s, h=line(ch.i) + 0.16 * s, l=touch)
    entry = ch.p + 0.13 * s
    i_en = ch.bar(entry, h=entry + 0.03 * s, l=ch.p - 0.02 * s)
    stop = touch - 0.05 * s
    ch.op("seg", 1, x0=-0.5, y0=line(-0.5), x1=i_en + 3, y1=line(i_en + 3), color=LEVEL)
    ch.op("text", 1, x=t1 + 1.2, ty=line(t1 + 1.2) + 0.28 * s, text="TRENDLINE", color=LEVEL, ha="left")
    for t in (t1, t2, t3):
        ch.op("circle", 1, x=t, y=line(t), size=1100)
    ch.op("arrow", 2, x=i_bo, y=ch.C[i_bo][3], tx=i_bo - 5, ty=ch.C[i_bo][3] + 0.6 * s, text="BREAK")
    ch.op("circle", 3, x=i_rt, y=touch)
    ch.op("text", 3, x=i_rt + 0.6, ty=touch - 0.34 * s, text="RETEST", color=ACCENT, ha="left")
    ch.trade(entry, stop, i_en)
    return ch, [t2 + 1, i_bo, i_bo + 2, i_rt + 1, i_en + 1, ch.i, ch.i]


# ---- 5. bull / bear flag
def build_flag(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    bot = base - 0.9 * s
    top = bot + 1.3 * s
    ch = Chart(r, s, bot + 0.05 * s)
    ch.fail = fail
    for _ in range(3):
        ch.bar(bot + ch.u(-0.06, 0.08), wick=(0.02, 0.05))
    i_p0 = ch.i
    for k in range(1, 6):
        if k == 5:
            ch.bar(top - 0.02 * s, h=top, l=ch.p - 0.02 * s)
        else:
            c = bot + (top - bot) * k / 5 + ch.u(-0.04, 0.02)
            ch.bar(c, h=c + ch.u(0.01, 0.05), l=ch.p - ch.u(0.01, 0.04))
    i_f0 = ch.i
    fm, w = -0.05 * s, 0.42 * s

    def upl(x):
        return top + 0.03 * s + fm * (x - i_f0)

    def lol(x):
        return upl(x) - w

    for k in range(7):
        j = ch.i
        if k % 2 == 0:
            ch.bar(lol(j) + ch.u(0.05, 0.12), l=lol(j), wick=(0.01, 0.04), cap_hi=upl(j))
        else:
            ch.bar(upl(j) - ch.u(0.05, 0.12), h=upl(j), wick=(0.01, 0.04), cap_lo=lol(j))
    i_bo = ch.i
    entry = upl(i_bo) + 0.28 * s
    ch.bar(entry, h=entry + 0.03 * s, l=ch.p - 0.02 * s)
    flag_low = float(np.min(np.array(ch.C)[i_f0:i_bo, 2]))
    stop = flag_low - 0.05 * s
    mid = (bot + top) / 2
    ch.op("arrow", 1, x=i_p0 + 2, y=mid, tx=i_p0 + 7.5, ty=bot + 0.12 * s, text="FLAGPOLE", color=ACCENT)
    ch.op("seg", 2, x0=i_f0 - 0.5, y0=upl(i_f0 - 0.5), x1=i_bo + 0.5, y1=upl(i_bo + 0.5), color=LEVEL)
    ch.op("seg", 2, x0=i_f0 - 0.5, y0=lol(i_f0 - 0.5), x1=i_bo + 0.5, y1=lol(i_bo + 0.5), color=LEVEL)
    ch.op("text", 2, x=i_f0 + 3, ty=upl(i_f0 + 3) + 0.3 * s, text="FLAG", color=LEVEL)
    ch.op("arrow", 3, x=i_bo, y=entry, tx=i_bo + 6, ty=entry - 1.0 * s, text="BREAKOUT")
    ch.trade(entry, stop, i_bo)
    return ch, [i_p0 + 2, i_f0, i_bo, i_bo + 1, i_bo + 1, ch.i, ch.i]


# ---- 6. opening range breakout
def build_orb(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    orl, orh = base - 0.45 * s, base + 0.45 * s
    ch = Chart(r, s, base - 0.1 * s)
    ch.fail = fail
    for k in range(6):
        c = r.uniform(orl + 0.15 * s, orh - 0.15 * s)
        ch.bar(c, h=orh if k == 1 else None, l=orl if k == 3 else None,
               wick=(0.05, 0.15), cap_hi=orh, cap_lo=orl)
    ch.walk(orh - 0.12 * s, 4, noise=0.05, cap_hi=orh - 0.01 * s, cap_lo=orl + 0.05 * s)
    i_bo, i_rt, i_en, touch, entry, stop = breakout_and_retest(ch, orh)
    ch.op("box", 1, x0=-0.5, x1=5.5, y0=orl, y1=orh, color=LEVEL, label="OPENING RANGE",
          lx=-0.4, ly=orh + 0.17 * s)
    ch.op("text", 1, x=2.5, ty=orl - 0.18 * s, text="FIRST 30 MIN", color=MUTED, size=20)
    ch.op("hline", 1, y=orh, x0=5.5, color=LEVEL, label=("OR HIGH", "OR LOW"), dashed=True, until=5)
    ch.op("arrow", 2, x=i_bo, y=ch.C[i_bo][3], tx=i_bo - 4, ty=ch.C[i_bo][3] + 0.6 * s, text="BREAKOUT")
    ch.op("circle", 3, x=i_rt, y=touch)
    ch.op("text", 3, x=i_rt + 0.6, ty=touch - 0.34 * s, text="RETEST", color=ACCENT, ha="left")
    ch.trade(entry, stop, i_en)
    return ch, [3, 6, i_bo + 3, i_rt + 1, i_en + 1, ch.i, ch.i]


# ---- 7. stop hunt / liquidity sweep
def build_sweep(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    L = base - 0.5 * s
    ch = Chart(r, s, L + 1.3 * s)
    ch.fail = fail
    ch.walk(L + 0.5 * s, 4, cap_lo=L + 0.02 * s)
    t1 = ch.walk(L + 0.08 * s, 2, cap_lo=L, last_l=L)
    ch.walk(L + 0.62 * s, 3, cap_lo=L + 0.1 * s)
    t2 = ch.walk(L + 0.08 * s, 3, cap_lo=L, last_l=L + 0.01 * s)
    ch.walk(L + 0.45 * s, 3, cap_lo=L + 0.1 * s)
    ch.walk(L + 0.18 * s, 2, cap_lo=L + 0.04 * s)
    sw_low = L - 0.32 * s
    i_sw = ch.bar(L + 0.08 * s, h=ch.p + 0.03 * s, l=sw_low)
    entry = L + 0.36 * s
    i_en = ch.bar(entry, h=entry + 0.03 * s, l=ch.p - 0.03 * s)
    stop = sw_low - 0.05 * s
    ch.op("hline", 1, y=L, x0=t1 - 0.6, color=LEVEL, label=("EQUAL LOWS", "EQUAL HIGHS"), dashed=True, until=5)
    ch.op("circle", 1, x=t1, y=L, size=1300)
    ch.op("circle", 1, x=t2, y=L, size=1300)
    ch.op("text", 1, x=t1 - 3, ty=L - 0.2 * s, text=("SELL STOPS HERE", "BUY STOPS HERE"),
          color=STOP_C, size=22, ha="left")
    ch.op("arrow", 2, x=i_sw, y=sw_low, tx=i_sw - 4, ty=sw_low - 0.2 * s, text="SWEEP")
    ch.op("arrow", 3, x=i_en, y=entry, tx=i_en - 4.5, ty=entry + 0.5 * s, text="RECLAIM", color=ACCENT)
    ch.trade(entry, stop, i_en)
    return ch, [t1 + 1, i_sw, i_sw + 1, i_en + 1, i_en + 1, ch.i, ch.i]


# ================================================================ setup bank
LBL = {4: "4  ENTRY", 5: "5  STOP + TARGET", 6: "RECAP"}

SETUPS = {
    "breakout_retest": dict(
        name="Range Breakout and Retest", build=build_breakout_retest, short="Breakout and Retest",
        subtitle=("BULLISH RANGE BREAKOUT + RETEST", "BEARISH RANGE BREAKOUT + RETEST"),
        labels={1: "1  RANGE", 2: "2  BREAKOUT", 3: "3  RETEST", **LBL},
        tags=["breakout and retest", "range breakout", "support and resistance"], hashtags=["#breakout"],
        hooks=[
            ("Stop Chasing Breakouts. Do This Instead",
             "Most traders lose on breakouts because they chase. This setup waits for proof first."),
            ("Range Breakout and Retest in 40 Seconds",
             "This pattern shows up on almost every chart. It's called the range breakout and retest."),
            ("How to Filter Fake Breakouts",
             "Fake breakouts trap traders every day. The retest is how you filter them out."),
            ("The First Price Action Setup to Learn",
             "If you only learn one price action setup, make it this one."),
            ("Breakout and Retest: Entry, Stop, Target",
             "Want an entry with a clear stop and a clear target? Watch this breakout and retest."),
            ("Why Pros Wait for the Retest",
             "The breakout candle is not the entry. Here's why waiting for the retest matters."),
        ],
        lines={
            "p1": ["First, find a range. Price keeps bouncing between a clear high and a clear low. Mark both.",
                   "Step one: wait for price to go sideways. Mark the range high and the range low.",
                   "Start with a clean range, with at least two touches on top and two on the bottom."],
            "p2": ["Next, the breakout. A strong candle closes {beyond} the range {edge}. Don't jump in yet.",
                   "Then price breaks out. You want a big body closing {beyond} the {edge}, not just a wick.",
                   "Here's the breakout: a decisive close {beyond} the range {edge}. Most people chase it. We wait."],
            "p3": ["Now wait for the retest. Price comes back to the old range {edge}, and the level holds.",
                   "The key is the retest. Price pulls back to the broken level. {flip}",
                   "Be patient. Let price return to the level it just broke and prove it will hold."],
            "p4": ["Enter {side} when a candle rejects the level and closes back in the breakout direction.",
                   "Your entry is the confirmation candle after the retest. It closes {move}, and you go {side}.",
                   "When the retest candle rejects the level, that's your trigger to go {side}."],
            "p5": ["Stop goes just {opp} the retest {wick}. Target at least two times your risk.",
                   "Put your stop on the other side of the retest. Aim for two R. If the level fails, you're out small.",
                   "Risk is defined. Stop just {opp} the retest {wick}, first target at two times the risk."],
        }),
    "fakeout": dict(
        name="Failed Breakout (Fakeout)", build=build_fakeout, short="Fakeout",
        subtitle=("BULLISH FAKEOUT (FAILED BREAKDOWN)", "BEARISH FAKEOUT (FAILED BREAKOUT)"),
        labels={1: "1  RANGE", 2: "2  FAKE BREAKOUT", 3: "3  TRAP", **LBL},
        tags=["fakeout", "fake breakout", "failed breakout", "trap trading"], hashtags=["#fakeout"],
        hooks=[
            ("The Fake Breakout Trap Explained",
             "That breakout you just jumped into? It might be a trap. Here's how fakeouts work."),
            ("Trade the Trap, Not the Breakout",
             "Some of the cleanest trades come from breakouts that fail. This is the fakeout setup."),
            ("Why Breakouts Fail",
             "Breakouts fail all the time. When they do, this setup is waiting."),
            ("Fakeout Setup in 40 Seconds",
             "Learn to spot a fakeout before it traps you. Here's the whole setup in 40 seconds."),
        ],
        lines={
            "p1": ["First, mark a clean range. Price keeps bouncing between the same high and low.",
                   "Start with a range. At least two touches on top and two on the bottom.",
                   "Find a sideways range and draw the box. Everyone is watching these edges."],
            "p2": ["Then price breaks {opp} the range {wick}. It looks like a real breakout, and {trapped} jump in.",
                   "Here's the fake breakout. Price pokes {opp} the range {wick} and pulls in {trapped}.",
                   "Price slips {opp} the range {wick}. Breakout traders go {anti} right away."],
            "p3": ["But there's no follow-through. Those {trapped} are now trapped on the wrong side.",
                   "Watch what happens next. Price stalls, and the {trapped} are stuck.",
                   "No follow-through means the breakout is failing. The {trapped} are trapped."],
            "p4": ["Enter {side} when a candle closes back inside the range. That's the trap springing.",
                   "Your trigger is the close back inside the range. Go {side} right there.",
                   "The moment a candle closes back inside, you go {side}. Trapped traders now have to exit."],
            "p5": ["Stop goes just {opp} the fakeout {wick}. Target the other side of the range.",
                   "Put your stop {opp} the fake breakout {wick}. Your target is the opposite edge of the range.",
                   "Risk is small: stop just {opp} the fakeout. Target the range {edge}."],
        }),
    "sr_flip": dict(
        name="Support and Resistance Flip", build=build_sr_flip, short="Support and Resistance Flip",
        subtitle=("RESISTANCE BECOMES SUPPORT", "SUPPORT BECOMES RESISTANCE"),
        labels={1: "1  LEVEL", 2: "2  BREAK", 3: "3  FLIP", **LBL},
        tags=["support resistance flip", "role reversal", "support and resistance"],
        hashtags=["#supportandresistance"],
        hooks=[
            ("Support and Resistance Flip Explained",
             "Old resistance often turns into new support. Here's how to trade that flip."),
            ("The Level That Changes Sides",
             "One level, two jobs. First it blocks price, then it holds price."),
            ("Role Reversal: Simple Price Action",
             "This is called role reversal, and it's one of the cleanest setups on a chart."),
            ("Stop Ignoring Broken Levels",
             "A broken level isn't useless. It often becomes your best entry."),
        ],
        lines={
            "p1": ["First, find a level price has rejected more than once. Here, that's {old_lvl}.",
                   "Mark a level where price got rejected at least twice. That's your {old_lvl}.",
                   "Step one: spot a clear {old_lvl} level with multiple rejections."],
            "p2": ["Then price finally breaks {beyond} it with strong candles.",
                   "Next, a strong close {beyond} the level. The {old_lvl} is broken.",
                   "Here's the break: big candles push {beyond} the level. Don't chase it."],
            "p3": ["Now watch the pullback. {flip}",
                   "Price comes back to the level, and this time it holds. {flip}",
                   "This is the flip. The level that used to block price now protects it."],
            "p4": ["Enter {side} when a candle bounces off the level and closes {move}.",
                   "Your entry is the confirmation candle off the flipped level. Go {side}.",
                   "When the retest candle rejects the level, go {side}."],
            "p5": ["Stop goes just {opp} the retest {wick}. Target two times your risk.",
                   "Put the stop on the other side of the level. Aim for two R.",
                   "Stop just {opp} the retest. If the flip fails, you're out small. Target two R."],
        }),
    "trendline": dict(
        name="Trendline Break and Retest", build=build_trendline, short="Trendline Retest",
        subtitle=("BULLISH TRENDLINE BREAK + RETEST", "BEARISH TRENDLINE BREAK + RETEST"),
        labels={1: "1  TRENDLINE", 2: "2  BREAK", 3: "3  RETEST", **LBL},
        tags=["trendline break", "trendline retest", "trendline trading"], hashtags=["#trendline"],
        hooks=[
            ("Trendline Break and Retest Explained",
             "When a trendline breaks, most traders chase. The smarter play is the retest."),
            ("How to Trade a Trendline Break",
             "Trendlines don't last forever. Here's how to trade the moment one breaks."),
            ("Catch the Trend Change Early",
             "This setup helps you catch a trend change without guessing the turn."),
            ("Trendline Retest in 40 Seconds",
             "Here's the trendline break and retest, step by step, in 40 seconds."),
        ],
        lines={
            "p1": ["Start with a {counter_trend}. Connect at least three {swing}s with a trendline.",
                   "Draw a trendline through the {swing}s. Three touches make it worth watching.",
                   "Here's a {counter_trend}. Every {swing} touches the same line."],
            "p2": ["Then a strong candle closes {beyond} the trendline. The {counter_trend} is losing steam.",
                   "Now the break: price closes clearly {beyond} the line. Don't chase yet.",
                   "The trendline breaks with a strong close {beyond} it."],
            "p3": ["Wait for price to come back and retest the line from the other side.",
                   "Be patient. Price often pulls back to the broken trendline.",
                   "Here's the retest. Price returns to the line, and it holds."],
            "p4": ["When the retest holds and a candle closes {move}, go {side}.",
                   "Enter {side} on the confirmation candle after the retest.",
                   "That rejection off the line is your trigger. Go {side}."],
            "p5": ["Stop just {opp} the retest {wick}. Target two times your risk.",
                   "Your stop goes {opp} the retest. First target is two R.",
                   "Stop on the other side of the retest {wick}, target two R."],
        }),
    "flag": dict(
        name="Bull and Bear Flag", build=build_flag, short="Flag Pattern",
        subtitle=("BULL FLAG", "BEAR FLAG"),
        labels={1: "1  FLAGPOLE", 2: "2  FLAG", 3: "3  BREAKOUT", **LBL},
        tags=["bull flag", "bear flag", "flag pattern", "continuation pattern"], hashtags=["#flagpattern"],
        hooks=[
            ("The {flag_t} in 40 Seconds",
             "A strong move, a short pause, then another leg. That's the {flag}."),
            ("How to Trade a {flag_t}",
             "The {flag} is a continuation pattern. Here's how to trade it."),
            ("Trend Pause or Trend Over?",
             "Not every pullback ends the trend. Sometimes it's just a flag."),
            ("Continuation Patterns Made Simple",
             "Want to join a trend that's already moving? Learn the {flag}."),
        ],
        lines={
            "p1": ["First, a strong, fast move {dir}. That's the flagpole.",
                   "It starts with a sharp move {dir}. Several big candles in a row form the pole.",
                   "Look for a powerful push {dir}. That's your flagpole."],
            "p2": ["Then price pauses in a tight channel, drifting slightly against the move. That's the flag.",
                   "Next, a calm pullback in a small channel. Smaller candles, slight drift. That's the flag.",
                   "The trend takes a breather. Price drifts in a tight channel. Draw both lines."],
            "p3": ["Now the breakout: a candle closes {beyond} the flag. The trend is back.",
                   "Here it is. A strong candle breaks {beyond} the flag channel.",
                   "The pause ends with a strong close {beyond} the channel."],
            "p4": ["Enter {side} on the close of that breakout candle.",
                   "Your entry is the breakout candle's close. Go {side}.",
                   "Go {side} as soon as that candle closes outside the flag."],
            "p5": ["Stop just {opp} the flag {wick}. Target two times your risk.",
                   "Put your stop {opp} the flag. Target two R, or the length of the pole.",
                   "Stop goes just {opp} the flag {wick}. First target is two R."],
        }),
    "orb": dict(
        name="Opening Range Breakout", build=build_orb, short="Opening Range Breakout",
        subtitle=("BULLISH OPENING RANGE BREAKOUT", "BEARISH OPENING RANGE BREAKOUT"),
        labels={1: "1  OPENING RANGE", 2: "2  BREAKOUT", 3: "3  RETEST", **LBL},
        tags=["opening range breakout", "ORB strategy", "day trading strategy"], hashtags=["#openingrange"],
        hooks=[
            ("Opening Range Breakout Explained",
             "The first thirty minutes of the session can set up the whole day. This is the opening range breakout."),
            ("The First 30 Minutes Matter",
             "The first thirty minutes often set the tone. Here's how to trade them."),
            ("ORB Strategy in 40 Seconds",
             "Here's the opening range breakout with a retest, step by step."),
            ("Don't Trade the Open Blindly",
             "Trading the open without a plan is gambling. The opening range gives you one."),
        ],
        lines={
            "p1": ["Mark the high and low of the first thirty minutes after the open. That's the opening range.",
                   "Step one: wait thirty minutes after the open. Mark the high and the low.",
                   "The first thirty minutes build a box. That's your opening range."],
            "p2": ["Next, price breaks {beyond} the opening range {edge} with a strong close.",
                   "Then a strong candle closes {beyond} the range {edge}. Don't jump in yet.",
                   "Here's the breakout {beyond} the opening range. Most traders chase it."],
            "p3": ["Wait for the retest. Price pulls back to the range {edge}, and it holds.",
                   "Be patient. Let price come back to the broken range {edge}.",
                   "The retest is the filter. Price returns to the level and holds."],
            "p4": ["When the retest holds, enter {side} on the next strong candle.",
                   "Your trigger is the confirmation candle after the retest. Go {side}.",
                   "Enter {side} when price rejects the level and closes {move}."],
            "p5": ["Stop just {opp} the retest {wick}. Target two R.",
                   "Stop goes on the other side of the retest. Target two times your risk.",
                   "Keep the stop tight, just {opp} the retest {wick}. Aim for two R."],
        }),
    "sweep": dict(
        name="Stop Hunt / Liquidity Sweep", build=build_sweep, short="Liquidity Sweep",
        subtitle=("BULLISH LIQUIDITY SWEEP", "BEARISH LIQUIDITY SWEEP"),
        labels={1: "1  LIQUIDITY", 2: "2  SWEEP", 3: "3  RECLAIM", **LBL},
        tags=["liquidity sweep", "stop hunt", "smart money concepts"], hashtags=["#liquidity"],
        hooks=[
            ("Liquidity Sweep Explained",
             "Ever get stopped out right before price reverses? That's a liquidity sweep."),
            ("Why Your Stop Gets Hunted",
             "Your stop isn't unlucky. It's sitting where everyone else's is."),
            ("Equal {wick_t} Are a Magnet",
             "Equal {wick}s look like strong {base_lvl}. Often they're a magnet for price."),
            ("Stop Hunt Setup in 40 Seconds",
             "Here's how to trade the stop hunt instead of being the stop."),
        ],
        lines={
            "p1": ["Find equal {wick}s. Lots of traders put their stops just {opp} them. That's liquidity.",
                   "See these equal {wick}s? Stops pile up just {opp} them.",
                   "Mark the equal {wick}s. That's where the {stops} are sitting."],
            "p2": ["Then price spikes {opp} the level, triggers those {stops}, and snaps back.",
                   "Here's the sweep. A fast wick {opp} the {wick}s takes out the stops.",
                   "Price pushes {opp} the level just long enough to grab the liquidity."],
            "p3": ["The key is the reclaim. Price closes back {beyond} the level.",
                   "Then price reclaims the level, and the next candle confirms it.",
                   "Watch for the reclaim: a strong candle pushing back {beyond} the level."],
            "p4": ["Enter {side} on the confirmation candle after the reclaim.",
                   "Once it confirms, go {side}. The stop hunt is over.",
                   "Your trigger is that strong reclaim candle. Go {side}."],
            "p5": ["Stop just {opp} the sweep {wick}. Target two times your risk.",
                   "Stop goes beyond the sweep wick. If price gets back there, the idea is wrong. Target two R.",
                   "Put the stop {opp} the sweep {wick} and aim for two R."],
        }),
}
ROTATION = ["fakeout", "sr_flip", "trendline", "flag", "orb", "sweep"]   # evening slot, one per day


def pick_setup(rng):
    day = (datetime.datetime.now(datetime.timezone.utc).date() - datetime.date(2026, 1, 1)).days
    want = (os.environ.get("SETUP") or "").strip().lower()
    rotated = want == "rotate"
    if rotated:
        want = ROTATION[day % len(ROTATION)]
    elif want not in SETUPS:
        want = rng.choice(list(SETUPS))
    direction = (os.environ.get("DIRECTION") or "").strip().lower()
    if direction not in DIRS:
        if rotated:   # each setup comes back in the other direction next cycle
            direction = ["bull", "bear"][(day // len(ROTATION)) % 2]
        elif want == "breakout_retest":
            direction = ["bull", "bear"][day % 2]
        else:
            direction = rng.choice(["bull", "bear"])
    return want, direction


# ------------------------------------------------------------- scripts
def template_script(rng, setup, d):
    title, hook = rng.choice(setup["hooks"])
    seg = {"hook": hook, "outro": rng.choice(OUTROS)}
    for p in STEPS:
        seg[p] = rng.choice(setup["lines"][p])
    return fill(title, d), {k: fill(v, d) for k, v in seg.items()}


def ai_script(setup, d):
    """Optional: ask any OpenAI-compatible (free-tier) API for a fresh script."""
    key = (os.environ.get("AI_API_KEY") or "").strip()
    if not key:
        return None
    base = (os.environ.get("AI_BASE_URL") or "").strip().rstrip("/")
    model = (os.environ.get("AI_MODEL") or "").strip()
    if not base or not model:
        print("AI_API_KEY is set but AI_BASE_URL / AI_MODEL are missing - using built-in lines.")
        return None
    steps = "\n".join("- " + p + ": " + fill(setup["lines"][p][0], d) for p in STEPS)
    prompt = (
        "Write a script for a ~40 second vertical short that teaches the " + setup["name"] +
        " trading setup. The video shows a " + d["label"] + " example. The chart animates these "
        "steps in this exact order, so each key must explain only its own step:\n" + steps + "\n"
        "Return ONLY a JSON object with these keys: title, hook, p1, p2, p3, p4, p5, outro.\n"
        "- title: max 60 characters, no hashtags, no emojis\n"
        "- every other value: 1-2 short spoken sentences, max 22 words\n"
        "- hook: a scroll-stopping first line\n"
        "- outro: backtest or demo first, not financial advice, follow for more\n"
        "Keep the same direction and the same stop and target rules as the steps above. "
        "Use a fresh angle. No hype, no profit promises, plain spoken English."
    )
    body = json.dumps({
        "model": model, "temperature": 0.9,
        "messages": [
            {"role": "system", "content": "You write accurate, beginner-friendly trading education "
                                          "scripts for short vertical videos. You never promise profits."},
            {"role": "user", "content": prompt},
        ],
    }).encode()
    req = urllib.request.Request(base + "/chat/completions", data=body, headers={
        "Authorization": "Bearer " + key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            txt = json.load(r)["choices"][0]["message"]["content"]
        data = json.loads(re.search(r"\{.*\}", txt, re.S).group(0))
        seg = {p: re.sub(r"\s+", " ", str(data[p])).strip() for p in PHASES}
        title = str(data.get("title", "")).strip().strip('"')[:70]
        words = sum(len(s.split()) for s in seg.values())
        if not title or not 45 <= words <= 170:
            raise ValueError("unusable script (" + str(words) + " words)")
        print("Script written by AI.")
        return title, seg
    except Exception as e:  # any failure -> built-in lines, the run never breaks
        print("AI script failed, using built-in lines:", e)
        return None


# ------------------------------------------------------------------- voice
def _silence(path, secs):
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
        w.writeframes(b"\x00\x00" * int(secs * 44100))


PIPER_VOICE = (os.environ.get("PIPER_VOICE") or "en_US-ryan-high").strip()
PIPER_DIR = os.environ.get("PIPER_DIR") or "voices"
VOICE_USED = set()   # which engines actually spoke, reported at the end


def _ok(path):
    return os.path.exists(path) and os.path.getsize(path) > 1000   # a failed call can leave a 0-byte file


def _edge(text, out_mp3):
    import edge_tts  # free Microsoft neural voices, no key needed
    last = None
    for attempt in range(3):
        try:
            if os.path.exists(out_mp3):
                os.remove(out_mp3)
            asyncio.run(edge_tts.Communicate(text, VOICE, rate=TTS_RATE).save(out_mp3))
            if _ok(out_mp3):
                return True
            last = "empty audio file"
        except Exception as e:
            last = e
        import time
        time.sleep(2 + 3 * attempt)
    print("edge-tts failed after 3 tries:", last)
    return False


def _piper(text, out_wav):
    model = os.path.join(PIPER_DIR, PIPER_VOICE + ".onnx")
    if not os.path.exists(model):
        return False
    r = subprocess.run([sys.executable, "-m", "piper", "-m", PIPER_VOICE, "--data-dir", PIPER_DIR,
                        "-f", out_wav, "--", text], capture_output=True, text=True)
    if r.returncode != 0 or not _ok(out_wav):
        print("piper failed:", (r.stderr or "")[-300:])
        return False
    return True


def tts_segment(text, out_wav):
    if not text.strip():  # silent pause (quiz countdown)
        _silence(out_wav, COUNTDOWN)
        return COUNTDOWN
    src = None
    if _edge(text, out_wav + ".mp3"):                       # 1) natural Microsoft voice
        src = out_wav + ".mp3"; VOICE_USED.add("edge-tts (" + VOICE + ")")
    elif _piper(text, out_wav + ".piper.wav"):              # 2) natural offline neural voice
        src = out_wav + ".piper.wav"; VOICE_USED.add("piper (" + PIPER_VOICE + ")")
    elif shutil.which("espeak-ng"):                          # 3) robotic last resort
        if os.environ.get("CI") and (os.environ.get("ALLOW_ROBOT_VOICE") or "").lower() not in ("1", "true", "yes"):
            raise RuntimeError("Both natural voices failed - stopping instead of posting a robotic voice. "
                               "Check the 'edge-tts failed' / 'piper failed' lines above.")
        subprocess.run(["espeak-ng", "-v", "en-us", "-s", "165", "-w", out_wav + ".src.wav", text], check=True)
        src = out_wav + ".src.wav"; VOICE_USED.add("espeak-ng (robotic)")
    if src:
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", "apad=pad_dur=" + str(GAP),
                        "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", out_wav], check=True)
    else:
        if os.environ.get("CI"):
            raise RuntimeError("No text-to-speech available - refusing to make a silent video.")
        print("No TTS found - writing silence (local test only).")
        _silence(out_wav, max(1.5, len(text.split()) / 2.7) + GAP)
    with wave.open(out_wav) as w:
        return w.getnframes() / w.getframerate()


def make_voice(seg, work):
    durs, parts = [], []
    for i, p in enumerate(PHASES):
        path = os.path.join(work, str(i) + "_" + p + ".wav")
        durs.append(tts_segment(seg[p], path))
        parts.append(path)
    full = os.path.join(work, "voice.wav")
    with wave.open(full, "wb") as out:
        out.setnchannels(1); out.setsampwidth(2); out.setframerate(44100)
        for path in parts:
            with wave.open(path) as w:
                out.writeframes(w.readframes(w.getnframes()))
    return durs, full


# ----------------------------------------------------------- chart data
YKEYS = ("y", "y0", "y1", "ty", "ly")


def make_chart_data(setup, nrng, direction, fail=False):
    base = 100.0
    ch, reveal = setup["build"](nrng, base, fail)
    C = np.array(ch.C)
    ops = ch.ops
    if direction == "bear":  # mirror everything around the base price
        C = np.column_stack([2 * base - C[:, 0], 2 * base - C[:, 2], 2 * base - C[:, 1], 2 * base - C[:, 3]])
        for o in ops:
            for k in YKEYS:
                if k in o:
                    o[k] = 2 * base - o[k]
    s = ch.s
    ys = list(C[:, 1]) + list(C[:, 2]) + [o[k] for o in ops for k in YKEYS if k in o]
    return dict(C=C, ops=ops, span=s, n=len(C), reveal=reveal, bull=direction == "bull",
                ylo=min(ys) - 0.25 * s, yhi=max(ys) + 0.6 * s)



# ---------------------------------------------------------- tags + hashtags
# YouTube "Tags" box (hidden, max 500 chars) and visible hashtags, matched to each setup.
COMMON_TAGS = ["price action", "price action trading", "day trading", "day trading for beginners",
               "trading strategy", "trading for beginners", "technical analysis", "chart patterns",
               "candlestick patterns", "swing trading", "forex trading", "stock trading", "crypto trading",
               "trading education", "learn to trade"]
SEO = {
    "breakout_retest": dict(
        tags=["breakout and retest", "break and retest", "range breakout", "breakout trading",
              "retest strategy", "fake breakout", "support and resistance", "how to trade breakouts"],
        hashtags=["#breakout", "#breakoutandretest", "#rangebreakout", "#supportandresistance"]),
    "fakeout": dict(
        tags=["fakeout", "fake breakout", "false breakout", "failed breakout", "trap trading",
              "bull trap", "bear trap", "range trading"],
        hashtags=["#fakeout", "#fakebreakout", "#bulltrap", "#beartrap"]),
    "sr_flip": dict(
        tags=["support and resistance", "support resistance flip", "role reversal", "sr flip",
              "key levels", "support turns resistance", "resistance turns support", "breakout and retest"],
        hashtags=["#supportandresistance", "#keylevels", "#srflip", "#breakoutandretest"]),
    "trendline": dict(
        tags=["trendline break", "trendline retest", "trendline trading", "how to draw trendlines",
              "trend reversal", "break and retest", "trend trading", "trendline strategy"],
        hashtags=["#trendline", "#trendlinebreak", "#trendreversal", "#breakandretest"]),
    "flag": dict(
        tags=["bull flag", "bear flag", "flag pattern", "continuation pattern", "bull flag pattern",
              "bear flag pattern", "flag breakout", "momentum trading"],
        hashtags=["#bullflag", "#bearflag", "#flagpattern", "#continuationpattern"]),
    "orb": dict(
        tags=["opening range breakout", "ORB strategy", "opening range", "day trading strategy",
              "first 30 minutes", "market open strategy", "intraday trading", "breakout and retest"],
        hashtags=["#openingrangebreakout", "#orb", "#marketopen", "#intraday"]),
    "sweep": dict(
        tags=["liquidity sweep", "stop hunt", "smart money concepts", "liquidity grab", "SMC trading",
              "equal highs", "equal lows", "stop loss hunting"],
        hashtags=["#liquiditysweep", "#stophunt", "#smartmoney", "#smc"]),
}
COMMON_HASHTAGS = ["#priceaction", "#daytrading", "#tradingstrategy", "#technicalanalysis",
                   "#tradingforbeginners", "#chartpatterns", "#forex", "#stocks", "#crypto", "#trendingshorts"]


def build_tags(setup_id, direction, quiz):
    s = SEO[setup_id]
    side = ["bullish setup"] if direction == "bull" else ["bearish setup"]
    tags = s["tags"][:1] + (["trading quiz", "chart quiz"] if quiz else []) + s["tags"][1:] + side + COMMON_TAGS
    out, seen, total = [], set(), 0
    for t in tags:                      # YouTube allows 500 characters in total
        if t.lower() in seen:
            continue
        cost = len(t) + (2 if out else 0) + (2 if " " in t else 0)
        if total + cost > 480:
            break
        out.append(t); seen.add(t.lower()); total += cost
    # first 3 hashtags show above the title, so put the most relevant first; keep it to ~15
    hashes = s["hashtags"][:2] + (["#tradingquiz"] if quiz else []) + s["hashtags"][2:] + COMMON_HASHTAGS
    hs = []
    for h in hashes:
        if h not in hs:
            hs.append(h)
    return out, hs[:15]

# ------------------------------------------------------------------ render
def chunk_words(text, n=6):
    chunks, cur = [], []
    for w in text.split():
        cur.append(w)
        if len(cur) >= n or (re.search(r"[.!?,:;]$", w) and len(cur) >= 3):
            chunks.append(" ".join(cur)); cur = []
    if cur:
        chunks.append(" ".join(cur))
    return chunks


def caption_timeline(seg, durs):
    tl, t0 = [], 0.0
    for p, dur in zip(PHASES, durs):
        chunks = chunk_words(seg[p])
        speech = max(dur - GAP, 0.5)
        total = sum(len(c) for c in chunks)
        t = t0
        for c in chunks:
            dt = speech * len(c) / total
            tl.append((t, t + dt, c)); t += dt
        t0 += dur
    return tl


def draw_chart(ax, D, k, pi, label):
    C, n, bull, s = D["C"], D["n"], D["bull"], D["span"]

    def pick(t):
        return t if isinstance(t, str) else (t[0] if bull else t[1])

    ax.cla()
    ax.set_facecolor(BG)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
    ax.grid(True, color=GRID, lw=1.2); ax.set_axisbelow(True)
    ax.set_xlim(-1, n + 8); ax.set_ylim(D["ylo"], D["yhi"])
    right = n + 7.8
    tag = dict(fontsize=24, fontweight="bold", va="center", zorder=8,
               bbox=dict(boxstyle="round,pad=0.25", fc=BG, ec="none", alpha=0.85))
    ops = [o for o in D["ops"] if o["phase"] <= pi]

    for o in ops:  # background layers
        if o["kind"] == "zone":
            ax.fill_between([o["x0"], right], o["y0"], o["y1"], color=o["color"], alpha=o.get("alpha", 0.12), zorder=1)
        elif o["kind"] == "box":
            y0, y1 = sorted((o["y0"], o["y1"]))
            ax.add_patch(Rectangle((o["x0"], y0), o["x1"] - o["x0"], y1 - y0,
                                   fc=to_rgba(o["color"], 0.10), ec=o["color"], lw=2.5, zorder=1))
            ax.text(o["lx"], o["ly"], pick(o["label"]), color=o["color"], ha="left", va="center",
                    fontsize=24, fontweight="bold", zorder=8)
        elif o["kind"] == "seg":
            ax.plot([o["x0"], o["x1"]], [o["y0"], o["y1"]], color=o["color"], lw=3.5, zorder=2,
                    solid_capstyle="round")

    if k > 0:  # candles
        a = C[:k]; x = np.arange(k)
        op_, hi, lo, cl = a[:, 0], a[:, 1], a[:, 2], a[:, 3]
        col = np.where(cl >= op_, UP, DN)
        ax.vlines(x, lo, hi, colors=col, lw=3, zorder=3)
        ax.bar(x, np.maximum(np.abs(cl - op_), s * 0.012), bottom=np.minimum(op_, cl),
               width=0.66, color=col, zorder=4)

    for o in ops:  # lines, markers, labels
        kind = o["kind"]
        if kind == "hline":
            dashed = o.get("dashed", False)
            ax.hlines(o["y"], o["x0"], o.get("x1", right), colors=o["color"], lw=3,
                      linestyles="--" if dashed else "-", zorder=2 if dashed else 5)
            text = o.get("label")
            if "labels" in o:
                text = [t for ph, t in o["labels"] if ph <= pi][-1]
            if text and pi < o.get("until", 99):
                ax.text(right, o["y"], pick(text), color=o["color"], ha="right", **tag)
        elif kind == "circle":
            ax.scatter([o["x"]], [o["y"]], s=o.get("size", 2600), facecolors="none",
                       edgecolors=ACCENT, lw=4, zorder=7)
        elif kind == "text":
            ax.text(o["x"], o["ty"], pick(o["text"]), color=o.get("color", TEXT), ha=o.get("ha", "center"),
                    va="center", fontsize=o.get("size", 26), fontweight="bold", zorder=9)
        elif kind == "arrow":
            c = o.get("color", TEXT)
            ax.annotate(pick(o["text"]), xy=(o["x"], o["y"]), xytext=(o["tx"], o["ty"]), color=c,
                        fontsize=26, fontweight="bold", ha="center", va="center", zorder=9,
                        arrowprops=dict(arrowstyle="-|>", color=c, lw=3, mutation_scale=30))

    if label:
        ax.text(0.02, 0.975, label, transform=ax.transAxes, color=ACCENT, fontsize=32,
                fontweight="bold", va="top", ha="left", zorder=9)
    ax.text(0.98, 0.015, "Illustrative example", transform=ax.transAxes, color=MUTED,
            fontsize=18, ha="right", va="bottom", zorder=9)


class Canvas:
    """The 1080x1920 frame: title, chart, captions, quiz overlays, disclaimer."""

    def __init__(self, title, subtitle):
        self.fig = fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=BG)
        self.ax = fig.add_axes([0.05, 0.30, 0.90, 0.46])
        t_lines = textwrap.wrap(title.upper(), 18)
        fig.text(0.5, 0.885, "\n".join(t_lines), ha="center", va="center", color=TEXT,
                 fontsize=50 if len(t_lines) <= 2 else 42, fontweight="bold", linespacing=1.1)
        fig.text(0.5, 0.785, subtitle, ha="center", va="center", color=ACCENT, fontsize=26, fontweight="bold")
        stroke = [pe.withStroke(linewidth=9, foreground="black")]
        self.cap = fig.text(0.5, 0.19, "", ha="center", va="center", color=ACCENT, fontsize=50,
                            fontweight="bold", linespacing=1.15, path_effects=stroke)
        self.big = fig.text(0.5, 0.53, "", ha="center", va="center", color=TEXT, fontsize=240,
                            fontweight="bold", path_effects=[pe.withStroke(linewidth=16, foreground="black")])
        self.ch_a = fig.text(0.28, 0.272, "", ha="center", va="center", color=TARGET_C, fontsize=40,
                             fontweight="bold", path_effects=stroke)
        self.ch_b = fig.text(0.72, 0.272, "", ha="center", va="center", color=STOP_C, fontsize=40,
                             fontweight="bold", path_effects=stroke)
        if CHANNEL:
            fig.text(0.5, 0.075, CHANNEL, ha="center", color=TEXT, fontsize=28, fontweight="bold")
        fig.text(0.5, 0.04, "Education only - not financial advice", ha="center", color=MUTED, fontsize=22)

    def paint(self, D, st, caption):
        draw_chart(self.ax, D, st["k"], st["ops"], st["label"])
        self.cap.set_text("\n".join(textwrap.wrap(caption.upper(), 18)))
        self.big.set_text(st.get("big", ""))
        on = st.get("choices", False)
        self.ch_a.set_text("A = TARGET" if on else "")
        self.ch_b.set_text("B = STOP" if on else "")

    def rgba(self):
        self.fig.canvas.draw()
        return bytes(self.fig.canvas.buffer_rgba())

    def close(self):
        plt.close(self.fig)


# ------------------------------------------------- what is on screen, per moment
def lesson_state(D, labels):
    rv = D["reveal"]

    def fn(pi, tin, dur):
        prog = min(1.0, tin / max(dur * 0.85, 0.01))
        prev = 0 if pi == 0 else rv[pi - 1]
        k = int(round(prev + (rv[pi] - prev) * prog))
        return dict(k=k, ops=pi, label=labels.get(pi), big="", choices=False)

    return fn


def quiz_state(D, win):
    """Quiz: build the setup up to the entry, ask A/B, count down 3-2-1, then reveal."""
    rv, n = D["reveal"], D["n"]
    freeze = rv[4]                      # entry candle shown, stop + target drawn
    answer = "ANSWER: A" if win else "ANSWER: B"

    def ops_for(k):
        j = 0
        for p in range(1, 6):
            if k >= rv[p - 1]:
                j = p
        return j

    def fn(pi, tin, dur):
        prog = min(1.0, tin / max(dur * 0.85, 0.01))
        if pi == 0:
            k, label = int(round(rv[1] * prog)), "QUIZ"
        elif pi == 1:
            k, label = int(round(rv[1] + (freeze - rv[1]) * prog)), "QUIZ"
        elif pi in (2, 3):
            k, label = freeze, "A OR B?"
        elif pi == 4:
            k, label = int(round(freeze + (n - freeze) * prog)), answer
        else:
            k, label = n, answer
        ops = 6 if (pi >= 4 and k >= n) else min(ops_for(k), 5)
        big = str(max(1, 3 - int(tin))) if pi == 3 else ""
        return dict(k=k, ops=ops, label=label, big=big, choices=pi in (2, 3))

    return fn


QUIZ = dict(
    hooks=[
        ("Target or Stop? Trading Quiz", "Quiz time. Watch this setup and make your call before the answer."),
        ("Can You Call This Trade?", "Can you call this trade before the reveal? Let's find out."),
        ("Price Action Quiz: {short}", "Pause and test yourself. Does this trade win or lose?"),
        ("Would You Take This Trade?", "Today's quiz setup is the {short}. Would you take it?"),
    ],
    desc={
        "breakout_retest": "Price broke {beyond} the range, retested the level, and we went {side} on confirmation.",
        "fakeout": "Price faked a breakout {opp} the range, closed back inside, and we went {side}.",
        "sr_flip": "Old {old_lvl} broke, price came back to test it, and we went {side} off the flip.",
        "trendline": "The {counter_trend} line broke, the retest held, and we went {side}.",
        "flag": "Strong move {dir}, a tight flag, then a breakout. We went {side} on the breakout candle.",
        "orb": "Price broke the opening range {edge}, retested it, and we went {side}.",
        "sweep": "Price swept the equal {wick}s, reclaimed the level, and we went {side}.",
    },
    question=[
        "Does it hit the target, or the stop? A for target, B for stop. Answer in three.",
        "Your call. A, it hits the target. B, it hits the stop. Lock it in.",
        "A is target, B is stop. Comment your answer before the reveal.",
    ],
    reveal_win=[
        "Answer A. The level held, and price ran to the target.",
        "It's A. Clean follow-through, all the way to two R.",
        "A! Price kept going and hit the target.",
    ],
    reveal_fail=[
        "Answer B. The level failed, and price hit the stop.",
        "It's B. Stopped out. This one didn't work.",
        "B. Price reversed and took out the stop.",
    ],
    lesson_win=[
        "That's why we wait for confirmation instead of chasing.",
        "Patience at the level gave a clear entry and a clear target.",
        "Same rules every time. Clear entry, clear stop, clear target.",
    ],
    lesson_fail=[
        "No setup wins every time. That's why the stop goes in before the entry.",
        "The stop kept the loss small. Take it, and wait for the next one.",
        "Losses are part of trading. One R lost, then on to the next setup.",
    ],
    outro=[
        "Comment what you picked, and follow for tomorrow's quiz.",
        "How did you do? Follow for more chart quizzes. Not financial advice.",
        "Practice on a demo first. Follow for the next quiz.",
    ],
)


def quiz_script(rng, setup_id, setup, d, win):
    dd = dict(d, short=setup["short"])
    title, hook = rng.choice(QUIZ["hooks"])
    seg = {
        "hook": hook,
        "p1": QUIZ["desc"][setup_id],
        "p2": rng.choice(QUIZ["question"]),
        "p3": "",                                   # silent 3-2-1 countdown
        "p4": rng.choice(QUIZ["reveal_win" if win else "reveal_fail"]),
        "p5": rng.choice(QUIZ["lesson_win" if win else "lesson_fail"]),
        "outro": rng.choice(QUIZ["outro"]),
    }
    return fill(title, dd), {k: fill(v, dd) for k, v in seg.items()}


# ------------------------------------------------------------------ render
def render(canvas, seg, durs, D, state_fn, audio, out_path):
    starts = np.cumsum([0.0] + durs[:-1])
    tl = caption_timeline(seg, durs)
    nframes = int(math.ceil((sum(durs) + 0.6) * FPS))

    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba",
           "-s", str(W) + "x" + str(H), "-r", str(FPS), "-i", "-", "-i", audio,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
           "-af", "apad", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    last, frame = None, None
    for f in range(nframes):
        t = f / FPS
        pi = int(np.searchsorted(starts, t, side="right") - 1)
        st = state_fn(pi, t - starts[pi], durs[pi])
        text = next((c for a, b, c in tl if a <= t < b), "")
        key = (st["k"], st["ops"], st["label"], st["big"], st["choices"], text)
        if key != last:  # only redraw when something changed
            canvas.paint(D, st, text)
            frame = canvas.rgba()
            last = key
        proc.stdin.write(frame)
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg failed")
    canvas.close()


# -------------------------------------------------------------------- main
def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    work = os.path.join(OUT_DIR, "_work")
    os.makedirs(work, exist_ok=True)
    seed = int(os.environ.get("SEED") or random.SystemRandom().randrange(10**9))
    rng, nrng = random.Random(seed), np.random.default_rng(seed)
    fmt = (os.environ.get("FORMAT") or "auto").strip().lower()
    if fmt not in ("lesson", "quiz"):
        # QUIZ_DAYS (e.g. "Sat,Sun" or "daily") turns the evening rotating short into a quiz on those days
        days = [x.strip()[:3].lower() for x in (os.environ.get("QUIZ_DAYS") or "").split(",") if x.strip()]
        today = datetime.datetime.now(datetime.timezone.utc).strftime("%a").lower()
        evening = (os.environ.get("SETUP") or "").strip().lower() == "rotate"
        fmt = "quiz" if evening and (today in days or "dai" in days or "all" in days) else "lesson"
    quiz = fmt == "quiz"
    setup_id, direction = pick_setup(rng)
    setup, d = SETUPS[setup_id], DIRS[direction]
    subtitle = setup["subtitle"][0 if direction == "bull" else 1]
    print("Format:", fmt, "| setup:", setup_id, "| direction:", direction)

    if quiz:
        win = rng.random() < float(os.environ.get("QUIZ_WIN_RATE") or 0.6)
        title, seg = quiz_script(rng, setup_id, setup, d, win)
        D = make_chart_data(setup, nrng, direction, fail=not win)
        state_fn = quiz_state(D, win)
    else:
        win = True
        title, seg = ai_script(setup, d) or template_script(rng, setup, d)
        D = make_chart_data(setup, nrng, direction)
        state_fn = lesson_state(D, setup["labels"])
    print("Title:", title)

    durs, audio = make_voice(seg, work)
    out_mp4 = os.path.join(OUT_DIR, "short.mp4")
    render(Canvas(title, subtitle), seg, durs, D, state_fn, audio, out_mp4)

    tags, hashtags = build_tags(setup_id, direction, quiz)
    disclaimer = ("Educational content only - not financial advice. Trading involves risk of loss.\n"
                  "The chart is an illustrative example, not a real trade. Script and voice made with AI.")
    if quiz:
        blurb = "Make your call before the reveal: A = target, B = stop. Comment your answer!"
        body = blurb
    else:
        blurb = seg["hook"]
        body = " ".join(seg[p] for p in PHASES)
    hashline = " ".join(hashtags)
    meta = {
        "title": (title + " #shorts")[:100],
        "description": (title + "\n\n" + body + "\n\n" + disclaimer + "\n\n" + hashline)[:4900],
        "caption": (title + "\n\n" + blurb + "\n\n" + disclaimer + "\n\n" + hashline)[:2200],
        "tags": tags,
        "tags_text": ", ".join(tags),
        "hashtags": hashline,
        "format": fmt, "setup": setup_id, "direction": direction,
        "quiz_answer": ("A" if win else "B") if quiz else None,
        "voice": ", ".join(sorted(VOICE_USED)) or "none",
        "seed": seed, "seconds": round(sum(durs), 1),
        "created_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    with open(os.path.join(OUT_DIR, "metadata.json"), "w") as fh:
        json.dump(meta, fh, indent=2)
    shutil.rmtree(work, ignore_errors=True)
    print("Done:", out_mp4, "(" + str(meta["seconds"]) + "s,", fmt, setup_id, direction + ", seed", str(seed) + ")")


if __name__ == "__main__":
    main()
