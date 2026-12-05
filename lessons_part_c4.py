"""lessons_part_c4.py - C-17, C-18, C-19, C-20, C-21 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

PRO_LAB = "Pro Lab: Backtesting & Algo"

LESSONS = {
    # ------------------------------------------------------------------ C-17
    "c17_sample_size_confidence": dict(
        code="C-17", track="C", topics=[442, 443], playlist=PRO_LAB,
        title="Sample Size and Confidence Intervals",
        titles=["Sample Size and Confidence Intervals for Traders: How Many Trades Is Enough?",
                "Is Your Backtest Win Rate Real or Luck? Confidence Intervals Explained Simply",
                "30 Trades vs 300 Trades: What Your Backtest Can Really Tell You (Pro Lab 3)"],
        thumb=("HOW MANY", "TRADES IS", "ENOUGH?"), thumb_tag="PRO LAB 3",
        thumb_setup="chop_filter", panel_tag="PRO LAB\nlesson 3",
        level="Pro Lab: Backtesting & Algo - lesson 3", seo_setup=None,
        extra_tags=["backtest sample size", "how many trades to backtest", "confidence interval trading",
                    "win rate confidence interval", "statistical significance trading", "trading statistics",
                    "backtesting for beginners", "standard error win rate", "is my strategy luck"],
        hashtags=["#backtesting", "#tradingstatistics", "#algotrading", "#tradingforbeginners"],
        summary=("Lesson 3 of the Pro Lab: Backtesting & Algo playlist. Learn why a small test can show almost "
                 "anything by luck, what a confidence interval is, and how to work out an approximate range for "
                 "a win rate and for expectancy, step by step. Compare 30 and 300 example trades, check a result "
                 "against its break-even win rate, and learn what these ranges can't tell you. Example numbers "
                 "only, not financial advice. Includes a practice quiz."),
        objectives=["Why small samples can show almost anything",
                    "What a confidence interval is, in plain words",
                    "The win-rate range, step by step",
                    "30 vs 300 trades, with example numbers",
                    "Checking an edge, and a range for expectancy",
                    "Limits, mistakes, a routine, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.004, fixed=True,
                 heading="An example win rate, trade by trade",
                 path=[[0, 0.90], [1, 0.48], [2, 0.68], [3, 0.76], [4, 0.58], [6, 0.42], [8, 0.64], [11, 0.47],
                       [14, 0.63], [18, 0.52], [22, 0.61], [27, 0.555], [32, 0.585], [36, 0.565], [40, 0.575]],
                 marks=[dict(kind="text", x=7, y=0.86, text="first trades: wild swings", color="accent", size=22,
                             phase=2),
                        dict(kind="text", x=30, y=0.76, text="more trades: it settles", color="up", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=4, phase=1, say="This line is an illustrative example. It shows a strategy's win rate "
                                               "in a backtest, recalculated after every trade. After three trades, "
                                               "it's at seventy five percent."),
                     dict(upto=12, phase=2, say="A few trades later, it's under fifty percent. Then over sixty. In the "
                                                "first trades, every single result moves the number a lot."),
                     dict(upto=41, phase=3, say="As more trades are added, the line slowly settles. Each new trade "
                                                "changes it less and less."),
                     dict(upto=41, phase=3, say="So which number do you trust? In this lesson, you'll learn why small "
                                                "tests can fool you, and how to put an honest range around a result, "
                                                "called a confidence interval."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why a small number of trades can show almost anything, just by luck.",
                     show="Why small samples fool you"),
                dict(say="Then what a confidence interval is, in plain words, and how to work one out for a win "
                         "rate, step by step.", show="Confidence intervals, step by step"),
                dict(say="Next, thirty trades against three hundred, with example numbers.",
                     show="30 trades vs 300 trades"),
                dict(say="Then how to check a result against its break-even point, and a range for expectancy.",
                     show="Checking an edge, and expectancy"),
                dict(say="Finally, what these ranges can't tell you, common mistakes, a routine, and a quiz.",
                     show="Limits, mistakes, a routine, a quiz"),
            ]),
            dict(id="why", chapter="Why sample size matters", kind="cards", heading="Why sample size matters", segs=[
                dict(say="Let's start with the main idea.", show=None),
                dict(say="Your sample size is simply the number of trades in your test. A test of thirty trades has "
                         "a sample size of thirty.", show="SAMPLE SIZE: trades in your test"),
                dict(say="Every trade result is part skill and part luck. In a few trades, luck can easily be the "
                         "bigger part.", show="Each result = some skill + some luck"),
                dict(say="As you add trades, the lucky and unlucky results start to cancel out, and the real "
                         "behaviour of the rules shows through.", show="More trades: luck starts to cancel out"),
                dict(say="That doesn't mean a big test is always right. Testing mistakes, like the biases in the "
                         "earlier testing lessons, don't cancel out.", show="Big samples don't fix biased tests"),
                dict(say="But it does mean a small test, however good it looks, can't tell you much on its own.",
                     show="Small tests can't tell you much"),
            ]),
            dict(id="coin", chapter="Luck in small tests", kind="compare", fixed=True,
                 heading="A coin with no edge: how often 60%+?", cols=["Test size", "Needs", "How often, by luck"],
                 rows=[["30 flips", "18 or more heads", "About 18 times in 100"],
                       ["300 flips", "180 or more heads", "About 3 times in 10,000"],
                       ["What it means", "Same 60%", "Small tests can look like an edge"]],
                 segs=[
                     dict(rows=0, say="Here's how strong luck is in a small test. Think of a fair coin as a strategy "
                                      "with no edge at all. Heads is a win, tails is a loss. I worked these numbers "
                                      "out in Python."),
                     dict(rows=1, say="In thirty flips, a fair coin shows eighteen heads or more, a sixty percent win "
                                      "rate or better, about eighteen times in every hundred tests."),
                     dict(rows=2, say="In three hundred flips, it needs one hundred and eighty heads or more. That "
                                      "happens only about three times in ten thousand tests."),
                     dict(rows=3, say="Same sixty percent, very different meaning. In a small test, a sixty percent "
                                      "win rate is quite easy to get by pure luck. In a large test, it's very hard."),
                     dict(rows=3, say="So before you get excited about a result, always ask: how many trades is it "
                                      "based on?"),
                 ]),
            dict(id="ci", chapter="Confidence intervals", kind="cards",
                 heading="What is a confidence interval?", segs=[
                     dict(say="This brings us to the confidence interval.", show=None),
                     dict(say="A confidence interval is a range around a result that shows how uncertain it is. "
                              "Instead of one number, you get a low end and a high end.",
                          show="A RANGE around your result"),
                     dict(say="The most common kind is the ninety five percent interval. Roughly, it's the range "
                              "where the true long-run value is likely to be, given only the luck of sampling.",
                          show="Usually a 95% interval"),
                     dict(say="A wide range means you don't know much yet. A narrow range means the result is much "
                              "more precise.", show="Wide = unsure. Narrow = more precise."),
                     dict(say="Think of a weather forecast that says between ten and thirty degrees. It's honest, "
                              "but not very useful. Ten to fourteen degrees tells you far more.",
                          show="Like a forecast: 10-30 vs 10-14 degrees"),
                     dict(say="The range doesn't make your strategy better or worse. It just tells you how much "
                              "your test result can be trusted.", show="It measures trust, not quality"),
                 ]),
            dict(id="formula", chapter="The win-rate range", kind="flow", fixed=True,
                 heading="An approximate 95% range for a win rate",
                 nodes=[("Win rate", "e.g. 0.60"), ("Multiply", "p \u00d7 (1 \u2212 p)"), ("Divide", "\u00f7 trades"),
                        ("Square root", "= standard error"), ("\u00d7 1.96", "= the \u00b1 margin")],
                 segs=[
                     dict(upto=0, say="Here's a simple way to estimate the range for a win rate. It's called the "
                                      "normal approximation. Start with your win rate as a decimal, for example zero "
                                      "point six for sixty percent."),
                     dict(upto=1, say="Multiply it by one minus itself. Zero point six times zero point four is zero "
                                      "point two four."),
                     dict(upto=2, say="Divide by the number of trades in your test."),
                     dict(upto=3, say="Take the square root. That number is called the standard error. It's the "
                                      "typical size of the luck in your result."),
                     dict(upto=4, say="Multiply by one point nine six. That's your plus or minus margin for a ninety "
                                      "five percent range."),
                     dict(upto=4, note="It's an approximation: rougher with few trades, or win rates near 0% or "
                                       "the top end.",
                          say="This is an approximation. It's rougher with very few trades, or with win rates very "
                              "close to zero or one hundred percent. A spreadsheet can do it in one line."),
                 ]),
            dict(id="compare30", chapter="30 trades vs 300", kind="compare", fixed=True,
                 heading="Example: the same 60% win rate", cols=["", "30 trades", "300 trades"],
                 rows=[["Wins", "18 = 60%", "180 = 60%"], ["Standard error", "About 0.089 = 8.9%", "About 0.028 = 2.8%"],
                       ["\u00b1 margin (\u00d7 1.96)", "About \u00b117.5%", "About \u00b15.5%"],
                       ["Approximate 95% range", "42.5% to 77.5%", "54.5% to 65.5%"],
                       ["Includes 50%?", "Yes", "No"]],
                 segs=[
                     dict(rows=0, say="Let's use it. Two example backtests, both with a sixty percent win rate. One "
                                      "has thirty trades, the other three hundred. Example numbers only."),
                     dict(rows=1, say="The small test has eighteen wins out of thirty. The big test has one hundred and "
                                      "eighty wins out of three hundred."),
                     dict(rows=2, say="Zero point two four divided by thirty, then the square root, gives a standard "
                                      "error of about zero point zero eight nine. For three hundred trades, it's about "
                                      "zero point zero two eight."),
                     dict(rows=3, say="Times one point nine six, the margin is about plus or minus seventeen and a half "
                                      "percent for the small test. For the big test, about five and a half percent."),
                     dict(rows=4, say="So the small test says the true win rate is roughly between forty two and a half "
                                      "and seventy seven and a half percent. The big test says between fifty four and a "
                                      "half and sixty five and a half."),
                     dict(rows=5, say="If your wins and losses are the same size in R, the break-even win rate is fifty "
                                      "percent. The small test can't rule that out. The big one can, at least for the "
                                      "past data it was tested on."),
                 ]),
            dict(id="rangechart", chapter="The two ranges", kind="pattern", style="line", noise=0.0, fixed=True,
                 heading="Measured 60%: two different ranges",
                 path=[[0, 0.60], [30, 0.60]],
                 marks=[dict(kind="hline", y=0.50, label="BREAK-EVEN 50%", color="stop", dashed=True, phase=1),
                        dict(kind="zone", y0=0.425, y1=0.775, x0=3, x1=11, color="accent", phase=2),
                        dict(kind="text", x=7, y=0.82, text="30 trades", color="accent", size=22, phase=2),
                        dict(kind="text", x=7, y=0.38, text="42.5% to 77.5%", color="accent", size=20, phase=2),
                        dict(kind="zone", y0=0.545, y1=0.655, x0=17, x1=25, color="up", phase=3),
                        dict(kind="text", x=21, y=0.70, text="300 trades", color="up", size=22, phase=3),
                        dict(kind="text", x=21, y=0.38, text="54.5% to 65.5%", color="up", size=20, phase=3)],
                 segs=[
                     dict(upto=31, phase=1, say="Here are the same two results as a picture. The line is the measured "
                                                "win rate, sixty percent. The red dashed line is the break-even win "
                                                "rate, fifty percent."),
                     dict(upto=31, phase=2, say="The thirty trade test gives this tall range, from forty two and a half "
                                                "to seventy seven and a half percent. It reaches below break-even."),
                     dict(upto=31, phase=3, say="The three hundred trade test gives this much shorter range, from fifty "
                                                "four and a half to sixty five and a half percent. All of it sits above "
                                                "break-even."),
                     dict(upto=31, phase=3, say="Same win rate, same rules. The only difference is how many trades you "
                                                "tested. That's why sample size matters so much."),
                 ]),
            dict(id="thumb", chapter="A quick rule of thumb", kind="compare", fixed=True,
                 heading="Approximate \u00b1 margin at a 50% win rate", cols=["Trades in the test", "\u00b1 margin",
                                                                       "Approximate range"],
                 rows=[["30", "About \u00b118%", "32% to 68%"], ["100", "About \u00b110%", "40% to 60%"],
                       ["300", "About \u00b16%", "44% to 56%"], ["1,000", "About \u00b13%", "47% to 53%"],
                       ["The pattern", "4\u00d7 the trades", "= about half the margin"]],
                 segs=[
                     dict(rows=0, say="Here's a handy shortcut. At a fifty percent win rate, the ninety five percent "
                                      "margin is close to one divided by the square root of the number of trades. "
                                      "These are rounded numbers."),
                     dict(rows=1, say="With thirty trades, that's about plus or minus eighteen percent."),
                     dict(rows=2, say="With one hundred trades, about plus or minus ten percent."),
                     dict(rows=3, say="With three hundred trades, about plus or minus six percent."),
                     dict(rows=4, say="And with one thousand trades, about plus or minus three percent."),
                     dict(rows=5, say="Notice the pattern. To cut the margin in half, you need about four times as many "
                                      "trades. Precision gets expensive, which is why small edges need large tests."),
                 ]),
            dict(id="edge", chapter="Is there an edge?", kind="compare", fixed=True,
                 heading="Example: 2R targets, 45% win rate", cols=["", "30 trades", "300 trades"],
                 rows=[["Break-even win rate at 2R", "33.3%", "33.3%"], ["\u00b1 margin", "About \u00b117.8%",
                                                                         "About \u00b15.6%"],
                       ["Approximate 95% range", "27.2% to 62.8%", "39.4% to 50.6%"],
                       ["Whole range above break-even?", "No", "Yes"]],
                 segs=[
                     dict(rows=0, say="Now let's check an edge. Say your strategy aims for two R and risks one R. In the "
                                      "earlier risk lessons, you saw that the break-even win rate is then one in three, "
                                      "about thirty three point three percent."),
                     dict(rows=1, say="So break-even is thirty three point three percent for both tests. Example "
                                      "numbers only."),
                     dict(rows=2, say="Both tests show a forty five percent win rate. With thirty trades, the margin is "
                                      "about seventeen point eight percent. With three hundred, about five point six."),
                     dict(rows=3, say="That gives ranges of about twenty seven to sixty three percent, and about thirty "
                                      "nine to fifty one percent."),
                     dict(rows=4, say="The small range dips below break-even, so the test can't separate an edge from "
                                      "luck. The large one sits fully above it. That's evidence of an edge in the past "
                                      "data. Not a promise about the future."),
                 ]),
            dict(id="expect", chapter="A range for expectancy", kind="compare", fixed=True,
                 heading="Example: +1R wins, \u22121R losses, 60% wins", cols=["", "30 trades", "300 trades"],
                 rows=[["Average result", "+0.20R per trade", "+0.20R per trade"],
                       ["Spread of results", "About 0.98R", "About 0.98R"],
                       ["\u00b1 margin", "About \u00b10.35R", "About \u00b10.11R"],
                       ["Approximate 95% range", "\u22120.15R to +0.55R", "+0.09R to +0.31R"]],
                 segs=[
                     dict(rows=0, say="Win rate isn't everything. You can put a range around expectancy too, your "
                                      "average result per trade in R. Here, wins are plus one R and losses minus one R, "
                                      "with sixty percent winners."),
                     dict(rows=1, say="The average result is plus zero point two R per trade in both tests."),
                     dict(rows=2, say="The spread of the results, called the standard deviation, is about zero point "
                                      "nine eight R. It measures how far single trades usually land from the average."),
                     dict(rows=3, say="The margin is one point nine six times the spread, divided by the square root "
                                      "of the number of trades. That's about zero point three five R, or zero point one "
                                      "one R."),
                     dict(rows=4, say="So thirty trades say somewhere from minus zero point one five to plus zero point "
                                      "five five R. Three hundred trades say plus zero point zero nine to plus zero "
                                      "point three one R."),
                     dict(rows=4, say="Strategies with big, rare winners have a much larger spread. They need even more "
                                      "trades before the range gets narrow."),
                 ]),
            dict(id="limits", chapter="What the range can't do", kind="cards", heading="What the range can't do", segs=[
                dict(say="Confidence intervals are useful, but they have honest limits.", show=None),
                dict(say="They only measure luck from sampling. Look-ahead bias, overfitting and other testing "
                         "mistakes aren't included at all.", show="They only measure sampling luck"),
                dict(say="The simple formula assumes trades are independent, and that the market behaves the same "
                         "way throughout. Real markets change.", show="They assume a market that doesn't change"),
                dict(say="Ninety five percent is not a promise. Even with honest data, about one range in twenty "
                         "will miss the true value.", show="About 1 range in 20 still misses"),
                dict(say="The normal approximation is rough for small tests, or extreme win rates. Methods like the "
                         "Wilson interval are better there, and many spreadsheets and tools can do them.",
                     show="Small tests: better methods exist"),
                dict(say="And the range describes the past test. The future can still be different.",
                     show="It describes the past, not the future"),
            ]),
            dict(id="enough", chapter="How many is enough?", kind="cards", heading="How many trades is enough?", segs=[
                dict(say="So how many trades do you need? There's no magic number, but here are some guidelines.",
                     show=None),
                dict(say="The smaller the edge, the more trades you need to see it. A tiny edge can hide inside a "
                         "wide range for hundreds of trades.", show="Smaller edge = more trades needed"),
                dict(say="Count trades for each setup and each market separately. Fifty trades spread over five "
                         "setups is only ten trades each.", show="Count per setup, not in total"),
                dict(say="Many traders treat about thirty trades as a bare minimum for a first look, and aim for "
                         "hundreds before trusting a result.", show="30 = a first look. Hundreds = more trust."),
                dict(say="If your setup is rare, you may need several markets, or many years of data, to collect "
                         "enough trades.", show="Rare setups need more data"),
                dict(say="And splitting data into in-sample and out-of-sample parts means each part needs enough "
                         "trades on its own.", show="Each data split needs enough trades"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common sample size mistakes.", show=None),
                dict(say="One: trusting a great result from a handful of trades, like twelve wins in fifteen.",
                     show="1. Trusting a handful of trades"),
                dict(say="Two: reporting a single number, like sixty percent, without saying how many trades it "
                         "came from.", show="2. A number with no trade count"),
                dict(say="Three: giving up on a strategy after a short losing run, when the test was too small to "
                         "judge either way.", show="3. Judging after a short run"),
                dict(say="Four: testing many versions on the same small sample, and keeping the luckiest. That's "
                         "overfitting again.", show="4. Picking the luckiest version"),
                dict(say="Five: thinking a narrow range means the strategy is safe. It only means the past result "
                         "is precise.", show="5. 'Narrow range' = 'safe'"),
            ]),
            dict(id="routine", chapter="A practice routine", kind="flow", heading="Check any test result",
                 nodes=[("Count", "How many trades?"), ("Compute", "\u00b1 margin"), ("Compare", "vs break-even"),
                        ("Collect", "More trades"), ("Re-check", "Range again")],
                 segs=[
                     dict(upto=0, say="Here's a routine you can use on any test result, starting with your own "
                                      "backtests. First, count the trades behind the number."),
                     dict(upto=1, say="Second, compute the margin, using the steps from this lesson or the rule of "
                                      "thumb."),
                     dict(upto=2, say="Third, compare the whole range with your break-even win rate, or with zero for "
                                      "expectancy."),
                     dict(upto=3, say="Fourth, if the range is too wide to decide, don't decide. Collect more trades, "
                                      "on past charts or on a demo account."),
                     dict(upto=4, say="Fifth, check the range again as the sample grows, and watch it narrow."),
                     dict(upto=4, note="Count \u2192 compute \u2192 compare \u2192 collect \u2192 re-check.",
                          say="This keeps you from celebrating luck, and from throwing away a good idea too early. "
                              "Both are expensive mistakes."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A test of 30 trades has a 60% win rate. Its approximate 95% range is about...",
                          options=["58% to 62%", "42.5% to 77.5%", "10% to 90%"], answer=1, tag="THE RANGE"),
                     dict(text="To cut the \u00b1 margin roughly in half, you need about...",
                          options=["2\u00d7 the trades", "4\u00d7 the trades", "10\u00d7 the trades"], answer=1,
                          tag="SAMPLE SIZE"),
                     dict(text="Break-even is 50%. The range is 42.5% to 77.5%. What can you say?",
                          options=["There's a clear edge", "It can't rule out no edge", "The strategy loses"],
                          answer=1, tag="AN EDGE?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A test of thirty trades has a sixty percent win rate. Its "
                             "approximate ninety five percent range is about what? A, fifty eight to sixty two "
                             "percent. B, forty two and a half to seventy seven and a half percent. Or C, ten to "
                             "ninety percent.",
                          "The answer is B.",
                          "Zero point six times zero point four, divided by thirty, square root, times one point "
                          "nine six, gives about plus or minus seventeen and a half percent around sixty.") +
                       _q(1, "Question two. To cut the plus or minus margin roughly in half, you need about how many "
                             "trades? A, two times as many. B, four times as many. Or C, ten times as many.",
                          "The answer is B, four times as many.",
                          "The margin shrinks with the square root of the number of trades. The square root of four "
                          "is two, so four times the trades gives about half the margin.") +
                       _q(2, "Question three. Your break-even win rate is fifty percent, and your range is forty two "
                             "and a half to seventy seven and a half percent. What can you say? A, there's a clear "
                             "edge. B, the test can't rule out no edge. Or C, the strategy loses.",
                          "The answer is B.",
                          "Part of the range is below break-even, so luck alone could explain the result. You need "
                          "more trades before deciding either way.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Small tests can show almost anything by luck. Always ask how many trades a result is "
                         "based on.", show="Always ask: how many trades?"),
                dict(say="A confidence interval puts a range around a result. Wide means unsure, narrow means more "
                         "precise.", show="A range: wide = unsure, narrow = precise"),
                dict(say="For a win rate: p times one minus p, divided by trades, square root, times one point nine "
                         "six. It's an approximation.", show="\u221a(p(1\u2212p)/n) \u00d7 1.96, approximately"),
                dict(say="Four times the trades gives about half the margin. Compare the whole range with your "
                         "break-even point.", show="4\u00d7 trades = half the margin"),
                dict(say="The range only measures luck, not bias, and it describes the past, not the future.",
                     show="It measures luck, not bias or the future"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at expectancy and profit factor: two numbers that "
                         "tell you whether a set of trades actually made money, and how much.",
                     show="Next: Expectancy and Profit Factor"),
                dict(say="All the backtesting lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-18
    "c18_expectancy_profit_factor": dict(
        code="C-18", track="C", topics=[444, 445], playlist=PRO_LAB,
        title="Expectancy and Profit Factor",
        titles=["Expectancy and Profit Factor Explained: How to Measure a Trading Strategy",
                "Trading Expectancy in R and Dollars, and Profit Factor, Step by Step (Pro Lab 4)",
                "Why Win Rate Misleads: Expectancy and Profit Factor for Backtests"],
        thumb=("EXPECTANCY", "& PROFIT", "FACTOR"), thumb_tag="PRO LAB 4",
        thumb_setup="breakout_retest", panel_tag="PRO LAB\nlesson 4",
        level="Pro Lab: Backtesting & Algo - lesson 4", seo_setup=None,
        extra_tags=["trading expectancy", "profit factor", "expectancy formula trading", "profit factor explained",
                    "backtest statistics", "r multiple expectancy", "win rate vs risk reward",
                    "trading strategy metrics", "gross profit gross loss"],
        hashtags=["#backtesting", "#tradingstatistics", "#algotrading", "#riskmanagement"],
        summary=("Lesson 4 of the Pro Lab: Backtesting & Algo playlist. Work through a list of ten example trades "
                 "and calculate expectancy two ways, in R and in dollars, with and without costs. Then learn "
                 "profit factor, gross profit divided by gross loss, how it connects to expectancy, why win rate "
                 "alone can mislead, and how a single big trade can carry a whole test. Example numbers only, not "
                 "financial advice. Includes a practice quiz."),
        objectives=["What expectancy means, in R and in dollars",
                    "Expectancy two ways, from one trade list",
                    "What costs do to expectancy",
                    "Profit factor: gross profit divided by gross loss",
                    "Why win rate alone can mislead",
                    "Outliers, pitfalls, a routine, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.004, fixed=True,
                 heading="Ten example trades, in R",
                 path=[[0, 0.30], [3, 0.50], [6, 0.40], [9, 0.30], [12, 0.55], [15, 0.45], [18, 0.55], [21, 0.45],
                       [24, 0.35], [27, 0.65], [30, 0.55]],
                 marks=[dict(kind="hline", y=0.30, label="START: 0R", color="muted", dashed=True, phase=1),
                        dict(kind="point", at=27, where="high", label="one +3R winner", color="target", phase=2),
                        dict(kind="text", x=24, y=0.80, text="end: +2.5R after 10 trades", color="accent", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=13, phase=1, say="This line is an illustrative example: a test account's result, in R, "
                                                "over ten trades. It goes up, down, and up again."),
                     dict(upto=28, phase=2, say="Six of the ten trades lose. Then one big winner, plus three R, lifts "
                                                "the whole line."),
                     dict(upto=31, phase=3, say="After ten trades, the total is plus two and a half R. Is that good? "
                                                "Is it luck? And what would it look like in dollars?"),
                     dict(upto=31, phase=3, say="In this lesson, you'll measure trades like this with two key numbers: "
                                                "expectancy and profit factor. We'll calculate both, step by step, "
                                                "from this exact list of trades."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what expectancy means, in R and in dollars.", show="Expectancy, in R and dollars"),
                dict(say="Then we'll calculate it two ways from one list of trades, and add costs.",
                     show="Two ways to calculate it, plus costs"),
                dict(say="Next, profit factor: what it is, and how it connects to expectancy.",
                     show="Profit factor, and how it connects"),
                dict(say="Then why win rate alone can mislead you, and how one big trade can carry a test.",
                     show="Why win rate misleads, and outliers"),
                dict(say="Finally, common pitfalls, a routine you can use, and a quiz.",
                     show="Pitfalls, a routine, and a quiz"),
            ]),
            dict(id="whatis", chapter="What is expectancy?", kind="cards", heading="What is expectancy?", segs=[
                dict(say="Let's start with expectancy.", show=None),
                dict(say="Expectancy is your average result per trade, over many trades. It answers one question: "
                         "on average, what does one trade with these rules make or lose?",
                     show="EXPECTANCY: average result per trade"),
                dict(say="It's often measured in R. One R is the amount you risk on a trade, the distance from "
                         "entry to stop, in money.", show="Measured in R: 1R = your planned risk"),
                dict(say="An expectancy of plus zero point two R means that, on average, each trade made a fifth of "
                         "what it risked. In the past test, at least.", show="+0.2R = each trade made 1/5 of its risk"),
                dict(say="Positive expectancy means the trades made money overall. Negative means they lost money. "
                         "Zero means break-even.", show="Above 0: made money. Below 0: lost."),
                dict(say="It tells you nothing about any single trade. The next trade can still lose. Expectancy is "
                         "about the average of many.", show="Says nothing about the next trade"),
            ]),
            dict(id="list", chapter="The example trade list", kind="compare", fixed=True,
                 heading="Ten example trades, in R", cols=["", "Results", "Subtotal"],
                 rows=[["Trades 1 to 5", "+2, \u22121, \u22121, +2.5, \u22121", "+1.5R"],
                       ["Trades 6 to 10", "+1, \u22121, \u22121, +3, \u22121", "+1R"],
                       ["4 winners", "+2, +2.5, +1, +3", "+8.5R gross profit"],
                       ["6 losers", "\u22121R each", "\u22126R gross loss"],
                       ["Net result", "+8.5R \u2212 6R", "+2.5R"]],
                 segs=[
                     dict(rows=0, say="Here's the trade list from the intro. These are example numbers, and ten trades "
                                      "is far too small a test to trust. It's just to learn the maths."),
                     dict(rows=1, say="Trades one to five: plus two, minus one, minus one, plus two and a half, minus "
                                      "one. That's plus one and a half R."),
                     dict(rows=2, say="Trades six to ten: plus one, minus one, minus one, plus three, minus one. That's "
                                      "plus one R."),
                     dict(rows=3, say="Now group them. Four winners add up to plus eight and a half R. That's called "
                                      "the gross profit: all the winning trades added together."),
                     dict(rows=4, say="Six losers at minus one R each add up to minus six R. That's the gross loss: "
                                      "all the losing trades added together."),
                     dict(rows=5, say="Gross profit minus gross loss gives the net result: plus two and a half R."),
                 ]),
            dict(id="twoways", chapter="Expectancy, two ways", kind="compare", fixed=True,
                 heading="Two ways to the same expectancy", cols=["", "Calculation", "Result"],
                 rows=[["Way 1: the average", "+2.5R \u00f7 10 trades", "+0.25R"],
                       ["Win rate and loss rate", "4 of 10 = 40%, 6 of 10 = 60%", ""],
                       ["Average win, average loss", "8.5R \u00f7 4 = 2.125R, 6R \u00f7 6 = 1R", ""],
                       ["Way 2: the formula", "0.40 \u00d7 2.125R \u2212 0.60 \u00d7 1R", "+0.25R"]],
                 segs=[
                     dict(rows=0, say="There are two ways to calculate expectancy, and they give the same answer."),
                     dict(rows=1, say="Way one is simply the average. The net result, plus two and a half R, divided "
                                      "by ten trades, is plus zero point two five R per trade."),
                     dict(rows=2, say="Way two uses the parts. The win rate is four out of ten, forty percent. The loss "
                                      "rate is sixty percent."),
                     dict(rows=3, say="The average win is eight and a half R divided by four, which is two point one two "
                                      "five R. The average loss is six R divided by six, one R."),
                     dict(rows=4, say="The formula, in words: win rate times average win, minus loss rate times average "
                                      "loss. Zero point four times two point one two five is zero point eight five. Minus "
                                      "zero point six. That's plus zero point two five R again."),
                     dict(rows=4, say="The second way is useful because it shows the levers. You can improve "
                                      "expectancy by winning more often, by winning bigger, or by losing smaller."),
                 ]),
            dict(id="dollars", chapter="Expectancy in dollars", kind="compare", fixed=True,
                 heading="Same trades, with 1R = $100", cols=["", "Before costs", "After $5 costs a trade"],
                 rows=[["Gross profit", "$850", "$850 \u2212 $20 = $830"],
                       ["Gross loss", "$600", "$600 + $30 = $630"],
                       ["Net result", "+$250", "+$200"],
                       ["Expectancy per trade", "+$25 = +0.25R", "+$20 = +0.20R"]],
                 segs=[
                     dict(rows=0, say="Now let's turn R into dollars. Say one R is one hundred dollars. Example numbers "
                                      "only."),
                     dict(rows=1, say="The gross profit of eight and a half R becomes eight hundred and fifty dollars."),
                     dict(rows=2, say="The gross loss of six R becomes six hundred dollars."),
                     dict(rows=3, say="So the net result is plus two hundred and fifty dollars, or plus twenty five "
                                      "dollars per trade."),
                     dict(rows=4, say="Now add costs: fees, spread and slippage, say five dollars per trade. The four "
                                      "winners lose twenty dollars in total, and the six losers cost thirty dollars "
                                      "more. The net result drops to plus two hundred dollars, or twenty dollars per "
                                      "trade."),
                     dict(rows=4, say="That's plus zero point two R after costs, instead of zero point two five. A "
                                      "fifth of the edge is gone. Always calculate expectancy after costs."),
                 ]),
            dict(id="pf", chapter="What is profit factor?", kind="cards", heading="What is profit factor?", segs=[
                dict(say="The second key number is profit factor.", show=None),
                dict(say="Profit factor is gross profit divided by gross loss. All the money from winning trades, "
                         "divided by all the money lost on losing trades.", show="PROFIT FACTOR = gross profit \u00f7 gross loss"),
                dict(say="Above one means the winners made more than the losers lost. The trades made money.",
                     show="Above 1: the trades made money"),
                dict(say="Exactly one is break-even. Below one means the trades lost money overall.",
                     show="1 = break-even. Below 1 = lost money"),
                dict(say="A profit factor of one point five means that, for every dollar lost, the winners made one "
                         "dollar fifty.", show="1.5 = $1.50 won for every $1 lost"),
                dict(say="It's a ratio, so it doesn't care about account size. That makes it handy for comparing "
                         "tests.", show="A ratio: easy to compare tests"),
            ]),
            dict(id="pfcalc", chapter="Profit factor, calculated", kind="compare", fixed=True,
                 heading="Profit factor of the example trades", cols=["", "Gross profit \u00f7 gross loss",
                                                                     "Profit factor"],
                 rows=[["In R, before costs", "8.5R \u00f7 6R", "About 1.42"],
                       ["In dollars, before costs", "$850 \u00f7 $600", "About 1.42"],
                       ["In dollars, after costs", "$830 \u00f7 $630", "About 1.32"]],
                 segs=[
                     dict(rows=0, say="Let's calculate it for our ten example trades."),
                     dict(rows=1, say="In R, before costs: eight and a half divided by six. That's about one point four "
                                      "two."),
                     dict(rows=2, say="In dollars, before costs: eight hundred and fifty divided by six hundred. The same, "
                                      "about one point four two, because every trade was converted at the same rate."),
                     dict(rows=3, say="After costs: eight hundred and thirty divided by six hundred and thirty. That's "
                                      "about one point three two."),
                     dict(rows=3, say="Costs push the profit factor down from both sides. They shrink every winner, and "
                                      "they make every loser a little bigger."),
                 ]),
            dict(id="connect", chapter="How the two connect", kind="cards", heading="How the two connect", segs=[
                dict(say="So how do expectancy and profit factor fit together?", show=None),
                dict(say="They always agree on the direction. Positive expectancy means a profit factor above one. "
                         "Negative expectancy means below one.", show="E above 0 \u2194 PF above 1"),
                dict(say="But they tell you different things. Expectancy tells you how much each trade made, on "
                         "average, in R or dollars.", show="Expectancy: HOW MUCH per trade"),
                dict(say="Profit factor tells you how much bigger the winning side was than the losing side. It "
                         "doesn't tell you how much each trade made.", show="Profit factor: winners vs losers"),
                dict(say="To get a rough idea of a month, multiply expectancy by the number of trades. Plus zero "
                         "point two R times twenty trades is plus four R, on average.",
                     show="+0.2R \u00d7 20 trades = +4R, on average"),
                dict(say="Real months will swing far above and below that average. Use both numbers, and never "
                         "just one.", show="Real months swing a lot: use both"),
            ]),
            dict(id="winrate", chapter="Win rate can mislead", kind="compare", fixed=True,
                 heading="Example: two strategies", cols=["", "Strategy A", "Strategy B"],
                 rows=[["Win rate", "70%", "35%"], ["Average win", "+0.5R", "+2.5R"],
                       ["Average loss", "\u22121R", "\u22121R"],
                       ["Expectancy", "0.7 \u00d7 0.5 \u2212 0.3 \u00d7 1 = +0.05R", "0.35 \u00d7 2.5 \u2212 0.65 \u00d7 1 = +0.225R"],
                       ["Profit factor", "0.35 \u00f7 0.30 = about 1.17", "0.875 \u00f7 0.65 = about 1.35"]],
                 segs=[
                     dict(rows=0, say="Here's why win rate alone can mislead you. Two example strategies, with example "
                                      "numbers."),
                     dict(rows=1, say="Strategy A wins seventy percent of the time. Strategy B wins only thirty five "
                                      "percent. Most people would pick A straight away."),
                     dict(rows=2, say="But A's average win is only plus zero point five R. B's average win is plus two "
                                      "and a half R."),
                     dict(rows=3, say="Both have an average loss of one R."),
                     dict(rows=4, say="A's expectancy: zero point seven times zero point five, minus zero point three. "
                                      "Plus zero point zero five R. B's: zero point three five times two and a half, minus "
                                      "zero point six five. Plus zero point two two five R."),
                     dict(rows=5, say="Profit factor tells the same story: about one point one seven for A, and about "
                                      "one point three five for B."),
                     dict(rows=5, say="A's thin edge could also vanish with small extra costs. But B means long losing "
                                      "streaks, which are hard to sit through. Neither number tells you which one you "
                                      "can actually follow."),
                 ]),
            dict(id="outlier", chapter="One trade can carry it", kind="compare", fixed=True,
                 heading="Remove the single best trade", cols=["", "All 10 trades", "Without the +3R trade"],
                 rows=[["Gross profit", "8.5R", "5.5R"], ["Gross loss", "6R", "6R"],
                       ["Net result", "+2.5R", "\u22120.5R"], ["Expectancy", "+2.5R \u00f7 10 = +0.25R",
                                                             "\u22120.5R \u00f7 9 = about \u22120.06R"],
                       ["Profit factor", "About 1.42", "About 0.92"]],
                 segs=[
                     dict(rows=0, say="Now a simple but powerful check: remove the single best trade, and see what's left. "
                                      "Here, that's the plus three R winner."),
                     dict(rows=1, say="Gross profit drops from eight and a half R to five and a half R."),
                     dict(rows=2, say="The gross loss stays at six R."),
                     dict(rows=3, say="The net result flips from plus two and a half R to minus half an R."),
                     dict(rows=4, say="Expectancy goes from plus zero point two five R per trade, to minus half an R "
                                      "divided by the nine remaining trades. That's about minus zero point zero six R."),
                     dict(rows=5, say="And profit factor drops from about one point four two to about zero point nine "
                                      "two. Below one."),
                     dict(rows=5, say="So one trade carried the whole result. That doesn't make the strategy bad. Big "
                                      "winners are normal for some styles. But it tells you the result is fragile, and "
                                      "needs many more trades."),
                 ]),
            dict(id="pitfalls", chapter="Common pitfalls", kind="cards", heading="Common pitfalls", segs=[
                dict(say="Here are the most common pitfalls with these two numbers.", show=None),
                dict(say="One: trusting them from a small test. As the sample size lesson showed, a few trades can "
                         "show almost anything.", show="1. Too few trades"),
                dict(say="Two: leaving out costs. Fees, spread and slippage can turn a small positive expectancy "
                         "into a negative one.", show="2. Leaving out costs"),
                dict(say="Three: a test with no losing trades at all. The profit factor can't even be calculated. "
                         "That's a sign the test is too small, or broken.", show="3. No losers? Check the test"),
                dict(say="Four: mixing trades with different risk sizes. Measure in R, so a big position doesn't "
                         "dominate the numbers.", show="4. Mixing risk sizes: use R"),
                dict(say="Five: ignoring how often a strategy trades. Plus zero point five R on two trades a year "
                         "may be worth less than plus zero point one R on two hundred.",
                     show="5. Ignoring how often it trades"),
            ]),
            dict(id="routine", chapter="A practice routine", kind="flow", heading="Measure any set of trades",
                 nodes=[("Record", "Every trade in R"), ("Costs", "Subtract them"), ("Compute", "E and PF"),
                        ("Stress", "Drop best trade"), ("Sample", "Enough trades?")],
                 segs=[
                     dict(upto=0, say="Here's a routine for any set of trades, from a backtest, a demo account or your "
                                      "journal. First, record every trade in R."),
                     dict(upto=1, say="Second, subtract realistic costs from each trade, using your broker's actual fees "
                                      "and your own slippage."),
                     dict(upto=2, say="Third, compute expectancy and profit factor, ideally in a spreadsheet."),
                     dict(upto=3, say="Fourth, stress test it. Remove the best trade, or the best few, and see if the "
                                      "result survives."),
                     dict(upto=4, say="Fifth, check the sample size. Put a range around expectancy, as in the sample "
                                      "size lesson, before you trust it."),
                     dict(upto=4, note="Record \u2192 costs \u2192 compute \u2192 stress \u2192 sample.",
                          say="These numbers describe the past. They're a starting point for decisions, not a "
                              "promise about the next trade, or the next month."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Gross profit is $900 and gross loss is $600. What is the profit factor?",
                          options=["0.67", "1.5", "300"], answer=1, tag="PROFIT FACTOR"),
                     dict(text="Win rate 40%, average win +2R, average loss \u22121R. What is the expectancy?",
                          options=["+0.2R", "+0.8R", "\u22120.2R"], answer=0, tag="EXPECTANCY"),
                     dict(text="Expectancy is \u22120.1R per trade. The profit factor must be...",
                          options=["Above 1", "Exactly 1", "Below 1"], answer=2, tag="HOW THEY CONNECT"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Gross profit is nine hundred dollars, and gross loss is six "
                             "hundred dollars. What is the profit factor? A, zero point six seven. B, one point five. "
                             "Or C, three hundred.",
                          "The answer is B, one point five.",
                          "Profit factor is gross profit divided by gross loss. Nine hundred divided by six hundred is "
                          "one point five.") +
                       _q(1, "Question two. The win rate is forty percent, the average win is plus two R, and the "
                             "average loss is minus one R. What is the expectancy? A, plus zero point two R. B, plus "
                             "zero point eight R. Or C, minus zero point two R.",
                          "The answer is A, plus zero point two R.",
                          "Zero point four times two is zero point eight. Minus zero point six times one leaves plus "
                          "zero point two R per trade.") +
                       _q(2, "Question three. A test shows an expectancy of minus zero point one R per trade. The "
                             "profit factor must be what? A, above one. B, exactly one. Or C, below one.",
                          "The answer is C, below one.",
                          "Negative expectancy means the losers took more than the winners made, so gross profit "
                          "divided by gross loss is less than one.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Expectancy is your average result per trade, in R or dollars. Calculate it after costs.",
                     show="Expectancy: average per trade, after costs"),
                dict(say="In words: win rate times average win, minus loss rate times average loss.",
                     show="Win% \u00d7 avg win \u2212 loss% \u00d7 avg loss"),
                dict(say="Profit factor is gross profit divided by gross loss. Above one made money, below one lost.",
                     show="PF = gross profit \u00f7 gross loss"),
                dict(say="Win rate alone can mislead. Size of wins and losses matters just as much.",
                     show="Win rate alone can mislead"),
                dict(say="Remove the best trade to test how fragile a result is, and always check the sample size.",
                     show="Drop the best trade, check sample size"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at drawdown, and the Sharpe and Sortino ratios: how "
                         "to measure the pain and the bumpiness along the way, not just the final result.",
                     show="Next: Drawdown, Sharpe and Sortino"),
                dict(say="All the backtesting lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-19
    "c19_drawdown_sharpe_sortino": dict(
        code="C-19", track="C", topics=[446, 447, 448], playlist=PRO_LAB,
        title="Drawdown, Sharpe and Sortino",
        titles=["Max Drawdown, Sharpe Ratio and Sortino Ratio Explained Simply (With Example Numbers)",
                "How to Measure Risk in a Backtest: Drawdown, Sharpe and Sortino (Pro Lab 5)",
                "Sharpe vs Sortino Ratio for Traders, and How to Read Max Drawdown"],
        thumb=("DRAWDOWN", "SHARPE &", "SORTINO"), thumb_tag="PRO LAB 5",
        thumb_setup="structure", panel_tag="PRO LAB\nlesson 5",
        level="Pro Lab: Backtesting & Algo - lesson 5", seo_setup=None,
        extra_tags=["max drawdown", "sharpe ratio explained", "sortino ratio explained", "sharpe vs sortino",
                    "drawdown trading", "risk adjusted return", "backtest metrics", "equity curve",
                    "trading statistics for beginners"],
        hashtags=["#backtesting", "#sharperatio", "#riskmanagement", "#algotrading"],
        summary=("Lesson 5 of the Pro Lab: Backtesting & Algo playlist. Learn to measure the ride, not just the "
                 "result: calculate maximum drawdown from an example equity curve, see why deep drawdowns are hard "
                 "to recover from, then work out the Sharpe ratio and the Sortino ratio step by step from six "
                 "example months. Includes how annualising works, why conventions vary, and the limits of these "
                 "numbers. Example numbers only, not financial advice. Includes a practice quiz."),
        objectives=["Why the path matters, not just the final result",
                    "Drawdown and maximum drawdown, in dollars and %",
                    "Why deep drawdowns are hard to recover from",
                    "The Sharpe ratio, step by step",
                    "The Sortino ratio: counting only the bad bumps",
                    "Limits, a routine, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.008,
                 heading="An example test balance over time",
                 path=[[0, 0.30], [5, 0.42], [8, 0.40], [12, 0.55], [14, 0.53], [17, 0.62], [21, 0.40], [24, 0.43],
                       [27, 0.36], [31, 0.50], [34, 0.58], [37, 0.64], [40, 0.70]],
                 marks=[dict(kind="point", at=17, where="high", label="a high point", color="text", phase=2),
                        dict(kind="point", at=27, where="low", label="a deep dip", color="stop", phase=2),
                        dict(kind="text", x=33, y=0.80, text="it ends higher, but...", color="accent", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=18, phase=1, say="This is an illustrative example: the balance of a test account over "
                                                "time. It climbs nicely for a while."),
                     dict(upto=28, phase=2, say="Then it falls, a long way, from a high point to a deep dip. Imagine "
                                                "living through that with real money."),
                     dict(upto=41, phase=3, say="In the end, it recovers and finishes higher. If you only look at the "
                                                "final number, it looks great. But the ride was rough."),
                     dict(upto=41, phase=3, say="In this lesson, you'll learn to measure the ride: maximum drawdown, "
                                                "and two famous ratios, Sharpe and Sortino, with example numbers you "
                                                "can check yourself."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why the path matters, not just where a test ends.", show="Why the path matters"),
                dict(say="Then drawdown and maximum drawdown, calculated from an example trade list.",
                     show="Drawdown and maximum drawdown"),
                dict(say="Next, why deep drawdowns are so hard to climb out of.", show="Why deep drawdowns hurt"),
                dict(say="Then the Sharpe ratio and the Sortino ratio, step by step, from six example months.",
                     show="Sharpe and Sortino, step by step"),
                dict(say="Finally, the limits of these numbers, a routine you can use, and a quiz.",
                     show="Limits, a routine, and a quiz"),
            ]),
            dict(id="path", chapter="Why the path matters", kind="cards", heading="Why the path matters", segs=[
                dict(say="Let's start with why this matters.", show=None),
                dict(say="Two strategies can end a test with exactly the same profit, and still be completely "
                         "different to trade.", show="Same profit, different ride"),
                dict(say="One climbs slowly and steadily. The other swings up and down, with long, deep losing "
                         "stretches.", show="Steady climb vs big swings"),
                dict(say="The bumpy one is much harder to follow. Many traders abandon a strategy in the middle of "
                         "a deep drawdown, often right before it recovers.", show="Bumpy = easy to abandon"),
                dict(say="Deep drawdowns also need more risk capital, and they can break account rules, like a "
                         "maximum loss limit.", show="Deep dips can break your limits"),
                dict(say="So a good test report measures both: how much the strategy made, and how rough the ride "
                         "was.", show="Measure the result AND the ride"),
            ]),
            dict(id="dd", chapter="What is drawdown?", kind="cards", heading="What is drawdown?", segs=[
                dict(say="Here are the key terms.", show=None),
                dict(say="An equity curve is a line of your account balance, trade after trade. The ones in this "
                         "lesson are equity curves.", show="EQUITY CURVE: balance, trade by trade"),
                dict(say="A drawdown is a drop from a peak, the highest balance so far, down to a low point, before "
                         "a new peak is made.", show="DRAWDOWN: a drop from the last peak"),
                dict(say="It's measured in money, in R, or as a percentage of the peak.",
                     show="In dollars, in R, or as % of the peak"),
                dict(say="The maximum drawdown is the biggest of those drops in the whole test. It's the worst "
                         "pain the strategy put you through, so far.", show="MAX DRAWDOWN: the biggest drop"),
                dict(say="Traders also look at how long a drawdown lasted, from the old peak until the balance got "
                         "back above it.", show="Also: how long until a new peak"),
            ]),
            dict(id="ddcalc", chapter="Drawdown, calculated", kind="compare", fixed=True,
                 heading="Example: $10,000 account, 1R = $100", cols=["Trades", "Results in R", "Balance after"],
                 rows=[["1 to 2", "+2, +1", "$10,300 (a new peak)"], ["3 to 5", "\u22121, \u22121, \u22121",
                                                                    "$10,000 (low point)"],
                       ["6 to 8", "+2, \u22121, \u22121", "$10,000 again"], ["9", "+3", "$10,300 (back to the peak)"],
                       ["10 to 12", "\u22121, +2, +1", "$10,500 (new peak)"],
                       ["Max drawdown", "$10,300 \u2192 $10,000", "\u2212$300 = 3R = about 2.9%"]],
                 segs=[
                     dict(rows=0, say="Let's calculate it from twelve example trades. The account starts at ten "
                                      "thousand dollars, and one R is one hundred dollars. Example numbers only."),
                     dict(rows=1, say="Trades one and two win two R and one R. The balance reaches ten thousand three "
                                      "hundred dollars, a new peak."),
                     dict(rows=2, say="Then three losses in a row. The balance falls back to ten thousand dollars."),
                     dict(rows=3, say="Trades six to eight: plus two, minus one, minus one. The balance is back at ten "
                                      "thousand dollars. Still below the old peak."),
                     dict(rows=4, say="Trade nine wins three R, and the balance is back at ten thousand three hundred. "
                                      "The drawdown is over."),
                     dict(rows=5, say="Trades ten to twelve end at ten thousand five hundred dollars, a new peak."),
                     dict(rows=6, say="The biggest drop was from ten thousand three hundred to ten thousand. That's "
                                      "minus three hundred dollars, three R, or about two point nine percent of the "
                                      "peak. It lasted seven trades."),
                     dict(rows=6, say="One more useful number: the net profit, five hundred dollars, divided by the "
                                      "max drawdown, three hundred. About one point six seven. Bigger means more "
                                      "reward for the pain."),
                 ]),
            dict(id="ddchart", chapter="Drawdown on the curve", kind="pattern", style="line", noise=0.0, fixed=True,
                 heading="The same 12 trades as an equity curve",
                 path=[[0, 0.25], [2, 0.43], [4, 0.52], [6, 0.43], [8, 0.34], [10, 0.25], [12, 0.43], [14, 0.34],
                       [16, 0.25], [18, 0.52], [20, 0.43], [22, 0.61], [24, 0.70]],
                 marks=[dict(kind="hline", y=0.52, label="PEAK $10,300", color="level", dashed=True, x0=4, phase=1),
                        dict(kind="point", at=10, where="low", label="low: $10,000", color="stop", phase=2),
                        dict(kind="measure", x=11, y0=0.25, y1=0.52, label="\u2212$300", phase=2),
                        dict(kind="point", at=18, where="high", label="back to the peak", color="up", phase=3),
                        dict(kind="point", at=24, where="high", label="new peak $10,500", color="target", phase=4)],
                 segs=[
                     dict(upto=5, phase=1, say="Here are the same twelve example trades as an equity curve. Each step "
                                               "on the line is one trade. After two trades, the balance hits its first "
                                               "peak, ten thousand three hundred dollars."),
                     dict(upto=11, phase=2, say="Three losses take it down to ten thousand. That gap, three hundred "
                                                "dollars, is the drawdown."),
                     dict(upto=19, phase=3, say="It bounces, falls back to the same low, and then one winning trade "
                                                "brings it back to the peak."),
                     dict(upto=25, phase=4, say="Then it moves on to a new peak, at ten thousand five hundred dollars."),
                     dict(upto=25, phase=4, say="Notice the drawdown measures the drop from the peak, not from the start. "
                                                "Even a winning test can have long stretches below its last peak."),
                 ]),
            dict(id="recover", chapter="Deep drawdowns hurt more", kind="compare", fixed=True,
                 heading="Gain needed to get back to the peak", cols=["Drawdown", "Gain needed to recover",
                                                                      "Example from $10,000"],
                 rows=[["\u221210%", "About +11.1%", "$9,000 needs +$1,000"], ["\u221220%", "+25%", "$8,000 needs +$2,000"],
                       ["\u221230%", "About +42.9%", "$7,000 needs +$3,000"], ["\u221250%", "Must double",
                                                                             "$5,000 needs +$5,000"]],
                 segs=[
                     dict(rows=0, say="Why do traders fear deep drawdowns so much? Because of simple maths. You may "
                                      "have seen this in the risk lessons, but it's worth repeating."),
                     dict(rows=1, say="After a ten percent drawdown, ten thousand dollars becomes nine thousand. "
                                      "Getting back needs one thousand dollars, which is about eleven point one percent "
                                      "of nine thousand."),
                     dict(rows=2, say="After a twenty percent drawdown, you need twenty five percent to get back."),
                     dict(rows=3, say="After thirty percent, about forty two point nine percent."),
                     dict(rows=4, say="And after a fifty percent drawdown, the account has to double, a one hundred "
                                      "percent gain, just to get back to where it was."),
                     dict(rows=4, say="The deeper the hole, the harder the climb. That's why max drawdown is one of the "
                                      "first numbers to check in any test."),
                 ]),
            dict(id="sharpe", chapter="The Sharpe ratio", kind="cards", heading="What is the Sharpe ratio?", segs=[
                dict(say="Drawdown shows the worst drop. The Sharpe ratio looks at how bumpy the returns are overall.",
                     show=None),
                dict(say="In words: take the average return per period, subtract the return of a very low-risk "
                         "investment, then divide by how much the returns swing.",
                     show="SHARPE = (average return \u2212 low-risk rate) \u00f7 swing"),
                dict(say="That low-risk return is often based on short-term government "
                         "bills. To keep things simple, today's examples treat it as zero.",
                     show="Low-risk rate: zero in our examples"),
                dict(say="The swing is the standard deviation of the returns, the typical distance from the "
                         "average.", show="Swing = standard deviation of returns"),
                dict(say="A higher Sharpe ratio means more return for each unit of bumpiness. It's often used to "
                         "compare strategies or funds.", show="Higher = more return per bump"),
                dict(say="It's usually calculated from daily or monthly returns, then annualised. We'll see what that "
                         "means in a moment.", show="Daily or monthly, then annualised"),
            ]),
            dict(id="sharpecalc", chapter="Sharpe, step by step", kind="compare", fixed=True,
                 heading="Example: six monthly returns", cols=["Step", "Calculation", "Result"],
                 rows=[["Monthly returns", "+2%, \u22121%, +3%, \u22122%, +1%, +3%", ""],
                       ["Average", "+6% \u00f7 6 months", "+1.0% a month"],
                       ["Standard deviation", "Typical swing from the average", "About 2.10%"],
                       ["Monthly Sharpe", "1.0 \u00f7 2.10", "About 0.48"],
                       ["Annualised", "0.48 \u00d7 \u221a12 (about 3.46)", "About 1.65"]],
                 segs=[
                     dict(rows=0, say="Let's calculate one. Six example monthly returns, with the low-risk rate set to "
                                      "zero. Six months is far too few for a real test. It's just to learn the steps."),
                     dict(rows=1, say="The months are: plus two, minus one, plus three, minus two, plus one, and plus "
                                      "three percent."),
                     dict(rows=2, say="They add up to plus six percent. Divided by six months, the average is plus one "
                                      "percent a month."),
                     dict(rows=3, say="The standard deviation, using the usual sample formula that a spreadsheet uses, "
                                      "is about two point one zero percent."),
                     dict(rows=4, say="One divided by two point one zero gives a monthly Sharpe ratio of about zero "
                                      "point four eight."),
                     dict(rows=5, say="To annualise it, a common convention multiplies by the square root of twelve, "
                                      "about three point four six. That gives about one point six five."),
                     dict(rows=5, say="Conventions vary. Some use daily returns and the square root of two hundred and "
                                      "fifty two, some subtract a real low-risk rate. Only compare Sharpe ratios "
                                      "calculated the same way."),
                 ]),
            dict(id="bumpy", chapter="Same average, more bumps", kind="compare", fixed=True,
                 heading="Two strategies, both +1% a month", cols=["", "Strategy A", "Strategy B"],
                 rows=[["Monthly returns", "+2, \u22121, +3, \u22122, +1, +3", "+5, \u22124, +5, \u22124, +5, \u22121"],
                       ["Average", "+1.0% a month", "+1.0% a month"],
                       ["Standard deviation", "About 2.10%", "About 4.52%"],
                       ["Monthly Sharpe", "About 0.48", "About 0.22"],
                       ["Annualised (\u00d7 3.46)", "About 1.65", "About 0.77"]],
                 segs=[
                     dict(rows=0, say="Now compare two example strategies with the same average return."),
                     dict(rows=1, say="Strategy A is our six months from before. Strategy B swings much more: plus five, "
                                      "minus four, plus five, minus four, plus five, minus one percent."),
                     dict(rows=2, say="Both average plus one percent a month."),
                     dict(rows=3, say="But B's standard deviation is about four point five two percent, more than double "
                                      "A's."),
                     dict(rows=4, say="So B's monthly Sharpe ratio is only about zero point two two."),
                     dict(rows=5, say="Annualised, that's about one point six five for A, and about zero point seven "
                                      "seven for B."),
                     dict(rows=5, say="Same profit, but B gets it with much bigger swings. The Sharpe ratio captures "
                                      "exactly that."),
                 ]),
            dict(id="sortino", chapter="The Sortino ratio", kind="cards", heading="What is the Sortino ratio?", segs=[
                dict(say="The Sharpe ratio has one odd feature.", show=None),
                dict(say="It treats every swing as bad, even a big jump up. But most traders don't mind surprise "
                         "gains. They mind losses.", show="Sharpe punishes upside swings too"),
                dict(say="The Sortino ratio fixes this. It's the average return, minus a target, divided by the "
                         "downside deviation.", show="SORTINO = (average \u2212 target) \u00f7 downside swing"),
                dict(say="The downside deviation only counts returns below the target, often zero. The good months "
                         "are left out of the swing.", show="Only months below the target count"),
                dict(say="In words: square each losing month, add them up, divide by the number of months, and take "
                         "the square root.", show="Square the losses, average, square root"),
                dict(say="Again, conventions vary. Some divide by all the months, some only by the losing ones. Check "
                         "which one a tool uses.", show="Conventions vary: check your tool"),
            ]),
            dict(id="sortinocalc", chapter="Sortino, step by step", kind="compare", fixed=True,
                 heading="Sortino, target 0%, divided by all 6 months", cols=["", "Strategy A", "Strategy B"],
                 rows=[["Losing months", "\u22121%, \u22122%", "\u22124%, \u22124%, \u22121%"],
                       ["Squares added up", "1 + 4 = 5", "16 + 16 + 1 = 33"],
                       ["\u00f7 6 months, square root", "\u221a0.83 = about 0.91%", "\u221a5.5 = about 2.35%"],
                       ["Monthly Sortino", "1.0 \u00f7 0.91 = about 1.10", "1.0 \u00f7 2.35 = about 0.43"],
                       ["Annualised (\u00d7 3.46)", "About 3.79", "About 1.48"]],
                 segs=[
                     dict(rows=0, say="Let's calculate the Sortino ratio for both strategies. The target is zero, and "
                                      "we divide by all six months."),
                     dict(rows=1, say="A has two losing months, minus one and minus two percent. B has three: minus "
                                      "four, minus four, and minus one."),
                     dict(rows=2, say="Square them and add them up. For A, one plus four is five. For B, sixteen plus "
                                      "sixteen plus one is thirty three."),
                     dict(rows=3, say="Divide by six months and take the square root. That's about zero point nine one "
                                      "percent for A, and about two point three five percent for B."),
                     dict(rows=4, say="The average, one percent, divided by those numbers gives a monthly Sortino of "
                                      "about one point one for A, and about zero point four three for B."),
                     dict(rows=5, say="Annualised the same way, that's about three point seven nine and one point four "
                                      "eight."),
                     dict(rows=5, say="Sortino ratios are usually higher than Sharpe ratios for the same returns, "
                                      "because the good months are left out. Never compare one with the other."),
                 ]),
            dict(id="limits", chapter="Limits of these numbers", kind="cards", heading="Limits of these numbers",
                 segs=[
                     dict(say="These numbers are useful, but they have real limits.", show=None),
                     dict(say="They need lots of data. Six months tells you very little. Ratios from short tests "
                              "jump around a lot.", show="Short tests: the ratios jump around"),
                     dict(say="Your max drawdown so far is not the worst possible. A longer test, or the future, "
                              "can be worse. The next lesson shows one way to explore that.",
                          show="The worst so far isn't the worst possible"),
                     dict(say="Strategies with many small wins and rare, huge losses can show a great Sharpe ratio "
                              "until the big loss arrives.", show="Rare big losses can hide for a while"),
                     dict(say="Conventions vary: periods, the low-risk rate, annualising, sample or full formulas. Only "
                              "compare numbers calculated the same way.", show="Compare only like with like"),
                     dict(say="And like every test number, they describe the past. They're not a forecast.",
                          show="They describe the past"),
                 ]),
            dict(id="routine", chapter="A practice routine", kind="flow", heading="Measure the ride",
                 nodes=[("Curve", "Balance by trade"), ("Max DD", "$, R and %"), ("Returns", "Monthly %"),
                        ("Ratios", "Sharpe, Sortino"), ("Compare", "Same method")],
                 segs=[
                     dict(upto=0, say="Here's a routine for any backtest or demo record. First, build the equity curve "
                                      "in a spreadsheet: the balance after every trade."),
                     dict(upto=1, say="Second, find the maximum drawdown, in dollars, in R and as a percentage, and "
                                      "note how long it lasted."),
                     dict(upto=2, say="Third, group the results into monthly returns."),
                     dict(upto=3, say="Fourth, calculate the Sharpe and Sortino ratios, and write down exactly which "
                                      "convention you used."),
                     dict(upto=4, say="Fifth, compare strategies only with the same method, the same period, and costs "
                                      "included."),
                     dict(upto=4, note="Curve \u2192 max drawdown \u2192 monthly returns \u2192 ratios \u2192 compare.",
                          say="Then ask yourself honestly: could I sit through that max drawdown, with real money, "
                              "without breaking my rules? If not, the size is too big."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Peak $12,000, then a low of $10,800, then a new peak. What is the drawdown?",
                          options=["$1,200 = 10%", "$1,200 = 12%", "$10,800"], answer=0, tag="DRAWDOWN"),
                     dict(text="After a 50% drawdown, what gain gets the account back to its peak?",
                          options=["50%", "Double (\u00d72)", "25%"], answer=1, tag="RECOVERY"),
                     dict(text="Which ratio only counts the losing swings?",
                          options=["Sharpe ratio", "Sortino ratio", "Profit factor"], answer=1, tag="WHICH RATIO?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. An account peaks at twelve thousand dollars, falls to ten "
                             "thousand eight hundred, then makes a new peak. What is the drawdown? A, twelve hundred "
                             "dollars, ten percent. B, twelve hundred dollars, twelve percent. Or C, ten thousand eight "
                             "hundred dollars.",
                          "The answer is A, twelve hundred dollars, or ten percent.",
                          "The drop is twelve thousand minus ten thousand eight hundred, twelve hundred dollars. As a "
                          "share of the peak, twelve hundred divided by twelve thousand is ten percent.") +
                       _q(1, "Question two. After a fifty percent drawdown, what gain gets the account back to its "
                             "peak? A, fifty percent. B, it has to double. Or C, twenty five percent.",
                          "The answer is B, it has to double.",
                          "Half the account is gone. To get from five thousand back to ten thousand dollars, you need "
                          "to gain another five thousand, a one hundred percent gain.") +
                       _q(2, "Question three. Which ratio only counts the losing swings? A, the Sharpe ratio. B, the "
                             "Sortino ratio. Or C, the profit factor.",
                          "The answer is B, the Sortino ratio.",
                          "The Sortino ratio divides by the downside deviation, which only uses returns below the "
                          "target. The Sharpe ratio uses all the swings.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Measure the ride, not just the result. Bumpy strategies are hard to follow.",
                     show="Measure the ride, not just the result"),
                dict(say="Max drawdown is the biggest drop from a peak, in dollars, R or percent.",
                     show="Max drawdown: biggest drop from a peak"),
                dict(say="Deep drawdowns need much bigger gains to recover. Fifty percent down means the account has "
                         "to double.", show="-50% means the account must double"),
                dict(say="Sharpe: average return minus the low-risk rate, divided by the standard deviation.",
                     show="Sharpe: return \u00f7 all the swings"),
                dict(say="Sortino divides by the downside swings only. Conventions vary, so only compare like with "
                         "like.", show="Sortino: return \u00f7 downside swings"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at Monte Carlo and bootstrap resampling: shuffling "
                         "your trades thousands of times to see how deep a drawdown could really get.",
                     show="Next: Monte Carlo and Bootstrap Resampling"),
                dict(say="All the backtesting lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-20
    "c20_monte_carlo_bootstrap": dict(
        code="C-20", track="C", topics=[449, 450], playlist=PRO_LAB,
        title="Monte Carlo and Bootstrap Resampling",
        titles=["Monte Carlo Simulation for Traders: Shuffle Your Trades to See Real Drawdown Risk",
                "Bootstrap Resampling and Monte Carlo for Backtests, Explained Simply (Pro Lab 6)",
                "How Deep Could Your Drawdown Get? Monte Carlo Trade Shuffling Explained"],
        thumb=("MONTE", "CARLO", "SHUFFLE"), thumb_tag="PRO LAB 6",
        thumb_setup="chop_filter", panel_tag="PRO LAB\nlesson 6",
        level="Pro Lab: Backtesting & Algo - lesson 6", seo_setup=None,
        extra_tags=["monte carlo simulation trading", "bootstrap resampling", "monte carlo backtest",
                    "trade shuffling", "drawdown risk", "position sizing drawdown", "backtest robustness",
                    "trading statistics", "risk of ruin simulation"],
        hashtags=["#backtesting", "#montecarlo", "#riskmanagement", "#algotrading"],
        summary=("Lesson 6 of the Pro Lab: Backtesting & Algo playlist. Your backtest is only one order of your "
                 "trades. Learn how Monte Carlo shuffling reorders a list of 50 example trades 10,000 times to "
                 "show a range of drawdowns and losing streaks, and how bootstrap resampling shows how uncertain "
                 "the final result is. Then use a bad-case drawdown to choose a risk per trade. Simulated, example "
                 "numbers with a fixed seed. Not financial advice. Includes a practice quiz."),
        objectives=["Why your backtest is only one order of many",
                    "What a Monte Carlo simulation is",
                    "Shuffling trades to see a range of drawdowns",
                    "Using a bad-case drawdown to size your risk",
                    "Bootstrap resampling: how uncertain is the result?",
                    "Limits, a routine, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.0, fixed=True,
                 heading="Example backtest: 50 trades, in R",
                 path=[[0, 0.22], [1, 0.28], [2, 0.34], [3, 0.31], [4, 0.28], [5, 0.25], [6, 0.31], [7, 0.28],
                       [8, 0.25], [9, 0.22], [10, 0.28], [11, 0.25], [12, 0.22], [13, 0.28], [14, 0.25], [15, 0.31],
                       [16, 0.28], [17, 0.25], [18, 0.31], [19, 0.37], [20, 0.43], [21, 0.40], [22, 0.37], [23, 0.34],
                       [24, 0.40], [25, 0.46], [26, 0.52], [27, 0.49], [28, 0.55], [29, 0.52], [30, 0.49], [31, 0.46],
                       [32, 0.43], [33, 0.49], [34, 0.46], [35, 0.43], [36, 0.40], [37, 0.46], [38, 0.43], [39, 0.49],
                       [40, 0.55], [41, 0.52], [42, 0.49], [43, 0.55], [44, 0.52], [45, 0.58], [46, 0.55], [47, 0.52],
                       [48, 0.58], [49, 0.55], [50, 0.52]],
                 marks=[dict(kind="point", at=28, where="high", label="peak", color="text", phase=2),
                        dict(kind="point", at=36, where="low", label="max drawdown: 5R", color="stop", phase=2),
                        dict(kind="text", x=38, y=0.74, text="just ONE order of these trades", color="accent",
                             size=22, phase=3)],
                 segs=[
                     dict(upto=51, phase=1, say="This is an example backtest: fifty trades, shown as a running total in "
                                                "R. It ends at plus ten R. Example numbers only."),
                     dict(upto=51, phase=2, say="Its worst drop, the maximum drawdown, was five R, from this peak to "
                                                "this low. Not too bad."),
                     dict(upto=51, phase=3, say="But here's the question. These trades happened in one particular order. "
                                                "What if the same trades had come in a different order?"),
                     dict(upto=51, phase=3, say="In this lesson, you'll shuffle your trades thousands of times, with a "
                                                "method called Monte Carlo simulation, and resample them with another "
                                                "called the bootstrap, to see the range of what could have happened."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why your backtest is only one order of many possible orders.",
                     show="One order of many"),
                dict(say="Then what a Monte Carlo simulation is, and how shuffling works, step by step.",
                     show="Monte Carlo shuffling, step by step"),
                dict(say="Next, the results of ten thousand shuffles, and how to use them to size your risk.",
                     show="10,000 shuffles, and sizing your risk"),
                dict(say="Then bootstrap resampling, which shows how uncertain the final result is.",
                     show="Bootstrap resampling"),
                dict(say="Finally, the limits of both methods, a routine, and a quiz.",
                     show="Limits, a routine, and a quiz"),
            ]),
            dict(id="order", chapter="One order of many", kind="cards", heading="One order of many", segs=[
                dict(say="Let's start with the main idea.", show=None),
                dict(say="A backtest gives you a list of trades in the order they happened. That order is partly "
                         "luck.", show="The order of your trades is partly luck"),
                dict(say="If the winners happen to be spread out, the drawdowns look small. If several losers bunch "
                         "together, the drawdown gets deep.", show="Bunched losers = deeper drawdowns"),
                dict(say="The future won't replay your backtest in the same order. Even if the strategy behaves the "
                         "same, the streaks will fall differently.", show="The future won't repeat the order"),
                dict(say="So the max drawdown in your backtest is just one sample. It might be a lucky one.",
                     show="Your max drawdown is one sample"),
                dict(say="To see a fairer picture, you can let a computer reorder the trades many times, and watch "
                         "what happens.", show="Let a computer reorder them"),
            ]),
            dict(id="mc", chapter="What is Monte Carlo?", kind="cards", heading="What is a Monte Carlo simulation?",
                 segs=[
                     dict(say="This is called a Monte Carlo simulation.", show=None),
                     dict(say="A Monte Carlo simulation runs many random versions of something, to see the range of "
                              "possible outcomes. It's named after the famous casino.",
                          show="MONTE CARLO: many random versions"),
                     dict(say="For traders, the simplest version is shuffling. You keep exactly the same trades, but "
                              "put them in a random order, again and again.", show="Simplest: shuffle the trade order"),
                     dict(say="Each shuffle gives a new equity curve, with its own drawdowns and losing streaks.",
                          show="Each shuffle = a new equity curve"),
                     dict(say="After thousands of shuffles, you can see what's typical, and what a bad case looks "
                              "like.", show="Thousands: typical and bad cases"),
                     dict(say="Computers use a seed to make random numbers. With a fixed seed, anyone can repeat the "
                              "exact same run and check it.", show="A fixed seed = repeatable results"),
                 ]),
            dict(id="list", chapter="The example trades", kind="compare", fixed=True,
                 heading="The example trade list", cols=["", "Example numbers"],
                 rows=[["Trades", "50: 20 winners, 30 losers"], ["Each winner / loser", "+2R / \u22121R"],
                       ["Total", "+40R \u2212 30R = +10R"], ["Expectancy", "+10R \u00f7 50 = +0.2R per trade"],
                       ["Backtest max drawdown", "5R"], ["Longest losing streak", "4 losses in a row"]],
                 segs=[
                     dict(rows=0, say="Here's the example trade list we'll use. Example numbers only."),
                     dict(rows=1, say="Fifty trades. Twenty winners and thirty losers, a forty percent win rate."),
                     dict(rows=2, say="Every winner is plus two R, and every loser is minus one R, to keep the maths "
                                      "simple."),
                     dict(rows=3, say="Twenty winners make plus forty R. Thirty losers cost thirty R. The total is "
                                      "plus ten R."),
                     dict(rows=4, say="So the expectancy is plus ten R divided by fifty trades, plus zero point two R "
                                      "per trade."),
                     dict(rows=5, say="In the original order, the max drawdown was five R."),
                     dict(rows=6, say="And the longest losing streak was four losses in a row. Keep those two numbers "
                                      "in mind."),
                 ]),
            dict(id="shuffle", chapter="Shuffling, step by step", kind="flow", fixed=True,
                 heading="Monte Carlo shuffling",
                 nodes=[("Trade list", "All 50, in R"), ("Shuffle", "Random order"), ("Rebuild", "New curve"),
                        ("Record", "Max DD, streak"), ("Repeat", "10,000 times")],
                 segs=[
                     dict(upto=0, say="Here's how the shuffle works. Start with your list of trades, in R."),
                     dict(upto=1, say="Put the trades in a random order, like shuffling a deck of cards. Every trade is "
                                      "used exactly once."),
                     dict(upto=2, say="Rebuild the equity curve from the shuffled list, trade by trade."),
                     dict(upto=3, say="Record its maximum drawdown and its longest losing streak."),
                     dict(upto=4, say="Then repeat. I ran ten thousand shuffles on a computer, with a fixed random seed, "
                                      "so the run can be repeated."),
                     dict(upto=4, note="A spreadsheet or a few lines of code can do this.",
                          say="You can do this with a few lines of code, or with a spreadsheet and some patience. "
                              "Some testing platforms also have it built in. Check your platform's features."),
                 ]),
            dict(id="oneshuffle", chapter="One shuffled order", kind="pattern", style="line", noise=0.0, fixed=True,
                 heading="One shuffle: the same 50 trades",
                 path=[[0, 0.22], [1, 0.28], [2, 0.34], [3, 0.40], [4, 0.37], [5, 0.34], [6, 0.40], [7, 0.37],
                       [8, 0.34], [9, 0.40], [10, 0.37], [11, 0.43], [12, 0.49], [13, 0.55], [14, 0.61], [15, 0.58],
                       [16, 0.55], [17, 0.61], [18, 0.67], [19, 0.64], [20, 0.70], [21, 0.67], [22, 0.64], [23, 0.61],
                       [24, 0.58], [25, 0.64], [26, 0.61], [27, 0.58], [28, 0.64], [29, 0.70], [30, 0.76], [31, 0.73],
                       [32, 0.70], [33, 0.67], [34, 0.64], [35, 0.61], [36, 0.58], [37, 0.55], [38, 0.52], [39, 0.58],
                       [40, 0.55], [41, 0.52], [42, 0.58], [43, 0.55], [44, 0.52], [45, 0.49], [46, 0.46], [47, 0.43],
                       [48, 0.40], [49, 0.46], [50, 0.52]],
                 marks=[dict(kind="point", at=30, where="high", label="peak: +18R", color="text", phase=2),
                        dict(kind="point", at=48, where="low", label="max drawdown: 12R", color="stop", phase=3),
                        dict(kind="text", x=10, y=0.84, text="same trades, same +10R total", color="accent",
                             size=22, phase=4)],
                 segs=[
                     dict(upto=31, phase=1, say="Here's one of those shuffles. The same fifty trades, in a different "
                                                "order. This time the winners bunch up early."),
                     dict(upto=31, phase=2, say="The running total climbs to a peak of plus eighteen R."),
                     dict(upto=51, phase=3, say="Then the losers bunch up. Eight losses in a row, and a long slide. The "
                                                "max drawdown is twelve R, more than double the backtest's five."),
                     dict(upto=51, phase=4, say="And yet it ends at exactly plus ten R, like the original. Same trades, "
                                                "same total, a very different ride."),
                 ]),
            dict(id="results", chapter="10,000 shuffles", kind="compare", fixed=True,
                 heading="Simulated: 10,000 shuffles, fixed seed", cols=["", "Max drawdown", "Longest losing streak"],
                 rows=[["Original backtest order", "5R", "4"], ["Middle shuffle (median)", "7R", "6"],
                       ["Bad case (worst 5%)", "12R or more", "10 or more"], ["Worst of all 10,000", "20R", "20"],
                       ["Deeper than the backtest", "About 82 in 100", ""]],
                 segs=[
                     dict(rows=0, say="Here are the results of ten thousand shuffles. They're simulated, and rounded."),
                     dict(rows=1, say="The original order had a five R drawdown, and four losses in a row at most."),
                     dict(rows=2, say="The middle shuffle, called the median, had a seven R drawdown and six losses in a "
                                      "row. So the backtest order was a little lucky."),
                     dict(rows=3, say="In the worst five percent of shuffles, the drawdown was twelve R or more, with ten "
                                      "or more losses in a row."),
                     dict(rows=4, say="The single worst shuffle had a twenty R drawdown, and the longest streak in any "
                                      "shuffle was twenty losses in a row. With thirty losers in the list, that's "
                                      "possible, just very rare."),
                     dict(rows=5, say="About eighty two shuffles in a hundred had a deeper drawdown than the backtest. "
                                      "The original curve made the strategy look smoother than it probably is."),
                 ]),
            dict(id="sizing", chapter="Sizing from the shuffle", kind="compare", fixed=True,
                 heading="Example: planning for a 12R drawdown", cols=["Risk per trade", "A 12R drawdown is about",
                                                                       "On $10,000"],
                 rows=[["1%", "12% of the account", "About $1,200"], ["0.5%", "6% of the account", "About $600"],
                       ["Your limit: 10%", "10% \u00f7 12R", "Risk about 0.83% a trade"]],
                 segs=[
                     dict(rows=0, say="So how do you use this? Plan for the bad case, not the backtest. Here, let's use "
                                      "the twelve R drawdown from the worst five percent. Example numbers."),
                     dict(rows=1, say="If you risk one percent per trade, a twelve R drawdown is roughly twelve percent "
                                      "of the account. On ten thousand dollars, about twelve hundred dollars."),
                     dict(rows=2, say="At half a percent per trade, it's roughly six percent, about six hundred dollars."),
                     dict(rows=3, say="Or work backwards. If the most you can accept is a ten percent drawdown, divide ten "
                                      "percent by twelve R. That's a risk of about zero point eight three percent per "
                                      "trade, or less."),
                     dict(rows=3, say="These are rough numbers. With percentage risk, the dollar amounts shrink a little "
                                      "as the account falls. And a bad case isn't the worst case. Leave a margin of "
                                      "safety."),
                 ]),
            dict(id="streaks", chapter="Streaks to expect", kind="cards", fixed=True,
                 heading="Losing streaks to expect", segs=[
                     dict(say="The shuffle also tells you something about your nerves.", show=None),
                     dict(say="In the backtest, the longest losing streak was four trades. But in the middle shuffle, "
                              "it was six, and in the worst five percent, ten or more.",
                          show="Backtest: 4 in a row. Bad case: 10+"),
                     dict(say="With a forty percent win rate, ten losses in a row is not a sign that something is "
                              "broken. Over enough trades, it's something to expect.", show="10 losses in a row can be normal"),
                     dict(say="At one percent risk per trade, ten losses in a row is roughly a ten percent drawdown. "
                              "Ask yourself honestly if you could keep following the rules through that.",
                          show="At 1% risk: roughly -10%"),
                     dict(say="Write the bad-case streak into your trading plan. When it happens, you can check it "
                              "against the plan, instead of panicking.", show="Write the bad-case streak in your plan"),
                     dict(say="And if a streak goes far beyond anything the simulation showed, that's a signal to stop "
                              "and review, as in the risk lessons.", show="Far beyond it? Stop and review"),
                 ]),
            dict(id="boot", chapter="What is the bootstrap?", kind="cards", heading="What is bootstrap resampling?",
                 segs=[
                     dict(say="Shuffling has one blind spot. It always uses every trade once, so the total never "
                              "changes.", show=None),
                     dict(say="Bootstrap resampling fixes that. You build a new list by picking trades at random from "
                              "your list, one at a time, and putting each one back.", show="BOOTSTRAP: pick at random, put it back"),
                     dict(say="So a new list of fifty trades might use some trades twice, and leave others out.",
                          show="Some trades twice, some not at all"),
                     dict(say="That means the number of winners changes from list to list. Some lists get lucky, some "
                              "unlucky.", show="The number of winners changes"),
                     dict(say="Repeat it thousands of times, and you see how much the total result itself could vary, "
                              "just from luck.", show="Shows how much the TOTAL could vary"),
                     dict(say="It's a bit like the confidence intervals from the sample size lesson, but done by "
                              "simulation instead of a formula.", show="Like a confidence interval, by simulation"),
                 ]),
            dict(id="bootres", chapter="Bootstrap results", kind="compare", fixed=True,
                 heading="Simulated: 10,000 bootstrap lists of 50", cols=["", "Total result", "Max drawdown"],
                 rows=[["Original backtest", "+10R", "5R"], ["Middle list (median)", "+10R", "7R"],
                       ["Bad case (worst 5%)", "\u22128R or worse", "15R or more"],
                       ["Good case (best 5%)", "+28R or better", ""],
                       ["Lists that lost money", "About 16 in 100", ""]],
                 segs=[
                     dict(rows=0, say="Here are the results of ten thousand bootstrap lists, each with fifty trades, from "
                                      "the same fixed seed. Simulated and rounded."),
                     dict(rows=1, say="The original backtest made plus ten R, with a five R drawdown."),
                     dict(rows=2, say="The median list also made plus ten R, with a seven R drawdown."),
                     dict(rows=3, say="But the worst five percent of lists made minus eight R or worse, with drawdowns of "
                                      "fifteen R or more."),
                     dict(rows=4, say="The best five percent made plus twenty eight R or better."),
                     dict(rows=5, say="And about sixteen lists in a hundred lost money overall. Even if the true edge "
                                      "were plus zero point two R, a run of only fifty trades could still end in a loss."),
                     dict(rows=5, say="That's not a reason to panic. It's a reason to size small, and to keep collecting "
                                      "trades."),
                 ]),
            dict(id="vs", chapter="Shuffle vs bootstrap", kind="compare", heading="Shuffle vs bootstrap",
                 cols=["", "Shuffle", "Bootstrap"],
                 rows=[["What changes", "Only the order", "Which trades, and the order"],
                       ["Final total", "Always the same", "Changes from list to list"],
                       ["Best for", "How deep drawdowns could get", "How uncertain the result is"],
                       ["Both assume", "Trades are independent", "The past list is typical"]],
                 segs=[
                     dict(rows=0, say="Here are the two methods side by side."),
                     dict(rows=1, say="A shuffle only changes the order. A bootstrap changes which trades appear, and "
                                      "their order."),
                     dict(rows=2, say="So with a shuffle, the final total never changes. With a bootstrap, it changes "
                                      "every time."),
                     dict(rows=3, say="A shuffle is best for asking how deep drawdowns and losing streaks could get. A "
                                      "bootstrap is best for asking how uncertain the whole result is."),
                     dict(rows=4, say="And both make assumptions. They treat each trade as independent of the last, and "
                                      "they assume your list of past trades is a fair picture of the future."),
                 ]),
            dict(id="limits", chapter="The limits", kind="cards", heading="The limits", segs=[
                dict(say="These tools are powerful, but they can't do magic.", show=None),
                dict(say="They only reuse your own trades. If something worse than anything in your test happens, "
                         "like a sudden market shock, the simulation won't show it.", show="They only reuse your trades"),
                dict(say="They assume trades are independent. In real markets, losses often cluster, for example in "
                         "a market phase that doesn't suit the strategy.", show="Real losses can cluster"),
                dict(say="A biased or overfit backtest gives biased simulations. Shuffling a flawed list doesn't fix "
                         "it.", show="Flawed list in, flawed results out"),
                dict(say="Costs and slippage must already be in each trade's result.", show="Costs must be included"),
                dict(say="And like everything in testing, it's a range from the past, not a forecast. Treat the bad "
                         "case as a floor for your planning, not a limit.", show="A planning range, not a forecast"),
            ]),
            dict(id="routine", chapter="A practice routine", kind="flow", heading="Stress-test your trade list",
                 nodes=[("Export", "Trades in R"), ("Shuffle", "10,000 orders"), ("Bootstrap", "10,000 lists"),
                        ("Read", "Median, worst 5%"), ("Plan", "Size and limits")],
                 segs=[
                     dict(upto=0, say="Here's a routine. First, export your trades from a backtest or a demo account, in "
                                      "R, after costs."),
                     dict(upto=1, say="Second, run a shuffle, thousands of times, and record the drawdowns and losing "
                                      "streaks."),
                     dict(upto=2, say="Third, run a bootstrap, and record the totals and drawdowns."),
                     dict(upto=3, say="Fourth, read the median and the worst five percent. Not just the average."),
                     dict(upto=4, say="Fifth, plan with them. Choose your risk per trade so the bad-case drawdown is one "
                                      "you could live through, and set your drawdown limits."),
                     dict(upto=4, note="Export \u2192 shuffle \u2192 bootstrap \u2192 read \u2192 plan.",
                          say="When a long losing streak does come, you'll recognise it as something your plan expected, "
                              "which makes it much easier to stick to your rules."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You shuffle the order of your 50 trades. What happens to the final total?",
                          options=["It stays the same", "It goes up", "It changes every time"], answer=0,
                          tag="SHUFFLING"),
                     dict(text="Bad-case drawdown is 12R. Your limit is a 6% drawdown. Risk per trade?",
                          options=["About 2%", "About 0.5%", "About 6%"], answer=1, tag="SIZING"),
                     dict(text="Which method picks trades at random and puts each one back?",
                          options=["Shuffling", "Bootstrap resampling", "Walk-forward"], answer=1, tag="WHICH METHOD?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You shuffle the order of your fifty trades. What happens to the "
                             "final total? A, it stays the same. B, it goes up. Or C, it changes every time.",
                          "The answer is A, it stays the same.",
                          "A shuffle uses every trade exactly once, so the total can't change. Only the path, the "
                          "drawdowns and the streaks change.") +
                       _q(1, "Question two. Your bad-case drawdown is twelve R, and the most you can accept is a six "
                             "percent drawdown. Roughly what risk per trade fits? A, about two percent. B, about half a "
                             "percent. Or C, about six percent.",
                          "The answer is B, about half a percent.",
                          "Six percent divided by twelve R is zero point five percent per trade, as a rough guide.") +
                       _q(2, "Question three. Which method builds a new list by picking trades at random, and putting "
                             "each one back? A, shuffling. B, bootstrap resampling. Or C, walk-forward testing.",
                          "The answer is B, bootstrap resampling.",
                          "Because each trade goes back, some appear twice and some not at all, so the total result "
                          "changes from list to list.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Your backtest is only one order of your trades. Its drawdown may be a lucky one.",
                     show="A backtest = one order of many"),
                dict(say="A Monte Carlo shuffle reorders the trades thousands of times, to show a range of drawdowns "
                         "and losing streaks.", show="Shuffle: a range of drawdowns"),
                dict(say="Plan your risk per trade around a bad-case drawdown, not the backtest's.",
                     show="Size for the bad case"),
                dict(say="Bootstrap resampling picks trades with replacement, to show how uncertain the total is.",
                     show="Bootstrap: how uncertain the total is"),
                dict(say="Both only reuse your past trades. They're a planning range, not a forecast.",
                     show="A planning range, not a forecast"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at market regimes and parameter sensitivity: how a "
                         "strategy behaves in trends and ranges, and whether its settings are robust or just lucky.",
                     show="Next: Market Regimes and Parameter Sensitivity"),
                dict(say="All the backtesting lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-21
    "c21_regimes_parameter_sensitivity": dict(
        code="C-21", track="C", topics=[451, 452], playlist=PRO_LAB,
        title="Market Regimes and Parameter Sensitivity",
        titles=["Market Regimes and Parameter Sensitivity: Is Your Strategy Robust or Just Lucky?",
                "Trend vs Range, High vs Low Volatility: Testing a Strategy by Market Regime (Pro Lab 7)",
                "Parameter Plateaus vs Lucky Spikes: How to Choose Robust Strategy Settings"],
        thumb=("REGIMES", "& ROBUST", "SETTINGS"), thumb_tag="PRO LAB 7",
        thumb_setup="chop_filter", panel_tag="PRO LAB\nlesson 7",
        level="Pro Lab: Backtesting & Algo - lesson 7", seo_setup="chop_filter",
        extra_tags=["market regimes trading", "trend vs range market", "volatility regime", "parameter sensitivity",
                    "robust trading strategy", "parameter optimization trading", "overfitting parameters",
                    "backtest robustness", "regime filter"],
        hashtags=["#backtesting", "#algotrading", "#tradingstrategy", "#marketregimes"],
        summary=("Lesson 7 of the Pro Lab: Backtesting & Algo playlist. Learn what market regimes are - trending "
                 "or ranging, high or low volatility - and how to split example backtest trades by regime to see "
                 "where a strategy works and where it struggles. Then test parameter sensitivity with a grid of "
                 "settings, and learn to tell a robust plateau from a lucky spike. Example numbers only, not "
                 "financial advice. Includes a practice quiz."),
        objectives=["What market regimes are: trend, range, volatility",
                    "How to label regimes without looking ahead",
                    "Splitting example trades by regime",
                    "The risks of adding a regime filter",
                    "Parameter sensitivity: plateaus vs spikes",
                    "Choosing settings, a routine, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="Same rules, two kinds of market", noise=0.02,
                 path=[[0, 0.20], [3, 0.30], [5, 0.27], [8, 0.40], [10, 0.36], [13, 0.50], [15, 0.46], [18, 0.60],
                       [20, 0.56], [22, 0.64], [24, 0.54], [26, 0.63], [28, 0.53], [30, 0.635], [32, 0.54],
                       [34, 0.63], [36, 0.55], [38, 0.60]],
                 marks=[dict(kind="text", x=11, y=0.14, text="TREND: rules work well", color="up", size=22, phase=1),
                        dict(kind="seg", x0=20.5, y0=0.12, x1=20.5, y1=0.74, color="accent", phase=2),
                        dict(kind="zone", y0=0.53, y1=0.645, x0=21, x1=38, color="muted", phase=2),
                        dict(kind="text", x=29.5, y=0.44, text="RANGE: rules struggle", color="down", size=22,
                             phase=2)],
                 segs=[
                     dict(upto=21, phase=1, say="This is an illustrative example chart. For a while, price trends "
                                                "steadily up. A trend-following strategy loves this. Its trades keep "
                                                "working."),
                     dict(upto=39, phase=2, say="Then the market changes character. Price goes sideways, in a choppy "
                                                "range. The same rules now keep getting stopped out."),
                     dict(upto=39, phase=2, say="Same rules, same trader. Different market. Each of these phases is "
                                                "called a market regime."),
                     dict(upto=39, phase=2, say="In this lesson, you'll learn to test a strategy regime by regime, and "
                                                "to check whether its settings are robust, or just one lucky number."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what market regimes are: trending or ranging, high or low volatility.",
                     show="Regimes: trend, range, volatility"),
                dict(say="Then how to label regimes honestly, without looking into the future.",
                     show="Labelling regimes without looking ahead"),
                dict(say="Next, splitting example trades by regime, and the risks of adding a filter.",
                     show="Results by regime, and filter risks"),
                dict(say="Then parameter sensitivity: a grid of settings, and plateaus versus spikes.",
                     show="Parameter sensitivity: plateau vs spike"),
                dict(say="Finally, how to choose settings, common mistakes, a routine, and a quiz.",
                     show="Choosing settings, a routine, and a quiz"),
            ]),
            dict(id="regime", chapter="What is a regime?", kind="cards", heading="What is a market regime?", segs=[
                dict(say="Let's start with the word regime.", show=None),
                dict(say="A market regime is the way a market is behaving over a stretch of time. Its character, if "
                         "you like.", show="REGIME: how the market is behaving"),
                dict(say="One common split is trend versus range. In a trend, price keeps moving in one direction. In "
                         "a range, it moves sideways between levels.", show="Trend vs range"),
                dict(say="Another is high versus low volatility. Volatility means how big the price moves are. High "
                         "volatility means big candles and fast moves.", show="High vs low volatility"),
                dict(say="Regimes can last days, weeks or months, and they change without warning.",
                     show="Regimes change without warning"),
                dict(say="Most strategies suit some regimes better than others. That's normal. The goal is to know "
                         "where yours works, and where it struggles.", show="Know where yours works, and struggles"),
            ]),
            dict(id="label", chapter="Labelling regimes", kind="compare", heading="Two simple ways to label regimes",
                 cols=["", "Trend vs range", "High vs low volatility"],
                 rows=[["The question", "Is price going somewhere?", "How big are the moves?"],
                       ["Example rule", "Price above a rising average", "Average range above its usual level"],
                       ["Common tool", "A moving average's slope", "ATR: the average true range"],
                       ["Must use", "Only data known at the time", "Only data known at the time"]],
                 segs=[
                     dict(rows=0, say="To test by regime, you first need a clear rule that labels each trade. Here are two "
                                      "simple examples."),
                     dict(rows=1, say="For trend versus range, the question is: is price actually going somewhere? For "
                                      "volatility: how big are the moves right now?"),
                     dict(rows=2, say="An example trend rule: price is above a moving average that is rising. An example "
                                      "volatility rule: the average candle range is above its usual level."),
                     dict(rows=3, say="A common volatility tool is the ATR, the average true range. It's the average size "
                                      "of recent candles, including any gaps."),
                     dict(rows=4, say="And the most important rule of all: the label must only use data known when the "
                                      "trade was taken. Calling it a trend because price went up afterwards is "
                                      "look-ahead bias."),
                 ]),
            dict(id="bytrend", chapter="Results: trend vs range", kind="compare", fixed=True,
                 heading="Example: 70 trades, split by trend", cols=["Regime", "Trades", "Result"],
                 rows=[["Trending", "40", "+0.35R per trade = +14R"], ["Ranging", "30", "\u22120.15R per trade = \u22124.5R"],
                       ["All trades", "70", "+9.5R = about +0.14R per trade"]],
                 segs=[
                     dict(rows=0, say="Now split an example backtest by regime. Seventy trades in total. Example numbers "
                                      "only."),
                     dict(rows=1, say="Forty trades were taken while the market was trending. They made plus zero point "
                                      "three five R per trade, plus fourteen R in total."),
                     dict(rows=2, say="Thirty trades were taken in ranges. They lost zero point one five R per trade, "
                                      "minus four and a half R in total."),
                     dict(rows=3, say="All together: plus nine and a half R over seventy trades, about plus zero point "
                                      "one four R per trade."),
                     dict(rows=3, say="The overall number hides two very different stories. This strategy seems to earn "
                                      "its money in trends, and give some back in ranges."),
                 ]),
            dict(id="byvol", chapter="Results: volatility", kind="compare", fixed=True,
                 heading="The same 70 trades, split by volatility", cols=["Regime", "Trades", "Result"],
                 rows=[["High volatility", "25", "+0.30R per trade = +7.5R"],
                       ["Low volatility", "45", "+2R = about +0.04R per trade"],
                       ["All trades", "70", "+9.5R = about +0.14R per trade"]],
                 segs=[
                     dict(rows=0, say="You can split the same seventy trades a different way, by volatility."),
                     dict(rows=1, say="Twenty five trades came in high volatility. They made plus zero point three R per "
                                      "trade, plus seven and a half R."),
                     dict(rows=2, say="Forty five trades came in low volatility. Together they made only plus two R, about "
                                      "plus zero point zero four R per trade."),
                     dict(rows=3, say="The total is the same plus nine and a half R. But now you know that quiet markets "
                                      "added very little, and after a bit more cost, they might add nothing."),
                     dict(rows=3, say="This is useful information, even if you change nothing. You'll know what kind of "
                                      "market to expect a flat or losing stretch in."),
                 ]),
            dict(id="isreal", chapter="Is the difference real?", kind="compare", fixed=True,
                 heading="Example: the 30 range trades", cols=["", "Example numbers"],
                 rows=[["Average result", "\u22120.15R per trade"], ["Spread of results", "About 1.35R"],
                       ["\u00b1 margin (1.96 \u00d7 spread \u00f7 \u221a30)", "About \u00b10.48R"],
                       ["Approximate 95% range", "\u22120.63R to +0.33R"], ["What it means", "Can't tell it from luck yet"]],
                 segs=[
                     dict(rows=0, say="Before you act on a split, check the sample size. Let's put a range around the "
                                      "thirty range trades. Assume they used two R targets and one R stops."),
                     dict(rows=1, say="Their average was minus zero point one five R per trade."),
                     dict(rows=2, say="With those wins and losses, the spread of results is about one point three five R."),
                     dict(rows=3, say="One point nine six times the spread, divided by the square root of thirty, gives a "
                                      "margin of about zero point four eight R."),
                     dict(rows=4, say="So the approximate range runs from about minus zero point six three R to plus zero "
                                      "point three three R. It's an approximation, but it's very wide."),
                     dict(rows=5, say="Thirty trades can't separate a real weakness in ranges from bad luck. Splitting your "
                                      "data makes each piece smaller, so each piece is less certain."),
                 ]),
            dict(id="filters", chapter="Careful with filters", kind="cards", fixed=True, heading="Careful with regime filters",
                 segs=[
                     dict(say="It's tempting to add a filter: only trade in trends. In the example, that's forty trades "
                              "at plus zero point three five R.", show=None),
                     dict(say="But you chose that filter after seeing the results. That's exactly how overfitting "
                              "starts. It needs testing on data it hasn't seen.", show="Chosen after seeing results = risky"),
                     dict(say="Your regime rule must work in real time. Many regimes are only obvious afterwards, and by "
                              "the time a trend is clear, much of it may be over.", show="Regimes are clearer afterwards"),
                     dict(say="A filter also cuts the number of trades, so the result becomes less certain.",
                          show="Fewer trades = less certainty"),
                     dict(say="Keep filters few and simple. And check the filtered rules out-of-sample, or with a "
                              "walk-forward test, as in the earlier testing lessons.", show="Few, simple, tested out-of-sample"),
                     dict(say="Sometimes the best answer isn't a filter, but lower size or just accepting a weaker "
                              "stretch as normal.", show="Or: accept weak stretches as normal"),
                 ]),
            dict(id="params", chapter="Parameter sensitivity", kind="cards", heading="What is parameter sensitivity?",
                 segs=[
                     dict(say="Now the second topic: parameter sensitivity.", show=None),
                     dict(say="Parameters are the settings in your rules. For example, a moving average length of thirty, "
                              "or a stop one and a half times the ATR away.", show="PARAMETERS: the settings in your rules"),
                     dict(say="Parameter sensitivity means how much the results change when you change a setting a "
                              "little.", show="SENSITIVITY: results vs small changes"),
                     dict(say="If small changes barely matter, the strategy is robust. The idea itself seems to carry the "
                              "edge.", show="Small changes barely matter = robust"),
                     dict(say="If small changes wreck the results, the good result probably came from fitting one lucky "
                              "number to the past.", show="Small changes wreck it = fragile"),
                     dict(say="The way to check is a grid: test a range of settings around your choice, and look at all "
                              "the results together.", show="Check with a grid of settings"),
                 ]),
            dict(id="plateau", chapter="A plateau of settings", kind="compare", fixed=True,
                 heading="Example grid A: result per trade", cols=["Stop size", "MA 20", "MA 30", "MA 40"],
                 rows=[["1.0\u00d7 ATR", "+0.06R", "+0.09R", "+0.07R"], ["1.5\u00d7 ATR", "+0.10R", "+0.13R", "+0.11R"],
                       ["2.0\u00d7 ATR", "+0.09R", "+0.12R", "+0.10R"], ["2.5\u00d7 ATR", "+0.05R", "+0.08R", "+0.06R"],
                       ["8 neighbours of 1.5\u00d7 / MA 30", "", "Average about +0.09R", ""]],
                 segs=[
                     dict(rows=0, say="Here's an example grid. Two settings: the moving average length across the top, and "
                                      "the stop size down the side. Each cell is the result per trade. Example numbers."),
                     dict(rows=1, say="With the tightest stop, one times the ATR, the results are plus zero point zero six "
                                      "to plus zero point zero nine R."),
                     dict(rows=2, say="With one and a half times the ATR, plus zero point one to plus zero point one three R. "
                                      "The best cell is here, with a moving average of thirty."),
                     dict(rows=3, say="With two times the ATR, plus zero point zero nine to plus zero point one two R."),
                     dict(rows=4, say="And with two and a half times, plus zero point zero five to plus zero point zero "
                                      "eight R."),
                     dict(rows=5, say="The eight cells around the best one average about plus zero point zero nine R. "
                                      "Every setting nearby is positive, and they change smoothly. That's a plateau."),
                 ]),
            dict(id="spike", chapter="A lucky spike", kind="compare", fixed=True,
                 heading="Example grid B: result per trade", cols=["Stop size", "MA 20", "MA 30", "MA 40"],
                 rows=[["1.0\u00d7 ATR", "\u22120.04R", "+0.02R", "\u22120.06R"],
                       ["1.5\u00d7 ATR", "+0.01R", "+0.45R", "\u22120.03R"],
                       ["2.0\u00d7 ATR", "\u22120.05R", "+0.03R", "\u22120.02R"],
                       ["2.5\u00d7 ATR", "\u22120.06R", "\u22120.01R", "\u22120.04R"],
                       ["8 neighbours of 1.5\u00d7 / MA 30", "", "Average about \u22120.02R", ""]],
                 segs=[
                     dict(rows=0, say="Now a different strategy, with the same kind of grid. Example numbers again."),
                     dict(rows=1, say="With the tightest stop, the results hover around zero, from minus zero point zero "
                                      "six to plus zero point zero two R."),
                     dict(rows=2, say="Then, with one and a half times the ATR and a moving average of thirty, a stunning "
                                      "plus zero point four five R per trade."),
                     dict(rows=3, say="But just one step away, the results fall back to around zero again."),
                     dict(rows=4, say="The bottom row is mostly small losses too."),
                     dict(rows=5, say="The eight neighbours of the best cell average about minus zero point zero two R. One "
                                      "brilliant cell, surrounded by nothing. That's a spike, and it's much more likely to "
                                      "be luck than a real edge."),
                 ]),
            dict(id="shape", chapter="Plateau or spike?", kind="pattern", style="line", noise=0.0,
                 heading="Results across one setting (example)",
                 path=[[0, 0.30], [3, 0.33], [6, 0.42], [9, 0.53], [12, 0.57], [15, 0.58], [18, 0.56], [21, 0.50],
                       [24, 0.36], [27, 0.30], [29, 0.31], [30, 0.74], [31, 0.31], [34, 0.29], [37, 0.30]],
                 marks=[dict(kind="hline", y=0.30, label="BREAK-EVEN", color="stop", dashed=True, phase=1),
                        dict(kind="text", x=14, y=0.66, text="PLATEAU: many good settings", color="up", size=22,
                             phase=2),
                        dict(kind="point", at=30, where="high", label="SPIKE: one lucky setting", color="accent",
                             phase=3)],
                 segs=[
                     dict(upto=38, phase=1, say="Here's the same idea as a picture. This line is an illustrative "
                                                "example: the test result for each value of one setting, from low on the "
                                                "left to high on the right."),
                     dict(upto=38, phase=2, say="On the left is a plateau. A wide hill of good results. Even if the "
                                                "market shifts a little, a setting near the middle has room to be wrong."),
                     dict(upto=38, phase=3, say="On the right is a spike. One setting looks brilliant, and its neighbours "
                                                "do nothing. A tiny change in the market could knock you off it."),
                     dict(upto=38, phase=3, say="The spike is higher, and it's very tempting. But the plateau is what you "
                                                "want to trade."),
                 ]),
            dict(id="choose", chapter="Choosing settings", kind="cards", heading="Choosing settings", segs=[
                dict(say="So how do you choose settings? Here are some guidelines.", show=None),
                dict(say="Pick a setting from the middle of a plateau, not the single best cell. In grid A, that "
                         "happens to be the same place.", show="The middle of a plateau, not the peak"),
                dict(say="Expect the future to be weaker than the best test result. The best cell always includes "
                         "some luck.", show="Expect less than the best cell"),
                dict(say="Use as few parameters as you can. Every extra setting is another chance to fit the past.",
                     show="Fewer parameters"),
                dict(say="Prefer simple, sensible values, and check that the plateau also shows up in other markets "
                         "and other regimes.", show="Check other markets and regimes"),
                dict(say="And then confirm on unseen data, out-of-sample or walk-forward, before any real money.",
                     show="Confirm on unseen data"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes with regimes and settings.", show=None),
                dict(say="One: labelling regimes with hindsight, using information that wasn't known at the time.",
                     show="1. Labelling regimes with hindsight"),
                dict(say="Two: adding a new filter for every losing stretch, until the backtest looks perfect.",
                     show="2. A filter for every bad stretch"),
                dict(say="Three: splitting the data so finely that each piece has only a handful of trades.",
                     show="3. Splitting into tiny samples"),
                dict(say="Four: choosing the single best cell of a grid, and expecting that result live.",
                     show="4. Trading the best cell"),
                dict(say="Five: dropping a strategy the moment it hits a regime it was never built for, when that "
                         "weak stretch was expected.", show="5. Quitting in an expected weak regime"),
            ]),
            dict(id="routine", chapter="A robustness routine", kind="flow", heading="A robustness routine",
                 nodes=[("Label", "Regimes, in real time"), ("Split", "Results by regime"), ("Grid", "Nearby settings"),
                        ("Plateau?", "Pick the middle"), ("Unseen", "Re-test on new data")],
                 segs=[
                     dict(upto=0, say="Here's a routine for any strategy you test. First, write a simple regime rule that "
                                      "only uses data known at the time."),
                     dict(upto=1, say="Second, split your test results by regime, and check the sample size of each part."),
                     dict(upto=2, say="Third, run a grid of settings around your choice."),
                     dict(upto=3, say="Fourth, look for a plateau, and pick a setting from its middle. If there's only a "
                                      "spike, be very suspicious."),
                     dict(upto=4, say="Fifth, re-test the final rules on unseen data, then forward test them on demo."),
                     dict(upto=4, note="Label \u2192 split \u2192 grid \u2192 plateau \u2192 unseen data.",
                          say="None of this makes a strategy work every time. It helps you understand when it should "
                              "struggle, and whether its edge is likely to be real."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="40 trend trades at +0.35R and 30 range trades at \u22120.15R. Total?",
                          options=["+9.5R", "+14R", "+0.2R"], answer=0, tag="BY REGIME"),
                     dict(text="One setting shows +0.45R, but its neighbours are all near zero. This is...",
                          options=["A robust plateau", "A likely lucky spike", "A trend regime"], answer=1,
                          tag="PLATEAU OR SPIKE?"),
                     dict(text="You call a period a 'trend' because price rose afterwards. Problem?",
                          options=["Look-ahead bias", "Too many trades", "No problem"], answer=0, tag="THE PROBLEM"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Forty trend trades made plus zero point three five R each, and "
                             "thirty range trades lost zero point one five R each. What's the total? A, plus nine and a "
                             "half R. B, plus fourteen R. Or C, plus zero point two R.",
                          "The answer is A, plus nine and a half R.",
                          "Forty times zero point three five is plus fourteen R. Thirty times minus zero point one five "
                          "is minus four and a half R. Together, plus nine and a half R.") +
                       _q(1, "Question two. One setting shows plus zero point four five R per trade, but all its "
                             "neighbours are near zero. What is this? A, a robust plateau. B, a likely lucky spike. Or "
                             "C, a trend regime.",
                          "The answer is B, a likely lucky spike.",
                          "When only one exact setting works, the result is fragile, and much more likely to be luck "
                          "fitted to the past.") +
                       _q(2, "Question three. You label a period as a trend because price went up afterwards. What's the "
                             "problem? A, look-ahead bias. B, too many trades. Or C, there's no problem.",
                          "The answer is A, look-ahead bias.",
                          "A regime label must only use data known when the trade was taken. Using what happened later "
                          "makes the test look better than real trading could be.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A market regime is how the market is behaving: trending or ranging, high or low volatility.",
                     show="Regimes: trend, range, volatility"),
                dict(say="Split your results by regime to see where a strategy works, and where it struggles.",
                     show="Split results by regime"),
                dict(say="Label regimes only with data known at the time, and check the sample size of each part.",
                     show="No hindsight, enough trades per part"),
                dict(say="Test a grid of settings. Prefer a plateau of good results over a single lucky spike.",
                     show="Plateaus over spikes"),
                dict(say="Pick from the middle of a plateau, expect less than the best cell, and confirm on unseen "
                         "data.", show="Middle of the plateau, then unseen data"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at backtest biases: overfitting, look-ahead, "
                         "repainting and more, and how each one makes a test look better than reality.",
                     show="Next: Backtest Biases"),
                dict(say="All the backtesting lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
}
