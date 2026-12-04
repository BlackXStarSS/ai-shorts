#!/usr/bin/env python3
"""
upload_tiktok.py - sends output/short.mp4 to your TikTok INBOX as a draft.

Why drafts: TikTok keeps every post from an unaudited app private, and it doesn't audit apps
that only post to their owner's own account. A draft has no such limit. You open TikTok,
tap the notification, paste the caption, turn on the "AI-generated" label, and post.

Needs these GitHub Secrets: TT_CLIENT_KEY, TT_CLIENT_SECRET, TT_REFRESH_TOKEN
(get them once with get_tiktok_token.py). Recommended: GH_PAT (see secret_store.py)
so a renewed refresh token is saved automatically.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from secret_store import save_secret

API = "https://open.tiktokapis.com"
OUT_DIR = os.environ.get("OUT_DIR", "output")


def call(url, form=None, body=None, token=None):
    headers = {}
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json; charset=UTF-8"
    else:
        data = urllib.parse.urlencode(form or {}).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} from {url}: {e.read().decode(errors='replace')[:400]}")


def main():
    need = ["TT_CLIENT_KEY", "TT_CLIENT_SECRET", "TT_REFRESH_TOKEN"]
    missing = [k for k in need if not os.environ.get(k)]
    if missing:
        print("Skipping TikTok - missing:", ", ".join(missing))
        return

    # 1) access tokens last 24 hours, so get a fresh one every run
    old_rt = os.environ["TT_REFRESH_TOKEN"]
    tok = call(API + "/v2/oauth/token/", form={
        "client_key": os.environ["TT_CLIENT_KEY"],
        "client_secret": os.environ["TT_CLIENT_SECRET"],
        "grant_type": "refresh_token",
        "refresh_token": old_rt,
    })
    access = tok.get("access_token")
    if not access:
        raise RuntimeError("TikTok login refresh failed: " + str(tok.get("error_description") or tok.get("error") or tok)[:300])
    print("::add-mask::" + access)
    new_rt = tok.get("refresh_token")
    if new_rt and new_rt != old_rt:
        print("::add-mask::" + new_rt)
        if not save_secret("TT_REFRESH_TOKEN", new_rt):
            print("::warning::TikTok issued a new refresh token, but it couldn't be saved (GH_PAT not set). "
                  "Add GH_PAT (see README) or run get_tiktok_token.py again if TikTok uploads stop.")

    # 2) start the draft upload
    path = os.path.join(OUT_DIR, "short_tiktok.mp4")      # the over-1-minute version, if it was made
    if not os.path.exists(path):
        path = os.path.join(OUT_DIR, "short.mp4")
    size = os.path.getsize(path)
    if size > 64 * 1024 * 1024:
        raise RuntimeError("Video is over 64 MB - too big for a single-piece upload.")
    init = call(API + "/v2/post/publish/inbox/video/init/", token=access, body={
        "source_info": {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": size, "total_chunk_count": 1}})
    err = init.get("error") or {}
    if err.get("code") != "ok":
        raise RuntimeError("TikTok upload start failed: " + json.dumps(err)[:300])
    upload_url, publish_id = init["data"]["upload_url"], init["data"]["publish_id"]

    # 3) send the file
    with open(path, "rb") as fh:
        video = fh.read()
    put = urllib.request.Request(upload_url, data=video, method="PUT", headers={
        "Content-Range": f"bytes 0-{size - 1}/{size}", "Content-Type": "video/mp4"})
    with urllib.request.urlopen(put, timeout=300) as r:
        if r.status not in (200, 201):
            raise RuntimeError(f"TikTok file upload returned HTTP {r.status}")

    # 4) wait until it lands in the inbox
    for _ in range(24):
        time.sleep(5)
        st = call(API + "/v2/post/publish/status/fetch/", token=access, body={"publish_id": publish_id})
        status = (st.get("data") or {}).get("status")
        if status == "SEND_TO_USER_INBOX":
            print("Sent to your TikTok inbox. Open TikTok, tap the notification, paste the caption, "
                  "turn on the AI-generated label, and post.")
            return
        if status == "FAILED":
            raise RuntimeError("TikTok processing failed: " + str((st.get("data") or {}).get("fail_reason")))
    print("Upload sent - TikTok is still processing it. It should show up in your inbox shortly.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("TikTok upload failed:", e)
        sys.exit(1)
