"""
secret_store.py - lets the workflow save a renewed login token back into GitHub Secrets.

TikTok and Instagram logins renew themselves. To keep the renewed token, the workflow
needs a GitHub token that is allowed to update secrets:
  GitHub -> Settings -> Developer settings -> Fine-grained tokens -> Generate new token
  Repository access: only this repo.  Permissions: Secrets = Read and write.
  Save it in this repo as the secret GH_PAT.
Without GH_PAT, the renewed token can't be saved.
"""
import os
import shutil
import subprocess


def save_secret(name, value):
    pat = os.environ.get("GH_PAT")
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not pat or not repo or not shutil.which("gh"):
        return False
    env = dict(os.environ, GH_TOKEN=pat)
    # the value goes in on stdin, so it never shows up in the command line or logs
    r = subprocess.run(["gh", "secret", "set", name, "--repo", repo], input=value, text=True,
                       env=env, capture_output=True)
    if r.returncode != 0:
        print("::warning::Could not save " + name + ": " + r.stderr.strip()[:200])
        return False
    print("Saved the renewed " + name + " to GitHub Secrets.")
    return True
