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


def load(path=PATH):
    try:
        with open(path) as fh:
            data = json.load(fh)
        return data if isinstance(data, list) else []
    except Exception:
        return []


def local_now():
    """Time in the channel's home time zone (Indianapolis). GitHub's clock is UTC; a backup run at
    00:37 UTC is still 'today' at 7:37 PM in Indianapolis, so days are counted in local time."""
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo(os.environ.get("CHANNEL_TZ") or "America/Indiana/Indianapolis"))
    except Exception:                               # noqa: BLE001  - no time-zone data: use EST
        return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-5)))


def slot_key():
    """'2026-12-03-slot1' for scheduled runs; None for manual runs (those are never blocked)."""
    if (os.environ.get("GITHUB_EVENT_NAME") or "") != "schedule":
        return None
    day = local_now().strftime("%Y-%m-%d")
    return day + "-slot" + (os.environ.get("SLOT") or "1")


def already_posted(entries, key):
    return bool(key) and any(e.get("key") == key and e.get("youtube_id") for e in entries)


def recent_titles(entries, n=120):
    return [e.get("title", "") for e in entries[-n:] if e.get("title")]


def _api(method, url, token, body=None):
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None, headers={
        "Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "ai-shorts-registry"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def trim(entries):
    """Keeps every long-lesson entry (the lesson schedule depends on them) and the newest KEEP others."""
    longs = [e for e in entries if e.get("kind") == "long"]
    others = [e for e in entries if e.get("kind") != "long"][-KEEP:]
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
        "youtube_id": up.get("youtube_id"), "privacy": up.get("privacy"),
        "run": os.environ.get("GITHUB_RUN_NUMBER"),
    }
    commit_entry(entry, "registry: " + str(entry["setup"]) + " " + str(entry["key"] or "manual"), OUT_DIR)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "save":
        save()
    else:
        print(__doc__)
