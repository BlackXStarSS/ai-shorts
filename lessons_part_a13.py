"""lessons_part_a13.py - A-70, A-71, A-72, A-73, A-74, A-75 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

PRO_LAB = "Pro Lab: Backtesting & Algo"

LESSONS = {
    # ------------------------------------------------------------------ A-70
    "a70_tradingview_pine_indicators": dict(
        code="A-70", track="A", topics=[466, 467], playlist=PRO_LAB,
        title="TradingView Basics and Pine Script Indicators",
        titles=["TradingView Basics and Pine Script Indicators for Beginners (Pro Lab 9)",
                "What Is Pine Script? Your First TradingView Indicator, Explained Line by Line",
                "Pine Script for Beginners: How TradingView Indicators Really Work"],
        thumb=("PINE SCRIPT", "INDICATORS", "EXPLAINED"), thumb_tag="PRO LAB 9",
        thumb_setup="trendline_bounce", panel_tag="PRO LAB\nlesson 9",
        level="Pro Lab: Backtesting & Algo - lesson 9", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("TradingView - Welcome to Pine Script v6", "https://www.tradingview.com/pine-script-docs/welcome/"),
                 ("TradingView - Pine Script strategies", "https://www.tradingview.com/pine-script-docs/concepts/strategies/"),
                 ("TradingView - Repainting (historical vs realtime bars)",
                  "https://www.tradingview.com/pine-script-docs/concepts/repainting/"),
                 ("TradingView - Plans and features", "https://www.tradingview.com/pricing/")],
        extra_tags=["pine script for beginners", "what is pine script", "tradingview indicator tutorial",
                    "pine script v6", "tradingview basics", "custom indicator tradingview",
                    "pine editor", "simple moving average pine script", "algo trading for beginners"],
        hashtags=["#pinescript", "#tradingview", "#algotrading", "#tradingforbeginners"],
        summary=("Lesson 9 of the Pro Lab: Backtesting & Algo playlist. Learn the basics of the TradingView chart "
                 "workspace and what Pine Script is: TradingView's own language for indicators and strategies. "
                 "See the difference between an indicator and a strategy, how a script runs bar by bar, and read a "
                 "four-line moving average indicator, with a worked example in example numbers. Facts were checked "
                 "on TradingView's own pages at the time of recording; features and plans can change. Education "
                 "only, not financial advice."),
        objectives=["What TradingView is, and the parts of its chart screen",
                    "What Pine Script is, and which version is current",
                    "Indicator scripts vs strategy scripts",
                    "How a script runs, bar by bar, and the live bar",
                    "A four-line indicator, with a worked example",
                    "Community scripts, mistakes, a routine, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="A line a script can draw", noise=0.02,
                 path=[[0, 0.30], [4, 0.40], [6, 0.36], [10, 0.48], [12, 0.44], [16, 0.56], [18, 0.52], [22, 0.64],
                       [24, 0.60], [27, 0.68]],
                 marks=[dict(kind="seg", x0=0, y0=0.28, x1=6, y1=0.33, color="accent", phase=2),
                        dict(kind="seg", x0=6, y0=0.33, x1=12, y1=0.41, color="accent", phase=2),
                        dict(kind="seg", x0=12, y0=0.41, x1=18, y1=0.49, color="accent", phase=2),
                        dict(kind="seg", x0=18, y0=0.49, x1=24, y1=0.57, color="accent", phase=2),
                        dict(kind="seg", x0=24, y0=0.57, x1=27, y1=0.61, color="accent", phase=2),
                        dict(kind="text", x=22, y=0.42, text="an average line, drawn by a script", color="accent",
                             size=22, phase=2),
                        dict(kind="arrow", at=18, where="low", text="a marker the script added", dx=-4, dy=-0.2,
                             color="target", phase=3)],
                 segs=[
                     dict(upto=28, phase=1, say="Have you ever wondered where the lines and markers on a trading chart "
                                                "come from? This is an illustrative example chart, made from "
                                                "made-up data."),
                     dict(upto=28, phase=2, say="This line follows the average price. Nobody drew it by hand. A small "
                                                "program, called a script, calculated it for every candle and drew it."),
                     dict(upto=28, phase=3, say="A script can also add markers, like this one, when its rules see "
                                                "something it was told to look for."),
                     dict(upto=28, phase=3, say="In this lesson you'll learn the basics of TradingView, a popular "
                                                "charting platform, and Pine Script, the language its scripts are "
                                                "written in. You'll even read your first indicator, line by line."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what TradingView is, and the main parts of its chart screen.",
                     show="TradingView and its chart screen"),
                dict(say="Then what Pine Script is, and the difference between an indicator and a strategy.",
                     show="Pine Script: indicators vs strategies"),
                dict(say="Next, how a script runs, one bar at a time, and why the live bar is special.",
                     show="How a script runs, bar by bar"),
                dict(say="Then a four-line indicator, explained line by line, with a worked example.",
                     show="A four-line indicator, worked example"),
                dict(say="Finally, community scripts, common mistakes, a practice routine, and a quiz.",
                     show="Community scripts, mistakes, a quiz"),
            ]),
            dict(id="tv", chapter="What is TradingView?", kind="cards", heading="What is TradingView?", segs=[
                dict(say="Let's start with the platform itself.", show=None),
                dict(say="TradingView is a charting platform. It runs in a web browser, and also as a desktop and "
                         "phone app.", show="A charting platform: browser and apps"),
                dict(say="You can open charts for many markets, draw levels and trendlines, keep watchlists, and set "
                         "alerts.", show="Charts, drawings, watchlists, alerts"),
                dict(say="It also has a practice account for paper trading, which means pretend trades with no real "
                         "money.", show="Paper trading: practice, no real money"),
                dict(say="There's a free plan and several paid plans. The plans differ in limits, like how many "
                         "indicators fit on one chart and how many alerts you can run.", show="Free and paid plans, different limits"),
                dict(say="You don't need to buy anything for this lesson. Plans and features change, so check "
                         "TradingView's own pricing page for the current details.", show="No purchase needed to learn"),
            ]),
            dict(id="screen", chapter="The chart screen", kind="compare", heading="The main parts of the screen",
                 cols=["Part", "What it does"],
                 rows=[["Symbol and timeframe", "Which market, and how long each candle lasts"],
                       ["The chart", "Price candles, your drawings and scripts"],
                       ["Drawing tools", "Lines, levels, zones and notes"],
                       ["Indicators menu", "Add built-in or community scripts"],
                       ["Pine Editor", "Write and edit your own scripts"]],
                 segs=[
                     dict(rows=0, say="Here are the main parts of the chart screen. Exact menus can move around "
                                      "between versions, but the ideas stay the same."),
                     dict(rows=1, say="At the top, the symbol and the timeframe: which market you're looking at, and how "
                                      "much time each candle covers."),
                     dict(rows=2, say="In the middle, the chart itself, with the candles, your drawings, and any scripts "
                                      "you've added."),
                     dict(rows=3, say="On the side, the drawing tools, for levels, lines, zones and notes."),
                     dict(rows=4, say="The indicators menu lets you add ready-made scripts, either built in, or shared by "
                                      "other users."),
                     dict(rows=5, say="And the Pine Editor, usually opened from the bottom of the screen, is where you "
                                      "write your own scripts. That's where we're going next."),
                 ]),
            dict(id="pine", chapter="What is Pine Script?", kind="cards", fixed=True, heading="What is Pine Script?",
                 segs=[
                     dict(say="So, what exactly is Pine Script?", show=None),
                     dict(say="Pine Script is TradingView's own programming language. It's made for one job: building "
                              "trading tools that run on TradingView charts.", show="TradingView's own language"),
                     dict(say="At the time of recording, the current version is version six. You'll see it written at "
                              "the top of every script.", show="Current version: v6 (check the docs)"),
                     dict(say="Your script doesn't run on your own computer. It runs on TradingView's servers, which is "
                              "why there are limits on how much work one script can do.", show="Runs on TradingView's servers"),
                     dict(say="Most of TradingView's built-in indicators are written in Pine Script. So when you learn "
                              "it, you can read how those tools really work.", show="Built-in indicators use it too"),
                     dict(say="It's designed to be friendlier than most languages. Short scripts can be just a few lines "
                              "long, so it's a good first step into automation.", show="Short and beginner-friendly"),
                 ]),
            dict(id="why", chapter="Why learn Pine at all?", kind="cards", heading="Why learn Pine at all?", segs=[
                dict(say="Before we write anything, an honest word on why this is worth learning.", show=None),
                dict(say="First, you understand your tools. Instead of trusting a line on the chart, you can read "
                         "exactly how it's calculated.", show="Understand the tools you use"),
                dict(say="Second, you can turn written rules into exact code, and test them on past charts, the way "
                         "the backtesting lessons describe.", show="Turn written rules into tests"),
                dict(say="Third, scripts can watch the chart for you and raise alerts, which is the first step toward "
                         "automation.", show="Scripts can watch for you"),
                dict(say="What it won't do is find you an edge by itself. A script follows your rules exactly, "
                         "including bad rules. Nothing works every time.", show="It won't find an edge for you"),
                dict(say="So think of Pine as a measuring tool, not a money machine. And as always, this is "
                         "education, not financial advice.", show="A measuring tool, not a money machine"),
            ]),
            dict(id="types", chapter="Indicator vs strategy", kind="compare", heading="Indicator vs strategy scripts",
                 cols=["", "Indicator", "Strategy"],
                 rows=[["Main job", "Calculate and draw", "Simulate trades"],
                       ["Shows you", "Lines, shapes, colours", "Trade marks and a report"],
                       ["Orders", "None", "Pretend orders only"],
                       ["Typical use", "Help you read the chart", "Backtest a rule set"],
                       ["Real money?", "No", "Not by itself"]],
                 segs=[
                     dict(rows=0, say="Pine Script has two main kinds of script you'll use: indicators and strategies. "
                                      "Here they are side by side."),
                     dict(rows=1, say="An indicator calculates something, like an average, and draws it. A strategy "
                                      "simulates trades, following rules you write."),
                     dict(rows=2, say="An indicator shows lines, shapes and colours. A strategy shows entry and exit "
                                      "marks, plus a report of the simulated results under the chart."),
                     dict(rows=3, say="An indicator places no orders at all. A strategy places pretend orders, handled "
                                      "by a simulator that TradingView calls the broker emulator."),
                     dict(rows=4, say="You use an indicator to help you read the chart. You use a strategy to test a rule "
                                      "set on past data, a backtest."),
                     dict(rows=5, say="And neither one trades real money on its own. Sending real orders needs extra "
                                      "steps, and extra care, which we'll reach in later lessons."),
                 ]),
            dict(id="barbybar", chapter="How a script runs", kind="pattern", heading="A script runs bar by bar",
                 noise=0.02,
                 path=[[0, 0.40], [3, 0.46], [5, 0.42], [8, 0.50], [10, 0.45], [13, 0.55], [15, 0.50], [18, 0.60],
                       [20, 0.55], [23, 0.62], [24, 0.64]],
                 marks=[dict(kind="point", at=0, where="low", label="first bar", circle=False, color="text", phase=1),
                        dict(kind="text", x=10, y=0.26, text="past bars: values are final", color="muted", size=22,
                             phase=2),
                        dict(kind="zone", x0=23.5, x1=24.5, y0=0.30, y1=0.78, color="accent", phase=3),
                        dict(kind="text", x=20.5, y=0.82, text="live bar: still changing", color="accent", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=1, phase=1, say="Here's the most important idea about how scripts work. This is an "
                                               "illustrative example chart. A script starts on the very first bar of "
                                               "the chart's history."),
                     dict(upto=12, phase=1, say="It runs once on that bar, then moves to the next bar, and the next, "
                                                "from left to right. Each time, it only knows the bars up to that "
                                                "point."),
                     dict(upto=24, phase=2, say="On past bars, the open, high, low and close are already final. So the "
                                                "script's values there never change."),
                     dict(upto=25, phase=3, say="Then it reaches the live bar, the one still forming. Here the high, "
                                                "low and close keep changing with every new price, so the script runs "
                                                "again and again."),
                     dict(upto=25, phase=3, say="That means a value on the live bar can look one way now, and different "
                                                "when the bar closes. Keep that in mind. It's the main topic of the "
                                                "next lesson."),
                 ]),
            dict(id="lines", chapter="Your first indicator", kind="cards", fixed=True, heading="A four-line indicator", segs=[
                dict(say="Now let's read a real, tiny indicator. Just four short lines. You don't need to type along. "
                         "Just follow the idea.", show=None),
                dict(say="Line one tells TradingView which version of Pine Script the code is written in. Here, "
                         "version six.", show="//@version=6"),
                dict(say="Line two says this script is an indicator, gives it a name, and asks for it to be drawn on "
                         "top of the price chart.", show='indicator("My average", overlay = true)'),
                dict(say="Line three calculates a simple moving average of the closing prices over the last twenty "
                         "bars, and stores it under the name m a.", show="ma = ta.sma(close, 20)"),
                dict(say="Line four draws that value as a line on the chart.", show="plot(ma)"),
                dict(say="That's it. Because the script runs on every bar, those four lines produce a whole line across "
                         "the chart, one value per candle.", show="Runs on every bar = a full line"),
            ]),
            dict(id="worked", chapter="Worked example", kind="compare", fixed=True,
                 heading="A 5-bar average, by hand", cols=["Step", "Example numbers"],
                 rows=[["Last 5 closes", "10, 11, 12, 11, 13"], ["Add them up", "10 + 11 + 12 + 11 + 13 = 57"],
                       ["Divide by 5", "57 \u00f7 5 = 11.4"], ["Next bar closes at 14", "Drop the 10, add the 14"],
                       ["New average", "61 \u00f7 5 = 12.2"]],
                 segs=[
                     dict(rows=0, say="What does that average line actually calculate? Let's do it by hand, with a "
                                      "five-bar average and simple example numbers."),
                     dict(rows=1, say="Say the last five closes were ten, eleven, twelve, eleven and thirteen dollars."),
                     dict(rows=2, say="Add them up: fifty seven."),
                     dict(rows=3, say="Divide by five: eleven point four. That's the value the line shows on this bar."),
                     dict(rows=4, say="Now a new bar closes at fourteen. The oldest close, the ten, drops out, and the "
                                      "fourteen comes in."),
                     dict(rows=5, say="Eleven plus twelve plus eleven plus thirteen plus fourteen is sixty one. Divided "
                                      "by five, the new average is twelve point two."),
                     dict(rows=5, say="The script repeats exactly this on every bar. Nothing magic, just arithmetic, "
                                      "done very fast and very consistently."),
                 ]),
            dict(id="inputs", chapter="Inputs and settings", kind="cards", fixed=True, heading="Inputs and settings", segs=[
                dict(say="Good scripts let you change their settings without editing the code.", show=None),
                dict(say="An input is a setting that appears in the script's settings window. For example, this line "
                         "creates a length setting that starts at twenty.", show='len = input.int(20, "Length")'),
                dict(say="Then the average uses that setting instead of a fixed number. Now you can try ten, or fifty, "
                         "with a click.", show="ma = ta.sma(close, len)"),
                dict(say="The overlay setting decides where the script is drawn. True puts it on the price chart. False "
                         "gives it its own panel below, like many oscillators.", show="overlay: on the chart, or below it"),
                dict(say="Be careful with inputs, though. Trying many settings until the past looks perfect is how "
                         "overfitting starts, as in the backtesting lessons.", show="Many settings tried = overfit risk"),
            ]),
            dict(id="community", chapter="Community scripts", kind="cards", fixed=True,
                 heading="Community scripts: use with care", segs=[
                     dict(say="You don't have to write every script yourself.", show=None),
                     dict(say="At the time of recording, TradingView says users have published more than one hundred "
                              "and fifty thousand community scripts, and about half are open-source.",
                          show="150,000+ community scripts (TradingView)"),
                     dict(say="Open-source means you can read the code. That's a big advantage. You can check what the "
                              "script really does, instead of trusting its name.", show="Open-source: you can read the code"),
                     dict(say="A popular script isn't automatically a good one. Many simply re-draw old ideas with new "
                              "names and colours.", show="Popular doesn't mean proven"),
                     dict(say="Be very careful with anyone selling a script with screenshots of perfect results. Past "
                              "charts can be chosen to look good, and no script works every time.",
                          show="Perfect screenshots prove nothing"),
                     dict(say="A good habit: add the script, read its description and code, and test it on past charts "
                              "before it influences a single trade.", show="Read it, test it, then decide"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common beginner mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with indicators.", show=None),
                dict(say="One: stacking many indicators on one chart. They often show the same information, just in "
                         "different colours.", show="1. Too many indicators"),
                dict(say="Two: treating a line as a signal. An indicator is a calculation from past prices, not a "
                         "prediction.", show="2. Treating a line as a forecast"),
                dict(say="Three: copying code you don't understand. If you can't explain each line, you can't trust "
                         "it.", show="3. Copying code you can't explain"),
                dict(say="Four: judging a script by the live bar. Its value there can still change before the bar "
                         "closes.", show="4. Trusting the unfinished bar"),
                dict(say="And five: skipping the test. Every script should be checked on past charts, and on demo, "
                         "before you rely on it.", show="5. No testing before use"),
            ]),
            dict(id="routine", chapter="A practice routine", kind="flow", heading="Your first Pine practice",
                 nodes=[("Open", "The Pine Editor"), ("Write", "The four lines"), ("Add", "To a chart"),
                        ("Compare", "With built-in average"), ("Change", "One input, then note")],
                 segs=[
                     dict(upto=0, say="Here's a short practice routine you can try on a free account. First, open the "
                                      "Pine Editor."),
                     dict(upto=1, say="Write the four lines from this lesson. If there's a typing mistake, the editor "
                                      "shows an error message. Reading those messages is part of learning."),
                     dict(upto=2, say="Add the script to a chart, on any market and timeframe."),
                     dict(upto=3, say="Then add TradingView's built-in simple moving average, with the same length. The "
                                      "two lines should sit exactly on top of each other. That's your first check."),
                     dict(upto=4, say="Finally, change one input, like the length, and write down what changed on the "
                                      "chart."),
                     dict(upto=4, note="Open \u2192 write \u2192 add \u2192 compare \u2192 change one thing.",
                          say="Small steps, one change at a time, and a written note each time. That's how you'll "
                              "build every script in this playlist."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Closes: 10, 11, 12, 11, 13. What is the 5-bar simple average?",
                          options=["11.4", "12", "57"], answer=0, tag="THE AVERAGE"),
                     dict(text="Which kind of script simulates trades and shows a results report?",
                          options=["An indicator", "A strategy", "A drawing"], answer=1, tag="SCRIPT TYPE"),
                     dict(text="On which bar can an indicator's value still change?",
                          options=["The first bar", "Any past bar", "The live bar"], answer=2, tag="THE LIVE BAR"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The last five closes are ten, eleven, twelve, eleven and "
                             "thirteen. What is the five-bar simple average? A, eleven point four. B, twelve. Or C, "
                             "fifty seven.",
                          "The answer is A, eleven point four.",
                          "Add the five closes to get fifty seven, then divide by five. Fifty seven is the total, not "
                          "the average.") +
                       _q(1, "Question two. Which kind of script simulates trades and shows a results report? A, an "
                             "indicator. B, a strategy. Or C, a drawing.",
                          "The answer is B, a strategy.",
                          "A strategy places pretend orders through the simulator and shows a report. An indicator "
                          "only calculates and draws.") +
                       _q(2, "Question three. On which bar can an indicator's value still change? A, the first bar. B, "
                             "any past bar. Or C, the live bar.",
                          "The answer is C, the live bar.",
                          "On past bars the prices are final. On the live bar, the high, low and close keep moving "
                          "until it closes.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="TradingView is a charting platform with drawings, alerts, paper trading, and its own script "
                         "language.", show="TradingView: charts, alerts, scripts"),
                dict(say="Pine Script is that language. At the time of recording, it's on version six, and scripts run "
                         "on TradingView's servers.", show="Pine Script v6, runs on their servers"),
                dict(say="Indicators calculate and draw. Strategies simulate trades and show a report. Neither trades "
                         "real money by itself.", show="Indicators draw, strategies simulate"),
                dict(say="A script runs bar by bar. Past bars are final, but the live bar keeps changing until it "
                         "closes.", show="Bar by bar: the live bar can change"),
                dict(say="Read every script you use, change one setting at a time, and test before you trust it.",
                     show="Read it, test it, then trust it"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll cover Pine Script strategies and closed-bar confirmation: "
                         "how to test rules without acting on bars that haven't finished.",
                     show="Next: Pine Strategies + Closed-Bar Confirmation"),
                dict(say="All these lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-71
    "a71_pine_strategies_closed_bar": dict(
        code="A-71", track="A", topics=[468, 469], playlist=PRO_LAB,
        title="Pine Script Strategies and Closed-Bar Confirmation",
        titles=["Pine Script Strategies and Repainting: Why You Should Wait for the Bar to Close",
                "TradingView Strategy Tester Explained: Fills, Costs and Closed-Bar Signals (Pro Lab 10)",
                "What Is Repainting? Closed-Bar Confirmation in Pine Script, Explained Simply"],
        thumb=("WAIT FOR", "THE BAR", "TO CLOSE"), thumb_tag="PRO LAB 10",
        thumb_setup="body_close", panel_tag="PRO LAB\nlesson 10",
        level="Pro Lab: Backtesting & Algo - lesson 10", seo_setup="body_close",
        facts_checked="2026-12-05",
        sources=[("TradingView - Pine Script strategies", "https://www.tradingview.com/pine-script-docs/concepts/strategies/"),
                 ("TradingView - Repainting", "https://www.tradingview.com/pine-script-docs/concepts/repainting/"),
                 ("TradingView - Welcome to Pine Script v6", "https://www.tradingview.com/pine-script-docs/welcome/")],
        extra_tags=["pine script strategy", "tradingview strategy tester", "repainting indicator",
                    "barstate.isconfirmed", "closed bar confirmation", "pine script repainting",
                    "broker emulator tradingview", "backtest commission slippage", "pine script for beginners"],
        hashtags=["#pinescript", "#tradingview", "#backtesting", "#algotrading"],
        summary=("Lesson 10 of the Pro Lab: Backtesting & Algo playlist. Learn what a Pine Script strategy adds to an "
                 "indicator, when TradingView's simulator fills its orders, and why costs belong in every test. Then "
                 "see what repainting is, why a signal on an unfinished bar can vanish, and how closed-bar "
                 "confirmation avoids it, with example numbers. Facts checked on TradingView's own documentation at "
                 "the time of recording. Education only, not financial advice."),
        objectives=["What a strategy script adds, in four short lines",
                    "When the simulator fills orders, and what it assumes",
                    "Why commission and slippage settings matter",
                    "What repainting is, and why live-bar signals vanish",
                    "Closed-bar confirmation, and what it costs you",
                    "Other repainting traps, a checklist, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="body_close", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, say="This chart is an illustrative example. Price keeps pushing up into a resistance "
                                       "level, the same line again and again."),
                     dict(phase=2, say="Then one candle pokes above it. While that candle was still live, a script "
                                       "checking the current price would have shouted: breakout, buy now."),
                     dict(phase=2, say="But the candle closed back below the level. On the finished chart, that buy "
                                       "signal is simply gone, as if it never happened."),
                     dict(phase=3, say="Later, a candle closes with its whole body above the level. That signal sits on "
                                       "a finished bar, so it can't disappear."),
                     dict(phase=6, say="In this lesson you'll learn how Pine Script strategies test rules like this, "
                                       "and how to make sure your script only acts on bars that have closed."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a strategy script adds to an indicator, in a few short lines.",
                     show="What a strategy script adds"),
                dict(say="Then when TradingView's simulator fills orders, and why costs must be part of the test.",
                     show="When orders fill, and costs"),
                dict(say="Next, repainting: why a signal on an unfinished bar can vanish.",
                     show="Repainting: vanishing signals"),
                dict(say="Then closed-bar confirmation, what it fixes, and what it costs you.",
                     show="Closed-bar confirmation"),
                dict(say="Finally, other repainting traps, a checklist, common mistakes, and a quiz.",
                     show="Traps, a checklist, and a quiz"),
            ]),
            dict(id="adds", chapter="What a strategy adds", kind="cards", heading="What a strategy adds", segs=[
                dict(say="In the last lesson, you met indicator scripts, which calculate and draw. A strategy script "
                         "goes one step further.", show=None),
                dict(say="A strategy simulates trades. It places pretend orders on past bars, and on new bars as they "
                         "arrive, following your written rules.", show="Simulates trades on past and new bars"),
                dict(say="Those orders go to a simulator that TradingView calls the broker emulator. It decides when "
                         "and at what price each pretend order fills.", show="Orders go to the 'broker emulator'"),
                dict(say="Under the chart, a strategy report appears, with results like total profit or loss, the "
                         "biggest drawdown, and a list of every simulated trade.", show="A report: results + trade list"),
                dict(say="So a strategy is a backtesting tool. It shows how exact rules behaved on past data. It "
                         "doesn't trade real money by itself.", show="A testing tool, not real trading"),
                dict(say="And remember the backtesting lessons. A good-looking report is evidence about the past, "
                         "not a promise about the future.", show="Evidence, not a promise"),
            ]),
            dict(id="lines", chapter="A strategy in 4 lines", kind="cards", fixed=True,
                 heading="A strategy, in four short lines", segs=[
                     dict(say="Here's the core of a simple strategy. Again, there's no need to type along. Just follow "
                              "the idea.", show=None),
                     dict(say="First, the script calls itself a strategy instead of an indicator. That one word switches "
                              "on the trading commands and the report.", show='strategy("My test", overlay = true)'),
                     dict(say="Next, a rule. Here: if the close crosses above a moving average, named m a, as in the "
                              "last lesson.", show="if ta.crossover(close, ma)"),
                     dict(say="Then the order. Enter a long position, and give that entry a name, here simply Long.",
                          show='    strategy.entry("Long", strategy.long)'),
                     dict(say="And the exit: a stop and a target for that entry, at prices your rules worked out, here "
                              "called s and t.", show='strategy.exit("Exit", "Long", stop = s, limit = t)'),
                     dict(say="That's a complete rule set: when to get in, where you're wrong, and where you take "
                              "profit. Exactly what you'd write in a trading plan.", show="Entry, stop, target = a plan"),
                 ]),
            dict(id="fills", chapter="When orders fill", kind="pattern", heading="Signal on the close, fill on the next open",
                 noise=0.02,
                 path=[[0, 0.40], [3, 0.47], [5, 0.42], [8, 0.48], [10, 0.43], [13, 0.50], [14, 0.56], [16, 0.60],
                       [18, 0.57], [21, 0.66], [23, 0.64]],
                 marks=[dict(kind="hline", y=0.505, label="LEVEL", color="level", x1=16, phase=1),
                        dict(kind="point", at=14, where="high", label="signal: this bar closes above", color="up",
                             phase=2),
                        dict(kind="point", at=15, where="low", label="filled at this bar's open", color="entry",
                             phase=3)],
                 segs=[
                     dict(upto=13, phase=1, say="When does a pretend order actually fill? This is an illustrative example. "
                                                "Price is moving under a level."),
                     dict(upto=15, phase=2, say="By default, a strategy does its calculations when each bar closes. So "
                                                "the rule only sees this bar's close above the level once the bar is "
                                                "finished."),
                     dict(upto=16, phase=3, say="The order is then filled at the next possible price, which is the open of "
                                                "the next bar. Not at the close that gave the signal."),
                     dict(upto=24, phase=3, say="That's realistic. In real life, you can't buy at a price that has "
                                                "already gone. A test that fills at the signal bar's own close is "
                                                "quietly cheating."),
                 ]),
            dict(id="emulator", chapter="What the simulator assumes", kind="compare",
                 heading="Simulator vs real market", cols=["", "The simulator assumes", "The real market"],
                 rows=[["Inside a bar", "A simple path from O, H, L, C", "Many moves you can't see"],
                       ["Stops and limits", "Any price in the bar can fill", "Gaps and jumps can skip you"],
                       ["Your size", "Filled in full", "May be filled in parts"],
                       ["Costs", "Only what you enter", "Fees, spread, slippage"]],
                 segs=[
                     dict(rows=0, say="The simulator has to make guesses, because past bars only store four prices: open, "
                                      "high, low and close. Here's how its guesses compare with real life."),
                     dict(rows=1, say="Inside a bar, it assumes a simple path. For example, if the open is nearer the high, "
                                      "it assumes price went up to the high first, then down to the low."),
                     dict(rows=2, say="For stops and limits, it assumes any price within the bar's range was available. "
                                      "In real markets, fast moves and gaps can jump right past your price."),
                     dict(rows=3, say="It fills your whole size. A real order, especially a big one, can be filled in "
                                      "pieces, or not at all."),
                     dict(rows=4, say="And it only includes the costs you type into the settings. Leave them out, and the "
                                      "results look better than anything you could really get."),
                     dict(rows=4, say="Some higher plans can use more detailed price data inside each bar, which helps. "
                                      "But no simulator is the real market. Expect live results to be somewhat worse."),
                 ]),
            dict(id="costs", chapter="Costs in the settings", kind="compare", fixed=True,
                 heading="Example: the same test, with costs", cols=["", "Example numbers"],
                 rows=[["Trades in the test", "100"], ["Result before costs", "+$1,000"],
                       ["Commission, $2 per trade", "100 \u00d7 $2 = \u2212$200"],
                       ["Slippage, $5 per trade", "100 \u00d7 $5 = \u2212$500"], ["Result after costs", "+$300"]],
                 segs=[
                     dict(rows=0, say="Let's see why the cost settings matter so much. These are made-up example numbers, "
                                      "not real fees. Check your own broker for real costs."),
                     dict(rows=1, say="A strategy test takes one hundred trades."),
                     dict(rows=2, say="Before costs, the report shows plus one thousand dollars. It looks good."),
                     dict(rows=3, say="Now add a commission of two dollars per trade. One hundred trades cost two hundred "
                                      "dollars."),
                     dict(rows=4, say="Then slippage, the gap between the price you wanted and the price you got. Say five "
                                      "dollars per trade. That's another five hundred dollars."),
                     dict(rows=5, say="After costs, plus three hundred dollars. Seventy percent of the profit was eaten by "
                                      "costs. Always enter realistic costs in a strategy's settings, never zero."),
                 ]),
            dict(id="repaint", chapter="What is repainting?", kind="cards", heading="What is repainting?", segs=[
                dict(say="Now the big topic of this lesson: repainting.", show=None),
                dict(say="TradingView describes repainting as a script behaving differently on past bars than it did "
                         "live. What you saw in real time isn't what the finished chart shows.",
                     show="REPAINTING: live and history disagree"),
                dict(say="It's extremely common. Even well-known indicators can show changing values on the live bar, "
                         "because the close keeps moving until the bar ends.", show="Very common, even in popular tools"),
                dict(say="That isn't always a problem. If you only use a tool to look at the chart, and you know how it "
                         "behaves, you can live with it.", show="Not always a problem for viewing"),
                dict(say="It becomes a real problem when a signal triggers an order or an alert. A signal that vanishes "
                         "a minute later can still leave you in a real trade.", show="Dangerous for orders and alerts"),
                dict(say="And it ruins backtests. Past bars only show the signals that survived, so the test looks better "
                         "than what you'd have lived through.", show="Backtests show only the survivors"),
            ]),
            dict(id="anatomy", chapter="One bar, two moments", kind="anatomy", heading="The same bar, at two moments",
                 candles=[dict(o=0.40, h=0.72, l=0.38, c=0.70, name="MID-BAR"),
                          dict(o=0.40, h=0.72, l=0.36, c=0.45, name="AT THE CLOSE")],
                 segs=[
                     dict(upto=1, tags=[], say="Here's why live-bar signals vanish. These two candles are the same bar, "
                                               "seen at two moments. This is an illustrative example."),
                     dict(upto=1, tags=["close"], say="Half-way through the bar, price is near the top. A script reads the "
                                                      "close as the latest price, so it sees a strong up candle, and its "
                                                      "rule fires."),
                     dict(upto=2, tags=["close", "1:close"], say="By the end of the bar, sellers pushed price back down. "
                                                                 "The real close is much lower than it was mid-bar."),
                     dict(upto=2, tags=["1:close", "1:upper wick"], say="What's left is a long upper wick. On the finished "
                                                                        "chart, the rule's condition was never true. The "
                                                                        "signal repainted away."),
                     dict(upto=2, tags=["1:close"], say="That's the key lesson. On the live bar, the close isn't a close "
                                                        "yet. It's just the latest price."),
                 ]),
            dict(id="confirm", chapter="Closed-bar confirmation", kind="cards", fixed=True,
                 heading="Closed-bar confirmation", segs=[
                     dict(say="The fix is called closed-bar confirmation: only act on bars that have finished.",
                          show=None),
                     dict(say="Pine Script has a built-in value for this. It's true only on the bar's final update, when "
                              "it closes and its prices are confirmed.", show="barstate.isconfirmed"),
                     dict(say="So you add it to your rule. Now the signal only counts once the bar has closed.",
                          show="signal = crossUp and barstate.isconfirmed"),
                     dict(say="Another common way is to use the previous bar. The square brackets with a one mean: the "
                              "value one bar ago, which is already final.", show="signal = crossUp[1]"),
                     dict(say="There's a price for this, and TradingView's own guide says so plainly. Signals come later "
                              "than with a repainting script. You can't have both.", show="The cost: signals come later"),
                     dict(say="Later but real usually beats early but imaginary. And your backtest finally matches what "
                              "you could have done live.", show="Later, but real and testable"),
                 ]),
            dict(id="example", chapter="Mid-bar vs closed-bar", kind="compare", fixed=True,
                 heading="Example: 20 mid-bar signals", cols=["", "Act mid-bar", "Wait for the close"],
                 rows=[["Signals taken", "20", "12"], ["Vanished before the close", "8", "0"],
                       ["Entry price", "Sooner", "About 0.5 points later"],
                       ["Matches the backtest?", "Often not", "Much closer"]],
                 segs=[
                     dict(rows=0, say="Let's compare the two approaches with example numbers. Imagine a rule that fired "
                                      "twenty times while bars were still live."),
                     dict(rows=1, say="Acting mid-bar, you take all twenty. Waiting for the close, only twelve signals are "
                                      "still there."),
                     dict(rows=2, say="So eight of the twenty vanished before their bar closed. Acting mid-bar, you were "
                                      "in eight trades your rules never really gave."),
                     dict(rows=3, say="The price of waiting: in this example, the closed-bar entries came about half a "
                                      "point later on average."),
                     dict(rows=4, say="And the big one. The closed-bar trades are the same ones a backtest would show. The "
                                      "mid-bar trades often aren't, so the test can't tell you what you really did."),
                 ]),
            dict(id="traps", chapter="Other repainting traps", kind="cards", heading="Other repainting traps", segs=[
                dict(say="Unfinished bars are the most common cause, but not the only one. Here are other traps to know "
                         "about.", show=None),
                dict(say="Higher-timeframe data. A script on a five-minute chart that asks for the daily bar can see a "
                         "day that isn't finished yet. Use the last completed value instead.",
                     show="Higher-timeframe values: use the last closed one"),
                dict(say="Swing points. A swing high can only be confirmed a few bars later. Some scripts then draw it "
                         "back in the past, so it looks like it was known at the time.", show="Swing points drawn into the past"),
                dict(say="Strategies set to recalculate on every price tick. Live, they act mid-bar. On past bars, they "
                         "can't, so the test and live trading disagree.", show="Recalculating on every tick"),
                dict(say="Special chart types, like Heikin Ashi. Their candles aren't real prices, so TradingView "
                         "recommends standard candles when you test a strategy.", show="Test on standard candles"),
            ]),
            dict(id="checklist", chapter="A strategy checklist", kind="flow", heading="Before you trust a strategy test",
                 nodes=[("Standard", "Normal candles"), ("Closed bars", "Confirmed signals"), ("Costs", "Fees + slippage"),
                        ("Trade list", "Check by eye"), ("Forward", "Paper trade it")],
                 segs=[
                     dict(upto=0, say="Here's a checklist before you trust any strategy report. First, test on standard "
                                      "candles, not special chart types."),
                     dict(upto=1, say="Second, make sure every signal uses closed bars, or the previous bar."),
                     dict(upto=2, say="Third, enter realistic costs: commission and slippage. Never leave them at zero."),
                     dict(upto=3, say="Fourth, open the list of trades and check a handful by eye on the chart. Does each "
                                      "one really follow your rules?"),
                     dict(upto=4, say="Fifth, run it forward on paper, on new bars, and compare with the report."),
                     dict(upto=4, note="Standard \u2192 closed bars \u2192 costs \u2192 trade list \u2192 forward.",
                          say="If live behaviour and the report disagree, believe the live behaviour, and find out why "
                              "before going any further."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with strategies.", show=None),
                dict(say="One: trusting a report with no costs entered.", show="1. No costs in the settings"),
                dict(say="Two: acting on live-bar signals, then wondering why the backtest looks so different.",
                     show="2. Acting on unfinished bars"),
                dict(say="Three: tuning the settings again and again until the report looks perfect. That's "
                         "overfitting, as in the backtesting lessons.", show="3. Tuning until it looks perfect"),
                dict(say="Four: judging a strategy on very few trades. A great result from fifteen trades can easily "
                         "be luck.", show="4. Too few trades"),
                dict(say="And five: going from a nice report straight to real money, without a forward test on paper.",
                     show="5. Skipping the paper test"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A buy signal appears mid-bar, then the bar closes back below the level. What happened?",
                          options=["The signal repainted", "The order filled perfectly", "Nothing changed"], answer=0,
                          tag="REPAINTING"),
                     dict(text="100 trades, +$1,000 before costs, $7 per trade in costs. Result after costs?",
                          options=["+$300", "+$930", "\u2212$300"], answer=0, tag="COSTS"),
                     dict(text="With default settings, a signal on a bar's close is filled when?",
                          options=["At that same close", "At the next bar's open", "A day later"], answer=1,
                          tag="FILLS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A buy signal appears in the middle of a bar, then the bar closes "
                             "back below the level. What happened? A, the signal repainted. B, the order filled "
                             "perfectly. Or C, nothing changed.",
                          "The answer is A, the signal repainted.",
                          "The rule was only true mid-bar. On the finished bar, it never happened. Closed-bar "
                          "confirmation prevents this.") +
                       _q(1, "Question two. A test has one hundred trades and makes plus one thousand dollars before costs. "
                             "Costs are seven dollars per trade. What's the result after costs? A, plus three hundred "
                             "dollars. B, plus nine hundred and thirty dollars. Or C, minus three hundred dollars.",
                          "The answer is A, plus three hundred dollars.",
                          "One hundred trades times seven dollars is seven hundred dollars of costs. One thousand minus "
                          "seven hundred leaves three hundred.") +
                       _q(2, "Question three. With default settings, when is a signal on a bar's close filled? A, at that "
                             "same close. B, at the next bar's open. Or C, a day later.",
                          "The answer is B, at the next bar's open.",
                          "The strategy sees the close only when the bar has finished, so the next available price is "
                          "the next bar's open.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A strategy script simulates trades through the broker emulator, and shows a report. It's a "
                         "testing tool.", show="Strategies simulate trades and report"),
                dict(say="By default, a signal on a bar's close fills at the next bar's open. The simulator's guesses "
                         "are simpler than real markets.", show="Signal on close, fill on next open"),
                dict(say="Always enter realistic costs. They can eat most of a test's profit.",
                     show="Realistic costs, never zero"),
                dict(say="Repainting means live and history disagree. Signals on unfinished bars can vanish.",
                     show="Repainting: unfinished bars lie"),
                dict(say="Use closed-bar confirmation, or the previous bar. Signals come later, but they're real.",
                     show="Confirm on closed bars"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at alerts and webhooks: how a script can send you a "
                         "message, or send one to another program, and the safety rules that come with it.",
                     show="Next: Alerts and Webhooks"),
                dict(say="All these lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-72
    "a72_alerts_webhooks": dict(
        code="A-72", track="A", topics=[470, 471], playlist=PRO_LAB,
        title="Alerts and Webhooks",
        titles=["TradingView Alerts and Webhooks Explained for Beginners (Pro Lab 11)",
                "How TradingView Webhooks Work: From Alert to Your Server, Safely",
                "Alerts and Webhooks for Trading Automation: Settings, Limits and Safety Rules"],
        thumb=("ALERTS &", "WEBHOOKS", "EXPLAINED"), thumb_tag="PRO LAB 11",
        thumb_setup="breakout_retest", panel_tag="PRO LAB\nlesson 11",
        level="Pro Lab: Backtesting & Algo - lesson 11", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("TradingView - How to configure webhook alerts",
                  "https://www.tradingview.com/support/solutions/43000529348-about-webhooks/"),
                 ("TradingView - Learn how to configure alerts",
                  "https://www.tradingview.com/support/solutions/43000763312-learn-how-to-configure-alerts/"),
                 ("TradingView - Pine Script alerts", "https://www.tradingview.com/pine-script-docs/concepts/alerts/"),
                 ("TradingView - Plans and features", "https://www.tradingview.com/pricing/"),
                 ("MDN - POST request method", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/POST")],
        extra_tags=["tradingview alerts", "tradingview webhook", "what is a webhook", "webhook trading",
                    "once per bar close alert", "pine script alert", "trading automation for beginners",
                    "tradingview alert settings", "algo trading safety"],
        hashtags=["#tradingview", "#webhooks", "#algotrading", "#tradingforbeginners"],
        summary=("Lesson 11 of the Pro Lab: Backtesting & Algo playlist. Learn what a trading alert is, the main "
                 "alert types and trigger settings on TradingView, and what a webhook is: an HTTP message sent to a "
                 "web address you choose. See the rules TradingView lists for webhooks, why the trigger setting can "
                 "multiply orders, with example numbers, and the safety rules for automation. Checked on "
                 "TradingView's help pages at the time of recording; plans and features can change. Education only, "
                 "not financial advice."),
        objectives=["What an alert is, and where it runs",
                    "Alert types and the trigger settings",
                    "What a webhook is, and how its message travels",
                    "The webhook rules and limits TradingView lists",
                    "How one setting can multiply your orders",
                    "Safety rules, a practice routine, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="Let the platform watch for you", noise=0.02,
                 path=[[0, 0.35], [4, 0.45], [6, 0.40], [10, 0.50], [12, 0.46], [16, 0.54], [18, 0.50], [20, 0.60],
                       [22, 0.64], [24, 0.62]],
                 marks=[dict(kind="hline", y=0.575, label="YOUR ALERT LEVEL", color="level", phase=1),
                        dict(kind="point", at=20, where="high", label="closes above: alert", color="accent", phase=2),
                        dict(kind="text", x=12, y=0.24, text="a message goes to your phone, or to a program",
                             color="accent", size=22, phase=3)],
                 segs=[
                     dict(upto=19, phase=1, say="You can't stare at charts all day. This is an illustrative example. You "
                                                "care about one level, and you want to know when price closes above it."),
                     dict(upto=21, phase=2, say="So instead of watching, you set an alert. When a candle closes above the "
                                                "level, the alert triggers."),
                     dict(upto=25, phase=3, say="It can send a notification to you. Or, with a webhook, it can send a "
                                                "message to another program, which is the first step of automation."),
                     dict(upto=25, phase=3, say="In this lesson you'll learn how alerts and webhooks work, the settings "
                                                "and limits that matter, and the safety rules, because automation "
                                                "multiplies mistakes just as fast as it multiplies work."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what an alert is, and where it actually runs.", show="What an alert is"),
                dict(say="Then the alert types, and the trigger settings that decide how often it fires.",
                     show="Alert types and trigger settings"),
                dict(say="Next, what a webhook is, and how its message travels to a server.",
                     show="What a webhook is"),
                dict(say="Then the rules and limits TradingView lists for webhooks, and what can go wrong.",
                     show="Webhook rules, and what goes wrong"),
                dict(say="Finally, safety rules, a practice routine, and a quiz.", show="Safety, practice, and a quiz"),
            ]),
            dict(id="alert", chapter="What is an alert?", kind="cards", heading="What is an alert?", segs=[
                dict(say="Let's start simple.", show=None),
                dict(say="An alert is a condition you ask the platform to watch for you. For example: tell me when "
                         "price closes above this level.", show="ALERT: a condition watched for you"),
                dict(say="On TradingView, alerts run on TradingView's own servers, around the clock. They keep working "
                         "even when your computer is off and you're logged out.", show="Runs on their servers, 24/7"),
                dict(say="When the condition is met, the alert triggers, and sends a message. That can be a pop-up, an "
                         "app notification, an email, or a webhook.", show="Triggers, then sends a message"),
                dict(say="One detail surprises many people. When you create an alert from a script, a copy of the script "
                         "and its settings is saved with the alert.", show="The alert saves a copy of the script"),
                dict(say="So if you later edit the script, the running alert doesn't change. You have to delete it and "
                         "create a new one.", show="Edited the script? Re-create the alert"),
            ]),
            dict(id="types", chapter="Alert types", kind="compare", heading="The main alert types",
                 cols=["Type", "Watches", "Example"],
                 rows=[["Price alert", "The price itself", "Price crosses a level"],
                       ["Indicator alert", "A script's value", "Average crosses up"],
                       ["Strategy alert", "A strategy's orders", "Its simulated order fills"],
                       ["Drawing alert", "A line you drew", "Price touches a trendline"]],
                 segs=[
                     dict(rows=0, say="Here are the main alert types you'll meet. Menus can change between versions, but "
                                      "the ideas stay the same."),
                     dict(rows=1, say="A price alert watches the price itself. For example, price crossing a level."),
                     dict(rows=2, say="An indicator alert watches a value from a script, like an average crossing above "
                                      "another. Script writers can also build their own alert messages."),
                     dict(rows=3, say="A strategy alert can trigger when the strategy's simulated orders fill, which is how "
                                      "many automation setups start."),
                     dict(rows=4, say="And a drawing alert watches a line you drew, like a trendline or a channel."),
                 ]),
            dict(id="trigger", chapter="Trigger settings", kind="compare", heading="How often should it trigger?",
                 cols=["Setting", "What it means", "Watch out"],
                 rows=[["Only once", "Fires one time, then stops", "Easy to miss the next one"],
                       ["Every time", "Fires each time it's true", "Can fire many times a bar"],
                       ["Once per bar", "First time in each bar", "Can fire on an unfinished bar"],
                       ["Once per bar close", "Only when the bar closes", "Later, but confirmed"]],
                 segs=[
                     dict(rows=0, say="The trigger setting decides how often an alert fires. It matters more than most "
                                      "beginners think."),
                     dict(rows=1, say="Only once fires one time, then the alert stops. Simple, but you'll miss the next "
                                      "time the condition happens."),
                     dict(rows=2, say="Every time fires whenever the condition is true. During one live bar, price can "
                                      "cross a level back and forth, so this can fire many times."),
                     dict(rows=3, say="Once per bar fires the first time in each bar. But that can be mid-bar, on an "
                                      "unfinished candle, so the signal can still vanish by the close."),
                     dict(rows=4, say="Once per bar close only fires when the bar has closed and the condition is still "
                                      "true. It's later, but it's confirmed, like closed-bar confirmation in the last "
                                      "lesson."),
                     dict(rows=4, say="There's also a once-per-minute option. For anything that might place an order, "
                                      "once per bar close is usually the safest place to start."),
                 ]),
            dict(id="webhook", chapter="What is a webhook?", kind="cards", heading="What is a webhook?", segs=[
                dict(say="Now the second half of this lesson: webhooks.", show=None),
                dict(say="A webhook is a message that one program sends to another, automatically, when something "
                         "happens. Here, the something is your alert.", show="WEBHOOK: an automatic message"),
                dict(say="It travels over the web, like a web page request. TradingView sends it as an H T T P post "
                         "request, to a web address you type into the alert.", show="An HTTP POST to your web address"),
                dict(say="The body of that request is your alert message. The program at that address reads it, and "
                         "decides what to do.", show="The body = your alert message"),
                dict(say="That program runs on a server: a computer that's always on and reachable from the internet. "
                         "Yours, or a service's.", show="Received by a server"),
                dict(say="Important: TradingView doesn't place the trade. It only sends the message. Everything after "
                         "that is up to the receiving program.", show="It only sends a message"),
            ]),
            dict(id="journey", chapter="The message's journey", kind="flow", heading="From alert to server",
                 nodes=[("Alert", "Condition met"), ("Send", "HTTP POST"), ("Server", "Your web address"),
                        ("Check", "Is it valid?"), ("Act", "Log, then act")],
                 segs=[
                     dict(upto=0, say="Let's follow one message. First, the alert's condition is met on TradingView's "
                                      "servers."),
                     dict(upto=1, say="TradingView sends an H T T P post request, with your message inside."),
                     dict(upto=2, say="It arrives at your web address, where a program is listening."),
                     dict(upto=3, say="The program checks it. Is it in the expected format? Is it a symbol and size you "
                                      "allow? Has this same message already been handled?"),
                     dict(upto=4, say="Only then does it act: first writing the message to a log, then doing its job, "
                                      "for example placing a paper order."),
                     dict(upto=4, note="Alert \u2192 send \u2192 server \u2192 check \u2192 log and act.",
                          say="Every arrow here can fail. Messages can be late, missing or repeated. A good receiver "
                              "expects that."),
                 ]),
            dict(id="message", chapter="The message itself", kind="cards", heading="What goes in the message?", segs=[
                dict(say="So what do you put in the message?", show=None),
                dict(say="The message is just text. By default it's a plain sentence, like: price crossed the level.",
                     show="By default: plain text"),
                dict(say="Most programs prefer a format called JSON. It's text arranged as names and values, which a "
                         "program can read reliably.", show="JSON: names and values"),
                dict(say="For example: symbol, example. Side, buy. Quantity, one. If the message is valid JSON, "
                         "TradingView labels it as JSON when it sends it.", show="symbol: EXAMPLE | side: buy | qty: 1"),
                dict(say="TradingView also offers placeholders, which fill in live values, like the price, when the "
                         "alert fires.", show="Placeholders fill in live values"),
                dict(say="Keep it short and exact, and agree the format with the receiving program before you start. "
                         "One typo can make every message unreadable.", show="Short, exact, agreed in advance"),
            ]),
            dict(id="rules", chapter="Webhook rules and limits", kind="compare", fixed=True,
                 heading="Webhook rules TradingView lists", cols=["Topic", "At the time of recording"],
                 rows=[["How it's sent", "An HTTP POST to your web address"], ["Ports", "Only 80 and 443 accepted"],
                       ["Time limit", "Cancelled if no reply in 3 seconds"],
                       ["Account security", "2-factor sign-in must be on"],
                       ["Delivery", "Can sometimes fail: check the alert log"],
                       ["Plans", "Not on the free plan; listed on paid plans"]],
                 segs=[
                     dict(rows=0, say="Here's what TradingView's own help pages say about webhooks, at the time of "
                                      "recording. These details can change, so check the help page yourself."),
                     dict(rows=1, say="The message is sent as an H T T P post request to the address you enter."),
                     dict(rows=2, say="Only the standard web ports, eighty and four four three, are accepted."),
                     dict(rows=3, say="If your server takes longer than three seconds to answer, the request is "
                                      "cancelled. So your receiver should reply quickly, then do the slow work after."),
                     dict(rows=4, say="Webhooks only work when two-factor sign-in is switched on for your account."),
                     dict(rows=5, say="TradingView says webhooks can occasionally fail to arrive, and shows a webhook "
                                      "status in the alert log."),
                     dict(rows=6, say="And plans. Webhook notifications aren't part of the free plan. They're listed on "
                                      "the paid plans. We're not recommending you buy anything. You can learn all of this, "
                                      "and practise alerts, without it."),
                 ]),
            dict(id="multiply", chapter="One setting, more orders", kind="compare", fixed=True,
                 heading="Example: one live bar, three settings", cols=["Trigger", "Messages", "Positions", "Risk at $50 each"],
                 rows=[["Every time", "4", "4", "$200"], ["Once per bar", "1", "1", "$50"],
                       ["Once per bar close", "1, only if still true", "0 or 1", "$0 or $50"]],
                 segs=[
                     dict(rows=0, say="Here's how one setting can multiply your orders. Example numbers only. During a "
                                      "single live bar, price crosses your level back and forth four times."),
                     dict(rows=1, say="With every time, that's four messages. If each one opens a position risking fifty "
                                      "dollars, you now risk two hundred dollars, four times your plan."),
                     dict(rows=2, say="With once per bar, one message, one position, fifty dollars. But it fired mid-bar, "
                                      "so the bar might still close back below your level."),
                     dict(rows=3, say="With once per bar close, there's one message only if the condition is still true at "
                                      "the close. So zero or one position, and it's on a confirmed bar."),
                     dict(rows=3, say="Same chart, same rule, same alert. One setting turned a fifty dollar plan into a two "
                                      "hundred dollar risk. That's what we mean by automation multiplying mistakes."),
                 ]),
            dict(id="wrong", chapter="What can go wrong", kind="compare", heading="What can go wrong",
                 cols=["Problem", "What happens", "Protection"],
                 rows=[["Alert fires twice", "A double order", "Receiver ignores repeats"],
                       ["Message never arrives", "A missed entry or exit", "Check the alert log"],
                       ["Server too slow", "Request cancelled", "Reply fast, work after"],
                       ["Script edited", "Old rules keep running", "Re-create the alert"],
                       ["Fired mid-bar", "Signal vanishes later", "Once per bar close"]],
                 segs=[
                     dict(rows=0, say="Let's list what can go wrong, so you can plan for it."),
                     dict(rows=1, say="An alert fires twice, or you set up the same alert twice. Without protection, that's "
                                      "a double order. The receiver must recognise repeats. That's a later lesson."),
                     dict(rows=2, say="A message never arrives. Then an entry, or worse, an exit, never happens. Check the "
                                      "alert log, and never let a webhook be your only stop-loss."),
                     dict(rows=3, say="Your server is too slow, so the request is cancelled. Reply quickly first, then "
                                      "process."),
                     dict(rows=4, say="You edited the script, but the old alert still runs the old copy. Re-create alerts "
                                      "after every change."),
                     dict(rows=5, say="And an alert fired mid-bar, then the signal vanished. Use once per bar close for "
                                      "anything that trades."),
                 ]),
            dict(id="safety", chapter="Safety rules", kind="cards", heading="Safety rules for webhooks", segs=[
                dict(say="Here are the safety rules to follow from day one.", show=None),
                dict(say="Never put passwords or account keys in the alert message. TradingView's help page warns about "
                         "this directly.", show="No passwords or keys in messages"),
                dict(say="Treat every incoming message as untrusted. Your web address can be found or guessed, so the "
                         "receiver should check each message carefully.", show="Treat every message as untrusted"),
                dict(say="TradingView publishes the internet addresses it sends webhooks from. A receiver can reject "
                         "messages that come from anywhere else.", show="Accept only the expected senders"),
                dict(say="Set hard limits in the receiver: allowed symbols, a maximum size, and a maximum number of "
                         "orders per day.", show="Hard limits: symbols, size, count"),
                dict(say="Keep your real stop-loss at the broker, placed with the entry. Don't rely on a future message "
                         "to get you out.", show="Real stops live at the broker"),
                dict(say="And start on paper only. Weeks of paper messages, logged and checked, before any real money.",
                     show="Paper first, for weeks"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="Practise alerts step by step",
                 nodes=[("Notify", "Alerts to you only"), ("Bar close", "Use that trigger"), ("Log", "Write each one down"),
                        ("Test hook", "To a test server"), ("Paper", "Paper orders only")],
                 segs=[
                     dict(upto=0, say="Here's a safe way to practise. Start with alerts that only notify you. No webhooks "
                                      "yet. These work on a free account too, within its limits."),
                     dict(upto=1, say="Use once per bar close, and see how often your condition really fires."),
                     dict(upto=2, say="Write every alert down, with the time and the chart, and check that each one matches "
                                      "your rules."),
                     dict(upto=3, say="Later, if you use webhooks, send them first to a test server that only records the "
                                      "messages. Nothing trades."),
                     dict(upto=4, say="Only after that, connect the receiver to a paper trading account, and keep watching "
                                      "the logs."),
                     dict(upto=4, note="Notify \u2192 bar close \u2192 log \u2192 test server \u2192 paper.",
                          say="Each step should run cleanly for a while before the next. If something surprises you, go "
                              "back a step."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with alerts and webhooks.", show=None),
                dict(say="One: using every time, or once per bar, for alerts that place orders.",
                     show="1. Live-bar triggers for orders"),
                dict(say="Two: editing a script and forgetting the old alert still runs the old copy.",
                     show="2. Forgetting to re-create alerts"),
                dict(say="Three: putting a password or account key inside the message.",
                     show="3. Secrets inside the message"),
                dict(say="Four: trusting that every webhook arrives, and never checking the alert log.",
                     show="4. Never checking the alert log"),
                dict(say="And five: connecting a brand-new receiver straight to a real account.",
                     show="5. Real money on day one"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price crosses your level 4 times in one bar. 'Every time' trigger, $50 risk each. Total risk?",
                          options=["$50", "$100", "$200"], answer=2, tag="MULTIPLIED"),
                     dict(text="What does TradingView send to your web address when a webhook alert fires?",
                          options=["A trade order", "An HTTP POST with your message", "Your password"], answer=1,
                          tag="THE WEBHOOK"),
                     dict(text="You edited your script. What happens to the alert you made before?",
                          options=["It updates itself", "It keeps the old copy", "It is deleted"], answer=1,
                          tag="OLD ALERTS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price crosses your level four times in one live bar. The trigger "
                             "is set to every time, and each message opens a position risking fifty dollars. What's the "
                             "total risk? A, fifty dollars. B, one hundred dollars. Or C, two hundred dollars.",
                          "The answer is C, two hundred dollars.",
                          "Four messages, four positions, four times fifty dollars. That's why once per bar close is "
                          "the safer setting.") +
                       _q(1, "Question two. What does TradingView send to your web address when a webhook alert fires? "
                             "A, a trade order. B, an H T T P post request with your message. Or C, your password.",
                          "The answer is B.",
                          "TradingView only sends the message. Whatever happens next is up to the program that "
                          "receives it.") +
                       _q(2, "Question three. You edited your script. What happens to an alert you created from it "
                             "before? A, it updates itself. B, it keeps running the old copy. Or C, it is deleted.",
                          "The answer is B, it keeps the old copy.",
                          "An alert saves a copy of the script and its settings. After changes, delete it and create "
                          "a new one.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="An alert is a condition watched for you on TradingView's servers. It saves a copy of the "
                         "script it came from.", show="Alerts run on their servers"),
                dict(say="The trigger setting decides how often it fires. Once per bar close is the safest start for "
                         "anything that trades.", show="Once per bar close for trading"),
                dict(say="A webhook is an H T T P post request carrying your message to a web address.",
                     show="Webhook = HTTP POST to your address"),
                dict(say="Webhooks have limits, can fail, and at the time of recording aren't on the free plan.",
                     show="Limits, failures, paid plans"),
                dict(say="No secrets in messages, hard limits in the receiver, real stops at the broker, and paper "
                         "first.", show="No secrets, hard limits, paper first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at Python market data and trading APIs: how programs "
                         "download prices, clean them, and talk to a broker safely.",
                     show="Next: Python Market Data and Trading APIs"),
                dict(say="All these lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-73
    "a73_python_data_trading_apis": dict(
        code="A-73", track="A", topics=[472, 473], playlist=PRO_LAB,
        title="Python Market Data and Trading APIs",
        titles=["Python for Trading Beginners: Market Data, Cleaning and Trading APIs (Pro Lab 13)",
                "How Trading APIs Work: Keys, Rate Limits and Paper Endpoints, Explained Simply",
                "Download and Clean Market Data with Python, Then Talk to a Broker API Safely"],
        thumb=("PYTHON", "DATA & APIs", "FOR TRADERS"), thumb_tag="PRO LAB 13",
        thumb_setup="impulse", panel_tag="PRO LAB\nlesson 13",
        level="Pro Lab: Backtesting & Algo - lesson 13", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("pandas - Working with missing data", "https://pandas.pydata.org/docs/user_guide/missing_data.html"),
                 ("pandas - Time series / date functionality", "https://pandas.pydata.org/docs/user_guide/timeseries.html"),
                 ("MDN - 429 Too Many Requests", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429"),
                 ("OWASP - Secrets Management Cheat Sheet",
                  "https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html")],
        extra_tags=["python for trading", "trading api tutorial", "market data python", "pandas stock data",
                    "api key security", "rate limit 429", "paper trading api", "algo trading for beginners",
                    "clean market data"],
        hashtags=["#python", "#algotrading", "#tradingapi", "#tradingforbeginners"],
        summary=("Lesson 13 of the Pro Lab: Backtesting & Algo playlist. Learn why traders use Python, how to "
                 "download and clean market data - duplicates, missing bars, bad prices, time zones and splits - with "
                 "a worked example, and the general shape of a broker or exchange trading API: keys, endpoints, rate "
                 "limits and paper (sandbox) endpoints. No broker is recommended; check your own provider's "
                 "documentation. Education only, not financial advice."),
        objectives=["Why traders use Python, and what pandas does",
                    "What an API is: requests, endpoints and replies",
                    "Cleaning data: duplicates, gaps, bad prices, splits",
                    "A worked data-cleaning example",
                    "Keys, rate limits and paper endpoints",
                    "Mistakes, a practice routine, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="One bad number in the data", noise=0.02,
                 path=[[0, 0.40], [4, 0.46], [6, 0.43], [10, 0.50], [12, 0.47], [13, 0.48], [14, 0.86], [15, 0.49],
                       [18, 0.55], [20, 0.52], [24, 0.60], [26, 0.58]],
                 marks=[dict(kind="point", at=14, where="high", label="one wrong price", color="stop", phase=2),
                        dict(kind="text", x=20, y=0.30, text="a backtest would treat it as real", color="accent",
                             size=22, phase=3)],
                 segs=[
                     dict(upto=13, phase=1, say="You've downloaded price data, and you're ready to test a strategy. This "
                                                "is an illustrative example made from made-up data."),
                     dict(upto=16, phase=2, say="But look at this spike. Price jumps far above everything around it, then "
                                                "straight back. In real data, a spike like this is often just an error."),
                     dict(upto=27, phase=3, say="A backtest doesn't know that. It might fill a target at that impossible "
                                                "price, and your results would look better than reality."),
                     dict(upto=27, phase=3, say="In this lesson you'll learn how Python helps you download and clean "
                                                "market data, and the general shape of a trading API, the doorway between "
                                                "your program and a broker."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why so many traders use Python, and the tool most of them use for tables of prices.",
                     show="Why Python, and pandas"),
                dict(say="Then what an API is, in plain words.", show="What an API is"),
                dict(say="Next, the common problems in market data, and a worked cleaning example.",
                     show="Cleaning market data"),
                dict(say="Then the shape of a trading API: keys, rate limits and paper endpoints.",
                     show="Keys, rate limits, paper endpoints"),
                dict(say="Finally, common mistakes, a practice routine, and a quiz.", show="Mistakes, practice, a quiz"),
            ]),
            dict(id="python", chapter="Why Python?", kind="cards", heading="Why Python?", segs=[
                dict(say="Let's start with the language.", show=None),
                dict(say="Python is a free, general-purpose programming language. It's known for being readable, which "
                         "makes it popular with beginners.", show="Free, readable, beginner-friendly"),
                dict(say="Unlike Pine Script, it isn't tied to one charting platform. It runs on your own computer, or "
                         "on a server you control.", show="Not tied to one platform"),
                dict(say="For prices, most people use a free library called pandas. It holds data as tables, with a "
                         "row per bar and a column per value.", show="pandas: prices as tables"),
                dict(say="With pandas you can read a file of prices, find and fix problems, change a timeframe, and "
                         "calculate things like averages.", show="Read, clean, resample, calculate"),
                dict(say="And Python can send requests over the internet, which is how it talks to data providers and "
                         "brokers. That's the API part.", show="It can also talk to APIs"),
            ]),
            dict(id="api", chapter="What is an API?", kind="cards", heading="What is an API?", segs=[
                dict(say="So, what is an API?", show=None),
                dict(say="API stands for application programming interface. It's a set of rules that lets one program "
                         "ask another program for something.", show="API: how programs talk to each other"),
                dict(say="Think of a waiter. You don't walk into the kitchen. You give the waiter your order in a "
                         "fixed format, and they bring back the result.", show="Like a waiter: order in, result out"),
                dict(say="Your program sends a request to a web address, called an endpoint. For example, one endpoint "
                         "for prices, another for your orders.", show="ENDPOINT: an address for one job"),
                dict(say="The reply usually comes back as JSON, the names-and-values text format from the webhooks "
                         "lesson, plus a status code that says whether it worked.", show="Reply: JSON + a status code"),
                dict(say="A market data API only reads information. A trading API can also change things in your "
                         "account, like placing orders. That's why it needs much more care.", show="Data reads. Trading acts."),
            ]),
            dict(id="pipeline", chapter="A data pipeline", kind="flow", heading="From download to clean data",
                 nodes=[("Request", "Ask for bars"), ("Save raw", "Keep the original"), ("Check", "Find problems"),
                        ("Clean", "Fix or mark"), ("Save clean", "A separate copy")],
                 segs=[
                     dict(upto=0, say="Here's a simple, safe way to handle market data. First, request the bars you need: "
                                      "the market, the timeframe and the dates."),
                     dict(upto=1, say="Save the raw download exactly as it arrived. Never edit the original. If you make a "
                                      "mistake later, you can always start again."),
                     dict(upto=2, say="Then check it, with code, for the common problems we'll look at next."),
                     dict(upto=3, say="Clean it: remove clear errors, and mark anything uncertain, instead of guessing."),
                     dict(upto=4, say="Save the clean version as a separate file, with a note of what you changed."),
                     dict(upto=4, note="Request \u2192 save raw \u2192 check \u2192 clean \u2192 save clean.",
                          say="A backtest is only as good as its data. Ten minutes of checking can save weeks of testing a "
                              "strategy on numbers that never existed."),
                 ]),
            dict(id="problems", chapter="Common data problems", kind="compare", heading="Common data problems",
                 cols=["Problem", "What it looks like", "What to do"],
                 rows=[["Duplicate rows", "The same bar twice", "Keep one, remove the rest"],
                       ["Missing bars", "Gaps in the times", "Mark them, don't invent prices"],
                       ["Bad prices", "Zeros or wild spikes", "Check, then remove or mark"],
                       ["Time zones", "Bars an hour off", "Store one zone, label it"],
                       ["Splits", "A sudden fake crash", "Use adjusted data"]],
                 segs=[
                     dict(rows=0, say="Here are the problems you'll meet most often in downloaded data."),
                     dict(rows=1, say="Duplicate rows: the same bar appears twice. Keep one copy, otherwise every average "
                                      "and every count is wrong."),
                     dict(rows=2, say="Missing bars: gaps in the times. Mark them. Be careful about filling them with made-up "
                                      "prices, because a backtest might trade on prices that never existed."),
                     dict(rows=3, say="Bad prices: zeros, or spikes far away from everything around them. Check them "
                                      "against another source if you can, then remove or mark them."),
                     dict(rows=4, say="Time zones: one source uses universal time, another uses exchange time, so bars "
                                      "look an hour or more off. Pick one zone, and label it."),
                     dict(rows=5, say="Splits: when a company splits its shares, old prices drop overnight in raw data. "
                                      "Use split-adjusted data for backtests, or adjust it yourself."),
                 ]),
            dict(id="split", chapter="A split is not a crash", kind="pattern", fixed=True, heading="Raw data: a fake crash",
                 noise=0.02,
                 path=[[0, 0.48], [4, 0.56], [6, 0.53], [10, 0.62], [12, 0.60], [14, 0.70], [15, 0.36, "gap"],
                       [18, 0.40], [20, 0.38], [24, 0.45], [26, 0.44]],
                 marks=[dict(kind="point", at=14, where="high", label="$100 before", color="text", circle=False,
                             phase=1),
                        dict(kind="point", at=15, where="low", label="$50 after: a 2-for-1 split", color="stop",
                             phase=2),
                        dict(kind="text", x=20, y=0.70, text="nothing was lost: twice the shares", color="accent",
                             size=22, phase=3)],
                 segs=[
                     dict(upto=15, phase=1, say="Here's the split problem on a chart. This is an illustrative example, with "
                                                "example numbers. The share price climbs to about one hundred dollars."),
                     dict(upto=16, phase=2, say="Overnight, the company does a two-for-one split. Every share becomes two "
                                                "shares, each worth about fifty dollars. In raw data, it looks like a "
                                                "fifty percent crash."),
                     dict(upto=27, phase=3, say="But nobody lost money. Holders now have twice the shares at half the "
                                                "price."),
                     dict(upto=27, phase=3, say="A backtest on raw data would see a huge fall, trigger stops, or short a "
                                                "crash that never happened. Adjusted data rescales the old prices, so the "
                                                "chart joins up smoothly."),
                 ]),
            dict(id="cleaning", chapter="Worked cleaning example", kind="compare", fixed=True,
                 heading="Example: cleaning one download", cols=["Step", "Example numbers"],
                 rows=[["Bars expected in the range", "1,000"], ["Rows downloaded", "1,010"],
                       ["Duplicates removed", "20 \u2192 990 rows left"], ["Zero prices removed", "2 \u2192 988 rows left"],
                       ["Bars still missing", "1,000 \u2212 988 = 12, marked"]],
                 segs=[
                     dict(rows=0, say="Let's clean one download, with example numbers."),
                     dict(rows=1, say="For your chosen market and dates, you expect one thousand bars."),
                     dict(rows=2, say="The download has one thousand and ten rows. More than expected, which is already a "
                                      "warning sign."),
                     dict(rows=3, say="You find twenty duplicate rows and remove them. Nine hundred and ninety rows are "
                                      "left."),
                     dict(rows=4, say="Two rows have a price of zero, which is impossible. You remove them too: nine hundred "
                                      "and eighty eight rows."),
                     dict(rows=5, say="One thousand expected, minus nine hundred and eighty eight, means twelve bars are "
                                      "missing. You mark them, and write all of this in a short note next to the clean "
                                      "file."),
                     dict(rows=5, say="Notice that the raw file looked bigger than expected, yet it was really missing bars. "
                                      "Counting is the simplest check there is, and one of the most useful."),
                 ]),
            dict(id="shape", chapter="Shape of a trading API", kind="compare", heading="The shape of a trading API",
                 cols=["Part", "What it is", "Watch out for"],
                 rows=[["Keys", "An ID and a secret", "Anyone with them can trade"],
                       ["Endpoints", "Addresses for data, orders", "Read the docs for each one"],
                       ["Paper endpoint", "A practice address", "Fills kinder than real ones"],
                       ["Rate limits", "Max requests per time", "Too many = refused"],
                       ["Status codes", "Did it work?", "Never assume success"]],
                 segs=[
                     dict(rows=0, say="Every broker and exchange is different, so always read your own provider's "
                                      "documentation. But most trading APIs share the same general shape."),
                     dict(rows=1, say="Keys. Usually an ID and a secret, a bit like a username and password for your "
                                      "program. Anyone who has them can act on your account."),
                     dict(rows=2, say="Endpoints. Separate addresses for prices, your account, your positions, and your "
                                      "orders."),
                     dict(rows=3, say="A paper or sandbox endpoint. Many providers offer a practice address with pretend "
                                      "money. Same code, different address and keys."),
                     dict(rows=4, say="Rate limits. A maximum number of requests in a period of time. Go over it, and "
                                      "requests are refused for a while."),
                     dict(rows=5, say="And status codes. Every reply says whether it worked. Your program must check, every "
                                      "time, and never assume an order went through."),
                 ]),
            dict(id="keys", chapter="Keeping keys safe", kind="cards", heading="Keeping your keys safe", segs=[
                dict(say="API keys deserve their own chapter, because a leaked key can empty an account.", show=None),
                dict(say="Never write keys directly into your code, especially code you share or upload. Keep them in a "
                         "separate secret setting, outside the code.", show="Never inside the code"),
                dict(say="Never show them in screenshots, videos, or when asking for help online.",
                     show="Never in screenshots or posts"),
                dict(say="Use separate keys for paper and for live trading, so a test can never touch real money by "
                         "accident.", show="Separate paper and live keys"),
                dict(say="If your provider lets you choose permissions, give the key only what it needs. A trading "
                         "program has no reason to withdraw money.", show="Minimum permissions, no withdrawals"),
                dict(say="And if a key might have leaked, cancel it and make a new one straight away. Don't wait to find "
                         "out.", show="Leaked? Replace it now"),
            ]),
            dict(id="ratelimit", chapter="Rate limits, by example", kind="compare", fixed=True,
                 heading="Example: staying under a rate limit", cols=["", "Example numbers"],
                 rows=[["The provider's limit", "200 requests per minute"],
                       ["Your loop", "50 symbols, every 10 seconds"], ["Requests per minute", "50 \u00d7 6 = 300"],
                       ["Result", "Over the limit: error 429, refused"],
                       ["Fix", "Every 20 seconds: 50 \u00d7 3 = 150"]],
                 segs=[
                     dict(rows=0, say="Let's see a rate limit in action, with example numbers. Real limits differ by "
                                      "provider, so check the documentation."),
                     dict(rows=1, say="Say your provider allows two hundred requests per minute."),
                     dict(rows=2, say="Your program asks for the price of fifty symbols, every ten seconds."),
                     dict(rows=3, say="Ten seconds goes into a minute six times. Fifty times six is three hundred requests "
                                      "per minute."),
                     dict(rows=4, say="That's over the limit. The server answers with error four two nine, too many "
                                      "requests, and may tell you how long to wait."),
                     dict(rows=5, say="Ask every twenty seconds instead: fifty times three, one hundred and fifty per "
                                      "minute. Under the limit, with room to spare for your orders."),
                     dict(rows=5, say="Why does this matter for safety? If your price requests use up the limit, an "
                                      "important request, like cancelling an order, might be refused at the worst moment."),
                 ]),
            dict(id="paper", chapter="Paper endpoints first", kind="cards", heading="Paper endpoints first", segs=[
                dict(say="Now, paper endpoints.", show=None),
                dict(say="A paper endpoint, sometimes called a sandbox, accepts the same kind of requests as the live "
                         "one, but with pretend money.", show="Same requests, pretend money"),
                dict(say="It's where every new program should start. Bugs there cost nothing but time.",
                     show="Every new program starts here"),
                dict(say="But it's not the real market. Pretend fills are often faster and kinder than real ones, so "
                         "results there look a little better than reality.", show="Fills are often kinder"),
                dict(say="Use it to test the plumbing: can your program place, check, change and cancel orders "
                         "correctly, and handle every error?", show="Test the plumbing, not the profits"),
                dict(say="And make it obvious which one you're using. Print paper or live at the start of every run, so "
                         "there's never any doubt.", show="Always show: PAPER or LIVE"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common beginner mistakes with data and APIs.", show=None),
                dict(say="One: backtesting on data nobody checked.", show="1. Unchecked data"),
                dict(say="Two: keys pasted into code, then shared or uploaded.", show="2. Keys inside the code"),
                dict(say="Three: assuming an order worked, without reading the reply.", show="3. Not checking replies"),
                dict(say="Four: requesting too often, and hitting the rate limit when it matters most.",
                     show="4. Ignoring rate limits"),
                dict(say="Five: going live from a program that only ever ran once on paper. Automation repeats "
                         "everything, including your mistakes, very fast.", show="5. Live too soon"),
            ]),
            dict(id="routine", chapter="A practice routine", kind="flow", heading="A safe first project",
                 nodes=[("Download", "Daily bars, one market"), ("Check", "Count, duplicates"), ("Clean", "Save a copy"),
                        ("Paper keys", "Read the account"), ("One order", "Tiny, on paper")],
                 segs=[
                     dict(upto=0, say="Here's a safe first project. Download daily bars for one market from a free data "
                                      "source."),
                     dict(upto=1, say="Check them in pandas: count the rows, look for duplicates, zeros and gaps."),
                     dict(upto=2, say="Clean them, and save a separate clean copy with a note."),
                     dict(upto=3, say="Then, with paper keys only, write a program that just reads your paper account: the "
                                      "balance and the positions. Nothing more."),
                     dict(upto=4, say="Only after that, send one tiny paper order, check its status, and cancel it."),
                     dict(upto=4, note="Download \u2192 check \u2192 clean \u2192 read account \u2192 one paper order.",
                          say="Read before you write. A program that can only look at an account is far safer than one "
                              "that can trade."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="50 symbols, every 10 seconds. How many requests per minute?",
                          options=["50", "300", "500"], answer=1, tag="RATE LIMIT"),
                     dict(text="Where should your API keys be kept?",
                          options=["In the code you share", "In a secret setting outside the code",
                                   "In a screenshot, for help"], answer=1, tag="KEYS"),
                     dict(text="Raw data shows a price halving overnight with no news. Most likely?",
                          options=["A split, in unadjusted data", "A broken chart app", "A real 50% crash"], answer=0,
                          tag="THE DATA"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Your program asks for fifty symbols, every ten seconds. How many "
                             "requests is that per minute? A, fifty. B, three hundred. Or C, five hundred.",
                          "The answer is B, three hundred.",
                          "Every ten seconds is six times a minute. Fifty times six is three hundred requests per "
                          "minute.") +
                       _q(1, "Question two. Where should your API keys be kept? A, in the code you share. B, in a secret "
                             "setting outside the code. Or C, in a screenshot, when you ask for help.",
                          "The answer is B.",
                          "Keys are like a password for your account. Keep them out of code, posts and screenshots.") +
                       _q(2, "Question three. Raw data shows a share price halving overnight, with no news. What's most "
                             "likely? A, a split, in unadjusted data. B, a broken chart app. Or C, a real fifty percent "
                             "crash.",
                          "The answer is A, a split in unadjusted data.",
                          "A two-for-one split halves the price and doubles the shares. Use adjusted data for "
                          "backtests.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Python, with pandas, lets you download, check, clean and analyse price data.",
                     show="Python + pandas: data you can check"),
                dict(say="Save the raw data, then clean a copy: duplicates, gaps, bad prices, time zones and splits.",
                     show="Raw first, then a clean copy"),
                dict(say="An API is how programs talk: requests to endpoints, replies with status codes.",
                     show="APIs: requests, endpoints, replies"),
                dict(say="Trading APIs need keys, have rate limits, and usually offer a paper endpoint.",
                     show="Keys, rate limits, paper endpoints"),
                dict(say="Protect your keys, check every reply, and start on paper.", show="Protect keys, check, paper first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll cover paper execution and the order state machine: every "
                         "stage an order goes through, and how your program should track it.",
                     show="Next: Paper Execution + Order States"),
                dict(say="All these lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-74
    "a74_paper_execution_order_states": dict(
        code="A-74", track="A", topics=[474, 475], playlist=PRO_LAB,
        title="Paper Execution and the Order State Machine",
        titles=["Paper Trading Execution and Order States Explained: New, Filled, Cancelled (Pro Lab 14)",
                "The Order State Machine for Algo Trading Beginners: Partial Fills, Rejections, Cancels",
                "Paper Trading Your Bot Properly: How Orders Really Move from New to Filled"],
        thumb=("ORDER", "STATES", "EXPLAINED"), thumb_tag="PRO LAB 14",
        thumb_setup="orb", panel_tag="PRO LAB\nlesson 14",
        level="Pro Lab: Backtesting & Algo - lesson 14", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("FIX 4.4 dictionary (OnixS) - OrdStatus field", "https://www.onixs.biz/fix-dictionary/4.4/tagNum_39.html"),
                 ("TradingView - Pine Script strategies (broker emulator)",
                  "https://www.tradingview.com/pine-script-docs/concepts/strategies/"),
                 ("FINRA - Algorithmic trading", "https://www.finra.org/rules-guidance/key-topics/algorithmic-trading"),
                 ("FINRA - Regulatory Notice 15-09", "https://www.finra.org/rules-guidance/notices/15-09")],
        extra_tags=["order states", "order state machine", "partial fill", "paper trading bot",
                    "order rejected", "algo trading for beginners", "order lifecycle", "trading bot testing",
                    "paper trading vs live"],
        hashtags=["#algotrading", "#papertrading", "#tradingbot", "#tradingforbeginners"],
        summary=("Lesson 14 of the Pro Lab: Backtesting & Algo playlist. Learn what paper execution can and can't "
                 "tell you, and how every order moves through a set of states - new, submitted, partially filled, "
                 "filled, cancelled or rejected - drawn as a simple flow. A worked partial-fill example in example "
                 "numbers shows why your program must track real fills, not hopes. Then common rejection reasons, a "
                 "paper testing plan, and safety rules. State names differ between brokers: check your provider's "
                 "documentation. Education only, not financial advice."),
        objectives=["What paper execution is for, and its limits",
                    "Paper fills vs live fills, side by side",
                    "The order state machine, step by step",
                    "A worked partial-fill example",
                    "Gaps, rejections, and what your program should do",
                    "A paper testing plan, safety rules, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="Touched your price. Filled?", noise=0.02,
                 path=[[0, 0.62], [3, 0.56], [5, 0.59], [8, 0.52], [10, 0.55], [13, 0.45], [15, 0.52], [18, 0.48],
                       [21, 0.60], [24, 0.66], [26, 0.64]],
                 marks=[dict(kind="hline", y=0.45, label="YOUR BUY LIMIT", color="entry", x0=6, phase=1),
                        dict(kind="point", at=13, where="low", label="touched once", color="accent", phase=2),
                        dict(kind="text", x=19, y=0.30, text="full fill? part? nothing?", color="accent", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=10, phase=1, say="Your program placed a buy limit order below the market. This is an "
                                                "illustrative example."),
                     dict(upto=14, phase=2, say="Price dips, touches your price exactly once, and turns back up."),
                     dict(upto=27, phase=3, say="Were you filled? Maybe fully. Maybe only part of your order. Maybe not "
                                                "at all, because other orders at that price were ahead of yours."),
                     dict(upto=27, phase=3, say="Your program can't guess. It has to know. In this lesson you'll learn "
                                                "what paper execution can test, and how every order moves through a "
                                                "set of states that your program must track."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what paper execution is for, and where it differs from live trading.",
                     show="Paper execution, and its limits"),
                dict(say="Then the order state machine: the stages every order passes through.",
                     show="The order state machine"),
                dict(say="Next, a worked partial-fill example, with example numbers.",
                     show="A worked partial-fill example"),
                dict(say="Then gaps, rejections, and what your program should do about them.",
                     show="Gaps and rejections"),
                dict(say="Finally, a paper testing plan, safety rules, and a quiz.", show="A testing plan, and a quiz"),
            ]),
            dict(id="paper", chapter="What is paper execution?", kind="cards", heading="What is paper execution?",
                 segs=[
                     dict(say="Let's start with paper execution.", show=None),
                     dict(say="Paper execution means your program sends real-looking orders to a practice account, with "
                              "pretend money, while the market runs live.", show="Real-looking orders, pretend money"),
                     dict(say="Many brokers and platforms offer paper accounts, often with the same kind of API as their "
                              "live accounts.", show="Often the same API as live"),
                     dict(say="Its main job isn't to prove a strategy makes money. Your backtests and forward tests do "
                              "that, imperfectly.", show="Not to prove profits"),
                     dict(say="Its job is to test the plumbing: does every order go where it should, at the right size, "
                              "and does your program always know what happened?", show="To test the plumbing"),
                     dict(say="Think of it as a fire drill. You practise with no real fire, so that the real day goes "
                              "calmly.", show="A fire drill for your program"),
                 ]),
            dict(id="vs", chapter="Paper vs live fills", kind="compare", heading="Paper fills vs live fills",
                 cols=["", "Paper", "Live"],
                 rows=[["Limit order touched", "Often counted as filled", "May not fill: others first"],
                       ["Big order", "Often filled at once", "May fill in parts"],
                       ["Fast markets", "Little slippage", "Real slippage"],
                       ["Outages, errors", "Rare", "Do happen"],
                       ["Your feelings", "Calm", "Real pressure"]],
                 segs=[
                     dict(rows=0, say="Paper execution is useful, but it's kinder than real life. Here's how they often "
                                      "differ. Details vary by provider."),
                     dict(rows=1, say="When price just touches your limit price, paper accounts often count you as filled. "
                                      "Live, other orders at that price may be ahead of yours in the queue."),
                     dict(rows=2, say="A big order may fill all at once on paper. Live, it may fill in pieces, at several "
                                      "prices."),
                     dict(rows=3, say="In fast markets, paper slippage is often small. Live, it can be much bigger."),
                     dict(rows=4, say="Outages and odd errors are rare on paper, but they do happen live."),
                     dict(rows=5, say="And your feelings. Paper is calm. Real money changes how people behave, even when a "
                                      "program is doing the clicking."),
                 ]),
            dict(id="statemachine", chapter="What is a state machine?", kind="cards", heading="What is a state machine?",
                 segs=[
                     dict(say="Now the core idea of this lesson.", show=None),
                     dict(say="A state machine is a simple way to describe something that can be in only one state at a "
                              "time, and can only move between states in allowed ways.", show="One state at a time"),
                     dict(say="Think of a traffic light. It's red, or amber, or green. Never two at once, and it changes "
                              "in a fixed order.", show="Like a traffic light"),
                     dict(say="Every order works the same way. At any moment it has exactly one status, like new, filled "
                              "or cancelled.", show="Every order has one status"),
                     dict(say="Your program should keep a copy of each order's status, update it only from the broker's "
                              "messages, and never guess.", show="Update from the broker, never guess"),
                     dict(say="The names differ between brokers, so check your provider's documentation. The ideas are the "
                              "same almost everywhere.", show="Names differ: check your docs"),
                 ]),
            dict(id="flow", chapter="The order's journey", kind="flow", heading="The order state machine",
                 nodes=[("New", "Created by you"), ("Submitted", "Sent to broker"), ("Working", "Accepted, waiting"),
                        ("Partial", "Some shares filled"), ("Filled", "All done")],
                 segs=[
                     dict(upto=0, say="Here's the usual journey of an order. It starts as new: your program has created it, "
                                      "but it hasn't left yet. Your own checks happen here."),
                     dict(upto=1, say="Submitted: it has been sent to the broker. You don't know yet if it was accepted."),
                     dict(upto=2, say="Working: the broker accepted it, and it's waiting in the market, for example a limit "
                                      "order waiting for its price."),
                     dict(upto=3, say="Partially filled: some of it has traded. You now hold a real position, even though "
                                      "the order isn't finished."),
                     dict(upto=4, say="Filled: everything has traded. This is a final state. The order can't change any "
                                      "more."),
                     dict(upto=4, note="Cancelled and rejected are the other final states.",
                          say="But not every order gets here. Along the way, an order can also end as cancelled, or "
                              "rejected, and some can expire. Let's map those exits next."),
                 ]),
            dict(id="moves", chapter="Allowed moves", kind="compare", heading="Allowed moves between states",
                 cols=["From", "Can move to", "Note"],
                 rows=[["New", "Submitted, or blocked", "Your checks can stop it"],
                       ["Submitted", "Working, or rejected", "The broker decides"],
                       ["Working", "Partial, filled, cancelled", "Or expired"],
                       ["Partially filled", "Filled, or cancelled", "Filled part stays yours"],
                       ["Filled, cancelled, rejected", "Nothing", "Final states"]],
                 segs=[
                     dict(rows=0, say="Here are the allowed moves. Your program should treat anything else as a warning "
                                      "sign."),
                     dict(rows=1, say="A new order can be submitted, or blocked by your own checks before it ever leaves."),
                     dict(rows=2, say="A submitted order becomes working, or the broker rejects it."),
                     dict(rows=3, say="A working order can become partially filled, filled, or cancelled. Some orders also "
                                      "expire, for example at the end of the day."),
                     dict(rows=4, say="A partially filled order can still fill completely, or the rest can be cancelled. But "
                                      "the part that already filled stays in your account."),
                     dict(rows=5, say="Filled, cancelled and rejected are final. If a final order seems to change, something "
                                      "is wrong, and your program should stop and tell you."),
                 ]),
            dict(id="partial", chapter="Worked partial fill", kind="compare", fixed=True,
                 heading="Example: buy 300 shares at $20.00", cols=["Event", "Status", "Shares held"],
                 rows=[["Order accepted", "Working", "0"], ["First fill: 100 at $20.00", "Partially filled", "100"],
                       ["Second fill: 150 at $20.00", "Partially filled", "250"],
                       ["You cancel the rest (50)", "Cancelled", "250"],
                       ["Stop needed for", "250 shares", "Risk: 250 \u00d7 $0.50 = $125"]],
                 segs=[
                     dict(rows=0, say="Let's follow one order, with example numbers. Your program sends a limit order to buy "
                                      "three hundred shares at twenty dollars."),
                     dict(rows=1, say="The broker accepts it. Status: working. You hold zero shares."),
                     dict(rows=2, say="One hundred shares fill at twenty dollars. Status: partially filled. You hold one "
                                      "hundred."),
                     dict(rows=3, say="Another one hundred and fifty fill. Still partially filled. Now you hold two hundred "
                                      "and fifty."),
                     dict(rows=4, say="Price moves away, so you cancel the remaining fifty. Status: cancelled. But you still "
                                      "hold two hundred and fifty shares."),
                     dict(rows=5, say="So the stop-loss must protect two hundred and fifty shares, not three hundred, and "
                                      "not zero. With a stop fifty cents below, the risk is one hundred and twenty five "
                                      "dollars."),
                     dict(rows=5, say="A program that thinks cancelled means no position would leave two hundred and fifty "
                                      "shares with no stop at all. That's why you track fills, not just the status word."),
                 ]),
            dict(id="gap", chapter="Stops and gaps", kind="pattern", heading="A stop is a trigger, not a promise",
                 noise=0.02,
                 path=[[0, 0.62], [3, 0.66], [5, 0.62], [8, 0.65], [10, 0.58], [12, 0.60], [14, 0.55],
                       [15, 0.40, "gap"], [18, 0.36], [20, 0.40], [23, 0.34]],
                 marks=[dict(kind="hline", y=0.50, label="YOUR STOP", color="stop", x0=2, phase=1),
                        dict(kind="point", at=15, where="low", label="filled near here, below the stop", color="stop",
                             phase=2),
                        dict(kind="text", x=18, y=0.72, text="the gap skipped your price", color="accent", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=15, phase=1, say="Paper accounts can also hide what gaps do to stops. This is an "
                                                "illustrative example. You're long, with a stop-loss order below the "
                                                "market."),
                     dict(upto=16, phase=2, say="Then price opens far below your stop, after news, or overnight. A stop "
                                                "order becomes a market order once its price is reached, so it fills at "
                                                "the next available price, well below your stop."),
                     dict(upto=24, phase=3, say="Even TradingView's own strategy simulator fills an order at the opening "
                                                "price after a gap like this, not at the price you set."),
                     dict(upto=24, phase=3, say="So your program should record the actual fill price, and measure the loss "
                                                "from it. A planned loss of one R can turn into more."),
                 ]),
            dict(id="reject", chapter="Why orders get rejected", kind="compare", heading="Common rejection reasons",
                 cols=["Reason", "Example", "What your program does"],
                 rows=[["Not enough buying power", "Size too big for the account", "Log it, alert you, stop"],
                       ["Market closed", "Order sent at the wrong time", "Wait for the session"],
                       ["Invalid price", "Not a valid price step", "Round to valid steps"],
                       ["Too many requests", "Rate limit reached", "Slow down, then retry once"],
                       ["Not allowed", "Symbol or order type blocked", "Log it, alert you, stop"]],
                 segs=[
                     dict(rows=0, say="Orders get rejected more often than beginners expect. Here are common reasons. The "
                                      "exact messages depend on your broker."),
                     dict(rows=1, say="Not enough buying power. The order is too big for the account. That often means a "
                                      "sizing bug, so log it, alert yourself, and stop."),
                     dict(rows=2, say="The market is closed. The program sent an order outside trading hours."),
                     dict(rows=3, say="An invalid price, for example one that isn't a valid price step for that market. "
                                      "Round prices to valid steps before sending."),
                     dict(rows=4, say="Too many requests: the rate limit from the last lesson. Slow down before trying "
                                      "again."),
                     dict(rows=5, say="And not allowed: a symbol or order type your account can't trade. The rule is the "
                                      "same for all of these. Never retry blindly in a fast loop."),
                 ]),
            dict(id="plan", chapter="A paper testing plan", kind="flow", heading="A paper testing plan",
                 nodes=[("Tiny", "Smallest size"), ("Every state", "See each one"), ("Break it", "Force errors"),
                        ("Restart", "Mid-order"), ("Compare", "Log vs broker")],
                 segs=[
                     dict(upto=0, say="Here's a plan for paper testing a program. Start with the smallest possible size, "
                                      "even on paper, so the numbers are easy to check."),
                     dict(upto=1, say="Make sure you've seen every state happen at least once: working, partial, filled, "
                                      "cancelled and rejected."),
                     dict(upto=2, say="Then break things on purpose. Send an invalid price. Send too large a size. Pull the "
                                      "network cable. Does the program handle each one calmly?"),
                     dict(upto=3, say="Restart the program while an order is working. When it comes back, does it know "
                                      "about that order?"),
                     dict(upto=4, say="Finally, compare your program's log with the broker's own order history, line by "
                                      "line."),
                     dict(upto=4, note="Tiny \u2192 every state \u2192 break it \u2192 restart \u2192 compare.",
                          say="Only when all of this is boring, run it for weeks on paper before any real money."),
                 ]),
            dict(id="logging", chapter="Log every event", kind="cards", heading="Log every order event", segs=[
                dict(say="Your program's log is how you'll find out what really happened, especially when something "
                         "goes wrong.", show=None),
                dict(say="Write a line for every event: the time, your order ID, the broker's order ID, and the new "
                         "status.", show="Time, your ID, broker ID, status"),
                dict(say="For fills, also write how many shares filled, at what price, and how many are still left.",
                     show="Fills: quantity, price, remaining"),
                dict(say="Write the reason for every rejection or cancel, exactly as the broker sent it.",
                     show="Rejections: the broker's exact reason"),
                dict(say="Write before you act, not after. If the program crashes half-way, the log still shows what it "
                         "was about to do.", show="Log first, then act"),
                dict(say="And keep logs from paper and live runs apart, clearly labelled, so you never mix them up "
                         "when you review.", show="Paper and live logs kept apart"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with order handling.", show=None),
                dict(say="One: assuming an order filled because it was sent.", show="1. Sent is not filled"),
                dict(say="Two: treating cancelled as no position, and forgetting the part that already filled.",
                     show="2. Forgetting partial fills"),
                dict(say="Three: retrying rejected orders in a fast loop.", show="3. Retrying rejections blindly"),
                dict(say="Four: trusting paper fills as if they were live fills.", show="4. Paper fills = live fills"),
                dict(say="And five: not testing what happens when the program restarts with orders still working.",
                     show="5. Never testing a restart"),
            ]),
            dict(id="safety", chapter="Automation multiplies", kind="cards", heading="Automation multiplies mistakes",
                 segs=[
                     dict(say="One more honest warning before the quiz.", show=None),
                     dict(say="A person who makes a mistake usually makes it once. A program can repeat the same mistake "
                              "many times in a single second.", show="A bug repeats, very fast"),
                     dict(say="That's why regulators expect professional firms that trade with algorithms to test their "
                              "code and have controls in place. A beginner needs the same habits, at small scale.",
                          show="Professionals must test and control"),
                     dict(say="Keep sizes tiny at first. Set a maximum order size and a maximum number of orders inside the "
                              "program itself.", show="Hard caps on size and count"),
                     dict(say="Watch it while it runs, especially at first. And know how to switch everything off fast. "
                              "We'll build that in a later lesson.", show="Watch it, and know how to stop it"),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Buy 300: 250 fill, then you cancel the rest. How many shares do you hold?",
                          options=["0", "250", "300"], answer=1, tag="PARTIAL FILL"),
                     dict(text="Which statuses are final?",
                          options=["Filled, cancelled, rejected", "Submitted and working", "Partially filled"],
                          answer=0, tag="FINAL STATES"),
                     dict(text="An order is rejected: not enough buying power. Best response?",
                          options=["Retry every second", "Log it, alert you, stop", "Double the size"], answer=1,
                          tag="REJECTED"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You send an order to buy three hundred shares. Two hundred and "
                             "fifty fill, then you cancel the rest. How many shares do you hold? A, zero. B, two hundred "
                             "and fifty. Or C, three hundred.",
                          "The answer is B, two hundred and fifty.",
                          "Cancelling only stops the part that hasn't filled. The filled shares stay, and they need a "
                          "stop.") +
                       _q(1, "Question two. Which statuses are final? A, filled, cancelled and rejected. B, submitted and "
                             "working. Or C, partially filled.",
                          "The answer is A.",
                          "Once an order is filled, cancelled or rejected, it can't change. Partially filled can still "
                          "change.") +
                       _q(2, "Question three. An order is rejected for not enough buying power. What's the best response? "
                             "A, retry every second. B, log it, alert yourself, and stop. Or C, double the size.",
                          "The answer is B.",
                          "A rejection like this often means a sizing bug. Retrying in a loop only repeats the "
                          "mistake.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Paper execution tests the plumbing with pretend money. Its fills are often kinder than live "
                         "ones.", show="Paper tests the plumbing"),
                dict(say="Every order has one status at a time, and moves only in allowed ways.",
                     show="One status at a time"),
                dict(say="New, submitted, working, partially filled, filled. Or it ends cancelled, rejected or expired.",
                     show="New \u2192 submitted \u2192 working \u2192 filled"),
                dict(say="Track fills, not just status words. A cancelled order can still leave you holding shares.",
                     show="Track the fills, not just the words"),
                dict(say="Handle gaps and rejections calmly, test every state on paper, and keep hard caps.",
                     show="Test every state, keep hard caps"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at duplicate orders and position reconciliation: why "
                         "orders get sent twice, and how to check your records against the broker's.",
                     show="Next: Duplicate Orders + Reconciliation"),
                dict(say="All these lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-75
    "a75_duplicate_orders_reconciliation": dict(
        code="A-75", track="A", topics=[476, 477], playlist=PRO_LAB,
        title="Duplicate Orders and Position Reconciliation",
        titles=["Duplicate Orders and Position Reconciliation for Trading Bots (Pro Lab 15)",
                "Why Trading Bots Send Orders Twice, and How Idempotency Keys Stop It",
                "Reconcile Your Bot with Your Broker: Find Missing Stops and Extra Positions"],
        thumb=("DUPLICATE", "ORDERS &", "RECONCILING"), thumb_tag="PRO LAB 15",
        thumb_setup="sweep", panel_tag="PRO LAB\nlesson 15",
        level="Pro Lab: Backtesting & Algo - lesson 15", seo_setup=None,
        facts_checked="2026-12-05",
        sources=[("MDN - POST request method", "https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/POST"),
                 ("MDN - Idempotent (glossary)", "https://developer.mozilla.org/en-US/docs/Glossary/Idempotent"),
                 ("Stripe API - Idempotent requests (a general example)", "https://docs.stripe.com/api/idempotent_requests"),
                 ("TradingView - How to configure webhook alerts",
                  "https://www.tradingview.com/support/solutions/43000529348-about-webhooks/"),
                 ("FINRA - Algorithmic trading", "https://www.finra.org/rules-guidance/key-topics/algorithmic-trading")],
        extra_tags=["duplicate orders", "idempotency key", "client order id", "position reconciliation",
                    "trading bot safety", "algo trading for beginners", "retry logic trading", "order management",
                    "trading bot bugs"],
        hashtags=["#algotrading", "#tradingbot", "#riskmanagement", "#tradingforbeginners"],
        summary=("Lesson 15 of the Pro Lab: Backtesting & Algo playlist. Learn why automated systems send duplicate "
                 "orders - retries after a timeout, alerts that fire twice, restarts and second copies - and how "
                 "unique order IDs (idempotency keys) and checking open orders and positions prevent them. Then learn "
                 "position reconciliation: comparing your records with the broker's, with worked examples in example "
                 "numbers, and what to do when they disagree. Education only, not financial advice."),
        objectives=["Why duplicate orders happen",
                    "The timeout trap, step by step",
                    "Idempotency keys: one decision, one ID",
                    "Checks to run before every order",
                    "Reconciling your records with the broker",
                    "What to do on a mismatch, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="One signal, two orders", noise=0.02,
                 path=[[0, 0.50], [3, 0.56], [5, 0.52], [8, 0.58], [10, 0.55], [12, 0.62], [14, 0.58], [16, 0.50],
                       [18, 0.53], [21, 0.42], [23, 0.45]],
                 marks=[dict(kind="point", at=12, where="high", label="one sell signal", color="text", circle=False,
                             phase=1),
                        dict(kind="text", x=12, y=0.80, text="order sent... and sent again", color="accent", size=22,
                             phase=2),
                        dict(kind="text", x=19, y=0.30, text="twice the size, twice the risk", color="stop", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=13, phase=1, say="Your program sees one sell signal. This is an illustrative example. The "
                                                "plan is one position, at normal size."),
                     dict(upto=13, phase=2, say="It sends the order. The network is slow, and no reply comes back. So the "
                                                "program tries again, and the broker now has two orders."),
                     dict(upto=24, phase=3, say="Whichever way price goes next, you now hold twice the size you planned, "
                                                "with twice the risk. Nobody pressed a button twice. The code did."),
                     dict(upto=24, phase=3, say="In this lesson you'll learn why duplicate orders happen, how to prevent "
                                                "them, and how to check that your records match the broker's, a habit "
                                                "called reconciliation."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the common reasons duplicate orders happen.", show="Why duplicates happen"),
                dict(say="Then the timeout trap, step by step, and why retries are risky.", show="The timeout trap"),
                dict(say="Next, idempotency keys, and the checks to run before every order.",
                     show="Idempotency keys and checks"),
                dict(say="Then reconciliation: comparing your records with the broker's, with examples.",
                     show="Reconciling with the broker"),
                dict(say="Finally, what to do when they don't match, safety habits, and a quiz.",
                     show="Mismatches, habits, and a quiz"),
            ]),
            dict(id="why", chapter="Why duplicates happen", kind="cards", heading="Why duplicates happen", segs=[
                dict(say="Duplicate orders are one of the most common automation bugs. Here's where they come from.",
                     show=None),
                dict(say="Retries. A request times out, the program sends it again, but the first one had actually "
                         "arrived.", show="1. Retries after a timeout"),
                dict(say="Double alerts. An alert set to fire every time, or the same alert created twice, sends two "
                         "messages for one idea.", show="2. Alerts that fire twice"),
                dict(say="Restarts. The program crashes, starts again, forgets what it already sent, and sends it "
                         "again.", show="3. Restarts that forget"),
                dict(say="Two copies. The same program accidentally running twice, for example on a laptop and on a "
                         "server.", show="4. Two copies running"),
                dict(say="And people. Clicking a button twice, or placing a manual trade while the program trades too.",
                     show="5. Humans clicking twice"),
            ]),
            dict(id="timeout", chapter="The timeout trap", kind="flow", heading="The timeout trap",
                 nodes=[("Send", "Order request"), ("Arrives", "Broker accepts it"), ("Reply lost", "Slow network"),
                        ("Retry", "Same order again"), ("Two orders", "Double size")],
                 segs=[
                     dict(upto=0, say="Let's walk through the timeout trap. Your program sends an order request."),
                     dict(upto=1, say="The request arrives, and the broker accepts the order. So far, so good."),
                     dict(upto=2, say="But the reply is slow, or lost on the way back. Your program waits, and gives up. "
                                      "From its point of view, nothing happened."),
                     dict(upto=3, say="So it retries, and sends the same order again."),
                     dict(upto=4, say="The broker sees a second, new order, and accepts that too. Now there are two."),
                     dict(upto=4, note="No reply does NOT mean no order.",
                          say="The key lesson: no reply doesn't mean no order. After a timeout, ask the broker what "
                              "happened before you send anything again."),
                 ]),
            dict(id="idem", chapter="What is idempotent?", kind="cards", heading="What does idempotent mean?", segs=[
                dict(say="There's a long word for the fix. Don't worry, the idea is simple.", show=None),
                dict(say="An action is idempotent if doing it twice has the same effect as doing it once. Pressing a lift "
                         "button five times still calls one lift.", show="IDEMPOTENT: twice = once"),
                dict(say="Sending an order is usually not idempotent. A web guide on these requests gives exactly this "
                         "example: repeating the same request can create the same order several times.",
                     show="Sending an order: usually NOT"),
                dict(say="So you make it idempotent yourself. You give each order decision a unique ID, created once, "
                         "when the decision is made.", show="Give each decision a unique ID"),
                dict(say="Many trading APIs let you attach your own order ID. If the same ID arrives twice, the second "
                         "one can be refused as a duplicate. Check your broker's documentation for how it works there.",
                     show="Same ID twice = refused (check docs)"),
            ]),
            dict(id="keys", chapter="One decision, one ID", kind="compare", fixed=True, heading="One decision, one ID",
                 cols=["Situation", "Which ID?", "Result"],
                 rows=[["New signal, first send", "A new ID: entry-0042", "Order placed"],
                       ["Timeout, then retry", "The SAME ID: entry-0042", "Duplicate refused"],
                       ["Alert arrives twice", "The SAME ID: entry-0042", "Second one ignored"],
                       ["A truly new signal", "A new ID: entry-0043", "New order placed"]],
                 segs=[
                     dict(rows=0, say="Here's how the rule works in practice. One decision gets one ID, and keeps it."),
                     dict(rows=1, say="A new signal arrives. The program creates a new ID, for example entry zero zero four "
                                      "two, saves it, and sends the order."),
                     dict(rows=2, say="After a timeout, it retries with the same ID. If the first order did arrive, the "
                                      "duplicate is refused."),
                     dict(rows=3, say="If the alert message arrives twice, the program sees an ID it has already handled, "
                                      "and ignores the second one."),
                     dict(rows=4, say="Only a truly new decision gets a new ID. The classic bug is creating a fresh ID on "
                                      "every retry, which turns the protection off."),
                 ]),
            dict(id="checks", chapter="Checks before every order", kind="flow", heading="Checks before every order",
                 nodes=[("Seen ID?", "Already handled?"), ("Open orders", "One working?"), ("Position", "Already in?"),
                        ("Limits", "Size and count"), ("Send", "Then log it")],
                 segs=[
                     dict(upto=0, say="IDs are the first line of defence. Here's the full set of checks before every order. "
                                      "First: have I already handled this ID?"),
                     dict(upto=1, say="Second: is there already a working order for this idea? Ask the broker for open "
                                      "orders."),
                     dict(upto=2, say="Third: am I already in a position? Ask the broker, not your memory."),
                     dict(upto=3, say="Fourth: would this order break a limit, like the maximum size or the maximum number "
                                      "of orders today?"),
                     dict(upto=4, say="Only then send it, and write it to the log straight away."),
                     dict(upto=4, note="Seen ID? \u2192 open orders \u2192 position \u2192 limits \u2192 send + log.",
                          say="These checks take a fraction of a second. Skipping them can cost far more."),
                 ]),
            dict(id="cost", chapter="What a duplicate costs", kind="compare", fixed=True,
                 heading="Example: planned 1R, then duplicates", cols=["", "Shares", "Risk", "If stopped out"],
                 rows=[["The plan", "100", "$50", "\u22121R"], ["Sent twice", "200", "$100", "\u22122R"],
                       ["Sent three times", "300", "$150", "\u22123R"]],
                 segs=[
                     dict(rows=0, say="What does a duplicate cost? Example numbers. Your plan risks fifty cents a share on "
                                      "one hundred shares: fifty dollars, which is one R."),
                     dict(rows=1, say="The plan: one hundred shares, fifty dollars of risk. If the stop is hit, minus one R."),
                     dict(rows=2, say="Sent twice: two hundred shares, one hundred dollars of risk. A normal loss becomes "
                                      "minus two R."),
                     dict(rows=3, say="Sent three times, for example by an alert firing on every price update: three "
                                      "hundred shares, minus three R."),
                     dict(rows=3, say="And that's one trade. A bug that repeats all day can turn a careful risk plan into "
                                      "a disaster. Automation multiplies mistakes."),
                 ]),
            dict(id="recon", chapter="What is reconciliation?", kind="cards", heading="What is reconciliation?", segs=[
                dict(say="Now the second topic: reconciliation.", show=None),
                dict(say="Reconciliation means comparing your program's records with the broker's records, and fixing "
                         "any difference.", show="RECONCILE: your records vs the broker's"),
                dict(say="You compare three things: positions, open orders, and cash or buying power.",
                     show="Positions, open orders, cash"),
                dict(say="The broker's records are the truth. That's where your real money and real positions are. Your "
                         "program's memory is only a copy.", show="The broker is the source of truth"),
                dict(say="Reconcile when the program starts, after every fill, after any error or restart, and on a "
                         "regular schedule, like every few minutes.", show="At start, after fills, on a schedule"),
                dict(say="And reconcile at the end of every day, so no surprise is ever carried into tomorrow.",
                     show="And at the end of every day"),
            ]),
            dict(id="mismatch", chapter="A mismatch, worked", kind="compare", fixed=True,
                 heading="Example: a reconciliation check", cols=["", "Your records", "The broker", "Problem"],
                 rows=[["Shares held", "200", "300", "100 extra shares"], ["Stop orders", "For 200", "For 200",
                                                                           "100 shares unprotected"],
                       ["Buy orders", "None", "1 working", "An order you didn't expect"]],
                 segs=[
                     dict(rows=0, say="Here's a reconciliation check that finds a problem. Example numbers."),
                     dict(rows=1, say="Your records say two hundred shares. The broker says three hundred. There are one "
                                      "hundred shares you didn't know about, probably from a duplicate."),
                     dict(rows=2, say="Your stop orders cover two hundred shares, and the broker agrees. So one hundred "
                                      "shares have no stop at all."),
                     dict(rows=3, say="And there's a working buy order at the broker that your program doesn't know about. "
                                      "If it fills, the position grows again."),
                     dict(rows=3, say="Without reconciliation, the program would keep trading as if it held two hundred "
                                      "shares. Every decision after this would be based on a wrong picture."),
                 ]),
            dict(id="unprotected", chapter="The unprotected shares", kind="pattern",
                 heading="Why the mismatch matters", noise=0.02,
                 path=[[0, 0.60], [3, 0.64], [5, 0.60], [8, 0.62], [10, 0.56], [12, 0.58], [15, 0.46], [17, 0.49],
                       [20, 0.38], [22, 0.40], [24, 0.33]],
                 marks=[dict(kind="hline", y=0.52, label="STOP FOR 200 SHARES", color="stop", x0=1, phase=1),
                        dict(kind="point", at=15, where="low", label="200 shares stopped out", color="stop", phase=2),
                        dict(kind="text", x=19, y=0.72, text="100 shares still open, no stop", color="accent", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=12, phase=1, say="Here's what that mismatch can do. This is an illustrative example. Your "
                                                "stop protects two hundred shares."),
                     dict(upto=16, phase=2, say="Price falls through the stop, and two hundred shares are closed, as "
                                                "planned."),
                     dict(upto=25, phase=3, say="But the other one hundred shares are still open, with nothing to get them "
                                                "out. The loss on them keeps growing as price falls."),
                     dict(upto=25, phase=3, say="Your program thinks it's flat. It isn't. A reconciliation check after the "
                                                "stop would have caught this within minutes."),
                 ]),
            dict(id="action", chapter="When records disagree", kind="flow", heading="When records disagree",
                 nodes=[("Pause", "No new orders"), ("Protect", "Stop the extra"), ("Cancel", "Unknown orders"),
                        ("Tell you", "Alert a human"), ("Find cause", "Before restart")],
                 segs=[
                     dict(upto=0, say="So what should happen when the records disagree? First, pause. No new entries "
                                      "while the picture is wrong."),
                     dict(upto=1, say="Second, protect. Make sure every share at the broker has a stop, or reduce the "
                                      "position back to the plan."),
                     dict(upto=2, say="Third, cancel any working orders your program doesn't recognise."),
                     dict(upto=3, say="Fourth, alert a human: you. A message to your phone, with what was found."),
                     dict(upto=4, say="Fifth, find the cause before you restart. Was it a duplicate, a missed fill, or a "
                                      "manual trade?"),
                     dict(upto=4, note="Pause \u2192 protect \u2192 cancel unknown \u2192 alert \u2192 find the cause.",
                          say="Never let the program fix a mismatch by guessing and trading more. When in doubt, it should "
                              "do less, not more."),
                 ]),
            dict(id="causes", chapter="Other causes", kind="cards", heading="Other causes of mismatches", segs=[
                dict(say="Duplicates aren't the only cause. Here are other things reconciliation catches.", show=None),
                dict(say="A partial fill your program missed, so it thinks it holds less than it does.",
                     show="A missed partial fill"),
                dict(say="A manual trade you placed in the broker's app, while the program was running.",
                     show="Your own manual trades"),
                dict(say="A lost message, so a fill or a cancel never reached your program.", show="Lost messages"),
                dict(say="Company events like splits, which change the number of shares overnight.",
                     show="Splits change share counts"),
                dict(say="And a restart that wiped the program's memory. Each of these is harmless if you catch it fast, "
                         "and dangerous if you don't.", show="Restarts that wipe memory"),
            ]),
            dict(id="habits", chapter="Safety habits", kind="cards", heading="Safety habits that prevent both",
                 segs=[
                     dict(say="Here are simple habits that prevent most duplicate and mismatch problems.", show=None),
                     dict(say="Run only one copy of the program. Make it check at start-up, and refuse to run if another "
                              "copy is already running.", show="Only one copy, checked at start-up"),
                     dict(say="Save every order ID to a file before sending, so a restart remembers what was already "
                              "sent.", show="Save IDs before sending"),
                     dict(say="Put a hard cap on position size inside the program. Even a duplicate can't go past it.",
                          show="A hard cap on position size"),
                     dict(say="Don't trade the same account by hand while the program runs. If you must, pause the "
                              "program first.", show="No manual trades while it runs"),
                     dict(say="Give the program its own account or sub-account where your broker offers one, so its "
                              "positions never mix with trades you place yourself.", show="Its own account if possible"),
                     dict(say="Test every change on a paper account for a few days before it goes near real money, "
                              "and keep the old version ready so you can switch back quickly.",
                          show="Paper-test every change"),
                     dict(say="And read the reconciliation report every day, even when it says everything matches. "
                              "Especially then, because that's how you learn what normal looks like.",
                          show="Read the daily report"),
                 ]),
            dict(id="drill", chapter="A paper drill", kind="flow", heading="A paper drill for duplicates",
                 nodes=[("Same ID", "Send it twice"), ("Timeout", "Fake a slow reply"), ("Restart", "Mid-order"),
                        ("Manual", "Trade by hand"), ("Reconcile", "Did it catch all?")],
                 segs=[
                     dict(upto=0, say="Here's a drill to run on a paper account. First, send the same order twice with the "
                                      "same ID. Is the second one refused, or ignored?"),
                     dict(upto=1, say="Next, fake a timeout. Make your program think the reply never came. Does it ask the "
                                      "broker before retrying?"),
                     dict(upto=2, say="Restart the program while an order is working. Does it remember the order, or send "
                                      "a new one?"),
                     dict(upto=3, say="Place a small manual trade in the paper account while the program runs."),
                     dict(upto=4, say="Then run reconciliation. Did it spot the manual trade, and pause, and tell you?"),
                     dict(upto=4, note="Same ID \u2192 timeout \u2192 restart \u2192 manual \u2192 reconcile.",
                          say="If any step surprises you, fix it on paper. That's exactly what paper accounts are for."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A request timed out. You retry with a NEW order ID. What's the risk?",
                          options=["A duplicate order", "No risk at all", "Lower fees"], answer=0, tag="RETRIES"),
                     dict(text="Your records: 200 shares. The broker: 300 shares. Which is the truth?",
                          options=["Your records", "The broker", "The average: 250"], answer=1, tag="RECONCILE"),
                     dict(text="Planned risk 1R. The order was sent twice and both are stopped out. Result?",
                          options=["\u22121R", "\u22122R", "0R"], answer=1, tag="THE COST"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. An order request timed out, and your program retries with a new "
                             "order ID. What's the risk? A, a duplicate order. B, no risk at all. Or C, lower fees.",
                          "The answer is A, a duplicate order.",
                          "If the first request arrived, a new ID makes the retry look like a brand new order. Retry "
                          "with the same ID, and ask the broker first.") +
                       _q(1, "Question two. Your records say two hundred shares. The broker says three hundred. Which is "
                             "the truth? A, your records. B, the broker. Or C, the average, two hundred and fifty.",
                          "The answer is B, the broker.",
                          "The broker holds the real position. Pause, protect all three hundred shares, and find the "
                          "cause.") +
                       _q(2, "Question three. Your planned risk is one R. The order was sent twice, and both are stopped "
                             "out. What's the result? A, minus one R. B, minus two R. Or C, zero R.",
                          "The answer is B, minus two R.",
                          "Two orders means twice the size, so twice the planned loss.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Duplicates come from retries, double alerts, restarts, second copies, and people.",
                     show="Retries, alerts, restarts, copies"),
                dict(say="No reply doesn't mean no order. After a timeout, ask the broker before resending.",
                     show="No reply does not mean no order"),
                dict(say="One decision, one unique ID, kept on every retry. Check open orders, position and limits "
                         "before sending.", show="One decision, one ID, then checks"),
                dict(say="Reconcile with the broker often. The broker's records are the truth.",
                     show="Reconcile: the broker is the truth"),
                dict(say="On a mismatch: pause, protect, cancel unknown orders, alert yourself, and find the cause.",
                     show="Pause, protect, cancel, alert, find"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll build risk limits and an emergency kill switch: hard rules "
                         "that stop an automated system before small mistakes become big ones.",
                     show="Next: Risk Limits + the Kill Switch"),
                dict(say="All these lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
}
