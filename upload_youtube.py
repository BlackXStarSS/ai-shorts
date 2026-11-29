#!/usr/bin/env python3
"""
upload_youtube.py - uploads output/short.mp4 to YouTube using output/metadata.json.

Needs these environment variables (stored as GitHub Secrets):
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN   (get them once with get_youtube_token.py)
Optional:
  YT_PRIVACY = private | unlisted | public   (default: private)

Note: until Google approves your API project in an audit, uploads from it
stay PRIVATE no matter what YT_PRIVACY says.
"""
import json
import os
import sys

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

OUT_DIR = os.environ.get("OUT_DIR", "output")


def main():
    need = ["YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"]
    missing = [k for k in need if not os.environ.get(k)]
    if missing:
        print("Skipping YouTube upload - missing:", ", ".join(missing))
        return
    with open(os.path.join(OUT_DIR, "metadata.json")) as fh:
        meta = json.load(fh)

    creds = Credentials(
        None,
        refresh_token=os.environ["YT_REFRESH_TOKEN"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=os.environ["YT_CLIENT_ID"],
        client_secret=os.environ["YT_CLIENT_SECRET"],
        scopes=["https://www.googleapis.com/auth/youtube.upload"],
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
            "privacyStatus": os.environ.get("YT_PRIVACY") or "private",
            "selfDeclaredMadeForKids": False,
            "containsSyntheticMedia": True,  # AI voice + AI script disclosure
        },
    }
    media = MediaFileUpload(os.path.join(OUT_DIR, "short.mp4"), mimetype="video/mp4",
                            chunksize=-1, resumable=True)
    request = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        _, response = request.next_chunk()
    print("Uploaded: https://youtube.com/shorts/" + response["id"])


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("YouTube upload failed:", e)
        sys.exit(1)
