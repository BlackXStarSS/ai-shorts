# Audit report: ShinobiMaster AI Shorts (Stage 1)

Date: December 2, 2026. Scope: every file in the repo, the GitHub Actions workflow, and how the
channel is set up. "Tested" below means checked offline here (syntax, logic, simulated rotation,
mocked AI replies). A full video render and a live upload are only tested by running on GitHub.

## What works (confirmed by real runs on GitHub)
| Area | Status |
|---|---|
| Video maker (`make_short.py`) | Working. 14 setups, bullish and bearish, lessons and quizzes |
| Natural voice | Working (edge-tts, Andrew). Offline natural backup voice (Piper) |
| Free AI scripts | Working (Groq, `openai/gpt-oss-120b`), with built-in lines as backup |
| YouTube upload | Working, public, to ShinobiMaster. Title, description, tags, Education category |
| Workflow | Working. Node 24 building blocks, no warnings |
| TikTok / Instagram | Present but switched off (no keys), as the master plan asks |

## Problems found and what Stage 1 did about them
| # | Problem | Severity | Fix in Stage 1 |
|---|---|---|---|
| 1 | No memory between runs: a re-run of a scheduled slot would post a second copy | High | **Fixed.** `registry.py` + `content/registry.json` remember every video; a slot that already has an upload is skipped |
| 2 | Titles repeat over time (built-in lines are a small set) | Medium | **Fixed.** The last 120 titles are remembered; the AI is told not to reuse them and repeats are rejected; built-in titles skip recent ones |
| 3 | YouTube login expires every 7 days (Google app in "Testing") | High (uploads stop) | **Blocked.** Publishing needs a home page and privacy policy on a domain you own; Google rejects plain `github.io` addresses. The two pages are ready in `site/`. Until then: weekly re-login |
| 4 | 3 Shorts a day vs the plan's 2 Shorts + long video | Low | **Fixed.** 2 Shorts a day (12 PM, 6 PM). 3 PM kept free for the long lesson |
| 5 | TikTok version code would turn on with the next `make_short.py` | Low | **Fixed.** Off by default; only made when variable `TIKTOK_VERSION` = `1` |
| 6 | Captions are timed by text length, not real word timing | Low | Open. Planned for the long-video engine (real word timings from the voice) |
| 7 | README out of date (Desktop-app login, old voice, old schedule) | Low | Partly fixed (schedule, registry, AI). Login section still describes the original method; the method actually used is the OAuth Playground |
| 8 | GitHub may skip or delay scheduled runs | Low | Known GitHub behaviour. Duplicate protection makes manual re-runs safe |
| 9 | All Shorts share one look | Monetization risk | Open (your choice to keep it). Revisit once long videos exist |

## Security check
- No keys, tokens or passwords are stored in any file. All live in GitHub Secrets.
- The registry stores titles, setups and YouTube video ids only, never secrets.
- The registry is saved with GitHub's built-in token, which only works inside this repo's runs.
- Keys shown in earlier screenshots were replaced (Groq key, Google client secret).

## Costs
$0. GitHub Actions (public repo), Groq free tier (~1,000 requests a day for this model), edge-tts,
YouTube Data API (default quota). Nothing paid is used.

## Next: Stage 2
Long-form engine (16:9, 10-15 minutes, scenes, chapters, captions) and a private demo:
"Breakout & Retest Masterclass".
