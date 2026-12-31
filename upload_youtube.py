#!/usr/bin/env python3
"""
upload_youtube.py - uploads output/short.mp4 to YouTube using output/metadata.json.

Needs these environment variables (stored as GitHub Secrets):
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN   (get them in the browser with the Google OAuth Playground,
   or with get_youtube_token.py)
Optional:
  YT_PRIVACY = private | unlisted | public   (default: private)

Writes output/upload.json (video id, link, visibility) for registry.py.
Skips the upload when make_short.py marked the time slot as already posted.
Then adds the video to its playlist (playlists.py), if the login allows it.
"""
import json
import os
import sys

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

import time

from googleapiclient.errors import HttpError

import playlists
import registry

OUT_DIR = os.environ.get("OUT_DIR", "output")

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


def main():
    need = ["YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"]
    missing = [k for k in need if not os.environ.get(k)]
    if missing:
        print("Skipping YouTube upload - missing:", ", ".join(missing))
        return
    with open(os.path.join(OUT_DIR, "metadata.json")) as fh:
        meta = json.load(fh)
    if meta.get("duplicate"):
        print("Already posted for this time slot - upload skipped.")
        return
    if registry.posted_now(meta.get("key")):
        # another run posted this slot while this one was making its video - never post it twice
        meta["duplicate"] = True
        meta["message"] = ("Another run posted " + str(meta.get("key")) + " a moment ago - this copy was NOT "
                           "uploaded, so nothing is posted twice.")
        with open(os.path.join(OUT_DIR, "metadata.json"), "w") as fh:
            json.dump(meta, fh, indent=2)
        print(meta["message"])
        summary("## ⏭️ Skipped: " + meta["message"])
        return

    # strip spaces, line breaks and stray quote marks that sneak in when pasting secrets
    def clean(name):
        return os.environ[name].strip().strip('"').strip("'").strip()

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
    body = {
        "snippet": {
            "title": safe_text(meta["title"], max_chars=100),
            "description": safe_text(add_site_link(meta["description"]), max_bytes=4900),
            "tags": safe_tags(meta.get("tags", [])),
            "categoryId": "27",  # Education
        },
        "status": {
            "privacyStatus": (os.environ.get("YT_PRIVACY") or "private").strip().lower(),
            "selfDeclaredMadeForKids": False,
            "containsSyntheticMedia": False,  # non-realistic chart drawing; AI use is stated in the description
        },
    }
    media = MediaFileUpload(os.path.join(OUT_DIR, "short.mp4"), mimetype="video/mp4",
                            chunksize=8 * 1024 * 1024, resumable=True)
    request = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    response, tries = None, 0
    while response is None:
        try:
            _, response = request.next_chunk()
            tries = 0
        except HttpError as e:
            if e.resp.status in (500, 502, 503, 504) and tries < 5:
                tries += 1
                print("YouTube hiccup (" + str(e.resp.status) + "), retrying in", 5 * tries, "s")
                time.sleep(5 * tries)
                continue
            raise
    url = "https://youtube.com/shorts/" + response["id"]
    status = (response.get("status") or {}).get("privacyStatus") or body["status"]["privacyStatus"]
    print("Uploaded:", url, "(" + status + ")")
    record = {"youtube_id": response["id"], "url": url, "privacy": status}
    with open(os.path.join(OUT_DIR, "upload.json"), "w") as fh:     # saved at once, so nothing can lose it
        json.dump(record, fh)
    pl = playlists.add(yt, response["id"], meta, "short")
    print("Playlist:", pl)
    record["playlist"] = pl
    with open(os.path.join(OUT_DIR, "upload.json"), "w") as fh:
        json.dump(record, fh)
    if status == "public":
        note = "Open the link in a private/incognito window to check it plays for everyone."
    else:
        note = ("Uploaded as " + status + ". To post it publicly, set the YT_PRIVACY variable to public, "
                "or upload the video from Artifacts below in YouTube Studio yourself.")
    summary("## ✅ Uploaded to YouTube (" + status + ")\n" + url + "\n\n" + note +
            "\n\n**Playlist:** " + pl.replace("`", "'"))


def summary(text):
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a") as fh:
            fh.write("\n" + text + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        msg = str(e)
        if "invalid_grant" in msg or "expired" in msg.lower() or "revoked" in msg.lower():
            # Normal while the Google app is in "Testing": the login lasts 7 days.
            print("::error::YouTube login expired. Redo the weekly 2-minute re-login "
                  "(OAuth Playground) and update the YT_REFRESH_TOKEN secret.")
            summary("## ⚠️ YouTube login expired - video NOT uploaded\n"
                    "This happens every 7 days. Redo the 2-minute re-login in the OAuth Playground "
                    "and paste the new refresh token into the **YT_REFRESH_TOKEN** secret. "
                    "The video is still in Artifacts below, so you can upload it by hand.")
        else:
            print("YouTube upload failed:", e)
            summary("## ⚠️ YouTube upload failed\n`" + msg[:300].replace("`", "'") + "`")
        sys.exit(1)
