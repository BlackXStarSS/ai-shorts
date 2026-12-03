"""lessons_part_c1.py - C-02 .. C-06 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

LESSONS = {
    # ------------------------------------------------------------------ C-02
    "c02_r_multiples_expectancy": dict(
        code="C-02", track="C", topics=[388, 389], playlist=RISK,
        title="R Multiples and Expectancy",
        titles=["R Multiples and Expectancy Explained: Does Your Strategy Really Make Money?",
                "Trading Expectancy for Beginners: Win Rate, R Multiples and the Math That Matters",
                "What Is an R Multiple? Expectancy in Trading with Simple Examples"],
        thumb=("R MULTIPLES", "EXPECTANCY", "EXPLAINED"), thumb_tag="RISK LESSON 2",
        thumb_setup="breakout_retest", panel_tag="RISK\nlesson 2",
        level="Risk & Trading Psychology - lesson 2", seo_setup=None,
        extra_tags=["r multiples trading", "trading expectancy", "expectancy formula trading", "win rate vs risk reward",
                    "what is 1r in trading", "risk reward ratio explained", "does my strategy make money",
                    "trading math for beginners"],
        hashtags=["#riskmanagement", "#tradingexpectancy", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 2 of Risk & Trading Psychology. Learn how to measure every trade in R, the amount you "
                 "planned to risk, and how to calculate expectancy: the average result per trade over many trades. "
                 "Worked examples with simple example numbers show why a high win rate on its own means nothing, "
                 "and how to check your own trades. Includes a practice quiz."),
        objectives=["What 1R is, and how to turn any result into an R multiple",
                    "Why R makes trades and strategies easy to compare",
                    "The expectancy formula, step by step",
                    "Worked examples with simple example numbers",
                    "Why a high win rate alone means nothing",
                    "How to measure your own expectancy, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull",
                 panel_mode="title", segs=[
                     dict(phase=1, say="Here's a simple question that most new traders can't answer: does my "
                                       "strategy actually make money?"),
                     dict(phase=3, say="Not on one trade, and not in one good week. Over hundreds of trades, wins and "
                                       "losses together."),
                     dict(phase=5, say="This chart is an illustrative example. The trade has a planned entry, a stop, "
                                       "and a target at two times the risk."),
                     dict(phase=6, say="This one reached its target. In this lesson you'll learn to call that a plus "
                                       "two R trade, and to use R multiples and expectancy to judge a strategy by its "
                                       "math, not by how it feels."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what one R is, and how to turn any win or loss into an R multiple.",
                     show="What 1R is, and R multiples"),
                dict(say="Then why measuring in R makes trades and strategies easy to compare.",
                     show="Why R makes comparing easy"),
                dict(say="Next, expectancy: the average result per trade, and the simple formula behind it.",
                     show="The expectancy formula"),
                dict(say="We'll work through examples, and see why a high win rate on its own means nothing.",
                     show="Worked examples and the win rate trap"),
                dict(say="Finally, how to measure your own expectancy, the mistakes to avoid, and a quiz.",
                     show="Measure your own, mistakes, and a quiz"),
            ]),
            dict(id="what_r", chapter="What is 1R?", kind="cards", heading="What is 1R?", segs=[
                dict(say="Let's start with one letter: R.", show=None),
                dict(say="R is short for risk. One R is the amount you planned to lose on a trade if your stop is "
                         "hit. You decide it before you enter.", show="1R = the amount you planned to risk"),
                dict(say="In the last lesson, you learned to set that amount with a rule, like one percent of your "
                         "account. That dollar amount is your one R.", show="Your risk rule sets the size of 1R"),
                dict(say="Every result can then be measured in R. Win twice what you risked, and that's plus two R. "
                         "Lose your planned amount, and that's minus one R.", show="Win 2× your risk = +2R"),
                dict(say="This sounds small, but it changes how you see trading. You stop thinking in dollars and "
                         "start thinking in units of risk.", show="Think in units of risk, not dollars"),
                dict(say="And that's useful, because dollars change with account size and position size. R stays "
                         "the same.", show="Dollars change. R stays comparable."),
            ]),
            dict(id="ladder", chapter="R on the price ladder", kind="risk", fixed=True,
                 rows=["Entry: $100.00", "Stop: $99.00", "1R = $1.00 per share", "Size: 100 shares",
                       "1R in dollars: $100", "Target: $102.00 = +2R", "+2R in dollars: $200"],
                 segs=[
                     dict(stage=0, rows=0, say="Let's see R on a price ladder, with example numbers only."),
                     dict(stage=1, rows=1, say="You plan to buy at one hundred dollars."),
                     dict(stage=2, rows=3, say="Your stop is at ninety nine dollars. The distance from entry to stop "
                                               "is one dollar per share. That distance is one R."),
                     dict(stage=2, rows=5, say="Say your position is one hundred shares. Then one R in dollars is one "
                                               "hundred dollars. That's what you lose if the stop is hit."),
                     dict(stage=3, rows=5, say="One R above the entry is one hundred and one dollars. Reaching it "
                                               "would be a plus one R move."),
                     dict(stage=4, rows=7, say="And the target, at one hundred and two dollars, is two R away. If it's "
                                               "hit, you make two hundred dollars, or plus two R."),
                     dict(stage=4, rows=7, say="Notice that the stop defines everything. Without a stop, you have no "
                                               "R, and you can't measure the trade properly."),
                 ]),
            dict(id="multiples", chapter="Turning results into R", kind="compare", fixed=True,
                 heading="Turning results into R", cols=["Result in $", "Planned risk (1R)", "R multiple"],
                 rows=[["+$200", "$100", "+2R"], ["+$250", "$100", "+2.5R"], ["−$100", "$100", "−1R"],
                       ["−$130", "$100", "−1.3R"], ["$0", "$100", "0R"]],
                 segs=[
                     dict(rows=0, say="To turn any result into an R multiple, divide the result by your planned "
                                      "risk. Here are some example numbers, all with one R equal to one hundred "
                                      "dollars."),
                     dict(rows=1, say="You made two hundred dollars. Two hundred divided by one hundred is plus two R."),
                     dict(rows=2, say="You made two hundred and fifty dollars. That's plus two and a half R."),
                     dict(rows=3, say="You lost one hundred dollars, exactly your plan. That's minus one R, a normal, "
                                      "planned loss."),
                     dict(rows=4, say="You lost one hundred and thirty dollars. That's minus one point three R. Losing "
                                      "more than one R is a warning sign: slippage, fees, or a stop that was moved."),
                     dict(rows=5, say="And you closed at break-even. That's zero R. Now every trade, big or small, is "
                                      "measured on the same scale."),
                 ]),
            dict(id="why_r", chapter="Why R makes comparing easy", kind="cards", heading="Why measure in R?",
                 segs=[
                     dict(say="Why go to this trouble? Here are four good reasons.", show=None),
                     dict(say="One: you can compare trades of different sizes. A forty dollar win on a small trade and "
                              "a four hundred dollar win on a big trade might both be plus two R.",
                          show="1. Compare trades of any size"),
                     dict(say="Two: you can compare different markets and strategies, like stocks and futures, on the "
                              "same scale.", show="2. Compare markets and strategies"),
                     dict(say="Three: your results don't change meaning when your account grows or shrinks. Plus two "
                              "R is plus two R on any account.", show="3. Works on any account size"),
                     dict(say="Four: it shows discipline. If most of your losses are close to minus one R, you're "
                              "following your stops. If many are bigger, something needs fixing.",
                          show="4. Losses near −1R = stops respected"),
                 ]),
            dict(id="expectancy", chapter="What is expectancy?", kind="cards", fixed=True,
                 heading="What is expectancy?", segs=[
                     dict(say="Now the big idea of this lesson: expectancy.", show=None),
                     dict(say="Expectancy is the average result per trade, over many trades. When you measure it in R, "
                              "it tells you what one trade is worth on average.",
                          show="Expectancy = average result per trade"),
                     dict(say="Here's the formula. Win rate times average win, minus loss rate times average loss.",
                          show="E = (win% × avg win) − (loss% × avg loss)"),
                     dict(say="Win rate is the share of trades that win. Loss rate is the share that lose. Together "
                              "they add up to one hundred percent of your trades.",
                          show="Win rate + loss rate = all your trades"),
                     dict(say="If expectancy is above zero, the strategy made money on average in your sample. If it's "
                              "below zero, it lost money on average, no matter how good it felt.",
                          show="Above 0 = positive edge.  Below 0 = losing"),
                     dict(say="One honest warning: expectancy describes the past. It's an estimate, not a promise "
                              "about the next trade or the next month.", show="An estimate from the past, not a promise"),
                 ]),
            dict(id="worked", chapter="A worked example", kind="flow", fixed=True, heading="A worked example",
                 nodes=[("Win side", "40% × 2R = 0.8R"), ("Loss side", "60% × 1R = 0.6R"),
                        ("Subtract", "0.8R − 0.6R"), ("Result", "+0.2R per trade"),
                        ("100 trades", "About +20R")],
                 segs=[
                     dict(upto=0, say="Let's work through one example. These are example numbers. The strategy wins "
                                      "forty percent of the time, and the average win is two R. So the win side is "
                                      "zero point four times two, which is zero point eight R."),
                     dict(upto=1, say="It loses sixty percent of the time, and the average loss is one R. So the loss "
                                      "side is zero point six times one, which is zero point six R."),
                     dict(upto=2, say="Now subtract the loss side from the win side. Zero point eight minus zero point "
                                      "six."),
                     dict(upto=3, say="The expectancy is plus zero point two R per trade. On average, each trade is "
                                      "worth one fifth of your risk."),
                     dict(upto=4, say="Over one hundred trades, that adds up to about plus twenty R, before costs. If "
                                      "one R is one hundred dollars, that's roughly two thousand dollars."),
                     dict(upto=4, note="It loses 6 trades out of 10 and still has a positive edge.",
                          say="Notice something. This strategy loses more often than it wins, and it still has a "
                              "positive expectancy in this example. The size of the wins makes the difference."),
                 ]),
            dict(id="trap", chapter="The win rate trap", kind="compare", fixed=True, heading="Three example strategies",
                 cols=["", "Win rate", "Avg win / avg loss", "Expectancy"],
                 rows=[["Strategy A", "80%", "0.2R / 1R", "−0.04R"], ["Strategy B", "40%", "2R / 1R", "+0.2R"],
                       ["Strategy C", "35%", "3R / 1R", "+0.4R"]],
                 segs=[
                     dict(rows=0, say="Now let's compare three made-up strategies. Which one would you pick? Example "
                                      "numbers only."),
                     dict(rows=1, say="Strategy A wins eighty percent of the time. That sounds great. But its average "
                                      "win is only zero point two R, and its average loss is a full one R."),
                     dict(rows=1, say="Do the math. Zero point eight times zero point two is zero point one six. Zero "
                                      "point two times one is zero point two. The expectancy is minus zero point zero "
                                      "four R. It loses money on average."),
                     dict(rows=2, say="Strategy B is our worked example: forty percent winners at two R, for plus zero "
                                      "point two R per trade."),
                     dict(rows=3, say="Strategy C wins only thirty five percent of the time, but its average win is "
                                      "three R. Zero point three five times three is one point zero five, minus zero "
                                      "point six five. That's plus zero point four R."),
                     dict(rows=3, say="The strategy that wins most often is the only one that loses money here. A win "
                                      "rate on its own tells you nothing. You always need the size of the wins and "
                                      "losses too."),
                 ]),
            dict(id="curve", chapter="How Strategy A feels", kind="pattern", style="line", noise=0.012,
                 heading="Strategy A: many small wins, few big losses",
                 path=[[0, 0.50], [5, 0.60], [6, 0.40], [12, 0.52], [13, 0.32], [19, 0.44], [20, 0.25],
                       [26, 0.37], [27, 0.18], [30, 0.22]],
                 marks=[dict(kind="hline", y=0.50, label="START", color="muted", dashed=True, phase=1),
                        dict(kind="text", x=3, y=0.66, text="small wins", color="up", size=22, phase=2),
                        dict(kind="text", x=8.5, y=0.36, text="one loss", color="down", size=22, phase=2),
                        dict(kind="text", x=23, y=0.10, text="slow slide down", color="down", size=24, phase=3)],
                 segs=[
                     dict(upto=6, phase=1, say="Here's what a strategy like A can feel like. This is an illustrative "
                                               "example of an account balance over time, drawn as a line."),
                     dict(upto=7, phase=2, say="Win, win, win, win, win. Five small wins in a row. You feel skilled. "
                                               "Then one normal loss wipes out all of them, and more."),
                     dict(upto=14, phase=2, say="Then it happens again. Lots of small, happy wins, then one loss that "
                                                "takes it all back."),
                     dict(upto=31, phase=3, say="Trade by trade it feels like you're winning most days. But the line "
                                                "slides lower over time. That's what negative expectancy looks like."),
                 ]),
            dict(id="measure", chapter="Measure your own expectancy", kind="compare", fixed=True,
                 heading="Ten example trades", cols=["Step", "Example numbers"],
                 rows=[["Results in R", "+2, −1, −1, +2.5, −1, +1.5, −1, −1, +3, −1"], ["Win rate", "4 of 10 = 40%"],
                       ["Average win", "(2 + 2.5 + 1.5 + 3) ÷ 4 = 2.25R"], ["Average loss", "1R"],
                       ["Expectancy", "0.4 × 2.25 − 0.6 × 1 = +0.3R"]],
                 segs=[
                     dict(rows=0, say="Now let's measure expectancy from a trading journal. Here are ten example "
                                      "trades, already written in R."),
                     dict(rows=1, say="Plus two, minus one, minus one, plus two and a half, minus one, plus one and a "
                                      "half, minus one, minus one, plus three, minus one."),
                     dict(rows=2, say="Four of the ten trades won. So the win rate is forty percent, and the loss rate "
                                      "is sixty percent."),
                     dict(rows=3, say="The average win: add up the four wins, which makes nine R, and divide by four. "
                                      "That's two point two five R."),
                     dict(rows=4, say="All six losses were one R, so the average loss is one R."),
                     dict(rows=5, say="Expectancy: zero point four times two point two five is zero point nine. Minus "
                                      "zero point six. That's plus zero point three R per trade."),
                     dict(rows=5, say="A shortcut gives the same answer: add up all the R results, which is plus three "
                                      "R, and divide by the number of trades, ten. Plus zero point three R."),
                 ]),
            dict(id="sample", chapter="Sample size and costs", kind="cards", heading="Sample size and costs", segs=[
                dict(say="Before you trust that number, two honest warnings.", show=None),
                dict(say="First, ten trades is far too few. A lucky week can make a weak strategy look great, and an "
                         "unlucky week can hide a good one.", show="10 trades is far too few"),
                dict(say="Many traders want at least fifty to one hundred trades, all taken with the same rules, "
                         "before they trust an expectancy number. More is better.",
                     show="Aim for 50-100+ trades, same rules"),
                dict(say="Second, include costs. Fees, spreads and slippage come out of every trade. A small positive "
                         "edge can turn negative once costs are added.", show="Include fees, spread and slippage"),
                dict(say="The easiest way is to record your real results after costs, then convert them into R. Then "
                         "the costs are already in the numbers.", show="Record real results after costs"),
                dict(say="And keep measuring. Markets change, and an edge that worked last year can fade.",
                     show="Keep measuring: edges can fade"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes with R and expectancy.", show=None),
                dict(say="One: judging a strategy by its win rate alone. As you saw, a high win rate can still lose "
                         "money.", show="1. Judging by win rate alone"),
                dict(say="Two: trading without a stop. No stop means no R, and no honest way to measure the trade.",
                     show="2. No stop = no R"),
                dict(say="Three: moving the stop after entry. Your losses grow past one R, and your expectancy drops.",
                     show="3. Moving stops: losses grow past −1R"),
                dict(say="Four: cutting winners early out of fear. Taking plus half an R instead of plus two R shrinks "
                         "the average win, and can push expectancy below zero.", show="4. Cutting winners short"),
                dict(say="Five: trusting a tiny sample, or a backtest that leaves out costs.",
                     show="5. Tiny samples and no costs"),
                dict(say="And six: mixing different setups in one number. Measure each setup on its own, so you know "
                         "which ones actually work.", show="6. Mixing setups together"),
            ]),
            dict(id="routine", chapter="Your R routine", kind="flow", heading="Your R routine",
                 nodes=[("Plan", "Entry, stop, 1R"), ("Trade", "Follow the plan"), ("Record", "Result in R"),
                        ("Review", "Every 20 trades"), ("Decide", "Keep, fix or drop")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine. Before each trade, plan the entry and the stop, and "
                                      "write down your one R in dollars."),
                     dict(upto=1, say="Then take the trade and follow the plan, including the stop."),
                     dict(upto=2, say="After it closes, record the result in R: the dollar result divided by your "
                                      "planned risk."),
                     dict(upto=3, say="Every twenty trades or so, review. Work out your win rate, average win, average "
                                      "loss and expectancy."),
                     dict(upto=4, say="Once you have enough trades, decide. Keep a setup that shows a positive "
                                      "expectancy, fix one that's close, and drop one that keeps losing."),
                     dict(upto=4, note="Plan → trade → record in R → review → decide.",
                          say="It's simple bookkeeping, but it replaces guessing with evidence. That's what separates "
                              "a plan from a hope."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You risked $100 and made $300. What is the R multiple?",
                          options=["+1R", "+3R", "+30R"], answer=1, tag="IN R"),
                     dict(text="Win rate 50%, average win 1.5R, average loss 1R. What is the expectancy?",
                          options=["+0.25R", "+0.5R", "−0.25R"], answer=0, tag="EXPECTANCY"),
                     dict(text="A strategy wins 90% of trades. What do you know about its expectancy?",
                          options=["It must be positive", "It must be negative", "Nothing yet"], answer=2,
                          tag="WIN RATE TRAP"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You risked one hundred dollars, and made three hundred dollars. "
                             "What is the R multiple? A, plus one R. B, plus three R. Or C, plus thirty R.",
                          "The answer is B, plus three R.",
                          "Three hundred dollars divided by your planned risk of one hundred dollars is three. So the "
                          "trade made three times what you risked.") +
                       _q(1, "Question two. The win rate is fifty percent, the average win is one and a half R, and the "
                             "average loss is one R. What is the expectancy? A, plus zero point two five R. B, plus "
                             "zero point five R. Or C, minus zero point two five R.",
                          "The answer is A, plus zero point two five R.",
                          "Zero point five times one point five is zero point seven five. Zero point five times one is "
                          "zero point five. Zero point seven five minus zero point five is plus zero point two five R.") +
                       _q(2, "Question three. A strategy wins ninety percent of its trades. What do you know about its "
                             "expectancy? A, it must be positive. B, it must be negative. Or C, nothing yet.",
                          "The answer is C, nothing yet.",
                          "Without the average win and the average loss, a win rate tells you nothing. Ninety percent "
                          "small wins can still lose money if the losses are big.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="One R is the amount you planned to risk. Any result divided by one R gives its R multiple.",
                     show="R multiple = result ÷ planned risk"),
                dict(say="Measuring in R lets you compare trades, markets and strategies on one scale.",
                     show="R puts every trade on one scale"),
                dict(say="Expectancy is the average result per trade: win rate times average win, minus loss rate "
                         "times average loss.", show="E = win% × avg win − loss% × avg loss"),
                dict(say="A high win rate alone means nothing. The size of the wins and losses matters just as much.",
                     show="Win rate alone means nothing"),
                dict(say="Measure your own expectancy from real results after costs, over many trades, and keep "
                         "checking it.", show="Real results, after costs, many trades"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll learn the break-even win rate, and how to size positions "
                         "when slippage and fees are part of the picture.",
                     show="Next: Break-Even Win Rate and Sizing with Slippage"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-03
    "c03_breakeven_winrate_slippage": dict(
        code="C-03", track="C", topics=[390, 391], playlist=RISK,
        title="Break-Even Win Rate and Sizing with Slippage",
        titles=["Break-Even Win Rate Explained: How Often Do You Need to Win?",
                "Break-Even Win Rate and Position Sizing with Slippage and Fees (Beginner Lesson)",
                "How Often Must You Win at 1:2 Reward to Risk? Break-Even Math and Slippage"],
        thumb=("BREAK-EVEN", "WIN RATE", "+ SLIPPAGE"), thumb_tag="RISK LESSON 3",
        thumb_setup="fakeout", panel_tag="RISK\nlesson 3",
        level="Risk & Trading Psychology - lesson 3", seo_setup=None,
        extra_tags=["break even win rate", "break even win rate formula", "risk reward and win rate",
                    "position sizing with slippage", "slippage in trading", "trading fees and slippage",
                    "how often do you need to win trading", "position size calculator explained"],
        hashtags=["#riskmanagement", "#positionsizing", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 3 of Risk & Trading Psychology. Learn the break-even win rate, the win rate you need just "
                 "to avoid losing money at a given reward to risk, with a simple formula and a table for 1:1, 1:2 and "
                 "1:3. Then see how fees and slippage move that line, and how to size a position from your risk "
                 "divided by the stop distance plus expected slippage. Example numbers only, plus a practice quiz."),
        objectives=["What the break-even win rate is",
                    "The formula: 1 ÷ (1 + reward to risk)",
                    "A break-even table for 1:1, 1:2 and 1:3",
                    "How fees and slippage move the break-even line",
                    "Position sizing with slippage, with example numbers",
                    "When slippage gets bigger, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull", fail=True,
                 panel_mode="title", segs=[
                     dict(phase=1, say="Imagine your strategy wins forty percent of the time. Is that good, or is it "
                                       "slowly losing you money?"),
                     dict(phase=5, say="This chart is an illustrative example. The plan is clear: entry, stop, and a "
                                       "target at two times the risk."),
                     dict(phase=6, say="This time price turned and hit the stop. And in a fast market, the real exit "
                                       "can be a little worse than the stop price. That's called slippage."),
                     dict(phase=6, say="In this lesson you'll learn how often you need to win just to break even, how "
                                       "costs move that line, and how to size your position so slippage doesn't "
                                       "quietly make every loss bigger than planned."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what the break-even win rate is, and the simple formula behind it.",
                     show="The break-even win rate and its formula"),
                dict(say="Then a table for the most common reward to risk ratios: one to one, one to two, and one to "
                         "three.", show="A table for 1:1, 1:2 and 1:3"),
                dict(say="Next, how fees and slippage push the break-even line higher.",
                     show="How costs move the line"),
                dict(say="Then position sizing with slippage, step by step, with example numbers.",
                     show="Sizing with slippage, step by step"),
                dict(say="And finally, when slippage gets bigger, the common mistakes, and a quiz.",
                     show="When slippage grows, mistakes, and a quiz"),
            ]),
            dict(id="recap_r", chapter="A quick recap", kind="cards", heading="A quick recap", segs=[
                dict(say="First, a quick recap of the last two lessons.", show=None),
                dict(say="Your risk rule, like one percent of the account, tells you how many dollars you can lose "
                         "on a trade.", show="Risk rule → dollars you can lose"),
                dict(say="That amount is one R. A win of twice your risk is plus two R. A planned loss is minus one R.",
                     show="1R = planned risk.  +2R = twice your risk"),
                dict(say="Expectancy is the average result per trade. It depends on two things together: how often "
                         "you win, and how big the wins are compared to the losses.",
                     show="Expectancy = how often × how big"),
                dict(say="Today we ask a related question. For a given win size, what's the lowest win rate that "
                         "doesn't lose money?", show="Today: the lowest win rate that doesn't lose"),
            ]),
            dict(id="breakeven", chapter="The break-even win rate", kind="cards", fixed=True,
                 heading="The break-even win rate", segs=[
                     dict(say="That lowest win rate has a name: the break-even win rate.", show=None),
                     dict(say="At the break-even win rate, your wins and your losses cancel out over time. You don't "
                              "make money, and you don't lose any, before costs.",
                          show="Break-even: wins and losses cancel out"),
                     dict(say="Reward to risk compares your average win to your average loss. If you risk one R to "
                              "make two R, that's one to two.", show="Reward to risk: risk 1R to make 2R = 1:2"),
                     dict(say="Here's the formula. Break-even win rate equals one, divided by one plus the reward.",
                          show="Break-even = 1 ÷ (1 + reward)"),
                     dict(say="For one to two, the reward is two. One divided by three is about thirty three percent. "
                              "You need to win about one trade in three just to break even.",
                          show="1:2 → 1 ÷ 3 ≈ 33%"),
                     dict(say="Below that line you lose money over time. Above it, you have a positive edge, as long "
                              "as costs don't eat it.", show="Above the line = edge. Below = losing."),
                 ]),
            dict(id="table", chapter="The break-even table", kind="compare", fixed=True,
                 heading="Break-even win rate (before costs)",
                 cols=["Reward : risk", "Formula", "Break-even win rate"],
                 rows=[["1 : 0.5", "1 ÷ 1.5", "About 67%"], ["1 : 1", "1 ÷ 2", "50%"],
                       ["1 : 2", "1 ÷ 3", "About 33%"], ["1 : 3", "1 ÷ 4", "25%"]],
                 segs=[
                     dict(rows=0, say="Here's the break-even table, before any costs."),
                     dict(rows=1, say="If your average win is only half your risk, one to zero point five, you need to "
                                      "win about sixty seven percent of the time, two trades out of three."),
                     dict(rows=2, say="At one to one, wins and losses are the same size, so you need to win half the "
                                      "time. Fifty percent."),
                     dict(rows=3, say="At one to two, you need about thirty three percent."),
                     dict(rows=4, say="And at one to three, one divided by four is twenty five percent. One win in four "
                                      "trades breaks even."),
                     dict(rows=4, say="The bigger your average win compared to your loss, the less often you need to be "
                                      "right. But as we'll see, bigger targets are also hit less often."),
                 ]),
            dict(id="proof", chapter="Checking it with 100 trades", kind="compare", fixed=True,
                 heading="100 example trades at 1:2", cols=["Trades", "Wins (+2R)", "Losses (−1R)", "Total"],
                 rows=[["33 wins, 67 losses", "+66R", "−67R", "−1R"], ["34 wins, 66 losses", "+68R", "−66R", "+2R"],
                       ["40 wins, 60 losses", "+80R", "−60R", "+20R"]],
                 segs=[
                     dict(rows=0, say="Let's check the one to two line with one hundred example trades. Every win is "
                                      "plus two R, and every loss is minus one R."),
                     dict(rows=1, say="Thirty three wins make plus sixty six R. Sixty seven losses make minus sixty "
                                      "seven R. In total, minus one R. Just below break-even."),
                     dict(rows=2, say="Thirty four wins make plus sixty eight R, against sixty six losses. In total, "
                                      "plus two R. Just above."),
                     dict(rows=3, say="And forty wins make plus eighty R, against sixty losses. In total, plus twenty "
                                      "R. A real cushion above the line."),
                     dict(rows=3, say="So the break-even line sits right around thirty three percent, exactly where "
                                      "the formula put it."),
                 ]),
            dict(id="tradeoff", chapter="The trade-off", kind="cards", heading="The trade-off", segs=[
                dict(say="Now an important trade-off, so the table doesn't fool you.", show=None),
                dict(say="A target three R away needs a smaller win rate. But price has to travel further, so it "
                         "usually reaches that target less often.", show="Bigger targets are hit less often"),
                dict(say="A target one R away is reached more often, but every win is smaller, so you need a higher "
                         "win rate.", show="Smaller targets need a higher win rate"),
                dict(say="There's no magic ratio. What matters is your real win rate compared to the break-even rate "
                         "for your real average win.", show="Compare YOUR win rate to YOUR break-even"),
                dict(say="And being just above break-even isn't enough. You want a clear cushion, because your "
                         "results will vary and costs are still to come.", show="Aim for a clear cushion above it"),
            ]),
            dict(id="costs", chapter="Costs move the line", kind="compare", fixed=True,
                 heading="Costs move the line (1:2 example)",
                 cols=["Costs", "Real win / real loss", "Break-even win rate"],
                 rows=[["None", "2R / 1R", "About 33%"], ["0.1R", "1.9R / 1.1R", "About 37%"],
                       ["0.2R", "1.8R / 1.2R", "40%"]],
                 segs=[
                     dict(rows=0, say="Now let's add costs. Fees, the spread and slippage come out of every trade, win "
                                      "or lose. Example numbers only."),
                     dict(rows=1, say="With no costs, a one to two trade breaks even at about thirty three percent, as "
                                      "we saw."),
                     dict(rows=2, say="If costs take zero point one R from every trade, a win becomes one point nine R, "
                                      "and a loss becomes one point one R. Break-even rises to about thirty seven "
                                      "percent."),
                     dict(rows=3, say="If costs take zero point two R, a win is one point eight R and a loss is one "
                                      "point two R. Now you need forty percent just to break even."),
                     dict(rows=3, say="Remember the forty percent strategy from the last lesson, with plus zero point "
                                      "two R expectancy? With these costs, its edge is gone. Costs matter, especially "
                                      "for small targets and frequent trading."),
                 ]),
            dict(id="slippage", chapter="What is slippage?", kind="cards", heading="What is slippage?", segs=[
                dict(say="Let's look more closely at one of those costs: slippage.", show=None),
                dict(say="Slippage is the difference between the price you expected and the price you actually got.",
                     show="Slippage = expected price vs actual fill"),
                dict(say="Most stop losses become market orders when they're triggered. A market order fills at the "
                         "next available price, which can be worse than your stop, especially in a fast move.",
                     show="A triggered stop fills at the next price"),
                dict(say="So if your stop is at ninety nine dollars, you might actually exit at ninety eight dollars "
                         "and ninety cents. That extra ten cents per share is slippage.",
                     show="Stop $99.00 → filled $98.90 = $0.10 slippage"),
                dict(say="Add fees and commissions on top, and a planned minus one R loss can become minus one point "
                         "one R, or worse.", show="Planned −1R can become −1.1R or worse"),
                dict(say="Fees and order behaviour differ between brokers and markets, so check your broker for "
                         "current details.", show="Check your broker for current details"),
            ]),
            dict(id="size", chapter="Sizing with slippage", kind="risk", fixed=True,
                 rows=["Example account: $10,000", "Risk 1% = $100", "Entry $100.00, stop $99.00",
                       "Stop distance: $1.00", "Slippage + fees: about $0.10", "Risk per share: $1.10",
                       "$100 ÷ $1.10 = 90.9", "Round DOWN → 90 shares"],
                 segs=[
                     dict(stage=0, rows=2, say="Here's how to size a position with slippage in mind. Example account: "
                                               "ten thousand dollars, risking one percent, which is one hundred "
                                               "dollars."),
                     dict(stage=1, rows=3, say="You plan to buy at one hundred dollars."),
                     dict(stage=2, rows=4, say="The chart puts your stop at ninety nine dollars, so the stop distance "
                                               "is one dollar per share."),
                     dict(stage=2, rows=5, say="Now add a buffer. From your own records, you expect about ten cents per "
                                               "share of slippage and fees when a stop is hit."),
                     dict(stage=2, rows=6, say="So your real risk per share is one dollar and ten cents."),
                     dict(stage=2, rows=7, say="Divide your risk by that number. One hundred dollars divided by one "
                                               "dollar ten is about ninety point nine."),
                     dict(stage=2, rows=8, say="Always round down, never up. That gives ninety shares. If the stop is "
                                               "hit with that slippage, you lose about ninety nine dollars, still "
                                               "inside your one hundred dollar plan."),
                     dict(stage=4, rows=8, say="The target doesn't change. The chart decides the stop and the target. "
                                               "Slippage only changes the size."),
                 ]),
            dict(id="compare", chapter="With and without the buffer", kind="compare", fixed=True,
                 heading="Ignore slippage vs include it", cols=["", "Ignore slippage", "Include slippage"],
                 rows=[["Shares", "100", "90"], ["Loss if stopped (with slippage)", "$110", "About $99"],
                       ["Loss in R", "−1.1R", "About −1R"], ["10 losses in a row", "−$1,100", "About −$990"]],
                 segs=[
                     dict(rows=0, say="Let's compare both ways, using the same example trade."),
                     dict(rows=1, say="If you ignore slippage, you buy one hundred shares. If you include it, you buy "
                                      "ninety."),
                     dict(rows=2, say="When the stop is hit with ten cents of slippage, the first trader loses one "
                                      "hundred and ten dollars. The second loses about ninety nine."),
                     dict(rows=3, say="In R, the first trader's loss is minus one point one R. The second stays at "
                                      "about minus one R, as planned."),
                     dict(rows=4, say="Over a streak of ten losses, that's minus one thousand one hundred dollars "
                                      "versus about minus nine hundred and ninety. A small buffer keeps your plan "
                                      "honest."),
                 ]),
            dict(id="bigger", chapter="When slippage gets bigger", kind="cards", heading="When slippage gets bigger",
                 segs=[
                     dict(say="Slippage isn't the same every day. It usually gets bigger in a few situations.",
                          show=None),
                     dict(say="Around big news, like an interest rate decision or a jobs report, prices can jump in "
                              "seconds.", show="✗  Around big news releases"),
                     dict(say="At the market open, and in quiet hours when few people are trading, the spread can be "
                              "wider and fills can be worse.", show="✗  At the open and in thin hours"),
                     dict(say="In thinly traded markets, and when your order is large compared to what's available, "
                              "you may push the price against yourself.", show="✗  Thin markets and large orders"),
                     dict(say="And gaps. If price opens far beyond your stop, the stop fills at the first available "
                              "price, which can be much worse than planned. A buffer can't fully protect you from "
                              "that.", show="✗  Gaps can jump far past your stop"),
                     dict(say="That's why many traders size down, or stay out, around news and before weekends or "
                              "holidays.", show="Size down or stay out when risk is high"),
                 ]),
            dict(id="estimate", chapter="Estimating your slippage", kind="cards", heading="Estimating your slippage",
                 segs=[
                     dict(say="So how do you know what buffer to use? You measure it.", show=None),
                     dict(say="For every trade, write down the price you planned and the price you actually got, for "
                              "both the entry and the exit.", show="Record planned price vs actual fill"),
                     dict(say="Add your fees and commissions per share or per contract, from your broker's statement.",
                          show="Add fees from your statements"),
                     dict(say="After twenty or thirty trades, take the average. That's a reasonable starting buffer.",
                          show="Average it over 20-30 trades"),
                     dict(say="If you're still on a demo account, be careful. Demo fills are often better than real "
                              "fills, so use a bigger buffer when you go live.", show="Demo fills can look too good"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes to avoid.", show=None),
                dict(say="One: thinking a high reward to risk ratio is enough. If the target is rarely reached, the "
                         "ratio doesn't help.", show="1. A big ratio with a target rarely hit"),
                dict(say="Two: forgetting costs when you work out your break-even win rate.",
                     show="2. Break-even math without costs"),
                dict(say="Three: sizing from the stop distance only, so every real loss is a little bigger than one R.",
                     show="3. No slippage buffer in your size"),
                dict(say="Four: rounding the position size up. Always round down.", show="4. Rounding the size UP"),
                dict(say="Five: moving the stop closer just to buy more shares. The chart decides the stop, not the "
                         "size you want.", show="5. Tight stops just to size bigger"),
                dict(say="And six: trading big through news or gaps as if the stop were a hard wall. It isn't.",
                     show="6. Treating a stop like a hard wall"),
            ]),
            dict(id="routine", chapter="Your sizing routine", kind="flow", heading="Your sizing routine",
                 nodes=[("Stop", "From the chart"), ("Buffer", "Add slippage + fees"),
                        ("Size", "Risk ÷ (stop + buffer)"), ("Round", "Always down"),
                        ("Check", "Above break-even?")],
                 segs=[
                     dict(upto=0, say="Here's the routine. First, find the stop on the chart, and measure the distance "
                                      "from your entry."),
                     dict(upto=1, say="Second, add your slippage and fee buffer to that distance."),
                     dict(upto=2, say="Third, divide your dollar risk by the stop distance plus the buffer."),
                     dict(upto=3, say="Fourth, round the result down to a whole number of shares or contracts."),
                     dict(upto=4, say="And fifth, check the bigger picture. Over your recent trades, is your real win "
                                      "rate clearly above the break-even rate, after costs?"),
                     dict(upto=4, note="Stop → buffer → size → round down → check.",
                          say="A minute of math before each trade keeps your losses close to plan, and tells you "
                              "whether the strategy is really worth trading."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Reward to risk is 1:3. What is the break-even win rate before costs?",
                          options=["25%", "33%", "75%"], answer=0, tag="BREAK-EVEN"),
                     dict(text="Your risk is $100. Stop distance $1.90 plus $0.10 slippage. How many shares?",
                          options=["50 shares", "52 shares", "100 shares"], answer=0, tag="POSITION SIZE"),
                     dict(text="What do fees and slippage do to your break-even win rate?",
                          options=["Lower it", "Raise it", "Nothing"], answer=1, tag="COSTS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Your reward to risk is one to three. What is the break-even win "
                             "rate, before costs? A, twenty five percent. B, thirty three percent. Or C, seventy five "
                             "percent.",
                          "The answer is A, twenty five percent.",
                          "One divided by one plus three is one quarter, which is twenty five percent. One win in four "
                          "trades breaks even, before costs.") +
                       _q(1, "Question two. Your risk is one hundred dollars. Your stop is one dollar ninety away, and "
                             "you expect ten cents of slippage. How many shares? A, fifty. B, fifty two. Or C, one "
                             "hundred.",
                          "The answer is A, fifty shares.",
                          "One dollar ninety plus ten cents is two dollars per share. One hundred dollars divided by "
                          "two dollars is fifty shares.") +
                       _q(2, "Question three. What do fees and slippage do to your break-even win rate? A, lower it. B, "
                             "raise it. Or C, nothing.",
                          "The answer is B, they raise it.",
                          "Costs make every win a little smaller and every loss a little bigger, so you need to win "
                          "more often just to break even.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The break-even win rate is the lowest win rate that doesn't lose money over time.",
                     show="Break-even = the win rate that doesn't lose"),
                dict(say="The formula is one divided by one plus the reward. One to one needs fifty percent, one to "
                         "two about thirty three, and one to three twenty five.", show="1:1 = 50%, 1:2 ≈ 33%, 1:3 = 25%"),
                dict(say="Costs raise the line, so always include fees and slippage.",
                     show="Fees and slippage raise the line"),
                dict(say="Size your position from your risk, divided by the stop distance plus expected slippage, "
                         "and round down.", show="Size = risk ÷ (stop distance + slippage)"),
                dict(say="And remember that gaps and news can jump past any stop, so size down when risk is high.",
                     show="Gaps and news can jump past stops"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll set daily and weekly loss limits: personal rules that stop a "
                         "bad day from turning into a disaster.", show="Next: Daily and Weekly Loss Limits"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-04
    "c04_daily_weekly_loss_limits": dict(
        code="C-04", track="C", topics=[392, 393], playlist=RISK,
        title="Daily and Weekly Loss Limits",
        titles=["Daily and Weekly Loss Limits: The Trading Rule That Stops Tilt",
                "Max Daily Loss Explained: How to Set Daily and Weekly Loss Limits (Beginner Lesson)",
                "How to Stop Revenge Trading: Daily Loss Limits and Weekly Loss Limits"],
        thumb=("DAILY &", "WEEKLY", "LOSS LIMITS"), thumb_tag="RISK LESSON 4",
        thumb_setup="sweep", panel_tag="RISK\nlesson 4",
        level="Risk & Trading Psychology - lesson 4", seo_setup=None,
        extra_tags=["daily loss limit", "max daily loss trading", "weekly loss limit", "how to stop revenge trading",
                    "trading tilt", "prop firm daily loss limit", "trading rules for beginners",
                    "trading psychology for beginners"],
        hashtags=["#riskmanagement", "#tradingpsychology", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 4 of Risk & Trading Psychology. Learn how a daily loss limit and a weekly loss limit work, "
                 "how to set them from your risk per trade, and why a hard stop for the day is one of the best "
                 "protections against tilt and revenge trading. Example numbers show a bad day with and without a "
                 "limit, plus a general look at prop-firm style limits and a practice quiz."),
        objectives=["What tilt is, and why it's so expensive",
                    "What a daily loss limit and a weekly loss limit are",
                    "How to set your limits from your risk per trade",
                    "A bad day and a bad week, with and without limits",
                    "What to do the moment you hit a limit",
                    "Prop-firm style limits in general, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull", fail=True,
                 panel_mode="title", segs=[
                     dict(phase=1, say="It's your third trade of the day. The first two were losses, and you really "
                                       "need this one to work."),
                     dict(phase=5, say="This chart is an illustrative example. The setup looks fine, so you take it, "
                                       "maybe a little bigger than usual."),
                     dict(phase=6, say="And it hits the stop. Three losses. Now the dangerous moment arrives: the urge "
                                       "to win it all back, right now."),
                     dict(phase=6, say="In this lesson you'll learn about daily and weekly loss limits: simple personal "
                                       "rules that end the day or the week before a normal losing streak turns into a "
                                       "disaster."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what tilt is, and why it's so expensive.", show="What tilt is, and why it costs so much"),
                dict(say="Then what daily and weekly loss limits are, and how to set your own numbers.",
                     show="Daily and weekly limits, and your numbers"),
                dict(say="We'll walk through a bad day and a bad week, with and without limits, using example "
                         "numbers.", show="A bad day and a bad week, with numbers"),
                dict(say="Then what to do the moment you hit a limit, and a few other safety rules.",
                     show="What to do when you hit a limit"),
                dict(say="Finally, how prop-firm style limits work in general, the common mistakes, and a quiz.",
                     show="Prop-firm style limits, mistakes, and a quiz"),
            ]),
            dict(id="tilt", chapter="What is tilt?", kind="cards", heading="What is tilt?", segs=[
                dict(say="Let's start with the problem these limits solve.", show=None),
                dict(say="Tilt is a word from poker. It means making emotional decisions after losses: angry, "
                         "frustrated, or desperate to get even.", show="TILT: emotional decisions after losses"),
                dict(say="On tilt, traders do things they'd never plan. They take trades that don't fit their rules, "
                         "skip their stops, and raise their size.", show="Bad trades, skipped stops, bigger size"),
                dict(say="This is often called revenge trading: trying to win back a loss quickly, as if the market "
                         "owed you something.", show="REVENGE TRADING: forcing it back"),
                dict(say="Tilt happens to almost everyone, including experienced traders. The goal isn't to never "
                         "feel it. The goal is a rule that stops you before it gets expensive.",
                     show="Everyone feels it. A rule stops it."),
                dict(say="And the best time to make that rule is now, while you're calm, not in the middle of a bad "
                         "day.", show="Make the rule while you're calm"),
            ]),
            dict(id="daily", chapter="The daily loss limit", kind="cards", fixed=True, heading="The daily loss limit",
                 segs=[
                     dict(say="The first rule is a daily loss limit, sometimes called a max daily loss.", show=None),
                     dict(say="A daily loss limit is the most you allow yourself to lose in one day. When you reach it, "
                              "you stop trading until the next day. No exceptions.",
                          show="Lose this much today → stop until tomorrow"),
                     dict(say="Many traders set it as a multiple of their risk per trade. For example, three R: three "
                              "full losses in one day.", show="Example: 3R = three full losses"),
                     dict(say="With one percent risk per trade, a three R limit is about three percent of the account "
                              "per day. Example numbers, not advice.", show="1% per trade × 3 = about 3% per day"),
                     dict(say="Count realised losses, plus fees. If you also have open trades, decide in advance how "
                              "you'll count them, and many traders count them too.",
                          show="Count losses + fees (and open trades)"),
                 ]),
            dict(id="weekly", chapter="The weekly loss limit", kind="cards", fixed=True,
                 heading="The weekly loss limit", segs=[
                     dict(say="The second rule works the same way, over a whole week.", show=None),
                     dict(say="A weekly loss limit is the most you allow yourself to lose in one week. Reach it, and you "
                              "stop trading until next week.", show="Lose this much this week → stop until next week"),
                     dict(say="It protects you from a slower kind of damage: several bad days in a row, each one "
                              "inside the daily limit, adding up.", show="Catches several bad days in a row"),
                     dict(say="A common approach is about two daily limits. With a three R daily limit, that would be "
                              "about six R for the week. Again, example numbers only.",
                          show="Example: about 2 daily limits = 6R"),
                     dict(say="Some traders also use a monthly limit. Hitting it means stepping back, going to a demo "
                              "account, and reviewing everything before trading real money again.",
                          show="Optional: a monthly limit + full review"),
                 ]),
            dict(id="numbers", chapter="Setting your numbers", kind="compare", fixed=True,
                 heading="Example limits for a $10,000 account", cols=["", "In dollars", "In R"],
                 rows=[["Risk per trade (1%)", "$100", "1R"], ["Daily loss limit (3%)", "$300", "3R"],
                       ["Weekly loss limit (6%)", "$600", "6R"], ["Account after the weekly limit", "$9,400", "−6R"]],
                 segs=[
                     dict(rows=0, say="Let's put example numbers on a ten thousand dollar account. These are for "
                                      "teaching, not advice."),
                     dict(rows=1, say="Risk per trade is one percent, which is one hundred dollars, or one R."),
                     dict(rows=2, say="The daily loss limit is three percent: three hundred dollars, or three R."),
                     dict(rows=3, say="The weekly loss limit is six percent: six hundred dollars, or six R."),
                     dict(rows=4, say="So even in a terrible week, the account ends near nine thousand four hundred "
                                      "dollars. That's painful, but it's very recoverable, and you're still in the "
                                      "game."),
                     dict(rows=4, say="Pick numbers you could live with on your worst week. Then write them down, "
                                      "before your next trading day."),
                 ]),
            dict(id="tiltday", chapter="Anatomy of a tilt day", kind="pattern", style="line", noise=0.006,
                 heading="An example day: P&L without a limit",
                 path=[[0, 0.90], [3, 0.92], [4, 0.82], [7, 0.84], [8, 0.74], [11, 0.76], [12, 0.66], [15, 0.68],
                       [16, 0.50], [19, 0.52], [20, 0.18], [24, 0.20]],
                 marks=[dict(kind="hline", y=0.90, label="START OF DAY", color="muted", dashed=True, phase=1),
                        dict(kind="text", x=4, y=0.76, text="−$100", color="down", size=20, phase=1),
                        dict(kind="hline", y=0.66, label="DAILY LIMIT −$300", color="stop", dashed=True, phase=2),
                        dict(kind="text", x=8, y=0.60, text="3 normal losses", color="text", size=22, phase=2),
                        dict(kind="text", x=12.5, y=0.53, text="size doubled →", color="down", size=22, phase=3),
                        dict(kind="text", x=15, y=0.16, text="−$900 day", color="down", size=24, phase=4)],
                 segs=[
                     dict(upto=5, phase=1, say="Here's an example of a trading day, drawn as a line of profit and loss. "
                                               "It's illustrative, with example numbers. The first trade loses one "
                                               "hundred dollars."),
                     dict(upto=13, phase=2, say="Two more losses follow. That's minus three hundred dollars, three "
                                                "normal losses. With a three R limit, the day would end right here."),
                     dict(upto=18, phase=3, say="But there's no limit. Frustrated, the trader doubles the size to win "
                                                "it back faster, and loses two hundred dollars."),
                     dict(upto=25, phase=4, say="Then doubles again, and loses four hundred more. The day ends at minus "
                                                "nine hundred dollars, three times the planned limit."),
                     dict(upto=25, phase=4, say="Notice that the first three losses were normal. The damage came after, "
                                                "from emotion. That's exactly the part a daily limit removes."),
                 ]),
            dict(id="withwithout", chapter="With and without a limit", kind="compare", fixed=True,
                 heading="The same bad day", cols=["", "No limit", "3R daily limit"],
                 rows=[["Trades taken", "5, size doubled twice", "3, normal size"], ["Day's result", "−$900", "−$300"],
                       ["Account after", "$9,100", "$9,700"], ["Gain needed to recover", "About 9.9%", "About 3.1%"]],
                 segs=[
                     dict(rows=0, say="Here's the same day side by side, starting from ten thousand dollars. Example "
                                      "numbers only."),
                     dict(rows=1, say="Without a limit, five trades, with the size doubled twice. With the limit, "
                                      "three trades at normal size, then stop."),
                     dict(rows=2, say="The day's result: minus nine hundred dollars, versus minus three hundred."),
                     dict(rows=3, say="The account ends at nine thousand one hundred dollars, versus nine thousand "
                                      "seven hundred."),
                     dict(rows=4, say="To get back to ten thousand, the first account needs a gain of about nine point "
                                      "nine percent. The second needs only about three point one percent."),
                     dict(rows=4, say="Same market, same setups, same bad luck. The only difference is one rule, "
                                      "decided in advance."),
                 ]),
            dict(id="week", chapter="A bad week", kind="compare", fixed=True, heading="An example week",
                 cols=["Day", "Result", "Week so far", "Status"],
                 rows=[["Monday", "−$300", "−$300", "Daily limit hit, stop"], ["Tuesday", "+$150", "−$150", "OK"],
                       ["Wednesday", "−$300", "−$450", "Daily limit hit, stop"],
                       ["Thursday", "−$150", "−$600", "Weekly limit hit"], ["Friday", "No trading", "−$600",
                                                                           "Rest and review"]],
                 segs=[
                     dict(rows=0, say="Now a bad week, with a three hundred dollar daily limit and a six hundred "
                                      "dollar weekly limit. Example numbers only."),
                     dict(rows=1, say="Monday goes badly. Minus three hundred dollars. The daily limit is hit, so "
                                      "trading stops for the day."),
                     dict(rows=2, say="Tuesday is better: plus one hundred and fifty dollars. The week is now at minus "
                                      "one hundred and fifty."),
                     dict(rows=3, say="Wednesday hits the daily limit again. Minus three hundred, so the week is at "
                                      "minus four hundred and fifty."),
                     dict(rows=4, say="Thursday loses another one hundred and fifty dollars. The week reaches minus six "
                                      "hundred, the weekly limit. Trading stops until next week."),
                     dict(rows=5, say="Friday is for rest and review, not for trading. Each day stayed inside its "
                                      "limit, but the weekly limit caught the bigger pattern."),
                 ]),
            dict(id="why", chapter="Why limits work", kind="cards", heading="Why limits work", segs=[
                dict(say="Why do such simple rules work so well?", show=None),
                dict(say="They cap the damage. A bad day can only cost so much, so no single day can end your "
                         "trading.", show="They cap the damage of any one day"),
                dict(say="They take the decision away from you at the worst moment. You don't have to judge whether "
                         "you're on tilt. The rule already decided.", show="The rule decides, not your mood"),
                dict(say="They protect your thinking. After several losses, most people make worse decisions, even "
                         "when they feel fine.", show="They stop you trading while tired or upset"),
                dict(say="And they keep your statistics honest. Your expectancy from the last lessons only holds if "
                         "you trade your real plan, not revenge trades.", show="Your edge only exists in your plan"),
            ]),
            dict(id="hit", chapter="When you hit the limit", kind="flow", heading="When you hit the limit",
                 nodes=[("Limit hit", "Stop right away"), ("Close", "Platform off"), ("Write", "Journal the day"),
                        ("Step away", "Walk, rest"), ("Next day", "Fresh start")],
                 segs=[
                     dict(upto=0, say="So what do you do the moment you hit your limit? First, stop. No last trade, "
                                      "no just one more."),
                     dict(upto=1, say="Close the platform. Many brokers let you set a loss limit or lock yourself "
                                      "out for the day, so check what yours offers."),
                     dict(upto=2, say="Write down what happened in your journal: the trades, and how you felt. Were "
                                      "they normal losses, or did you break rules?"),
                     dict(upto=3, say="Then step away. Go for a walk, exercise, do something completely different."),
                     dict(upto=4, say="Tomorrow is a fresh start with normal size. Never raise your size the next day "
                                      "to make up for today."),
                     dict(upto=4, note="Stop → close → write → step away → fresh start.",
                          say="A limit only works if stopping is automatic. Practise the routine until it feels "
                              "boring."),
                 ]),
            dict(id="breakers", chapter="More safety rules", kind="cards", heading="More safety rules", segs=[
                dict(say="Loss limits are the main rule, but some traders add a few more safety switches.", show=None),
                dict(say="A maximum number of trades per day, so you can't overtrade when the market is slow.",
                     show="Max trades per day"),
                dict(say="Stop after two or three losses in a row, even if the money limit isn't reached yet.",
                     show="Stop after 2-3 losses in a row"),
                dict(say="Protect a good day. If you give back a big part of the day's profit, for example half, you "
                         "stop.", show="Stop if you give back half a good day"),
                dict(say="And a feelings check. If you notice anger, rushing, or that I need this feeling, take a "
                         "break before the next trade.", show="Angry or rushing? Take a break"),
            ]),
            dict(id="propfirm", chapter="Prop-firm style limits", kind="cards", heading="Prop-firm style limits",
                 segs=[
                     dict(say="You may also meet loss limits from someone else: a prop firm.", show=None),
                     dict(say="A prop firm, short for proprietary trading firm, may offer a funded account if you pass "
                              "an evaluation that has strict rules.", show="Prop firms: evaluations with strict rules"),
                     dict(say="Many of these evaluations include a daily loss limit and an overall maximum loss. "
                              "Breaking either one usually ends the evaluation or closes the account.",
                          show="Daily limit + overall limit. Break one = out."),
                     dict(say="How the daily loss is measured differs. Some firms measure from the balance at the start "
                              "of the day, and some include open trades.", show="How it's measured differs by firm"),
                     dict(say="Rules change often, so read your firm's current rules carefully, and keep your personal "
                              "limit inside theirs, with room to spare.", show="Read current rules. Stay well inside them."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes with loss limits.", show=None),
                dict(say="One: having a limit in your head but not on paper. Write it down.",
                     show="1. A limit that isn't written down"),
                dict(say="Two: moving the limit on a bad day. Just this once is how the biggest losses happen.",
                     show="2. Moving it 'just this once'"),
                dict(say="Three: a limit that's too big to matter, like twenty percent a day.",
                     show="3. A limit too big to protect you"),
                dict(say="Four: one more trade to get back to zero, right after the limit is hit.",
                     show="4. 'One more trade' after the limit"),
                dict(say="Five: trading bigger the next day to make up for it.", show="5. Bigger size the next day"),
                dict(say="And six: ignoring the pattern. If you hit your daily limit often, the problem is the "
                         "strategy or the discipline, and it needs a review.", show="6. Hitting it often and not asking why"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You risk $50 per trade with a 3R daily limit. What is the daily limit in dollars?",
                          options=["$50", "$150", "$300"], answer=1, tag="DAILY LIMIT"),
                     dict(text="You just hit your daily loss limit. What should you do?",
                          options=["One more small trade", "Stop until tomorrow", "Double the next trade"], answer=1,
                          tag="LIMIT HIT"),
                     dict(text="Your week is at −$450 with a $600 weekly limit. You lose $150. Now what?",
                          options=["Keep trading", "Stop until next week", "Raise the limit"], answer=1,
                          tag="WEEKLY LIMIT"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You risk fifty dollars per trade, with a three R daily limit. "
                             "What is the daily limit in dollars? A, fifty dollars. B, one hundred and fifty dollars. "
                             "Or C, three hundred dollars.",
                          "The answer is B, one hundred and fifty dollars.",
                          "One R is fifty dollars, so three R is three times fifty, which is one hundred and fifty "
                          "dollars.") +
                       _q(1, "Question two. You just hit your daily loss limit. What should you do? A, one more small "
                             "trade. B, stop until tomorrow. Or C, double the next trade.",
                          "The answer is B, stop until tomorrow.",
                          "The limit only protects you if you respect it. Close the platform, write in your journal, "
                          "and start fresh tomorrow at normal size.") +
                       _q(2, "Question three. Your week is at minus four hundred and fifty dollars, and your weekly "
                             "limit is six hundred. You lose another one hundred and fifty. Now what? A, keep trading. "
                             "B, stop until next week. Or C, raise the limit.",
                          "The answer is B, stop until next week.",
                          "Minus four hundred and fifty, minus one hundred and fifty, is minus six hundred: the weekly "
                          "limit. Trading stops until next week, and you use the time to review.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Tilt means emotional decisions after losses. It turns normal losing days into big ones.",
                     show="Tilt turns normal losses into big ones"),
                dict(say="A daily loss limit ends your day at a set loss, for example three R. A weekly limit does the "
                         "same for the week.", show="Daily limit (e.g. 3R), weekly limit (e.g. 6R)"),
                dict(say="Set them while you're calm, write them down, and never move them on a bad day.",
                     show="Set them calm. Write them. Never move them."),
                dict(say="When you hit one: stop, close, write, step away, and start fresh at normal size.",
                     show="Stop → close → write → step away"),
                dict(say="If you trade with a prop firm, read their current rules, and keep your own limits well "
                         "inside them.", show="Prop firm? Stay well inside their rules"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll look at maximum drawdown and trailing drawdown: how far an "
                         "account falls from its peak, and why some evaluations measure it from the top.",
                     show="Next: Maximum and Trailing Drawdown"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-05
    "c05_max_trailing_drawdown": dict(
        code="C-05", track="C", topics=[394, 395], playlist=RISK,
        title="Maximum and Trailing Drawdown",
        titles=["Maximum Drawdown and Trailing Drawdown Explained (Beginner Risk Lesson)",
                "What Is Drawdown in Trading? Peak to Trough, Max Drawdown and Trailing Drawdown",
                "Trailing Drawdown Explained: Why You Can Fail While in Profit"],
        thumb=("MAX &", "TRAILING", "DRAWDOWN"), thumb_tag="RISK LESSON 5",
        thumb_setup="structure", panel_tag="RISK\nlesson 5",
        level="Risk & Trading Psychology - lesson 5", seo_setup=None,
        extra_tags=["maximum drawdown", "max drawdown trading", "trailing drawdown", "trailing drawdown explained",
                    "what is drawdown in trading", "peak to trough drawdown", "prop firm trailing drawdown",
                    "static vs trailing drawdown"],
        hashtags=["#riskmanagement", "#drawdown", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 5 of Risk & Trading Psychology. Learn what drawdown is, how to measure maximum drawdown "
                 "from peak to trough, and how long losing streaks turn into drawdowns at different risk levels. Then "
                 "see how a trailing drawdown works, a loss limit that follows your account's high, as used in some "
                 "prop-firm evaluations, explained in general terms with example numbers. Includes a practice quiz."),
        objectives=["What drawdown is: peak to trough",
                    "How to measure maximum drawdown, with example numbers",
                    "How losing streaks become drawdowns at 1% and 2% risk",
                    "What a trailing drawdown is, and how it moves",
                    "Static vs trailing limits, and why you can fail in profit",
                    "A drawdown plan, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.008,
                 heading="An example account balance",
                 path=[[0, 0.20], [6, 0.45], [8, 0.38], [13, 0.62], [19, 0.30], [26, 0.70], [28, 0.66], [32, 0.85]],
                 marks=[],
                 segs=[
                     dict(upto=13, say="Here's an example account balance over a few months. It's an illustrative line, "
                                       "not a real account. So far, so good."),
                     dict(upto=20, say="Then this happens. The balance falls, and keeps falling. Is the strategy "
                                       "broken, or is this normal?"),
                     dict(upto=33, say="Here, it recovered and made new highs. But that fall has a name: a drawdown. "
                                       "Every trader has them."),
                     dict(upto=33, say="In this lesson you'll learn how to measure drawdowns, how big they can get, and "
                                       "how a trailing drawdown works, the kind used in some prop-firm evaluations."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a drawdown is, and how to measure the maximum drawdown.",
                     show="Drawdown and maximum drawdown"),
                dict(say="Then how losing streaks turn into drawdowns, at different risk levels.",
                     show="How streaks become drawdowns"),
                dict(say="Next, trailing drawdown: a loss limit that follows your account's high.",
                     show="Trailing drawdown, step by step"),
                dict(say="We'll compare static and trailing limits, and see how you can fail while still in profit.",
                     show="Static vs trailing, and failing in profit"),
                dict(say="Finally, a simple drawdown plan, the common mistakes, and a quiz.",
                     show="A drawdown plan, mistakes, and a quiz"),
            ]),
            dict(id="what", chapter="What is drawdown?", kind="cards", heading="What is drawdown?", segs=[
                dict(say="Let's start with the definition.", show=None),
                dict(say="A drawdown is a drop in your account from a peak, its highest point so far, down to a later "
                         "low point, called the trough.", show="DRAWDOWN: a drop from a peak to a trough"),
                dict(say="It's usually measured as a percentage of the peak, so you can compare accounts of any size.",
                     show="Measured as a % of the peak"),
                dict(say="The drawdown lasts until the account gets back above the old peak. Until then, you're "
                         "sometimes called underwater.", show="Below the old peak = underwater"),
                dict(say="Maximum drawdown is the biggest peak-to-trough drop in the whole history of the account or "
                         "strategy.", show="MAX DRAWDOWN: the biggest drop of all"),
                dict(say="It answers an important question: how much pain did this strategy put you through, at its "
                         "worst?", show="It measures the worst pain so far"),
            ]),
            dict(id="peaktrough", chapter="Peak to trough", kind="pattern", style="line", noise=0.006,
                 heading="Example equity curve (example numbers)",
                 path=[[0, 0.30], [6, 0.50], [11, 0.17], [18, 0.70], [22, 0.46], [28, 0.82], [29, 0.80]],
                 marks=[dict(kind="hline", y=0.30, label="START $10,000", color="muted", dashed=True, phase=1),
                        dict(kind="text", x=6, y=0.56, text="PEAK $11,000", color="up", size=21, phase=1),
                        dict(kind="text", x=11, y=0.10, text="LOW $9,350", color="down", size=21, phase=2),
                        dict(kind="measure", x=13.5, y0=0.50, y1=0.17, label="−15%", color="stop", phase=3),
                        dict(kind="text", x=18, y=0.76, text="PEAK $12,000", color="up", size=21, phase=4),
                        dict(kind="text", x=22, y=0.39, text="LOW $10,800", color="down", size=21, phase=4),
                        dict(kind="measure", x=24.2, y0=0.70, y1=0.46, label="−10%", color="stop", phase=4)],
                 segs=[
                     dict(upto=7, phase=1, say="Let's measure it on an example equity curve, a line of the account "
                                               "balance. Example numbers only. The account starts at ten thousand "
                                               "dollars, and climbs to a peak of eleven thousand."),
                     dict(upto=12, phase=2, say="Then a losing stretch takes it down to nine thousand three hundred and "
                                                "fifty dollars. That's the trough."),
                     dict(upto=12, phase=3, say="The drop is one thousand six hundred and fifty dollars. Divided by the "
                                                "peak of eleven thousand, that's a fifteen percent drawdown."),
                     dict(upto=23, phase=4, say="Later the account reaches a new peak at twelve thousand, then drops to "
                                                "ten thousand eight hundred. That's twelve hundred dollars, a ten "
                                                "percent drawdown."),
                     dict(upto=30, phase=4, say="Two drawdowns. The biggest one, fifteen percent, is the maximum "
                                                "drawdown of this example account so far."),
                 ]),
            dict(id="maxdd", chapter="Measuring max drawdown", kind="compare", fixed=True,
                 heading="Measuring drawdowns (example)", cols=["", "Peak", "Trough", "Drawdown"],
                 rows=[["First drop", "$11,000", "$9,350", "−$1,650 = −15%"],
                       ["Second drop", "$12,000", "$10,800", "−$1,200 = −10%"],
                       ["Maximum drawdown", "", "", "15%"], ["To recover 15%", "", "", "About +17.6%"]],
                 segs=[
                     dict(rows=0, say="Here's the same example as a table."),
                     dict(rows=1, say="First drop: peak eleven thousand, trough nine thousand three hundred and fifty. "
                                      "Minus one thousand six hundred and fifty, or minus fifteen percent."),
                     dict(rows=2, say="Second drop: peak twelve thousand, trough ten thousand eight hundred. Minus "
                                      "twelve hundred, or minus ten percent."),
                     dict(rows=3, say="The maximum drawdown is the bigger of the two: fifteen percent."),
                     dict(rows=4, say="And to climb from nine thousand three hundred and fifty back to eleven thousand, "
                                      "the account needs a gain of about seventeen point six percent. As you saw in "
                                      "the first risk lesson, the climb out is always steeper than the fall."),
                     dict(rows=4, say="One tip: always measure from the peak, not from your starting balance. A drop "
                                      "from a new high still counts as a drawdown."),
                 ]),
            dict(id="streaks", chapter="Streaks become drawdowns", kind="compare", fixed=True,
                 heading="Losing streaks → drawdowns", cols=["In a row", "Risk 1% each", "Risk 2% each"],
                 rows=[["5", "About −4.9%", "About −9.6%"], ["10", "About −9.6%", "About −18.3%"],
                       ["15", "About −14.0%", "About −26.1%"]],
                 segs=[
                     dict(rows=0, say="Where do drawdowns come from? Mostly from losing streaks. Here's what streaks "
                                      "do at two risk levels, with percentage risk, example numbers only."),
                     dict(rows=1, say="Five losses in a row: about minus five percent at one percent risk, and about "
                                      "minus nine point six percent at two percent risk."),
                     dict(rows=2, say="Ten losses in a row: about minus nine point six percent at one percent, and "
                                      "about minus eighteen point three percent at two percent."),
                     dict(rows=3, say="Fifteen losses in a row: about minus fourteen percent, versus about minus "
                                      "twenty six percent."),
                     dict(rows=3, say="Doubling your risk roughly doubles your drawdowns. And with a strategy that "
                                      "wins only a third of the time, a streak of ten losses over many trades is not "
                                      "rare at all. Plan for it."),
                 ]),
            dict(id="bigger", chapter="Expect a bigger one", kind="cards", heading="Expect a bigger one", segs=[
                dict(say="Here's an uncomfortable truth about maximum drawdown.", show=None),
                dict(say="Your maximum drawdown so far is only the worst that has happened yet. The future can, and "
                         "often does, bring a bigger one.", show="Max drawdown so far ≠ the worst ever"),
                dict(say="Backtests often look better than live trading, because real fills, costs and your own "
                         "emotions aren't fully in the test.", show="Backtests usually look too smooth"),
                dict(say="That's why many traders plan for a future drawdown bigger than their history shows, for "
                         "example, up to double it.", show="Plan for bigger, e.g. up to 2× your history"),
                dict(say="Ask yourself honestly: could I keep following my rules through that drop? If the answer is "
                         "no, your risk per trade is too big.", show="Can't stomach it? Your risk is too big."),
                dict(say="Also watch the length of a drawdown, not just the depth. Months underwater are hard on "
                         "anyone's discipline.", show="Watch the length, not just the depth"),
            ]),
            dict(id="compare2", chapter="Return vs drawdown", kind="compare", fixed=True,
                 heading="Two example strategies", cols=["", "Yearly gain", "Max drawdown", "Gain ÷ drawdown"],
                 rows=[["Strategy X", "+30%", "40%", "0.75"], ["Strategy Y", "+15%", "8%", "About 1.9"]],
                 segs=[
                     dict(rows=0, say="Drawdown also helps you compare strategies. Here are two made-up strategies, "
                                      "example numbers only."),
                     dict(rows=1, say="Strategy X made thirty percent in a year, but on the way it fell forty percent "
                                      "from a peak."),
                     dict(rows=2, say="Strategy Y made only fifteen percent, but its worst drop was eight percent."),
                     dict(rows=2, say="Divide the gain by the maximum drawdown. X earns about zero point seven five for "
                                      "every unit of pain. Y earns about one point nine."),
                     dict(rows=2, say="Most people can't sit through a forty percent drop, so they quit at the bottom. "
                                      "The smoother strategy is often the one you can actually stick with."),
                 ]),
            dict(id="trailing", chapter="What is a trailing drawdown?", kind="cards",
                 heading="What is a trailing drawdown?", segs=[
                     dict(say="Now the second topic: trailing drawdown. You'll meet it mainly in prop-firm "
                              "evaluations, where you trade under the firm's rules to try to earn a funded account.",
                          show="Common in prop-firm evaluations"),
                     dict(say="A trailing drawdown is a loss limit, a floor under your account, that follows your "
                              "account's highest point upward.", show="A loss floor that follows your high upward"),
                     dict(say="When your account makes a new high, the floor moves up by the same amount. The gap "
                              "between your high and the floor stays the same.", show="New high → the floor moves up"),
                     dict(say="But when your account falls, the floor does not move back down. It only ever moves "
                              "up.", show="The floor never moves back down"),
                     dict(say="If your account touches the floor, the evaluation usually fails, or the account is "
                              "closed. Exact rules differ a lot from firm to firm.", show="Touch the floor = usually fail"),
                 ]),
            dict(id="trailpic", chapter="How the floor moves", kind="pattern", style="line", noise=0.004,
                 heading="Example: $2,000 trailing drawdown",
                 path=[[0, 0.42], [4, 0.58], [6, 0.50], [10, 0.74], [12, 0.66], [16, 0.90], [18, 0.82], [22, 0.58],
                       [24, 0.57]],
                 marks=[dict(kind="hline", y=0.42, label="START $50,000", color="muted", dashed=True, phase=1),
                        dict(kind="seg", x0=0, y0=0.10, x1=4, y1=0.26, color="stop", phase=1),
                        dict(kind="text", x=2.5, y=0.05, text="FLOOR $48,000", color="stop", size=20, phase=1, until=2),
                        dict(kind="seg", x0=4, y0=0.26, x1=7.3, y1=0.26, color="stop", phase=2),
                        dict(kind="seg", x0=7.3, y0=0.26, x1=10, y1=0.42, color="stop", phase=2),
                        dict(kind="seg", x0=10, y0=0.42, x1=13.3, y1=0.42, color="stop", phase=3),
                        dict(kind="seg", x0=13.3, y0=0.42, x1=16, y1=0.58, color="stop", phase=3),
                        dict(kind="seg", x0=16, y0=0.58, x1=26, y1=0.58, color="stop", phase=4),
                        dict(kind="text", x=16, y=0.97, text="HIGH $53,000", color="up", size=21, phase=4),
                        dict(kind="text", x=19.5, y=0.53, text="FLOOR $51,000", color="stop", size=21, phase=4),
                        dict(kind="measure", x=23.5, y0=0.42, y1=0.58, label="+$1,000", color="up", phase=5)],
                 segs=[
                     dict(upto=5, phase=1, say="Here's an example with made-up numbers, not any real firm's rules. The "
                                               "account starts at fifty thousand dollars, with a two thousand dollar "
                                               "trailing drawdown. So the floor starts at forty eight thousand."),
                     dict(upto=11, phase=2, say="The account rises to fifty one thousand, so the floor rises to forty "
                                                "nine thousand. After a small dip, the account climbs to fifty two "
                                                "thousand, and the floor follows to fifty thousand."),
                     dict(upto=17, phase=3, say="It keeps going, up to fifty three thousand. The floor is now at fifty "
                                                "one thousand, always two thousand below the high."),
                     dict(upto=23, phase=4, say="Then a losing stretch. The account falls from fifty three thousand, "
                                                "and the floor stays where it is. It never moves back down."),
                     dict(upto=25, phase=5, say="The account touches fifty one thousand and the evaluation fails, even "
                                                "though the account is still one thousand dollars above where it "
                                                "started. That surprises a lot of traders."),
                 ]),
            dict(id="static", chapter="Static vs trailing", kind="compare", fixed=True,
                 heading="Static vs trailing limit (example)", cols=["", "Static limit", "Trailing limit"],
                 rows=[["Floor at the start", "$48,000", "$48,000"], ["After a high of $53,000", "Still $48,000",
                                                                       "$51,000"],
                       ["Room to lose from the high", "$5,000", "$2,000"],
                       ["Profits protect you?", "Yes, they add room", "No, the room stays the same"]],
                 segs=[
                     dict(rows=0, say="Let's compare a static limit with a trailing one, using the same example "
                                      "numbers."),
                     dict(rows=1, say="Both start with the floor at forty eight thousand dollars."),
                     dict(rows=2, say="After the account reaches a high of fifty three thousand, the static floor is "
                                      "still at forty eight thousand. The trailing floor has moved up to fifty one "
                                      "thousand."),
                     dict(rows=3, say="So from the high, the static account has five thousand dollars of room. The "
                                      "trailing account still has only two thousand."),
                     dict(rows=4, say="That's the key difference. With a static limit, profits give you more room. "
                                      "With a trailing limit, the room stays the same size as you grow."),
                 ]),
            dict(id="variations", chapter="Rules that vary", kind="cards", heading="Rules that vary", segs=[
                dict(say="Trailing drawdown rules are not all the same. Here are the main differences to look for, "
                         "in general terms.", show=None),
                dict(say="Some firms update the floor only at the end of each day, from your closing balance.",
                     show="End-of-day: floor updates once a day"),
                dict(say="Others update it during the day, from your live equity, including profits on open trades. "
                         "Then a winning trade that turns around can still raise your floor.",
                     show="Intraday: open profits can raise the floor"),
                dict(say="For example, if your account is at its high and an open trade goes up one thousand five "
                         "hundred dollars, an intraday floor can rise by one thousand five hundred, even if that trade "
                         "later closes at break-even.", show="Example: +$1,500 open profit can lift the floor"),
                dict(say="Some stop trailing once the floor reaches a certain level, for example your starting "
                         "balance, and it stays fixed from then on.", show="Some stop trailing at a set level"),
                dict(say="Rules change, and the details matter. Read your firm's current rules carefully, and ask "
                         "them if anything is unclear.", show="Read the current rules. Ask if unsure."),
            ]),
            dict(id="plan", chapter="Your drawdown plan", kind="flow", heading="Your drawdown plan (example)",
                 nodes=[("Track", "Peak and drawdown"), ("Down 5%", "Cut size in half"), ("Down 10%", "Pause, review"),
                        ("Fix", "Demo until it works"), ("Back", "Rebuild slowly")],
                 segs=[
                     dict(upto=0, say="So what can you do about drawdowns? Make a plan before you're in one. Here's an "
                                      "example plan, not advice. First, track your account's peak and your current "
                                      "drawdown every week."),
                     dict(upto=1, say="If you're down five percent from the peak, cut your risk per trade in half. "
                                      "Smaller size slows the damage while you find out what's wrong."),
                     dict(upto=2, say="If you're down ten percent, pause trading and review your journal. Are these "
                                      "normal losses, or broken rules?"),
                     dict(upto=3, say="If something is broken, fix it on a demo account until it works again."),
                     dict(upto=4, say="Then come back slowly, at reduced size, and only return to full size after you "
                                      "recover."),
                     dict(upto=4, note="Decide your drawdown steps BEFORE you need them.",
                          say="On a trailing account, use the same idea, but measure from the floor. Keep plenty of "
                              "distance from it, and size down as you get closer."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common drawdown mistakes.", show=None),
                dict(say="One: measuring from your starting balance instead of from the peak.",
                     show="1. Measuring from the start, not the peak"),
                dict(say="Two: trusting a backtest's maximum drawdown as the worst that can happen.",
                     show="2. Thinking the backtest shows the worst"),
                dict(say="Three: raising your size during a drawdown to get out faster. That usually digs the hole "
                         "deeper.", show="3. Sizing up to escape a drawdown"),
                dict(say="Four: on a trailing account, forgetting that new highs move the floor up, and trading as if "
                         "the old room is still there.", show="4. Forgetting the floor moved up"),
                dict(say="Five: letting open profits swing wildly on an intraday trailing account.",
                     show="5. Big open-profit swings on intraday trailing"),
                dict(say="And six: having no plan for what to do at five or ten percent down.",
                     show="6. No drawdown plan"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Peak $20,000, then the account falls to $17,000. What is the drawdown?",
                          options=["10%", "15%", "17.6%"], answer=1, tag="DRAWDOWN"),
                     dict(text="$2,000 trailing drawdown. The high reaches $52,500. Where is the floor?",
                          options=["$48,000", "$50,000", "$50,500"], answer=2, tag="TRAILING FLOOR"),
                     dict(text="With a trailing drawdown, what happens to the floor when the account falls?",
                          options=["It moves down too", "It stays where it is", "It resets to the start"], answer=1,
                          tag="TRAILING RULE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The account's peak is twenty thousand dollars, and then it falls "
                             "to seventeen thousand. What is the drawdown? A, ten percent. B, fifteen percent. Or C, "
                             "seventeen point six percent.",
                          "The answer is B, fifteen percent.",
                          "The drop is three thousand dollars. Three thousand divided by the peak of twenty thousand "
                          "is fifteen percent. Always divide by the peak.") +
                       _q(1, "Question two. An example account has a two thousand dollar trailing drawdown, and its "
                             "high reaches fifty two thousand five hundred. Where is the floor? A, forty eight "
                             "thousand. B, fifty thousand. Or C, fifty thousand five hundred.",
                          "The answer is C, fifty thousand five hundred.",
                          "The floor trails two thousand dollars below the high. Fifty two thousand five hundred minus "
                          "two thousand is fifty thousand five hundred.") +
                       _q(2, "Question three. With a trailing drawdown, what happens to the floor when the account "
                             "falls? A, it moves down too. B, it stays where it is. Or C, it resets to the start.",
                          "The answer is B, it stays where it is.",
                          "A trailing floor only moves up, with new highs. When the account falls, the floor stays put, "
                          "so the room shrinks.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A drawdown is a drop from a peak to a later trough, measured as a percentage of the peak.",
                     show="Drawdown = peak to trough, as % of peak"),
                dict(say="Maximum drawdown is the biggest one so far, and the future can bring a bigger one.",
                     show="Max drawdown so far, not the worst ever"),
                dict(say="Losing streaks create drawdowns, and higher risk per trade makes them much deeper.",
                     show="Higher risk = deeper drawdowns"),
                dict(say="A trailing drawdown is a floor that follows your high upward and never moves down, so you "
                         "can fail while still in profit.", show="Trailing floor: up only. You can fail in profit."),
                dict(say="Make a drawdown plan in advance, and read any firm's current rules carefully.",
                     show="Plan ahead. Read the current rules."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll look at risk of ruin, and why several trades that move "
                         "together are really one bigger bet.", show="Next: Risk of Ruin and Correlated Exposure"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-06
    "c06_risk_of_ruin_correlation": dict(
        code="C-06", track="C", topics=[396, 397], playlist=RISK,
        title="Risk of Ruin and Correlated Exposure",
        titles=["Risk of Ruin Explained: How Risk per Trade Decides If You Survive",
                "Risk of Ruin and Correlated Trades: Why Three Trades Can Be One Big Bet",
                "Correlation and Exposure in Trading: Risk of Ruin for Beginners"],
        thumb=("RISK OF RUIN", "+ CORRELATED", "EXPOSURE"), thumb_tag="RISK LESSON 6",
        thumb_setup="chop_filter", panel_tag="RISK\nlesson 6",
        level="Risk & Trading Psychology - lesson 6", seo_setup=None,
        extra_tags=["risk of ruin", "risk of ruin trading", "correlated trades", "correlation risk trading",
                    "trading exposure", "total open risk", "losing streak probability", "risk management for beginners"],
        hashtags=["#riskmanagement", "#riskofruin", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 6 of Risk & Trading Psychology. Learn what risk of ruin means, the three things that drive "
                 "it, and how often losing streaks happen, with an approximate simulated table showing how risk per "
                 "trade changes the chance of losing half an account. Then see why trades that move together are "
                 "really one bigger bet, and how to check your total exposure before you add a trade. Example numbers "
                 "only, plus a practice quiz."),
        objectives=["What risk of ruin means, in plain words",
                    "The three things that drive it",
                    "How often losing streaks really happen",
                    "How risk per trade changes the chance of ruin",
                    "Why correlated trades are one bigger bet",
                    "An exposure check, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bear", fail=True,
                 panel_mode="title", segs=[
                     dict(phase=1, say="Picture this. You have three trades open, each risking just one percent. It "
                                       "feels careful."),
                     dict(phase=5, say="This chart is an illustrative example of one of them. The plan looks fine: "
                                       "entry, stop and target, all set in advance."),
                     dict(phase=6, say="Then one piece of news moves the whole market, and all three trades hit their "
                                       "stops at the same time. Three small bets turned out to be one big one."),
                     dict(phase=6, say="In this lesson you'll learn about risk of ruin, the chance of losing so much "
                                       "you can't continue, and about correlated exposure: trades that win and lose "
                                       "together."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what risk of ruin means, and the three things that drive it.",
                     show="Risk of ruin and what drives it"),
                dict(say="Then how often losing streaks really happen, with example numbers.",
                     show="How often losing streaks happen"),
                dict(say="Next, a simulated table showing how risk per trade changes the chance of ruin.",
                     show="Risk per trade vs the chance of ruin"),
                dict(say="Then correlation: why trades that move together are really one bigger bet.",
                     show="Correlated trades = one bigger bet"),
                dict(say="Finally, an exposure check you can use before every new trade, the common mistakes, and a "
                         "quiz.", show="An exposure check, mistakes, and a quiz"),
            ]),
            dict(id="ruin", chapter="What is risk of ruin?", kind="cards", heading="What is risk of ruin?", segs=[
                dict(say="Let's start with the scary-sounding name.", show=None),
                dict(say="Risk of ruin is the chance that your account falls so far that you can't, or won't, keep "
                         "trading.", show="RISK OF RUIN: the chance you can't continue"),
                dict(say="Ruin doesn't have to mean zero. For most people, losing half the account is ruin in "
                         "practice. You'd need to double what's left just to get back.", show="Ruin in practice: e.g. −50%"),
                dict(say="In this lesson we'll use that example: ruin means the account falls to half its starting "
                         "value.", show="Our example: falling to half the start"),
                dict(say="Here's the key idea. Even a strategy with a real edge can be ruined, if it risks too much on "
                         "each trade and hits a bad streak early.", show="Even a real edge can be ruined"),
                dict(say="Your job isn't only to find an edge. It's to survive long enough for the edge to show up.",
                     show="Survive long enough for the edge to work"),
                dict(say="Think of it like a long road trip. A fast car doesn't help if you run out of fuel halfway. Your "
                         "account is the fuel.", show="Your account is the fuel for the edge"),
            ]),
            dict(id="drivers", chapter="Three things that drive it", kind="cards", heading="Three things that drive it",
                 segs=[
                     dict(say="Risk of ruin depends mainly on three things.", show=None),
                     dict(say="One: your edge. That's your expectancy from lesson two. With a negative edge, ruin is "
                              "only a question of time.", show="1. Your edge (expectancy)"),
                     dict(say="Two: how much you risk per trade. This is the one you control completely, and as you'll "
                              "see, it matters enormously.", show="2. Your risk per trade (you control it)"),
                     dict(say="Three: the ups and downs, especially losing streaks. A low win rate means longer streaks, "
                              "even with a good edge.", show="3. Losing streaks and variance"),
                     dict(say="And there's a hidden fourth: trades that are linked. If your trades move together, your "
                              "real risk per bet is bigger than it looks. We'll come back to that.",
                          show="Hidden 4th: trades that move together"),
                 ]),
            dict(id="streaks", chapter="How often streaks happen", kind="compare", fixed=True,
                 heading="Losing streaks in 100 trades",
                 cols=["In a row", "50% win rate", "40% win rate"],
                 rows=[["5 or more", "About 81%", "About 98%"], ["7 or more", "About 32%", "About 69%"],
                       ["10 or more", "About 5%", "About 21%"]],
                 segs=[
                     dict(rows=0, say="How often do losing streaks happen? I simulated many sets of one hundred trades "
                                      "in Python. These are approximate numbers, example only."),
                     dict(rows=1, say="With a fifty percent win rate, there's about an eighty one percent chance of at "
                                      "least five losses in a row somewhere in one hundred trades. With forty percent "
                                      "winners, it's about ninety eight percent."),
                     dict(rows=2, say="Seven losses in a row: about thirty two percent at a fifty percent win rate, and "
                                      "about sixty nine percent at forty percent."),
                     dict(rows=3, say="Ten in a row: about five percent, and about twenty one percent."),
                     dict(rows=3, say="So a long losing streak isn't proof that something is broken. Over enough trades, "
                                      "it's normal. Your risk per trade has to be small enough to survive it."),
                 ]),
            dict(id="table", chapter="Risk per trade vs ruin", kind="compare", fixed=True,
                 heading="Chance of losing half (approx.)",
                 cols=["Risk", "Good edge (+0.125R)", "Losing edge (−0.04R)"],
                 rows=[["1%", "Close to 0%", "About 6%"], ["2%", "Under 1%", "About 52%"],
                       ["5%", "About 18%", "About 93%"], ["10%", "About 57%", "About 99%"]],
                 segs=[
                     dict(rows=0, say="Now the main table. It comes from a simple computer simulation, so it's "
                                      "approximate, example only. Each test runs five hundred trades, and ruin means "
                                      "the account falls to half its starting value."),
                     dict(rows=0, say="The positive edge strategy wins forty five percent of the time, at one and a "
                                      "half R. The negative edge one wins forty percent, at one point four R."),
                     dict(rows=1, say="Risking one percent per trade: the positive edge almost never loses half the "
                                      "account. The negative edge does so about six percent of the time, within five "
                                      "hundred trades."),
                     dict(rows=2, say="At two percent: under one percent for the good strategy, but about fifty two "
                                      "percent for the losing one."),
                     dict(rows=3, say="At five percent, even the good strategy is ruined about eighteen percent of the "
                                      "time. The losing one, about ninety three percent."),
                     dict(rows=4, say="And at ten percent per trade, the good strategy loses half the account in more "
                                      "than half of the tests. The same edge, ruined by size alone."),
                 ]),
            dict(id="lessons", chapter="What the table teaches", kind="cards", heading="What the table teaches",
                 segs=[
                     dict(say="Let's pull out the lessons from that table.", show=None),
                     dict(say="Size can ruin a good strategy. The edge was the same in every row of the first column. "
                              "Only the risk per trade changed.", show="Too much size can ruin a real edge"),
                     dict(say="Small size can't save a bad strategy. It only slows the damage down, which gives you "
                              "time to notice and stop.", show="Small size slows a bad strategy, doesn't fix it"),
                     dict(say="That's why the common guideline is small risk per trade, around one percent or less, "
                              "especially while you're still learning.", show="Keep risk small: about 1% or less"),
                     dict(say="These numbers come from a simple model. Real trading has costs, slippage, gaps and "
                              "emotions, so real risk is usually higher than any table shows.",
                          show="Real life is usually riskier than the model"),
                 ]),
            dict(id="ruinpic", chapter="Too much size, in a picture", kind="pattern", style="line", noise=0.004,
                 heading="Example: a good edge, 10% risk per trade",
                 path=[[0, 0.55], [4, 0.62], [5, 0.6], [9, 0.6875], [10, 0.619], [11, 0.557], [12, 0.501], [13, 0.451], [14, 0.406], [15, 0.365], [16, 0.329], [17, 0.296], [18, 0.266], [19, 0.24], [21, 0.25]],
                 marks=[dict(kind="hline", y=0.55, label="START", color="muted", dashed=True, phase=1),
                        dict(kind="hline", y=0.275, label="HALF THE START", color="stop", dashed=True, phase=2),
                        dict(kind="text", x=4.5, y=0.71, text="feels great", color="up", size=22, phase=1),
                        dict(kind="text", x=11, y=0.33, text="10 losses in a row", color="down", size=22, phase=2)],
                 segs=[
                     dict(upto=10, phase=1, say="Here's what that last row can look like. An illustrative example: "
                                                "a strategy with a real edge, risking ten percent per trade. The start "
                                                "feels great. The account grows fast."),
                     dict(upto=21, phase=2, say="Then a streak of ten losses arrives, which does happen by chance over "
                                                "many trades. Each loss takes ten percent, and the account falls below "
                                                "half of where it started."),
                     dict(upto=22, phase=2, say="The edge didn't disappear. The size did the damage. At one percent "
                                                "risk, the same streak would cost less than ten percent."),
                 ]),
            dict(id="corr", chapter="What is correlation?", kind="cards", heading="What is correlation?", segs=[
                dict(say="Now the hidden fourth driver: correlation.", show=None),
                dict(say="Correlation describes how much two things move together. If two markets usually rise and "
                         "fall at the same time, they're positively correlated.", show="CORRELATION: moving together"),
                dict(say="Many markets are linked by a common driver. Stocks in the same industry often react to the "
                         "same news. Several currency pairs can all depend on the US dollar.",
                     show="A shared driver links markets"),
                dict(say="Exposure is your total risk to one driver. Three trades that all depend on the same thing "
                         "give you three times the exposure to it.", show="EXPOSURE: your total risk to one driver"),
                dict(say="And correlation changes. Markets that move separately on calm days often fall together in "
                         "a panic, exactly when you need them not to.", show="In a panic, many markets fall together"),
            ]),
            dict(id="hidden", chapter="Hidden correlation", kind="cards", heading="Where correlation hides", segs=[
                dict(say="Correlation is easy to miss. Here are some common places it hides.", show=None),
                dict(say="Several stocks in the same industry. They often react to the same news, the same reports, "
                         "and the same mood.", show="Stocks in the same industry"),
                dict(say="A stock index future, and individual stocks that are part of that index.",
                     show="An index and the stocks inside it"),
                dict(say="Several currency pairs that share one currency. Buying two pairs against the US dollar is "
                         "largely one bet on the dollar.", show="Currency pairs that share a currency"),
                dict(say="Many crypto coins, which often rise and fall together with the biggest coins.",
                     show="Crypto coins moving with the leaders"),
                dict(say="And long and short trades on the same idea in different markets. Always ask what really "
                         "drives each trade.", show="Different markets, same idea"),
            ]),
            dict(id="onebet", chapter="Three trades, one bet", kind="compare", fixed=True,
                 heading="Three trades at 1% each (example)",
                 cols=["", "Unrelated", "Moving together"],
                 rows=[["Risk per trade", "1% each", "1% each"], ["Worst case", "−3%", "−3%"],
                       ["Chance all three lose", "About 17%", "About 55%"], ["What it really is", "Three small bets",
                                                                             "One 3% bet"]],
                 segs=[
                     dict(rows=0, say="Let's compare three unrelated trades with three that move together. Each one "
                                      "risks one percent and wins forty five percent of the time. Example numbers "
                                      "only."),
                     dict(rows=1, say="The risk per trade looks the same in both cases: one percent each."),
                     dict(rows=2, say="The worst case is also the same: if all three lose, you lose three percent."),
                     dict(rows=3, say="But the chance of that worst case is very different. If the trades are unrelated, "
                                      "all three lose together about seventeen percent of the time. If they move "
                                      "together perfectly, they win or lose as one, so about fifty five percent of "
                                      "the time."),
                     dict(rows=4, say="So three trades that move together aren't three small bets. They're really one "
                                      "three percent bet. Real trades usually sit somewhere between these two "
                                      "extremes."),
                 ]),
            dict(id="rules", chapter="Exposure rules", kind="cards", fixed=True, heading="Exposure rules (examples)",
                 segs=[
                     dict(say="So how do you control exposure? Here are some example rules that many traders use in "
                              "some form. They're examples, not advice.", show=None),
                     dict(say="Set a cap on your total open risk, for example three percent across all open trades.",
                          show="Cap total open risk, e.g. 3%"),
                     dict(say="Why a cap? Because one percent per trade with five trades open means up to five percent "
                              "of your account is at risk at the same moment, and more if prices gap.",
                          show="1% × 5 open trades = up to 5% at once"),
                     dict(say="Treat trades with the same driver as one trade. For example, split one percent across "
                              "them, instead of one percent each.", show="Same driver? Share one trade's risk"),
                     dict(say="Before adding a trade, ask: if this goes wrong, what else goes wrong with it?",
                          show="Ask: what else loses if this loses?"),
                     dict(say="Be extra careful before big news that affects everything you hold, like an interest "
                              "rate decision.", show="Careful before news that hits everything"),
                 ]),
            dict(id="check", chapter="Your exposure check", kind="flow", heading="Your exposure check",
                 nodes=[("List", "All open trades"), ("Group", "By shared driver"), ("Add up", "Risk per group"),
                        ("Compare", "Against your caps"), ("Decide", "Add, shrink or skip")],
                 segs=[
                     dict(upto=0, say="Here's an exposure check to run before every new trade. First, list all your "
                                      "open trades, plus the one you want to add."),
                     dict(upto=1, say="Second, group them by what drives them: the same industry, the same currency, "
                                      "the same index."),
                     dict(upto=2, say="Third, add up the risk in each group, and the risk across everything."),
                     dict(upto=3, say="Fourth, compare those totals with your caps for one group and for all open "
                                      "trades."),
                     dict(upto=4, say="Finally, decide. If you're under the caps, you can add the trade. If not, make it "
                                      "smaller, or skip it."),
                     dict(upto=4, note="List → group → add up → compare → decide.",
                          say="It takes a minute, and it stops a quiet build-up of risk that you'd only notice on the "
                              "worst possible day."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes with ruin and exposure.", show=None),
                dict(say="One: thinking a good strategy can't be ruined. Size can ruin any strategy.",
                     show="1. 'A good strategy can't be ruined'"),
                dict(say="Two: raising size after a winning streak, right before the next losing streak arrives.",
                     show="2. Sizing up after a hot streak"),
                dict(say="Three: counting risk per trade, but never total open risk.", show="3. Ignoring total open risk"),
                dict(say="Four: holding several trades on the same idea and calling it diversification.",
                     show="4. Same idea, many trades"),
                dict(say="Five: assuming markets that were unrelated last month will stay that way in a panic.",
                     show="5. Trusting correlation to stay the same"),
                dict(say="And six: treating a simulation table as exact. It's an approximate guide, not a promise.",
                     show="6. Treating a model as exact"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which change lowers risk of ruin the most for the same strategy?",
                          options=["More trades per day", "Smaller risk per trade", "Wider targets"], answer=1,
                          tag="RISK OF RUIN"),
                     dict(text="You hold 3 trades on the same driver, 1% risk each. What is your real bet?",
                          options=["About 1%", "About 3%", "About 0.33%"], answer=1, tag="EXPOSURE"),
                     dict(text="Ten losses in a row. What does that prove on its own?",
                          options=["The strategy is broken", "Nothing on its own", "You must size up"], answer=1,
                          tag="STREAKS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. For the same strategy, which change lowers the risk of ruin the "
                             "most? A, more trades per day. B, smaller risk per trade. Or C, wider targets.",
                          "The answer is B, smaller risk per trade.",
                          "Risk per trade is the one driver you control completely. In the simulation, going from ten "
                          "percent to one percent made ruin very unlikely for the positive edge.") +
                       _q(1, "Question two. You hold three trades that all depend on the same driver, each risking one "
                             "percent. What is your real bet? A, about one percent. B, about three percent. Or C, about "
                             "zero point three three percent.",
                          "The answer is B, about three percent.",
                          "If they win and lose together, three one percent trades act like one three percent trade.") +
                       _q(2, "Question three. You've just had ten losses in a row. What does that prove on its own? A, "
                             "the strategy is broken. B, nothing on its own. Or C, you must size up.",
                          "The answer is B, nothing on its own.",
                          "Long streaks happen by chance over many trades. Check your journal and your expectancy, "
                          "and never size up to win it back.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Risk of ruin is the chance of losing so much you can't continue, for example half the "
                         "account.", show="Ruin = losing so much you can't continue"),
                dict(say="It depends on your edge, your risk per trade, and losing streaks, which are more common "
                         "than most people think.", show="Edge + size + streaks"),
                dict(say="Too much size can ruin even a good strategy. Small size buys you time.",
                     show="Small size keeps you in the game"),
                dict(say="Trades that move together are one bigger bet. Count your exposure by driver, not by trade.",
                     show="Correlated trades = one bigger bet"),
                dict(say="Before each new trade, run the exposure check: list, group, add up, compare, decide.",
                     show="List → group → add up → compare → decide"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll look at partial exits, trailing stops and break-even stops: "
                         "ways to manage a trade once it's working.",
                     show="Next: Partial Exits, Trailing and Break-Even Stops"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
}
