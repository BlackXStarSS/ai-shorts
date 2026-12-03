"""lessons_part_a2.py - A-11..A-16 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

LESSONS = {
    # ------------------------------------------------------------------ A-11  (topics 033, 034, 035)
    "a11_read_a_candle": dict(
        code="A-11", track="A", topics=[33, 34, 35], playlist=START_HERE,
        title="How to Read a Candle",
        titles=["How to Read a Candlestick: Open, High, Low, Close Explained for Beginners",
                "Candle Body and Wicks Explained: Bullish vs Bearish Candles (Beginner Lesson 11)",
                "Start Here: How to Read a Candle on Any Price Chart"],
        thumb=("HOW TO", "READ A", "CANDLE"), thumb_tag="BEGINNER LESSON 11",
        thumb_setup="body_close", panel_tag="START HERE\nlesson 11",
        level="Start Here - lesson 11", seo_setup=None,
        extra_tags=["how to read a candlestick", "candlestick chart for beginners", "open high low close",
                    "candle body and wick", "bullish and bearish candles", "what does a long wick mean",
                    "how to read candlestick charts", "beginner trading course"],
        hashtags=["#candlesticks", "#chartreading", "#tradingforbeginners", "#priceaction"],
        summary=("Lesson 11 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn the four "
                 "prices inside every candle (open, high, low and close), what the body, the wicks and the range "
                 "show, how to tell a bullish candle from a bearish one, and what long wicks and big bodies can "
                 "suggest. Includes example numbers, big labelled candles and a practice quiz."),
        objectives=["The four prices in every candle: open, high, low, close",
                    "What the body, the wicks and the range show",
                    "Bullish vs bearish candles, and how to tell them apart",
                    "Reading one candle with example numbers",
                    "What long wicks, big bodies and small bodies can suggest",
                    "Why context matters more than one candle, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern",
                 path=[[0, 0.30], [7, 0.52], [11, 0.42], [19, 0.74], [23, 0.62], [31, 0.88]],
                 segs=[
                     dict(upto=12, label="AN EXAMPLE PRICE CHART",
                          say="Every candle on a price chart is a tiny story. It tells you where price started, "
                              "how far it travelled, and where it finished."),
                     dict(upto=24, label="AN EXAMPLE PRICE CHART",
                          say="In the chart types lesson, you met the candlestick chart. Today we zoom right in, "
                              "and read one candle at a time."),
                     dict(upto=32, label="AN EXAMPLE PRICE CHART",
                          say="You'll learn the four prices inside every candle, what the body and the wicks mean, "
                              "and how to tell buyers from sellers at a glance."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, the four prices that build every candle: the open, the high, the low and the close.",
                     show="Open, high, low and close"),
                dict(say="Then the parts of a candle: the body, the wicks, and the full range.",
                     show="The body, the wicks and the range"),
                dict(say="Next, bullish and bearish candles, and how to tell them apart in one second.",
                     show="Bullish vs bearish candles"),
                dict(say="Then we'll read a candle with simple example numbers, and see what long wicks and big "
                         "bodies can suggest.", show="Example numbers, wicks and bodies"),
                dict(say="Finally, why one candle on its own is never the whole story, some common mistakes, and a "
                         "quiz.", show="Context, mistakes, and a quiz"),
            ]),
            dict(id="period", chapter="One candle = one period", kind="cards", heading="One candle = one period",
                 segs=[
                     dict(say="Let's start with what a candle actually is.", show=None),
                     dict(say="Each candle shows what price did during one period of time. On a daily chart, one "
                              "candle is one day. On a five minute chart, one candle is five minutes.",
                          show="1 candle = 1 period of time"),
                     dict(say="During that period, price moves around as people buy and sell. The candle squeezes "
                              "all of that movement into one simple shape.",
                          show="All the moves, squeezed into one shape"),
                     dict(say="When the period ends, that candle is finished, and a new one starts right next to it. "
                              "Until then, the candle is still forming and can change shape.",
                          show="It can change shape until the period ends"),
                     dict(say="That's an important habit. Many traders wait for a candle to close before they decide "
                              "what it means.", show="Wait for the candle to close"),
                     dict(say="Time runs from left to right on the chart, so the newest candle is always the one on "
                              "the far right.", show="Newest candle = far right"),
                 ]),
            dict(id="ohlc", chapter="Open, high, low and close", kind="anatomy",
                 heading="The four prices in a candle",
                 candles=[dict(o=0.30, h=0.88, l=0.10, c=0.70)],
                 segs=[
                     dict(upto=1, tags=[],
                          say="Here's one big candle, so we can see every part. It's an illustrative example, not "
                              "real market data."),
                     dict(upto=1, tags=["open"],
                          say="The open is the first price of the period. It's where the candle starts."),
                     dict(upto=1, tags=["open", "high"],
                          say="The high is the highest price reached at any moment during the period. It's the very "
                              "top of the candle."),
                     dict(upto=1, tags=["open", "high", "low"],
                          say="The low is the lowest price reached during the period. It's the very bottom of the "
                              "candle."),
                     dict(upto=1, tags=["open", "high", "low", "close"],
                          say="And the close is the last price when the period ends. Many traders see it as the most "
                              "important of the four, because it's where buyers and sellers left things."),
                     dict(upto=1, tags=["open", "high", "low", "close"],
                          say="Open, high, low, close. Traders often shorten that to O H L C. Every candle on every "
                              "chart is built from just these four prices."),
                 ]),
            dict(id="parts", chapter="Body, wicks and range", kind="anatomy", heading="Body, wicks and range",
                 candles=[dict(o=0.30, h=0.88, l=0.10, c=0.70)],
                 segs=[
                     dict(upto=1, tags=["body"],
                          say="Now the parts. The thick part is the body. It covers the distance between the open "
                              "and the close."),
                     dict(upto=1, tags=["body", "upper wick"],
                          say="The thin line above the body is the upper wick. It shows prices that were reached "
                              "during the period, but didn't hold until the close."),
                     dict(upto=1, tags=["body", "upper wick", "lower wick"],
                          say="The thin line below the body is the lower wick. Some people call wicks shadows or "
                              "tails. It's the same thing."),
                     dict(upto=1, tags=["range"],
                          say="And the whole distance from the high to the low is the range of the candle. It shows "
                              "how far price travelled in that period."),
                     dict(upto=1, tags=["body", "range"],
                          say="So the body shows where price went from start to finish. The wicks show where it "
                              "tried to go, but couldn't stay."),
                 ]),
            dict(id="bullbear", chapter="Bullish vs bearish candles", kind="anatomy",
                 heading="Bullish vs bearish",
                 candles=[dict(o=0.25, h=0.86, l=0.14, c=0.74, name="BULLISH"),
                          dict(o=0.74, h=0.86, l=0.14, c=0.25, name="BEARISH")],
                 segs=[
                     dict(upto=1, tags=["0:open", "0:close"],
                          say="This green candle is bullish. It closed higher than it opened, so buyers won that "
                              "period. The open is at the bottom of the body, and the close is at the top."),
                     dict(upto=2, tags=["0:open", "0:close", "1:open", "1:close"],
                          say="This red candle is bearish. It closed lower than it opened, so sellers won. Now the "
                              "open is at the top of the body, and the close is at the bottom."),
                     dict(upto=2, tags=["0:range", "1:range"],
                          say="Look closely. Both candles have the same high and the same low. The range is "
                              "identical. Only the direction from open to close is different."),
                     dict(upto=2, tags=[],
                          say="Most charts use green for bullish and red for bearish, but you can change the colours. "
                              "Some charts use white and black. The rule never changes: close above open is bullish."),
                     dict(upto=2, tags=[],
                          say="And if the close is exactly the same as the open, the body is just a thin line. That "
                              "candle is neither bullish nor bearish."),
                 ]),
            dict(id="numbers", chapter="Reading a candle with numbers", kind="cards", fixed=True,
                 heading="Reading a candle with numbers", segs=[
                     dict(say="Let's read one candle with simple example numbers, just to practise the idea.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="A candle opens at 100 dollars, rises to a high of 106, drops to a low of 98, and "
                              "closes at 104.", show="Open 100 · High 106 · Low 98 · Close 104"),
                     dict(say="It closed above the open, so it's a bullish candle.",
                          show="Close 104 > open 100 = bullish"),
                     dict(say="The body runs from the open to the close: 104 minus 100 is a 4 dollar body.",
                          show="Body = 104 - 100 = 4"),
                     dict(say="The upper wick runs from the close up to the high: 106 minus 104 is 2 dollars. The "
                              "lower wick runs from the open down to the low: 100 minus 98, also 2 dollars.",
                          show="Upper wick = 2 · Lower wick = 2"),
                     dict(say="And the range is the high minus the low: 106 minus 98 is 8 dollars. Notice that the "
                              "body plus both wicks, 4 plus 2 plus 2, also adds up to 8.",
                          show="Range = 106 - 98 = 8 (= 4 + 2 + 2)"),
                     dict(say="So half of this candle's range was body. Buyers moved price up 4 dollars from the "
                              "open, and kept most of the ground they gained.", show="Body = half of the range"),
                 ]),
            dict(id="bearnum", chapter="A bearish candle, in numbers", kind="cards", fixed=True,
                 heading="A bearish candle, in numbers", segs=[
                     dict(say="Now a bearish example. Again, these are example numbers.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="A candle opens at 50, rises to 51, falls to a low of 44, and closes at 45.",
                          show="Open 50 · High 51 · Low 44 · Close 45"),
                     dict(say="It closed below the open, so it's bearish. The body is 50 minus 45, which is 5 "
                              "dollars.", show="Bearish body = 50 - 45 = 5"),
                     dict(say="On a bearish candle, the upper wick starts at the open: 51 minus 50 is 1 dollar. The "
                              "lower wick starts at the close: 45 minus 44, also 1 dollar.",
                          show="Upper wick = 1 · Lower wick = 1"),
                     dict(say="The range is 51 minus 44, which is 7 dollars. Most of it is body, so sellers were in "
                              "control for almost the whole period.", show="Range = 7, mostly body"),
                     dict(say="The trick to remember: on a green candle, the open is the bottom of the body. On a red "
                              "candle, the open is the top.", show="Green: open at bottom. Red: open at top."),
                 ]),
            dict(id="wicks", chapter="What long wicks can suggest", kind="anatomy", heading="Long wicks",
                 candles=[dict(o=0.22, h=0.92, l=0.16, c=0.34, name="LONG UPPER"),
                          dict(o=0.70, h=0.86, l=0.10, c=0.80, name="LONG LOWER")],
                 segs=[
                     dict(upto=1, tags=["0:upper wick"],
                          say="Wicks show prices that were tried and rejected. This first candle has a long upper "
                              "wick."),
                     dict(upto=1, tags=["0:upper wick", "0:close"],
                          say="During the period, buyers pushed price high. But by the close, sellers had pushed it "
                              "most of the way back down. Higher prices were tested, and they didn't hold."),
                     dict(upto=2, tags=["0:upper wick", "1:lower wick"],
                          say="The second candle has a long lower wick. Sellers pushed price down hard during the "
                              "period, then buyers stepped in and pushed it back up before the close."),
                     dict(upto=2, tags=["0:upper wick", "1:lower wick"],
                          say="So a long upper wick suggests selling pressure above. A long lower wick suggests "
                              "buying pressure below. Notice the word suggests."),
                     dict(upto=2, tags=[],
                          say="One wick is a clue about one period, not a signal to buy or sell. We'll learn how "
                              "traders combine clues like this in the price action lessons."),
                 ]),
            dict(id="bodies", chapter="Big bodies and small bodies", kind="anatomy", heading="Body size",
                 candles=[dict(o=0.14, h=0.90, l=0.10, c=0.86, name="BIG BODY"),
                          dict(o=0.46, h=0.62, l=0.38, c=0.53, name="SMALL BODY"),
                          dict(o=0.50, h=0.84, l=0.18, c=0.505, name="DOJI")],
                 segs=[
                     dict(upto=1, tags=["0:body"],
                          say="Body size matters too. A big body with small wicks means price moved strongly in one "
                              "direction and closed near the end of that move."),
                     dict(upto=1, tags=["0:body"],
                          say="A big green body like this one suggests buyers were in control for most of the "
                              "period. A big red body would suggest the same for sellers."),
                     dict(upto=2, tags=["0:body", "1:body"],
                          say="A small body means the open and the close were close together. Price didn't make much "
                              "progress, even if it moved around."),
                     dict(upto=3, tags=["2:body", "2:range"],
                          say="And this candle has a tiny body with long wicks on both sides. Price went up and down, "
                              "but finished almost where it started. Many traders call this a doji."),
                     dict(upto=3, tags=[],
                          say="A doji suggests balance, or indecision: neither side won that period. On its own, "
                              "it doesn't tell you what happens next."),
                 ]),
            dict(id="shapes", chapter="Candle shapes side by side", kind="compare", heading="Candle shapes side by side",
                 cols=["", "What you see", "What it may suggest"],
                 rows=[["Big green body", "Closes near its high", "Buyers in control"],
                       ["Big red body", "Closes near its low", "Sellers in control"],
                       ["Long upper wick", "Pushed back from the top", "Higher prices were rejected"],
                       ["Long lower wick", "Pushed back from the bottom", "Lower prices were rejected"],
                       ["Doji", "Close near the open", "Balance or indecision"]],
                 segs=[
                     dict(rows=0, say="Let's put the main shapes side by side. Remember, each one describes one period "
                                      "only."),
                     dict(rows=1, say="A big green body closes near its high. It suggests buyers were in control."),
                     dict(rows=2, say="A big red body closes near its low. It suggests sellers were in control."),
                     dict(rows=3, say="A long upper wick means price was pushed back from the top. Higher prices were "
                                      "rejected, at least for that period."),
                     dict(rows=4, say="A long lower wick means price was pushed back from the bottom. Lower prices were "
                                      "rejected."),
                     dict(rows=5, say="And a tiny body, or doji, closes near its open. It suggests balance, or "
                                      "indecision, between buyers and sellers."),
                 ]),
            dict(id="context", chapter="Context beats one candle", kind="pattern", heading="CONTEXT",
                 path=[[0, 0.82], [6, 0.62], [10, 0.70], [17, 0.32], [21, 0.48], [25, 0.33], [33, 0.70]],
                 marks=[dict(kind="hline", y=0.32, label="SUPPORT", phase=2),
                        dict(kind="point", at=17, where="low", label="1st touch", phase=2),
                        dict(kind="point", at=25, where="low", label="2nd touch", phase=3)],
                 segs=[
                     dict(upto=18, phase=1, label="AN EXAMPLE CHART",
                          say="Here's why context matters. This is an illustrative example. Price falls for a while, "
                              "and then stops falling at one area."),
                     dict(upto=22, phase=2, label="AN EXAMPLE CHART",
                          say="That low becomes a support level, the kind you learned about in the support and "
                              "resistance lesson. Buyers stepped in there and pushed price back up."),
                     dict(upto=26, phase=3, label="AN EXAMPLE CHART",
                          say="Later, price comes back. This candle touches the same level, then closes back above "
                              "it. On its own, that candle is small. At support, it means more."),
                     dict(upto=34, phase=3, label="AN EXAMPLE CHART",
                          say="Here, price climbs from there. But the same candle in the middle of nowhere would mean "
                              "very little. Where a candle appears matters as much as its shape."),
                     dict(upto=34, phase=3, label="AN EXAMPLE CHART",
                          say="And of course, price could just as easily have broken through. A candle gives you "
                              "information, not a promise."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the candle-reading mistakes beginners make most often.", show=None),
                dict(say="One: judging a candle before it closes. A candle that looks strong halfway through the "
                         "period can look completely different at the close.", show="1. Judging it before it closes"),
                dict(say="Two: mixing up the open and the close on red candles. On a bearish candle, the open is at "
                         "the top of the body.", show="2. Mixing up open and close on red"),
                dict(say="Three: treating one candle as a signal. A single long wick or big body is a clue, not a "
                         "reason to trade.", show="3. Treating one candle as a signal"),
                dict(say="Four: ignoring the timeframe. A big candle on a one minute chart might be a tiny wiggle on "
                         "the daily chart.", show="4. Ignoring the timeframe"),
                dict(say="And five: forgetting the colour settings. If someone changed the chart colours, check close "
                         "against open, not the colour.", show="5. Trusting colour over open vs close"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Pick a chart", "Any market, past data"), ("One candle", "Read its 4 prices"),
                        ("Name it", "Bullish or bearish?"), ("Describe it", "Body and wicks"),
                        ("Context", "Where did it appear?")],
                 segs=[
                     dict(upto=0, say="Here's a simple way to practise. Open any chart on a demo platform or a free "
                                      "charting site, and scroll back to some past data."),
                     dict(upto=1, say="Pick one candle and hover over it. Most platforms show its open, high, low and "
                                      "close at the top of the screen. Read all four out loud."),
                     dict(upto=2, say="Say whether it's bullish or bearish, by comparing the close with the open."),
                     dict(upto=3, say="Describe it in one sentence. For example: a big body with a short upper wick, "
                                      "so buyers held control until the close."),
                     dict(upto=4, say="Then zoom out and ask where it appeared: near a level, in a trend, or in the "
                                      "middle of nowhere."),
                     dict(upto=4, note="Ten candles a day, read slowly.",
                          say="Do this with ten candles a day for a week. Reading candles quickly is a skill, and it "
                              "comes from practice, not from memorising names."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A candle opens at 50 and closes at 47. What kind of candle is it?",
                          options=["Bullish", "Bearish", "Neither"], answer=1, tag="BULLISH OR BEARISH?"),
                     dict(text="Open 20, high 25, low 18, close 23. What is the range?",
                          options=["3", "5", "7"], answer=2, tag="FIND THE RANGE"),
                     dict(text="What does a long upper wick show about that period?",
                          options=["Price went up, then was pushed back down", "Price never went above the close",
                                   "The market was closed"], answer=0, tag="READ THE WICK"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A candle opens at 50 and closes at 47. What kind of candle is "
                             "it? A, bullish. B, bearish. Or C, neither.",
                          "The answer is B, bearish.",
                          "It closed below its open, so sellers won that period. On the chart, it would usually be "
                          "red, with the open at the top of the body.") +
                       _q(1, "Question two. A candle has an open of 20, a high of 25, a low of 18 and a close of 23. "
                             "What is the range? A, 3. B, 5. Or C, 7.",
                          "The answer is C, 7.",
                          "The range is the high minus the low: 25 minus 18 is 7. The body is 23 minus 20, which is "
                          "3, so A was the body, not the range.") +
                       _q(2, "Question three. What does a long upper wick show about that period? A, price went up, "
                             "then was pushed back down. B, price never went above the close. Or C, the market was "
                             "closed.",
                          "The answer is A.",
                          "The wick shows that higher prices were reached during the period, but didn't hold until "
                          "the close. It's a clue about rejection, not a signal on its own.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Every candle shows one period of time, built from four prices: open, high, low and close.",
                     show="1 candle = 1 period = O, H, L, C"),
                dict(say="The body runs from the open to the close. The wicks show prices that were reached but "
                         "didn't hold. The range runs from the high to the low.",
                     show="Body = open to close. Range = high to low."),
                dict(say="A candle that closes above its open is bullish. One that closes below its open is bearish.",
                     show="Close above open = bullish. Below = bearish."),
                dict(say="Long wicks suggest rejection. Big bodies suggest control. Tiny bodies suggest balance.",
                     show="Wicks = rejection. Bodies = control."),
                dict(say="And one candle is only a clue. Where it appears, and what comes next, matter more.",
                     show="Context matters more than one candle"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at three charts that build candles differently: "
                         "Heikin-Ashi, Renko, and Point and Figure.",
                     show="Next: Heikin-Ashi, Renko and Point and Figure"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson twelve.", show="See you in lesson 12"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-12  (topics 025, 026, 030)
    "a12_heikin_renko_pf": dict(
        code="A-12", track="A", topics=[25, 26, 30], playlist=START_HERE,
        title="Heikin-Ashi, Renko and Point and Figure",
        titles=["Heikin-Ashi, Renko and Point and Figure Charts Explained for Beginners",
                "Heikin-Ashi vs Renko vs Point and Figure: How Each Chart Is Built (Beginner Lesson 12)",
                "Start Here: Heikin-Ashi, Renko and P&F Charts, and Their Limits"],
        thumb=("HEIKIN-ASHI", "RENKO & P&F", "EXPLAINED"), thumb_tag="BEGINNER LESSON 12",
        thumb_setup="impulse", panel_tag="START HERE\nlesson 12",
        level="Start Here - lesson 12", seo_setup=None,
        extra_tags=["heikin ashi explained", "heikin ashi for beginners", "renko chart explained",
                    "point and figure chart", "how renko bricks work", "heikin ashi vs candlestick",
                    "chart types for beginners", "beginner trading course"],
        hashtags=["#heikinashi", "#renko", "#chartreading", "#tradingforbeginners"],
        summary=("Lesson 12 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn how "
                 "Heikin-Ashi candles, Renko bricks and Point and Figure columns are built, see all three drawn "
                 "from the same example data as a normal candle chart, and understand their limits, such as "
                 "Heikin-Ashi showing averaged prices instead of real ones. Includes example numbers, a side-by-side "
                 "comparison and a practice quiz."),
        objectives=["Why some charts smooth or filter price",
                    "How Heikin-Ashi candles are built, with example numbers",
                    "How Renko bricks are built, and why time disappears",
                    "How Point and Figure X and O columns work",
                    "All three on the same data as a candle chart",
                    "The limits of each, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern",
                 path=[[0, 0.10], [8, 0.55], [13, 0.25], [21, 0.75], [26, 0.45], [34, 0.95]],
                 brick=0.05, box=0.05,
                 segs=[
                     dict(upto=35, label="AN EXAMPLE PRICE CHART",
                          say="Here's a normal candlestick chart. Every candle shows every little move, up and down."),
                     dict(style="heikin", label="THE SAME DATA, SMOOTHED",
                          say="And here's the same data, drawn a different way. It looks calmer, with long runs of "
                              "the same colour. But some of what it shows isn't a real price."),
                     dict(style="renko", label="THE SAME DATA, AS BRICKS",
                          say="And here it is again, as neat bricks, with the time between them removed."),
                     dict(style="candles", label="AN EXAMPLE PRICE CHART",
                          say="Today you'll learn three of these alternative charts: Heikin-Ashi, Renko, and Point "
                              "and Figure. How each one is built, what it's good for, and where it can mislead you."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, why some traders want a chart that smooths or filters price at all.",
                     show="Why smooth or filter a chart?"),
                dict(say="Then Heikin-Ashi: how its candles are built, with simple example numbers.",
                     show="Heikin-Ashi, with example numbers"),
                dict(say="Next, Renko bricks, and why time disappears from a Renko chart.",
                     show="Renko bricks, and why time disappears"),
                dict(say="Then Point and Figure, the old chart made of X's and O's.",
                     show="Point and Figure: X's and O's"),
                dict(say="And finally, all three side by side, their honest limits, and a quiz.",
                     show="Side by side, the limits, and a quiz"),
            ]),
            dict(id="why", chapter="Why smooth a chart?", kind="cards", heading="Why smooth a chart?", segs=[
                dict(say="In the last lesson, you learned to read a single candle. A normal candle chart shows every "
                         "period exactly as it happened.", show=None),
                dict(say="That's honest, but it can be noisy. Small pullbacks, spikes and wicks can make it hard to "
                         "see the bigger direction.", show="Normal candles: every move, plus the noise"),
                dict(say="So some charts change how the picture is drawn. Heikin-Ashi averages prices, to make trends "
                         "look smoother.", show="Heikin-Ashi: averages prices"),
                dict(say="Renko and Point and Figure go further. They only draw something new when price moves by a "
                         "set amount, and they ignore time.", show="Renko and P&F: only draw real moves"),
                dict(say="There's always a trade-off. The less noise a chart shows, the more detail it hides, and "
                         "the later it can react.", show="Less noise = less detail, later signals"),
                dict(say="None of these charts can see the future. They're just different ways to look at the same "
                         "past prices.", show="Same past prices, different picture"),
            ]),
            dict(id="habuild", chapter="How Heikin-Ashi is built", kind="cards", fixed=True,
                 heading="How Heikin-Ashi is built", segs=[
                     dict(say="Heikin-Ashi is a Japanese term that roughly means average bar. Each candle is "
                              "calculated from the normal candle, plus the Heikin-Ashi candle before it.",
                          show="HEIKIN-ASHI = 'average bar'"),
                     dict(say="Let's use example numbers. A normal candle opens at 100, has a high of 110, a low of "
                              "96, and closes at 106.", show="EXAMPLE: open 100 · high 110 · low 96 · close 106"),
                     dict(say="The Heikin-Ashi close is the average of all four prices. 100 plus 110 plus 96 plus "
                              "106 is 412. Divided by 4, that's 103.",
                          show="HA close = (100 + 110 + 96 + 106) / 4 = 103"),
                     dict(say="The Heikin-Ashi open is the middle of the previous Heikin-Ashi candle's body. Say it "
                              "opened at 98 and closed at 102. The middle is 100.",
                          show="HA open = (98 + 102) / 2 = 100"),
                     dict(say="The high and the low are the highest and lowest of the real high, the real low, and "
                              "those two new numbers. Here, that's still 110 and 96.",
                          show="HA high = 110 · HA low = 96"),
                     dict(say="Now notice something important. The real last price was 106. The Heikin-Ashi candle "
                              "says it closed at 103. That 103 is an average, not a price anyone traded at.",
                          show="Real close 106. HA close 103 = an average."),
                 ]),
            dict(id="hacompare", chapter="Candles vs Heikin-Ashi", kind="pattern", heading="SAME DATA",
                 path=[[0, 0.10], [8, 0.55], [13, 0.25], [21, 0.75], [26, 0.45], [34, 0.95]],
                 segs=[
                     dict(upto=35, label="NORMAL CANDLES",
                          say="Let's compare them on the same data. This is an illustrative example. First, the "
                              "normal candles. You can see two pullbacks, with a mix of green and red candles."),
                     dict(style="heikin", label="HEIKIN-ASHI",
                          say="Now the same data as Heikin-Ashi. Because every candle is averaged with the one before, "
                              "the colours come in longer runs. Rising stretches look mostly green."),
                     dict(style="heikin", label="HEIKIN-ASHI",
                          say="That's why some traders like it for seeing a trend. Many strong rising Heikin-Ashi "
                              "candles have little or no lower wick."),
                     dict(style="candles", label="NORMAL CANDLES",
                          say="But flip back to normal candles. The real chart usually turned red sooner at each pullback. "
                              "Heikin-Ashi changes colour later, because averages are slow to react."),
                     dict(style="heikin", label="HEIKIN-ASHI",
                          say="So Heikin-Ashi is smoother, but slower. It shows the trend more clearly, and it "
                              "shows turns later."),
                 ]),
            dict(id="halimits", chapter="Heikin-Ashi: the limits", kind="cards", heading="Heikin-Ashi: the limits",
                 segs=[
                     dict(say="Here's what you must know before you use Heikin-Ashi.", show=None),
                     dict(say="Its open and close are averaged. They're not real prices, so you can't see exactly "
                              "where the market was trading.", show="Open and close are averages, not real prices"),
                     dict(say="That means you shouldn't place exact entries or stops from a Heikin-Ashi chart alone. "
                              "Check the price on a normal chart first.",
                          show="Check real prices before entries and stops"),
                     dict(say="It reacts late. By the time the colour changes, price may already have moved a long way.",
                          show="It reacts late to turns"),
                     dict(say="And it hides gaps. Because each open is the middle of the previous candle, a jump in "
                              "price between two candles doesn't show as a gap.", show="It hides gaps"),
                     dict(say="Many traders use it only as a second view, to judge the trend, while they read real "
                              "prices from normal candles.", show="Best as a second view of the trend"),
                 ]),
            dict(id="renkobuild", chapter="How Renko is built", kind="flow", fixed=True, heading="How Renko is built",
                 nodes=[("Brick size", "Example: $1"), ("Up brick", "Price +$1 from the last brick"),
                        ("Not enough", "Moves under $1 = nothing"), ("Reversal", "2 bricks the other way"),
                        ("No time axis", "Bricks, not candles")],
                 segs=[
                     dict(upto=0, say="Renko is also a Japanese name, from the word for brick. First you choose a brick "
                                      "size. In this example, one dollar."),
                     dict(upto=1, say="Say the last brick ended at 100 dollars. When price reaches 101, a new green "
                                      "brick is drawn, from 100 to 101."),
                     dict(upto=2, say="If price only moves to 101 dollars 80, nothing new is drawn. Moves smaller than "
                                      "one brick are simply ignored. At 102, the next brick appears."),
                     dict(upto=3, say="To draw a red brick after green ones, on most Renko charts price has to move "
                                      "two bricks the other way. From a top at 102, that means falling to 100."),
                     dict(upto=4, say="And there's no time on a Renko chart. A brick can take one minute or one week. "
                                      "If price goes nowhere, no bricks are drawn at all."),
                     dict(upto=4, note="Bricks only print on a full brick move.",
                          say="Many Renko charts build bricks from closing prices, and some platforms can choose "
                              "the brick size for you. Check how yours works."),
                 ]),
            dict(id="renkoview", chapter="Renko on the same data", kind="pattern", heading="SAME DATA",
                 path=[[0, 0.10], [8, 0.55], [13, 0.25], [21, 0.75], [26, 0.45], [34, 0.95]], brick=0.05,
                 marks=[dict(kind="hline", y=0.55, label="EXAMPLE LEVEL", dashed=True, phase=2)],
                 segs=[
                     dict(upto=35, phase=1, label="NORMAL CANDLES",
                          say="Here's another example chart, first as normal candles. A rise, a pullback, a rise, "
                              "another pullback, and a final push."),
                     dict(style="renko", phase=1, label="RENKO BRICKS",
                          say="And here's the same data as Renko bricks. Every brick is the same size. The small "
                              "wiggles are gone, and only moves of a full brick or more are left."),
                     dict(style="renko", phase=2, label="RENKO BRICKS",
                          say="Horizontal lines still work, because price levels are the same. This dashed line sits "
                              "at the same price on both charts."),
                     dict(style="candles", phase=2, label="NORMAL CANDLES",
                          say="But notice the width. The candle chart has one candle per period. The Renko chart has "
                              "a different number of bricks, because it ignores time completely."),
                     dict(style="renko", phase=2, label="RENKO BRICKS",
                          say="And you can't see wicks, or how long each move took. A fast crash and a slow drift "
                              "can look exactly the same."),
                 ]),
            dict(id="pfbuild", chapter="How Point and Figure is built", kind="cards", fixed=True,
                 heading="How Point and Figure is built", segs=[
                     dict(say="Point and Figure is one of the oldest chart types, used for over a century. It's "
                              "drawn with columns of X's and O's.", show="X = rising column · O = falling column"),
                     dict(say="Like Renko, you choose a box size. In this example, one dollar. And a reversal "
                              "amount, often three boxes.", show="EXAMPLE: box $1, reversal 3 boxes"),
                     dict(say="Price rises from 100 to 105. You draw five X's in one column, one for each dollar: "
                              "101, 102, 103, 104 and 105.", show="100 to 105 = 5 X's in one column"),
                     dict(say="Then price dips to 103. That's only two boxes down, less than three, so nothing new "
                              "is drawn.", show="Dip to 103 = 2 boxes = nothing"),
                     dict(say="Then it falls to 102. That's three boxes down from 105, so a new column starts: O's "
                              "at 104, 103 and 102.", show="Fall to 102 = new O column: 104, 103, 102"),
                     dict(say="Every new column is a change of direction. Like Renko, there's no time axis, and "
                              "small moves disappear. Some versions use closing prices, others use highs and lows.",
                          show="New column = new direction. No time axis."),
                 ]),
            dict(id="pfview", chapter="Point and Figure on the same data", kind="pattern", heading="SAME DATA",
                 path=[[0, 0.10], [8, 0.55], [13, 0.25], [21, 0.75], [26, 0.45], [34, 0.95]], box=0.05,
                 marks=[dict(kind="hline", y=0.55, label="EXAMPLE LEVEL", dashed=True, phase=2)],
                 segs=[
                     dict(upto=35, phase=1, label="NORMAL CANDLES",
                          say="One more illustrative example. Again, a rise, two pullbacks, and a final push, as "
                              "normal candles."),
                     dict(style="pf", phase=1, label="POINT AND FIGURE",
                          say="As Point and Figure, the whole chart becomes just a few columns. Three columns of X's "
                              "for the rises, and two columns of O's for the pullbacks."),
                     dict(style="pf", phase=2, label="POINT AND FIGURE",
                          say="Levels still line up. This dashed line is at the same price as before. Traders often "
                              "watch where columns of X's or O's stopped in the past."),
                     dict(style="pf", phase=2, label="POINT AND FIGURE",
                          say="It's very compact, and very clean. But a pullback smaller than three boxes would vanish "
                              "completely, and you lose all sense of time and speed."),
                 ]),
            dict(id="compare", chapter="Side by side", kind="compare", heading="Heikin-Ashi vs Renko vs P&F",
                 cols=["", "Heikin-Ashi", "Renko", "Point and Figure"],
                 rows=[["Built from", "Averaged candles", "Fixed-size bricks", "Columns of X and O"],
                       ["Time axis?", "Yes", "No", "No"],
                       ["Real prices?", "Not open and close", "Brick edges only", "Box levels only"],
                       ["Good for", "Seeing the trend", "Clean moves, levels", "Big turns, levels"],
                       ["Main limit", "Late, hides gaps", "No wicks or speed", "Small moves vanish"]],
                 segs=[
                     dict(rows=0, say="Let's put all three side by side."),
                     dict(rows=1, say="How they're built. Heikin-Ashi averages candles. Renko draws bricks of one fixed "
                                      "size. Point and Figure draws columns of X's and O's."),
                     dict(rows=2, say="Time. Heikin-Ashi keeps a normal time axis, one candle per period. Renko and "
                                      "Point and Figure throw time away."),
                     dict(rows=3, say="Real prices. Heikin-Ashi's open and close are averages. Renko and Point and "
                                      "Figure only show prices rounded to their bricks or boxes."),
                     dict(rows=4, say="What they're good for. Heikin-Ashi helps you see a trend. Renko shows clean moves "
                                      "and levels. Point and Figure shows big turns and levels very compactly."),
                     dict(rows=5, say="And the main limit. Heikin-Ashi is late and hides gaps. Renko hides wicks and "
                                      "speed. In Point and Figure, small moves vanish completely."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with these charts.", show=None),
                dict(say="One: placing orders from Heikin-Ashi prices. The averaged open and close may be far from "
                         "where the market really is.", show="1. Placing orders from averaged prices"),
                dict(say="Two: thinking a smooth chart means an easy market. The real market underneath still has "
                         "every spike and every pullback.", show="2. Smooth chart ≠ calm market"),
                dict(say="Three: forgetting that the last Renko brick or P&F column can still change. Bricks only "
                         "appear after price has already moved a full brick.", show="3. Forgetting the signals come late"),
                dict(say="Four: changing the brick or box size until the chart looks perfect. A different size gives "
                         "a completely different picture.", show="4. Tweaking the size to fit"),
                dict(say="And five: trusting backtests on Renko charts. Bricks are drawn after price has moved, so "
                         "results can look much better on paper than real trading would have been.",
                     show="5. Trusting results that look too good"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Normal chart", "Pick one past period"), ("Heikin-Ashi", "Where did colours flip?"),
                        ("Renko", "Try one brick size"), ("Compare", "What was hidden?"),
                        ("Note it", "One sentence each")],
                 segs=[
                     dict(upto=0, say="Here's a simple way to practise. Open a normal candle chart on a demo platform "
                                      "or a free charting site, and pick one past period."),
                     dict(upto=1, say="Switch the chart type to Heikin-Ashi. Note where the colours flipped, and how "
                                      "many candles later than on the normal chart."),
                     dict(upto=2, say="Switch to Renko, if your platform offers it, and choose one brick size. Don't "
                                      "keep changing it."),
                     dict(upto=3, say="Then go back to normal candles and ask: what did each chart hide? Wicks, gaps, "
                                      "time, or real prices?"),
                     dict(upto=4, say="Write one sentence about each chart. You'll quickly learn what each one is "
                                      "good for, and where it misleads you."),
                     dict(upto=4, note="Always check real prices on a normal chart.",
                          say="Whatever chart helps you see the trend, always check real prices on a normal candle "
                              "chart before you plan any trade."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Is a Heikin-Ashi close a real traded price?",
                          options=["Yes, always", "No, it's an average of four prices", "Only on daily charts"],
                          answer=1, tag="REAL OR AVERAGE?"),
                     dict(text="Renko brick size $1. The last brick ended at 50. Price rises to 50.70. New bricks?",
                          options=["0", "1", "2"], answer=0, tag="COUNT THE BRICKS"),
                     dict(text="On this Point and Figure chart, what does a column of O's show?",
                          options=["Falling prices", "Rising prices", "A gap"], answer=0,
                          pattern=dict(path=[[0, 0.10], [8, 0.55], [13, 0.25], [21, 0.75], [26, 0.45],
                                             [34, 0.95]], box=0.05, style="pf")),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Is a Heikin-Ashi close a real traded price? A, yes, always. B, "
                             "no, it's an average of four prices. Or C, only on daily charts.",
                          "The answer is B.",
                          "The Heikin-Ashi close is the average of the open, high, low and close. That's why you "
                          "check real prices on a normal chart before placing orders.") +
                       _q(1, "Question two. A Renko chart uses a one dollar brick. The last brick ended at 50 dollars. "
                             "Price rises to 50 dollars 70. How many new bricks are drawn? A, zero. B, one. Or C, two.",
                          "The answer is A, zero.",
                          "Price moved 70 cents, less than one full brick, so nothing new is drawn. A new brick only "
                          "appears when price reaches 51.") +
                       _q(2, "Question three. On this Point and Figure chart, what does a column of O's show? A, falling "
                             "prices. B, rising prices. Or C, a gap.",
                          "The answer is A, falling prices.",
                          "X columns show rising prices, and O columns show falling prices. Each new column is a "
                          "change of direction.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Heikin-Ashi averages each candle with the one before. It shows trends more smoothly, but "
                         "its open and close are not real prices.", show="Heikin-Ashi: smooth, but averaged"),
                dict(say="Renko draws equal bricks only when price moves a full brick. Time, wicks and small moves "
                         "disappear.", show="Renko: equal bricks, no time"),
                dict(say="Point and Figure uses columns of X's for rises and O's for falls, with a reversal rule, "
                         "often three boxes.", show="P&F: X's up, O's down, 3-box reversal"),
                dict(say="All three hide some detail, and all three can react late.",
                     show="All three hide detail and react late"),
                dict(say="Use them as a second view if they help you, and always check real prices on a normal "
                         "candle chart.", show="Check real prices on normal candles"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at range bars, tick charts and volume bars: "
                         "charts that start a new bar based on price or trading activity, instead of the clock.",
                     show="Next: Range, Tick and Volume Bars"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson thirteen.", show="See you in lesson 13"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-13  (topics 027, 028, 029)
    "a13_range_tick_volume_bars": dict(
        code="A-13", track="A", topics=[27, 28, 29], playlist=START_HERE,
        title="Range, Tick and Volume Bars",
        titles=["Range Bars, Tick Charts and Volume Bars Explained for Beginners",
                "Tick Charts vs Time Charts: How Range, Tick and Volume Bars Work (Beginner Lesson 13)",
                "Start Here: Range, Tick and Volume Bars, Simply Explained"],
        thumb=("RANGE, TICK", "& VOLUME BARS", "EXPLAINED"), thumb_tag="BEGINNER LESSON 13",
        thumb_setup="chop_filter", panel_tag="START HERE\nlesson 13",
        level="Start Here - lesson 13", seo_setup=None,
        extra_tags=["range bars explained", "tick chart explained", "volume bars", "tick chart vs time chart",
                    "what is a tick chart", "range bar chart for beginners", "chart types for day trading",
                    "beginner trading course"],
        hashtags=["#tickchart", "#rangebars", "#chartreading", "#tradingforbeginners"],
        summary=("Lesson 13 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn why "
                 "normal time-based candles look so different in busy and quiet markets, and how range bars, tick "
                 "charts and volume bars start a new bar based on price movement or trading activity instead of the "
                 "clock. Includes example numbers, side-by-side tables, honest limits and a practice quiz."),
        objectives=["Why time-based candles change in busy and quiet markets",
                    "How range bars work, with example numbers",
                    "How tick charts work: one tick = one trade",
                    "How volume bars work, and how they differ from ticks",
                    "All three side by side, and their data caveats",
                    "Common mistakes, which to start with, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", volume=True, noise=0.02,
                 path=[[0, 0.50], [2, 0.80], [4, 0.30], [6, 0.70], [8, 0.55], [12, 0.60], [16, 0.52], [20, 0.58],
                       [24, 0.54], [26, 0.85], [28, 0.62], [31, 0.92]],
                 vol=[[0, 3], [1, 3], [2, 3], [3, 2.5], [4, 2.5], [5, 2], [6, 2], [25, 2.5], [26, 3], [27, 2.5],
                      [28, 2], [29, 2]],
                 segs=[
                     dict(upto=9, label="AN EXAMPLE PRICE CHART",
                          say="Look at these candles. At the start, they're huge, and lots of trading is happening."),
                     dict(upto=24, label="AN EXAMPLE PRICE CHART",
                          say="Then, for a long stretch, they're tiny. Almost nothing happens, but the chart keeps "
                              "printing candles, because the clock keeps ticking."),
                     dict(upto=32, label="AN EXAMPLE PRICE CHART",
                          say="What if a new bar only started when price had actually moved, or when enough trading "
                              "had happened? That's the idea behind range bars, tick charts and volume bars, and it's "
                              "what you'll learn today."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, a quick recap of normal time bars, and the problem with them.",
                     show="Time bars, and their problem"),
                dict(say="Then range bars, which start a new bar after a set price range.",
                     show="Range bars: a new bar per price range"),
                dict(say="Next, tick charts, which start a new bar after a set number of trades.",
                     show="Tick charts: a new bar per number of trades"),
                dict(say="Then volume bars, which start a new bar after a set amount of shares or contracts trade.",
                     show="Volume bars: a new bar per amount traded"),
                dict(say="And finally, all three side by side, the honest limits, which one to start with, and a quiz.",
                     show="Side by side, limits, and a quiz"),
            ]),
            dict(id="timebars", chapter="Time bars: a quick recap", kind="cards", heading="Time bars: a quick recap",
                 segs=[
                     dict(say="Almost every chart you've seen so far uses time bars.", show=None),
                     dict(say="On a time chart, each candle covers the same amount of time. On a five minute chart, "
                              "a new candle starts every five minutes, no matter what.",
                          show="TIME BARS: a new candle every X minutes"),
                     dict(say="That's simple, and it's the default on almost every platform. You always know how "
                              "much time each candle represents.", show="Simple, and the default everywhere"),
                     dict(say="But markets don't move evenly through the day. Some hours are busy, with lots of "
                              "trades. Others are quiet, with very few.", show="Markets are busy, then quiet"),
                     dict(say="Range, tick and volume bars ignore the clock. They start a new bar only when "
                              "something has happened: price moved, or trades took place.",
                          show="The other bars ignore the clock"),
                     dict(say="One thing to know before we start: on these charts, bars are not evenly spaced in time. "
                              "Two bars side by side might be seconds apart, or an hour apart.",
                          show="Bars are NOT evenly spaced in time"),
                 ]),
            dict(id="problem", chapter="The problem with time", kind="pattern", volume=True, noise=0.02,
                 path=[[0, 0.50], [2, 0.80], [4, 0.30], [6, 0.70], [8, 0.55], [12, 0.60], [16, 0.52], [20, 0.58],
                       [24, 0.54], [26, 0.85], [28, 0.62], [31, 0.92]],
                 vol=[[0, 3], [1, 3], [2, 3], [3, 2.5], [4, 2.5], [5, 2], [6, 2], [25, 2.5], [26, 3], [27, 2.5],
                      [28, 2], [29, 2]],
                 segs=[
                     dict(upto=9, label="BUSY PERIOD",
                          say="Here's an illustrative example of a time chart, with volume bars underneath, so you "
                              "can see how much traded in each candle. In the busy period, candles are big and "
                              "volume is high."),
                     dict(upto=24, label="QUIET PERIOD",
                          say="In the quiet period, candles shrink and volume dries up. Lots of little candles, but "
                              "very little information in each one."),
                     dict(upto=32, label="BUSY AGAIN",
                          say="Then activity picks up again, and candles grow. On a time chart, a few big candles can "
                              "hide a lot of action, and many small candles can say almost nothing."),
                     dict(upto=32, label="BUSY AGAIN",
                          say="Activity-based bars try to fix this. In busy periods they print many bars, showing more "
                              "detail. In quiet periods they print very few."),
                 ]),
            dict(id="range", chapter="What are range bars?", kind="cards", heading="What are range bars?", segs=[
                dict(say="Let's start with range bars.", show=None),
                dict(say="Remember, the range of a bar is the distance from its high to its low. On a range bar "
                         "chart, every bar has the same range.", show="RANGE BARS: every bar has the same range"),
                dict(say="You choose the size, for example two dollars, or ten pips. A bar stays open until price has "
                         "covered that range. Then it closes, and the next bar starts.",
                     show="A bar closes when its range is filled"),
                dict(say="It doesn't matter how long that takes. In a fast market, a bar might finish in seconds. In "
                         "a slow market, one bar might take hours.", show="Seconds or hours: time doesn't count"),
                dict(say="Because every bar is the same height, the chart looks very even. Trends often appear as "
                         "steady staircases of bars in one direction.", show="Even bars, staircase trends"),
                dict(say="And when price chops sideways in a small area, few new bars are drawn, so a lot of that "
                         "noise is filtered out.", show="Sideways chop = few new bars"),
            ]),
            dict(id="rangeform", chapter="How a range bar forms", kind="flow", fixed=True,
                 heading="How a range bar forms",
                 nodes=[("Size", "Example: $2 range"), ("Open", "Bar starts at $100"),
                        ("Growing", "Low $99.50, high $101.20"), ("Complete", "High hits $101.50"),
                        ("Next bar", "Starts right away")],
                 segs=[
                     dict(upto=0, say="Here's how one range bar forms, with example numbers. We choose a range of two "
                                      "dollars."),
                     dict(upto=1, say="A new bar opens at 100 dollars."),
                     dict(upto=2, say="Price moves around. It dips to 99 dollars 50, and rises to 101 dollars 20. "
                                      "That's a range of 1 dollar 70, less than two, so the bar is still open."),
                     dict(upto=3, say="Then price reaches 101 dollars 50. Now the high minus the low is exactly two "
                                      "dollars. The bar is complete, and it closes there."),
                     dict(upto=4, say="The next bar starts straight away. Whether all that took ten seconds or two "
                                      "hours, it's one bar."),
                     dict(upto=4, note="Exact rules differ by platform. Check yours.",
                          say="Platforms build range bars in slightly different ways, for example where exactly the "
                              "next bar opens. So check how your own platform does it."),
                 ]),
            dict(id="tick", chapter="Tick charts", kind="cards", fixed=True, heading="Tick charts", segs=[
                dict(say="Next, tick charts.", show=None),
                dict(say="On a stock or futures exchange, a tick usually means one trade: one buyer and one seller "
                         "agreeing a price. A tick chart starts a new bar after a set number of trades.",
                     show="TICK = one trade (on exchanges)"),
                dict(say="On a 500 tick chart, for example, every bar contains exactly 500 trades. When trade "
                         "number 500 happens, the bar closes, and a new one starts.",
                     show="500-tick chart = a new bar every 500 trades"),
                dict(say="When the market is busy, 500 trades can happen in seconds, so many bars appear. When it's "
                         "quiet, one bar can take a long time.", show="Busy = many bars. Quiet = few bars."),
                dict(say="Tick charts are popular with some day traders in busy markets like index futures, because "
                         "they show more detail exactly when activity is high.",
                     show="Popular with some day traders"),
                dict(say="In forex, there's no central exchange, so a tick usually means a price update from your "
                         "broker or data feed. Two brokers can show different tick charts for the same pair.",
                     show="Forex 'ticks' = your feed's price updates"),
            ]),
            dict(id="volume", chapter="Volume bars", kind="cards", fixed=True, heading="Volume bars", segs=[
                dict(say="Now, volume bars.", show=None),
                dict(say="Volume is how much was traded: the number of shares, contracts or coins. A volume bar "
                         "chart starts a new bar after a set amount of volume.",
                     show="VOLUME BARS: a new bar per amount traded"),
                dict(say="On a 10,000 share volume chart, for example, each bar closes once 10,000 shares have "
                         "traded, however many trades that took.", show="Example: a new bar every 10,000 shares"),
                dict(say="So what's the difference from ticks? Ticks count trades. Volume counts size. Here are "
                         "example numbers: three trades, of 100 shares, 5,000 shares, and 200 shares.",
                     show="EXAMPLE: trades of 100, 5,000 and 200 shares"),
                dict(say="On a tick chart, that's three ticks. On a volume chart, it's 5,300 shares. One big trade "
                         "counts as one tick, but adds a lot of volume.",
                     show="= 3 ticks, but 5,300 shares"),
                dict(say="That's why volume bars react strongly to big orders, while tick charts react to how many "
                         "orders there are.", show="Ticks = how many trades. Volume = how much."),
            ]),
            dict(id="samehour", chapter="Same hour, different bars", kind="compare", fixed=True,
                 heading="Example: same hour, different bars",
                 cols=["", "Busy hour", "Quiet hour"],
                 rows=[["Trades", "30,000", "3,000"],
                       ["Shares traded", "2,000,000", "100,000"],
                       ["5-minute bars", "12", "12"],
                       ["500-tick bars", "60", "6"],
                       ["10k-share bars", "200", "10"]],
                 segs=[
                     dict(rows=0, say="Let's see what this means with example numbers. Imagine one busy hour, and one "
                                      "quiet hour, in the same market."),
                     dict(rows=1, say="In the busy hour, there are 30,000 trades. In the quiet hour, just 3,000."),
                     dict(rows=2, say="In the busy hour, 2 million shares trade. In the quiet hour, 100,000."),
                     dict(rows=3, say="A five minute chart prints 12 bars in each hour, because 60 minutes divided by 5 "
                                      "is 12. Busy or quiet, it makes no difference."),
                     dict(rows=4, say="A 500 tick chart is different. 30,000 trades divided by 500 is 60 bars in the "
                                      "busy hour. 3,000 divided by 500 is only 6 bars in the quiet hour."),
                     dict(rows=5, say="And a 10,000 share volume chart prints 200 bars in the busy hour, and just 10 in "
                                      "the quiet hour. The busier the market, the more bars you get."),
                 ]),
            dict(id="compare", chapter="Side by side", kind="compare", heading="Range vs tick vs volume bars",
                 cols=["", "Range bars", "Tick bars", "Volume bars"],
                 rows=[["New bar when", "Price covers the range", "Set number of trades", "Set amount traded"],
                       ["Measures", "Price movement", "Number of trades", "Size of trading"],
                       ["Bar height", "Always the same", "Varies", "Varies"],
                       ["Busy market", "More if price moves", "Many more bars", "Many more bars"],
                       ["Watch out", "No time or speed", "Feed-dependent", "Big trades skew it"]],
                 segs=[
                     dict(rows=0, say="Now let's put all three side by side."),
                     dict(rows=1, say="When a new bar starts. Range bars, when price covers the set range. Tick bars, "
                                      "after a set number of trades. Volume bars, after a set amount has traded."),
                     dict(rows=2, say="What each one measures: price movement, the number of trades, or the size of "
                                      "trading."),
                     dict(rows=3, say="Bar height. Range bars are always the same height. Tick and volume bars can be "
                                      "tall or short, like normal candles."),
                     dict(rows=4, say="In a busy market, tick and volume charts print many more bars. Range bars print "
                                      "more bars only if price is actually moving."),
                     dict(rows=5, say="And what to watch out for. Range bars hide time and speed. Tick charts depend on "
                                      "your data feed. Volume bars can be distorted by a few very large trades."),
                 ]),
            dict(id="data", chapter="Data and platform caveats", kind="cards", heading="Data and platform caveats",
                 segs=[
                     dict(say="Before you use any of these, there are a few practical things to know.", show=None),
                     dict(say="Not every platform offers them. Some only show range, tick or volume bars for certain "
                              "markets or data plans. Check what your platform supports.",
                          show="Not every platform offers them"),
                     dict(say="They depend heavily on the data feed. If your feed misses some trades, or bundles them "
                              "together, your bars will look different from someone else's.",
                          show="They depend on your data feed"),
                     dict(say="For forex and many crypto markets, there's no single official count of trades or "
                              "volume. Each broker or exchange only sees its own activity.",
                          show="Forex and crypto: no single official count"),
                     dict(say="And the settings change everything. A 100 tick chart and a 1,000 tick chart of the same "
                              "market can look like two different markets.", show="Different settings, different chart"),
                     dict(say="So if you use them, choose one setting, write it down, and stick with it while you "
                              "practise.", show="Choose one setting and keep it"),
                 ]),
            dict(id="mistakes", chapter="Limits and common mistakes", kind="cards",
                 heading="Limits and common mistakes", segs=[
                     dict(say="Here are the honest limits, and the mistakes beginners make most often.", show=None),
                     dict(say="One: forgetting that time is missing. Ten bars in a row might be ten seconds, or a "
                              "whole afternoon. Always check the clock as well.", show="1. Forgetting time is missing"),
                     dict(say="Two: thinking fewer bars means a calmer market. On a range chart, a quiet market and a "
                              "choppy one can both print very few bars.", show="2. Few bars ≠ safe market"),
                     dict(say="Three: comparing your chart with someone else's. Different feeds and settings give "
                              "different bars, so the same strategy can look different.",
                          show="3. Comparing charts with other feeds"),
                     dict(say="Four: believing these bars give better signals. They show the same market in a "
                              "different way. They don't predict the future any better.",
                          show="4. Thinking they predict better"),
                     dict(say="And five: switching chart types after every losing trade. That hides the real problem, "
                              "and stops you learning anything.", show="5. Switching after every loss"),
                 ]),
            dict(id="beginner", chapter="Which should a beginner use?", kind="cards",
                 heading="Which should a beginner use?", segs=[
                     dict(say="So which one should you use as a beginner?", show=None),
                     dict(say="Start with normal time charts. Almost all lessons, books and examples use them, so you "
                              "can compare what you see with what you learn.", show="Start with normal time charts"),
                     dict(say="Time charts also make it easy to think about sessions and news, because you always know "
                              "what time each candle is.", show="Easy to match with sessions and news"),
                     dict(say="Once you understand time charts, try a tick or range chart on a demo account, side by "
                              "side with your usual chart.", show="Later: try one side by side, on demo"),
                     dict(say="If it genuinely helps you read the market, keep it. If it just makes things more "
                              "confusing, there's no shame in going back.", show="Keep it only if it truly helps"),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Time chart", "Your usual chart"), ("Add one", "Tick or range chart"),
                        ("Busy period", "Count the bars"), ("Quiet period", "Count again"), ("Write it", "Note one thing")],
                 segs=[
                     dict(upto=0, say="Here's a simple practice routine. Open your usual time chart on a demo platform."),
                     dict(upto=1, say="Next to it, open the same market as a tick chart or a range chart, if your "
                                      "platform offers one. Choose one setting, and keep it."),
                     dict(upto=2, say="Find a busy period, like a market open, and count how many bars each chart "
                                      "printed."),
                     dict(upto=3, say="Then find a quiet period, and count again. You'll see the activity-based chart "
                                      "speed up and slow down, while the time chart stays the same."),
                     dict(upto=4, say="Write down one thing each chart showed you that the other didn't."),
                     dict(upto=4, note="Same market, two views: what did each one show?",
                          say="After a week, you'll know whether these charts help you, or whether time charts are "
                              "all you need for now."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="On a 500-tick chart, when does a new bar start?",
                          options=["After 500 trades", "Every 500 seconds", "After a $500 move"], answer=0,
                          tag="WHAT STARTS A BAR?"),
                     dict(text="Range bars of $2. A bar's low is $49. Price rises. At what price does the bar close?",
                          options=["$50", "$51", "$52"], answer=1, tag="FILL THE RANGE"),
                     dict(text="In a busy hour, a tick chart usually prints...",
                          options=["More bars than in a quiet hour", "The same number of bars", "No bars at all"],
                          answer=0, tag="BUSY OR QUIET?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. On a 500 tick chart, when does a new bar start? A, after 500 "
                             "trades. B, every 500 seconds. Or C, after a 500 dollar move.",
                          "The answer is A, after 500 trades.",
                          "On an exchange, each tick is usually one trade. So a 500 tick bar closes when trade number "
                          "500 happens, however long that takes.") +
                       _q(1, "Question two. You use range bars of two dollars. A bar's low is 49 dollars, and price "
                             "rises. At what price does the bar close? A, 50 dollars. B, 51 dollars. Or C, 52 dollars.",
                          "The answer is B, 51 dollars.",
                          "The bar is complete when its high minus its low equals the range. 51 minus 49 is two "
                          "dollars.") +
                       _q(2, "Question three. In a busy hour, a tick chart usually prints what? A, more bars than in a "
                             "quiet hour. B, the same number of bars. Or C, no bars at all.",
                          "The answer is A.",
                          "More trades means more bars on a tick chart. It's a time chart that prints the same number "
                          "of bars every hour.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Time charts start a new candle on the clock. Range, tick and volume bars don't. They start a "
                         "new bar when something happens.", show="Time bars follow the clock. These don't."),
                dict(say="Range bars close when price covers a set range, so every bar is the same height.",
                     show="Range bars: same height, set price range"),
                dict(say="Tick charts close after a set number of trades. Volume bars close after a set amount has "
                         "traded.", show="Tick = number of trades. Volume = amount."),
                dict(say="All three print more bars when the market is active, and fewer when it's quiet.",
                     show="Busy = more bars. Quiet = fewer bars."),
                dict(say="They depend on your platform, your data feed and your settings. Beginners should master "
                         "time charts first.", show="Master time charts first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at timeframes and chart scale: how to choose a "
                         "timeframe, and the difference between a linear and a logarithmic price scale.",
                     show="Next: Timeframes and Chart Scale"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson fourteen.", show="See you in lesson 14"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-14  (topics 031, 032)
    "a14_timeframes_scale": dict(
        code="A-14", track="A", topics=[31, 32], playlist=START_HERE,
        title="Timeframes and Chart Scale",
        titles=["Chart Timeframes Explained: How to Choose One (Plus Linear vs Log Scale)",
                "Linear vs Logarithmic Scale and Timeframes for Beginners (Beginner Lesson 14)",
                "Start Here: Timeframes and Chart Scale, Simply Explained"],
        thumb=("TIMEFRAMES", "& LOG SCALE", "EXPLAINED"), thumb_tag="BEGINNER LESSON 14",
        thumb_setup="structure", panel_tag="START HERE\nlesson 14",
        level="Start Here - lesson 14", seo_setup=None,
        extra_tags=["chart timeframes explained", "best timeframe for beginners", "linear vs logarithmic scale",
                    "log scale chart", "how to choose a timeframe", "higher timeframe vs lower timeframe",
                    "5 minute vs daily chart", "beginner trading course"],
        hashtags=["#timeframes", "#chartreading", "#tradingforbeginners", "#technicalanalysis"],
        summary=("Lesson 14 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what a "
                 "chart timeframe is, how smaller candles merge into bigger ones, how lower and higher timeframes "
                 "differ, and how to choose one that fits your schedule. Then learn the difference between a linear "
                 "and a logarithmic price scale, with simple percentage examples. Includes a practice quiz."),
        objectives=["What a timeframe is, and how candles merge",
                    "The same data on three timeframes",
                    "Lower vs higher timeframes, side by side",
                    "How to choose a timeframe that fits your life",
                    "Linear vs logarithmic scale, with % examples",
                    "Common mistakes, a practice routine and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern",
                 path=[[0, 0.25], [6, 0.45], [9, 0.36], [17, 0.66], [21, 0.55], [29, 0.82], [32, 0.74], [35, 0.90]],
                 segs=[
                     dict(upto=36, label="AN EXAMPLE PRICE CHART",
                          say="Here's a price chart with lots of small candles, and lots of ups and downs."),
                     dict(agg=6, label="THE SAME PRICES",
                          say="And here are exactly the same prices, with fewer, bigger candles. Same market, same "
                              "moves, a very different picture."),
                     dict(agg=1, label="AN EXAMPLE PRICE CHART",
                          say="The difference is the timeframe. Today you'll learn what timeframes are, how to choose "
                              "one, and a second setting that changes how charts look: the price scale."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what a timeframe is, and how small candles merge into bigger ones.",
                     show="What a timeframe is, and how candles merge"),
                dict(say="Then the same data on several timeframes, and how lower and higher timeframes compare.",
                     show="Lower vs higher timeframes"),
                dict(say="Next, how to choose a timeframe that fits your schedule.",
                     show="Choosing a timeframe that fits your life"),
                dict(say="Then the price scale: linear versus logarithmic, with simple percentage examples.",
                     show="Linear vs log scale, with % examples"),
                dict(say="And finally, common mistakes, a practice routine, and a quiz.",
                     show="Mistakes, practice, and a quiz"),
            ]),
            dict(id="what", chapter="What is a timeframe?", kind="cards", heading="What is a timeframe?", segs=[
                dict(say="You already know that each candle covers one period of time. The timeframe is the length "
                         "of that period.", show=None),
                dict(say="On a one minute chart, each candle is one minute. On a five minute chart, five minutes. On "
                         "a daily chart, a whole trading day.", show="TIMEFRAME = how much time 1 candle covers"),
                dict(say="Common timeframes are one, five and fifteen minutes, one and four hours, daily, weekly and "
                         "monthly. Platforms usually write them as 1m, 5m, 15m, 1H, 4H, D, W and M.",
                     show="1m · 5m · 15m · 1H · 4H · D · W · M"),
                dict(say="Lower timeframes, like one or five minutes, show lots of detail over a short stretch of "
                         "time.", show="LOWER timeframe = more detail, less history"),
                dict(say="Higher timeframes, like daily or weekly, show the big picture over months or years.",
                     show="HIGHER timeframe = big picture"),
                dict(say="The market is the same. Only the size of each candle changes. Think of it like a map: "
                         "you can zoom in to see streets, or zoom out to see the whole country.",
                     show="Like a map: streets or the whole country"),
            ]),
            dict(id="merge", chapter="Same data, four timeframes", kind="pattern", heading="SAME DATA",
                 path=[[0, 0.25], [6, 0.45], [9, 0.36], [17, 0.66], [21, 0.55], [29, 0.82], [32, 0.74], [35, 0.90]],
                 segs=[
                     dict(upto=36, label="5-MINUTE CANDLES",
                          say="Let's see it on a chart. This is an illustrative example: 36 five minute candles, so "
                              "three hours of trading. You can see every pullback."),
                     dict(agg=3, label="15-MINUTE CANDLES",
                          say="Now we merge every three candles into one. Three times five minutes is fifteen, so this "
                              "is the fifteen minute chart: 12 candles. The pullbacks are still there, but smaller."),
                     dict(agg=6, label="30-MINUTE CANDLES",
                          say="Merge six at a time, and you get the thirty minute chart: just 6 candles. Most of the "
                              "pullbacks are now hidden inside the candles' wicks and bodies."),
                     dict(agg=12, label="1-HOUR CANDLES",
                          say="And twelve at a time gives the one hour chart: only 3 candles for the same three "
                              "hours. It just says: price went up."),
                     dict(agg=1, label="5-MINUTE CANDLES",
                          say="None of these is wrong. They're all the same prices. Each timeframe just answers a "
                              "different question: what happened in detail, or what happened overall."),
                 ]),
            dict(id="mergenum", chapter="How candles merge", kind="cards", fixed=True, heading="How candles merge",
                 segs=[
                     dict(say="Here's exactly how candles merge, with example numbers. Three five minute candles "
                              "become one fifteen minute candle.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Candle one: open 100, high 102, low 99, close 101. Candle two: open 101, high 104, low "
                              "100, close 103. Candle three: open 103, high 103.50, low 101, close 102.",
                          show="100/102/99/101 · 101/104/100/103 · 103/103.5/101/102"),
                     dict(say="The open of the big candle is the open of the first small candle: 100.",
                          show="OPEN = first open = 100"),
                     dict(say="The high is the highest high of all three: 104, from candle two. The low is the lowest "
                              "low: 99, from candle one.", show="HIGH = highest high = 104 · LOW = lowest low = 99"),
                     dict(say="And the close is the close of the last small candle: 102.",
                          show="CLOSE = last close = 102"),
                     dict(say="So the fifteen minute candle is open 100, high 104, low 99, close 102. A bullish candle, "
                              "even though the last five minute candle was red.", show="15-minute: 100 / 104 / 99 / 102"),
                 ]),
            dict(id="perday", chapter="How many candles in a day?", kind="cards", fixed=True,
                 heading="How many candles in a day?", segs=[
                     dict(say="Let's count candles, using the regular US stock market day as an example. It runs from "
                              "9:30 in the morning to 4 in the afternoon, Eastern Time. That's six and a half hours.",
                          show="Example: 9:30 to 4:00 ET = 6.5 hours"),
                     dict(say="Six and a half hours is 390 minutes. So a one minute chart prints 390 candles in one "
                              "regular session.", show="1-minute chart: 390 candles a day"),
                     dict(say="A five minute chart prints 390 divided by 5, which is 78 candles.",
                          show="5-minute chart: 78 candles a day"),
                     dict(say="And a daily chart prints just one. One candle sums up the whole day.",
                          show="Daily chart: 1 candle a day"),
                     dict(say="Other markets have different hours. Forex and crypto trade around the clock, so they "
                              "print even more candles. Check the exchange for current trading hours.",
                          show="Other markets: different hours"),
                     dict(say="That's why a big move on a one minute chart can be a tiny wiggle on the daily chart. "
                              "Always check which timeframe you're looking at.", show="Always check the timeframe"),
                 ]),
            dict(id="compare", chapter="Lower vs higher timeframes", kind="compare", fixed=True,
                 heading="Lower vs higher timeframes",
                 cols=["", "Lower: 1-15 min", "Middle: 1-4 hours", "Higher: daily+"],
                 rows=[["Often used for", "Day trading", "Day and swing trading", "Swing and investing"],
                       ["Trades last", "Minutes to hours", "Hours to days", "Days to months"],
                       ["Noise", "High", "Medium", "Lower"],
                       ["Screen time", "A lot", "Some", "Little"],
                       ["Main danger", "Overtrading, costs", "Overnight moves", "Bigger stops, gaps"]],
                 segs=[
                     dict(rows=0, say="Let's compare lower, middle and higher timeframes."),
                     dict(rows=1, say="What they're often used for. Lower timeframes, from one to fifteen minutes, for "
                                      "day trading. Middle ones, one to four hours, for day and swing trading. Daily "
                                      "and above, for swing trading and investing."),
                     dict(rows=2, say="How long trades often last. Minutes to hours on low timeframes. Hours to days in "
                                      "the middle. Days to months on high ones."),
                     dict(rows=3, say="Noise. Low timeframes have lots of random wiggles. Higher timeframes are "
                                      "usually cleaner."),
                     dict(rows=4, say="Screen time. Low timeframes need you watching a lot. Daily charts can be checked "
                                      "once a day."),
                     dict(rows=5, say="And the main danger. Low timeframes tempt you to overtrade and pay lots of costs. "
                                      "Middle ones can be hit by moves overnight. High timeframes need bigger stops, "
                                      "and can gap."),
                 ]),
            dict(id="choose", chapter="Choosing your timeframe", kind="flow", heading="Choosing your timeframe",
                 nodes=[("Your schedule", "When can you watch?"), ("Holding time", "Minutes, hours or days?"),
                        ("Main chart", "Where you plan trades"), ("Higher chart", "For the big picture"),
                        ("Stick with it", "At least a few weeks")],
                 segs=[
                     dict(upto=0, say="So how do you choose? Start with your schedule. If you work all day, watching a "
                                      "one minute chart is not realistic."),
                     dict(upto=1, say="Next, decide how long you want to hold a trade: minutes, hours or days. That "
                                      "points you toward a group of timeframes."),
                     dict(upto=2, say="Then pick one main chart, where you plan your entries, stops and targets."),
                     dict(upto=3, say="Add one higher timeframe to check the big picture, like the trend and the main "
                                      "levels. Many traders use one that's roughly four to six times bigger."),
                     dict(upto=4, say="And stick with your choice for at least a few weeks. Jumping between timeframes "
                                      "until you find a chart you like is a common way to fool yourself."),
                     dict(upto=4, note="Fit the timeframe to your life, not the other way round.",
                          say="There's no best timeframe. There's only the one that fits your schedule, your patience, "
                              "and your plan."),
                 ]),
            dict(id="linear", chapter="Price scale: linear", kind="cards", fixed=True, heading="Price scale: linear",
                 segs=[
                     dict(say="Now the second setting: the price scale on the right side of your chart. There are two "
                              "main kinds, linear and logarithmic, or log for short.", show="Two scales: linear and log"),
                     dict(say="On a linear scale, equal distances mean equal amounts of money. Every 10 dollars takes "
                              "up the same height, wherever it is on the chart.", show="LINEAR: equal distance = equal $"),
                     dict(say="Here are example numbers. A move from 10 dollars to 20 dollars, and a move from 100 "
                              "dollars to 110 dollars, are both 10 dollars. On a linear scale, they look exactly the "
                              "same height.", show="$10 to $20 and $100 to $110: same height"),
                     dict(say="But for the person who bought, they're very different. 10 to 20 is a gain of 100%. 100 "
                              "to 110 is a gain of only 10%.", show="But +100% vs +10%"),
                     dict(say="Linear is the default on most platforms, and it's fine for short periods, where price "
                              "doesn't change by a huge amount.", show="Default, and fine for short periods"),
                 ]),
            dict(id="log", chapter="Price scale: logarithmic", kind="cards", fixed=True,
                 heading="Price scale: logarithmic", segs=[
                     dict(say="On a logarithmic scale, equal distances mean equal percentage changes.",
                          show="LOG: equal distance = equal %"),
                     dict(say="So a move from 10 to 20 dollars, which doubles the price, looks the same height as a "
                              "move from 100 to 200 dollars, which also doubles it. Both are plus 100%.",
                          show="$10 to $20 = $100 to $200 (both +100%)"),
                     dict(say="And the move from 100 to 110, only plus 10%, looks much smaller: on a log scale, it's "
                              "about seven times shorter than the move from 10 to 20.",
                          show="$100 to $110 (+10%): about 7x shorter"),
                     dict(say="Falls work the same way. A drop from 200 to 100 dollars, and a drop from 20 to 10 "
                              "dollars, are both minus 50%, so on a log scale they look the same.",
                          show="$200 to $100 = $20 to $10 (both -50%)"),
                     dict(say="Log scale is useful for long-term charts and for markets that have risen or fallen a "
                              "lot, because it shows every move in proportion.", show="Best for long periods and big moves"),
                 ]),
            dict(id="scalecompare", chapter="Linear vs log, side by side", kind="compare", fixed=True,
                 heading="Linear vs log: example numbers",
                 cols=["", "Linear scale", "Log scale"],
                 rows=[["Equal height", "Equal dollars", "Equal percent"],
                       ["$10 to $20 (+100%)", "Same as $100 to $110", "Same as $100 to $200"],
                       ["$100 to $110 (+10%)", "Same as $10 to $20", "About 7x smaller"],
                       ["$100 to $200 (+100%)", "10x taller than $10-$20", "Same as $10 to $20"],
                       ["Best for", "Short periods", "Long periods, big moves"]],
                 segs=[
                     dict(rows=0, say="Let's put the two scales side by side, with the same example numbers."),
                     dict(rows=1, say="Equal height means equal dollars on a linear scale, and equal percent on a log "
                                      "scale."),
                     dict(rows=2, say="A move from 10 to 20 dollars is plus 100%. On linear, it looks the same height as "
                                      "100 to 110, because both are 10 dollars. On log, it looks the same as 100 to 200, "
                                      "because both double the price."),
                     dict(rows=3, say="A move from 100 to 110, plus 10%, looks the same as 10 to 20 on linear. On log, "
                                      "it's about seven times smaller."),
                     dict(rows=4, say="A move from 100 to 200, plus 100%, is ten times taller than 10 to 20 on linear, "
                                      "because it's ten times more dollars. On log, they're the same height."),
                     dict(rows=5, say="So linear works well for short periods. Log works well for long periods, and for "
                                      "markets that have made very big moves."),
                 ]),
            dict(id="matters", chapter="When the scale matters", kind="cards", heading="When the scale matters", segs=[
                dict(say="So when does the scale really make a difference?", show=None),
                dict(say="On a five minute chart covering one day, price might only move a few percent. Linear and log "
                         "look almost the same, so it rarely matters.", show="Short charts: almost no difference"),
                dict(say="On a chart covering many years, where price has multiplied several times, the difference is "
                         "huge. Early moves can look flat on linear, even if they were large in percent.",
                     show="Long charts: a huge difference"),
                dict(say="Trendlines can look different on each scale. A line that fits perfectly on linear may not "
                         "fit on log, and the other way round.", show="Trendlines can change with the scale"),
                dict(say="Horizontal levels stay at the same price on both scales. Only the spacing between them "
                         "changes.", show="Horizontal levels stay at the same price"),
                dict(say="Most platforms let you switch with one click, often a small button marked log near the "
                         "price axis, or in the chart settings.", show="Usually one click to switch"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the timeframe and scale mistakes beginners make most often.", show=None),
                dict(say="One: timeframe hopping. Switching charts until one shows the signal you want is just "
                         "looking for permission.", show="1. Hopping until a chart agrees"),
                dict(say="Two: ignoring the bigger picture. A buy signal on a five minute chart means less if the "
                         "daily chart is falling hard.", show="2. Ignoring the higher timeframe"),
                dict(say="Three: starting on very low timeframes. One minute charts are fast, noisy and costly to "
                         "trade. Most beginners do better on slower charts.", show="3. Starting on 1-minute charts"),
                dict(say="Four: forgetting which timeframe you're on. Always check the label before judging a move "
                         "as big or small.", show="4. Not checking the timeframe label"),
                dict(say="And five: comparing long-term moves on a linear scale. For charts covering years, switch to "
                         "log, so you see moves in proportion.", show="5. Linear scale on long-term charts"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Daily chart", "Trend and levels"), ("Main chart", "e.g. 1 hour"),
                        ("Lower chart", "e.g. 15 minutes"), ("Log switch", "On a long chart"),
                        ("Write it", "One line each")],
                 segs=[
                     dict(upto=0, say="Here's a simple practice routine. Open one market on a demo platform, on the daily "
                                      "chart. Note the trend and one or two clear levels."),
                     dict(upto=1, say="Switch to your main timeframe, for example one hour. Does it agree with the daily "
                                      "picture, or is it doing something different?"),
                     dict(upto=2, say="Then look at a lower timeframe, like fifteen minutes, and notice how much more "
                                      "noise there is."),
                     dict(upto=3, say="Now go back to the daily chart, zoom out as far as you can, and switch between "
                                      "linear and log. Watch how the early part of the chart changes."),
                     dict(upto=4, say="Write one sentence about what each view showed you."),
                     dict(upto=4, note="Big picture first, then zoom in.",
                          say="Doing this regularly builds a strong habit: big picture first, then zoom in."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Three 5-minute candles merge into one 15-minute candle. What is its open?",
                          options=["The open of the first candle", "The close of the last candle",
                                   "The average of all three"], answer=0, tag="MERGE THE CANDLES"),
                     dict(text="On a log scale, which two moves look the same height?",
                          options=["$10 to $20 and $100 to $200", "$10 to $20 and $100 to $110",
                                   "$50 to $60 and $100 to $200"], answer=0, tag="LOG SCALE"),
                     dict(text="How many 5-minute candles are there in one hour?",
                          options=["5", "12", "60"], answer=1, tag="COUNT THE CANDLES"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Three five minute candles merge into one fifteen minute candle. "
                             "What is its open? A, the open of the first candle. B, the close of the last candle. Or C, "
                             "the average of all three.",
                          "The answer is A, the open of the first candle.",
                          "The merged candle opens where the first small candle opened, closes where the last one "
                          "closed, and takes the highest high and the lowest low.") +
                       _q(1, "Question two. On a log scale, which two moves look the same height? A, 10 to 20 dollars "
                             "and 100 to 200 dollars. B, 10 to 20 dollars and 100 to 110 dollars. Or C, 50 to 60 dollars "
                             "and 100 to 200 dollars.",
                          "The answer is A.",
                          "Both moves double the price, plus 100%. On a log scale, equal percentages take up equal "
                          "height.") +
                       _q(2, "Question three. How many five minute candles are there in one hour? A, 5. B, 12. Or C, 60.",
                          "The answer is B, 12.",
                          "60 minutes divided by 5 minutes is 12 candles.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The timeframe is how much time each candle covers. Small candles merge into big ones: "
                         "first open, highest high, lowest low, last close.",
                     show="Merge = first open, high, low, last close"),
                dict(say="Lower timeframes show more detail and more noise. Higher timeframes show the big picture.",
                     show="Lower = detail. Higher = big picture."),
                dict(say="Choose a main timeframe that fits your schedule, add one higher timeframe for context, and "
                         "stick with them.", show="Fit your schedule, then stick with it"),
                dict(say="On a linear scale, equal height means equal dollars. On a log scale, equal height means "
                         "equal percent.", show="Linear = equal $. Log = equal %."),
                dict(say="Use log for long-term charts and big moves. For short charts, the scale rarely matters.",
                     show="Log for long periods and big moves"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at gaps and volume: why price sometimes jumps, and "
                         "how to read the volume bars under your chart.", show="Next: Gaps and Volume"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson fifteen.", show="See you in lesson 15"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-15  (topics 036, 037)
    "a15_gaps_volume": dict(
        code="A-15", track="A", topics=[36, 37], playlist=START_HERE,
        title="Gaps and Volume",
        titles=["Price Gaps and Volume Explained for Beginners: How to Read Them on a Chart",
                "What Is a Gap in Trading? Gap Types, Gap Fills and the Volume Histogram (Beginner Lesson 15)",
                "Start Here: Gaps and Volume, Simply Explained"],
        thumb=("GAPS", "& VOLUME", "EXPLAINED"), thumb_tag="BEGINNER LESSON 15",
        thumb_setup="impulse", panel_tag="START HERE\nlesson 15",
        level="Start Here - lesson 15", seo_setup=None,
        extra_tags=["price gaps explained", "gap up gap down", "what is a gap fill", "types of gaps trading",
                    "volume histogram", "how to read volume", "trading volume for beginners", "gap risk stop loss",
                    "beginner trading course"],
        hashtags=["#gaps", "#volume", "#chartreading", "#tradingforbeginners"],
        summary=("Lesson 15 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what a "
                 "price gap is, why gaps happen, the four common gap types in simple terms, what a gap fill is, and "
                 "how a gap can jump past your stop loss. Then learn to read the volume histogram under your chart, "
                 "what volume spikes can suggest, and its limits. Includes example numbers and a practice quiz."),
        objectives=["What a gap is, and why gaps happen",
                    "Gap up, gap down, and four gap types",
                    "Gap fills, and the 'gaps always fill' myth",
                    "How a gap can jump past your stop (example numbers)",
                    "How to read the volume histogram and volume spikes",
                    "Volume's limits, common mistakes and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern",
                 path=[[0, 0.35], [8, 0.45], [9, 0.64, "gap"], [18, 0.74], [19, 0.50, "gap"], [28, 0.38]],
                 segs=[
                     dict(upto=9, label="AN EXAMPLE PRICE CHART",
                          say="Most of the time, each candle starts right where the last one finished."),
                     dict(upto=12, label="AN EXAMPLE PRICE CHART",
                          say="But sometimes price jumps. There's an empty space on the chart, where no trading "
                              "happened at all."),
                     dict(upto=29, label="AN EXAMPLE PRICE CHART",
                          say="Those jumps are called gaps. Today you'll learn why they happen, what they can mean, and "
                              "how they can hurt you. Then we'll learn to read the volume bars under your chart."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what a gap is, why gaps happen, and gaps up and down.",
                     show="What a gap is, and why it happens"),
                dict(say="Then four common types of gap, in simple terms, and what a gap fill is.",
                     show="Four gap types, and gap fills"),
                dict(say="Next, an important risk lesson: how a gap can jump right past your stop loss.",
                     show="How a gap can jump past your stop"),
                dict(say="Then volume: how to read the bars under your chart, and what volume spikes can suggest.",
                     show="Reading volume and volume spikes"),
                dict(say="And finally, volume's limits, common mistakes, a practice routine, and a quiz.",
                     show="Limits, mistakes, practice, and a quiz"),
            ]),
            dict(id="whatgap", chapter="What is a gap?", kind="cards", fixed=True, heading="What is a gap?", segs=[
                dict(say="A gap is an empty space between two candles, where price jumped from one level to another "
                         "without trading in between.", show="GAP = an empty space between two candles"),
                dict(say="Here are example numbers. A stock closes at 50 dollars on Monday. On Tuesday, it opens at 52 "
                         "dollars.", show="EXAMPLE: close $50, next open $52"),
                dict(say="Nobody traded at 51 at all. Price jumped straight from 50 to 52. On a daily chart, that "
                         "shows as an empty space.", show="No trading between $50 and $52"),
                dict(say="When the next candle opens higher, it's called a gap up. When it opens lower, it's a gap "
                         "down.", show="Opens higher = GAP UP. Lower = GAP DOWN."),
                dict(say="A clear gap usually means the new candle's low is above the old candle's high, or its high "
                         "is below the old candle's low, so the wicks don't overlap.",
                     show="A clear gap: the wicks don't overlap"),
            ]),
            dict(id="updown", chapter="Gap up and gap down", kind="pattern",
                 path=[[0, 0.35], [8, 0.45], [9, 0.64, "gap"], [18, 0.74], [19, 0.50, "gap"], [28, 0.38]],
                 marks=[dict(kind="arrow", at=9, where="low", text="GAP UP", dx=3, dy=0.25, phase=2),
                        dict(kind="arrow", at=19, where="high", text="GAP DOWN", dx=3, dy=0.2, phase=3)],
                 segs=[
                     dict(upto=9, phase=1, label="AN EXAMPLE CHART",
                          say="Here's an illustrative example on a daily chart. Price is drifting slowly higher."),
                     dict(upto=12, phase=2, label="AN EXAMPLE CHART",
                          say="Then the next candle opens far above the last one. That's a gap up. There's empty space "
                              "between the two candles."),
                     dict(upto=19, phase=2, label="AN EXAMPLE CHART",
                          say="Price holds up there for a while, and drifts a little higher."),
                     dict(upto=20, phase=3, label="AN EXAMPLE CHART",
                          say="Then the opposite happens. The next candle opens far below the last one. That's a gap "
                              "down."),
                     dict(upto=29, phase=3, label="AN EXAMPLE CHART",
                          say="Gaps show that something changed while the market wasn't trading, or that orders piled "
                              "up on one side very quickly."),
                 ]),
            dict(id="why", chapter="Why gaps happen", kind="cards", heading="Why gaps happen", segs=[
                dict(say="So why do gaps happen?", show=None),
                dict(say="Most gaps happen when a market reopens after being closed. News can arrive overnight, or over "
                         "a weekend, while the regular session is shut.", show="News arrives while the market is closed"),
                dict(say="Company results, economic reports and world events are common causes. When the market opens, "
                         "price jumps to reflect the new information.", show="Results, reports and world events"),
                dict(say="Stocks gap often, because their regular session closes every evening. Some trading happens "
                         "outside regular hours, but many charts only show the regular session.",
                     show="Stocks: gaps are common at the open"),
                dict(say="Forex trades around the clock on weekdays, so gaps there mostly appear when it reopens after "
                         "the weekend.", show="Forex: mostly weekend gaps"),
                dict(say="Crypto trades all the time, so true gaps are rare on most crypto charts. But fast news can "
                         "still make price jump in seconds.", show="Crypto: rare gaps, but fast jumps"),
            ]),
            dict(id="types", chapter="Four types of gaps", kind="compare", heading="Four types of gaps",
                 cols=["", "Where it appears", "May suggest"],
                 rows=[["Common gap", "Inside a range", "Not much. Often filled."],
                       ["Breakaway gap", "Out of a range", "A new move may be starting"],
                       ["Runaway gap", "Mid-way through a trend", "The trend is strong"],
                       ["Exhaustion gap", "After a long move", "The move may be tiring"]],
                 segs=[
                     dict(rows=0, say="Traders often sort gaps into four types. The names sound technical, but the ideas "
                                      "are simple."),
                     dict(rows=1, say="A common gap appears inside a sideways range. It usually doesn't mean much, and "
                                      "price often comes back to fill it."),
                     dict(rows=2, say="A breakaway gap jumps out of a range, often with high volume. It may be the start "
                                      "of a new move."),
                     dict(rows=3, say="A runaway gap, also called a continuation gap, appears in the middle of a strong "
                                      "trend. It suggests the trend has plenty of energy."),
                     dict(rows=4, say="And an exhaustion gap appears after a long move, often near the end. Price jumps "
                                      "one last time, then the move fades."),
                     dict(rows=4, say="Here's the honest part. You often only know which type it was afterwards. In the "
                                      "moment, a gap is just a gap."),
                 ]),
            dict(id="breakaway", chapter="A breakaway gap, with volume", kind="pattern", volume=True,
                 path=[[0, 0.40], [4, 0.50], [8, 0.42], [12, 0.50], [16, 0.43], [19, 0.49], [20, 0.62, "gap"],
                       [25, 0.80], [29, 0.72], [34, 0.92]],
                 vol=[[0, 0.8], [1, 0.8], [2, 0.8], [3, 0.8], [4, 0.8], [5, 0.8], [6, 0.8], [7, 0.8], [8, 0.8],
                      [9, 0.8], [10, 0.8], [11, 0.8], [12, 0.8], [13, 0.8], [14, 0.8], [15, 0.8], [16, 0.8],
                      [17, 0.8], [18, 0.8], [19, 0.8], [20, 5], [21, 2.5], [22, 1.5]],
                 marks=[dict(kind="hline", y=0.50, label="RANGE HIGH", phase=1),
                        dict(kind="arrow", at=20, where="high", text="GAP + HIGH VOLUME", dx=-6, dy=0.14, phase=2)],
                 segs=[
                     dict(upto=20, phase=1, label="AN EXAMPLE CHART",
                          say="Here's an illustrative example of a breakaway gap. Price moves sideways in a range, under "
                              "this range high. Volume, at the bottom, is fairly quiet."),
                     dict(upto=23, phase=2, label="AN EXAMPLE CHART",
                          say="Then price gaps up, clean above the range, and volume jumps. Many more shares are "
                              "changing hands than before."),
                     dict(upto=35, phase=2, label="AN EXAMPLE CHART",
                          say="In this example, price keeps rising. A gap out of a range, with a big rise in volume, is "
                              "what traders call a breakaway gap."),
                     dict(upto=35, phase=2, label="AN EXAMPLE CHART",
                          say="But don't treat it as a promise. Breakaway gaps can fail too, and price can fall straight "
                              "back into the range."),
                 ]),
            dict(id="fill", chapter="Gap fills", kind="pattern",
                 path=[[0, 0.30], [6, 0.38], [12, 0.40], [13, 0.60, "gap"], [17, 0.68], [24, 0.40], [31, 0.56]],
                 marks=[dict(kind="hline", y=0.40, label="CLOSE BEFORE THE GAP", dashed=True, phase=1),
                        dict(kind="point", at=24, where="low", label="GAP FILLED", phase=3)],
                 segs=[
                     dict(upto=14, phase=1, label="AN EXAMPLE CHART",
                          say="Now, gap fills. This illustrative example gaps up. The dashed line marks the close "
                              "before the gap."),
                     dict(upto=18, phase=2, label="AN EXAMPLE CHART",
                          say="At first, price holds above the gap and rises a little."),
                     dict(upto=25, phase=3, label="AN EXAMPLE CHART",
                          say="Then it falls all the way back to the close before the gap. The empty space has been "
                              "covered. Traders say the gap has been filled."),
                     dict(upto=32, phase=3, label="AN EXAMPLE CHART",
                          say="You'll often hear that gaps always fill. That's a myth. Many gaps fill, but some don't "
                              "for a very long time, and some never do."),
                     dict(upto=32, phase=3, label="AN EXAMPLE CHART",
                          say="So never trade on the belief that a gap must fill. The old close is just one more level "
                              "worth watching."),
                 ]),
            dict(id="gaprisk", chapter="Gap risk: when price jumps your stop", kind="cards", fixed=True,
                 heading="Gap risk: when price jumps your stop", segs=[
                     dict(say="Gaps matter for risk, so let's look at an example. These are example numbers.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="You buy 100 shares at 50 dollars, with a stop loss at 48. Your planned risk is 2 dollars "
                              "a share, times 100 shares: 200 dollars.", show="Buy 100 at $50, stop $48: plan = $200"),
                     dict(say="Overnight, bad news comes out. The next morning, the stock opens at 45 dollars, below your "
                              "stop.", show="Bad news: it opens at $45"),
                     dict(say="Your stop can't fill at 48, because no one traded there. A normal stop order becomes a "
                              "market order, and fills near 45, or even lower.", show="The stop fills near $45, not $48"),
                     dict(say="Now the loss is 5 dollars a share, times 100: 500 dollars. That's two and a half times "
                              "what you planned.", show="Real loss = $500, not $200"),
                     dict(say="That's why many traders hold smaller positions over nights, weekends and big news events, "
                              "or close trades before them. A stop loss limits risk, but it can't promise an exact price.",
                          show="Stops can't promise an exact price"),
                 ]),
            dict(id="whatvol", chapter="What is volume?", kind="cards", heading="What is volume?", segs=[
                dict(say="Now let's turn to volume.", show=None),
                dict(say="Volume is how much was traded during each candle. For stocks, it's the number of shares. For "
                         "futures, the number of contracts.", show="VOLUME = how much traded in each candle"),
                dict(say="Most platforms show volume as a row of bars under the price chart. This is called the volume "
                         "histogram. Each bar lines up with the candle above it.",
                     show="Volume bars sit under the candles"),
                dict(say="A tall bar means a lot was traded in that period. A short bar means very little.",
                     show="Tall bar = busy. Short bar = quiet."),
                dict(say="The bars are often coloured like the candles: green when the candle closed up, red when it "
                         "closed down. The colour shows the candle's direction, not who was buying or selling.",
                     show="Colour = the candle's direction only"),
                dict(say="Remember, every trade has a buyer and a seller. Volume tells you how active the market was, "
                         "not which side won.", show="Volume = activity, not who won"),
            ]),
            dict(id="readvol", chapter="Reading the volume histogram", kind="pattern", volume=True,
                 path=[[0, 0.18], [6, 0.44], [10, 0.31], [16, 0.62], [20, 0.49], [26, 0.74], [29, 0.68],
                       [31, 0.95], [34, 0.78]],
                 vol=[[1, 1.5], [2, 1.5], [3, 1.5], [4, 1.5], [5, 1.5], [6, 1.5], [7, 0.6], [8, 0.6], [9, 0.6],
                      [10, 0.6], [11, 1.5], [12, 1.5], [13, 1.5], [14, 1.5], [15, 1.5], [16, 1.5], [17, 0.6],
                      [18, 0.6], [19, 0.6], [20, 0.6], [31, 3.5], [32, 2.5]],
                 marks=[dict(kind="arrow", at=31, where="high", text="VOLUME SPIKE", dx=-5, dy=0.1, phase=3)],
                 segs=[
                     dict(upto=7, phase=1, label="AN EXAMPLE CHART",
                          say="Here's an illustrative example of an uptrend, with volume underneath. On the first rise, "
                              "volume is healthy."),
                     dict(upto=11, phase=1, label="AN EXAMPLE CHART",
                          say="During the pullback, volume gets lighter. Fewer shares trade while price dips."),
                     dict(upto=21, phase=2, label="AN EXAMPLE CHART",
                          say="Then it repeats. More volume on the rise, less on the pullback. Many traders see that as "
                              "a sign of a healthy trend."),
                     dict(upto=33, phase=3, label="AN EXAMPLE CHART",
                          say="Near the top, there's a sharp jump in price, and a volume spike: one bar much taller "
                              "than the rest."),
                     dict(upto=35, phase=3, label="AN EXAMPLE CHART",
                          say="Here, price turns lower afterwards. A spike after a long move can mean many traders are "
                              "rushing in, or taking profits. But a spike can also come at the start of a new move."),
                 ]),
            dict(id="pricevol", chapter="Price and volume together", kind="compare",
                 heading="Price and volume together",
                 cols=["", "What you see", "May suggest"],
                 rows=[["Up, volume rising", "More trading as it climbs", "Real interest"],
                       ["Up, volume falling", "Less trading as it climbs", "Move may be weakening"],
                       ["Busy breakout", "High volume at a level", "Stronger than a quiet one"],
                       ["Spike after a run", "One very tall bar", "Climax, or panic"],
                       ["Very low volume", "Few trades", "Less reliable moves"]],
                 segs=[
                     dict(rows=0, say="Let's put the main volume clues side by side. They're clues, not rules."),
                     dict(rows=1, say="Price rising while volume rises suggests real interest in the move."),
                     dict(rows=2, say="Price rising while volume keeps falling suggests the move may be weakening."),
                     dict(rows=3, say="A breakout of a level on high volume is usually taken more seriously than a quiet "
                                      "breakout."),
                     dict(rows=4, say="A huge spike after a long move can be a climax, where the last buyers rush in, or "
                                      "panic, where sellers rush out."),
                     dict(rows=5, say="And when volume is very low, price moves can be less reliable, and costs like the "
                                      "spread are often higher."),
                 ]),
            dict(id="caveats", chapter="Volume: the limits", kind="cards", heading="Volume: the limits", segs=[
                dict(say="Volume is useful, but it has real limits.", show=None),
                dict(say="In forex, there's no central exchange, so there's no single true volume number. Most forex "
                         "charts show tick volume: how many price updates your broker's feed had.",
                     show="Forex: usually 'tick volume' from your feed"),
                dict(say="In crypto, each exchange shows only its own volume, so numbers can differ a lot between "
                         "platforms.", show="Crypto: each exchange shows its own volume"),
                dict(say="Volume also follows the clock. In stocks, it's often highest near the open and the close, "
                         "and lower around midday. Compare bars with similar times of day.",
                     show="Volume is often highest near open and close"),
                dict(say="And volume describes what already happened. It can support what you see in price, but it "
                         "can't tell you what happens next.", show="It confirms. It doesn't predict."),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the gap and volume mistakes beginners make most often.", show=None),
                dict(say="One: believing every gap must fill, and trading against strong gaps because of it.",
                     show="1. 'Every gap must fill'"),
                dict(say="Two: holding big positions through earnings or weekend news, forgetting that a gap can jump "
                         "past the stop.", show="2. Big positions through big news"),
                dict(say="Three: reading green volume bars as buyers and red bars as sellers. The colour only shows "
                         "the candle's direction.", show="3. Green volume = buyers? No."),
                dict(say="Four: comparing a midday volume bar with an opening bar, and thinking the market has died.",
                     show="4. Comparing different times of day"),
                dict(say="And five: treating one volume spike as a signal on its own. Always look at where it happened, "
                         "and what price did.", show="5. One spike = a signal? No."),
            ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Daily stock chart", "Turn on volume"), ("Find 5 gaps", "Up and down"),
                        ("Name them", "Which type?"), ("Did they fill?", "How long did it take?"),
                        ("Check volume", "Busy or quiet?")],
                 segs=[
                     dict(upto=0, say="Here's a simple practice routine. Open a daily chart of a large stock or index fund "
                                      "on a demo platform, and turn on volume."),
                     dict(upto=1, say="Scroll back and find five gaps: some up, some down."),
                     dict(upto=2, say="For each one, guess its type: common, breakaway, runaway or exhaustion. Then look "
                                      "at what came next, and see if your guess held up."),
                     dict(upto=3, say="Check whether each gap filled, and how many days that took. Some will fill fast, "
                                      "some slowly, some not at all."),
                     dict(upto=4, say="And look at the volume on each gap day. Was it busier than normal, or quiet?"),
                     dict(upto=4, note="Five gaps, five notes, every week.",
                          say="Do this every week, and you'll quickly get a feel for how gaps and volume behave in the "
                              "market you trade."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="What does the empty space on this chart show?",
                          options=["A gap up", "A gap down", "A volume spike"], answer=0,
                          pattern=dict(path=[[0, 0.35], [8, 0.45], [9, 0.64, "gap"], [18, 0.74]],
                                       marks=[dict(kind="arrow", at=9, where="low", text="GAP UP", dx=3, dy=0.25,
                                                   phase=2)],
                                       upto=12, phase=1, reveal_upto=19, reveal_phase=2)),
                     dict(text="A stock closes at $30. Next day it opens at $33. What is that?",
                          options=["A gap up of $3", "A gap down of $3", "No gap"], answer=0, tag="GAP OR NOT?"),
                     dict(text="Your stop is at $48. Price gaps down and opens at $45. Where does a normal stop fill?",
                          options=["Exactly $48", "Near $45, or worse", "It never fills"], answer=1,
                          tag="GAP RISK"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. What does the empty space on this chart show? A, a gap up. B, a "
                             "gap down. Or C, a volume spike.",
                          "The answer is A, a gap up.",
                          "The next candle opened far above the previous one, leaving empty space where no trading "
                          "happened.") +
                       _q(1, "Question two. A stock closes at 30 dollars. The next day, it opens at 33 dollars. What is "
                             "that? A, a gap up of 3 dollars. B, a gap down of 3 dollars. Or C, no gap.",
                          "The answer is A, a gap up of 3 dollars.",
                          "It opened 3 dollars above the previous close, so price jumped up without trading in "
                          "between.") +
                       _q(2, "Question three. Your stop is at 48 dollars. Price gaps down and opens at 45. Where does a "
                             "normal stop order fill? A, exactly at 48. B, near 45, or worse. Or C, it never fills.",
                          "The answer is B, near 45, or worse.",
                          "No one traded at 48, so the stop becomes a market order at the next available price. That's "
                          "gap risk, and it's why position size matters.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A gap is an empty space between candles, where price jumped without trading. Gaps usually "
                         "come from news while the market was closed.", show="Gap = a jump with no trading between"),
                dict(say="Common, breakaway, runaway and exhaustion gaps are useful names, but you often only know the "
                         "type afterwards.", show="4 types, often only clear afterwards"),
                dict(say="Many gaps fill, but not all. And a gap can jump past your stop, so your real loss can be "
                         "bigger than planned.", show="Not all gaps fill. Gaps can jump stops."),
                dict(say="Volume shows how much traded in each candle. Read it together with price, and compare similar "
                         "times of day.", show="Volume = activity. Read it with price."),
                dict(say="Volume clues support what price shows. They don't predict the future.",
                     show="Volume confirms. It doesn't predict."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll get practical with your charting platform: how to "
                         "navigate a chart, draw horizontal levels, and practise with chart replay.",
                     show="Next: Using Your Charts"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson sixteen.", show="See you in lesson 16"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-16  (topics 038, 039, 040)
    "a16_using_your_charts": dict(
        code="A-16", track="A", topics=[38, 39, 40], playlist=START_HERE,
        title="Using Your Charts: Navigation, Levels and Replay",
        titles=["How to Use a Trading Chart: Navigation, Horizontal Levels and Chart Replay",
                "Chart Replay Practice for Beginners: Draw Levels and Practise Without Risk (Beginner Lesson 16)",
                "Start Here: Using Your Charts, Drawing Levels and Replay Practice"],
        thumb=("USING", "YOUR CHARTS", "+ REPLAY"), thumb_tag="BEGINNER LESSON 16",
        thumb_setup="sr_bounce", panel_tag="START HERE\nlesson 16",
        level="Start Here - lesson 16", seo_setup=None,
        extra_tags=["how to use trading charts", "chart replay practice", "how to draw support and resistance",
                    "horizontal levels trading", "bar replay", "backtesting for beginners",
                    "charting platform tutorial", "beginner trading course"],
        hashtags=["#chartreplay", "#supportandresistance", "#chartreading", "#tradingforbeginners"],
        summary=("Lesson 16 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn the parts "
                 "of a charting screen, how to zoom and scroll with a simple top-down routine, how to draw clean "
                 "horizontal levels, and how to practise with chart replay, one candle at a time, without risking "
                 "money. Includes a replay example, a way to keep score with example numbers, and a practice quiz."),
        objectives=["The main parts of a charting screen",
                    "How to zoom and scroll, with a top-down routine",
                    "How to draw clean horizontal levels",
                    "Lines or zones, and keeping your chart clean",
                    "What chart replay is, and a replay practice routine",
                    "Keeping score honestly, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern",
                 path=[[0, 0.5], [5, 0.70], [9, 0.33], [14, 0.72], [18, 0.31], [23, 0.70], [27, 0.45], [30, 0.62],
                       [34, 0.88]],
                 segs=[
                     dict(upto=12, label="AN EXAMPLE PRICE CHART",
                          say="You've learned how to read candles, chart types, timeframes, gaps and volume. Now it's "
                              "time to actually use a chart."),
                     dict(upto=24, label="AN EXAMPLE PRICE CHART",
                          say="Moving around it, marking the prices that matter, and practising on the past, one "
                              "candle at a time."),
                     dict(upto=35, label="AN EXAMPLE PRICE CHART",
                          say="This is the last lesson in the chart reading part of Start Here. By the end, you'll have "
                              "a simple routine you can use on any charting platform, without risking any money."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, a quick tour of a charting screen, so you know where everything usually is.",
                     show="A tour of the chart screen"),
                dict(say="Then how to zoom and scroll, with a simple top-down routine.",
                     show="Zooming and scrolling, top-down"),
                dict(say="Next, how to draw clean horizontal levels, and when to use a zone instead of a line.",
                     show="Drawing horizontal levels"),
                dict(say="Then chart replay: a way to practise on past data, candle by candle.",
                     show="Chart replay practice"),
                dict(say="And finally, how to keep score honestly, common mistakes, and a quiz.",
                     show="Keeping score, mistakes, and a quiz"),
            ]),
            dict(id="tour", chapter="A tour of the chart screen", kind="cards", heading="A tour of the chart screen",
                 segs=[
                     dict(say="Every platform looks a bit different, but most charting screens have the same parts.",
                          show=None),
                     dict(say="At the top, there's a box for the symbol, the short code for the market you're "
                              "looking at. Next to it, buttons for the timeframe and the chart type.",
                          show="Top: symbol, timeframe, chart type"),
                     dict(say="On the right side is the price axis. On the bottom is the time axis. The latest candle "
                              "is always on the far right.", show="Right: price axis. Bottom: time axis."),
                     dict(say="Usually on the left, there's a toolbar of drawing tools: lines, horizontal levels, "
                              "boxes, text and a ruler for measuring.", show="Left: drawing tools"),
                     dict(say="When you move the mouse over the chart, a crosshair appears. It shows the exact price "
                              "and time under your cursor, and often that candle's open, high, low and close.",
                          show="Crosshair: exact price, time and OHLC"),
                     dict(say="And there's usually a menu for indicators, and a place to save your layout. Don't "
                              "worry about indicators yet. A clean chart is the best place to start.",
                          show="Indicators can wait. Start clean."),
                 ]),
            dict(id="navigate", chapter="Zooming and scrolling", kind="cards", heading="Zooming and scrolling",
                 segs=[
                     dict(say="Now, moving around the chart. The exact buttons vary, so check your platform's help "
                              "pages, but these work on many of them.", show=None),
                     dict(say="To zoom in and out, scroll the mouse wheel over the chart, or pinch on a phone or "
                              "tablet. Zooming out shows more candles. Zooming in shows fewer, bigger candles.",
                          show="Zoom: mouse wheel or pinch"),
                     dict(say="To go back in time, click and drag the chart to the right. To come back, drag left, "
                              "or use the button that jumps to the latest candle.",
                          show="Drag to scroll back, jump back to now"),
                     dict(say="You can usually drag the price axis up and down to stretch or squash the chart. If "
                              "things look strange, look for an auto-scale or reset option.",
                          show="Drag the price axis. Reset if it looks odd."),
                     dict(say="Zooming is not the same as changing the timeframe. Zooming shows more or fewer of the "
                              "same candles. A new timeframe builds different candles.",
                          show="Zoom ≠ timeframe"),
                 ]),
            dict(id="topdown", chapter="A top-down routine", kind="flow", heading="A top-down routine",
                 nodes=[("Zoom out", "Higher timeframe"), ("Big picture", "Trend and main levels"),
                        ("Your timeframe", "Switch down"), ("Scroll back", "Recent context"),
                        ("Back to now", "Latest candle")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine many traders use every time they open a chart. Start on a "
                                      "higher timeframe, like the daily chart, and zoom out."),
                     dict(upto=1, say="Look at the big picture. Is price rising, falling, or moving sideways? Where are "
                                      "the obvious turning points?"),
                     dict(upto=2, say="Then switch down to the timeframe you actually plan to trade on."),
                     dict(upto=3, say="Scroll back a little to see the recent context: what happened in the last few "
                                      "days or sessions."),
                     dict(upto=4, say="And finally, jump back to the latest candle. Now you know where today's price "
                                      "sits in the bigger story."),
                     dict(upto=4, note="Big picture first, then zoom in.",
                          say="It takes a minute or two, and it stops you from judging a market by its last ten "
                              "candles."),
                 ]),
            dict(id="draw", chapter="Drawing a horizontal level", kind="flow", heading="Drawing a horizontal level",
                 nodes=[("Find a turn", "A clear high or low"), ("More touches?", "Price reacted again"),
                        ("Draw it", "Horizontal line tool"), ("Extend right", "Into the future"),
                        ("Label it", "Why does it matter?")],
                 segs=[
                     dict(upto=0, say="Now, horizontal levels. In the support and resistance lesson, you learned why "
                                      "they matter. Here's how to draw one. First, find a clear turning point, where "
                                      "price obviously stopped and reversed."),
                     dict(upto=1, say="Next, check whether price reacted near that same price again. Two or more "
                                      "reactions make a level more worth watching."),
                     dict(upto=2, say="Then pick the horizontal line tool, and click at that price. Most platforms "
                                      "draw a flat line across the whole chart."),
                     dict(upto=3, say="Make sure it extends to the right, past the latest candle. That's where it's "
                                      "useful, because it shows where price might react next."),
                     dict(upto=4, say="And add a short label, like daily high or weekly low, so you remember why you "
                                      "drew it."),
                     dict(upto=4, note="Draw it before price gets there.",
                          say="Draw your levels before price reaches them. A line drawn after the move teaches you "
                              "nothing."),
                 ]),
            dict(id="levels", chapter="Levels on a chart", kind="pattern",
                 path=[[0, 0.5], [5, 0.70], [9, 0.33], [14, 0.72], [18, 0.31], [23, 0.70], [27, 0.45], [30, 0.62],
                       [34, 0.88]],
                 marks=[dict(kind="point", at=5, where="high", phase=1),
                        dict(kind="point", at=14, where="high", phase=2),
                        dict(kind="hline", y=0.71, label="RESISTANCE", phase=3),
                        dict(kind="point", at=9, where="low", phase=4),
                        dict(kind="point", at=18, where="low", phase=4),
                        dict(kind="hline", y=0.32, label="SUPPORT", phase=5)],
                 segs=[
                     dict(upto=8, phase=1, label="AN EXAMPLE CHART",
                          say="Let's try it on an illustrative example. Price rises, and turns lower at this high. "
                              "That's a clear turning point."),
                     dict(upto=17, phase=2, label="AN EXAMPLE CHART",
                          say="Later, price rises again, and turns lower near the same price. That's a second reaction."),
                     dict(upto=17, phase=3, label="AN EXAMPLE CHART",
                          say="So we draw a horizontal line there, and extend it to the right. This is a resistance "
                              "level."),
                     dict(upto=20, phase=5, label="AN EXAMPLE CHART",
                          say="Below, price has turned higher twice at about the same low. That's a support level. "
                              "Now the chart has just two clear lines."),
                     dict(upto=35, phase=5, label="AN EXAMPLE CHART",
                          say="Price moved between them for a while, and later broke above resistance. The lines didn't "
                              "predict that. They just showed you where to pay attention."),
                 ]),
            dict(id="zone", chapter="Line or zone?", kind="cards", heading="Line or zone?", segs=[
                dict(say="A common question: should a level be a thin line, or a wider zone?", show=None),
                dict(say="Price rarely turns at exactly the same cent twice. Touches are usually close, not perfect.",
                     show="Touches are close, not perfect"),
                dict(say="So many traders draw a zone: a box from the highest touch to the lowest one, using the "
                         "rectangle tool.", show="ZONE: a box around the touches"),
                dict(say="Decide whether you'll draw through the wicks or the candle bodies, and then stay consistent. "
                         "Don't switch just to make a line fit.", show="Wicks or bodies: pick one, stay consistent"),
                dict(say="Keep zones fairly narrow. A zone that covers half the chart isn't telling you anything.",
                     show="Keep zones narrow"),
                dict(say="Levels on higher timeframes usually matter more than levels on very low timeframes, because "
                         "more traders can see them.", show="Higher timeframe levels usually matter more"),
            ]),
            dict(id="clean", chapter="Keep your chart clean", kind="cards", heading="Keep your chart clean", segs=[
                dict(say="It's tempting to draw a line at every little wiggle. Please don't.", show=None),
                dict(say="Too many lines means price is always near one of them, so none of them help you decide "
                         "anything.", show="Too many lines = no useful lines"),
                dict(say="A good start is two to four levels per chart: the most obvious ones, that you'd still notice "
                         "if you zoomed out.", show="Aim for 2 to 4 clear levels"),
                dict(say="Use one colour for higher timeframe levels, and another for your trading timeframe, so you "
                         "can tell them apart at a glance.", show="Colour by timeframe"),
                dict(say="Once a week, delete levels that price has blown through and that no longer matter.",
                     show="Delete old levels each week"),
                dict(say="And save your layout or template, so your chart looks the same every time you open it.",
                     show="Save your layout"),
            ]),
            dict(id="replay", chapter="What is chart replay?", kind="cards", fixed=True, heading="What is chart replay?",
                 segs=[
                dict(say="Now, one of the best practice tools there is: chart replay.", show=None),
                dict(say="Chart replay takes you back to a date in the past, and hides every candle after it. Then it "
                         "shows the next candles one at a time, as if the market were live.",
                     show="REPLAY: hide the future, then step forward"),
                dict(say="You can step forward one candle at a time, or press play and let it run at a chosen speed.",
                     show="Step one candle, or press play"),
                dict(say="It lets you practise reading charts and making decisions without knowing what happens next, "
                         "and without risking any money.", show="Practise decisions, no money at risk"),
                dict(say="Many platforms have it, sometimes called bar replay or market replay. Many free charting "
                         "sites, such as The Free Chart, have a replay mode. Check what yours offers.",
                     show="Bar replay · market replay"),
                dict(say="Replay is practice, not proof. It can't recreate real fear, real slippage, or a real "
                         "account on the line.", show="Practice, not proof"),
            ]),
            dict(id="replayex", chapter="Replay in action", kind="pattern",
                 path=[[0, 0.30], [6, 0.62], [10, 0.45], [15, 0.64], [19, 0.48], [24, 0.63], [27, 0.53], [29, 0.60],
                       [33, 0.88], [35, 0.82]],
                 marks=[dict(kind="hline", y=0.635, label="YOUR LEVEL", dashed=True, phase=2)],
                 segs=[
                     dict(upto=20, phase=1, label="REPLAY: PAUSED",
                          say="Here's an illustrative example of a replay session. Everything after this candle is "
                              "hidden. You can only see the past."),
                     dict(upto=20, phase=2, label="REPLAY: PAUSED",
                          say="Before pressing play, you mark the level: price turned lower twice near this high. You "
                              "write down your plan: only consider a trade if a candle closes clearly above it."),
                     dict(upto=25, phase=2, label="REPLAY: PLAYING",
                          say="You step forward. Price climbs back to the level a third time, and stalls. No close "
                              "above it yet, so by your plan, there's no trade."),
                     dict(upto=30, phase=2, label="REPLAY: PLAYING",
                          say="A few more candles. Price pulls back a little, then drifts near the level again. Still "
                              "no clear close above. You keep waiting."),
                     dict(upto=36, phase=2, label="REPLAY: PLAYING",
                          say="Then strong candles close above the level, and price moves higher. In this example, "
                              "the plan worked. In another replay, the same plan could fail, and that's just as "
                              "useful to see."),
                 ]),
            dict(id="routine", chapter="A replay practice routine", kind="flow", heading="A replay practice routine",
                 nodes=[("Random date", "Not a famous move"), ("Mark levels", "Before you play"),
                        ("Step forward", "Candle by candle"), ("Decide first", "Write it down"),
                        ("Record it", "Win, loss or none")],
                 segs=[
                     dict(upto=0, say="Here's a replay routine you can use every week. First, pick a random date. Don't "
                                      "choose a famous crash or rally you already remember."),
                     dict(upto=1, say="Before pressing play, do your top-down routine and mark two to four levels."),
                     dict(upto=2, say="Then step forward one candle at a time. Don't let it run too fast at first."),
                     dict(upto=3, say="At each important moment, write your decision before you show the next candle: "
                                      "buy, sell, wait, or exit, plus where the stop and target would go."),
                     dict(upto=4, say="Then record the result: a win, a loss, or no trade. No trade counts too. "
                                      "Waiting is a decision."),
                     dict(upto=4, note="Decide first, then reveal the next candle.",
                          say="The rule that makes replay work is simple: decide first, then reveal. If you peek, you're "
                              "only fooling yourself."),
                 ]),
            dict(id="score", chapter="Keeping score honestly", kind="cards", fixed=True,
                 heading="Keeping score honestly", segs=[
                     dict(say="Keep a simple practice journal, and count your results in R, where one R is the amount "
                              "you planned to risk on a trade. These are example numbers.",
                          show="EXAMPLE NUMBERS · 1R = your planned risk"),
                     dict(say="Say you take 20 replay trades. 8 are wins, and each win makes 2 R. 12 are losses, and "
                              "each loss costs 1 R.", show="20 trades: 8 wins of +2R, 12 losses of -1R"),
                     dict(say="The wins add up to 8 times 2, which is plus 16 R. The losses add up to 12 times 1, which "
                              "is minus 12 R.", show="Wins +16R · Losses -12R"),
                     dict(say="So the total is plus 4 R, even though you only won 8 out of 20 trades. That's a 40% win "
                              "rate.", show="Total = +4R with a 40% win rate"),
                     dict(say="But 20 trades is a tiny sample. A few lucky or unlucky trades can change the result "
                              "completely. Aim for a much bigger sample before you trust any idea.",
                          show="20 trades is a tiny sample"),
                     dict(say="And remember that replay has no real fear and usually no slippage, so real results are "
                              "often worse. Treat good replay results as a reason to keep testing, not as proof.",
                          show="Real results are often worse than replay"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with charts and replay.", show=None),
                dict(say="One: peeking ahead in replay, or scrolling right to see what happened. It makes your results "
                         "look great, and teaches you nothing.", show="1. Peeking ahead in replay"),
                dict(say="Two: replaying famous moves you already remember. Your memory does the trading, not your "
                         "skill.", show="2. Replaying moves you remember"),
                dict(say="Three: drawing too many lines. If your chart looks like a spider web, delete most of them.",
                     show="3. A spider web of lines"),
                dict(say="Four: moving a level after price breaks it, so it looks like it held. A break is information.",
                     show="4. Moving levels after the fact"),
                dict(say="And five: ignoring costs. Add the spread and fees to your replay trades, so the practice is "
                         "closer to real life.", show="5. Forgetting costs in practice"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="In chart replay, what should you do before showing the next candle?",
                          options=["Write down your decision", "Skip ahead to check", "Draw more lines"], answer=0,
                          tag="REPLAY RULE"),
                     dict(text="Where is a horizontal level most worth drawing?",
                          options=["Where price turned more than once", "Through the middle of a big candle",
                                   "At every small wiggle"], answer=0, tag="DRAW THE LEVEL"),
                     dict(text="20 trades: 8 wins of +2R and 12 losses of -1R. What's the total?",
                          options=["-4R", "+4R", "+16R"], answer=1, tag="KEEP SCORE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In chart replay, what should you do before showing the next "
                             "candle? A, write down your decision. B, skip ahead to check. Or C, draw more lines.",
                          "The answer is A, write down your decision.",
                          "Decide first, then reveal. Writing it down stops you from fooling yourself after you see "
                          "what happened.") +
                       _q(1, "Question two. Where is a horizontal level most worth drawing? A, where price turned more "
                             "than once. B, through the middle of a big candle. Or C, at every small wiggle.",
                          "The answer is A.",
                          "A price where the market turned more than once is a level other traders can see too. Lines "
                          "at every wiggle just clutter the chart.") +
                       _q(2, "Question three. You take 20 practice trades: 8 wins of plus 2 R, and 12 losses of minus "
                             "1 R. What's the total? A, minus 4 R. B, plus 4 R. Or C, plus 16 R.",
                          "The answer is B, plus 4 R.",
                          "8 times 2 is plus 16 R. 12 times 1 is minus 12 R. 16 minus 12 is plus 4 R. Plus 16 R "
                          "forgot the losses.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Most charting screens have a symbol box, timeframe and chart type buttons, a price axis, a "
                         "time axis, and drawing tools.", show="Know your screen: symbol, axes, tools"),
                dict(say="Zoom with the mouse wheel or a pinch, drag to scroll back, and use a top-down routine: big "
                         "picture first.", show="Zoom, scroll, and go top-down"),
                dict(say="Draw horizontal levels where price turned more than once, extend them right, and keep just "
                         "two to four of them.", show="2 to 4 clear levels, drawn in advance"),
                dict(say="Chart replay hides the future so you can practise decisions. Decide first, then reveal the "
                         "next candle.", show="Replay: decide first, then reveal"),
                dict(say="Keep score in R, use a big sample, and remember that replay is practice, not proof.",
                     show="Keep score honestly. Practice, not proof."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll move from reading charts to placing orders: market "
                         "orders versus limit orders, and when to use each.",
                     show="Next: Market Orders vs Limit Orders"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson seventeen.", show="See you in lesson 17"),
            ]),
        ]),
}
