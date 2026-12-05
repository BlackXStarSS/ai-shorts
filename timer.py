#!/usr/bin/env python3
"""
timer.py - starts each video on time (run by .github/workflows/timer.yml every 15 minutes).

Why: GitHub runs its own schedules "best effort" - on busy days they start 4-8 hours late or are
dropped (Dec 4: the 9 AM Short ran at 4:56 PM). This tiny job (about 10 seconds) runs all day, reads
content/registry.json LIVE and starts the Short or lesson that is due and not posted yet - the same as
clicking "Run workflow", which GitHub starts right away. It uses GitHub's built-in key (no extra
account, token or secret).

Safe to run by hand at any time: it only starts what is due, never anything twice (the video
workflows check the live registry again at the start AND right before they upload).

Daily times (Indianapolis):  9:00 AM candlestick Short (slot3) - 12:00 PM setup Short (slot1)
                             3:00 PM lesson (long)            - 6:00 PM setup Short (slot2)
A day runs from 3 AM to 3 AM, so a video that is late at midnight still counts for its own day.
Every run page shows today's board (posted / waiting / running / problem) with YouTube links.
If a video still isn't posted after 3 tries, the Timer turns RED once that day, so GitHub emails you.
Turn the timer off with a repo Variable  TIMER_ON = 0.
"""
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

import registry

SHORT_WF = "daily-short.yml"
LONG_WF = "daily-long.yml"
MAX_ATTEMPTS = 3            # per slot per day; after that the timer leaves it (and alerts you once)
SHORT_GAP_MIN = 45          # when catching up, keep at least this many minutes between two Shorts
WAIT_MAX_MIN = 14           # if a video is due within this many minutes, wait for it and start it on the dot
NAMES = {"slot3": "9 AM candlestick Short", "slot1": "12 PM Short", "long": "3 PM lesson", "slot2": "6 PM Short"}
BUSY = ("queued", "in_progress", "waiting", "requested", "pending")
OUT = "timer_out"


def api(method, path, body=None):
    url = "https://api.github.com/repos/" + os.environ["GITHUB_REPOSITORY"] + path
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None, headers={
        "Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "ai-shorts-timer"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        return json.loads(raw) if raw else {}


def runs(wf, since_utc):
    q = "?per_page=100&created=" + urllib.parse.quote(">=" + since_utc.strftime("%Y-%m-%dT%H:%M:%SZ"))
    return api("GET", "/actions/workflows/" + wf + "/runs" + q).get("workflow_runs", [])


def ordered():
    return sorted(registry.SLOT_TIMES, key=lambda n: registry.SLOT_TIMES[n])


def due_time(day, name, tz):
    h, m = registry.SLOT_TIMES[name]
    return datetime.datetime(day.year, day.month, day.day, h, m, tzinfo=tz)


def plan(entries, now, day, long_start=""):
    """Which slots are due and not posted, earliest first -> [(name, key)]."""
    out = []
    for name in ordered():
        key = day.strftime("%Y-%m-%d") + "-" + name
        if now < due_time(day, name, now.tzinfo) or registry.already_posted(entries, key):
            continue
        if name == "long" and long_start and day.strftime("%Y-%m-%d") < long_start:
            continue
        out.append((name, key))
    return out


def next_due_seconds(entries, now, day, long_start=""):
    """Seconds until the next video of today that isn't due yet (None if none left today)."""
    best = None
    for name in ordered():
        key = day.strftime("%Y-%m-%d") + "-" + name
        if registry.already_posted(entries, key):
            continue
        if name == "long" and long_start and day.strftime("%Y-%m-%d") < long_start:
            continue
        secs = (due_time(day, name, now.tzinfo) - now).total_seconds()
        if secs > 0 and (best is None or secs < best):
            best = secs
    return best


def _when(iso):
    try:
        return datetime.datetime.fromisoformat(str(iso).replace("Z", "+00:00"))
    except Exception:                                  # noqa: BLE001
        return None


def last_short_minutes(entries, now):
    """Minutes since the newest posted Short (None if none today-ish)."""
    best = None
    for e in entries:
        if e.get("kind", "short") != "short" or not e.get("youtube_id"):
            continue
        t = _when(e.get("date"))
        if t and (best is None or t > best):
            best = t
    if best is None:
        return None
    return (now - best.astimezone(now.tzinfo)).total_seconds() / 60.0


def entry_for(entries, key):
    for e in reversed(entries):
        if e.get("key") == key:
            return e
    return None


def clock(t):
    return t.strftime("%I:%M %p").lstrip("0")


def board(entries, now, day, wf_runs, long_start=""):
    """Markdown table: today's 4 videos and where each one stands."""
    rows = ["| Time | Video | Status |", "|---|---|---|"]
    for name in ordered():
        key = day.strftime("%Y-%m-%d") + "-" + name
        due = due_time(day, name, now.tzinfo)
        e = entry_for(entries, key)
        mine = [r for r in wf_runs.get(LONG_WF if name == "long" else SHORT_WF, [])
                if ("Timer " + key) in (r.get("display_title") or "")]
        if e and e.get("youtube_id"):
            link = ("https://youtu.be/" if name == "long" else "https://youtube.com/shorts/") + e["youtube_id"]
            t = _when(e.get("date"))
            st = "✅ posted" + (" " + clock(t.astimezone(now.tzinfo)) if t else "") + " - " + link
        elif e and e.get("skipped"):
            st = "⏭️ nothing to post today: " + str(e.get("message", ""))[:90]
        elif any(r.get("status") in BUSY for r in mine):
            st = "🔄 running now"
        elif name == "long" and long_start and day.strftime("%Y-%m-%d") < long_start:
            st = "⏸️ lessons start " + long_start
        elif now < due:
            st = "🕒 waiting"
        elif len(mine) >= MAX_ATTEMPTS:
            st = "❌ not posted after " + str(len(mine)) + " tries - [open the last try](" + mine[0].get("html_url", "") + ")"
        elif mine and mine[0].get("conclusion") not in (None, "success"):
            st = "⚠️ last try failed - trying again - [open it](" + mine[0].get("html_url", "") + ")"
        else:
            st = "⏳ due - starts on the next check"
        rows.append("| " + clock(due) + " | " + NAMES[name] + " | " + st + " |")
    return rows


def summary(lines):
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    text = "\n".join(lines)
    print(text)
    if path:
        with open(path, "a") as fh:
            fh.write(text + "\n")


def alert_once(entries, day, problems):
    """Turn this run red once per day (GitHub then emails you). Remembered in the registry."""
    key = day.strftime("%Y-%m-%d") + "-alert"
    if entry_for(entries, key):
        return False
    os.makedirs(OUT, exist_ok=True)
    entry = {"date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
             "key": key, "kind": "alert", "skipped": True, "message": "; ".join(problems)[:300],
             "run": os.environ.get("GITHUB_RUN_NUMBER")}
    registry.commit_entry(entry, "registry: alert " + key, OUT)
    return True


def one_pass(long_start):
    """Reads the live registry and the runs, starts what is due. -> state for the summary."""
    now = registry.local_now()
    day = registry.service_day()
    entries = registry.load()
    day_start = datetime.datetime(day.year, day.month, day.day, registry.DAY_START_HOUR,
                                  tzinfo=now.tzinfo).astimezone(datetime.timezone.utc)
    wf_runs, lines, problems = {}, [], []
    failed = False
    for wf in (SHORT_WF, LONG_WF):
        try:
            wf_runs[wf] = runs(wf, day_start)
        except Exception as e:                         # noqa: BLE001
            wf_runs[wf] = None
            lines.append("- ⚠️ Couldn't read the runs of " + wf + ": " + str(e))
    started = set()
    for name, key in plan(entries, now, day, long_start):
        wf = LONG_WF if name == "long" else SHORT_WF
        recent = wf_runs.get(wf)
        if recent is None or wf in started:
            continue                                   # one at a time per workflow; the next tick does the rest
        if any(r.get("status") in BUSY for r in recent):
            lines.append("- ⏳ " + NAMES[name] + " is due - a " + wf + " run is still busy, next check in 15 minutes")
            started.add(wf)
            continue
        tries = [r for r in recent if ("Timer " + key) in (r.get("display_title") or "")]
        if len(tries) >= MAX_ATTEMPTS:
            problems.append(NAMES[name] + " (" + key + ") not posted after " + str(len(tries)) + " tries")
            continue
        if wf == SHORT_WF:
            gap = last_short_minutes(entries, now)
            if gap is not None and gap < SHORT_GAP_MIN:
                lines.append("- ⏳ " + NAMES[name] + " is due - waiting " + str(int(SHORT_GAP_MIN - gap) + 1) +
                             " more minutes so two Shorts don't post back to back")
                started.add(wf)
                continue
        inputs = ({"lesson": "next", "privacy": "private", "ai": "on", "timer_key": key} if name == "long" else
                  {"setup": "rotate", "direction": "auto", "format": "lesson", "timer_key": key})
        try:
            api("POST", "/actions/workflows/" + wf + "/dispatches",
                {"ref": os.environ.get("GITHUB_REF_NAME") or "main", "inputs": inputs})
            lines.append("- ▶️ Started the " + NAMES[name] + " (" + key + ")" +
                         (" - try " + str(len(tries) + 1) if tries else ""))
            started.add(wf)
            recent.insert(0, {"status": "queued", "display_title": "Timer " + key})
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:300]
            lines.append("- ❌ Couldn't start " + wf + " (HTTP " + str(e.code) + "): " + detail)
            if e.code == 422:
                lines.append("  (422 usually means " + wf + " on GitHub is an older version without the "
                             "'timer_key' input - upload the new one.)")
            failed = True
    return dict(now=now, day=day, entries=entries, wf_runs=wf_runs, lines=lines, problems=problems,
                failed=failed)


def main():
    if (os.environ.get("TIMER_ON") or "1").strip().lower() in ("0", "off", "no", "false"):
        summary(["### ⏸️ Timer is off (repo Variable TIMER_ON = 0)"])
        return 0
    long_start = (os.environ.get("LONG_START") or "").strip()
    st = one_pass(long_start)
    lines = list(st["lines"])
    failed = st["failed"]
    wait = next_due_seconds(st["entries"], st["now"], st["day"], long_start)
    if wait is not None and wait <= WAIT_MAX_MIN * 60:
        # GitHub delivers this job's own 15-minute ticks irregularly; when the next video is close,
        # wait here and start it on the dot instead of hoping the next tick comes on time
        lines.append("- 🕒 The next video was due in " + str(int(wait // 60) + 1) + " min - waited for it")
        print("Waiting", int(wait) + 20, "seconds for the next video...")
        time.sleep(wait + 20)
        st = one_pass(long_start)
        lines += st["lines"]
        failed = failed or st["failed"]
    st["lines"] = lines
    st["failed"] = failed
    return report(st, long_start)


def report(st, long_start):
    now, day, entries, wf_runs = st["now"], st["day"], st["entries"], st["wf_runs"]
    lines, problems, failed = st["lines"], st["problems"], st["failed"]
    title = "### Timer " + now.strftime("%a %b %d, %I:%M %p").replace(" 0", " ")
    board_rows = board(entries, now, day, {k: (v or []) for k, v in wf_runs.items()}, long_start)
    if not lines:
        lines = ["- Nothing to start right now."]
    if problems:
        lines += ["- ❌ " + p + " - open its runs to see why (most often: the weekly YouTube re-login)."
                  for p in problems]
    summary([title, ""] + lines + ["", "**Today (" + day.strftime("%a %b %d").replace(" 0", " ") + ")**", ""] +
            board_rows)
    if problems and alert_once(entries, day, problems):
        print("::error::" + "; ".join(problems) + ". Open the Daily AI Shorts / Long Lessons runs to see why.")
        return 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
