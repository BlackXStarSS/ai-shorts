# Audit report - Dec 3, 2026 (evening)

Audited: the repo as downloaded from GitHub (ai-shorts-main.zip, 7:39 PM EST), against the reference copies.

## Checked and OK
- All 33 repo files present; every Python file and both workflows load without errors.
- 66 long lessons load together; **66/66 pass** the lesson kit (structure, 10+ minutes, every chart, table,
  diagram and quiz drawn on several random seeds, chapter cards on screen).
- YouTube limits for every lesson: titles <= 100 characters, descriptions <= 1,615 bytes (limit 5,000),
  tags <= 480 characters (limit 500), no "<" or ">" characters, every chapter >= 13.7 s (YouTube needs 10 s),
  first chapter at 0:00.
- Shorts: all 14 setups x both directions x lesson/quiz build valid charts; built-in titles <= 54 characters,
  descriptions <= 1,037 bytes, <= 14 hashtags, tags <= 479 characters.
- Quiz answer keys match the spoken answers in all 198 questions; beginner intros have no advanced labels.
- Spot-checked facts (market hours, pips, option contract size, daily futures settlement, session overlaps,
  initial balance) and the worked example numbers.
- Schedule simulation (Dec 4-7, including dropped GitHub runs): one Short at each slot and one lesson a day,
  nothing doubled.
- YouTube quota: 100 uploads/day allowance (3 used) + 10,000 units for other calls (about 300 used).

## Fixed in this update
1. Thumbnails: on 33 lessons the title text ran into the chart -> text now shrinks to fit.
2. Lesson header: 3 chapter names touched the lesson title -> they now shrink to fit.
3. Duplicate-post risk: the "uploaded" note was written only at the end of the upload step, and the registry
   save gave up after 3 tries on one kind of error -> the note is written the moment YouTube accepts the
   video; the save retries 6 times on any error and skips entries already saved.
4. Silent failures: a failed upload left the run green -> new last step `check_run.py` turns it red.
5. The registry dropped its oldest entries after 1,000 videos (about 11 months), which would have re-posted
   old lessons -> long-lesson entries are now never dropped.
6. Uploads now remove "<" and ">" (YouTube rejects them), keep descriptions under 5,000 bytes and tags under
   500 characters; Short uploads retry on YouTube 5xx errors.
7. Short titles: " #shorts" could be cut off a long title -> the title is shortened instead.
8. AI Short scripts are rejected (built-in lines used) if they describe the wrong direction for the chart.
9. Small: B-26 lesson got the two newer settings; LONG_START fallback set to 2026-12-04;
   upload_tiktok.py synced (TikTok stays off).

## Not changed (by choice)
- The YouTube login still lasts 7 days (app in Testing); next re-login Tue Dec 8.
- Lesson 1 exists 3 times as private test uploads - delete the spare private copies in YouTube Studio.
