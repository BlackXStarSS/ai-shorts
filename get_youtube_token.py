#!/usr/bin/env python3
"""
get_youtube_token.py - run ONCE on your own computer to get a YouTube refresh token.

1. Put the OAuth "Desktop app" client file from Google Cloud next to this script
   and name it client_secret.json
2. pip install google-auth-oauthlib
3. python get_youtube_token.py
4. A browser opens -> sign in with the channel's Google account -> allow access
5. Copy the 3 printed values into your GitHub repo as Secrets.
Never commit client_secret.json or these values to the repo.
"""
import json

from google_auth_oauthlib.flow import InstalledAppFlow

flow = InstalledAppFlow.from_client_secrets_file(
    "client_secret.json", scopes=["https://www.googleapis.com/auth/youtube.upload"])
creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")

with open("client_secret.json") as fh:
    info = json.load(fh).get("installed", {})
print("\nAdd these as GitHub Secrets:\n")
print("YT_CLIENT_ID     =", info.get("client_id", creds.client_id))
print("YT_CLIENT_SECRET =", info.get("client_secret", creds.client_secret))
print("YT_REFRESH_TOKEN =", creds.refresh_token)
