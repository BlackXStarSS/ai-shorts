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
KEEP = 1000          # newest entries kept (the file stays well under GitHub's 1 MB limit)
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
    token = os.environ.get("GITHUB_TOKEN") or ""
    repo = os.environ.get("GITHUB_REPOSITORY") or ""
    if not token or not repo:
        print("Not running on GitHub - registry not saved.")
        return
    url = "https://api.github.com/repos/" + repo + "/contents/" + PATH
    for attempt in range(3):
        try:
            try:
                cur = _api("GET", url, token)
                entries = json.loads(base64.b64decode(cur["content"]).decode() or "[]")
                sha = cur["sha"]
            except urllib.error.HTTPError as e:
                if e.code != 404:
                    raise
                entries, sha = [], None
            entries = (entries + [entry])[-KEEP:]
            body = {"message": "registry: " + str(entry["setup"]) + " " + str(entry["key"] or "manual") + " [skip ci]",
                    "content": base64.b64encode(json.dumps(entries, indent=1).encode()).decode(),
                    "committer": {"name": "github-actions", "email": "github-actions@users.noreply.github.com"}}
            if sha:
                body["sha"] = sha
            _api("PUT", url, token, body)
            print("Saved to the registry (" + str(len(entries)) + " videos remembered).")
            return
        except urllib.error.HTTPError as e:
            print("Registry save attempt", attempt + 1, "failed: HTTP", e.code)
            time.sleep(3)
    print("::warning::Could not save the registry this time. The video is fine.")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "save":
        save()
    else:
        print(__doc__)
