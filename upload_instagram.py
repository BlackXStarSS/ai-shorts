#!/usr/bin/env python3
"""
upload_instagram.py - publishes output/short.mp4 as an Instagram Reel.

Uses the free "Instagram API with Instagram Login" (no Facebook Page needed).
Instagram downloads the video from a public link, so the workflow first puts the video
on a 'media' branch of this (public) repo and passes the link in IG_VIDEO_URL.

Needs: GitHub Secret IG_ACCESS_TOKEN (a long-lived Instagram token from the Meta app dashboard).
Recommended: GH_PAT (see secret_store.py) so the token renews itself before its 60 days run out.
Optional variable: IG_API_VERSION (default v27.0)
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from secret_store import save_secret

VER = (os.environ.get("IG_API_VERSION") or "v27.0").strip()
BASE = "https://graph.instagram.com/" + VER
OUT_DIR = os.environ.get("OUT_DIR", "output")


def call(method, url, params):
    data = urllib.parse.urlencode(params)
    if method == "GET":
        req = urllib.request.Request(url + "?" + data)
    else:
        req = urllib.request.Request(url, data=data.encode(), method="POST",
                                     headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read().decode(errors='replace')[:400]}")


def main():
    token = os.environ.get("IG_ACCESS_TOKEN")
    if not token:
        print("Skipping Instagram - IG_ACCESS_TOKEN not set.")
        return
    video_url = os.environ.get("IG_VIDEO_URL")
    if not video_url:
        raise RuntimeError("IG_VIDEO_URL is missing - the 'public link' step must run first.")

    # renew the 60-day token (only useful if it can be saved)
    if os.environ.get("GH_PAT"):
        try:
            new = call("GET", "https://graph.instagram.com/refresh_access_token",
                       {"grant_type": "ig_refresh_token", "access_token": token}).get("access_token")
            if new and new != token:
                print("::add-mask::" + new)
                if save_secret("IG_ACCESS_TOKEN", new):
                    token = new
        except Exception as e:  # e.g. token is less than 24 hours old - fine, keep using it
            print("Token renewal skipped:", e)

    with open(os.path.join(OUT_DIR, "metadata.json")) as fh:
        meta = json.load(fh)
    me = call("GET", BASE + "/me", {"fields": "user_id,username", "access_token": token})
    uid = me.get("user_id") or me.get("id")
    print("Posting to Instagram account:", me.get("username"))

    c = call("POST", BASE + f"/{uid}/media", {
        "media_type": "REELS", "video_url": video_url, "caption": meta["caption"][:2200],
        "share_to_feed": "true", "is_ai_generated": "true", "access_token": token})
    cid = c["id"]

    for _ in range(12):  # Meta suggests checking about once a minute; we check every 30 s, up to 6 min
        time.sleep(30)
        st = call("GET", BASE + f"/{cid}", {"fields": "status_code,status", "access_token": token})
        code = st.get("status_code")
        if code == "FINISHED":
            break
        if code in ("ERROR", "EXPIRED"):
            raise RuntimeError("Instagram could not process the video: " + str(st.get("status")))
    else:
        raise RuntimeError("Instagram is still processing after 6 minutes - try again later.")

    pub = call("POST", BASE + f"/{uid}/media_publish", {"creation_id": cid, "access_token": token})
    print("Published Reel, media id", pub.get("id"))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Instagram upload failed:", e)
        sys.exit(1)
