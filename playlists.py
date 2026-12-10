"""
playlists.py - puts each uploaded video into the right YouTube playlist automatically.

Finds playlists by NAME on your channel (no ids to copy). If one doesn't exist yet it is
created (public, with a description). If anything goes wrong the video stays uploaded and the
run page just shows a note.

Needs the wider YouTube permission  https://www.googleapis.com/auth/youtube
in the login (YT_REFRESH_TOKEN). With an upload-only login it skips and says so.
Turn it off with a repo Variable  AUTO_PLAYLISTS = 0.
"""
import os
import time

DISCLAIMER = " Educational content only, not financial advice."
PLAYLISTS = {
    "Price Action Masterclass": "Support and resistance, breakouts, retests, trendlines, flags, liquidity "
                                "sweeps and market structure, one setup at a time." + DISCLAIMER,
    "Trading Practice & Quizzes": "Test yourself: target or stop? Quick chart quizzes to practice what "
                                  "you've learned." + DISCLAIMER,
    "Start Here: Trading From Zero": "New to trading? Start here. Short, simple lessons on how markets, "
                                     "charts and risk work, in order." + DISCLAIMER,
    "Candlestick Patterns": "Single, two and three-candle patterns, explained in context." + DISCLAIMER,
    "Chart Pattern Strategies": "Chart patterns as complete trade plans: wait for the breakout and the retest, "
                                "a stop beyond the pattern, and the measured-move target. Illustrative examples - "
                                "backtest before you trade." + DISCLAIMER,
    "Commodities Trading": "Gold, silver, copper, crude oil, natural gas, grains, softs and livestock: what "
                           "moves them, the EIA and USDA reports, the COT report, contango and seasonality. "
                           "Example prices are illustrative - check the exchange's current specs." + DISCLAIMER,
    "Stock Indices Trading": "The S&P 500, Nasdaq-100, Dow and Russell 2000: how they are built, index ETFs and "
                             "futures, the open and close, earnings season, the VIX, breadth and sector rotation. "
                             "Illustrative examples only." + DISCLAIMER,
    "Forex Trading: Beginner to Advanced": "Forex from zero to advanced: pairs, pips, lots, leverage rules, "
                                           "sessions, swaps, central banks, news days, correlations, risk and a "
                                           "full trading plan. Example prices are illustrative - check your "
                                           "broker and regulator." + DISCLAIMER,
    "Indicators & Tools": "Moving averages, VWAP, RSI, MACD, ATR, Bollinger Bands and more, with their "
                          "limits." + DISCLAIMER,
    "Futures Trading": "How futures work: contracts, tick values, margin, sessions and position sizing. "
                       "Always check current exchange specifications." + DISCLAIMER,
    "Smart Money & Order Flow": "Liquidity, fair value gaps, order blocks, volume profile and order flow, "
                                "with their limits." + DISCLAIMER,
    "Risk & Trading Psychology": "Position sizing, R multiples, loss limits, drawdowns and the trading "
                                 "mindset." + DISCLAIMER,
    "Markets Beyond the Chart": "Intermarket analysis, sentiment, seasonality, macro and fundamentals." + DISCLAIMER,
    "ShinobiMaster Real Trades": "Real trades taken by ShinobiMaster on the 15-minute chart: the chart, the entry, stop "
                                 "and target, and the result - wins and losses. One trade proves nothing; these show "
                                 "how the plan is followed." + DISCLAIMER,
    "Pro Lab: Backtesting & Algo": "Backtesting, statistics, biases, Pine Script and automated trading "
                                   "systems." + DISCLAIMER,
    "Advanced Methods: Harmonics, Elliott & Wyckoff": "Harmonic patterns, Elliott Wave, Wyckoff and "
                                                      "alternative charts." + DISCLAIMER,
    "Options & Pro Strategies": "Options income, volatility, hedging and pairs trading, explained "
                                "carefully." + DISCLAIMER,
    "ShinobiMaster Breakout Method": "The channel's own breakout method on the 15-minute chart. Mark a key level (a "
                                     "support or resistance touched at least once, the range high/low, or a zone), "
                                     "check that the 4-hour, 1-hour, 30-minute and 15-minute trends all agree, then "
                                     "trade the breakout with the 25% body rule. Two trades: Stop A (Strong breakout) "
                                     "and Stop B (Break & Retest), with a 2:1 target. Not independently backtested - "
                                     "test it on past charts first." + DISCLAIMER,
}

# which playlist(s) each video goes into
METHOD = "ShinobiMaster Breakout Method"
SHORT_BY_SETUP = {"two_candle_a": [METHOD, "Price Action Masterclass"],   # the channel's own method
                  "two_candle_b": [METHOD, "Price Action Masterclass"]}   # everything else -> default
SHORT_DEFAULT = ["Price Action Masterclass"]
QUIZ = ["Trading Practice & Quizzes"]
LONG_BY_LESSON = {"breakout_retest_masterclass": ["Price Action Masterclass"]}
LONG_DEFAULT = ["Price Action Masterclass"]


def targets(meta, kind):
    if kind == "long":
        if meta.get("playlist_name"):            # set per lesson in make_long.py / lessons_course.py
            return [meta["playlist_name"]]
        return LONG_BY_LESSON.get(meta.get("lesson") or meta.get("lesson_id"), LONG_DEFAULT)
    if meta.get("format") == "quiz":
        return QUIZ + ([METHOD] if meta.get("setup") in SHORT_BY_SETUP else [])
    if meta.get("playlist_name"):                # e.g. the candlestick pattern series
        return [meta["playlist_name"]]
    return SHORT_BY_SETUP.get(meta.get("setup"), SHORT_DEFAULT)


def _find_or_create(yt, title, cache):
    if title in cache:
        return cache[title]
    page = None
    while True:
        res = yt.playlists().list(part="snippet", mine=True, maxResults=50, pageToken=page).execute()
        for it in res.get("items", []):
            cache.setdefault(it["snippet"]["title"].strip(), it["id"])
        page = res.get("nextPageToken")
        if not page:
            break
    if title in cache:
        return cache[title]
    made = yt.playlists().insert(part="snippet,status", body={
        "snippet": {"title": title, "description": PLAYLISTS.get(title, DISCLAIMER.strip())},
        "status": {"privacyStatus": "public"},
    }).execute()
    cache[title] = made["id"]
    print("Created playlist:", title)
    return made["id"]


def _insert(yt, pid, video_id):
    """Adds the video to the playlist. A playlist that was JUST created often isn't ready for a few
    seconds (YouTube answers 'playlist not found'), and YouTube sometimes hiccups - so it retries."""
    last = None
    for attempt in range(6):
        try:
            yt.playlistItems().insert(part="snippet", body={
                "snippet": {"playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": video_id}}
            }).execute()
            return
        except Exception as e:                      # noqa: BLE001
            last = e
            msg = str(e).lower()
            if "insufficient" in msg or "scope" in msg or "forbidden" in msg:
                raise                                   # a permission problem won't fix itself
            print("Playlist add attempt", attempt + 1, "of 6 failed:", str(e)[:160])
            time.sleep(min(30, 3 * 2 ** attempt))
    raise last


def add(yt, video_id, meta, kind="short"):
    """Returns a short plain-English result line for the run page."""
    if (os.environ.get("AUTO_PLAYLISTS") or "1").strip().lower() in ("0", "no", "false", "off"):
        return "off (AUTO_PLAYLISTS = 0)"
    names = targets(meta, kind)
    cache, done = {}, []
    try:
        for name in names:
            pid = _find_or_create(yt, name, cache)
            _insert(yt, pid, video_id)
            done.append(name)
        return "added to " + ", ".join(done)
    except Exception as e:
        msg = str(e)
        if "insufficient" in msg.lower() or "scope" in msg.lower() or "403" in msg:
            return ("skipped - the YouTube login only has upload permission. Redo the re-login with the "
                    "scope https://www.googleapis.com/auth/youtube to turn this on.")
        return "skipped - " + msg[:180]
