# Auto AI Shorts: Price Action Setups ($0)

Every day this repo makes **2** new ~40-second vertical shorts that teach price-action setups,
and posts them to **YouTube Shorts, TikTok and Instagram Reels**. Every service used is free.

| Time (Indianapolis, winter) | Short |
|---|---|
| 12 PM | **Range Breakout & Retest**, every day. Alternates bullish / bearish day to day |
| 6 PM | **Rotating setup**, a different one each day. Becomes a **quiz** on the days you pick |

**Rotation (one per day, repeats every 6 days):** `fakeout`, `sr_flip`, `trendline`, `flag`,
`orb`, `sweep`. Each time a setup comes back, it's shown in the other direction.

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
| `upload_tiktok.py` | Sends the video to your TikTok inbox as a draft |
| `upload_instagram.py` | Publishes the video as an Instagram Reel |
| `secret_store.py` | Saves renewed TikTok / Instagram logins back into GitHub Secrets |
| `get_youtube_token.py` / `get_tiktok_token.py` | Run once on your PC to get the logins |
| `.github/workflows/daily-short.yml` | The twice-daily timer (GitHub Actions) |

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

### 6. (Optional) Fresh AI scripts for lessons
Without this step, lesson scripts are mixed from built-in lines. For new wording every time,
use any **OpenAI-compatible API with a free tier**: secret `AI_API_KEY`, variables
`AI_BASE_URL` and `AI_MODEL`. Quizzes always use the built-in lines, so the answer always
matches the chart. If the AI call fails, the built-in lines are used.

### Other variables (optional)
`CHANNEL_NAME` (text at the bottom of each video), `TTS_VOICE` (edge-tts voice, default
`en-US-GuyNeural`), `IG_API_VERSION` (default `v27.0`), `QUIZ_WIN_RATE` (default `0.6`).

## Change the times or the rotation
- **Times:** edit the two `cron` lines in `.github/workflows/daily-short.yml` (UTC). If you
  change `0 17 * * *`, change the same text in the `SETUP:` line too.
- **Rotation order:** edit `ROTATION = [...]` in `make_short.py`. Remove a setup to stop using it.

## Good to know
- Daily limits are fine for 2 videos: YouTube's default API quota, about 15 TikTok uploads per
  account, and 100 Instagram posts per 24 hours.
- GitHub may start a scheduled run a few minutes late.
- GitHub turns off scheduled workflows on public repos with no activity for 60 days. Make a small commit now and then.
- Every chart is generated example data, not a real trade. The video and captions say so.
- Check each service's free limits and rules from time to time, since they change.
