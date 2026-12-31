#!/usr/bin/env python3
"""
upload_long.py - uploads output_long/long.mp4 (a normal 16:9 lesson, not a Short) to YouTube,
then tries to set output_long/thumbnail.jpg as the custom thumbnail.

Uses the same secrets as the Shorts:  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
Optional:  LONG_PRIVACY = private | unlisted | public   (default: private - review it first!)

Writes output_long/upload.json (video id, link, visibility, thumbnail result) for the registry.
Captions are burned into the video; captions.srt is in the run's Artifacts. A captions-track upload
is NOT attempted (it needs an extra Google permission).
"""
import json
import os
import sys
import time

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

import playlists
import registry

LONG_OUT = os.environ.get("LONG_OUT", "output_long")

SITE_LINE = "Free full lessons, charts and quizzes: https://shinobimasters.com"


def add_site_link(desc):
    """Puts the website link right under the first line of every description (once)."""
    desc = str(desc or "")
    if "shinobimasters.com" in desc:
        return desc
    first, _, rest = desc.partition("\n")
    return first + "\n\n" + SITE_LINE + ("\n\n" + rest.lstrip("\n") if rest.strip() else "")


def safe_text(text, max_bytes=None, max_chars=None):
    """YouTube rejects < and > in titles, descriptions and tags, limits titles to 100 characters and
    descriptions to 5,000 BYTES (letters like • or é take 2-3 bytes). This keeps every upload valid."""
    t = str(text or "").replace("<", " ").replace(">", " ")
    t = "\n".join(" ".join(line.split(" ")).replace("  ", " ") for line in t.split("\n"))
    while "  " in t:
        t = t.replace("  ", " ")
    if max_chars is not None:
        t = t[:max_chars]
    if max_bytes is not None:
        while len(t.encode("utf-8")) > max_bytes:
            t = t[:-50] if len(t) > 50 else t[:-1]
    return t.strip()


def safe_tags(tags):
    out, total = [], 0
    for tag in tags or []:
        tag = safe_text(tag).replace(",", " ").strip()
        if not tag:
            continue
        cost = len(tag) + (2 if " " in tag else 0) + (1 if out else 0)
        if total + cost > 490:                 # YouTube's limit is 500 characters in total
            break
        out.append(tag)
        total += cost
    return out


def clean(name):
    # strip spaces, line breaks and stray quote marks that sneak in when pasting secrets
    return os.environ[name].strip().strip('"').strip("'").strip()


def summary(text):
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a") as fh:
            fh.write("\n" + text + "\n")


def main():
    need = ["YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"]
    missing = [k for k in need if not os.environ.get(k)]
    if missing:
        print("Skipping YouTube upload - missing:", ", ".join(missing))
        return
    mp = os.path.join(LONG_OUT, "metadata.json")
    if not os.path.exists(mp):
        print("No lesson was made - nothing to upload.")
        return
    with open(mp) as fh:
        meta = json.load(fh)
    if meta.get("skipped") or meta.get("duplicate"):
        print("Nothing new to upload:", meta.get("message", "skipped"))
        return
    if registry.posted_now(meta.get("key")):
        # another run posted today's lesson while this one was rendering - never post it twice
        meta["skipped"] = True
        meta["message"] = ("Another run posted " + str(meta.get("key")) + " a moment ago - this copy was NOT "
                           "uploaded, so nothing is posted twice.")
        with open(mp, "w") as fh:
            json.dump(meta, fh, indent=2)
        print(meta["message"])
        summary("## ⏭️ Skipped: " + meta["message"])
        return
    video = os.path.join(LONG_OUT, "long.mp4")
    if not os.path.exists(video):
        raise RuntimeError("output_long/long.mp4 is missing - the make step did not finish.")

    client_id = clean("YT_CLIENT_ID")
    if not client_id.endswith(".apps.googleusercontent.com"):
        raise RuntimeError("YT_CLIENT_ID doesn't look like a Client ID - it should end with "
                           ".apps.googleusercontent.com (check you didn't paste the secret there).")
    creds = Credentials(
        None,
        refresh_token=clean("YT_REFRESH_TOKEN"),
        token_uri="https://oauth2.googleapis.com/token",
        client_id=client_id,
        client_secret=clean("YT_CLIENT_SECRET"),
        scopes=None,   # use whatever the login allows (upload-only or the wider youtube permission)
    )
    yt = build("youtube", "v3", credentials=creds, cache_discovery=False)
    privacy = (os.environ.get("LONG_PRIVACY") or "private").strip().lower()
    if privacy not in ("private", "unlisted", "public"):
        privacy = "private"
    if meta.get("facts_stale") and privacy != "private":
        print("Facts check is too old - uploading as private for a review.")
        privacy = "private"
    body = {
        "snippet": {
            "title": safe_text(meta["title"], max_chars=100),
            "description": safe_text(add_site_link(meta["description"]), max_bytes=4900),
            "tags": safe_tags(meta.get("tags", [])),
            "categoryId": "27",  # Education
            "defaultLanguage": "en",
            "defaultAudioLanguage": "en",
        },
        "status": {
            "privacyStatus": privacy,
            "selfDeclaredMadeForKids": False,
            "containsSyntheticMedia": False,  # non-realistic chart drawing; AI use is stated in the description
        },
    }
    # big file: send it in 16 MB pieces and retry a piece if YouTube has a hiccup
    media = MediaFileUpload(video, mimetype="video/mp4", chunksize=16 * 1024 * 1024, resumable=True)
    request = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    response, tries = None, 0
    while response is None:
        try:
            st, response = request.next_chunk()
            if st:
                print("Uploading...", int(st.progress() * 100), "%")
            tries = 0
        except HttpError as e:
            if e.resp.status in (500, 502, 503, 504) and tries < 5:
                tries += 1
                print("YouTube hiccup (" + str(e.resp.status) + "), retrying in", 5 * tries, "s")
                time.sleep(5 * tries)
                continue
            raise
    vid = response["id"]
    url = "https://www.youtube.com/watch?v=" + vid
    status = (response.get("status") or {}).get("privacyStatus") or privacy
    print("Uploaded:", url, "(" + status + ")")
    with open(os.path.join(LONG_OUT, "upload.json"), "w") as fh:   # saved at once, so nothing can lose it
        json.dump({"youtube_id": vid, "url": url, "privacy": status}, fh)

    # custom thumbnail - only works once the channel is phone-verified, so never fail the run on it
    thumb = os.path.join(LONG_OUT, "thumbnail.jpg")
    thumb_result = "not tried (no thumbnail.jpg)"
    if os.path.exists(thumb):
        try:
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(thumb, mimetype="image/jpeg")).execute()
            thumb_result = "custom thumbnail set"
        except Exception as e:
            msg = str(e)
            if "forbidden" in msg.lower() or "403" in msg or "permission" in msg.lower():
                thumb_result = ("not set - YouTube only allows custom thumbnails after the channel is "
                                "phone-verified (youtube.com/verify). Upload thumbnail.jpg from Artifacts "
                                "in YouTube Studio by hand.")
            else:
                thumb_result = "not set - " + msg[:200]
    print("Thumbnail:", thumb_result)

    pl = playlists.add(yt, vid, meta, "long")
    print("Playlist:", pl)
    with open(os.path.join(LONG_OUT, "upload.json"), "w") as fh:
        json.dump({"youtube_id": vid, "url": url, "privacy": status, "thumbnail": thumb_result,
                   "playlist": pl}, fh)
    if meta.get("facts_stale"):
        note = ("**Held as private:** " + meta.get("facts_note", "") + " Ask for a fact re-check, then set it to "
                "Public in YouTube Studio.")
    elif status == "public":
        note = "Open the link in a private/incognito window to check it plays for everyone."
    else:
        note = ("Uploaded as **" + status + "** so you can review it first. Watch it in YouTube Studio, "
                "then click Visibility > Public. When you trust the lessons, set the LONG_PRIVACY variable "
                "to public.")
    summary("## ✅ Lesson uploaded to YouTube (" + status + ")\n" + url + "\n\n" + note +
            "\n\n**Thumbnail:** " + thumb_result.replace("`", "'") +
            "\n\n**Playlist:** " + pl.replace("`", "'") +
            "\n\n**Subtitles:** burned into the video. For a separate CC track, add captions.srt from "
            "Artifacts in YouTube Studio > Subtitles.")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        msg = str(e)
        if "invalid_grant" in msg or "expired" in msg.lower() or "revoked" in msg.lower():
            # Normal while the Google app is in "Testing": the login lasts 7 days.
            print("::error::YouTube login expired. Redo the weekly 2-minute re-login "
                  "(OAuth Playground) and update the YT_REFRESH_TOKEN secret.")
            summary("## ⚠️ YouTube login expired - lesson NOT uploaded\n"
                    "This happens every 7 days. Redo the 2-minute re-login in the OAuth Playground "
                    "and paste the new refresh token into the **YT_REFRESH_TOKEN** secret. "
                    "The lesson is still in Artifacts below, so you can upload it by hand.")
        else:
            print("YouTube upload failed:", e)
            summary("## ⚠️ YouTube upload failed\n`" + msg[:300].replace("`", "'") + "`")
        sys.exit(1)
