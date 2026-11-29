#!/usr/bin/env python3
"""
get_tiktok_token.py - run ONCE on your own computer to get your TikTok login for the workflow.

Before running:
  In your app on developers.tiktok.com, add Login Kit (Desktop) and the Content Posting API,
  and register this exact redirect URI:   http://localhost:3455/callback/
  Turn on the video.upload scope (and user.info.basic).
  While the app is in Sandbox, add your TikTok account as a target user.

Run:  python get_tiktok_token.py      (no extra installs needed)
A browser opens -> log in to TikTok -> allow access -> copy the 3 printed values
into your GitHub repo as Secrets. Never commit them to the repo.
"""
import getpass
import hashlib
import http.server
import json
import secrets
import urllib.parse
import urllib.request
import webbrowser

PORT = 3455
REDIRECT = f"http://localhost:{PORT}/callback/"
SCOPES = "user.info.basic,video.upload"

client_key = input("TikTok client key: ").strip()
client_secret = getpass.getpass("TikTok client secret (hidden): ").strip()

verifier = secrets.token_urlsafe(64)[:96]                       # PKCE, regenerated every run
challenge = hashlib.sha256(verifier.encode()).hexdigest()       # TikTok desktop wants HEX SHA256
state = secrets.token_urlsafe(16)
auth_url = "https://www.tiktok.com/v2/auth/authorize/?" + urllib.parse.urlencode({
    "client_key": client_key, "scope": SCOPES, "response_type": "code", "redirect_uri": REDIRECT,
    "state": state, "code_challenge": challenge, "code_challenge_method": "S256"})

result = {}


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        if "code" in q or "error" in q:
            result.update({k: v[0] for k, v in q.items()})
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(b"<h2>Done - you can close this tab and go back to the terminal.</h2>")

    def log_message(self, *args):
        pass


server = http.server.HTTPServer(("localhost", PORT), Handler)
print("\nOpening TikTok in your browser. If it doesn't open, paste this link:\n" + auth_url + "\n")
webbrowser.open(auth_url)
while not result:
    server.handle_request()

if "error" in result:
    raise SystemExit("TikTok said: " + result.get("error_description", result["error"]))
if result.get("state") != state:
    raise SystemExit("Security check failed (state mismatch). Run the script again.")

body = urllib.parse.urlencode({
    "client_key": client_key, "client_secret": client_secret, "code": result["code"],
    "grant_type": "authorization_code", "redirect_uri": REDIRECT, "code_verifier": verifier}).encode()
req = urllib.request.Request("https://open.tiktokapis.com/v2/oauth/token/", data=body,
                             headers={"Content-Type": "application/x-www-form-urlencoded"})
with urllib.request.urlopen(req, timeout=60) as r:
    tok = json.load(r)
if not tok.get("refresh_token"):
    raise SystemExit("No token returned: " + str(tok)[:300])

print("\nAdd these as GitHub Secrets (repo Settings -> Secrets and variables -> Actions):\n")
print("TT_CLIENT_KEY     =", client_key)
print("TT_CLIENT_SECRET  = (the client secret you typed in)")
print("TT_REFRESH_TOKEN  =", tok["refresh_token"])
print("\nGranted scopes:", tok.get("scope"))
