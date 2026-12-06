"""lessons_part_a16.py - A-87 to A-90 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

ADVANCED = "Advanced Methods: Harmonics, Elliott & Wyckoff"


# ---------------------------------------------------------------- example price maps
# Every narrated number is an EXAMPLE number, also written in a fixed=True card / table / flow.
def _ey(price):
    """Elliott example charts: price 100 -> y 0.10, price 160 -> y 0.76."""
    return round(0.10 + (price - 100) * 0.011, 4)


# 100 -> 120 (wave 1) -> 110 (2) -> 150 (3) -> 138 (4) -> 160 (5) -> 145 (A) -> 153 (B) -> 135 (C)
_EW_PATH = [[0, _ey(104)], [2, _ey(100)], [7, _ey(120)], [10, _ey(110)], [18, _ey(150)], [22, _ey(138)],
            [28, _ey(160)], [32, _ey(145)], [35, _ey(153)], [40, _ey(135)], [41, _ey(137)]]
# wave 4 falls to 115, inside wave 1 (100 to 120): not a standard impulse
_EW_BROKEN = [[0, _ey(104)], [2, _ey(100)], [7, _ey(120)], [10, _ey(110)], [18, _ey(150)], [24, _ey(115)],
              [30, _ey(140)], [32, _ey(136)]]


def _wp(at, where, label, phase, color=None):
    m = {"kind": "point", "at": at, "where": where, "label": label, "phase": phase}
    if color:
        m["color"] = color
    return m


def _wy(price):
    """Wyckoff example charts: price 45 -> y 0.10, price 60 -> y 0.475, price 75 -> y 0.85."""
    return round(0.10 + (price - 45) * 0.025, 4)


# 75 down to PS 56, SC 50, AR 60, ST 51, phase B swings, Spring 48, SOS 63, LPS 60, markup to 70
_WY_PATH = [[0, _wy(75)], [5, _wy(56)], [7, _wy(59)], [10, _wy(50)], [14, _wy(60)], [18, _wy(51)],
            [22, _wy(58)], [25, _wy(52)], [28, _wy(57)], [31, _wy(48)], [36, _wy(63)], [39, _wy(60)],
            [44, _wy(70)]]
_WY_VOL = [[10, 3.0], [31, 1.6], [36, 2.2]]
_WY_DIV = [{"kind": "seg", "x0": x, "y0": 0.13, "x1": x, "y1": 0.64, "color": "muted", "dashed": True, "phase": 1}
           for x in (4.5, 18.5, 29.5, 33.5, 40.5)]


def _wy_phase_text(phase, bear=False):
    """Phase letters A-E placed in clear space (bear charts are flipped, so the y values are mirrored there)."""
    spots = [("A", 11.5, 0.62), ("B", 24, 0.62), ("C", 31.5, 0.62), ("D", 37, 0.30), ("E", 43, 0.42)]
    return [{"kind": "text", "x": x, "y": y, "text": t, "color": "accent", "size": 34, "phase": phase}
            for t, x, y in spots]


# Spring examples (same price map). Range 50 to 60, spring low 48, reclaim, test 50.5, rally to the range top.
# With dir="bear" the same path is the upthrust: every price p becomes 110 - p (range 50-60, high 62).
_SP_PATH = [[0, _wy(58)], [4, _wy(51)], [8, _wy(59)], [12, _wy(52)], [16, _wy(60)], [20, _wy(51)],
            [24, _wy(57)], [28, _wy(48)], [29, _wy(53)], [32, _wy(50.5)], [39, _wy(60.5)], [41, _wy(59.5)]]
_SP_FAIL = [[0, _wy(58)], [4, _wy(51)], [8, _wy(59)], [12, _wy(52)], [16, _wy(60)], [20, _wy(51)],
            [24, _wy(57)], [28, _wy(48)], [29, _wy(53)], [32, _wy(51.5)], [38, _wy(43)], [40, _wy(44)]]
_SP_VOL = [[28, 2.2], [32, 0.5]]


# Point and figure example: box 0.05 = $1, price = 100 + (y - 0.10) / 0.05. Two X columns top at 105 (y 0.35),
# two O columns stop at 102 (y 0.20), then the third X column breaks above 105: a double-top breakout.
_PF_PATH = [[0, 0.12], [6, 0.40], [11, 0.14], [17, 0.40], [22, 0.14], [32, 0.72], [34, 0.68]]
# Renko example: brick 0.05. The pullback at x=14 is under two bricks, so no red brick prints.
_RK_PATH = [[0, 0.12], [10, 0.45], [14, 0.37], [24, 0.80], [30, 0.55], [34, 0.60]]
_HA_PATH = [[0, 0.15], [12, 0.58], [16, 0.48], [27, 0.88], [33, 0.60], [37, 0.66]]


def _sp_levels(entry_phase, target_phase, bear=False):
    """Range, entry, stop and target lines for the spring / upthrust examples."""
    def lab(a, b):
        return [a, b] if bear else a
    return [{"kind": "hline", "y": _wy(60), "label": lab("RANGE TOP 60", "RANGE LOW 50"), "dashed": True,
             "color": "level", "phase": 1},
            {"kind": "hline", "y": _wy(50), "label": lab("RANGE LOW 50", "RANGE TOP 60"), "dashed": True,
             "color": "level", "phase": 1},
            {"kind": "hline", "y": _wy(51), "label": lab("ENTRY 51", "SHORT ENTRY 59"), "color": "entry",
             "x0": 29, "phase": entry_phase},
            {"kind": "hline", "y": _wy(47), "label": lab("STOP 47", "STOP 63"), "color": "stop", "x0": 29,
             "phase": entry_phase},
            {"kind": "hline", "y": _wy(59), "label": lab("TARGET 59 (2R)", "TARGET 51 (2R)"), "color": "target",
             "x0": 29, "phase": target_phase}]


LESSONS = {
    # ------------------------------------------------------------------ A-87  (topics 501, 502)
    "a87_elliott_impulse_correction": dict(
        code="A-87", track="A", topics=[501, 502], playlist=ADVANCED,
        title="Elliott Wave: Impulse and Correction",
        titles=["Elliott Wave Explained: The 5-Wave Impulse, the 3 Hard Rules and ABC Corrections",
                "Elliott Wave Theory for Traders: Impulse and Correction, With Example Numbers (Advanced 6)",
                "Elliott Wave, Honestly: The Rules, the Guidelines, and Why Counts Get Re-Labelled"],
        thumb=("ELLIOTT", "WAVE", "1-2-3-4-5 + ABC"), thumb_tag="ADVANCED 6",
        thumb_setup="impulse", panel_tag="ADVANCED\nlesson 6",
        level="Advanced Methods - lesson 6", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("Elliott Wave International - motive waves", "https://www.elliottwave.com/waveopedia/motive-waves/"),
                 ("Elliott Wave International - impulse", "https://www.elliottwave.com/waveopedia/impulse/"),
                 ("Capital.com - impulse wave pattern",
                  "https://capital.com/en-gb/learn/technical-analysis/impulse-wave-pattern")],
        extra_tags=["elliott wave explained", "elliott wave theory", "elliott wave rules", "5 wave impulse",
                    "abc correction elliott", "how to count elliott waves", "zigzag flat triangle correction",
                    "elliott wave for beginners", "advanced technical analysis"],
        hashtags=["#elliottwave", "#technicalanalysis", "#priceaction", "#learntotrade"],
        summary=("Lesson 6 of the Advanced Methods playlist of the ShinobiMaster Trading Academy. Learn the Elliott "
                 "Wave five-wave impulse and the three-wave ABC correction, the three hard rules of an impulse, "
                 "checked step by step with example numbers, and the softer guidelines traders use. See a broken "
                 "count, the main correction types, and a worked trade where the count's invalidation level sets "
                 "the stop. Wave counts are subjective and often re-labelled, so this lesson is honest about that "
                 "too. Includes a quiz. Not financial advice."),
        objectives=["What Elliott Wave is, and where it came from",
                    "The five-wave impulse, wave by wave",
                    "The three hard rules, checked with example numbers",
                    "ABC corrections: zigzags, flats and triangles",
                    "Why counts are subjective and get re-labelled",
                    "A worked trade with an invalidation stop, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_EW_PATH, noise=0.012,
                 segs=[
                     dict(upto=29, label="AN EXAMPLE PRICE CHART",
                          say="Look at this rally. It doesn't go straight up. It climbs, pauses, climbs harder, pauses "
                              "again, and makes one last push."),
                     dict(upto=42, label="AN EXAMPLE PRICE CHART",
                          say="Then it falls back in three swings. One trader in the nineteen thirties believed this "
                              "rhythm of five steps forward and three steps back repeats in every market."),
                     dict(upto=42, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Advanced Methods. Today you'll learn Elliott Wave: the five-wave impulse, "
                              "its three hard rules, the ABC correction, and why wave counts are so subjective."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what Elliott Wave is, and the simple idea behind it.",
                     show="What Elliott Wave is"),
                dict(say="Then the five-wave impulse, drawn on a chart one wave at a time.",
                     show="The five-wave impulse, wave by wave"),
                dict(say="Next, the three hard rules, checked with example numbers, and a count that breaks them.",
                     show="The three hard rules, and a broken count"),
                dict(say="Then corrections: the ABC pattern, zigzags, flats and triangles.",
                     show="ABC corrections and their types"),
                dict(say="And finally, why counts are subjective, a worked trade with a clear stop, and a quiz.",
                     show="Subjectivity, a worked trade and a quiz"),
            ]),
            dict(id="whatis", chapter="What is Elliott Wave?", kind="cards", heading="What is Elliott Wave?", segs=[
                dict(say="Let's start with the idea.", show=None),
                dict(say="Ralph Nelson Elliott was an accountant who studied stock market charts in the nineteen "
                         "thirties. He argued that crowds swing between optimism and pessimism in repeating patterns.",
                     show="R. N. Elliott, 1930s: crowd mood moves in waves"),
                dict(say="In his model, a trend moves in five waves, called an impulse, or motive wave. Then it is "
                         "corrected in three waves, usually labelled A, B and C.",
                     show="5 waves with the trend, 3 waves against it"),
                dict(say="The pattern is fractal. That means each wave is made of smaller waves, and each five-and-three "
                         "is itself part of a bigger wave. Elliott called these sizes degrees.",
                     show="Fractal: waves inside waves (degrees)"),
                dict(say="Inside an impulse, waves one, three and five break into five smaller waves, and waves two and "
                         "four into three. That's often written five, three, five, three, five.",
                     show="Impulse subdivides 5-3-5-3-5"),
                dict(say="It's a way to describe market structure, not a law of nature. Keep that in mind for the whole "
                         "lesson.", show="A description of structure, not a law"),
            ]),
            dict(id="impulse", chapter="The five-wave impulse", kind="pattern", fixed=True,
                 heading="The five-wave impulse", path=_EW_PATH, noise=0.012,
                 marks=[_wp(2, "low", "START 100", 2), _wp(7, "high", "1 · 120", 3, "accent"),
                        _wp(10, "low", "2 · 110", 4, "accent"), _wp(18, "high", "3 · 150", 5, "accent"),
                        _wp(22, "low", "4 · 138", 6, "accent"), _wp(28, "high", "5 · 160", 7, "accent")],
                 segs=[
                     dict(upto=3, phase=1, label="ILLUSTRATIVE EXAMPLE",
                          say="Here's an illustrative chart, with example numbers. Price has been falling, and it makes "
                              "a low at one hundred."),
                     dict(upto=8, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="From that low at one hundred, price rallies to one hundred and twenty. At this point, "
                              "most traders would just call it a bounce."),
                     dict(upto=11, phase=3, label="ILLUSTRATIVE EXAMPLE",
                          say="In Elliott terms, that rally may be wave one. Then wave two pulls back to one hundred and "
                              "ten. It gives back half of wave one, but it stays above the start."),
                     dict(upto=19, phase=4, label="ILLUSTRATIVE EXAMPLE",
                          say="Now wave three. Price breaks above the top of wave one and runs all the way to one "
                              "hundred and fifty. In many textbook examples, wave three is the longest and strongest."),
                     dict(upto=23, phase=5, label="ILLUSTRATIVE EXAMPLE",
                          say="Wave four is a pause. Price slips back to one hundred and thirty eight, still well above "
                              "the top of wave one at one hundred and twenty."),
                     dict(upto=29, phase=6, label="ILLUSTRATIVE EXAMPLE",
                          say="And wave five makes one last push to a new high at one hundred and sixty."),
                     dict(upto=29, phase=7, label="ILLUSTRATIVE EXAMPLE",
                          say="That's a complete five-wave impulse. Waves one, three and five go with the trend. Waves "
                              "two and four are the pauses against it."),
                 ]),
            dict(id="waves", chapter="The waves' personality", kind="compare", heading="What each wave often looks like",
                 cols=["", "What often happens", "Honest note"],
                 rows=[["Wave 1", "Looks like just another bounce", "Hard to spot in real time"],
                       ["Wave 2", "Often a deep pullback", "Many think the old trend is back"],
                       ["Wave 3", "Often long and fast", "Only clear after it's well along"],
                       ["Wave 4", "Often slow and sideways", "Choppy, easy to over-trade"],
                       ["Wave 5", "New high, often weaker push", "Can extend much further"]],
                 segs=[
                     dict(rows=0, say="Elliott traders also describe a typical personality for each wave. These are "
                                      "tendencies, not rules."),
                     dict(rows=1, say="Wave one often looks like just another bounce in a downtrend. Very few people "
                                      "recognise it while it's happening."),
                     dict(rows=2, say="Wave two is often a deep pullback, and many traders think the old downtrend has "
                                      "returned."),
                     dict(rows=3, say="Wave three is often the long, fast part of the move. But you usually only know it "
                                      "was wave three once it's well along."),
                     dict(rows=4, say="Wave four is often slow and sideways. It's choppy, and easy to over-trade."),
                     dict(rows=5, say="Wave five makes a new high, often with less energy behind it. But fifth waves can "
                                      "also stretch much further than expected."),
                 ]),
            dict(id="rules", chapter="The three hard rules", kind="cards", fixed=True, heading="The three hard rules",
                 segs=[
                     dict(say="Elliott Wave has many guidelines, but only three hard rules for an impulse. If any one "
                              "is broken, the count is wrong.", show=None),
                     dict(say="Rule one. Wave two never retraces more than one hundred percent of wave one. In an "
                              "uptrend, it never falls below the start of wave one.",
                          show="1. Wave 2 never goes past the start of wave 1"),
                     dict(say="Rule two. Wave three is never the shortest of waves one, three and five. It doesn't have "
                              "to be the longest, just not the shortest.",
                          show="2. Wave 3 is never the shortest of 1, 3 and 5"),
                     dict(say="Rule three. In a standard impulse, wave four doesn't overlap the price territory of wave "
                              "one. In an uptrend, wave four's low stays above wave one's high.",
                          show="3. Wave 4 stays out of wave 1's price range"),
                     dict(say="There's one exception to rule three: a special pattern called a diagonal, where waves one "
                              "and four can overlap. It's less common, and we won't go deep into it here.",
                          show="Exception: diagonals can overlap"),
                     dict(say="Rules make a count wrong. They can never make a count right. Passing all three only means "
                              "the count is possible.", show="Rules can rule a count OUT, never IN"),
                 ]),
            dict(id="check", chapter="Checking the rules", kind="compare", fixed=True,
                 heading="Checking the rules (example numbers)",
                 cols=["", "Example numbers", "Result"],
                 rows=[["Waves", "1: 100→120 · 3: 110→150 · 5: 138→160", "Lengths 20, 40, 22"],
                       ["Rule 1", "Wave 2 low 110, start of wave 1 is 100", "Passes: 110 is above 100"],
                       ["Rule 2", "Wave 3 = 40, waves 1 and 5 = 20 and 22", "Passes: 3 is the longest"],
                       ["Rule 3", "Wave 4 low 138, wave 1 high 120", "Passes: no overlap"],
                       ["Verdict", "All three rules pass", "A possible count, not proof"]],
                 segs=[
                     dict(rows=0, say="Let's check our example count against the three rules, with the same example "
                                      "numbers."),
                     dict(rows=1, say="The waves. Wave one ran from one hundred to one hundred and twenty, twenty points. "
                                      "Wave three from one hundred and ten to one hundred and fifty, forty points. Wave "
                                      "five from one hundred and thirty eight to one hundred and sixty, twenty two "
                                      "points."),
                     dict(rows=2, say="Rule one. Wave two bottomed at one hundred and ten. The start of wave one was one "
                                      "hundred. One hundred and ten is above one hundred, so it passes."),
                     dict(rows=3, say="Rule two. Wave three is forty points. Waves one and five are twenty and twenty two. "
                                      "Wave three is not the shortest. In fact, it's the longest. It passes."),
                     dict(rows=4, say="Rule three. Wave four bottomed at one hundred and thirty eight. Wave one topped at "
                                      "one hundred and twenty. No overlap, so it passes."),
                     dict(rows=5, say="All three rules pass, so this count is possible. Notice the word possible. Another "
                                      "trader could still label the same chart differently."),
                 ]),
            dict(id="broken", chapter="A broken count", kind="pattern", fixed=True, heading="A broken count",
                 path=_EW_BROKEN, noise=0.012,
                 marks=[{"kind": "zone", "y0": _ey(100), "y1": _ey(120), "x0": 2, "x1": 31,
                         "label": "WAVE 1 TERRITORY: 100 TO 120", "color": "muted", "phase": 2},
                        _wp(7, "high", "1 · 120", 1, "accent"), _wp(10, "low", "2", 1, "accent"),
                        _wp(18, "high", "3 · 150", 1, "accent"),
                        _wp(24, "low", "4? · 115", 3, "stop")],
                 segs=[
                     dict(upto=19, phase=1, label="ILLUSTRATIVE EXAMPLE",
                          say="Now a different illustrative chart. A trader has labelled waves one, two and three, with "
                              "the same example numbers as before: wave one from one hundred to one hundred and twenty."),
                     dict(upto=19, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="The grey box is wave one's price territory, from one hundred to one hundred and twenty. "
                              "In a standard impulse, wave four must stay above it."),
                     dict(upto=25, phase=3, label="ILLUSTRATIVE EXAMPLE",
                          say="But the pullback falls to one hundred and fifteen, inside the box. Rule three is broken. "
                              "This cannot be wave four of a standard impulse."),
                     dict(upto=33, phase=3, label="ILLUSTRATIVE EXAMPLE",
                          say="So the trader must re-label. Maybe the whole rally was a correction, or a diagonal, or "
                              "the waves were counted from the wrong low. That's normal in Elliott Wave."),
                 ]),
            dict(id="guide", chapter="Guidelines, not rules", kind="cards", fixed=True, heading="Guidelines, not rules", segs=[
                dict(say="On top of the three rules, Elliott traders use guidelines. They describe what often happens, "
                         "not what must happen.", show=None),
                dict(say="Wave three is often about one point six one eight times the length of wave one. In our "
                         "example it was two times. Both are common, and so are other lengths.",
                     show="Wave 3 often 1.618 or more times wave 1"),
                dict(say="Wave two is often a deep pullback, around fifty to sixty one point eight percent of wave one. "
                         "Wave four is often shallower.", show="Wave 2 often deep, wave 4 often shallower"),
                dict(say="Alternation. If wave two is sharp and fast, wave four is often slow and sideways, and the other "
                         "way round.", show="Alternation: sharp wave 2, sideways wave 4"),
                dict(say="Corrections often end near the area of the previous wave four. You'll see that in a moment.",
                     show="Corrections often end near the old wave 4"),
                dict(say="Break a rule, and the count is wrong. Break a guideline, and the count is just less typical. "
                         "Don't confuse the two.", show="Rule broken = wrong. Guideline missed = unusual."),
            ]),
            dict(id="abc", chapter="The ABC correction", kind="pattern", fixed=True,
                 heading="The ABC correction", path=_EW_PATH, noise=0.012,
                 marks=[_wp(28, "high", "5 · 160", 1, "accent"),
                        {"kind": "hline", "y": _ey(138), "label": "OLD WAVE 4 LOW 138", "color": "muted",
                         "dashed": True, "x0": 22, "phase": 1},
                        _wp(32, "low", "A · 145", 3, "stop"), _wp(35, "high", "B · 153", 4, "stop"),
                        _wp(40, "low", "C · 135", 5, "stop")],
                 segs=[
                     dict(upto=29, phase=1, label="ILLUSTRATIVE EXAMPLE",
                          say="Back to our first illustrative chart. The five-wave impulse topped at one hundred and "
                              "sixty. The dashed line marks the old wave four low, at one hundred and thirty eight."),
                     dict(upto=33, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="After an impulse, Elliott expects a correction. Price drops from one hundred and sixty to "
                              "one hundred and forty five."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE EXAMPLE",
                          say="That first drop is wave A. Then price bounces to one hundred and fifty three. Many traders "
                              "think the uptrend is back."),
                     dict(upto=41, phase=4, label="ILLUSTRATIVE EXAMPLE",
                          say="That bounce is wave B. It gave back about half of wave A. Then a second drop takes price "
                              "down to one hundred and thirty five."),
                     dict(upto=42, phase=5, label="ILLUSTRATIVE EXAMPLE",
                          say="That's wave C, and it ended near the old wave four area, which matches the guideline. "
                              "Five waves up, three waves down: one full Elliott cycle."),
                 ]),
            dict(id="types", chapter="Types of correction", kind="compare", heading="Three common corrections",
                 cols=["", "Shape", "Inside the waves"],
                 rows=[["Zigzag", "Sharp: A, B, C, C beyond A", "5-3-5"],
                       ["Flat", "Sideways: B near the start of A", "3-3-5"],
                       ["Triangle", "Narrowing range, 5 legs", "A-B-C-D-E, each a 3"]],
                 segs=[
                     dict(rows=0, say="Corrections come in more shapes than impulses, which is one reason they're so "
                                      "hard to label. Here are the three you'll hear about most."),
                     dict(rows=1, say="A zigzag is a sharp correction. Wave C usually goes clearly beyond the end of wave "
                                      "A. Inside, waves A and C have five smaller waves, and B has three. Our example "
                                      "looked like a zigzag."),
                     dict(rows=2, say="A flat is a sideways correction. Wave B returns to around the start of wave A, and "
                                      "wave C ends near the end of wave A. Its inside count is three, three, five."),
                     dict(rows=3, say="A triangle is a narrowing range with five legs, labelled A to E, each made of three "
                                      "waves. Triangles often show up in wave four, or in wave B."),
                 ]),
            dict(id="subjective", chapter="Counts are subjective", kind="cards", heading="Counts are subjective",
                 segs=[
                     dict(say="Now the most important honest point of this lesson.", show=None),
                     dict(say="Wave counts are subjective. Give the same chart to five Elliott traders, and you can get "
                              "several different counts.", show="Same chart, different counts"),
                     dict(say="Counts are often re-labelled. What looked like wave three becomes wave one of a bigger "
                              "wave. What looked like a correction becomes a new trend.",
                          show="Counts get re-labelled as price moves"),
                     dict(say="Many analysts keep a main count and an alternate count. That's sensible, but it also means "
                              "the method rarely gives one clear answer.", show="Main count + alternate count"),
                     dict(say="And it's easy to fool yourself. Looking back, almost any chart can be squeezed into five "
                              "waves and three waves. The hard part is doing it before the move.",
                          show="Hindsight makes every count look perfect"),
                     dict(say="So treat a count as a map of possibilities. Its most useful part is often simply the price "
                              "where it would be proven wrong.", show="Most useful: the price that proves it wrong"),
                 ]),
            dict(id="risk", chapter="A wave-2 trade in $", kind="cards", fixed=True,
                 heading="A wave-2 trade (example numbers)", segs=[
                     dict(say="Here's how a rule becomes a stop, with example numbers. The example account is five "
                              "thousand dollars, and the rule is to risk one percent, which is fifty dollars.",
                          show="Account $5,000 · risk 1% = $50"),
                     dict(say="Wave one ran from one hundred to one hundred and twenty. During wave two, you buy at one "
                              "hundred and twelve, hoping wave three is next.",
                          show="Entry $112, during a possible wave 2"),
                     dict(say="Rule one says wave two can't go below one hundred. If it does, the count is wrong. So the "
                              "stop goes just below, at ninety nine. That's thirteen dollars a share.",
                          show="Stop $99, below the start of wave 1 = $13"),
                     dict(say="Fifty divided by thirteen is about three point eight, so you round down to three shares, "
                              "risking thirty nine dollars.", show="$50 ÷ $13 = 3.8 → 3 shares, risk $39"),
                     dict(say="A two R target is twenty six dollars above the entry, at one hundred and thirty eight.",
                          show="Target 2R: $112 + $26 = $138"),
                     dict(say="If it works, that's seventy eight dollars before fees. If not, it's a loss of about thirty "
                              "nine, plus fees and slippage. The count gave you the idea. The rule gave you the stop.",
                          show="Win +$78 · loss −$39 (before fees)"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes that catch most Elliott Wave beginners.", show=None),
                dict(say="Forcing a count. Deciding the market must be in wave three, and then labelling the chart to "
                         "fit that belief.", show="1. Forcing the chart to fit a story"),
                dict(say="Moving the labels instead of taking the loss. When a rule breaks, the count is wrong. Don't "
                         "invent a new count just to stay in the trade.", show="2. Re-labelling to avoid a stop"),
                dict(say="Treating guidelines like rules. Wave three doesn't have to reach one point six one eight. Wave "
                         "C doesn't have to stop at the old wave four.", show="3. Treating guidelines as rules"),
                dict(say="Counting tiny wiggles. On very small timeframes, there are so many waves that almost any count "
                         "fits.", show="4. Counting every tiny wiggle"),
                dict(say="Ignoring risk because the count looks perfect. Nothing works every time, and a beautiful count "
                         "can fail like any other idea.", show="5. Skipping the stop because it 'looks right'"),
            ]),
            dict(id="practice", chapter="Practice routine", kind="flow", heading="Practice routine",
                 nodes=[("Big trend", "Higher timeframe first"), ("Label", "Main and alternate"),
                        ("Rules", "Check all three"), ("Invalidate", "Write the price"), ("Replay", "Record, then demo")],
                 segs=[
                     dict(upto=0, say="Here's a practice routine that keeps you honest. First, start on a higher "
                                      "timeframe, and find one big, clear trend on a past chart."),
                     dict(upto=1, say="Second, label it with a main count and an alternate count. Write both down before "
                                      "you scroll forward."),
                     dict(upto=2, say="Third, check every count against the three hard rules. Throw away any count that "
                                      "breaks one."),
                     dict(upto=3, say="Fourth, write down the exact price that would prove your main count wrong. That's "
                                      "where a stop would go."),
                     dict(upto=4, say="Fifth, use bar replay to step forward, and record how often you had to re-label. "
                                      "Only then try it on a demo account. This is education, not financial advice."),
                     dict(upto=4, note="The goal is to learn how often counts change, not to prove they work.",
                          say="Most traders who try this are surprised by how often the count changes. That's the most "
                              "valuable thing the exercise can teach you."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Wave 1 runs from 100 to 120. Wave 2 falls to 98. Is the count valid?",
                          options=["Yes, it's a deep wave 2", "No, wave 2 went below wave 1's start",
                                   "Only if wave 3 is long"], answer=1, tag="RULE ONE"),
                     dict(text="Waves 1, 3 and 5 are 20, 15 and 25 points long. Which rule breaks?",
                          options=["Wave 2's rule", "Wave 3 is the shortest", "None, it's fine"], answer=1,
                          tag="RULE TWO"),
                     dict(text="Wave 1 tops at 120. Wave 4 falls to 115. In a standard impulse, that is...",
                          options=["Allowed", "A broken rule: overlap", "A perfect wave 4"], answer=1,
                          tag="RULE THREE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Wave one runs from one hundred to one hundred and twenty. Then "
                             "wave two falls to ninety eight. Is the count valid? A, yes, it's just a deep wave two. B, "
                             "no, wave two went below the start of wave one. Or C, only if wave three is long.",
                          "The answer is B.",
                          "Wave two can never retrace more than one hundred percent of wave one. Ninety eight is below "
                          "the start at one hundred, so this count is wrong and must be re-labelled.") +
                       _q(1, "Question two. Waves one, three and five are twenty, fifteen and twenty five points long. "
                             "Which rule is broken? A, the wave two rule. B, wave three is the shortest. Or C, none, it's "
                             "fine.",
                          "The answer is B.",
                          "Fifteen is shorter than both twenty and twenty five, so wave three is the shortest. Wave three "
                          "is never the shortest of waves one, three and five.") +
                       _q(2, "Question three. Wave one tops at one hundred and twenty. Later, wave four falls to one "
                             "hundred and fifteen. In a standard impulse, that is: A, allowed. B, a broken rule, because "
                             "of the overlap. Or C, a perfect wave four.",
                          "The answer is B.",
                          "One hundred and fifteen is inside wave one's territory. In a standard impulse, wave four "
                          "doesn't overlap wave one. Only the special diagonal pattern allows it.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Elliott Wave describes trends as five waves with the trend, followed by three waves against it.",
                     show="5 waves with the trend, 3 against it"),
                dict(say="An impulse has three hard rules. Wave two stays above the start of wave one. Wave three is "
                         "never the shortest. And wave four stays out of wave one's territory.",
                     show="The 3 rules: wave 2, wave 3, wave 4"),
                dict(say="Corrections are often labelled A, B, C, and come as zigzags, flats or triangles.",
                     show="Corrections: zigzag, flat, triangle"),
                dict(say="Counts are subjective and often re-labelled. Rules can only prove a count wrong.",
                     show="Subjective. Rules only prove counts wrong."),
                dict(say="Use the invalidation price as your stop, size from your risk rule, and practise on past charts "
                         "and a demo first.", show="Invalidation = stop. Test first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll look at a very different way to read a market: Wyckoff "
                         "accumulation and distribution.", show="Next: Wyckoff Accumulation and Distribution"),
                dict(say="Every lesson on these methods is in the Advanced Methods playlist: Harmonics, Elliott and "
                         "Wyckoff.", show="All lessons: the Advanced Methods playlist"),
                dict(say="Thanks for watching, and see you in lesson seven.", show="See you in lesson 7"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-88  (topics 503, 504)
    "a88_wyckoff_accumulation_distribution": dict(
        code="A-88", track="A", topics=[503, 504], playlist=ADVANCED,
        title="Wyckoff Accumulation and Distribution",
        titles=["Wyckoff Accumulation and Distribution Explained: Every Phase and Event, Step by Step",
                "Wyckoff Method for Traders: PS, SC, AR, ST, Spring, SOS, LPS and UTAD (Advanced Lesson 7)",
                "Wyckoff Schematics, Honestly: How to Read the Phases and Where They Mislead"],
        thumb=("WYCKOFF", "ACCUMULATION", "& DISTRIBUTION"), thumb_tag="ADVANCED 7",
        thumb_setup="sweep", panel_tag="ADVANCED\nlesson 7",
        level="Advanced Methods - lesson 7", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("Trading Wyckoff - accumulation", "https://tradingwyckoff.com/en/accumulation/"),
                 ("TrendSpider - Wyckoff phases and schematics",
                  "https://trendspider.com/learning-center/chart-patterns-wyckoff-accumulation/"),
                 ("LuxAlgo - Wyckoff distribution schematic",
                  "https://www.luxalgo.com/library/concept/wyckoff-distribution-schematic/")],
        extra_tags=["wyckoff method explained", "wyckoff accumulation", "wyckoff distribution", "wyckoff schematic",
                    "selling climax", "wyckoff spring", "utad wyckoff", "wyckoff phases a b c d e",
                    "advanced technical analysis"],
        hashtags=["#wyckoff", "#technicalanalysis", "#priceaction", "#learntotrade"],
        summary=("Lesson 7 of the Advanced Methods playlist of the ShinobiMaster Trading Academy. Learn the Wyckoff "
                 "method's market cycle and its two key schematics: accumulation, with PS, SC, AR, ST, the Spring, "
                 "SOS and LPS, and distribution, with PSY, BC, AR, ST, UTAD, SOW and LPSY. See every event labelled "
                 "on an illustrative chart with volume, the five phases A to E, a worked trade with a stop and "
                 "position size in example numbers, and an honest look at why the labels are easiest in hindsight. "
                 "Includes a quiz. Not financial advice."),
        objectives=["Who Wyckoff was, and his three basic laws",
                    "The cycle: accumulation, markup, distribution, markdown",
                    "Every accumulation event, labelled on a chart",
                    "The five phases, A to E",
                    "The distribution schematic, and how it mirrors accumulation",
                    "A worked trade, the honest limits, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_WY_PATH, noise=0.012, volume=True, vol=_WY_VOL,
                 segs=[
                     dict(upto=19, label="AN EXAMPLE PRICE CHART",
                          say="A long fall ends with a crash on huge volume. Then price goes sideways for a long, boring "
                              "time."),
                     dict(upto=45, label="AN EXAMPLE PRICE CHART",
                          say="Then, one day, it dips below the range, snaps back, and starts a new uptrend. Was that "
                              "sideways period just noise, or was someone quietly buying?"),
                     dict(upto=45, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Advanced Methods. Today you'll learn the Wyckoff method: accumulation and "
                              "distribution, every event and phase, and where these labels can mislead you."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, who Wyckoff was, and the three simple laws behind his method.",
                     show="Who Wyckoff was, and his three laws"),
                dict(say="Then the market cycle: accumulation, markup, distribution and markdown.",
                     show="The four-stage market cycle"),
                dict(say="Next, every accumulation event, labelled on a chart, and the five phases.",
                     show="Accumulation events and phases A to E"),
                dict(say="Then distribution, the mirror image at the top of a trend.",
                     show="Distribution: the mirror image"),
                dict(say="And finally, a worked trade, the honest limits of the method, and a quiz.",
                     show="A worked trade, the limits, and a quiz"),
            ]),
            dict(id="who", chapter="Who was Wyckoff?", kind="cards", heading="Who was Wyckoff?", segs=[
                dict(say="Let's start with the man and his ideas.", show=None),
                dict(say="Richard Wyckoff was a stock market trader, writer and teacher in the early nineteen hundreds. "
                         "He studied how large traders moved prices.", show="Richard D. Wyckoff, early 1900s"),
                dict(say="He imagined one big player behind the market, which he called the composite operator. It's a "
                         "way of thinking about all the large, informed money as if it were one person.",
                     show="The 'composite operator': big money as one"),
                dict(say="Law one, supply and demand. When demand is bigger than supply, prices rise. When supply is "
                         "bigger, prices fall.", show="1. Supply and demand"),
                dict(say="Law two, cause and effect. A long sideways range is the cause. The trend that follows is the "
                         "effect. Wyckoff believed bigger ranges could lead to bigger moves.",
                     show="2. Cause (the range) and effect (the trend)"),
                dict(say="Law three, effort versus result. Volume is the effort, and the price move is the result. When "
                         "they don't match, something may be changing.", show="3. Effort (volume) vs result (price)"),
            ]),
            dict(id="cycle", chapter="The market cycle", kind="flow", heading="The Wyckoff market cycle",
                 nodes=[("Accumulation", "Big buyers absorb supply"), ("Markup", "The uptrend"),
                        ("Distribution", "Big sellers unload"), ("Markdown", "The downtrend")],
                 segs=[
                     dict(upto=0, say="Wyckoff described the market as a cycle with four stages. First, accumulation. "
                                      "After a fall, large buyers quietly absorb shares from tired sellers, inside a "
                                      "sideways range."),
                     dict(upto=1, say="Second, markup. When supply has been absorbed, price leaves the range and trends "
                                      "higher."),
                     dict(upto=2, say="Third, distribution. Near the top, large holders sell to late buyers, again inside "
                                      "a sideways range."),
                     dict(upto=3, say="And fourth, markdown. When demand runs out, price leaves the range downwards, and "
                                      "the cycle can begin again."),
                     dict(upto=3, note="Ranges are where the cycle changes. Trends are the result.",
                          say="So Wyckoff traders study the ranges very closely. The question is always: is this range "
                              "accumulation, or distribution?"),
                 ]),
            dict(id="accum", chapter="Accumulation events", kind="pattern", fixed=True,
                 heading="Accumulation", path=_WY_PATH, noise=0.012, volume=True, vol=_WY_VOL,
                 marks=[_wp(5, "low", "PS", 2, "accent"), _wp(10, "low", "SC · 50", 3, "accent"),
                        _wp(14, "high", "AR · 60", 4, "accent"),
                        {"kind": "hline", "y": _wy(60), "label": "RANGE TOP 60", "dashed": True, "x0": 10,
                         "phase": 4},
                        _wp(18, "low", "ST", 5, "accent"),
                        {"kind": "hline", "y": _wy(50), "label": "RANGE LOW 50", "dashed": True, "x0": 10,
                         "phase": 5},
                        _wp(31, "low", "SPRING 48", 7, "target"), _wp(36, "high", "SOS 63", 8, "target"),
                        _wp(39, "low", "LPS", 9, "target")],
                 segs=[
                     dict(upto=5, phase=1, label="ILLUSTRATIVE EXAMPLE",
                          say="Here's an illustrative chart with volume underneath, in example numbers. Price is in a "
                              "long downtrend."),
                     dict(upto=11, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="First, preliminary support, or PS. Buying shows up and the fall pauses. Then selling "
                              "comes back in a panic, and price plunges to fifty on the heaviest volume of the move."),
                     dict(upto=15, phase=3, label="ILLUSTRATIVE EXAMPLE",
                          say="That panic low is the selling climax, or SC. Then price rebounds sharply to sixty. That's "
                              "the automatic rally, or AR, as sellers run out for a moment."),
                     dict(upto=19, phase=4, label="ILLUSTRATIVE EXAMPLE",
                          say="The AR high marks the top of the range, at sixty. Next, price falls back near the climax "
                              "low, usually on lighter volume."),
                     dict(upto=30, phase=5, label="ILLUSTRATIVE EXAMPLE",
                          say="That's the secondary test, or ST. Now the range is set, from fifty to sixty, and price "
                              "swings inside it for a long time."),
                     dict(upto=33, phase=6, label="ILLUSTRATIVE EXAMPLE",
                          say="Then price drops below the range low, to forty eight, and quickly snaps back inside."),
                     dict(upto=37, phase=7, label="ILLUSTRATIVE EXAMPLE",
                          say="That's the spring: a shakeout below support that traps sellers. Then a strong rally on "
                              "bigger volume breaks above sixty, to sixty three."),
                     dict(upto=41, phase=8, label="ILLUSTRATIVE EXAMPLE",
                          say="That's a sign of strength, or SOS. Then a pullback that holds near the old range top, "
                              "around sixty."),
                     dict(upto=45, phase=9, label="ILLUSTRATIVE EXAMPLE",
                          say="That's the last point of support, or LPS. From here, in this example, the markup begins. "
                              "In real charts, not every range has a clear spring, or a clean LPS."),
                 ]),
            dict(id="phases", chapter="The five phases", kind="compare", heading="The five phases, A to E",
                 cols=["", "Accumulation", "Distribution"],
                 rows=[["Phase A", "The fall stops: PS, SC, AR, ST", "The rise stops: PSY, BC, AR, ST"],
                       ["Phase B", "Building the cause: range swings", "Building the cause: range swings"],
                       ["Phase C", "The test: a spring", "The test: an upthrust (UTAD)"],
                       ["Phase D", "Strength: SOS, LPS", "Weakness: SOW, LPSY"],
                       ["Phase E", "Markup leaves the range", "Markdown leaves the range"]],
                 segs=[
                     dict(rows=0, say="Wyckoff analysts split each range into five phases, from A to E. Here they are "
                                      "for accumulation and distribution side by side."),
                     dict(rows=1, say="Phase A stops the old trend. In accumulation, that's PS, the selling climax, the "
                                      "automatic rally and the secondary test."),
                     dict(rows=2, say="Phase B builds the cause. It's usually the longest part, with price swinging "
                                      "inside the range."),
                     dict(rows=3, say="Phase C is the test. In accumulation, that's often a spring below support. In "
                                      "distribution, an upthrust above resistance."),
                     dict(rows=4, say="Phase D shows who won. Signs of strength in accumulation, or signs of weakness in "
                                      "distribution."),
                     dict(rows=5, say="And Phase E is the new trend, leaving the range."),
                 ]),
            dict(id="phasechart", chapter="Phases on the chart", kind="pattern", fixed=True,
                 heading="Phases on the chart", path=_WY_PATH, noise=0.012, volume=True, vol=_WY_VOL,
                 marks=_WY_DIV + _wy_phase_text(2) + [
                     {"kind": "hline", "y": _wy(60), "label": "60", "dashed": True, "x0": 10, "phase": 1},
                     {"kind": "hline", "y": _wy(50), "label": "50", "dashed": True, "x0": 10, "phase": 1}],
                 segs=[
                     dict(upto=45, phase=1, label="ILLUSTRATIVE EXAMPLE",
                          say="Here's the same illustrative chart, split into its phases by the dashed lines."),
                     dict(upto=45, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="Phase A stops the fall. Phase B is the long, sideways middle. Phase C is the short spring. "
                              "Phase D is the climb out of the range. And Phase E is the markup."),
                     dict(upto=45, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="Notice how long Phase B lasted. That's normal, and it's also where most traders lose "
                              "patience, or trade every swing and get chopped up."),
                 ]),
            dict(id="volume", chapter="Effort vs result", kind="cards", heading="Effort vs result", segs=[
                dict(say="Volume is central to Wyckoff, so let's look at it more closely.", show=None),
                dict(say="At the selling climax, volume is huge. That's a big effort. If price then stops falling, the "
                         "result is small. Wyckoff traders read that as buyers absorbing the selling.",
                     show="Huge volume, price stops falling = absorption"),
                dict(say="At the secondary test, price returns near the low, but volume is lighter. Less selling "
                         "pressure is showing up at the same price.", show="Test on lighter volume = less supply"),
                dict(say="At the sign of strength, price rises quickly on rising volume. Effort and result agree.",
                     show="SOS: rising price on rising volume"),
                dict(say="One warning. Volume data differs between markets. Spot forex usually shows tick volume, not "
                         "real traded volume, so these clues are weaker there.", show="Forex: tick volume, weaker clues"),
            ]),
            dict(id="distrib", chapter="Distribution", kind="pattern", fixed=True, heading="Distribution",
                 path=_WY_PATH, dir="bear", noise=0.012, volume=True, vol=_WY_VOL,
                 marks=[_wp(5, "low", ["PS", "PSY"], 2, "accent"), _wp(10, "low", ["SC", "BC"], 3, "accent"),
                        _wp(14, "high", "AR", 4, "accent"), _wp(18, "low", "ST", 4, "accent"),
                        {"kind": "hline", "y": _wy(60), "label": ["RANGE TOP", "RANGE LOW"], "dashed": True, "x0": 10,
                         "phase": 4},
                        {"kind": "hline", "y": _wy(50), "label": ["RANGE LOW", "RANGE HIGH"], "dashed": True,
                         "x0": 10, "phase": 4},
                        _wp(31, "low", ["SPRING", "UTAD"], 6, "stop"), _wp(36, "high", ["SOS", "SOW"], 7, "stop"),
                        _wp(39, "low", ["LPS", "LPSY"], 8, "stop")],
                 segs=[
                     dict(upto=11, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="Now the mirror image, on another illustrative chart. After a long rise, preliminary "
                              "supply, or PSY, slows the trend. Then a buying frenzy pushes price to a high on huge "
                              "volume."),
                     dict(upto=19, phase=3, label="ILLUSTRATIVE EXAMPLE",
                          say="That's the buying climax, or BC. Then an automatic reaction drops price sharply, and a "
                              "secondary test returns near the high on lighter volume."),
                     dict(upto=30, phase=4, label="ILLUSTRATIVE EXAMPLE",
                          say="Here the AR is a fall, not a rally, and it sets the range low. Then price swings inside "
                              "the range."),
                     dict(upto=33, phase=5, label="ILLUSTRATIVE EXAMPLE",
                          say="Then price pokes above the range high, and quickly falls back inside."),
                     dict(upto=37, phase=6, label="ILLUSTRATIVE EXAMPLE",
                          say="That's the upthrust after distribution, or UTAD. It traps late buyers. Then a strong drop "
                              "breaks below the range."),
                     dict(upto=41, phase=7, label="ILLUSTRATIVE EXAMPLE",
                          say="That's a sign of weakness, or SOW. Then a weak bounce fails near the old range low."),
                     dict(upto=45, phase=8, label="ILLUSTRATIVE EXAMPLE",
                          say="That's the last point of supply, or LPSY. From here, in this example, the markdown "
                              "begins."),
                 ]),
            dict(id="mirror", chapter="Event by event", kind="compare", heading="Accumulation vs distribution",
                 cols=["", "Accumulation (bottom)", "Distribution (top)"],
                 rows=[["First sign", "PS: preliminary support", "PSY: preliminary supply"],
                       ["Climax", "SC: selling climax", "BC: buying climax"],
                       ["Range set", "AR rally, then ST", "AR reaction, then ST"],
                       ["The test", "Spring below support", "UTAD above resistance"],
                       ["Who won", "SOS: sign of strength", "SOW: sign of weakness"],
                       ["Last check", "LPS: last point of support", "LPSY: last point of supply"]],
                 segs=[
                     dict(rows=0, say="Here are the events side by side, so you can see how they mirror each other."),
                     dict(rows=1, say="The first sign of change. Preliminary support at a bottom, preliminary supply at "
                                      "a top."),
                     dict(rows=2, say="The climax. A selling climax at a bottom, a buying climax at a top. Both usually "
                                      "come with very heavy volume."),
                     dict(rows=3, say="The range is set by the automatic rally or reaction, and then a secondary test."),
                     dict(rows=4, say="The test. A spring below support, or an upthrust above resistance."),
                     dict(rows=5, say="Then signs of strength or weakness, and the last point of support or supply, "
                                      "before the new trend. Two events share their names, AR and ST, on both sides."),
                     dict(rows=6, say="Learn these pairs together. Once you know one schematic, you nearly know both."),
                 ]),
            dict(id="risk", chapter="An LPS trade in $", kind="cards", fixed=True,
                 heading="An LPS trade (example numbers)", segs=[
                     dict(say="Let's plan a trade from the accumulation chart, with example numbers. The example account "
                              "is five thousand dollars, and the rule is to risk one percent, which is fifty dollars.",
                          show="Account $5,000 · risk 1% = $50"),
                     dict(say="After the sign of strength, price pulls back and holds near sixty. You buy the bounce from "
                              "the LPS at sixty one.", show="Entry $61, after the LPS holds near 60"),
                     dict(say="If price falls back deep into the range, the idea is wrong. The stop goes at fifty eight, "
                              "below the LPS. That's three dollars a share.", show="Stop $58, below the LPS = $3"),
                     dict(say="Fifty divided by three is about sixteen point seven, so you round down to sixteen shares, "
                              "risking forty eight dollars.", show="$50 ÷ $3 ≈ 16.7 → 16 shares, risk $48"),
                     dict(say="A two R target is six dollars above the entry, at sixty seven.",
                          show="Target 2R: $61 + $6 = $67"),
                     dict(say="If it works, that's ninety six dollars before fees. If not, it's a loss of about forty "
                              "eight, plus fees and slippage. The labels gave you the idea. The risk rule gave you the "
                              "size.", show="Win +$96 · loss −$48 (before fees)"),
                 ]),
            dict(id="limits", chapter="Where Wyckoff misleads", kind="cards", heading="Where Wyckoff misleads",
                 segs=[
                     dict(say="Let's be honest about the limits of this method.", show=None),
                     dict(say="The labels are easiest in hindsight. While you're inside a range, you often can't tell "
                              "which low was the climax, or whether the spring has happened yet.",
                          show="Labels are easiest after the fact"),
                     dict(say="The same range can turn out to be accumulation or distribution. Many ranges simply break "
                              "the other way from what the trader expected.", show="Same range, either outcome"),
                     dict(say="Some ranges are re-accumulation or re-distribution, a pause in the middle of a trend, not "
                              "a reversal. They look very similar.", show="Pause or reversal? They look alike."),
                     dict(say="The composite operator is a mental model. Nobody can see who is really buying or selling "
                              "behind every candle.", show="The composite operator is a model, not a fact"),
                     dict(say="Real charts are messier than the schematic. Nothing works every time, so the stop matters "
                              "more than the label.", show="Messier than the textbook. Stop first."),
                 ]),
            dict(id="practice", chapter="Practice routine", kind="flow", heading="Practice routine",
                 nodes=[("Find range", "After a big trend"), ("Phase A", "Mark climax and AR"),
                        ("Wait", "Watch phases B and C"), ("Plan", "Entry, stop, size"), ("Replay", "Record, then demo")],
                 segs=[
                     dict(upto=0, say="Here's a practice routine. First, on a past chart, find a clear sideways range that "
                                      "comes after a big trend."),
                     dict(upto=1, say="Second, use bar replay, and mark Phase A as it happens: the climax, the automatic "
                                      "move, and the secondary test."),
                     dict(upto=2, say="Third, step forward slowly through Phases B and C, and write down whether you think "
                                      "it's accumulation or distribution, and why."),
                     dict(upto=3, say="Fourth, when a setup like the LPS appears, plan the entry, the stop and the size "
                                      "before you step forward."),
                     dict(upto=4, say="Fifth, record the result, including the ranges that broke the wrong way. Then try "
                                      "it on a demo account. This is education, not financial advice."),
                     dict(upto=4, note="Count how often your accumulation calls were wrong, too.",
                          say="Keep a tally of how often your first guess about the range was wrong. That number keeps "
                              "you humble, and your size small."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price dips below the accumulation range low, then quickly snaps back. This is a...",
                          options=["Spring", "Sign of strength", "Buying climax"], answer=0, tag="NAME THE EVENT"),
                     dict(text="In a distribution range, what does BC stand for?",
                          options=["Breakout confirmed", "Buying climax", "Bottom candle"], answer=1, tag="BC"),
                     dict(text="Which phase is usually the longest, with swings inside the range?",
                          options=["Phase A", "Phase B", "Phase E"], answer=1, tag="THE PHASES"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In an accumulation range, price dips below the range low, then "
                             "quickly snaps back inside. What is this event called? A, a spring. B, a sign of strength. "
                             "Or C, a buying climax.",
                          "The answer is A, a spring.",
                          "A spring is a shakeout below support that quickly recovers. A sign of strength is the rally "
                          "that comes later, and a buying climax belongs to distribution.") +
                       _q(1, "Question two. In a distribution range, what does BC stand for? A, breakout confirmed. B, "
                             "buying climax. Or C, bottom candle.",
                          "The answer is B, buying climax.",
                          "The buying climax is the frenzied high on heavy volume that stops the uptrend, the mirror of "
                          "the selling climax.") +
                       _q(2, "Question three. Which phase is usually the longest, with price swinging inside the range? "
                             "A, Phase A. B, Phase B. Or C, Phase E.",
                          "The answer is B, Phase B.",
                          "Phase B builds the cause, and it's often the longest and most frustrating part of the range.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Wyckoff's cycle runs from accumulation, to markup, to distribution, to markdown.",
                     show="Accumulation, markup, distribution, markdown"),
                dict(say="Accumulation events are PS, SC, AR, ST, the spring, SOS and LPS.",
                     show="PS, SC, AR, ST, Spring, SOS, LPS"),
                dict(say="Distribution mirrors it with PSY, BC, AR, ST, UTAD, SOW and LPSY.",
                     show="PSY, BC, AR, ST, UTAD, SOW, LPSY"),
                dict(say="Phases A to E describe how the old trend stops, the cause builds, the test happens, and the "
                         "new trend starts.", show="Phases A to E"),
                dict(say="The labels are easiest in hindsight. Plan your stop first, and test on past charts and a demo.",
                     show="Hindsight is easy. Stop first. Test first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll zoom in on the two most famous Wyckoff events, and turn them into "
                         "trade plans: springs and upthrusts.", show="Next: Wyckoff Springs and Upthrusts"),
                dict(say="Every lesson on these methods is in the Advanced Methods playlist: Harmonics, Elliott and "
                         "Wyckoff.", show="All lessons: the Advanced Methods playlist"),
                dict(say="Thanks for watching, and see you in lesson eight.", show="See you in lesson 8"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-89  (topics 505, 506)
    "a89_wyckoff_springs_upthrusts": dict(
        code="A-89", track="A", topics=[505, 506], playlist=ADVANCED,
        title="Wyckoff Springs and Upthrusts",
        titles=["Wyckoff Springs and Upthrusts Explained: Entry, Stop and Target, Step by Step",
                "How to Trade a Wyckoff Spring (and an Upthrust), With Example Numbers (Advanced Lesson 8)",
                "Wyckoff Spring vs Breakdown: Trade Plans, a Failed Example and Honest Limits"],
        thumb=("WYCKOFF", "SPRINGS &", "UPTHRUSTS"), thumb_tag="ADVANCED 8",
        thumb_setup="sweep", panel_tag="ADVANCED\nlesson 8",
        level="Advanced Methods - lesson 8", seo_setup="sweep",
        facts_checked="2026-12-05",
        sources=[("Trading Wyckoff - accumulation", "https://tradingwyckoff.com/en/accumulation/"),
                 ("TrendSpider - Wyckoff phases and events",
                  "https://trendspider.com/learning-center/chart-patterns-wyckoff-accumulation/")],
        extra_tags=["wyckoff spring", "wyckoff upthrust", "utad trading", "spring trading setup",
                    "how to trade a wyckoff spring", "false breakdown", "liquidity sweep trading",
                    "wyckoff method", "advanced technical analysis"],
        hashtags=["#wyckoff", "#priceaction", "#technicalanalysis", "#learntotrade"],
        summary=("Lesson 8 of the Advanced Methods playlist of the ShinobiMaster Trading Academy. Learn what Wyckoff "
                 "springs and upthrusts are, why they happen, and how to turn them into a written trade plan with an "
                 "entry, a stop beyond the extreme and a 2R target, with position size in example numbers for a "
                 "spring long and an upthrust short. Then see a failed spring that hits its stop, the clues that "
                 "separate a spring from a real breakdown, and a checklist. Includes a quiz. Not financial advice."),
        objectives=["What a spring and an upthrust are",
                    "Why they happen: stops and trapped traders",
                    "A spring long: entry, stop, target and size",
                    "An upthrust short, in example numbers",
                    "A failed spring, and spring vs breakdown clues",
                    "Common mistakes, a checklist, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_SP_PATH, noise=0.012,
                 segs=[
                     dict(upto=28, label="AN EXAMPLE PRICE CHART",
                          say="Support has held three times. Now price finally breaks below it, and sellers pile in."),
                     dict(upto=42, label="AN EXAMPLE PRICE CHART",
                          say="A moment later, price is back inside the range and racing higher. Those sellers are "
                              "trapped. Wyckoff traders have a name for this move: a spring."),
                     dict(upto=42, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Advanced Methods. Today you'll learn springs and upthrusts as written "
                              "trade plans, with entries, stops and targets, and a spring that fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what springs and upthrusts are, and why they happen.",
                     show="What springs and upthrusts are, and why"),
                dict(say="Then a spring long on a chart, with an entry, a stop, a target and a position size.",
                     show="A spring long, with full numbers"),
                dict(say="Next, the mirror image: an upthrust short.", show="An upthrust short"),
                dict(say="Then a spring that fails, and the clues that separate a spring from a real breakdown.",
                     show="A failed spring, and the warning clues"),
                dict(say="And finally, common mistakes, a checklist, and a quiz.",
                     show="Mistakes, a checklist and a quiz"),
            ]),
            dict(id="spring", chapter="What is a spring?", kind="cards", heading="What is a spring?", segs=[
                dict(say="Let's define the first setup.", show=None),
                dict(say="A spring happens in a sideways range, usually during accumulation. Price drops below the "
                         "range low, and then quickly comes back inside.", show="SPRING: a dip below the range that fails"),
                dict(say="It's a false breakdown. The break looked bearish, but sellers couldn't keep price down.",
                     show="A false breakdown"),
                dict(say="Some springs are just a wick below support. Others close below it for a candle or two before "
                         "they recover. The quicker the recovery, the stronger it looks.",
                     show="A wick or a few closes below, then back in"),
                dict(say="Wyckoff traders often look for a test afterwards: a pullback that makes a higher low, on lighter "
                         "volume, above the spring low.", show="Then often a test: higher low, lighter volume"),
                dict(say="Not every accumulation has a spring. And not every dip below support is a spring. Many are "
                         "simply the start of a downtrend.", show="Not every dip below support is a spring"),
            ]),
            dict(id="upthrust", chapter="What is an upthrust?", kind="cards", heading="What is an upthrust?", segs=[
                dict(say="Now the mirror image.", show=None),
                dict(say="An upthrust happens at the top of a range. Price pushes above the range high, and then quickly "
                         "falls back inside.", show="UPTHRUST: a push above the range that fails"),
                dict(say="It's a false breakout. Buyers who chased the break are now trapped above resistance.",
                     show="A false breakout that traps buyers"),
                dict(say="When it happens late in a distribution range, it's called an upthrust after distribution, or "
                         "UTAD.", show="Late in distribution = UTAD"),
                dict(say="Upthrusts can also appear earlier in a range. The name changes, but the idea is the same: a "
                         "break that couldn't hold.", show="Same idea: a break that couldn't hold"),
            ]),
            dict(id="why", chapter="Why they happen", kind="cards", heading="Why they happen", segs=[
                dict(say="Why would price break a level and then reverse so fast?", show=None),
                dict(say="Many traders put their stop-losses just below an obvious support level. When price breaks "
                         "it, those stops turn into sell orders.", show="Stops cluster below obvious support"),
                dict(say="Breakout traders also sell the break. So there's a burst of selling exactly where large "
                         "buyers may want to buy.", show="Breakout sellers add to the burst"),
                dict(say="If big buyers absorb all that selling, price has nowhere to go but back up. The sellers who "
                         "just sold are now trapped, and their exits push price higher.",
                     show="Selling absorbed = trapped sellers"),
                dict(say="You may have seen the same idea in the market structure lessons, called a liquidity sweep or "
                         "a stop run. Wyckoff described it long before those names existed.",
                     show="The same idea as a liquidity sweep"),
                dict(say="That's the story. Remember, nobody can see the orders behind a candle. It's a likely "
                         "explanation, not a fact.", show="A likely story, not a fact"),
            ]),
            dict(id="springchart", chapter="A spring long", kind="pattern", fixed=True, heading="A spring long",
                 path=_SP_PATH, noise=0.012, volume=True, vol=_SP_VOL,
                 marks=_sp_levels(4, 5) + [_wp(28, "low", "SPRING 48", 3, "accent"),
                                           _wp(32, "low", "TEST", 5, "accent")],
                 segs=[
                     dict(upto=28, phase=1, label="ILLUSTRATIVE EXAMPLE",
                          say="Here's an illustrative range with volume, in example numbers. Price swings between a range "
                              "low at fifty and a range top at sixty."),
                     dict(upto=29, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="Then price breaks below fifty, down to forty eight, on a jump in volume."),
                     dict(upto=30, phase=3, label="ILLUSTRATIVE EXAMPLE",
                          say="That's the spring low. On the very next candle, price is back inside the range, above "
                              "fifty."),
                     dict(upto=30, phase=4, label="ILLUSTRATIVE EXAMPLE",
                          say="Here's the plan. Buy at fifty one, back inside the range. Put the stop at forty seven, "
                              "below the spring low. If price goes back below the spring, the idea is wrong."),
                     dict(upto=34, phase=5, label="ILLUSTRATIVE EXAMPLE",
                          say="The target is fifty nine, just under the range top, which is two R. Price pulls back in a "
                              "test, holding above the spring low on light volume."),
                     dict(upto=42, phase=5, label="ILLUSTRATIVE EXAMPLE",
                          say="Then it rallies to the range top, and the target is hit. In this example the spring "
                              "worked. Soon you'll see one that didn't."),
                 ]),
            dict(id="entries", chapter="Three ways to enter", kind="compare", heading="Three ways to enter a spring",
                 cols=["", "When you buy", "Trade-off"],
                 rows=[["Aggressive", "As price closes back inside", "Best price, most false signals"],
                       ["The test", "After a higher low on light volume", "More proof, can be missed"],
                       ["Strength", "After a sign of strength or LPS", "Most proof, worst price"]],
                 segs=[
                     dict(rows=0, say="There's more than one way to enter after a spring. Each one is a trade-off."),
                     dict(rows=1, say="Aggressive. You buy as soon as price closes back inside the range. You get the best "
                                      "price and the tightest stop, but more of these trades fail."),
                     dict(rows=2, say="The test. You wait for a pullback that makes a higher low, on lighter volume. You "
                                      "get more proof, but sometimes price never comes back, and you miss it."),
                     dict(rows=3, say="Strength. You wait for a sign of strength, or a last point of support. That's the "
                                      "most proof, but the entry is higher and the stop is further away."),
                 ]),
            dict(id="springrisk", chapter="The spring trade in $", kind="cards", fixed=True,
                 heading="The spring trade (example numbers)", segs=[
                     dict(say="Now the numbers for the spring long. The example account is five thousand dollars, and "
                              "the rule is to risk one percent, which is fifty dollars.",
                          show="Account $5,000 · risk 1% = $50"),
                     dict(say="The entry is fifty one, and the stop is forty seven, one dollar below the spring low. "
                              "That's four dollars of risk per share.", show="Entry $51 · stop $47 = $4 a share"),
                     dict(say="Fifty divided by four is twelve point five, so you round down to twelve shares, risking "
                              "forty eight dollars.", show="$50 ÷ $4 = 12.5 → 12 shares, risk $48"),
                     dict(say="Two R is eight dollars above the entry, at fifty nine, just under the range top at sixty.",
                          show="Target 2R: $51 + $8 = $59"),
                     dict(say="If it works, that's ninety six dollars before fees. If it fails, it's a loss of about "
                              "forty eight, plus fees and slippage.", show="Win +$96 · loss −$48 (before fees)"),
                     dict(say="Notice where the stop is. It's beyond the spring's extreme, so it only triggers if the "
                              "story is clearly wrong.", show="Stop beyond the extreme = clearly wrong if hit"),
                 ]),
            dict(id="utchart", chapter="An upthrust short", kind="pattern", fixed=True, heading="An upthrust short",
                 path=_SP_PATH, dir="bear", noise=0.012, volume=True, vol=_SP_VOL,
                 marks=_sp_levels(3, 4, bear=True) + [_wp(28, "low", ["SPRING", "UPTHRUST 62"], 2, "accent")],
                 segs=[
                     dict(upto=29, phase=1, label="ILLUSTRATIVE EXAMPLE",
                          say="Now the mirror image, on another illustrative chart. The range runs from fifty to sixty. "
                              "Price pushes above sixty, up to sixty two."),
                     dict(upto=30, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="That's the upthrust. On the next candle, price is back inside the range, below sixty."),
                     dict(upto=30, phase=3, label="ILLUSTRATIVE EXAMPLE",
                          say="The short plan: sell at fifty nine, with a stop at sixty three, above the upthrust high."),
                     dict(upto=42, phase=4, label="ILLUSTRATIVE EXAMPLE",
                          say="The target is fifty one, near the range low, which is two R. Here, price falls back "
                              "through the range and reaches it."),
                     dict(upto=42, phase=4, label="ILLUSTRATIVE EXAMPLE",
                          say="Short selling has extra risks, like borrowing costs and fast squeezes higher. Check how "
                              "your broker handles short positions before you ever try one."),
                 ]),
            dict(id="utrisk", chapter="The upthrust short in $", kind="flow", fixed=True,
                 heading="The upthrust short (example numbers)",
                 nodes=[("Risk", "$5,000 × 1% = $50"), ("Short entry", "Sell at $59"), ("Stop", "$63 = $4 a share"),
                        ("Size", "$50 ÷ $4 → 12 shares"), ("Target 2R", "$59 − $8 = $51")],
                 segs=[
                     dict(upto=0, say="The short in example numbers. Same account, five thousand dollars, and the same "
                                      "one percent risk: fifty dollars."),
                     dict(upto=1, say="You sell short at fifty nine, after price falls back inside the range."),
                     dict(upto=2, say="The stop is at sixty three, one dollar above the upthrust high. That's four dollars "
                                      "of risk per share."),
                     dict(upto=3, say="Fifty divided by four is twelve point five, so you round down to twelve shares, "
                                      "risking forty eight dollars."),
                     dict(upto=4, say="Two R is eight dollars below the entry, at fifty one."),
                     dict(upto=4, note="Win +$96 · loss −$48, before fees and borrowing costs.",
                          say="If it works, that's ninety six dollars before costs. If price climbs back above the "
                              "upthrust, you lose about forty eight, plus costs."),
                 ]),
            dict(id="failed", chapter="A failed spring", kind="pattern", fixed=True, heading="A failed spring",
                 path=_SP_FAIL, noise=0.012, volume=True, vol=[[28, 2.2], [35, 2.0], [36, 2.4]],
                 marks=_sp_levels(3, 3)[:4] + [_wp(28, "low", "SPRING?", 2, "accent"),
                                               {"kind": "text", "x": 35, "y": _wy(55), "text": "STOP HIT: −$48",
                                                "color": "stop", "ha": "left", "phase": 4}],
                 segs=[
                     dict(upto=29, phase=1, label="ILLUSTRATIVE EXAMPLE",
                          say="Now an honest example of failure, in the same example numbers. Same range, fifty to sixty. "
                              "Price dips to forty eight."),
                     dict(upto=30, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="And it comes back inside the range. It looks just like a spring."),
                     dict(upto=33, phase=3, label="ILLUSTRATIVE EXAMPLE",
                          say="The same plan: buy at fifty one, stop at forty seven. But the bounce is weak, and price "
                              "can't get away from the range low."),
                     dict(upto=41, phase=4, label="ILLUSTRATIVE EXAMPLE",
                          say="Then sellers return on heavy volume, and price falls straight through the spring low. The "
                              "stop at forty seven is hit, for a loss of about forty eight dollars, plus costs."),
                     dict(upto=41, phase=4, label="ILLUSTRATIVE EXAMPLE",
                          say="That's not a mistake. It's the planned loss. Without the stop, this trade would have kept "
                              "falling."),
                 ]),
            dict(id="clues", chapter="Spring or breakdown?", kind="compare", heading="Spring or real breakdown?",
                 cols=["", "More like a spring", "More like a breakdown"],
                 rows=[["Recovery", "Back inside within 1-3 candles", "Stays below the level"],
                       ["Volume", "Heavy on the dip, light on the test", "Heavy, and keeps coming"],
                       ["Bounce", "Strong, moves away from support", "Weak, hugs the level"],
                       ["Bigger trend", "Range after a long fall", "Clear downtrend still in charge"]],
                 segs=[
                     dict(rows=0, say="So how can you tell a spring from a real breakdown? You can't be sure, but there are "
                                      "clues."),
                     dict(rows=1, say="Recovery. A spring usually gets back inside the range quickly. A breakdown stays "
                                      "below."),
                     dict(rows=2, say="Volume. A spring often has heavy volume on the dip, then light volume on the test. "
                                      "In a breakdown, heavy selling keeps coming."),
                     dict(rows=3, say="The bounce. After a spring, price moves away from support with some strength. In "
                                      "our failed example, the bounce was weak and hugged the level."),
                     dict(rows=4, say="The bigger picture. A spring makes more sense in a range that comes after a long fall. "
                                      "In a strong downtrend, dips below support often just keep going."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes traders make most often with these setups.", show=None),
                dict(say="Calling every break a spring. If you buy every dip below support, you'll be buying a lot of "
                         "real breakdowns.", show="1. Calling every break a spring"),
                dict(say="Putting the stop inside the range, or right at the spring low, where normal noise can hit it.",
                     show="2. Stop too tight, at or above the low"),
                dict(say="Moving the stop lower when price comes back down. The spring low is where the idea is wrong. "
                         "Respect it.", show="3. Moving the stop when it's threatened"),
                dict(say="Ignoring the range size. If the range is small, a two R target may not even fit before the "
                         "range top.", show="4. Not checking the target fits"),
                dict(say="Thinking this works every time. Nothing does. Springs and upthrusts fail often, which is why "
                         "the size comes from your risk rule.", show="5. Expecting it to always work"),
            ]),
            dict(id="checklist", chapter="A spring checklist", kind="flow", heading="A spring checklist",
                 nodes=[("Range", "Clear, after a trend"), ("Break", "Below the range low"), ("Reclaim", "Back inside fast"),
                        ("Plan", "Stop beyond the low"), ("Fit", "Room for 2R?")],
                 segs=[
                     dict(upto=0, say="Here's a simple checklist to test on past charts. It's a framework to test, not a "
                                      "rule that wins on its own. First, is there a clear range, after a big trend?"),
                     dict(upto=1, say="Second, has price broken below the range low? For an upthrust, above the range "
                                      "high."),
                     dict(upto=2, say="Third, has it come back inside quickly, ideally within one to three candles?"),
                     dict(upto=3, say="Fourth, can you place a stop beyond the extreme, and size the trade from your risk "
                                      "rule?"),
                     dict(upto=4, say="And fifth, is there room for a sensible target, like two R, before the other side "
                                      "of the range?"),
                     dict(upto=4, note="Any answer is no? Then it's no trade.",
                          say="If any answer is no, skip it. Test it with bar replay first, then on a demo account. This "
                              "is education, not financial advice."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Risk $50. Entry $51, stop $47. How many shares?",
                          options=["4", "12", "50"], answer=1, tag="POSITION SIZE"),
                     dict(text="After your spring entry, price falls back below the spring low. What now?",
                          options=["The idea is wrong: the stop exits", "Buy more, it's cheaper",
                                   "Move the stop lower"], answer=0, tag="FAILED SPRING"),
                     dict(text="Price pushes above the range high, then quickly falls back inside. This is...",
                          options=["A spring", "An upthrust", "A sign of strength"], answer=1, tag="NAME IT"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You risk fifty dollars. The entry is fifty one dollars, and the "
                             "stop is forty seven. How many shares? A, four. B, twelve. Or C, fifty.",
                          "The answer is B, twelve.",
                          "The risk per share is four dollars. Fifty divided by four is twelve point five, and you round "
                          "down to twelve shares.") +
                       _q(1, "Question two. After your spring entry, price falls back below the spring low. What now? A, "
                             "the idea is wrong, and the stop takes you out. B, buy more, because it's cheaper. Or C, move "
                             "the stop lower.",
                          "The answer is A.",
                          "The spring low is where the idea is proven wrong. Taking the planned loss is the whole point "
                          "of the stop.") +
                       _q(2, "Question three. Price pushes above the range high, then quickly falls back inside. What is "
                             "this? A, a spring. B, an upthrust. Or C, a sign of strength.",
                          "The answer is B, an upthrust.",
                          "An upthrust is a false breakout above resistance. A spring is the mirror image, below "
                          "support.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A spring is a false break below a range that quickly recovers. An upthrust is a false break "
                         "above it.", show="Spring below, upthrust above"),
                dict(say="They often happen where stops cluster, and they trap traders who chased the break.",
                     show="They trap traders who chased the break"),
                dict(say="A plan needs an entry, a stop beyond the extreme, a target that fits, and a size from your "
                         "risk rule.", show="Entry, stop beyond the extreme, target, size"),
                dict(say="Springs fail too. Quick recovery, the volume and the bigger trend are clues, not promises.",
                     show="Clues, not promises: springs fail too"),
                dict(say="Test these setups on past charts and on a demo before any real money.",
                     show="Test on past charts and a demo first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll use three alternative chart types to study trends: point and figure, "
                         "renko and Heikin-Ashi.", show="Next: Trend Analysis with P&F, Renko and Heikin-Ashi"),
                dict(say="Every lesson on these methods is in the Advanced Methods playlist: Harmonics, Elliott and "
                         "Wyckoff.", show="All lessons: the Advanced Methods playlist"),
                dict(say="Thanks for watching, and see you in lesson nine.", show="See you in lesson 9"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-90  (topics 507, 508, 509)
    "a90_pf_renko_heikin_trend": dict(
        code="A-90", track="A", topics=[507, 508, 509], playlist=ADVANCED,
        title="Trend Analysis with P&F, Renko and Heikin-Ashi",
        titles=["Trend Analysis with Point and Figure, Renko and Heikin-Ashi: Settings and Signals",
                "P&F Double-Top Breakouts, Renko Brick Size and Heikin-Ashi Trends (Advanced Lesson 9)",
                "Noise-Filtering Charts for Trends, Honestly: Box Size, Bricks and Averaged Prices"],
        thumb=("P&F, RENKO", "& HEIKIN-ASHI", "FOR TRENDS"), thumb_tag="ADVANCED 9",
        thumb_setup="impulse", panel_tag="ADVANCED\nlesson 9",
        level="Advanced Methods - lesson 9", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("Investopedia - testing point-and-figure patterns",
                  "https://www.investopedia.com/articles/trading/07/point-figure.asp"),
                 ("LuxAlgo - point and figure", "https://www.luxalgo.com/library/concept/point-and-figure/")],
        extra_tags=["point and figure trend analysis", "point and figure double top breakout", "renko brick size",
                    "renko trend trading", "heikin ashi trend", "heikin ashi formula", "box size reversal amount",
                    "noise filtering charts", "advanced technical analysis"],
        hashtags=["#pointandfigure", "#renko", "#heikinashi", "#technicalanalysis"],
        summary=("Lesson 9 and the final lesson of the Advanced Methods playlist of the ShinobiMaster Trading "
                 "Academy. Use point and figure, renko and Heikin-Ashi charts for trend analysis: how box size and "
                 "the reversal amount change a P&F chart, what a double-top breakout is, how renko brick size "
                 "filters pullbacks, and how Heikin-Ashi candles are calculated, why they show trends smoothly, and "
                 "why their prices are not real fill prices. Example numbers, honest limits, a routine, a quiz and "
                 "a recap of the whole Advanced Methods section. Not financial advice."),
        objectives=["Why traders filter noise to judge a trend",
                    "P&F box size, reversal amount and double-top breakouts",
                    "Renko brick size, and what a pullback looks like",
                    "The Heikin-Ashi calculation, with example numbers",
                    "Why Heikin-Ashi prices aren't real fill prices",
                    "A trend routine, a quiz, and a section recap"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_HA_PATH, noise=0.02, brick=0.05,
                 segs=[
                     dict(upto=38, label="AN EXAMPLE PRICE CHART",
                          say="Is this market trending? On normal candles, the answer gets lost in the noise: red "
                              "candles in uptrends, wicks everywhere."),
                     dict(style="heikin", label="THE SAME DATA, HEIKIN-ASHI",
                          say="Here's the same data with averaged candles. The trend legs suddenly look like long runs of "
                              "one colour."),
                     dict(style="renko", label="THE SAME DATA, RENKO",
                          say="And here it is as renko bricks. Welcome back to Advanced Methods. Today you'll use point "
                              "and figure, renko and Heikin-Ashi to judge trends, and learn exactly what each one hides."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why traders filter noise when they judge a trend, and what it costs.",
                     show="Why filter noise, and what it costs"),
                dict(say="Then point and figure: box size, the reversal amount, and the double-top breakout.",
                     show="P&F: box size, reversal, double-top breakout"),
                dict(say="Next, renko: how brick size decides which pullbacks you see.",
                     show="Renko: brick size and pullbacks"),
                dict(say="Then Heikin-Ashi: the calculation, the trend clues, and why its prices aren't real.",
                     show="Heikin-Ashi: maths, trend clues, fake prices"),
                dict(say="And finally, a trend routine, a quiz, and a recap of the whole Advanced Methods section.",
                     show="A routine, a quiz, and a section recap"),
            ]),
            dict(id="why", chapter="Filtering for trends", kind="cards", heading="Filtering for trends", segs=[
                dict(say="You may have met these chart types already, in the chart-types lessons. Today the question is "
                         "different: how do they help you judge a trend?", show=None),
                dict(say="A trend is a series of higher highs and higher lows, or lower highs and lower lows. Noise is "
                         "every small wiggle that doesn't change that picture.", show="Trend = the swings. Noise = the wiggles."),
                dict(say="Point and figure and renko ignore time, and only draw something when price moves a set amount. "
                         "Heikin-Ashi keeps time, but averages each candle with the one before.",
                     show="P&F and renko: price only. HA: averaged."),
                dict(say="All three make trends easier to see. And all three pay for it in the same way: they react "
                         "later, and they hide detail.", show="Clearer trends = later signals, less detail"),
                dict(say="The settings you choose decide how much noise disappears. Change the setting, and you change "
                         "the trend you see.", show="Your setting decides what you see"),
            ]),
            dict(id="pfset", chapter="P&F: box and reversal", kind="compare", fixed=True,
                 heading="P&F: box size and reversal (example numbers)",
                 cols=["", "Box size", "Reversal", "Move needed to flip"],
                 rows=[["Small", "$0.50", "3 boxes", "$1.50"],
                       ["Medium", "$1", "3 boxes", "$3"],
                       ["Large", "$2", "3 boxes", "$6"],
                       ["1-box", "$1", "1 box", "$1"]],
                 segs=[
                     dict(rows=0, say="A point and figure chart has two settings. The box size is how far price must move "
                                      "to add one X or one O. The reversal amount is how many boxes it must move the "
                                      "other way to start a new column."),
                     dict(rows=1, say="With example numbers. A box of fifty cents and a three-box reversal: price must "
                                      "turn by one dollar fifty to start a new column. Lots of columns, lots of detail."),
                     dict(rows=2, say="A one dollar box with a three-box reversal needs a three dollar turn. The "
                                      "three-box reversal is the classic choice, used by many point and figure traders."),
                     dict(rows=3, say="A two dollar box needs a six dollar turn. Far fewer columns, and only the big swings "
                                      "remain."),
                     dict(rows=4, say="And a one-box reversal flips on every single box. It shows much more detail, and "
                                      "far more noise. Many platforms can also set the box size from volatility, so check "
                                      "how yours works."),
                 ]),
            dict(id="pfsignal", chapter="Double-top breakout", kind="cards", fixed=True,
                 heading="The double-top breakout (example numbers)", segs=[
                     dict(say="The most basic point and figure trend signal is the double-top breakout. Here it is with "
                              "example numbers: a one dollar box and a three-box reversal.", show=None),
                     dict(say="An X column rises to one hundred and five. Then an O column falls to one hundred and two.",
                          show="X column tops at $105 · O column to $102"),
                     dict(say="A new X column rises back to one hundred and five, the same level. Now there are two "
                              "X tops side by side: a double top.", show="Second X column also tops at $105"),
                     dict(say="If this column adds one more X, at one hundred and six, it has risen one box above the "
                              "previous X column. That's the double-top breakout, often read as a buy signal.",
                          show="X at $106 = one box above = double-top breakout"),
                     dict(say="The mirror image is the double-bottom breakdown: an O column falls one box below the "
                              "previous O column.", show="Mirror: O one box below the last O = breakdown"),
                     dict(say="Rising column tops and rising column bottoms describe an uptrend, just like higher highs "
                              "and higher lows on a candle chart.", show="Rising tops and bottoms = uptrend"),
                 ]),
            dict(id="pfchart", chapter="P&F on a chart", kind="pattern", fixed=True, heading="P&F on a chart",
                 path=_PF_PATH, noise=0.01, box=0.05,
                 marks=[{"kind": "hline", "y": 0.375, "label": "TOP OF BOTH X COLUMNS", "color": "level",
                         "dashed": True, "phase": 2},
                        {"kind": "hline", "y": 0.175, "label": "BOTTOM OF BOTH O COLUMNS", "color": "muted",
                         "dashed": True, "phase": 2}],
                 segs=[
                     dict(upto=35, phase=1, label="NORMAL CANDLES",
                          say="Here's an illustrative chart, first as normal candles. Two rallies stop at the same area, "
                              "two pullbacks stop at the same area, and then a third rally keeps going."),
                     dict(upto=35, phase=1, style="pf", label="POINT AND FIGURE",
                          say="Now the same data as point and figure. The whole chart is just five columns: three of "
                              "X's and two of O's."),
                     dict(upto=35, phase=2, style="pf", label="POINT AND FIGURE",
                          say="The first two X columns top out at the same box, and both O columns stop at the same box. "
                              "That's a range, drawn very clearly."),
                     dict(upto=35, phase=2, style="pf", label="POINT AND FIGURE",
                          say="Then the third X column climbs one box above the line. That's the double-top breakout, "
                              "and in this example the column keeps rising."),
                     dict(upto=35, phase=2, style="pf", label="POINT AND FIGURE",
                          say="But remember what's hidden. You can't see when the breakout happened, how fast it was, or "
                              "any wick that poked through the line. Plan the real order on a normal chart."),
                 ]),
            dict(id="renko", chapter="Renko: brick size", kind="cards", fixed=True,
                 heading="Renko: brick size (example numbers)", segs=[
                     dict(say="Renko has one main setting, the brick size. On most renko charts, a new brick in the same "
                              "direction needs one brick of movement, and a reversal needs two.", show=None),
                     dict(say="With example numbers. The brick is two dollars, and the last green brick runs from one "
                              "hundred to one hundred and two.", show="Brick $2 · last green brick $100 to $102"),
                     dict(say="A new green brick prints when price reaches one hundred and four.",
                          show="Next green brick: price reaches $104"),
                     dict(say="A red brick needs price to fall to ninety eight, two bricks below the top. Anything in "
                              "between draws nothing.", show="First red brick: price falls to $98"),
                     dict(say="So, with this setting, a pullback of three dollars from one hundred and two never shows up "
                              "at all. The trend looks unbroken.", show="A $3 pullback is invisible"),
                     dict(say="Small bricks show more pullbacks and more false flips. Big bricks show a smoother trend, "
                              "but turn later. Some platforms size bricks from the average true range.",
                          show="Small bricks: noisy. Big bricks: smooth, late."),
                 ]),
            dict(id="renkochart", chapter="Renko on a chart", kind="pattern", fixed=True, heading="Renko on a chart",
                 path=_RK_PATH, noise=0.01, brick=0.05,
                 segs=[
                     dict(upto=35, label="NORMAL CANDLES",
                          say="Here's another illustrative chart as normal candles: a rally, a small pullback, a bigger "
                              "rally, and then a fall."),
                     dict(upto=35, style="renko", label="RENKO BRICKS",
                          say="As renko bricks, the first rally is a run of green bricks. And the small pullback has "
                              "disappeared. It was less than two bricks, so no red brick was drawn."),
                     dict(upto=35, style="renko", label="RENKO BRICKS",
                          say="The trend only turns red when price falls two full bricks from the top. Many renko trend "
                              "traders stay with the trend until that first red brick."),
                     dict(upto=35, style="candles", label="NORMAL CANDLES",
                          say="But look back at the candles. By the time the first red brick printed, price was already "
                              "well below the top. That's the cost of a smooth trend: you give some back."),
                 ]),
            dict(id="hacalc", chapter="Heikin-Ashi maths", kind="flow", fixed=True,
                 heading="Heikin-Ashi maths (example numbers)",
                 nodes=[("Candle", "O 100 · H 104 · L 99 · C 103"), ("HA close", "406 ÷ 4 = 101.5"),
                        ("HA open", "(99 + 101) ÷ 2 = 100"), ("HA high", "max(104, 100, 101.5) = 104"),
                        ("HA low", "min(99, 100, 101.5) = 99")],
                 segs=[
                     dict(upto=0, say="Now Heikin-Ashi, step by step, with example numbers. A normal candle opens at one "
                                      "hundred, has a high of one hundred and four, a low of ninety nine, and closes at "
                                      "one hundred and three."),
                     dict(upto=1, say="The Heikin-Ashi close is the average of all four prices. They add up to four hundred "
                                      "and six. Divided by four, that's one hundred and one point five."),
                     dict(upto=2, say="The Heikin-Ashi open is the middle of the previous Heikin-Ashi candle's body. If it "
                                      "opened at ninety nine and closed at one hundred and one, that's one hundred."),
                     dict(upto=3, say="The high is the highest of the real high, the new open and the new close. Here, one "
                                      "hundred and four."),
                     dict(upto=4, say="And the low is the lowest of the real low, the new open and the new close. Here, "
                                      "ninety nine."),
                     dict(upto=4, note="Real close $103 · HA close $101.5: an average, not a trade.",
                          say="Notice the close. The market really closed at one hundred and three. The Heikin-Ashi "
                              "candle says one hundred and one point five, a price that no one may have traded at."),
                 ]),
            dict(id="hachart", chapter="Reading HA trends", kind="pattern", fixed=True, heading="Reading HA trends",
                 path=_HA_PATH, noise=0.02,
                 marks=[{"kind": "text", "x": 6, "y": 0.70, "text": "STRONG: FEW LOWER WICKS", "color": "up",
                         "phase": 2},
                        {"kind": "text", "x": 36, "y": 0.88, "text": "TURN: RED CANDLES", "color": "down",
                         "phase": 3}],
                 segs=[
                     dict(upto=38, phase=1, label="NORMAL CANDLES",
                          say="Here's an illustrative trend as normal candles. Two rising legs, a pullback, and then a "
                              "drop."),
                     dict(upto=38, phase=1, style="heikin", label="HEIKIN-ASHI",
                          say="As Heikin-Ashi, each leg becomes a long run of one colour. That's why traders like it for "
                              "judging trends."),
                     dict(upto=38, phase=2, style="heikin", label="HEIKIN-ASHI",
                          say="In a strong uptrend, many Heikin-Ashi candles are green with little or no lower wick. "
                              "Small bodies with wicks on both sides suggest the trend is slowing."),
                     dict(upto=38, phase=3, style="heikin", label="HEIKIN-ASHI",
                          say="When the trend turns, the candles turn red, often with no upper wick in a strong fall. But "
                              "the colour change comes later than on normal candles, because each candle is averaged with "
                              "the last."),
                 ]),
            dict(id="hafake", chapter="HA prices aren't real", kind="cards", fixed=True,
                 heading="Heikin-Ashi prices aren't real", segs=[
                     dict(say="This point matters so much that it gets its own chapter.", show=None),
                     dict(say="The Heikin-Ashi open and close are averages. In our example, the real close was one "
                              "hundred and three, and the Heikin-Ashi close was one hundred and one point five.",
                          show="Real close $103 · HA close $101.5"),
                     dict(say="You can't buy at one hundred and one point five if the market is at one hundred and three. "
                              "Real orders fill at real prices.", show="Orders fill at REAL prices only"),
                     dict(say="So a backtest that buys at Heikin-Ashi closes can look far better than real trading would "
                              "have been. Many platforms warn about this for non-standard charts.",
                          show="HA-price backtests can look too good"),
                     dict(say="Heikin-Ashi also hides gaps, because each open is built from the candle before.",
                          show="It hides gaps"),
                     dict(say="Use it to judge the trend. Then place entries, stops and targets from a normal candle "
                              "chart.", show="Judge the trend on HA. Plan on real candles."),
                 ]),
            dict(id="compare", chapter="The three side by side", kind="compare", heading="For trend analysis",
                 cols=["", "P&F", "Renko", "Heikin-Ashi"],
                 rows=[["Main setting", "Box size, reversal", "Brick size", "None (some add smoothing)"],
                       ["Trend clue", "Rising column tops", "Runs of one brick colour", "Runs of one colour"],
                       ["Signal", "Double-top breakout", "First opposite brick", "Colour change, wicks"],
                       ["Hides", "Time, speed, wicks", "Time, wicks, small pullbacks", "Real open and close, gaps"]],
                 segs=[
                     dict(rows=0, say="Let's put the three side by side, as trend tools."),
                     dict(rows=1, say="Settings. Point and figure has a box size and a reversal amount. Renko has a brick "
                                      "size. Standard Heikin-Ashi has no setting at all, though some versions add extra "
                                      "smoothing."),
                     dict(rows=2, say="Trend clues. Rising column tops and bottoms on point and figure. Long runs of one "
                                      "colour on renko and Heikin-Ashi."),
                     dict(rows=3, say="Common signals. A double-top breakout, the first opposite brick, or a colour change "
                                      "with the wicks."),
                     dict(rows=4, say="And what each one hides. Time and speed for point and figure and renko, and real "
                                      "prices for Heikin-Ashi."),
                 ]),
            dict(id="fail", chapter="When they fail", kind="cards", heading="When they fail", segs=[
                dict(say="Let's be honest about where these trend tools go wrong.", show=None),
                dict(say="Sideways markets. All three flip back and forth in a range, giving one false trend signal after "
                         "another.", show="Ranges: flip after flip"),
                dict(say="Size shopping. Change the box or brick size until the past looks perfect, and the setting "
                         "won't work on new data.", show="Tuning the size until the past looks perfect"),
                dict(say="The last brick or column isn't final. It depends on where price closes, so the live picture can "
                         "change before the period ends.", show="The latest brick or column can still change"),
                dict(say="Late exits. Waiting for two bricks, three boxes, or a colour change means giving back part of "
                         "every trend.", show="Late exits: you give some back"),
                dict(say="Nothing works every time. A clean trend chart is still only a picture of past prices.",
                     show="A clean picture of the past, not the future"),
            ]),
            dict(id="routine", chapter="A trend routine", kind="flow", heading="A trend routine",
                 nodes=[("Pick one", "P&F, renko or HA"), ("Fix it", "One setting, written"),
                        ("Trend?", "Up, down or none"), ("Plan", "On real candles"), ("Replay", "Record, then demo")],
                 segs=[
                     dict(upto=0, say="Here's a routine to test. First, pick just one of the three tools."),
                     dict(upto=1, say="Second, choose one setting, write it down, and don't change it during the test."),
                     dict(upto=2, say="Third, use it to answer one question only: is the trend up, down, or is there no "
                                      "clear trend?"),
                     dict(upto=3, say="Fourth, if there is a trend, plan the actual trade on normal candles: the real entry, "
                                      "a stop where the idea is wrong, and a size from your risk rule."),
                     dict(upto=4, say="Fifth, replay many past periods, record the results including the losers, and then "
                                      "try it on a demo account. This is education, not financial advice."),
                     dict(upto=4, note="The filter answers 'which way?'. Real candles answer 'where exactly?'.",
                          say="Think of it this way. The filtered chart answers which way. The real chart answers where "
                              "exactly."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="P&F: $1 box, 3-box reversal. X column tops at 110. Price falls to 108. New O column?",
                          options=["Yes", "No, it needs 107", "Only on daily charts"], answer=1, tag="P&F REVERSAL"),
                     dict(text="O 100, H 104, L 99, C 103. What is the Heikin-Ashi close?",
                          options=["101.5", "103", "104"], answer=0, tag="DO THE MATH"),
                     dict(text="Renko $2 bricks. Last green brick 100 to 102. Price falls to 99. New red brick?",
                          options=["Yes, one red brick", "No, it needs 98", "Yes, two red bricks"], answer=1,
                          tag="RENKO BRICKS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A point and figure chart uses a one dollar box and a three-box "
                             "reversal. An X column tops at one hundred and ten. Then price falls to one hundred and eight. "
                             "Is a new O column drawn? A, yes. B, no, it needs one hundred and seven. Or C, only on daily "
                             "charts.",
                          "The answer is B.",
                          "Three boxes of one dollar is a three dollar turn. From one hundred and ten, price must fall to "
                          "one hundred and seven before an O column starts.") +
                       _q(1, "Question two. A candle opens at one hundred, has a high of one hundred and four, a low of "
                             "ninety nine, and closes at one hundred and three. What is the Heikin-Ashi close? A, one "
                             "hundred and one point five. B, one hundred and three. Or C, one hundred and four.",
                          "The answer is A, one hundred and one point five.",
                          "The four prices add up to four hundred and six, and four hundred and six divided by four is "
                          "one hundred and one point five. The real close was one hundred and three.") +
                       _q(2, "Question three. A renko chart uses two dollar bricks. The last green brick runs from one "
                             "hundred to one hundred and two. Price falls to ninety nine. Is a red brick drawn? A, yes, "
                             "one red brick. B, no, it needs ninety eight. Or C, yes, two red bricks.",
                          "The answer is B.",
                          "A reversal needs two bricks, four dollars from the top at one hundred and two. That's ninety "
                          "eight, so at ninety nine nothing new is drawn.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="Point and figure uses a box size and a reversal amount. A double-top breakout is an X column "
                         "one box above the last X column.", show="P&F: box, reversal, double-top breakout"),
                dict(say="Renko's brick size decides which pullbacks you see. A reversal needs two bricks.",
                     show="Renko: brick size hides small pullbacks"),
                dict(say="Heikin-Ashi averages each candle. Its close is the average of open, high, low and close.",
                     show="HA close = (O + H + L + C) ÷ 4"),
                dict(say="Heikin-Ashi prices aren't real fill prices. Plan every order on normal candles.",
                     show="HA prices aren't fill prices"),
                dict(say="All three filter noise and react later. Test one setting on past charts and on a demo first.",
                     show="They filter noise and lag. Test first."),
            ]),
            dict(id="section", chapter="Section recap", kind="cards", heading="Advanced Methods: the recap", segs=[
                dict(say="This was the last lesson of the Advanced Methods playlist, so let's look back at the whole "
                         "section.", show=None),
                dict(say="Harmonic patterns use Fibonacci ratios between swings to mark possible turning zones, and they "
                         "need clear rules for when a pattern is invalid.", show="Harmonics: ratios, zones, invalidation"),
                dict(say="Elliott Wave describes trends as five waves and corrections as three, with three hard rules "
                         "that can prove a count wrong.", show="Elliott: 5 waves, 3 back, 3 hard rules"),
                dict(say="Wyckoff reads ranges as accumulation or distribution, with springs and upthrusts as the key "
                         "tests.", show="Wyckoff: ranges, springs and upthrusts"),
                dict(say="And point and figure, renko and Heikin-Ashi filter noise to show the trend.",
                     show="P&F, renko, HA: filtered trends"),
                dict(say="One idea runs through all of it. These are ways to describe the market, not to predict it. "
                         "Every one of them needs a stop, a size, and testing.",
                     show="Describe, don't predict. Stop, size, test."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next, we start a new playlist, Options and Pro Strategies. The first lesson is statistical "
                         "arbitrage and pairs trading.", show="Next: Statistical Arbitrage and Pairs Trading"),
                dict(say="You'll find it, and every lesson after it, in the Options and Pro Strategies playlist.",
                     show="New playlist: Options & Pro Strategies"),
                dict(say="There's one more Advanced Methods lesson later in the course, on the Wolfe Wave. Thanks "
                         "for watching, and see you in the next playlist.", show="See you in the next playlist"),
            ]),
        ],
    ),
}
