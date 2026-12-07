"""lessons_part_a17.py - A-95 of the ShinobiMaster Trading Academy (see lessons_course.py for the format).

A-95 The Wolfe Wave (added Dec 6, 2026 at the owner's request). Track A, posts right after A-94.
Topic 534 (a new topic number: 528-533 are the extra candlestick Shorts).
"""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

ADVANCED = "Advanced Methods: Harmonics, Elliott & Wyckoff"


# ---------------------------------------------------------------- example price map
# Every narrated number is an EXAMPLE number. Price 100 -> y 0.10, price 134 -> y 0.78.
def _w(price):
    return round(0.10 + (price - 100) * 0.02, 4)


# Bullish Wolfe Wave, checked:
#   point 1 = 120 (candle 4), point 2 = 134 (candle 9), point 3 = 112 (candle 15), point 4 = 124 (candle 20)
#   1-3 line: 120 -> 112 over 11 candles = -8/11 a candle. At candle 26 it is at 104.
#   2-4 line: 134 -> 124 over 11 candles = -10/11 a candle (steeper, so the two lines squeeze together).
#   point 5 = 102 at candle 26: 2 below the 1-3 line (the overshoot).
#   entry 104 (candle 27 closes back up), stop 100, risk 4.
#   1-4 line: 120 -> 124 over 16 candles = +0.25 a candle. At candle 32 it is at 127 = the target. Reward 23.
_WW = [[0, _w(128)], [4, _w(120)], [9, _w(134)], [15, _w(112)], [20, _w(124)], [26, _w(102)], [27, _w(104)],
       [32, _w(127)], [34, _w(125)]]
# The same pattern, failing: after the entry price turns down and falls through the stop at 100.
_WW_FAIL = [[0, _w(128)], [4, _w(120)], [9, _w(134)], [15, _w(112)], [20, _w(124)], [26, _w(102)], [27, _w(104)],
            [29, _w(105)], [33, _w(95)], [35, _w(96.5)]]


def _pt(at, where, label, phase, color=None):
    m = {"kind": "point", "at": at, "where": where, "label": label, "phase": phase}
    if color:
        m["color"] = color
    return m


def _points(phase0=1, step=False, prices=False):
    """Points 1-5. step=True: each point appears in its own phase (1..5)."""
    lab = [["1 (120)", "1 (120)"], ["2 (134)", "2 (106)"], ["3 (112)", "3 (128)"], ["4 (124)", "4 (116)"],
           ["5 (102)", "5 (138)"]] if prices else ["1", "2", "3", "4", "5"]
    spots = [(4, "low"), (9, "high"), (15, "low"), (20, "high"), (26, "low")]
    return [_pt(at, wh, lab[k], (phase0 + k) if step else phase0) for k, (at, wh) in enumerate(spots)] + [_ROOM]


def _line13(phase, x1=27):
    return {"kind": "seg", "x0": 4, "y0": _w(120), "x1": x1, "y1": _w(120 - 8 / 11 * (x1 - 4)),
            "color": "accent", "phase": phase}


def _line24(phase):
    return {"kind": "seg", "x0": 9, "y0": _w(134), "x1": 25, "y1": _w(134 - 10 / 11 * 16), "color": "accent",
            "phase": phase}


def _line14(phase):
    return {"kind": "seg", "x0": 4, "y0": _w(120), "x1": 34, "y1": _w(127.5), "color": "target", "dashed": True,
            "phase": phase}


def _trade(entry_phase, target_phase, bear=False):
    def lab(a, b):
        return [a, b] if bear else a
    return [{"kind": "hline", "y": _w(104), "x0": 27, "label": lab("BUY 104", "SELL 136"), "color": "entry",
             "phase": entry_phase},
            {"kind": "hline", "y": _w(100), "x0": 27, "label": lab("STOP 100", "STOP 140"), "color": "stop",
             "phase": entry_phase},
            {"kind": "hline", "y": _w(127), "x0": 27, "label": lab("TARGET 127", "TARGET 113"), "color": "target",
             "phase": target_phase}]


# an empty label high above the chart: it gives the heading (top-left) room above point 2
_ROOM = {"kind": "text", "x": 0, "y": 0.98, "text": " ", "phase": 1}


LESSONS = {
    # ------------------------------------------------------------------ A-95  (topic 534)
    "a95_wolfe_wave": dict(
        code="A-95", track="A", topics=[534], playlist=ADVANCED,
        title="The Wolfe Wave",
        titles=["The Wolfe Wave Explained: Points 1 to 5, the Entry, the Stop and the 1-4 Target Line",
                "How to Draw and Trade a Wolfe Wave, With Example Numbers (Advanced Methods)",
                "Wolfe Wave Pattern, Honestly: The Rules, a Worked Trade, and When It Fails"],
        thumb=("THE WOLFE", "WAVE", "POINTS 1 TO 5"), thumb_tag="ADVANCED",
        thumb_setup="trendline", panel_tag="ADVANCED\nWolfe Wave",
        level="Advanced Methods - bonus lesson", seo_setup=None,
        extra_tags=["wolfe wave", "wolfe wave pattern", "wolfe wave trading", "how to draw a wolfe wave",
                    "wolfe wave strategy", "bullish wolfe wave", "bearish wolfe wave", "1-4 line target",
                    "advanced chart patterns", "advanced technical analysis"],
        hashtags=["#wolfewave", "#chartpatterns", "#technicalanalysis", "#priceaction"],
        summary=("A bonus lesson in the Advanced Methods playlist of the ShinobiMaster Trading Academy. Learn the "
                 "Wolfe Wave: how to find points 1 to 5, how to draw the 1-3 and 2-4 lines, why point 5 breaks "
                 "past the 1-3 line, and how traders use the 1-4 line as a target. A full worked trade with example "
                 "numbers, the bearish version, a failed pattern, a comparison with the wedge, honest limits, a "
                 "checklist and a quiz. Every chart is an illustrative example. Not financial advice."),
        objectives=["What a Wolfe Wave is",
                    "Points 1 to 5, one swing at a time",
                    "The 1-3 line, the 2-4 line, and the rules",
                    "The entry at point 5, the stop and the 1-4 target",
                    "The bearish version and a failed pattern",
                    "Honest limits, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_WW, noise=0.012,
                 marks=[_line13(2, 26), _line24(2), _ROOM],
                 segs=[
                     dict(upto=27, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Look at this falling market. Each swing is smaller than the last, and the lows and highs "
                              "squeeze into a narrowing shape."),
                     dict(upto=27, phase=2, label="AN EXAMPLE PRICE CHART",
                          say="Then price pokes below the bottom line, and turns. Some traders see a pattern here with "
                              "five clear points, and a planned way to trade it."),
                     dict(upto=35, phase=2, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Advanced Methods. Today's bonus lesson is the Wolfe Wave: how to draw it, "
                              "how to plan the trade, and when it fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a Wolfe Wave is, and the simple idea behind it.", show="What a Wolfe Wave is"),
                dict(say="Then the five points, drawn on a chart one swing at a time.",
                     show="Points 1 to 5, one swing at a time"),
                dict(say="Next, the two lines and the rules that make the pattern valid.",
                     show="The 1-3 line, the 2-4 line, and the rules"),
                dict(say="Then a full trade plan with example numbers: the entry, the stop, and the target line.",
                     show="Entry, stop and the 1-4 target"),
                dict(say="And finally, the bearish version, a failed pattern, the honest limits, and a quiz.",
                     show="Bearish version, failure, limits and a quiz"),
            ]),
            dict(id="what", chapter="What a Wolfe Wave is", kind="cards", heading="What a Wolfe Wave is", segs=[
                dict(say="A Wolfe Wave is a five point price pattern. It's named after the trader Bill Wolfe, who "
                         "made it popular.", show="A five point pattern, named after Bill Wolfe"),
                dict(say="It's built from five swings, highs and lows, that squeeze together, a bit like a wedge.",
                     show="Five swings that squeeze together"),
                dict(say="The idea is that the last swing goes a little too far. When that over-stretched move snaps "
                         "back, traders look for an entry.", show="The last swing goes too far, then snaps back"),
                dict(say="It can be bullish, at the end of a fall, or bearish, at the end of a rise.",
                     show="Bullish after a fall, bearish after a rise"),
                dict(say="Traders look for it on many timeframes, from fifteen minute charts to daily charts. The rules "
                         "are the same. Only the size of the swings changes.", show="Any timeframe, same rules"),
                dict(say="Like every pattern, it describes what price did. It doesn't promise what price will do next.",
                     show="It describes, it doesn't predict"),
            ]),
            dict(id="points", chapter="The five points", kind="pattern", path=_WW, noise=0.012,
                 heading="THE FIVE POINTS (EXAMPLE)", marks=_points(1, step=True),
                 segs=[
                     dict(upto=5, phase=1,
                          say="This is a bullish Wolfe Wave, on an illustrative example chart. Point one is a swing low "
                              "in a falling market."),
                     dict(upto=10, phase=2,
                          say="Point two is the next swing high, the bounce after point one."),
                     dict(upto=16, phase=3,
                          say="Point three is a new swing low, lower than point one. Sellers are still pushing."),
                     dict(upto=21, phase=4,
                          say="Point four is the next swing high. It stays below point two, but it climbs back above "
                              "point one. That overlap is part of the pattern."),
                     dict(upto=27, phase=5,
                          say="Point five is the last swing low, lower than point three. This is where the trade idea "
                              "starts."),
                 ]),
            dict(id="lines", chapter="Drawing the two lines", kind="pattern", path=_WW, noise=0.012,
                 heading="THE 1-3 AND 2-4 LINES", marks=_points(1) + [_line13(2), _line24(3)],
                 segs=[
                     dict(upto=27, phase=1,
                          say="Now we draw two lines through the points we already have."),
                     dict(upto=27, phase=2,
                          say="The first line connects point one and point three. It's the lower line, and we extend it "
                              "to the right."),
                     dict(upto=27, phase=3,
                          say="The second line connects point two and point four. It's the upper line."),
                     dict(upto=27, phase=3,
                          say="Notice the upper line falls faster than the lower line. The two lines squeeze together, "
                              "so the swings are getting smaller. That squeeze is what you want to see."),
                 ]),
            dict(id="rules", chapter="The rules", kind="compare", fixed=True,
                 heading="Wolfe Wave rules (common version)",
                 cols=["", "Bullish", "Bearish"],
                 rows=[["Point 3", "Lower than point 1", "Higher than point 1"],
                       ["Point 4", "Above point 1, below point 2", "Below point 1, above point 2"],
                       ["The lines", "1-3 and 2-4 squeeze together", "1-3 and 2-4 squeeze together"],
                       ["Point 5", "Breaks below the 1-3 line", "Breaks above the 1-3 line"],
                       ["Target", "The 1-4 line, above", "The 1-4 line, below"]],
                 segs=[
                     dict(rows=0, say="Here are the rules most traders use. Versions differ a little, so treat them as "
                                      "a common version, not a law."),
                     dict(rows=1, say="For a bullish pattern, point three is lower than point one. For a bearish "
                                      "pattern, it's higher."),
                     dict(rows=2, say="Point four comes back past point one, but doesn't reach point two."),
                     dict(rows=3, say="The one-three line and the two-four line squeeze together, like a wedge."),
                     dict(rows=4, say="Point five breaks past the one-three line. In a bullish pattern it dips below it. "
                                      "In a bearish one it pokes above it."),
                     dict(rows=5, say="And the target is a third line, through points one and four. We'll draw it in a "
                                      "moment."),
                 ]),
            dict(id="point5", chapter="Point 5: the overshoot", kind="pattern", path=_WW, noise=0.012, fixed=True,
                 heading="POINT 5 BREAKS THE 1-3 LINE", marks=_points(1, prices=True) + [
                     _line13(1),
                     {"kind": "arrow", "at": 26, "where": "low", "text": "2 BELOW THE LINE", "dx": 6.0, "dy": -0.16,
                      "color": "accent", "phase": 2}],
                 segs=[
                     dict(upto=27, phase=1,
                          say="Let's put example numbers on it. Point one is one hundred twenty, point three is one "
                              "hundred twelve."),
                     dict(upto=27, phase=1,
                          say="The one-three line falls eight points over eleven candles. Extend it, and at candle "
                              "twenty six it's at one hundred four."),
                     dict(upto=27, phase=2,
                          say="Point five is one hundred two. That's two points below the line. This overshoot is the "
                              "over-stretched move the pattern is looking for."),
                     dict(upto=27, phase=2,
                          say="Many traders call the area just past the line the sweet spot. But a dip alone is not a "
                              "reason to buy. You still want price to turn back up first."),
                 ]),
            dict(id="target", chapter="The 1-4 target line", kind="pattern", path=_WW, noise=0.012, fixed=True,
                 heading="THE 1-4 TARGET LINE", marks=_points(1, prices=True) + [_line14(2)],
                 segs=[
                     dict(upto=27, phase=1,
                          say="The target comes from a third line. It starts at point one and runs through point four."),
                     dict(upto=27, phase=2,
                          say="Point one is one hundred twenty, at candle four. Point four is one hundred twenty four, "
                              "at candle twenty. So this line rises four points in sixteen candles, a quarter of a point "
                              "per candle."),
                     dict(upto=27, phase=2,
                          say="The line keeps rising as time passes. Twelve candles after point four, at candle thirty "
                              "two, it's at one hundred twenty seven."),
                     dict(upto=35, phase=2,
                          say="In this example, price climbs back and touches the line there. On another chart, price "
                              "might stop well short of it."),
                 ]),
            dict(id="trade", chapter="Planning the trade", kind="pattern", path=_WW, noise=0.012, fixed=True,
                 heading="PLANNING THE TRADE (EXAMPLE)",
                 marks=_points(1) + [_line13(1, 26), _line14(1)] + _trade(2, 3),
                 segs=[
                     dict(upto=27, phase=1,
                          say="Now the full plan, in example numbers. Point five has formed at one hundred two."),
                     dict(upto=28, phase=2,
                          say="The entry is at point five, once a candle closes back up at one hundred four, back above "
                              "the one-three line. The stop goes just beyond point five, at one hundred."),
                     dict(upto=28, phase=3,
                          say="The target is the one-four line, one hundred twenty seven in this example. That's twenty "
                              "three points of reward for four points of risk."),
                     dict(upto=28, phase=3,
                          say="Why wait for that close instead of buying the dip? Because without it, you're guessing "
                              "where the fall ends. The close back above the line is the first sign that buyers stepped "
                              "in."),
                     dict(upto=35, phase=3,
                          say="Here, price runs up and reaches the target. Some traders also take part of the profit "
                              "earlier, near point four at one hundred twenty four."),
                 ]),
            dict(id="money", chapter="The trade in $", kind="cards", fixed=True,
                 heading="The trade in $ (example numbers)", segs=[
                     dict(say="Let's turn that plan into money, with example numbers. The account is ten thousand "
                              "dollars, and the rule is to risk one percent, which is one hundred dollars.",
                          show="Account $10,000 · risk 1% = $100"),
                     dict(say="Entry one hundred four, stop one hundred. That's four dollars of risk per share.",
                          show="Entry $104, stop $100 = $4 a share"),
                     dict(say="One hundred divided by four is twenty five, so the size is twenty five shares.",
                          show="$100 ÷ $4 = 25 shares"),
                     dict(say="The target at one hundred twenty seven is twenty three dollars above entry. Twenty five "
                              "shares makes five hundred seventy five dollars, about five point seven five R.",
                          show="Target $127: +$23 × 25 = +$575 ≈ 5.75R"),
                     dict(say="And if the stop is hit, you lose about one hundred dollars, plus fees and slippage. A "
                              "big target doesn't make the trade more likely to win.",
                          show="Stop hit: −$100 plus fees and slippage"),
                 ]),
            dict(id="bear", chapter="The bearish Wolfe Wave", kind="pattern", path=_WW, noise=0.012, dir="bear",
                 fixed=True, heading="THE BEARISH WOLFE WAVE (EXAMPLE)",
                 marks=_points(1, prices=True) + [_line13(1, 26), _line14(2)] + _trade(2, 2, bear=True),
                 segs=[
                     dict(upto=27, phase=1,
                          say="The bearish Wolfe Wave is the mirror image, at the end of a rise. Point one is a swing "
                              "high at one hundred twenty, point three is a higher high at one hundred twenty eight."),
                     dict(upto=27, phase=1,
                          say="Point four dips back below point one, to one hundred sixteen. Then point five pokes above "
                              "the one-three line, to one hundred thirty eight."),
                     dict(upto=28, phase=2,
                          say="The short entry is at point five, once a candle closes back down at one hundred thirty "
                              "six. The stop is just above point five, at one hundred forty."),
                     dict(upto=35, phase=2,
                          say="The target is the one-four line, one hundred thirteen in this example. Same idea, upside "
                              "down."),
                 ]),
            dict(id="fail", chapter="When it fails", kind="pattern", path=_WW_FAIL, noise=0.012, fixed=True,
                 heading="A FAILED WOLFE WAVE (EXAMPLE)",
                 marks=_points(1) + [_line13(1, 26)] + _trade(1, 9) + [
                     {"kind": "arrow", "at": 33, "where": "low", "text": "STOPPED OUT", "dx": -5.0, "dy": 0.12,
                      "color": "stop", "phase": 2}],
                 segs=[
                     dict(upto=28, phase=1,
                          say="Now the same pattern, the same entry at one hundred four, and the same stop at one "
                              "hundred."),
                     dict(upto=30, phase=1,
                          say="Price bounces a little. Then the selling comes back."),
                     dict(upto=36, phase=2,
                          say="Price falls through the stop at one hundred. The pattern was wrong, and the loss is the "
                              "planned four dollars a share, plus slippage."),
                     dict(upto=36, phase=2,
                          say="This happens often. A falling market can keep falling, and point five can simply become "
                              "another lower low. That's why the stop goes in before the entry."),
                 ]),
            dict(id="wedge", chapter="Wolfe Wave vs a wedge", kind="compare",
                 heading="Bullish Wolfe Wave vs falling wedge",
                 cols=["", "Falling wedge", "Bullish Wolfe Wave"],
                 rows=[["Entry", "Breakout above the top line", "At point 5, near the low"],
                       ["Stop", "Below the last swing low", "Just below point 5"],
                       ["Target", "The pattern's height", "The 1-4 line"],
                       ["Stop size", "Usually wider", "Usually tighter"],
                       ["Main danger", "A false breakout", "Buying into a falling market"]],
                 segs=[
                     dict(rows=0, say="You may have noticed the Wolfe Wave looks like a falling wedge. Here's how they "
                                      "differ."),
                     dict(rows=1, say="A wedge trader waits for a breakout above the top line. A Wolfe Wave trader acts "
                                      "earlier, near point five, at the bottom."),
                     dict(rows=2, say="So the wedge stop goes below the last swing low, while the Wolfe Wave stop sits "
                                      "just below point five."),
                     dict(rows=3, say="The wedge aims for the height of the pattern. The Wolfe Wave aims for the one-four "
                                      "line."),
                     dict(rows=4, say="Acting earlier usually means a tighter stop, but less proof that the fall is over."),
                     dict(rows=5, say="That's the trade-off. The wedge risks a false breakout. The Wolfe Wave risks buying "
                                      "into a market that's still falling."),
                 ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="Honest limits", segs=[
                dict(say="Now the honest part. The Wolfe Wave has real weaknesses.", show=None),
                dict(say="Drawing is subjective. Two traders can pick different swing points and get different lines "
                         "and targets.", show="Different points, different lines"),
                dict(say="Hindsight is easy. On an old chart the perfect five points jump out. In real time you don't "
                         "know which low is point five.", show="Easy on old charts, hard in real time"),
                dict(say="The target line is optimistic. Price often stops long before it, so plan where you'll take "
                         "profit.", show="The 1-4 target is often not reached"),
                dict(say="It's a counter-trend idea. You're buying in a fall or selling in a rise, so losses can come "
                         "fast.", show="Counter-trend: losses can come fast"),
                dict(say="Context matters. A Wolfe Wave right after big news, or against a strong higher timeframe "
                         "trend, is much riskier than one in a calm market.", show="News and strong trends add risk"),
                dict(say="No pattern works every time. Test your own rules on past charts and on a demo account first.",
                     show="Backtest it, then demo it"),
            ]),
            dict(id="routine", chapter="A Wolfe Wave checklist", kind="flow", heading="A Wolfe Wave checklist",
                 nodes=[("Points 1-4", "Clear swings"), ("Lines", "1-3 and 2-4"), ("Point 5", "Past the 1-3 line"),
                        ("Trigger", "Close back inside"), ("Plan", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here's a checklist to test. First, find four clear swings that follow the rules. "
                                      "If you have to force them, skip it."),
                     dict(upto=1, say="Second, draw the one-three and two-four lines, and check that they squeeze "
                                      "together."),
                     dict(upto=2, say="Third, wait for point five to break past the one-three line. Don't guess it "
                                      "early."),
                     dict(upto=3, say="Fourth, wait for a candle to close back inside the line. That's your trigger."),
                     dict(upto=4, say="Fifth, plan the stop just beyond point five, size the trade from your risk rule, "
                                      "and mark the one-four line as the target. This is education, not financial "
                                      "advice."),
                     dict(upto=4, note="Record every Wolfe Wave you find, the winners and the losers.",
                          say="Then replay many past charts, write down every pattern you find, the winners and the "
                              "losers, and only then try it on a demo account."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="In a bullish Wolfe Wave, which point breaks below the 1-3 line?",
                          options=["Point 4", "Point 5", "Point 2"], answer=1, tag="THE POINTS"),
                     dict(text="Entry $104, stop $100, risk $100 a trade. How many shares?",
                          options=["25", "40", "100"], answer=0, tag="DO THE MATH"),
                     dict(text="The 1-4 line: 120 at candle 4, 124 at candle 20. Where is it at candle 32?",
                          options=["127", "124", "130"], answer=0, tag="THE TARGET LINE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In a bullish Wolfe Wave, which point breaks below the one-three "
                             "line? A, point four. B, point five. Or C, point two.",
                          "The answer is B, point five.",
                          "Point five is the last swing low. It pokes below the line through points one and three, and "
                          "that overshoot is where the trade idea starts.") +
                       _q(1, "Question two. The entry is one hundred four dollars, the stop is one hundred, and you risk "
                             "one hundred dollars a trade. How many shares? A, twenty five. B, forty. Or C, one hundred.",
                          "The answer is A, twenty five shares.",
                          "The risk is four dollars a share. One hundred divided by four is twenty five.") +
                       _q(2, "Question three. The one-four line is at one hundred twenty at candle four, and one hundred "
                             "twenty four at candle twenty. Where is it at candle thirty two? A, one hundred twenty "
                             "seven. B, one hundred twenty four. Or C, one hundred thirty.",
                          "The answer is A, one hundred twenty seven.",
                          "The line rises four points in sixteen candles, a quarter of a point per candle. From candle "
                          "four to candle thirty two is twenty eight candles, which adds seven points.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="A Wolfe Wave has five points. In a bullish one, the swings fall and squeeze together.",
                     show="Five points that squeeze together"),
                dict(say="Draw the one-three line and the two-four line. Point five breaks past the one-three line.",
                     show="Point 5 breaks past the 1-3 line"),
                dict(say="The entry is at point five, after a close back inside. The stop goes just beyond point five.",
                     show="Entry at point 5, stop just beyond it"),
                dict(say="The target is the one-four line, which moves as time passes.",
                     show="Target: the 1-4 line"),
                dict(say="It's subjective and counter-trend, so test it on past charts and on a demo first.",
                     show="Subjective and counter-trend: test first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="That's the end of the theory track. From your first lesson on markets to options, "
                         "volatility and the Wolfe Wave, thank you for learning with us.",
                     show="The theory track is complete"),
                dict(say="Keep going with the Risk and Trading Psychology playlist, and the Price Action Masterclass "
                         "playlist. Risk comes first, always.", show="Next: Risk & Psychology + Price Action"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
}
