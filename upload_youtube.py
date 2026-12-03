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

import playlists

OUT_DIR = os.environ.get("OUT_DIR", "output")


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
            "title": meta["title"][:100],
            "description": meta["description"][:4900],
            "tags": meta.get("tags", []),
            "categoryId": "27",  # Education
        },
        "status": {
            "privacyStatus": (os.environ.get("YT_PRIVACY") or "private").strip().lower(),
            "selfDeclaredMadeForKids": False,
            "containsSyntheticMedia": False,  # non-realistic chart drawing; AI use is stated in the description
        },
    }
    media = MediaFileUpload(os.path.join(OUT_DIR, "short.mp4"), mimetype="video/mp4",
                            chunksize=-1, resumable=True)
    request = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        _, response = request.next_chunk()
    url = "https://youtube.com/shorts/" + response["id"]
    status = (response.get("status") or {}).get("privacyStatus") or body["status"]["privacyStatus"]
    print("Uploaded:", url, "(" + status + ")")
    pl = playlists.add(yt, response["id"], meta, "short")
    print("Playlist:", pl)
    with open(os.path.join(OUT_DIR, "upload.json"), "w") as fh:
        json.dump({"youtube_id": response["id"], "url": url, "privacy": status, "playlist": pl}, fh)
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
