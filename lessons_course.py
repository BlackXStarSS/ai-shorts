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

}
