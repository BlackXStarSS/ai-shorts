# Auto AI Shorts: Price Action Setups ($0)

Every day this repo makes **3** new ~40-second vertical Shorts and **1** long lesson and posts them to
**YouTube**. TikTok and Instagram are switched off. Every service used is free.

| Time (Indianapolis) | Video |
|---|---|
| 9 AM | Candlestick pattern Short (topics 061-176, one a day, in order) |
| 12 PM | Next setup in the rotation |
| 3 PM | Long lesson (see LONG_VIDEOS.md) |
| 6 PM | Next setup in the rotation. Becomes a **quiz** on the days you pick |

**On time:** the **Timer** workflow (`timer.yml` + `timer.py`) checks every 15 minutes and starts
whatever is due - see "How the timing works" below.

**No duplicates:** `registry.py` saves every video to `content/registry.json` in this repo (the
run commits it with GitHub's built-in token). A time slot that already has an upload is skipped, and
recent titles are never reused.

**Rotation of the 12 PM / 6 PM Shorts (16 setups, in order, never the same setup twice in a day):**
`breakout_retest`, `fakeout`, `structure`, `sr_flip`, `sr_bounce`, `trendline`, `trendline_bounce`,
`flag`, `body_close`, `orb`, `two_candle_b`, `impulse`, `sweep`, `chop_filter`, `scaling_8080`,
`two_candle_a` (the two ShinobiMaster Two-Candle versions).
Each time a setup comes back it's shown in the other direction, and each day mixes bullish and bearish.

Setups added from your own charts (they use a **1:1 target with the 80/80 rule**: close 80% at 80%
of the way and move the stop to breakeven):
- `structure`: market structure (HH/HL, LH/LL) and break of structure. Concept video, no quiz
- `sr_bounce`: two-candle support/resistance bounce (rejection close, retrace, stop order entry)
- `trendline_bounce`: two-candle trendline bounce
- `impulse`: impulse breakout with a live-break entry and tight stop
- `body_close`: wick poke (skip) vs full 15-minute body close (take)
- `chop_filter`: clean traffic vs chop
- `scaling_8080`: the 80/80 scaling rule. Concept video, no quiz

## No look-alike charts, no repeats
- **Different chart every time:** each setup keeps its idea, but the filler candles (range, chop, trend,
  follow-through) are re-cut at random, swing lengths change, and the zoom and candle width vary.
  Every level, label and stop stays exactly right. Turn off with Variable `CHART_VARIETY` = `0`.
- **Manual "Run workflow" tests never repeat:** a setup + direction posted in the last 7 days, or
  scheduled in the next 2 days, is skipped with a note on the run page. With direction `auto` it
  picks the direction that hasn't been posted lately; with setup `rotate` it picks the setup that was
  posted longest ago. Scheduled 12 PM / 6 PM Shorts are not changed.

## How the timing works (GitHub's own timer can be hours late)
GitHub runs schedules "best effort": on busy days a scheduled run starts 4-8 hours late or is dropped
(Dec 4: the 9 AM Short ran at 4:56 PM). So:
- **Timer** (`timer.yml`, every 15 minutes, ~10 seconds): reads `content/registry.json` live and starts the
  video that is due and not posted yet - like clicking "Run workflow", which GitHub starts right away.
  When the next video is due within 14 minutes it waits and starts it on the dot. If several are late,
  it starts them one at a time, at least 45 minutes apart for Shorts. No extra account or token.
- **Today's board:** open any Timer run - it lists today's 4 videos: ✅ posted (with the YouTube link),
  🕒 waiting, 🔄 running, ⚠️ retrying, ❌ problem.
- **Never twice:** every video run reads the registry LIVE at the start and again right before uploading,
  so even two runs for the same slot can't post it twice.
- **A day runs from 3 AM to 3 AM**, so a 6 PM Short that starts after midnight still counts for its own day.
  A run that GitHub starts before a video's time skips ("Too early").
- **Alerts:** if a video still isn't posted after 3 tries, the Timer turns **red once that day** and GitHub
  emails you (most often the weekly YouTube re-login is due). The last step of every video run ("Final
  check") also turns red if a video was made but not uploaded, or uploaded but not remembered.
- The old schedules in `daily-short.yml` / `daily-long.yml` stay as backups; they skip when the Timer
  already posted the slot ("⏭️ Skipped" is normal).
- **The safe button:** if something looks late, open Actions → "Timer - starts each video on time" →
  Run workflow. Don't start the Shorts / Lessons workflows by hand (that posts an extra video).
- Turn the Timer off with the repo Variable `TIMER_ON` = `0`.

## Automatic playlists
After each upload, `playlists.py` adds the video to its playlist by name: price-action Shorts and
long lessons go to **Price Action Masterclass**, quizzes to **Trading Practice & Quizzes**. A missing
playlist is created. This needs the YouTube login made with the scope
`https://www.googleapis.com/auth/youtube` (not just `youtube.upload`); with an upload-only login the
run page says "Playlist: skipped" and the video still posts. Turn it off with Variable `AUTO_PLAYLISTS` = `0`.

## TikTok version (switched off)
TikTok is postponed. The code can also make a 60+ second TikTok cut of each lesson, but only if you
add a repo **Variable** named `TIKTOK_VERSION` with the value `1`. Until then it is never made.

## Long lessons (16:9, 10-15 minutes)
See **LONG_VIDEOS.md**. There are 177 course lessons in 3 tracks (Mon/Wed/Fri Start Here & theory,
Tue/Thu/Sat price action, Sun risk), stored in `lessons_course.py`. They are made by a separate workflow, **Long Lessons - ShinobiMaster Academy**,
run by hand for now, and upload as **private** until you review them.

## Two formats
- **Lesson:** an animated chart that draws each step while the voice explains it
  (setup → trigger → entry → stop and target).
- **Quiz:** the chart builds up to the entry, then asks *"A = target or B = stop?"*, counts
  down 3-2-1, and reveals the answer. **Quiz trades win about 60% of the time and lose the
  rest, and losses are shown honestly** ("STOPPED OUT" plus a lesson about why stops matter).
  Change the rate with the `QUIZ_WIN_RATE` variable (0 to 1).

**Turn on quizzes:** add a repo **Variable** named `QUIZ_DAYS`, e.g. `Sat,Sun` or `daily`.
On those days the 6 PM short is a quiz. The 12 PM breakout & retest lesson never changes.

## Files

| File | What it does |
|---|---|
| `make_short.py` | Builds `output/short.mp4` and `output/metadata.json` |
| `upload_youtube.py` | Uploads to YouTube |
| `check_run.py` | Last step of every run: turns the run red (GitHub emails you) if a video wasn't uploaded, or wasn't remembered |
| `patterns.py`, `lessons_*.py`, `lesson_tools.py`, `make_long.py`, `upload_long.py` | The long lessons (see LONG_VIDEOS.md) |
| `upload_tiktok.py` | Sends the video to your TikTok inbox as a draft |
| `upload_instagram.py` | Publishes the video as an Instagram Reel |
| `secret_store.py` | Saves renewed TikTok / Instagram logins back into GitHub Secrets |
| `get_youtube_token.py` / `get_tiktok_token.py` | Run once on your PC to get the logins |
| `.github/workflows/timer.yml`, `timer.py` | The Timer: starts each video on time, shows today's board |
| `.github/workflows/daily-short.yml` | Makes and posts the Shorts (started by the Timer; old schedule = backup) |
| `.github/workflows/daily-long.yml` | Makes and posts the long lesson (started by the Timer; old schedule = backup) |
| `registry.py` | Remembers every video (`content/registry.json`), day and due-time rules |
| `candle_tools.py`, `candle_patterns.py`, `candle_part_*.py` | The 116 candlestick pattern Shorts |

Each platform only runs if its secrets are set. If one platform fails, the others still post.

## Setup

### 1. Put it on GitHub (required)
1. Create a free GitHub account and a new **public** repo. Upload all of these files, keeping
   the `.github/workflows/` folder.
2. Go to **Actions** → **Daily AI Shorts** → **Run workflow**. Use the menus to pick the
   setup, direction and lesson/quiz.
3. Open the finished run. The page shows the title and caption, and the **short-N** artifact
   has the MP4.

### 2. GH_PAT: lets logins renew themselves (needed for TikTok and Instagram)
1. GitHub → your profile → **Settings → Developer settings → Fine-grained tokens → Generate new token**.
2. Repository access: **only this repo**. Permissions: **Secrets → Read and write**. Nothing else.
3. Save it in the repo as the secret `GH_PAT`.
4. Fine-grained tokens have an expiry date you choose. Put a reminder in your calendar to make a new one.

### 3. YouTube
1. In Google Cloud Console, create a project and enable the **YouTube Data API v3**.
2. On the OAuth consent screen, set the app to **External**, add yourself as a test user, then
   set the publishing status to **"In production"**. While it's in "Testing", the login stops after 7 days.
3. Create OAuth credentials of type **Desktop app** and download the file as `client_secret.json`.
4. On your PC run `pip install google-auth-oauthlib`, then `python get_youtube_token.py`.
5. Add the secrets `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.
6. Uploads stay **private** until Google approves your project in its API audit. After approval,
   add a variable `YT_PRIVACY` = `public`.

### 4. TikTok (arrives as a draft, you tap Post)
TikTok keeps every post from an unaudited app private, and it doesn't audit apps that only post
to their owner's account. So this sends each video to your **TikTok inbox as a draft**. You get a
notification; open it, paste the caption from the run page, turn on TikTok's **AI-generated**
label, and post. It takes about 20 seconds per video.
1. On **developers.tiktok.com**, create an app. Add **Login Kit** (Desktop) and the **Content Posting API**.
2. Turn on the scopes `user.info.basic` and `video.upload`.
3. Add this redirect URI exactly: `http://localhost:3455/callback/`
4. While the app is in **Sandbox**, add your TikTok account as a target user. If TikTok asks you
   to submit the app for review before it works, do that. Review can take a while.
5. On your PC run `python get_tiktok_token.py` (no installs needed).
6. Add the secrets `TT_CLIENT_KEY`, `TT_CLIENT_SECRET`, `TT_REFRESH_TOKEN`.

### 5. Instagram Reels (posts by itself)
1. In the Instagram app, switch your account to **Professional** (Creator or Business). It's free.
2. On **developers.facebook.com**, create an app with the **Instagram** use case
   ("Instagram API with Instagram Login"). No Facebook Page is needed.
3. Under app roles, add your Instagram account as an **Instagram tester**, then accept the
   invite in Instagram (Settings → Apps and websites → Tester invites).
4. In the app's Instagram API setup, **generate an access token** for your account with the
   permissions `instagram_business_basic` and `instagram_business_content_publish`.
5. Add it as the secret `IG_ACCESS_TOKEN`. With `GH_PAT` set, it renews itself. Without it,
   the token stops working after 60 days.

How the video gets to Instagram: Instagram downloads videos from a public link. Each run puts
the newest video on a `media` branch of your repo (it only ever holds one video) and gives
Instagram its link. Videos are posted with Instagram's AI-generated label turned on.

### 6. Fresh AI scripts for lessons (free, recommended at 3 a day)
Without this step, lesson scripts are mixed from built-in lines, so titles repeat after a while.
With it, every lesson gets a new title and new wording from a free AI (Groq, no card needed):
1. Go to **console.groq.com**, sign up, then **API Keys → Create API Key**. Copy the key once.
2. In GitHub: **Settings → Secrets and variables → Actions → Secrets → New repository secret**.
   Name `AI_API_KEY`, paste the key. That's all; Groq and the model `openai/gpt-oss-120b` are the defaults.
3. Optional variables to use another free OpenAI-compatible provider: `AI_BASE_URL` and `AI_MODEL`.

Each run page shows **Script: AI (...)** or **Script: built-in lines**. The AI is also told the recent
titles so it doesn't reuse them. If the AI is down, out of free
quota, or writes something that breaks the rules (profit promises, wrong length), the run quietly
uses the built-in lines instead. Quizzes always use built-in lines so the answer matches the chart.

### Other variables (optional)
`CHANNEL_NAME` (text at the bottom of each video), `TTS_VOICE` (edge-tts voice, default
`en-US-AndrewNeural`), `IG_API_VERSION` (default `v27.0`), `QUIZ_WIN_RATE` (default `0.6`).

## Change the times or the rotation
- **Times:** edit the two `cron` lines in `.github/workflows/daily-short.yml` (UTC). If you
  change one, change the same text in the `SLOT:` line too.
- **Rotation order:** edit `ROTATION = [...]` in `make_short.py`. Remove a setup to stop using it.
- **Shorts per day:** add or remove a `cron` line, map it in the `SLOT:` line, and set `SLOTS_PER_DAY`.

## Good to know
- Daily limits are fine for 4 videos a day: YouTube's default API quota allows far more uploads.
- GitHub's own schedules can be hours late - the Timer takes care of that (see above).
- GitHub turns off scheduled workflows on public repos with no activity for 60 days. The daily registry
  saves are commits, so this shouldn't happen - if a workflow ever shows "disabled", click "Enable workflow".
- Every chart is generated example data, not a real trade. The video and captions say so.
- Check each service's free limits and rules from time to time, since they change.
