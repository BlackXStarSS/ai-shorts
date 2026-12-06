"""lessons_part_x1.py - A-91..A-94, C-13 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

PRO = "Options & Pro Strategies"

LESSONS = {
    # ------------------------------------------------------------------ A-91  (topic 523)
    "a91_statistical_arbitrage_pairs_trading": dict(
        code="A-91", track="A", topics=[523], playlist=PRO,
        title="Statistical Arbitrage and Pairs Trading",
        titles=["Pairs Trading Explained: Spread, Z-Score and Mean Reversion (Full Lesson)",
                "Statistical Arbitrage for Beginners: How Pairs Trading Really Works",
                "Correlation vs Cointegration: Pairs Trading Step by Step, With the Risks"],
        thumb=("PAIRS", "TRADING", "EXPLAINED"), thumb_tag="PRO LESSON 1",
        thumb_setup="chop_filter", panel_tag="PRO STRATEGIES\nlesson 1",
        level="Options & Pro Strategies - lesson 1", seo_setup=None,
        extra_tags=["pairs trading", "statistical arbitrage", "pairs trading explained", "z-score trading",
                    "cointegration vs correlation", "mean reversion trading", "spread trading stocks",
                    "market neutral strategy", "long short pairs trade"],
        hashtags=["#pairstrading", "#statisticalarbitrage", "#meanreversion", "#learntotrade"],
        summary=("Lesson 1 of Options & Pro Strategies. Learn what statistical arbitrage and pairs trading are, the "
                 "difference between correlation and cointegration in plain words, how to build a spread and read a "
                 "z-score, and a full example trade with example numbers. Then see why pair relationships break, "
                 "what shorting and execution really need, the common mistakes, and a practice quiz. Educational "
                 "only, not financial advice."),
        objectives=["What statistical arbitrage and pairs trading are",
                    "Correlation vs cointegration, in plain words",
                    "How to build a spread and read a z-score, with example numbers",
                    "A full example pairs trade, and why it's called market neutral",
                    "Why pair relationships break, and how to limit the damage",
                    "Shorting, execution, common mistakes, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("NBER - Gatev, Goetzmann, Rouwenhorst: Pairs Trading", "https://www.nber.org/papers/w7032"),
                 ("Nobel Prize 2003 press release (cointegration)",
                  "https://www.nobelprize.org/prizes/economic-sciences/2003/press-release/"),
                 ("SEC Investor.gov - An Introduction to Short Sales",
                  "https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-51"),
                 ("SEC - Regulation SHO FAQ",
                  "https://www.sec.gov/rules-regulations/staff-guidance/trading-markets-frequently-asked-questions-8")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.01,
                 heading="An example gap between two prices",
                 path=[[0, 0.50], [4, 0.64], [7, 0.42], [10, 0.56], [14, 0.80], [17, 0.62], [20, 0.48], [23, 0.30],
                       [26, 0.20], [29, 0.38], [32, 0.50]],
                 marks=[dict(kind="hline", y=0.50, label="USUAL LEVEL", color="muted", dashed=True, phase=2)],
                 segs=[
                     dict(upto=12, phase=1,
                          say="Imagine two companies that sell almost the same thing, to the same customers. Most of "
                              "the time, their share prices move together."),
                     dict(upto=22, phase=2,
                          say="This line is an illustrative example of the gap between their prices. It stretches "
                              "away from its usual level, and then comes back."),
                     dict(upto=33, phase=2,
                          say="Trading that stretch and snap-back is called pairs trading, the best-known kind of "
                              "statistical arbitrage. Welcome to the first lesson of Options and Pro Strategies."),
                     dict(upto=33, phase=2,
                          say="It sounds clever and safe. It isn't safe. In this lesson you'll learn how it works, "
                              "with example numbers, and exactly where it goes wrong."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what statistical arbitrage and pairs trading actually are.",
                     show="What stat arb and pairs trading are"),
                dict(say="Then the difference between correlation and cointegration, in plain words.",
                     show="Correlation vs cointegration"),
                dict(say="Next, how to build a spread and read a z-score, with a tiny worked example.",
                     show="The spread and the z-score"),
                dict(say="Then one full example trade, and why traders call it market neutral.",
                     show="A full example trade"),
                dict(say="Finally, why relationships break, what shorting really needs, the common mistakes, and a "
                         "quiz.", show="When it breaks, shorting, mistakes, quiz"),
            ]),
            dict(id="what", chapter="What is stat arb?", kind="cards", heading="What is statistical arbitrage?",
                 segs=[
                     dict(say="Let's start with the words.", show=None),
                     dict(say="Statistical arbitrage, often shortened to stat arb, means trading price relationships "
                              "that history suggests should hold, using statistics to decide when to act.",
                          show="STAT ARB: trading relationships with statistics"),
                     dict(say="It is not true arbitrage. True arbitrage locks in a profit with no risk. Stat arb is a "
                              "bet that a relationship will hold, and it can lose.",
                          show="Not real arbitrage: it can lose"),
                     dict(say="Pairs trading is the simplest form. You pick two related assets, buy the one that looks "
                              "cheap compared with the other, and sell short the one that looks expensive.",
                          show="PAIRS: buy the cheap one, short the rich one"),
                     dict(say="You don't care much whether the whole market goes up or down. You care whether the gap "
                              "between the two closes.", show="You trade the GAP, not the direction"),
                     dict(say="Academic research has studied pairs trading for decades. It found periods when it "
                              "worked, and periods when the returns shrank as more traders copied it.",
                          show="Studied for decades; returns change over time"),
                 ]),
            dict(id="coint", chapter="Correlation vs cointegration", kind="compare",
                 heading="Correlation vs cointegration",
                 cols=["", "Correlation", "Cointegration"],
                 rows=[["In plain words", "They tend to move the same way", "Their gap keeps returning to a level"],
                       ["Picture it", "Two dogs running the same way", "A dog on a leash with its owner"],
                       ["Can the gap grow forever?", "Yes, it can drift away", "Not while the link holds"],
                       ["Good for pairs?", "Not enough on its own", "This is what pairs traders want"]],
                 segs=[
                     dict(rows=0, say="Two statistics words cause a lot of confusion here: correlation and "
                                      "cointegration. Let's put them side by side."),
                     dict(rows=1, say="Correlation means two prices tend to move the same way on the same days. "
                                      "Cointegration means the gap between them keeps coming back to a usual level."),
                     dict(rows=2, say="Picture two dogs running in the same direction. That's correlation. Now picture "
                                      "a dog on a leash with its owner. It wanders, but it can't get far. That's "
                                      "cointegration."),
                     dict(rows=3, say="Two correlated prices can still drift apart and never come back. With "
                                      "cointegration, the gap is pulled back, at least while the link holds."),
                     dict(rows=4, say="So pairs traders look for something like cointegration, not just correlation. "
                                      "The economist Clive Granger shared a Nobel Prize in 2003 for his work on this "
                                      "idea."),
                     dict(rows=4, say="One warning. A statistical test on past prices only tells you the leash held in "
                                      "the past. It can't promise the leash won't snap tomorrow."),
                 ]),
            dict(id="spread", chapter="Building the spread", kind="cards", fixed=True,
                 heading="Building the spread (example)", segs=[
                     dict(say="Now let's build a spread. These are made-up stocks and example numbers only.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Stock A trades at fifty two dollars. Stock B trades at twenty five dollars.",
                          show="Stock A: $52   Stock B: $25"),
                     dict(say="Over the past year, stock A has usually been worth about two shares of stock B. That "
                              "number, two, is called the hedge ratio.", show="Hedge ratio: 1 A ≈ 2 B"),
                     dict(say="So the spread is the price of A, minus two times the price of B. Today that's fifty "
                              "two, minus fifty, which is two dollars.", show="Spread = A − 2 × B = $52 − $50 = $2"),
                     dict(say="Some traders use the ratio of the two prices instead of a difference. The idea is the "
                              "same: one number that shows how stretched the pair is.",
                          show="Some use a ratio instead: same idea"),
                 ]),
            dict(id="zscore", chapter="Reading the z-score", kind="cards", fixed=True,
                 heading="The z-score (example)", segs=[
                     dict(say="Is a two dollar spread a lot? On its own, you can't tell. That's what the z-score is "
                              "for.", show=None),
                     dict(say="First, the average. In our example, the spread has averaged one dollar over the past "
                              "year.", show="Average spread: $1.00"),
                     dict(say="Second, the typical size of its swings, called the standard deviation. In our example, "
                              "that's fifty cents.", show="Typical swing (standard deviation): $0.50"),
                     dict(say="The z-score is today's spread minus the average, divided by the typical swing. Two "
                              "minus one is one. One divided by fifty cents is two.",
                          show="z = ($2.00 − $1.00) ÷ $0.50 = 2"),
                     dict(say="So the spread is two typical swings above normal. A z-score near zero means normal. "
                              "Plus two or minus two means unusually stretched.", show="z near 0 = normal. ±2 = stretched"),
                     dict(say="Remember, the average and the swing size come from the past. If you change the look-back "
                              "period, the z-score changes too.", show="Built from the past: it can change"),
                 ]),
            dict(id="spreadchart", chapter="Mean reversion", kind="pattern", style="line", noise=0.008,
                 heading="Example: the spread's z-score over time",
                 path=[[0, 0.50], [4, 0.62], [7, 0.40], [10, 0.58], [14, 0.82], [17, 0.66], [20, 0.50], [23, 0.34],
                       [26, 0.18], [29, 0.36], [32, 0.50]],
                 marks=[dict(kind="hline", y=0.50, label="z = 0  AVERAGE", color="muted", dashed=True, phase=1),
                        dict(kind="hline", y=0.80, label="z = +2", color="stop", dashed=True, phase=1),
                        dict(kind="hline", y=0.20, label="z = −2", color="up", dashed=True, phase=1),
                        dict(kind="hline", y=0.95, label="z = +3", color="muted", dashed=True, phase=1),
                        dict(kind="hline", y=0.05, label="z = −3", color="muted", dashed=True, phase=1),
                        dict(kind="point", at=14, where="high", label="SHORT THE SPREAD", phase=2),
                        dict(kind="point", at=20, where="low", label="EXIT", phase=3),
                        dict(kind="point", at=26, where="low", label="BUY THE SPREAD", phase=4)],
                 segs=[
                     dict(upto=11, phase=1,
                          say="Here's an illustrative chart of the spread's z-score. The middle line is the average. "
                              "The coloured lines are plus two and minus two, and the grey outer lines are plus and minus three."),
                     dict(upto=15, phase=2,
                          say="When the z-score reaches plus two, A looks expensive compared with B. The trader sells "
                              "the spread: short A, and buy B."),
                     dict(upto=21, phase=3,
                          say="If the gap closes, the z-score falls back toward zero, and the trader takes profit. "
                              "This snap-back is called mean reversion."),
                     dict(upto=27, phase=4,
                          say="At minus two, it's the opposite. B looks expensive compared with A, so the trader buys "
                              "the spread: buy A, and short B."),
                     dict(upto=33, phase=4,
                          say="It looks neat on a chart like this, because it's drawn to work. Real spreads are messier, "
                              "and sometimes they never come back, as you'll see soon."),
                 ]),
            dict(id="trade", chapter="An example trade", kind="compare", fixed=True,
                 heading="Example trade at z = +2",
                 cols=["", "Stock A (short)", "Stock B (long)", "Total"],
                 rows=[["Size", "Short 100 at $52", "Buy 200 at $25", "$5,200 vs $5,000"],
                       ["Spread returns to $1", "A at $51.50: +$50", "B at $25.25: +$50", "+$100"],
                       ["Spread unchanged", "No change", "No change", "$0, minus costs"]],
                 segs=[
                     dict(rows=0, say="Let's trade the example. Example numbers only, before fees and borrowing costs."),
                     dict(rows=1, say="The z-score is plus two, so you short one hundred shares of A at fifty two "
                                      "dollars, and buy two hundred shares of B at twenty five. That follows the hedge "
                                      "ratio of two."),
                     dict(rows=2, say="Later, A slips to fifty one fifty and B rises to twenty five twenty five. The "
                                      "spread is back at its one dollar average. Each leg makes fifty dollars, so the "
                                      "trade makes one hundred."),
                     dict(rows=3, say="If the spread just sits there, you make nothing, and you still pay commissions, "
                                      "the spread between bid and ask, and interest on the shares you borrowed."),
                     dict(rows=3, say="Notice how small the edge is compared with the money involved: about ten "
                                      "thousand dollars of stock to make one hundred. Costs matter a lot in this style."),
                 ]),
            dict(id="neutral", chapter="Why market neutral?", kind="compare", fixed=True,
                 heading="If the market rallies 10%",
                 cols=["", "Before", "After +10%", "Result"],
                 rows=[["Stock A (short 100)", "$52.00", "$57.20", "−$520"],
                       ["Stock B (long 200)", "$25.00", "$27.50", "+$500"],
                       ["Whole trade", "Spread $2.00", "Spread $2.20", "About −$20"]],
                 segs=[
                     dict(rows=0, say="Why is this called market neutral? Let's test it. Suppose the whole market rallies "
                                      "ten percent, and both stocks rise ten percent. Example numbers only."),
                     dict(rows=1, say="Your short in A loses five hundred and twenty dollars, because A rose five "
                                      "twenty a share."),
                     dict(rows=2, say="But your two hundred shares of B gain five hundred dollars."),
                     dict(rows=3, say="Overall, you lose only about twenty dollars. The big market move mostly cancelled "
                                      "out. What's left comes from the spread itself moving a little."),
                     dict(rows=3, say="That's the appeal. You've swapped market risk for a different risk: the risk that "
                                      "the relationship between the two stocks changes. Neutral is never the same as "
                                      "safe."),
                 ]),
            dict(id="process", chapter="The pairs process", kind="flow", heading="The pairs trading process",
                 nodes=[("Find", "Truly related assets"), ("Test", "Does the gap revert?"),
                        ("Signal", "z-score stretched"), ("Enter", "Both legs together"),
                        ("Exit", "Target, stop or time")],
                 segs=[
                     dict(upto=0, say="Here's the process professionals follow, step by step. First, find two assets "
                                      "with a real economic reason to move together: same industry, same customers, "
                                      "same costs."),
                     dict(upto=1, say="Second, test the history. Does the spread really keep returning to its average? "
                                      "Check it on data you didn't use to pick the pair."),
                     dict(upto=2, say="Third, wait for a signal: the z-score stretched to your chosen level, for example "
                                      "plus or minus two."),
                     dict(upto=3, say="Fourth, enter both legs at the same time, sized by the hedge ratio, so you're "
                                      "never holding just one side."),
                     dict(upto=4, say="And fifth, plan three exits before you enter: a profit exit near the average, a "
                                      "stop if the spread stretches much further, and a time limit if nothing happens."),
                     dict(upto=4, note="No real economic link? Then there's no pair, only a pattern.",
                          say="The first step matters most. Two prices that matched by chance in the past will usually "
                              "stop matching in the future."),
                 ]),
            dict(id="breaks", chapter="When the pair breaks", kind="pattern", style="line", noise=0.008,
                 heading="Example: a relationship that breaks",
                 path=[[0, 0.30], [4, 0.42], [7, 0.26], [10, 0.38], [13, 0.52], [15, 0.46], [18, 0.62], [20, 0.58],
                       [24, 0.80], [26, 0.76], [30, 0.92], [32, 0.90]],
                 marks=[dict(kind="hline", y=0.30, label="AVERAGE", color="muted", dashed=True, phase=1),
                        dict(kind="hline", y=0.52, label="z = +2  ENTRY", color="entry", dashed=True, phase=2),
                        dict(kind="hline", y=0.70, label="z = +3.5  STOP", color="stop", dashed=True, phase=3),
                        dict(kind="text", x=20, y=0.97, text="never comes back", color="down", size=22, phase=4)],
                 segs=[
                     dict(upto=11, phase=1,
                          say="Now the honest part. This illustrative spread starts out behaving well, swinging "
                              "around its average."),
                     dict(upto=14, phase=2,
                          say="It stretches to plus two, and the trader shorts the spread, expecting it to come back."),
                     dict(upto=22, phase=3,
                          say="Instead, it keeps stretching. Maybe one company lost a big customer, or got a takeover "
                              "offer. The old relationship is no longer true."),
                     dict(upto=33, phase=4,
                          say="Without a stop, the trader keeps waiting for a return that never comes. With a stop at "
                              "plus three and a half, the loss is planned and limited."),
                 ]),
            dict(id="breaknum", chapter="Why relationships break", kind="cards", fixed=True,
                 heading="Why relationships break", segs=[
                     dict(say="Relationships break for real-world reasons. Here are the common ones.", show=None),
                     dict(say="News about one company only: earnings, a lawsuit, a new product, a merger or a "
                              "takeover.", show="News about ONE company"),
                     dict(say="Slow change: one business grows into new areas, so the two stop being alike.",
                          show="The businesses slowly change"),
                     dict(say="Crowding: when many traders run the same pairs, they can all rush for the exit at "
                              "once, and spreads jump the wrong way.", show="Crowded trades exit together"),
                     dict(say="In our example, if A rises to fifty four and B falls to twenty four fifty, the spread "
                              "is five dollars, a z-score of eight. The trade loses three hundred dollars.",
                          show="Example: spread $5, z = 8 → −$300"),
                     dict(say="A stop at a z-score of three and a half, a spread of two seventy five, would have cut "
                              "that loss to about seventy five dollars, before slippage and gaps.",
                          show="Stop at z = 3.5 → about −$75"),
                 ]),
            dict(id="shorting", chapter="Shorting and execution", kind="cards", heading="Shorting and execution",
                 segs=[
                     dict(say="Pairs trading needs tools that beginners often don't have. Let's go through them.",
                          show=None),
                     dict(say="You need to sell short. With stocks, that means borrowing shares through a margin "
                              "account, and paying interest on the loan.", show="Shorting = borrowing shares, paying interest"),
                     dict(say="Some shares are hard to borrow and cost much more. And the lender can ask for the shares "
                              "back, which may force you out of the trade early.", show="Hard to borrow? The loan can be recalled"),
                     dict(say="If the borrowed stock pays a dividend, you must pay that dividend to the lender.",
                          show="Short a dividend stock? You pay the dividend"),
                     dict(say="A short position has no upper limit on its loss, because a price can keep rising. That's "
                              "why the long leg and a stop both matter.", show="A short alone has no loss limit"),
                     dict(say="And you must enter and exit both legs together. If one fills and the other doesn't, "
                              "you're suddenly holding a plain directional bet. Check your broker's rules and costs.",
                          show="Both legs together, or it isn't a pair"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes that hurt pairs traders most often.", show=None),
                dict(say="One: picking pairs only because their charts looked alike, with no business reason.",
                     show="1. Pairs with no real link"),
                dict(say="Two: testing many pairs and keeping the one that looked best. That's often luck, not an "
                         "edge.", show="2. Keeping the luckiest backtest"),
                dict(say="Three: no stop, because the spread should come back. Sometimes it doesn't.",
                     show="3. No stop: it should come back"),
                dict(say="Four: adding more as the spread stretches further. That can turn a small loss into a big "
                         "one.", show="4. Adding as it stretches"),
                dict(say="Five: ignoring costs. Commissions, bid and ask spreads and borrowing fees can eat a small "
                         "edge completely.", show="5. Ignoring costs and borrow fees"),
                dict(say="And six: holding through big news for one company, like earnings, when the relationship "
                         "can jump in a single day.", show="6. Holding through one-company news"),
            ]),
            dict(id="routine", chapter="Your practice routine", kind="flow", heading="Your practice routine",
                 nodes=[("Pick", "One related pair"), ("Chart", "Plot the spread"), ("Score", "Track the z-score"),
                        ("Paper", "Log signals"), ("Review", "After 30 signals")],
                 segs=[
                     dict(upto=0, say="If you want to study this, start on paper, not with money. Pick one pair of "
                                      "closely related assets, for example two companies in the same industry."),
                     dict(upto=1, say="Chart their spread, using a hedge ratio from past prices."),
                     dict(upto=2, say="Work out the z-score each day, from a fixed look-back period you decide in "
                                      "advance."),
                     dict(upto=3, say="Write down every signal, with the entry, the planned stop and the result, "
                                      "including costs."),
                     dict(upto=4, say="After about thirty signals, review honestly. How often did the spread return? "
                                      "How big were the losses when it didn't?"),
                     dict(upto=4, note="Paper first. Real money only with shorting, stops and costs understood.",
                          say="Only consider real money if you understand shorting, have a stop for every pair, and "
                              "the results still hold after costs. This is educational only, not advice."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Spread average $1, typical swing $0.50, today's spread $2. What is the z-score?",
                          options=["1", "2", "4"], answer=1, tag="Z-SCORE"),
                     dict(text="Which idea means the gap between two prices keeps returning to a usual level?",
                          options=["Correlation", "Cointegration", "Leverage"], answer=1, tag="WHICH WORD?"),
                     dict(text="In a balanced pairs trade, both stocks rise 10%. Roughly what happens?",
                          options=["A big profit", "A big loss", "Little change"], answer=2, tag="MARKET NEUTRAL?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The spread's average is one dollar, its typical swing is fifty "
                             "cents, and today's spread is two dollars. What is the z-score? A, one. B, two. Or C, "
                             "four.",
                          "The answer is B, two.",
                          "Two dollars minus the one dollar average is one dollar. One dollar divided by the fifty "
                          "cent swing is two.") +
                       _q(1, "Question two. Which idea means the gap between two prices keeps returning to a usual "
                             "level? A, correlation. B, cointegration. Or C, leverage.",
                          "The answer is B, cointegration.",
                          "Correlation only says they tend to move the same way. Cointegration is the dog on a leash: "
                          "the gap keeps getting pulled back, while the link holds.") +
                       _q(2, "Question three. In a balanced pairs trade, the whole market rallies and both stocks rise "
                             "ten percent. Roughly what happens? A, a big profit. B, a big loss. Or C, little change.",
                          "The answer is C, little change.",
                          "The long leg gains and the short leg loses by about the same amount. What's left depends on "
                          "the spread, which is the real risk you're taking.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Pairs trading buys one related asset and shorts another, betting that the gap between them "
                         "returns to normal.", show="Long one, short the other, trade the gap"),
                dict(say="Correlation means moving together. Cointegration means the gap keeps returning. Pairs "
                         "traders want the second.", show="Want cointegration, not just correlation"),
                dict(say="The z-score shows how stretched the spread is: today minus the average, divided by the "
                         "typical swing.", show="z = (spread − average) ÷ typical swing"),
                dict(say="It's market neutral, but that doesn't make it safe. The big risk is that the relationship "
                         "breaks and never comes back.", show="Neutral is not safe: links break"),
                dict(say="You need shorting, both legs together, a stop, and an edge that survives costs.",
                     show="Shorting, both legs, a stop, and costs"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Options and Pro Strategies lesson, we'll look at carry and yield trading: earning "
                         "interest differences between currencies, and why those trades can unwind suddenly.",
                     show="Next: Carry and Yield Trading"),
                dict(say="Every lesson in this section is in the Options and Pro Strategies playlist.",
                     show="Playlist: Options & Pro Strategies"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-92  (topic 524)
    "a92_carry_yield_trading": dict(
        code="A-92", track="A", topics=[524], playlist=PRO,
        title="Carry and Yield Trading",
        titles=["Carry Trade Explained: Interest Rate Differentials, Swaps and the Risks (Full Lesson)",
                "Forex Carry Trading for Beginners: Rollover, Yield and Why Carry Trades Unwind",
                "Carry and Yield Trading: How It Works and Why It Can Fall Apart Fast"],
        thumb=("CARRY &", "YIELD", "TRADING"), thumb_tag="PRO LESSON 2",
        thumb_setup="trendline", panel_tag="PRO STRATEGIES\nlesson 2",
        level="Options & Pro Strategies - lesson 2", seo_setup=None,
        extra_tags=["carry trade", "carry trade explained", "forex carry trade", "forex rollover",
                    "forex swap explained", "interest rate differential", "carry trade unwind", "dividend yield",
                    "yield trading"],
        hashtags=["#carrytrade", "#forex", "#interestrates", "#learntotrade"],
        summary=("Lesson 2 of Options & Pro Strategies. Learn what carry means, how the interest-rate difference "
                 "between two currencies becomes a daily rollover credit or charge, and how dividend and bond yields "
                 "fit the same idea. Example numbers compare a year of carry with a normal price move, show why "
                 "hedging the currency removes most of the carry, and explain why carry trades can unwind suddenly. "
                 "No current rates are given. Educational only, not financial advice."),
        objectives=["What carry is: earning or paying just for holding",
                    "Interest-rate differentials and forex rollover, with example numbers",
                    "Why a small price move can wipe out a year of carry",
                    "Why hedging the currency removes most of the carry",
                    "Why carry trades unwind suddenly",
                    "Dividend and bond yields, mistakes, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("Charles Schwab - How to Calculate Financing Rates on Forex Trades",
                  "https://schwab.com/learn/story/how-to-calculate-financing-rates-on-forex-trades"),
                 ("BIS Bulletin 90 - Market turbulence and carry trade unwind",
                  "https://www.bis.org/publications/bulletin-90-market-turbulence-and-carry-trade-unwind-august-2024"),
                 ("CME Group - Covered interest parity and FX forwards",
                  "https://www.cmegroup.com/articles/whitepapers/covered-interest-parity-implied-forward-foreign-exchange-swaps-cross-currency-basis-and-cme-estr-futures.html"),
                 ("SEC Investor.gov - Ex-dividend dates",
                  "https://www.investor.gov/introduction-investing/investing-basics/glossary/ex-dividend-dates-when-are-you-entitled-stock-and")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.006,
                 heading="An example price chart",
                 path=[[0, 0.30], [3, 0.36], [5, 0.34], [8, 0.44], [10, 0.42], [13, 0.52], [15, 0.50], [18, 0.62],
                       [20, 0.60], [23, 0.72], [25, 0.70], [27, 0.78], [30, 0.30], [32, 0.34]],
                 marks=[],
                 segs=[
                     dict(upto=12, say="Some trades pay you a little bit every single day, just for holding them. "
                                       "Month after month, the money trickles in."),
                     dict(upto=28, say="This illustrative chart shows how that can feel: a slow, steady climb, often "
                                       "with the market price drifting your way too."),
                     dict(upto=33, say="And then, in a few days, much of it is gone. Traders have a phrase for this: up "
                                       "the stairs, down the elevator."),
                     dict(upto=33, say="This is carry and yield trading. In the second lesson of Options and Pro "
                                       "Strategies, you'll learn how it works, with example numbers, and why it can fall "
                                       "apart so fast."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what carry means, in plain words.", show="What carry means"),
                dict(say="Then the interest-rate difference between two currencies, and how forex rollover turns it "
                         "into a daily credit or charge.", show="Rate differentials and rollover"),
                dict(say="Next, why a small price move can wipe out a whole year of carry, and why hedging the "
                         "currency takes most of the carry away.", show="Price risk, and the hedging catch"),
                dict(say="Then why carry trades can unwind suddenly.", show="Why carry trades unwind"),
                dict(say="And finally dividend and bond yields, the common mistakes, and a quiz.",
                     show="Dividends, bonds, mistakes, quiz"),
            ]),
            dict(id="what", chapter="What is carry?", kind="cards", heading="What is carry?", segs=[
                dict(say="Let's start with the word itself.", show=None),
                dict(say="Carry is what you earn, or pay, just for holding a position, even if the price doesn't "
                         "move at all.", show="CARRY: earned or paid just for holding"),
                dict(say="Interest is the most common kind. Dividends from shares and interest from bonds are "
                         "others. Traders call all of these yield.", show="Interest, dividends, bond interest = YIELD"),
                dict(say="Carry can also be negative. If holding a position costs you money each day, that's called "
                         "negative carry.", show="Paying to hold = NEGATIVE carry"),
                dict(say="A carry trade aims to collect positive carry. But your total result is always the carry "
                         "plus or minus the price move, and the price move is usually much bigger.",
                     show="Result = carry ± the price move"),
            ]),
            dict(id="diff", chapter="The rate differential", kind="cards", fixed=True,
                 heading="The interest-rate differential", segs=[
                     dict(say="In forex, carry comes from interest rates. These are made-up rates and example numbers "
                              "only, not current rates.", show="EXAMPLE RATES ONLY - not current rates"),
                     dict(say="Every forex trade is long one currency and short another. You earn interest on the one "
                              "you're long, and pay interest on the one you're short.",
                          show="Earn on the long one, pay on the short one"),
                     dict(say="Say currency H pays five percent a year, and currency L pays one percent. The difference, "
                              "called the interest-rate differential, is four percent.",
                          show="H: 5%   L: 1%   Differential: 4%"),
                     dict(say="On a one hundred thousand dollar position, long H and short L, four percent is about "
                              "four thousand dollars a year, or about eleven dollars a day.",
                          show="$100,000 × 4% = $4,000 a year ≈ $11 a day"),
                     dict(say="Brokers add a markup, so you receive less than the full difference. With an example "
                              "markup of half a percent, it's about three thousand five hundred a year.",
                          show="After an example 0.5% markup: about $3,500"),
                     dict(say="Go the other way, long L and short H, and you pay instead of earning.",
                          show="Reverse the trade → you PAY the carry"),
                 ]),
            dict(id="rollover", chapter="Swaps and rollover", kind="flow", fixed=True,
                 heading="How forex rollover works",
                 nodes=[("Hold", "Past the daily close"), ("Roll", "Position rolled over"),
                        ("Credit", "Or debit: rate gap"), ("Weekend", "Often 3 days once"),
                        ("Check", "Broker's rate table")],
                 segs=[
                     dict(upto=0, say="So how does this interest actually reach your account? It happens when you hold a "
                                      "forex position past the end of the trading day. Many brokers treat five PM "
                                      "Eastern Time as that close."),
                     dict(upto=1, say="The position is rolled over to the next day. This is called rollover, and many "
                                      "brokers call the amount the swap, or the financing rate."),
                     dict(upto=2, say="Your account gets a small credit or a small debit, based on the interest-rate "
                                      "difference between the two currencies, minus the broker's markup."),
                     dict(upto=3, say="Interest counts every calendar day, including weekends, so many brokers charge "
                                      "three days of rollover on one weekday, often Wednesday."),
                     dict(upto=4, say="Rates change as interest rates change, sometimes daily. Always check your "
                                      "broker's current rollover table before you hold a trade for its carry."),
                     dict(upto=4, note="With a markup, BOTH directions can cost you. Check before holding.",
                          say="One surprise: if the rate difference is small and the markup is bigger, you can pay "
                              "rollover whether you're long or short. Check the details at the time you trade."),
                 ]),
            dict(id="pricerisk", chapter="Carry vs price risk", kind="compare", fixed=True,
                 heading="A year of carry vs one price move",
                 cols=["", "Example amount", "In plain words"],
                 rows=[["Carry for a year", "About +$3,500", "Collected slowly, day by day"],
                       ["H falls 4% against L", "−$4,000", "More than a year of carry"],
                       ["H falls 10% against L", "−$10,000", "About 2.9 years of carry"],
                       ["Account of $10,000", "4% move = −40%", "Leverage makes it far worse"]],
                 segs=[
                     dict(rows=0, say="Now the most important comparison in this lesson. Same example: a one hundred "
                                      "thousand dollar position, long currency H. Example numbers only."),
                     dict(rows=1, say="A full year of carry, after the example markup, is about three thousand five "
                                      "hundred dollars, collected slowly, day by day."),
                     dict(rows=2, say="If H falls just four percent against L, you lose four thousand dollars. That's "
                                      "more than the whole year of carry, gone in one move."),
                     dict(rows=3, say="A ten percent fall costs ten thousand dollars, almost three years of carry."),
                     dict(rows=4, say="And if you control that position with a ten thousand dollar account, a four "
                                      "percent move is a forty percent loss of your account. Leverage cuts both ways."),
                     dict(rows=4, say="So a carry trade is really a bet that the price will stay calm or move your way. "
                                      "The interest is the small, steady part. The price is the big part."),
                 ]),
            dict(id="elevator", chapter="Up stairs, down elevator", kind="pattern", style="line", noise=0.006,
                 heading="Example: a carry trade that unwinds",
                 path=[[0, 0.30], [3, 0.36], [5, 0.34], [8, 0.44], [10, 0.42], [13, 0.52], [15, 0.50], [18, 0.62],
                       [20, 0.60], [23, 0.72], [25, 0.70], [27, 0.78], [30, 0.26], [32, 0.30]],
                 marks=[dict(kind="hline", y=0.30, label="ENTRY", color="entry", dashed=True, phase=1),
                        dict(kind="text", x=10, y=0.66, text="slow climb + daily carry", color="up", size=22, phase=2),
                        dict(kind="hline", y=0.42, label="STOP", color="stop", dashed=True, phase=3),
                        dict(kind="text", x=24, y=0.20, text="fast drop", color="down", size=22, phase=4)],
                 segs=[
                     dict(upto=6, phase=1,
                          say="Here's an illustrative example of how a carry trade often feels. The trader buys the "
                              "higher-yielding currency here."),
                     dict(upto=28, phase=2,
                          say="For months, the price drifts up slowly, and the carry arrives every day. Many other "
                              "traders join the same trade, which helps push the price higher."),
                     dict(upto=28, phase=3,
                          say="A careful trader keeps a stop, and moves it up as the trade gains. Here it sits well "
                              "below the price."),
                     dict(upto=33, phase=4,
                          say="Then something changes, and everyone heads for the exit together. The price falls in "
                              "days, far past the stop, and months of gains and carry can disappear."),
                     dict(upto=33, phase=4,
                          say="Notice that the stop may fill much lower than planned in a fast market. A stop limits "
                              "the damage, but it can't promise an exact price."),
                 ]),
            dict(id="unwind", chapter="Why carry trades unwind", kind="cards", heading="Why carry trades unwind",
                 segs=[
                     dict(say="Why do carry trades fall apart so suddenly?", show=None),
                     dict(say="The rates change. If the low-rate country raises rates, or the high-rate country cuts, "
                              "the carry shrinks and traders leave.", show="Rate changes shrink the carry"),
                     dict(say="Fear arrives. In a panic, investors often sell higher-yielding currencies and buy the "
                              "ones they see as safe.", show="In a panic, investors run to safety"),
                     dict(say="Crowding. When many traders hold the same trade, they all try to leave through the same "
                              "small door at the same time.", show="Crowded trades exit together"),
                     dict(say="Leverage and margin calls. Falling prices force leveraged traders to sell, which pushes "
                              "prices down further, which forces more selling.", show="Margin calls force more selling"),
                     dict(say="The Bank for International Settlements has described episodes like this, where carry "
                              "trades unwound quickly and made market swings much bigger.",
                          show="Central-bank research describes these episodes"),
                 ]),
            dict(id="hedge", chapter="Hedging the price risk", kind="cards", fixed=True,
                 heading="Hedging the price risk (example)", segs=[
                     dict(say="So why not just hedge the price risk, and keep the interest? Here's the catch.",
                          show=None),
                     dict(say="A forward contract locks in an exchange rate today for a future date. It removes the "
                              "price risk.", show="FORWARD: lock in a rate for a future date"),
                     dict(say="But forward prices already include the interest-rate difference. Economists call this "
                              "covered interest parity.", show="Forward prices build in the rate difference"),
                     dict(say="With our example rates of five and one percent, and a rate today of one point zero zero, "
                              "the one-year forward price for H is about zero point nine six two.",
                          show="Example: today 1.000 → 1-year forward ≈ 0.962"),
                     dict(say="That's about three point eight percent lower, which almost exactly cancels the four "
                              "percent of extra interest. Hedge fully, and most of the carry disappears.",
                          show="≈ 3.8% lower: the carry is mostly gone"),
                     dict(say="In plain words, carry is payment for taking price risk. If you remove the risk, you "
                              "mostly remove the payment too.", show="Carry = payment for taking price risk"),
                 ]),
            dict(id="dividend", chapter="Dividend yield", kind="cards", fixed=True,
                 heading="Dividend yield (example)", segs=[
                     dict(say="The same idea appears in shares. Example numbers only.", show=None),
                     dict(say="A dividend is cash a company may pay to shareholders. Dividend yield is the yearly "
                              "dividend divided by the share price.", show="Dividend yield = yearly dividend ÷ price"),
                     dict(say="A share at fifty dollars that pays two dollars a year has a dividend yield of four "
                              "percent.", show="$2 ÷ $50 = 4%"),
                     dict(say="To receive a dividend, you must own the shares before the ex-dividend date. Buy on or "
                              "after that date, and the seller gets it instead.", show="Own it BEFORE the ex-dividend date"),
                     dict(say="On the ex-dividend date, the share price often drops by roughly the dividend amount. So "
                              "buying just to grab a dividend is not free money.", show="Price often drops by about the dividend"),
                     dict(say="And dividends are not promised. Companies can cut them, often when the share price is "
                              "already falling.", show="Dividends can be cut"),
                 ]),
            dict(id="bonds", chapter="Bond yield basics", kind="compare", fixed=True,
                 heading="Bond yield basics (example)",
                 cols=["", "Yearly interest", "Bond price", "Current yield"],
                 rows=[["At the start", "$50", "$1,000", "5.0%"],
                       ["Price falls", "$50", "$900", "About 5.6%"],
                       ["Price rises", "$50", "$1,100", "About 4.5%"]],
                 segs=[
                     dict(rows=0, say="Bonds pay interest too. Here's the simplest way to see their yield, with example "
                                      "numbers."),
                     dict(rows=1, say="A bond pays fifty dollars of interest a year, and costs one thousand dollars. "
                                      "Fifty divided by one thousand is a five percent current yield."),
                     dict(rows=2, say="If the bond's price falls to nine hundred dollars, the same fifty dollars is a "
                                      "yield of about five point six percent."),
                     dict(rows=3, say="If the price rises to eleven hundred, the yield drops to about four point five "
                                      "percent."),
                     dict(rows=3, say="So bond prices and yields move in opposite directions. Holding a bond for its "
                                      "yield still means taking price risk if rates change, or if the borrower gets into "
                                      "trouble."),
                 ]),
            dict(id="traps", chapter="Yield traps", kind="cards", heading="Yield traps", segs=[
                dict(say="One warning applies to every kind of yield.", show=None),
                dict(say="A very high yield is often a warning sign, not a gift. The market may be paying you to take "
                         "a risk it can see.", show="Very high yield = often a warning sign"),
                dict(say="A currency with very high rates may have high inflation, or a weak economy.",
                     show="High-rate currency: inflation or weakness?"),
                dict(say="A share with a huge dividend yield may have a falling price, and a dividend cut on the way.",
                     show="Huge dividend: is a cut coming?"),
                dict(say="A bond with a high yield may have a borrower that could struggle to pay.",
                     show="High-yield bond: can the borrower pay?"),
                dict(say="This is called a yield trap: the yield looks great, but the price loss is bigger.",
                     show="YIELD TRAP: price loss > the yield"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common carry and yield mistakes.", show=None),
                dict(say="One: thinking carry is free money, and ignoring the price risk.",
                     show="1. Treating carry as free money"),
                dict(say="Two: too much leverage, so a normal move wipes out the account.",
                     show="2. Too much leverage"),
                dict(say="Three: no stop, because the trade pays you every day.", show="3. No stop: 'it pays me to wait'"),
                dict(say="Four: not checking the broker's rollover rates and markup, and paying carry you expected to "
                         "earn.", show="4. Not checking rollover rates"),
                dict(say="Five: joining a crowded trade late, right before everyone leaves.",
                     show="5. Joining a crowded trade late"),
                dict(say="And six: buying shares just before the ex-dividend date, expecting a free dividend.",
                     show="6. Chasing dividends for free money"),
            ]),
            dict(id="checklist", chapter="A carry checklist", kind="flow", heading="A carry trade checklist",
                 nodes=[("Rates", "Broker's current table"), ("Price risk", "Size for a big move"),
                        ("Stop", "Planned exit"), ("Crowding", "Is everyone in?"), ("Review", "Rates change")],
                 segs=[
                     dict(upto=0, say="If you study carry trades, use a checklist. First, check your broker's current "
                                      "rollover rates for both directions, including the markup."),
                     dict(upto=1, say="Second, size the trade for a big price move, not for the carry. Ask: what would "
                                      "a sudden ten percent move do to my account?"),
                     dict(upto=2, say="Third, set a stop, and remember it may fill worse than planned in a fast market."),
                     dict(upto=3, say="Fourth, ask how crowded the trade is. If everyone is talking about it, the exit "
                                      "may get crowded too."),
                     dict(upto=4, say="And fifth, review it regularly, because interest rates and rollover rates change."),
                     dict(upto=4, note="Size for the price move. The carry is only the small part.",
                          say="Practice on a demo account first. This is educational only, not financial advice."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Example rates: you're long a 5% currency and short a 1% currency. What's the differential?",
                          options=["1%", "4%", "6%"], answer=1, tag="DIFFERENTIAL"),
                     dict(text="You earn about $3,500 a year of carry on $100,000. The currency falls 4%. Overall?",
                          options=["A profit", "About break-even", "A loss"], answer=2, tag="CARRY VS PRICE"),
                     dict(text="A share pays $3 a year and costs $60. What is its dividend yield?",
                          options=["3%", "5%", "20%"], answer=1, tag="DIVIDEND YIELD"),
                 ],
                 segs=(_q(0, "Quiz time. Question one, with example rates. You're long a currency that pays five "
                             "percent, and short one that pays one percent. What's the interest-rate differential? A, "
                             "one percent. B, four percent. Or C, six percent.",
                          "The answer is B, four percent.",
                          "Five percent minus one percent is four percent. Your broker's markup would make what you "
                          "actually receive a little smaller.") +
                       _q(1, "Question two. You earn about three thousand five hundred dollars a year of carry on a one "
                             "hundred thousand dollar position. Then the currency falls four percent against you. "
                             "Overall, what do you have? A, a profit. B, about break-even. Or C, a loss.",
                          "The answer is C, a loss.",
                          "Four percent of one hundred thousand is four thousand dollars. That's more than the whole "
                          "year of carry, so overall you're down about five hundred dollars.") +
                       _q(2, "Question three. A share pays three dollars a year in dividends and costs sixty dollars. "
                             "What is its dividend yield? A, three percent. B, five percent. Or C, twenty percent.",
                          "The answer is B, five percent.",
                          "Three divided by sixty is five percent. And remember, a dividend can be cut, and the price "
                          "can fall by more than the yield.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Carry is what you earn or pay just for holding: interest, dividends, or bond interest.",
                     show="Carry: earned or paid for holding"),
                dict(say="In forex, it comes from the interest-rate difference, paid or charged through daily "
                         "rollover, minus a broker markup.", show="Forex: rate difference via rollover"),
                dict(say="One normal price move can wipe out a year of carry, especially with leverage.",
                     show="One price move can erase a year of carry"),
                dict(say="Hedging the currency removes most of the carry, because forward prices include the rate "
                         "difference.", show="Hedge the risk → lose most of the carry"),
                dict(say="Carry trades can unwind suddenly, and very high yields are often a warning sign.",
                     show="Fast unwinds. High yield = warning sign."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Options and Pro Strategies lesson, we'll look at options income: covered calls, "
                         "cash-secured puts and iron condors, with example numbers and the real risks.",
                     show="Next: Options Income"),
                dict(say="Every lesson in this section is in the Options and Pro Strategies playlist.",
                     show="Playlist: Options & Pro Strategies"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-93  (topic 525)
    "a93_options_income_covered_calls": dict(
        code="A-93", track="A", topics=[525], playlist=PRO,
        title="Options Income: Covered Calls, Puts and Iron Condors",
        titles=["Covered Calls, Cash-Secured Puts and Iron Condors Explained (With the Real Risks)",
                "Options Income Strategies for Beginners: Max Gain, Max Loss and Breakeven",
                "Selling Options for Income: Covered Call, Cash-Secured Put, Iron Condor (Full Lesson)"],
        thumb=("OPTIONS", "INCOME", "THE RISKS"), thumb_tag="PRO LESSON 3",
        thumb_setup="sr_bounce", panel_tag="PRO STRATEGIES\nlesson 3",
        level="Options & Pro Strategies - lesson 3", seo_setup=None,
        extra_tags=["covered call explained", "cash secured put", "iron condor explained", "options income strategies",
                    "selling options for income", "option assignment risk", "options approval levels",
                    "options for beginners", "covered call max profit"],
        hashtags=["#options", "#coveredcalls", "#ironcondor", "#learntotrade"],
        summary=("Lesson 3 of Options & Pro Strategies. Learn how three popular option-selling strategies work: the "
                 "covered call, the cash-secured put and the iron condor. Example numbers show the premium, strike, "
                 "breakeven, maximum gain and maximum loss of each, plus assignment risk, the 100-share contract "
                 "multiplier and broker approval levels. Selling options carries high risk and is not for beginners. "
                 "Educational only, not financial advice."),
        objectives=["Why selling options is called income, and what it really costs",
                    "The 100-share multiplier and broker approval levels",
                    "The covered call, with example numbers",
                    "The cash-secured put, with example numbers",
                    "The iron condor: max gain, max loss and breakevens",
                    "Assignment risk, the real dangers, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("OCC - Equity options product specifications",
                  "https://www.theocc.com/clearance-and-settlement/clearing/equity-options-product-specifications"),
                 ("FINRA - Regulatory Notice 21-15 (options account approval)",
                  "https://www.finra.org/rules-guidance/notices/21-15"),
                 ("Options Industry Council - Options assignment FAQ",
                  "https://www.optionseducation.org/referencelibrary/faq/options-assignment"),
                 ("Options Industry Council - Short condor (iron condor)",
                  "https://www.optionseducation.org/strategies/all-strategies/short-condor"),
                 ("Charles Schwab - Ex-dividend dates and dividend risk",
                  "https://www.schwab.com/learn/story/ex-dividend-dates-understanding-dividend-risk")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", noise=0.03,
                 heading="An example price chart",
                 path=[[0, 0.50], [3, 0.60], [6, 0.42], [9, 0.58], [12, 0.40], [15, 0.62], [18, 0.44], [21, 0.57],
                       [24, 0.41], [27, 0.60], [30, 0.50]],
                 marks=[],
                 segs=[
                     dict(upto=10, say="Most of the time, prices don't go anywhere dramatic. They wander up and down, "
                                       "like this illustrative chart."),
                     dict(upto=20, say="Some traders try to get paid for that. Instead of buying options, they sell them, "
                                       "and collect the premium up front."),
                     dict(upto=31, say="It's often called options income. That word makes it sound safe and regular. It "
                                       "isn't. The gains are usually small, and the losses can be large."),
                     dict(upto=31, say="In this lesson you'll learn three popular strategies, covered calls, cash-secured "
                                       "puts and iron condors, with example numbers for the best and the worst case. "
                                       "This is advanced, high-risk material, not for beginners."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what selling an option really means, and the rules around it: the contract size and "
                         "broker approval.", show="Selling options: size and approval"),
                dict(say="Then the covered call, with example numbers.", show="The covered call"),
                dict(say="Then the cash-secured put.", show="The cash-secured put"),
                dict(say="Then the iron condor: maximum gain, maximum loss and breakevens.", show="The iron condor"),
                dict(say="And finally assignment risk, the real dangers, a side-by-side table, and a quiz.",
                     show="Assignment, dangers, comparison, quiz"),
            ]),
            dict(id="selling", chapter="Selling an option", kind="cards", heading="Selling an option", segs=[
                dict(say="In the futures and options lesson, you learned what calls and puts are from the buyer's side. "
                         "Today we stand on the other side.", show=None),
                dict(say="When you sell, or write, an option, someone pays you the premium. You keep it whatever "
                         "happens.", show="Sell an option → you collect the premium"),
                dict(say="In return, you take on an obligation. Sell a call, and you may have to sell shares at the "
                         "strike. Sell a put, and you may have to buy shares at the strike.",
                     show="In return, you take on an OBLIGATION"),
                dict(say="Time decay works for you, because options tend to lose value as expiration gets closer, if "
                         "nothing else changes.", show="Time decay helps the seller"),
                dict(say="But your gain is capped at the premium, while a big move can cost you far more. That's the "
                         "trade-off of every strategy in this lesson.", show="Gain capped. Losses can be far bigger."),
            ]),
            dict(id="rules", chapter="Contract size, approval", kind="cards", fixed=True,
                 heading="Contract size and approval", segs=[
                     dict(say="Two practical rules before any numbers.", show=None),
                     dict(say="For standard US equity options, one contract covers one hundred shares. The Options "
                              "Clearing Corporation sets this in its product specifications.",
                          show="1 standard equity option = 100 shares"),
                     dict(say="So a premium quoted as one dollar fifty means one hundred and fifty dollars per contract. "
                              "Some adjusted contracts are different, so always check the details.",
                          show="Premium $1.50 × 100 = $150 per contract"),
                     dict(say="Second, you can't just start selling options. US brokers must approve an account for "
                              "options trading first, after looking at your experience and finances.",
                          show="Brokers must APPROVE you for options"),
                     dict(say="Many brokers use approval levels. Covered strategies usually need a lower level. "
                              "Spreads need more. Uncovered, or naked, selling needs the highest.",
                          show="Levels: covered → spreads → naked"),
                     dict(say="Each broker sets its own levels and rules, and they can change, so check your broker's "
                              "current requirements.", show="Each broker sets its own levels"),
                 ]),
            dict(id="cc", chapter="The covered call", kind="flow", fixed=True, heading="The covered call (example)",
                 nodes=[("Own shares", "100 at $50"), ("Sell a call", "Strike $55"), ("Collect", "$1.50 × 100 = $150"),
                        ("Breakeven", "$50 − $1.50 = $48.50"), ("Max gain", "$500 + $150 = $650")],
                 segs=[
                     dict(upto=0, say="The covered call. Example numbers only, ignoring fees. You already own one "
                                      "hundred shares, bought at fifty dollars."),
                     dict(upto=1, say="You sell one call option with a strike of fifty five dollars, expiring in about a "
                                      "month. It's called covered because you own the shares you might have to deliver."),
                     dict(upto=2, say="The premium is one dollar fifty per share. Times one hundred shares, you collect "
                                      "one hundred and fifty dollars."),
                     dict(upto=3, say="Your breakeven at expiration is the price you paid, minus the premium: forty "
                                      "eight dollars fifty."),
                     dict(upto=4, say="Your maximum gain is the rise to the strike, five dollars a share, which is five "
                                      "hundred dollars, plus the one hundred and fifty premium: six hundred and fifty "
                                      "dollars."),
                     dict(upto=4, note="You give up gains above $55, but keep ALL the losses below $48.50.",
                          say="That's the deal. You've sold away the gains above fifty five dollars. But you still own "
                              "every bit of the downside, minus only the small premium."),
                 ]),
            dict(id="ccout", chapter="Covered call outcomes", kind="compare", fixed=True,
                 heading="Covered call at expiry (example)",
                 cols=["Stock price", "Covered call", "Shares only"],
                 rows=[["$65", "+$650 (shares called away)", "+$1,500"],
                       ["$52", "+$350", "+$200"],
                       ["$48.50", "$0 (breakeven)", "−$150"],
                       ["$40", "−$850", "−$1,000"],
                       ["$0", "−$4,850", "−$5,000"]],
                 segs=[
                     dict(rows=0, say="Let's compare the covered call with just holding the shares, at expiration. "
                                      "Example numbers only."),
                     dict(rows=1, say="If the stock rockets to sixty five, the covered call makes its maximum, six "
                                      "hundred and fifty, and your shares are called away. Holding shares only would "
                                      "have made one thousand five hundred."),
                     dict(rows=2, say="At fifty two, the covered call makes three hundred and fifty: two hundred from "
                                      "the shares, plus the premium. Shares only make two hundred."),
                     dict(rows=3, say="At forty eight fifty, the covered call breaks even. Shares only lose one hundred "
                                      "and fifty."),
                     dict(rows=4, say="At forty, the covered call loses eight hundred and fifty dollars. The premium "
                                      "barely helped."),
                     dict(rows=5, say="And if the company collapses, you lose four thousand eight hundred and fifty. "
                                      "A covered call is still a stock position, with most of the stock's risk."),
                 ]),
            dict(id="csp", chapter="The cash-secured put", kind="cards", fixed=True,
                 heading="The cash-secured put (example)", segs=[
                     dict(say="The second strategy is the cash-secured put. Example numbers only, ignoring fees.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="A stock trades at fifty dollars. You sell one put with a strike of forty five dollars, "
                              "and collect one dollar a share: one hundred dollars.",
                          show="Sell 1 put, strike $45, collect $1 × 100 = $100"),
                     dict(say="Cash-secured means you set aside enough cash to buy the shares if you're assigned: "
                              "forty five dollars times one hundred, which is four thousand five hundred.",
                          show="Set aside $45 × 100 = $4,500"),
                     dict(say="If the stock stays above forty five at expiration, the put expires worthless, and you "
                              "keep the one hundred dollars. That's about two point two percent of the cash.",
                          show="Above $45: keep $100 (about 2.2% of the cash)"),
                     dict(say="If it falls below forty five, you'll likely have to buy the shares at forty five, even if "
                              "they're worth much less.", show="Below $45: you must buy at $45"),
                     dict(say="Your breakeven is the strike minus the premium: forty four dollars.",
                          show="Breakeven: $45 − $1 = $44"),
                 ]),
            dict(id="cspout", chapter="Cash-secured put outcomes", kind="compare", fixed=True,
                 heading="Put outcomes at expiry (example)",
                 cols=["Stock price", "Result", "What happens"],
                 rows=[["$50", "+$100", "Put expires worthless"],
                       ["$44", "$0 (breakeven)", "You buy 100 shares at $45"],
                       ["$40", "−$400", "You buy at $45, worth $40"],
                       ["$0", "−$4,400", "The maximum loss"]],
                 segs=[
                     dict(rows=0, say="Here are the outcomes at expiration. Example numbers only."),
                     dict(rows=1, say="At fifty dollars, the put expires worthless and you keep the one hundred dollars. "
                                      "That's the best case."),
                     dict(rows=2, say="At forty four, you're assigned and buy one hundred shares at forty five. With "
                                      "the premium, you break even."),
                     dict(rows=3, say="At forty, you still pay forty five for shares worth forty. After the premium, "
                                      "that's a four hundred dollar loss."),
                     dict(rows=4, say="And if the stock goes to zero, you lose four thousand four hundred dollars. The "
                                      "most you could ever make was one hundred."),
                     dict(rows=4, say="So only sell a put on a stock you'd truly be happy to own at the strike, with "
                                      "cash you can afford to tie up, and to lose."),
                 ]),
            dict(id="assign", chapter="Assignment risk", kind="cards", heading="Assignment risk", segs=[
                dict(say="Both strategies come with assignment risk. Let's be clear about what that means.", show=None),
                dict(say="Assignment is when the option buyer uses their right, and you must meet your obligation: "
                         "deliver shares on a call, or buy shares on a put.", show="ASSIGNMENT: you must meet the obligation"),
                dict(say="Most US equity options are American style. They can be exercised on any business day, so "
                         "you can be assigned early, without warning.", show="American style: assigned any business day"),
                dict(say="Early assignment on calls is more likely just before an ex-dividend date, when a call "
                         "buyer may exercise to collect the dividend.", show="Short calls: watch ex-dividend dates"),
                dict(say="After assignment, your position changes overnight. A covered call can leave you with no "
                         "shares. A put can leave you owning shares that keep falling.", show="Assignment changes your position"),
                dict(say="You can't control when you're assigned. Plan for it before you sell, and check your broker's "
                         "assignment rules.", show="Plan for assignment BEFORE you sell"),
            ]),
            dict(id="ic", chapter="The iron condor", kind="cards", fixed=True, heading="The iron condor (example)",
                 segs=[
                     dict(say="The third strategy is the iron condor. It has four parts, called legs. Example numbers "
                              "only.", show="4 legs. EXAMPLE NUMBERS ONLY"),
                     dict(say="The stock trades at one hundred dollars. You sell a put with a ninety five strike, and "
                              "buy a put with a ninety strike, as protection.", show="Sell $95 put + buy $90 put"),
                     dict(say="On the other side, you sell a call with a one hundred and five strike, and buy a call "
                              "with a one hundred and ten strike, as protection.", show="Sell $105 call + buy $110 call"),
                     dict(say="Overall, you collect a net premium of one dollar fifty a share, which is one hundred and "
                              "fifty dollars.", show="Net premium: $1.50 × 100 = $150"),
                     dict(say="You profit if the stock stays in a range, roughly between your two sold strikes, until "
                              "expiration.", show="The goal: price stays in a range"),
                     dict(say="The bought options are what make this a defined-risk strategy. They cap the loss on each "
                              "side.", show="The bought options cap the loss"),
                 ]),
            dict(id="icchart", chapter="The condor's range", kind="pattern", noise=0.03,
                 heading="Example: iron condor strikes",
                 path=[[0, 0.50], [3, 0.60], [6, 0.42], [9, 0.58], [12, 0.40], [15, 0.62], [18, 0.44], [21, 0.57],
                       [24, 0.41], [27, 0.60], [30, 0.50]],
                 marks=[dict(kind="hline", y=0.30, label="SOLD PUT $95", color="stop", dashed=True, phase=1),
                        dict(kind="hline", y=0.70, label="SOLD CALL $105", color="stop", dashed=True, phase=1),
                        dict(kind="hline", y=0.10, label="BOUGHT PUT $90", color="muted", dashed=True, phase=2),
                        dict(kind="hline", y=0.90, label="BOUGHT CALL $110", color="muted", dashed=True, phase=2),
                        dict(kind="zone", y0=0.30, y1=0.70, x0=0, x1=30, label="MAX GAIN: $150", color="up", phase=3)],
                 segs=[
                     dict(upto=10, phase=1,
                          say="Here's the same example drawn on an illustrative chart. The red lines are the strikes "
                              "you sold, at ninety five and one hundred and five."),
                     dict(upto=20, phase=2,
                          say="The grey lines are the protective options you bought, at ninety and one hundred and ten."),
                     dict(upto=31, phase=3,
                          say="If the stock finishes between ninety five and one hundred and five at expiration, all "
                              "four options expire worthless, and you keep the full one hundred and fifty dollars."),
                     dict(upto=31, phase=3,
                          say="This chart stayed calm, because it's drawn that way. The danger is a sudden move, like a "
                              "gap after news, straight through one of the red lines."),
                 ]),
            dict(id="icnum", chapter="Condor max gain and loss", kind="compare", fixed=True,
                 heading="Iron condor numbers (example)",
                 cols=["", "Calculation", "Result"],
                 rows=[["Maximum gain", "The net premium", "+$150"],
                       ["Maximum loss", "($5 width − $1.50) × 100", "−$350"],
                       ["Lower breakeven", "$95 − $1.50", "$93.50"],
                       ["Upper breakeven", "$105 + $1.50", "$106.50"],
                       ["Risk vs reward", "$350 at risk to make $150", "About 2.3 to 1"]],
                 segs=[
                     dict(rows=0, say="Now the key numbers, at expiration, ignoring fees."),
                     dict(rows=1, say="The maximum gain is the net premium: one hundred and fifty dollars."),
                     dict(rows=2, say="The maximum loss is the distance between the strikes on one side, five dollars, "
                                      "minus the premium, times one hundred. That's three hundred and fifty dollars."),
                     dict(rows=3, say="The lower breakeven is ninety five minus one fifty: ninety three dollars fifty."),
                     dict(rows=4, say="The upper breakeven is one hundred and five plus one fifty: one hundred and six "
                                      "dollars fifty."),
                     dict(rows=5, say="So you risk three hundred and fifty dollars to make one hundred and fifty, about "
                                      "two point three to one. You need to win often just to break even, and one bad "
                                      "loss can erase two or three wins."),
                 ]),
            dict(id="dangers", chapter="The real dangers", kind="cards", heading="The real dangers", segs=[
                dict(say="Here's the honest picture of option selling.", show=None),
                dict(say="Small wins, big losses. Many sellers win often, then give it all back in one sharp move.",
                     show="Many small wins, then one big loss"),
                dict(say="Gaps. Earnings and news can move a stock past your strikes overnight, before you can react.",
                     show="Gaps can jump straight past your strikes"),
                dict(say="Volatility. If the market gets nervous, option prices rise, and your sold options can show "
                         "a loss even if the stock hasn't moved much.", show="Rising volatility hurts sellers"),
                dict(say="Costs. An iron condor has four legs, so commissions and the gap between bid and ask prices "
                         "add up, on the way in and the way out.", show="4 legs = 4 sets of costs"),
                dict(say="And uncovered selling, without shares or protection, can lose far more than any of these "
                         "examples. That has no place in a beginner's account.", show="Naked selling: not for beginners"),
            ]),
            dict(id="side", chapter="Side by side", kind="compare", heading="The three strategies side by side",
                 cols=["", "Covered call", "Cash-secured put", "Iron condor"],
                 rows=[["You need", "100 shares", "Cash for 100 shares", "Margin for the spread"],
                       ["Hoping for", "Flat or a small rise", "Flat or a small rise", "Price stays in a range"],
                       ["Max gain", "Capped", "The premium", "The net premium"],
                       ["Max loss", "Large: shares can fall", "Large: shares can fall", "Defined by the strikes"],
                       ["Main surprise", "Shares called away", "You must buy shares", "A gap through a strike"]],
                 segs=[
                     dict(rows=0, say="Here are the three strategies side by side."),
                     dict(rows=1, say="What you need. A covered call needs one hundred shares. A cash-secured put needs "
                                      "the cash to buy them. An iron condor needs margin for the spread."),
                     dict(rows=2, say="What you're hoping for. The first two want a flat or slightly rising price. The "
                                      "condor wants the price to stay in a range."),
                     dict(rows=3, say="The maximum gain is capped in all three."),
                     dict(rows=4, say="The maximum loss. The first two carry most of the risk of owning the shares. The "
                                      "condor's loss is defined by its strikes, but it's still bigger than its gain."),
                     dict(rows=5, say="And the main surprise for each: shares called away, being forced to buy shares, "
                                      "or a gap straight through a strike."),
                 ]),
            dict(id="before", chapter="Before you sell options", kind="flow", heading="Before you sell any option",
                 nodes=[("Max loss", "Know it in $"), ("Size", "Small vs account"), ("Events", "Earnings, dividends"),
                        ("Exit plan", "When to close"), ("Paper", "Practice first")],
                 segs=[
                     dict(upto=0, say="If you ever study these strategies, use this checklist first. One: know the "
                                      "maximum loss in dollars, not just the premium you'll collect."),
                     dict(upto=1, say="Two: keep the size small compared with your account, so the worst case is "
                                      "survivable."),
                     dict(upto=2, say="Three: check the calendar for earnings and ex-dividend dates before expiration."),
                     dict(upto=3, say="Four: decide in advance when you'll close early, for a profit or for a loss, and "
                                      "what you'll do if you're assigned."),
                     dict(upto=4, say="And five: practise on paper or a demo account for months before using real money."),
                     dict(upto=4, note="Options carry high risk. Not for beginners. Not financial advice.",
                          say="If you're still new to trading, finish the risk lessons first. Options selling should "
                              "come much later, if at all."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Own 100 shares at $40, sell a $45 call for $1. Max gain at expiration, before fees?",
                          options=["$100", "$500", "$600"], answer=2, tag="COVERED CALL"),
                     dict(text="Sell a $30 put for $2. What is the breakeven at expiration?",
                          options=["$28", "$30", "$32"], answer=0, tag="BREAKEVEN"),
                     dict(text="Iron condor: $5 between strikes, $1 net premium. Max loss per contract?",
                          options=["$100", "$400", "$500"], answer=1, tag="MAX LOSS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You own one hundred shares at forty dollars and sell a forty five "
                             "dollar call for one dollar. What's the maximum gain at expiration, before fees? A, one "
                             "hundred dollars. B, five hundred dollars. Or C, six hundred dollars.",
                          "The answer is C, six hundred dollars.",
                          "The shares can gain five dollars up to the strike, which is five hundred dollars, plus the "
                          "one hundred dollar premium.") +
                       _q(1, "Question two. You sell a put with a thirty dollar strike for two dollars. What is the "
                             "breakeven at expiration? A, twenty eight dollars. B, thirty dollars. Or C, thirty two "
                             "dollars.",
                          "The answer is A, twenty eight dollars.",
                          "For a sold put, the breakeven is the strike minus the premium. Thirty minus two is twenty "
                          "eight.") +
                       _q(2, "Question three. An iron condor has five dollars between the strikes on each side, and a "
                             "net premium of one dollar. What's the maximum loss per contract? A, one hundred dollars. "
                             "B, four hundred dollars. Or C, five hundred dollars.",
                          "The answer is B, four hundred dollars.",
                          "Five dollars minus the one dollar premium is four dollars, times one hundred shares. You'd "
                          "risk four hundred dollars to make one hundred.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Selling options pays you a premium up front, in exchange for an obligation and a capped gain.",
                     show="Premium now, obligation and capped gain"),
                dict(say="One standard US equity option covers one hundred shares, and your broker must approve you "
                         "for each type of strategy.", show="100 shares per contract. Broker approval."),
                dict(say="A covered call caps your upside but keeps most of the downside of owning the shares.",
                     show="Covered call: capped upside, real downside"),
                dict(say="A cash-secured put can force you to buy shares that keep falling.",
                     show="Cash-secured put: you may have to buy"),
                dict(say="An iron condor has a defined loss, but it's usually bigger than the gain. Assignment and gaps "
                         "can surprise you.", show="Iron condor: defined loss > gain"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Options and Pro Strategies lesson, we'll look at straddles and delta-neutral "
                         "trading: betting on the size of a move, not its direction.",
                     show="Next: Straddles and Delta-Neutral Trading"),
                dict(say="Every lesson in this section is in the Options and Pro Strategies playlist.",
                     show="Playlist: Options & Pro Strategies"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-94  (topics 526, 527)
    "a94_straddles_delta_neutral_trading": dict(
        code="A-94", track="A", topics=[526, 527], playlist=PRO,
        title="Straddles and Delta-Neutral Trading",
        titles=["Straddles Explained: Long vs Short Straddle, IV Crush and the Real Risks",
                "Delta-Neutral Trading for Beginners: Delta, Hedging and Straddles (Full Lesson)",
                "Trading Volatility With Options: Event Straddles and Delta Hedging Explained"],
        thumb=("STRADDLES", "& DELTA", "NEUTRAL"), thumb_tag="PRO LESSON 4",
        thumb_setup="impulse", panel_tag="PRO STRATEGIES\nlesson 4",
        level="Options & Pro Strategies - lesson 4", seo_setup=None,
        extra_tags=["long straddle explained", "short straddle risk", "iv crush", "implied volatility explained",
                    "delta neutral trading", "option delta explained", "delta hedging", "earnings straddle",
                    "volatility trading options"],
        hashtags=["#options", "#straddle", "#volatility", "#learntotrade"],
        summary=("Lesson 4 of Options & Pro Strategies, and the last lesson of the theory track. Learn how a long "
                 "straddle works and why it needs a big move, what implied volatility is and why option prices often "
                 "drop after an event (IV crush), and why a short straddle carries large or unlimited risk. Then learn "
                 "delta in plain words and how delta-neutral hedging works, with example numbers. Options carry high "
                 "risk. Educational only, not financial advice."),
        objectives=["What implied volatility is, in plain words",
                    "The long straddle: two premiums, two breakevens",
                    "IV crush: why you can be right and still lose",
                    "The short straddle, and why its risk is so large",
                    "Delta in plain words, and delta-neutral hedging with example numbers",
                    "Other Greeks in brief, the risks, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("Options Industry Council - Long straddle",
                  "https://www.optionseducation.org/strategies/all-strategies/long-straddle"),
                 ("Options Industry Council - Short straddle",
                  "https://www.optionseducation.org/strategies/all-strategies/short-straddle"),
                 ("Options Industry Council - Option price behavior FAQ",
                  "https://www.optionseducation.org/referencelibrary/faq/option-price-behavior"),
                 ("Options Industry Council - Understanding the Greeks",
                  "https://www.optionseducation.org/news/march-webinar-key-takeaways-understanding-options-greeks-and-their-role-in-pricing-and-risk"),
                 ("OCC - Equity options product specifications",
                  "https://www.theocc.com/clearance-and-settlement/clearing/equity-options-product-specifications")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", noise=0.02,
                 heading="An example price chart",
                 path=[[0, 0.50], [4, 0.55], [8, 0.46], [12, 0.54], [16, 0.47], [20, 0.53], [22, 0.50],
                       [23, 0.68, "gap"], [26, 0.64], [29, 0.70]],
                 marks=[],
                 segs=[
                     dict(upto=22, say="A company is about to report its results. You have no idea whether the news "
                                       "will be good or bad. You only expect that the price will move a lot."),
                     dict(upto=30, say="On this illustrative chart, it does: a big gap overnight. Some traders try to "
                                       "profit from moves like this without picking a direction at all."),
                     dict(upto=30, say="They use straddles, and a related idea called delta-neutral trading. Welcome to "
                                       "the last lesson of the theory track, in Options and Pro Strategies."),
                     dict(upto=30, say="You'll learn how these trades work, with example numbers, and why many traders "
                                       "are right about the move and still lose money."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, implied volatility, in plain words.", show="Implied volatility"),
                dict(say="Then the long straddle, and why it needs a big move.", show="The long straddle"),
                dict(say="Then IV crush: why you can be right and still lose.", show="IV crush"),
                dict(say="Then the short straddle, and why its risk is so large.", show="The short straddle"),
                dict(say="And finally delta, delta-neutral hedging with example numbers, the other Greeks, the risks, "
                         "and a quiz.", show="Delta, hedging, Greeks, risks, quiz"),
            ]),
            dict(id="iv", chapter="Implied volatility", kind="cards", heading="Implied volatility", segs=[
                dict(say="Let's start with the idea behind every trade in this lesson.", show=None),
                dict(say="Volatility means how much a price swings. Big, fast swings mean high volatility.",
                     show="VOLATILITY: how much a price swings"),
                dict(say="Implied volatility, or IV, is the amount of movement that today's option prices suggest the "
                         "market expects. Higher IV means more expensive options.", show="IV: the movement option prices expect"),
                dict(say="Before a known event, like earnings, IV often rises, because everyone expects a bigger "
                         "move.", show="Before events, IV often rises"),
                dict(say="After the event, the uncertainty is gone, and IV often drops sharply. Traders call this IV "
                         "crush.", show="After the event: IV CRUSH"),
                dict(say="So with options, you're not only betting on the price. You're also betting on what happens "
                         "to volatility.", show="Options = a bet on price AND volatility"),
            ]),
            dict(id="long", chapter="The long straddle", kind="flow", fixed=True, heading="The long straddle (example)",
                 nodes=[("Buy a call", "Strike $100: $3"), ("Buy a put", "Strike $100: $3"),
                        ("Total cost", "$6 × 100 = $600"), ("Breakeven", "$94 and $106"),
                        ("Need", "A move over $6")],
                 segs=[
                     dict(upto=0, say="A long straddle means buying a call and a put, with the same strike and the same "
                                      "expiration. Example numbers only, ignoring fees. The stock is at one hundred "
                                      "dollars. You buy the one hundred call for three dollars."),
                     dict(upto=1, say="And you buy the one hundred put, also for three dollars."),
                     dict(upto=2, say="You've paid two premiums: six dollars a share. One contract covers one hundred "
                                      "shares, so that's six hundred dollars."),
                     dict(upto=3, say="At expiration, you break even if the stock is six dollars away from the strike, "
                                      "in either direction: at ninety four, or one hundred and six."),
                     dict(upto=4, say="So you need a move bigger than six dollars, up or down, just to start making money."),
                     dict(upto=4, note="The most you can lose is the $600 you paid.",
                          say="The most you can lose is the six hundred dollars you paid, if the stock finishes right at "
                              "one hundred. That's the price of not choosing a direction."),
                 ]),
            dict(id="longout", chapter="Long straddle outcomes", kind="compare", fixed=True,
                 heading="Long straddle at expiry (example)",
                 cols=["Stock price", "Call worth", "Put worth", "Result"],
                 rows=[["$80", "$0", "$20 × 100", "+$1,400"], ["$94", "$0", "$6 × 100", "$0 (breakeven)"],
                       ["$100", "$0", "$0", "−$600"], ["$106", "$6 × 100", "$0", "$0 (breakeven)"],
                       ["$115", "$15 × 100", "$0", "+$900"]],
                 segs=[
                     dict(rows=0, say="Here are the results at expiration, after the six hundred dollar cost. Example "
                                      "numbers only."),
                     dict(rows=1, say="If the stock falls to eighty, the put is worth twenty dollars a share, two thousand "
                                      "dollars. After the cost, that's a profit of one thousand four hundred."),
                     dict(rows=2, say="At ninety four, the put is worth six dollars a share, exactly the cost. Break even."),
                     dict(rows=3, say="At one hundred, both options expire worthless. You lose the full six hundred "
                                      "dollars."),
                     dict(rows=4, say="At one hundred and six, the call is worth exactly the cost. Break even again."),
                     dict(rows=5, say="And at one hundred and fifteen, the call is worth fifteen hundred dollars, a "
                                      "profit of nine hundred. A big move pays. A small one loses."),
                 ]),
            dict(id="event", chapter="An event straddle", kind="pattern", noise=0.02,
                 heading="Example: an event straddle",
                 path=[[0, 0.50], [4, 0.55], [8, 0.46], [12, 0.54], [16, 0.47], [20, 0.53], [22, 0.50],
                       [23, 0.66, "gap"], [26, 0.63], [29, 0.67]],
                 marks=[dict(kind="hline", y=0.50, label="STRIKE $100", color="muted", dashed=True, phase=1),
                        dict(kind="hline", y=0.74, label="BREAKEVEN $106", color="target", dashed=True, phase=2),
                        dict(kind="hline", y=0.26, label="BREAKEVEN $94", color="target", dashed=True, phase=2),
                        dict(kind="text", x=12, y=0.64, text="move of $4: not enough", color="down", size=22, phase=4)],
                 segs=[
                     dict(upto=22, phase=1,
                          say="Here's an illustrative event straddle. Before the news, the stock sits near one hundred "
                              "dollars, and the trader buys the one hundred straddle."),
                     dict(upto=22, phase=2,
                          say="The breakevens at expiration are ninety four and one hundred and six. Price has to get "
                              "beyond one of these lines."),
                     dict(upto=30, phase=3,
                          say="The news comes out, and the stock gaps up to about one hundred and four. The trader was "
                              "right: it moved a lot."),
                     dict(upto=30, phase=4,
                          say="But not enough. A four dollar move is smaller than the six dollars the trader paid. And "
                              "as you'll see next, the options also lost their extra event value."),
                 ]),
            dict(id="crush", chapter="IV crush in numbers", kind="compare", fixed=True,
                 heading="IV crush (example numbers)",
                 cols=["", "Before the news", "After the news"],
                 rows=[["Stock price", "$100", "$104"], ["Implied volatility", "High", "Much lower"],
                       ["Straddle value", "$6.00 × 100 = $600", "$4.80 × 100 = $480"],
                       ["Result", "", "−$120"]],
                 segs=[
                     dict(rows=0, say="Let's put example numbers on that. These are made up, to show the idea."),
                     dict(rows=1, say="Before the news, the stock is at one hundred. After, it's at one hundred and four."),
                     dict(rows=2, say="Before the news, implied volatility was high, because everyone expected a big move. "
                                      "After, the uncertainty is gone, and implied volatility falls a lot."),
                     dict(rows=3, say="So the straddle that cost six hundred dollars is now worth only about four hundred "
                                      "and eighty, even though the stock moved."),
                     dict(rows=4, say="That's a loss of one hundred and twenty dollars. This is IV crush."),
                     dict(rows=4, say="The lesson: the straddle's price already tells you roughly how big a move the market "
                                      "expects. To profit, you need a move bigger than that, not just a big one."),
                 ]),
            dict(id="short", chapter="The short straddle", kind="cards", fixed=True,
                 heading="The short straddle (example)", segs=[
                     dict(say="Now flip it around. A short straddle means selling the call and selling the put. Example "
                              "numbers only.", show="Sell the $100 call + sell the $100 put"),
                     dict(say="You collect both premiums: six dollars a share, or six hundred dollars. That's the "
                              "maximum you can make, if the stock finishes exactly at one hundred.",
                          show="Collect $600 = the MAXIMUM gain"),
                     dict(say="The breakevens are the same: ninety four and one hundred and six.",
                          show="Breakevens: $94 and $106"),
                     dict(say="Beyond them, losses grow with every dollar. On the upside, the stock can keep rising, so "
                              "the risk has no fixed limit.", show="⚠  Upside risk: no fixed limit"),
                     dict(say="On the downside, the loss is huge too. If the stock fell to zero, it would be nine "
                              "thousand four hundred dollars.", show="Stock to $0: −$9,400"),
                     dict(say="This is an uncovered strategy. Brokers usually allow it only at their highest approval "
                              "level, with margin. It is not for beginners.", show="Highest approval level. Not for beginners."),
                 ]),
            dict(id="shortout", chapter="Short straddle outcomes", kind="compare", fixed=True,
                 heading="Short straddle at expiry (example)",
                 cols=["Stock price", "Result", "In plain words"],
                 rows=[["$100", "+$600", "The best case"], ["$106", "$0", "Breakeven"], ["$115", "−$900", "Losing fast"],
                       ["$130", "−$2,400", "And it keeps going"], ["$70", "−$2,400", "Big losses below too"]],
                 segs=[
                     dict(rows=0, say="Here are the short straddle's results at expiration. Example numbers only."),
                     dict(rows=1, say="At one hundred, you keep the full six hundred dollars. That's the best possible case."),
                     dict(rows=2, say="At one hundred and six, you break even."),
                     dict(rows=3, say="At one hundred and fifteen, you lose nine hundred dollars, more than you could ever "
                                      "make."),
                     dict(rows=4, say="At one hundred and thirty, you lose two thousand four hundred, and there's no ceiling."),
                     dict(rows=5, say="And a fall to seventy also loses two thousand four hundred. Small, steady wins, with "
                                      "the chance of a very large loss. That's why short straddles hurt so many traders."),
                 ]),
            dict(id="delta", chapter="What is delta?", kind="cards", fixed=True, heading="What is delta?", segs=[
                dict(say="Now the second half of the lesson: delta, and delta-neutral trading.", show=None),
                dict(say="Delta is roughly how much an option's price moves when the stock moves one dollar.",
                     show="DELTA: option move per $1 stock move"),
                dict(say="A call near the money often has a delta around zero point five. If the stock rises a dollar, "
                         "the call rises about fifty cents a share, about fifty dollars per contract.",
                     show="Call delta 0.50: +$1 stock ≈ +$50 per contract"),
                dict(say="Puts have negative delta. A put near the money is often around minus zero point five. It "
                         "gains when the stock falls.", show="Put delta ≈ −0.50: gains when the stock falls"),
                dict(say="That's why a straddle starts close to delta neutral. Plus zero point five, and minus zero "
                         "point five, add up to about zero.", show="Straddle: +0.50 − 0.50 ≈ 0"),
                dict(say="Delta isn't fixed. It changes as the stock moves and as time passes. These are typical "
                         "values, not rules.", show="Delta changes as price and time move"),
            ]),
            dict(id="hedge", chapter="Delta-neutral hedging", kind="flow", fixed=True,
                 heading="Delta-neutral hedging (example)",
                 nodes=[("Own a call", "Delta 0.60"), ("Like", "60 shares"), ("Short", "60 shares"),
                        ("Net delta", "About 0"), ("Adjust", "As delta changes")],
                 segs=[
                     dict(upto=0, say="Delta-neutral means arranging a position so that small price moves barely change "
                                      "its value. Example numbers only. You own one call contract with a delta of zero "
                                      "point six."),
                     dict(upto=1, say="Times one hundred shares, that behaves roughly like owning sixty shares of stock."),
                     dict(upto=2, say="So you sell short sixty shares to balance it."),
                     dict(upto=3, say="Now your net delta is about zero. If the stock rises a dollar, the call gains about "
                                      "sixty dollars, and the short shares lose about sixty. Roughly no change."),
                     dict(upto=4, say="But delta keeps changing. So to stay neutral, you have to adjust the hedge again "
                                      "and again. That's called rebalancing."),
                     dict(upto=4, note="Neutral to small moves, NOT free of risk.",
                          say="Professionals use this to separate a bet on volatility from a bet on direction. It "
                              "reduces one risk, but it doesn't remove risk."),
                 ]),
            dict(id="rebal", chapter="Rebalancing in numbers", kind="compare", fixed=True,
                 heading="Rebalancing (example numbers)",
                 cols=["", "Call delta", "Position delta", "Action"],
                 rows=[["Start", "0.60 (60 shares)", "60 − 60 = 0", "Neutral"],
                       ["Stock +$1", "About 0.60", "About 0", "Call +$60, shares −$60"],
                       ["Stock +$5", "Now 0.80 (80)", "80 − 60 = +20", "Sell 20 more shares"],
                       ["After", "0.80 (80 shares)", "80 − 80 = 0", "Neutral again"]],
                 segs=[
                     dict(rows=0, say="Here's how rebalancing works, with example numbers."),
                     dict(rows=1, say="At the start, the call's delta is zero point six, like sixty shares. You're short "
                                      "sixty shares. Net delta: zero."),
                     dict(rows=2, say="After a one dollar rise, delta has barely changed. The call gains about sixty "
                                      "dollars and the shares lose about sixty."),
                     dict(rows=3, say="After a five dollar rise, the call's delta has grown to zero point eight, like "
                                      "eighty shares. Your position now leans plus twenty, so you sell twenty more shares."),
                     dict(rows=4, say="Now you're neutral again: eighty minus eighty."),
                     dict(rows=4, say="Every adjustment costs commissions and the bid and ask spread. And in a gap, you "
                                      "can't rebalance until after the move has already happened."),
                 ]),
            dict(id="greeks", chapter="Other Greeks in brief", kind="cards", heading="Other Greeks in brief", segs=[
                dict(say="Delta has some relatives, called the Greeks. Here they are in plain words.", show=None),
                dict(say="Gamma is how fast delta changes when the stock moves. High gamma means you'd need to "
                         "rebalance often.", show="GAMMA: how fast delta changes"),
                dict(say="Theta is time decay: how much value an option loses each day, if nothing else changes. It "
                         "hurts the long straddle every day.", show="THETA: value lost to time each day"),
                dict(say="Vega is how much an option's price changes when implied volatility changes. It's the Greek "
                         "behind IV crush.", show="VEGA: sensitivity to implied volatility"),
                dict(say="A delta-neutral position still has gamma, theta and vega. So it can still make or lose a lot "
                         "of money.", show="Delta neutral ≠ risk neutral"),
                dict(say="Your broker's platform usually shows these numbers. They come from pricing models, so treat "
                         "them as estimates.", show="Greeks are model estimates"),
            ]),
            dict(id="risks", chapter="When it goes wrong", kind="cards", heading="When it goes wrong", segs=[
                dict(say="Here's how these strategies usually go wrong.", show=None),
                dict(say="Long straddles: the move is real but too small, IV crush shrinks the options, or time decay "
                         "eats them while you wait.", show="Long: move too small, IV crush, time decay"),
                dict(say="Short straddles: a surprise move, a gap, or a jump in volatility creates a loss many times "
                         "bigger than the premium.", show="Short: one surprise can cost many premiums"),
                dict(say="Delta hedging: frequent rebalancing costs add up, and a gap can move the price before you can "
                         "adjust.", show="Hedging: costs add up, gaps skip your hedge"),
                dict(say="And all of them: options can be assigned, spreads between bid and ask can be wide, and "
                         "contract details matter. Check your broker for current rules.",
                     show="Assignment, wide spreads, contract details"),
                dict(say="Many professionals who trade volatility use deep experience, fast tools and strict limits. "
                         "That's not where beginners should start.", show="Built for professionals with strict limits"),
            ]),
            dict(id="checklist", chapter="A volatility checklist", kind="flow", heading="A volatility trade checklist",
                 nodes=[("Expected", "What's priced in?"), ("Breakeven", "Both sides"), ("Max loss", "In dollars"),
                        ("Greeks", "Theta and vega"), ("Paper", "Months first")],
                 segs=[
                     dict(upto=0, say="If you study these trades, run this checklist. One: compare the straddle's price "
                                      "with the move you expect. Is your move bigger than what's already priced in?"),
                     dict(upto=1, say="Two: write down both breakevens before you trade."),
                     dict(upto=2, say="Three: know the maximum loss in dollars. If it has no limit, that's a reason to "
                                      "stop right there."),
                     dict(upto=3, say="Four: check theta and vega. How much does time cost you each day, and how much could "
                                      "a drop in implied volatility cost?"),
                     dict(upto=4, say="And five: practise on paper, for months, through several earnings seasons."),
                     dict(upto=4, note="Options carry high risk. Not financial advice.",
                          say="Options carry high risk, and short options can lose far more than you collect. This is "
                              "education, not financial advice."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Buy a $50 call for $2 and a $50 put for $2. Breakevens at expiration?",
                          options=["$46 and $54", "$48 and $52", "Only $50"], answer=0, tag="BREAKEVENS"),
                     dict(text="You own 1 call contract with delta 0.40. Shares to short for delta neutral?",
                          options=["4", "40", "100"], answer=1, tag="DELTA HEDGE"),
                     dict(text="Which of these has a risk with no fixed limit?",
                          options=["Long straddle", "Short straddle", "Buying one put"], answer=1, tag="UNLIMITED RISK?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You buy a fifty dollar call for two dollars, and a fifty dollar put "
                             "for two dollars. What are the breakevens at expiration? A, forty six and fifty four. B, "
                             "forty eight and fifty two. Or C, only fifty.",
                          "The answer is A, forty six and fifty four.",
                          "You paid four dollars in total, so the stock must move four dollars away from fifty, in either "
                          "direction, to break even.") +
                       _q(1, "Question two. You own one call contract with a delta of zero point four. How many shares "
                             "would you short to be delta neutral? A, four. B, forty. Or C, one hundred.",
                          "The answer is B, forty.",
                          "Zero point four times one hundred shares is like owning forty shares, so you'd short forty to "
                          "balance it, and adjust as delta changes.") +
                       _q(2, "Question three. Which of these has a risk with no fixed limit? A, a long straddle. B, a "
                             "short straddle. Or C, buying one put.",
                          "The answer is B, a short straddle.",
                          "The short call inside a short straddle can keep losing as the stock rises. Buyers of options "
                          "can lose at most what they paid.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Implied volatility is the movement option prices expect. It often rises before events and "
                         "drops after them.", show="IV rises before events, drops after"),
                dict(say="A long straddle pays two premiums and needs a move bigger than both, in either direction.",
                     show="Long straddle: needs a move > the cost"),
                dict(say="IV crush can make you lose even when the stock moves a lot.",
                     show="IV crush: right on the move, still a loss"),
                dict(say="A short straddle collects premiums, but its risk is large, and unlimited on the upside.",
                     show="Short straddle: small gain, huge risk"),
                dict(say="Delta is the option's move per dollar. Delta-neutral hedging balances it, needs rebalancing, "
                         "and never removes all risk.", show="Delta neutral: balanced, still risky"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next, we go back to the Advanced Methods playlist for the Wolfe Wave, and after that the "
                         "theory track continues with a full forex series.", show="Next: The Wolfe Wave"),
                dict(say="Keep going with the Risk and Trading Psychology playlist, and the Price Action Masterclass "
                         "playlist. Risk comes first, always.",
                     show="Next: Risk & Psychology + Price Action"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-13  (topics 412, 413)
    "c13_prop_firm_evaluations_payouts": dict(
        code="C-13", track="C", topics=[412, 413], playlist=RISK,
        title="Prop-Firm Evaluations, Payouts and Consistency Rules",
        titles=["Prop Firm Evaluations Explained: Rules, Drawdown, Consistency and Payouts",
                "How Prop Firm Challenges Really Work: Read the Rules Before You Pay",
                "Prop Firm Consistency Rules and Payouts Explained (Risk Lesson 13)"],
        thumb=("PROP FIRM", "RULES", "EXPLAINED"), thumb_tag="RISK LESSON 13",
        thumb_setup="structure", panel_tag="RISK\nlesson 13",
        level="Risk & Trading Psychology - lesson 13", seo_setup=None,
        extra_tags=["prop firm evaluation", "prop firm challenge", "prop firm rules explained", "consistency rule",
                    "prop firm payout", "trailing drawdown prop firm", "funded trader program",
                    "prop firm daily loss limit", "how to pass a prop firm evaluation"],
        hashtags=["#propfirm", "#riskmanagement", "#daytrading", "#tradingpsychology"],
        summary=("Lesson 13 of Risk & Trading Psychology. A general, honest guide to prop-firm evaluations: the common "
                 "rule types (profit target, daily loss limit, maximum and trailing drawdown, minimum trading days, "
                 "consistency rules), the money side (fees, activation, payout schedules and splits), how to read a "
                 "firm's rules, and how the rules should change your risk per trade. All numbers are made-up examples, "
                 "not any firm's rules. Rules differ by firm and change often, and many traders fail evaluations. "
                 "Educational only, not financial advice."),
        objectives=["What a prop-firm evaluation is, and what you're really buying",
                    "The common rule types, in general terms",
                    "The money side: fees, activation, payouts and splits",
                    "How evaluation rules should change your risk per trade",
                    "Consistency rules and the fee math, with example numbers",
                    "How to read a firm's rules, mistakes, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("NinjaTrader - What is a prop firm evaluation?",
                  "https://prop.ninjatrader.com/blogs/prop-firm-evaluation/"),
                 ("Tradovate - How prop futures are regulated",
                  "https://prop.tradovate.com/blogs/how-prop-futures-are-regulated"),
                 ("CFTC - Check registration and backgrounds", "https://www.cftc.gov/check")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.006,
                 heading="An example evaluation account",
                 path=[[0, 0.35], [6, 0.50], [9, 0.44], [14, 0.62], [18, 0.50], [22, 0.58], [25, 0.40], [28, 0.33],
                       [30, 0.36]],
                 marks=[],
                 segs=[
                     dict(upto=15, say="You pay a fee, you get a large practice account, and if you hit a profit target "
                                       "without breaking the rules, a firm may let you trade its money and share the "
                                       "profits. That's the pitch."),
                     dict(upto=22, say="This illustrative line is an example evaluation account. It's doing well."),
                     dict(upto=31, say="And then a few losing days, and it's over. The account is still above where it "
                                       "started, but a rule was broken, and the fee is gone."),
                     dict(upto=31, say="In this risk lesson you'll learn how prop-firm evaluations work in general, the "
                                       "rules that catch most traders, and how those rules should change your risk. No "
                                       "firm names, and every number is a made-up example."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what an evaluation really is, and what you're actually paying for.",
                     show="What an evaluation really is"),
                dict(say="Then the common rule types, and the money side: fees, activation and payouts.",
                     show="Rule types and the money side"),
                dict(say="Next, how the rules should change your risk per trade, with example numbers.",
                     show="How the rules change your risk"),
                dict(say="Then consistency rules, and some honest fee math.", show="Consistency rules and fee math"),
                dict(say="And finally how to read a firm's rules, the common mistakes, and a quiz.",
                     show="Reading the rules, mistakes, quiz"),
            ]),
            dict(id="what", chapter="What is an evaluation?", kind="cards", heading="What is an evaluation?", segs=[
                dict(say="Let's start with what you're actually buying.", show=None),
                dict(say="A prop-firm evaluation, often called a challenge, is a rules test. You pay a fee, and try to "
                         "reach a profit target without breaking any risk limits.", show="A paid rules test: target, no breaches"),
                dict(say="The trading is usually simulated, using live market data. The balance on screen is a "
                         "number the firm sets, not money in your name.", show="Usually simulated, with live data"),
                dict(say="If you pass, many firms move you to a funded stage, which is often simulated too, with "
                         "profits paid out in real money under their agreement.", show="Pass → funded stage, often simulated"),
                dict(say="That agreement is a contract with the firm, not a regulated brokerage account. The fee, the "
                         "rules and the payout terms are set by the firm.", show="It's a contract, not a brokerage account"),
                dict(say="So before you pay, check who you're dealing with. In the US, the CFTC's website explains how "
                         "to check a firm's registration, and many evaluation firms are not registered at all.",
                     show="Check who you're dealing with"),
            ]),
            dict(id="rules", chapter="The common rule types", kind="compare", heading="The common rule types",
                 cols=["Rule", "What it usually means"],
                 rows=[["Profit target", "The gain you must reach to pass"],
                       ["Daily loss limit", "The most you may lose in one day"],
                       ["Max or trailing drawdown", "A floor; static, or following your high"],
                       ["Minimum trading days", "Trade at least this many days to pass"],
                       ["Consistency rule", "No single day can be too big a share"],
                       ["Other limits", "Size limits, news or overnight rules"]],
                 segs=[
                     dict(rows=0, say="Most evaluations use some mix of the same rule types. Here they are in general "
                                      "terms. Each firm defines them in its own way."),
                     dict(rows=1, say="The profit target is the gain you need to reach to pass."),
                     dict(rows=2, say="The daily loss limit is the most you may lose in one day. You met this idea in the "
                                      "loss limits lesson."),
                     dict(rows=3, say="The maximum drawdown is a floor under the account. It can be static, or it can "
                                      "trail your high, as you saw in the drawdown lesson."),
                     dict(rows=4, say="A minimum number of trading days means you can't pass in a single lucky session."),
                     dict(rows=5, say="A consistency rule limits how much of your profit can come from one day, or one "
                                      "trade."),
                     dict(rows=6, say="And there are often other limits: a maximum position size, rules about trading "
                                      "during big news, or closing positions before the end of the day."),
                 ]),
            dict(id="money", chapter="The money side", kind="compare", heading="The money side",
                 cols=["Item", "What it usually means"],
                 rows=[["Evaluation fee", "Paid per attempt, or monthly"],
                       ["Reset fee", "Paid to start again after a breach"],
                       ["Activation fee", "Some charge one after you pass"],
                       ["Payout split", "Your share of the profit, theirs the rest"],
                       ["Payout schedule", "How often, and how soon, you can withdraw"],
                       ["Payout conditions", "Buffers, minimum days, minimum amounts"]],
                 segs=[
                     dict(rows=0, say="Now the money side. Again, in general terms. Every firm is different."),
                     dict(rows=1, say="The evaluation fee. Some firms charge it once per attempt, others every month "
                                      "until you pass or stop."),
                     dict(rows=2, say="A reset fee lets you start a failed evaluation again."),
                     dict(rows=3, say="Some firms also charge an activation fee after you pass, before the funded stage "
                                      "begins."),
                     dict(rows=4, say="The payout split is how the profit is shared between you and the firm."),
                     dict(rows=5, say="The payout schedule says how often you can withdraw, and how long you must wait "
                                      "before the first payout."),
                     dict(rows=6, say="And payout conditions can include a profit buffer you must keep, a minimum number "
                                      "of days, or a minimum amount. These details decide whether you ever get paid."),
                 ]),
            dict(id="example", chapter="An example rule set", kind="compare", fixed=True,
                 heading="A made-up example rule set", cols=["Rule", "Example value", "In R at $200 risk"],
                 rows=[["Example account size", "$50,000", ""],
                       ["Profit target", "+$3,000", "15R"],
                       ["Daily loss limit", "−$1,000", "5R"],
                       ["Trailing drawdown", "$2,000 from the high", "10R"],
                       ["Consistency", "Best day ≤ 40% of profit", ""]],
                 segs=[
                     dict(rows=0, say="Let's make it concrete with one made-up rule set. These are example numbers only, "
                                      "not any real firm's rules."),
                     dict(rows=1, say="The example account size is fifty thousand dollars."),
                     dict(rows=2, say="The profit target is three thousand dollars. If you risk two hundred dollars per "
                                      "trade, that's fifteen R."),
                     dict(rows=3, say="The daily loss limit is one thousand dollars: five full losses at that size."),
                     dict(rows=4, say="The trailing drawdown is two thousand dollars from the high: only ten full losses "
                                      "of total room."),
                     dict(rows=5, say="And the consistency rule says your best day can be at most forty percent of your "
                                      "total profit."),
                     dict(rows=5, say="Notice the real size of this account. It isn't fifty thousand dollars of room. It's "
                                      "two thousand. That's what your risk must be based on."),
                 ]),
            dict(id="sizing", chapter="Rules change your risk", kind="compare", fixed=True,
                 heading="Risk per trade vs the example rules",
                 cols=["Risk per trade", "Losses to fail", "Losses per day", "R to reach target"],
                 rows=[["$500 (1% of $50,000)", "4", "2", "6R"], ["$250", "8", "4", "12R"],
                       ["$200", "10", "5", "15R"], ["$100", "20", "10", "30R"]],
                 segs=[
                     dict(rows=0, say="Here's how the example rules change your risk per trade. Example numbers only."),
                     dict(rows=1, say="If you risk one percent of the fifty thousand dollar account, that's five hundred "
                                      "dollars. Just four losses in a row end the evaluation, and two losses end your day."),
                     dict(rows=2, say="At two hundred and fifty dollars, eight losses in a row would fail you."),
                     dict(rows=3, say="At two hundred dollars, ten losses. But now you need fifteen R of profit to pass."),
                     dict(rows=4, say="At one hundred dollars, you could survive twenty losses, but you'd need thirty R."),
                     dict(rows=4, say="That's the trade-off. Bigger risk reaches the target faster, but fails far more "
                                      "often. In the risk of ruin lesson, you saw how quickly ten losses in a row can "
                                      "happen. Size from the drawdown, not from the account size."),
                 ]),
            dict(id="floor", chapter="The race to the floor", kind="pattern", style="line", noise=0.005,
                 heading="Example: target vs trailing floor",
                 path=[[0, 0.35], [6, 0.50], [9, 0.44], [14, 0.62], [18, 0.50], [22, 0.64], [27, 0.80], [28, 0.79]],
                 marks=[dict(kind="hline", y=0.35, label="START $50,000", color="muted", dashed=True, phase=1),
                        dict(kind="hline", y=0.80, label="TARGET $53,000", color="target", dashed=True, phase=1),
                        dict(kind="seg", x0=0, y0=0.05, x1=6, y1=0.20, color="stop", phase=2),
                        dict(kind="text", x=3, y=0.00, text="FLOOR $48,000", color="stop", size=20, phase=2),
                        dict(kind="seg", x0=6, y0=0.20, x1=11, y1=0.20, color="stop", phase=3),
                        dict(kind="seg", x0=11, y0=0.20, x1=14, y1=0.32, color="stop", phase=3),
                        dict(kind="seg", x0=14, y0=0.32, x1=21.4, y1=0.32, color="stop", phase=3),
                        dict(kind="seg", x0=21.4, y0=0.32, x1=27, y1=0.50, color="stop", phase=5),
                        dict(kind="measure", x=18, y0=0.32, y1=0.50, label="$1,200", color="stop", phase=4)],
                 segs=[
                     dict(upto=1, phase=1,
                          say="Here's an illustrative example with the same made-up rules. The account starts at fifty "
                              "thousand, and the target is fifty three thousand."),
                     dict(upto=7, phase=2,
                          say="The floor starts two thousand below, at forty eight thousand. As the account rises to "
                              "fifty one thousand, the floor follows it up to forty nine thousand."),
                     dict(upto=15, phase=3,
                          say="After a small dip, the account makes a new high at fifty one thousand eight hundred. The "
                              "floor rises again, to forty nine thousand eight hundred."),
                     dict(upto=19, phase=4,
                          say="Then a losing stretch takes the account back to fifty one thousand. The room left above "
                              "the floor is now only one thousand two hundred dollars, not two thousand."),
                     dict(upto=29, phase=5,
                          say="Here the trader cut size, stayed calm, and reached the target, while the floor kept "
                              "following each new high. A trailing floor makes the room smaller after every pullback, so "
                              "plan your size for the room you have today. Firms differ here: some stop trailing once "
                              "the floor reaches the starting balance, and some trail open profit too. Read how yours "
                              "works."),
                 ]),
            dict(id="consistency", chapter="Consistency rules", kind="cards", fixed=True,
                 heading="Consistency rules (example)", segs=[
                     dict(say="Consistency rules surprise many traders. Here's how one could work, with made-up numbers.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="The example rule: your best day can be at most forty percent of your total profit.",
                          show="Example rule: best day ≤ 40% of total profit"),
                     dict(say="You reach the three thousand dollar target, but one day made one thousand five hundred. "
                              "That's fifty percent of your profit.", show="$1,500 ÷ $3,000 = 50%  ✗"),
                     dict(say="To bring that day down to forty percent, your total profit must reach one thousand five "
                              "hundred divided by zero point four: three thousand seven hundred and fifty.",
                          show="Needed: $1,500 ÷ 0.40 = $3,750"),
                     dict(say="So you must keep trading, and keep risking your account, for another seven hundred and "
                              "fifty dollars.", show="Keep trading for another $750"),
                     dict(say="The lesson: steady, similar-sized days work better than one big day. Some firms apply "
                              "these rules to passing, some to payouts, and they measure them differently.",
                          show="Steady days beat one big day"),
                 ]),
            dict(id="payouts", chapter="Payouts and splits", kind="cards", fixed=True,
                 heading="Payouts and splits (example)", segs=[
                     dict(say="Now payouts. Made-up numbers again, not any firm's terms.", show=None),
                     dict(say="Say the example split is eighty percent to you and twenty percent to the firm. On two "
                              "thousand dollars of profit, your share is one thousand six hundred, before any fees.",
                          show="Example: 80% of $2,000 = $1,600"),
                     dict(say="But payout conditions come first. You may need a minimum number of trading days, a "
                              "profit buffer above the floor, or a minimum withdrawal amount.",
                          show="Conditions: days, buffers, minimums"),
                     dict(say="Withdrawing profit can also lower your balance toward the floor, which leaves less room "
                              "for the next losing streak.", show="A payout can shrink your room"),
                     dict(say="And a firm can refuse a payout if it decides a rule was broken. Read exactly what counts "
                              "as a breach.", show="Breaking a rule can cancel a payout"),
                     dict(say="Taxes on payouts depend on where you live. Ask a qualified professional.",
                          show="Taxes: ask a qualified professional"),
                 ]),
            dict(id="feemath", chapter="The honest fee math", kind="compare", fixed=True,
                 heading="The honest fee math (example)", cols=["", "Example", "Result"],
                 rows=[["Fee per attempt", "$100", ""],
                       ["Chance of passing (example)", "20%, or 1 in 5", "About 5 attempts"],
                       ["Average cost per pass", "5 × $100", "About $500"],
                       ["Plus an example activation fee", "$100", "About $600"]],
                 segs=[
                     dict(rows=0, say="Here's some honest math that's rarely shown. These are made-up example numbers."),
                     dict(rows=1, say="Say each attempt costs one hundred dollars."),
                     dict(rows=2, say="And say your chance of passing is twenty percent, one in five. On average, you'd "
                                      "need about five attempts to pass once."),
                     dict(rows=3, say="So the average cost of one pass is about five hundred dollars."),
                     dict(rows=4, say="Add an example activation fee of one hundred, and it's about six hundred, before "
                                      "you've earned a single payout."),
                     dict(rows=4, say="Figures that some firms publish about themselves suggest that most evaluation "
                                      "attempts don't pass. Treat fees as money you're likely to lose, and never pay with "
                                      "money you need."),
                 ]),
            dict(id="read", chapter="Reading a firm's rules", kind="flow", heading="How to read a firm's rules",
                 nodes=[("Source", "Official rules page"), ("Measure", "Balance or equity?"), ("Costs", "Every fee"),
                        ("Payouts", "All conditions"), ("Changes", "Can rules change?")],
                 segs=[
                     dict(upto=0, say="Here's how to read any firm's rules. First, read the official rules page and the "
                                      "agreement itself, not a video, a review or a summary."),
                     dict(upto=1, say="Second, check how each limit is measured. From your balance or your live equity? "
                                      "At the end of the day, or during it? Do open trades count?"),
                     dict(upto=2, say="Third, list every cost: evaluation, monthly, reset, activation, data and platform "
                                      "fees."),
                     dict(upto=3, say="Fourth, read every payout condition, and what counts as breaking a rule."),
                     dict(upto=4, say="And fifth, check whether the firm can change its rules during your evaluation. "
                                      "Rules change often across the industry."),
                     dict(upto=4, note="Save a dated copy of the rules you signed up under.",
                          say="Save a dated copy of the rules on the day you sign up, and ask the firm in writing about "
                              "anything unclear."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes that end most evaluations.", show=None),
                dict(say="One: sizing from the account size instead of the drawdown room.",
                     show="1. Sizing from the account, not the room"),
                dict(say="Two: rushing to the target in the first few days with big size.",
                     show="2. Rushing the target with big size"),
                dict(say="Three: forgetting that a trailing floor moves up after new highs.",
                     show="3. Forgetting the floor moved up"),
                dict(say="Four: one huge day that breaks the consistency rule.", show="4. One huge day"),
                dict(say="Five: buying reset after reset to win the fee back. That's revenge trading, with a credit "
                         "card.", show="5. Reset after reset"),
                dict(say="And six: never reading the full rules, and finding out about one only after breaking it.",
                     show="6. Not reading the full rules"),
            ]),
            dict(id="plan", chapter="Your evaluation plan", kind="flow", fixed=True,
                 heading="An example evaluation plan",
                 nodes=[("Room", "Drawdown in $"), ("Risk", "About 1/10 of it"), ("Day stop", "Inside their limit"),
                        ("Steady", "Similar days"), ("Review", "Every week")],
                 segs=[
                     dict(upto=0, say="Here's an example plan, not advice. First, write down your real room: the "
                                      "drawdown in dollars, not the account size."),
                     dict(upto=1, say="Second, risk a small part of that room per trade, for example one tenth, so ten "
                                      "losses in a row are needed to fail."),
                     dict(upto=2, say="Third, set your own daily stop well inside the firm's daily limit, as you learned "
                                      "in the loss limits lesson."),
                     dict(upto=3, say="Fourth, aim for steady, similar-sized days, which also helps with consistency "
                                      "rules."),
                     dict(upto=4, say="And fifth, review your journal every week. If the room keeps shrinking, cut your "
                                      "size before the floor makes the choice for you."),
                     dict(upto=4, note="Your real account size = your drawdown room.",
                          say="An evaluation doesn't change what good risk management is. It just makes the limits "
                              "strict, visible and expensive to break."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Example: $2,000 trailing drawdown, $250 risk per trade. Losses in a row to fail?",
                          options=["4", "8", "20"], answer=1, tag="ROOM IN R"),
                     dict(text="Example rule: best day ≤ 40% of profit. Best day $1,200. Minimum total profit?",
                          options=["$1,680", "$3,000", "$4,800"], answer=1, tag="CONSISTENCY"),
                     dict(text="Example: $150 per attempt, a 1 in 4 chance to pass. Average cost per pass?",
                          options=["$150", "$375", "$600"], answer=2, tag="FEE MATH"),
                 ],
                 segs=(_q(0, "Quiz time. Question one, with example numbers. You have a two thousand dollar trailing "
                             "drawdown and risk two hundred and fifty dollars per trade. How many full losses in a row "
                             "would fail you? A, four. B, eight. Or C, twenty.",
                          "The answer is B, eight.",
                          "Two thousand divided by two hundred and fifty is eight. That's not much room, so many "
                          "traders size smaller.") +
                       _q(1, "Question two. An example rule says your best day can be at most forty percent of your total "
                             "profit. Your best day made one thousand two hundred dollars. What's the minimum total "
                             "profit? A, one thousand six hundred and eighty. B, three thousand. Or C, four thousand "
                             "eight hundred.",
                          "The answer is B, three thousand dollars.",
                          "One thousand two hundred divided by zero point four is three thousand. Then the best day is "
                          "exactly forty percent of the total.") +
                       _q(2, "Question three. Example numbers: each attempt costs one hundred and fifty dollars, and your "
                             "chance of passing is one in four. What's the average cost per pass? A, one hundred and "
                             "fifty. B, three hundred and seventy five. Or C, six hundred.",
                          "The answer is C, six hundred dollars.",
                          "With a one in four chance, you'd need about four attempts on average. Four times one hundred "
                          "and fifty is six hundred dollars.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="An evaluation is a paid rules test, usually on a simulated account, under a contract with the "
                         "firm.", show="A paid rules test under a contract"),
                dict(say="The common rules are a profit target, a daily loss limit, a maximum or trailing drawdown, "
                         "minimum days and consistency rules.", show="Target, daily limit, drawdown, days, consistency"),
                dict(say="Your real room is the drawdown, not the account size. Size your risk from it.",
                     show="Size from the drawdown room"),
                dict(say="Fees, activation, payout conditions and splits decide whether it's worth it at all.",
                     show="Fees and payout terms decide the value"),
                dict(say="Rules differ by firm and change often, and many traders fail. Read the current rules, every "
                         "time.", show="Read the current rules, every time"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll talk about when to stop trading: for the day, for a while, or "
                         "for good, and how to make that decision calmly.", show="Next: When to Stop Trading"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ---- END OF LESSONS
}
