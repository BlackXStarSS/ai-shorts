#!/usr/bin/env python3
"""
check_run.py - the last step of every Short / lesson run. It turns the run RED (and GitHub emails you)
when something important went wrong that the earlier steps only noted quietly:

  - a video was made but did NOT reach YouTube (upload failed, login expired, ...)
  - a video reached YouTube but was NOT saved in content/registry.json
    (then a backup run could post it a second time - check YouTube Studio)

Runs that were skipped on purpose ("this slot/lesson was already posted", "timer starts on ...") stay green.

  python check_run.py short      (folder output/)
  python check_run.py long       (folder output_long/)
"""
import json
import os
import sys


def summary(text):
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a") as fh:
            fh.write("\n" + text + "\n")


def main(kind):
    out = "output_long" if kind == "long" else "output"
    meta_path = os.path.join(out, "metadata.json")
    if not os.path.exists(meta_path):
        print("No video was made - the earlier red step shows why.")
        return 1
    with open(meta_path) as fh:
        meta = json.load(fh)
    if meta.get("duplicate") or meta.get("skipped"):
        print("Skipped on purpose:", meta.get("message", "already posted"))
        return 0
    if not (os.environ.get("YT_REFRESH_TOKEN") or "").strip():
        print("No YouTube login saved - nothing was meant to upload.")
        return 0
    if not os.path.exists(os.path.join(out, "upload.json")):
        msg = ("The video was made but did NOT reach YouTube. Open the **Upload to YouTube** step above to "
               "see why (most often: the weekly re-login is due). The video is in Artifacts below, so you "
               "can upload it by hand. A backup run will also try again later today.")
        print("::error::" + msg.replace("**", ""))
        summary("## ❌ Not uploaded\n" + msg)
        return 1
    if not os.path.exists(os.path.join(out, "registry_saved.json")):
        msg = ("The video IS on YouTube, but it could not be saved in content/registry.json. A backup run "
               "might post it a second time - check YouTube Studio later and delete any copy.")
        print("::error::" + msg)
        summary("## ⚠️ Uploaded but not remembered\n" + msg)
        return 1
    print("All good: uploaded and remembered.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "short"))
