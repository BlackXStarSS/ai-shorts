"""lessons_part_c5.py - C-22, C-23, C-24, C-25 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

PRO_LAB = "Pro Lab: Backtesting & Algo"

LESSONS = {
    # ------------------------------------------------------------------ C-22
    "c22_backtest_biases": dict(
        code="C-22", track="C", topics=[453, 454, 455, 456, 457], playlist=PRO_LAB,
        title="Backtest Biases: Overfitting, Lookahead, Repainting and More",
        titles=["Backtest Biases Explained: Overfitting, Lookahead, Repainting, Survivorship and Data Leakage",
                "Why Your Backtest Lies: 5 Backtesting Biases and How to Prevent Them",
                "Lookahead Bias and Repainting Indicators Explained Simply (Pro Lab 8)"],
        thumb=("WHY YOUR", "BACKTEST", "LIES"), thumb_tag="PRO LAB 8",
        thumb_setup="fakeout", panel_tag="PRO LAB\nlesson 8",
        level="Pro Lab: Backtesting & Algo - lesson 8", seo_setup=None,
        extra_tags=["backtest bias", "lookahead bias", "repainting indicator", "survivorship bias",
                    "data leakage backtest", "overfitting trading strategy", "backtesting mistakes",
                    "curve fitting", "how to backtest properly"],
        hashtags=["#backtesting", "#algotrading", "#tradingstrategy", "#quanttrading"],
        summary=("Lesson 8 of the Pro Lab: Backtesting & Algo playlist. Learn the five biases that make backtests "
                 "look better than real trading: overfitting, lookahead bias, repainting indicators, survivorship "
                 "bias and data leakage. Each one comes with a small example and a simple way to prevent it, plus a "
                 "bias checklist and a practice quiz. Example numbers and illustrative charts only, not financial "
                 "advice."),
        objectives=["What a backtest bias is, and why it flatters results",
                    "Overfitting: rules fitted to 50 past trades",
                    "Lookahead bias: using information you didn't have yet",
                    "Repainting indicators and survivorship bias",
                    "Data leakage, and a few more biases to know",
                    "A bias checklist, and a practice quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="An example backtest trade", noise=0.02,
                 path=[[0, 0.30], [5, 0.42], [8, 0.38], [13, 0.55], [16, 0.50], [21, 0.72], [24, 0.60], [27, 0.64],
                       [31, 0.45], [34, 0.50], [37, 0.36]],
                 marks=[dict(kind="point", at=21, where="high", label="backtest sells here", phase=2),
                        dict(kind="text", x=30, y=0.80, text="too perfect?", color="down", size=24, phase=3)],
                 segs=[
                     dict(upto=22, phase=1, say="Here's an illustrative example chart. Price climbs, and climbs, and "
                                                "then puts in a top."),
                     dict(upto=38, phase=2, say="Now imagine a backtest that sold short at that exact top. And not "
                                                "just once. It does it again and again, on chart after chart."),
                     dict(upto=38, phase=3, say="That isn't skill. Most of the time, it's a bias: a mistake in how "
                                                "the test was built, which lets it see things a real trader couldn't."),
                     dict(upto=38, phase=3, say="In this lesson, you'll learn the five biggest backtest biases, each "
                                                "with a small example, and how to prevent every one of them."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a backtest bias is, and why it nearly always makes results look better.",
                     show="What a backtest bias is"),
                dict(say="Then overfitting, with an example of rules fitted to fifty past trades.",
                     show="Overfitting: rules fitted to 50 trades"),
                dict(say="Next, lookahead bias, and repainting indicators, two ways a test peeks at the future.",
                     show="Lookahead bias and repainting"),
                dict(say="Then survivorship bias in stock lists, and data leakage.",
                     show="Survivorship bias and data leakage"),
                dict(say="Finally, a few more biases, a checklist to catch them, and a quiz.",
                     show="A bias checklist, and a quiz"),
            ]),
            dict(id="whatis", chapter="What is a backtest bias?", kind="cards", heading="What is a backtest bias?",
                 segs=[
                     dict(say="Let's start with the basic idea.", show=None),
                     dict(say="A backtest runs your trading rules on past data, to see how they would have done. A "
                              "bias is anything that makes that test different from real trading.",
                          show="BIAS: test differs from real trading"),
                     dict(say="Here's the key point. Biases almost never make results look worse. They make them "
                              "look better, because they quietly remove losses or add knowledge.",
                          show="Biases nearly always flatter results"),
                     dict(say="So a biased backtest is dangerous. It gives you confidence, and maybe a bigger "
                              "position size, for an edge that may not exist.", show="False confidence, real risk"),
                     dict(say="The good news is that most biases have simple fixes, once you know what to look for.",
                          show="Most have simple fixes"),
                     dict(say="We'll go through five of them: overfitting, lookahead, repainting, survivorship and "
                              "data leakage.", show="5 biases, one by one"),
                 ]),
            dict(id="overfit", chapter="Bias 1: Overfitting", kind="cards", heading="Bias 1: Overfitting", segs=[
                dict(say="Bias number one is overfitting, also called curve fitting.", show=None),
                dict(say="Overfitting means shaping your rules so closely to past data that they fit its random "
                         "noise, not a real, repeating pattern.", show="Rules fitted to noise, not a pattern"),
                dict(say="It usually happens one small step at a time. You look at the losing trades, and add a "
                         "filter that would have skipped them.", show="Add a filter to skip each old loss"),
                dict(say="Skip Tuesdays. Skip trades after a big candle. Skip anything before ten in the morning. "
                         "Each filter has a story, and each one makes the past look better.",
                     show="Every filter has a story"),
                dict(say="But those filters only know the past losers. They have no reason to skip future losers.",
                     show="Filters only know the old losers"),
            ]),
            dict(id="overfitnum", chapter="Fitted to 50 trades", kind="compare", fixed=True,
                 heading="Example: rules fitted to 50 trades", cols=["", "Trades", "Result"],
                 rows=[["Simple rule, past data", "50: 20 wins, 30 losses", "+10R = +0.20R per trade"],
                       ["Plus 5 filters, same data", "30: 20 wins, 10 losses", "+30R = +1.00R per trade"],
                       ["Filtered rule, new data", "40: 14 wins, 26 losses", "+2R = +0.05R per trade"]],
                 segs=[
                     dict(rows=0, say="Here's an example with example numbers. Every win makes plus two R, and every "
                                      "loss costs one R."),
                     dict(rows=1, say="A simple rule takes fifty trades on past data: twenty wins and thirty losses. "
                                      "Twenty times two, minus thirty, is plus ten R. That's plus zero point two R per "
                                      "trade."),
                     dict(rows=2, say="Now you add five filters, each picked to remove past losing trades. Twenty "
                                      "losers vanish. Thirty trades are left: twenty wins and ten losses, plus thirty "
                                      "R. That's plus one R per trade. It looks five times better."),
                     dict(rows=3, say="Then the filtered rule meets new data. Forty trades: fourteen wins and twenty "
                                      "six losses. Twenty eight minus twenty six is plus two R, only plus zero point "
                                      "zero five R per trade."),
                     dict(rows=3, say="The filters didn't find an edge. They memorised fifty old trades. On new data, "
                                      "the result fell back, even below the simple rule."),
                     dict(rows=3, say="How to prevent it: keep your rules simple, with few settings, and always check "
                                      "them on data you didn't use to build them, like an out-of-sample test."),
                 ]),
            dict(id="lookahead", chapter="Bias 2: Lookahead", kind="cards", heading="Bias 2: Lookahead bias", segs=[
                dict(say="Bias number two is lookahead bias.", show=None),
                dict(say="Lookahead bias means the test uses information that wasn't available yet at the moment "
                         "of the decision.", show="Using info you didn't have yet"),
                dict(say="In real life, time only moves forward. At nine thirty in the morning, you don't know "
                         "where the day will close.", show="Real life: you can't see the close at the open"),
                dict(say="But in a spreadsheet or a script, the whole day sits in one row. Open, high, low and "
                         "close are all right there, side by side.", show="Data: the whole day sits in one row"),
                dict(say="So it's very easy to write a rule that reads the close by accident, while pretending to "
                         "trade at the open.", show="Easy to read the close by accident"),
            ]),
            dict(id="candle", chapter="What you know, and when", kind="anatomy", heading="One daily candle",
                 candles=[dict(o=0.32, h=0.85, l=0.20, c=0.64, name="Today")],
                 segs=[
                     dict(upto=1, tags=["open"], say="Look at one big daily candle, an illustrative example. At the "
                                                     "moment the market opens, the only thing you know about today "
                                                     "is the open."),
                     dict(upto=1, tags=["open", "high", "low"], say="The high and the low of the day only become "
                                                                    "known as the day unfolds. You can't trade on "
                                                                    "them in advance."),
                     dict(upto=1, tags=["open", "high", "low", "close"],
                          say="And the close is the very last thing you learn. It's only final when the day is "
                              "over."),
                     dict(upto=1, tags=["open", "close", "body"],
                          say="A rule that says: if today closes above its open, buy at the open, is using the "
                              "end of the day to make a decision at the start of it."),
                 ]),
            dict(id="lookaheadnum", chapter="A lookahead example", kind="compare", fixed=True,
                 heading="Example: buy at the open if it closes up", cols=["", "In the backtest", "In real life"],
                 rows=[["Decision made at", "The open, close already seen", "The open, close unknown"],
                       ["Example: open 50.00", "Close 51.20: +1.20 a share", "Could go either way"],
                       ["Losing days", "None: they're skipped", "As many as usual"]],
                 segs=[
                     dict(rows=0, say="Here's how it plays out, with example numbers."),
                     dict(rows=1, say="The rule decides at the open. But in the backtest, the script can already see "
                                      "today's close. In real life, at the open, the close is unknown."),
                     dict(rows=2, say="Say the open is fifty dollars, and the close is fifty one dollars twenty. The "
                                      "backtest buys at fifty, and books plus one dollar twenty per share. In real "
                                      "life, you couldn't have known that day would go up."),
                     dict(rows=3, say="Worse, the backtest skips every day that closes down, so it shows almost no "
                                      "losing days. Real trading would have plenty."),
                     dict(rows=3, say="How to prevent it: only use bars that have fully closed. If the signal comes "
                                      "from today's close, the earliest entry is the next bar's open."),
                     dict(rows=3, say="And be suspicious of any test where nearly every trade wins. That's often "
                                      "the first clue of lookahead."),
                 ]),
            dict(id="repaint", chapter="Bias 3: Repainting", kind="cards", heading="Bias 3: Repainting", segs=[
                dict(say="Bias number three is repainting. It's a close cousin of lookahead.", show=None),
                dict(say="A repainting indicator is one whose past values change after the fact. What you see on "
                         "an old chart is not what it showed in real time.", show="Past signals change after the fact"),
                dict(say="Common examples: swing high and low markers that need future candles to confirm, and "
                         "zigzag lines that redraw as new prices arrive.", show="e.g. swing markers, zigzag lines"),
                dict(say="Another one: a higher-timeframe value used before that higher bar has closed. Mid-bar, "
                         "the value keeps moving.", show="e.g. higher-timeframe bar not closed yet"),
                dict(say="Some charting platforms document this, and many indicators repaint in some way. It's "
                         "not always bad, but a backtest must use what the indicator showed at the time.",
                     show="Test what it showed AT THE TIME"),
            ]),
            dict(id="repaintchart", chapter="Repainting on a chart", kind="pattern", heading="A swing-low marker",
                 noise=0.02,
                 path=[[0, 0.72], [4, 0.62], [6, 0.66], [10, 0.52], [12, 0.56], [16, 0.42], [18, 0.46], [20, 0.30],
                       [22, 0.40], [25, 0.44], [28, 0.52], [30, 0.48], [34, 0.62]],
                 marks=[dict(kind="point", at=20, where="low", label="drawn here", phase=2),
                        dict(kind="arrow", at=22, where="high", text="known here", color="accent", phase=3),
                        dict(kind="hline", y=0.40, x0=20, x1=34, label="real entry", color="entry", dashed=True,
                             phase=4)],
                 segs=[
                     dict(upto=35, phase=1, say="Here's an illustrative example. Price falls, makes a low, and turns "
                                                "back up."),
                     dict(upto=35, phase=2, say="A swing-low indicator draws its marker right on the lowest candle. "
                                                "On the finished chart, it looks like a perfect buy signal at the "
                                                "bottom."),
                     dict(upto=35, phase=3, say="But on that candle, nobody knew it was the low. The marker only "
                                                "appears two candles later, once price has already climbed away."),
                     dict(upto=35, phase=4, say="So a real trader could only buy here, higher up. A backtest that "
                                                "buys at the marker gets a price that never existed for you."),
                     dict(upto=35, phase=4, say="How to prevent it: learn when your indicator's signal is final, and "
                                                "test entries from that bar. Then watch it live on demo, and compare "
                                                "what it showed with the history."),
                 ]),
            dict(id="survivor", chapter="Bias 4: Survivorship", kind="cards", heading="Bias 4: Survivorship bias",
                 segs=[
                     dict(say="Bias number four is survivorship bias. It matters most when you test on a list of "
                              "stocks.", show=None),
                     dict(say="Survivorship bias means your test only includes the winners that survived, and "
                              "leaves out the ones that disappeared.", show="Only the survivors are in the test"),
                     dict(say="Say you take today's list of stocks in a big index, and test your strategy on them "
                              "over the last ten years.", show="Today's list, tested on the past"),
                     dict(say="That list is made of companies that did well enough to still be there. Companies "
                              "that went bankrupt, were delisted, or dropped out are missing.",
                          show="The failures are missing"),
                     dict(say="Your strategy never had to hold the losers. So the test looks better than anything "
                              "you could have done at the time.", show="Your test never met the losers"),
                 ]),
            dict(id="survivornum", chapter="A survivorship example", kind="compare", fixed=True,
                 heading="Example: 100 stocks over 10 years", cols=["", "Stocks", "Average result"],
                 rows=[["Still listed today", "90", "+60%"], ["Dropped or delisted", "10", "\u221270%"],
                       ["Test on today's list", "90 survivors only", "+60%"],
                       ["Test on the real past list", "All 100", "+47%"]],
                 segs=[
                     dict(rows=0, say="Here's an example with example numbers. Ten years ago, a list held one hundred "
                                      "stocks."),
                     dict(rows=1, say="Ninety of them are still listed today. Over the ten years, they averaged plus "
                                      "sixty percent."),
                     dict(rows=2, say="The other ten were dropped or delisted along the way. They averaged minus "
                                      "seventy percent."),
                     dict(rows=3, say="If you test on today's list, you only see the ninety survivors, and the "
                                      "result is plus sixty percent."),
                     dict(rows=4, say="On the real list from ten years ago, it's ninety times sixty, plus ten times "
                                      "minus seventy, divided by one hundred. That's plus forty seven percent. "
                                      "Thirteen points lower."),
                     dict(rows=4, say="How to prevent it: use data that includes delisted stocks, and a list of what "
                                      "was really in the index at each date. Some data providers call this "
                                      "point-in-time data."),
                 ]),
            dict(id="leak", chapter="Bias 5: Data leakage", kind="cards", heading="Bias 5: Data leakage", segs=[
                dict(say="Bias number five is data leakage. It's sneaky, because it can hide inside the setup of "
                         "the test.", show=None),
                dict(say="Data leakage means information from the test period leaks into how you built the rules, "
                         "so the test isn't really unseen.", show="Test-period info leaks into the rules"),
                dict(say="Example one: you pick a market to test because you already know it trended strongly "
                         "last year. The choice used the answer.", show="Picking a market you know went up"),
                dict(say="Example two: a setting is calculated from the whole data set, like an average range of "
                         "all ten years, and then used on year one.", show="A setting computed from ALL the data"),
                dict(say="Example three: economic data that was revised later. Your test uses the corrected "
                         "number, but traders at the time saw the first one.", show="Revised data vs what was known"),
                dict(say="How to prevent it: at every step, ask, could I have known this on that day? If not, it "
                         "doesn't belong in the test.", show="Ask: could I have known this then?"),
            ]),
            dict(id="more", chapter="More biases to know", kind="compare", heading="More biases to know",
                 cols=["Bias", "What it looks like", "Simple fix"],
                 rows=[["Data snooping", "Testing many ideas, keeping the best", "Count every test you ran"],
                       ["Optimistic fills", "No costs, perfect prices", "Add costs and slippage"],
                       ["Period bias", "Only tested in one kind of market", "Test across different years"],
                       ["Hindsight", "Adding rules after seeing the chart", "Write rules before testing"]],
                 segs=[
                     dict(rows=0, say="There are a few more biases worth knowing by name."),
                     dict(rows=1, say="Data snooping: you test lots of ideas on the same data, and keep the best one. "
                                      "Some of them will look good by luck. Keep a count of every test you ran."),
                     dict(rows=2, say="Optimistic fills: the test ignores costs, or fills you at perfect prices. "
                                      "Real trades pay commissions and slippage, so add them in."),
                     dict(rows=3, say="Period bias: the rules were only tested in one kind of market, like a strong "
                                      "uptrend. Test across different years and conditions."),
                     dict(rows=4, say="And hindsight: looking at a chart, then writing rules that fit what you just "
                                      "saw. Write your rules first, then test them."),
                 ]),
            dict(id="checklist", chapter="Your bias checklist", kind="flow", heading="A bias checklist",
                 nodes=[("Rules", "Written first"), ("Timing", "Closed bars only"), ("Data", "Point-in-time, costs"),
                        ("Unseen", "Out-of-sample check"), ("Demo", "Watch it live")],
                 segs=[
                     dict(upto=0, say="Here's a checklist to run before you trust any backtest. First, write the "
                                      "rules and settings down before you test, and keep them simple."),
                     dict(upto=1, say="Second, timing. Every decision uses only bars that had closed at that moment. "
                                      "Entries happen on the next bar."),
                     dict(upto=2, say="Third, data. Use point-in-time lists that include the losers, and include "
                                      "commissions and slippage."),
                     dict(upto=3, say="Fourth, check the finished rules on data you didn't use to build them."),
                     dict(upto=4, say="Fifth, run it on demo and compare. If live signals don't match the backtest, "
                                      "something in the test is wrong."),
                     dict(upto=4, note="Simple rules \u2192 closed bars \u2192 honest data \u2192 unseen test \u2192 demo.",
                          say="No checklist can promise a strategy will work. It just makes sure the test is "
                              "measuring the strategy, and not a mistake."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A rule buys at the open if the day closes up. What's wrong?",
                          options=["Lookahead bias", "Survivorship bias", "Nothing"], answer=0, tag="LOOKAHEAD"),
                     dict(text="90 survivors average +60%, 10 dropped stocks \u221270%. Average of all 100?",
                          options=["+60%", "+47%", "\u221210%"], answer=1, tag="SURVIVORSHIP"),
                     dict(text="A swing-low marker sits on the exact low, but appears 2 candles later. It...",
                          options=["Repaints", "Is overfit", "Has no bias"], answer=0, tag="REPAINTING"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A backtest rule buys at the open if the day closes higher. "
                             "What's wrong with it? A, lookahead bias. B, survivorship bias. Or C, nothing.",
                          "The answer is A, lookahead bias.",
                          "At the open, you can't know the close. The rule uses information from the future, so the "
                          "backtest skips losing days a real trader couldn't avoid.") +
                       _q(1, "Question two. Ninety surviving stocks average plus sixty percent. Ten dropped stocks "
                             "average minus seventy percent. What's the average of all one hundred? A, plus sixty "
                             "percent. B, plus forty seven percent. Or C, minus ten percent.",
                          "The answer is B, plus forty seven percent.",
                          "Ninety times sixty is five thousand four hundred. Ten times minus seventy is minus seven "
                          "hundred. Four thousand seven hundred, divided by one hundred, is forty seven percent.") +
                       _q(2, "Question three. A swing-low marker sits on the exact lowest candle, but it only appears "
                             "two candles later. What does it do? A, it repaints. B, it's overfit. Or C, it has no "
                             "bias.",
                          "The answer is A, it repaints.",
                          "The history shows a signal earlier than it really appeared. Test entries from the bar "
                          "where the signal became final.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Biases make a backtest look better than real trading. They hide losses or add knowledge "
                         "you didn't have.", show="Biases flatter results"),
                dict(say="Overfitting fits rules to old noise. Keep rules simple, and test on unseen data.",
                     show="Overfitting: simple rules, unseen data"),
                dict(say="Lookahead and repainting use the future. Decide only on closed bars, and test what the "
                         "indicator showed at the time.", show="Lookahead, repainting: closed bars only"),
                dict(say="Survivorship and leakage hide in the data. Use point-in-time data, and ask: could I have "
                         "known this then?", show="Survivorship, leakage: point-in-time data"),
                dict(say="A clean test is no promise of profit. But a biased one can fool you completely.",
                     show="Clean tests, honest expectations"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at modeling commissions, slippage and intrabar "
                         "fills, so your backtest pays the same costs real trades do.",
                     show="Next: Commissions, Slippage, Intrabar Fills"),
                dict(say="All the backtesting lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-23
    "c23_commissions_slippage_intrabar": dict(
        code="C-23", track="C", topics=[458, 459, 460], playlist=PRO_LAB,
        title="Modeling Commissions, Slippage and Intrabar Fills",
        titles=["How to Model Commissions and Slippage in a Backtest (and Intrabar Fill Problems)",
                "Why Trading Costs Can Turn a Winning Backtest Into a Loser: Slippage Explained",
                "Stop and Target in the Same Candle? Intrabar Fills in Backtesting (Pro Lab 12)"],
        thumb=("COSTS", "SLIPPAGE", "& FILLS"), thumb_tag="PRO LAB 12",
        thumb_setup="sweep", panel_tag="PRO LAB\nlesson 12",
        level="Pro Lab: Backtesting & Algo - lesson 12", seo_setup=None,
        extra_tags=["backtest commissions", "slippage in backtesting", "modeling slippage", "trading costs",
                    "intrabar fills", "round trip cost", "realistic backtest", "backtesting mistakes",
                    "strategy tester settings"],
        hashtags=["#backtesting", "#algotrading", "#tradingcosts", "#quanttrading"],
        summary=("Lesson 12 of the Pro Lab: Backtesting & Algo playlist. Learn how to add commissions and "
                 "slippage to a backtest, how to work out the round-trip cost of a trade, and how costs can turn "
                 "a small edge into a loss. Then see the intrabar problem: when a stop and a target sit inside "
                 "one bar, a backtester can't know which was hit first, so you learn to be conservative. Example "
                 "numbers only, not financial advice."),
        objectives=["The costs a backtest often forgets",
                    "Round-trip cost per trade, in dollars and ticks",
                    "How costs turn a small edge negative",
                    "Why small stops and targets suffer most",
                    "Intrabar ambiguity: stop and target in one bar",
                    "Conservative fill rules, a stress test, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="An example trade", noise=0.015, fixed=True,
                 path=[[0, 0.40], [4, 0.46], [7, 0.42], [11, 0.50], [14, 0.47], [16, 0.48], [20, 0.58], [23, 0.55],
                       [26, 0.64], [29, 0.60], [32, 0.66]],
                 marks=[dict(kind="hline", y=0.48, x0=16, label="entry", color="entry", phase=1),
                        dict(kind="hline", y=0.60, x0=16, label="exit", color="target", phase=1),
                        dict(kind="text", x=25, y=0.33, text="backtest: +$10", color="up", size=24, phase=2),
                        dict(kind="text", x=25, y=0.27, text="after costs: \u2212$3", color="down", size=24,
                             phase=3)],
                 segs=[
                     dict(upto=33, phase=1, say="Here's an illustrative example trade. Price breaks out, you buy, "
                                                "and you sell a little higher. A winner."),
                     dict(upto=33, phase=2, say="Your backtest says this trade made ten dollars. Example numbers."),
                     dict(upto=33, phase=3, say="But after commissions and slippage, the real trade lost three "
                                                "dollars. Repeat that two hundred times, and a winning backtest "
                                                "becomes a losing account."),
                     dict(upto=33, phase=3, say="In this lesson, you'll learn how to put real costs into a backtest, "
                                                "and how to handle bars where the test simply can't know what "
                                                "happened first."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the costs a backtest often forgets.", show="The costs a backtest forgets"),
                dict(say="Then the round-trip cost of one trade, and how costs can turn a small edge negative.",
                     show="Round-trip cost, and a small edge"),
                dict(say="Next, why strategies with small stops and targets suffer most.",
                     show="Why small stops suffer most"),
                dict(say="Then the intrabar problem: a stop and a target inside the same bar.",
                     show="Stop and target in one bar"),
                dict(say="Finally, conservative fill rules, a cost stress test, and a quiz.",
                     show="Conservative rules, a stress test, a quiz"),
            ]),
            dict(id="forgotten", chapter="Costs a test forgets", kind="cards", heading="Costs a backtest forgets",
                 segs=[
                     dict(say="Many backtests start out with zero costs. Real trading never has zero costs.",
                          show=None),
                     dict(say="Commission is the fee your broker charges, often per side. That means you pay once to "
                              "get in, and once to get out.", show="COMMISSION: often paid per side"),
                     dict(say="The spread is the gap between the buy price and the sell price. Buying at the market "
                              "means paying the higher one.", show="SPREAD: the buy-sell gap"),
                     dict(say="Slippage is the difference between the price you expected and the price you really "
                              "got, usually because price moved before your order filled.",
                          show="SLIPPAGE: expected vs real price"),
                     dict(say="Some markets add exchange fees, or a financing cost for holding overnight.",
                          show="Plus fees, overnight financing"),
                     dict(say="These change over time, and between brokers. So check your broker for current "
                              "details, and use those in your test.", show="Check your broker for current costs"),
                 ]),
            dict(id="roundtrip", chapter="Round-trip cost", kind="compare", fixed=True,
                 heading="Example: one trade's cost", cols=["Cost", "Per side", "Round trip"],
                 rows=[["Commission", "$1.50", "$3.00"], ["Slippage, 1 tick at $5", "$5.00", "$10.00"],
                       ["Total cost per trade", "$6.50", "$13.00"]],
                 segs=[
                     dict(rows=0, say="Let's work out the cost of one trade. These are example numbers for an example "
                                      "contract, where one tick, the smallest price step, is worth five dollars."),
                     dict(rows=1, say="Commission is one dollar fifty per side. In and out, the round trip is three "
                                      "dollars."),
                     dict(rows=2, say="Say you lose one tick of slippage when you enter, and one tick when you exit. "
                                      "That's five dollars per side, ten dollars round trip."),
                     dict(rows=3, say="Add them up: thirteen dollars per trade. That's what each trade must earn just "
                                      "to break even."),
                     dict(rows=3, say="Thinking in ticks helps. Here, the costs equal about two point six ticks per "
                                      "trade. Thirteen divided by five."),
                 ]),
            dict(id="slippage", chapter="Where slippage comes from", kind="cards", heading="Where slippage comes from",
                 segs=[
                     dict(say="Slippage depends a lot on the type of order.", show=None),
                     dict(say="Market orders fill at the best price available right now, which can be worse than "
                              "the last price you saw.", show="Market orders: fill at what's there"),
                     dict(say="Stop orders become market orders when they trigger. In a fast move, they can fill a "
                              "few ticks past your stop.", show="Stop orders: can fill past the stop"),
                     dict(say="Limit orders don't slip. They fill at your price or better. But they might not fill "
                              "at all.", show="Limit orders: no slip, but may not fill"),
                     dict(say="Slippage grows in fast markets, around news, in thin markets with few orders, and "
                              "with bigger order sizes.", show="Worse: news, fast or thin markets"),
                     dict(say="And when price gaps past your stop, you get the next available price, which can be "
                              "far away.", show="Gaps: the next available price"),
                 ]),
            dict(id="edge", chapter="A small edge turns negative", kind="compare", fixed=True,
                 heading="Example: costs on 200 trades", cols=["", "Per trade", "200 trades"],
                 rows=[["Before costs", "+$10", "+$2,000"], ["Costs", "\u2212$13", "\u2212$2,600"],
                       ["After costs", "\u2212$3", "\u2212$600"]],
                 segs=[
                     dict(rows=0, say="Now, let's see what costs do to a small edge. Example numbers."),
                     dict(rows=1, say="A backtest without costs shows two hundred trades, averaging plus ten dollars "
                                      "each. That's plus two thousand dollars. It looks like a working strategy."),
                     dict(rows=2, say="Now add the thirteen dollars of costs per trade. Over two hundred trades, "
                                      "that's two thousand six hundred dollars."),
                     dict(rows=3, say="After costs, each trade averages minus three dollars. The total is minus six "
                                      "hundred dollars. The same strategy, now a loser."),
                     dict(rows=3, say="Notice that the costs are bigger than the edge itself. Thirteen dollars of "
                                      "costs against ten dollars of edge. That's very common with small, frequent "
                                      "trades."),
                     dict(rows=3, say="Nothing about the entries changed. Only the costs did. That's why a backtest "
                                      "without costs can't tell you if you have an edge."),
                 ]),
            dict(id="stopsize", chapter="Small stops suffer most", kind="compare", fixed=True,
                 heading="Same $13 cost, different stop sizes", cols=["", "8-tick stop", "40-tick stop"],
                 rows=[["1R = stop distance", "8 \u00d7 $5 = $40", "40 \u00d7 $5 = $200"],
                       ["Edge before costs: +0.25R", "+$10", "+$50"],
                       ["Cost in R", "13 \u00f7 40 = 0.325R", "13 \u00f7 200 = 0.065R"],
                       ["Edge after costs", "\u22120.075R", "+0.185R"]],
                 segs=[
                     dict(rows=0, say="Costs hurt some strategies far more than others. Here are two with the same "
                                      "thirteen dollar cost per trade. Example numbers."),
                     dict(rows=1, say="One uses an eight tick stop, so one R, the amount risked, is forty dollars. "
                                      "The other uses a forty tick stop, so one R is two hundred dollars."),
                     dict(rows=2, say="Both have the same edge before costs: plus zero point two five R per trade. "
                                      "That's ten dollars for the small stop, and fifty dollars for the big one."),
                     dict(rows=3, say="Now the cost in R. Thirteen divided by forty is zero point three two five R. "
                                      "Thirteen divided by two hundred is only zero point zero six five R."),
                     dict(rows=4, say="After costs, the small-stop strategy loses zero point zero seven five R per "
                                      "trade. The big-stop one keeps plus zero point one eight five R."),
                     dict(rows=4, say="So the smaller your stops and targets, the bigger costs are compared to them. "
                                      "Very short-term trading needs especially careful cost modeling."),
                 ]),
            dict(id="model", chapter="How to model costs", kind="flow", heading="How to model costs",
                 nodes=[("Fees", "Per side, both ways"), ("Slippage", "Ticks per side"),
                        ("Stops", "Extra ticks"), ("Limits", "Trade through"), ("Compare", "Demo fills")],
                 segs=[
                     dict(upto=0, say="Here's a simple way to model costs. First, commission on every entry and every "
                                      "exit, using your broker's current rates."),
                     dict(upto=1, say="Second, slippage. Charge a fixed number of ticks per side on market orders. One "
                                      "tick is a common starting point in busy markets, but check it against real "
                                      "fills."),
                     dict(upto=2, say="Third, stop orders. Allow extra slippage on stops, because they often trigger "
                                      "in fast moves."),
                     dict(upto=3, say="Fourth, limit orders. Only count a limit fill if price traded through your "
                                      "price, not just touched it. We'll come back to that."),
                     dict(upto=4, say="Finally, compare your test with real fills from demo or small live trades, and "
                                      "adjust the numbers if reality is worse."),
                     dict(upto=4, note="Commission \u2192 slippage \u2192 extra on stops \u2192 strict limits \u2192 compare.",
                          say="When unsure, choose the higher cost. A strategy that survives pessimistic costs is "
                              "worth more than one that needs perfect fills."),
                 ]),
            dict(id="intrabar", chapter="The intrabar problem", kind="cards", heading="The intrabar problem", segs=[
                dict(say="Now the second big topic: intrabar fills.", show=None),
                dict(say="Most backtests only know four prices for each bar: the open, the high, the low and the "
                         "close.", show="A bar = open, high, low, close"),
                dict(say="They don't know the path in between. Did price go up first, or down first? The bar "
                         "doesn't say.", show="The path inside the bar is unknown"),
                dict(say="Usually that doesn't matter. But it matters a lot when your stop and your target are both "
                         "inside the same bar.", show="Matters when stop AND target are inside"),
                dict(say="Then the backtester has to guess which one was hit first. Some platforms assume a path, "
                         "like open, then the nearer extreme, then the other one.", show="The backtester has to guess"),
                dict(say="It happens most when bars are wide compared with your stop and target, like a tight "
                         "stop tested on hourly or daily bars, or around big news candles.",
                     show="Worst: wide bars, tight stops"),
                dict(say="Some can use lower-timeframe data to check. Either way, read your platform's notes, so "
                         "you know what it assumes.", show="Know what your platform assumes"),
            ]),
            dict(id="intrabarchart", chapter="Stop and target, one bar", kind="pattern",
                 heading="Stop and target in one bar", noise=0.012,
                 path=[[0, 0.45], [3, 0.52], [6, 0.47], [9, 0.55], [12, 0.49], [15, 0.54], [18, 0.47], [21, 0.52],
                       [23, 0.50], [26, 0.36], [27, 0.42], [29, 0.66], [31, 0.60], [35, 0.63]],
                 marks=[dict(kind="hline", y=0.50, x0=23, label="entry", color="entry", phase=1),
                        dict(kind="hline", y=0.40, x0=23, label="stop", color="stop", phase=1),
                        dict(kind="hline", y=0.62, x0=23, label="target", color="target", phase=1),
                        dict(kind="text", x=12, y=0.75, text="which came first?", color="accent", size=22, phase=2),
                        dict(kind="text", x=17, y=0.33, text="stop hit first", color="stop", size=22, phase=4)],
                 segs=[
                     dict(upto=36, phase=1, agg=6, say="Here's an illustrative example on a higher timeframe. You "
                                                       "buy at the close of the fourth bar, with a stop below and a "
                                                       "target above."),
                     dict(upto=36, phase=2, agg=6, say="The very next bar is huge. Its low is below your stop, and "
                                                       "its high is above your target. So which one filled?"),
                     dict(upto=36, phase=3, agg=1, say="Now look inside, at the lower-timeframe candles that made up "
                                                       "those bars. Same prices, more detail."),
                     dict(upto=36, phase=4, agg=1, say="Price dropped first and hit the stop. Only then did it rally "
                                                       "to the target. The real trade was a loss."),
                     dict(upto=36, phase=4, agg=1, say="A backtest that guessed target first would have booked a "
                                                       "win that never happened."),
                 ]),
            dict(id="conservative", chapter="Be conservative", kind="compare", fixed=True,
                 heading="Example: 100 trades, 10 unclear bars", cols=["", "Optimistic", "Conservative"],
                 rows=[["10 unclear trades count as", "Target first: +2R each", "Stop first: \u22121R each"],
                       ["Difference per unclear trade", "", "3R worse"],
                       ["Total for 100 trades", "+20R", "20 \u2212 30 = \u221210R"]],
                 segs=[
                     dict(rows=0, say="How much can this matter? Here's an example with example numbers. A backtest "
                                      "has one hundred trades, with a one R stop and a two R target."),
                     dict(rows=1, say="Ten of those trades had both the stop and the target inside one bar. The "
                                      "optimistic test counts them as wins, plus two R each. The conservative test "
                                      "counts them as losses, minus one R each."),
                     dict(rows=2, say="That's a three R difference on every unclear trade."),
                     dict(rows=3, say="The optimistic test shows plus twenty R in total. The conservative test takes "
                                      "away ten times three R, thirty R. The result is minus ten R."),
                     dict(rows=3, say="The same trades. One version looks like a winner, the other a loser. So "
                                      "assume the stop was hit first, unless lower-timeframe data proves otherwise."),
                 ]),
            dict(id="limits", chapter="Limit fills and gaps", kind="cards", heading="Limit fills and gaps", segs=[
                dict(say="Two more fill problems to watch for.", show=None),
                dict(say="First, limit orders. If price just touches your limit price, a backtest may say you were "
                         "filled. In real life, others may be ahead of you in the queue.",
                     show="A touch is not always a fill"),
                dict(say="A stricter rule: only count the fill if price traded at least one tick through your "
                         "limit.", show="Count it only if price trades through"),
                dict(say="Second, gaps. If the market opens beyond your stop, a real stop fills near the open, not "
                         "at your stop price.", show="Gap past the stop: fill near the open"),
                dict(say="A good backtest fills that stop at the open of the gap bar, with the bigger loss, just "
                         "like real life.", show="Test it with the bigger, real loss"),
            ]),
            dict(id="stress", chapter="Stress-test the costs", kind="compare", fixed=True,
                 heading="Example: a $30 edge, stressed", cols=["Costs", "After costs", "Verdict"],
                 rows=[["$13, your estimate", "+$17", "Positive"], ["$26, double", "+$4", "Thin"],
                       ["$39, triple", "\u2212$9", "Negative"]],
                 segs=[
                     dict(rows=0, say="A simple robustness check is to stress the costs. Say a strategy makes thirty "
                                      "dollars per trade before costs. Example numbers."),
                     dict(rows=1, say="With your cost estimate of thirteen dollars, it keeps plus seventeen dollars "
                                      "per trade."),
                     dict(rows=2, say="Double the costs to twenty six dollars, for a bad week of fills. It keeps only "
                                      "plus four dollars. Very thin."),
                     dict(rows=3, say="Triple them to thirty nine dollars, and it loses nine dollars per trade."),
                     dict(rows=3, say="This tells you how much room for error you have. If a small rise in costs "
                                      "wipes out the edge, the strategy is fragile, even if the first test looked "
                                      "fine."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common cost and fill mistakes.", show=None),
                dict(say="Leaving the cost settings at zero, because that's the default in many testers.",
                     show="Costs left at zero"),
                dict(say="Charging commission on only one side of the trade.", show="Commission on one side only"),
                dict(say="Using the same slippage for a quiet morning and a big news release.",
                     show="Same slippage in every market"),
                dict(say="Letting the tester pick the best case when a stop and target sit in one bar.",
                     show="Best-case intrabar fills"),
                dict(say="And never checking the test against real demo fills.", show="Never comparing with real fills"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Commission $1.50 per side, slippage 1 tick ($5) per side. Round-trip cost?",
                          options=["$6.50", "$13.00", "$8.00"], answer=1, tag="ROUND TRIP"),
                     dict(text="Edge +$10 per trade before costs, costs $13. After costs, 200 trades make...",
                          options=["+$2,000", "\u2212$600", "+$600"], answer=1, tag="SMALL EDGE"),
                     dict(text="Stop and target are both inside one bar, no extra data. Assume...",
                          options=["Target hit first", "Stop hit first", "Skip the trade"], answer=1, tag="INTRABAR"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Commission is one dollar fifty per side, and slippage is one "
                             "tick, worth five dollars, per side. What's the round-trip cost? A, six dollars fifty. "
                             "B, thirteen dollars. Or C, eight dollars.",
                          "The answer is B, thirteen dollars.",
                          "Each side costs one fifty plus five, which is six fifty. In and out, that's thirteen "
                          "dollars.") +
                       _q(1, "Question two. A strategy makes plus ten dollars per trade before costs, and costs are "
                             "thirteen dollars per trade. After costs, what do two hundred trades make? A, plus two "
                             "thousand dollars. B, minus six hundred dollars. Or C, plus six hundred dollars.",
                          "The answer is B, minus six hundred dollars.",
                          "Ten minus thirteen is minus three dollars per trade. Times two hundred trades is minus six "
                          "hundred dollars.") +
                       _q(2, "Question three. Your stop and your target are both inside one bar, and you have no "
                             "lower-timeframe data. What should the backtest assume? A, the target was hit first. "
                             "B, the stop was hit first. Or C, skip the trade.",
                          "The answer is B, the stop was hit first.",
                          "You can't know the path inside the bar, so assume the worse outcome. Skipping it would "
                          "hide a trade you would really have taken.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Add commission on both sides, plus slippage on market and stop orders.",
                     show="Commission both ways, plus slippage"),
                dict(say="Work out your round-trip cost per trade. A small edge can easily turn negative after "
                         "costs.", show="Know your round-trip cost"),
                dict(say="Costs matter most when stops and targets are small.", show="Small stops: costs matter most"),
                dict(say="When a stop and target sit inside one bar, assume the stop was hit first, unless finer "
                         "data shows otherwise.", show="One-bar ambiguity: assume the stop"),
                dict(say="Stress-test your costs, and compare with demo fills. Realistic tests are humbling, and "
                         "that's the point.", show="Stress-test costs, compare with demo"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at robustness, trade distribution and equity "
                         "curves: how to tell if a result is solid, or rests on a few lucky trades.",
                     show="Next: Robustness, Distribution, Equity"),
                dict(say="All the backtesting lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-24
    "c24_robustness_distribution_equity": dict(
        code="C-24", track="C", topics=[461, 462, 463], playlist=PRO_LAB,
        title="Robustness, Trade Distribution and Equity Curves",
        titles=["Is Your Backtest Robust? Parameter Tests, Trade Distribution and Equity Curves",
                "How to Read a Backtest Equity Curve (and Spot Results Driven by a Few Lucky Trades)",
                "Robustness Testing for Trading Strategies Explained Simply (Pro Lab 19)"],
        thumb=("IS YOUR", "BACKTEST", "ROBUST?"), thumb_tag="PRO LAB 19",
        thumb_setup="trendline", panel_tag="PRO LAB\nlesson 19",
        level="Pro Lab: Backtesting & Algo - lesson 19", seo_setup=None,
        extra_tags=["robustness testing", "trading strategy robustness", "equity curve analysis",
                    "trade distribution", "parameter sensitivity", "backtest equity curve", "drawdown",
                    "outlier trades", "how to evaluate a backtest"],
        hashtags=["#backtesting", "#algotrading", "#tradingstrategy", "#quanttrading"],
        summary=("Lesson 19 of the Pro Lab: Backtesting & Algo playlist. Learn how to check whether a backtest "
                 "result is robust: change the settings a little, test other markets and periods, and stress the "
                 "rules. Then look at the trade distribution, to see whether a few big winners drive the whole "
                 "result, and learn to read an equity curve: slope, drawdowns, flat stretches and red flags. "
                 "Example numbers and illustrative charts only, not financial advice."),
        objectives=["What robustness means for a backtest",
                    "A settings grid: is the result a broad area or one lucky cell?",
                    "Testing other markets and other periods",
                    "Trade distribution: are a few big winners doing all the work?",
                    "Reading an equity curve: slope, drawdowns, flat stretches",
                    "Red flags, a robustness checklist, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="An example backtest balance", style="line",
                 noise=0.006,
                 path=[[0, 0.30], [4, 0.33], [7, 0.29], [10, 0.34], [13, 0.31], [17, 0.33], [18, 0.58], [22, 0.56],
                       [26, 0.60], [29, 0.55], [33, 0.58], [36, 0.54]],
                 marks=[dict(kind="text", x=24, y=0.44, text="one big trade", color="accent", size=24, phase=2),
                        dict(kind="text", x=9, y=0.20, text="all the other trades", color="muted", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=37, phase=1, say="Here's an illustrative example of a backtest balance, trade after "
                                                "trade. It ends up well above where it started. A profitable test."),
                     dict(upto=37, phase=2, say="But look closer. Almost the whole gain came from one single, big "
                                                "trade."),
                     dict(upto=37, phase=3, say="Take that one trade away, and all the others together went nowhere. "
                                                "Would you trust this strategy with real money?"),
                     dict(upto=37, phase=3, say="In this lesson, you'll learn three ways to look past the final "
                                                "number: robustness tests, the trade distribution, and how to read "
                                                "an equity curve."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what robustness means, and a settings grid with example numbers.",
                     show="Robustness, and a settings grid"),
                dict(say="Then testing the same rules on other markets, and other periods.",
                     show="Other markets, other periods"),
                dict(say="Next, the trade distribution: are a few big winners doing all the work?",
                     show="Trade distribution and big winners"),
                dict(say="Then how to read an equity curve, step by step.", show="Reading an equity curve"),
                dict(say="Finally, red flags, a robustness checklist, and a quiz.", show="Red flags, a checklist, a quiz"),
            ]),
            dict(id="robust", chapter="What is robustness?", kind="cards", heading="What is robustness?", segs=[
                dict(say="Let's start with the word itself.", show=None),
                dict(say="A robust strategy keeps working, roughly, when things change a little. A fragile one "
                         "only works in one exact setup.", show="ROBUST: still works when things change"),
                dict(say="Markets never repeat exactly. Volatility changes, trends come and go, and costs move. "
                         "Your rules will always meet conditions they weren't tested on.",
                     show="The future never matches the test"),
                dict(say="So a robustness test asks one question: if I change something small, does the result "
                         "survive?", show="Change something small. Does it survive?"),
                dict(say="You can change the settings, the market, the time period, the costs, or the entry "
                         "timing.", show="Settings, market, period, costs, timing"),
                dict(say="A strategy that bends but doesn't break is worth far more than one perfect backtest.",
                     show="Bends but doesn't break"),
            ]),
            dict(id="grid", chapter="A settings grid", kind="compare", fixed=True,
                 heading="Example: R per trade for 9 settings", cols=["Lookback", "Stop 10 ticks", "Stop 12 ticks",
                                                                      "Stop 14 ticks"],
                 rows=[["15 bars", "+0.06R", "+0.09R", "+0.07R"], ["20 bars", "+0.08R", "+0.12R", "+0.10R"],
                       ["25 bars", "+0.04R", "+0.07R", "\u22120.02R"],
                       ["What it shows", "8 of 9 positive", "Best: +0.12R", "Average: about +0.07R"]],
                 segs=[
                     dict(rows=0, say="Here's a simple robustness test with two settings at once. Example numbers. "
                                      "The rules use a lookback, the number of bars they look back over, and a stop "
                                      "size in ticks."),
                     dict(rows=1, say="With a fifteen bar lookback, the three stop sizes give plus zero point zero "
                                      "six, plus zero point zero nine, and plus zero point zero seven R per trade."),
                     dict(rows=2, say="With twenty bars: plus zero point zero eight, plus zero point one two, and "
                                      "plus zero point one R. The best cell is twenty bars with a twelve tick stop."),
                     dict(rows=3, say="With twenty five bars: plus zero point zero four, plus zero point zero seven, "
                                      "and minus zero point zero two R."),
                     dict(rows=4, say="Eight of the nine cells are positive. The results form a broad area, not one "
                                      "lucky cell. That's a good sign."),
                     dict(rows=4, say="And notice the average of all nine is only about plus zero point zero seven R. "
                                      "Expect something closer to that than to the best cell. The best cell is "
                                      "partly luck."),
                 ]),
            dict(id="markets", chapter="Other markets, periods", kind="compare", fixed=True,
                 heading="Example: same rules, different data", cols=["Test", "Trades", "Result"],
                 rows=[["Market A, all 6 years", "80", "+0.10R per trade = +8R"],
                       ["Market A, years 1 to 3", "40", "+0.13R per trade = +5.2R"],
                       ["Market A, years 4 to 6", "40", "+0.07R per trade = +2.8R"],
                       ["Market B, all 6 years", "60", "+0.06R per trade = +3.6R"],
                       ["Market C, all 6 years", "50", "\u22120.03R per trade = \u22121.5R"]],
                 segs=[
                     dict(rows=0, say="Next, run the same rules, with the same settings, on different data. Example "
                                      "numbers again."),
                     dict(rows=1, say="On market A, over six years, eighty trades make plus zero point one R each. "
                                      "Plus eight R in total."),
                     dict(rows=2, say="Split by time: years one to three make plus zero point one three R per trade, "
                                      "plus five point two R."),
                     dict(rows=3, say="Years four to six make plus zero point zero seven R per trade, plus two point "
                                      "eight R. Weaker, but still positive. Watch whether that weakening continues."),
                     dict(rows=4, say="On market B, a similar market, sixty trades make plus zero point zero six R "
                                      "each. Plus three point six R."),
                     dict(rows=5, say="On market C, fifty trades lose zero point zero three R each, minus one point "
                                      "five R. Not every market suits every idea, and that's fine. What matters is "
                                      "that the idea isn't limited to one lucky chart."),
                 ]),
            dict(id="moretests", chapter="More robustness tests", kind="cards", heading="More robustness tests",
                 segs=[
                     dict(say="Here are a few more simple tests.", show=None),
                     dict(say="Double the costs. If a little extra slippage wipes out the edge, it's fragile.",
                          show="Double the costs"),
                     dict(say="Delay the entry by one bar. A real edge shouldn't vanish because you were a little "
                              "slow.", show="Enter one bar later"),
                     dict(say="Remove the best few trades, and see what's left. We'll do that next.",
                          show="Remove the best trades"),
                     dict(say="Shuffle the order of the trades many times, to see how deep the drawdowns could have "
                              "been. This is often called a Monte Carlo test.", show="Shuffle the trade order"),
                     dict(say="None of these prove a strategy works. But each one you pass removes one way it "
                              "could be fooling you.", show="Each pass removes one doubt"),
                 ]),
            dict(id="distribution", chapter="Trade distribution", kind="cards", heading="Trade distribution", segs=[
                dict(say="Now, the trade distribution.", show=None),
                dict(say="The distribution is simply how your trade results are spread out: how many small losses, "
                         "small wins, big wins and big losses.", show="DISTRIBUTION: how results are spread"),
                dict(say="Two strategies can both average plus zero point one R per trade, and feel completely "
                         "different to trade.", show="Same average, very different trades"),
                dict(say="One might win often, with small wins. Another might lose most trades, and rely on rare "
                         "big winners.", show="Many small wins vs a few big ones"),
                dict(say="A simple way to see it: sort all your trades from worst to best, or count how many land "
                         "in each R bucket.", show="Sort trades, or count by R bucket"),
                dict(say="Then ask: how much of the total profit comes from the top few trades?",
                     show="How much comes from the top few?"),
            ]),
            dict(id="bigwinners", chapter="A few big winners", kind="compare", fixed=True,
                 heading="Example: 100 trades, total +30R", cols=["", "Trades", "Result"],
                 rows=[["All trades", "100", "+30R = +0.30R per trade"],
                       ["Top 3 winners", "3", "+10R, +8R, +6R = +24R"],
                       ["Everything else", "97", "+6R = about +0.06R per trade"]],
                 segs=[
                     dict(rows=0, say="Here's an example with example numbers."),
                     dict(rows=1, say="A backtest has one hundred trades, and makes plus thirty R in total. That's "
                                      "plus zero point three R per trade. It looks strong."),
                     dict(rows=2, say="But the three best trades made plus ten R, plus eight R and plus six R. "
                                      "Together, that's plus twenty four R."),
                     dict(rows=3, say="The other ninety seven trades made only plus six R. That's about plus zero "
                                      "point zero six R per trade."),
                     dict(rows=3, say="So eighty percent of the profit came from three percent of the trades. If you "
                                      "had missed just those three, by being away from the screen or by a small "
                                      "rule change, the result would look very different."),
                     dict(rows=3, say="That doesn't make the strategy bad. Some styles, like trend following, work "
                                      "this way. But you must know it, and be sure you would never skip those "
                                      "trades."),
                 ]),
            dict(id="shapes", chapter="Two typical shapes", kind="compare", heading="Two typical shapes",
                 cols=["", "Few big winners", "Many small winners"],
                 rows=[["Typical trades", "Many small losses, rare big wins", "Many small wins, rare big losses"],
                       ["Feels like", "Long losing streaks", "Calm, until a big loss"],
                       ["Main danger", "Missing the big winners", "One loss erases weeks"],
                       ["Check", "Result without the top trades", "Size of the worst losses"]],
                 segs=[
                     dict(rows=0, say="Most strategies lean towards one of two shapes."),
                     dict(rows=1, say="The first has many small losses and a few big winners. The second has many "
                                      "small wins and a few big losses."),
                     dict(rows=2, say="The first can feel awful to trade, with long losing streaks. The second feels "
                                      "calm, often for weeks, until a big loss arrives."),
                     dict(rows=3, say="For the first, the danger is missing the big winners. For the second, it's one "
                                      "loss that erases weeks of small gains."),
                     dict(rows=4, say="So check the right thing. For the first, the result without the top trades. "
                                      "For the second, the size of the worst losses, and whether your stop really "
                                      "limits them."),
                 ]),
            dict(id="equity", chapter="Reading an equity curve", kind="cards", heading="Reading an equity curve",
                 segs=[
                     dict(say="Finally, the equity curve.", show=None),
                     dict(say="An equity curve is a line of your account balance after every trade, or every day. "
                              "It shows the journey, not just the destination.", show="EQUITY CURVE: balance over time"),
                     dict(say="First, look at the slope. Is it steady across the whole test, or did all the gains "
                              "come in one short stretch?", show="1. Slope: steady, or one burst?"),
                     dict(say="Second, the drawdowns. How far did it fall from a peak, and how long did it take to "
                              "get back?", show="2. Drawdowns: how deep, how long"),
                     dict(say="Third, the flat stretches. Months without progress are normal, but you need to know "
                              "how long they last, so you don't quit in the middle of one.",
                          show="3. Flat stretches: how long"),
                     dict(say="And fourth, the recent part. Is the curve still rising at the end, or flattening "
                              "out?", show="4. The recent part: still rising?"),
                 ]),
            dict(id="equitychart", chapter="An equity curve, read", kind="pattern",
                 heading="Reading an equity curve", style="line", noise=0.006,
                 path=[[0, 0.28], [4, 0.36], [6, 0.34], [10, 0.46], [12, 0.55], [14, 0.49], [17, 0.42], [20, 0.46],
                       [23, 0.43], [26, 0.47], [30, 0.58], [33, 0.62], [35, 0.60], [39, 0.70]],
                 marks=[dict(kind="hline", y=0.55, x0=12, x1=30, label="old peak", color="level", dashed=True,
                             phase=2),
                        dict(kind="measure", x=17, y0=0.42, y1=0.55, label="drawdown", phase=2),
                        dict(kind="text", x=22, y=0.34, text="flat stretch", color="muted", size=22, phase=3),
                        dict(kind="point", at=30, where="high", label="new high", phase=4)],
                 segs=[
                     dict(upto=13, phase=1, say="Here's an illustrative example equity curve. At first, it climbs "
                                                "nicely to a peak."),
                     dict(upto=18, phase=2, say="Then a drawdown: the balance falls from that old peak. The size of "
                                                "the drop is the drawdown."),
                     dict(upto=27, phase=3, say="After that, a long flat stretch. Trade after trade, the balance goes "
                                                "sideways, below the old peak. This is where many traders give up."),
                     dict(upto=40, phase=4, say="Finally, the curve climbs back and makes a new high. Only then is "
                                                "the drawdown over."),
                     dict(upto=40, phase=4, say="When you read a backtest, note how deep the drawdown was, and how "
                                                "long it took to reach a new high. Then expect live trading to bring "
                                                "something similar, or worse."),
                 ]),
            dict(id="ddnum", chapter="Drawdown in numbers", kind="compare", fixed=True,
                 heading="Example: one drawdown", cols=["", "Example numbers"],
                 rows=[["Peak balance", "$12,000"], ["Lowest point after it", "$10,200"],
                       ["Drawdown", "$1,800 \u00f7 $12,000 = 15%"],
                       ["Gain needed to recover", "$1,800 \u00f7 $10,200 = about 17.6%"],
                       ["Time to a new high", "Count it: e.g. 5 months"]],
                 segs=[
                     dict(rows=0, say="Let's put numbers on a drawdown. Example numbers."),
                     dict(rows=1, say="The equity curve peaks at twelve thousand dollars."),
                     dict(rows=2, say="After that, it falls as low as ten thousand two hundred dollars."),
                     dict(rows=3, say="The drop is one thousand eight hundred dollars. Divided by the peak of twelve "
                                      "thousand, that's a fifteen percent drawdown."),
                     dict(rows=4, say="To get back, you need one thousand eight hundred dollars on a balance of ten "
                                      "thousand two hundred. That's a gain of about seventeen point six percent. "
                                      "Losses take more to recover than they took to lose."),
                     dict(rows=5, say="And count the time from the old peak to the next new high. Say it's five "
                                      "months. Could you keep following the rules for five months without "
                                      "progress? Be honest."),
                 ]),
            dict(id="redflags", chapter="Red flags", kind="cards", heading="Red flags in a backtest", segs=[
                dict(say="Here are the red flags to look for.", show=None),
                dict(say="A curve that's almost a straight line, with tiny drawdowns. Real strategies are rarely "
                         "that smooth. It often means a bias or a bug.", show="Too smooth to be true"),
                dict(say="Most of the profit from one big jump, or one short period.", show="Profit from one jump"),
                dict(say="A result that only works for one exact setting, or one market.",
                     show="Only one setting or market works"),
                dict(say="Results that get weaker and weaker towards the end of the test.",
                     show="Getting weaker over time"),
                dict(say="And too few trades to judge. A handful of trades can't show you a distribution at all.",
                     show="Too few trades to judge"),
            ]),
            dict(id="checklist", chapter="Robustness checklist", kind="flow", heading="A robustness checklist",
                 nodes=[("Grid", "Nearby settings"), ("Data", "Markets, periods"), ("Stress", "Costs, delay"),
                        ("Spread", "Without top trades"), ("Curve", "Drawdowns, time")],
                 segs=[
                     dict(upto=0, say="Let's put it together into a checklist. First, test nearby settings. Look for "
                                      "a broad area of positive results."),
                     dict(upto=1, say="Second, try other similar markets, and split the test into different "
                                      "periods."),
                     dict(upto=2, say="Third, stress it: higher costs, and a one bar delay on entries."),
                     dict(upto=3, say="Fourth, look at the distribution. What's left without the top few trades?"),
                     dict(upto=4, say="Fifth, read the equity curve. Note the deepest drawdown, and the longest time "
                                      "without a new high."),
                     dict(upto=4, note="Nearby settings \u2192 other data \u2192 stress \u2192 distribution \u2192 curve.",
                          say="Then test it on demo first, and size your risk for drawdowns at least as bad as the "
                              "backtest showed."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="100 trades make +30R. The top 3 made +24R. What do the other 97 make?",
                          options=["+6R", "+24R", "+30R"], answer=0, tag="BIG WINNERS"),
                     dict(text="Peak $12,000, lowest point $10,200. What is the drawdown?",
                          options=["10%", "15%", "18%"], answer=1, tag="DRAWDOWN"),
                     dict(text="Only one exact setting works; its neighbours all lose. The result is...",
                          options=["Robust", "Fragile", "Proven"], answer=1, tag="ROBUSTNESS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. One hundred trades make plus thirty R. The top three trades "
                             "made plus twenty four R. What do the other ninety seven make? A, plus six R. B, plus "
                             "twenty four R. Or C, plus thirty R.",
                          "The answer is A, plus six R.",
                          "Thirty minus twenty four is six. Most of the profit came from just three trades, so check "
                          "you would really take trades like those.") +
                       _q(1, "Question two. An equity curve peaks at twelve thousand dollars, then falls to ten "
                             "thousand two hundred. What's the drawdown? A, ten percent. B, fifteen percent. Or C, "
                             "eighteen percent.",
                          "The answer is B, fifteen percent.",
                          "The drop is one thousand eight hundred dollars. Divided by the peak of twelve thousand, "
                          "that's fifteen percent.") +
                       _q(2, "Question three. Only one exact setting works, and all its neighbours lose. What does "
                             "that suggest? A, the result is robust. B, it's fragile. Or C, it's proven.",
                          "The answer is B, it's fragile.",
                          "A real edge usually shows up across a range of nearby settings. One lucky cell is much "
                          "more likely to be chance.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Robust means the result survives small changes: settings, markets, periods, costs and "
                         "timing.", show="Robust: survives small changes"),
                dict(say="Look for a broad area of good settings, and expect results nearer the average than the "
                         "best.", show="Broad areas, not lucky cells"),
                dict(say="Check the distribution. Know how much depends on the top few trades.",
                     show="Know how much the top trades carry"),
                dict(say="Read the equity curve: slope, drawdown depth, recovery time, and the recent part.",
                     show="Curve: slope, drawdowns, time"),
                dict(say="No test removes all risk. Test on past charts and demo first, and plan for drawdowns.",
                     show="Demo first, plan for drawdowns"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at benchmarks and reproducibility: comparing your "
                         "strategy with a simple alternative, and making your tests repeatable.",
                     show="Next: Benchmarks and Reproducibility"),
                dict(say="All the backtesting lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-25
    "c25_benchmarks_reproducibility": dict(
        code="C-25", track="C", topics=[464, 465], playlist=PRO_LAB,
        title="Benchmarks and Reproducibility",
        titles=["Backtest Benchmarks and Reproducibility: Buy-and-Hold, Random Entries and a Test Log",
                "Does Your Strategy Beat Random Entries? Benchmarking a Backtest Explained",
                "How to Make Your Backtests Repeatable (Final Lesson of the Course, Pro Lab 23)"],
        thumb=("DOES IT", "BEAT", "RANDOM?"), thumb_tag="PRO LAB 23",
        thumb_setup="structure", panel_tag="PRO LAB\nlesson 23",
        level="Pro Lab: Backtesting & Algo - lesson 23", seo_setup=None,
        extra_tags=["backtest benchmark", "buy and hold benchmark", "random entry test", "monte carlo random entries",
                    "reproducible backtest", "backtest log", "trading journal for backtests",
                    "strategy evaluation", "free trading course"],
        hashtags=["#backtesting", "#algotrading", "#tradingstrategy", "#tradingeducation"],
        summary=("Lesson 23 of the Pro Lab: Backtesting & Algo playlist, and the final lesson of the ShinobiMaster "
                 "Trading Academy. Learn to compare a backtest with simple benchmarks, like buy-and-hold and a "
                 "random-entry test, and to make every test reproducible with fixed data, fixed settings and a "
                 "written test log. Then we wrap up the whole course, from Start Here to Pro Lab. Example and "
                 "simulated numbers only, not financial advice."),
        objectives=["What a benchmark is, and why every test needs one",
                    "Comparing a strategy with buy-and-hold, fairly",
                    "The random-entry test, with simulated numbers",
                    "Reproducibility: fixed data and fixed settings",
                    "A written test log you can copy",
                    "A quiz, and a wrap-up of the whole course"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="An example market, 5 years", style="line",
                 noise=0.008, fixed=True,
                 path=[[0, 0.25], [5, 0.33], [8, 0.28], [13, 0.42], [16, 0.36], [21, 0.50], [24, 0.44], [29, 0.58],
                       [32, 0.52], [36, 0.66], [39, 0.64]],
                 marks=[dict(kind="text", x=28, y=0.30, text="buy and hold: +60%", color="up", size=24, phase=2),
                        dict(kind="text", x=28, y=0.24, text="your strategy: +30%", color="accent", size=24,
                             phase=3)],
                 segs=[
                     dict(upto=40, phase=1, say="Here's an illustrative example market over five years. Example "
                                                "numbers. It rose a lot, with a few dips along the way."),
                     dict(upto=40, phase=2, say="If you had simply bought at the start and held, you'd be up sixty "
                                                "percent."),
                     dict(upto=40, phase=3, say="Your carefully tested strategy made thirty percent. Is that good? "
                                                "Without something to compare it with, you can't really say."),
                     dict(upto=40, phase=3, say="In this final lesson, you'll learn how to compare a strategy with a "
                                                "simple benchmark, and how to make every test repeatable. Then we'll "
                                                "wrap up the whole course."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a benchmark is, and a fair comparison with buy-and-hold.",
                     show="Benchmarks, and buy-and-hold"),
                dict(say="Then the random-entry test: do your rules beat pure chance?", show="The random-entry test"),
                dict(say="Next, reproducibility: fixed data and fixed settings.", show="Fixed data, fixed settings"),
                dict(say="Then a written test log you can copy for your own tests.", show="A written test log"),
                dict(say="Finally, a quiz, and a wrap-up of the whole course.", show="A quiz, and the course wrap-up"),
            ]),
            dict(id="benchmark", chapter="What is a benchmark?", kind="cards", heading="What is a benchmark?", segs=[
                dict(say="Let's start with the word.", show=None),
                dict(say="A benchmark is a simple alternative you compare your strategy with. It answers the "
                         "question: compared to what?", show="BENCHMARK: compared to what?"),
                dict(say="A profit on its own tells you very little. If doing nothing clever would have made more, "
                         "with less work and less risk, the strategy may not be adding much.",
                     show="A profit alone says little"),
                dict(say="The two most useful benchmarks are simple: buy-and-hold the same market, and random "
                         "entries with the same exits.", show="Buy-and-hold, and random entries"),
                dict(say="For a strategy that trades in and out, a third simple option is staying in cash. Your "
                         "strategy should at least beat doing nothing, after costs.", show="Or simply: staying in cash"),
                dict(say="Pick your benchmark before you run the test, and write it down. Choosing it afterwards "
                         "makes it too easy to pick one you can beat.", show="Pick it BEFORE the test"),
            ]),
            dict(id="buyhold", chapter="Versus buy-and-hold", kind="compare", fixed=True,
                 heading="Example: 5 years, same market", cols=["", "Your strategy", "Buy-and-hold"],
                 rows=[["Total return", "+30%", "+60%"], ["Biggest drawdown", "\u221212%", "\u221235%"],
                       ["Time in the market", "About 35%", "100%"],
                       ["Return \u00f7 drawdown", "30 \u00f7 12 = 2.5", "60 \u00f7 35 = about 1.7"]],
                 segs=[
                     dict(rows=0, say="Let's compare fairly. Example numbers, same market, same five years, both "
                                      "after costs."),
                     dict(rows=1, say="Total return: your strategy made thirty percent. Buy-and-hold made sixty "
                                      "percent. On return alone, buy-and-hold wins easily."),
                     dict(rows=2, say="But the biggest drawdown, the deepest fall from a peak, was twelve percent for "
                                      "the strategy, and thirty five percent for buy-and-hold."),
                     dict(rows=3, say="And the strategy was only in the market about thirty five percent of the time. "
                                      "The rest of the time, the money was free, and not at risk."),
                     dict(rows=4, say="One simple way to combine them: return divided by the biggest drawdown. Thirty "
                                      "divided by twelve is two point five. Sixty divided by thirty five is about one "
                                      "point seven."),
                     dict(rows=4, say="So the strategy earned less, but with much smaller falls along the way. "
                                      "Whether that's worth it depends on your goals. The benchmark makes the "
                                      "trade-off visible."),
                 ]),
            dict(id="random", chapter="The random-entry test", kind="cards", heading="The random-entry test", segs=[
                dict(say="The second benchmark is the random-entry test.", show=None),
                dict(say="You keep everything about your strategy the same: the market, the stop, the target, the "
                         "costs and the number of trades.", show="Same market, stops, targets, costs"),
                dict(say="Only the entries change. Instead of your signals, the computer enters at random times.",
                     show="Only the entries are random"),
                dict(say="You run that many times, maybe a thousand, and look at the spread of results.",
                     show="Run it many times"),
                dict(say="If your real rules don't clearly beat most random runs, your entry signals probably "
                         "aren't adding much. The exits, or the market itself, may be doing the work.",
                     show="Your entries must beat random ones"),
            ]),
            dict(id="randomnum", chapter="Random entries, simulated", kind="compare", fixed=True,
                 heading="Simulated random entries", cols=["", "100 trades", "400 trades"],
                 rows=[["Random average", "About \u22120.05R per trade", "About \u22120.05R per trade"],
                       ["Runs reaching +0.12R", "About 1 in 10", "Fewer than 1 in 100"],
                       ["Your +0.12R result", "Weak evidence", "Much stronger evidence"]],
                 segs=[
                     dict(rows=0, say="Here's a simulation I ran in Python. The numbers are approximate. Random "
                                      "entries, with a one R stop, a two R target, and a small cost on every trade."),
                     dict(rows=1, say="On average, the random runs lose about zero point zero five R per trade. That's "
                                      "roughly the cost, because random entries have no edge."),
                     dict(rows=2, say="But luck spreads the results out. With one hundred trades, about one random "
                                      "run in ten still reaches plus zero point one two R per trade. With four "
                                      "hundred trades, fewer than one in a hundred does."),
                     dict(rows=3, say="Now say your rules made plus zero point one two R per trade. With only one "
                                      "hundred trades, one random run in ten could match that by luck. That's weak "
                                      "evidence."),
                     dict(rows=3, say="With four hundred trades, the same result is much harder to get by chance. "
                                      "It's still no guarantee of the future, but it's much stronger evidence."),
                 ]),
            dict(id="fair", chapter="Keep it fair", kind="cards", heading="Keep the comparison fair", segs=[
                dict(say="A benchmark only helps if the comparison is fair.", show=None),
                dict(say="Same market and same period. Comparing your strategy in a calm year with a benchmark in "
                         "a crash year tells you nothing.", show="Same market, same period"),
                dict(say="Same costs. If your strategy pays commissions and slippage, the benchmark should too.",
                     show="Same costs for both"),
                dict(say="Look at risk, not just return: the drawdowns, and how much time your money was at risk.",
                     show="Compare risk, not just return"),
                dict(say="And don't keep changing the benchmark until your strategy wins. Decide it first, and "
                         "accept the answer.", show="Don't shop for a benchmark you beat"),
            ]),
            dict(id="repro", chapter="What is reproducibility?", kind="cards", heading="What is reproducibility?",
                 segs=[
                     dict(say="Now, the second half of this lesson: reproducibility.", show=None),
                     dict(say="A reproducible test gives the same result every time you run it, and someone else "
                              "could repeat it from your notes.", show="Same result, every time"),
                     dict(say="Without that, you can't tell whether a change in results came from a better rule, "
                              "or from different data or settings.", show="Otherwise, changes can't be explained"),
                     dict(say="It also protects you from yourself. Months later, you'll forget which version made "
                              "that great result, unless you wrote it down.", show="Memory fades. Notes don't."),
                     dict(say="Reproducibility rests on three things: fixed data, fixed settings, and a written "
                              "test log.", show="Fixed data, fixed settings, a test log"),
                 ]),
            dict(id="data", chapter="Fixed data", kind="cards", heading="1. Fixed data", segs=[
                dict(say="First, fixed data.", show=None),
                dict(say="Save a copy of the exact data you tested on, and give the file a clear name, with the "
                         "market, timeframe and date range.", show="Save a copy, with a clear name"),
                dict(say="Write down where it came from. Different data sources can show slightly different prices "
                         "for the same market.", show="Note the data source"),
                dict(say="Note the time zone, the session hours used, and whether prices were adjusted, for "
                         "example for stock splits or futures roll-overs.", show="Time zone, session, adjustments"),
                dict(say="Data can be revised or updated later. If you only re-download it, your old test may "
                         "quietly change.", show="Re-downloaded data can change"),
            ]),
            dict(id="settings", chapter="Fixed settings", kind="cards", heading="2. Fixed settings", segs=[
                dict(say="Second, fixed settings.", show=None),
                dict(say="Write down every rule and every number: entry, exit, stop, target, filters and position "
                         "size.", show="Every rule, every number"),
                dict(say="Record the cost model: commission per side, and slippage in ticks.",
                     show="The cost model"),
                dict(say="Note how unclear bars were handled, like a stop and a target inside the same bar.",
                     show="How unclear bars were filled"),
                dict(say="If anything is random, like the random-entry test or a trade shuffle, fix the random "
                         "seed, the starting number, so the same random numbers come out each time.",
                     show="Fix the random seed"),
                dict(say="And give each version of your rules a number. Version one, version two. Never change a "
                         "version after it's been tested.", show="Number every rules version"),
            ]),
            dict(id="log", chapter="A written test log", kind="compare", fixed=True,
                 heading="Example test log entry", cols=["Field", "Example entry"],
                 rows=[["Test ID and date", "Test 014, written before running"],
                       ["Data", "Market A, 1-hour bars, years 1 to 6, file saved"],
                       ["Rules and settings", "Version 3: lookback 20, stop 12 ticks"],
                       ["Costs and fills", "$1.50 a side, 1 tick slippage, stop first"],
                       ["Benchmark", "1,000 random-entry runs, seed fixed"],
                       ["Result and notes", "Record it, good or bad, plus what's next"]],
                 segs=[
                     dict(rows=0, say="Third, a written test log. Here's an example entry you can copy. The details "
                                      "are example values."),
                     dict(rows=1, say="Every test gets an ID and a date. Write the entry before you run the test, "
                                      "not after."),
                     dict(rows=2, say="The data: which market, which timeframe, which date range, and where the saved "
                                      "file is."),
                     dict(rows=3, say="The rules version and every setting."),
                     dict(rows=4, say="The cost model, and how fills were handled, like assuming the stop was hit "
                                      "first in unclear bars."),
                     dict(rows=5, say="The benchmark you chose in advance, with its settings."),
                     dict(rows=6, say="And the result, good or bad, with a note on what you'll try next. Log the "
                                      "failed tests too. They show how many ideas you tried, which matters when you "
                                      "judge the best one."),
                 ]),
            dict(id="routine", chapter="A repeatable routine", kind="flow", heading="A repeatable test routine",
                 nodes=[("Log", "Written first"), ("Freeze", "Data and settings"), ("Run", "Strategy + benchmark"),
                        ("Re-run", "Same result?"), ("Record", "Good or bad")],
                 segs=[
                     dict(upto=0, say="Here's the routine. First, write the log entry: what you'll test, and what "
                                      "you'll compare it with."),
                     dict(upto=1, say="Second, freeze the data file and the settings, so nothing changes during the "
                                      "test."),
                     dict(upto=2, say="Third, run the strategy and the benchmark, with the same costs."),
                     dict(upto=3, say="Fourth, run it again. If you don't get exactly the same result, something isn't "
                                      "fixed yet. Find it before you trust anything."),
                     dict(upto=4, say="Fifth, record the result, good or bad, and only then decide what to change in "
                                      "the next version."),
                     dict(upto=4, note="Log \u2192 freeze \u2192 run with a benchmark \u2192 re-run \u2192 record.",
                          say="It feels slow at first. But it turns testing from guesswork into a record you can "
                              "learn from."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes with benchmarks and test records.", show=None),
                dict(say="Comparing against nothing at all. A profit looks impressive until you see what simply "
                         "holding the market would have done.", show="No benchmark at all"),
                dict(say="Comparing return only, and ignoring drawdowns and time at risk.",
                     show="Return only, risk ignored"),
                dict(say="Running the random-entry test with different stops, targets or costs than the real "
                         "strategy. Then it isn't the same test.", show="Random test with different exits"),
                dict(say="Overwriting the data file, or changing a setting, and forgetting which version made "
                         "which result.", show="Data or settings changed silently"),
                dict(say="And only logging the good tests. If you tried thirty ideas and kept one, your log should "
                         "show all thirty, so you remember how much luck may be involved.",
                     show="Only logging the winners"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Strategy: +30%, worst drawdown 12%. Return \u00f7 drawdown?",
                          options=["2.5", "0.4", "18"], answer=0, tag="BENCHMARK"),
                     dict(text="Your rules beat random entries, but about 1 in 10 random runs did as well. That is...",
                          options=["Proof of an edge", "Weak evidence", "A losing strategy"], answer=1,
                          tag="RANDOM ENTRIES"),
                     dict(text="You re-run the same test and get a different result. What first?",
                          options=["Keep the better one", "Find what isn't fixed", "Add a filter"], answer=1,
                          tag="REPRODUCIBLE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A strategy returned thirty percent, and its biggest drawdown "
                             "was twelve percent. What's the return divided by the drawdown? A, two point five. B, "
                             "zero point four. Or C, eighteen.",
                          "The answer is A, two point five.",
                          "Thirty divided by twelve is two point five. It's one simple way to compare return with "
                          "the falls you had to sit through.") +
                       _q(1, "Question two. Your rules beat the random-entry average, but about one random run in ten "
                             "did just as well. What is that? A, proof of an edge. B, weak evidence. Or C, a losing "
                             "strategy.",
                          "The answer is B, weak evidence.",
                          "If luck alone matches your result one time in ten, the test can't separate skill from "
                          "chance. More trades, or more unseen data, would help.") +
                       _q(2, "Question three. You run the same test again and get a different result. What should you "
                             "do first? A, keep the better one. B, find what isn't fixed. Or C, add a filter.",
                          "The answer is B, find what isn't fixed.",
                          "Something changed: the data, a setting, or a random seed. Until the test repeats exactly, "
                          "you can't trust either result.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="A benchmark answers: compared to what? Choose it before the test.",
                     show="Benchmark: compared to what?"),
                dict(say="Compare with buy-and-hold on return and risk, with the same market, period and costs.",
                     show="Buy-and-hold: return AND risk"),
                dict(say="Your entries should clearly beat random entries, and more trades make that test stronger.",
                     show="Beat random entries, with enough trades"),
                dict(say="Make tests reproducible: fixed data, fixed settings, and a written log of every test, "
                         "good or bad.", show="Fixed data, fixed settings, a log"),
            ]),
            dict(id="journey", chapter="Your journey", kind="flow", heading="The whole course, in one picture",
                 nodes=[("Start Here", "Markets, orders"), ("Price Action", "Levels, setups"),
                        ("Risk", "Sizing, mindset"), ("Pro Lab", "Honest testing"), ("Practice", "Past charts, demo")],
                 segs=[
                     dict(upto=0, say="And that brings us to the end of the whole ShinobiMaster Trading Academy. Let's "
                                      "look back at the journey. You started in Start Here, with how markets, brokers, "
                                      "charts, candles and orders work."),
                     dict(upto=1, say="Then the Price Action Masterclass: support and resistance, trends, market "
                                      "structure, chart patterns and setups like the breakout and retest."),
                     dict(upto=2, say="Then risk and psychology: risk per trade, position size, drawdowns, losing "
                                      "streaks, and the habits and emotions that decide what you really do."),
                     dict(upto=3, say="And finally the Pro Lab: how to test ideas honestly, with real costs, unseen "
                                      "data and fair benchmarks."),
                     dict(upto=4, say="The last step isn't a lesson. It's practice: on past charts, and on a demo "
                                      "account, before any real money."),
                     dict(upto=4, note="Start Here \u2192 Price Action \u2192 Risk \u2192 Pro Lab \u2192 practice.",
                          say="Nothing in trading works every time. But you now have the tools to learn carefully, "
                              "manage risk, and test before you trust."),
                 ]),
            dict(id="thanks", chapter="Thank you", kind="cards", heading="Where to go from here", segs=[
                dict(say="So, where do you go from here?", show=None),
                dict(say="Every lesson stays in its playlist: Start Here, the Price Action Masterclass, Risk and "
                         "Trading Psychology, and Pro Lab: Backtesting and Algo.", show="All 4 playlists stay online"),
                dict(say="If a topic felt hard, go back to that playlist and watch it again. Lessons often make more "
                         "sense the second time.", show="Re-watch what felt hard"),
                dict(say="Practise on past charts first. Mark the setups, write your rules, and log every test.",
                     show="Practise on past charts"),
                dict(say="Then trade on a demo account for a good while, and keep your journal. Real money can "
                         "wait until your process is boring and repeatable.", show="Then demo, with a journal"),
                dict(say="This was education, not financial advice. Risk comes first, always.",
                     show="Education only, not financial advice"),
                dict(say="Thank you so much for watching, and for learning with me all the way from the very first "
                         "lesson. Take care, and good luck with your practice.", show="Thank you for watching!"),
            ]),
        ]),
}
