# Long Lessons (Stages 2 and 3) - plain-English guide

This adds **one long lesson video** (about 13-14 minutes, normal widescreen 16:9) next to your daily Shorts.
The first lesson is the **Breakout & Retest Masterclass**.

Nothing about the Shorts changes. The Shorts workflow, `make_short.py`, `upload_youtube.py` and
`registry.py` are untouched.

---

## The new files

| File | What it does |
|---|---|
| `make_long.py` | Writes the lesson (script, voice, animated charts, quiz), then makes the video, thumbnail, subtitles and description. |
| `upload_long.py` | Uploads the lesson to YouTube as **private**, then tries to set the custom thumbnail. |
| `.github/workflows/daily-long.yml` | The "Long Lessons - ShinobiMaster Academy" button on GitHub. |
| `LONG_VIDEOS.md` | This guide. |

---

## How to run it (step by step)

1. Open your repo on GitHub, then click **Actions**.
2. On the left, click **Long Lessons - ShinobiMaster Academy**.
3. Click **Run workflow** (grey button on the right).
4. Leave the choices as they are:
   - **Which lesson**: pick a lesson, e.g. `a01_trading_vs_investing` (or `next`)
   - **Visibility**: `private`
   - **AI**: `on`
5. Click the green **Run workflow** button.
6. Wait. It takes about **20-40 minutes**. A long video is far more work than a Short.
7. When it turns green, click the run. The **Summary** shows the title, length, chapters, and whether the
   script came from the AI or the built-in text.

No new secrets are needed. It uses the same `AI_API_KEY`, `YT_CLIENT_ID`, `YT_CLIENT_SECRET` and
`YT_REFRESH_TOKEN` as the Shorts.

---

## The course (Stage 3)

The lessons follow **ShinobiMaster_Course_Plan.xlsx**: 527 topics. The 411 long-lesson topics are grouped
into **177 lessons**, 10 to 14 minutes each. The lessons live in `lessons_course.py`, and each one has a
course code:

| Track | Codes | Posts on | What it covers |
|---|---|---|---|
| A | A-01 … A-94 | Mon, Wed, Fri | Start Here (from zero), then charts, orders, indicators, futures, order flow, and more |
| B | B-01 … B-58 | Tue, Thu, Sat | Price action, chart patterns, strategies, liquidity, your custom setups |
| C | C-01 … C-25 | Sun | Risk, psychology, backtesting |

A 3 PM run posts the next lesson of that day's track that hasn't been posted yet. If that track has nothing
new ready, it uses another track. If nothing at all is ready, it skips safely.

**Built so far:** 66 lessons, enough for one new lesson every day from Fri Dec 4, 2026 to Thu Feb 4, 2027
(A-01..A-28, B-01..B-28, C-01..C-10). Week 1 lessons are in `lessons_course.py`; the rest are in
`lessons_part_a1..a4.py`, `lessons_part_b1..b4.py` and `lessons_part_c1..c2.py` (they need `lesson_tools.py`).
Pattern charts and big labelled candles are drawn by `patterns.py`; the channel logo is `assets/watermark.png`.

**The 3 PM timer is ON** and starts on the date in the repo variable `LONG_START` (set to 2026-12-04). Before that date the scheduled run skips without posting. Scheduled lessons upload as `private`
unless you add the repo variable `LONG_PRIVACY` = `public`.

New picture types for lessons without charts: **comparison tables** that fill in row by row, and
**flow diagrams** (boxes and arrows) that light up step by step. Each lesson goes into its own playlist
automatically (for example **Start Here: Trading From Zero**).

To test one lesson: **Run workflow**, then pick it under **Which lesson**. Use `next` to get the next
lesson for today's weekday.

---

## Where the video, thumbnail and subtitles are

On the run page, scroll down to **Artifacts** and download **long-…**. Inside it you'll find:

- `long.mp4` - the lesson
- `thumbnail.jpg` - the 1280x720 thumbnail
- `captions.srt` - the subtitles file
- `metadata.json` - the title, description (with chapters) and tags

GitHub keeps these files for 14 days.

---

## Review first, then make it public

Lessons upload as **private**, so only you can see them.

1. Open **YouTube Studio**, then go to **Content** and open the new lesson.
2. Watch it all the way through, or at least skim every chapter.
3. If it's good, set **Visibility** to **Public** and click **Save**.

Once you trust the lessons and want them to go public by themselves:

1. In GitHub, go to **Settings > Secrets and variables > Actions > Variables**.
2. Add a variable named `LONG_PRIVACY` with the value `public`.

The `LONG_PRIVACY` variable only applies to scheduled runs. When you click Run workflow by hand, you pick
the visibility in the menu.

---

## Adding the subtitles (CC) in YouTube Studio (optional)

Subtitles are already **burned into the video**, so everyone sees them. If you also want the CC button
(this can help search a little):

1. In YouTube Studio, open the video and click **Subtitles** on the left.
2. Click **Add language** and choose **English**.
3. Next to Subtitles, click **Add**, then **Upload file**, then **With timing**.
4. Choose `captions.srt` and click **Publish**.

The robot doesn't do this step, because it would need an extra Google permission.

---

## Custom thumbnail: phone verification

YouTube only accepts custom thumbnails from channels that are **phone-verified**.

- If yours isn't verified yet, the run still succeeds. The Summary just says
  "thumbnail not set". In that case:
  1. Go to **youtube.com/verify** and verify with your phone. This is free and takes 2 minutes.
  2. In Studio, open the video, click **Thumbnail > Upload file**, and choose `thumbnail.jpg`.
- After you verify, future lessons get their thumbnail automatically.

---

## The daily 3 PM schedule (off for now)

There is only **one** lesson so far, so the schedule is switched off. Otherwise it would try to post the
same lesson every day.

When several lessons exist:

1. Open `.github/workflows/daily-long.yml`.
2. Remove the `#` in front of `schedule:` and in front of `- cron: "0 20 * * *"`.
   This means 3 PM Indianapolis time in winter, or 4 PM in summer.
3. Each day it posts the next lesson that hasn't been posted yet. It stops by itself when every lesson is
   posted.

---

## Weekly re-login

This is the same as for the Shorts. While the Google app is in "Testing", the YouTube login expires every
7 days. If the Summary says **"YouTube login expired"**:

1. Redo the 2-minute re-login.
2. Update `YT_REFRESH_TOKEN`.
3. Upload the lesson from Artifacts by hand.

---

## Known limits (honest list)

- **Tested here vs on GitHub.** The script length, chapter maths, trading-rule checks and sample frames
  were tested in the build sandbox. The **full video render and the YouTube upload only run on GitHub**,
  because the sandbox has no ffmpeg. Watch the first lesson before making it public.
- **Length depends on the voice speed.** About 2,100 spoken words come out to roughly 13-14 minutes. The
  video is never padded with silence. If a lesson ever comes out under 10 minutes, the Summary warns you.
- **The AI only rewrites the wording.** It never changes facts. If it changes a number, a direction word
  (above or below, long or short), or the length, that chapter keeps the built-in text. The risk maths,
  the quiz and the disclaimer are never rewritten.
- **The charts are illustrative.** They are generated examples, not real market data. The video and the
  description both say so. The $10,000 account in the risk chapter is a round teaching example.
- **One lesson for now.** More lessons can be added to the `LESSONS` list in `make_long.py`. Each lesson
  is just text and chart choices.
- **No TikTok or Instagram** for long videos.
- **Free tools only.** Everything runs free: GitHub Actions on a public repo, the Groq free tier, and the
  free edge-tts voice.
