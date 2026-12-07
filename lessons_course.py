"""
lessons_course.py - the ShinobiMaster Trading Academy course lessons (long videos), as data.

Every lesson has a course code from ShinobiMaster_Course_Plan.xlsx:
  A-xx  Start Here / theory track       (posts Mon, Wed, Fri at 3 PM)
  B-xx  Price action & strategies track (posts Tue, Thu, Sat)
  C-xx  Risk & psychology track         (posts Sun)
make_long.py posts the next unposted lesson of today's track (see TRACK_BY_DAY there).

Scene kinds are described at the top of LESSONS in make_long.py (cards, chart, compare, flow, risk, quiz).
Quiz scenes are "fixed": the free AI never rewrites them, so answers can't change.
"""

START_HERE = "Start Here: Trading From Zero"
PRICE_ACTION = "Price Action Masterclass"
RISK = "Risk & Trading Psychology"


def _q(i, ask, answer, explain):
    """The four quiz segments for one question."""
    return [dict(q=i, stage="ask", say=ask), dict(q=i, stage="think", say=""),
            dict(q=i, stage="answer", say=answer), dict(q=i, stage="explain", say=explain)]


COURSE_LESSONS = {
    # ------------------------------------------------------------------ A-01  (topics 001, 017)
    "a01_trading_vs_investing": dict(
        code="A-01", track="A", topics=[1, 17], playlist=START_HERE,
        title="Trading vs Investing",
        titles=["Trading vs Investing Explained for Complete Beginners",
                "Trading vs Investing: What's the Difference, and Who Moves the Market?",
                "Start Here: Trading vs Investing (Beginner Lesson 1)"],
        thumb=("TRADING", "VS INVESTING", "START HERE"), thumb_tag="BEGINNER LESSON 1",
        thumb_setup="structure", thumb_circle=False, panel_tag="START HERE\nlesson 1",
        level="Start Here - lesson 1", seo_setup=None,
        extra_tags=["trading vs investing", "trading for beginners", "investing for beginners",
                    "how the stock market works", "market participants", "what is trading",
                    "learn trading from zero", "beginner trading course"],
        hashtags=["#tradingforbeginners", "#investing", "#learntotrade", "#starthere"],
        summary=("Lesson 1 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn the "
                 "difference between trading and investing, what a market really is, how a single trade "
                 "happens from start to finish, and who else is buying and selling: retail traders, "
                 "institutions, market makers, hedgers, speculators and algorithms."),
        objectives=["What trading and investing mean, side by side",
                    "What a market is, and why price moves",
                    "How one trade happens, from your click to the chart",
                    "The six main groups of market participants",
                    "Why the big players matter to a small trader",
                    "Questions to help you choose your path, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="structure", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART", say="Welcome to Start Here, the very first lesson of the ShinobiMaster Trading "
                                       "Academy. If you have never placed a trade before, you're in the right place."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART", say="Look at this example chart. Price goes down for a while, then turns and "
                                       "starts climbing. Charts like this are just prices drawn over time."),
                     dict(phase=4, ops=0, label="AN EXAMPLE PRICE CHART", say="Some people only care about where a chart like this ends up years from now. "
                                       "Other people try to catch each swing along the way."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART", say="The first group are investors. The second group are traders. It's the same "
                                       "market, but they are doing very different jobs."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART", say="In this lesson you'll learn the difference between the two, who else is "
                                       "buying and selling in the market, and why that matters for you. No "
                                       "experience needed. We start from zero."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what trading and investing actually mean, side by side.",
                     show="Trading vs investing, side by side"),
                dict(say="Second, what a market really is, and why prices move up and down.",
                     show="What a market is, and why price moves"),
                dict(say="Third, how one single trade happens, from the moment you click buy to the price you "
                         "see on the chart.", show="How one trade happens"),
                dict(say="Then we'll meet the other people and firms in the market, and see why each of them "
                         "trades.", show="Who else is in the market"),
                dict(say="We'll talk about why the big players matter to a small trader like you.",
                     show="Why the big players matter to you"),
                dict(say="And finally, some honest questions to help you choose your path, and a short quiz.",
                     show="Which path fits you, plus a quiz"),
            ]),
            dict(id="define", chapter="Two ways to use the market", kind="cards",
                 heading="Two ways to use the market", segs=[
                     dict(say="Let's start with two simple definitions.", show=None),
                     dict(say="Investing means buying something you expect to grow in value over many years, and "
                              "mostly holding on through the ups and downs.",
                          show="INVESTING: buy and hold for years"),
                     dict(say="An investor might buy shares of companies they believe in, or a fund that holds "
                              "hundreds of companies, and then check on it only a few times a year.",
                          show="Checks in a few times a year"),
                     dict(say="Trading means buying and selling much more often, trying to profit from price moves "
                              "that last minutes, days or a few weeks.",
                          show="TRADING: profit from shorter price moves"),
                     dict(say="A trader studies the chart, and before every trade writes down three things: where "
                              "to get in, where to take profit, and where to get out if they're wrong.",
                          show="Plans entry, target and stop on every trade"),
                     dict(say="There's one more big difference. Traders can also try to profit when price falls, "
                              "by selling first and buying back later. That's called going short, and we'll "
                              "cover it properly later in the course.",
                          show="Traders can go long OR short"),
                     dict(say="Neither path is better than the other. They are different tools for different "
                              "jobs, and many people use both.", show="Different tools, different jobs"),
                 ]),
            dict(id="compare", chapter="Side by side", kind="compare", heading="Investing vs trading",
                 cols=["", "Investing", "Trading"],
                 rows=[["Holding time", "Months to years", "Minutes to weeks"],
                       ["Goal", "Long-term growth", "Profit from shorter moves"],
                       ["Main tools", "Business and economic research", "Charts, levels and a trade plan"],
                       ["Time needed", "A few hours a month", "Daily focus and practice"],
                       ["Direction", "Mostly buy and hold", "Long or short"],
                       ["Biggest risk", "Panic-selling in a crash", "Big losses from poor risk control"]],
                 segs=[
                     dict(rows=0, say="Here's the same idea as a table, so you can compare the two side by side."),
                     dict(rows=1, say="Holding time. Investors usually hold for months or years. Traders hold for "
                                      "minutes, days, or a few weeks."),
                     dict(rows=2, say="The goal. Investors want their money to grow slowly over the long run. "
                                      "Traders try to profit from shorter moves, again and again."),
                     dict(rows=3, say="The tools. Investors mostly study the business and the economy. Traders "
                                      "mostly study the chart: price, key levels, and a written plan for each trade."),
                     dict(rows=4, say="Time. A long-term investor might spend a few hours a month on it. Trading "
                                      "needs daily focus, and a lot of practice before using real money."),
                     dict(rows=5, say="Direction. Most investors simply buy and hold. Traders can buy to go long, "
                                      "or sell to go short."),
                     dict(rows=6, say="And the biggest risk. For investors, it's often selling in a panic when "
                                      "prices crash. For traders, it's taking losses that are far too big, because "
                                      "there was no risk plan."),
                     dict(rows=6, say="Plenty of people do both: a long-term investment account, plus a small, "
                                      "separate account where they learn to trade."),
                 ]),
            dict(id="example", chapter="One stock, two people", kind="cards", heading="One stock, two people",
                 segs=[
                     dict(say="Let's make this concrete with an example. Two people look at the same company's "
                              "stock on the same day.", show=None),
                     dict(say="The investor reads about the business. They like its products and its growth, so "
                              "they buy some shares and plan to hold them for ten years or more.",
                          show="Investor: likes the business, holds for years"),
                     dict(say="When the price drops for a few weeks, the investor mostly ignores it. They care about "
                              "where the company will be in ten years, not next Tuesday.",
                          show="A few bad weeks? The investor waits."),
                     dict(say="The trader looks at the chart instead. They see price pulling back to a level where "
                              "it turned up twice before, and they plan a trade with a clear stop and target.",
                          show="Trader: sees a level, plans entry, stop and target"),
                     dict(say="If price breaks through that level, the trader exits with a small, planned loss. The "
                              "idea was wrong, so they're out, often within hours or days.",
                          show="Wrong? The trader exits fast with a small loss"),
                     dict(say="Same stock, same day, two completely different decisions. Both can be reasonable. "
                              "What matters is that each person follows their own plan.",
                          show="Same stock, different plans. Both can be reasonable."),
                 ]),
            dict(id="market", chapter="What is a market?", kind="cards", heading="What is a market?", segs=[
                dict(say="Now, what is a market, really?", show=None),
                dict(say="A market is simply a place where buyers and sellers meet and agree on a price. Today, "
                         "almost all of it happens on computers.",
                     show="A market = buyers and sellers agreeing on a price"),
                dict(say="Every trade has two sides. When you buy, someone else is selling to you at that exact "
                         "moment. When you sell, someone is buying from you.",
                     show="Every trade has a buyer AND a seller"),
                dict(say="Price moves when one side is more eager than the other. If buyers are more eager, they "
                         "keep offering to pay a little more, and price rises.",
                     show="More eager buyers  →  price goes up"),
                dict(say="If sellers are more eager, they keep accepting a little less, and price falls.",
                     show="More eager sellers  →  price goes down"),
                dict(say="That's all a price chart is: a record of this tug of war between buyers and sellers, "
                         "drawn over time.", show="A chart = the record of that tug of war"),
            ]),
            dict(id="flow", chapter="How a trade happens", kind="flow", heading="How one trade happens",
                 nodes=[("You", "Click buy or sell"), ("Broker", "Sends your order"),
                        ("Exchange", "Matches buy and sell orders"), ("The other side", "A seller meets your buy"),
                        ("Price", "The trade shows on the chart")],
                 segs=[
                     dict(upto=0, say="Let's follow one trade from start to finish. It begins with you, clicking "
                                      "buy in your trading app."),
                     dict(upto=1, say="Your order goes to your broker. A broker is the company that gives you "
                                      "access to the market and looks after your account."),
                     dict(upto=2, say="The broker sends your order on to an exchange or another trading venue. Its "
                                      "computers match buy orders with sell orders."),
                     dict(upto=3, say="Your buy order is matched with someone's sell order. You never see who they "
                                      "are. It might be another person, a big fund, or a computer program."),
                     dict(upto=4, say="Once the match happens, the trade is done, and that price appears on the "
                                      "chart for everyone to see."),
                     dict(upto=4, note="Usually all of this takes less than a second.",
                          say="All of this usually takes less than a second. We'll learn more about brokers, "
                              "exchanges and the different order types in later lessons."),
                 ]),
            dict(id="players", chapter="Who is in the market", kind="compare", heading="Who is in the market",
                 cols=["", "Who they are", "Why they trade"],
                 rows=[["Retail traders", "Individuals like you", "Personal profit"],
                       ["Institutions", "Funds, banks, pensions", "Manage huge amounts of money"],
                       ["Market makers", "Firms quoting prices all day", "Earn the gap between buy and sell prices"],
                       ["Hedgers", "Farmers, airlines, producers", "Protect against price changes"],
                       ["Speculators", "Traders of every size", "Profit from price moves"],
                       ["Algorithms", "Computer programs", "Follow coded rules, very fast"]],
                 segs=[
                     dict(rows=0, say="Now let's meet the others in the market, because you're never trading alone."),
                     dict(rows=1, say="Retail traders are individuals trading their own money, like you. There are "
                                      "millions of them, but each one is small."),
                     dict(rows=2, say="Institutions are the giants: investment funds, banks, pension funds and "
                                      "insurance companies. They manage enormous amounts of money, and their "
                                      "orders can move price."),
                     dict(rows=3, say="Market makers are firms that offer to buy and to sell all day long. They earn "
                                      "the small gap between the buying price and the selling price, and they help "
                                      "keep the market running smoothly."),
                     dict(rows=4, say="Hedgers trade to protect themselves. A farmer might lock in a price for next "
                                      "year's crop. An airline might lock in a price for its fuel. They aren't "
                                      "making a bet. They're buying a kind of insurance."),
                     dict(rows=5, say="Speculators trade simply to profit from price moves. Most traders, big or "
                                      "small, are speculators."),
                     dict(rows=6, say="And algorithms are computer programs that trade by fixed rules, often in a "
                                      "split second. In many markets, a large share of the daily trading now comes "
                                      "from them."),
                 ]),
            dict(id="matters", chapter="Why it matters to you", kind="cards", heading="Why it matters to you",
                 segs=[
                     dict(say="So why should a beginner care about any of this?", show=None),
                     dict(say="Because big players leave footprints. When a large fund buys, it often has to buy in "
                              "pieces over time, and that steady pressure can push price in one direction for a "
                              "while.", show="Big buyers and sellers leave footprints"),
                     dict(say="Those footprints are exactly what traders look for on a chart: strong moves, and "
                              "levels where price keeps turning around.",
                          show="Traders look for strong moves and key levels"),
                     dict(say="You can't push the market around yourself. You're far too small. But you can learn "
                              "to spot where the big money is probably acting, and trade in the same direction.",
                          show="You can't move price. You can follow the flow."),
                     dict(say="Being small even has an advantage. You can get in and out of a trade in seconds. A "
                              "giant fund can't.", show="Small size = you can move fast"),
                     dict(say="But it also means the trader on the other side of your order is often a "
                              "professional. That's why a plan and strict risk rules matter so much, right from "
                              "day one.", show="The other side is often a professional"),
                 ]),
            dict(id="choose", chapter="Which path fits you", kind="cards", heading="Which path fits you?", segs=[
                dict(say="Here are some honest questions to help you choose your path.", show=None),
                dict(say="How much time do you have? If you can't focus on the market regularly, long-term "
                         "investing may suit you better than active trading.",
                     show="Time: can you focus on the market regularly?"),
                dict(say="How do you handle losses? Every trader loses on some trades. If one small, planned loss "
                         "would ruin your whole day, start slowly.",
                     show="Losses: can you accept small, planned losses?"),
                dict(say="What's your goal? Building wealth slowly over decades, or learning a skill that you "
                         "practice every single week?", show="Goal: slow growth, or an active skill?"),
                dict(say="Will you practice first? Trading takes months of practice on past charts or on a demo "
                         "account before it makes sense to risk real money.",
                     show="Practice first, on past charts or a demo account"),
                dict(say="If you're not sure yet, that's completely normal. Keep going with this course. By the end "
                         "of the beginner section, you'll know much more about which path suits you.",
                     show="Not sure yet? That's normal."),
            ]),
            dict(id="myths", chapter="Beginner myths", kind="cards", heading="Beginner myths", segs=[
                dict(say="Let's clear up a few myths that trip up almost every beginner.", show=None),
                dict(say="Myth one: trading is a quick way to get rich. In reality, it's a skill, and like any "
                         "skill it takes months or years of practice to learn.",
                     show="✗  Trading is a quick way to get rich"),
                dict(say="Myth two: you need a lot of money to start learning. You don't. You can practice with a "
                         "free demo account that uses pretend money, while you learn the basics.",
                     show="✗  You need lots of money to start learning"),
                dict(say="Myth three: good traders win almost every trade. Even skilled traders lose often. They "
                         "make money because their wins are bigger than their losses.",
                     show="✗  Good traders win almost every trade"),
                dict(say="Myth four: investing is completely safe. It isn't. Prices can fall a long way and stay "
                         "down for years. Every path in the market carries risk.",
                     show="✗  Investing has no risk"),
                dict(say="Keeping these myths out of your head will save you a lot of money and a lot of stress.",
                     show="Clear thinking saves money and stress"),
            ]),
            dict(id="truth", chapter="The honest truth", kind="cards", heading="The honest truth", segs=[
                dict(say="Before we go on, an honest word about trading.", show=None),
                dict(say="Many beginners lose money in their first months. Usually it isn't because they picked "
                         "the wrong strategy. It's because they risked too much on each trade, or traded with no "
                         "plan at all.", show="Most early losses come from risking too much"),
                dict(say="That's why this course teaches risk before strategies, and why our lessons show the "
                         "losing trades too, not only the winners.", show="Risk first. Losing trades shown honestly."),
                dict(say="Treat your first months as school. Practice with a demo account, keep notes on every "
                         "trade, and only ever use money you can truly afford to lose.",
                     show="Practice first. Only risk money you can afford to lose."),
                dict(say="And remember, nothing in this course is financial advice. It's education, so that you "
                         "can make your own informed decisions.", show="Education, not financial advice"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Who usually holds a position for many years?",
                          options=["A day trader", "An investor", "A market maker"], answer=1, tag="WHO HOLDS LONGEST?"),
                     dict(text="Why does price go up?",
                          options=["Buyers are more eager than sellers", "The exchange decides the price",
                                   "It happens at random"], answer=0, tag="WHAT MOVES PRICE?"),
                     dict(text="A farmer locks in a price for next year's crop. What kind of participant is that?",
                          options=["A speculator", "A market maker", "A hedger"], answer=2, tag="WHO IS IT?"),
                 ],
                 segs=(_q(0, "Time for a quick quiz. Question one. Who usually holds a position for many years? "
                             "A, a day trader. B, an investor. Or C, a market maker.",
                          "The answer is B, an investor.",
                          "Investors buy and hold for months or years. Day traders close their trades within the "
                          "day, and market makers buy and sell all day long.") +
                       _q(1, "Question two. Why does price go up? A, buyers are more eager than sellers. B, the "
                             "exchange decides the price. Or C, it happens at random.",
                          "The answer is A.",
                          "When buyers are more eager, they keep paying a little more, and price rises. The exchange "
                          "only matches orders. It doesn't choose the price.") +
                       _q(2, "Question three. A farmer locks in a price for next year's crop. What kind of "
                             "participant is that? A, a speculator. B, a market maker. Or C, a hedger.",
                          "The answer is C, a hedger.",
                          "The farmer isn't trying to profit from the price move. They're protecting their income "
                          "from a fall in prices, which is exactly what hedging means.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap what you learned today.", show=None),
                dict(say="Investors buy and hold for years, aiming for long-term growth.",
                     show="Investors: buy and hold for years"),
                dict(say="Traders try to profit from shorter moves, and they can trade long or short.",
                     show="Traders: shorter moves, long or short"),
                dict(say="Price moves when buyers or sellers are more eager than the other side.",
                     show="Price = a tug of war between buyers and sellers"),
                dict(say="The market is full of different players: retail traders, institutions, market makers, "
                         "hedgers, speculators and algorithms.", show="Many players, many reasons to trade"),
                dict(say="Big players leave footprints you can learn to read, and strict risk rules protect you "
                         "from the professionals on the other side.", show="Read the footprints, protect your risk"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at what you can actually trade, starting with "
                         "stocks, ETFs and bonds.", show="Next: Stocks, ETFs and Bonds"),
                dict(say="Every lesson in this beginner series is in the Start Here playlist, in order, so you can "
                         "follow along one step at a time.", show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and I'll see you in the next lesson.", show="See you in lesson 2"),
            ]),
        ]),
    # ------------------------------------------------------------------ B-01  (topics 207, 208, 219)
    "b01_support_resistance": dict(
        code="B-01", track="B", topics=[207, 208, 219], playlist=PRICE_ACTION,
        title="Support and Resistance",
        titles=["Support and Resistance Explained: The Levels Every Trader Watches",
                "How to Draw Support and Resistance (Full Beginner Lesson)",
                "Support and Resistance for Beginners: Strong vs Weak Levels"],
        thumb=("SUPPORT", "& RESISTANCE", "EXPLAINED"), thumb_tag="FULL LESSON",
        thumb_setup="sr_bounce", panel_tag="PRICE ACTION\nlesson 1",
        level="Price Action Masterclass - lesson 1", seo_setup="sr_bounce",
        extra_tags=["support and resistance", "how to draw support and resistance", "support and resistance "
                    "trading", "range boundaries", "key levels trading", "price action for beginners"],
        hashtags=["#supportandresistance", "#priceaction", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 1 of the Price Action Masterclass. Learn what support and resistance are, why price "
                 "keeps reacting at the same levels, how range boundaries work, how to draw levels as zones, "
                 "how to tell a strong level from a weak one, and when levels stop working. Includes a bullish "
                 "and a bearish example, common mistakes and a practice quiz."),
        objectives=["What support, resistance and range boundaries are",
                    "Why price keeps reacting at the same levels",
                    "A support example and a resistance example",
                    "How to draw levels as zones, step by step",
                    "Strong levels vs weak levels",
                    "When levels stop working, common mistakes and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, say="Have you ever noticed price stopping at the same place again and again, as "
                                       "if it hit an invisible floor?"),
                     dict(phase=2, say="That floor has a name. It's called support. And its opposite, the invisible "
                                       "ceiling, is called resistance."),
                     dict(phase=3, say="These levels are the foundation of almost every price action strategy, "
                                       "including every setup on this channel."),
                     dict(phase=5, say="In this lesson you'll learn what support and resistance are, why they work, "
                                       "how to draw them, and how to tell a strong level from a weak one."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the key words: support, resistance and range boundaries.",
                     show="Key terms: support, resistance, range"),
                dict(say="Second, why price keeps reacting at the same levels. Once you understand the why, the "
                         "levels make much more sense.", show="Why levels work"),
                dict(say="Then a support example and a resistance example, candle by candle.",
                     show="A support and a resistance example"),
                dict(say="After that, how to draw levels step by step, and how to judge whether a level is strong "
                         "or weak.", show="How to draw levels, strong vs weak"),
                dict(say="And finally, when levels stop working, the most common mistakes, and a quick quiz.",
                     show="When levels fail, mistakes, and a quiz"),
            ]),
            dict(id="terms", chapter="Key terms", kind="cards", heading="Key terms", segs=[
                dict(say="Let's start with the words.", show=None),
                dict(say="Support is a price area where falling prices tend to stop and turn back up. Buyers have "
                         "stepped in there before.", show="SUPPORT: a floor where buyers stepped in"),
                dict(say="Resistance is a price area where rising prices tend to stop and turn back down. Sellers "
                         "have stepped in there before.", show="RESISTANCE: a ceiling where sellers stepped in"),
                dict(say="Each time price comes back to a level and reacts, we call it a touch, or a test.",
                     show="TOUCH or TEST: price comes back and reacts"),
                dict(say="When price bounces between a clear support below and a clear resistance above, it's in "
                         "a range. The top and bottom of that range are called the range boundaries.",
                     show="RANGE: price trapped between support and resistance"),
                dict(say="And one important idea: a level is really a zone, not a perfect thin line. Price often "
                         "turns a little above or a little below it.", show="A level is a ZONE, not a thin line"),
            ]),
            dict(id="why", chapter="Why levels work", kind="cards", heading="Why levels work", segs=[
                dict(say="So why would price care about a price it visited days or weeks ago? There are a few "
                         "reasons.", show=None),
                dict(say="Memory. Traders who missed the last bounce at support are often waiting to buy if price "
                         "returns there.", show="Memory: traders who missed it wait to buy"),
                dict(say="Regret. Traders who bought at resistance and watched price fall may sell to get out at "
                         "break even when price comes back up.", show="Regret: trapped buyers sell at break even"),
                dict(say="Waiting orders. Many traders leave buy orders, sell orders and stop losses near obvious "
                         "levels, so a lot of orders pile up in the same place.",
                     show="Waiting orders pile up at obvious levels"),
                dict(say="Round numbers. Prices like one hundred or fifteen thousand often act as levels, simply "
                         "because people like round numbers.", show="Round numbers attract orders"),
                dict(say="And because so many traders watch the same levels, the levels tend to matter. It works "
                         "partly because everyone believes it works.", show="Everyone watches them, so they matter"),
            ]),
            dict(id="where", chapter="Where levels come from", kind="cards", heading="Where levels come from",
                 segs=[
                     dict(say="Where do you actually find these levels? Here are the most common places.", show=None),
                     dict(say="Previous swing highs and swing lows. The last place price turned around is the first "
                              "place to look.", show="Previous swing highs and lows"),
                     dict(say="The edges of a range, where price has bounced back and forth several times.",
                          show="The top and bottom of a range"),
                     dict(say="Round numbers, like one hundred, or an index at twenty thousand.",
                          show="Round numbers"),
                     dict(say="Yesterday's high and low. Day traders watch these very closely, and we'll cover them "
                              "in their own lesson.", show="The previous day's high and low"),
                     dict(say="And old breakout levels. A level that broke recently often gets tested again from "
                              "the other side.", show="Old breakout levels"),
                     dict(say="When two or more of these line up at the same price, the level usually matters even "
                              "more.", show="Two reasons at one price = a stronger level"),
                 ]),
            dict(id="support", chapter="Support in action", kind="chart", setup="sr_bounce", dir="bull",
                 panel=["Support level", "Rejection close", "Retrace", "Entry", "Stop + 1:1 target"], segs=[
                     dict(phase=1, say="Here's support in action. This is an illustrative example chart, not a "
                                       "real trade."),
                     dict(phase=1, say="Price falls and stops at this level, then bounces. That's the first touch. "
                                       "Price climbs, then falls back to the same area."),
                     dict(phase=2, say="Look at this candle. Its wick dips into support, but buyers push price back "
                                       "up and it closes well above the level. That's a rejection: sellers tried, "
                                       "and buyers won."),
                     dict(phase=3, say="The next candle pulls back a little. That's normal. Price rarely goes "
                                       "straight up."),
                     dict(phase=4, say="On this channel we trade this exact pattern as the two-candle bounce. The "
                                       "entry comes when price breaks above the rejection candle's high."),
                     dict(phase=5, say="The stop goes just below the pullback, so if support fails, the loss is "
                                       "small. The first target is the same distance above the entry."),
                     dict(phase=6, say="In this example price follows through. For now, the main lesson is simple. "
                                       "Support held, because buyers kept defending that level."),
                 ]),
            dict(id="resistance", chapter="Resistance in action", kind="chart", setup="sr_bounce", dir="bear",
                 panel=["Resistance level", "Rejection close", "Retrace", "Entry", "Stop + 1:1 target"], segs=[
                     dict(phase=1, say="Now the opposite: resistance. Everything is simply flipped upside down."),
                     dict(phase=1, say="Price rises and stops at this level, then drops. Later it climbs back to "
                                       "the same area."),
                     dict(phase=2, say="This candle's wick pokes up into resistance, but sellers push it back down, "
                                       "and it closes well below the level. Buyers tried, and sellers won."),
                     dict(phase=3, say="A small bounce follows."),
                     dict(phase=4, say="The short entry comes when price breaks below the rejection candle's low."),
                     dict(phase=5, say="The stop goes just above the bounce, and the first target is the same "
                                       "distance below the entry."),
                     dict(phase=6, say="Resistance held, because sellers kept defending that ceiling."),
                 ]),
            dict(id="range", chapter="Range boundaries", kind="chart", setup="breakout_retest", dir="bull",
                 panel=["Range high = resistance", "Range low = support", "A boundary breaks",
                        "Old ceiling, new floor"], segs=[
                     dict(phase=1, step=0, label="RANGE BOUNDARIES",
                          say="Support and resistance often come in pairs. When price bounces between a floor and "
                              "a ceiling, it's in a range."),
                     dict(phase=1, step=1, label="RANGE BOUNDARIES",
                          say="The range high is resistance. The range low is support. Inside the range, buyers "
                              "and sellers are roughly in balance."),
                     dict(phase=2, step=2, label="A BOUNDARY BREAKS",
                          say="Ranges don't last forever. Here a strong candle closes above the range high. The "
                              "balance has broken."),
                     dict(phase=3, step=3, label="OLD CEILING, NEW FLOOR",
                          say="Watch what happens next. Price comes back to the old range high, and this time it "
                              "acts as support. The old ceiling has become a new floor."),
                     dict(phase=3, step=3, label="OLD CEILING, NEW FLOOR",
                          say="This flip is the heart of the breakout and retest setup, and it has its own "
                              "lessons later in this course."),
                 ]),
            dict(id="draw", chapter="How to draw levels", kind="cards", heading="How to draw levels", segs=[
                dict(say="Now let's draw levels yourself, step by step.", show=None),
                dict(say="Step one: zoom out. Start on a higher timeframe, like the daily or the four hour chart, "
                         "so you see the big picture first.", show="1. Zoom out to a higher timeframe"),
                dict(say="Step two: look for obvious turning points, places where price clearly reversed more than "
                         "once. If you have to search hard, it's probably not a real level.",
                     show="2. Find obvious turning points"),
                dict(say="Step three: draw a zone, not a thin line. Cover the area where the wicks and the candle "
                         "bodies turned.", show="3. Draw a zone around the wicks and bodies"),
                dict(say="Step four: look for at least two touches. One touch is just a turn. Two or more touches "
                         "make a level.", show="4. Two or more touches make a level"),
                dict(say="Step five: keep it clean. Mark only the few most important levels near the current "
                         "price. Too many lines make every price look important.",
                     show="5. Only a few levels near current price"),
                dict(say="Step six: zoom back in to your trading timeframe, and keep those higher timeframe zones "
                         "on the chart.", show="6. Zoom in, keep the big zones"),
            ]),
            dict(id="strength", chapter="Strong vs weak levels", kind="compare", heading="Strong vs weak levels",
                 cols=["", "Strong level", "Weak level"],
                 rows=[["Touches", "Two or three clean touches", "One touch, or messy"],
                       ["Reaction", "Sharp, fast moves away", "Slow drifting"],
                       ["Timeframe", "Clear on higher timeframes", "Only on a tiny timeframe"],
                       ["Recent", "Recent and still respected", "Old and long forgotten"],
                       ["Retests", "Fresh, not hit over and over", "Hit many times in a row"],
                       ["Clarity", "Obvious at a glance", "Hard to spot"]],
                 segs=[
                     dict(rows=0, say="Not every level is equal. Here's how to judge a level's strength."),
                     dict(rows=1, say="Touches. A strong level has two or three clean touches. A single touch, or "
                                      "a messy area, is weak."),
                     dict(rows=2, say="Reaction. At a strong level, price moves away sharply and fast. If price "
                                      "only drifts slowly, the level isn't very important."),
                     dict(rows=3, say="Timeframe. A level you can see on the daily chart usually matters more than "
                                      "one you can only see on a one minute chart."),
                     dict(rows=4, say="Recency. Recent levels that price still respects are stronger than levels "
                                      "from long ago."),
                     dict(rows=5, say="Retests. Each time price hits a level, some of the waiting orders get used "
                                      "up. A level that's hit again and again in a row is often getting weaker, "
                                      "and may be about to break."),
                     dict(rows=6, say="And clarity. The best levels are obvious at a glance, because then most "
                                      "traders see them too."),
                 ]),
            dict(id="chop", chapter="When levels fail", kind="chart", setup="chop_filter", dir="bull",
                 panel=["Choppy market", "Levels keep failing", "Wait for clean moves"], segs=[
                     dict(phase=1, step=0, say="Levels don't always work. Look at this choppy area."),
                     dict(phase=1, step=0, say="Candles overlap, and wicks poke out in both directions. Price slices "
                                               "through every level you could draw."),
                     dict(phase=2, step=1, say="In chop like this, support and resistance trades keep getting "
                                               "stopped out. The best move is to skip it."),
                     dict(phase=3, step=2, say="Clean moves usually come back later. When price starts moving "
                                               "smoothly again, levels start working again too."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with support and resistance.", show=None),
                dict(say="One: drawing too many lines. If your chart is covered in levels, none of them mean much.",
                     show="1. Too many lines"),
                dict(say="Two: expecting the exact price. Levels are zones. Price can overshoot by a little before "
                         "it turns.", show="2. Expecting the exact price"),
                dict(say="Three: buying the first touch with no confirmation. Wait for a sign, like a rejection "
                         "candle, that buyers are really defending the level.",
                     show="3. Entering with no confirmation"),
                dict(say="Four: fighting the bigger trend. Buying at support inside a strong downtrend is much "
                         "riskier than buying at support in an uptrend.", show="4. Fighting the bigger trend"),
                dict(say="Five: putting the stop right on the level. Waiting stop orders often sit there. Place "
                         "your stop a little beyond the zone instead.", show="5. A stop right on the level"),
                dict(say="And six: moving your lines after the fact so the chart looks perfect. Draw the level "
                         "before price gets there, and stick with it.", show="6. Moving lines to fit the result"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Reading levels is a skill, and skills come from practice. Here's a simple routine you can "
                         "start today, without risking any money.", show=None),
                dict(say="Open a chart of any market you like and scroll back in time, so you can't see what "
                         "happened next.", show="1. Scroll back so you can't see the future"),
                dict(say="Mark the two or three clearest support and resistance zones, using the steps from this "
                         "lesson.", show="2. Mark the 2 or 3 clearest zones"),
                dict(say="Now move the chart forward slowly, one candle at a time, and watch how price reacts when "
                         "it reaches your zones. Many free charting sites have a replay mode for exactly this.",
                     show="3. Move forward one candle at a time"),
                dict(say="Write down what happened. Did the level hold, break, or get ignored? Was it strong or weak "
                         "by the checklist?", show="4. Write down: held, broke, or ignored?"),
                dict(say="Do this for ten or twenty levels, and you'll start to see levels the way experienced "
                         "traders do.", show="5. Repeat 10 to 20 times"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The dashed line marks where price turned up before. What is it called?",
                          options=["Resistance", "Support", "A trend line"], answer=1,
                          chart=dict(setup="sr_bounce", dir="bull", phase=1)),
                     dict(text="Which level is usually the strongest?",
                          options=["Three clean touches on a daily chart", "One touch on a one minute chart",
                                   "A level price drifted through slowly"], answer=0, tag="WHICH IS STRONGEST?"),
                     dict(text="Price is chopping, with wicks poking through the levels both ways. Best action?",
                          options=["Buy every touch", "Sell every touch", "Wait for clean moves"], answer=2,
                          chart=dict(setup="chop_filter", dir="bull", phase=1)),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The dashed line marks where price turned up before. What is "
                             "it called? A, resistance. B, support. Or C, a trend line.",
                          "The answer is B, support.",
                          "Price fell to that area and buyers pushed it back up. A floor where buyers step in is "
                          "support.") +
                       _q(1, "Question two. Which level is usually the strongest? A, three clean touches on a daily "
                             "chart. B, one touch on a one minute chart. Or C, a level price drifted through slowly.",
                          "The answer is A.",
                          "More clean touches, on a higher timeframe, make a level that many traders can see. That "
                          "makes it stronger.") +
                       _q(2, "Question three. Price is chopping, with wicks poking through the levels in both "
                             "directions. What's the best action? A, buy every touch. B, sell every touch. Or C, wait "
                             "for clean moves.",
                          "The answer is C. Wait.",
                          "In chop, levels keep failing in both directions. Skipping it protects your account until "
                          "price moves cleanly again.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Support is a floor where buyers stepped in. Resistance is a ceiling where sellers stepped "
                         "in.", show="Support = floor. Resistance = ceiling."),
                dict(say="A range is price trapped between the two, and its edges are the range boundaries.",
                     show="Range boundaries = the edges of a range"),
                dict(say="Levels work because of memory, regret, waiting orders and round numbers, and because "
                         "everyone watches them.", show="Memory, regret and waiting orders"),
                dict(say="Draw zones, not thin lines. Start on a higher timeframe and keep only the clearest levels.",
                     show="Zones, higher timeframe, only the clearest"),
                dict(say="Strong levels have clean touches and sharp reactions. And in chop, it's fine to sit out.",
                     show="Clean touches, sharp reactions. Skip the chop."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll build on this with supply and demand zones, the "
                         "areas where big moves started.", show="Next: Supply and Demand Zones"),
                dict(say="All the lessons in this series are in the Price Action Masterclass playlist. Practice "
                         "drawing a few levels on past charts before you watch the next one.",
                     show="Practice: draw levels on past charts"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-02  (topics 002, 003, 004)
    "a02_stocks_etfs_bonds": dict(
        code="A-02", track="A", topics=[2, 3, 4], playlist=START_HERE,
        title="Stocks, ETFs and Bonds",
        titles=["Stocks, ETFs and Bonds Explained for Complete Beginners",
                "What Are Stocks, ETFs and Bonds? (Beginner Lesson 2)",
                "Start Here: Stocks vs ETFs vs Bonds, Simply Explained"],
        thumb=("STOCKS,", "ETFs & BONDS", "START HERE"), thumb_tag="BEGINNER LESSON 2",
        thumb_setup="impulse", panel_tag="START HERE\nlesson 2",
        level="Start Here - lesson 2", seo_setup=None,
        extra_tags=["stocks etfs and bonds", "what is a stock", "what is an etf", "what is a bond",
                    "stocks vs etfs", "investing for beginners", "stock market for beginners",
                    "bonds explained", "etf explained"],
        hashtags=["#stocks", "#etf", "#bonds", "#tradingforbeginners"],
        summary=("Lesson 2 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what "
                 "stocks, ETFs and bonds are, how a company's shares reach the stock market, how people make or "
                 "lose money with each one, why bond prices fall when interest rates rise, and how traders use "
                 "all three. Includes a side-by-side comparison and a practice quiz."),
        objectives=["What a stock is, and how shares reach the market",
                    "What an ETF is, and why index ETFs are so popular",
                    "What a bond is, and why bond prices move against interest rates",
                    "Stocks vs ETFs vs bonds, side by side",
                    "How traders use each one",
                    "The main risks of each, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="impulse", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. In lesson one, you learned the difference between "
                              "trading and investing."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Today's question is simple. When people say they're trading or investing, what are "
                              "they actually buying?"),
                     dict(phase=3, candles=6, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="We'll look at three of the most common answers: stocks, ETFs and bonds. You'll learn "
                              "what each one is, how people make or lose money with it, and how traders use it."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, stocks: what a share is, and how a company's shares get to the market.",
                     show="Stocks, and how shares reach the market"),
                dict(say="Second, ETFs: funds that hold many things at once, and trade like a single stock.",
                     show="ETFs, and why index ETFs are popular"),
                dict(say="Third, bonds: what it means to lend money, and why bond prices move against interest "
                         "rates.", show="Bonds, and the interest rate seesaw"),
                dict(say="Then we'll compare all three side by side, see how traders use them, and look at the "
                         "main risks.", show="Side by side, how traders use them, the risks"),
                dict(say="And of course, a short quiz at the end.", show="A short quiz"),
            ]),
            dict(id="stocks", chapter="What is a stock?", kind="cards", heading="What is a stock?", segs=[
                dict(say="Let's start with stocks.", show=None),
                dict(say="A stock, also called a share, is a small piece of ownership in a company. If a company "
                         "has one million shares and you own one, you own one millionth of that company.",
                     show="A SHARE = a small piece of a company"),
                dict(say="Companies sell shares to raise money, for example to build factories, hire people or "
                         "grow into new countries.", show="Companies sell shares to raise money"),
                dict(say="Shareholders can make money in two ways. The share price can rise, and some companies "
                         "also pay part of their profits to shareholders. Those payments are called dividends.",
                     show="Profit from a rising price, and sometimes dividends"),
                dict(say="Dividends are never guaranteed. A company can cut them, or never pay them at all.",
                     show="Dividends are not guaranteed"),
                dict(say="A share's price moves with what people expect from the company in the future: its "
                         "profits, its news, and the economy around it.",
                     show="Price follows expectations about the future"),
                dict(say="And the risk is real. A share price can fall a long way, and if a company fails "
                         "completely, its shares can become worthless.", show="Prices can fall a lot, even to zero"),
            ]),
            dict(id="ipo", chapter="How shares reach the market", kind="flow", heading="How shares reach the market",
                 nodes=[("Company", "Needs money to grow"), ("IPO", "First sale of shares to the public"),
                        ("Exchange", "Shares trade every day"), ("Buyers and sellers", "Trade with each other"),
                        ("Price", "Moves with supply and demand")],
                 segs=[
                     dict(upto=0, say="So how does a company's stock end up on your screen? It starts with a "
                                      "company that wants money to grow."),
                     dict(upto=1, say="The company sells shares to the public for the first time. That first sale "
                                      "is called an initial public offering, or IPO."),
                     dict(upto=2, say="After that, the shares are listed on a stock exchange, like the New York "
                                      "Stock Exchange or Nasdaq, where they can be traded every business day."),
                     dict(upto=3, say="From then on, most trading happens between investors and traders, not with "
                                      "the company. When you buy a share, you're usually buying it from another "
                                      "person or firm."),
                     dict(upto=4, say="And just like we saw in lesson one, the price moves with supply and demand. "
                                      "More eager buyers push it up, more eager sellers push it down."),
                 ]),
            dict(id="etfs", chapter="What is an ETF?", kind="cards", heading="What is an ETF?", segs=[
                dict(say="Next, ETFs.", show=None),
                dict(say="ETF stands for exchange traded fund. It's a fund that holds a basket of many things at "
                         "once, such as dozens or hundreds of stocks, or a group of bonds.",
                     show="ETF = a basket of many assets in one"),
                dict(say="One share of the ETF gives you a small slice of that whole basket. So one purchase can "
                         "spread your money across many companies.", show="One purchase, many companies"),
                dict(say="Many ETFs follow an index. An index is a list that tracks a part of the market. The S&P 500, for example, follows about five hundred large American companies.",
                     show="INDEX ETF: follows a list like the S&P 500"),
                dict(say="ETFs trade on the stock exchange during the day, just like a single stock, so their "
                         "price moves all day long.", show="Trades all day, like a stock"),
                dict(say="Every ETF charges a yearly fee called the expense ratio. It's taken out of the fund "
                         "automatically, so it's easy to forget. Lower is better.",
                     show="EXPENSE RATIO: the yearly fee"),
                dict(say="One warning. Some ETFs are leveraged or inverse, built to move two or three times as "
                         "much as the market, or in the opposite direction. They're complex and risky, and not "
                         "for beginners.", show="⚠  Leveraged and inverse ETFs: not for beginners"),
            ]),
            dict(id="bonds", chapter="What is a bond?", kind="cards", heading="What is a bond?", segs=[
                dict(say="Now bonds.", show=None),
                dict(say="A bond is a loan. When you buy a bond, you are lending money to a government or a "
                         "company.", show="A BOND = a loan you make"),
                dict(say="In return, the borrower usually pays you interest at regular times. That interest "
                         "payment is often called the coupon.", show="COUPON: the regular interest payment"),
                dict(say="On a set date, called the maturity date, the borrower is supposed to pay back the full "
                         "amount of the loan.", show="MATURITY: the date the loan is paid back"),
                dict(say="Governments issue bonds, like United States Treasury bonds. Companies issue corporate "
                         "bonds, which usually pay more because the risk is higher.",
                     show="Government bonds and corporate bonds"),
                dict(say="The biggest risk is that the borrower can't pay. That's called credit risk, or default "
                         "risk.", show="CREDIT RISK: the borrower can't pay"),
            ]),
            dict(id="seesaw", chapter="The interest rate seesaw", kind="flow", heading="The interest rate seesaw",
                 nodes=[("Your bond", "Pays 3% a year"), ("Rates rise", "New bonds pay 5%"),
                        ("Buyers prefer new", "Yours looks worse"), ("Your bond's price", "Falls")],
                 segs=[
                     dict(upto=0, say="There's one rule about bonds that every trader should know. Bond prices "
                                      "and interest rates move in opposite directions. Here's why, with simple "
                                      "example numbers."),
                     dict(upto=0, say="Say you own a bond that pays three percent a year."),
                     dict(upto=1, say="Then interest rates in the economy rise, and brand new bonds now pay five "
                                      "percent."),
                     dict(upto=2, say="If you want to sell your three percent bond, buyers will ask why they "
                                      "should take three percent when they can get five percent elsewhere."),
                     dict(upto=3, say="So to sell it, you have to accept a lower price. When rates go up, the "
                                      "prices of existing bonds go down."),
                     dict(upto=3, note="Rates up = bond prices down. Rates down = bond prices up.",
                          say="And it works the other way too. When rates fall, older bonds that pay more become "
                              "more valuable, and their prices rise."),
                 ]),
            dict(id="words", chapter="Words you'll hear", kind="cards", heading="Words you'll hear", segs=[
                dict(say="Before we compare them, here are a few words you'll hear all the time.", show=None),
                dict(say="A ticker symbol is the short code for a stock or an ETF on the exchange, a few letters "
                         "you type in to find it.", show="TICKER: the short code you search for"),
                dict(say="Market capitalization, or market cap, is the total value of all of a company's shares "
                         "added together. Large cap means a very big company, small cap means a smaller one.",
                     show="MARKET CAP: total value of all the shares"),
                dict(say="A share's price alone doesn't tell you how big a company is. A company with a low share "
                         "price can still be huge, if it has billions of shares.",
                     show="A low share price doesn't mean a small company"),
                dict(say="Yield is the income an investment pays, shown as a percentage of its price. Bonds have "
                         "yields, and so do stocks that pay dividends.", show="YIELD: yearly income as a percentage"),
                dict(say="Your portfolio is simply everything you own in the market, all together.",
                     show="PORTFOLIO: everything you own, together"),
                dict(say="And diversification means spreading your money across many different holdings, so one "
                         "bad result can't sink everything.", show="DIVERSIFICATION: spreading out your money"),
            ]),
            dict(id="compare", chapter="Side by side", kind="compare", heading="Stocks vs ETFs vs bonds",
                 cols=["", "Stock", "ETF", "Bond"],
                 rows=[["You own", "Part of one company", "A basket of many assets", "A loan you made"],
                       ["You earn from", "Price rise, maybe dividends", "Price rise, maybe dividends",
                        "Interest payments"],
                       ["Risk", "Higher", "Spread out", "Usually lower than stocks"],
                       ["Main danger", "The company does badly", "The whole market falls",
                        "Default, or rising rates"],
                       ["Traded", "On stock exchanges", "On stock exchanges", "Mostly through dealers"]],
                 segs=[
                     dict(rows=0, say="Let's put all three side by side."),
                     dict(rows=1, say="What you own. With a stock, part of one company. With an ETF, a slice of a "
                                      "basket of many assets. With a bond, a loan you made."),
                     dict(rows=2, say="How you earn. Stocks and ETFs earn from rising prices, and sometimes "
                                      "dividends. Bonds mainly earn from their interest payments."),
                     dict(rows=3, say="Risk. A single stock is usually the riskiest of the three. An ETF spreads "
                                      "the risk across many holdings. Bonds are usually less risky than stocks, but "
                                      "not risk free."),
                     dict(rows=4, say="The main danger. For a stock, that the company does badly. For an ETF, that "
                                      "the whole market falls, because spreading out doesn't protect you from that. "
                                      "For a bond, that the borrower defaults, or that rising rates push its price "
                                      "down."),
                     dict(rows=5, say="And where they trade. Stocks and ETFs trade on stock exchanges. Most bonds "
                                      "trade through dealers instead, although you can also buy bond ETFs on an "
                                      "exchange."),
                 ]),
            dict(id="example", chapter="Example: $1,000 three ways", kind="cards", fixed=True,
                 heading="Example: $1,000 three ways", segs=[
                     dict(say="Let's make this real with simple example numbers. These are for teaching only, not "
                              "a prediction.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Person one puts one thousand dollars into a single stock. If that stock rises ten "
                              "percent, they have one thousand one hundred dollars. If it falls thirty percent, "
                              "they have seven hundred.", show="One stock: +10% = $1,100.  −30% = $700"),
                     dict(say="Person two puts one thousand dollars into an index ETF holding five hundred "
                              "companies. If one of those companies falls thirty percent, the ETF barely moves, "
                              "because that company is only a small part of the basket.",
                          show="Index ETF: one company −30% barely moves it"),
                     dict(say="But if the whole market falls twenty percent, the ETF falls about twenty percent "
                              "too. Spreading out can't protect you from that.",
                          show="Whole market −20% = ETF about −20%"),
                     dict(say="Person three buys a one thousand dollar bond paying four percent a year. That's "
                              "forty dollars of interest each year, and the one thousand dollars back at "
                              "maturity, as long as the borrower pays.",
                          show="Bond at 4%: $40 a year, $1,000 back at maturity"),
                     dict(say="Three different choices, three very different kinds of risk and reward. None of them "
                              "is right for everyone.", show="Different risk, different reward"),
                 ]),
            dict(id="traders", chapter="How traders use them", kind="cards", heading="How traders use them", segs=[
                dict(say="So how do traders, rather than investors, use these three?", show=None),
                dict(say="Stocks are popular with day traders because many of them move a lot during the day, and "
                         "the big, well known ones are easy to buy and sell quickly.",
                     show="Stocks: movement, and easy to buy and sell"),
                dict(say="Being easy to buy and sell quickly is called liquidity. It's so important that it gets its "
                         "own lesson later in this course.", show="LIQUIDITY: easy to get in and out"),
                dict(say="ETFs that follow big indexes, like the S&P 500 or the Nasdaq-100, are "
                         "some of the most traded products in the world.",
                     show="Big index ETFs are traded heavily"),
                dict(say="Most beginner traders don't trade bonds directly. But they still watch bond yields, "
                         "because when interest rates jump, stock prices often react.",
                     show="Bonds: watched for interest rate moves"),
                dict(say="Many traders, including on this channel, trade futures on these same indexes. Futures are "
                         "a different kind of product, and they have their own lessons coming up.",
                     show="Index futures: coming in a later lesson"),
            ]),
            dict(id="risks", chapter="Risks to know", kind="cards", heading="Risks to know", segs=[
                dict(say="Before the quiz, let's be clear about the risks.", show=None),
                dict(say="Single stocks can fall fifty percent or more, and sometimes they never recover.",
                     show="Single stocks can fall 50% or more"),
                dict(say="Owning only one or two companies means one piece of bad news can hurt a lot. Spreading "
                         "out reduces that risk, but it can't remove the risk of the whole market falling.",
                     show="Spreading out helps, but not against a market crash"),
                dict(say="ETF fees are small, but they're taken every year, and over many years they add up.",
                     show="Small yearly fees add up"),
                dict(say="Bonds can lose value when interest rates rise, and inflation can eat into the interest "
                         "they pay.", show="Bonds: rising rates and inflation"),
                dict(say="Nothing in the market is completely risk free. Understand what you own, and why, before "
                         "you put money into it.", show="Know what you own, and why"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You buy one share of a company. What do you own?",
                          options=["A loan to the company", "A small piece of the company", "A promise of profit"],
                          answer=1, tag="WHAT DO YOU OWN?"),
                     dict(text="What is an index ETF?",
                          options=["A fund holding a basket that follows an index", "A single company's stock",
                                   "A loan to the government"], answer=0, tag="WHAT IS IT?"),
                     dict(text="Interest rates rise. What usually happens to the price of existing bonds?",
                          options=["It goes up", "It stays the same", "It goes down"], answer=2, tag="RATES UP..."),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You buy one share of a company. What do you own? A, a loan to "
                             "the company. B, a small piece of the company. Or C, a promise of profit.",
                          "The answer is B.",
                          "A share is a small piece of ownership. It is not a loan, which would be a bond, and it "
                          "never promises a profit.") +
                       _q(1, "Question two. What is an index ETF? A, a fund holding a basket that follows an index. "
                             "B, a single company's stock. Or C, a loan to the government.",
                          "The answer is A.",
                          "An index ETF holds a basket of assets that follows a list like the S&P 500, "
                          "and it trades on the exchange like a stock.") +
                       _q(2, "Question three. Interest rates rise. What usually happens to the price of existing "
                             "bonds? A, it goes up. B, it stays the same. Or C, it goes down.",
                          "The answer is C. It goes down.",
                          "New bonds now pay more, so older bonds that pay less have to get cheaper to attract a "
                          "buyer. Rates up, bond prices down.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A stock is a small piece of a company. You can profit from a rising price and sometimes "
                         "dividends, but prices can fall a long way.", show="Stock: a piece of a company"),
                dict(say="An ETF is a basket of many assets that trades like one stock. Index ETFs follow a list "
                         "like the S&P 500.", show="ETF: a basket that trades like a stock"),
                dict(say="A bond is a loan that pays interest, and bond prices move opposite to interest rates.",
                     show="Bond: a loan. Rates up, prices down."),
                dict(say="Traders mostly use stocks and index ETFs, and they watch interest rates because the "
                         "whole market reacts to them.", show="Traders watch interest rates"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at three more markets: forex, commodities and "
                         "crypto.", show="Next: Forex, Commodities and Crypto"),
                dict(say="You'll find every beginner lesson, in order, in the Start Here playlist.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson three.", show="See you in lesson 3"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-03  (topics 005, 006, 009)
    "a03_forex_commodities_crypto": dict(
        code="A-03", track="A", topics=[5, 6, 9], playlist=START_HERE,
        title="Forex, Commodities and Crypto",
        titles=["Forex, Commodities and Crypto Explained for Complete Beginners",
                "What Are Forex, Commodities and Crypto? (Beginner Lesson 3)",
                "Start Here: Forex vs Commodities vs Crypto, Simply Explained"],
        thumb=("FOREX,", "GOLD & CRYPTO", "START HERE"), thumb_tag="BEGINNER LESSON 3",
        thumb_setup="flag", panel_tag="START HERE\nlesson 3",
        level="Start Here - lesson 3", seo_setup=None,
        extra_tags=["forex for beginners", "what is forex", "commodities trading for beginners",
                    "what is crypto trading", "forex vs crypto", "how currency pairs work", "what is a pip",
                    "gold and oil trading", "beginner trading course"],
        hashtags=["#forex", "#commodities", "#crypto", "#tradingforbeginners"],
        summary=("Lesson 3 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what "
                 "forex, commodities and cryptocurrency are, how a currency pair and a pip work, what moves "
                 "gold, oil and crops, how crypto differs from every other market, and the main risks of each. "
                 "Includes a side-by-side comparison, example numbers and a practice quiz."),
        objectives=["What forex is, and how a currency pair works",
                    "What a pip is, with example numbers",
                    "What commodities are, and what moves their prices",
                    "What cryptocurrency is, and why it's so volatile",
                    "Forex vs commodities vs crypto, side by side",
                    "The main risks of each, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="flag", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Last time we looked at stocks, ETFs and bonds."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="But a price chart like this one could belong to many other things: a currency, a "
                              "barrel of oil, an ounce of gold, or a cryptocurrency."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Today we'll look at three of those markets: forex, commodities and crypto. You'll "
                              "learn what each one is, what moves its price, and what makes it risky."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, forex: the market for trading one currency against another.",
                     show="Forex, and how a currency pair works"),
                dict(say="Then pips, the small unit that forex prices move in, with simple example numbers.",
                     show="What a pip is, with example numbers"),
                dict(say="Next, commodities: raw materials like gold, oil and wheat.",
                     show="Commodities, and what moves them"),
                dict(say="Then cryptocurrency, the newest of the three, and the one that never closes.",
                     show="Crypto, and why it's so volatile"),
                dict(say="Finally, we'll compare all three side by side, look at the risks, and finish with a quiz.",
                     show="Side by side, the risks, and a quiz"),
            ]),
            dict(id="forex", chapter="What is forex?", kind="cards", heading="What is forex?", segs=[
                dict(say="Let's start with forex.", show=None),
                dict(say="Forex is short for foreign exchange. It's the market where people swap one currency for "
                         "another, like US dollars for euros, or Japanese yen for British pounds.",
                     show="FOREX = trading one currency for another"),
                dict(say="It's the biggest market in the world. Trillions of dollars' worth of currencies change "
                         "hands every single day.", show="The biggest market in the world"),
                dict(say="Banks, big companies, governments, travellers and traders all use it. A company that "
                         "sells products abroad has to swap the money it earns back into its own currency.",
                     show="Banks, companies, governments and traders use it"),
                dict(say="Forex has no single central exchange. Trading happens between banks and brokers all over "
                         "the world, through big computer networks.", show="No single exchange: a global network"),
                dict(say="The most traded pairs, like the euro against the US dollar, are called major pairs. They "
                         "usually cost the least to trade.", show="MAJOR PAIRS: the most traded, lowest costs"),
                dict(say="Because the trading day moves from Asia to Europe to America, forex is open twenty four "
                         "hours a day, five days a week.", show="Open 24 hours a day, 5 days a week"),
            ]),
            dict(id="pairs", chapter="How a currency pair works", kind="flow", heading="How a currency pair works",
                 nodes=[("EUR/USD", "Euro vs US dollar"), ("Base", "EUR: what you buy or sell"),
                        ("Quote", "USD: what you pay in"), ("Price 1.10", "1 euro costs 1.10 dollars"),
                        ("Buy the pair", "Profit if the euro gets stronger")],
                 segs=[
                     dict(upto=0, say="In forex you always trade two currencies at once, as a pair. One of the most "
                                      "traded pairs is the euro against the US dollar, written E U R slash U S D."),
                     dict(upto=1, say="The first currency is called the base currency. It's the one you're buying or "
                                      "selling. Here, that's the euro."),
                     dict(upto=2, say="The second is the quote currency. It's what the price is measured in. Here, "
                                      "that's the US dollar."),
                     dict(upto=3, say="So if the price is one point one zero, one euro costs one dollar and ten cents."),
                     dict(upto=4, say="If you buy this pair, you're betting the euro will get stronger against the "
                                      "dollar. If you sell it, you're betting the euro will get weaker."),
                     dict(upto=4, note="Buy = the first currency gets stronger. Sell = it gets weaker.",
                          say="Every forex trade is really a bet on one currency against another. One gets "
                              "stronger, the other gets weaker."),
                 ]),
            dict(id="pips", chapter="Pips: how forex prices move", kind="cards", fixed=True,
                 heading="Pips: how forex prices move", segs=[
                     dict(say="Forex prices move in tiny steps, so traders use a special unit called a pip. These "
                              "are example numbers, just to show the idea.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="For most currency pairs, a pip is the fourth number after the decimal point. A move "
                              "from one point one zero zero zero to one point one zero zero one is one pip.",
                          show="1 pip = 0.0001 for most pairs"),
                     dict(say="So if the euro dollar pair rises from one point one zero zero zero to one point one "
                              "zero five zero, it moved fifty pips.", show="1.1000 to 1.1050 = 50 pips"),
                     dict(say="Pairs with the Japanese yen are different. Their prices have fewer decimals, so for "
                              "them one pip is the second number after the decimal point.",
                          show="Yen pairs: 1 pip = 0.01"),
                     dict(say="How much one pip is worth in money depends on how big your trade is. A small trade "
                              "might make or lose cents per pip. A large one, many dollars per pip.",
                          show="A pip's value depends on your trade size"),
                     dict(say="That's why forex traders always think about pips and position size together, before "
                              "they ever enter a trade.", show="Think in pips AND position size"),
                 ]),
            dict(id="fxmoves", chapter="What moves currencies", kind="cards", heading="What moves currencies", segs=[
                dict(say="So what makes one currency get stronger than another?", show=None),
                dict(say="Interest rates. When a country's central bank raises interest rates, holding that "
                         "currency can pay more, so its value often rises.", show="Interest rates set by central banks"),
                dict(say="The economy. Strong jobs numbers, growth and spending can make a currency more attractive.",
                     show="How strong the economy is"),
                dict(say="Inflation. If prices in a country rise fast, each unit of its money buys less, and that can "
                         "weaken the currency over time.", show="Inflation"),
                dict(say="And big news: elections, wars and surprises. Currencies can jump in seconds when "
                         "important news comes out, which is why many traders check an economic calendar every day.",
                     show="Big news, and the economic calendar"),
            ]),
            dict(id="commod", chapter="What are commodities?", kind="cards", heading="What are commodities?", segs=[
                dict(say="Now, commodities.", show=None),
                dict(say="A commodity is a raw material that's the same no matter who produces it. One barrel of a "
                         "certain grade of oil is much like any other barrel of that grade.",
                     show="COMMODITY = a raw material that's the same everywhere"),
                dict(say="There are three main groups. Energy, like crude oil and natural gas. Metals, like gold, "
                         "silver and copper. And agriculture, like wheat, corn, coffee and sugar.",
                     show="Energy · Metals · Agriculture"),
                dict(say="Most commodity trading happens through futures contracts, which get their own lesson soon. "
                         "Beginners can also follow commodities through ETFs that track them.",
                     show="Traded mostly through futures, also ETFs"),
                dict(say="Gold is special. Many people see it as a safe place to keep value when they're worried "
                         "about the economy, so it often gets attention in uncertain times.",
                     show="Gold: often seen as a safe haven"),
                dict(say="Oil matters to almost everyone, because it affects the cost of transport, factories and "
                         "much of what we buy.", show="Oil: affects the cost of almost everything"),
            ]),
            dict(id="cmoves", chapter="What moves commodities", kind="flow", heading="What moves commodities",
                 nodes=[("Supply", "How much is produced"), ("Demand", "How much is used"),
                        ("Weather & events", "Storms, droughts, wars"), ("The dollar", "Most are priced in USD")],
                 segs=[
                     dict(upto=0, say="Commodity prices come down to supply and demand, just like every market. First, "
                                      "supply: how much is being produced. If oil producers pump less, prices often rise."),
                     dict(upto=1, say="Second, demand: how much people and factories are using. When the world economy "
                                      "is growing, it usually needs more energy and metals."),
                     dict(upto=2, say="Third, weather and world events. A drought can hurt a wheat harvest. A storm or a "
                                      "conflict can disrupt oil supply. These can move prices suddenly."),
                     dict(upto=3, say="And fourth, the US dollar. Most commodities are priced in dollars, so when the "
                                      "dollar changes in value, commodity prices often move too."),
                     dict(upto=3, note="Supply, demand, events and the dollar.",
                          say="Keep these four in mind, and commodity news will start to make much more sense."),
                 ]),
            dict(id="crypto", chapter="What is crypto?", kind="cards", heading="What is cryptocurrency?", segs=[
                dict(say="Now, the newest of the three: cryptocurrency, or crypto.", show=None),
                dict(say="A cryptocurrency is digital money that runs on a shared computer network, instead of being "
                         "issued by a government or a central bank. Bitcoin was the first, and is the best known.",
                     show="CRYPTO = digital money on a shared network"),
                dict(say="Transactions are recorded on a public digital record called a blockchain, kept by many "
                         "computers at the same time.", show="BLOCKCHAIN: a shared public record"),
                dict(say="Crypto trades twenty four hours a day, seven days a week, including weekends and holidays. "
                         "The market never closes.", show="Open 24/7, even on weekends"),
                dict(say="It's famous for being very volatile. Prices can rise or fall by large amounts in a single "
                         "day, much more than most stocks or currencies.", show="Very volatile: big moves in one day"),
                dict(say="Some coins, called stablecoins, are designed to stay close to the value of a regular "
                         "currency like the US dollar. They're mostly used to move money around inside crypto markets.",
                     show="STABLECOINS: designed to track a currency"),
                dict(say="And the rules for crypto are different in every country, and still changing, so check "
                         "what applies where you live.", show="Rules differ by country, and keep changing"),
            ]),
            dict(id="news", chapter="One news event, three markets", kind="cards",
                 heading="One news event, three markets", segs=[
                     dict(say="Here's an example of how these markets are connected. Imagine the US central bank "
                              "surprises everyone and raises interest rates.", show=None),
                     dict(say="In forex, the US dollar often gets stronger, because holding dollars now pays more "
                              "interest. Pairs like the euro against the dollar may fall.",
                          show="Forex: the dollar often gets stronger"),
                     dict(say="In commodities, gold often comes under pressure. Gold pays no interest, and it's "
                              "priced in dollars, so a stronger dollar can push its price down.",
                          show="Gold: often under pressure"),
                     dict(say="In crypto, prices often drop, because higher rates can make traders less willing to "
                              "take big risks.", show="Crypto: often drops on less risk appetite"),
                     dict(say="Notice the word often. Markets don't always react the same way, and sometimes they do "
                              "the opposite of what you'd expect. That's why traders respect news and use stops.",
                          show="OFTEN, not always. Respect the news."),
                 ]),
            dict(id="compare", chapter="Side by side", kind="compare", heading="Forex vs commodities vs crypto",
                 cols=["", "Forex", "Commodities", "Crypto"],
                 rows=[["You trade", "One currency vs another", "Raw materials", "Digital coins"],
                       ["Open", "24 hours, 5 days", "Set hours, most days", "24 hours, 7 days"],
                       ["Moved by", "Rates, economy, news", "Supply, demand, weather", "Demand, news, sentiment"],
                       ["Volatility", "Usually lower", "Medium to high", "Often very high"],
                       ["Main danger", "Too much leverage", "Sudden supply shocks", "Huge swings, platform risk"]],
                 segs=[
                     dict(rows=0, say="Let's put all three side by side."),
                     dict(rows=1, say="What you trade. In forex, one currency against another. In commodities, raw "
                                      "materials like oil and gold. In crypto, digital coins."),
                     dict(rows=2, say="When they're open. Forex runs twenty four hours a day, five days a week. "
                                      "Commodity markets have set trading hours. Crypto never closes."),
                     dict(rows=3, say="What moves them. Currencies react to interest rates, the economy and news. "
                                      "Commodities react to supply, demand and weather. Crypto reacts to demand, news, "
                                      "and the mood of the market."),
                     dict(rows=4, say="Volatility. Major currency pairs usually move the least. Commodities can be "
                                      "calm, or jump suddenly. Crypto is often the wildest of the three."),
                     dict(rows=5, say="And the main danger. In forex, using far too much leverage. In commodities, "
                                      "sudden supply shocks. In crypto, huge price swings, and the risk that a "
                                      "platform you use gets hacked or fails."),
                 ]),
            dict(id="risks", chapter="Risks to know", kind="cards", heading="Risks to know", segs=[
                dict(say="Before the quiz, let's be honest about the risks.", show=None),
                dict(say="Leverage. Many forex and crypto platforms let you control a big position with a small "
                         "deposit. That makes gains bigger, but it makes losses bigger too, and an account can be "
                         "wiped out fast.", show="Leverage makes losses bigger too"),
                dict(say="Leverage gets its own lesson in this course. For now, remember that more leverage is not "
                         "a gift. It's extra risk.", show="More leverage = more risk"),
                dict(say="Overnight and weekend gaps. When a market reopens, the price can jump straight past your "
                         "stop loss, so you may lose more than you planned.", show="Prices can gap past your stop"),
                dict(say="Platform risk. In crypto especially, exchanges have been hacked or gone out of business. "
                         "Only use well known, regulated providers where you can.", show="Choose regulated providers"),
                dict(say="And scams. Be very careful with anyone promising guaranteed profits, fast riches, or "
                         "signals that never lose. Real trading never comes with guarantees.",
                     show="Guaranteed profits? It's a scam."),
            ]),
            dict(id="start", chapter="Where should a beginner start?", kind="cards",
                 heading="Where should a beginner start?", segs=[
                     dict(say="So with all these markets, where should a beginner start?", show=None),
                     dict(say="Pick one market and learn it well, instead of jumping between many. Every market has "
                              "its own hours, habits and costs.", show="Pick ONE market and learn it well"),
                     dict(say="Choose something that is easy to buy and sell, with low trading costs, like a major "
                              "currency pair, a big index, or gold.", show="Easy to trade, with low costs"),
                     dict(say="Make sure it's open at times when you can actually watch it.",
                          show="Open when YOU can watch it"),
                     dict(say="And start on a demo account. The skills you learn on charts work the same way in "
                              "every market in this lesson.", show="Start on a demo account"),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="EUR/USD rises from 1.1000 to 1.1050. How many pips is that?",
                          options=["5 pips", "50 pips", "500 pips"], answer=1, tag="COUNT THE PIPS"),
                     dict(text="Which market trades every day, including weekends?",
                          options=["Forex", "Stocks", "Crypto"], answer=2, tag="WHICH NEVER CLOSES?"),
                     dict(text="Gold, oil and wheat are examples of what?",
                          options=["Commodities", "Currencies", "Cryptocurrencies"], answer=0, tag="WHAT ARE THEY?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The euro dollar pair rises from one point one zero zero zero "
                             "to one point one zero five zero. How many pips is that? A, five pips. B, fifty pips. "
                             "Or C, five hundred pips.",
                          "The answer is B, fifty pips.",
                          "For most pairs, a pip is the fourth number after the decimal point. The price moved from "
                          "zero zero zero to zero five zero in that position, which is fifty pips.") +
                       _q(1, "Question two. Which market trades every day, including weekends? A, forex. B, stocks. "
                             "Or C, crypto.",
                          "The answer is C, crypto.",
                          "Forex is open twenty four hours a day, but only five days a week. Stock exchanges close "
                          "every evening and at weekends. Crypto never closes.") +
                       _q(2, "Question three. Gold, oil and wheat are examples of what? A, commodities. B, currencies. "
                             "Or C, cryptocurrencies.",
                          "The answer is A, commodities.",
                          "They're raw materials, from the metals, energy and agriculture groups.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Forex is trading one currency against another, always as a pair. It's open twenty four "
                         "hours a day, five days a week.", show="Forex: currency pairs, 24 hours, 5 days"),
                dict(say="Forex prices move in pips. For most pairs, a pip is the fourth number after the decimal "
                         "point.", show="Pips: the fourth decimal for most pairs"),
                dict(say="Commodities are raw materials: energy, metals and agriculture. Their prices follow supply, "
                         "demand, events and the dollar.", show="Commodities: energy, metals, agriculture"),
                dict(say="Crypto is digital money that trades around the clock and can be extremely volatile.",
                     show="Crypto: 24/7 and very volatile"),
                dict(say="In every one of these markets, leverage and big surprises are the main dangers, so risk "
                         "control comes first.", show="Leverage and surprises: risk control first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at futures and options, two tools that many "
                         "traders use, and that beginners often misunderstand.", show="Next: Futures and Options"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson four.", show="See you in lesson 4"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-04  (topics 007, 008)
    "a04_futures_options": dict(
        code="A-04", track="A", topics=[7, 8], playlist=START_HERE,
        title="Futures and Options",
        titles=["Futures and Options Explained for Complete Beginners",
                "What Are Futures and Options? (Beginner Lesson 4)",
                "Start Here: Futures vs Options, Simply Explained"],
        thumb=("FUTURES", "& OPTIONS", "START HERE"), thumb_tag="BEGINNER LESSON 4",
        thumb_setup="orb", panel_tag="START HERE\nlesson 4",
        level="Start Here - lesson 4", seo_setup=None,
        extra_tags=["futures for beginners", "what are futures", "options for beginners", "what are options",
                    "call and put options explained", "futures vs options", "futures contract explained",
                    "options premium", "beginner trading course"],
        hashtags=["#futures", "#options", "#tradingforbeginners", "#learntotrade"],
        summary=("Lesson 4 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what a "
                 "futures contract is, why hedgers and speculators use futures, how margin and leverage work, "
                 "what calls and puts are, how an option's premium works with example numbers, and why selling "
                 "options carries big risk. Includes a side-by-side comparison and a practice quiz."),
        objectives=["What a futures contract is, with a simple example",
                    "Who uses futures, and why",
                    "Margin and leverage, and why losses can be bigger than your deposit",
                    "What calls and puts are",
                    "How an option's premium works, with example numbers",
                    "Futures vs options side by side, the risks, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="orb", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. So far you've met stocks, ETFs, bonds, forex, commodities "
                              "and crypto."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Today we look at two tools that are built on top of those markets: futures and options."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="They're called derivatives, because their value comes from something else, like a "
                              "stock index, gold or oil. They're powerful, and beginners often misunderstand them. "
                              "By the end of this lesson, you won't."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a futures contract is, with a simple real-world example.",
                     show="What a futures contract is"),
                dict(say="Then who uses futures, and why.", show="Who uses futures, and why"),
                dict(say="Next, margin and leverage, and why futures losses can be bigger than the money you put down.",
                     show="Margin, leverage, and big losses"),
                dict(say="After that, options: calls, puts, and how the price of an option works, with example "
                         "numbers.", show="Options: calls, puts and the premium"),
                dict(say="And finally, futures and options side by side, the risks, and a quiz.",
                     show="Side by side, the risks, and a quiz"),
            ]),
            dict(id="derivative", chapter="What is a derivative?", kind="cards", heading="What is a derivative?",
                 segs=[
                     dict(say="Let's start with one word you'll hear a lot.", show=None),
                     dict(say="A derivative is a contract whose value comes from something else. That something "
                              "else is called the underlying.", show="DERIVATIVE: value comes from something else"),
                     dict(say="The underlying might be a stock, a stock index like the S&P 500, a commodity like "
                              "gold or oil, a currency, or an interest rate.",
                          show="UNDERLYING: a stock, index, commodity or currency"),
                     dict(say="When the underlying's price moves, the derivative's price moves with it, often by "
                              "much more in money terms.", show="The derivative moves with the underlying"),
                     dict(say="Futures and options are the two most common derivatives that traders use.",
                          show="Futures and options: the two most common"),
                 ]),
            dict(id="futures", chapter="What is a futures contract?", kind="flow",
                 heading="What is a futures contract?",
                 nodes=[("Today", "Agree on a price"), ("The contract", "Set amount, set date"),
                        ("Price moves", "Up or down"), ("Settle", "Gain for one side, loss for the other")],
                 segs=[
                     dict(upto=0, say="A futures contract is an agreement to buy or sell something at a price you "
                                      "agree on today, for a date in the future."),
                     dict(upto=1, say="The contract is standard. The exchange decides exactly how much of the "
                                      "underlying it covers and when it expires, so everyone trades the same thing."),
                     dict(upto=2, say="Between today and that date, the market price keeps moving, up and down."),
                     dict(upto=3, say="If the price rises, the buyer gains and the seller loses. If it falls, the "
                                      "seller gains and the buyer loses. The exchange settles those gains and losses "
                                      "every day."),
                     dict(upto=3, note="Most traders close their futures before the contract ever expires.",
                          say="Most traders never take delivery of anything. They close their trade before the "
                              "contract expires, and keep only the gain or the loss."),
                 ]),
            dict(id="farmer", chapter="A simple example", kind="cards", heading="A simple example", segs=[
                dict(say="Here's the classic example of why futures were invented.", show=None),
                dict(say="A wheat farmer worries that wheat prices will fall before harvest time. A bread company "
                         "worries that wheat prices will rise.", show="Farmer fears falling prices. Baker fears rising."),
                dict(say="So today they agree on a price for wheat to be delivered after the harvest. That "
                         "agreement is a futures contract.", show="They lock in a price today"),
                dict(say="Now, whatever happens to wheat prices, both of them know their price in advance. They've "
                         "both reduced their risk. That's called hedging.", show="Both reduce risk = HEDGING"),
                dict(say="Speculators are the other big group. They don't grow or use wheat. They trade futures "
                         "only to profit from the price moving, and by doing so they take on the risk that "
                         "hedgers want to get rid of.", show="SPECULATORS take on the risk for a chance of profit"),
                dict(say="Today, futures cover far more than crops: stock indexes, gold, oil, currencies and "
                         "interest rates. Many day traders trade stock index futures.",
                     show="Today: indexes, gold, oil, currencies, rates"),
            ]),
            dict(id="margin", chapter="Margin and leverage", kind="cards", heading="Margin and leverage", segs=[
                dict(say="Now one of the most important ideas in this lesson: margin.", show=None),
                dict(say="To trade a futures contract, you don't pay its full value. You put down a deposit, called "
                         "margin, which is only a small part of the contract's value.",
                     show="MARGIN: a deposit, not the full price"),
                dict(say="That means a small amount of money controls a much bigger position. This is leverage.",
                     show="Small deposit, big position = LEVERAGE"),
                dict(say="Leverage works both ways. A small move in your favour can mean a large gain. A small move "
                         "against you can mean a large loss.", show="Small moves = large gains AND losses"),
                dict(say="Here's the part beginners often miss. With futures, you can lose more than your deposit. "
                         "If losses use up your margin, your broker will ask for more money, or close your trade.",
                     show="⚠  You can lose MORE than your deposit"),
                dict(say="Smaller versions of popular contracts, called micro contracts, exist for many markets. "
                         "They move less money per point, which is why many new futures traders start there.",
                     show="MICRO contracts: smaller size, smaller risk"),
                dict(say="We'll cover exact contract sizes, tick values and margin in the futures section of this "
                         "course, because those numbers change and must always be checked with the exchange.",
                     show="Exact numbers: in the futures section"),
            ]),
            dict(id="options", chapter="What is an option?", kind="cards", heading="What is an option?", segs=[
                dict(say="Now, options.", show=None),
                dict(say="An option is a contract that gives the buyer the right, but not the obligation, to buy or "
                         "sell something at a set price, before or on a set date.",
                     show="OPTION: the RIGHT, not the obligation"),
                dict(say="That set price is called the strike price. The set date is called the expiration date.",
                     show="STRIKE price · EXPIRATION date"),
                dict(say="To get that right, the buyer pays the seller a price up front, called the premium.",
                     show="PREMIUM: the price you pay for the option"),
                dict(say="There are two basic kinds. A call option gives the right to buy. Traders buy calls when "
                         "they think the price will rise.", show="CALL = right to BUY (expect a rise)"),
                dict(say="A put option gives the right to sell. Traders buy puts when they think the price will "
                         "fall, or to protect shares they already own.", show="PUT = right to SELL (expect a fall)"),
                dict(say="For stocks in the United States, one standard option contract usually covers one hundred "
                         "shares.", show="1 stock option contract = usually 100 shares"),
            ]),
            dict(id="callex", chapter="Example: buying a call", kind="flow", fixed=True,
                 heading="Example: buying a call",
                 nodes=[("Buy a call", "Strike $100"), ("Pay premium", "$3 × 100 = $300"),
                        ("Stock at $110", "Worth $10 a share"), ("Result", "$1,000 − $300 = +$700"),
                        ("Stock under $100", "Expires worthless: −$300")],
                 segs=[
                     dict(upto=0, say="Let's walk through one example with simple numbers, ignoring fees. You buy a "
                                      "call option on a stock, with a strike price of one hundred dollars."),
                     dict(upto=1, say="The premium is three dollars per share. One contract covers one hundred "
                                      "shares, so you pay three hundred dollars."),
                     dict(upto=2, say="At expiration, the stock is at one hundred and ten dollars. Your right to buy "
                                      "at one hundred is now worth ten dollars per share."),
                     dict(upto=3, say="That's one thousand dollars for the contract. Take away the three hundred you "
                                      "paid, and the profit is seven hundred dollars."),
                     dict(upto=4, say="But if the stock finishes at or below one hundred dollars, nobody would use a "
                                      "right to buy at one hundred. The option expires worthless, and you lose the "
                                      "three hundred dollars."),
                     dict(upto=4, note="As a buyer, the most you can lose is the premium you paid.",
                          say="So when you buy an option, the most you can lose is the premium. You also need the "
                              "price to move enough, and soon enough, before expiration."),
                 ]),
            dict(id="longshort", chapter="Long and short with futures", kind="cards",
                 heading="Long and short with futures", segs=[
                     dict(say="One reason traders like futures is that going short is just as easy as going long.",
                          show=None),
                     dict(say="Buying a futures contract is called going long. You profit if the price rises.",
                          show="LONG: buy, profit if price rises"),
                     dict(say="Selling a futures contract you don't own is called going short. You profit if the "
                              "price falls.", show="SHORT: sell, profit if price falls"),
                     dict(say="There's no need to borrow anything first, the way you might with shares. You simply "
                              "sell the contract, and buy it back later to close.",
                          show="Shorting futures: no borrowing needed"),
                     dict(say="Either way, the same leverage applies. A move against you of the same size costs "
                              "the same, whether you're long or short.", show="Same leverage, long or short"),
                 ]),
            dict(id="moneyness", chapter="Option words you'll hear", kind="compare",
                 heading="Option words you'll hear",
                 cols=["", "For a call", "For a put"],
                 rows=[["In the money", "Price above the strike", "Price below the strike"],
                       ["At the money", "Price near the strike", "Price near the strike"],
                       ["Out of the money", "Price below the strike", "Price above the strike"]],
                 segs=[
                     dict(rows=0, say="You'll often hear three phrases about options. They describe where the price "
                                      "is compared with the strike."),
                     dict(rows=1, say="In the money. For a call, the price is above the strike. For a put, it's below "
                                      "the strike. The option already has real value if used now."),
                     dict(rows=2, say="At the money. The price is right around the strike."),
                     dict(rows=3, say="Out of the money. For a call, the price is below the strike. For a put, above "
                                      "it. If it stays that way until expiration, the option expires worthless."),
                     dict(rows=3, say="Out of the money options are cheaper, which tempts beginners. But they need a "
                                      "bigger move to pay off, and many of them expire worthless."),
                 ]),
            dict(id="sellers", chapter="The other side: option sellers", kind="cards",
                 heading="The other side: option sellers", segs=[
                     dict(say="Every option buyer has a seller on the other side. Let's look at their side too.",
                          show=None),
                     dict(say="The seller, also called the writer, collects the premium up front. If the option "
                              "expires worthless, they keep it.", show="Sellers collect the premium up front"),
                     dict(say="But if the price moves a lot against them, their losses can be far bigger than the "
                              "premium they collected. In some cases, the risk has no fixed limit.",
                          show="⚠  Sellers' losses can be far bigger"),
                     dict(say="Options also lose value as time passes, if nothing else changes. That's called time "
                              "decay. It hurts buyers, and helps sellers.", show="TIME DECAY: options lose value over time"),
                     dict(say="Strategies that sell options get their own lessons in the professional section of "
                              "this course. Beginners should not sell options until they fully understand the risk.",
                          show="Beginners: don't sell options yet"),
                 ]),
            dict(id="hurt", chapter="Why beginners get hurt", kind="cards", heading="Why beginners get hurt",
                 segs=[
                     dict(say="Futures and options aren't bad. But beginners often get hurt by them, for a few "
                              "predictable reasons.", show=None),
                     dict(say="They use too much leverage, so one normal move against them wipes out a big part of "
                              "the account.", show="Too much leverage"),
                     dict(say="They buy cheap options far from the price, hoping for a huge win, and watch most of "
                              "them expire worthless.", show="Cheap, far-away options that expire worthless"),
                     dict(say="They forget about expiration dates, or don't know what happens to their position on "
                              "that day.", show="Forgetting about expiration"),
                     dict(say="And they trade before learning the basics of risk. That's why this course teaches "
                              "risk first.", show="Trading before learning risk"),
                 ]),
            dict(id="compare", chapter="Side by side", kind="compare", heading="Futures vs options",
                 cols=["", "Futures", "Options (buying)"],
                 rows=[["What it is", "An obligation to buy or sell", "A right to buy or sell"],
                       ["You pay", "A margin deposit", "The premium"],
                       ["Most you can lose", "More than your deposit", "The premium paid"],
                       ["Time", "Expires on a set date", "Expires, and loses value over time"],
                       ["Often used for", "Hedging and day trading", "Bets with limited loss, or protection"]],
                 segs=[
                     dict(rows=0, say="Here are futures and options side by side, from the point of view of a buyer."),
                     dict(rows=1, say="What it is. A futures contract is an obligation. An option is a right, which "
                                      "the buyer can choose not to use."),
                     dict(rows=2, say="What you pay. For futures, a margin deposit. For an option, the premium."),
                     dict(rows=3, say="The most you can lose. With futures, more than your deposit. When you buy an "
                                      "option, the premium you paid."),
                     dict(rows=4, say="Time. Both expire on a set date. Options also lose value as time passes."),
                     dict(rows=5, say="And what they're often used for. Futures for hedging and for day trading. "
                                      "Options for bets with a limited loss, or to protect things you already own."),
                 ]),
            dict(id="tips", chapter="Before you trade them", kind="cards", heading="Before you trade them", segs=[
                dict(say="A few honest tips before you ever trade either one.", show=None),
                dict(say="Learn the basics first: charts, orders and risk per trade. Those lessons are coming up "
                         "next in this course.", show="Learn charts, orders and risk first"),
                dict(say="Always check the contract details with the exchange or your broker: size, value per "
                         "point, trading hours and expiration.", show="Always check the contract details"),
                dict(say="Practice on a demo account, or with past charts, before using real money.",
                     show="Practice on a demo account first"),
                dict(say="And size small. With leverage, even one contract can be a big position for a small account.",
                     show="Size small: one contract can be a lot"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="What does a call option give the buyer?",
                          options=["The right to buy", "The obligation to sell", "A loan"], answer=0,
                          tag="WHAT IS A CALL?"),
                     dict(text="You buy a call and pay a $300 premium. What's the most you can lose, before fees?",
                          options=["$300", "$3,000", "No limit"], answer=0, tag="MAX LOSS?"),
                     dict(text="Can a futures trader lose more than their margin deposit?",
                          options=["No, never", "Yes", "Only on weekends"], answer=1, tag="TRUE OR FALSE?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. What does a call option give the buyer? A, the right to buy. "
                             "B, the obligation to sell. Or C, a loan.",
                          "The answer is A, the right to buy.",
                          "A call gives the right, but not the obligation, to buy at the strike price. A put gives "
                          "the right to sell.") +
                       _q(1, "Question two. You buy a call and pay a three hundred dollar premium. What's the most "
                             "you can lose, before fees? A, three hundred dollars. B, three thousand dollars. Or C, "
                             "there's no limit.",
                          "The answer is A, three hundred dollars.",
                          "When you buy an option, the most you can lose is the premium you paid. If it expires "
                          "worthless, that's the whole loss.") +
                       _q(2, "Question three. Can a futures trader lose more than their margin deposit? A, no, never. "
                             "B, yes. Or C, only on weekends.",
                          "The answer is B, yes.",
                          "Margin is only a deposit. Because of leverage, losses can grow bigger than the deposit, "
                          "and the broker can ask for more money or close the trade.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Futures and options are derivatives. Their value comes from an underlying, like an index, "
                         "a commodity or a stock.", show="Derivatives: value from an underlying"),
                dict(say="A futures contract is an obligation to buy or sell at an agreed price on a future date. "
                         "Hedgers use it to reduce risk, and speculators to profit from moves.",
                     show="Futures: an obligation. Hedgers and speculators."),
                dict(say="Futures use margin and leverage, so losses can be bigger than your deposit.",
                     show="Margin + leverage: losses can exceed the deposit"),
                dict(say="An option is a right, not an obligation. Calls are the right to buy, puts the right to "
                         "sell, and the buyer pays a premium.", show="Options: calls, puts and the premium"),
                dict(say="Buyers can lose at most the premium. Sellers can lose much more.",
                     show="Buyers: lose at most the premium"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at brokers, bid and ask prices, and the spread: "
                         "what really happens when you click buy.", show="Next: Brokers, Bid/Ask and the Spread"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson five.", show="See you in lesson 5"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-02  (topics 210, 211)
    "b02_supply_demand": dict(
        code="B-02", track="B", topics=[210, 211], playlist=PRICE_ACTION,
        title="Supply and Demand Zones",
        titles=["Supply and Demand Zones Explained: Where Big Moves Begin",
                "How to Find Supply and Demand Zones (Full Beginner Lesson)",
                "Supply and Demand Trading for Beginners: Fresh vs Tested Zones"],
        thumb=("SUPPLY", "& DEMAND", "ZONES"), thumb_tag="FULL LESSON",
        thumb_setup="sr_bounce", panel_tag="PRICE ACTION\nlesson 2",
        level="Price Action Masterclass - lesson 2", seo_setup="sr_bounce",
        extra_tags=["supply and demand zones", "supply and demand trading", "demand zone", "supply zone",
                    "how to draw supply and demand zones", "rally base drop", "drop base rally",
                    "price action for beginners"],
        hashtags=["#supplyanddemand", "#priceaction", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 2 of the Price Action Masterclass. Learn what supply and demand zones are, why big moves "
                 "often start from them, the four zone patterns (drop-base-rally, rally-base-drop and the two "
                 "continuation patterns), how to draw a zone step by step, how zones differ from support and "
                 "resistance, fresh vs tested zones, and the most common mistakes. Includes a demand and a "
                 "supply example and a practice quiz."),
        objectives=["What supply and demand zones are",
                    "Why big moves often start from a zone",
                    "The four zone patterns, step by step",
                    "How to draw a zone, and how zones differ from support and resistance",
                    "A demand example and a supply example",
                    "Fresh vs tested zones, mistakes and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, label="DEMAND ZONE",
                          say="In the last price action lesson, you learned support and resistance: floors and "
                              "ceilings where price keeps turning."),
                     dict(phase=2, label="DEMAND ZONE",
                          say="Today we go one step deeper. Why does price turn there? Often, it's because a big "
                              "imbalance between buyers and sellers started in that area."),
                     dict(phase=3, label="DEMAND ZONE",
                          say="Traders call those areas supply and demand zones. In this lesson you'll learn how to "
                              "spot them, how to draw them, and how to tell a strong zone from a weak one."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what supply and demand zones actually are.", show="What the zones are"),
                dict(say="Second, why big moves so often start from them.", show="Why big moves start there"),
                dict(say="Then the four zone patterns, and how to draw a zone step by step.",
                     show="The four patterns, and how to draw a zone"),
                dict(say="We'll compare zones with support and resistance, and walk through a demand example and a "
                         "supply example.", show="Zones vs levels, plus two examples"),
                dict(say="Finally, fresh zones versus tested zones, common mistakes, and a quiz.",
                     show="Fresh vs tested, mistakes, and a quiz"),
            ]),
            dict(id="what", chapter="What are the zones?", kind="cards", heading="What are the zones?", segs=[
                dict(say="Let's start with the basic idea.", show=None),
                dict(say="Demand means buyers. A demand zone is a price area where buyers once stepped in so "
                         "strongly that price shot up and away from it.",
                     show="DEMAND ZONE: where buyers pushed price up hard"),
                dict(say="Supply means sellers. A supply zone is a price area where sellers once stepped in so "
                         "strongly that price dropped fast and away from it.",
                     show="SUPPLY ZONE: where sellers pushed price down hard"),
                dict(say="The key word is strongly. We're not looking for any small turn. We're looking for the "
                         "place where a big, fast move began.", show="Look for where a BIG, FAST move began"),
                dict(say="The idea is that some of the big orders behind that move may still be waiting there. If "
                         "price comes back, those orders can push it away again.",
                     show="Unfilled orders may still be waiting there"),
                dict(say="Keep in mind that nobody can see those orders for sure. A zone is an educated guess, not "
                         "a promise, which is why we always use a stop loss.", show="A zone is a guess, not a promise"),
            ]),
            dict(id="why", chapter="Why big moves start there", kind="cards", heading="Why big moves start there",
                 segs=[
                     dict(say="So why would a big move start from one particular area?", show=None),
                     dict(say="Large traders, like funds and banks, often want to buy or sell more than the market "
                              "can handle at one price.", show="Big traders want huge amounts"),
                     dict(say="So they buy or sell in pieces. While they're doing that, price often moves sideways "
                              "for a few candles. That pause is called the base.",
                          show="BASE: a short pause while big orders fill"),
                     dict(say="When they've filled enough, or when other traders notice, price breaks away from the "
                              "base with strong, fast candles.", show="Then price leaves with strong candles"),
                     dict(say="If not all of their orders were filled, they may be happy to buy or sell again when "
                              "price returns to that same base.", show="Leftover orders can defend the zone"),
                 ]),
            dict(id="patterns", chapter="The four zone patterns", kind="compare", heading="The four zone patterns",
                 cols=["", "Move in", "Base", "Move out"],
                 rows=[["Drop-Base-Rally", "Price falls", "Pause", "Strong rally up"],
                       ["Rally-Base-Rally", "Price rises", "Pause", "Strong rally up"],
                       ["Rally-Base-Drop", "Price rises", "Pause", "Strong drop down"],
                       ["Drop-Base-Drop", "Price falls", "Pause", "Strong drop down"]],
                 segs=[
                     dict(rows=0, say="Zones are usually described with three parts: the move in, the base, and the "
                                      "move out. That gives four patterns."),
                     dict(rows=1, say="Drop, base, rally. Price falls, pauses, then rallies strongly. The base is a "
                                      "demand zone, and the turn from down to up makes it a reversal."),
                     dict(rows=2, say="Rally, base, rally. Price rises, pauses, then rallies again. The base is also "
                                      "a demand zone, but this time it continues the uptrend."),
                     dict(rows=3, say="Rally, base, drop. Price rises, pauses, then drops strongly. The base is a "
                                      "supply zone, and a reversal."),
                     dict(rows=4, say="Drop, base, drop. Price falls, pauses, then drops again. The base is a supply "
                                      "zone that continues the downtrend."),
                     dict(rows=4, say="The rule is simple. Look at the move out. A strong move up means demand. A "
                                      "strong move down means supply."),
                 ]),
            dict(id="draw", chapter="How to draw a zone", kind="flow", heading="How to draw a zone",
                 nodes=[("Find the move", "Big, fast candles"), ("Find the base", "The pause before it"),
                        ("Draw the box", "Around the base"), ("Mark it", "Fresh or tested?")],
                 segs=[
                     dict(upto=0, say="Here's how to draw a zone, step by step. First, find a strong move: several "
                                      "large candles moving fast in one direction."),
                     dict(upto=1, say="Second, look just before that move for the base: the small, sideways candles "
                                      "where price paused."),
                     dict(upto=2, say="Third, draw a box around the base. For a demand zone, many traders draw from "
                                      "the lowest wick of the base up to the highest candle body. For supply, from the "
                                      "highest wick down to the lowest body."),
                     dict(upto=3, say="Fourth, note whether price has come back to the zone since. A zone price "
                                      "hasn't returned to yet is called fresh."),
                     dict(upto=3, note="A good zone: a short base, then a strong, fast move away.",
                          say="The best zones usually have a short base of just a few candles, followed by a move "
                              "that is strong and fast. A slow drift away is much less convincing."),
                 ]),
            dict(id="vs", chapter="Zones vs support and resistance", kind="compare",
                 heading="Zones vs support and resistance",
                 cols=["", "Support & resistance", "Supply & demand zone"],
                 rows=[["Found by", "Several touches", "Where a strong move began"],
                       ["Shape", "A line or thin zone", "A box around the base"],
                       ["Gets stronger", "With more touches", "When it's fresh"],
                       ["Main idea", "Price turned here before", "Big orders may still wait here"]],
                 segs=[
                     dict(rows=0, say="Supply and demand zones are close cousins of support and resistance, but "
                                      "there are some important differences."),
                     dict(rows=1, say="How you find them. Support and resistance come from several touches. A zone "
                                      "comes from one place where a strong move began."),
                     dict(rows=2, say="The shape. Support and resistance are drawn as a line or a thin zone. A supply "
                                      "or demand zone is a box around the base."),
                     dict(rows=3, say="Strength. A support or resistance level is often seen as stronger with more "
                                      "touches. A zone is often seen as strongest when it's fresh, because every "
                                      "visit may use up some of the waiting orders."),
                     dict(rows=4, say="And the main idea. Support and resistance says price turned here before. A "
                                      "zone says big orders may still be waiting here."),
                     dict(rows=4, say="Many traders use both together. A fresh zone that also sits on a clear support "
                                      "or resistance level gets extra attention."),
                 ]),
            dict(id="demand", chapter="Demand zone example", kind="chart", setup="sr_bounce", dir="bull",
                 panel=["Demand zone", "Buyers react", "Small pullback", "Entry", "Stop + target"], segs=[
                     dict(phase=1, step=0, label="DEMAND ZONE",
                          say="Let's look at a demand zone in action. This is an illustrative example, not a real "
                              "trade. The dashed line marks the area where buyers pushed price up before."),
                     dict(phase=1, step=0, label="DEMAND ZONE",
                          say="Price drifts back down into that area. A trader watching demand is now asking one "
                              "question: will the buyers show up again?"),
                     dict(phase=2, step=1, label="BUYERS REACT",
                          say="They do. This candle dips into the zone, but buyers push it back up, and it closes "
                              "well above. That's the reaction we wanted to see."),
                     dict(phase=3, step=2, label="SMALL PULLBACK",
                          say="A small pullback follows, which is normal."),
                     dict(phase=4, step=3, label="ENTRY",
                          say="The entry comes when price breaks above the reaction candle's high."),
                     dict(phase=5, step=4, label="STOP + TARGET",
                          say="The stop goes below the pullback, just outside the zone. If buyers have really left, "
                              "we want to be out with a small loss."),
                     dict(phase=6, step=4, label="RESULT",
                          say="Here price follows through. The zone held because buyers defended it again."),
                 ]),
            dict(id="supply", chapter="Supply zone example", kind="chart", setup="sr_bounce", dir="bear",
                 panel=["Supply zone", "Sellers react", "Small bounce", "Entry", "Stop + target"], segs=[
                     dict(phase=1, step=0, label="SUPPLY ZONE",
                          say="Now a supply zone. Everything is simply flipped. The dashed line marks the area where "
                              "sellers pushed price down before."),
                     dict(phase=2, step=1, label="SELLERS REACT",
                          say="Price rallies back up into it. This candle pokes into the zone, but sellers push it "
                              "back down, and it closes well below."),
                     dict(phase=3, step=2, label="SMALL BOUNCE", say="A small bounce follows."),
                     dict(phase=4, step=3, label="ENTRY",
                          say="The short entry comes when price breaks below the reaction candle's low."),
                     dict(phase=5, step=4, label="STOP + TARGET",
                          say="The stop goes above the bounce, just outside the zone."),
                     dict(phase=6, step=4, label="RESULT",
                          say="Sellers defended their zone again, and price moved lower."),
                 ]),
            dict(id="fresh", chapter="Fresh vs tested zones", kind="cards", heading="Fresh vs tested zones", segs=[
                dict(say="Not every zone is worth trading. Here's how traders judge them.", show=None),
                dict(say="Fresh zones, where price hasn't come back yet, are often watched most closely.",
                     show="✓  Fresh: price hasn't returned yet"),
                dict(say="Each time price returns, some of the waiting orders may get used up. After several "
                         "visits, a zone often gets weaker, and may break.", show="✗  Tested many times: weaker"),
                dict(say="A strong move away matters. Big, fast candles leaving the zone suggest a big imbalance.",
                     show="✓  A strong, fast move away"),
                dict(say="Time spent in the base matters too. A short base of a few candles is usually better than "
                         "a long, messy one.", show="✓  A short base"),
                dict(say="And the bigger trend helps. Demand zones in an uptrend, and supply zones in a downtrend, "
                         "usually work better than trading against the trend.", show="✓  Zones that agree with the trend"),
            ]),
            dict(id="confluence", chapter="When zones line up", kind="cards", heading="When zones line up", segs=[
                dict(say="A zone on its own is useful. A zone that lines up with other things is even better. "
                         "Traders call that confluence.", show="CONFLUENCE: several reasons at one price"),
                dict(say="A demand zone that sits right on a clear support level, or a supply zone on a resistance "
                         "level, gives two reasons for price to react.", show="Zone + support or resistance"),
                dict(say="A zone around a round number, like one hundred or a big index level, often attracts extra "
                         "orders.", show="Zone + a round number"),
                dict(say="A zone you can also see on a higher timeframe, like the daily chart, usually matters more "
                         "than one you can only see on a one minute chart.", show="Zone + a higher timeframe"),
                dict(say="And a zone that agrees with the bigger trend usually works better than one that fights it.",
                     show="Zone + the bigger trend"),
                dict(say="You don't need all of these at once. But the more that line up, the more attention a zone "
                         "deserves.", show="More reasons = more attention"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's a simple way to practise zones, without risking any money.", show=None),
                dict(say="Open a past chart and scroll back so you can't see what happened next.",
                     show="1. Scroll back on a past chart"),
                dict(say="Find the strongest moves on the screen, and box the base just before each one.",
                     show="2. Box the base before each strong move"),
                dict(say="Label each box demand or supply, and fresh or tested.",
                     show="3. Label: demand or supply, fresh or tested"),
                dict(say="Move the chart forward slowly, and write down what price did when it came back to each "
                         "zone: held, broke, or ignored it.", show="4. Move forward: held, broke, or ignored?"),
                dict(say="After twenty zones, you'll start to see which ones are worth watching.",
                     show="5. Repeat for 20 zones"),
            ]),
            dict(id="broken", chapter="When a zone breaks", kind="cards", heading="When a zone breaks", segs=[
                dict(say="What happens when price smashes straight through a zone?", show=None),
                dict(say="A clean break, with strong candles closing well beyond the zone, tells you the other side "
                         "has taken control.", show="A clean break = the other side took control"),
                dict(say="Often, a broken demand zone starts acting like supply when price comes back up to it. And "
                         "a broken supply zone can start acting like demand.",
                     show="Broken demand can become supply, and vice versa"),
                dict(say="It's the same flip you saw with support and resistance: an old floor becoming a new "
                         "ceiling.", show="The same flip as support and resistance"),
                dict(say="And big news can blow through any zone. Check the economic calendar before trading near "
                         "a zone.", show="Big news can break any zone"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with zones.", show=None),
                dict(say="One: marking every small pause as a zone. If the move away wasn't strong, it's not a zone.",
                     show="1. Marking every pause as a zone"),
                dict(say="Two: drawing the box far too wide. A huge box makes the stop huge, and the trade hard to "
                         "size.", show="2. Boxes that are far too wide"),
                dict(say="Three: entering with no reaction. Wait for a sign that buyers or sellers are really "
                         "defending the zone.", show="3. Entering with no reaction"),
                dict(say="Four: putting the stop inside the zone. Place it just outside, so normal wicks don't stop "
                         "you out.", show="4. A stop inside the zone"),
                dict(say="And five: forgetting that zones fail. A clean break through a zone is information too. It "
                         "tells you the other side is now in control.", show="5. Forgetting that zones fail"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A zone where a strong rally began is called a…",
                          options=["Supply zone", "Demand zone", "Resistance line"], answer=1, tag="NAME THE ZONE"),
                     dict(text="Which zone is usually watched most closely?",
                          options=["A fresh, untested zone", "A zone tested five times", "A zone inside chop"],
                          answer=0, tag="WHICH IS STRONGEST?"),
                     dict(text="Price rallies back to the area where a big drop began. What kind of zone is it?",
                          options=["A demand zone", "A supply zone", "A trendline"], answer=1,
                          chart=dict(setup="sr_bounce", dir="bear", phase=1)),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A zone where a strong rally began is called a what? A, a supply "
                             "zone. B, a demand zone. Or C, a resistance line.",
                          "The answer is B, a demand zone.",
                          "Buyers pushed price up hard from there. Demand means buyers.") +
                       _q(1, "Question two. Which zone is usually watched most closely? A, a fresh, untested zone. B, "
                             "a zone tested five times. Or C, a zone inside chop.",
                          "The answer is A, a fresh zone.",
                          "Each visit may use up some of the waiting orders, so fresh zones are often the strongest. "
                          "Zones inside chop are unreliable.") +
                       _q(2, "Question three. Price rallies back to the area where a big drop began. What kind of zone "
                             "is it? A, a demand zone. B, a supply zone. Or C, a trendline.",
                          "The answer is B, a supply zone.",
                          "Sellers pushed price down hard from there, so it's supply. Traders watch for sellers to "
                          "defend it again.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A demand zone is where buyers pushed price up hard. A supply zone is where sellers pushed "
                         "it down hard.", show="Demand = buyers. Supply = sellers."),
                dict(say="Zones form at the base, the short pause right before a strong move.",
                     show="The zone is the base before the move"),
                dict(say="Look at the move out: strong up means demand, strong down means supply.",
                     show="Move out up = demand. Down = supply."),
                dict(say="Fresh zones, short bases and strong moves away are the ones traders watch most.",
                     show="Fresh, short base, strong move away"),
                dict(say="Wait for a reaction, keep the stop just outside the zone, and remember that zones can fail.",
                     show="Reaction first. Stop outside. Zones can fail."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn trendlines and channels: how to draw them, "
                         "and how traders use them.", show="Next: Trendlines and Channels"),
                dict(say="Practice by finding three demand zones and three supply zones on past charts, before you "
                         "watch the next lesson.", show="Practice: find 3 demand and 3 supply zones"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ B-03  (topics 212, 213)
    "b03_trendlines_channels": dict(
        code="B-03", track="B", topics=[212, 213], playlist=PRICE_ACTION,
        title="Trendlines and Channels",
        titles=["Trendlines and Channels Explained: How to Draw Them the Right Way",
                "How to Draw Trendlines (Full Beginner Lesson)",
                "Trendlines and Channels for Beginners: Bounces, Breaks and Retests"],
        thumb=("TRENDLINES", "& CHANNELS", "EXPLAINED"), thumb_tag="FULL LESSON",
        thumb_setup="trendline", panel_tag="PRICE ACTION\nlesson 3",
        level="Price Action Masterclass - lesson 3", seo_setup="trendline",
        extra_tags=["trendlines", "how to draw trendlines", "trendline trading", "trend channels",
                    "channel trading", "trendline break and retest", "trendline bounce", "price action for beginners"],
        hashtags=["#trendline", "#priceaction", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 3 of the Price Action Masterclass. Learn what a trendline is, how to draw one step by "
                 "step, the difference between rising and falling trendlines, how channels work, how traders use "
                 "trendline bounces and trendline breaks with retests, and the most common drawing mistakes. "
                 "Includes chart examples and a practice quiz."),
        objectives=["What a trendline is, rising and falling",
                    "How to draw a trendline step by step",
                    "A trendline bounce example",
                    "A trendline break and retest example",
                    "What channels are, and how traders use them",
                    "Common mistakes, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="trendline_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, say="Support and resistance are flat lines. But markets don't always move sideways. "
                                       "Often they climb or fall at an angle."),
                     dict(phase=1, say="To follow a market that's moving at an angle, traders use a slanted line called "
                                       "a trendline."),
                     dict(phase=2, say="In this lesson you'll learn how to draw trendlines and channels properly, and "
                                       "the two main ways traders use them: bounces and breaks."),
                     dict(phase=3, say="We'll also look honestly at what happens when a trendline fails, because that "
                                       "happens too, and you need to recognise it quickly."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a trendline is, in an uptrend and a downtrend.", show="What a trendline is"),
                dict(say="Second, how to draw one step by step, without fooling yourself.",
                     show="How to draw one, step by step"),
                dict(say="Then two chart examples: a trendline bounce, and a trendline break with a retest.",
                     show="A bounce example and a break example"),
                dict(say="After that, channels: two parallel lines that hold price like a lane on a road.",
                     show="Channels"),
                dict(say="Then a failed trendline, how timeframes change the picture, and a simple checklist.",
                     show="A failed line, timeframes, and a checklist"),
                dict(say="And finally, the most common mistakes, and a quiz.", show="Mistakes, and a quiz"),
            ]),
            dict(id="what", chapter="What is a trendline?", kind="cards", heading="What is a trendline?", segs=[
                dict(say="Let's start with the definition.", show=None),
                dict(say="A trendline is a straight line that connects two or more swing points, to show the "
                         "direction and the slope of a trend.", show="TRENDLINE: a line through swing points"),
                dict(say="In an uptrend, you draw it under the rising swing lows. It acts like a sloping floor, a "
                         "kind of moving support.", show="UPTREND: line under the lows = rising support"),
                dict(say="In a downtrend, you draw it over the falling swing highs. It acts like a sloping ceiling, "
                         "a kind of moving resistance.", show="DOWNTREND: line over the highs = falling resistance"),
                dict(say="Two points are enough to draw a line. A third touch that respects it is what makes most "
                         "traders take it seriously.", show="2 touches draw it. A 3rd confirms it."),
                dict(say="The angle matters too. Very steep lines tend to break quickly. Gentle, steady lines "
                         "usually last longer.", show="Very steep lines break fast"),
            ]),
            dict(id="draw", chapter="How to draw a trendline", kind="flow", heading="How to draw a trendline",
                 nodes=[("Pick the trend", "Up or down?"), ("Find swings", "Clear lows or highs"),
                        ("Connect two", "Wicks or bodies"), ("Extend it", "Into the future"),
                        ("Wait for a 3rd", "Does price respect it?")],
                 segs=[
                     dict(upto=0, say="Here's how to draw one, step by step. First, decide whether price is trending "
                                      "up or down. If you can't tell, there's no trendline to draw."),
                     dict(upto=1, say="Second, find clear swing points. In an uptrend, the obvious lows. In a "
                                      "downtrend, the obvious highs."),
                     dict(upto=2, say="Third, connect two of them with a straight line. You can use the wicks or the "
                                      "candle bodies. Just be consistent, and don't switch to make the line fit."),
                     dict(upto=3, say="Fourth, extend the line to the right, into the future. That's where it becomes "
                                      "useful, because it shows where price might react next."),
                     dict(upto=4, say="Fifth, wait for a third touch. If price comes back and respects the line, it "
                                      "has earned your attention."),
                     dict(upto=4, note="Draw it before price gets there, and don't redraw it to fit.",
                          say="And the golden rule: draw the line before price reaches it. Moving the line after "
                              "the fact, to make it look perfect, teaches you nothing."),
                 ]),
            dict(id="bounce", chapter="Trendline bounce", kind="chart", setup="trendline_bounce", dir="bull",
                 panel=["Rising trendline", "Rejection close", "Retrace", "Entry", "Stop + 1:1 target"], segs=[
                     dict(phase=1, say="Here's the first way traders use a trendline: the bounce. This is an "
                                       "illustrative example, not a real trade."),
                     dict(phase=1, say="Price is rising, and this line connects the rising swing lows. The circles "
                                       "show the touches."),
                     dict(phase=2, say="Price pulls back to the line again. This candle touches it, and buyers push "
                                       "price back up, so it closes strongly. That's a rejection of the trendline."),
                     dict(phase=3, say="The next candle pulls back a little."),
                     dict(phase=4, say="On this channel we trade this as the two-candle trendline bounce. The entry "
                                       "comes when price breaks above the rejection candle's high."),
                     dict(phase=5, say="The stop goes below the pullback, and the first target is the same distance "
                                       "above the entry. The orange line marks where some traders take most of their "
                                       "profit, which we cover in the risk lessons."),
                     dict(phase=6, say="In this example, the trendline held, and price continued up."),
                 ]),
            dict(id="break", chapter="Trendline break and retest", kind="chart", setup="trendline", dir="bull",
                 panel=["Falling trendline", "Break", "Retest", "Entry", "Stop + 2R target"], segs=[
                     dict(phase=1, say="The second way is the break. Here, price is falling, and the line connects "
                                       "three falling swing highs."),
                     dict(phase=2, say="Then strong candles close above the line. The downtrend line has broken. "
                                       "Sellers are losing control."),
                     dict(phase=3, say="Just like with a breakout from a range, careful traders don't chase. They "
                                       "wait for price to come back and retest the broken line from above."),
                     dict(phase=4, say="The retest holds, and a confirmation candle closes higher. That's the entry."),
                     dict(phase=5, say="The stop goes just below the retest low, and the target is two R above the "
                                       "entry."),
                     dict(phase=6, say="Here price follows through. A broken trendline often flips its role, just "
                                       "like a broken support or resistance level."),
                 ]),
            dict(id="channels", chapter="What is a channel?", kind="cards", heading="What is a channel?", segs=[
                dict(say="Now, channels.", show=None),
                dict(say="A channel is two parallel lines with price moving between them, like a car staying in a "
                         "lane on a sloping road.", show="CHANNEL: two parallel lines around price"),
                dict(say="First draw the main trendline. Then draw a second line parallel to it, on the other side "
                         "of price, touching the opposite swings.", show="Main trendline + a parallel line"),
                dict(say="A rising channel slopes up. A falling channel slopes down. A flat channel is simply a "
                         "range, which you already know.", show="Rising · Falling · Flat (a range)"),
                dict(say="Inside a channel, the lower line often acts as support and the upper line as resistance.",
                     show="Lower line = support. Upper line = resistance."),
                dict(say="Some traders also watch the middle of the channel, halfway between the two lines, as a "
                         "smaller level where price can pause.", show="The middle of a channel can matter too"),
                dict(say="Many traders only trade in the direction of the channel, for example buying near the lower "
                         "line of a rising channel, rather than selling at the top.",
                     show="Trade WITH the channel's direction"),
                dict(say="And when price closes clearly outside a channel, the move inside it may be ending, or "
                         "speeding up.", show="A close outside = the trend may be changing"),
            ]),
            dict(id="uses", chapter="Bounce or break?", kind="compare", heading="Bounce or break?",
                 cols=["", "Bounce trade", "Break and retest"],
                 rows=[["Idea", "The trend continues", "The trend is changing"],
                       ["Where you enter", "Near the line, after a rejection", "After the line breaks and holds"],
                       ["Stop", "Beyond the line", "Beyond the retest"],
                       ["Works best", "Steady, clean trends", "Tired trends, after a strong break"]],
                 segs=[
                     dict(rows=0, say="So there are two ways to use a trendline. Let's compare them."),
                     dict(rows=1, say="The idea. A bounce trade bets that the trend will continue. A break and retest "
                                      "bets that the trend is changing."),
                     dict(rows=2, say="Where you enter. With a bounce, near the line after a rejection. With a break, "
                                      "after the line breaks and the retest holds."),
                     dict(rows=3, say="The stop. With a bounce, just beyond the line. With a break, just beyond the "
                                      "retest."),
                     dict(rows=4, say="And when they work best. Bounces work best in steady, clean trends. Breaks "
                                      "work best when a trend looks tired and price breaks the line strongly."),
                 ]),
            dict(id="failed", chapter="When a trendline fails", kind="chart", setup="trendline_bounce",
                 dir="bull", fail=True,
                 panel=["Rising trendline", "Rejection close", "Retrace", "Entry", "Stop + 1:1 target"], segs=[
                     dict(phase=1, say="Trendlines don't always hold. Here's an honest example of one that fails."),
                     dict(phase=2, say="Price pulls back to the rising trendline, and a candle rejects it, just like "
                                       "before."),
                     dict(phase=4, say="The entry triggers above the rejection candle's high."),
                     dict(phase=5, say="The stop and the target are planned before anything else."),
                     dict(phase=6, say="But this time buyers don't follow through. Price falls back, breaks the "
                                       "trendline, and hits the stop."),
                     dict(phase=6, say="That's a small, planned loss, and it's part of trading. The stop did its job. "
                                       "And a trendline that breaks after a bounce is a warning that the trend may be "
                                       "weakening."),
                 ]),
            dict(id="timeframes", chapter="Trendlines on different timeframes", kind="cards",
                 heading="Trendlines on different timeframes", segs=[
                     dict(say="The same market can show different trendlines on different timeframes.", show=None),
                     dict(say="On the daily chart, you might see a long, steady uptrend. On a five minute chart, the "
                              "same market might be falling for the morning.",
                          show="Daily: up. Five minute: down. Both can be true."),
                     dict(say="Lines on higher timeframes usually matter more, because more traders see them, and "
                              "they cover more time.", show="Higher timeframe lines usually matter more"),
                     dict(say="A common approach is to draw the main trendline on a higher timeframe first, then "
                              "zoom in to plan the entry.", show="Draw high, then zoom in to plan the entry"),
                     dict(say="Multi-timeframe analysis gets its own lesson later in this series.",
                          show="More in the multi-timeframe lesson"),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's how to practise trendlines without risking money.", show=None),
                dict(say="Scroll back on a past chart, so you can't see what happened next.",
                     show="1. Scroll back on a past chart"),
                dict(say="Draw one trendline through two clear swing points, using the steps from this lesson.",
                     show="2. Draw one line through two clear swings"),
                dict(say="Add a parallel line on the other side if price seems to move in a channel.",
                     show="3. Add a channel line if it fits"),
                dict(say="Move forward candle by candle, and note each touch, bounce, and break.",
                     show="4. Move forward: touch, bounce or break?"),
                dict(say="Do this ten times, and you'll quickly learn which lines are worth trusting.",
                     show="5. Repeat 10 times"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the trendline mistakes beginners make most often.", show=None),
                dict(say="One: forcing a line. If you have to cut through lots of candles to make it fit, it's not a "
                         "real trendline.", show="1. Forcing a line through candles"),
                dict(say="Two: drawing lines that are far too steep. They break quickly and give false signals.",
                     show="2. Lines that are far too steep"),
                dict(say="Three: switching between wicks and bodies to make the line look perfect.",
                     show="3. Mixing wicks and bodies to fit"),
                dict(say="Four: trading every touch. A trendline is stronger when it lines up with other things, "
                         "like a support level or a demand zone.", show="4. Trading every touch"),
                dict(say="Five: chasing the first break. Wait for the retest, just like with a range breakout.",
                     show="5. Chasing the first break"),
                dict(say="And six: redrawing the line after price breaks it, to pretend it never broke. A break is "
                         "information. Respect it.", show="6. Redrawing after the break"),
            ]),
            dict(id="checklist", chapter="A trendline checklist", kind="flow", heading="A trendline checklist",
                 nodes=[("Clear trend?", "Up or down, not chop"), ("Good swings?", "2 clear points"),
                        ("3rd touch?", "Price respects it"), ("Reaction?", "Rejection or break"),
                        ("Plan", "Entry, stop, target")],
                 segs=[
                     dict(upto=0, say="Let's finish with a quick checklist to use before any trendline trade. First, "
                                      "is there a clear trend? If price is chopping sideways, skip it."),
                     dict(upto=1, say="Second, are there two clear swing points to draw through, without forcing it?"),
                     dict(upto=2, say="Third, has price touched and respected the line a third time?"),
                     dict(upto=3, say="Fourth, is there a reaction you can trade: a rejection candle for a bounce, or a "
                                      "strong break and a retest?"),
                     dict(upto=4, say="And fifth, plan the trade before entering: where you get in, where the stop "
                                      "goes, and where you take profit."),
                     dict(upto=4, note="Five yeses, or no trade.",
                          say="If any answer is no, there's no trade. Patience is part of the strategy."),
                 ]),
            dict(id="tools", chapter="Trendlines plus other tools", kind="cards", heading="Trendlines plus other tools",
                 segs=[
                     dict(say="Trendlines work best as part of a bigger picture.", show=None),
                     dict(say="A trendline that meets a horizontal support level at the same price gives two reasons "
                              "for price to react.", show="Trendline + support or resistance"),
                     dict(say="A trendline running through a demand or supply zone adds a third.",
                          show="Trendline + a supply or demand zone"),
                     dict(say="Market structure helps too. Higher highs and higher lows confirm a rising line. "
                              "That's the next lesson.", show="Trendline + market structure"),
                     dict(say="When several tools point to the same price, many traders call that area a hot spot, "
                              "and pay extra attention to it.", show="Several tools at one price = a hot spot"),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price is rising. The line connects the rising lows. What is it?",
                          options=["A rising trendline", "Resistance", "A supply zone"], answer=0,
                          chart=dict(setup="trendline_bounce", dir="bull", phase=1)),
                     dict(text="How many touches do you need to DRAW a trendline?",
                          options=["One", "Two", "Five"], answer=1, tag="HOW MANY?"),
                     dict(text="Price breaks above a falling trendline. What do careful traders wait for?",
                          options=["A retest of the line", "Nothing, buy right away", "A reason to sell"], answer=0,
                          chart=dict(setup="trendline", dir="bull", phase=2)),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price is rising, and the line connects the rising lows. What "
                             "is it? A, a rising trendline. B, resistance. Or C, a supply zone.",
                          "The answer is A, a rising trendline.",
                          "A line under the rising swing lows is a rising trendline. It acts like moving support.") +
                       _q(1, "Question two. How many touches do you need to draw a trendline? A, one. B, two. Or C, "
                             "five.",
                          "The answer is B, two.",
                          "Two points draw a line. A third touch that respects it is what makes traders trust it.") +
                       _q(2, "Question three. Price breaks above a falling trendline. What do careful traders wait for? "
                             "A, a retest of the line. B, nothing, they buy right away. Or C, a reason to sell.",
                          "The answer is A, a retest.",
                          "Waiting for price to come back and hold the broken line filters out many false breaks, "
                          "just like with a range breakout.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A trendline connects swing points. Under the lows in an uptrend, over the highs in a "
                         "downtrend.", show="Under the lows (up), over the highs (down)"),
                dict(say="Two touches draw it, a third confirms it, and very steep lines break fast.",
                     show="2 touches draw it, a 3rd confirms it"),
                dict(say="Draw it before price gets there, stay consistent with wicks or bodies, and don't redraw "
                         "it to fit.", show="Draw first. Be consistent. Don't redraw."),
                dict(say="Traders use trendlines two ways: bounces in steady trends, and breaks with a retest when a "
                         "trend is changing.", show="Bounce = continue. Break + retest = change."),
                dict(say="A channel adds a parallel line, and the safest trades usually go with its direction.",
                     show="Channels: trade with the direction"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next price action lesson, we'll learn market structure: higher highs, higher lows, "
                         "lower highs and lower lows, and how they show you the trend.",
                     show="Next: Market Structure"),
                dict(say="Practice by drawing three trendlines and one channel on past charts.",
                     show="Practice: 3 trendlines and 1 channel"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),

    # ------------------------------------------------------------------ C-01  (topics 386, 387)
    "c01_fixed_vs_percent_risk": dict(
        code="C-01", track="C", topics=[386, 387], playlist=RISK,
        title="Fixed-Dollar vs Percentage Risk",
        titles=["Fixed-Dollar vs Percentage Risk: How Much Should You Risk per Trade?",
                "How Much to Risk per Trade: Fixed Dollars vs Percent (Beginner Lesson)",
                "Risk per Trade Explained: The 1% Rule and Fixed-Dollar Risk"],
        thumb=("FIXED $", "VS PERCENT", "RISK RULES"), thumb_tag="RISK LESSON 1",
        thumb_setup="breakout_retest", panel_tag="RISK\nlesson 1",
        level="Risk & Trading Psychology - lesson 1", seo_setup=None,
        extra_tags=["risk per trade", "1 percent rule trading", "fixed dollar risk", "percentage risk",
                    "position sizing for beginners", "how much to risk per trade", "risk management trading",
                    "trading risk management for beginners"],
        hashtags=["#riskmanagement", "#positionsizing", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 1 of Risk & Trading Psychology. Learn the two main ways to decide how much to risk on "
                 "each trade, fixed dollars and a fixed percentage of your account, with example numbers. See how "
                 "each one behaves after wins and after a losing streak, how to turn your risk into a position size, "
                 "and which method suits you. Includes a practice quiz."),
        objectives=["Why the size of each loss matters more than any strategy",
                    "Fixed-dollar risk, with example numbers",
                    "Percentage risk and the 1% guideline, with example numbers",
                    "What happens to each during a losing streak",
                    "How to turn your risk into a position size",
                    "Which method to choose, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull", fail=True,
                 panel_mode="title", segs=[
                     dict(phase=1, say="Here's a trade that followed every rule: a clean range, a strong breakout, "
                                       "and a retest that held."),
                     dict(phase=5, say="The entry, the stop and the target were all planned before the trade."),
                     dict(phase=6, say="And it still lost. Price turned around and hit the stop. This happens to "
                                       "every trader, often."),
                     dict(phase=6, say="You can't avoid losses. What you can control is how big each loss is. In "
                                       "this lesson you'll learn the two main ways to decide that: fixed dollars, and "
                                       "a fixed percentage of your account."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why the size of each loss matters more than finding a perfect strategy.",
                     show="Why loss size matters most"),
                dict(say="Then fixed-dollar risk and percentage risk, each with example numbers.",
                     show="Fixed-dollar and percentage risk"),
                dict(say="We'll see what happens to each one during a losing streak, and after a run of wins.",
                     show="Losing streaks and winning streaks"),
                dict(say="Then how to turn your risk into a position size, so you know exactly how much to buy or "
                         "sell.", show="Turning risk into a position size"),
                dict(say="We'll also cover the math of recovery, the most common mistakes, and a quick check to "
                         "run before every trade.", show="Recovery math, mistakes, and a pre-trade check"),
                dict(say="And finally, which method suits you, and a quiz.", show="Which to choose, and a quiz"),
            ]),
            dict(id="why", chapter="Why loss size matters", kind="cards", heading="Why loss size matters", segs=[
                dict(say="Let's start with why this matters so much.", show=None),
                dict(say="Even good strategies lose often. Losing five, eight, or even ten trades in a row can happen "
                         "to anyone, just by chance.", show="Long losing streaks happen to everyone"),
                dict(say="If each loss is small, a losing streak is painful but survivable. If each loss is big, one "
                         "bad week can end your trading.", show="Small losses = you survive the streak"),
                dict(say="Big losses are also hard to recover from. Lose half your account, and you need to double "
                         "what's left just to get back to where you started.",
                     show="Lose 50% → you need +100% to recover"),
                dict(say="Think of risk per trade like a speed limit. It doesn't decide where you're going, but it "
                         "decides whether you get there in one piece.", show="Risk per trade = your speed limit"),
                dict(say="That's why professional traders decide their risk before every trade, using a simple rule. "
                         "There are two common rules.", show="Decide your risk BEFORE every trade"),
            ]),
            dict(id="recovery", chapter="The math of recovery", kind="compare", fixed=True,
                 heading="The math of recovery", cols=["", "Gain needed to get back"],
                 rows=[["Lose 10%", "+11%"], ["Lose 20%", "+25%"], ["Lose 30%", "+43%"], ["Lose 50%", "+100%"]],
                 segs=[
                     dict(rows=0, say="Here's the reason small losses matter so much. After a loss, you need a bigger "
                                      "gain than the loss just to get back to where you started."),
                     dict(rows=1, say="Lose ten percent, and you need to gain about eleven percent to recover."),
                     dict(rows=2, say="Lose twenty percent, and you need twenty five percent."),
                     dict(rows=3, say="Lose thirty percent, and you need about forty three percent."),
                     dict(rows=4, say="Lose fifty percent, and you need to gain one hundred percent, doubling what's "
                                      "left, just to break even."),
                     dict(rows=4, say="The deeper the hole, the harder the climb out. Small risk per trade keeps the "
                                      "hole shallow."),
                 ]),
            dict(id="fixed", chapter="Fixed-dollar risk", kind="cards", fixed=True, heading="Fixed-dollar risk",
                 segs=[
                     dict(say="The first rule is fixed-dollar risk. These are example numbers, for teaching only.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="With fixed-dollar risk, you risk the same amount of money on every trade. For example, "
                              "one hundred dollars, no matter what.", show="Risk the SAME dollars every trade, e.g. $100"),
                     dict(say="It's very simple. You always know exactly what one loss will cost you.",
                          show="✓  Simple: you always know the cost"),
                     dict(say="But watch what happens when the account changes. On a ten thousand dollar account, one "
                              "hundred dollars is one percent.", show="$10,000 account: $100 = 1%"),
                     dict(say="If losses take the account down to five thousand dollars, the same one hundred dollars "
                              "is now two percent. Your risk has quietly doubled, right when you're doing worst.",
                          show="$5,000 account: $100 = 2%  ✗"),
                     dict(say="And if the account grows to twenty thousand, one hundred dollars is only half a "
                              "percent, so your gains grow more slowly.", show="$20,000 account: $100 = 0.5%"),
                 ]),
            dict(id="percent", chapter="Percentage risk", kind="cards", fixed=True, heading="Percentage risk",
                 segs=[
                     dict(say="The second rule is percentage risk.", show=None),
                     dict(say="With percentage risk, you risk the same percentage of your current account on every "
                              "trade. A common guideline is one percent or less.",
                          show="Risk the SAME % every trade, e.g. 1%"),
                     dict(say="On a ten thousand dollar account, one percent is one hundred dollars.",
                          show="$10,000 × 1% = $100"),
                     dict(say="If the account drops to nine thousand dollars, one percent is now ninety dollars. Your "
                              "risk gets smaller automatically while you're losing.", show="$9,000 × 1% = $90  ✓"),
                     dict(say="If the account grows to twelve thousand dollars, one percent is one hundred and twenty "
                              "dollars. Your risk grows as your account grows.", show="$12,000 × 1% = $120"),
                     dict(say="The small downside is that you have to recalculate before each trade. It takes "
                              "seconds, and many trading platforms can do it for you.",
                          show="You recalculate before each trade"),
                 ]),
            dict(id="compare", chapter="Side by side", kind="compare", heading="Fixed dollars vs percentage",
                 cols=["", "Fixed dollars", "Percentage"],
                 rows=[["You risk", "The same $ every trade", "The same % of the account"],
                       ["After losses", "Risk grows as a %", "Risk shrinks in $"],
                       ["After wins", "Risk shrinks as a %", "Risk grows in $"],
                       ["Effort", "Nothing to calculate", "A quick calculation"],
                       ["Often used by", "Small or test accounts", "Most long-term traders"]],
                 segs=[
                     dict(rows=0, say="Here are the two rules side by side."),
                     dict(rows=1, say="What you risk. Fixed dollars risks the same amount of money every time. "
                                      "Percentage risks the same share of your current account."),
                     dict(rows=2, say="After losses. With fixed dollars, each trade becomes a bigger share of a "
                                      "smaller account. With percentage, the dollar risk shrinks automatically."),
                     dict(rows=3, say="After wins. With fixed dollars, each trade becomes a smaller share of a "
                                      "bigger account. With percentage, the dollar risk grows with you."),
                     dict(rows=4, say="Effort. Fixed dollars needs no calculation. Percentage needs a quick one."),
                     dict(rows=5, say="And who uses them. Fixed dollars is often used on small accounts, test "
                                      "accounts, or anywhere with a fixed loss limit. Percentage is used by many "
                                      "long-term traders."),
                 ]),
            dict(id="streak", chapter="A losing streak", kind="compare", fixed=True, heading="Ten losses in a row",
                 cols=["", "After 10 losses", "Gain to recover"],
                 rows=[["Risk 1% each trade", "About $9,044", "About 11%"],
                       ["Fixed $100 each trade", "$9,000", "About 11%"],
                       ["Risk 5% each trade", "About $5,987", "About 67%"],
                       ["Risk 10% each trade", "About $3,487", "About 187%"]],
                 segs=[
                     dict(rows=0, say="Now let's test both rules with the thing every trader fears: ten losses in a "
                                      "row, starting from ten thousand dollars. Example numbers only."),
                     dict(rows=1, say="Risking one percent each trade, the account ends at about nine thousand and "
                                      "forty four dollars. To get back to ten thousand, it needs a gain of about "
                                      "eleven percent."),
                     dict(rows=2, say="Risking a fixed one hundred dollars, the account ends at nine thousand "
                                      "dollars. Almost the same, and also about eleven percent to recover."),
                     dict(rows=3, say="But risking five percent each trade, the account falls to about five thousand "
                                      "nine hundred and eighty seven dollars. Now it needs a gain of about sixty "
                                      "seven percent just to get back to the start."),
                     dict(rows=4, say="And risking ten percent each trade, the account falls to about three thousand "
                                      "four hundred and eighty seven dollars. It would need a gain of about one "
                                      "hundred and eighty seven percent to recover."),
                     dict(rows=4, say="The lesson is clear. Which rule you pick matters less than how much you risk. "
                                      "Small risk per trade is what lets you survive a bad streak."),
                 ]),
            dict(id="size", chapter="From risk to position size", kind="risk", fixed=True,
                 rows=["Example account: $10,000", "Rule: risk 1% = $100", "Entry: $100.00", "Stop: $99.00",
                       "Risk per share: $1.00", "Size: $100 ÷ $1.00 = 100 shares", "Account later: $9,000",
                       "1% = $90 → 90 shares"],
                 segs=[
                     dict(stage=0, rows=0, say="Your risk rule tells you how many dollars you can lose. Now let's turn "
                                               "that into how much to buy, with example numbers."),
                     dict(stage=0, rows=2, say="Example account: ten thousand dollars. Using the one percent rule, the "
                                               "most you'll lose on this trade is one hundred dollars."),
                     dict(stage=1, rows=3, say="You plan to buy at one hundred dollars."),
                     dict(stage=2, rows=5, say="Your chart tells you where the stop belongs: ninety nine dollars. So "
                                               "you'd lose one dollar for every share if the stop is hit."),
                     dict(stage=2, rows=6, say="Divide the dollars you'll risk by the risk per share. One hundred "
                                               "dollars divided by one dollar is one hundred shares."),
                     dict(stage=2, rows=8, say="Later, if the account is down to nine thousand dollars, one percent is "
                                               "ninety dollars, so the same trade would be ninety shares."),
                     dict(stage=2, rows=8, say="Notice the order. The chart decides the stop. The rule decides the "
                                               "dollars. The position size comes last. Never pick the size first and "
                                               "squeeze the stop to fit."),
                 ]),
            dict(id="choose", chapter="Which one should you use?", kind="cards", heading="Which one should you use?",
                 segs=[
                     dict(say="So which rule should you choose?", show=None),
                     dict(say="If you're just starting, practising on a demo account or with a small amount, fixed "
                              "dollars is simple and easy to stick to.", show="Starting small? Fixed dollars is simple."),
                     dict(say="As your account grows, percentage risk keeps your risk in line with your account, in "
                              "both directions.", show="Growing account? Percentage keeps it in line."),
                     dict(say="Whichever you choose, keep each trade's risk small. A common guideline is one percent "
                              "or less, and many beginners start with even less.", show="Keep it small: 1% or less"),
                     dict(say="Write your rule down, and never raise your risk to win back a loss. That's called "
                              "revenge trading, and it has its own lesson in this series.",
                          show="Never raise risk to win back a loss"),
                     dict(say="And remember: these are example numbers, not advice. Choose a risk level you can "
                              "truly afford to lose.", show="Only risk what you can afford to lose"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the risk mistakes beginners make most often.", show=None),
                dict(say="One: no rule at all, just a feeling about how much to risk each time.",
                     show="1. No written rule"),
                dict(say="Two: risking more on a trade that looks really good. Your best-looking trades lose too.",
                     show="2. Bigger risk on 'sure things'"),
                dict(say="Three: moving the stop further away after entering, so the loss grows beyond the plan.",
                     show="3. Moving the stop to avoid a loss"),
                dict(say="Four: forgetting fees and slippage. Real losses are often a little bigger than the "
                         "planned stop, so leave some room.", show="4. Forgetting fees and slippage"),
                dict(say="Five: doubling the size after a loss to win it back fast. That's how small losses turn "
                         "into big ones.", show="5. Doubling up after a loss"),
                dict(say="And six: picking the position size first, then squeezing the stop to fit. The chart "
                         "should decide the stop, never your wallet.", show="6. Size first, stop squeezed to fit"),
            ]),
            dict(id="routine", chapter="Your pre-trade risk check", kind="flow", heading="Your pre-trade risk check",
                 nodes=[("Stop", "Where is it on the chart?"), ("Risk rule", "Fixed $ or %"),
                        ("Size", "Risk ÷ stop distance"), ("Check", "Fees and room for slippage"),
                        ("Enter", "Only then")],
                 segs=[
                     dict(upto=0, say="Let's turn this into a routine you can use before every trade. First, find the "
                                      "stop on the chart: the price where your idea is clearly wrong."),
                     dict(upto=1, say="Second, apply your risk rule, fixed dollars or a percentage, to get the most "
                                      "you'll lose."),
                     dict(upto=2, say="Third, divide that by the distance to your stop, to get your position size."),
                     dict(upto=3, say="Fourth, check fees and leave a little room for slippage, so a loss stays close "
                                      "to your plan."),
                     dict(upto=4, say="And only then, enter the trade."),
                     dict(upto=4, note="Stop → rule → size → check → enter. Every single time.",
                          say="It takes less than a minute, and it protects you from the mistakes that end most "
                              "trading accounts."),
                 ]),
            dict(id="track", chapter="Track your risk", kind="cards", heading="Track your risk", segs=[
                dict(say="One last habit that makes a big difference: tracking your risk.", show=None),
                dict(say="For every trade, write down the dollars you planned to risk, and what you actually lost "
                         "or made.", show="Write down planned risk vs real result"),
                dict(say="If your real losses are often bigger than planned, something is wrong: stops being moved, "
                         "slippage, or sizes that are too big.", show="Real losses bigger than planned? Find out why."),
                dict(say="Review your notes every week. It's the fastest way to catch bad habits before they get "
                         "expensive.", show="Review every week"),
                dict(say="Trading journals get their own lesson later in this series.",
                     show="More in the trading journal lesson"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Your account is $5,000 and you risk 1% per trade. How much do you risk?",
                          options=["$5", "$50", "$500"], answer=1, tag="DO THE MATH"),
                     dict(text="Which rule makes your dollar risk smaller automatically after losses?",
                          options=["Fixed-dollar risk", "Percentage risk", "Neither"], answer=1, tag="WHICH RULE?"),
                     dict(text="You'll risk $100 and your stop is $2 per share away. How many shares?",
                          options=["50 shares", "100 shares", "200 shares"], answer=0, tag="POSITION SIZE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Your account is five thousand dollars and you risk one percent "
                             "per trade. How much do you risk? A, five dollars. B, fifty dollars. Or C, five hundred "
                             "dollars.",
                          "The answer is B, fifty dollars.",
                          "One percent of five thousand dollars is fifty dollars.") +
                       _q(1, "Question two. Which rule makes your dollar risk smaller automatically after losses? A, "
                             "fixed-dollar risk. B, percentage risk. Or C, neither.",
                          "The answer is B, percentage risk.",
                          "Because it's a percentage of a smaller account, the dollar amount shrinks as the account "
                          "shrinks. Fixed dollars stays the same.") +
                       _q(2, "Question three. You'll risk one hundred dollars, and your stop is two dollars per share "
                             "away. How many shares? A, fifty. B, one hundred. Or C, two hundred.",
                          "The answer is A, fifty shares.",
                          "One hundred dollars divided by two dollars per share is fifty shares. If the stop is hit, "
                          "you lose your planned one hundred dollars.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Losses can't be avoided, so the size of each loss is what you control.",
                     show="You control the SIZE of each loss"),
                dict(say="Fixed-dollar risk uses the same amount every trade. It's simple, but your risk grows as a "
                         "percentage when the account shrinks.", show="Fixed dollars: simple, but grows after losses"),
                dict(say="Percentage risk uses the same share of your account. It shrinks after losses and grows "
                         "after wins.", show="Percentage: adjusts automatically"),
                dict(say="Small risk per trade, like one percent or less, is what lets you survive a losing streak.",
                     show="Small risk = survive the streak"),
                dict(say="And size comes last: chart, then stop, then dollars, then shares.",
                     show="Chart → stop → dollars → shares"),
                dict(say="Before every trade, run the check: stop, rule, size, fees, and only then enter.",
                     show="Stop → rule → size → check → enter"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll learn R multiples and expectancy: how to measure whether a "
                         "strategy actually makes money over time.", show="Next: R Multiples and Expectancy"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),

}


# ---------------------------------------------------------------- more lessons, one file per batch
# Each lessons_part_*.py file holds a LESSONS dict in the same format as above. All of them must be
# uploaded next to this file.
from lessons_part_a1 import LESSONS as _A1  # noqa: E402  A-05 .. A-10
from lessons_part_a2 import LESSONS as _A2  # noqa: E402  A-11 .. A-16
from lessons_part_b1 import LESSONS as _B1  # noqa: E402  B-04 .. B-09
from lessons_part_b2 import LESSONS as _B2  # noqa: E402  B-10 .. B-15
from lessons_part_c1 import LESSONS as _C1  # noqa: E402  C-02 .. C-06
from lessons_part_a3 import LESSONS as _A3  # noqa: E402  A-17 .. A-22
from lessons_part_a4 import LESSONS as _A4  # noqa: E402  A-23 .. A-28
from lessons_part_b3 import LESSONS as _B3  # noqa: E402  B-16 .. B-21
from lessons_part_b4 import LESSONS as _B4  # noqa: E402  B-22 .. B-25, B-27, B-28
from lessons_part_c2 import LESSONS as _C2  # noqa: E402  C-07 .. C-10
from lessons_part_a5 import LESSONS as _A5  # noqa: E402  A-41 .. A-46  (fact-checked, futures)
from lessons_part_a6 import LESSONS as _A6  # noqa: E402  A-47 .. A-52  (fact-checked, futures)
from lessons_part_a7 import LESSONS as _A7  # noqa: E402  A-53, A-65 .. A-69  (fact-checked)
from lessons_part_x1 import LESSONS as _X1  # noqa: E402  A-91 .. A-94, C-13  (fact-checked)
from lessons_part_b5 import LESSONS as _B5  # noqa: E402  B-52 .. B-55  ShinobiMaster Two-Candle Method
from lessons_part_b6 import LESSONS as _B6  # noqa: E402  B-56 .. B-58  ShinobiMaster Two-Candle Method
from lessons_part_a8 import LESSONS as _A8  # noqa: E402  A-29 .. A-33  indicators
from lessons_part_a10 import LESSONS as _A10  # noqa: E402  A-34, A-40  indicators
from lessons_part_a9 import LESSONS as _A9  # noqa: E402  A-35 .. A-39  indicators
from lessons_part_b7 import LESSONS as _B7  # noqa: E402  B-29 .. B-34  strategies
from lessons_part_b8 import LESSONS as _B8  # noqa: E402  B-35 .. B-40  strategies
from lessons_part_c3 import LESSONS as _C3  # noqa: E402  C-11, C-12, C-14 .. C-16
from lessons_part_b9 import LESSONS as _B9  # noqa: E402  B-41 .. B-46  smart money
from lessons_part_b10 import LESSONS as _B10  # noqa: E402  B-47 .. B-51  smart money
from lessons_part_a11 import LESSONS as _A11  # noqa: E402  A-54 .. A-58  order flow
from lessons_part_a12 import LESSONS as _A12  # noqa: E402  A-59 .. A-64  profile, auction, VSA
from lessons_part_a13 import LESSONS as _A13  # noqa: E402  A-70 .. A-75  Pine Script, APIs
from lessons_part_a14 import LESSONS as _A14  # noqa: E402  A-76 .. A-81  automation safety
from lessons_part_a15 import LESSONS as _A15  # noqa: E402  A-82 .. A-86  harmonics
from lessons_part_a16 import LESSONS as _A16  # noqa: E402  A-87 .. A-90  Elliott, Wyckoff, P&F
from lessons_part_c4 import LESSONS as _C4  # noqa: E402  C-17 .. C-21  backtest statistics
from lessons_part_c5 import LESSONS as _C5  # noqa: E402  C-22 .. C-25  biases + course finale
from lessons_part_a17 import LESSONS as _A17  # noqa: E402  A-95  Wolfe Wave (bonus, Advanced Methods)
from lessons_part_a18 import LESSONS as _A18  # noqa: E402  A-96 .. A-100  Forex series
from lessons_part_a19 import LESSONS as _A19  # noqa: E402  A-101 .. A-104  Forex series
from lessons_part_a20 import LESSONS as _A20  # noqa: E402  A-105 .. A-109  Forex series
from lessons_part_a21 import LESSONS as _A21  # noqa: E402  A-110 .. A-115  Forex series
from lessons_part_a22 import LESSONS as _A22  # noqa: E402  A-116 .. A-121  commodities series (button)
from lessons_part_a23 import LESSONS as _A23  # noqa: E402  A-122 .. A-127  commodities series (button)
from lessons_part_a24 import LESSONS as _A24  # noqa: E402  A-128 .. A-133  indices series (button)
from lessons_part_a25 import LESSONS as _A25  # noqa: E402  A-134 .. A-139  indices series (button)
from lessons_part_a26 import LESSONS as _A26  # noqa: E402  A-140 .. A-145  futures series (button)

for _part in (_A1, _A2, _B1, _B2, _C1, _A3, _A4, _B3, _B4, _C2, _A5, _A6, _A7, _X1, _B5, _B6,
              _A8, _A10, _A9, _B7, _B8, _C3, _B9, _B10, _A11, _A12, _A13, _A14, _A15, _A16, _C4, _C5, _A17, _A18, _A19, _A20, _A21, _A22, _A23, _A24, _A25, _A26):
    for _k in _part:
        if _k in COURSE_LESSONS:
            raise ValueError("Lesson id used twice: " + _k)
    COURSE_LESSONS.update(_part)
