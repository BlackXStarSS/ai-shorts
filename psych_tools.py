"""Psychology & risk Shorts - the format every topic uses (owner, Dec 9 2026).

These Shorts post at 6 PM on Mon / Wed / Fri (repo Variable PSYCH_DAYS, default "Mon,Wed,Fri";
set it to "off" to stop them). They go in the "Risk & Trading Psychology" playlist, strictly in
ORDER, never twice. No market facts that can go out of date - only habits, rules and plain math.

One topic = topic(...):
  pid      "ps_" + short snake name, unique
  name     on-screen topic name, <= 30 characters
  kind     "PSYCHOLOGY" or "RISK RULES" (small label at the top)
  titles   3 YouTube titles, <= 80 characters, searchable pain-point style
           e.g. "Why You Revenge Trade After a Loss (and How to Stop)"
  hook     first spoken line AND the big title card for the first second, <= 60 characters
  beats    3 or 4 (say, card) pairs:
             say  = what the voice says, 1-2 sentences, <= 32 words
             card = the key point shown on screen, <= 30 characters
  outro    one spoken takeaway sentence, <= 22 words (the channel sign-off is added after it)
  picture  ONE of:
             ("equity", [R results])          8-30 trade results in R, e.g. [1, -1, -1, 2, ...]
             ("streak", "WLLWLLLW")           6-20 letters W / L (B = break-even)
             ("bars", [(label, value), ...], unit)   2-6 bars, label <= 12 chars, unit e.g. "%" or "R"
             ("compare", [do items], [dont items])   2-4 items each, <= 20 chars each
             ("checklist", [items])           3-5 items, <= 26 chars each
             ("number", big, caption)         big <= 6 chars (e.g. "1%"), caption <= 28 chars
  tags     3-8 extra YouTube tags (short, lowercase)
Spoken total (hook + beats + outro) should be 70-115 words = about 30-45 seconds.
Rules: no hype, no promises of profit, no made-up statistics about traders ("90% of traders lose"),
plain math is fine (a 50% loss needs a 100% gain to get back). Speak to the viewer as "you".
"""
import re

PLAYLIST = "Risk & Trading Psychology"
PICTURES = ("equity", "streak", "bars", "compare", "checklist", "number")


def topic(pid, name, kind, titles, hook, beats, outro, picture, tags=()):
    return dict(pid=pid, name=name, kind=kind, titles=list(titles), hook=hook,
                beats=[tuple(b) for b in beats], outro=outro, picture=tuple(picture), tags=list(tags))


def words(t):
    return len(re.findall(r"[A-Za-z0-9%$']+", t))


def check(tp):
    """Problems with one topic (empty list = OK)."""
    bad = []
    if not re.fullmatch(r"ps_[a-z0-9_]+", tp["pid"]):
        bad.append("pid must look like ps_name")
    if len(tp["name"]) > 30:
        bad.append("name > 30 chars")
    if tp["kind"] not in ("PSYCHOLOGY", "RISK RULES"):
        bad.append("kind must be PSYCHOLOGY or RISK RULES")
    if len(tp["titles"]) != 3 or any(len(x) > 80 for x in tp["titles"]):
        bad.append("need 3 titles <= 80 chars")
    if len(tp["hook"]) > 60:
        bad.append("hook > 60 chars")
    if not 3 <= len(tp["beats"]) <= 4:
        bad.append("need 3-4 beats")
    for s, c in tp["beats"]:
        if words(s) > 32:
            bad.append("beat say > 32 words: " + s[:40])
        if len(c) > 30:
            bad.append("card > 30 chars: " + c)
    if words(tp["outro"]) > 22:
        bad.append("outro > 22 words")
    total = words(tp["hook"]) + sum(words(s) for s, _ in tp["beats"]) + words(tp["outro"])
    if not 70 <= total <= 115:
        bad.append("spoken words %d (need 70-115)" % total)
    p = tp["picture"]
    if not p or p[0] not in PICTURES:
        bad.append("picture kind must be one of " + ", ".join(PICTURES))
    elif p[0] == "equity" and not (len(p) == 2 and 8 <= len(p[1]) <= 30 and all(isinstance(v, (int, float)) for v in p[1])):
        bad.append("equity needs 8-30 numbers")
    elif p[0] == "streak" and not (len(p) == 2 and re.fullmatch(r"[WLB]{6,20}", p[1])):
        bad.append("streak needs 6-20 letters W/L/B")
    elif p[0] == "bars" and not (len(p) == 3 and 2 <= len(p[1]) <= 6 and all(len(a) <= 12 for a, _ in p[1])):
        bad.append("bars needs 2-6 (label<=12, value) + unit")
    elif p[0] == "compare" and not (len(p) == 3 and all(2 <= len(x) <= 4 for x in p[1:]) and
                                    all(len(i) <= 20 for x in p[1:] for i in x)):
        bad.append("compare needs 2-4 items each, <= 20 chars")
    elif p[0] == "checklist" and not (len(p) == 2 and 3 <= len(p[1]) <= 5 and all(len(i) <= 26 for i in p[1])):
        bad.append("checklist needs 3-5 items <= 26 chars")
    elif p[0] == "number" and not (len(p) == 3 and len(p[1]) <= 6 and len(p[2]) <= 28):
        bad.append("number needs big <= 6 chars + caption <= 28")
    if not 3 <= len(tp["tags"]) <= 8:
        bad.append("need 3-8 tags")
    if re.search(r"\b\d{1,3}\s?% of (traders|people|retail)", " ".join([tp["hook"], tp["outro"]] + [s for s, _ in tp["beats"]]), re.I):
        bad.append("no statistics about traders")
    return bad


def check_all(topics):
    out, seen = {}, set()
    for tp in topics:
        b = check(tp)
        if tp["pid"] in seen:
            b.append("duplicate pid")
        seen.add(tp["pid"])
        if b:
            out[tp["pid"]] = b
    return out
