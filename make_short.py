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
import urllib.request
import wave

import numpy as np

import registry
import candle_patterns  # noqa: E402  (candlestick pattern Shorts data)
import strategy_patterns  # noqa: E402  (chart-pattern strategy Shorts data, posted with a button)
import psych_patterns  # noqa: E402  (psychology & risk Shorts data, Mon/Wed/Fri 6 PM)
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.patheffects as pe  # noqa: E402
from matplotlib.colors import to_rgba  # noqa: E402
from matplotlib.text import Text
from matplotlib.patches import Rectangle  # noqa: E402

# ----------------------------------------------------------------- settings
W, H, FPS = 1080, 1920, 24
HOOK_SECONDS = 1.0      # big title card at the start of every Short
LOOP_SECONDS = 0.5      # end fades into the first frame so the Short loops smoothly
OUT_DIR = os.environ.get("OUT_DIR", "output")
CHANNEL = (os.environ.get("CHANNEL_NAME") or "").strip()          # shown at the bottom, optional
VOICE = (os.environ.get("TTS_VOICE") or "en-US-AndrewNeural").strip()
TTS_RATE = (os.environ.get("TTS_RATE") or "+5%").strip()
GAP = 0.35                                                          # pause after each sentence (s)
COUNTDOWN = 3.0                                                     # silent 3-2-1 in quiz shorts (s)

BG, GRID, TEXT, MUTED = "#0b0f17", "#1a2130", "#ffffff", "#8b93a7"
UP, DN = "#26a69a", "#ef5350"
ACCENT, LEVEL = "#ffd400", "#f5a623"
ZONE_C = "#9aa0aa"   # owner Dec 7: grey zone box (TradingView style)
SCALE_C = "#ff9800"
ENTRY_C, STOP_C, TARGET_C = "#4fc3f7", "#ef5350", "#66bb6a"

PHASES = ["hook", "p1", "p2", "p3", "p4", "p5", "outro"]
STEPS = PHASES[1:6]

DIRS = {
    "bull": dict(beyond="above", edge="high", body_edge="top", side="long", anti="short", move="higher", opp="below",
                 wick="low", wick_t="Lows", label="BULLISH", trend="uptrend", trend_a="an uptrend", counter_trend="downtrend",
                 swing="lower high", dir="up", trapped="sellers", old_lvl="resistance",
                 base_lvl="support", stops="sell stops", flag="bull flag", flag_t="Bull Flag",
                 flip="Old resistance becomes new support.", tl_dir="rising", tl_pts="higher lows",
                 struct_old="lower highs and lower lows", struct_new="Higher highs and higher lows", struct_new_l="higher highs and higher lows",
                 hl_new="higher low", hh_new="higher high"),
    "bear": dict(beyond="below", edge="low", body_edge="bottom", side="short", anti="long", move="lower", opp="above",
                 wick="high", wick_t="Highs", label="BEARISH", trend="downtrend", trend_a="a downtrend", counter_trend="uptrend",
                 swing="higher low", dir="down", trapped="buyers", old_lvl="support",
                 base_lvl="resistance", stops="buy stops", flag="bear flag", flag_t="Bear Flag",
                 flip="Old support becomes new resistance.", tl_dir="falling", tl_pts="lower highs",
                 struct_old="higher highs and higher lows", struct_new="Lower highs and lower lows", struct_new_l="lower highs and lower lows",
                 hl_new="lower high", hh_new="lower low"),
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
def run_plan(r, n):
    """Owner's rule (Dec 6, 2026): a run into the target is 2-5 candles, mostly the trade's colour, with
    1-2 small candles the other way (buyers AND sellers). Returns the 0-based candles that go against
    the trade: never the last candle (it reaches the target), never two in a row."""
    if n < 2:
        return set()
    if n == 2:
        return {0}
    k = 1 if n == 3 else int(r.integers(1, 3))
    slots = list(range(1, n - 1))
    out = set()
    for s_ in r.permutation(slots):
        s_ = int(s_)
        if len(out) >= k:
            break
        if s_ - 1 not in out and s_ + 1 not in out:
            out.add(s_)
    return out


def run_length(r, dist=None, ch=None, hi=5):
    """2-5 candles from the entry into the target (owner's rule, Dec 6, 2026). When the target is far,
    fewer candles would mean one giant candle, so the run uses enough candles that each trade-colour
    candle stays a normal size (still never more than 5)."""
    lo = 2
    if dist and ch is not None and len(ch.C) >= 3:
        bodies = [abs(c[3] - c[0]) for c in ch.C]
        typ = max(float(np.median(bodies)), 0.08 * ch.s)
        need = int(math.ceil(abs(dist) / (1.5 * typ))) + 1      # + 1 for the small candle the other way
        lo = max(2, min(hi, need))
    return int(r.integers(lo, hi + 1))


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

    def walk(self, target, n, noise=0.06, cap_hi=None, cap_lo=None, last_h=None, last_l=None, against=()):
        """against = candle numbers (1..n-1) that close a little the other way (a small pullback candle)."""
        start, idx = self.p, None
        step = (target - start) / max(n, 1)
        for k in range(1, n + 1):
            c = start + (target - start) * k / n
            if k < n:
                c += self.u(-noise, noise)
            if k in against and k < n:
                c = self.p - np.sign(step) * abs(step) * self.r.uniform(0.2, 0.4)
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

    def trade(self, entry, stop, i_en, target=None, target_label=None, n_follow=None,
              rr=2, x0=None, entry_label="ENTRY", scale=False, used=0):
        """Entry/stop/target lines + risk zones, then candles that run to the target.
        rr = reward:risk (2 = 2R, 1 = 1:1). scale = also draw the 80/80 line."""
        target = entry + rr * (entry - stop) if target is None else target
        if target_label is None:
            target_label = "1:1 TP" if rr == 1 else "TARGET " + str(rr) + "R"
        x0 = i_en - 0.4 if x0 is None else x0
        if scale:
            e80 = entry + 0.8 * (target - entry)
            self.op("hline", 5, y=e80, x0=x0, color=SCALE_C, label="80%: CLOSE 80%")
        self.op("hline", 4, y=entry, x0=x0, color=ENTRY_C, label=entry_label)
        self.op("hline", 5, y=stop, x0=x0, color=STOP_C, label="STOP")
        self.op("hline", 5, y=target, x0=x0, color=TARGET_C, label=target_label)
        self.op("zone", 5, x0=x0, y0=entry, y1=target, color=TARGET_C, alpha=0.12)
        self.op("zone", 5, x0=x0, y0=entry, y1=stop, color=STOP_C, alpha=0.16)
        risk = entry - stop
        if self.fail:  # the trade does not work: small push, then through the stop
            for k, m in enumerate((0.30, 0.12, -0.35, -1.15, -1.45, -1.6)):
                self.bar(entry + m * risk, l=(stop - 0.3 * risk) if k == 3 else None)
            low = float(np.min(np.array(self.C)[i_en:, 2]))
            self.op("text", 6, x=self.i + 1.5, ty=low - 0.3 * self.s, text="STOPPED OUT", color=STOP_C)
        else:
            floor = entry - 0.3 * risk
            if n_follow is None:                      # owner's rule: 2-5 candles into the target
                hi_run = 8 if (used and rr == 2) else 5      # owner Dec 7: 2:1 Two-Candle runs may use up to 8 candles
                n_follow = run_length(self.r, target - self.p, self, hi=hi_run)
                if used:                              # candles already between entry and target count too
                    n_follow = max(1, min(n_follow, hi_run) - used)   # whole run incl. those candles
            against = run_plan(self.r, n_follow)      # 1-2 small candles the other way
            first = self.i
            for k in range(n_follow):
                left = n_follow - k
                step = (target - self.p) / left
                if k == n_follow - 1:
                    self.bar(target - 0.03 * self.s, h=target + 0.02 * self.s)
                elif k in against:                    # sellers push back a little - the stop is never touched
                    c = max(self.p - min(self.u(0.05, 0.14), 0.35 * abs(step)), floor + 0.03 * self.s)
                    self.bar(c, wick=(0.01, 0.05), cap_lo=floor, cap_hi=target - 0.05 * self.s)
                else:
                    goal = self.p + step * self.r.uniform(0.85, 1.25)
                    goal = min(goal, target - 0.08 * self.s)
                    if goal <= self.p + 0.02 * self.s:
                        goal = self.p + 0.3 * (target - self.p)
                    self.bar(goal, cap_lo=floor, cap_hi=target - 0.02 * self.s)
            self.follow = (first, self.i)
            self.op("keep", 0, x0=first - 0.5, x1=self.i)     # chart variety never adds candles to the run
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

    def L(a, b):
        return int(r.integers(a, b + 1))

    t1 = to_line(L(2, 3))
    down(L(2, 4), r.uniform(0.65, 0.95))
    t2 = to_line(L(2, 4))
    down(L(2, 4), r.uniform(0.7, 1.0))
    t3 = to_line(L(2, 4))
    down(L(2, 4), r.uniform(0.6, 0.85))
    n_up = L(2, 3)
    ch.walk(line(ch.i + n_up - 1) - 0.15 * s, n_up, cap_hi=cap)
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
    top = bot + r.uniform(1.1, 1.6) * s             # owner (Dec 6 2026): every flag chart is one of a kind
    ch = Chart(r, s, bot + 0.05 * s)
    ch.fail = fail
    for _ in range(int(r.integers(2, 6))):
        ch.bar(bot + ch.u(-0.06, 0.08), wick=(0.02, 0.05))
    i_p0 = ch.i
    n_pole = int(r.integers(4, 8))
    for k in range(1, n_pole + 1):
        if k == n_pole:
            ch.bar(top - 0.02 * s, h=top, l=ch.p - 0.02 * s)
        else:
            c = bot + (top - bot) * k / n_pole + ch.u(-0.04, 0.02)
            ch.bar(c, h=c + ch.u(0.01, 0.05), l=ch.p - ch.u(0.01, 0.04))
    i_f0 = ch.i
    fm, w = -r.uniform(0.03, 0.075) * s, r.uniform(0.34, 0.5) * s

    def upl(x):
        return top + 0.03 * s + fm * (x - i_f0)

    def lol(x):
        return upl(x) - w

    for k in range(int(r.choice([5, 7, 9]))):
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
    ch.op("text", 2, x=i_f0 + 3, ty=max(upl(i_f0 + 3), top) + 0.38 * s, text="FLAG", color=LEVEL)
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
    n_ = lambda a, b: int(r.integers(a, b + 1))       # owner (Dec 6 2026): every sweep chart is one of a kind
    ch.walk(L + r.uniform(0.4, 0.6) * s, n_(3, 5), cap_lo=L + 0.02 * s)
    t1 = ch.walk(L + 0.08 * s, n_(2, 3), cap_lo=L, last_l=L)
    ch.walk(L + r.uniform(0.5, 0.75) * s, n_(2, 4), cap_lo=L + 0.1 * s)
    t2 = ch.walk(L + 0.08 * s, n_(2, 4), cap_lo=L, last_l=L + 0.01 * s)
    ch.walk(L + r.uniform(0.35, 0.55) * s, n_(2, 4), cap_lo=L + 0.1 * s)
    ch.walk(L + 0.18 * s, n_(1, 3), cap_lo=L + 0.04 * s)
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


# ---- 8. support / resistance bounce (two-candle)
def build_sr_bounce(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    S = base - 0.6 * s
    ch = Chart(r, s, S + 1.3 * s)
    ch.fail = fail
    ch.walk(S + 0.45 * s, 3, cap_lo=S + 0.02 * s)
    t1 = ch.walk(S + 0.06 * s, 2, cap_lo=S, last_l=S)
    ch.walk(S + 0.75 * s, 3, cap_lo=S + 0.1 * s)
    ch.walk(S + 0.12 * s, 4, cap_lo=S + 0.03 * s)
    i_rj = ch.bar(S + 0.42 * s, h=S + 0.47 * s, l=S - 0.04 * s)          # candle 1: rejection close
    entry = ch.C[i_rj][1]
    i_rt = ch.bar(S + 0.30 * s, h=ch.p + 0.02 * s, l=S + 0.22 * s)        # candle 2: retrace
    stop = ch.C[i_rt][2] - 0.04 * s
    i_en = ch.bar(entry + 0.14 * s, h=entry + 0.17 * s, l=ch.p - 0.02 * s)
    ch.op("hline", 1, y=S, x0=t1 - 0.6, color=LEVEL, label=("SUPPORT", "RESISTANCE"), dashed=True, until=4)
    ch.op("circle", 1, x=t1, y=S, size=1300)
    ch.op("arrow", 2, x=i_rj, y=S - 0.04 * s, tx=i_rj - 5, ty=S - 0.5 * s, text="REJECTION CLOSE", color=ACCENT)
    ch.op("arrow", 3, x=i_rt, y=ch.C[i_rt][2], tx=i_rt + 4, ty=S - 0.45 * s, text="RETRACE", color=ACCENT)
    ch.trade(entry, stop, i_en, rr=1, x0=i_rj - 0.4, entry_label=("BUY ENTRY", "SELL ENTRY"), scale=True)
    return ch, [t1 + 4, i_rj, i_rj + 1, i_rt + 1, i_en + 1, ch.i, ch.i]


# ---- 9. trendline bounce (two-candle)
def build_trendline_bounce(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    m = r.uniform(0.06, 0.08) * s
    y0 = base - 1.1 * s

    def line(x):
        return y0 + m * x

    def floor(x):
        return line(x) + 0.005 * s

    ch = Chart(r, s, line(0) + 0.3 * s)
    ch.fail = fail
    t1 = ch.bar(line(0) + 0.22 * s, l=line(0))

    def up(n, height):
        j = ch.i + n - 1
        ch.walk(line(j) + height * s, n, cap_lo=floor)

    def to_line(n):
        j = ch.i + n - 1
        return ch.walk(line(j) + ch.u(0.08, 0.14), n, cap_lo=floor, last_l=line(j))

    def L(a, b):
        return int(r.integers(a, b + 1))

    up(L(3, 5), r.uniform(0.7, 1.0))
    t2 = to_line(L(2, 4))
    up(L(3, 5), r.uniform(0.75, 1.05))
    n_dn = L(2, 4)
    ch.walk(line(ch.i + n_dn - 1) + 0.16 * s, n_dn, cap_lo=floor)
    i = ch.i
    i_rj = ch.bar(line(i) + 0.42 * s, h=line(i) + 0.46 * s, l=line(i))   # candle 1: rejection at the line
    entry = ch.C[i_rj][1]
    i = ch.i
    i_rt = ch.bar(line(i) + 0.26 * s, h=ch.p + 0.02 * s, l=line(i) + 0.18 * s)   # candle 2: retrace
    stop = ch.C[i_rt][2] - 0.04 * s
    i_en = ch.bar(entry + 0.14 * s, h=entry + 0.17 * s, l=ch.p - 0.02 * s)
    ch.op("seg", 1, x0=-0.5, y0=line(-0.5), x1=i_en + 3, y1=line(i_en + 3), color=LEVEL)
    ch.op("text", 1, x=1.0, ty=line(1.0) - 0.3 * s, text="TRENDLINE", color=LEVEL, ha="left")
    ch.op("circle", 1, x=t1, y=line(t1), size=1100)
    ch.op("circle", 1, x=t2, y=line(t2), size=1100)
    ch.op("arrow", 2, x=i_rj, y=line(i_rj), tx=i_rj - 3, ty=line(i_rj) - 0.85 * s, text="REJECTION", color=ACCENT)
    ch.op("arrow", 3, x=i_rt, y=ch.C[i_rt][2], tx=i_rt + 3.5, ty=line(i_rt) - 0.45 * s, text="RETRACE", color=ACCENT)
    ch.trade(entry, stop, i_en, rr=1, x0=i_rj - 0.4, entry_label=("BUY ENTRY", "SELL ENTRY"), scale=True)
    return ch, [t2 + 1, i_rj, i_rj + 1, i_rt + 1, i_en + 1, ch.i, ch.i]


# ---- 10. impulse breakout (live break)
def build_impulse(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    S = base + 0.1 * s
    ch = Chart(r, s, S - 0.3 * s)
    ch.fail = fail
    n_ = lambda a, b: int(r.integers(a, b + 1))       # owner (Dec 6 2026): every impulse chart is one of a kind
    ch.walk(S - 0.15 * s, n_(1, 3), cap_hi=S - 0.01 * s)
    t1 = ch.bar(S - 0.12 * s, h=S)
    ch.walk(S - r.uniform(0.35, 0.55) * s, n_(2, 4), cap_hi=S - 0.05 * s)
    ch.walk(S - r.uniform(0.7, 1.05) * s, n_(2, 4), cap_hi=S - 0.1 * s)
    ch.walk(S - r.uniform(0.25, 0.45) * s, n_(1, 3), cap_hi=S - 0.05 * s)
    i_m = ch.bar(S + 0.5 * s, h=S + 0.62 * s, l=ch.p - 0.03 * s)        # momentum candle
    entry = ch.C[i_m][1]
    i_c = ch.bar(entry + 0.16 * s, o=ch.p - 0.04 * s, l=S + 0.28 * s, h=entry + 0.2 * s)   # live break
    stop = ch.C[i_c][2] - 0.03 * s
    ch.op("hline", 1, y=S, x0=-0.5, color=LEVEL, label="S/R ZONE", dashed=True, until=4)
    ch.op("circle", 1, x=t1, y=S, size=1300)
    ch.op("arrow", 2, x=i_m, y=(ch.C[i_m][0] + ch.C[i_m][3]) / 2, tx=i_m - 5, ty=S + 0.75 * s,
          text="MOMENTUM CLOSE", color=ACCENT)
    ch.op("arrow", 3, x=i_c, y=ch.C[i_c][1], tx=i_c + 4, ty=ch.C[i_c][1] + 0.45 * s, text="LIVE BREAK", color=ACCENT)
    ch.trade(entry, stop, i_c, rr=1, x0=i_m - 0.4, entry_label=("IMPULSE BUY", "IMPULSE SELL"), scale=True)
    return ch, [t1 + 1, i_m, i_m + 1, i_c + 1, i_c + 1, ch.i, ch.i]


# ---- 11. wick poke vs full body close
def build_body_close(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    R = base + 0.3 * s
    ch = Chart(r, s, R - 0.6 * s)
    ch.fail = fail
    ch.walk(R - 0.25 * s, 3, cap_hi=R - 0.02 * s)
    t1 = ch.bar(R - 0.15 * s, h=R)
    ch.walk(R - 0.55 * s, 2, cap_hi=R - 0.05 * s)
    ch.walk(R - 0.15 * s, 3, cap_hi=R - 0.03 * s)
    i_w = ch.bar(R - 0.06 * s, h=R + 0.5 * s, l=ch.p - 0.03 * s)        # wick poke, body closes back inside
    w_hi = ch.C[i_w][1]
    ch.walk(R - 0.75 * s, 3, cap_hi=R - 0.05 * s)
    ch.walk(R - 0.2 * s, 4, cap_hi=R - 0.03 * s)
    i_bo = ch.bar(R + 0.38 * s, h=R + 0.43 * s, l=ch.p - 0.03 * s)      # full body close
    entry = ch.C[i_bo][1]
    ch.bar(R + 0.24 * s, h=ch.p + 0.02 * s, l=R + 0.18 * s)
    i_rt = ch.bar(R + 0.26 * s, l=R - 0.05 * s, h=R + 0.33 * s)          # retest
    stop = ch.C[i_rt][2] - 0.04 * s
    i_en = ch.bar(entry + 0.14 * s, h=entry + 0.17 * s, l=ch.p - 0.02 * s)
    ch.op("hline", 1, y=R, x0=-0.5, color=LEVEL, label=("RESISTANCE", "SUPPORT"), dashed=True, until=4)
    ch.op("circle", 1, x=t1, y=R, size=1300)
    ch.op("arrow", 2, x=i_w, y=w_hi, tx=i_w - 1.5, ty=w_hi + 0.35 * s, text="WICK ONLY = SKIP", color=STOP_C)
    ch.op("arrow", 3, x=i_bo, y=R + 0.1 * s, tx=i_bo + 3, ty=R - 1.0 * s, text="BODY CLOSE = TAKE", color=TARGET_C)
    ch.trade(entry, stop, i_en, rr=1, x0=i_bo - 0.4, entry_label=("BUY ENTRY", "SELL ENTRY"), scale=True)
    return ch, [5, i_w, i_w + 4, i_bo + 1, i_en + 1, ch.i, ch.i]


# ---- 12. clean traffic vs chop
def build_chop_filter(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    c0 = base - 0.4 * s
    ch = Chart(r, s, c0)
    ch.fail = fail
    n_ch = int(r.integers(9, 16))              # how long the chop lasts - different every time
    amp, wk = r.uniform(0.10, 0.17), r.uniform(0.24, 0.36)
    for _ in range(n_ch):
        c = c0 + ch.u(-amp, amp)
        ch.bar(c, h=max(ch.p, c) + ch.u(0.15, wk), l=min(ch.p, c) - ch.u(0.15, wk))
    arr = np.array(ch.C)
    lo, hi = float(arr[:, 2].min()), float(arr[:, 1].max())
    i_cl = ch.i
    n_tr = int(r.integers(3, 6))
    step = 0.78 / n_tr                         # same total move, split over 3-5 candles
    for _ in range(n_tr):
        c = ch.p + ch.u(step * 0.85, step * 1.1)
        ch.bar(c, h=c + ch.u(0.02, 0.05), l=ch.p - ch.u(0.01, 0.03))
    entry = ch.C[ch.i - 1][1]
    i_pb = ch.bar(ch.p - 0.14 * s, h=ch.p + 0.02 * s, l=ch.p - 0.19 * s)  # small pullback
    stop = ch.C[i_pb][2] - 0.04 * s
    i_en = ch.bar(entry + 0.12 * s, h=entry + 0.15 * s, l=ch.p - 0.02 * s)
    ch.op("box", 1, x0=-0.5, x1=n_ch - 0.5, y0=lo, y1=hi, color=STOP_C, label="CHOP = SKIP", lx=-0.4,
          ly=hi + 0.15 * s)
    ch.op("text", 2, x=(n_ch - 1) / 2, ty=lo - 0.2 * s, text="WICKS BOTH WAYS", color=MUTED, size=22)
    ch.op("arrow", 3, x=i_cl + 1, y=ch.C[i_cl + 1][3], tx=i_cl - 3, ty=hi + 0.65 * s, text="CLEAN TRAFFIC",
          color=TARGET_C)
    ch.trade(entry, stop, i_en, rr=1, x0=i_pb - 0.4, entry_label=("BUY ENTRY", "SELL ENTRY"), scale=True)
    return ch, [n_ch // 2, n_ch, n_ch, i_pb, i_en + 1, ch.i, ch.i]


# ---- 13. market structure + break of structure (concept, no trade)
def build_structure(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    ch = Chart(r, s, base + 1.2 * s)
    ch.bar(base + 1.15 * s)
    def L(a, b):                       # random leg length, so the picture changes every time
        return int(r.integers(a, b + 1))

    def j():                           # small random shift of each swing (keeps the LL/LH order)
        return r.uniform(-0.04, 0.04) * s

    i_ll1 = ch.walk(base + 0.45 * s + j(), L(2, 4), last_l=base + 0.38 * s)
    i_lh1 = ch.walk(base + 0.85 * s + j(), L(1, 3), last_h=base + 0.92 * s + j())
    i_ll2 = ch.walk(base + 0.05 * s + j(), L(2, 4), last_l=base - 0.02 * s)
    i_lh2 = ch.walk(base + 0.48 * s + j(), L(1, 3), last_h=base + 0.55 * s + j())
    lh2 = ch.C[i_lh2][1]
    i_ll3 = ch.walk(base - 0.35 * s + j(), L(2, 4), last_l=base - 0.42 * s + j())
    ch.walk(lh2 - 0.15 * s, L(1, 2))
    i_bos = ch.bar(lh2 + 0.25 * s, h=lh2 + 0.3 * s, l=ch.p - 0.03 * s)
    ch.walk(lh2 + 0.45 * s, L(1, 2), last_h=lh2 + 0.5 * s)
    i_hl = ch.walk(base + 0.15 * s + j(), L(2, 3), last_l=base + 0.08 * s)
    i_hh2 = ch.walk(lh2 + 0.75 * s + j(), L(2, 4), last_h=lh2 + 0.82 * s)
    i_hl2 = ch.walk(lh2 + 0.25 * s + j(), L(1, 3), last_l=lh2 + 0.18 * s)
    ch.walk(lh2 + 1.0 * s, L(1, 3))
    C = ch.C

    def tag(ph, i, txt, high):
        y = C[i][1] if high else C[i][2]
        ch.op("text", ph, x=i, ty=y + (0.2 if high else -0.2) * s, text=txt, color=TEXT, size=24)

    for i in (i_ll1, i_ll2, i_ll3):
        tag(1, i, ("LL", "HH"), False)
    for i in (i_lh1, i_lh2):
        tag(1, i, ("LH", "HL"), True)
    ch.op("hline", 2, y=lh2, x0=i_lh2 - 0.3, color=LEVEL, dashed=True,
          label=("LAST LOWER HIGH", "LAST HIGHER LOW"), until=5)
    ch.op("arrow", 3, x=i_bos, y=C[i_bos][3], tx=i_bos - 2.5, ty=lh2 + 0.55 * s, text="BOS", color=ACCENT)
    ch.op("circle", 4, x=i_hl, y=C[i_hl][2], size=1600)
    ch.op("text", 4, x=i_hl + 0.8, ty=C[i_hl][2] - 0.2 * s, text=("HIGHER LOW", "LOWER HIGH"), color=ACCENT,
          ha="left", size=24)
    tag(5, i_hh2, ("HH", "LL"), True)
    tag(5, i_hl2, ("HL", "LH"), False)
    ch.op("text", 5, x=i_hh2 - 1, ty=C[i_hh2][1] + 0.5 * s, text=("NEW UPTREND", "NEW DOWNTREND"), color=ACCENT)
    return ch, [i_lh1 + 1, i_ll3 + 1, i_ll3 + 1, i_bos + 1, i_hl + 1, ch.i, ch.i]


# ---- 14. the 80/80 scaling rule (trade management, no quiz)
def build_scaling_8080(r, base, fail=False):
    s = r.uniform(3.0, 4.5)
    S = base - 0.5 * s
    ch = Chart(r, s, S - 0.6 * s)
    ch.walk(S - 0.2 * s, 3, cap_hi=S - 0.02 * s)
    ch.walk(S - 0.5 * s, 2, cap_hi=S - 0.05 * s)
    ch.walk(S - 0.1 * s, 2, cap_hi=S - 0.02 * s)
    entry = S + 0.25 * s
    i_en = ch.bar(entry, h=entry + 0.04 * s, l=ch.p - 0.03 * s)
    stop = S - 0.35 * s
    risk = entry - stop
    tp = entry + risk
    e80 = entry + 0.8 * risk
    n1 = run_length(r, e80 - ch.p, ch)
    i_80 = ch.walk(e80, n1, last_h=e80 + 0.01 * s, cap_lo=entry + 0.05 * s, cap_hi=e80 + 0.01 * s,
                   against={a_ + 1 for a_ in run_plan(r, n1)})
    ch.walk(entry + 0.35 * risk, 2, cap_lo=entry + 0.2 * risk)
    n2 = run_length(r, tp - ch.p, ch)
    i_tp = ch.walk(tp, n2, last_h=tp + 0.02 * s, cap_lo=entry + 0.3 * risk, cap_hi=tp + 0.02 * s,
                   against={a_ + 1 for a_ in run_plan(r, n2)})
    ch.bar(tp - 0.03 * s)
    x0 = i_en - 0.4
    ch.op("hline", 1, y=entry, x0=x0, color=ENTRY_C, label=("BUY ENTRY", "SELL ENTRY"), until=4)
    ch.op("hline", 2, y=stop, x0=x0, color=STOP_C, label="STOP", upto=4)
    ch.op("hline", 2, y=tp, x0=x0, color=TARGET_C, label="1:1 TP")
    ch.op("zone", 2, x0=x0, y0=entry, y1=tp, color=TARGET_C, alpha=0.12)
    ch.op("zone", 2, x0=x0, y0=entry, y1=stop, color=STOP_C, alpha=0.16, upto=4)
    ch.op("hline", 3, y=e80, x0=x0, color=SCALE_C, label="80%: CLOSE 80%")
    ch.op("circle", 3, x=i_80, y=e80, size=1600)
    ch.op("hline", 4, y=entry, x0=x0, color=STOP_C, label="STOP = BREAKEVEN", dashed=True)
    ch.op("arrow", 4, x=i_80 + 4.5, y=entry - 0.03 * s, tx=i_80 + 4.5, ty=stop, text=("STOP MOVES UP", "STOP MOVES DOWN"),
          color=STOP_C)
    ch.op("circle", 5, x=i_tp, y=tp, size=1600)
    ch.op("text", 5, x=i_tp - 2, ty=tp + 0.35 * s, text="20% RUNNER HITS 1:1", color=TARGET_C)
    ch.op("keep", 0, x0=i_en - 0.5, x1=ch.i)          # chart variety never adds candles to the runs
    return ch, [4, i_en + 1, i_en + 1, i_80 + 1, i_80 + 3, ch.i, ch.i]


# ---- 15/16. ShinobiMaster Two-Candle Range Breakout (the channel's own method)
# Level = a key level price touched 1+ times after a trend move (owner Dec 7 2026, 'Types of Breakouts').
# Breakout candle closes beyond with at least 50% of its real body outside (wicks don't count).
# Stop A trade: enter at the breakout close, stop 3-5 ticks beyond the breakout candle's wick, 1:1.
# Stop B trade: enter at the close of the next (retest) candle, stop 3-5 ticks beyond its wick, 1:1.
# The retest candle's colour does not matter. The trader picks A or B before the trade.
def _two_candle(r, base, fail, variant):
    """ShinobiMaster Two-Candle Range Breakout (user's rules, Dec 5 2026).
    Breakout counts when it CLOSES beyond the range with >= 25% of its body outside.
    STRONG (>= 50% outside and top wick < half the body) -> Stop A enters at the close.
    WEAKER (25-50% outside, or a long wick) -> Stop A enters on the break of the wick tip.
    Stop B: wick retest (any colour, closes back on the breakout side), then enter on the
    break of the breakout candle's wick tip; stop 3-5 ticks past the retest wick."""
    s = r.uniform(3.0, 4.5)
    h = s * r.uniform(0.75, 1.0)                      # depth of the sideways range under the level
    R, S = base + h / 2, base - h / 2                 # R = the key level (touched 1+ times), S = range floor
    green_first = True
    # owner (Dec 7 2026, "I trade like in the pictures"): a TREND move, then a sideways range whose wicks
    # touch the key level 1-3 times, then the breakout (Strong = Stop A, Break & Retest = Stop B).
    ch = Chart(r, s, S - r.uniform(1.2, 2.0) * s)
    ch.fail = fail
    n_tr = int(r.integers(5, 8))                      # the trend into the range (1-3 small opposite candles)
    opp = set(int(x) for x in r.choice(np.arange(2, n_tr), size=int(r.integers(1, 3)), replace=False))
    ch.walk(R - r.uniform(0.15, 0.3) * h, n_tr, cap_hi=R - 0.06 * s, against=opp)
    # owner Dec 7: the level is EITHER a support/resistance touched 1+ times (touches circled)
    # OR simply the range high / low before the breakout (no touch count, the chart just draws the line)
    level_kind = "touch" if r.random() < 0.5 else "range"
    zone_box = level_kind == "range" and r.random() < 0.6     # most range levels drawn as the grey zone box
    n_touch = int(r.choice([1, 2, 3])) if level_kind == "touch" else int(r.choice([1, 2]))
    touches = []
    for k in range(n_touch):
        if k:                                         # swing down into the range between touches
            for _ in range(int(r.integers(2, 4))):
                o = ch.p; c = max(o - r.uniform(0.15, 0.4) * h, S + 0.1 * h)
                ch.bar(c, h=min(max(o, c) + ch.u(0.02, 0.06), R - 0.1 * h), l=max(min(o, c) - ch.u(0.02, 0.06), S), o=o)
            for _ in range(int(r.integers(1, 3))):
                o = ch.p; c = min(o + r.uniform(0.2, 0.4) * h, R - 0.2 * h)
                ch.bar(c, h=min(max(o, c) + ch.u(0.02, 0.06), R - 0.1 * h), l=max(min(o, c) - ch.u(0.02, 0.06), S), o=o)
        o = ch.p                                      # the touch: a wick tags the level, body closes under it
        c = min(max(o + r.uniform(-0.25, 0.2) * h, S + 0.25 * h), R - 0.12 * h)
        touches.append(ch.bar(c, h=R, l=max(min(o, c) - ch.u(0.02, 0.06), S + 0.05 * h), o=o))
    i1, i2 = touches[0], touches[-1]
    # breakout strength first, so the last inside candle can close where the body must start
    style = ["strong", "weak_body", "weak_wick"][int(r.integers(0, 3))]
    # owner Dec 7 2026: a LONG-WICK Stop A enters at the BODY TOP (sell: body bottom), two valid ways:
    # wick_stop = next candle dips into the body, buy stop when price breaks back above the body top;
    # wick_limit = buy limit at the body top, filled when price pulls back to it. Chart picks one.
    wick_way = "wick_stop" if r.random() < 0.5 else "wick_limit"
    f = {"strong": r.uniform(0.6, 0.9), "weak_body": r.uniform(0.3, 0.45),
         "weak_wick": r.uniform(0.55, 0.85)}[style]
    body = min(r.uniform(0.55, 0.85) * s, 0.8 * h / (1 - f))
    o_bo = R - (1 - f) * body
    n_in = int(r.integers(3, 7))
    for k in range(n_in):
        goal = o_bo if k == n_in - 1 else r.uniform(S + 0.25 * h, R - 0.25 * h)
        o = ch.p
        c = o + (goal - o) * (1.0 if k == n_in - 1 else r.uniform(0.55, 0.95))
        ch.bar(c, h=min(max(o, c) + ch.u(0.02, 0.08), R - 0.04 * s),
               l=max(min(o, c) - ch.u(0.02, 0.08), S + 0.04 * s))
    c_bo = R + f * body
    wick = body * (r.uniform(0.75, 1.1) if style == "weak_wick" else r.uniform(0.08, 0.3))
    wick = max(wick, 0.06 * s)
    hi_bo = c_bo + wick
    i_bo = ch.bar(c_bo, h=hi_bo, l=ch.p - ch.u(0.02, 0.06), o=ch.p)
    lo_bo = ch.C[i_bo][2]
    buf = 0.05 * s                                    # "3-5 ticks" on the illustration
    ch.rpad = 10                                      # room on the right for the line labels
    if level_kind == "touch":
        ch.op("hline", 1, y=R, x0=i1 - 1.5, color=LEVEL, label=("RESISTANCE", "SUPPORT"), dashed=False,
              until=3)
        for n_, ti in enumerate(touches):
            ch.op("circle", 1, x=ti, y=R, size=900)
        ch.op("text", 1, x=i1 + 0.2, ty=R + 0.55 * s, text=("1 TOUCH" if n_touch == 1 else "%d TOUCHES" % n_touch),
              color=ACCENT, ha="left", upto=2, clamp=True)
    elif zone_box:                                    # owner Dec 7 (his TradingView charts): grey zone box
        lo_z = min(float(np.min(np.array(ch.C)[k_, 2])) for k_ in range(i1, i_bo))
        ch.op("box", 1, x0=i1 - 0.5, x1=i_bo - 0.5, y0=lo_z, y1=R, color=ZONE_C, label=("ZONE", "ZONE"),
              lx=i1 - 0.4, ly=lo_z - 0.28 * s)
        ch.op("hline", 1, y=(R + lo_z) / 2, x0=i1 - 0.5, x1=i_bo - 0.5, color="#111111", label="", dashed=True)
    else:
        ch.op("hline", 1, y=R, x0=i1 - 1.5, color=LEVEL, label=("RANGE HIGH", "RANGE LOW"), dashed=False,
              until=3)
    ch.op("box", 2, x0=i_bo - 0.42, x1=i_bo + 0.42, y0=R, y1=c_bo, color=TARGET_C, label="", lx=i_bo, ly=c_bo)
    if variant == "B":
        note = ("25%+ BODY ABOVE", "25%+ BODY BELOW")
    else:
        note = {"strong": "STRONG: 50%+ BODY", "weak_body": "WEAKER: 25-50% OUT",
                "weak_wick": "WEAKER: LONG WICK"}[style]
    ch.op("arrow", 2, x=i_bo - 0.3, y=(R + c_bo) / 2, tx=i_bo - 10.5, ty=hi_bo + 0.9 * s, text=note, color=TARGET_C,
          upto=5, clamp=True)                                     # leaves when the trade plays out
    first = len(ch.ops)

    def tip_break(o, floor):
        """the candle that trades through the breakout candle's wick tip (the entry fill)"""
        hi = hi_bo + ch.u(0.1, 0.25)
        c = hi_bo + ch.u(0.04, 0.09)
        return ch.bar(c, h=hi, l=max(min(o, c) - ch.u(0.02, 0.06), floor), o=o)

    if variant == "A" and style == "strong":
        if r.random() < 0.5:                          # follow-up candle: any colour, may wick back to R
            c_rt = c_bo + ch.u(0.03, 0.15)
            i_rt = ch.bar(c_rt, h=c_rt + ch.u(0.02, 0.06), l=R - ch.u(0.0, 0.03), o=c_bo)
        else:
            c_rt = R + r.uniform(0.5, 0.8) * (c_bo - R)
            i_rt = ch.bar(c_rt, h=c_bo + ch.u(0.02, 0.06), l=R - ch.u(0.0, 0.03), o=c_bo)
        l_rt = ch.C[i_rt][2]
        ch.trade(c_bo, lo_bo - buf, i_bo, rr=2, target_label="2:1 TP", x0=i_bo - 0.4, entry_label=("BUY AT CLOSE", "SELL AT CLOSE"), used=1)
        for o in ch.ops[first:]:
            if o["phase"] in (4, 5):
                o["phase"] -= 1
            if o.get("label") == "STOP":
                o["label"] = "STOP A"
        ch.op("circle", 5, x=i_rt, y=l_rt, size=1500)
        ch.op("text", 5, x=i_rt + 0.9, ty=lo_bo - buf - 0.32 * s, text="RETEST: ANY COLOR", color=ACCENT, ha="left", clamp=True)
        i_end = i_rt
        reveal = [i1, i_bo, i_bo + 1, i_bo + 1, i_bo + 1, None, None]
    elif variant == "A" and style == "weak_wick":     # long wick: entry at the BODY TOP (owner Dec 7)
        top = c_bo
        if wick_way == "wick_stop":                   # dips into the body, then breaks back above the top
            c1 = top - r.uniform(0.25, 0.55) * (c_bo - R)
            i_dp = ch.bar(c1, h=top - 0.01 * s, l=c1 - ch.u(0.01, 0.04), o=top - 0.005 * s)
            c2 = top + ch.u(0.05, 0.12)
            i_tr = ch.bar(c2, h=c2 + ch.u(0.02, 0.05), l=max(c1 - ch.u(0.0, 0.02), R + 0.03 * s), o=c1)
            lab = ("BUY STOP: BODY", "SELL STOP: BODY")
        else:                                         # pushes up first, then pulls back down to the top
            c1 = top + ch.u(0.05, 0.12)
            i_dp = ch.bar(c1, h=min(c1 + ch.u(0.02, 0.05), hi_bo - 0.02 * s), l=top + 0.01 * s, o=top + 0.005 * s)
            c2 = top + ch.u(0.03, 0.08)
            i_tr = ch.bar(c2, h=max(c1, c2) + ch.u(0.01, 0.03), l=top - ch.u(0.005, 0.02), o=c1)
            lab = ("BUY LIMIT: BODY", "SELL LIMIT: BODY")
        ch.trade(top, lo_bo - buf, i_tr, rr=2, target_label="2:1 TP", x0=i_tr - 0.4, entry_label=lab, used=2)
        for o in ch.ops[first:]:
            if o["phase"] in (4, 5):
                o["phase"] -= 1
            if o.get("label") == "STOP":
                o["label"] = "STOP A"
        i_end = i_tr
        reveal = [i1, i_bo, i_bo + 1, i_bo + 1, i_tr + 1, None, None]
        style = wick_way
    elif variant == "A":                              # weaker breakout: order at the wick tip
        i_tr = tip_break(c_bo, R + 0.03 * s)
        ch.trade(hi_bo, lo_bo - buf, i_tr, rr=2, target_label="2:1 TP", x0=i_tr - 0.4,
                 entry_label=("BUY AT TIP", "SELL AT TIP"), used=1)
        for o in ch.ops[first:]:
            if o["phase"] in (4, 5):
                o["phase"] -= 1
            if o.get("label") == "STOP":
                o["label"] = "STOP A"
        i_end = i_tr
        reveal = [i1, i_bo, i_bo + 1, i_bo + 1, i_tr + 1, None, None]
    else:                                             # Stop B: retest, then the break of the wick tip
        cap = hi_bo - 0.025 * s
        if r.random() < 0.5:
            c_rt = c_bo + r.uniform(0.0, 0.5) * max(cap - 0.01 * s - c_bo, 0.0)
        else:
            c_rt = R + r.uniform(0.35, 0.8) * (c_bo - R)
        i_rt = ch.bar(c_rt, h=min(max(c_bo, c_rt) + ch.u(0.01, 0.04), cap), l=R - ch.u(0.0, 0.03), o=c_bo)
        l_rt = ch.C[i_rt][2]
        ch.op("circle", 3, x=i_rt, y=l_rt, size=1500)
        ch.op("text", 3, x=i_rt + 0.9, ty=l_rt - 0.42 * s, text="RETEST: ANY COLOR", color=ACCENT, ha="left", upto=5, clamp=True)
        i_tr = tip_break(c_rt, l_rt + 0.03 * s)
        ch.trade(hi_bo, l_rt - buf, i_tr, rr=2, target_label="2:1 TP", x0=i_tr - 0.4,
                 entry_label=("BUY AT TIP", "SELL AT TIP"), used=1)
        for o in ch.ops[first:]:
            if o.get("label") == "STOP":
                o["label"] = "STOP B"
        i_end = i_tr
        reveal = [i1, i_bo, i_bo + 1, i_rt + 1, i_tr + 1, None, None]
    ch.style = style if variant == "A" else "B"          # wick_stop / wick_limit set above for long wicks
    ch.op("tfbox", 1)                                 # owner Dec 7: trade only when 4H/1H/30M/15M trends align
    ch.op("keep", 0, x0=min(i1, i2) - 3, x1=ch.i + 1)    # chart variety never re-cuts the setup or target candles
    reveal[5] = reveal[6] = ch.i
    return ch, reveal


def build_two_candle_a(r, base, fail=False):
    return _two_candle(r, base, fail, "A")


def build_two_candle_b(r, base, fail=False):
    return _two_candle(r, base, fail, "B")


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
    "structure": dict(
        name="Market Structure and Break of Structure", build=build_structure, short="Break of Structure",
        quiz=False,
        subtitle=("BULLISH BREAK OF STRUCTURE", "BEARISH BREAK OF STRUCTURE"),
        labels={1: ("1  DOWNTREND", "1  UPTREND"), 2: ("2  LAST LOWER HIGH", "2  LAST HIGHER LOW"),
                3: "3  BREAK OF STRUCTURE", 4: ("4  FIRST HIGHER LOW", "4  FIRST LOWER HIGH"),
                5: ("5  NEW UPTREND", "5  NEW DOWNTREND"), 6: "RECAP"},
        tags=["market structure", "break of structure"], hashtags=["#marketstructure"],
        hooks=[
            ("Read Market Structure in 40 Seconds",
             "Is the trend up, down, or about to flip? Market structure tells you."),
            ("Break of Structure Explained",
             "One candle can tell you the trend just changed. It's called a break of structure."),
            ("Spot a Trend Reversal Early",
             "Trends don't end at random. Watch for this break of structure."),
            ("Highs and Lows Tell You the Trend",
             "Every chart shows its trend through its highs and lows. Here's how to read them."),
        ],
        lines={
            "p1": ["First, read the trend. This chart makes {struct_old}. That's a {counter_trend}.",
                   "Look at the swings. {struct_old}, one after another, means a {counter_trend}.",
                   "Step one: label the swings. Here we have {struct_old}."],
            "p2": ["Mark the last {swing}. While it holds, the {counter_trend} is still in charge.",
                   "The key level is the last {swing}. That's the line to watch.",
                   "Draw a line at the most recent {swing}. That's where the trend can break."],
            "p3": ["Now a candle closes {beyond} that level. That's a break of structure.",
                   "Here it is: a close {beyond} the last {swing}. Break of structure.",
                   "Price closes {beyond} the key level. The old trend just broke."],
            "p4": ["Next, price pulls back and makes its first {hl_new}. The old trend is over.",
                   "Watch the pullback. It holds and prints the first {hl_new}.",
                   "The pullback stops early and forms a {hl_new}. That confirms the shift."],
            "p5": ["Then it pushes to a new {hh_new}. {struct_new} mean a new {trend}.",
                   "A new {hh_new} follows. {struct_new}: the {trend} has started.",
                   "Price makes a fresh {hh_new}. Structure has flipped. It's a new {trend}."],
        }),
    "sr_bounce": dict(
        name="Support and Resistance Bounce (Two-Candle)", build=build_sr_bounce, short="S/R Bounce",
        subtitle=("BULLISH SUPPORT BOUNCE", "BEARISH RESISTANCE REJECTION"),
        labels={1: ("1  SUPPORT", "1  RESISTANCE"), 2: "2  REJECTION CLOSE", 3: "3  RETRACE", 4: "4  ENTRY",
                5: "5  STOP + 1:1 TP", 6: "RECAP"},
        tags=["support bounce", "resistance rejection"], hashtags=["#supportandresistance"],
        hooks=[
            ("The Two-Candle Bounce Setup",
             "One clear level. That's all this setup needs."),
            ("How to Trade a Rejection Close",
             "Price keeps turning at the same level. Here's how to trade the rejection."),
            ("Bounce Trading Made Simple",
             "Want a clear entry at support and resistance? Use the two-candle rule."),
            ("Stop Guessing Bounces",
             "Don't buy every touch of a level. Wait for it to break."),
        ],
        lines={
            "p1": ["First, mark a {base_lvl} level that price has already respected.",
                   "Find a clean {base_lvl} level. Price has turned here before.",
                   "Step one: draw the {base_lvl} where price already reacted."],
            "p2": ["Candle one: price tests the level and closes strongly back {move}. That's the rejection close.",
                   "Price tags the level, leaves a wick, and closes {move}. Candle one is the rejection.",
                   "Here's the rejection close: a strong candle that pushes away from the level."],
            "p3": ["Candle two: a small retrace inside the rejection candle. Don't chase.",
                   "Then a small pullback candle. That's candle two. Stay patient.",
                   "Let one candle pull back. That retrace sets up the entry."],
            "p4": ["Set a stop order at the rejection candle's {edge}. When it breaks, you're {side}.",
                   "Your entry is a break of the rejection candle's {edge}. Go {side}.",
                   "Place the order just past the rejection candle's {edge}. Triggered means {side}."],
            "p5": ["Stop just {opp} the retrace candle. Target one to one, and close 80 percent at 80 percent of the way.",
                   "Stop goes {opp} the retrace candle's {wick}. One to one target, scaling out with the 80 80 rule.",
                   "Stop {opp} candle two, target one to one. Take 80 percent off at 80 percent of the move."],
        }),
    "trendline_bounce": dict(
        name="Trendline Bounce (Two-Candle)", build=build_trendline_bounce, short="Trendline Bounce",
        subtitle=("BULLISH TRENDLINE BOUNCE", "BEARISH TRENDLINE BOUNCE"),
        labels={1: "1  TRENDLINE", 2: "2  REJECTION CLOSE", 3: "3  RETRACE", 4: "4  ENTRY",
                5: "5  STOP + 1:1 TP", 6: "RECAP"},
        tags=["trendline bounce", "trendline trading"], hashtags=["#trendline"],
        hooks=[
            ("Trade the Trendline Bounce",
             "Trendlines aren't just for breakouts. Here's how to trade the bounce."),
            ("The Third Touch Setup",
             "Two touches draw the line. The third touch is the trade."),
            ("Join the Trend Without Chasing",
             "Want to join a trend without buying the top? Wait for the trendline bounce."),
            ("Trendline Bounce in 40 Seconds",
             "Here's the trendline bounce, step by step, in 40 seconds."),
        ],
        lines={
            "p1": ["Draw a {tl_dir} trendline through at least two {tl_pts}. That's your trend.",
                   "Connect two {tl_pts} with a {tl_dir} trendline. Two touches make it valid.",
                   "Step one: a {tl_dir} trendline with two clean touches."],
            "p2": ["On the next touch, look for a rejection close: the candle tags the line and closes {move}.",
                   "Price comes back to the line and rejects it. That's candle one.",
                   "Here's the third touch. A wick into the line, then a close {move}."],
            "p3": ["Then a small retrace candle. That's candle two. Stay patient.",
                   "Candle two pulls back a little. No chasing.",
                   "Let one small candle retrace before you act."],
            "p4": ["Set a stop order at the rejection candle's {edge}. When it breaks, you're {side}.",
                   "Enter {side} when price breaks the rejection candle's {edge}.",
                   "Your trigger is a break of the rejection candle's {edge}. Go {side}."],
            "p5": ["Stop just {opp} the retrace candle. Target one to one, and close 80 percent at 80 percent of the way.",
                   "Stop goes {opp} candle two. One to one target, with the 80 80 rule to scale out.",
                   "Stop {opp} the retrace, target one to one. Take most of it off at 80 percent."],
        }),
    "body_close": dict(
        name="Wick Poke vs Body Close", build=build_body_close, short="Body Close Rule",
        subtitle=("BULLISH: WICK VS BODY CLOSE", "BEARISH: WICK VS BODY CLOSE"),
        labels={1: ("1  RESISTANCE", "1  SUPPORT"), 2: "2  WICK POKE = SKIP", 3: "3  BODY CLOSE = TAKE",
                4: "4  RETEST + ENTRY", 5: "5  STOP + 1:1 TP", 6: "RECAP"},
        tags=["fake breakout", "body close"], hashtags=["#candleclose"],
        hooks=[
            ("Wick or Body? Know the Difference",
             "A wick through the level isn't a breakout. Here's what is."),
            ("The Body Close Rule",
             "This one rule filters out most fake breakouts. Wait for the body close."),
            ("Fakeout or Real Breakout?",
             "Two breakouts, same level. One is a trap. Can you tell which?"),
            ("Stop Getting Trapped by Wicks",
             "Got trapped by a wick again? Use the body close rule."),
        ],
        lines={
            "p1": ["Here's the {old_lvl} level. Everyone is watching for the breakout.",
                   "Price keeps stalling at this {old_lvl}. Mark it.",
                   "Step one: a clear {old_lvl} level with multiple touches."],
            "p2": ["First, a wick pokes {beyond} it, but the body closes back inside. That's a fakeout. Skip it.",
                   "Here's the trap: only a wick gets {beyond} the level. No body close means no trade.",
                   "A wick pokes through, then price snaps back. Wick only means skip."],
            "p3": ["Then a full 15 minute candle body closes {beyond} the level. That's a real breakout.",
                   "Now a whole candle body closes {beyond} the level on the 15 minute chart. That one counts.",
                   "This time the body closes {beyond} the level. That's the breakout to take."],
            "p4": ["Wait for the retest. Your entry is the breakout candle's {edge}.",
                   "Let price retest, then enter {side} on a break of the breakout candle's {edge}.",
                   "After the retest, go {side} as price clears the breakout candle's {edge}."],
            "p5": ["Stop just {opp} the retest {wick}. Target one to one, and take 80 percent off at 80 percent.",
                   "Stop goes {opp} the retest. One to one target, scaling out with the 80 80 rule.",
                   "Stop {opp} the retest candle, target one to one."],
        }),
    "impulse": dict(
        name="Impulse Breakout (Live Break)", build=build_impulse, short="Impulse Breakout",
        subtitle=("BULLISH IMPULSE BREAKOUT", "BEARISH IMPULSE BREAKOUT"),
        labels={1: "1  S/R ZONE", 2: "2  MOMENTUM CLOSE", 3: "3  LIVE BREAK", 4: "4  ENTRY",
                5: "5  TIGHT STOP + 1:1", 6: "RECAP"},
        tags=["impulse breakout", "momentum trading"], hashtags=["#momentum"],
        hooks=[
            ("Trade Momentum Without Waiting",
             "Some breakouts never come back for a retest. Here's how to catch them."),
            ("The Impulse Breakout",
             "When momentum is strong, the retest may never come. Trade the live break."),
            ("Catch the Move as It Happens",
             "This entry happens while the candle is still forming. It's called a live break."),
            ("Impulse Breakout in 40 Seconds",
             "Here's the impulse breakout with a tight stop, in 40 seconds."),
        ],
        lines={
            "p1": ["Mark the zone price keeps failing to break. It's been stuck {opp} it.",
                   "Find the S R zone. Price has been capped there.",
                   "Step one: a clear zone price hasn't been able to clear."],
            "p2": ["Then a momentum candle: a big body that closes {beyond} the zone in one push.",
                   "Here comes momentum. One strong candle closes {beyond} the zone.",
                   "A big momentum candle closes {beyond} the zone. Buyers and sellers just picked a side."],
            "p3": ["The next candle breaks the momentum candle's {edge} while it's still forming. That's the live break.",
                   "Watch the current candle. It breaks the momentum candle's {edge} live.",
                   "No pullback. The very next candle pushes past the momentum candle's {edge}."],
            "p4": ["Enter {side} right at the momentum candle's {edge}. No waiting for a retest.",
                   "Your entry is the break of the momentum candle's {edge}. Go {side}.",
                   "Go {side} on the live break. Speed matters here."],
            "p5": ["Keep the stop tight, just {opp} the current candle. Target one to one and scale out at 80 percent.",
                   "Tight stop {opp} the live candle's {wick}. One to one target with the 80 80 rule.",
                   "Stop just {opp} the current candle. If momentum fails, you're out small."],
        }),
    "chop_filter": dict(
        name="Clean Traffic vs Chop", build=build_chop_filter, short="Clean vs Chop",
        subtitle=("CLEAN TRAFFIC VS CHOP", "CLEAN TRAFFIC VS CHOP"),
        labels={1: "1  CHOP", 2: "2  SKIP IT", 3: "3  CLEAN TRAFFIC", 4: "4  ENTRY", 5: "5  STOP + 1:1 TP",
                6: "RECAP"},
        tags=["choppy market", "trend trading"], hashtags=["#choppymarket"],
        hooks=[
            ("When NOT to Trade",
             "The best trade is sometimes no trade. Here's how to spot chop."),
            ("Clean Traffic vs Chop",
             "Same setup, two different markets. One pays, one eats your stop."),
            ("Stop Trading the Chop",
             "If your stops keep getting hit, you might be trading chop."),
            ("The Chop Filter in 40 Seconds",
             "One quick filter that keeps you out of messy markets."),
        ],
        lines={
            "p1": ["This is chop. Candles overlap and wicks stick out both ways.",
                   "See this mess? Overlapping candles, long wicks, no direction. That's chop.",
                   "Step one: recognize chop. Price goes nowhere and wicks both ways."],
            "p2": ["No clean levels and no direction. Skip it. Chop eats your stop.",
                   "Setups in chop fail a lot. The filter says skip.",
                   "Sit on your hands here. Chop isn't worth the risk."],
            "p3": ["Now clean traffic: candles stack {move} in one direction with small wicks.",
                   "Here's clean traffic. Candle after candle moves {move} with little overlap.",
                   "Price breaks out of the chop and moves {move} cleanly."],
            "p4": ["Enter {side} when price breaks the last {edge} after a small pullback.",
                   "Wait for one pullback candle, then go {side} on a break of the last {edge}.",
                   "After a small pause, the break of the last {edge} is your {side} entry."],
            "p5": ["Stop just {opp} the pullback. Target one to one, scaling out 80 percent at 80 percent.",
                   "Stop goes {opp} the pullback candle. One to one target.",
                   "Stop {opp} the pullback, target one to one, with the 80 80 rule."],
        }),
    "scaling_8080": dict(
        name="The 80/80 Scaling Rule", build=build_scaling_8080, short="80/80 Rule", quiz=False,
        subtitle=("THE 80/80 SCALING RULE", "THE 80/80 SCALING RULE"),
        labels={1: "1  THE ENTRY", 2: "2  STOP + 1:1 TARGET", 3: "3  80% OF THE WAY", 4: "4  STOP TO BREAKEVEN",
                5: "5  RUNNER TO 1:1", 6: "RECAP"},
        tags=["take profit strategy", "scaling out"], hashtags=["#riskmanagement"],
        hooks=[
            ("The 80/80 Rule for Taking Profit",
             "Most traders don't lose on entries. They lose on exits. Here's the 80 80 rule."),
            ("Stop Giving Back Your Gains",
             "Ever watch a winner turn into a loser? The 80 80 rule helps with that."),
            ("How to Scale Out of a Trade",
             "Here's a simple way to take profit and protect the rest."),
            ("When to Move Your Stop to Breakeven",
             "When should you move your stop to breakeven? Use the 80 80 rule."),
        ],
        lines={
            "p1": ["You're in a {side} trade. Now the real skill is managing it.",
                   "The entry is done. Here's how to manage the trade.",
                   "Step one: you're in {side}. Now plan your exit."],
            "p2": ["Stop goes {opp} the setup. Target is one to one, the same distance as your risk.",
                   "Set your stop and a one to one target. Reward equals risk.",
                   "One R of risk, one R of target. That's one to one."],
            "p3": ["When price gets 80 percent of the way to the target, close 80 percent of your position.",
                   "At 80 percent of the move, take 80 percent off the table.",
                   "Here's the first 80: price covers 80 percent of the distance. Close 80 percent."],
            "p4": ["Then move your stop to breakeven. The runner is now protected, apart from fees and slippage.",
                   "Second step: stop to breakeven. A pullback can't turn this into a full loss.",
                   "Move the stop to your entry. Now the last part rides with no extra risk, apart from slippage."],
            "p5": ["Let the last 20 percent run to the one to one target. Most of the move is already banked.",
                   "The 20 percent runner reaches the one to one target.",
                   "The runner hits the target. Most of the gain was locked in early."],
        }),
}
SETUPS.update({
    "two_candle_a": dict(
        name="ShinobiMaster Breakout Method (Stop A trade)", build=build_two_candle_a,
        short="ShinobiMaster Breakout", quiz=False, ai=False,
        subtitle=("SHINOBIMASTER BREAKOUT: STOP A (BUY)", "SHINOBIMASTER BREAKOUT: STOP A (SELL)"),
        labels={1: "1  KEY LEVEL", 2: "2  STRONG BREAKOUT", 3: "3  ENTER AT THE CLOSE",
                4: "4  STOP A + 2:1 TARGET", 5: "5  RETEST: ANY COLOR", 6: "RECAP"},
        tags=["shinobimaster breakout method"], hashtags=["#breakoutmethod"],
        hooks=[
            ("The ShinobiMaster Breakout Method",
             "Price hit this level and got rejected. Here's the ShinobiMaster breakout."),
            ("Strong or Weak? Pick Your Breakout Entry",
             "Not every breakout candle gets the same entry. Here's how to tell strong from weak."),
            ("One Level. One Break. One Rule.",
             "One level, one breakout candle, and one rule for the entry."),
            ("Close or Wick Tip? Choosing Your Entry",
             "Some breakouts you take at the close. Some you take on the break of the wick tip. Here's which."),
            ("ShinobiMaster Breakout Method: Stop A",
             "This is the stop A version of the ShinobiMaster breakout method."),
            ("A Simple Two to One Breakout Setup",
             "Clear range, clear entry, clear stop, and a two to one target. Here's the setup."),
        ],
        # the chart decides how strong the breakout is; the matching words are picked after it is drawn
        styles={
            "strong": dict(
                labels={2: "2  STRONG BREAKOUT", 3: "3  ENTER AT THE CLOSE", 4: "4  STOP A + 2:1 TARGET",
                        5: "5  RETEST: ANY COLOR"},
                lines={
                    "p2": ["Then a candle closes {beyond} the {old_lvl} with more than half of its body {beyond} it, and only a small wick.",
                           "Here's the breakout. Over fifty percent of the body closed {beyond} the {old_lvl}, and the wick is small. That's a strong one.",
                           "The breakout candle is strong. More than half its body is {beyond} the level, with a short wick."],
                    "p3": ["Strong breakout, so this stop A trade goes {side} right at the close. No waiting.",
                           "Because it's strong, you enter {side} at the breakout candle's close.",
                           "A strong candle means you take the close. Go {side} as that fifteen minute candle closes."],
                    "p4": ["Stop A goes three to five ticks {opp} the breakout candle's {wick}. The target is two to one.",
                           "Put the stop three to five ticks {opp} the breakout candle's {wick}. Target twice your risk.",
                           "Risk is the distance to the stop, three to five ticks past the breakout {wick}. Reward is twice that distance."],
                    "p5": ["The next candle often wicks back to the level. Its color doesn't matter, and the stop never moves.",
                           "The next candle retests the level with a wick, green or red. No retest? You stay in with stop A.",
                           "A wick comes back to retest the level. Any color is fine. The stop stays put, and price reaches two to one."],
                }),
            "weak_body": dict(
                labels={2: "2  WEAKER BREAKOUT", 3: "3  ORDER AT THE WICK TIP", 4: "4  FILLED: STOP A + 2:1",
                        5: "5  2:1 FROM YOUR FILL"},
                lines={
                    "p2": ["Then a candle closes {beyond} the {old_lvl}, but only a quarter to half of its body is {beyond} it.",
                           "Here's the breakout, but it's weaker. Only twenty five to fifty percent of the body closed {beyond} the level.",
                           "This breakout counts, because at least a quarter of the body is {beyond} the {old_lvl}. But it's less than half, so it's weaker."],
                }),
            "wick_stop": dict(
                labels={2: "2  LONG-WICK BREAKOUT", 3: "3  STOP ORDER AT BODY", 4: "4  FILLED: STOP A + 2:1",
                        5: "5  2:1 FROM YOUR FILL"},
                lines={
                    "p2": ["Then a candle closes {beyond} the {old_lvl} with most of its body {beyond} it, but it leaves a long wick.",
                           "Here's the breakout. The body closed {beyond} the level, but that long wick shows pushback. That makes it weaker.",
                           "The body broke out, but look at the long wick. Price got pushed back, so treat it as a weaker breakout."],
                    "p3": ["A long wick means skip the tip. Your entry goes at the body {body_edge}. Price dips into the body, and you go {side} when it breaks back through.",
                           "With a long wick, the entry moves to the body. Wait for a dip into the body, then a stop order at the body {body_edge}.",
                           "Long wick? Use the body, not the wick. Price pulls into the body, then breaks back, and your stop order fills."],
                    "p4": ["Filled at the body. Stop A still goes three to five ticks {opp} the breakout candle's {wick}.",
                           "The stop order fills at the body {body_edge}. Stop A sits three to five ticks past the breakout {wick}.",
                           "You're in {side}. Stop A goes three to five ticks {opp} the breakout candle's {wick}, and the target is two to one."],
                }),
            "wick_limit": dict(
                labels={2: "2  LONG-WICK BREAKOUT", 3: "3  LIMIT ORDER AT BODY", 4: "4  FILLED: STOP A + 2:1",
                        5: "5  2:1 FROM YOUR FILL"},
                lines={
                    "p2": ["Then a candle closes {beyond} the {old_lvl} with most of its body {beyond} it, but it leaves a long wick.",
                           "Here's the breakout. The body closed {beyond} the level, but that long wick shows pushback. That makes it weaker.",
                           "The body broke out, but look at the long wick. Price got pushed back, so treat it as a weaker breakout."],
                    "p3": ["A long wick means skip the tip. Set a limit order at the body {body_edge}, and let price come back to you.",
                           "With a long wick, the entry moves to the body. A limit order waits at the body {body_edge}. No pullback, no trade.",
                           "Long wick? Don't chase it. Place a limit at the body {body_edge} and wait for the pullback."],
                    "p4": ["Price pulls back and fills your limit at the body. Stop A goes three to five ticks {opp} the breakout candle's {wick}.",
                           "The pullback tags the body {body_edge}, and you're in {side}. Stop A sits three to five ticks past the breakout {wick}.",
                           "Filled on the pullback. Stop A goes three to five ticks {opp} the breakout candle's {wick}, and the target is two to one."],
                }),
        },
        lines={
            "p1": ["First, the four hour, one hour, thirty minute and fifteen minute charts all show {trend_a}. Then find your level: a {old_lvl} price already touched, or the {edge} of the range.", "Step one: all four timeframes agree, four hour down to fifteen minute, {struct_new_l}. Then mark the {old_lvl}, or the range {edge}.", "Only trade it when the four hour, one hour, thirty and fifteen minute trends line up. Then mark a touched {old_lvl} or the range {edge}."],
            "p2": ["Then a candle closes {beyond} the {old_lvl} with more than half of its body {beyond} it, and only a small wick."],
            "p3": ["Strong breakout, so this stop A trade goes {side} right at the close. No waiting."],
            "p4": ["Stop A goes three to five ticks {opp} the breakout candle's {wick}. The target is two to one."],
            "p5": ["The next candle often wicks back to the level. Its color doesn't matter, and the stop never moves."],
        },
        weak_lines={
            "p3": ["A weaker breakout doesn't get the close. Your entry order goes at the candle's wick tip, and you go {side} only if price breaks it.",
                   "So you wait. Your entry order sits at the breakout candle's {edge}, the wick tip. Price has to prove itself first.",
                   "Don't take the close here. Set your entry at the wick tip. No break, no trade."],
            "p4": ["Price breaks the wick tip, and you're in {side}. Stop A goes three to five ticks {opp} the breakout candle's {wick}.",
                   "The order fills as price breaks the {edge}. Stop A sits three to five ticks past the breakout {wick}.",
                   "Filled. Stop A goes three to five ticks {opp} the breakout candle's {wick}, and the target is two to one."],
            "p5": ["Measure two to one from your real fill, not from the close. Here price follows through to the target.",
                   "The target is twice your risk, measured from where you got in. Price reaches it.",
                   "Price follows through and reaches two to one. The stop never moved."],
        },
        outros=[
            "This is the ShinobiMaster method. It hasn't been independently backtested, so test it on past charts first.",
            "Practice it on a demo or on past charts first. Not financial advice. Follow for more.",
            "A two to one target can work with fewer winners than losers, but only after costs. Backtest it first, then follow for more.",
        ],
    ),
    "two_candle_b": dict(
        name="ShinobiMaster Breakout Method (Stop B trade)", build=build_two_candle_b,
        short="ShinobiMaster Retest", ai=False,
        subtitle=("SHINOBIMASTER BREAKOUT: STOP B (BUY)", "SHINOBIMASTER BREAKOUT: STOP B (SELL)"),
        labels={1: "1  KEY LEVEL", 2: "2  25% BODY CLOSE", 3: "3  WICK RETEST",
                4: "4  ENTRY: BREAKOUT WICK TIP", 5: "5  STOP B + 2:1 TARGET", 6: "RECAP"},
        tags=["shinobimaster breakout method"], hashtags=["#breakoutmethod"],
        hooks=[
            ("The ShinobiMaster Breakout: Stop B",
             "This is the stop B version of the ShinobiMaster breakout method. It waits for the retest."),
            ("Wait for the Retest, Then Take the Break",
             "Breakout, retest, then one more break. That's the stop B entry."),
            ("The Retest Candle's Color Doesn't Matter",
             "Green or red, it doesn't matter. What matters is the wick. Here's the setup."),
            ("Two Candles, a Breakout, and a Retest",
             "Price marks the level. One candle breaks it. One candle retests it."),
            ("The Patient Breakout Entry",
             "This entry waits for the retest and one more break. Here's the whole setup."),
            ("Stop B: Let Price Prove It Twice",
             "First the breakout, then the retest, then the break of the wick tip. Here's stop B."),
        ],
        lines={
            "p1": ["First, the four hour, one hour, thirty minute and fifteen minute charts all show {trend_a}. Then find your level: a {old_lvl} price already touched, or the {edge} of the range.", "Step one: all four timeframes agree, four hour down to fifteen minute, {struct_new_l}. Then mark the {old_lvl}, or the range {edge}.", "Only trade it when the four hour, one hour, thirty and fifteen minute trends line up. Then mark a touched {old_lvl} or the range {edge}."],
            "p2": ["Then a candle closes {beyond} the {old_lvl} with at least a quarter of its body {beyond} it. Wicks don't count.",
                   "Now the breakout. At least twenty five percent of the candle body has to close {beyond} the {old_lvl}.",
                   "Here's the breakout candle. At least a quarter of its body is {beyond} the level, so it counts."],
            "p3": ["The next candle wicks back to the broken level. Color doesn't matter. Here it closes back {beyond} it, the safer version.",
                   "Watch the next candle. Green or red, its wick comes back to the level, then it closes {beyond} it again.",
                   "The next candle retests the level with a wick. Color doesn't matter. It closes back {beyond} the level."],
            "p4": ["This is a stop B trade. After the retest, you go {side} only when price breaks the breakout candle's wick tip.",
                   "Your entry order sits at the breakout candle's {edge}, the wick tip. Price breaks it, and you're in {side}.",
                   "Now wait for price to take out the breakout candle's {edge}. That break is your {side} entry."],
            "p5": ["Stop B goes three to five ticks {opp} the retest {wick}. Target two to one. No retest means no trade.",
                   "Put the stop three to five ticks {opp} the retest candle's {wick}. The target is twice your risk.",
                   "The stop sits three to five ticks past the retest {wick}. Measure two to one from your entry."],
        },
        outros=[
            "This is the ShinobiMaster method. It hasn't been independently backtested, so test it on past charts first.",
            "Practice it on a demo or on past charts first. Not financial advice. Follow for more.",
            "A two to one target can work with fewer winners than losers, but only after costs. Backtest it first, then follow for more.",
        ],
    ),
})
for _st in ("weak_body", "wick_stop", "wick_limit"):   # weaker kinds share the follow-through words
    _own = dict(SETUPS["two_candle_a"]["styles"][_st]["lines"])
    SETUPS["two_candle_a"]["styles"][_st]["lines"].update(SETUPS["two_candle_a"]["weak_lines"])
    if _st != "weak_body":                           # long wick keeps its body-top entry words
        SETUPS["two_candle_a"]["styles"][_st]["lines"].update({k: v for k, v in _own.items() if k in ("p3", "p4")})
for _st in SETUPS["two_candle_a"]["styles"].values():
    _st["lines"] = {**SETUPS["two_candle_a"]["lines"], **_st["lines"]}
    _st["lines"]["p1"] = SETUPS["two_candle_a"]["lines"]["p1"]


def styled(setup, D):
    """Setups whose words depend on the drawn chart (two-candle Stop A: strong vs weaker breakout)."""
    st = (setup.get("styles") or {}).get(D.get("style"))
    if not st:
        return setup
    out = dict(setup)
    out["lines"] = st["lines"]
    out["labels"] = {**setup["labels"], **st["labels"]}
    return out



# ===================================================================== candlestick pattern Shorts
# One Short per pattern (topics 061-176). The data lives in candle_patterns.py / candle_part_*.py
# (format: candle_tools.py). Bearish patterns are built in the bullish orientation here and mirrored
# by make_chart_data, exactly like the other setups, so the drawn chart is the real pattern.
CP_U = 0.2                                 # one unit (a normal candle body) = 0.2 x the chart span
CP_FLIP = {"down": "up", "up": "down", "range": "range", "down_support": "up_resistance",
           "up_resistance": "down_support", "range_low": "range_high", "range_high": "range_low",
           "under_level": "above_level", "above_level": "under_level"}
CP_BULL_CONTEXTS = ("down", "up", "range", "down_support", "range_low", "under_level")
CP_STEP1 = {"down": "1  THE DOWNTREND", "up": "1  THE UPTREND", "range": "1  THE RANGE",
            "down_support": "1  BACK AT SUPPORT", "up_resistance": "1  BACK AT RESISTANCE",
            "range_low": "1  AT THE RANGE LOW", "range_high": "1  AT THE RANGE HIGH",
            "under_level": "1  UNDER RESISTANCE", "above_level": "1  ABOVE SUPPORT"}
CP_P1 = {"down": "First, the context. Price has been falling, and sellers are in control.",
         "up": "First, the context. Price has been rising, and buyers are in control.",
         "range": "First, the context. Price is moving sideways, stuck in a range.",
         "down_support": "First, the context. Price falls back to a support level that held before.",
         "up_resistance": "First, the context. Price rallies back to a resistance level that held before.",
         "range_low": "First, the context. Price is stuck in a range, and it's back at the range low.",
         "range_high": "First, the context. Price is stuck in a range, and it's back at the range high.",
         "under_level": "First, the context. Price keeps stalling under the same resistance level.",
         "above_level": "First, the context. Price keeps holding above the same support level."}
CP_P4 = {"bull": "On its own it's only a warning. Wait for the next candle to close above the pattern's high.",
         "bear": "On its own it's only a warning. Wait for the next candle to close below the pattern's low.",
         "neutral": "This candle alone doesn't pick a side. Mark its high and its low, and wait for a close "
                    "beyond one of them."}
CP_P5 = {"bull": "Go long on that close, with the stop just below the pattern's low and a target at two times "
                 "the risk.",
         "bear": "Go short on that close, with the stop just above the pattern's high and a target at two times "
                 "the risk.",
         "up": "Here price breaks above the high, so buyers won this round. The candle only told you to pay "
               "attention.",
         "down": "Here price breaks below the low, so sellers won this round. The candle only told you to pay "
                 "attention."}
CP_OUTROS = [
    "Candlestick patterns are clues, not promises. Backtest them first, and follow for the next pattern.",
    "A pattern can fail, so the stop comes first. Practice on past charts, and follow for more patterns.",
    "This is education, not financial advice. Test it on a demo, and follow for the next candlestick pattern.",
]
CP_ROLE = {("bull", "reversal"): "BULLISH REVERSAL PATTERN", ("bear", "reversal"): "BEARISH REVERSAL PATTERN",
           ("bull", "continuation"): "BULLISH CONTINUATION PATTERN",
           ("bear", "continuation"): "BEARISH CONTINUATION PATTERN",
           ("bull", "trap"): "BULLISH TRAP PATTERN", ("bear", "trap"): "BEARISH TRAP PATTERN"}


def _cp_flip(c):
    o, h, l, cl = c
    return (-o, -l, -h, -cl)


def _cp_part(c, part):
    return {"low": c[2], "high": c[1], "top": max(c[0], c[3]), "bottom": min(c[0], c[3]),
            "body": (c[0] + c[3]) / 2.0, "open": c[0], "close": c[3]}[part]


def _cp_level(cs, conf, bear, want):
    """('high'|'low', i) in the pattern's real orientation -> y in units, in the built orientation."""
    part, k = conf
    if bear:
        part = {"high": "low", "low": "high"}[part]
    if part != want:
        raise ValueError("pattern level " + str(conf) + " points the wrong way for this pattern")
    return cs[k][1] if part == "high" else cs[k][2]


def build_candle_pattern(r, base, fail, sp):
    s = r.uniform(3.0, 4.5)
    U = CP_U * s
    bear = sp["kind"] == "bear"
    sg = -1.0 if bear else 1.0
    act = [tuple(float(v) for v in c) for c in sp["candles"]]
    cs = [_cp_flip(c) for c in act] if bear else act
    ctx = CP_FLIP[sp["context"]] if bear else sp["context"]
    if ctx not in CP_BULL_CONTEXTS:
        raise ValueError(sp["name"] + ": context '" + sp["context"] + "' doesn't fit a " + sp["kind"] + " pattern")

    def Y(v):
        return base + v * U

    lo_p, hi_p = Y(min(c[2] for c in cs)), Y(max(c[1] for c in cs))
    ch = Chart(r, s, base)
    keep_lo, keep_hi = lo_p + 0.15 * U, hi_p - 0.15 * U
    lbl = (lambda bull_t, bear_t: bear_t if bear else bull_t)
    first = 0
    # ---------------------------------------------------------------- 1. context
    if ctx == "down":
        ch.p = Y(r.uniform(4.6, 6.0))
        ch.walk(Y(r.uniform(2.0, 2.7)), int(r.integers(4, 6)), noise=0.05, cap_lo=keep_lo)
        ch.walk(Y(r.uniform(2.9, 3.5)), 2, noise=0.03, cap_lo=keep_lo)
        ch.walk(Y(0), int(r.integers(4, 6)), noise=0.05, cap_lo=keep_lo)
    elif ctx == "up":
        ch.p = Y(r.uniform(-6.0, -4.6))
        ch.walk(Y(r.uniform(-2.7, -2.0)), int(r.integers(4, 6)), noise=0.05, cap_hi=keep_hi)
        ch.walk(Y(r.uniform(-3.5, -2.9)), 2, noise=0.03, cap_hi=keep_hi)
        ch.walk(Y(0), int(r.integers(4, 6)), noise=0.05, cap_hi=keep_hi)
    elif ctx == "range":
        lo_r, hi_r = max(keep_lo, Y(-1.6)), min(max(keep_hi, Y(0.6)), Y(1.6))
        ch.p = Y(r.uniform(-0.6, 0.6))
        n = int(r.integers(9, 13))
        for k in range(n):
            goal = Y(0) if k == n - 1 else r.uniform(lo_r + 0.2 * U, hi_r - 0.2 * U)
            ch.walk(goal, 1, cap_lo=lo_r, cap_hi=hi_r)
    elif ctx == "down_support":
        S = lo_p
        ch.p = Y(r.uniform(4.6, 5.6))
        ch.walk(S + U * r.uniform(0.7, 1.0), int(r.integers(4, 6)), noise=0.05, cap_lo=S + 0.1 * U)
        first = ch.bar(S + U * r.uniform(0.35, 0.6), l=S)
        ch.walk(S + U * r.uniform(2.6, 3.2), 3, noise=0.04, cap_lo=S + 0.1 * U)
        ch.walk(Y(0), int(r.integers(4, 6)), noise=0.05, cap_lo=S + 0.12 * U)
        ch.op("hline", 1, y=S, x0=first - 0.5, color=LEVEL, label=lbl("SUPPORT", "RESISTANCE"), dashed=True)
        ch.op("circle", 1, x=first, y=S, size=1300)
    elif ctx == "range_low":
        S = lo_p
        Rr = S + U * r.uniform(3.2, 3.9)
        ch.p = S + U * r.uniform(1.2, 2.0)
        ch.walk(Rr - 0.4 * U, 2, cap_hi=Rr - 0.05 * U, cap_lo=S + 0.1 * U)
        first = ch.bar(Rr - U * r.uniform(0.3, 0.5), h=Rr)
        ch.walk(S + 0.6 * U, 3, cap_hi=Rr - 0.05 * U, cap_lo=S + 0.1 * U)
        ch.bar(S + U * r.uniform(0.4, 0.6), l=S)
        ch.walk(Rr - 0.5 * U, 3, cap_hi=Rr - 0.05 * U, cap_lo=S + 0.1 * U)
        ch.bar(Rr - U * r.uniform(0.35, 0.55), h=Rr)
        ch.walk(Y(0), 3, cap_hi=Rr - 0.05 * U, cap_lo=S + 0.12 * U)
        ch.op("hline", 1, y=Rr, x0=-0.5, color=LEVEL, label=lbl("RANGE HIGH", "RANGE LOW"), dashed=True)
        ch.op("hline", 1, y=S, x0=-0.5, color=LEVEL, label=lbl("RANGE LOW", "RANGE HIGH"), dashed=True)
    elif ctx == "under_level":
        Rr = Y(sg * float(sp["level"]))
        if Rr <= Y(0) + 0.2 * U:
            raise ValueError(sp["name"] + ": the level must be beyond the pattern's first open")
        ch.p = Rr - U * r.uniform(2.6, 3.2)
        ch.walk(Rr - 0.4 * U, 3, noise=0.04, cap_hi=Rr - 0.05 * U)
        first = ch.bar(Rr - U * r.uniform(0.3, 0.5), h=Rr)
        ch.walk(Rr - U * r.uniform(1.6, 2.0), 2, cap_hi=Rr - 0.05 * U)
        ch.walk(Rr - 0.4 * U, 2, cap_hi=Rr - 0.05 * U)
        ch.bar(Rr - U * r.uniform(0.3, 0.5), h=Rr)
        ch.walk(Y(0), 3, cap_hi=Rr - 0.08 * U)
        ch.op("hline", 1, y=Rr, x0=first - 0.5, color=LEVEL, label=lbl("RESISTANCE", "SUPPORT"), dashed=True)
    # ---------------------------------------------------------------- 2. the pattern
    i0 = ch.i
    for (o, h, l, c) in cs:
        ch.bar(Y(c), h=Y(h), l=Y(l), o=Y(o))
    i1 = ch.i - 1
    ch.op("box", 2, x0=i0 - 0.45, x1=i1 + 0.45, y0=lo_p - 0.04 * s, y1=hi_p + 0.04 * s, color=ACCENT,
          label="", lx=i0, ly=hi_p)
    # ---------------------------------------------------------------- 3. what it shows
    zy = [lo_p, hi_p]
    for m in (sp.get("marks") or [])[:2]:
        k = int(m["candle"])
        v = _cp_part(act[k], m["part"])
        dy = m.get("dy")
        if dy is None:
            dy = {"low": -0.9, "bottom": -0.9, "high": 0.9, "top": 0.9}.get(m["part"], 0.0)
        dx = float(m.get("dx", (len(cs) - k) + 1.2))         # default: to the right, where it's still empty
        col = {"up": UP, "down": DN}.get(m.get("color"), ACCENT)
        ty = Y(sg * (v + dy))
        zy.append(ty)
        ch.op("arrow", 3, x=i0 + k, y=Y(sg * v), tx=i0 + k + dx, ty=ty, text=m["text"], color=col,
              ha="left" if dx >= 0 else "right", size=24, bg=True, upto=4)
    # the camera zooms in on the pattern for steps 2 and 3
    for j in range(max(0, i0 - 4), i0):
        zy += [ch.C[j][1], ch.C[j][2]]
    zlo, zhi = min(zy), max(zy)
    pad = max(0.35 * (zhi - zlo), 1.0 * U)
    ch.op("zoom", 2, upto=4, x0=i0 - 6.5, x1=i1 + 12.5, y0=zlo - pad, y1=zhi + pad)
    # ---------------------------------------------------------------- 4 + 5. confirmation, stop, target
    if sp["kind"] == "neutral":
        ch.op("hline", 4, y=hi_p, x0=i0 - 0.4, color=LEVEL, label="BREAK ABOVE?", dashed=True, until=6)
        ch.op("hline", 4, y=lo_p, x0=i0 - 0.4, color=LEVEL, label="BREAK BELOW?", dashed=True, until=6)
        up = sp.get("breaks", "up") == "up"
        o = ch.p
        ch.bar(o + U * r.uniform(-0.2, 0.2), cap_hi=hi_p - 0.05 * U, cap_lo=lo_p + 0.05 * U)
        n_run = run_length(ch.r, 2.3 * U, ch)                # the move after the break: 2-5 candles
        ag = {a_ + 1 for a_ in run_plan(ch.r, n_run)}         # with 1-2 small candles the other way
        if up:
            end = ch.walk(hi_p + U * r.uniform(2.0, 2.6), n_run, noise=0.04, cap_lo=lo_p + 0.1 * U, against=ag)
        else:
            end = ch.walk(lo_p - U * r.uniform(2.0, 2.6), n_run, noise=0.04, cap_hi=hi_p - 0.1 * U, against=ag)
        y_end = ch.C[end][3]
        ch.op("text", 5, x=end - 3, ty=y_end + (0.5 if up else -0.5) * s,
              text="BUYERS TOOK OVER" if up else "SELLERS TOOK OVER", color=UP if up else DN)
        ch.op("keep", 0, x0=i0 - 1, x1=i1 + 2)
        return ch, [max(1, i0 - 3), i0, i1 + 1, i1 + 1, i1 + 2, ch.i, ch.i]
    conf = sp.get("confirm")
    if conf == "none":
        i_en, entry = i1, ch.C[i1][3]
        ch.op("circle", 4, x=i_en, y=entry, size=1300)
    else:
        lvl = hi_p if conf is None else Y(_cp_level(cs, conf, bear, "high"))
        st0 = lo_p if sp.get("stop") is None else Y(_cp_level(cs, sp["stop"], bear, "low"))
        o = ch.p
        c_new = max(lvl + U * r.uniform(0.3, 0.6), o + 0.4 * U)
        i_en = ch.bar(c_new, h=c_new + ch.u(0.02, 0.05), l=max(min(o, c_new) - ch.u(0.02, 0.05), st0 + 0.03 * s), o=o)
        entry = c_new
        ch.op("hline", 4, y=lvl, x0=i0 - 0.4, color=LEVEL,
              label="CONFIRM LINE", dashed=True, until=5)
        ch.op("circle", 4, x=i_en, y=entry, size=1300)
    st0 = lo_p if sp.get("stop") is None else Y(_cp_level(cs, sp["stop"], bear, "low"))
    stop = st0 - 0.04 * s
    ch.trade(entry, stop, i_en, rr=sp.get("rr", 2), x0=i0 - 0.4, entry_label=lbl("BUY ENTRY", "SELL ENTRY"))
    ch.op("keep", 0, x0=i0 - 1, x1=i_en + 1)
    return ch, [max(1, i0 - 3), i0, i1 + 1, i1 + 1, i_en + 1, ch.i, ch.i]


def _cp_setup(pid, sp):
    name = sp["name"]
    role = CP_ROLE.get((sp["kind"], sp["role"]), "INDECISION CANDLE" if sp["kind"] == "neutral" else "CANDLESTICK PATTERN")
    conf = sp.get("confirm")
    step4 = "4  WAIT FOR A BREAK" if sp["kind"] == "neutral" else ("4  THE ENTRY" if conf == "none" else "4  CONFIRMATION")
    step5 = "5  PRICE DECIDES" if sp["kind"] == "neutral" else \
        "5  STOP + " + ("1:1 TARGET" if sp.get("rr", 2) == 1 else str(sp.get("rr", 2)) + "R TARGET")
    p5 = sp.get("p5") or (CP_P5[sp.get("breaks", "up")] if sp["kind"] == "neutral" else CP_P5[sp["kind"]])
    lines = {"p1": [sp.get("p1") or CP_P1[sp["context"]]], "p2": [sp["p2"]], "p3": [sp["p3"]],
             "p4": [sp.get("p4") or CP_P4[sp["kind"]]], "p5": [p5]}
    word = re.sub(r"[^a-z0-9]", "", name.lower())
    kind_tag = {"reversal": "reversal patterns", "continuation": "continuation patterns",
                "indecision": "indecision candles", "trap": "trap patterns"}.get(sp["role"], "candlestick patterns")
    tags = [name.lower() + " candlestick", name.lower() + " pattern", "candlestick patterns", kind_tag,
            "how to read candlesticks", "japanese candlesticks"] + list(sp.get("tags") or [])
    return dict(
        name=name + " (candlestick pattern)", short=name, build=(lambda r, base, fail=False, _sp=sp: build_candle_pattern(r, base, fail, _sp)),
        quiz=False, ai=False, fixed_dir="bear" if sp["kind"] == "bear" else "bull", playlist="Candlestick Patterns",
        subtitle=(role, role), hooks=list(sp["hooks"]), lines=lines, outros=CP_OUTROS, candle=sp, topic=sp["topic"],
        labels={1: CP_STEP1[sp["context"]], 2: "2  " + name.upper(), 3: "3  WHAT IT SHOWS", 4: step4, 5: step5,
                6: "RECAP"},
        tags=tags[:1], hashtags=["#candlestickpatterns"],
        seo=dict(tags=tags, hashtags=["#candlestickpatterns", "#" + word, "#candlesticks", "#priceaction"]))


CANDLE_ORDER = list(candle_patterns.ORDER)          # posting order of the candlestick series (topic order)
SETUPS.update({_pid: _cp_setup(_pid, candle_patterns.PATTERNS[_pid]) for _pid in CANDLE_ORDER})

# ---------------------------------------------------------------- YouTube titles (owner's style, Dec 6 2026)
# Search words first or a pain point ("Stop chasing...", "How to spot ... before it traps you"), one clear
# promise, no hype. Every title must match what the video really shows. The spoken script is not changed:
# only the YouTube title is picked from these lists (never one used recently).
TITLES = {
    "breakout_retest": ["Stop Chasing Breakouts \u2014 Wait for the Retest",
                        "Stock Trading for Beginners: Wait for the Retest",
                        "How to Trade a Breakout and Retest (Step by Step)",
                        "Range Breakout Strategy: Entry, Stop and Target",
                        "Why Patient Traders Wait for the Retest"],
    "fakeout": ["How to Spot a Fake Breakout Before It Traps You",
                "Fake Breakout? Trade the Trap Instead",
                "Why Most Breakouts Fail (and What to Do Instead)",
                "Fake Breakout Trap: How to Spot It Early"],
    "structure": ["Market Structure for Beginners: Read the Trend",
                  "Break of Structure Explained in 40 Seconds",
                  "How to Spot a Trend Reversal Early",
                  "Stop Trading Against the Trend \u2014 Read Structure First"],
    "sr_flip": ["Support and Resistance Flip: The Level That Changes Sides",
                "Stop Ignoring Broken Levels \u2014 They Flip",
                "How to Trade a Broken Level on the Retest",
                "Support and Resistance for Beginners: The Flip"],
    "sr_bounce": ["Support and Resistance Bounce: Don't Chase, Wait One Candle",
                  "Stop Guessing Bounces \u2014 Use the Rejection Close",
                  "Support and Resistance Strategy for Beginners",
                  "How to Trade a Rejection Candle at a Key Level"],
    "trendline": ["How to Trade the Trendline Break and Retest",
                  "Trendline Break? Wait for the Retest First",
                  "How to Spot a Trend Change Early With a Trendline",
                  "Trendline Trading for Beginners: Break and Retest"],
    "trendline_bounce": ["Trendline Bounce: Join the Trend Without Chasing",
                         "How to Trade the Third Touch of a Trendline",
                         "Stop Chasing Trends \u2014 Trade the Trendline Pullback",
                         "Trend Trading for Beginners: The Trendline Bounce"],
    "flag": ["How to Trade a {flag_t} (Step by Step)",
             "{flag_t} Pattern: Trend Pause or Trend Over?",
             "Stop Missing Continuation Moves \u2014 Trade the {flag_t}",
             "{flag_t} for Beginners: Pole, Flag, Breakout"],
    "body_close": ["Stop Chasing Breakouts \u2014 Wait for Confirmation",
                   "Wick or Body? The Rule That Filters Fake Breakouts",
                   "Stop Getting Trapped by Wicks \u2014 Wait for the Close",
                   "Fake Breakout or Real? Check the Candle Close"],
    "orb": ["Opening Range Breakout: Wait 30 Minutes First",
            "Opening Range Breakout Strategy for Beginners",
            "Don't Trade the Open Blindly \u2014 Mark the First 30 Minutes",
            "Opening Range Breakout: Wait for the Retest"],
    "impulse": ["How to Trade a Momentum Breakout as It Happens",
                "Momentum Candle Breakout: Catch the Live Break",
                "Scalping for Beginners: The Impulse Breakout",
                "Impulse Breakout: When Not to Wait for a Retest"],
    "sweep": ["How to Spot a Stop Hunt Before It Traps You",
              "Why Your Stop Keeps Getting Hunted",
              "Liquidity Sweep Explained: Wait for the Reclaim",
              "Equal {wick_t} Are a Magnet for Stop Losses"],
    "chop_filter": ["When NOT to Trade: Spot the Chop Before It Costs You",
                    "Stop Trading the Chop \u2014 Wait for Clean Price Action",
                    "Choppy Market? Here's How to Tell",
                    "Trading Discipline: How to Skip the Chop"],
    "scaling_8080": ["Stop Giving Back Your Profits \u2014 Use the 80/80 Rule",
                     "When to Take Profit: The 80/80 Rule",
                     "When to Move Your Stop to Breakeven",
                     "How to Scale Out of a Trade (Simple Rule)"],
    "two_candle_a": ["How to Trade a Strong Breakout of a Key Level",
                     "Breakout Entry: Close or Wick Tip? Here's the Rule",
                     "Stop Guessing Breakout Entries \u2014 The ShinobiMaster Rule",
                     "Strong vs Weak Breakout Candle: How to Tell"],
    "two_candle_b": ["Stop Entering Breakouts Too Early \u2014 Wait for the Retest",
                     "Breakout and Retest: The ShinobiMaster Stop B Entry",
                     "Wait for the Retest, Then Take the Break",
                     "The Patient Breakout Entry"],
}


def _candle_titles(sp):
    name, kind, role = sp["name"], sp["kind"], sp["role"]
    conf = sp.get("confirm") != "none"                 # "none" = entry at the pattern's own close
    noun = name if re.search(r"candle|bar|line|star|cover|doji|top|bottom", name, re.I) else name + " Candlestick"
    act = "Buy" if kind == "bull" else "Sell"
    if kind == "neutral" or role == "indecision" and kind == "neutral":
        return ["What the " + name + " Really Means",
                name + ": Don't Guess \u2014 Let Price Decide",
                "How to Read the " + noun]
    out = ["How to Trade the " + noun, name + " Explained for Beginners"]
    if role == "trap":
        out.append("How to Spot the " + name + " Trap Early")
    elif role == "continuation":
        out.append(name + ": Is the " + ("Uptrend" if kind == "bull" else "Downtrend") + " Still On?")
    if conf:
        out += [name + ": Wait for Confirmation Before You " + act,
                "Stop " + act + "ing Every " + name + " \u2014 Do This First"]
    return out


for _sid, _ts in TITLES.items():
    SETUPS[_sid]["titles"] = _ts
for _pid in CANDLE_ORDER:
    SETUPS[_pid]["titles"] = _candle_titles(candle_patterns.PATTERNS[_pid])


# ---- owner (Dec 6, 2026): every upload must be clearly ORIGINAL teaching.
# 1) No two uploads ever share a chart: each chart gets a fingerprint (its price path, squeezed to 32 steps)
#    and is redrawn if it is (nearly) the same as any chart this setup + direction has posted before.
# 2) Fresh commentary on every Short: the free AI rewords the explanation lines (hook, context, "what it
#    shows", outro). The lines that carry the trade rules (the pattern's shape, entry, stop, target) keep
#    their checked wording, and every reworded line is checked before it is used. The owner's Two-Candle
#    method is never reworded.
FP_MIN_DISTANCE = 0.03       # charts whose candles sit (on average) within 3% of the chart's height count as the same


def chart_fingerprint(D):
    """'v2' + candle count + every candle's close on a 0-255 scale of the chart's own height (2 hex digits)."""
    C = np.asarray(D["C"], dtype=float)
    lo, hi = float(C[:, 2].min()), float(C[:, 1].max())
    c = (C[:, 3] - lo) / max(hi - lo, 1e-9)
    return "v2%02x" % min(len(C), 255) + "".join("%02x" % min(255, int(round(v * 255))) for v in c)


def fp_distance(a, b):
    """0 = the same chart, 1 = completely different. Charts with a different number of candles are different."""
    if not a or not b or len(a) != len(b) or a[:4] != b[:4]:
        return 1.0
    xa = [int(a[i:i + 2], 16) for i in range(4, len(a), 2)]
    xb = [int(b[i:i + 2], 16) for i in range(4, len(b), 2)]
    return sum(abs(x - y) for x, y in zip(xa, xb)) / (255.0 * max(len(xa), 1))


def unique_chart(setup, setup_id, direction, seed, entries, fail=False, tries=12):
    """make_chart_data, redrawn with a new seed until the chart differs from every chart this setup and
    direction has posted before. Returns (D, fingerprint, redraws)."""
    old = [e.get("chart_fp") for e in entries
           if e.get("setup") == setup_id and e.get("direction") == direction and e.get("chart_fp")]
    best = None
    for k in range(tries):
        D = make_chart_data(setup, np.random.default_rng(seed + 7919 * k), direction, fail=fail)
        fp = chart_fingerprint(D)
        gap = min([fp_distance(fp, o) for o in old] or [1.0])
        if gap >= FP_MIN_DISTANCE:
            if k:
                print("Chart redrawn", k, "time(s) so it isn't like an earlier upload.")
            return D, fp, k
        if best is None or gap > best[2]:
            best = (D, fp, gap)
    print("Every redraw was close to an earlier chart - using the most different one.")
    return best[0], best[1], tries


COMMENTARY = [""]
REWORD_KEYS = {"cp": ("hook", "p1", "p3", "outro"), "sp": ("hook", "p1", "outro"), "quiz": ("hook", "outro")}
_NUM_WORDS = re.compile(r"\b(zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|"
                        r"forty|fifty|hundred|thousand|half|double|triple|percent|\d+)\b", re.I)
_SAFETY = re.compile(r"demo|backtest|past charts|old charts|not financial advice|practice|test it", re.I)


def reword_kind(setup_id, quiz):
    if setup_id.startswith("two_candle"):
        return None                                  # the owner's own method keeps its exact wording
    if quiz:
        return "quiz"
    if setup_id.startswith("cp_"):
        return "cp"
    if setup_id.startswith("sp_"):
        return "sp"
    return None                                      # the setup Shorts already get a full AI script


def reword_ok(key, old, new, setup, d):
    """Why a reworded line can't be used ('' = it's fine)."""
    words = len(new.split())
    if not 5 <= words <= max(30, int(len(old.split()) * 1.6)):
        return "length"
    if new.strip().lower() == old.strip().lower():
        return "unchanged"
    if BANNED.search(new) or "{" in new or re.search(r"[^\x00-\x7F]", new):
        return "content rules"
    if re.search(r"%|win rate|always|never fails|guarantee|profit every|sure", new, re.I) and not \
            re.search(r"%|win rate|always|never fails|guarantee|profit every|sure", old, re.I):
        return "a claim the original doesn't make"
    olds = {w.lower() for w in _NUM_WORDS.findall(old)}
    if any(w.lower() not in olds for w in _NUM_WORDS.findall(new)):
        return "a number the original doesn't have"
    wrong = r"\b(bullish|go long|buy)\b" if d["label"] == "BEARISH" else r"\b(bearish|go short|sell)\b"
    if key != "hook" and re.search(wrong, new, re.I) and not re.search(wrong, old, re.I):
        return "the wrong direction"
    short = (setup.get("short") or "").lower()
    if short and short in old.lower() and short not in new.lower():
        return "dropped the pattern's name"
    if key == "outro" and _SAFETY.search(old) and not _SAFETY.search(new):
        return "dropped the practice / not-advice line"
    return ""


def ai_reword(seg, setup, setup_id, d, quiz):
    """Fresh wording for the explanation lines of a candlestick, strategy or quiz Short (one AI call).
    Any line that fails a check keeps its built-in wording, so a run never breaks."""
    COMMENTARY[0] = ""
    kind = reword_kind(setup_id, quiz)
    key = (os.environ.get("AI_API_KEY") or "").strip()
    if not kind or not key:
        return seg
    keys = [k for k in REWORD_KEYS[kind] if seg.get(k)]
    base = ((os.environ.get("AI_BASE_URL") or "").strip() or AI_DEFAULT_BASE).rstrip("/")
    model = (os.environ.get("AI_MODEL") or "").strip() or AI_DEFAULT_MODEL
    rules = "\n".join("- " + p + ": " + seg[p] for p in PHASES if p not in keys and seg.get(p))
    lines = "\n".join("- " + k + ": " + seg[k] for k in keys)
    prompt = (
        "These are lines from a ~40 second vertical YouTube Short teaching '" + setup.get("name", setup_id) +
        "' (a " + d["label"].lower() + " example). Reword ONLY the lines listed under REWORD, so this video's "
        "commentary is fresh and different from other videos. Keep the exact meaning and every fact: do not add "
        "numbers, results, win rates, promises or new claims, do not change the direction, keep the pattern's "
        "name if a line has it, and keep any practice / not-financial-advice idea in the outro. Plain spoken "
        "English for beginners, 1-2 short sentences per line, similar length to the original.\n"
        "Context (do NOT reword these, they carry the trade rules):\n" + rules + "\n\nREWORD:\n" + lines +
        "\n\nReturn ONLY a JSON object with exactly these keys: " + ", ".join(keys) + ".")
    try:
        txt = _chat(base, key, model, prompt)
        data = json.loads(re.search(r"\{.*\}", txt, re.S).group(0))
    except Exception as e:                           # noqa: BLE001
        print("Fresh commentary not available (" + str(e)[:80] + ") - built-in lines used.")
        return seg
    out, used = dict(seg), []
    for k in keys:
        new = re.sub(r"\s+", " ", str(data.get(k, ""))).strip()
        why = reword_ok(k, seg[k], new, setup, d) if new else "missing"
        if why:
            print("Kept the built-in", k, "line (reworded one had " + why + ").")
        else:
            out[k] = new
            used.append(k)
    if used:
        COMMENTARY[0] = " + fresh AI commentary (" + ", ".join(used) + ")"
        print("Fresh commentary for:", ", ".join(used))
    return out


SIGN_OFFS = [
    "Thanks for watching. If you want to learn more, check out the channel for full lessons.",
    "Thanks for watching. Want to learn more? Check out the ShinobiMaster channel.",
    "Thanks for watching. There's a lot more to learn on the channel, so check it out.",
]


def add_sign_off(seg, seed):
    """Owner's rule (Dec 6, 2026): every Short ends with thanks + an invite to the channel (spoken, with captions).
    Uses its own random picker so nothing else in the video changes. When the owner has recorded his own
    sign-off (my_voice/signoff.m4a), his recording is used instead of the AI line (see own_clip)."""
    out = dict(seg)
    line = own_text("signoff") if own_file("signoff") else random.Random(int(seed) + 991).choice(SIGN_OFFS)
    OWN_USED["signoff"] = line if own_file("signoff") else ""
    out["outro"] = (out.get("outro", "").rstrip() + " " + line).strip()
    return out


# ---- owner (Dec 6, 2026): "I just want to record once and you put them on every Short and video".
# Put two phone recordings in the repo folder  my_voice/ :
#     my_voice/intro.m4a    -> read INTRO line below   (used near the start of every long lesson)
#     my_voice/signoff.m4a  -> read SIGNOFF line below (used at the end of every Short AND every lesson)
# Any phone format works (.m4a .mp3 .wav .aac .ogg .webm .mp4 .caf .flac). To say different words, also add
# my_voice/intro.txt / my_voice/signoff.txt with exactly what you said (the captions show that text).
# No recording = the AI voice says the line, as before. Shorts don't get the intro: it would push the hook out of
# the first second (set the repo Variable SHORT_INTRO=1 to add it to Shorts too, right after the hook).
OWN_DIR = os.environ.get("MY_VOICE_DIR") or "my_voice"
OWN_EXTS = (".m4a", ".mp3", ".wav", ".aac", ".ogg", ".oga", ".opus", ".webm", ".mp4", ".caf", ".flac")
OWN_DEFAULT = {
    "intro": "Hey, ShinobiMaster here. Welcome to the Trading Academy. Let's get into it.",
    "signoff": "Thanks for watching. I'm ShinobiMaster. If you want to learn more, check out the channel.",
}
OWN_USED = {"intro": "", "signoff": ""}


def own_file(name):
    """The owner's recording my_voice/<name>.<any phone format>, or None."""
    if not os.path.isdir(OWN_DIR):
        return None
    for fn in sorted(os.listdir(OWN_DIR)):
        stem, ext = os.path.splitext(fn)
        if stem.lower() == name and ext.lower() in OWN_EXTS and os.path.getsize(os.path.join(OWN_DIR, fn)) > 1000:
            return os.path.join(OWN_DIR, fn)
    return None


def own_text(name):
    """What the owner says in that recording (my_voice/<name>.txt if he wrote one, else the default line)."""
    p = os.path.join(OWN_DIR, name + ".txt")
    if os.path.exists(p):
        with open(p, encoding="utf-8", errors="replace") as fh:
            t = " ".join(fh.read().split())
        if t:
            return t
    return OWN_DEFAULT[name]


def own_clip(name, work):
    """The owner's recording as a clean 44.1 kHz mono WAV (silence trimmed off both ends, rumble removed,
    loudness evened out, the usual short pause after it) -> (path, seconds), or None if there is none."""
    src = own_file(name)
    if not src:
        return None
    out = os.path.join(work, "own_" + name + ".wav")
    if not os.path.exists(out):
        trim = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vn", "-ac", "1", "-ar", "44100",
                        "-af", trim + ",areverse," + trim + ",areverse,highpass=f=80,"
                        "loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=" + str(GAP),
                        "-c:a", "pcm_s16le", out], check=True)
        VOICE_USED.add("ShinobiMaster (own " + name + ")")
    with wave.open(out) as w:
        return out, w.getnframes() / w.getframerate()


def _join_wavs(paths, out):
    with wave.open(out, "wb") as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(44100)
        for p in paths:
            with wave.open(p) as w:
                o.writeframes(w.readframes(w.getnframes()))
    return out


def pick_title(rng, setup, d, avoid=()):
    """The YouTube title in the owner's style, never one used recently. None = keep the old title."""
    ts = setup.get("titles")
    if not ts:
        return None
    seen = {a.lower().replace(" #shorts", "").strip() for a in avoid}
    fresh = [x for x in ts if fill(x, d).lower() not in seen] or ts
    return fill(rng.choice(fresh), d)

# ================================================= chart-pattern STRATEGY Shorts (MANUAL ONLY)
# Posted only with the "Post Chart Strategy Now" button (strategy-now.yml), never by the daily schedule.
# Data: strategy_part_*.py (format: strategy_tools.py). One entry = a bullish Short + its mirror, the bearish one.
# Owner's trade rules (Dec 6, 2026): ENTRY = close of the breakout candle beyond the pattern line,
# STOP = beyond the last swing, TARGET = the measured move (the pattern's height added from the breakout).
# The run into the target is 2-5 candles with 1-2 small candles the other way (Chart.trade).
SP_PLAYLIST = "Chart Pattern Strategies"
SP_RPAD = 16                       # room on the right for the line labels and the measured-move bracket
SP_ROLE = {"reversal": ("BULLISH REVERSAL PATTERN", "BEARISH REVERSAL PATTERN"),
           "continuation": ("BULLISH CONTINUATION PATTERN", "BEARISH CONTINUATION PATTERN"),
           "trap": ("BULLISH TRAP TRADE", "BEARISH TRAP TRADE")}
SP_OUTROS = [
    "This chart is an illustrative example, not a real trade. Backtest the pattern before you risk money. "
    "Not financial advice.",
    "Patterns fail too, so this is only an illustrative example. Backtest it on past charts first. "
    "Follow for the next strategy.",
    "An illustrative example, not a promise. Test it on old charts or a demo account first. Not financial advice.",
]
SP_P4 = "Your entry is the close of that breakout candle. Go {side} there, not on the first wick through the line."
SP_P4_RETEST = ("Don't chase the breakout. Wait for the next candle to come back and test the line, "
                "then go {side} when it closes back {beyond} it.")
SP_NO_RETEST = ("corridor", "island", "v_shape", "wedge_retest",   # no line to retest / retest already built in
                "wolfe")                                            # stop sits right next to the 1-3 line


class SPView:
    """W in the pattern checks: the real candles at the waypoints, in units (bullish orientation)."""

    def __init__(self, C, P, base, k):
        self.C, self.P, self.base, self.k = C, P, base, k

    def _c(self, n):
        return self.C[self.P[n][0]]

    def hi(self, n):
        return (self._c(n)[1] - self.base) / self.k

    def lo(self, n):
        return (self._c(n)[2] - self.base) / self.k

    def cl(self, n):
        return (self._c(n)[3] - self.base) / self.k

    def x(self, n):
        return self.P[n][0]

    def v(self, n):
        tag = self.P[n][2]
        return self.hi(n) if tag == "pk" else (self.lo(n) if tag == "tr" else self.cl(n))

    def slope(self, a, b):
        return (self.v(b) - self.v(a)) / (self.x(b) - self.x(a))

    def line(self, a, b, n):
        if self.x(a) == self.x(b):
            return self.v(a)
        return self.v(a) + self.slope(a, b) * (self.x(n) - self.x(a))


def _sp_points(sp):
    """{name: (x, y, tag)} and the waypoint names in order."""
    P, names = {}, []
    for w in sp["path"]:
        x, y = int(w[0]), float(w[1])
        tag = w[2] if len(w) > 2 else ""
        name = w[3] if len(w) > 3 and w[3] else "w%d" % x
        P[name] = (x, y, tag)
        names.append(name)
    if P[names[0]][0] != 0 or any(P[b][0] <= P[a][0] for a, b in zip(names, names[1:])):
        raise ValueError("strategy path: x must start at 0 and go up")
    return P, names


def _sp_line(P, a, b):
    """The straight line through waypoints a and b (units): f(x) -> y."""
    (xa, ya, _), (xb, yb, _) = P[a][:3], P[b][:3]
    if xa == xb:
        return lambda x, _y=ya: _y
    m = (yb - ya) / (xb - xa)
    return lambda x, _a=xa, _y=ya, _m=m: _y + _m * (x - _a)


SP_VARIETY = (os.environ.get("CHART_VARIETY") or "1").strip().lower() not in ("0", "off", "no", "false")


def _sp_stretch(P, names, r):
    """Owner (Dec 6 2026): no two uploads share a chart. Each leg of the pattern gets a random length
    (70%-145% of the written one, legs of 1 candle stay 1), so every strategy chart has its own rhythm.
    The prices of the swing points don't change."""
    out, x = dict(P), 0
    for a, b in zip(names, names[1:]):
        gap = P[b][0] - P[a][0]
        x += gap if gap <= 1 else max(1, int(round(gap * r.uniform(0.7, 1.45))))
        out[b] = (x,) + tuple(P[b][1:])
    return out


def _sp_problems(ch, spd):
    """Every trade and shape rule of a built strategy chart (empty list = the chart is correct).
    Used to accept a one-of-a-kind (stretched) chart only when it still follows every rule."""
    m = ch.sp
    C = np.array(ch.C)
    P, names, k, base0 = m["P"], m["names"], m["k"], m["base0"]
    s = ch.s
    e = []
    Y = lambda v: base0 + v * k
    W = SPView(C, P, base0, k)
    # pattern shape rules
    for msg in spd["check"](W):
        e.append("shape: " + msg)
    # waypoints pinned exactly
    for n in names:
        x, y, tag = P[n]
        if tag == "pk" and abs(C[x][1] - Y(y)) > 1e-9:
            e.append("pk not exact " + n)
        if tag == "tr" and abs(C[x][2] - Y(y)) > 1e-9:
            e.append("tr not exact " + n)
    # each leg stays inside its pinned endpoints
    for a, b in zip(names, names[1:]):
        (xa, ya, ta), (xb, yb, tb) = P[a], P[b]
        seg = C[xa + 1:xb]
        if len(seg):
            if tb == "pk" and yb >= ya and seg[:, 1].max() > Y(yb) + 1e-9:
                e.append("leg pokes above peak " + b)
            if ta == "pk" and ya >= yb and seg[:, 1].max() > Y(ya) + 1e-9:
                e.append("leg pokes above peak " + a)
            if tb == "tr" and yb <= ya and seg[:, 2].min() < Y(yb) - 1e-9:
                e.append("leg dips below trough " + b)
            if ta == "tr" and ya <= yb and seg[:, 2].min() < Y(ya) - 1e-9:
                e.append("leg dips below trough " + a)
    # role lines are never crossed before the breakout
    i_bo = m["i_bo"]
    for ln in spd.get("lines", []):
        role = ln.get("role")
        if not role:
            continue
        if "h" in ln:
            f = lambda x, _y=P[ln["h"]][1]: _y
            x0 = P[ln.get("x0", ln["h"])][0]
            cap_to = ln.get("cap_to", "bo")
        else:
            a, b = ln["seg"]
            (xa, ya, _), (xb, yb, _) = P[a], P[b]
            mm = 0 if xa == xb else (yb - ya) / (xb - xa)
            f = lambda x, _xa=xa, _ya=ya, _m=mm: _ya + _m * (x - _xa)
            x0 = min(xa, xb)
            cap_to = ln.get("cap_to", "bo" if ln.get("trigger") else ln.get("end", b))
        x1 = i_bo - 1 if cap_to == "bo" else P[cap_to][0]
        for i in range(x0, x1 + 1):
            if role == "upper" and C[i][1] > Y(f(i)) + 1e-9:
                e.append("crosses upper line at %d" % i)
                break
            if role == "lower" and C[i][2] < Y(f(i)) - 1e-9:
                e.append("crosses lower line at %d" % i)
                break
    # the breakout: entry = close of the breakout candle beyond the trigger line
    tf = m["tf"]
    if not C[i_bo][3] > tf[i_bo] + 1e-9:
        e.append("breakout close not beyond the line")
    i_en = m.get("i_en", i_bo)
    if m.get("retest"):
        if i_en != i_bo + 1:
            e.append("retest is not the next candle")
        lvl = tf[i_en]
        if not C[i_en][2] <= lvl + 1e-9:
            e.append("retest wick does not reach the line")
        if not C[i_en][2] >= lvl - 0.05 * s - 1e-9:
            e.append("retest wick goes too far through the line")
        if not C[i_en][3] > lvl + 1e-9:
            e.append("retest does not close back beyond the line")
        if abs(m["entry"] - C[i_en][3]) > 1e-9:
            e.append("entry is not the retest close")
    elif abs(m["entry"] - C[i_bo][3]) > 1e-9:
        e.append("entry is not the breakout close")
    for i in range(m["x_last"], i_bo):
        if C[i][3] >= tf[i] - 1e-9:
            e.append("closed beyond the line before the breakout (%d)" % i)
            break
    if spd.get("gap_break"):
        a, b = spd["island"]
        if C[i_bo][2] <= max(C[j][1] for j in range(P[a][0], P[b][0] + 1)):
            e.append("no gap back over the island")
    # stop beyond the last swing, never touched
    sw = C[m["x_swing"]][2]
    if not m["stop"] < sw - 1e-9:
        e.append("stop not beyond the last swing")
    if C[m["x_swing"] + 1:, 2].min() <= m["stop"]:
        e.append("stop touched")
    # target = measured move, recomputed from the candles
    hs = spd["height"]
    val = lambda n: W.v(n) * k + base0
    if hs[0] == "gap":
        ups = [l for l in spd["lines"] if l.get("role") == "upper"][0]
        dns = [l for l in spd["lines"] if l.get("role") == "lower"][0]
        def lv(l, x):
            if "h" in l:
                return W.v(l["h"])
            return W.line(l["seg"][0], l["seg"][1], hs[1]) if True else None
        H = (lv(ups, 0) - lv(dns, 0)) * k
    elif hs[0] == "trigline":
        H = abs(tf[P[hs[1]][0]] - val(hs[1]))
    elif hs[0] == "trig":
        H = abs(tf[i_bo] - val(hs[1]))
    else:
        H = abs(val(hs[0]) - val(hs[1]))
    basel = val(spd["target_base"]) if spd.get("target_base") else tf[i_bo]
    if abs(m["target"] - (basel + H)) > 1e-6:
        e.append("target is not the measured move")
    # the run: 2-5 candles, 1-2 small ones the other way, last one reaches the target
    run = C[i_en + 1:]
    n = len(run)
    green = run[:, 3] > run[:, 0]
    if not 2 <= n <= 5:
        e.append("run length %d" % n)
    if not 1 <= int((~green).sum()) <= 2:
        e.append("opposite candles %d" % int((~green).sum()))
    if not green[-1] or run[-1, 1] < m["target"] - 1e-9:
        e.append("last candle misses the target")
    if n > 1 and (run[:-1, 1] >= m["target"] - 1e-9).any():
        e.append("target reached before the last candle")
    if (~green).any() and green.any():
        if np.abs(run[~green, 3] - run[~green, 0]).max() >= np.abs(run[green, 3] - run[green, 0]).mean():
            e.append("opposite candle not small")
    # the drawn lines match
    hl = {o.get("label") if not isinstance(o.get("label"), tuple) else o["label"][0]: o for o in ch.ops if o["kind"] == "hline"}
    if abs(hl["BUY ENTRY"]["y"] - m["entry"]) > 1e-9 or abs(hl["STOP LOSS"]["y"] - m["stop"]) > 1e-9 or \
            abs(hl["TARGET"]["y"] - m["target"]) > 1e-9:
        e.append("drawn entry/stop/target lines don't match")
    mz = [o for o in ch.ops if o["kind"] == "measure"]
    if not mz or abs(mz[0]["y0"] - basel) > 1e-9 or abs(mz[0]["y1"] - m["target"]) > 1e-9:
        e.append("measured-move bracket wrong")
    return e


def build_strategy(r, base, fail, sp):
    """A stretched (one-of-a-kind) version of the pattern when it still passes the pattern's own shape
    check; otherwise the pattern exactly as written."""
    if SP_VARIETY:
        for _ in range(6):
            try:
                ch, rv = _build_strategy(r, base, fail, sp, stretch=True)
                if not _sp_problems(ch, sp):
                    return ch, rv
            except Exception:                    # noqa: BLE001 - a stretch that can't be drawn: try again
                pass
    return _build_strategy(r, base, fail, sp, stretch=False)


def _build_strategy(r, base, fail, sp, stretch=False):
    s = r.uniform(3.0, 4.5)
    k = s                                       # 1 unit = 1 span
    P, names = _sp_points(sp)
    if stretch:
        P = _sp_stretch(P, names, r)

    def Y(v):
        return base + v * k

    def xof(n):
        return P[n][0]

    # ---- the pattern's lines (units) and which of them no candle may cross
    lines, trig = [], None
    for ln in sp.get("lines", []):
        if "h" in ln:
            f = (lambda x, _y=P[ln["h"]][1]: _y)
            x0, end = xof(ln.get("x0", ln["h"])), ln.get("end", "right")
            cap_to = ln.get("cap_to", "bo")
        else:
            a, b = ln["seg"]
            f, x0, end = _sp_line(P, a, b), min(xof(a), xof(b)), ln.get("end", b)
            cap_to = ln.get("cap_to", "bo" if ln.get("trigger") else end)
        L = dict(spec=ln, f=f, x0=x0, end=end, cap_to=cap_to, role=ln.get("role"), trigger=bool(ln.get("trigger")))
        lines.append(L)
        if L["trigger"]:
            trig = L
    island = sp.get("island")
    ceil = [None]                               # the island's ceiling (units), known once the gap is made

    def caps(i, lo_u, hi_u, use_island=True):
        hi, lo = hi_u, lo_u
        for L in lines:
            if L["role"] and L["x0"] <= i and (L["cap_to"] == "bo" or i <= xof(L["cap_to"])):
                v = L["f"](i)
                if L["role"] == "upper":
                    hi = min(hi, v)
                else:
                    lo = max(lo, v)
        if use_island and island and ceil[0] is not None and xof(island[0]) <= i <= xof(island[1]):
            hi = min(hi, ceil[0])
        return Y(hi), Y(lo)

    def dist():
        return r.uniform(0.06, 0.18) * k        # how far a close sits from a pinned high / low

    ch = Chart(r, s, Y(P[names[0]][1]))
    ch.fail = False

    def put(c, i, lo_u, hi_u, h=None, l=None, close_hi=None, low_floor=None, use_island=True):
        """One candle at index i. Its high/low never cross a line at i, and its close never crosses a line
        at i or i+1 (the next candle opens there), so a sloped line is never crossed by an open either."""
        hi_i, lo_i = caps(i, lo_u, hi_u, use_island)
        hi_n, lo_n = caps(i + 1, lo_u, hi_u, use_island)
        top = min(hi_i, hi_n) - 0.02 * s
        bot = max(lo_i, lo_n) + 0.02 * s
        if close_hi is not None:
            top = min(top, close_hi)
        if low_floor is not None:
            bot = max(bot, low_floor + 0.02 * s)
            lo_i = max(lo_i, low_floor)
        c = (top + bot) / 2 if top < bot else min(max(c, bot), top)
        o = ch.p
        hh = h if h is not None else max(o, c) + ch.u(0.02, 0.08)
        ll = l if l is not None else min(o, c) - ch.u(0.02, 0.08)
        if h is None:
            hh = min(hh, hi_i)
        if l is None:
            ll = max(ll, lo_i)
        ch.C.append([o, max(hh, o, c), min(ll, o, c), c])
        ch.p = c
        return len(ch.C) - 1

    # ---- candle 0
    y0, t0 = P[names[0]][1], P[names[0]][2]
    if t0 == "pk":
        ch.p = Y(y0) - dist() - 0.2 * k
        put(Y(y0) - dist(), 0, y0 - 3.0, y0, h=Y(y0))
    elif t0 == "tr":
        ch.p = Y(y0) + dist() + 0.2 * k
        put(Y(y0) + dist(), 0, y0, y0 + 3.0, l=Y(y0))
    else:                                       # a normal candle that already leans toward the first leg
        y1 = P[names[1]][1]
        ch.p = Y(y0) + (0.3 if y1 < y0 else -0.3) * k * r.uniform(0.8, 1.2)
        put(Y(y0), 0, y0 - 3.0, y0 + 3.0)

    # ---- the pattern, leg by leg: every waypoint's high / low is hit exactly
    trig_u = trig["f"] if trig else None
    for a, b in zip(names, names[1:]):
        (xa, ya, ta), (xb, yb, tb) = P[a], P[b]
        n = xb - xa
        top_tag = tb if yb >= ya else ta
        bot_tag = tb if yb < ya else ta
        hi_u = max(ya, yb) + (0.0 if top_tag == "pk" else 0.08)
        lo_u = min(ya, yb) - (0.0 if bot_tag == "tr" else 0.08)
        if tb == "pk":
            target = Y(yb) - dist()
        elif tb == "tr":
            target = Y(yb) + dist()
        else:
            target = Y(yb)
        last_hi = None
        if b == names[-1] and trig_u is not None:           # the last close stays on the near side of the line
            last_hi = min(Y(trig_u(xb)), Y(trig_u(xb + 1))) - 0.06 * s
        if island and b == island[0]:                       # the gap into the island
            if n > 1:
                raise ValueError("the leg into the island must be 1 candle")
            gl = ch.C[-1][2]
            o = gl - 0.45 * k
            c = min(target, o - 0.15 * k)
            ch.C.append([o, o + 0.02 * k, min(o, c) - ch.u(0.02, 0.05), c])
            ch.p = c
            ceil[0] = (gl - base) / k - 0.3
            continue
        start = ch.p
        for j in range(1, n + 1):
            c = start + (target - start) * j / n
            if j < n:
                c += ch.u(-0.05, 0.05)
            put(c, xa + j, lo_u, hi_u,
                h=Y(yb) if (j == n and tb == "pk") else None, l=Y(yb) if (j == n and tb == "tr") else None,
                close_hi=last_hi if j == n else None)

    def val(n):                                   # a waypoint's real value (price): high / low / close
        c_ = ch.C[xof(n)]
        tag = P[n][2]
        return c_[1] if tag == "pk" else (c_[2] if tag == "tr" else c_[3])

    # ---- the trigger level (price)
    if trig is not None:
        def tf(x):
            return Y(trig_u(x))
    else:
        tsp = sp["trigger"]
        lvl = ch.C[xof(tsp["candle_high"])][1] if "candle_high" in tsp else ch.C[xof(tsp["candle_low"])][2]

        def tf(x, _l=lvl):
            return _l
    sw = sp["stop"]
    sw_val = ch.C[xof(sw)][2]                     # the last swing (bullish: its low)
    stop = sw_val - 0.06 * s

    # ---- approach: a few candles toward the line, never through it
    n_app = int(sp.get("approach", 2))
    if n_app:
        goal = min(tf(ch.i + n_app - 1), tf(ch.i + n_app)) - r.uniform(0.1, 0.25) * s
        goal = max(goal, ch.p + 0.05 * s)
        start = ch.p
        for j in range(1, n_app + 1):
            i = ch.i
            c = start + (goal - start) * j / n_app + (ch.u(-0.04, 0.04) if j < n_app else 0.0)
            put(c, i, -99.0, 99.0, close_hi=min(tf(i), tf(i + 1)) - 0.03 * s, low_floor=sw_val, use_island=False)

    # ---- the breakout candle: its close is the entry
    i_bo = ch.i
    tb_ = tf(i_bo)
    o = ch.p
    c = tb_ + r.uniform(0.22, 0.38) * s
    if sp.get("gap_break"):
        isl_hi = max(ch.C[j][1] for j in range(xof(island[0]), xof(island[1]) + 1))
        o = isl_hi + max(0.15 * k, 0.5 * (tb_ - isl_hi))
        lo_b = o - ch.u(0.01, 0.03)
    else:
        lo_b = max(min(o, c) - ch.u(0.02, 0.06), stop + 0.12 * s)
    ch.bar(c, h=c + ch.u(0.02, 0.06), l=lo_b, o=o)
    entry = c
    # ---- owner's rule (Dec 6, 2026): wait for the RETEST. The next candle comes back to the broken line with
    # a wick (any colour) and closes back on the breakout side; the entry is that close. The stop stays
    # beyond the pattern. Patterns with no line to retest (corridor bounce, island gap, V-shape), the
    # wedge break-and-retest (its retest is already part of the pattern) and the Wolfe Wave (its stop sits
    # right next to the 1-3 line) keep the breakout-close entry.
    retest = not any(sp is strategy_patterns.PATTERNS.get(k_) for k_ in SP_NO_RETEST)
    i_en = i_bo
    if retest:
        i_rt = ch.i
        lvl = tf(i_rt)
        o = ch.p
        c_rt = lvl + r.uniform(0.10, 0.30) * s
        lo_rt = lvl - ch.u(0.0, 0.03)
        ch.bar(c_rt, h=max(o, c_rt) + ch.u(0.02, 0.06), l=max(lo_rt, stop + 0.12 * s), o=o)
        entry = c_rt
        i_en = i_rt

    # ---- measured move
    hs = sp["height"]
    if hs[0] == "gap":
        up = [L for L in lines if L["role"] == "upper"][0]
        dn = [L for L in lines if L["role"] == "lower"][0]
        height = (up["f"](xof(hs[1])) - dn["f"](xof(hs[1]))) * k
    elif hs[0] == "trigline":
        height = abs(tf(xof(hs[1])) - val(hs[1]))
    elif hs[0] == "trig":
        height = abs(tb_ - val(hs[1]))
    else:
        height = abs(val(hs[0]) - val(hs[1]))
    base_lvl = val(sp["target_base"]) if sp.get("target_base") else tb_
    target = base_lvl + height
    if target < entry + 0.25 * s:
        raise ValueError(sp["names"][0] + ": the measured move is too small for this chart")

    # ---- step 2: the pattern's lines, labels, curve, box
    lab = sp.get("labels") or []
    for L in lines:
        ln = L["spec"]
        col = ACCENT if ln.get("color") == "accent" else LEVEL
        if "h" in ln:
            ch.op("hline", 2, y=Y(L["f"](0)), x0=L["x0"] - 0.5, color=col, label=ln.get("label"),
                  dashed=True, until=5)
        else:
            xs = L["x0"] - 0.3
            xe = (i_bo + 1.5) if L["end"] == "bo" else xof(L["end"]) + (0.5 if ln["seg"][0] == ln["seg"][1] else 0.3)
            ch.op("seg", 2, x0=xs, y0=Y(L["f"](xs)), x1=xe, y1=Y(L["f"](xe)), color=col)
    if trig is None:
        tsp = sp["trigger"]
        nm = tsp.get("candle_high") or tsp.get("candle_low")
        ch.op("hline", 2, y=tf(0), x0=xof(nm) - 0.5, color=LEVEL, label=tsp.get("label"), dashed=True, until=5)
    for a, b in zip(sp.get("arc") or [], (sp.get("arc") or [])[1:]):
        ch.op("seg", 2, x0=xof(a), y0=val(a) - 0.3 * s, x1=xof(b), y1=val(b) - 0.3 * s, color=ACCENT)
    if sp.get("box"):
        a, b = sp["box"]
        js = range(xof(a), xof(b) + 1)
        ch.op("box", 2, x0=xof(a) - 0.45, x1=xof(b) + 0.45, y0=min(ch.C[j][2] for j in js) - 0.04 * s,
              y1=max(ch.C[j][1] for j in js) + 0.04 * s, color=ACCENT, label="", lx=xof(a), ly=val(a))
    if island:
        js = range(xof(island[0]), xof(island[1]) + 1)
        ylo = min(ch.C[j][2] for j in js) - 0.04 * s
        ch.op("box", 2, x0=xof(island[0]) - 0.45, x1=xof(island[1]) + 0.45, y0=ylo,
              y1=max(ch.C[j][1] for j in js) + 0.04 * s, color=ACCENT, label=("ISLAND", "ISLAND"),
              lx=xof(island[0]) - 0.45, ly=ylo - 0.38 * s)
    for nm, txt in lab:
        tag = P[nm][2]
        ty = val(nm) + (-0.42 if tag == "tr" else 0.42) * s
        ch.op("text", 2, x=xof(nm), ty=ty, text=txt, color=TEXT, size=22)

    # ---- steps 4 + 5: entry, stop, measured-move target, the run
    first = len(ch.ops)
    if retest:
        ch.op("circle", 4, x=i_en, y=ch.C[i_en][2], size=1500)
    ch.trade(entry, stop, i_en, target=target, target_label="TARGET", x0=i_en - 0.4,
             entry_label=("BUY ENTRY", "SELL ENTRY"))
    for o_ in ch.ops[first:]:
        if o_.get("label") == "STOP":
            o_["label"] = "STOP LOSS"
    ch.op("measure", 5, x=ch.i + 0.5, y0=base_lvl, y1=target, text="MEASURED MOVE", color=TARGET_C)
    for o_ in ch.ops:                            # swing labels near "TARGET HIT" step aside in the recap
        if o_["kind"] == "text" and o_["phase"] == 2 and o_["ty"] > target - 0.6 * s and o_["x"] > ch.i - 12:
            o_["upto"] = 6
    ch.op("keep", 0, x0=-1, x1=ch.i + 1)        # chart variety never re-cuts these candles
    ch.rpad = SP_RPAD
    x_last = xof(names[-1])
    ch.sp = dict(i_bo=i_bo, i_en=i_en, retest=retest, trigger=tb_, entry=entry, stop=stop, target=target,
                 base=base_lvl, height=height,
                 swing=sw_val, x_swing=xof(sw), x_last=x_last, P=P, names=names, k=k, base0=base,
                 tf=[tf(j) for j in range(i_bo + 2)])
    reveal = [max(2, int(round(0.4 * (x_last + 1)))), x_last + 1, x_last + 1, i_bo + 1, i_en + 1, ch.i, ch.i]
    return ch, reveal


def _sp_titles(name):
    out = ["How to Trade the " + name + " (Step by Step)", name + ": Entry, Stop Loss and Target",
           name + " Strategy for Beginners", "Stop Guessing Targets \u2014 Measure the " + name]
    return [x for x in out if len(x) <= 70]


def _sp_setup(sid):
    key, d = strategy_patterns.SHORTS[sid]
    sp = strategy_patterns.PATTERNS[key]
    j = 0 if d == "bull" else 1
    name = sp["names"][j]
    say = (sp.get("say") or sp["names"])[j]
    a_say = ("an " if say[:1].lower() in "aeiou" else "a ") + say

    def T(v):
        v = v[j] if isinstance(v, (tuple, list)) else v
        return v.replace("{name}", name).replace("{a_say}", a_say).replace("{say}", say)
    p5 = "The stop goes " + T(sp["stop_say"]) + ". The target is the measured move: " + T(sp["height_say"])
    p5 += "." if sp.get("target_base") else ", added from the breakout."
    titles = _sp_titles(name)
    hook_lines = [T(sp["hook"]), T("Here's the {say} with a clear entry, stop loss and target."),
                  T("Most traders spot the {say} but have no plan for the target. Here's the measured move.")]
    hooks = [(titles[i % len(titles)], hook_lines[i]) for i in range(3)]
    base = name.lower().split(" (")[0]
    t1 = base if "pattern" in base else base + " pattern"
    tags = [t1, "how to trade " + base, base + " strategy", "chart patterns", "chart pattern strategy",
            "measured move", "breakout trading", "price action trading"] + list(sp.get("tags") or [])
    word = re.sub(r"[^a-z0-9]", "", base)
    return dict(
        name=name + " (chart pattern strategy)", short=name, strategy=key, order=sp["order"],
        build=(lambda r, base, fail=False, _sp=sp: build_strategy(r, base, fail, _sp)),
        quiz=False, ai=False, fixed_dir=d, playlist=SP_PLAYLIST, subtitle=SP_ROLE[sp["role"]],
        hooks=hooks, outros=SP_OUTROS, titles=titles,
        lines={"p1": [T(sp["p1"])], "p2": [T(sp["p2"])], "p3": [T(sp["p3"])],
               "p4": [T(SP_P4_RETEST if key not in SP_NO_RETEST else (sp.get("p4") or SP_P4))], "p5": [p5]},
        labels={1: "1  THE PATTERN", 2: sp.get("step2") or "2  THE LINES", 3: sp.get("step3") or "3  THE BREAKOUT",
                4: "4  RETEST + ENTRY" if key not in SP_NO_RETEST else "4  THE ENTRY", 5: "5  STOP + MEASURED MOVE",
                6: "RECAP"},
        tags=tags[:1], hashtags=["#chartpatterns"],
        seo=dict(tags=tags, hashtags=["#chartpatterns", "#" + word, "#priceaction", "#tradingstrategy"]))


STRATEGY_ORDER = list(strategy_patterns.ORDER)       # series order used by the button's "auto"
SETUPS.update({_sid: _sp_setup(_sid) for _sid in STRATEGY_ORDER})



# The 3rd daily Short (9 AM Indianapolis) is the candlestick series: one pattern a day, in topic order.
# The 12 PM and 6 PM Shorts keep the 16-setup rotation exactly as before.
CANDLE_SLOT = "3"


def next_candle(entries):
    """Next pattern of the candlestick series, strictly in topic order -> (id, None) or (None, reason).
    A pattern only posts when every earlier topic exists, so the series never skips ahead."""
    posted = {e.get("setup") for e in entries if e.get("kind", "short") == "short" and e.get("youtube_id")}
    expected = None
    for pid in CANDLE_ORDER:
        t = SETUPS[pid]["topic"]
        if expected is not None and t != expected and not SETUPS[pid]["candle"].get("extra"):
            return None, ("The next candlestick pattern (topic " + str(expected) + ") isn't written yet - "
                          "skipped, nothing was posted.")
        expected = t + 1
        if pid not in posted:
            return pid, None
    return None, "The candlestick series is finished - every pattern has been posted."


# Every scheduled slot takes the NEXT setup in this list, so no setup repeats within a day.
# With 2 slots a day the 14 setups cycle once a week; each time a setup comes back it
# is shown in the other direction (bullish <-> bearish), and each day mixes both.
ROTATION_V1 = ["breakout_retest", "fakeout", "structure", "sr_flip", "sr_bounce", "trendline",
               "trendline_bounce", "flag", "body_close", "orb", "impulse", "sweep", "chop_filter", "scaling_8080"]
# From Sat Dec 5, 2026 (12 PM) the rotation has 16 setups: the two ShinobiMaster Two-Candle versions are
# added. The switch keeps every Short already planned for Dec 5-7 exactly the same; the first Two-Candle
# Short (Stop B, BUY) is Tue Dec 8 at 12 PM, the Stop A one (SELL) Thu Dec 10 at 6 PM.
ROTATION = ["breakout_retest", "fakeout", "structure", "sr_flip", "sr_bounce", "trendline", "trendline_bounce",
            "flag", "body_close", "orb", "two_candle_b", "impulse", "sweep", "chop_filter", "scaling_8080",
            "two_candle_a"]
ROTATION_SWITCH = 676          # slot number of Sat Dec 5, 2026, 12 PM (sr_bounce in both lists)
ROTATION_OFFSET = 4            # sr_bounce's place in the new list (even, so every cycle starts at 12 PM)


def slot_number():
    """Position of this run in the rotation: slots-per-day x day + slot (0-based)."""
    day = (registry.service_day() - datetime.date(2026, 1, 1)).days
    per_day = max(1, int(os.environ.get("SLOTS_PER_DAY") or 2))
    slot = max(1, min(per_day, int(os.environ.get("SLOT") or 1)))
    return day * per_day + (slot - 1)


def pick_setup(rng):
    want = (os.environ.get("SETUP") or "").strip().lower()
    rotated = want == "rotate"
    n = slot_number() - PSYCH_SHIFT[0]      # owner Dec 9: psychology Shorts pause the rotation, no setup loses its turn
    if rotated:
        want, rot_dir = combo_for(n)
    elif want not in SETUPS:
        want = rng.choice(list(SETUPS))
    direction = (os.environ.get("DIRECTION") or "").strip().lower()
    if direction not in DIRS:
        if rotated:   # each setup comes back in the other direction next cycle (see combo_for)
            direction = rot_dir
        else:
            direction = rng.choice(["bull", "bear"])
    return want, direction


# ---------------------------------------------- manual runs: no repeats
REPEAT_DAYS = 7


def combo_for(n):
    """Setup + direction for rotation slot n (mixes directions within a day, flips them per cycle)."""
    if n < ROTATION_SWITCH:
        m = len(ROTATION_V1)
        return ROTATION_V1[n % m], ["bull", "bear"][(n // m + n) % 2]
    k, m = n - ROTATION_SWITCH + ROTATION_OFFSET, len(ROTATION)
    return ROTATION[k % m], ["bull", "bear"][(k // m + k) % 2]


def upcoming_combos(count=4):
    """Setup + direction of the next scheduled Shorts (12 PM and 6 PM Indianapolis = 17:00, 23:00 UTC)."""
    now = datetime.datetime.now(datetime.timezone.utc)
    per_day = max(1, int(os.environ.get("SLOTS_PER_DAY") or 2))
    hours = [17, 23][:per_day]
    out, day, shift = [], now.date(), PSYCH_SHIFT[0]
    while len(out) < count:
        for slot, hr in enumerate(hours):
            t = datetime.datetime(day.year, day.month, day.day, hr, tzinfo=datetime.timezone.utc)
            if t > now and len(out) < count:
                if slot == 1 and psych_today(day) and PSYCH_ORDER:     # 6 PM psychology Short, not a setup
                    shift += 1
                    continue
                out.append(combo_for((day - datetime.date(2026, 1, 1)).days * per_day + slot - shift))
        day += datetime.timedelta(days=1)
    return out


def _last_posted(entries):
    """{(setup, direction): newest post time} for Shorts that reached YouTube."""
    last = {}
    for e in entries:
        if e.get("kind", "short") != "short" or not e.get("youtube_id"):
            continue
        try:
            t = datetime.datetime.fromisoformat(str(e.get("date")).replace("Z", "+00:00"))
            if t.tzinfo is None:
                t = t.replace(tzinfo=datetime.timezone.utc)
        except Exception:
            continue
        k = (e.get("setup"), e.get("direction"))
        last[k] = max(last.get(k, t), t)
    return last


def _sp_find(want):
    """Pattern key for a button choice like "Double Bottom / Double Top", a pattern key or a Short id."""
    w = re.sub(r"[^a-z0-9]", "", (want or "").lower())
    for key, sp in strategy_patterns.PATTERNS.items():
        labels = [key, sp["names"][0] + " / " + sp["names"][1]] + list(sp["names"]) + list(sp["ids"])
        if any(re.sub(r"[^a-z0-9]", "", x.lower()) == w for x in labels):
            return key
    return None


def strategy_pick(entries, want="auto", want_dir="auto"):
    """The "Post Chart Strategy Now" button. Never refuses -> (Short id, direction).
    auto = the next strategy Short not posted yet, in series order; once all are posted, the one posted
    longest ago. A pattern choice picks that pattern (its bullish or bearish Short); buy / sell picks the side."""
    key = None if (want or "auto").strip().lower() in ("", "auto", "strategy_auto") else _sp_find(want)
    wid = re.sub(r"[^a-z0-9_]", "", (want or "").strip().lower())
    if wid in strategy_patterns.SHORTS and want_dir not in DIRS:   # a Short id already names its side
        want_dir = strategy_patterns.SHORTS[wid][1]
    if key is None and (want or "auto").strip().lower() not in ("", "auto", "strategy_auto"):
        print("Unknown pattern '" + str(want) + "' - picking the next one in the series instead.")
    cands = [sid for sid in STRATEGY_ORDER
             if (key is None or strategy_patterns.SHORTS[sid][0] == key)
             and (want_dir not in DIRS or SETUPS[sid]["fixed_dir"] == want_dir)]
    if not cands:                                  # e.g. a side that pattern doesn't have: ignore the side
        cands = [sid for sid in STRATEGY_ORDER if key is None or strategy_patterns.SHORTS[sid][0] == key]
    last = _last_posted(entries)
    fresh = [sid for sid in cands if (sid, SETUPS[sid]["fixed_dir"]) not in last]
    if fresh:
        sid = fresh[0]
    else:
        sid = min(cands, key=lambda c: (last[(c, SETUPS[c]["fixed_dir"])], STRATEGY_ORDER.index(c)))
        print("Every matching strategy Short was posted before - posting the one posted longest ago "
              "(new chart, new title).")
    return sid, SETUPS[sid]["fixed_dir"]


def manual_pick(entries, rng):
    """Manual 'Run workflow' tests: never repeat a setup+direction posted in the last 7 days or
    coming up in the next 2 days. Returns (setup, direction, None) or (None, None, reason)."""
    want = (os.environ.get("SETUP") or "").strip().lower()
    want_dir = (os.environ.get("DIRECTION") or "").strip().lower()
    if want == "strategy_auto" or want.startswith("strategy:"):     # the "Post Chart Strategy Now" button
        sid, d = strategy_pick(entries, want.split(":", 1)[1] if ":" in want else "auto", want_dir)
        print("Chart strategy button:", sid, d)
        return sid, d, None
    now = datetime.datetime.now(datetime.timezone.utc)
    last = _last_posted(entries)
    soon = set(upcoming_combos())
    old = datetime.datetime(2000, 1, 1, tzinfo=datetime.timezone.utc)

    def blocked(s, d):
        t = last.get((s, d))
        if t and (now - t).days < REPEAT_DAYS:
            return "was posted on " + t.strftime("%b %d").replace(" 0", " ")
        if (s, d) in soon:
            return "is already scheduled in the next 2 days"
        return None

    if want == "my_method":                      # "Post My Method Now" button: either Two-Candle trade
        setups = ["two_candle_a", "two_candle_b"]
    else:
        setups = [want] if want in SETUPS else list(ROTATION)
    dirs = [want_dir] if want_dir in DIRS else ["bull", "bear"]
    options = [(s, d) for s in setups for d in dirs if not blocked(s, d)]
    if not options and (os.environ.get("ALLOW_REPEAT") or "").strip() == "1":
        # the owner asked for this video on purpose: post anyway (new random chart + a title not used lately),
        # preferring a version that is NOT coming up on the schedule in the next 2 days
        options = [(s, d) for s in setups for d in dirs]
        options.sort(key=lambda sd: ((sd in soon), last.get(sd, old), rng.random()))
        print("Every choice was posted lately - posting the least recent one anyway (new chart, new title).")
        return options[0][0], options[0][1], None
    if options:
        options.sort(key=lambda sd: (last.get(sd, old), rng.random()))   # least recently posted first
        return options[0][0], options[0][1], None
    names = {"bull": "bullish", "bear": "bearish"}
    why = "; ".join(s + " " + names[d] + " " + blocked(s, d) for s in setups for d in dirs)
    return None, None, ("Not posted, to avoid a repeat: " + why + ". Pick another setup, the other "
                        "direction, or choose 'rotate' to let it pick one that hasn't been posted lately.")


# ------------------------------------------------------------- scripts
def template_script(rng, setup, d, avoid=()):
    avoid = {a.lower().replace(" #shorts", "").strip() for a in avoid}
    hooks = [h for h in setup["hooks"] if fill(h[0], d).lower() not in avoid] or setup["hooks"]
    title, hook = rng.choice(hooks)
    seg = {"hook": hook, "outro": rng.choice(setup.get("outros") or OUTROS)}
    for p in STEPS:
        seg[p] = rng.choice(setup["lines"][p])
    return fill(title, d), {k: fill(v, d) for k, v in seg.items()}


AI_DEFAULT_BASE = "https://api.groq.com/openai/v1"   # free tier, no card needed
AI_DEFAULT_MODEL = "openai/gpt-oss-120b"
SCRIPT_SOURCE = ["built-in lines"]
BANNED = re.compile(r"guarantee|risk[- ]?free|get rich|easy money|never lose|can'?t lose|100 ?%|"
                    r"always wins?|sure thing|financial freedom|quit your job|passive income", re.I)


def _chat(base, key, model, prompt):
    payload = {
        "model": model, "temperature": 0.9, "max_completion_tokens": 2000,
        "messages": [
            {"role": "system", "content": "You write accurate, beginner-friendly trading education scripts "
                                          "for short vertical videos. You never promise profits, never give "
                                          "personal financial advice, and reply with JSON only."},
            {"role": "user", "content": prompt},
        ],
    }
    if model.startswith("openai/gpt-oss"):
        payload["reasoning_effort"] = "low"
    req = urllib.request.Request(base + "/chat/completions", data=json.dumps(payload).encode(), headers={
        "Authorization": "Bearer " + key, "Content-Type": "application/json", "User-Agent": "ai-shorts"})
    with urllib.request.urlopen(req, timeout=90) as r:
        msg = json.load(r)["choices"][0]["message"]
    txt = msg.get("content") or ""
    return re.sub(r"<think>.*?</think>", "", txt, flags=re.S)


def ai_script(setup, d, avoid=()):
    """Fresh title + script from a free OpenAI-compatible API (Groq by default).
    Any problem -> returns None and the built-in lines are used, so a run never breaks."""
    key = (os.environ.get("AI_API_KEY") or "").strip()
    if not key:
        return None
    base = ((os.environ.get("AI_BASE_URL") or "").strip() or AI_DEFAULT_BASE).rstrip("/")
    model = (os.environ.get("AI_MODEL") or "").strip() or AI_DEFAULT_MODEL
    steps = "\n".join("- " + p + ": " + fill(setup["lines"][p][0], d) for p in STEPS)
    avoid_l = {a.lower().replace(" #shorts", "").strip() for a in avoid}
    example_titles = "; ".join([fill(t, d) for t, _ in setup["hooks"]] +
                               [a.replace(" #shorts", "") for a in list(avoid)[-20:]])
    prompt = (
        "Write a script for a ~40 second vertical YouTube Short that teaches the " + setup["name"] +
        " trading setup. The video shows a " + d["label"] + " example. The chart animates these steps in "
        "this exact order, so each key must explain only its own step, with the same facts:\n" + steps + "\n\n"
        "Return ONLY a JSON object with these keys: title, hook, p1, p2, p3, p4, p5, outro.\n"
        "- title: 25-60 characters, no hashtags, no emojis, no quotes. Must be different from these: "
        + example_titles + "\n"
        "- every other value: 1-2 short spoken sentences, 8-24 words\n"
        "- hook: a scroll-stopping first line, a question or a surprising fact about this setup\n"
        "- outro: practice on a demo or backtest first, this is not financial advice, follow for more\n"
        "Keep the same direction, entry, stop and target rules as the steps. Use a fresh angle and fresh "
        "wording. No hype, no profit promises, no win rates, plain spoken English a beginner understands. "
        "Write numbers as words when spoken (two R, one to one)."
    )
    for attempt in range(2):
        try:
            txt = _chat(base, key, model, prompt)
            data = json.loads(re.search(r"\{.*\}", txt, re.S).group(0))
            seg = {p: re.sub(r"\s+", " ", str(data[p])).strip() for p in PHASES}
            title = re.sub(r"[#\"*]|[^\x00-\x7F]", "", str(data.get("title", ""))).strip()[:70]
            words = sum(len(x.split()) for x in seg.values())
            longest = max(len(x.split()) for x in seg.values())
            allt = title + " " + " ".join(seg.values())
            if len(title) < 10 or not 45 <= words <= 170 or longest > 40:
                raise ValueError("unusable length (" + str(words) + " words)")
            if title.lower() in avoid_l:
                raise ValueError("title was already used")
            if BANNED.search(allt) or "{" in allt:
                raise ValueError("script broke the content rules")
            # the chart shows ONE direction - a script that talks about the other one would teach it wrong
            wrong = r"\b(bullish|go long|long entry|buy entry)\b" if d["label"] == "BEARISH" else \
                r"\b(bearish|go short|short entry|sell entry)\b"
            if re.search(wrong, " ".join(seg[p] for p in PHASES if p != "hook"), re.I):
                raise ValueError("script described the wrong direction")
            print("Script written by AI (" + model + ").")
            SCRIPT_SOURCE[0] = "AI (" + model + ")"
            return title, seg
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:200]
            print("AI script attempt", attempt + 1, "failed: HTTP", e.code, detail)
            if e.code in (400, 401, 403, 404):
                break   # wrong key / model - retrying won't help
            time.sleep(8)
        except Exception as e:
            print("AI script attempt", attempt + 1, "failed:", e)
            time.sleep(3)
    print("Using built-in lines instead.")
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


# ---- owner (Dec 7, 2026): his own CLONED voice reads the whole Short (Chatterbox, MIT licence, free).
# On only when the repo Variable CLONE_VOICE = 1 (the private test button sets it itself). Needs
# my_voice/sample.* (about 1 minute of the owner reading). Lessons never use it (too slow on GitHub's free
# servers: ~9 s of work per 1 s of speech). Any failure -> the normal AI voice, so a Short is never missed.
# CLONE_SPEED slows it down (owner: "a little too fast") - default 0.92 = 8% slower, pitch unchanged.
CLONE_ON = (os.environ.get("CLONE_VOICE") or "").strip().lower() in ("1", "true", "yes", "on")
CLONE_SPEED = float((os.environ.get("CLONE_SPEED") or "0.92").strip() or 0.92)
_CLONE = {"model": None, "ref": None, "failed": False}


def _clone(text, out_wav):
    if not CLONE_ON or _CLONE["failed"]:
        return False
    try:
        if _CLONE["model"] is None:
            sample = own_file("sample")
            if not sample:
                print("Cloned voice: no my_voice/sample file - using the AI voice.")
                _CLONE["failed"] = True
                return False
            ref = os.path.join(os.path.dirname(os.path.abspath(out_wav)), "clone_ref.wav")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", sample, "-t", "30", "-ac", "1",
                            "-ar", "24000", "-af", "highpass=f=80,loudnorm", ref], check=True)
            from chatterbox.tts import ChatterboxTTS
            _CLONE["model"] = ChatterboxTTS.from_pretrained(device="cpu")
            _CLONE["ref"] = ref
        import torch, torchaudio
        m = _CLONE["model"]
        pieces, pause = [], torch.zeros(1, int(m.sr * 0.2))
        for s in [x for x in re.split(r"(?<=[.!?])\s+", text.strip()) if x]:
            pieces += [m.generate(s, audio_prompt_path=_CLONE["ref"]).cpu(), pause]
        raw = out_wav + ".raw.wav"
        torchaudio.save(raw, torch.cat(pieces, dim=1), m.sr)
        sp = min(max(CLONE_SPEED, 0.5), 2.0)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", "atempo=" + str(sp),
                        "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", out_wav], check=True)
        return _ok(out_wav)
    except Exception as e:
        print("Cloned voice failed - using the AI voice instead:", e)
        _CLONE["failed"] = True
        return False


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
    if _clone(text, out_wav + ".clone.wav"):                # 0) owner's cloned voice (CLONE_VOICE=1, Shorts only)
        src = out_wav + ".clone.wav"; VOICE_USED.add("ShinobiMaster cloned voice (Chatterbox)")
    elif _edge(text, out_wav + ".mp3"):                     # 1) natural Microsoft voice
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


def make_voice(seg, work, phases=None, prefix="", min_total=0.0):
    phases = phases or PHASES
    durs, parts = [], []
    sign = own_clip("signoff", work) if OWN_USED["signoff"] else None      # the owner's own recorded sign-off
    intro = own_clip("intro", work) if (os.environ.get("SHORT_INTRO") or "").strip() == "1" else None
    for i, p in enumerate(phases):
        path = os.path.join(work, prefix + str(i) + "_" + p + ".wav")
        text = seg[p]
        if sign and p == "outro" and text.endswith(OWN_USED["signoff"]):
            # the AI reads the outro up to the sign-off; then the owner's own recording plays
            head = text[:len(text) - len(OWN_USED["signoff"])].strip()
            d = 0.0
            if head:
                d = tts_segment(head, path)
                parts.append(path)
            parts.append(sign[0])
            durs.append(d + sign[1])
        else:
            durs.append(tts_segment(text, path))
            parts.append(path)
        if intro and p == "hook":                                           # optional: owner's intro on Shorts
            parts.append(intro[0])
            durs[-1] += intro[1]
    if min_total and sum(durs) < min_total:      # short end hold so the video passes the length needed
        extra = round(min_total - sum(durs) + 0.5, 2)
        pad = os.path.join(work, prefix + "end.wav")
        _silence(pad, extra)
        durs.append(extra)
        parts.append(pad)
    full = os.path.join(work, prefix + "voice.wav")
    _join_wavs(parts, full)
    return durs, full


# ----------------------------------------------------------- chart data
YKEYS = ("y", "y0", "y1", "ty", "ly")

# ------------------------------------------------------- chart variety
# Every setup is drawn from a fixed recipe, so without this the same setup looked almost the
# same each week. vary_candles() re-cuts the "filler" candles (range, chop, trend, follow-through):
# some are split in two, some neighbours are merged into one. Highs, lows and every level stay
# exactly where they were, so the lesson is unchanged - only the picture differs.
# Candles that a label, arrow, circle or trendline points at are never touched.
# Turn off with the variable CHART_VARIETY = 0.
XKEYS = ("x", "x0", "x1", "tx", "lx")


def _split_candle(o, h, l, c, r):
    lo_b, hi_b = min(o, c), max(o, c)
    m = o + (c - o) * r.uniform(0.3, 0.7) + (h - l) * r.uniform(-0.08, 0.08)
    m = min(max(m, l), h)
    hi_first = r.random() < (0.35 if c >= o else 0.65)
    lo_first = r.random() < (0.65 if c >= o else 0.35)
    rng_ = max(h - l, 1e-9)

    def wick_hi(a, b):
        return min(h, max(a, b) + rng_ * r.uniform(0.0, 0.12))

    def wick_lo(a, b):
        return max(l, min(a, b) - rng_ * r.uniform(0.0, 0.12))

    h1 = h if hi_first else wick_hi(o, m)
    h2 = wick_hi(m, c) if hi_first else h
    l1 = l if lo_first else wick_lo(o, m)
    l2 = wick_lo(m, c) if lo_first else l
    a = [o, max(h1, o, m), min(l1, o, m), m]
    b = [m, max(h2, m, c), min(l2, m, c), c]
    return a, b


def vary_candles(ch, reveal, r):
    if (os.environ.get("CHART_VARIETY") or "1").strip().lower() in ("0", "off", "no", "false"):
        return reveal
    C, n = ch.C, len(ch.C)
    if n < 6:
        return reveal
    keep = {0, n - 1}
    for o in ch.ops:
        if o["kind"] in ("seg", "keep"):   # trendlines / candle patterns: those candles stay as they are
            a, b = sorted((float(o["x0"]), float(o["x1"])))
            keep.update(range(int(np.floor(a)) - 1, int(np.ceil(b)) + 2))
        for k in XKEYS:
            v = o.get(k)
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                v = float(v)
                if k == "x":
                    keep.update({int(round(v)) - 1, int(round(v)), int(round(v)) + 1})
                elif k in ("x0", "x1"):
                    keep.update({int(np.floor(v)), int(np.ceil(v))})
    edges = {int(x) for x in reveal}
    for k in edges:                      # the candle each step stops on stays exactly as built
        keep.update({k - 1, k})
    p_split, p_merge = r.uniform(0.12, 0.32), r.uniform(0.06, 0.18)
    new, centre, made_by = [], [], []      # centre[i] = new x of old candle i
    i = 0
    while i < n:
        free = i not in keep
        if (free and i + 1 < n and (i + 1) not in keep and (i + 1) not in edges
                and r.random() < p_merge):
            a, b = C[i], C[i + 1]
            new.append([a[0], max(a[1], b[1]), min(a[2], b[2]), b[3]])
            centre += [len(new) - 1] * 2
            made_by.append(i + 1)
            i += 2
            continue
        if free and r.random() < p_split:
            a, b = _split_candle(*C[i], r)
            new += [a, b]
            centre.append(len(new) - 1.5)
            made_by += [i, i]
        else:
            new.append(list(C[i]))
            centre.append(len(new) - 1)
            made_by.append(i)
        i += 1
    old_x = np.arange(n, dtype=float)
    new_x = np.array(centre, dtype=float)

    def fx(v):
        v = float(v)
        if v <= 0:
            return new_x[0] + v
        if v >= n - 1:
            return new_x[-1] + (v - (n - 1))
        return float(np.interp(v, old_x, new_x))

    for o in ch.ops:
        for k in XKEYS:
            v = o.get(k)
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                o[k] = fx(v)
    ch.C = new
    made_by = np.array(made_by)
    return [int(np.sum(made_by < int(k))) if int(k) < n else len(new) for k in reveal]



def make_chart_data(setup, nrng, direction, fail=False):
    base = 100.0
    ch, reveal = setup["build"](nrng, base, fail)
    reveal = vary_candles(ch, reveal, nrng)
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
                style=getattr(ch, "style", None), rpad=getattr(ch, "rpad", 8),
                ylo=min(ys) - nrng.uniform(0.2, 0.45) * s - (0.16 * (max(ys) - min(ys)) if any(o["kind"] == "tfbox" for o in ops) else 0),
                yhi=max(ys) + nrng.uniform(0.55, 0.8) * s + (0.08 * (max(ys) - min(ys)) if any(o["kind"] == "tfbox" for o in ops) else 0),
                cw=float(nrng.uniform(0.56, 0.72)), lpad=float(nrng.uniform(1.0, 2.5)))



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
    "structure": dict(
        tags=["market structure", "break of structure", "BOS trading", "higher highs higher lows",
              "lower highs lower lows", "trend reversal", "how to read market structure", "smart money concepts"],
        hashtags=["#marketstructure", "#breakofstructure", "#bos", "#trendreversal"]),
    "sr_bounce": dict(
        tags=["support bounce", "resistance rejection", "support and resistance", "rejection candle",
              "two candle strategy", "bounce trading", "price rejection", "support and resistance strategy"],
        hashtags=["#supportandresistance", "#rejection", "#bouncetrade", "#keylevels"]),
    "trendline_bounce": dict(
        tags=["trendline bounce", "trendline trading", "trendline strategy", "trend continuation",
              "how to draw trendlines", "rejection candle", "trend trading", "two candle strategy"],
        hashtags=["#trendline", "#trendlinebounce", "#trendtrading", "#pullback"]),
    "impulse": dict(
        tags=["impulse breakout", "momentum trading", "momentum candle", "live break", "breakout trading",
              "momentum breakout strategy", "scalping", "day trading strategy"],
        hashtags=["#momentum", "#impulse", "#breakout", "#scalping"]),
    "body_close": dict(
        tags=["fake breakout", "false breakout", "body close", "candle close confirmation", "wick vs body",
              "breakout confirmation", "15 minute chart", "breakout trading"],
        hashtags=["#fakeout", "#breakout", "#candleclose", "#confirmation"]),
    "chop_filter": dict(
        tags=["choppy market", "consolidation", "trend trading", "when not to trade", "clean price action",
              "trading filter", "sideways market", "trading discipline"],
        hashtags=["#choppymarket", "#tradingdiscipline", "#trendtrading", "#consolidation"]),
    "two_candle_a": dict(
        tags=["shinobimaster breakout method", "range breakout strategy", "breakout trading", "breakout candle rules",
              "breakout entry", "15 minute chart", "NQ futures", "gold futures"],
        hashtags=["#breakoutmethod", "#rangebreakout", "#breakout", "#nqfutures"]),
    "two_candle_b": dict(
        tags=["shinobimaster breakout method", "breakout and retest", "retest entry", "range breakout strategy",
              "breakout candle rules", "15 minute chart", "NQ futures", "gold futures"],
        hashtags=["#breakoutmethod", "#breakoutretest", "#rangebreakout", "#nqfutures"]),
    "scaling_8080": dict(
        tags=["take profit strategy", "scaling out", "partial profits", "move stop to breakeven",
              "trade management", "risk management", "risk reward", "exit strategy"],
        hashtags=["#riskmanagement", "#trademanagement", "#takeprofit", "#breakeven"]),
}
SEO.update({_k: _v["seo"] for _k, _v in SETUPS.items() if "seo" in _v})      # candlestick pattern Shorts
COMMON_HASHTAGS = ["#priceaction", "#daytrading", "#tradingstrategy", "#technicalanalysis",
                   "#tradingforbeginners", "#chartpatterns", "#forex", "#stocks", "#crypto", "#trendingshorts"]

# ---- owner (Dec 6, 2026): "a lot of tags on every Short and video".
# YouTube's Tags box holds 500 characters in total (more are cut off), so every video is now filled right up
# to TAG_BUDGET with RELEVANT tags, most relevant first: its own title, the setup's tags, its series, then the
# channel's general tags. Hashtags stay at 15: YouTube ignores ALL hashtags past 60 and warns that
# over-tagging can remove a video from search, so 15 is the safe ceiling.
TAG_BUDGET = 490
SERIES_TAGS = {
    "setup": ["price action strategy", "support and resistance", "breakout trading", "trend trading",
              "trading setups", "entry and exit", "stop loss", "take profit", "risk reward", "how to trade",
              "trading tips", "scalping strategy", "intraday trading", "15 minute chart", "futures trading",
              "nasdaq futures", "gold trading", "risk management", "trading rules"],
    "candle": ["candlestick patterns for beginners", "how to read candlestick charts", "candlestick chart",
               "candle patterns", "candlestick trading", "japanese candlestick patterns",
               "reversal candlestick patterns", "bullish candlestick patterns", "bearish candlestick patterns",
               "candlestick analysis", "price action candles", "candlestick cheat sheet"],
    "strategy": ["chart pattern trading", "chart patterns for beginners", "chart pattern strategy",
                 "breakout and retest", "wait for the retest", "measured move target", "entry stop loss target",
                 "reversal patterns", "continuation patterns", "pattern trading", "how to trade chart patterns",
                 "technical analysis for beginners"],
    "two_candle": ["breakout method", "range breakout", "nq futures", "mnq futures", "gold futures",
                   "mgc futures", "15 minute strategy", "futures day trading", "breakout strategy",
                   "one to one risk reward", "shinobimaster method"],
    "quiz": ["trading quiz", "chart quiz", "trading practice", "would you take this trade", "trading challenge"],
}
MORE_TAGS = ["shinobimaster", "trading academy", "learn trading", "trading course", "free trading course",
             "trading tutorial", "how to trade", "trading tips", "stock market for beginners", "day trading strategy",
             "trading shorts", "futures trading for beginners", "trading explained", "risk management"]


TRENDING_DEFAULT = ["day trading for beginners", "trading for beginners", "gold trading", "nasdaq futures",
                    "price action trading", "prop firm trading", "trading strategy {year}", "how to trade"]


def trending_tags():
    """Trending, on-topic tags put right after the title tag on every Short and lesson.
    Edit trending_tags.txt in the repo (one tag per line, {year} = this year, from Dec 15 next year) to change them."""
    lines = None
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "trending_tags.txt"), encoding="utf-8") as fh:
            lines = [x.strip() for x in fh if x.strip() and not x.strip().startswith("#")]
    except Exception:                                  # noqa: BLE001  (no file -> built-in list)
        lines = None
    try:
        now = registry.local_now()
    except Exception:                                  # noqa: BLE001
        import datetime as _dt
        now = _dt.datetime.utcnow()
    year = now.year + (1 if (now.month == 12 and now.day >= 15) else 0)
    return [t.replace("{year}", str(year)) for t in (lines or TRENDING_DEFAULT)][:12]


# ---- search-first YouTube titles (owner, Dec 14 2026): a searched phrase goes FIRST in the YouTube title.
# Only the YouTube title changes - the hook card on the video, the description and the tags keep the plain title.
SEARCH_FIRST = {
    "setup": ["Day Trading Strategy", "Price Action Trading", "Day Trading for Beginners"],
    "two_candle": ["Breakout Trading Strategy", "Futures Day Trading", "Nasdaq Futures Strategy"],
    "candle": ["Candlestick Patterns", "Candlestick Trading"],
    "strategy": ["Chart Patterns", "Chart Pattern Trading"],
    "quiz": ["Day Trading Quiz", "Price Action Quiz"],
    "psych": ["Trading Psychology"],
    "risk": ["Risk Management", "Position Sizing"],
    "gold": ["Gold Trading", "Gold Futures"],
    "nasdaq": ["Nasdaq Futures", "NQ Futures"],
    "futures": ["Futures Trading"],
    "Start Here: Trading From Zero": ["Trading for Beginners", "Stock Market Basics", "How to Trade"],
    "Price Action Masterclass": ["Price Action Trading", "Day Trading Strategy"],
    "Risk & Trading Psychology": ["Risk Management", "Trading Psychology"],
    "Indicators & Tools": ["Trading Indicators", "Technical Analysis"],
    "ShinobiMaster Breakout Method": ["Breakout Trading Strategy", "Futures Day Trading"],
    "Smart Money & Order Flow": ["Smart Money Concepts", "Order Flow Trading"],
    "Futures Trading": ["Futures Trading"],
    "Markets Beyond the Chart": ["Market Analysis", "Trading Explained"],
    "Pro Lab: Backtesting & Algo": ["Backtesting", "Algo Trading"],
    "Advanced Methods: Harmonics, Elliott & Wyckoff": ["Technical Analysis", "Advanced Trading"],
    "Options & Pro Strategies": ["Trading Strategies", "Quant Trading"],
    "Forex Trading: Beginner to Advanced": ["Forex Trading"],
    "Commodities Trading": ["Commodities Trading"],
    "Stock Indices Trading": ["Stock Index Trading", "Index Futures"],
}
_SF_PLAIN = {"trading", "for", "the", "how", "to", "a", "and", "&"}
_SF_ALL = sorted({p for v in SEARCH_FIRST.values() for p in v}, key=len, reverse=True)


def _stems(text):
    return [w[:6] for w in re.findall(r"[a-z0-9]+", text.lower())]


def search_title(title, group, limit=100 - len(" #shorts")):
    """The title with a searched phrase first ("Gold Trading: ..."). Keeps the plain title when it already starts with
    a short topic phrase ("Double Bottom: ..."), when the phrase would repeat the title's first words, or when nothing
    fits YouTube's length limit."""
    import zlib
    if not title:
        return title
    if group == "Risk & Trading Psychology":
        psy = re.search(r"psycholog|emotion|bias|fear|greed|discipline|mindset|tilt|revenge|fomo|journal|confiden|stress|habit",
                        title.lower())
        phrases = ["Trading Psychology"] if psy else ["Risk Management", "Position Sizing"]
    else:
        phrases = SEARCH_FIRST.get(group) or []
    if not phrases:
        return title
    head = title.split(":")[0] if ":" in title else ""
    if head and len(head) <= 32 and len(head.split()) <= 4:
        return title                                    # already search-first ("Double Bottom: ...")
    first = set(_stems(" ".join(title.split()[:4])))
    allw = set(_stems(title))
    start = zlib.crc32(title.encode("utf-8")) % len(phrases)
    for k in range(len(phrases)):
        ph = phrases[(start + k) % len(phrases)]
        keys = [w for w in _stems(ph) if w not in _SF_PLAIN]
        if ph.lower() in title.lower() or any(w in first for w in keys) or ("beginn" in keys and "beginn" in allw):
            continue
        sep = " | " if ":" in title else ": "
        for t in (title, re.sub(r"\s*\([^()]*\)\s*$", "", title)):
            new = ph + sep + t
            if len(new) <= limit:
                return new
    return title


def strip_search(title):
    """The plain title again (used so the repeat-title check still works on search-first titles)."""
    for ph in _SF_ALL:
        for sep in (": ", " | "):
            if title.startswith(ph + sep):
                return title[len(ph) + len(sep):]
    return title


def title_tag(title):
    """The video's own title as a tag (an exact-match first tag), cleaned of #shorts and punctuation."""
    t = re.sub(r"#\w+", " ", str(title or ""))
    t = re.sub(r"[^A-Za-z0-9%/&' ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip().lower()
    return t if 3 <= len(t) <= 70 else ""


def fill_tags(*groups, budget=TAG_BUDGET):
    """Tags from the groups, in order, no repeats, until YouTube's 500-character box is (almost) full."""
    out, seen, total = [], set(), 0
    groups = groups[:1] + (trending_tags(),) + groups[1:]      # trending tags right after the title tag
    for g in groups:
        for t in g or []:
            t = re.sub(r"[<>,]", " ", str(t)).strip()
            if not t or t.lower() in seen:
                continue
            cost = len(t) + (2 if out else 0) + (2 if " " in t else 0)
            if total + cost > budget:
                continue                # a shorter tag further down may still fit
            out.append(t)
            seen.add(t.lower())
            total += cost
    return out


def _series(setup_id):
    if setup_id.startswith("sp_"):
        return "strategy"
    if setup_id.startswith("cp_"):
        return "candle"
    if setup_id.startswith("two_candle"):
        return "two_candle"
    return "setup"


def build_tags(setup_id, direction, quiz, title=None):
    s = SEO[setup_id]
    side = ["bullish setup"] if direction == "bull" else ["bearish setup"]
    tt = title_tag(title)
    out = fill_tags([tt] if tt else [], s["tags"][:1], (["trading quiz", "chart quiz"] if quiz else []),
                    s["tags"][1:], side, SERIES_TAGS[_series(setup_id)], (SERIES_TAGS["quiz"] if quiz else []),
                    COMMON_TAGS, MORE_TAGS)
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


def caption_timeline(seg, durs, phases=None):
    tl, t0 = [], 0.0
    for p, dur in zip(phases or PHASES, durs):
        chunks = chunk_words(seg[p])
        speech = max(dur - GAP, 0.5)
        total = sum(len(c) for c in chunks)
        t = t0
        for c in chunks:
            dt = speech * len(c) / total
            tl.append((t, t + dt, c)); t += dt
        t0 += dur
    return tl


def _spread(ys, gap):
    """Push label positions apart so no two are closer than `gap` (data units)."""
    order = sorted(range(len(ys)), key=lambda i: ys[i])
    y = [ys[i] for i in order]
    for _ in range(60):
        moved = False
        for a in range(len(y) - 1):
            d = y[a + 1] - y[a]
            if d < gap:
                push = (gap - d) / 2
                y[a] -= push
                y[a + 1] += push
                moved = True
        if not moved:
            break
    out = [0.0] * len(ys)
    for k, i in enumerate(order):
        out[i] = y[k]
    return out


def _fit_measure(ax, txt, o):
    """The bracket's text never runs past the bracket: smaller letters, or no text at all."""
    try:
        r = ax.figure.canvas.get_renderer()
        span = abs(ax.transData.transform((0, o["y1"]))[1] - ax.transData.transform((0, o["y0"]))[1])
        while txt.get_window_extent(r).height > 0.92 * span and txt.get_fontsize() > 13:
            txt.set_fontsize(txt.get_fontsize() - 1)
        if txt.get_window_extent(r).height > 0.92 * span:
            txt.set_text("")
    except Exception:
        pass


def _keep_inside_text(ax, txt):
    """Slide a text label sideways so it never runs off the left/right edge of the chart."""
    try:
        r = ax.figure.canvas.get_renderer()
        bb = Text.get_window_extent(txt, r)
        box = ax.get_window_extent(r)
        while bb.x1 > box.x1 - 10 and txt.get_fontsize() > 18:      # first try a slightly smaller font
            txt.set_fontsize(txt.get_fontsize() - 2)
            bb = Text.get_window_extent(txt, r)
        if bb.x1 > box.x1 - 10 and "\n" not in txt.get_text() and " " in txt.get_text():
            a_, b_ = txt.get_text().split(" ", 1)                       # then two lines
            txt.set_text(a_ + "\n" + b_)
            bb = Text.get_window_extent(txt, r)
        dx = 0.0
        if bb.x1 > box.x1 - 10:
            dx = box.x1 - 10 - bb.x1
        if bb.x0 + dx < box.x0 + 10:
            dx = box.x0 + 10 - bb.x0
        if dx:
            x, y = txt.get_position()
            px = ax.transData.transform((x, y))
            txt.set_position(tuple(ax.transData.inverted().transform((px[0] + dx, px[1]))))
    except Exception:
        pass


def _keep_inside(ax, ann, tx, ty):
    """Slide an arrow's text sideways so it never runs off the left/right edge of the chart."""
    try:
        r = ax.figure.canvas.get_renderer()
        bb = Text.get_window_extent(ann, r)
        box = ax.get_window_extent(r)
        pad = 10
        dx = 0.0
        if bb.x0 < box.x0 + pad:
            dx = box.x0 + pad - bb.x0
        elif bb.x1 > box.x1 - pad:
            dx = box.x1 - pad - bb.x1
        if dx:
            x_px, y_px = ax.transData.transform((tx, ty))
            ann.xyann = tuple(ax.transData.inverted().transform((x_px + dx, y_px)))
    except Exception:
        pass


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
    ax.set_xlim(-D.get("lpad", 1.0), n + D.get("rpad", 8)); ax.set_ylim(D["ylo"], D["yhi"])
    zoom = [o for o in D["ops"] if o["kind"] == "zoom" and o["phase"] <= pi < o.get("upto", 99)]
    if zoom:                      # candlestick Shorts: the camera moves in on the pattern
        z = zoom[-1]
        ax.set_xlim(z["x0"], z["x1"]); ax.set_ylim(*sorted((z["y0"], z["y1"])))
    right = ax.get_xlim()[1] - 0.2
    tag = dict(fontsize=24, fontweight="bold", va="center", zorder=8,
               bbox=dict(boxstyle="round,pad=0.25", fc=BG, ec="none", alpha=0.85))
    ops = [o for o in D["ops"] if o["phase"] <= pi < o.get("upto", 99)]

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
               width=D.get("cw", 0.66), color=col, zorder=4)

    pending = []   # right-edge labels, spaced out at the end
    for o in ops:  # lines, markers, labels
        kind = o["kind"]
        if kind == "tfbox":                # owner Dec 7: 4H / 1H / 30M / 15M trend all aligned (corner box)
            arrow = "\u25b2" if bull else "\u25bc"
            col = UP if bull else DN
            ax.text(o.get("ax", 0.03), o.get("ay", 0.035), "TREND " + "  ".join(tf + " " + arrow for tf in ("4H", "1H", "30M", "15M")) + "  \u2713",
                    transform=ax.transAxes, ha="left", va="bottom", fontsize=o.get("size", 19), fontweight="bold",
                    color=col, zorder=10, bbox=dict(boxstyle="round,pad=0.35", fc=BG, ec=col, lw=2, alpha=0.92))
            continue
        if kind == "hline":
            dashed = o.get("dashed", False)
            ax.hlines(o["y"], o["x0"], o.get("x1", right), colors=o["color"], lw=3,
                      linestyles="--" if dashed else "-", zorder=2 if dashed else 5)
            text = o.get("label")
            if "labels" in o:
                text = [t for ph, t in o["labels"] if ph <= pi][-1]
            if text and pi < o.get("until", 99):
                pending.append((o.get("ly", o["y"]), pick(text), o["color"]))
        elif kind == "circle":
            ax.scatter([o["x"]], [o["y"]], s=o.get("size", 2600), facecolors="none",
                       edgecolors=ACCENT, lw=4, zorder=7)
        elif kind == "text":
            txt = ax.text(o["x"], o["ty"], pick(o["text"]), color=o.get("color", TEXT), ha=o.get("ha", "center"),
                          va="center", fontsize=o.get("size", 26), fontweight="bold", zorder=9)
            if o.get("clamp"):
                _keep_inside_text(ax, txt)
        elif kind == "measure":            # the measured-move bracket (strategy Shorts)
            c = o.get("color", TARGET_C)
            ax.annotate("", xy=(o["x"], o["y1"]), xytext=(o["x"], o["y0"]), zorder=6,
                        arrowprops=dict(arrowstyle="<|-|>", color=c, lw=3, mutation_scale=22, shrinkA=0, shrinkB=0))
            if o.get("text"):
                mt = ax.text(o["x"] + 0.45, (o["y0"] + o["y1"]) / 2, pick(o["text"]), rotation=90, color=c,
                             fontsize=22, fontweight="bold", ha="left", va="center", zorder=9)
                _fit_measure(ax, mt, o)
        elif kind == "arrow":
            c = o.get("color", TEXT)
            ann = ax.annotate(pick(o["text"]), xy=(o["x"], o["y"]), xytext=(o["tx"], o["ty"]), color=c,
                              fontsize=o.get("size", 26), fontweight="bold", ha=o.get("ha", "center"), va="center",
                              zorder=9, arrowprops=dict(arrowstyle="-|>", color=c, lw=3, mutation_scale=30),
                              bbox=(dict(boxstyle="round,pad=0.25", fc=BG, ec="none", alpha=0.85) if o.get("bg") else None))
            if o.get("clamp"):
                _keep_inside(ax, ann, o["tx"], o["ty"])

    if pending:
        px = max(ax.get_window_extent().height, 1.0)
        gap = 46.0 * (D["yhi"] - D["ylo"]) / px
        for (_, t_, c_), yy in zip(pending, _spread([q[0] for q in pending], gap)):
            ax.text(right, yy, t_, color=c_, ha="right", **tag)
    if label:
        ax.text(0.02, 0.975, pick(label), transform=ax.transAxes, color=ACCENT, fontsize=32,
                fontweight="bold", va="top", ha="left", zorder=9)
    ax.text(0.98, 0.015, "Illustrative example", transform=ax.transAxes, color=MUTED,
            fontsize=18, ha="right", va="bottom", zorder=9)


# ------------------------------------------------------------------ channel logo (watermark)
# assets/watermark.png is burned into every frame (Shorts + long lessons). Turn off with WATERMARK=0.
try:
    _HERE = os.path.dirname(os.path.abspath(__file__))
except NameError:                                   # e.g. when loaded by a test harness
    _HERE = os.getcwd()
WATERMARK_FILE = os.path.join(_HERE, "assets", "watermark.png")
_WM_IMG = []


def add_watermark(fig, left, bottom, size_px, alpha=0.9):
    """Puts the logo on a figure. left/bottom are figure fractions; size_px is the logo width in pixels."""
    if (os.environ.get("WATERMARK") or "1").strip().lower() in ("0", "off", "no", "false"):
        return
    try:
        if not _WM_IMG:
            import matplotlib.image as mpimg
            _WM_IMG.append(mpimg.imread(WATERMARK_FILE))
        wpx, hpx = fig.get_size_inches() * fig.dpi
        ax = fig.add_axes([left, bottom, size_px / wpx, size_px / hpx])
        ax.imshow(_WM_IMG[0], alpha=alpha, interpolation="lanczos")
        ax.set_axis_off()
        ax.set_zorder(50)
    except Exception as e:                          # noqa: BLE001  - a missing logo never stops a video
        print("Watermark skipped:", e)


class Canvas:
    """The 1080x1920 frame: title, chart, captions, quiz overlays, disclaimer."""

    def __init__(self, title, subtitle):
        self.fig = fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=BG)
        self.ax = fig.add_axes([0.05, 0.30, 0.90, 0.46])
        self.title = title
        self._hook_fit = None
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
        add_watermark(fig, 22 / W, 1 - (14 + 118) / H, 118)          # top-left, above the title
        # HOOK CARD: the title in big bold letters over the chart for the first second of the video
        self.hook = fig.text(0.5, 0.53, "", ha="center", va="center", color=TEXT, fontsize=110,
                             fontweight="bold", linespacing=1.05, zorder=20,
                             path_effects=[pe.withStroke(linewidth=12, foreground="black")],
                             bbox=dict(boxstyle="round,pad=0.45", fc=BG, ec=ACCENT, lw=6, alpha=0.94))

    def _fit_hook(self):
        """Biggest font that keeps the hook card inside the chart area (worked out once per video)."""
        if self._hook_fit is None:
            parts = re.split(r"\s+[\u2014-]\s+", self.title.replace(" #shorts", "").upper())  # a dash = new line
            r = self.fig.canvas.get_renderer()
            box = self.ax.get_window_extent(r)
            fit = None
            for size in range(104, 39, -4):                    # biggest letters that fit, up to 5 lines
                pad = 2 * 0.45 * size * self.fig.dpi / 72      # the card's padding on both sides
                for width in range(8, 24):
                    lines = [ln for part in parts for ln in textwrap.wrap(part, width, break_long_words=False,
                                                                         break_on_hyphens=False)]
                    if not 1 <= len(lines) <= 5:
                        continue
                    self.hook.set_text("\n".join(lines))
                    self.hook.set_fontsize(size)
                    bb = self.hook.get_window_extent(r)
                    if bb.width + pad <= box.width * 0.90 and bb.height + pad <= box.height * 0.80:
                        fit = (self.hook.get_text(), size)
                        break
                if fit:
                    break
            self._hook_fit = fit or ("\n".join(ln for part in parts for ln in textwrap.wrap(
                part, 18, break_long_words=False)), 40)
        return self._hook_fit

    def paint(self, D, st, caption):
        draw_chart(self.ax, D, st["k"], st["ops"], st["label"])
        if st.get("hook"):
            txt, size = self._fit_hook()
            self.hook.set_text(txt)
            self.hook.set_fontsize(size)
            self.hook.set_visible(True)
        else:
            self.hook.set_text("")
            self.hook.set_visible(False)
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
        "sr_bounce": "Price rejected {base_lvl}, retraced for one candle, and we went {side} on the break.",
        "trendline_bounce": "Price bounced off the {tl_dir} trendline, retraced one candle, and we went {side}.",
        "impulse": "A momentum candle closed {beyond} the zone, the next candle broke its {edge}, and we went {side}.",
        "body_close": "We skipped the wick poke, waited for a full body close {beyond} the level, and went {side}.",
        "chop_filter": "We skipped the chop, waited for clean candles, and went {side} after the pullback.",
        "two_candle_b": ("Price touched the level, a candle closed {beyond} it with at least a quarter of its "
                         "body outside, the next candle wicked back, and we went {side} on the break of the "
                         "breakout candle's wick tip."),
    },
    question=[
        "Does it hit the target, or the stop? A for target, B for stop. Answer in three.",
        "Your call. A, it hits the target. B, it hits the stop. Lock it in.",
        "A is target, B is stop. Comment your answer before the reveal.",
    ],
    reveal_win=[
        "Answer A. The level held, and price ran to the target.",
        "It's A. Clean follow-through, all the way to the target.",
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
def render(canvas, seg, durs, D, state_fn, audio, out_path, phases=None):
    starts = np.cumsum([0.0] + durs[:-1])
    tl = caption_timeline(seg, durs, phases)
    nframes = int(math.ceil((sum(durs) + 0.6) * FPS))

    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba",
           "-s", str(W) + "x" + str(H), "-r", str(FPS), "-i", "-", "-i", audio,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
           "-af", "apad", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    def state_at(t):
        pi = int(np.searchsorted(starts, t, side="right") - 1)
        st = dict(state_fn(pi, t - starts[pi], durs[pi]))
        st["hook"] = t < HOOK_SECONDS                       # big title card for the first second
        return st, next((c for a, b, c in tl if a <= t < b), "")

    # LOOP ENDING: the last half second (after the voice has finished) fades into the very first frame,
    # so when YouTube replays the Short it runs straight on without a jump.
    st0, text0 = state_at(0.0)
    canvas.paint(D, st0, text0)
    first = np.frombuffer(canvas.rgba(), dtype=np.uint8).astype(np.float32)
    tail = max(1, min(int(round(LOOP_SECONDS * FPS)), nframes - int(math.ceil(sum(durs) * FPS))))
    tail_start = nframes - tail
    last, frame = None, None
    for f in range(nframes):
        t = f / FPS
        st, text = state_at(t)
        key = (st["k"], st["ops"], st["label"], st["big"], st["choices"], st["hook"], text)
        if key != last:  # only redraw when something changed
            canvas.paint(D, st, text)
            frame = canvas.rgba()
            last = key
        if f >= tail_start:
            a = (f - tail_start + 1) / tail                  # 0 -> 1; the very last frame = the first frame
            cur = np.frombuffer(frame, dtype=np.uint8).astype(np.float32)
            proc.stdin.write(((1.0 - a) * cur + a * first).round().astype(np.uint8).tobytes())
            continue
        proc.stdin.write(frame)
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg failed")
    canvas.close()


# ===================================================== TikTok version (over 1 minute)
# TikTok only pays Creator Rewards on videos over 1 minute, so each lesson run also makes a
# longer cut: the same chart, with more explanation, a common mistake and a quick recap.
TT_PHASES = ["hook", "p1", "p2", "p3", "p4", "p5", "mistake", "recap", "outro"]
TT_MIN_SECONDS = 62.0      # padded with a short end hold if the voice comes in under this
TT_MAX_SECONDS = 170.0     # TikTok's posting API allows 3 minutes for every account

MISTAKES = {
    "breakout_retest": "The biggest mistake is entering on the breakout candle itself. Without the retest, you have no proof the level will hold.",
    "fakeout": "The common mistake is fading every breakout. Only trade the trap after price actually closes back inside the range.",
    "sr_flip": "A common mistake is trusting a level that was only touched once. The more clean rejections it has, the better the flip.",
    "sr_bounce": "The mistake most traders make is jumping in on the first touch. Wait for the rejection close and the retrace candle first.",
    "trendline": "A common mistake is forcing a trendline through messy wicks. If you have to bend the line to make it fit, skip the trade.",
    "trendline_bounce": "The mistake is drawing the line after the fact so it fits. Use clear swing points and let the next touch come to you.",
    "flag": "The common mistake is calling every pullback a flag. A real flag needs a strong pole first, then a tight and calm channel.",
    "body_close": "The mistake is reacting to the wick while the candle is still open. Wait for the fifteen minute candle to actually close.",
    "orb": "A common mistake is trading the first few minutes. Let the opening range finish forming before you plan anything.",
    "impulse": "The mistake is chasing late, after several big candles. The live break works best right after the first momentum candle.",
    "sweep": "A common mistake is entering while price is still sweeping. Wait for the reclaim candle to close back {beyond} the level.",
    "chop_filter": "The biggest mistake is forcing trades just because you're bored. No clean traffic means no trade.",
    "structure": "A common mistake is calling a reversal on the first big candle. Wait for a close {beyond} the last {swing}, then a {hl_new}.",
    "two_candle_a": "The mistake is taking every breakout at the close. If less than half the body broke out, wait for the break of the wick tip. If the wick is long, enter at the body top instead, or the body bottom on a sell.",
    "two_candle_b": "The mistake is entering during the retest. On a stop B trade, wait for the break of the breakout candle's wick tip. No retest means no trade.",
    "scaling_8080": "The mistake is moving the stop to breakeven too early. Wait until price has covered eighty percent of the way first.",
}
TIPS = {
    "breakout_retest": "Pro tip: ranges with clear, repeated touches are the ones most traders are watching.",
    "fakeout": "Pro tip: fakeouts often show up near the open or right after news, when price spikes fast.",
    "sr_flip": "Pro tip: mark the level before the break, not after, so you're not drawing lines to fit the move.",
    "sr_bounce": "Pro tip: a long wick into the level with a strong close away from it is the cleanest rejection.",
    "trendline": "Pro tip: a single wick through the line isn't a break. Wait for a candle body to close through it.",
    "trendline_bounce": "Pro tip: very steep trendlines break sooner, so look for calm, steady trends.",
    "flag": "Pro tip: volume often drops during the flag and picks up on the breakout, if your chart shows volume.",
    "body_close": "Pro tip: set a reminder for when the candle closes, so you're not reacting to every tick.",
    "orb": "Pro tip: write down the opening range high and low before you look for any trade.",
    "impulse": "Pro tip: because the stop is tight, size the position so a loss stays small.",
    "sweep": "Pro tip: obvious equal highs and lows attract the most stops, so those are the ones to watch.",
    "chop_filter": "Pro tip: if candles overlap more than they move, zoom out or come back later.",
    "structure": "Pro tip: check a higher timeframe too. A break of structure there carries more weight.",
    "two_candle_a": "Pro tip: decide stop A or stop B before the trade, and never switch once you're in.",
    "two_candle_b": "Pro tip: the retest candle's color doesn't matter. Watch the wick and the close.",
    "scaling_8080": "Pro tip: decide where the eighty percent level is before you enter, not in the moment.",
}
GENERIC_MISTAKE = ("The most common mistake is skipping the confirmation. Wait for every step, "
                   "or don't take the trade.")
TT_TEASERS = [
    "Stay to the end for the mistake that catches most beginners.",
    "Watch to the end, because the last step is the one most people get wrong.",
    "Stick around for the common mistake at the end.",
]
TT_OUTROS = [
    "Save this so you can practice it later. Try it on a demo account first. Follow for a new setup every day.",
    "Backtest this before you risk real money. This is education, not financial advice. Follow for more.",
    "Practice spotting this on old charts first. Not financial advice. Follow for the next setup.",
]


def _speak_label(text):
    t = re.sub(r"^\s*\d+\s+", "", text).strip()
    for a, b in (("1:1 TP", "one to one target"), ("1:1", "one to one"), ("S/R", "support or resistance"),
                 ("80%", "eighty percent"), ("80/80", "eighty eighty"), (" + ", " and "), (" = ", " means "),
                 ("OR ", "opening range ")):
        t = t.replace(a, b)
    return t.lower()


def tt_recap(setup, direction):
    names = []
    for k in range(1, 6):
        lab = setup["labels"].get(k)
        if lab is None:
            continue
        if isinstance(lab, tuple):
            lab = lab[0] if direction == "bull" else lab[1]
        names.append(_speak_label(lab))
    return "Quick recap of the " + _speak_label(setup["short"]) + ". " + ", then ".join(names) + "."


def tt_template_script(rng, setup_id, setup, d, direction):
    """Longer built-in script: two lines for the main steps, plus a mistake and a recap."""
    title, hook = rng.choice(setup["hooks"])
    seg = {"hook": hook + " " + rng.choice(TT_TEASERS)}
    for p in STEPS:
        seg[p] = rng.choice(setup["lines"][p])
    seg["mistake"] = MISTAKES.get(setup_id, GENERIC_MISTAKE) + " " + TIPS.get(setup_id, "")
    seg["recap"] = tt_recap(setup, direction)
    seg["outro"] = rng.choice(TT_OUTROS)
    return fill(title, d), {k: fill(v, d) for k, v in seg.items()}


def tt_ai_script(setup_id, setup, d, direction):
    """Same free AI as the short version, asked for a longer script. None on any problem."""
    key = (os.environ.get("AI_API_KEY") or "").strip()
    if not key:
        return None
    base = ((os.environ.get("AI_BASE_URL") or "").strip() or AI_DEFAULT_BASE).rstrip("/")
    model = (os.environ.get("AI_MODEL") or "").strip() or AI_DEFAULT_MODEL
    steps = "\n".join("- " + p + ": " + fill(setup["lines"][p][0], d) for p in STEPS)
    prompt = (
        "Write a script for a 65 to 80 second vertical TikTok video that teaches the " + setup["name"] +
        " trading setup. The video shows a " + d["label"] + " example. The chart animates these steps in "
        "this exact order, so each key must explain only its own step, with the same facts:\n" + steps + "\n\n"
        "Return ONLY a JSON object with these keys: title, hook, p1, p2, p3, p4, p5, mistake, recap, outro.\n"
        "- title: 25-60 characters, no hashtags, no emojis, no quotes\n"
        "- hook: one scroll-stopping line, a question or a surprising fact, 10-20 words\n"
        "- p1 to p5: 2-3 short spoken sentences each, 18-34 words, explaining the step AND why it matters\n"
        "- mistake: the most common beginner mistake with this setup and how to avoid it, 15-30 words\n"
        "- recap: one sentence listing the steps in order, 12-25 words\n"
        "- outro: save or share it, practice on a demo or backtest first, not financial advice, follow for more\n"
        "The whole script must be 175 to 230 words. Keep the same direction, entry, stop and target rules as "
        "the steps. No hype, no profit promises, no win rates, plain spoken English a beginner understands. "
        "Write numbers as words when spoken (two R, one to one)."
    )
    for attempt in range(2):
        try:
            txt = _chat(base, key, model, prompt)
            data = json.loads(re.search(r"\{.*\}", txt, re.S).group(0))
            seg = {p: re.sub(r"\s+", " ", str(data[p])).strip() for p in TT_PHASES}
            title = re.sub(r"[#\"*]|[^\x00-\x7F]", "", str(data.get("title", ""))).strip()[:70]
            words = sum(len(x.split()) for x in seg.values())
            longest = max(len(x.split()) for x in seg.values())
            allt = title + " " + " ".join(seg.values())
            if len(title) < 10 or not 150 <= words <= 270 or longest > 50:
                raise ValueError("unusable length (" + str(words) + " words)")
            if BANNED.search(allt) or "{" in allt:
                raise ValueError("script broke the content rules")
            print("TikTok script written by AI (" + model + ").")
            return title, seg
        except urllib.error.HTTPError as e:
            print("TikTok AI script attempt", attempt + 1, "failed: HTTP", e.code,
                  e.read().decode(errors="replace")[:200])
            if e.code in (400, 401, 403, 404):
                break
            time.sleep(8)
        except Exception as e:
            print("TikTok AI script attempt", attempt + 1, "failed:", e)
            time.sleep(3)
    print("TikTok version: using built-in lines instead.")
    return None


def tt_state(base_fn, labels):
    """Map the 9 TikTok segments onto the 7 chart steps; the last ones hold the finished chart."""
    def fn(pi, tin, dur):
        if pi <= 5:
            return base_fn(pi, tin, dur)
        st = dict(base_fn(6, tin, dur))
        st["label"] = "COMMON MISTAKE" if pi == 6 else labels.get(6, "RECAP")
        return st
    return fn


def make_tiktok_version(setup_id, setup, d, direction, D, subtitle, hashtags, disclaimer, work):
    if (os.environ.get("TIKTOK_VERSION") or "0").strip().lower() not in ("1", "yes", "true", "on"):
        return None      # TikTok is postponed: only made when the TIKTOK_VERSION variable is set to 1
    rng = random.Random()
    ai = tt_ai_script(setup_id, setup, d, direction)
    source = "AI" if ai else "built-in lines"
    title, seg = ai or tt_template_script(rng, setup_id, setup, d, direction)
    phases = list(TT_PHASES)
    durs, audio = make_voice(seg, work, phases=phases, prefix="tt_", min_total=TT_MIN_SECONDS)
    if len(durs) > len(phases):          # a short end hold was added to get past one minute
        phases.append("end")
        seg["end"] = "Follow for a new setup every day"     # on-screen end card, no voice
    if sum(durs) > TT_MAX_SECONDS:
        print("TikTok version came out too long (" + str(round(sum(durs))) + " s) - skipped.")
        return None
    out = os.path.join(OUT_DIR, "short_tiktok.mp4")
    state = tt_state(lesson_state(D, setup["labels"]), setup["labels"])
    render(Canvas(title, subtitle), seg, durs, D, state, audio, out, phases=phases)
    secs = round(sum(durs), 1)
    hashline = " ".join(hashtags)
    caption = (title + "\n\n" + seg["hook"] + "\n\n" + disclaimer + "\n\n" + hashline)[:2200]
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a") as fh:
            fh.write("## 🎵 TikTok version ready (" + str(secs) + " s, script: " + source + ")\n\n"
                     "Download the artifact at the bottom of this page and post **short_tiktok.mp4** in the "
                     "TikTok app. Turn on TikTok's **AI-generated content** label before posting.\n\n"
                     "**TikTok caption (copy)**\n```\n" + caption + "\n```\n\n")
    print("TikTok version:", out, "(" + str(secs) + " s)")
    return {"tiktok_title": title, "tiktok_caption": caption, "tiktok_seconds": secs, "tiktok_script": source}


# -------------------------------------------------------------------- main
# ===================================================== PSYCHOLOGY & RISK Shorts (owner, Dec 9 2026)
# 6 PM on Mon / Wed / Fri (repo Variable PSYCH_DAYS, default "Mon,Wed,Fri"; "off" = never) the evening
# setup Short is replaced by one psychology / risk topic from psych_part_*.py, strictly in order, never twice.
# Text cards + one simple picture + the normal AI voice; playlist "Risk & Trading Psychology".
PSYCH = psych_patterns.TOPICS
PSYCH_ORDER = psych_patterns.ORDER
PSYCH_PLAYLIST = "Risk & Trading Psychology"
PSYCH_TAGS = ["trading psychology", "risk management", "trading discipline", "trading mindset",
              "day trading psychology", "futures day trading", "position sizing", "trading mistakes",
              "day trading for beginners", "trading tips", "trading education", "learn to trade"]
PSYCH_HASHTAGS = ["#tradingpsychology", "#riskmanagement", "#daytrading", "#tradingmindset", "#futurestrading",
                  "#tradingtips", "#learntotrade"]


PSYCH_SHIFT = [0]          # scheduled psychology Shorts so far (set in main) - the setup rotation skips them


def psych_today(day=None):
    raw = (os.environ.get("PSYCH_DAYS") or "Mon,Wed,Fri").strip().lower()
    if raw in ("off", "0", "no", "none", "never"):
        return False
    days = [x.strip()[:3] for x in raw.split(",") if x.strip()]
    return (day or registry.service_day()).strftime("%a").lower() in days or "dai" in days


def psych_shift(entries, key=None):
    """How many EARLIER 6 PM slots went to psychology Shorts (they don't use up a setup's turn).
    Only slots before this one count, so a late re-run of an earlier slot still gets its own setup."""
    return sum(1 for e in entries if str(e.get("setup") or "").startswith("ps_") and e.get("key")
               and e.get("youtube_id") and (key is None or str(e["key"]) < str(key)))


def next_psych(entries):
    """Next topic in order that hasn't been posted (None when the series is finished)."""
    posted = {e.get("setup") for e in entries if e.get("youtube_id")}
    for pid in PSYCH_ORDER:
        if pid not in posted and not psych_patterns.PROBLEMS.get(pid):
            return pid
    return None


def _nm(s):
    """Text exactly as written: a $ sign would otherwise switch matplotlib into maths mode."""
    return str(s).replace("$", "\\$")


def _ax_blank(ax):
    ax.cla()
    ax.set_facecolor(BG)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)


def draw_psych_picture(ax, pic, prog):
    """One simple picture, drawn in as prog goes 0 -> 1."""
    _ax_blank(ax)
    prog = max(0.0, min(1.0, prog))
    kind = pic[0]
    if kind == "equity":
        r = np.array(pic[1], float)
        eq = np.concatenate([[0.0], np.cumsum(r)])
        x = np.arange(len(eq))
        n = max(2, int(round(1 + prog * (len(eq) - 1))))
        lo, hi = float(eq.min()), float(eq.max())
        pad = max(1.0, (hi - lo) * 0.18)
        ax.set_xlim(-0.6, len(eq) - 0.4)
        ax.set_ylim(lo - pad, hi + pad)
        ax.grid(True, color=GRID, lw=1.2)
        ax.axhline(0, color=MUTED, lw=2.5, ls="--", zorder=1)
        col = UP if eq[-1] >= 0 else DN
        ax.fill_between(x[:n], 0, eq[:n], color=col, alpha=0.14, zorder=2)
        ax.plot(x[:n], eq[:n], color=col, lw=6, solid_capstyle="round", zorder=3)
        ax.scatter(x[1:n], eq[1:n], s=110, zorder=4,
                   c=[UP if v > 0 else (DN if v < 0 else MUTED) for v in r[:n - 1]])
        ax.text(0.02, 0.95, "ACCOUNT, IN R", transform=ax.transAxes, ha="left", va="top", color=MUTED,
                fontsize=26, fontweight="bold")
        v = eq[n - 1]
        ax.text(0.98, 0.95, ("%+g" % round(v, 1)) + "R", transform=ax.transAxes, ha="right", va="top",
                color=UP if v >= 0 else DN, fontsize=44, fontweight="bold")
    elif kind == "streak":
        s = pic[1]
        per = min(10, len(s))
        rows = int(math.ceil(len(s) / per))
        n = int(round(prog * len(s)))
        ax.set_xlim(0, per)
        ax.set_ylim(-rows, 0.6)
        for i, ch in enumerate(s[:n]):
            cx, cy = i % per, -(i // per)
            col = UP if ch == "W" else (DN if ch == "L" else MUTED)
            ax.add_patch(Rectangle((cx + 0.08, cy - 0.85), 0.84, 0.84, fc=col, ec="none", zorder=2))
            ax.text(cx + 0.5, cy - 0.43, "BE" if ch == "B" else ch, ha="center", va="center", color="white",
                    fontsize=34 if ch != "B" else 26, fontweight="bold", zorder=3)
        w, l = s.count("W"), s.count("L")
        ax.text(per / 2, 0.3, "%d WINS   %d LOSSES" % (w, l), ha="center", va="center", color=MUTED,
                fontsize=30, fontweight="bold")
    elif kind == "bars":
        items, unit = pic[1], pic[2]
        vals = [float(v) for _, v in items]
        lo_v, hi_v = min(0.0, min(vals)), max(0.0, max(vals))
        span = max(hi_v - lo_v, 1e-9)
        ax.set_xlim(lo_v - span * (0.42 if lo_v < 0 else 0.02), hi_v + span * (0.42 if hi_v > 0 else 0.02))
        ax.set_ylim(-0.6, len(items) - 0.1)
        if lo_v < 0:
            ax.axvline(0, color=MUTED, lw=2, zorder=1)
        x_lab = ax.get_xlim()[0] + span * 0.02
        for i, ((lab, v), fv) in enumerate(zip(items, vals)):
            y = len(items) - 1 - i
            col = DN if fv < 0 else (ACCENT if i == len(items) - 1 else TARGET_C)
            ax.barh(y, fv * prog, height=0.62, color=col, zorder=2)
            ax.text(x_lab, y + 0.43, _nm(lab), ha="left", va="bottom", color=TEXT, fontsize=28, fontweight="bold")
            if prog > 0.05:
                end = fv * prog
                ax.text(end + (span * 0.03 if fv >= 0 else -span * 0.03), y, _nm(("%g" % fv) + unit),
                        ha="left" if fv >= 0 else "right", va="center", color=TEXT, fontsize=34, fontweight="bold")
    elif kind == "compare":
        dos, donts = pic[1], pic[2]
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.text(0.25, 0.93, "\u2713 DO", ha="center", va="center", color=UP, fontsize=44, fontweight="bold")
        ax.text(0.75, 0.93, "\u2717 DON'T", ha="center", va="center", color=DN, fontsize=44, fontweight="bold")
        ax.plot([0.5, 0.5], [0.05, 0.85], color=GRID, lw=3)
        k = int(round(prog * (len(dos) + len(donts))))
        shown = 0
        for col_x, items, col in ((0.25, dos, UP), (0.75, donts, DN)):
            for j, it in enumerate(items):
                if shown >= k:
                    break
                shown += 1
                ax.text(col_x, 0.74 - j * 0.2, _nm("\n".join(textwrap.wrap(it, 12))), ha="center", va="center",
                        color=TEXT, fontsize=30, fontweight="bold", linespacing=1.05,
                        bbox=dict(boxstyle="round,pad=0.35", fc="#161b22", ec=col, lw=2.5))
    elif kind == "checklist":
        items = pic[1]
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        n = int(round(prog * len(items)))
        step = 0.9 / max(len(items), 1)
        for j, it in enumerate(items):
            y = 0.92 - step * (j + 0.5)
            done = j < n
            ax.add_patch(Rectangle((0.04, y - 0.045), 0.08, 0.09, fc=UP if done else BG, ec=UP, lw=3, zorder=2))
            if done:
                ax.text(0.08, y, "\u2713", ha="center", va="center", color="white", fontsize=36,
                        fontweight="bold", zorder=3)
            ax.text(0.17, y, _nm(it), ha="left", va="center", color=TEXT if done else MUTED, fontsize=34,
                    fontweight="bold")
    elif kind == "number":
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        size = 60 + 170 * prog
        ax.text(0.5, 0.6, _nm(pic[1]), ha="center", va="center", color=ACCENT, fontsize=size, fontweight="bold",
                path_effects=[pe.withStroke(linewidth=10, foreground="black")])
        if prog > 0.5:
            ax.text(0.5, 0.15, _nm(pic[2].upper()), ha="center", va="center", color=TEXT, fontsize=40,
                    fontweight="bold")
    _fit_inside(ax)


def _fit_inside(ax):
    """Shrink any picture text that would run past the picture's left or right edge."""
    try:
        r = ax.figure.canvas.get_renderer()
        box = ax.get_window_extent(r)
        for txt in ax.texts:
            for _ in range(40):
                bb = txt.get_window_extent(r)
                if (bb.x0 >= box.x0 - 4 and bb.x1 <= box.x1 + 4) or txt.get_fontsize() <= 14:
                    break
                txt.set_fontsize(txt.get_fontsize() * 0.92)
    except Exception:
        pass


class PsychCanvas:
    """1080x1920 frame for psychology & risk Shorts: topic, key-point card, picture, captions."""

    def __init__(self, tp, title):
        self.tp, self.title = tp, _nm(title)
        self.fig = fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=BG)
        self.ax = fig.add_axes([0.08, 0.29, 0.84, 0.36])
        self._hook_fit = None
        fig.text(0.5, 0.905, tp["kind"], ha="center", va="center", color=ACCENT, fontsize=30, fontweight="bold")
        nm = textwrap.wrap(tp["name"].upper(), 16)
        fig.text(0.5, 0.845, _nm("\n".join(nm)), ha="center", va="center", color=TEXT,
                 fontsize=58 if len(nm) == 1 else 48, fontweight="bold", linespacing=1.05)
        self.card = fig.text(0.5, 0.725, "", ha="center", va="center", color=TEXT, fontsize=46,
                             fontweight="bold", linespacing=1.1,
                             bbox=dict(boxstyle="round,pad=0.5", fc="#161b22", ec=ACCENT, lw=4))
        stroke = [pe.withStroke(linewidth=9, foreground="black")]
        self.cap = fig.text(0.5, 0.19, "", ha="center", va="center", color=ACCENT, fontsize=50,
                            fontweight="bold", linespacing=1.15, path_effects=stroke)
        if CHANNEL:
            fig.text(0.5, 0.075, CHANNEL, ha="center", color=TEXT, fontsize=28, fontweight="bold")
        fig.text(0.5, 0.04, "Education only - not financial advice", ha="center", color=MUTED, fontsize=22)
        add_watermark(fig, 22 / W, 1 - (14 + 118) / H, 118)
        self.hook = fig.text(0.5, 0.47, "", ha="center", va="center", color=TEXT, fontsize=110,
                             fontweight="bold", linespacing=1.05, zorder=20,
                             path_effects=[pe.withStroke(linewidth=12, foreground="black")],
                             bbox=dict(boxstyle="round,pad=0.45", fc=BG, ec=ACCENT, lw=6, alpha=0.94))

    _fit_hook = Canvas._fit_hook

    def paint(self, D, st, caption):
        draw_psych_picture(self.ax, D["picture"], st["k"] / 12.0)
        if st.get("hook"):
            txt, size = self._fit_hook()
            self.hook.set_text(txt)
            self.hook.set_fontsize(size)
            self.hook.set_visible(True)
        else:
            self.hook.set_text("")
            self.hook.set_visible(False)
        card = st.get("label") or ""
        self.card.set_text(_nm("\n".join(textwrap.wrap(card.upper(), 18))))
        self.card.set_visible(bool(card))
        self.cap.set_text(_nm("\n".join(textwrap.wrap(caption.upper(), 18))))

    def rgba(self):
        self.fig.canvas.draw()
        return bytes(self.fig.canvas.buffer_rgba())

    def close(self):
        plt.close(self.fig)


def psych_phases(tp):
    return ["hook"] + ["b%d" % (i + 1) for i in range(len(tp["beats"]))] + ["outro"]


def psych_state(tp):
    cards = [""] + [c for _, c in tp["beats"]] + [tp["beats"][-1][1]]

    def fn(pi, tin, dur):
        prog = min(1.0, tin / max(dur * 0.85, 0.01)) if pi == 0 else 1.0     # picture draws in during the hook
        return dict(k=int(round(prog * 12)), ops=pi, label=cards[min(pi, len(cards) - 1)], big="", choices=False)

    return fn


def make_psych_short(pid, entries, key, seed, avoid, work):
    tp = PSYCH[pid]
    rng = random.Random(seed)
    seen = {a.lower().replace(" #shorts", "").strip() for a in avoid}
    title = rng.choice([x for x in tp["titles"] if x.lower() not in seen] or tp["titles"])
    phases = psych_phases(tp)
    seg = {"hook": tp["hook"], "outro": tp["outro"]}
    for i, (say, _) in enumerate(tp["beats"]):
        seg["b%d" % (i + 1)] = say
    seg = add_sign_off(seg, seed)
    print("Psychology Short:", pid, "|", title)
    durs, audio = make_voice(seg, work, phases=phases)
    out_mp4 = os.path.join(OUT_DIR, "short.mp4")
    render(PsychCanvas(tp, title), seg, durs, tp, psych_state(tp), audio, out_mp4, phases=phases)
    tags = fill_tags([title_tag(title)] if title_tag(title) else [], tp["tags"], PSYCH_TAGS, MORE_TAGS)
    hashtags = []
    for h in PSYCH_HASHTAGS + COMMON_HASHTAGS:
        if h not in hashtags:
            hashtags.append(h)
    hashtags = hashtags[:15]
    disclaimer = ("Educational content only - not financial advice. Trading involves risk of loss.\n"
                  "Script and voice made with AI.")
    body = " ".join(seg[p] for p in phases)
    hashline = " ".join(hashtags)
    meta = {
        "title": search_title(title, "risk" if tp.get("kind", "").upper().startswith("RISK") else "psych")[:100 - len(" #shorts")].rstrip() + " #shorts",
        "description": (title + "\n\n" + body + "\n\n" + disclaimer + "\n\n" + hashline)[:4900],
        "caption": (title + "\n\n" + tp["hook"] + "\n\n" + disclaimer + "\n\n" + hashline)[:2200],
        "tags": tags, "tags_text": ", ".join(tags), "hashtags": hashline,
        "format": "psych", "setup": pid, "direction": "", "playlist_name": PSYCH_PLAYLIST,
        "quiz_answer": None, "voice": ", ".join(sorted(VOICE_USED)) or "none", "script": "built-in lines",
        "chart_fp": None, "slot": os.environ.get("SLOT") or "manual", "key": key,
        "script_hash": hashlib.sha1(body.encode()).hexdigest()[:16],
        "seed": seed, "seconds": round(sum(durs), 1), "tiktok_seconds": None,
        "created_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    with open(os.path.join(OUT_DIR, "metadata.json"), "w") as fh:
        json.dump(meta, fh, indent=2)
    shutil.rmtree(work, ignore_errors=True)
    print("Done:", out_mp4, "(" + str(meta["seconds"]) + "s, psychology", pid + ")")


# ===================================================== REAL TRADE RECAP Shorts (owner, Dec 9 2026)
# The owner's own real trades. He sends a TradingView screenshot + the numbers in chat; the assistant checks
# them and adds a folder  my_trades/<trade id>/  with chart.png (or .jpg) and trade.json. Then the button
# "Post Trade Recap" (trade-recap.yml) makes the Short - PRIVATE by default, so he watches it first.
# Wins and losses are shown honestly. The TradingView mark on the screenshot stays visible.
TRADE_DIR = os.environ.get("TRADE_DIR") or "my_trades"
TRADE_PLAYLIST = "ShinobiMaster Real Trades"
TR_PHASES = ["hook", "t1", "t2", "t3", "t4", "outro"]
TR_MARKETS = {"GC": "Gold", "MGC": "Gold", "NQ": "Nasdaq", "MNQ": "Nasdaq", "ES": "S&P 500", "MES": "S&P 500",
              "YM": "Dow", "MYM": "Dow", "RTY": "Russell", "M2K": "Russell", "CL": "Crude Oil", "MCL": "Crude Oil",
              "SI": "Silver", "SIL": "Silver"}


def _decimals(*vals):
    d = 0
    for v in vals:
        s = str(v)
        if "." in s:
            d = max(d, len(s.split(".")[1].rstrip("0")) or 0)
    return min(d, 4)


def load_trade(tid):
    folder = os.path.join(TRADE_DIR, tid)
    with open(os.path.join(folder, "trade.json")) as fh:
        tr = json.load(fh)
    img = next((os.path.join(folder, f) for f in sorted(os.listdir(folder))
                if f.lower().startswith("chart") and f.lower().endswith((".png", ".jpg", ".jpeg"))), None)
    if not img:
        raise SystemExit("No chart.png / chart.jpg in " + folder)
    from PIL import Image as _Image
    tr["image"] = np.asarray(_Image.open(img).convert("RGB"))
    tr["id"] = tid
    buy = str(tr["direction"]).lower().startswith("b")
    e, s, t = float(tr["entry"]), float(tr["stop"]), float(tr["target"])
    res = str(tr.get("result", "win")).lower()
    ex = tr.get("exit")
    ex = float(ex) if ex not in (None, "") else (t if res.startswith("w") else s if res.startswith("l") else e)
    risk, reward = abs(e - s), abs(t - e)
    if risk <= 0 or reward <= 0 or (buy and not s < e < t) or (not buy and not t < e < s):
        raise SystemExit("Trade numbers don't fit a " + ("BUY" if buy else "SELL") + ": check entry/stop/target")
    dec = _decimals(tr["entry"], tr["stop"], tr["target"], tr.get("exit") or 0)
    f = lambda v: format(v, ",." + str(dec) + "f")
    tr.update(buy=buy, e=e, s=s, t=t, x=ex, risk=risk, reward=reward, rr=reward / risk,
              R=(ex - e) / risk * (1 if buy else -1), fmt=f, res=res)
    sym = str(tr.get("symbol", "")).upper()
    tr["short_market"] = TR_MARKETS.get(sym, tr.get("market", sym))
    return tr


def _rr_words(x):
    r = round(x * 2) / 2
    if abs(x - r) < 0.05:
        r_txt = {1: "one", 1.5: "one and a half", 2: "two", 2.5: "two and a half", 3: "three", 4: "four",
                 5: "five"}.get(r)
        if r_txt:
            return r_txt + " to one"
    return ("%.1f" % x) + " to one"


def trade_script(tr):
    side = "bought" if tr["buy"] else "sold"
    f = tr["fmt"]
    seg = {"hook": tr.get("hook") or ("A real " + tr["short_market"].lower() + " trade I took. Here's exactly why."),
           "t1": tr["why"].strip(),
           "t2": "I " + side + " at " + f(tr["e"]) + ", with my stop at " + f(tr["s"]) + ". That's " +
                 format(tr["risk"], "g") + " points of risk.",
           "t3": "My target was " + f(tr["t"]) + ", about " + _rr_words(tr["rr"]) + "."}
    if tr["R"] > 0.05:
        seg["t4"] = ("Price reached my target. Plus " + ("%.1f" % tr["R"]) + " R." if tr["res"].startswith("w") else
                     "I closed it at " + f(tr["x"]) + " for plus " + ("%.1f" % tr["R"]) + " R.")
    elif tr["R"] < -0.05:
        seg["t4"] = ("Price hit my stop. Minus one R, exactly what I planned to risk." if abs(tr["R"] + 1) < 0.05
                     else "I closed it at " + f(tr["x"]) + " for minus " + ("%.1f" % abs(tr["R"])) + " R.")
    else:
        seg["t4"] = "I closed it at break-even. No gain, no loss."
    seg["outro"] = (tr.get("lesson") or "Same plan on every trade, win or lose. That's the whole job.").strip()
    return seg


def trade_title(tr):
    if tr.get("title"):
        return tr["title"][:92]
    m = tr["short_market"]
    if tr["R"] > 0.05:
        return ("My Real " + m + " Trade: Entry, Stop and Target (" + ("%+.1f" % tr["R"]) + "R)")[:92]
    if tr["R"] < -0.05:
        return ("A Real Losing " + m + " Trade \u2014 and Why I Took It (" + ("%+.1f" % tr["R"]) + "R)")[:92]
    return ("A Real " + m + " Trade That Ended at Break-Even")[:92]


class TradeCanvas:
    """1080x1920 frame: the owner's real chart (zooming in on the trade), the numbers, captions."""

    def __init__(self, tr, title):
        self.tr, self.title = tr, _nm(title)
        self.fig = fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=BG)
        self.ax = fig.add_axes([0.03, 0.43, 0.94, 0.33])
        self._hook_fit = None
        fig.text(0.5, 0.905, "REAL TRADE RECAP", ha="center", va="center", color=ACCENT, fontsize=34,
                 fontweight="bold")
        line2 = ("BUY " if tr["buy"] else "SELL ") + str(tr.get("symbol", "")).upper() + \
                (" \u00b7 " + str(tr["timeframe"]).upper() if tr.get("timeframe") else "") + \
                (" \u00b7 " + str(tr["date"]) if tr.get("date") else "")
        fig.text(0.5, 0.85, line2, ha="center", va="center", color=UP if tr["buy"] else DN, fontsize=44,
                 fontweight="bold")
        fig.text(0.5, 0.805, _nm(tr.get("method") or ""), ha="center", va="center", color=MUTED, fontsize=26,
                 fontweight="bold")
        f = tr["fmt"]
        rows = [("ENTRY", f(tr["e"]), ENTRY_C), ("STOP", f(tr["s"]), STOP_C),
                ("TARGET", f(tr["t"]) + "   (" + ("%.1f" % tr["rr"]) + ":1)", TARGET_C)]
        res_txt = ("WIN  %+.1fR" % tr["R"]) if tr["R"] > 0.05 else (("LOSS  %+.1fR" % tr["R"]) if tr["R"] < -0.05
                                                                    else "BREAK-EVEN  0R")
        rows.append(("RESULT", res_txt, UP if tr["R"] > 0.05 else (DN if tr["R"] < -0.05 else MUTED)))
        self.rows = []
        for i, (a, b, c) in enumerate(rows):
            y = 0.385 - i * 0.042
            ta = fig.text(0.12, y, a, ha="left", va="center", color=MUTED, fontsize=34, fontweight="bold")
            tb = fig.text(0.88, y, b, ha="right", va="center", color=c, fontsize=40, fontweight="bold")
            self.rows.append((ta, tb))
        stroke = [pe.withStroke(linewidth=9, foreground="black")]
        self.cap = fig.text(0.5, 0.15, "", ha="center", va="center", color=ACCENT, fontsize=46,
                            fontweight="bold", linespacing=1.15, path_effects=stroke)
        if CHANNEL:
            fig.text(0.5, 0.075, CHANNEL, ha="center", color=TEXT, fontsize=28, fontweight="bold")
        fig.text(0.5, 0.04, "Real trade, shown for education - not financial advice", ha="center", color=MUTED,
                 fontsize=22)
        add_watermark(fig, 22 / W, 1 - (14 + 118) / H, 118)
        self.hook = fig.text(0.5, 0.6, "", ha="center", va="center", color=TEXT, fontsize=110,
                             fontweight="bold", linespacing=1.05, zorder=20,
                             path_effects=[pe.withStroke(linewidth=12, foreground="black")],
                             bbox=dict(boxstyle="round,pad=0.45", fc=BG, ec=ACCENT, lw=6, alpha=0.94))

    _fit_hook = Canvas._fit_hook

    def _view(self, z):
        img = self.tr["image"]
        ih, iw = img.shape[:2]
        fx0, fy0, fx1, fy1 = self.tr.get("focus") or (0.0, 0.0, 1.0, 1.0)
        cx, cy = (fx0 + fx1) / 2 * iw, (fy0 + fy1) / 2 * ih
        fw, fh = max((fx1 - fx0) * iw * 1.25, iw * 0.15), max((fy1 - fy0) * ih * 1.25, ih * 0.15)
        a = z * z * (3 - 2 * z)                          # smooth zoom
        w_, h_ = iw + (fw - iw) * a, ih + (fh - ih) * a
        x_, y_ = iw / 2 + (cx - iw / 2) * a, ih / 2 + (cy - ih / 2) * a
        return x_ - w_ / 2, x_ + w_ / 2, y_ - h_ / 2, y_ + h_ / 2

    def paint(self, D, st, caption):
        ax = self.ax
        ax.cla()
        ax.set_facecolor(BG)
        for sp in ax.spines.values():
            sp.set_visible(False)
        ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
        ax.imshow(self.tr["image"], interpolation="antialiased")
        x0, x1, y0, y1 = self._view(st["k"] / 20.0)
        ax.set_xlim(x0, x1)
        ax.set_ylim(y1, y0)
        ax.set_aspect("equal", adjustable="datalim")
        shown = {0: 0, 1: 0, 2: 2, 3: 3, 4: 4, 5: 4}.get(st["ops"], 4)
        for i, (ta, tb) in enumerate(self.rows):
            ta.set_visible(i < shown)
            tb.set_visible(i < shown)
        if st.get("hook"):
            txt, size = self._fit_hook()
            self.hook.set_text(txt)
            self.hook.set_fontsize(size)
            self.hook.set_visible(True)
        else:
            self.hook.set_text("")
            self.hook.set_visible(False)
        self.cap.set_text(_nm("\n".join(textwrap.wrap(caption.upper(), 20))))

    def rgba(self):
        self.fig.canvas.draw()
        return bytes(self.fig.canvas.buffer_rgba())

    def close(self):
        plt.close(self.fig)


def trade_state():
    def fn(pi, tin, dur):
        if pi < 2:
            z = 0.0
        elif pi == 2:                                    # zoom in on the trade while the plan is read
            z = min(1.0, tin / max(dur * 0.7, 0.01))
        else:
            z = 1.0
        return dict(k=int(round(z * 20)), ops=pi, label="", big="", choices=False)
    return fn


def make_trade_short(tid, entries, seed, work):
    sid = "tr_" + re.sub(r"[^a-z0-9_]+", "_", tid.lower()).strip("_")
    if any(e.get("setup") == sid and e.get("youtube_id") for e in entries) and \
            (os.environ.get("ALLOW_REPEAT") or "").strip() != "1":
        msg = "This trade (" + tid + ") was already uploaded - nothing posted. Choose 'again: yes' to post it again."
        print(msg)
        with open(os.path.join(OUT_DIR, "metadata.json"), "w") as fh:
            json.dump({"duplicate": True, "key": None, "message": msg}, fh)
        return
    tr = load_trade(tid)
    seg = add_sign_off(trade_script(tr), seed)
    title = trade_title(tr)
    print("Trade recap:", tid, "|", title)
    durs, audio = make_voice(seg, work, phases=TR_PHASES)
    out_mp4 = os.path.join(OUT_DIR, "short.mp4")
    render(TradeCanvas(tr, title), seg, durs, tr, trade_state(), audio, out_mp4, phases=TR_PHASES)
    m = tr["short_market"]
    tags = fill_tags([title_tag(title)] if title_tag(title) else [],
                     ["real trade recap", m.lower() + " futures trade", str(tr.get("symbol", "")).lower() + " futures",
                      "trade recap", "real trades", "futures day trading", "15 minute chart",
                      str(tr.get("method") or "").lower(), "breakout and retest", "day trading"],
                     PSYCH_TAGS[:4], MORE_TAGS)
    hashtags = ["#traderecap", "#daytrading", "#" + re.sub(r"[^a-z0-9]", "", m.lower()) + "futures",
                "#futurestrading", "#realtrades", "#priceaction", "#learntotrade"]
    disclaimer = ("This is a real trade taken by ShinobiMaster" + (" on " + str(tr["date"]) if tr.get("date") else "") +
                  ", shown for education. One trade proves nothing - results vary and losses happen.\n"
                  "Not financial advice. Trading involves risk of loss. Chart: TradingView. Voice made with AI.")
    body = " ".join(seg[p] for p in TR_PHASES)
    hashline = " ".join(hashtags)
    meta = {
        "title": search_title(title, "gold" if "gold" in m.lower() or str(tr.get("symbol", "")).upper().startswith(("GC", "MGC")) else ("nasdaq" if "nasdaq" in m.lower() or str(tr.get("symbol", "")).upper().startswith(("NQ", "MNQ")) else "futures"))[:100 - len(" #shorts")].rstrip() + " #shorts",
        "description": (title + "\n\n" + body + "\n\n" + disclaimer + "\n\n" + hashline)[:4900],
        "caption": (title + "\n\n" + seg["hook"] + "\n\n" + disclaimer + "\n\n" + hashline)[:2200],
        "tags": tags, "tags_text": ", ".join(tags), "hashtags": hashline,
        "format": "trade", "setup": sid, "direction": "bull" if tr["buy"] else "bear",
        "playlist_name": TRADE_PLAYLIST, "quiz_answer": None,
        "voice": ", ".join(sorted(VOICE_USED)) or "none", "script": "owner's own words + built-in lines",
        "chart_fp": None, "slot": "manual", "key": None,
        "script_hash": hashlib.sha1(body.encode()).hexdigest()[:16],
        "seed": seed, "seconds": round(sum(durs), 1), "tiktok_seconds": None, "trade_r": round(tr["R"], 2),
        "created_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    with open(os.path.join(OUT_DIR, "metadata.json"), "w") as fh:
        json.dump(meta, fh, indent=2)
    shutil.rmtree(work, ignore_errors=True)
    print("Done:", out_mp4, "(" + str(meta["seconds"]) + "s, trade recap", tid + ")")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    work = os.path.join(OUT_DIR, "_work")
    os.makedirs(work, exist_ok=True)
    entries = registry.load()
    key = registry.slot_key()
    if registry.already_posted(entries, key):
        msg = "This time slot (" + key + ") was already posted - skipped so nothing is posted twice."
        print(msg)
        with open(os.path.join(OUT_DIR, "metadata.json"), "w") as fh:
            json.dump({"duplicate": True, "key": key, "message": msg}, fh)
        return
    slot_name = "slot" + ((os.environ.get("SLOT") or "1").strip())
    if key and slot_name in registry.SLOT_TIMES and not registry.is_due(slot_name):
        # GitHub sometimes starts a timer run hours off; never post a slot before its time
        msg = ("Too early for " + key + " (due " + registry.due_at(slot_name).strftime("%I:%M %p").lstrip("0") +
               ") - skipped, nothing posted.")
        print(msg)
        with open(os.path.join(OUT_DIR, "metadata.json"), "w") as fh:
            json.dump({"duplicate": True, "key": key, "message": msg}, fh)
        return
    avoid = [strip_search(t.replace(" #shorts", "")) + " #shorts" for t in registry.recent_titles(entries)]
    PSYCH_SHIFT[0] = psych_shift(entries, key)
    seed = int(os.environ.get("SEED") or random.SystemRandom().randrange(10**9))
    rng, nrng = random.Random(seed), np.random.default_rng(seed)
    fmt = (os.environ.get("FORMAT") or "auto").strip().lower()
    if fmt not in ("lesson", "quiz"):
        # QUIZ_DAYS (e.g. "Sat,Sun" or "daily") turns the LAST short of the day (6 PM) into a quiz on those days
        days = [x.strip()[:3].lower() for x in (os.environ.get("QUIZ_DAYS") or "").split(",") if x.strip()]
        today = registry.service_day().strftime("%a").lower()
        quiz_slot = (os.environ.get("QUIZ_SLOT") or os.environ.get("SLOTS_PER_DAY") or "2").strip()
        evening = ((os.environ.get("SETUP") or "").strip().lower() == "rotate"
                   and (os.environ.get("SLOT") or "").strip() == quiz_slot)
        fmt = "quiz" if evening and (today in days or "dai" in days or "all" in days) else "lesson"
    quiz = fmt == "quiz"
    tid = (os.environ.get("TRADE") or "").strip()
    if tid:                                           # "Post Trade Recap" button: the owner's real trade
        return make_trade_short(tid, entries, seed, work)
    want = (os.environ.get("SETUP") or "").strip().lower()
    evening_psych = (key is not None and want == "rotate" and not quiz and
                     (os.environ.get("SLOT") or "").strip() == "2" and psych_today())
    if evening_psych or want == "psych":              # Mon/Wed/Fri 6 PM (or the private test button)
        pid = next_psych(entries) or (PSYCH_ORDER[0] if want == "psych" and PSYCH_ORDER else None)
        if pid:
            return make_psych_short(pid, entries, key, seed, avoid, work)
        print("No psychology Short left to post - making the normal setup Short instead.")
        if want == "psych":
            os.environ["SETUP"] = "rotate"
    if key is not None and (os.environ.get("SLOT") or "").strip() == CANDLE_SLOT:
        setup_id, why = next_candle(entries)          # 9 AM: the candlestick pattern series
        if why:
            print(why)
            with open(os.path.join(OUT_DIR, "metadata.json"), "w") as fh:
                json.dump({"duplicate": True, "final": True, "key": key, "message": why}, fh)
            return
        direction = SETUPS[setup_id]["fixed_dir"]
        quiz, fmt = False, "lesson"
    elif key is None and (os.environ.get("GITHUB_EVENT_NAME") or "") == "workflow_dispatch":
        setup_id, direction, why = manual_pick(entries, rng)
        if why:
            print(why)
            with open(os.path.join(OUT_DIR, "metadata.json"), "w") as fh:
                json.dump({"duplicate": True, "key": None, "message": why}, fh)
            return
    else:
        setup_id, direction = pick_setup(rng)
    if SETUPS[setup_id].get("fixed_dir"):          # candlestick patterns have one real direction
        direction = SETUPS[setup_id]["fixed_dir"]
    setup, d = SETUPS[setup_id], DIRS[direction]
    if quiz and not setup.get("quiz", True):
        print("No quiz version of", setup_id, "- making a lesson instead.")
        quiz, fmt = False, "lesson"
    subtitle = setup["subtitle"][0 if direction == "bull" else 1]
    print("Format:", fmt, "| setup:", setup_id, "| direction:", direction)

    if quiz:
        win = rng.random() < float(os.environ.get("QUIZ_WIN_RATE") or 0.6)
        title, seg = quiz_script(rng, setup_id, setup, d, win)
        D, chart_fp, _ = unique_chart(setup, setup_id, direction, seed, entries, fail=not win)
        state_fn = quiz_state(D, win)
    else:
        win = True
        # the channel's own method keeps its exact, checked wording (no AI rewording)
        D, chart_fp, _ = unique_chart(setup, setup_id, direction, seed, entries)   # never the same chart twice
        setup = styled(setup, D)                  # words that match the chart that was drawn
        title, seg = (setup.get("ai", True) and ai_script(setup, d, avoid)) or template_script(rng, setup, d, avoid)
        title = pick_title(rng, setup, d, avoid) or title       # owner's title style (the script stays the same)
        state_fn = lesson_state(D, setup["labels"])
    seg = ai_reword(seg, setup, setup_id, d, quiz)   # owner (Dec 6 2026): fresh commentary on every Short
    seg = add_sign_off(seg, seed)                 # owner (Dec 6 2026): thanks + "check out the channel" at the end
    print("Title:", title)

    durs, audio = make_voice(seg, work)
    out_mp4 = os.path.join(OUT_DIR, "short.mp4")
    render(Canvas(title, subtitle), seg, durs, D, state_fn, audio, out_mp4)

    tags, hashtags = build_tags(setup_id, direction, quiz, title)
    disclaimer = ("Educational content only - not financial advice. Trading involves risk of loss.\n"
                  "The chart is an illustrative example, not a real trade. Script and voice made with AI." +
                  (" Sign-off recorded by ShinobiMaster." if OWN_USED["signoff"] else "") +
                  (" Voice: ShinobiMaster's own voice (AI-cloned)." if any("cloned" in v for v in VOICE_USED) else ""))
    if quiz:
        blurb = "Make your call before the reveal: A = target, B = stop. Comment your answer!"
        body = blurb
    else:
        blurb = seg["hook"]
        body = " ".join(seg[p] for p in PHASES)
    hashline = " ".join(hashtags)
    meta = {
        "title": search_title(title, "quiz" if quiz else _series(setup_id))[:100 - len(" #shorts")].rstrip() + " #shorts",
        "description": (title + "\n\n" + body + "\n\n" + disclaimer + "\n\n" + hashline)[:4900],
        "caption": (title + "\n\n" + blurb + "\n\n" + disclaimer + "\n\n" + hashline)[:2200],
        "tags": tags,
        "tags_text": ", ".join(tags),
        "hashtags": hashline,
        "format": fmt, "setup": setup_id, "direction": direction, "playlist_name": setup.get("playlist"),
        "quiz_answer": ("A" if win else "B") if quiz else None,
        "voice": ", ".join(sorted(VOICE_USED)) or "none",
        "script": ("built-in quiz lines" if quiz else SCRIPT_SOURCE[0]) + COMMENTARY[0],
        "chart_fp": chart_fp,
        "slot": os.environ.get("SLOT") or "manual",
        "key": key,
        "script_hash": hashlib.sha1(" ".join(seg[p] for p in PHASES).encode()).hexdigest()[:16],
        "seed": seed, "seconds": round(sum(durs), 1),
        "tiktok_seconds": None,
        "created_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    if not quiz:
        try:
            tt = make_tiktok_version(setup_id, setup, d, direction, D, subtitle, hashtags, disclaimer, work)
            if tt:
                meta.update(tt)
        except Exception as e:   # the YouTube short is already made; never fail the run over this
            print("TikTok version failed (the YouTube short is fine):", e)
    with open(os.path.join(OUT_DIR, "metadata.json"), "w") as fh:
        json.dump(meta, fh, indent=2)
    shutil.rmtree(work, ignore_errors=True)
    print("Done:", out_mp4, "(" + str(meta["seconds"]) + "s,", fmt, setup_id, direction + ", seed", str(seed) + ")")


if __name__ == "__main__":
    main()
