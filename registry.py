#!/usr/bin/env python3
"""
registry.py - remembers every video the workflow made, so nothing is posted twice.

The list lives in this repo as content/registry.json. The workflow adds one line per video
using GitHub's built-in token (no extra secret needed), so it survives between runs.

  python registry.py save     # called by the workflow after the upload step
"""
import base64
import datetime
import json
import os
import sys
import time
import urllib.error
import urllib.request

PATH = "content/registry.json"
KEEP = 1000          # newest SHORT entries kept; long lessons are never dropped (so none is ever re-posted)
OUT_DIR = os.environ.get("OUT_DIR", "output")
# When each video is due, in Indianapolis time. A "day" runs from 3 AM to 3 AM, so a run that GitHub
# starts late (after midnight) still counts for the day it belongs to - nothing shifts to the next day.
SLOT_TIMES = {"slot3": (9, 0), "slot1": (12, 0), "long": (15, 0), "slot2": (18, 0)}
DAY_START_HOUR = 3
KEY_RE = r"^\d{4}-\d{2}-\d{2}-(slot[123]|long)$"


def load(path=PATH):
    """The list of posted videos. On GitHub it is read LIVE through the API (with the run's built-in
    key), not from the run's own copy of the repo: a run that waited in the queue would otherwise see
    an old list and could post a video a second time. Falls back to the file if the API can't be read."""
    live = load_live()
    if live is not None:
        return live
    return load_file(path)


def load_file(path=PATH):
    try:
        with open(path) as fh:
            data = json.load(fh)
        return data if isinstance(data, list) else []
    except Exception:
        return []


def load_live():
    """content/registry.json as it is on GitHub right now -> list, or None when it can't be read."""
    token = os.environ.get("GITHUB_TOKEN") or ""
    repo = os.environ.get("GITHUB_REPOSITORY") or ""
    if not token or not repo:
        return None
    url = "https://api.github.com/repos/" + repo + "/contents/" + PATH
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={
                "Authorization": "Bearer " + token, "Accept": "application/vnd.github.raw+json",
                "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "ai-shorts-registry"})
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read().decode() or "[]"
            data = json.loads(raw)
            return data if isinstance(data, list) else []
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return []                         # no video remembered yet
            print("Live registry read failed (HTTP " + str(e.code) + "), attempt", attempt + 1)
        except Exception as e:                      # noqa: BLE001 - network hiccup
            print("Live registry read failed:", e, "- attempt", attempt + 1)
        time.sleep(3 * (attempt + 1))
    print("::warning::Could not read the live registry - using the copy in this run.")
    return None


def posted_now(key):
    """Last check right before an upload: was this slot posted by another run in the meantime?"""
    if not key:
        return False
    live = load_live()
    return bool(live) and already_posted(live, key)


def local_now():
    """Time in the channel's home time zone (Indianapolis). GitHub's clock is UTC; a backup run at
    00:37 UTC is still 'today' at 7:37 PM in Indianapolis, so days are counted in local time."""
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo(os.environ.get("CHANNEL_TZ") or "America/Indiana/Indianapolis"))
    except Exception:                               # noqa: BLE001  - no time-zone data: use EST
        return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5)))


def timer_key():
    """The key passed by the Timer workflow (e.g. '2026-12-05-slot3'), or '' for other runs."""
    import re
    k = (os.environ.get("TIMER_KEY") or "").strip()
    return k if re.match(KEY_RE, k) else ""


def scheduled():
    """True for runs started by a timer (GitHub's own schedule or the Timer workflow)."""
    return (os.environ.get("GITHUB_EVENT_NAME") or "") == "schedule" or bool(timer_key())


def service_day():
    """The channel day this run belongs to. Days start at 3 AM Indianapolis time."""
    k = timer_key()
    if k:
        return datetime.date.fromisoformat(k[:10])
    return (local_now() - datetime.timedelta(hours=DAY_START_HOUR)).date()


def due_at(name, day=None):
    """When slot 'slot1' / 'slot2' / 'slot3' / 'long' of a day is due (time-zone aware)."""
    day = day or service_day()
    h, m = SLOT_TIMES[name]
    return datetime.datetime(day.year, day.month, day.day, h, m, tzinfo=local_now().tzinfo)


def is_due(name):
    return local_now() >= due_at(name)


def _apply_timer_key():
    """A Timer run names its slot in TIMER_KEY; make SLOT match it, so every script agrees."""
    k = timer_key()
    if k and k.endswith(("slot1", "slot2", "slot3")):
        os.environ["SLOT"] = k[-1]


_apply_timer_key()


def slot_key():
    """'2026-12-03-slot1' for scheduled runs; None for manual runs (those are never blocked)."""
    if not scheduled():
        return None
    k = timer_key()
    if k:
        return k
    return service_day().strftime("%Y-%m-%d") + "-slot" + (os.environ.get("SLOT") or "1")


def long_key():
    """'2026-12-03-long' for scheduled lesson runs; None for manual runs."""
    if not scheduled():
        return None
    k = timer_key()
    if k:
        return k
    return service_day().strftime("%Y-%m-%d") + "-long"


def already_posted(entries, key):
    """True when this slot already has a video - or was closed on purpose (nothing to post that day)."""
    return bool(key) and any(e.get("key") == key and (e.get("youtube_id") or e.get("skipped")) for e in entries)


def record_skip(key, message, out_dir):
    """Closes a slot that has nothing to post today (e.g. the series is finished), so the Timer
    doesn't keep trying every 15 minutes. Only for scheduled runs."""
    if not key:
        return False
    entry = {"date": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
             "key": key, "kind": "skip", "skipped": True, "message": message,
             "run": os.environ.get("GITHUB_RUN_NUMBER")}
    return commit_entry(entry, "registry: closed " + key + " (nothing to post)", out_dir)


def recent_titles(entries, n=120):
    return [e.get("title", "") for e in entries[-n:] if e.get("title")]


def _api(method, url, token, body=None):
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None, headers={
        "Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "ai-shorts-registry"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


SERIES_PREFIXES = ("cp_", "ps_", "sp_", "tr_")     # series Shorts that must never repeat (candle, psychology, strategy, trades)


def trim(entries):
    """Keeps every long-lesson entry and every series-Short entry (the schedules depend on them, so nothing
    is ever posted twice) and the newest KEEP others."""
    def kept(e):
        return e.get("kind") == "long" or str(e.get("setup") or "").startswith(SERIES_PREFIXES)
    longs = [e for e in entries if kept(e)]
    others = [e for e in entries if not kept(e)][-KEEP:]
    keep = {id(e) for e in longs + others}
    return [e for e in entries if id(e) in keep]


def commit_entry(entry, message, out_dir):
    """Adds one entry to content/registry.json through the GitHub API. Retries with a fresh copy on
    every attempt (another run may have saved in between). Writes <out_dir>/registry_saved.json on
    success, which the last workflow step checks. Returns True/False - never raises."""
    token = os.environ.get("GITHUB_TOKEN") or ""
    repo = os.environ.get("GITHUB_REPOSITORY") or ""
    if not token or not repo:
        print("Not running on GitHub - registry not saved.")
        return False
    url = "https://api.github.com/repos/" + repo + "/contents/" + PATH
    for attempt in range(6):
        try:
            try:
                cur = _api("GET", url, token)
                entries = json.loads(base64.b64decode(cur["content"]).decode() or "[]")
                sha = cur["sha"]
            except urllib.error.HTTPError as e:
                if e.code != 404:
                    raise
                entries, sha = [], None
            if entry.get("youtube_id") and any(e.get("youtube_id") == entry["youtube_id"] for e in entries):
                print("Already in the registry.")
            else:
                entries = trim(entries + [entry])
                body = {"message": message + " [skip ci]",
                        "content": base64.b64encode(json.dumps(entries, indent=1).encode()).decode(),
                        "committer": {"name": "github-actions", "email": "github-actions@users.noreply.github.com"}}
                if sha:
                    body["sha"] = sha
                _api("PUT", url, token, body)
                print("Saved to the registry (" + str(len(entries)) + " videos remembered).")
            with open(os.path.join(out_dir, "registry_saved.json"), "w") as fh:
                json.dump({"saved": True, "key": entry.get("key"), "youtube_id": entry.get("youtube_id")}, fh)
            return True
        except Exception as e:                      # noqa: BLE001 - network hiccups, conflicts, rate limits
            code = getattr(e, "code", "")
            print("Registry save attempt", attempt + 1, "of 6 failed:", code or e)
            time.sleep(min(60, 5 * 2 ** attempt))
    print("::error::Could not save the registry. If the video was uploaded, a backup run might post it "
          "again - check YouTube Studio.")
    return False


def save():
    meta_path = os.path.join(OUT_DIR, "metadata.json")
    if not os.path.exists(meta_path):
        print("No video was made - nothing to remember.")
        return
    with open(meta_path) as fh:
        meta = json.load(fh)
    if meta.get("duplicate"):
        if meta.get("final") and meta.get("key"):
            record_skip(meta["key"], meta.get("message", "nothing to post"), OUT_DIR)
        else:
            print("This slot was already posted - nothing new to remember.")
        return
    up = {}
    up_path = os.path.join(OUT_DIR, "upload.json")
    if os.path.exists(up_path):
        with open(up_path) as fh:
            up = json.load(fh)
    entry = {
        "date": meta.get("created_utc"), "key": meta.get("key"), "slot": meta.get("slot"),
        "kind": "short", "setup": meta.get("setup"), "direction": meta.get("direction"),
        "format": meta.get("format"), "title": meta.get("title"), "script": meta.get("script"),
        "script_hash": meta.get("script_hash"), "seed": meta.get("seed"), "seconds": meta.get("seconds"),
        "chart_fp": meta.get("chart_fp"),          # so no later upload uses the same chart
        "youtube_id": up.get("youtube_id"), "privacy": up.get("privacy"),
        "run": os.environ.get("GITHUB_RUN_NUMBER"),
    }
    commit_entry(entry, "registry: " + str(entry["setup"]) + " " + str(entry["key"] or "manual"), OUT_DIR)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "save":
        save()
    else:
        print(__doc__)
