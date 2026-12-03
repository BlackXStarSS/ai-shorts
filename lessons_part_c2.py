"""lessons_part_c2.py - C-07 .. C-10 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

LESSONS = {
    # ------------------------------------------------------------------ C-07
    "c07_partial_exits_trailing_stops": dict(
        code="C-07", track="C", topics=[398, 399, 400], playlist=RISK,
        title="Partial Exits, Trailing Stops and Break-Even Stops",
        titles=["Partial Exits, Trailing Stops and Break-Even Stops: How to Manage a Winning Trade",
                "Trailing Stop Explained: Fixed Distance vs Swing Points (Beginner Trade Management)",
                "Should You Move Your Stop to Break-Even? Partial Profits and Trailing Stops Explained"],
        thumb=("PARTIALS &", "TRAILING", "STOPS"), thumb_tag="RISK LESSON 7",
        thumb_setup="scaling_8080", panel_tag="RISK\nlesson 7",
        level="Risk & Trading Psychology - lesson 7", seo_setup="scaling_8080",
        extra_tags=["partial exits trading", "trailing stop explained", "move stop to breakeven",
                    "break even stop", "scaling out of a trade", "taking partial profits", "trade management",
                    "swing low trailing stop", "exit strategy trading"],
        hashtags=["#riskmanagement", "#trademanagement", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 7 of Risk & Trading Psychology. Learn three ways to manage a trade once it's working: "
                 "partial exits, trailing stops and break-even stops. Example numbers show how taking partial "
                 "profits changes your average R, how fixed-distance and swing-point trailing stops work, and why "
                 "a break-even stop can cut winners short and still lose a little to fees and slippage. Includes "
                 "a practice quiz."),
        objectives=["What a partial exit is, with example numbers in R",
                    "How partials change your average R over many trades",
                    "The 80/80 scaling idea, step by step",
                    "Trailing stops: fixed distance and swing points",
                    "Why break-even stops cut winners and still lose to costs",
                    "A trade management plan, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="scaling_8080", dir="bull",
                 panel_mode="title", segs=[
                     dict(phase=1, say="You're in a trade, and for once it's going your way. Now comes a question "
                                       "most beginners never plan for: what do you do while it's working?"),
                     dict(phase=3, say="This chart is an illustrative example. Price is moving toward the target. Do "
                                       "you take some profit now, or hold everything?"),
                     dict(phase=4, say="Do you move your stop to the entry price, so the trade can't turn into a "
                                       "full loss? Or does that just get you kicked out early?"),
                     dict(phase=5, say="In this lesson you'll learn three trade management tools: partial exits, "
                                       "trailing stops and break-even stops. You'll see what each one really does "
                                       "to your results, using example numbers in R."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a partial exit is, worked out on a price ladder with example numbers.",
                     show="Partial exits, with example numbers"),
                dict(say="Then how partials change your average R over many trades, and the 80 80 scaling idea.",
                     show="Partials and your average R"),
                dict(say="Next, trailing stops: a fixed distance, and stops under swing points.",
                     show="Trailing stops: fixed distance, swing points"),
                dict(say="Then the honest truth about break-even stops: why they can cut winners short, and why "
                         "break-even is rarely exactly zero.", show="The limits of break-even stops"),
                dict(say="Finally, how to write a simple management plan, the common mistakes, and a quiz.",
                     show="Your management plan, mistakes, and a quiz"),
            ]),
            dict(id="partials", chapter="What is a partial exit?", kind="cards", heading="What is a partial exit?",
                 segs=[
                     dict(say="Let's start with partial exits, also called scaling out.", show=None),
                     dict(say="A partial exit means closing part of your position, and keeping the rest open. For "
                              "example, you sell half at a first target, and hold the other half for a bigger move.",
                          show="Close PART of the trade, keep the rest"),
                     dict(say="The part you close is now locked in. Whatever happens next, that profit is banked.",
                          show="The closed part is locked in"),
                     dict(say="The part you keep is often called the runner. It still has a chance to reach a bigger "
                              "target.", show="The rest is the 'runner'"),
                     dict(say="The trade-off is simple. You gain some certainty, but you give up part of your best "
                              "wins. Neither choice is free.", show="More certainty, smaller best wins"),
                     dict(say="To see what that really means, we need to measure it in R, the unit of risk from the "
                              "R multiples lesson.", show="Measure it in R"),
                 ]),
            dict(id="ladder", chapter="Partials on the ladder", kind="risk", fixed=True,
                 rows=["Entry: $100.00, stop: $99.00", "100 shares, so 1R = $100", "Sell 50 at $101: +$50",
                       "Sell 50 at $102: +$100", "Total: +$150 = +1.5R", "All 100 at $102: +2R",
                       "Rest stopped at $99: 0R"],
                 segs=[
                     dict(stage=0, rows=0, say="Let's work it through on a price ladder. These are example numbers "
                                               "only."),
                     dict(stage=2, rows=2, say="You buy one hundred shares at one hundred dollars, with a stop at "
                                               "ninety nine dollars. That's one dollar per share, so one R is one "
                                               "hundred dollars."),
                     dict(stage=3, rows=3, say="Price reaches one hundred and one dollars, one R in profit. You sell "
                                               "half, fifty shares. That locks in fifty dollars."),
                     dict(stage=4, rows=4, say="Later, price reaches the target at one hundred and two dollars, and "
                                               "you sell the other fifty shares for one hundred dollars more."),
                     dict(stage=4, rows=5, say="In total you made one hundred and fifty dollars. Divided by one R, "
                                               "that's plus one and a half R."),
                     dict(stage=4, rows=6, say="If you had held all one hundred shares to the target, you'd have made "
                                               "plus two R. The partial cost you half an R on this winner."),
                     dict(stage=4, rows=7, say="But if price had turned around after one R, and the runner hit the "
                                               "original stop, the partial would have saved you. Plus fifty, minus "
                                               "fifty: zero R, instead of minus one R."),
                 ]),
            dict(id="average", chapter="Partials and average R", kind="compare", fixed=True,
                 heading="Ten example trades, two plans", cols=["", "All at 2R", "Half at 1R, half at 2R"],
                 rows=[["Stopped out", "−1R", "−1R"], ["1R, then back", "−1R", "0R"],
                       ["Hits 2R target", "+2R", "+1.5R"], ["Mix 1 (4/3/3)", "−0.1R per trade", "+0.05R per trade"],
                       ["Mix 2 (3/1/6)", "+0.8R per trade", "+0.6R per trade"]],
                 segs=[
                     dict(rows=0, say="So is a partial exit better or worse? It depends on how your trades usually "
                                      "behave. Here are example numbers, with the stop left at the original place."),
                     dict(rows=1, say="If a trade is stopped out before it gets anywhere, both plans lose one R. The "
                                      "partial never happened."),
                     dict(rows=2, say="If a trade reaches one R and then turns all the way back, holding everything "
                                      "loses one R. The partial plan finishes at zero."),
                     dict(rows=3, say="If a trade reaches the target, holding everything makes two R. The partial "
                                      "plan makes one and a half."),
                     dict(rows=4, say="Mix one: out of ten trades, four stop out, three turn back, and three hit the "
                                      "target. Holding averages minus zero point one R per trade. The partial plan "
                                      "averages plus zero point zero five R."),
                     dict(rows=5, say="Mix two: three stop out, one turns back, and six hit the target. Now holding "
                                      "averages plus zero point eight R, and the partial plan plus zero point six R."),
                     dict(rows=5, say="So partials help when many trades turn back, and cost you when most trades "
                                      "run. Only your own journal can tell you which one you have."),
                 ]),
            dict(id="eighty", chapter="The 80/80 idea", kind="chart", setup="scaling_8080", dir="bull",
                 fixed=True, panel=["Entry", "Stop + 1:1 target", "80% of the way", "Stop to break-even",
                                    "Runner to 1:1"], segs=[
                     dict(phase=1, say="Here's one popular scaling idea you may have seen in our Shorts: the 80 80 "
                                       "rule. This chart is an illustrative example. You're in a long trade."),
                     dict(phase=2, say="The stop goes below the setup, and the target is one to one: the same "
                                       "distance as your risk, so plus one R."),
                     dict(phase=3, say="When price covers eighty percent of the way to the target, you close eighty "
                                       "percent of the position. That part locks in zero point eight R on eighty "
                                       "percent, which is zero point six four R."),
                     dict(phase=4, say="Then the stop moves to break-even, the entry price, for the last twenty "
                                       "percent."),
                     dict(phase=5, say="If the runner reaches the target, it adds zero point two R. The trade "
                                       "finishes at about zero point eight four R, before fees."),
                     dict(phase=6, say="If the runner is stopped at break-even instead, the trade still finishes "
                                       "near zero point six four R. Holding everything would give one R or minus "
                                       "one R. The rule trades some upside for a smoother ride."),
                 ]),
            dict(id="trailing", chapter="What is a trailing stop?", kind="cards", heading="What is a trailing stop?",
                 segs=[
                     dict(say="The second tool is the trailing stop.", show=None),
                     dict(say="A trailing stop is a stop that follows price as the trade moves in your favour. In a "
                              "long trade it only moves up. It never moves down.",
                          show="A stop that FOLLOWS price, one way only"),
                     dict(say="The idea is to let a winner run as far as it wants, while locking in more and more of "
                              "the gain.", show="Let winners run, lock in gains"),
                     dict(say="You don't need to guess a target. The market decides when you're out: when price "
                              "pulls back far enough to hit the stop.", show="No fixed target: a pullback ends it"),
                     dict(say="The cost is that you never sell at the top. You always give back some profit before "
                              "the stop is hit.", show="You always give some back"),
                     dict(say="There are many ways to trail a stop. We'll look at the two most common: a fixed "
                              "distance, and swing points.", show="Two methods: fixed distance, swing points"),
                 ]),
            dict(id="fixedtrail", chapter="Fixed-distance trail", kind="pattern", fixed=True,
                 heading="Fixed-distance trailing stop", noise=0.02,
                 path=[[0, 0.28], [2, 0.24], [5, 0.30], [9, 0.40], [11, 0.35], [15, 0.50], [17, 0.44], [21, 0.60],
                       [23, 0.53], [25, 0.56], [27, 0.48], [29, 0.51]],
                 marks=[dict(kind="hline", y=0.30, label="ENTRY $50", color="entry", x0=4.6, phase=1),
                        dict(kind="seg", x0=5, y0=0.20, x1=9, y1=0.20, color="stop", phase=1),
                        dict(kind="text", x=7, y=0.16, text="stop $48", color="stop", size=20, phase=1),
                        dict(kind="seg", x0=9, y0=0.30, x1=15, y1=0.30, color="stop", phase=2),
                        dict(kind="seg", x0=15, y0=0.40, x1=21, y1=0.40, color="stop", phase=3),
                        dict(kind="seg", x0=21, y0=0.50, x1=27, y1=0.50, color="stop", phase=3),
                        dict(kind="text", x=23, y=0.455, text="stop $54", color="stop", size=20, phase=3),
                        dict(kind="arrow", at=27, where="low", text="OUT +2R", dx=3.5, dy=0.22, color="target",
                             phase=4)],
                 segs=[
                     dict(upto=6, phase=1, say="The simplest method is a fixed distance. This is an illustrative "
                                               "example with example numbers. You buy at fifty dollars, with a stop "
                                               "two dollars below, at forty eight. So one R is two dollars."),
                     dict(upto=12, phase=2, say="The rule: the stop always stays two dollars below the highest price "
                                                "so far. Price makes a high at fifty two, so the stop moves up to fifty, "
                                                "your entry."),
                     dict(upto=24, phase=3, say="Each new high pulls the stop up behind it. Fifty four, then fifty six "
                                                "dollars. The stop follows to fifty two, then fifty four. Pullbacks "
                                                "don't move it back down."),
                     dict(upto=30, phase=4, say="Finally price pulls back two dollars from its high, and the stop at "
                                                "fifty four is hit. You're out with four dollars per share, plus two "
                                                "R, even though the high was at fifty six."),
                     dict(upto=30, phase=4, say="It's simple and mechanical. But it ignores the chart: a normal "
                                                "pullback that's a bit bigger than your distance will stop you out."),
                 ]),
            dict(id="swingtrail", chapter="Swing-point trail", kind="pattern",
                 heading="Trailing under swing lows", noise=0.02,
                 path=[[0, 0.32], [3, 0.22], [6, 0.36], [9, 0.29], [13, 0.48], [16, 0.39], [20, 0.60], [23, 0.50],
                       [26, 0.66], [29, 0.44], [31, 0.47]],
                 marks=[dict(kind="seg", x0=4, y0=0.20, x1=11, y1=0.20, color="stop", phase=1),
                        dict(kind="text", x=6.5, y=0.16, text="stop", color="stop", size=20, phase=1),
                        dict(kind="point", at=9, where="low", label="HL", circle=False, color="text", phase=2),
                        dict(kind="seg", x0=11, y0=0.27, x1=18, y1=0.27, color="stop", phase=2),
                        dict(kind="point", at=16, where="low", label="HL", circle=False, color="text", phase=3),
                        dict(kind="seg", x0=18, y0=0.37, x1=25, y1=0.37, color="stop", phase=3),
                        dict(kind="point", at=23, where="low", label="HL", circle=False, color="text", phase=3),
                        dict(kind="seg", x0=25, y0=0.48, x1=30, y1=0.48, color="stop", phase=3),
                        dict(kind="arrow", at=29, where="low", text="structure breaks", dx=-4.5, dy=0.2,
                             color="down", phase=4)],
                 segs=[
                     dict(upto=6, phase=1, say="The second method follows the chart's structure. In this illustrative "
                                               "uptrend, you buy after a low, and put the stop just below it."),
                     dict(upto=14, phase=2, say="Price pulls back and makes a higher low, then breaks above the last "
                                                "high. That confirms the higher low, so the stop moves up, just below "
                                                "it."),
                     dict(upto=27, phase=3, say="Each new higher low, once it's confirmed by a new high, pulls the stop "
                                                "up again. You only move the stop when the chart gives you a reason."),
                     dict(upto=32, phase=4, say="When price finally falls below the last higher low, the uptrend's "
                                                "structure is broken, and the stop takes you out."),
                     dict(upto=32, phase=4, say="This gives the trade room to breathe in a clean trend. The downside: "
                                                "the stop can sit far below price, so you may give back a big part of "
                                                "the move."),
                 ]),
            dict(id="trailcompare", chapter="Which trail to use?", kind="compare", heading="Two ways to trail a stop",
                 cols=["", "Fixed distance", "Swing points"],
                 rows=[["How it moves", "A set gap below the highest price", "Just under each confirmed higher low"],
                       ["Strength", "Simple, no judgement needed", "Follows the chart's real structure"],
                       ["Weakness", "Ignores the chart, can be too tight", "Can sit far away, gives back more"],
                       ["Often suits", "Clear mechanical rules", "Clean trends with clear swings"]],
                 segs=[
                     dict(rows=0, say="Here are the two methods side by side."),
                     dict(rows=1, say="A fixed distance stays a set gap below the highest price. A swing point trail "
                                      "sits just under each confirmed higher low."),
                     dict(rows=2, say="The fixed distance is simple and needs no judgement. The swing trail follows "
                                      "the structure you learned in the market structure lesson."),
                     dict(rows=3, say="But a fixed distance ignores the chart and can be too tight. A swing trail can "
                                      "sit far away and give back more."),
                     dict(rows=4, say="Some traders also trail with a moving average, or with a distance based on how "
                                      "much price usually moves, often measured with a tool called the average true "
                                      "range. Pick one method, test it, and use it the same way every time."),
                 ]),
            dict(id="breakeven", chapter="Break-even stops", kind="cards", heading="Break-even stops", segs=[
                dict(say="The third tool is the break-even stop.", show=None),
                dict(say="Moving your stop to break-even means moving it to your entry price once the trade is in "
                         "profit. The idea is that the trade can no longer turn into a loss.",
                     show="Stop moved to the ENTRY price"),
                dict(say="It feels great. The pressure is gone, and many traders say it helps them hold.",
                     show="It feels safe and lowers the pressure"),
                dict(say="But it has two real limits. First, it can cut winners short. Second, break-even is rarely "
                         "exactly zero.", show="Two limits: cut winners, not really zero"),
                dict(say="The first limit comes from the chart. Price often pulls back to the area it broke out "
                         "from, which is often right around your entry.", show="Pullbacks often return to the entry area"),
                dict(say="Let's see what that looks like.", show=None),
            ]),
            dict(id="betrap", chapter="When break-even backfires", kind="pattern",
                 heading="Stopped at break-even, then the move", noise=0.02,
                 path=[[0, 0.36], [3, 0.32], [6, 0.40], [10, 0.50], [13, 0.385], [18, 0.62], [20, 0.58]],
                 marks=[dict(kind="hline", y=0.40, label="ENTRY", color="entry", x0=5.6, phase=1),
                        dict(kind="hline", y=0.30, label="STOP", color="stop", x0=5.6, phase=1, until=2),
                        dict(kind="hline", y=0.60, label="TARGET +2R", color="target", x0=5.6, phase=1),
                        dict(kind="hline", y=0.395, label="STOP = BREAK-EVEN", color="stop", dashed=True, x0=10,
                             phase=2),
                        dict(kind="point", at=13, where="low", label="stopped out", color="stop", phase=3),
                        dict(kind="point", at=18, where="high", label="target hit", color="target", phase=4)],
                 segs=[
                     dict(upto=7, phase=1, say="Here's an illustrative example. You buy at the entry, with a normal "
                                               "stop below, and a target at two R."),
                     dict(upto=11, phase=2, say="Price climbs to one R in profit. Relieved, you move the stop up to "
                                                "your entry price."),
                     dict(upto=14, phase=3, say="Then price pulls back, as it often does, right to the entry area. It "
                                                "dips just far enough to hit your break-even stop. You're out."),
                     dict(upto=21, phase=4, say="And then the trade does exactly what you planned. It rallies all the "
                                                "way to the two R target, without you."),
                     dict(upto=21, phase=4, say="Your original stop was never touched. The break-even stop turned a "
                                                "plus two R winner into a zero. Do this often enough, and it can hurt "
                                                "your expectancy more than it helps."),
                 ]),
            dict(id="becosts", chapter="Break-even isn't zero", kind="compare", fixed=True,
                 heading="Example: a 'break-even' exit, 100 shares", cols=["", "Amount", "In R (1R = $100)"],
                 rows=[["Planned result", "$0", "0R"], ["Fees in and out", "−$2", "−0.02R"],
                       ["Slippage 5¢ × 100", "−$5", "−0.05R"], ["Real result", "−$7", "−0.07R"],
                       ["Gap, fill at $99.70", "−$32", "−0.32R"]],
                 segs=[
                     dict(rows=0, say="The second limit is costs. Here's a break-even exit with example numbers: one "
                                      "hundred shares, entry at one hundred dollars, and one R equal to one hundred "
                                      "dollars."),
                     dict(rows=1, say="On paper, a break-even exit makes zero."),
                     dict(rows=2, say="But you paid fees to get in and out. Say two dollars in total. That's minus "
                                      "zero point zero two R."),
                     dict(rows=3, say="A stop usually becomes a market order, so it can fill a little worse than your "
                                      "price. Five cents of slippage on one hundred shares is another five dollars."),
                     dict(rows=4, say="So the real result is minus seven dollars, or minus zero point zero seven R. "
                                      "Small, but not zero."),
                     dict(rows=5, say="And if price gaps past your stop, say it fills at ninety nine dollars and "
                                      "seventy cents, the break-even trade loses thirty two dollars. Fees and slippage "
                                      "vary, so check your own broker's costs."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common trade management mistakes.", show=None),
                dict(say="One: moving the stop to break-even too early, just because the trade is a little green. "
                         "Give it room until the chart gives you a reason.", show="1. Break-even too early"),
                dict(say="Two: trailing the stop so tightly that normal wiggles knock you out of good trades.",
                     show="2. A trail that's too tight"),
                dict(say="Three: taking partials out of fear on every trade, then wondering why the wins are small.",
                     show="3. Fear partials on every trade"),
                dict(say="Four: moving a trailing stop down, or back, to give a losing trade more room. A trailing "
                         "stop only moves one way.", show="4. Moving the stop backwards"),
                dict(say="Five: changing the plan in the middle of the trade, based on a feeling.",
                     show="5. Changing the plan mid-trade"),
                dict(say="And six: never measuring it. Without your results in R, you can't know if your management "
                         "helps or hurts.", show="6. Never measuring the effect"),
            ]),
            dict(id="plan", chapter="Your management plan", kind="flow", heading="Your management plan",
                 nodes=[("Plan", "Before you enter"), ("Partial", "Where and how much"), ("Trail", "Which method"),
                        ("Break-even", "Only with a reason"), ("Record", "Result in R")],
                 segs=[
                     dict(upto=0, say="Here's how to put it together. Decide your management before you enter, while "
                                      "you're calm, and write it down."),
                     dict(upto=1, say="Partials: will you take any? If yes, at what level, and how much of the "
                                      "position?"),
                     dict(upto=2, say="Trailing: will you trail the runner? With a fixed distance, swing points, or "
                                      "something else?"),
                     dict(upto=3, say="Break-even: will you move the stop to entry? If yes, only after a clear "
                                      "reason, like a new higher low, not just because you feel nervous."),
                     dict(upto=4, say="After the trade, record the result in R, and note whether you followed the "
                                      "plan."),
                     dict(upto=4, note="Plan → partial → trail → break-even → record.",
                          say="After fifty trades or more, compare. Did your management add R, or take it away? Let "
                              "the numbers decide, not your mood."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="1R = $100. You sell half at +1R and the rest at +2R. What is the total?",
                          options=["+1R", "+1.5R", "+2R"], answer=1, tag="PARTIALS"),
                     dict(text="Your break-even stop is hit, with fees and slippage. What is the result?",
                          options=["Exactly $0", "Usually a little below $0", "A small profit"], answer=1,
                          tag="BREAK-EVEN"),
                     dict(text="Which trailing method moves the stop under each new higher low?",
                          options=["Swing points", "Fixed distance", "Break-even stop"], answer=0,
                          tag="TRAILING"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. One R is one hundred dollars. You sell half your position at "
                             "plus one R, and the rest at plus two R. What is the total? A, plus one R. B, plus one "
                             "and a half R. Or C, plus two R.",
                          "The answer is B, plus one and a half R.",
                          "Half the position at one R is plus zero point five R. Half at two R is plus one R. "
                          "Together that's plus one and a half R, or one hundred and fifty dollars.") +
                       _q(1, "Question two. Your break-even stop is hit, and you pay fees and some slippage. What is "
                             "the result? A, exactly zero dollars. B, usually a little below zero. Or C, a small "
                             "profit.",
                          "The answer is B, usually a little below zero.",
                          "Fees and slippage come out of every trade, so a break-even exit usually ends as a small "
                          "loss. After a gap, it can be bigger.") +
                       _q(2, "Question three. Which trailing method moves the stop just under each new higher low? A, "
                             "swing points. B, a fixed distance. Or C, a break-even stop.",
                          "The answer is A, swing points.",
                          "A swing point trail follows the chart's structure. A fixed distance follows the highest "
                          "price, no matter what the chart looks like.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A partial exit locks in part of the profit. It smooths your results, but it makes your "
                         "best wins smaller.", show="Partials: smoother, but smaller best wins"),
                dict(say="Whether partials help depends on how often your trades turn back. Measure it in R.",
                     show="Your journal decides if partials help"),
                dict(say="A trailing stop follows price one way only. A fixed distance is simple. Swing points follow "
                         "the structure.", show="Trail: fixed distance or swing points"),
                dict(say="A break-even stop feels safe, but it can cut winners short, and fees and slippage mean it's "
                         "rarely exactly zero.", show="Break-even: cuts winners, rarely zero"),
                dict(say="Plan your management before you enter, follow it, and record every result in R.",
                     show="Plan it first, then measure it"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll look at losing streaks and capital protection: why streaks "
                         "are normal, and the rules that protect your account when they arrive.",
                     show="Next: Losing Streaks and Capital Protection"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-08
    "c08_losing_streaks_capital_protection": dict(
        code="C-08", track="C", topics=[401, 414], playlist=RISK,
        title="Losing Streaks and Capital Protection",
        titles=["Losing Streaks in Trading: Why They're Normal and How to Protect Your Capital",
                "How to Survive a Losing Streak: Risk Reduction and Stop-Trading Rules (Beginner Lesson)",
                "Capital Protection for Traders: Drawdown Rules That Keep You in the Game"],
        thumb=("LOSING", "STREAKS", "PROTECT CAPITAL"), thumb_tag="RISK LESSON 8",
        thumb_setup="fakeout", panel_tag="RISK\nlesson 8",
        level="Risk & Trading Psychology - lesson 8", seo_setup=None,
        extra_tags=["losing streak trading", "how to handle a losing streak", "capital protection trading",
                    "reduce risk after drawdown", "when to stop trading", "trading drawdown rules",
                    "risk management for beginners", "trading psychology losing streak"],
        hashtags=["#riskmanagement", "#tradingpsychology", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 8 of Risk & Trading Psychology. Learn why losing streaks are a normal part of trading, "
                 "with approximate simulated numbers for how long they get, and what a streak costs at different "
                 "risk levels. Then build a simple capital protection plan: an example risk-reduction ladder for "
                 "drawdowns, stop-trading rules, and how to tell a normal streak from a broken strategy. Includes "
                 "a practice quiz."),
        objectives=["Why losing streaks are normal, even for good strategies",
                    "How long streaks get, from an approximate simulation",
                    "What a streak costs at different risk levels",
                    "An example risk-reduction ladder for drawdowns",
                    "Stop-trading rules and a review routine",
                    "Normal streak or broken strategy? Plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.006,
                 heading="An example account balance",
                 path=[[0, 0.40], [4, 0.46], [5, 0.44], [9, 0.54], [10, 0.52], [13, 0.62], [21, 0.46], [24, 0.50],
                       [25, 0.48], [29, 0.58], [30, 0.56], [34, 0.66]],
                 marks=[dict(kind="hline", y=0.62, label="OLD HIGH", color="muted", dashed=True, phase=2),
                        dict(kind="text", x=17, y=0.42, text="8 losses in a row", color="down", size=22, phase=2),
                        dict(kind="text", x=29, y=0.70, text="back to a new high", color="up", size=22, phase=3)],
                 segs=[
                     dict(upto=14, phase=1, say="This is an illustrative example of a trading account over time. "
                                                "Things are going well. The strategy works, and the balance climbs."),
                     dict(upto=22, phase=2, say="Then, out of nowhere, eight losses in a row. Same strategy, same "
                                                "rules. Nothing obvious went wrong."),
                     dict(upto=22, phase=2, say="This is the moment many traders quit, or do something worse: double "
                                                "their size to win it back."),
                     dict(upto=35, phase=3, say="In this lesson you'll learn why losing streaks are normal, what they "
                                                "cost, and the rules that protect your capital while you wait for the "
                                                "next good run."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why losing streaks are normal, and how long they can get, from a simple simulation.",
                     show="Why streaks are normal, and how long"),
                dict(say="Then what a streak costs at different risk levels, with example numbers.",
                     show="What a streak costs"),
                dict(say="Next, capital protection: an example ladder for cutting risk during a drawdown.",
                     show="A risk-reduction ladder"),
                dict(say="Then stop-trading rules, and a routine for stepping back and reviewing.",
                     show="Stop-trading rules and a review routine"),
                dict(say="Finally, how to tell a normal streak from a broken strategy, the mistakes, and a quiz.",
                     show="Normal streak or broken? Mistakes, quiz"),
            ]),
            dict(id="normal", chapter="Streaks are normal", kind="cards", heading="Streaks are normal", segs=[
                dict(say="Let's start with the most important idea in this lesson.", show=None),
                dict(say="A losing streak is a run of losing trades in a row. Every strategy has them, including "
                         "good ones with a real edge.", show="Every strategy has losing streaks"),
                dict(say="That's because each trade is uncertain. Even if you win half your trades, the wins and "
                         "losses don't take turns. They come in clumps.", show="Wins and losses come in clumps"),
                dict(say="Think of flipping a coin. Over many flips, you'll see long runs of tails, even though the "
                         "coin is fair.", show="Like long runs of tails on a fair coin"),
                dict(say="In the risk of ruin lesson, we saw how often streaks show up in one hundred trades. Now "
                         "let's look at a longer stretch, closer to a year of trading.",
                     show="Now: a longer stretch of trades"),
            ]),
            dict(id="howlong", chapter="How long streaks get", kind="compare", fixed=True,
                 heading="Longest losing streak in 250 trades",
                 cols=["Win rate", "Typical longest", "Chance of 8+", "Chance of 10+"],
                 rows=[["60%", "About 5", "About 9%", "About 1%"], ["50%", "About 7", "About 38%", "About 11%"],
                       ["40%", "About 9", "About 82%", "About 45%"]],
                 segs=[
                     dict(rows=0, say="I simulated many sets of two hundred and fifty trades in Python, each trade "
                                      "independent of the others. These numbers are approximate, example only."),
                     dict(rows=1, say="With a sixty percent win rate, the longest losing streak is typically about "
                                      "five. There's about a nine percent chance of eight or more in a row, and about "
                                      "one percent for ten or more."),
                     dict(rows=2, say="With fifty percent winners, the typical longest streak is about seven. Eight "
                                      "or more happens about thirty eight percent of the time, and ten or more about "
                                      "eleven percent."),
                     dict(rows=3, say="With forty percent winners, which is normal for strategies that aim for two "
                                      "R or more, the typical longest streak is about nine losses in a row."),
                     dict(rows=3, say="So if your strategy wins forty percent of the time, expect to see eight or "
                                      "nine losses in a row at some point. Plan for it now, so it doesn't shock you "
                                      "later."),
                 ]),
            dict(id="cost", chapter="What a streak costs", kind="compare", fixed=True,
                 heading="Eight losses in a row, from $10,000",
                 cols=["Risk", "Account after", "Drawdown", "To recover"],
                 rows=[["0.5%", "About $9,607", "About 3.9%", "About 4.1%"],
                       ["1%", "About $9,227", "About 7.7%", "About 8.4%"],
                       ["2%", "About $8,508", "About 14.9%", "About 17.5%"],
                       ["5%", "About $6,634", "About 33.7%", "About 50.7%"]],
                 segs=[
                     dict(rows=0, say="Now what does an eight loss streak cost? Here are example numbers, starting "
                                      "from ten thousand dollars, risking a percentage of the current account."),
                     dict(rows=1, say="At half a percent per trade, the account ends at about nine thousand six "
                                      "hundred and seven dollars. A drawdown of about four percent."),
                     dict(rows=2, say="At one percent, about nine thousand two hundred and twenty seven dollars. "
                                      "About seven point seven percent down, and about eight point four percent to "
                                      "recover."),
                     dict(rows=3, say="At two percent, about eight thousand five hundred and eight dollars. Almost "
                                      "fifteen percent down."),
                     dict(rows=4, say="At five percent, about six thousand six hundred and thirty four dollars. A "
                                      "third of the account is gone, and it needs about a fifty one percent gain "
                                      "just to get back."),
                     dict(rows=4, say="The streak is the same in every row. Only the size changed. You can't stop "
                                      "streaks, but you decide what they cost."),
                 ]),
            dict(id="protect", chapter="What is capital protection?", kind="cards",
                 heading="What is capital protection?", segs=[
                     dict(say="That brings us to the second topic: capital protection.", show=None),
                     dict(say="Your capital is the money in your trading account. It's your main tool. Without it, "
                              "even the best strategy can't be traded.", show="Capital = your main tool"),
                     dict(say="Capital protection means rules that keep losses small enough that you can always "
                              "continue. Making money comes second.", show="Rule one: be able to continue"),
                     dict(say="You already know some of these rules: small risk per trade, and daily and weekly "
                              "loss limits from earlier lessons.", show="Small risk + daily and weekly limits"),
                     dict(say="Now we'll add two more: cutting your risk during a drawdown, and clear rules for "
                              "when to stop trading altogether.", show="+ risk ladder + stop-trading rules"),
                     dict(say="Like all risk rules, they only work if you set them while you're calm, and write them "
                              "down.", show="Set them while calm. Write them down."),
                 ]),
            dict(id="ladder", chapter="A risk-reduction ladder", kind="compare", fixed=True,
                 heading="Example risk-reduction ladder", cols=["Drawdown", "Risk per trade", "Also do this"],
                 rows=[["Less than 5%", "1% (normal)", "Trade the plan as usual"],
                       ["5% or more", "0.5% (half)", "Review your last 20 trades"],
                       ["10% or more", "0.25% (quarter)", "Only your best setups"],
                       ["15% or more", "No live trades", "Full review, demo only"]],
                 segs=[
                     dict(rows=0, say="Here's one example of a risk-reduction ladder. The idea: the deeper the "
                                      "drawdown, the smaller you trade. These numbers are examples, not advice."),
                     dict(rows=1, say="While the account is less than five percent below its peak, you trade "
                                      "normally, risking one percent per trade."),
                     dict(rows=2, say="At five percent down, you halve your risk to half a percent, and review your "
                                      "last twenty trades."),
                     dict(rows=3, say="At ten percent down, you halve it again to a quarter of a percent, and only "
                                      "take your clearest, best-tested setups."),
                     dict(rows=4, say="At fifteen percent down, you stop live trading. You do a full review, and go "
                                      "back to a demo account until you've found the problem or proved the plan "
                                      "again."),
                     dict(rows=4, say="As you saw in the drawdown lesson, drawdown is measured from the highest point "
                                      "the account reached, not from where you started."),
                 ]),
            dict(id="inaction", chapter="The ladder in action", kind="compare", fixed=True,
                 heading="Ten losses in a row, from $10,000", cols=["", "Always 1%", "Halve risk at 5% down"],
                 rows=[["Losses 1 to 6", "1% each", "1% each"], ["Losses 7 to 10", "1% each", "0.5% each"],
                       ["Account after", "About $9,044", "About $9,228"], ["Drawdown", "About 9.6%", "About 7.7%"],
                       ["Gain to recover", "About 10.6%", "About 8.4%"]],
                 segs=[
                     dict(rows=0, say="Let's test the ladder with ten losses in a row, starting from ten thousand "
                                      "dollars. Example numbers only."),
                     dict(rows=1, say="The first six losses are at one percent in both cases. After the sixth loss, "
                                      "the account is about five point nine percent below its peak."),
                     dict(rows=2, say="Now the ladder kicks in. The last four losses are at half a percent instead of "
                                      "one percent."),
                     dict(rows=3, say="Always risking one percent, the account ends at about nine thousand and forty "
                                      "four dollars. With the ladder, about nine thousand two hundred and twenty "
                                      "eight."),
                     dict(rows=4, say="That's a drawdown of about nine point six percent, versus about seven point "
                                      "seven."),
                     dict(rows=5, say="And the gain needed to recover: about ten point six percent, versus about "
                                      "eight point four. The ladder made the hole shallower, at the time it mattered "
                                      "most."),
                 ]),
            dict(id="climb", chapter="Climbing back up", kind="cards", heading="Climbing back up", segs=[
                dict(say="Cutting risk is the easy part. When do you go back to normal?", show=None),
                dict(say="A simple rule is to climb back one step at a time. For example, go back from a quarter to "
                         "half a percent only once the account recovers above the ten percent line.",
                     show="Climb back ONE step at a time"),
                dict(say="Some traders also require a number of trades that followed the plan, for example ten, "
                         "before stepping up.", show="Optional: 10 trades that follow the plan"),
                dict(say="Be honest about the downside. With a smaller size, wins are smaller too, so the recovery "
                         "takes longer.", show="Downside: recovery takes longer"),
                dict(say="That's the price of protection. If the strategy still works, you get back slowly. If it "
                         "has stopped working, you lose much less finding out.",
                     show="Slow if it works. Cheap if it's broken."),
            ]),
            dict(id="stoprules", chapter="Stop-trading rules", kind="cards", heading="Stop-trading rules", segs=[
                dict(say="Some situations call for no trading at all. Here are common stop-trading rules, decided "
                         "in advance.", show=None),
                dict(say="You hit your daily or weekly loss limit, from the loss limits lesson.",
                     show="Daily or weekly loss limit hit"),
                dict(say="You've had a set number of losses in a row today, for example three.",
                     show="3 losses in a row today (example)"),
                dict(say="You reach the bottom step of your ladder, for example fifteen percent down from the peak.",
                     show="Bottom of your risk ladder"),
                dict(say="You've broken your own rules, like moving a stop or skipping your checklist. That's a "
                         "signal to pause, not to push on.", show="You broke your own rules"),
                dict(say="And you're not in a good state to trade: tired, unwell, upset, or under big stress "
                         "outside trading.", show="Tired, unwell, upset or stressed"),
            ]),
            dict(id="routine", chapter="The step-back routine", kind="flow", heading="The step-back routine",
                 nodes=[("Trigger", "A stop rule is hit"), ("Stop", "No more trades"),
                        ("Review", "Journal and rules"), ("Demo", "Prove the plan"), ("Return", "Smallest size")],
                 segs=[
                     dict(upto=0, say="When one of those rules is triggered, follow the same routine every time. "
                                      "First, notice that the rule has been hit."),
                     dict(upto=1, say="Stop. No last trade, no just one more. Close the platform."),
                     dict(upto=2, say="Review. Look at your journal: the trades, the R results, and whether you "
                                      "followed your rules."),
                     dict(upto=3, say="If it was a big drawdown, trade on a demo account for a while, to prove the "
                                      "plan still works and that you can follow it."),
                     dict(upto=4, say="Then return with your smallest size, and climb the ladder back up one step at "
                                      "a time."),
                     dict(upto=4, note="Trigger → stop → review → demo → return small.",
                          say="Stepping back isn't failure. It's part of the plan, the same way a stop-loss is part "
                              "of every trade."),
                 ]),
            dict(id="broken", chapter="Streak or broken strategy?", kind="compare",
                 heading="Normal streak, or something wrong?", cols=["", "Normal streak", "Something changed"],
                 rows=[["Your rules", "Followed, trades fit the plan", "Broken, trades were forced"],
                       ["Loss size", "Losses close to −1R", "Many losses bigger than −1R"],
                       ["Streak length", "Within your tested history", "Far longer than ever before"],
                       ["The market", "Similar conditions", "Clearly different behaviour"],
                       ["What to do", "Smaller size, keep the plan", "Stop, review, go to demo"]],
                 segs=[
                     dict(rows=0, say="During a streak, the big question is: is this normal bad luck, or is something "
                                      "wrong? Here's how to check."),
                     dict(rows=1, say="Your rules. In a normal streak, you followed your plan. If you broke rules, "
                                      "the problem may be discipline, not the strategy."),
                     dict(rows=2, say="Loss size. Normal losses are close to minus one R. Many bigger losses point to "
                                      "moved stops, slippage or oversized trades."),
                     dict(rows=3, say="Length. Compare the streak with your journal or your testing. Much longer than "
                                      "anything before is a warning sign."),
                     dict(rows=4, say="The market. If conditions clearly changed, like a quiet market turning wild, "
                                      "your setups may not fit right now."),
                     dict(rows=5, say="If everything looks normal, keep the plan at a smaller size. If not, stop and "
                                      "review. Either way, never decide in the middle of a bad day."),
                 ]),
            dict(id="account", chapter="Protect the account itself", kind="cards",
                 heading="Protect the account itself", segs=[
                     dict(say="Capital protection also happens outside your trades.", show=None),
                     dict(say="Only trade with money you can truly afford to lose. Never money for rent, bills or "
                              "emergencies.", show="Only money you can afford to lose"),
                     dict(say="Don't add new money to the account to win back losses. That turns a drawdown into a "
                              "much bigger one.", show="Never top up to win it back"),
                     dict(say="Keep leverage inside your plan. Leverage makes every streak bigger, as you saw in the "
                              "leverage lesson.", show="Keep leverage inside your plan"),
                     dict(say="And remember the real goal: to still be trading next year, with your account and your "
                              "confidence in one piece.", show="The goal: still trading next year"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes during losing streaks.", show=None),
                dict(say="One: doubling the size to win it back faster. That's how a normal streak becomes a "
                         "disaster.", show="1. Doubling up to win it back"),
                dict(say="Two: switching strategies after every few losses, so no strategy ever gets a fair test.",
                     show="2. Strategy-hopping after a few losses"),
                dict(say="Three: no written plan for drawdowns, so every decision is made under stress.",
                     show="3. No written drawdown plan"),
                dict(say="Four: going straight back to full size after one good day.",
                     show="4. Full size again after one good day"),
                dict(say="Five: taking it personally. A streak isn't a judgement on you. It's part of the numbers.",
                     show="5. Taking a streak personally"),
                dict(say="And six: never checking whether it's bad luck or a real problem. Your journal holds the "
                         "answer.", show="6. Never checking luck vs real problem"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="50% win rate, 250 trades. How unusual is a streak of 7 losses?",
                          options=["Very rare", "Fairly common", "Impossible"], answer=1, tag="STREAKS"),
                     dict(text="Example ladder: the account is 6% below its peak. What is your risk per trade?",
                          options=["1%", "0.5%", "2%"], answer=1, tag="RISK LADDER"),
                     dict(text="A streak, but you followed your rules and losses were near −1R. Best next step?",
                          options=["Double size to win it back", "Smaller size, keep the plan",
                                   "Switch strategy today"], answer=1, tag="NEXT STEP"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Your strategy wins fifty percent of the time. Over two hundred "
                             "and fifty trades, how unusual is a streak of seven losses in a row? A, very rare. B, "
                             "fairly common. Or C, impossible.",
                          "The answer is B, fairly common.",
                          "In the simulation, the typical longest streak at a fifty percent win rate was about seven. "
                          "It's a normal part of trading, so plan for it.") +
                       _q(1, "Question two. Using the example ladder, your account is six percent below its peak. "
                             "What is your risk per trade? A, one percent. B, half a percent. Or C, two percent.",
                          "The answer is B, half a percent.",
                          "Six percent is past the five percent step, so risk is halved from one percent to half a "
                          "percent, and you review your last twenty trades.") +
                       _q(2, "Question three. You're in a losing streak, but you followed your rules, and your losses "
                             "were all close to minus one R. What's the best next step? A, double your size to win it "
                             "back. B, smaller size, and keep the plan. Or C, switch strategy today.",
                          "The answer is B, smaller size, and keep the plan.",
                          "Everything points to a normal streak. Cutting size protects your capital while the plan "
                          "gets a fair chance. Doubling up or switching in a panic usually makes things worse.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Losing streaks are normal. With a forty percent win rate, eight or nine losses in a row "
                         "is a realistic part of the plan.", show="Streaks are normal: plan for them"),
                dict(say="The streak is luck. What it costs is decided by your risk per trade.",
                     show="Your size decides what a streak costs"),
                dict(say="A risk-reduction ladder cuts your size as the drawdown deepens, and you climb back one step "
                         "at a time.", show="Cut risk in drawdowns, climb back slowly"),
                dict(say="Stop-trading rules and the step-back routine protect you when things go really wrong.",
                     show="Trigger → stop → review → demo → return"),
                dict(say="And check your journal to tell a normal streak from a real problem.",
                     show="Normal streak or real problem? Check."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll build your trading journal, a pre-market checklist, and a "
                         "simple review routine for after the market closes.",
                     show="Next: Journal, Pre-Market Checklist and Review"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-09
    "c09_journal_pre_market_checklist": dict(
        code="C-09", track="C", topics=[402, 403, 404], playlist=RISK,
        title="Journal, Pre-Market Checklist and Review",
        titles=["Trading Journal, Pre-Market Checklist and Post-Market Review: A Simple Routine",
                "How to Keep a Trading Journal (with a Sample) and Review Your Trades Like a Pro",
                "Pre-Market Checklist for Beginners: Plan the Day, Journal Every Trade, Review Weekly"],
        thumb=("TRADING", "JOURNAL", "& CHECKLIST"), thumb_tag="RISK LESSON 9",
        thumb_setup="sr_bounce", panel_tag="RISK\nlesson 9",
        level="Risk & Trading Psychology - lesson 9", seo_setup=None,
        extra_tags=["trading journal", "how to keep a trading journal", "trading journal template",
                    "pre market checklist", "pre market routine day trading", "post market review",
                    "weekly trading review", "trading routine for beginners"],
        hashtags=["#tradingjournal", "#tradingroutine", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 9 of Risk & Trading Psychology. Learn what to record in a trading journal, how to turn "
                 "every result into R, and what a sample journal with example numbers can teach you. Then build a "
                 "pre-market checklist, a short post-market review, and a weekly review routine that uses your "
                 "win rate, average win and loss, and expectancy. Includes a practice quiz."),
        objectives=["Why a trading journal matters, and what to record",
                    "Recording a trade in R, with example numbers",
                    "A sample journal and what it reveals",
                    "A pre-market checklist and if-then plans",
                    "A post-market review and grading your decisions",
                    "A weekly review routine, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull",
                 panel_mode="title", segs=[
                     dict(phase=1, say="Imagine two traders who take exactly the same trades for a whole year."),
                     dict(phase=3, say="This chart is an illustrative example. They both see the range, the "
                                       "breakout and the retest."),
                     dict(phase=5, say="They both plan the entry, the stop and the target. And this time, the trade "
                                       "works for both of them."),
                     dict(phase=6, say="But one of them writes every trade down and reviews it. The other relies on "
                                       "memory. A year later, only one knows what's working. In this lesson, you'll "
                                       "build that habit: a journal, a pre-market checklist, and a review routine."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why a journal matters, and exactly what to record.",
                     show="Why journal, and what to record"),
                dict(say="Then how to record a trade in R, and what a sample journal can teach you.",
                     show="Recording in R, and a sample journal"),
                dict(say="Next, a pre-market checklist, so you start each day with a plan.",
                     show="A pre-market checklist"),
                dict(say="Then a short post-market review, and how to grade your decisions instead of your results.",
                     show="Post-market review and grading"),
                dict(say="Finally, a weekly review routine, the common mistakes, and a quiz.",
                     show="Weekly review, mistakes, and a quiz"),
            ]),
            dict(id="why", chapter="Why keep a journal?", kind="cards", heading="Why keep a journal?", segs=[
                dict(say="Let's start with why.", show=None),
                dict(say="A trading journal is a record of every trade you take: the plan, the result, and how you "
                         "felt. It can be a notebook, a spreadsheet, or an app.",
                     show="JOURNAL: a record of every trade"),
                dict(say="Memory is not reliable. We tend to remember the big wins and the painful losses, and "
                         "forget the ordinary trades in between.", show="Memory remembers the drama, not the data"),
                dict(say="A journal gives you real numbers. Your win rate, your average R, your expectancy. All the "
                         "things from the earlier risk lessons need a journal to measure.",
                     show="It gives you real numbers"),
                dict(say="It also shows your habits. Which setups work, which times of day work, and which "
                         "mistakes keep coming back.", show="It shows your habits and repeat mistakes"),
                dict(say="Most improvement in trading comes from finding and fixing one mistake at a time. You "
                         "can't fix what you don't measure.", show="You can't fix what you don't measure"),
            ]),
            dict(id="record", chapter="What to record", kind="compare", heading="What to record",
                 cols=["When", "What to write down"],
                 rows=[["Before the trade", "Setup, entry, stop, target, 1R in dollars"],
                       ["During the trade", "Any change to the plan, and why"],
                       ["After the trade", "Exit price, result in dollars and in R, fees"],
                       ["Your state", "Mood, energy and focus, from 1 to 5"],
                       ["A picture", "A screenshot of the chart, entry and exit"]],
                 segs=[
                     dict(rows=0, say="So what goes into each entry? Here's a simple list."),
                     dict(rows=1, say="Before the trade: the setup name, the entry, the stop, the target, and your one "
                                      "R in dollars."),
                     dict(rows=2, say="During the trade: any change to the plan, like moving the stop or taking a "
                                      "partial, and the reason."),
                     dict(rows=3, say="After the trade: the exit price, the result in dollars and in R, and the fees "
                                      "you paid."),
                     dict(rows=4, say="Your state: how you felt. A quick score for mood, energy and focus helps you "
                                      "spot patterns later."),
                     dict(rows=5, say="And a picture: a screenshot of the chart with your entry and exit. It's often "
                                      "the fastest way to see what really happened."),
                 ]),
            dict(id="inR", chapter="Recording a trade in R", kind="risk", fixed=True,
                 rows=["Entry: $100, stop: $99", "100 shares, so 1R = $100", "Planned target: $102 (+2R)",
                       "Actual exit: $101.50", "Profit: $150 − $3 fees = $147", "In R: $147 ÷ $100 = +1.47R"],
                 segs=[
                     dict(stage=0, rows=0, say="Let's record one trade, using R from the R multiples lesson. These are "
                                               "example numbers only."),
                     dict(stage=2, rows=2, say="You bought one hundred shares at one hundred dollars, with a stop at "
                                               "ninety nine. So one R is one hundred dollars."),
                     dict(stage=4, rows=3, say="The planned target was one hundred and two dollars, plus two R."),
                     dict(stage=4, rows=4, say="But you exited a little early, at one hundred and one dollars and "
                                               "fifty cents."),
                     dict(stage=4, rows=5, say="That's one hundred and fifty dollars of profit, minus three dollars "
                                               "of fees, so one hundred and forty seven dollars."),
                     dict(stage=4, rows=6, say="Divide by one R. The trade goes in the journal as plus one point four "
                                               "seven R. And next to it, a note: why did you exit early?"),
                 ]),
            dict(id="sample", chapter="A sample journal", kind="compare", fixed=True,
                 heading="Sample journal: five example trades", cols=["Trade", "Setup", "Result", "Plan followed?"],
                 rows=[["1", "Breakout retest", "+2R", "Yes"], ["2", "Breakout retest", "−1R", "Yes"],
                       ["3", "Chased a big candle", "−1.4R", "No: late entry"], ["4", "Pullback", "+1.2R", "Yes"],
                       ["5", "Breakout retest", "−1R", "Yes"]],
                 segs=[
                     dict(rows=0, say="Here's a short sample journal, with five example trades. A real journal has "
                                      "more columns, but these are the most important ones."),
                     dict(rows=1, say="Trade one: a breakout and retest, plus two R. The plan was followed."),
                     dict(rows=2, say="Trade two: the same setup, minus one R. Also followed. A normal, planned loss."),
                     dict(rows=3, say="Trade three: chasing a big candle, minus one point four R. The plan was not "
                                      "followed. The entry was late, and the loss was bigger than one R."),
                     dict(rows=4, say="Trade four: a pullback, plus one point two R, following the plan."),
                     dict(rows=5, say="Trade five: a breakout and retest, minus one R, following the plan."),
                 ]),
            dict(id="shows", chapter="What the journal shows", kind="compare", fixed=True,
                 heading="What the sample journal shows", cols=["", "Example numbers"],
                 rows=[["All 5 trades", "−0.2R in total"], ["The 4 planned trades", "+1.2R, about +0.3R each"],
                       ["The 1 rule break", "−1.4R"], ["The lesson", "One rule break cost more than all the gains"]],
                 segs=[
                     dict(rows=0, say="Now let's read the journal, like you would in a review."),
                     dict(rows=1, say="All five trades together: plus two, minus one, minus one point four, plus one "
                                      "point two, minus one. That's minus zero point two R."),
                     dict(rows=2, say="But the four trades that followed the plan made plus one point two R, about "
                                      "plus zero point three R each."),
                     dict(rows=3, say="The single rule break lost one point four R on its own."),
                     dict(rows=4, say="So the plan was working in this sample. One chased trade cost more than all "
                                      "the gains. Without a journal, you'd probably blame the strategy."),
                     dict(rows=4, say="Of course, five trades is far too few to judge a strategy. But a pattern like "
                                      "this, repeated over many trades, tells you exactly what to fix."),
                 ]),
            dict(id="checklist", chapter="The pre-market checklist", kind="cards",
                 heading="The pre-market checklist", segs=[
                     dict(say="Now let's prepare before the market opens.", show=None),
                     dict(say="A pre-market checklist is a short list you go through before you trade. It takes ten "
                              "to twenty minutes.", show="A short list, before you trade"),
                     dict(say="Pilots use checklists before every flight, even after thousands of flights. Not "
                              "because they forget, but because a checklist catches the one thing you'd miss.",
                          show="Like a pilot's checklist"),
                     dict(say="The goal is to start the day with a plan, so you're reacting to your plan, not to "
                              "every candle.", show="Trade your plan, not every candle"),
                     dict(say="And sometimes the checklist says: not today. That's a good result too.",
                          show="Sometimes the answer is: not today"),
                 ]),
            dict(id="flow", chapter="Checklist, step by step", kind="flow", heading="Your pre-market checklist",
                 nodes=[("You", "Sleep, mood, focus"), ("News", "Calendar, big events"), ("Levels", "Mark key areas"),
                        ("Plan", "If-then setups"), ("Risk", "1R and daily limit")],
                 segs=[
                     dict(upto=0, say="Step one is you. Did you sleep? Are you calm and focused? If you're tired, "
                                      "upset or unwell, trade smaller or not at all."),
                     dict(upto=1, say="Step two: news. Check an economic calendar for big scheduled events, like "
                                      "interest rate decisions or major reports, and note their times."),
                     dict(upto=2, say="Step three: levels. Mark the key areas on your chart, like support, resistance "
                                      "and yesterday's high and low."),
                     dict(upto=3, say="Step four: plan. Write which setups you're looking for, as simple if-then "
                                      "sentences."),
                     dict(upto=4, say="Step five: risk. Write your one R in dollars, your daily loss limit, and your "
                                      "maximum number of trades."),
                     dict(upto=4, note="You → news → levels → plan → risk.",
                          say="Then, and only then, you're ready to trade. Keep the checklist next to your screen, and "
                              "tick it off every day."),
                 ]),
            dict(id="levels", chapter="Marking your levels", kind="pattern", heading="Before the open: mark the map",
                 noise=0.03,
                 path=[[0, 0.40], [1, 0.30], [4, 0.62], [7, 0.52], [10, 0.74], [13, 0.58], [15, 0.66], [18, 0.45],
                       [21, 0.56], [24, 0.445], [27, 0.60], [30, 0.55]],
                 marks=[dict(kind="hline", y=0.74, label="YESTERDAY'S HIGH", color="level", phase=2),
                        dict(kind="hline", y=0.30, label="YESTERDAY'S LOW", color="level", phase=2),
                        dict(kind="zone", y0=0.43, y1=0.47, x0=16, x1=29, color="up", phase=3),
                        dict(kind="text", x=22.5, y=0.39, text="support zone", color="up", size=22, phase=3),
                        dict(kind="text", x=22, y=0.84, text="IF break + retest → look for a long", color="accent",
                             size=22, phase=4),
                        dict(kind="text", x=22, y=0.79, text="IF none of my setups → no trade", color="text", size=22,
                             phase=4)],
                 segs=[
                     dict(upto=31, phase=1, say="Here's what step three can look like. This is an illustrative "
                                                "example of yesterday's chart, before today's open."),
                     dict(upto=31, phase=2, say="First, mark the obvious levels that many traders watch: yesterday's "
                                                "high and yesterday's low."),
                     dict(upto=31, phase=3, say="Then the clearest support or resistance area, where price turned more "
                                                "than once."),
                     dict(upto=31, phase=4, say="Now write your plan next to them. If price breaks above yesterday's "
                                                "high and retests it, I'll look for a long. If none of my setups "
                                                "appear, I don't trade."),
                 ]),
            dict(id="ifthen", chapter="If-then plans", kind="cards", heading="If-then plans", segs=[
                dict(say="Those sentences have a name: if-then plans.", show=None),
                dict(say="An if-then plan links a situation to an action. If this happens, then I do that. It's "
                         "decided before the market opens.", show="IF this happens → THEN I do that"),
                dict(say="For example: if price breaks yesterday's high and the retest holds, then I enter, with my "
                         "stop below the retest.", show="IF breakout + retest holds → enter"),
                dict(say="If price is stuck in the middle of the range, then I wait.",
                     show="IF price is mid-range → wait"),
                dict(say="And if I hit my daily loss limit, then I stop for the day.",
                     show="IF daily limit hit → stop"),
                dict(say="When the moment comes, you don't have to think under pressure. You just check: is this my "
                         "if? Then do the then.", show="No thinking under pressure"),
            ]),
            dict(id="post", chapter="The post-market review", kind="flow", heading="The post-market review",
                 nodes=[("Collect", "Today's trades"), ("Grade", "Plan followed?"), ("Picture", "Entry and exit"),
                        ("Lesson", "One thing learned"), ("Focus", "One for tomorrow")],
                 segs=[
                     dict(upto=0, say="After the market closes, or after your trading session ends, spend ten minutes "
                                      "on a review. First, collect today's trades into your journal."),
                     dict(upto=1, say="Grade each trade. Not by profit, but by one question: did I follow my plan?"),
                     dict(upto=2, say="Save a screenshot of each trade, with the entry and exit marked."),
                     dict(upto=3, say="Write down one thing you learned today. Just one, so it's easy to remember."),
                     dict(upto=4, say="And choose one focus for tomorrow, like waiting for the candle to close before "
                                      "entering."),
                     dict(upto=4, note="Collect → grade → picture → lesson → focus.",
                          say="Keep it short and do it every day. Ten minutes of review is worth more than an hour of "
                              "watching charts."),
                 ]),
            dict(id="grade", chapter="Grade the decision", kind="compare", heading="Grade the decision, not the result",
                 cols=["", "Followed the plan", "Broke the plan"],
                 rows=[["The trade won", "Good trade", "Lucky, a risky habit"],
                       ["The trade lost", "Good trade, normal loss", "Mistake to fix first"]],
                 segs=[
                     dict(rows=0, say="Here's the most useful idea in reviewing: grade the decision, not the result. "
                                      "Every trade fits in one of four boxes."),
                     dict(rows=1, say="A win that followed the plan is a good trade. A win that broke the plan is "
                                      "lucky, and dangerous, because it teaches you a bad habit."),
                     dict(rows=2, say="A loss that followed the plan is still a good trade. It's a normal cost of "
                                      "doing business. A loss that broke the plan is the mistake to fix first."),
                     dict(rows=2, say="Over time, you want as many trades as possible in the left column, whatever "
                                      "their result. That's what you control."),
                 ]),
            dict(id="weekly", chapter="The weekly review", kind="compare", fixed=True,
                 heading="Example weekly review", cols=["Weekly stat", "Example week"],
                 rows=[["Trades", "10"], ["Win rate", "4 of 10 = 40%"], ["Avg win / avg loss", "2R / about 1.08R"],
                       ["Total and per trade", "+1.5R, so +0.15R per trade"], ["Rule breaks", "1 (the −1.5R loss)"],
                       ["Focus next week", "Wait for the candle to close"]],
                 segs=[
                     dict(rows=0, say="Once a week, step back and look at the numbers. Here's an example week, with "
                                      "example numbers."),
                     dict(rows=1, say="Ten trades in total."),
                     dict(rows=2, say="Four winners, so a forty percent win rate."),
                     dict(rows=3, say="The wins were plus two, plus one and a half, plus two and plus two and a half. "
                                      "That's eight R, or an average of two R. The six losses came to six and a half "
                                      "R, about one point zero eight R each."),
                     dict(rows=4, say="Plus eight minus six and a half is plus one and a half R for the week. Divided "
                                      "by ten trades, that's plus zero point one five R per trade, your expectancy "
                                      "from the R multiples lesson."),
                     dict(rows=5, say="There was one rule break, the minus one and a half R loss. Without it, all the "
                                      "losses would have been close to one R."),
                     dict(rows=6, say="So the focus for next week is clear: wait for the candle to close. One week is "
                                      "a tiny sample, so keep adding weeks, and look at the trend over months."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common journaling mistakes.", show=None),
                dict(say="One: only writing down the losses, or only the wins. Every trade goes in.",
                     show="1. Recording only some trades"),
                dict(say="Two: recording dollars but not R, so trades of different sizes can't be compared.",
                     show="2. Dollars only, no R"),
                dict(say="Three: skipping the why. The reason for each decision is the most useful part.",
                     show="3. No reasons, just numbers"),
                dict(say="Four: collecting data but never reviewing it. A journal you never read can't help you.",
                     show="4. Never reviewing it"),
                dict(say="Five: making the journal so complicated that you stop using it after a week. Start "
                         "simple.", show="5. Too complicated to keep up"),
                dict(say="And six: trying to fix ten things at once. Pick one focus per week.",
                     show="6. Fixing everything at once"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="1R = $100. You made $147 after fees. What goes in the journal?",
                          options=["+0.47R", "+1.47R", "+14.7R"], answer=1, tag="IN R"),
                     dict(text="You broke your plan, and the trade won. How should you grade it?",
                          options=["A good trade", "Lucky, a habit to fix", "It doesn't matter"], answer=1,
                          tag="GRADING"),
                     dict(text="Which belongs on a pre-market checklist?",
                          options=["Key levels and news times", "Only yesterday's profit", "Other traders' tips"],
                          answer=0, tag="CHECKLIST"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. One R is one hundred dollars, and you made one hundred and forty "
                             "seven dollars after fees. What goes in the journal? A, plus zero point four seven R. B, "
                             "plus one point four seven R. Or C, plus fourteen point seven R.",
                          "The answer is B, plus one point four seven R.",
                          "One hundred and forty seven dollars divided by one R of one hundred dollars is one point "
                          "four seven.") +
                       _q(1, "Question two. You broke your plan, and the trade won. How should you grade it? A, a good "
                             "trade. B, lucky, and a habit to fix. Or C, it doesn't matter.",
                          "The answer is B, lucky, and a habit to fix.",
                          "A win from breaking your plan teaches a bad habit. Grade the decision, not the result.") +
                       _q(2, "Question three. Which of these belongs on a pre-market checklist? A, key levels and news "
                             "times. B, only yesterday's profit. Or C, other traders' tips.",
                          "The answer is A, key levels and news times.",
                          "The checklist covers you, the news, your levels, your if-then plans and your risk. "
                          "Yesterday's profit and other people's tips don't tell you what to do today.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A journal records every trade: the plan, the result in R, the reasons, and how you felt.",
                     show="Journal every trade, in R, with reasons"),
                dict(say="Reading it shows what's really working, and which mistakes cost the most.",
                     show="It shows what works and what costs"),
                dict(say="Before the open, run your checklist: you, news, levels, plan, and risk.",
                     show="You → news → levels → plan → risk"),
                dict(say="After the session, review and grade the decision, not the result.",
                     show="Grade the decision, not the result"),
                dict(say="Every week, check your numbers and pick one thing to improve.",
                     show="Weekly: numbers + one focus"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll look at three of the most expensive habits in trading: "
                         "FOMO, revenge trading and overtrading, and how to catch them early.",
                     show="Next: FOMO, Revenge Trading and Overtrading"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-10
    "c10_fomo_revenge_trading_overtrading": dict(
        code="C-10", track="C", topics=[405, 406, 407], playlist=RISK,
        title="FOMO, Revenge Trading and Overtrading",
        titles=["FOMO, Revenge Trading and Overtrading: How to Spot Them and Rules That Help",
                "How to Stop Revenge Trading and Overtrading (Trading Psychology for Beginners)",
                "Trading FOMO Explained: Why Chasing Hurts and What to Do Instead"],
        thumb=("FOMO &", "REVENGE", "TRADING"), thumb_tag="RISK LESSON 10",
        thumb_setup="impulse", panel_tag="RISK\nlesson 10",
        level="Risk & Trading Psychology - lesson 10", seo_setup=None,
        extra_tags=["trading fomo", "fomo trading", "revenge trading", "how to stop revenge trading",
                    "overtrading", "how to stop overtrading", "trading psychology for beginners",
                    "trading discipline", "chasing trades"],
        hashtags=["#tradingpsychology", "#fomo", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 10 of Risk & Trading Psychology. Learn to recognise three of the most common and costly "
                 "trading habits: FOMO, revenge trading and overtrading. Example numbers show what chasing does to "
                 "your reward-to-risk and what extra trades do to a day's result. Then build simple, concrete "
                 "rules and a pause routine that help you catch them early. Education only, not therapy or "
                 "medical advice. Includes a practice quiz."),
        objectives=["Why strong feelings in trading are normal",
                    "What FOMO is, and the real cost of chasing",
                    "What revenge trading and overtrading look like",
                    "The warning signs of each, side by side",
                    "Concrete rules and a simple pause routine",
                    "Missed trades, tracking emotions, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="The trade everyone is talking about",
                 noise=0.025,
                 path=[[0, 0.38], [3, 0.44], [6, 0.35], [9, 0.44], [12, 0.36], [14, 0.40], [16, 0.52], [18, 0.60],
                       [20, 0.72], [23, 0.58], [26, 0.455], [29, 0.54], [31, 0.52]],
                 marks=[dict(kind="hline", y=0.445, label="RANGE HIGH", color="level", phase=1),
                        dict(kind="arrow", at=20, where="high", text="late entry", dx=5, dy=-0.06, color="stop", phase=2),
                        dict(kind="text", x=29, y=0.60, text="deep in the red", color="down", size=22, phase=3),
                        dict(kind="point", at=26, where="low", label="the calm entry", color="target", phase=4)],
                 segs=[
                     dict(upto=15, phase=1, say="This is an illustrative example. Price has been stuck sideways for "
                                                "a while, below a clear range high."),
                     dict(upto=21, phase=2, say="Then it explodes. Big green candles, and everyone seems to be making "
                                                "money. You can't stand watching any more, so you buy, near the top."),
                     dict(upto=27, phase=3, say="And price pulls back, as it often does after a fast move. Within "
                                                "minutes, your trade is deep in the red."),
                     dict(upto=32, phase=4, say="A patient trader waited for the pullback to the range high. Same "
                                                "market, very different risk. In this lesson you'll learn to spot "
                                                "FOMO, revenge trading and overtrading, and simple rules that help."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why strong feelings in trading are completely normal.",
                     show="Why strong feelings are normal"),
                dict(say="Then FOMO, and what chasing really costs, with example numbers.",
                     show="FOMO and the cost of chasing"),
                dict(say="Next, revenge trading and overtrading, and the warning signs of all three, side by side.",
                     show="Revenge trading, overtrading, warning signs"),
                dict(say="Then concrete rules, and a simple pause routine you can use in the moment.",
                     show="Rules and a pause routine"),
                dict(say="Finally, why missing a trade is fine, how to track emotions, and a quiz.",
                     show="Missed trades, tracking emotions, quiz"),
            ]),
            dict(id="normal", chapter="Feelings are normal", kind="cards", heading="Feelings are normal", segs=[
                dict(say="Before we start, an important point.", show=None),
                dict(say="Fear, excitement, frustration and boredom are normal human reactions when money is on the "
                         "line. Every trader feels them, including professionals.",
                     show="Every trader feels strong emotions"),
                dict(say="Feeling them doesn't mean you're weak or bad at trading. The problem is only when the "
                         "feeling makes the decision instead of your plan.", show="The issue: feelings making decisions"),
                dict(say="So the goal isn't to feel nothing. It's to notice the feeling early, and have a rule ready "
                         "for that moment.", show="Notice early, have a rule ready"),
                dict(say="This lesson is trading education. It isn't therapy or medical advice. If trading is "
                         "affecting your wellbeing, it's always okay to step back and get support.",
                     show="Education only, not therapy or medical advice"),
            ]),
            dict(id="fomo", chapter="What is FOMO?", kind="cards", heading="What is FOMO?", segs=[
                dict(say="Let's start with FOMO.", show=None),
                dict(say="FOMO stands for fear of missing out. In trading, it's the urge to jump into a move because "
                         "it's leaving without you.", show="FOMO: the fear of missing out"),
                dict(say="It often shows up after big, fast candles, or when you see other people posting about "
                         "their profits.", show="After big candles or others' profits"),
                dict(say="The typical result is a late entry, far from any level, with the stop either far away or "
                         "placed in a random spot.", show="Late entry, far from any level"),
                dict(say="And because you entered late, you often buy just before the pullback that patient traders "
                         "were waiting for.", show="You buy right before the pullback"),
                dict(say="Let's put numbers on that.", show=None),
            ]),
            dict(id="chasing", chapter="The cost of chasing", kind="compare", fixed=True,
                 heading="Same trade idea, two entries", cols=["", "Planned entry", "Chased entry"],
                 rows=[["Entry", "$50.00", "$51.60"], ["Stop", "$49.00", "$49.00"], ["Target", "$52.00", "$52.00"],
                       ["Risk per share", "$1.00", "$2.60"], ["Reward per share", "$2.00", "$0.40"],
                       ["Reward-to-risk", "2 to 1", "About 0.15 to 1"]],
                 segs=[
                     dict(rows=0, say="Here's the same trade idea with two different entries. Example numbers only."),
                     dict(rows=1, say="The planned entry is at fifty dollars, on the retest of the level. The chased "
                                      "entry is at fifty one dollars and sixty cents, after a big candle."),
                     dict(rows=3, say="The stop belongs below the level, at forty nine dollars, for both. And the "
                                      "target is the same, fifty two dollars."),
                     dict(rows=4, say="So the risk per share is one dollar for the planned entry, but two dollars and "
                                      "sixty cents for the chased one."),
                     dict(rows=5, say="The reward per share is two dollars for the planned entry, but only forty "
                                      "cents for the chased one."),
                     dict(rows=6, say="That's two to one, versus about zero point one five to one. To break even at "
                                      "that ratio, you'd need to win about eighty seven percent of the time, before "
                                      "costs. Chasing quietly destroys the math."),
                 ]),
            dict(id="revenge", chapter="What is revenge trading?", kind="cards", heading="What is revenge trading?",
                 segs=[
                     dict(say="The second habit is revenge trading.", show=None),
                     dict(say="Revenge trading means taking a trade to win back a loss, rather than because your "
                              "setup appeared. You met it briefly in the loss limits lesson.",
                          show="Trading to win back a loss"),
                     dict(say="It usually comes right after a painful loss, or a loss that felt unfair, like a stop "
                              "hit by one tick.", show="Right after a painful or 'unfair' loss"),
                     dict(say="The signs are a bigger size than usual, a trade that doesn't fit your plan, and a "
                              "rush to get in.", show="Bigger size, no setup, in a rush"),
                     dict(say="The market doesn't know you lost, and it doesn't owe you anything. Each trade is a new "
                              "event, with its own risk.", show="The market doesn't owe you anything"),
                 ]),
            dict(id="overtrading", chapter="What is overtrading?", kind="cards", heading="What is overtrading?",
                 segs=[
                     dict(say="The third habit is overtrading.", show=None),
                     dict(say="Overtrading means taking more trades than your plan calls for. Trades that are "
                              "outside your setups, or lower quality, just to be doing something.",
                          show="More trades than your plan calls for"),
                     dict(say="It often comes from boredom in a slow market, from FOMO, or from wanting to make a "
                              "set amount each day.", show="From boredom, FOMO, or daily targets"),
                     dict(say="Each extra trade has costs: fees, spread and slippage. And weaker setups often have "
                              "a weaker edge, or none at all.", show="Extra costs, weaker edge"),
                     dict(say="Overtrading can also tire you out, so your best setup later in the day gets a worse "
                              "decision.", show="It tires you out for the good setups"),
                 ]),
            dict(id="overcost", chapter="The cost of overtrading", kind="compare", fixed=True,
                 heading="An example day, two traders", cols=["", "3 planned trades", "12 trades"],
                 rows=[["Planned setups", "3 × +0.2R", "3 × +0.2R"], ["Extra trades", "None", "9 × −0.1R"],
                       ["Costs, 0.05R per trade", "3 × −0.05R", "12 × −0.05R"], ["Day's result", "+0.45R", "−0.9R"]],
                 segs=[
                     dict(rows=0, say="Let's compare two traders on the same day. These are example numbers, to show "
                                      "the idea."),
                     dict(rows=1, say="Both take the same three planned setups. Say each one is worth plus zero point "
                                      "two R on average, before costs."),
                     dict(rows=2, say="The second trader also takes nine extra trades out of boredom and FOMO. Say "
                                      "those are worth minus zero point one R each on average."),
                     dict(rows=3, say="Every trade costs about zero point zero five R in fees and slippage. That's "
                                      "three costs for the first trader, and twelve for the second."),
                     dict(rows=4, say="The first trader ends the day at plus zero point four five R. The second ends at "
                                      "minus zero point nine R."),
                     dict(rows=4, say="Same market, same good setups. The extra trades didn't just add nothing. They "
                                      "turned a winning day into a losing one."),
                 ]),
            dict(id="signs", chapter="Warning signs", kind="compare", heading="Warning signs",
                 cols=["", "FOMO", "Revenge", "Overtrading"],
                 rows=[["The thought", "'It's leaving without me'", "'I need it back now'", "'I should be doing "
                                                                                          "something'"],
                       ["What you do", "Enter late, far from a level", "Bigger size after a loss",
                        "Trades outside your setups"],
                       ["The feeling", "Urgency, excitement", "Anger, frustration", "Boredom, restlessness"],
                       ["A rule that helps", "No setup, no trade", "Cool-down after a loss", "A max trades per day"]],
                 segs=[
                     dict(rows=0, say="Here are the three habits side by side, so you can recognise them early."),
                     dict(rows=1, say="The thought. FOMO says: it's leaving without me. Revenge says: I need it back "
                                      "now. Overtrading says: I should be doing something."),
                     dict(rows=2, say="What you do. With FOMO, you enter late. With revenge, you trade bigger after "
                                      "a loss. With overtrading, you take trades outside your setups."),
                     dict(rows=3, say="The feeling. Urgency and excitement. Anger and frustration. Boredom and "
                                      "restlessness."),
                     dict(rows=4, say="And a rule that helps each one. We'll look at these rules next."),
                 ]),
            dict(id="triggers", chapter="Know your triggers", kind="cards", heading="Know your triggers", segs=[
                dict(say="Each of these habits has triggers: situations that make it much more likely. Knowing yours "
                         "is half the work.", show=None),
                dict(say="Right after a loss, especially a big one, or one that felt unfair. That's the classic "
                         "revenge trigger.", show="Right after a painful loss"),
                dict(say="Right after a big win. You feel unbeatable, so you size up or trade setups you'd normally "
                         "skip.", show="Right after a big win"),
                dict(say="Slow, quiet markets, when nothing is happening and boredom kicks in. That's when "
                         "overtrading starts.", show="Slow, quiet markets"),
                dict(say="Fast moves and busy news days, when prices jump and everyone is talking about it. That's "
                         "prime time for FOMO.", show="Fast moves and busy news days"),
                dict(say="And your own state: tired, hungry, stressed, or trading late in the session. Write down "
                         "your personal triggers, and add a rule for each one.", show="Tired, stressed, late in the day"),
            ]),
            dict(id="fomorules", chapter="Rules for FOMO", kind="cards", heading="Rules for FOMO", segs=[
                dict(say="Here are some concrete rules against FOMO. Pick the ones that fit you, and write them "
                         "down.", show=None),
                dict(say="No setup, no trade. If the move didn't come from one of your written setups, it's not "
                         "your trade.", show="No setup, no trade"),
                dict(say="A distance rule. For example: if price is more than half your stop distance away from "
                         "the level, you don't enter.", show="Too far from the level? Don't enter."),
                dict(say="Use price alerts at your levels, instead of staring at every candle.",
                     show="Set alerts, stop staring"),
                dict(say="Mute the noise. Other people's profit posts are not part of your plan.",
                     show="Mute other people's profit posts"),
                dict(say="And accept missed trades. A missed trade costs you nothing. A chased trade can cost "
                         "you a lot.", show="A missed trade costs nothing"),
            ]),
            dict(id="morerules", chapter="More rules that help", kind="cards", heading="Revenge and overtrading",
                 segs=[
                     dict(say="And here are rules for revenge trading and overtrading.", show=None),
                     dict(say="A cool-down after every loss. For example, fifteen minutes away from the screen "
                              "before the next trade.", show="Cool-down after a loss, e.g. 15 min"),
                     dict(say="Your size never goes up after a loss. Same size, or smaller.",
                          show="Size never goes UP after a loss"),
                     dict(say="A maximum number of trades per day, for example three, and your daily loss limit from "
                              "the earlier lesson.", show="Max trades per day + daily loss limit"),
                     dict(say="Trading hours. Trade only during the window when your setups appear, then close the "
                              "platform.", show="Fixed trading hours, then close"),
                     dict(say="No daily money target. The market doesn't care what you need today, and a target "
                              "pushes you to force trades.", show="No daily money target"),
                 ]),
            dict(id="pause", chapter="The pause routine", kind="flow", heading="The pause routine",
                 nodes=[("Notice", "Name the feeling"), ("Pause", "Hands off, breathe"), ("Check", "Is it my setup?"),
                        ("Size", "Normal size only"), ("Decide", "Trade or skip")],
                 segs=[
                     dict(upto=0, say="Rules work best with a short routine for the moment itself. First, notice the "
                                      "feeling, and name it. I'm feeling FOMO. I'm angry about that loss."),
                     dict(upto=1, say="Pause. Take your hand off the mouse, and take a few slow breaths. Even one "
                                      "minute can change the decision."),
                     dict(upto=2, say="Check: is this one of my written setups? Is it on my plan for today?"),
                     dict(upto=3, say="Check the size: is it my normal size, or am I trying to make something back?"),
                     dict(upto=4, say="Then decide. Take the trade by the plan, or skip it. Both are good outcomes."),
                     dict(upto=4, note="Notice → pause → check → size → decide.",
                          say="Naming a feeling sounds simple, but it creates a small gap between the urge and the "
                              "action. That gap is where good decisions happen."),
                 ]),
            dict(id="another", chapter="Another setup will come", kind="pattern", heading="Missed it? Wait for the next one",
                 noise=0.02,
                 path=[[0, 0.25], [3, 0.30], [7, 0.55], [9, 0.52], [11, 0.58], [13, 0.525], [15, 0.585], [17, 0.52],
                       [19, 0.58], [21, 0.68], [24, 0.595], [28, 0.74], [30, 0.71]],
                 marks=[dict(kind="text", x=7.5, y=0.33, text="missed move", color="muted", size=22, phase=1),
                        dict(kind="zone", y0=0.52, y1=0.59, x0=8, x1=20, color="level", phase=2),
                        dict(kind="text", x=14, y=0.47, text="new range", color="level", size=22, phase=2),
                        dict(kind="arrow", at=24, where="low", text="retest = planned setup", dx=3, dy=0.25,
                             color="target", phase=3)],
                 segs=[
                     dict(upto=8, phase=1, say="Here's an illustrative example. You missed this move. It happened "
                                               "while you were away, or before your setup appeared."),
                     dict(upto=20, phase=2, say="Instead of chasing, you wait. Price slows down and builds a new range. "
                                                "This happens again and again in markets."),
                     dict(upto=25, phase=3, say="Then a breakout, and a retest of the range high. Now there's a planned "
                                                "setup, with a clear level for your stop."),
                     dict(upto=31, phase=4, say="This one worked, but it could have failed, and that would have been a "
                                                "normal, planned loss. The point is: the market keeps offering setups. "
                                                "You don't need to catch every move."),
                 ]),
            dict(id="track", chapter="Track it, get support", kind="cards", heading="Track it, and get support",
                 segs=[
                     dict(say="Two last habits.", show=None),
                     dict(say="First, track your emotions in your journal from the last lesson. Add a simple tag to "
                              "each trade: calm, FOMO, revenge, or bored.", show="Tag trades: calm, FOMO, revenge, bored"),
                     dict(say="After a few weeks, compare the results in R for each tag. Many traders find that their "
                              "tagged trades are where most of the losses come from.",
                          show="Compare your R for each tag"),
                     dict(say="Second, look after yourself. If trading is hurting your sleep, your money, or your "
                              "relationships, take a break from it.", show="Hurting sleep, money, relationships? Pause."),
                     dict(say="Talk to someone you trust. And if you're struggling, a qualified professional can "
                              "help. That's a sign of strength, not weakness.", show="Talking to someone is a strength"),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You missed the entry, and price is now far from the level. What fits the plan?",
                          options=["Chase it now", "Let it go, wait for the next", "Double the size"], answer=1,
                          tag="FOMO"),
                     dict(text="After a loss you feel angry and want to win it back now. Best first step?",
                          options=["Pause and take a break", "Trade bigger", "Trade a new market"], answer=0,
                          tag="REVENGE"),
                     dict(text="Chased entry $51.60, stop $49, target $52. What is the reward-to-risk?",
                          options=["About 2 to 1", "About 1 to 1", "About 0.15 to 1"], answer=2, tag="CHASING"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You missed the entry, and price is now far from the level. What "
                             "fits your plan? A, chase it now. B, let it go, and wait for the next setup. Or C, double "
                             "the size.",
                          "The answer is B, let it go, and wait for the next setup.",
                          "A missed trade costs you nothing. Chasing far from the level makes your risk bigger and "
                          "your reward smaller.") +
                       _q(1, "Question two. After a loss, you feel angry and want to win it back right now. What's the "
                             "best first step? A, pause and take a break. B, trade bigger. Or C, trade a new market.",
                          "The answer is A, pause and take a break.",
                          "Anger plus urgency is the classic sign of revenge trading. A cool-down gives your plan a "
                          "chance to make the next decision, not the feeling.") +
                       _q(2, "Question three. A chased entry at fifty one dollars and sixty cents, a stop at forty nine "
                             "dollars, and a target at fifty two. What is the reward-to-risk? A, about two to one. B, "
                             "about one to one. Or C, about zero point one five to one.",
                          "The answer is C, about zero point one five to one.",
                          "The risk is two dollars and sixty cents, and the reward is only forty cents. Forty cents "
                          "divided by two sixty is about zero point one five.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Strong feelings are normal. The goal is to notice them early, and let your plan decide.",
                     show="Notice the feeling, let the plan decide"),
                dict(say="FOMO makes you chase. Late entries mean bigger risk and smaller reward.",
                     show="FOMO: chasing ruins the math"),
                dict(say="Revenge trading tries to win back a loss. Overtrading adds trades your plan never asked "
                         "for.", show="Revenge and overtrading: unplanned trades"),
                dict(say="Write rules for each: no setup no trade, a cool-down after losses, and a maximum number of "
                         "trades.", show="No setup, cool-down, max trades"),
                dict(say="In the moment: notice, pause, check, size, decide. And remember, a missed trade costs "
                         "nothing.", show="Notice → pause → check → size → decide"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll look at two thinking traps: confirmation bias and loss "
                         "aversion, and how they quietly shape your trading decisions.",
                     show="Next: Confirmation Bias and Loss Aversion"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
}
