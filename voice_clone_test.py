"""Voice clone TEST (Chatterbox, MIT licence). Never uploads anything.
Reads my_voice/sample.* (about 1 minute of the owner reading), speaks two test scripts
in that voice, saves the audio and prints how long it took.
Daily Shorts / lessons are NOT changed by this file."""
import glob, os, re, subprocess, sys, time

OUT = "output_voice_test"
os.makedirs(OUT, exist_ok=True)

SHORT_TEXT = ("Most traders buy every touch of a level. Don't. Wait for a small zone of two or three candles. "
              "Mark the highest wick and the lowest wick. That's your range. Now wait for a candle to close "
              "outside it with at least a quarter of its body. That's the breakout. Your stop goes a few ticks "
              "past the wick, and your target is one to one. Thanks for watching. Check out the channel for more.")

LESSON_TEXT = ("Welcome back. In this chapter we look at where the stop goes, and why it matters more than the entry. "
               "A stop is not a guess. It is the price that proves your idea wrong. If price reaches that level, "
               "the setup has failed, and you want to be out with a small, planned loss. Place it too close, and "
               "normal noise takes you out of a good trade. Place it too far, and one loss wipes out several wins. "
               "On our example, the breakout candle's low is at twenty five thousand and ten. We add a small "
               "buffer of three to five ticks, so the stop sits just under it. Now the risk is defined before we "
               "ever click buy. Write that number down. If you can't name your stop, you don't have a trade yet.")


def find_sample():
    for p in sorted(glob.glob("my_voice/sample.*")):
        if p.lower().endswith((".m4a", ".mp3", ".wav", ".ogg", ".aac", ".flac")):
            return p
    return None


def to_wav(src):
    dst = os.path.join(OUT, "reference.wav")
    # mono 24 kHz, loudness levelled, max 30 s is plenty for cloning
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-t", "30", "-ac", "1", "-ar", "24000",
                    "-af", "silenceremove=start_periods=1:start_threshold=-45dB,loudnorm", dst], check=True)
    return dst


def sentences(text, max_chars=220):
    parts, cur = [], ""
    for s in re.split(r"(?<=[.!?])\s+", text.strip()):
        if len(cur) + len(s) + 1 > max_chars and cur:
            parts.append(cur); cur = s
        else:
            cur = (cur + " " + s).strip()
    if cur:
        parts.append(cur)
    return parts


def speak(model, ref, text, name):
    import torch, torchaudio
    t0 = time.time()
    pieces = []
    pause = torch.zeros(1, int(model.sr * 0.25))
    for s in sentences(text):
        wav = model.generate(s, audio_prompt_path=ref)
        pieces += [wav.cpu(), pause]
    audio = torch.cat(pieces, dim=1)
    path = os.path.join(OUT, name + ".wav")
    torchaudio.save(path, audio, model.sr)
    secs = audio.shape[1] / model.sr
    took = time.time() - t0
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-b:a", "128k", path[:-4] + ".mp3"], check=False)
    return secs, took


def main():
    sample = find_sample()
    if not sample:
        print("::error::No my_voice/sample file found. Upload about 1 minute of you reading as my_voice/sample.m4a")
        sys.exit(1)
    ref = to_wav(sample)
    t0 = time.time()
    from chatterbox.tts import ChatterboxTTS
    model = ChatterboxTTS.from_pretrained(device="cpu")
    load = time.time() - t0
    a_len, a_took = speak(model, ref, SHORT_TEXT, "test_short")
    b_len, b_took = speak(model, ref, LESSON_TEXT, "test_lesson_chapter")
    speed = b_took / max(b_len, 1)                    # seconds of work per second of speech
    lesson_min = 12 * 60 * speed / 60                 # a 12-minute lesson
    report = [
        "## Voice clone test (Chatterbox) - nothing was uploaded",
        "",
        f"- Model load: {load/60:.1f} min",
        f"- Short script: {a_len:.0f} s of speech took {a_took/60:.1f} min",
        f"- Lesson chapter: {b_len:.0f} s of speech took {b_took/60:.1f} min",
        f"- Speed: {speed:.1f} s of work per 1 s of speech",
        f"- A 12-minute lesson would take about **{lesson_min:.0f} min** (limit is 120)",
        f"- A Short would take about **{a_took/60 + load/60:.0f} min**",
        "",
        "Download **voice-test** below (Artifacts) and listen to test_short.mp3 and test_lesson_chapter.mp3.",
    ]
    print("\n".join(report))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
            f.write("\n".join(report) + "\n")


if __name__ == "__main__":
    main()
