#!/usr/bin/env python3
"""
timer.py - starts each video on time (run by .github/workflows/timer.yml every 15 minutes).

Why: GitHub runs its own schedules "best effort" - on busy days they start 4-8 hours late or are
dropped. This tiny job (about 10 seconds) runs all day, looks at content/registry.json and starts the
Short or lesson that is due and not posted yet - the same as clicking "Run workflow", which GitHub
starts right away. It uses GitHub's built-in key (no extra account, token or secret).

Safe to run by hand at any time: it only starts what is due, never anything twice
(the video workflows check the registry again before they post).

Daily times (Indianapolis):  9:00 AM candlestick Short (slot3) - 12:00 PM setup Short (slot1)
                             3:00 PM lesson (long)            - 6:00 PM setup Short (slot2)
A day runs from 3 AM to 3 AM, so a video that is late at midnight still counts for its own day.
Turn the timer off with a repo Variable  TIMER_ON = 0.
"""
import datetime
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

import registry

SHORT_WF = "daily-short.yml"
LONG_WF = "daily-long.yml"
MAX_ATTEMPTS = 3            # per slot per day; after that the timer leaves it (the run page shows why)
NAMES = {"slot3": "9 AM candlestick Short", "slot1": "12 PM Short", "long": "3 PM lesson", "slot2": "6 PM Short"}
BUSY = ("queued", "in_progress", "waiting", "requested", "pending")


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


def plan(entries, now, day, long_start=""):
    """Which slots are due and not posted, earliest first -> [(name, key)]."""
    out = []
    for name in sorted(registry.SLOT_TIMES, key=lambda n: registry.SLOT_TIMES[n]):
        key = day.strftime("%Y-%m-%d") + "-" + name
        h, m = registry.SLOT_TIMES[name]
        due = datetime.datetime(day.year, day.month, day.day, h, m, tzinfo=now.tzinfo)
        if now < due or registry.already_posted(entries, key):
            continue
        if name == "long" and long_start and day.strftime("%Y-%m-%d") < long_start:
            continue
        out.append((name, key))
    return out


def summary(lines):
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    text = "\n".join(lines)
    print(text)
    if path:
        with open(path, "a") as fh:
            fh.write(text + "\n")


def main():
    if (os.environ.get("TIMER_ON") or "1").strip().lower() in ("0", "off", "no", "false"):
        summary(["### ⏸️ Timer is off (repo Variable TIMER_ON = 0)"])
        return 0
    now = registry.local_now()
    day = registry.service_day()
    entries = registry.load()
    todo = plan(entries, now, day, (os.environ.get("LONG_START") or "").strip())
    if not todo:
        summary(["### ✅ Nothing due right now (" + now.strftime("%a %I:%M %p").replace(" 0", " ") + ")"])
        return 0
    day_start = datetime.datetime(day.year, day.month, day.day, registry.DAY_START_HOUR,
                                  tzinfo=now.tzinfo).astimezone(datetime.timezone.utc)
    lines, failed, started = [], False, set()
    for name, key in todo:
        wf = LONG_WF if name == "long" else SHORT_WF
        if wf in started:
            continue                                   # one at a time per workflow; the next tick does the rest
        try:
            recent = runs(wf, day_start)
        except Exception as e:                         # noqa: BLE001
            lines.append("- ⚠️ Couldn't read the runs of " + wf + ": " + str(e))
            continue
        if any(r.get("status") in BUSY for r in recent):
            lines.append("- ⏳ " + NAMES[name] + " (" + key + ") is due - a " + wf + " run is still busy, "
                         "next check in 15 minutes")
            started.add(wf)
            continue
        tries = sum(1 for r in recent if ("Timer " + key) in (r.get("display_title") or ""))
        if tries >= MAX_ATTEMPTS:
            lines.append("- ❌ " + NAMES[name] + " (" + key + ") was tried " + str(tries) + " times and still "
                         "isn't posted - open those runs to see why. The timer leaves it for today.")
            continue
        inputs = ({"lesson": "next", "privacy": "private", "ai": "on", "timer_key": key} if name == "long" else
                  {"setup": "rotate", "direction": "auto", "format": "lesson", "timer_key": key})
        try:
            api("POST", "/actions/workflows/" + wf + "/dispatches", {"ref": os.environ.get("GITHUB_REF_NAME") or "main",
                                                                    "inputs": inputs})
            lines.append("- ▶️ Started the " + NAMES[name] + " (" + key + ")" +
                         (" - try " + str(tries + 1) if tries else ""))
            started.add(wf)
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:300]
            lines.append("- ❌ Couldn't start " + wf + " (HTTP " + str(e.code) + "): " + detail)
            if e.code == 422:
                lines.append("  (422 usually means " + wf + " on GitHub is an older version without the "
                             "'timer_key' input - upload the new one.)")
            failed = True
    summary(["### Timer " + now.strftime("%a %b %d, %I:%M %p").replace(" 0", " ")] + lines)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
