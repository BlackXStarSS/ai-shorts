"""lessons_part_a1.py - A-05 to A-10 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

LESSONS = {
    # ------------------------------------------------------------------ A-05  (topics 010, 012, 013)
    "a05_brokers_bid_ask_spread": dict(
        code="A-05", track="A", topics=[10, 12, 13], playlist=START_HERE,
        title="Brokers, Bid/Ask and the Spread",
        titles=["Brokers, Bid and Ask, and the Spread Explained for Complete Beginners",
                "What Happens When You Click Buy? Bid, Ask and Spread (Beginner Lesson 5)",
                "Start Here: Exchanges, Brokers and the Bid-Ask Spread, Simply Explained"],
        thumb=("BID, ASK", "& THE SPREAD", "START HERE"), thumb_tag="BEGINNER LESSON 5",
        thumb_setup="sr_bounce", panel_tag="START HERE\nlesson 5",
        level="Start Here - lesson 5", seo_setup=None,
        extra_tags=["bid and ask explained", "what is the spread in trading", "bid ask spread for beginners",
                    "what is a broker", "exchange vs broker", "how to choose a broker", "what happens when you buy a stock",
                    "spread cost explained", "beginner trading course"],
        hashtags=["#bidask", "#spread", "#tradingforbeginners", "#learntotrade"],
        summary=("Lesson 5 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what an "
                 "exchange and a broker do, what really happens when you click buy, what the bid and ask prices "
                 "are, and how the spread quietly costs you money on every trade. Includes worked examples with "
                 "example numbers, a broker checklist, common mistakes and a practice quiz."),
        objectives=["What an exchange is, and what a broker does",
                    "What happens, step by step, when you click buy",
                    "The bid price and the ask price",
                    "The spread, and what it costs you, with example numbers",
                    "When spreads get wider, and how to avoid paying too much",
                    "How to check a broker, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Here's something that surprises almost every new trader. The moment you buy, you're "
                              "usually already a little bit down, even if the price hasn't moved at all."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="That's not a mistake on your screen. It's because every market has two prices, not "
                              "one, and the gap between them is a real cost."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn what exchanges and brokers do, what "
                              "the bid and ask prices are, and how the spread works, so you're never surprised again."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, the two places your order passes through: the exchange and the broker.",
                     show="What an exchange and a broker do"),
                dict(say="Then what really happens, step by step, in the second after you click buy.",
                     show="What happens when you click buy"),
                dict(say="Next, the bid price and the ask price, and why there are always two.",
                     show="The bid and the ask"),
                dict(say="Then the spread: the gap between them, and what it costs you, with simple example numbers.",
                     show="The spread, with example numbers"),
                dict(say="Finally, when spreads get wider, how to check a broker, the common mistakes, and a quiz.",
                     show="Wide spreads, brokers, mistakes and a quiz"),
            ]),
            dict(id="exchange", chapter="What is an exchange?", kind="cards", heading="What is an exchange?", segs=[
                dict(say="Let's start with the exchange.", show=None),
                dict(say="An exchange is an organised marketplace where buyers and sellers meet to trade. Today "
                         "that meeting happens almost entirely on computers.",
                     show="EXCHANGE = an organised marketplace"),
                dict(say="Big stock exchanges list shares of companies and set the rules for trading them, "
                         "including their opening hours.", show="It lists what can be traded, and sets rules"),
                dict(say="Remember from lesson three: forex has no single central exchange. Currencies trade "
                         "through a network of banks and brokers around the world.",
                     show="Forex: a global network, no single exchange"),
                dict(say="As a normal person, you usually can't send orders straight to an exchange. You need "
                         "someone who has access. That's the broker.", show="You reach it through a broker"),
            ]),
            dict(id="broker", chapter="What does a broker do?", kind="cards", heading="What does a broker do?",
                 segs=[
                     dict(say="So what exactly is a broker?", show=None),
                     dict(say="A broker is a company that takes your orders and gets them done in the market for "
                              "you. It's your doorway into the market.", show="BROKER = your doorway into the market"),
                     dict(say="The broker holds your account and your money, gives you a trading platform with "
                              "charts and buttons, and sends you statements of every trade.",
                          show="Holds your account, gives you a platform"),
                     dict(say="Some brokers send your order on to an exchange or another market. Others take the "
                              "other side of your trade themselves. You should know which kind you're using.",
                          show="Passes your order on, or takes the other side"),
                     dict(say="Brokers earn money in a few ways: commissions, the spread, interest on borrowed "
                              "money, and other fees. We'll look at those costs in detail in lesson nine.",
                          show="They earn from commissions, spreads and fees"),
                     dict(say="Some brokers say trading is free. That usually means no commission, not no cost. "
                              "You still pay the spread, and maybe other fees.",
                          show="\"Free\" usually means no commission, not no cost"),
                 ]),
            dict(id="click", chapter="What happens when you click buy", kind="flow",
                 heading="What happens when you click buy",
                 nodes=[("You", "Click buy"), ("Your broker", "Checks your account"),
                        ("The market", "Exchange or other venue"), ("A seller", "Your order is matched"),
                        ("Filled", "You now own it")],
                 segs=[
                     dict(upto=0, say="Let's follow one order. You decide to buy some shares, and you click the buy "
                                      "button on your platform."),
                     dict(upto=1, say="Your broker receives the order first. It checks that you have enough money in "
                                      "your account, and that the order makes sense."),
                     dict(upto=2, say="Then the order goes to a market, like an exchange, where buy orders and sell "
                                      "orders from many people wait to be matched."),
                     dict(upto=3, say="Your buy order is matched with someone who is willing to sell at that price. "
                                      "Every trade needs both: a buyer and a seller."),
                     dict(upto=4, say="Your order is filled. Filled simply means it was done. You now own the shares, "
                                      "and the broker shows the trade in your account."),
                     dict(upto=4, note="All of this usually takes a fraction of a second.",
                          say="All of this usually happens in a fraction of a second. But notice step four: you "
                              "have to pay a price a seller is willing to accept. That's where the ask comes in."),
                 ]),
            dict(id="bidask", chapter="Bid and ask", kind="cards", heading="Bid and ask", segs=[
                dict(say="In every market, there are always two prices at the same moment.", show=None),
                dict(say="The bid is the highest price that a buyer is currently willing to pay. If you want to "
                         "sell right now, you'll usually get the bid.", show="BID = the best price buyers will pay"),
                dict(say="The ask is the lowest price that a seller is currently willing to accept. Some "
                         "platforms call it the offer. If you want to buy right now, you'll usually pay the ask.",
                     show="ASK (or OFFER) = the best price sellers accept"),
                dict(say="The ask is almost always a little higher than the bid. Sellers want a bit more, buyers "
                         "want to pay a bit less.", show="The ask is above the bid"),
                dict(say="Here's an easy way to remember it. You buy at the ask, and you sell at the bid. You "
                         "always pay the higher one, and receive the lower one.",
                     show="You BUY at the ask, and SELL at the bid"),
                dict(say="Think of a currency exchange booth at an airport. It shows one price to buy dollars and "
                         "a lower price to sell them back. Markets work the same way.",
                     show="Like an airport money exchange booth"),
            ]),
            dict(id="onchart", chapter="Bid and ask on a chart", kind="pattern", fixed=True,
                 heading="Bid and ask on a chart",
                 path=[[0, 0.35], [6, 0.5], [10, 0.42], [17, 0.62], [21, 0.55], [29, 0.64]], noise=0.03,
                 marks=[dict(kind="hline", y=0.70, label="ASK 50.05", color="up", phase=2, x0=18),
                        dict(kind="hline", y=0.64, label="BID 50.00", color="down", phase=3, x0=18),
                        dict(kind="text", x=9, y=0.82, text="SPREAD = 50.05 - 50.00 = 0.05", color="accent",
                             phase=4)],
                 segs=[
                     dict(upto=30, phase=1, label="EXAMPLE NUMBERS",
                          say="Here's an illustrative example chart of a made-up stock. The chart shows one price "
                              "line, but behind it there are always two prices."),
                     dict(phase=2, label="EXAMPLE NUMBERS",
                          say="The green line is the ask: fifty dollars and five cents. That's the lowest price a "
                              "seller will accept right now, so it's what you pay to buy."),
                     dict(phase=3, label="EXAMPLE NUMBERS",
                          say="The red line is the bid: fifty dollars exactly. That's the highest price a buyer will "
                              "pay right now, so it's what you get if you sell."),
                     dict(phase=4, label="EXAMPLE NUMBERS",
                          say="The gap between them is the spread. Here it's five cents. On a real chart this gap is "
                              "usually tiny. It's drawn bigger here so you can see it."),
                     dict(phase=4, label="EXAMPLE NUMBERS",
                          say="Most charts show only one price, often the last trade, or in forex usually the bid. "
                              "So the price you pay to buy can be a little higher than the chart line."),
                 ]),
            dict(id="spreadcost", chapter="Worked example: the spread cost", kind="flow", fixed=True,
                 heading="Worked example: the spread cost",
                 nodes=[("Bid $50.00", "Ask $50.05"), ("Buy 100 shares", "At the ask: $5,005"),
                        ("Sell at once", "At the bid: $5,000"), ("Result", "-$5 with no move"),
                        ("Break even", "Bid must rise to $50.05")],
                 segs=[
                     dict(upto=0, say="Let's work through it with example numbers, ignoring commissions. The bid is "
                                      "fifty dollars, and the ask is fifty dollars and five cents."),
                     dict(upto=1, say="You buy one hundred shares. You pay the ask, so the trade costs five thousand "
                                      "and five dollars."),
                     dict(upto=2, say="Now imagine you change your mind one second later and sell straight away. You "
                                      "sell at the bid, so you get back five thousand dollars."),
                     dict(upto=3, say="You've lost five dollars, and the price didn't move at all. That five dollars "
                                      "is the spread: five cents times one hundred shares."),
                     dict(upto=4, say="To break even, the bid has to rise by five cents, to fifty dollars and five "
                                      "cents. Only after that does your trade start to make money."),
                     dict(upto=4, note="Every trade starts slightly behind, by the spread.",
                          say="That's why every trade starts slightly behind. Five dollars sounds small, but if you "
                              "made twenty trades like this, the spread alone would cost you one hundred dollars."),
                 ]),
            dict(id="whyspread", chapter="Who sets the bid and ask?", kind="cards",
                 heading="Who sets the bid and ask?", segs=[
                     dict(say="So where do these two prices come from?", show=None),
                     dict(say="They come from orders. Buyers place orders saying the most they'll pay. Sellers place "
                              "orders saying the least they'll accept.", show="They come from buy and sell orders"),
                     dict(say="The list of all those waiting orders is called the order book. The best buy order is "
                              "the bid. The best sell order is the ask.",
                          show="ORDER BOOK: all the waiting orders"),
                     dict(say="Many markets also have market makers. These are firms that keep offering to buy and "
                              "to sell, all day long, so there is nearly always someone on the other side.",
                          show="MARKET MAKERS: always ready to buy and sell"),
                     dict(say="Market makers take a risk by doing this. The spread is part of how they get paid "
                              "for it.", show="The spread helps pay them for that risk"),
                     dict(say="When many people are buying and selling, those orders crowd close together, and the "
                              "spread gets very small.", show="More orders = a smaller spread"),
                 ]),
            dict(id="tightwide", chapter="Tight vs wide spreads", kind="compare", fixed=True,
                 heading="Tight vs wide spreads",
                 cols=["", "Tight spread", "Wide spread"],
                 rows=[["Example", "Bid $50.00 / ask $50.05", "Bid $4.00 / ask $4.20"],
                       ["Spread", "5 cents", "20 cents"],
                       ["As a % of price", "About 0.1%", "About 5%"],
                       ["Often seen in", "Big, busy markets", "Small, quiet markets"],
                       ["What it means", "A small cost to get in", "Price must rise 5% to break even"]],
                 segs=[
                     dict(rows=0, say="Not all spreads are the same. Let's compare a tight spread with a wide one. "
                                      "These are example numbers."),
                     dict(rows=1, say="On the left, a busy stock with a bid of fifty dollars and an ask of fifty "
                                      "dollars and five cents. On the right, a small, quiet stock: bid four dollars, "
                                      "ask four dollars and twenty cents."),
                     dict(rows=2, say="The first spread is five cents. The second is twenty cents."),
                     dict(rows=3, say="Now compare them to the price. Five cents on a fifty dollar stock is about "
                                      "zero point one percent. Twenty cents on a four dollar stock is about five "
                                      "percent."),
                     dict(rows=4, say="Tight spreads are common in big, busy markets. Wide spreads are common in "
                                      "small, quiet ones, where few people are trading."),
                     dict(rows=5, say="So in the second stock, the bid has to rise about five percent before you "
                                      "even break even. Always look at the spread compared with the price."),
                 ]),
            dict(id="fxspread", chapter="The spread in forex", kind="cards", fixed=True,
                 heading="The spread in forex", segs=[
                     dict(say="In forex, spreads are usually measured in pips. These are example numbers only.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Say the euro dollar pair shows a bid of one point one zero zero zero, and an ask of "
                              "one point one zero zero two.", show="Bid 1.1000 / ask 1.1002"),
                     dict(say="Remember, for most pairs a pip is the fourth number after the decimal point. So the "
                              "spread here is two pips.", show="Spread = 0.0002 = 2 pips"),
                     dict(say="That means after you buy, the price has to rise two pips before you're back to even.",
                          show="You start 2 pips behind"),
                     dict(say="Many forex brokers show spreads that change all day. Some brokers instead show a very "
                              "small spread and charge a commission. Check how your broker does it.",
                          show="Spread, or tiny spread + commission"),
                 ]),
            dict(id="widen", chapter="When spreads get wider", kind="cards", heading="When spreads get wider",
                 segs=[
                     dict(say="Spreads are not fixed. They change during the day, and sometimes they jump.",
                          show=None),
                     dict(say="Around big news, like an interest rate decision, many traders step back and pull "
                              "their orders. Fewer orders means a wider spread.",
                          show="Around big news"),
                     dict(say="Right at the market open, prices are still settling, and spreads are often wider "
                              "for the first few minutes.", show="Right at the open"),
                     dict(say="Outside busy hours, like overnight, before the main session or near the weekend, "
                              "fewer people are trading, so spreads often widen.",
                          show="Quiet hours, overnight and late Friday"),
                     dict(say="And in small or unusual markets, like tiny stocks or rare currency pairs, spreads "
                              "can be wide all the time.", show="Small or unusual markets"),
                     dict(say="A wide spread can also trigger your stop loss early, because the price you can sell "
                              "at, the bid, drops further below the chart line than usual.",
                          show="Wide spreads can hit your stop early"),
                 ]),
            dict(id="choose", chapter="How to check a broker", kind="cards", heading="How to check a broker",
                 segs=[
                     dict(say="Choosing a broker is one of your first real decisions. Here's what to check.",
                          show=None),
                     dict(say="Regulation first. A good broker is licensed by a financial regulator in your country, "
                              "and you can look up that licence yourself on the regulator's website.",
                          show="Regulated, and you can check the licence"),
                     dict(say="Find out how your money is kept, and what protection applies if the broker fails. "
                              "This is different in every country.", show="How your money is protected"),
                     dict(say="Look at all the costs: typical spreads, commissions, and other fees. Every broker "
                              "must show these somewhere, so find that page.", show="All the costs, not just one"),
                     dict(say="Check that it offers the markets you want, a platform that's easy to use, and a demo "
                              "account so you can practise first.", show="Your markets, a clear platform, a demo"),
                     dict(say="And watch for red flags: pressure to deposit more, bonuses that lock up your money, "
                              "or anyone promising guaranteed profits. No real broker can guarantee profits.",
                          show="Red flags: pressure, bonuses, promises"),
                 ]),
            dict(id="mistakes", chapter="Common beginner mistakes", kind="cards", heading="Common beginner mistakes",
                 segs=[
                     dict(say="Here are the mistakes beginners make most often with spreads and brokers.",
                          show=None),
                     dict(say="Forgetting the spread exists. They see a trade go slightly red right after entry, "
                              "panic, and close it, paying the spread for nothing.",
                          show="Panicking at the small red after entry"),
                     dict(say="Trading during the first wild minutes of the open, or right on top of big news, when "
                              "spreads are at their widest.", show="Trading when spreads are widest"),
                     dict(say="Placing a stop loss so close to the price that the normal spread alone can hit it.",
                          show="Stops too close to the price"),
                     dict(say="And picking a broker because of an advert or a bonus, without checking regulation "
                              "or costs.", show="Choosing a broker by its advert"),
                 ]),
            dict(id="routine", chapter="A simple spread check", kind="flow", heading="A simple spread check",
                 nodes=[("Look", "Bid and ask"), ("Measure", "Spread vs price"), ("Compare", "Normal or wide?"),
                        ("Decide", "Trade, wait, or skip")],
                 segs=[
                     dict(upto=0, say="Here's a short routine to practise before any trade, even on a demo account. "
                                      "First, look at both prices. Most platforms show the bid and the ask."),
                     dict(upto=1, say="Second, measure the spread, and think about it compared with the price, or in "
                                      "pips for forex."),
                     dict(upto=2, say="Third, compare it with what's normal for that market. Watch it a few times at "
                                      "different hours, and you'll quickly learn what a normal spread looks like."),
                     dict(upto=3, say="Fourth, decide. If the spread is normal, carry on with your plan. If it's much "
                                      "wider than usual, wait for it to calm down, or skip the trade."),
                     dict(upto=3, note="A wide spread is a reason to wait.",
                          say="This takes a few seconds, and it can save you money on every trade you ever make."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="When you click buy at the market, which price do you usually pay?",
                          options=["The bid", "The ask", "The last close"], answer=1, tag="WHICH PRICE?"),
                     dict(text="Bid $20.00, ask $20.10. What is the spread?",
                          options=["$0.10", "$20.10", "$0.01"], answer=0, tag="FIND THE SPREAD"),
                     dict(text="When are spreads often widest?",
                          options=["In busy, calm hours", "Around big news", "They never change"], answer=1,
                          tag="WHEN DO THEY WIDEN?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. When you click buy at the market, which price do you usually "
                             "pay? A, the bid. B, the ask. Or C, the last close.",
                          "The answer is B, the ask.",
                          "The ask is the lowest price a seller will accept right now. You buy at the ask, and you "
                          "sell at the bid.") +
                       _q(1, "Question two. The bid is twenty dollars, and the ask is twenty dollars and ten cents. "
                             "What is the spread? A, ten cents. B, twenty dollars and ten cents. Or C, one cent.",
                          "The answer is A, ten cents.",
                          "The spread is the ask minus the bid. Twenty dollars ten, minus twenty dollars, is ten "
                          "cents.") +
                       _q(2, "Question three. When are spreads often widest? A, in busy, calm hours. B, around big "
                             "news. Or C, they never change.",
                          "The answer is B, around big news.",
                          "Before and during big news, many traders pull their orders, so there are fewer orders "
                          "near the price, and the spread gets wider.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="An exchange is an organised marketplace. A broker is the company that gets your orders "
                         "into the market and holds your account.", show="Exchange = market. Broker = your doorway."),
                dict(say="There are always two prices. The bid is the best price buyers will pay. The ask is the "
                         "best price sellers will accept.", show="Bid = buyers' price. Ask = sellers' price."),
                dict(say="You buy at the ask and sell at the bid, so every trade starts slightly behind.",
                     show="Buy at the ask, sell at the bid"),
                dict(say="The spread is the gap between them. It's a real cost, and it's bigger in quiet markets, "
                         "at the open and around news.", show="The spread is a real cost, and it changes"),
                dict(say="Choose a regulated broker, check all its costs, and practise on a demo first.",
                     show="Regulated broker, clear costs, demo first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at what really moves prices: supply and "
                         "demand, liquidity and volatility.",
                     show="Next: Supply, Demand, Liquidity and Volatility"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson six.", show="See you in lesson 6"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-06  (topics 011, 014, 015)
    "a06_supply_demand_liquidity_volatility": dict(
        code="A-06", track="A", topics=[11, 14, 15], playlist=START_HERE,
        title="Supply, Demand, Liquidity and Volatility",
        titles=["Supply, Demand, Liquidity and Volatility Explained for Complete Beginners",
                "What Really Moves Prices? Supply, Demand, Liquidity, Volatility (Beginner Lesson 6)",
                "Start Here: Liquidity vs Volatility in Trading, Simply Explained"],
        thumb=("WHAT MOVES", "PRICES?", "START HERE"), thumb_tag="BEGINNER LESSON 6",
        thumb_setup="impulse", panel_tag="START HERE\nlesson 6",
        level="Start Here - lesson 6", seo_setup=None,
        extra_tags=["supply and demand explained", "what moves stock prices", "what is liquidity in trading",
                    "what is volatility", "liquidity vs volatility", "volatility for beginners",
                    "illiquid markets", "why prices go up and down", "beginner trading course"],
        hashtags=["#supplyanddemand", "#liquidity", "#volatility", "#tradingforbeginners"],
        summary=("Lesson 6 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn how "
                 "supply and demand move every price, what liquidity is and why it matters when you buy or sell, "
                 "and what volatility is and how it changes your stops and your position size. Includes chart "
                 "examples, worked examples with example numbers, common mistakes and a practice quiz."),
        objectives=["How supply and demand move every price",
                    "What changes supply and demand",
                    "What liquidity is, and liquid vs illiquid markets",
                    "What volatility is, and how to see it on a chart",
                    "How volatility changes your stop and your size, with example numbers",
                    "Common mistakes, a simple routine, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="impulse", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Why does a price go up? Why does it go down? And why do some markets crawl, while "
                              "others jump around like crazy?"),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today we answer those questions with four ideas that sit "
                              "under every chart you'll ever see."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Supply and demand, which move the price. Liquidity, which decides how easily you can "
                              "trade. And volatility, which decides how far the price swings."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, supply and demand: the simple tug of war behind every price move.",
                     show="Supply and demand: the tug of war"),
                dict(say="Then what changes supply and demand, from news to the mood of the market.",
                     show="What changes supply and demand"),
                dict(say="Next, liquidity: how easy it is to buy or sell without moving the price.",
                     show="Liquidity, and why it matters to you"),
                dict(say="Then volatility: how big the price swings are, and how to see it on a chart.",
                     show="Volatility, and how to spot it"),
                dict(say="Finally, how all this changes your stop and your size, the common mistakes, and a quiz.",
                     show="Stops, size, mistakes and a quiz"),
            ]),
            dict(id="sd", chapter="Supply and demand", kind="cards", heading="Supply and demand", segs=[
                dict(say="Let's start with the most basic idea in all of trading.", show=None),
                dict(say="Demand means buyers: people who want to buy, and how badly they want it.",
                     show="DEMAND = buyers who want to buy"),
                dict(say="Supply means sellers: people who want to sell, and how badly they want to get out.",
                     show="SUPPLY = sellers who want to sell"),
                dict(say="When buyers are more eager than sellers, they have to offer higher prices to get filled. "
                         "So the price rises.", show="More eager buyers: price rises"),
                dict(say="When sellers are more eager than buyers, they have to accept lower prices. So the price "
                         "falls.", show="More eager sellers: price falls"),
                dict(say="And when both sides are roughly balanced, the price moves sideways. That's it. Every "
                         "candle on every chart is a record of this tug of war.",
                     show="Balanced: price moves sideways"),
            ]),
            dict(id="howmoves", chapter="How buyers push the price up", kind="flow",
                 heading="How buyers push the price up",
                 nodes=[("Eager buyers", "Want in now"), ("Take the ask", "Buy from sellers"),
                        ("Ask gets used up", "Cheap sellers are gone"), ("Price rises", "Next seller asks more"),
                        ("Until", "Sellers step in")],
                 segs=[
                     dict(upto=0, say="Let's connect this to what you learned in the last lesson about the bid and "
                                      "ask. Imagine some good news, and lots of buyers want in right now."),
                     dict(upto=1, say="They buy at the ask, from the sellers who are waiting there."),
                     dict(upto=2, say="Each seller only has so much to sell. As buyers keep coming, the sellers at "
                                      "the lowest prices are used up."),
                     dict(upto=3, say="The next sellers in line want a little more. So each new trade happens at a "
                                      "slightly higher price, and the chart moves up."),
                     dict(upto=4, say="This carries on until enough sellers step in, or buyers run out of steam. "
                                      "Then the price slows down, or turns."),
                     dict(upto=4, note="Falling prices work the same way, in reverse.",
                          say="Falling prices work the same way in reverse: eager sellers use up the buyers at the "
                              "bid, and the price steps down."),
                 ]),
            dict(id="sdchart", chapter="The tug of war on a chart", kind="pattern",
                 heading="The tug of war on a chart",
                 path=[[0, 0.2], [10, 0.72], [13, 0.64], [16, 0.73], [19, 0.65], [21, 0.71], [31, 0.22]],
                 noise=0.03,
                 marks=[dict(kind="text", x=3.5, y=0.68, text="MORE BUYERS", color="up", phase=2),
                        dict(kind="zone", y0=0.62, y1=0.75, x0=10.5, x1=21.5, color="level", phase=3),
                        dict(kind="text", x=17, y=0.82, text="BALANCE", color="level", phase=3),
                        dict(kind="text", x=30.5, y=0.62, text="MORE SELLERS", color="down", phase=4)],
                 segs=[
                     dict(upto=11, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Here's an illustrative example chart. At the start, the price climbs steadily, with "
                              "mostly green candles."),
                     dict(phase=2, label="AN EXAMPLE PRICE CHART",
                          say="That's demand winning. Buyers are more eager than sellers, so they keep paying "
                              "higher prices."),
                     dict(upto=22, phase=3, label="AN EXAMPLE PRICE CHART",
                          say="Then the price goes sideways, inside this box. Buyers and sellers are now roughly "
                              "balanced. Neither side is strong enough to win."),
                     dict(upto=32, phase=4, label="AN EXAMPLE PRICE CHART",
                          say="And then sellers take over. Supply is now stronger than demand, so the price falls."),
                     dict(phase=4, label="AN EXAMPLE PRICE CHART",
                          say="In the supply and demand zones lesson of the Price Action playlist, you'll learn how "
                              "traders mark the areas where these turns happen."),
                 ]),
            dict(id="changes", chapter="What changes supply and demand", kind="cards",
                 heading="What changes supply and demand", segs=[
                     dict(say="So what makes buyers or sellers suddenly more eager?", show=None),
                     dict(say="News about the thing itself. For a company, that might be its earnings report. For a "
                              "commodity, a supply problem.", show="News about the company or market"),
                     dict(say="Big economic news, like interest rate decisions, jobs numbers and inflation figures.",
                          show="Interest rates and economic data"),
                     dict(say="The mood of the market. When people feel confident, they buy more risky things. "
                              "When they're scared, they sell, and look for safety.", show="Confidence or fear"),
                     dict(say="And other traders. Many people watch the same price levels, so when price reaches "
                              "them, lots of orders can arrive at once.",
                          show="Many traders watching the same levels"),
                     dict(say="Notice that you can't see any of this coming in advance. You only see the result: "
                              "the price moving. That's why we plan for being wrong.",
                          show="You see the result, not the cause"),
                 ]),
            dict(id="liquidity", chapter="What is liquidity?", kind="cards", heading="What is liquidity?", segs=[
                dict(say="Now, the second big idea: liquidity.", show=None),
                dict(say="Liquidity means how easily you can buy or sell something quickly, at a fair price, "
                         "without pushing the price around.", show="LIQUIDITY = how easily you can trade"),
                dict(say="A liquid market has lots of buyers and sellers, with many orders waiting close to the "
                         "price. Big stock indexes and major currency pairs are good examples.",
                     show="LIQUID: many orders close to the price"),
                dict(say="An illiquid market has few buyers and sellers. Think of a tiny company's shares, or a "
                         "rare collectible. You may wait a long time, or accept a worse price.",
                     show="ILLIQUID: few orders, worse prices"),
                dict(say="One simple clue is volume: how much is traded. Another is the spread from the last "
                         "lesson. Liquid markets usually have high volume and tight spreads.",
                     show="Clues: high volume and a tight spread"),
                dict(say="Liquidity also changes during the day. Even a liquid market gets thinner overnight, "
                         "on holidays, and right before big news.", show="Liquidity changes during the day"),
            ]),
            dict(id="liqcompare", chapter="Liquid vs illiquid", kind="compare", heading="Liquid vs illiquid",
                 cols=["", "Liquid market", "Illiquid market"],
                 rows=[["Buyers and sellers", "Many", "Few"],
                       ["Spread", "Usually tight", "Often wide"],
                       ["Your order", "Filled fast, near the price", "Slow, or at a worse price"],
                       ["Price moves", "Smoother", "Jumpy, with gaps"],
                       ["For beginners", "A better place to learn", "Best avoided at first"]],
                 segs=[
                     dict(rows=0, say="Let's put liquid and illiquid markets side by side."),
                     dict(rows=1, say="Buyers and sellers. A liquid market has many of both. An illiquid one has few."),
                     dict(rows=2, say="The spread. Usually tight in a liquid market, and often wide in an illiquid one."),
                     dict(rows=3, say="Your order. In a liquid market it's usually filled fast, close to the price "
                                      "you see. In an illiquid market it can be slow, or filled at a worse price."),
                     dict(rows=4, say="How the price moves. Liquid markets tend to move more smoothly. Illiquid "
                                      "markets can jump suddenly, because a single order can move them."),
                     dict(rows=5, say="So for beginners, liquid markets are a much better place to learn. Leave the "
                                      "thin, quiet ones for later, if ever."),
                 ]),
            dict(id="liqex", chapter="Example: selling in a thin market", kind="flow", fixed=True,
                 heading="Example: selling in a thin market",
                 nodes=[("Sell 1,000", "At the market"), ("300 at $50.00", "= $15,000"),
                        ("300 at $49.95", "= $14,985"), ("400 at $49.90", "= $19,960"),
                        ("Total $49,945", "$55 less than $50,000")],
                 segs=[
                     dict(upto=0, say="Here's what thin liquidity can cost, with example numbers. You want to sell "
                                      "one thousand shares right now, and the best bid is fifty dollars."),
                     dict(upto=1, say="But at fifty dollars, buyers only want three hundred shares. So three hundred "
                                      "are sold there, for fifteen thousand dollars."),
                     dict(upto=2, say="The next buyers are at forty nine dollars ninety five. Three hundred more are "
                                      "sold there, for fourteen thousand, nine hundred and eighty five dollars."),
                     dict(upto=3, say="The last four hundred are sold at forty nine dollars ninety, for nineteen "
                                      "thousand, nine hundred and sixty dollars."),
                     dict(upto=4, say="In total you receive forty nine thousand, nine hundred and forty five dollars. "
                                      "That's fifty five dollars less than if every share had sold at fifty."),
                     dict(upto=4, note="Thin liquidity: a big order moves the price against you.",
                          say="Your own order pushed the price down. In a liquid market, there would usually be "
                              "enough buyers near fifty dollars to take all one thousand shares."),
                 ]),
            dict(id="volatility", chapter="What is volatility?", kind="cards", heading="What is volatility?",
                 segs=[
                     dict(say="Now the third big idea: volatility.", show=None),
                     dict(say="Volatility means how much, and how fast, the price moves. A volatile market makes big "
                              "swings. A calm market makes small ones.",
                          show="VOLATILITY = how big and fast the swings are"),
                     dict(say="On a chart, the easiest clue is the size of the candles. Big candles with long wicks "
                              "mean high volatility. Small candles mean low volatility.",
                          show="Big candles = high volatility"),
                     dict(say="Volatility is not good or bad by itself. Some movement is needed for any trade to "
                              "make money. But too much makes it hard to control your risk.",
                          show="Not good or bad, but it changes your risk"),
                     dict(say="It also changes over time. Markets often go from calm to wild and back again, "
                              "especially around news and at the open.", show="It changes: calm, wild, calm"),
                     dict(say="Later in this course you'll meet tools that measure volatility with a number. For "
                              "now, just learn to see it.", show="For now: learn to SEE it"),
                 ]),
            dict(id="volchart", chapter="Calm vs wild on a chart", kind="pattern", heading="Calm vs wild on a chart",
                 path=[[0, .5], [4, .54], [8, .48], [12, .53], [15, .5], [18, .8], [21, .35], [24, .85], [27, .3],
                       [30, .75], [33, .45]], noise=0.02,
                 marks=[dict(kind="zone", y0=0.44, y1=0.6, x0=-0.5, x1=15.4, label="LOW VOLATILITY",
                             color="target", phase=2),
                        dict(kind="zone", y0=0.26, y1=0.9, x0=15.6, x1=33.5, label="HIGH VOLATILITY",
                             color="stop", phase=3)],
                 segs=[
                     dict(upto=16, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Here's another illustrative example. For the first part of the chart, the candles "
                              "are small, and the price barely moves."),
                     dict(phase=2, label="AN EXAMPLE PRICE CHART",
                          say="That's low volatility. The market is calm. Maybe it's a quiet time of day, or traders "
                              "are waiting for news."),
                     dict(upto=34, phase=3, label="AN EXAMPLE PRICE CHART",
                          say="Then the candles suddenly get much bigger, and the price swings hard up and down. "
                              "That's high volatility."),
                     dict(phase=3, label="AN EXAMPLE PRICE CHART",
                          say="Same market, same chart. The only thing that changed is how far the price is "
                              "swinging. And that changes how you need to trade it."),
                 ]),
            dict(id="volstops", chapter="Volatility, stops and size", kind="cards", fixed=True,
                 heading="Volatility, stops and size", segs=[
                     dict(say="Here's why volatility matters so much for your risk. These are example numbers only.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="A calm stock usually moves about fifty cents a day. A wild stock usually moves about "
                              "three dollars a day.", show="Calm: moves ~$0.50 a day. Wild: ~$3"),
                     dict(say="A stop forty cents away might be fine on the calm stock. On the wild stock, normal "
                              "noise would hit it almost at once.", show="A tight stop gets hit by normal noise"),
                     dict(say="So on a more volatile market, your stop usually needs more room. Say one dollar away "
                              "on the calm stock, but five dollars away on the wild one.",
                          show="Stop: $1 away (calm) vs $5 away (wild)"),
                     dict(say="If you want to risk fifty dollars either way, that's fifty shares of the calm stock, "
                              "but only ten shares of the wild one.",
                          show="Risk $50: 50 shares (calm) vs 10 shares (wild)"),
                     dict(say="More volatility means a wider stop and a smaller position. The risk lesson in this "
                              "course shows you exactly how to work out the size.",
                          show="More volatility = wider stop, smaller size"),
                 ]),
            dict(id="together", chapter="How they fit together", kind="cards", heading="How they fit together",
                 segs=[
                     dict(say="Now let's put all four ideas together.", show=None),
                     dict(say="Supply and demand decide the direction. Liquidity and volatility decide what the "
                              "journey feels like.", show="Supply and demand: the direction"),
                     dict(say="When liquidity is thin, a small amount of buying or selling can move the price a "
                              "lot. So thin markets are often volatile too.",
                          show="Thin liquidity often means more volatility"),
                     dict(say="Big news does both at once. Traders pull their orders before it, so liquidity drops. "
                              "Then everyone reacts, so volatility jumps.",
                          show="News: liquidity drops, volatility jumps"),
                     dict(say="That's why the calmest, most predictable conditions for a beginner are usually a "
                              "liquid market, during its busy hours, away from big news.",
                          show="Beginners: liquid, busy hours, no big news"),
                 ]),
            dict(id="mistakes", chapter="Common beginner mistakes", kind="cards", heading="Common beginner mistakes",
                 segs=[
                     dict(say="Here are the mistakes beginners make most often with these ideas.", show=None),
                     dict(say="Using the same stop distance on every market, whether it's calm or wild.",
                          show="Same stop on every market"),
                     dict(say="Trading the same size when the market gets wild, so one normal swing becomes a big "
                              "loss.", show="Same size when volatility jumps"),
                     dict(say="Buying tiny, illiquid stocks because they move a lot, and then finding it hard to "
                              "sell them at a fair price.", show="Chasing thin, jumpy markets"),
                     dict(say="And thinking a big move must continue, just because it's big. Volatility shows how "
                              "far the price moves, not where it goes next.",
                          show="Big moves don't tell you the direction"),
                 ]),
            dict(id="routine", chapter="A 1-minute market check", kind="flow", heading="A 1-minute market check",
                 nodes=[("Liquidity", "Volume and spread"), ("Volatility", "Candle size today"),
                        ("News", "Anything big coming?"), ("Adjust", "Stop room and size")],
                 segs=[
                     dict(upto=0, say="Here's a quick routine you can practise before every trade. First, liquidity. "
                                      "Is there decent volume, and is the spread normal?"),
                     dict(upto=1, say="Second, volatility. Are today's candles bigger or smaller than usual? Look at "
                                      "the last few days to see what normal is."),
                     dict(upto=2, say="Third, news. Is a big announcement coming soon? If so, expect thin liquidity "
                                      "and wild swings around it."),
                     dict(upto=3, say="Fourth, adjust. Give your stop enough room for the normal swings, and make "
                                      "your position smaller when the market is wild."),
                     dict(upto=3, note="If it all looks wrong, the best trade can be no trade.",
                          say="And if the market is thin, wild and full of news, the best trade is often no trade "
                              "at all."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Buyers are much more eager than sellers. What usually happens to the price?",
                          options=["It rises", "It falls", "Nothing"], answer=0, tag="WHO'S WINNING?"),
                     dict(text="Which market is usually more liquid?",
                          options=["A tiny company's stock", "A major currency pair", "A rare collectible"],
                          answer=1, tag="MOST LIQUID?"),
                     dict(text="Volatility jumps. What should usually happen to your position size?",
                          options=["Bigger", "Smaller", "Stay the same"], answer=1, tag="ADJUST THE SIZE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Buyers are much more eager than sellers. What usually happens "
                             "to the price? A, it rises. B, it falls. Or C, nothing.",
                          "The answer is A, it rises.",
                          "Eager buyers use up the sellers at the ask, and have to pay higher prices to get filled, "
                          "so the price moves up.") +
                       _q(1, "Question two. Which market is usually more liquid? A, a tiny company's stock. B, a "
                             "major currency pair. Or C, a rare collectible.",
                          "The answer is B, a major currency pair.",
                          "Major currency pairs have huge numbers of buyers and sellers, with tight spreads. Tiny "
                          "stocks and collectibles have few.") +
                       _q(2, "Question three. Volatility jumps. What should usually happen to your position size? "
                             "A, bigger. B, smaller. Or C, it should stay the same.",
                          "The answer is B, smaller.",
                          "Bigger swings need a wider stop. To keep the same risk in money, you trade a smaller "
                          "position.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Supply is sellers, demand is buyers. When one side is more eager, the price moves "
                         "towards the other.", show="Supply vs demand moves every price"),
                dict(say="News, the economy, the mood of the market and other traders' orders all change supply "
                         "and demand.", show="News and mood change the balance"),
                dict(say="Liquidity is how easily you can trade. Liquid markets have many orders, tight spreads "
                         "and smoother moves.", show="Liquidity: how easily you can trade"),
                dict(say="Volatility is how big and fast the swings are. You can see it in the size of the candles.",
                     show="Volatility: the size of the swings"),
                dict(say="More volatility means a wider stop and a smaller position, so your risk stays the same.",
                     show="More volatility = wider stop, smaller size"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at trading sessions: when the big markets open, "
                         "and why the time of day changes everything.",
                     show="Next: Trading Sessions: When Markets Move"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson seven.", show="See you in lesson 7"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-07  (topic 016)
    "a07_trading_sessions": dict(
        code="A-07", track="A", topics=[16], playlist=START_HERE,
        title="Trading Sessions: When Markets Move",
        titles=["Trading Sessions Explained for Beginners: Asia, London and New York",
                "When Do Markets Move? Forex Sessions and Stock Market Hours (Beginner Lesson 7)",
                "Start Here: The London-New York Overlap and the Best Hours to Practise"],
        thumb=("TRADING", "SESSIONS", "START HERE"), thumb_tag="BEGINNER LESSON 7",
        thumb_setup="orb", panel_tag="START HERE\nlesson 7",
        level="Start Here - lesson 7", seo_setup="orb",
        extra_tags=["trading sessions explained", "forex sessions for beginners", "london new york overlap",
                    "forex market hours eastern time", "stock market hours", "pre-market and after-hours trading",
                    "best time to trade forex", "asian session london session", "beginner trading course"],
        hashtags=["#tradingsessions", "#forex", "#daytrading", "#tradingforbeginners"],
        summary=("Lesson 7 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what a "
                 "trading session is, how the forex day moves from Sydney and Tokyo to London and New York, why "
                 "the London-New York overlap is usually the busiest time, how US stock market hours and "
                 "extended hours work, and how daylight saving time shifts everything. Times are approximate, "
                 "in Eastern Time; always check your broker or the exchange for current hours."),
        objectives=["What a trading session is, and why time of day matters",
                    "The four forex sessions, in approximate Eastern Time",
                    "The overlaps, and why London-New York is usually busiest",
                    "US stock market hours, pre-market and after-hours",
                    "How daylight saving shifts the times, with an example",
                    "How to pick your session, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="orb", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="The same market can feel completely different at two in the afternoon and at two in "
                              "the morning. One hour it's racing. The next, it's barely moving."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="That's not random. It depends on which part of the world is awake and trading. These "
                              "time windows are called trading sessions."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn the main sessions, when they overlap, "
                              "when US stocks open, and how to pick hours that suit you and the market."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what a trading session is, and why the time of day matters so much.",
                     show="What a session is, and why time matters"),
                dict(say="Then the four forex sessions, with approximate times in Eastern Time.",
                     show="The four forex sessions"),
                dict(say="Next, the overlaps, when two big centres are open at once.",
                     show="The overlaps, and the busiest hours"),
                dict(say="Then US stock market hours, including trading before the open and after the close.",
                     show="Stock market hours and extended hours"),
                dict(say="Finally, daylight saving time, how to pick your own session, the common mistakes, and "
                         "a quiz.", show="Daylight saving, your session, and a quiz"),
            ]),
            dict(id="whatis", chapter="What is a trading session?", kind="cards",
                 heading="What is a trading session?", segs=[
                     dict(say="Let's start with the basic idea.", show=None),
                     dict(say="A trading session is the part of the day when a big financial centre is open and "
                              "active, like Tokyo, London or New York.",
                          show="SESSION = when a big financial centre is active"),
                     dict(say="Some markets, like stock exchanges, have official opening and closing times. Others, "
                              "like forex, trade all day, but are busier when certain centres are awake.",
                          show="Official hours, or just busier hours"),
                     dict(say="When a big centre is open, more people are trading. Remember last lesson: more "
                              "traders usually means more liquidity, tighter spreads, and bigger moves.",
                          show="Open centres = more traders, more movement"),
                     dict(say="When it closes, things usually quieten down: fewer orders, wider spreads, and "
                              "smaller candles.", show="Closed = quieter, thinner, wider spreads"),
                     dict(say="All times in this lesson are approximate and in Eastern Time, which is New York time. "
                              "They shift with daylight saving, and you should always check your broker.",
                          show="Times here: approximate, Eastern Time (ET)"),
                 ]),
            dict(id="fxday", chapter="The forex day", kind="flow", fixed=True, heading="The forex day",
                 nodes=[("Sydney", "~5 PM - 2 AM ET"), ("Tokyo", "~7 PM - 4 AM ET"),
                        ("London", "~3 AM - 12 PM ET"), ("New York", "~8 AM - 5 PM ET"),
                        ("Friday 5 PM", "Closed for the weekend")],
                 segs=[
                     dict(upto=0, say="Forex trades twenty four hours a day on weekdays, because the trading day "
                                      "travels around the world. It usually opens on Sunday, around five in the "
                                      "evening Eastern Time, with Sydney."),
                     dict(upto=1, say="Next comes Tokyo, the heart of the Asian session, roughly from seven in the "
                                      "evening to four in the morning, Eastern Time."),
                     dict(upto=2, say="Then London, roughly from three in the morning to noon. London is the "
                                      "biggest forex centre in the world."),
                     dict(upto=3, say="Then New York, roughly from eight in the morning to five in the afternoon. "
                                      "Then the cycle starts again with Sydney."),
                     dict(upto=4, say="This continues until Friday at around five in the afternoon, Eastern Time, "
                                      "when forex closes for the weekend."),
                     dict(upto=4, note="Approximate Eastern Time. Times shift with daylight saving.",
                          say="These times are approximate, and different sources draw the edges a little "
                              "differently. Think of them as rough windows, not exact bells."),
                 ]),
            dict(id="sessions", chapter="The sessions side by side", kind="compare", fixed=True,
                 heading="The sessions side by side",
                 cols=["", "Approx. ET", "Often", "Busy markets"],
                 rows=[["Sydney", "5 PM - 2 AM", "Quiet start", "AUD, NZD pairs"],
                       ["Tokyo (Asia)", "7 PM - 4 AM", "Calmer, steady", "JPY, AUD pairs"],
                       ["London", "3 AM - 12 PM", "Very active", "EUR, GBP pairs"],
                       ["New York", "8 AM - 5 PM", "Active, news-driven", "USD pairs, US stocks"],
                       ["London + NY", "8 AM - 12 PM", "Usually busiest", "Most major pairs"]],
                 segs=[
                     dict(rows=0, say="Here are the sessions side by side, with approximate Eastern Times, how they "
                                      "often behave, and which markets tend to be busy."),
                     dict(rows=1, say="Sydney opens the week. It's usually the quietest. Australian and New Zealand "
                                      "dollar pairs are most active."),
                     dict(rows=2, say="Tokyo and the rest of Asia. Often calmer and steadier, with the Japanese yen "
                                      "and Australian dollar most active."),
                     dict(rows=3, say="London. Very active, with big moves in euro and British pound pairs. Many "
                                      "daily trends start here."),
                     dict(rows=4, say="New York. Active and often driven by US economic news, which is usually "
                                      "released in the morning, Eastern Time. US dollar pairs and US stocks are "
                                      "busiest."),
                     dict(rows=5, say="And the overlap, when London and New York are both open, roughly from eight "
                                      "in the morning until noon. This is usually the busiest window of the forex day."),
                 ]),
            dict(id="overlaps", chapter="Why the overlaps matter", kind="cards", fixed=True,
                 heading="Why the overlaps matter", segs=[
                     dict(say="An overlap is a time when two big sessions are open at the same time.", show=None),
                     dict(say="During the London and New York overlap, roughly eight in the morning to noon Eastern "
                              "Time, traders on both sides of the Atlantic are active together.",
                          show="London + New York: ~8 AM - 12 PM ET"),
                     dict(say="That usually means the most liquidity of the day, the tightest spreads on major "
                              "pairs, and the biggest moves.", show="Usually: most liquidity, biggest moves"),
                     dict(say="There's also a short overlap between Tokyo and London in the early morning, Eastern "
                              "Time, and Sydney and Tokyo overlap in the evening.",
                          show="Smaller overlaps: Tokyo-London, Sydney-Tokyo"),
                     dict(say="Busy doesn't mean easy. Bigger moves can mean bigger losses too, and big news often "
                              "lands during the overlap. So risk control matters even more then.",
                          show="Busy is not the same as easy"),
                 ]),
            dict(id="stocks", chapter="US stock market hours", kind="cards", fixed=True,
                 heading="US stock market hours", segs=[
                     dict(say="Stock markets work differently, because they have official opening and closing "
                              "times.", show=None),
                     dict(say="The main US stock exchanges have regular trading hours from nine thirty in the "
                              "morning to four in the afternoon, Eastern Time, Monday to Friday.",
                          show="Regular hours: 9:30 AM - 4:00 PM ET"),
                     dict(say="They close at weekends and on market holidays, and some days close early. The "
                              "exchanges publish a holiday calendar every year.",
                          show="Closed weekends and holidays"),
                     dict(say="Many brokers also offer pre-market trading, which can start as early as four in the "
                              "morning, and after-hours trading, often until about eight in the evening.",
                          show="Pre-market from ~4 AM, after-hours to ~8 PM"),
                     dict(say="In those extended hours there are far fewer traders. Spreads are often wider, and "
                              "prices can jump. Many brokers only allow certain order types then.",
                          show="Extended hours: thinner, wider, jumpier"),
                     dict(say="Exact extended hours depend on your broker, so check what yours offers before you "
                              "rely on them.", show="Check your broker's exact hours"),
                 ]),
            dict(id="daychart", chapter="A stock market day on a chart", kind="pattern",
                 heading="A stock market day on a chart",
                 path=[[0, 0.4], [3, 0.43], [5, 0.38], [7, 0.42], [8, 0.5], [10, 0.78], [12, 0.58], [14, 0.72],
                       [17, 0.64], [20, 0.69], [23, 0.63], [26, 0.68], [29, 0.62], [33, 0.86], [35, 0.8]],
                 noise=0.02, volume=True,
                 vol=[[8, 3], [9, 2.6], [10, 2.2], [11, 1.8], [12, 1.6], [32, 1.8], [33, 2], [34, 2.2], [35, 2.6]],
                 marks=[dict(kind="zone", y0=0.3, y1=0.5, x0=-0.5, x1=7.4, label="PRE-MARKET", color="muted",
                             phase=2),
                        dict(kind="seg", x0=7.5, y0=0.2, x1=7.5, y1=0.92, color="accent", dashed=True, phase=3),
                        dict(kind="text", x=11, y=0.3, text="OPEN 9:30", color="accent", phase=3),
                        dict(kind="zone", y0=0.58, y1=0.74, x0=15.5, x1=28.5, label="MIDDAY: QUIETER",
                             color="level", phase=4),
                        dict(kind="text", x=31, y=0.95, text="INTO THE CLOSE", color="target", phase=5)],
                 segs=[
                     dict(upto=8, phase=1, label="AN EXAMPLE TRADING DAY",
                          say="Here's an illustrative example of one day on a US stock, with volume bars at the "
                              "bottom. These are made-up prices, not a real stock."),
                     dict(phase=2, label="AN EXAMPLE TRADING DAY",
                          say="Before the open, in pre-market, the candles are small and the volume is low. Few "
                              "people are trading yet."),
                     dict(upto=15, phase=3, label="AN EXAMPLE TRADING DAY",
                          say="At nine thirty the regular session opens. Volume jumps, and the candles get much "
                              "bigger. The first part of the day is often the most volatile."),
                     dict(upto=29, phase=4, label="AN EXAMPLE TRADING DAY",
                          say="Around the middle of the day, things often quieten down. Smaller candles, lower "
                              "volume. Many traders call this the midday lull."),
                     dict(upto=36, phase=5, label="AN EXAMPLE TRADING DAY",
                          say="And into the close at four, activity often picks up again, as traders and funds "
                              "finish their business for the day."),
                     dict(phase=5, label="AN EXAMPLE TRADING DAY",
                          say="Not every day looks like this. But this busy open, quiet middle and busier close is a "
                              "common rhythm worth knowing."),
                 ]),
            dict(id="dst", chapter="Daylight saving time", kind="cards", fixed=True,
                 heading="Daylight saving time", segs=[
                     dict(say="Now, the thing that confuses almost everyone: daylight saving time.", show=None),
                     dict(say="Many countries move their clocks forward an hour in spring and back in autumn. But "
                              "they don't all do it on the same dates, and some, like Japan, don't do it at all.",
                          show="Clocks change on different dates, or not at all"),
                     dict(say="The US and Europe usually change their clocks a few weeks apart, in March and around "
                              "the end of October.", show="US and Europe change weeks apart"),
                     dict(say="And Australia is in the southern half of the world, so its summer time runs the "
                              "opposite way round.", show="Australia: the opposite season"),
                     dict(say="So the session times you see in Eastern Time can move by an hour during the year, "
                              "and for a few weeks the gap between two cities is different from normal.",
                          show="Session times can move by an hour"),
                     dict(say="The simple fix: use a session clock or your platform's time settings, and check "
                              "your broker's hours after every clock change.",
                          show="Use a session clock. Re-check after changes."),
                 ]),
            dict(id="tzexample", chapter="Example: your local time", kind="flow", fixed=True,
                 heading="Example: your local time",
                 nodes=[("New York", "Opens 9:30 AM ET"), ("Los Angeles", "6:30 AM local"),
                        ("Berlin", "3:30 PM, most of the year"), ("Berlin, a few weeks", "2:30 PM"),
                        ("Your city", "Work it out once")],
                 segs=[
                     dict(upto=0, say="Let's convert one time as an example: the US stock market open, nine thirty "
                                      "in the morning, New York time."),
                     dict(upto=1, say="For a trader in Los Angeles, three hours behind New York, that's six thirty "
                                      "in the morning, local time, all year round, because both cities change their "
                                      "clocks on the same dates."),
                     dict(upto=2, say="For a trader in Berlin, it's usually three thirty in the afternoon, local time."),
                     dict(upto=3, say="But for a few weeks a year, in March and around the end of October, the US and "
                                      "Europe are on different clock settings. Then the open is at two thirty in "
                                      "the afternoon in Berlin."),
                     dict(upto=4, say="So work out the key times once for your own city, write them down, and check "
                                      "them again whenever the clocks change."),
                     dict(upto=4, note="Write your local session times down. Re-check after clock changes.",
                          say="A one hour mistake can mean trading into the open when you thought it was still "
                              "quiet. Getting this right is part of your preparation."),
                 ]),
            dict(id="othermkts", chapter="Crypto and futures", kind="cards", heading="Crypto and futures", segs=[
                dict(say="What about markets that never close?", show=None),
                dict(say="Crypto trades all day, every day. But it's still usually busier when traders in Europe "
                         "and America are awake, and quieter at weekends.",
                     show="Crypto: 24/7, but busier at some hours"),
                dict(say="Many futures markets trade nearly around the clock on weekdays, with a short break each "
                         "day. Their busiest hours usually line up with the related stock or commodity market.",
                     show="Futures: nearly 24 hours, with a daily break"),
                dict(say="Exact futures hours are different for each contract, so always check the exchange's "
                         "schedule.", show="Check each contract's schedule"),
                dict(say="The lesson is the same everywhere: a market being open doesn't mean it's active. Know "
                         "when your market is busy, and when it's thin.", show="Open is not the same as active"),
            ]),
            dict(id="pick", chapter="Picking your session", kind="cards", heading="Picking your session", segs=[
                dict(say="So which session should you trade? Here's how to decide.", show=None),
                dict(say="Start with your life. Choose hours when you're awake, alert, and free to focus. "
                         "Trading tired, at three in the morning, is a recipe for mistakes.",
                     show="Hours when you're awake and focused"),
                dict(say="Then match the market to those hours. If you're free in the European morning, euro and "
                         "pound pairs are active. If you're free in the US morning, US stocks and dollar pairs are.",
                     show="Match the market to your hours"),
                dict(say="Pick one session and stick with it for a while. Each session has its own rhythm, and "
                         "you learn it by watching it again and again.",
                     show="One session, again and again"),
                dict(say="And practise on a demo account in that same session, so you get used to its speed "
                         "before risking real money.", show="Practise on demo in that session"),
            ]),
            dict(id="mistakes", chapter="Common beginner mistakes", kind="cards", heading="Common beginner mistakes",
                 segs=[
                     dict(say="Here are the mistakes beginners make most often with sessions.", show=None),
                     dict(say="Trading a market in its dead hours, then wondering why nothing moves, or why the "
                              "spread is so wide.", show="Trading a market in its dead hours"),
                     dict(say="Jumping in during the first wild minutes of the open, before the price has settled.",
                          show="Jumping in at the first wild minutes"),
                     dict(say="Forgetting about daylight saving, and getting the open time wrong by an hour.",
                          show="Getting the time wrong by an hour"),
                     dict(say="Holding a trade over the weekend or overnight without a plan, and getting caught by "
                              "a gap when the market reopens.", show="Holding through closes without a plan"),
                     dict(say="And trading every session, all day and night. More screen time usually means more "
                              "tired decisions, not more profit.", show="Trading all day and all night"),
                 ]),
            dict(id="routine", chapter="Your session plan", kind="flow", heading="Your session plan",
                 nodes=[("Choose", "One session"), ("Write down", "Your local times"),
                        ("Check", "News for today"), ("Trade or wait", "Only in your window"),
                        ("Review", "What did it do?")],
                 segs=[
                     dict(upto=0, say="Here's a simple session plan to practise. First, choose one session that "
                                      "fits your life and your market."),
                     dict(upto=1, say="Second, write down its open and close in your own local time, and check them "
                                      "after every clock change."),
                     dict(upto=2, say="Third, before you start, check the news calendar for big announcements in "
                                      "your session."),
                     dict(upto=3, say="Fourth, only look for trades inside your window. When it ends, you're done "
                                      "for the day."),
                     dict(upto=4, say="And fifth, review. Write a line about how the session behaved: busy, quiet, "
                                      "trending or choppy. Over time, you'll learn its rhythm."),
                     dict(upto=4, note="One session, a fixed window, and a short review.",
                          say="This simple habit keeps you trading when the market is active, and resting when "
                              "it's not."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which overlap is usually the busiest time in forex?",
                          options=["Sydney + Tokyo", "London + New York", "Friday night"], answer=1,
                          tag="BUSIEST OVERLAP?"),
                     dict(text="Regular US stock market hours are about...",
                          options=["9:30 AM - 4 PM ET", "Midnight - 8 AM ET", "24 hours a day"], answer=0,
                          tag="WHEN DO STOCKS TRADE?"),
                     dict(text="In pre-market and after-hours, spreads are often...",
                          options=["Tighter", "Wider", "Exactly the same"], answer=1, tag="EXTENDED HOURS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which overlap is usually the busiest time in forex? A, Sydney "
                             "and Tokyo. B, London and New York. Or C, Friday night.",
                          "The answer is B, London and New York.",
                          "When the two biggest centres are open together, roughly eight in the morning to noon "
                          "Eastern Time, liquidity and movement are usually at their highest.") +
                       _q(1, "Question two. Regular US stock market hours are about what? A, nine thirty in the "
                             "morning to four in the afternoon, Eastern Time. B, midnight to eight in the morning. "
                             "Or C, twenty four hours a day.",
                          "The answer is A, nine thirty to four, Eastern Time.",
                          "That's the regular session, Monday to Friday. Some brokers also offer extended hours "
                          "before and after it.") +
                       _q(2, "Question three. In pre-market and after-hours trading, spreads are often what? A, "
                             "tighter. B, wider. Or C, exactly the same.",
                          "The answer is B, wider.",
                          "Far fewer people trade outside regular hours, so there are fewer orders near the price, "
                          "and the spread is often wider.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A trading session is when a big financial centre is open and active. More traders "
                         "means more liquidity and bigger moves.", show="Sessions: when big centres are active"),
                dict(say="The forex day runs from Sydney and Tokyo to London and New York, from Sunday evening "
                         "to Friday evening, Eastern Time.", show="Sydney, Tokyo, London, New York"),
                dict(say="The London and New York overlap, roughly eight to noon Eastern Time, is usually the "
                         "busiest window.", show="London + New York: usually busiest"),
                dict(say="US stocks trade from nine thirty to four Eastern Time, with thinner extended hours "
                         "before and after.", show="US stocks: 9:30 AM - 4 PM ET"),
                dict(say="Times shift with daylight saving. Pick one session, write down your local times, and "
                         "check them often.", show="Times shift: write yours down, re-check"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we enter the danger zone: leverage and margin, and why "
                         "they wipe out so many new traders.", show="Next: Leverage and Margin: the Danger Zone"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson eight.", show="See you in lesson 8"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-08  (topic 018)
    "a08_leverage_margin": dict(
        code="A-08", track="A", topics=[18], playlist=START_HERE,
        title="Leverage and Margin: the Danger Zone",
        titles=["Leverage and Margin Explained for Complete Beginners (the Danger Zone)",
                "What Is Leverage? Margin and Margin Calls Simply Explained (Beginner Lesson 8)",
                "Start Here: Why Leverage Wipes Out New Traders, and How to Stay Safe"],
        thumb=("LEVERAGE", "& MARGIN", "DANGER ZONE"), thumb_tag="BEGINNER LESSON 8",
        thumb_setup="fakeout", panel_tag="START HERE\nlesson 8",
        level="Start Here - lesson 8", seo_setup=None,
        extra_tags=["leverage explained", "what is margin in trading", "margin call explained",
                    "leverage for beginners", "how leverage works", "forex leverage risk", "stop out level",
                    "trading on margin", "beginner trading course"],
        hashtags=["#leverage", "#margin", "#riskmanagement", "#tradingforbeginners"],
        summary=("Lesson 8 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what "
                 "leverage and margin are, how leverage multiplies gains and losses, what a margin call and a "
                 "stop out are, and how you can lose more than your deposit. All numbers are example numbers; "
                 "leverage limits and margin rules differ by broker and country, so always check yours. Includes "
                 "a chart example, safety rules, common mistakes and a practice quiz."),
        objectives=["What leverage is, with example numbers",
                    "How leverage multiplies gains AND losses",
                    "What margin is, and what free margin means",
                    "Margin calls and stop outs, step by step",
                    "How to size by risk, not by the leverage on offer",
                    "Safety rules, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="fakeout", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Many new traders don't lose their account because they picked the wrong direction. "
                              "They lose it because a small move became a huge loss."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="The reason is almost always the same: leverage. It's offered everywhere, it sounds "
                              "exciting, and it's the fastest way to empty an account."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today we enter the danger zone. You'll learn what "
                              "leverage and margin are, what a margin call is, and how to stay safe."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what leverage is, with simple example numbers.", show="What leverage is"),
                dict(say="Then how it multiplies your results, in both directions.",
                     show="How it multiplies gains AND losses"),
                dict(say="Next, margin: the deposit that leverage is built on.", show="What margin is"),
                dict(say="Then margin calls and stop outs, and how you can lose more than you put in.",
                     show="Margin calls, stop outs, and big losses"),
                dict(say="Finally, how to size your trades safely, the common mistakes, and a quiz.",
                     show="Safe sizing, mistakes, and a quiz"),
            ]),
            dict(id="whatis", chapter="What is leverage?", kind="cards", heading="What is leverage?", segs=[
                dict(say="Let's start with the word itself.", show=None),
                dict(say="Leverage means controlling a position that's bigger than the money you actually put "
                         "in. The rest is, in effect, borrowed from your broker.",
                     show="LEVERAGE = a position bigger than your money"),
                dict(say="It's usually written as a ratio, like ten to one. That means each dollar of your own "
                         "money controls ten dollars of the market.", show="10:1 = each $1 controls $10"),
                dict(say="You'll find leverage in forex, in futures, in margin accounts for stocks, and on many "
                         "crypto platforms.", show="Forex, futures, margin accounts, crypto"),
                dict(say="How much leverage you can get depends on the market, the broker and the rules in your "
                         "country. Regulators often set limits for beginners. Check what applies to you.",
                     show="Limits depend on broker and country"),
                dict(say="Leverage is a tool. But it's a sharp one, and it cuts both ways.",
                     show="A sharp tool that cuts both ways"),
            ]),
            dict(id="multiply", chapter="How leverage multiplies", kind="flow", fixed=True,
                 heading="How leverage multiplies",
                 nodes=[("Your money", "$1,000"), ("Leverage 10:1", "Position $10,000"),
                        ("Price +1%", "+$100 = +10% for you"), ("Price -1%", "-$100 = -10% for you")],
                 segs=[
                     dict(upto=0, say="Let's see it with example numbers. You have one thousand dollars of your own "
                                      "money in the account."),
                     dict(upto=1, say="With ten to one leverage, you open a position worth ten thousand dollars."),
                     dict(upto=2, say="The price rises by just one percent. One percent of ten thousand is one "
                                      "hundred dollars. That's a ten percent gain on your own thousand."),
                     dict(upto=3, say="But if the price falls by one percent instead, you lose one hundred dollars. "
                                      "That's ten percent of your money, gone, on a one percent move."),
                     dict(upto=3, note="Leverage multiplies the move: here, 1% becomes 10%.",
                          say="Leverage didn't change the market. It changed how much each small move hits your "
                              "account. Here, it multiplied everything by ten."),
                 ]),
            dict(id="table", chapter="The same move, three accounts", kind="compare", fixed=True,
                 heading="A 2% move with $1,000 of your money",
                 cols=["", "No leverage", "10:1", "50:1"],
                 rows=[["Position size", "$1,000", "$10,000", "$50,000"],
                       ["2% move for you", "+$20", "+$200", "+$1,000"],
                       ["2% move against you", "-$20", "-$200", "-$1,000"],
                       ["Of your money", "-2%", "-20%", "-100%"]],
                 segs=[
                     dict(rows=0, say="Now let's compare three traders, each with one thousand dollars of their own "
                                      "money, and the same two percent price move. Example numbers."),
                     dict(rows=1, say="The first uses no leverage: a one thousand dollar position. The second uses "
                                      "ten to one: ten thousand dollars. The third uses fifty to one: fifty thousand "
                                      "dollars."),
                     dict(rows=2, say="If the price moves two percent in their favour, they make twenty dollars, two "
                                      "hundred dollars, and one thousand dollars. That's the part the adverts show you."),
                     dict(rows=3, say="If it moves two percent against them, they lose twenty dollars, two hundred "
                                      "dollars, and one thousand dollars."),
                     dict(rows=4, say="Look at the last row. The first trader lost two percent. The second lost a "
                                      "fifth of the account. The third lost everything, on a move that happens all "
                                      "the time."),
                 ]),
            dict(id="margin", chapter="What is margin?", kind="cards", fixed=True, heading="What is margin?",
                 segs=[
                     dict(say="Leverage is built on something called margin. Example numbers again.", show=None),
                     dict(say="Margin is the deposit your broker sets aside from your account to keep a leveraged "
                              "position open. It's not a fee. It's your money, held as security.",
                          show="MARGIN = a deposit held as security"),
                     dict(say="With ten to one leverage, the margin is one tenth of the position. So a ten thousand "
                              "dollar position needs one thousand dollars of margin.",
                          show="10:1 → $10,000 position needs $1,000"),
                     dict(say="Your equity is your account value right now, including open profits and losses. "
                              "Free margin is the equity that isn't being used as a deposit.",
                          show="EQUITY = account value now. FREE MARGIN = spare"),
                     dict(say="As a trade loses money, your equity falls, and your free margin shrinks. When it runs "
                              "out, the trouble starts.", show="Losses eat your free margin"),
                     dict(say="Every broker sets its own margin rules, and they can change, especially in wild "
                              "markets. Always read your broker's margin page.",
                          show="Margin rules differ. Read your broker's."),
                 ]),
            dict(id="margincall", chapter="Margin call and stop out", kind="flow", fixed=True,
                 heading="Margin call and stop out",
                 nodes=[("Start", "$2,000 equity, $10,000 position"), ("Price -5%", "-$500: equity $1,500"),
                        ("Price -10%", "Equity $1,000: margin call"), ("Price -15%", "Equity $500: stop out"),
                        ("Result", "-$1,500, closed for you")],
                 segs=[
                     dict(upto=0, say="Let's walk through a margin call with example numbers. You have two thousand "
                                      "dollars and open a ten thousand dollar position at ten to one. One thousand "
                                      "dollars is held as margin."),
                     dict(upto=1, say="The price falls five percent. You're down five hundred dollars, so your equity "
                                      "is now one thousand five hundred."),
                     dict(upto=2, say="It falls ten percent. Now you're down one thousand dollars, and your equity "
                                      "has fallen to the margin your position needs. In this example, that's where the "
                                      "broker sends a margin call: a warning to add money or reduce the position."),
                     dict(upto=3, say="It falls fifteen percent. Your equity is down to five hundred dollars. In this "
                                      "example, that's the broker's stop out level, so it closes your position for you."),
                     dict(upto=4, say="You've lost one thousand five hundred dollars, three quarters of your account, "
                                      "on a fifteen percent move. And the broker chose the exit, not you."),
                     dict(upto=4, note="Example levels only. Every broker sets its own margin call and stop out rules.",
                          say="Brokers set these levels differently, and some close trades without any warning at "
                              "all. Never rely on a margin call as your safety net."),
                 ]),
            dict(id="chart", chapter="The same trade on a chart", kind="pattern", fixed=True,
                 heading="The same trade on a chart",
                 path=[[0, 0.55], [5, 0.7], [8, 0.62], [11, 0.82], [12, 0.8], [16, 0.66], [18, 0.72], [22, 0.38],
                       [24, 0.47], [28, 0.21], [29, 0.17]], noise=0.025,
                 marks=[dict(kind="hline", y=0.8, label="ENTRY", color="entry", x0=11.5, phase=1),
                        dict(kind="hline", y=0.72, label="YOUR STOP -2%", color="stop", dashed=True, x0=11.5,
                             phase=2),
                        dict(kind="hline", y=0.40, label="MARGIN CALL -10%", color="accent", x0=11.5, phase=3),
                        dict(kind="hline", y=0.20, label="STOP OUT -15%", color="down", x0=11.5, phase=4)],
                 segs=[
                     dict(upto=13, phase=1, label="EXAMPLE: 10:1 LEVERAGE",
                          say="Here's that same trade on an illustrative example chart. You buy at the blue entry "
                              "line, with ten thousand dollars of position on two thousand dollars of money."),
                     dict(upto=17, phase=2, label="EXAMPLE: 10:1 LEVERAGE",
                          say="A careful trader puts a stop loss here, two percent below the entry. When it's hit, "
                              "they lose two hundred dollars, a planned loss of ten percent of the account."),
                     dict(upto=23, phase=3, label="EXAMPLE: 10:1 LEVERAGE",
                          say="A trader with no stop keeps holding and hoping. At ten percent down, the margin call "
                              "arrives. One thousand dollars is already gone."),
                     dict(upto=30, phase=4, label="EXAMPLE: 10:1 LEVERAGE",
                          say="At fifteen percent down, the broker closes the trade at the stop out level. One "
                              "thousand five hundred dollars lost."),
                     dict(phase=4, label="EXAMPLE: 10:1 LEVERAGE",
                          say="Same chart, same entry. The stop turned a disaster into a small, planned loss. And in "
                              "real life, ten to one on two thousand dollars is still a big position for a beginner."),
                 ]),
            dict(id="morethan", chapter="Losing more than your deposit", kind="cards",
                 heading="Losing more than your deposit", segs=[
                     dict(say="Here's the part that shocks people. With leverage, you can sometimes lose more money "
                              "than you put in.", show=None),
                     dict(say="Prices don't always move smoothly. After a weekend, or after shock news, a market can "
                              "open far away from where it closed. That jump is called a gap.",
                          show="GAP: the price jumps past your levels"),
                     dict(say="If the price gaps past your stop, or past the stop out level, your trade is closed at "
                              "the next available price, which can be much worse.",
                          show="Stops can be filled at a worse price"),
                     dict(say="With enough leverage, that loss can be bigger than your whole account. Then your "
                              "balance goes negative, and you may owe the broker money.",
                          show="⚠  The balance can go below zero"),
                     dict(say="Some brokers and some countries offer negative balance protection for retail "
                              "traders. Many don't, especially for futures. Find out which applies to you.",
                          show="Negative balance protection? Check."),
                 ]),
            dict(id="where", chapter="Where you'll meet leverage", kind="cards",
                 heading="Where you'll meet leverage", segs=[
                     dict(say="Leverage shows up in different forms, depending on the market. Here's where you'll "
                              "meet it.", show=None),
                     dict(say="In forex and similar products, the broker lets you open positions many times bigger "
                              "than your deposit. The leverage is often shown right on the order ticket.",
                          show="Forex: big positions on a small deposit"),
                     dict(say="In futures, as you saw in lesson four, every contract needs a margin deposit that's "
                              "only a small part of its value. The leverage is built in.",
                          show="Futures: leverage built into every contract"),
                     dict(say="With stocks, a margin account lets you borrow money from the broker to buy more "
                              "shares. You pay interest on what you borrow, every day you hold it.",
                          show="Stocks: borrowing on margin, with interest"),
                     dict(say="And many crypto platforms offer very high leverage, where a position is closed "
                              "automatically, or liquidated, after a fairly small move against you.",
                          show="Crypto: high leverage, fast liquidation"),
                     dict(say="Holding leveraged positions overnight often costs money too, through interest or "
                              "financing fees. We'll look at costs in the next lesson.",
                          show="Leverage often costs interest or fees"),
                 ]),
            dict(id="whyhurts", chapter="Why leverage hurts beginners", kind="cards",
                 heading="Why leverage hurts beginners", segs=[
                     dict(say="Why does leverage hurt beginners so much more than experienced traders?", show=None),
                     dict(say="Because normal price noise becomes huge. A small wiggle that means nothing on the "
                              "chart can take a big bite out of a leveraged account.",
                          show="Normal noise becomes a big loss"),
                     dict(say="Because losses grow faster than you can think. Fear and panic arrive, and decisions "
                              "get worse.", show="Fast losses lead to panic"),
                     dict(say="Because the recovery maths is brutal. Lose half your account, and you need to double "
                              "what's left just to get back to where you started.",
                          show="Lose 50%? You need +100% to recover"),
                     dict(say="And because brokers often advertise high leverage as a feature. It's not a gift. "
                              "It's extra risk you're allowed to take.", show="High leverage is not a gift"),
                 ]),
            dict(id="sizing", chapter="Size by risk, not by leverage", kind="cards", fixed=True,
                 heading="Size by risk, not by leverage", segs=[
                     dict(say="So how do careful traders use leverage? They mostly ignore how much is on offer. "
                              "Example numbers only.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="They start with risk. Say your account is one thousand dollars, and you'll risk one "
                              "percent on a trade. That's ten dollars.",
                          show="$1,000 account, risk 1% = $10"),
                     dict(say="Your chart says the stop belongs two percent below your entry.",
                          show="Stop: 2% below entry"),
                     dict(say="Ten dollars divided by two percent is a position of five hundred dollars. That's only "
                              "half your account. You don't need any leverage at all.",
                          show="$10 ÷ 2% = $500 position: no leverage needed"),
                     dict(say="The leverage your broker offers is just the most you're allowed to use. Your risk "
                              "rule decides how much you actually use.",
                          show="Your risk rule decides the size"),
                     dict(say="We covered this in the risk lesson on fixed and percentage risk. It's the most "
                              "important habit in this whole course.", show="Risk first, always"),
                 ]),
            dict(id="mistakes", chapter="Common beginner mistakes", kind="cards", heading="Common beginner mistakes",
                 segs=[
                     dict(say="Here are the leverage mistakes that wipe out the most accounts.", show=None),
                     dict(say="Using the maximum leverage available, just because the broker offers it.",
                          show="Using the maximum, because it's there"),
                     dict(say="Trading without a stop loss, and letting the margin call decide the exit.",
                          show="No stop: letting the broker decide"),
                     dict(say="Adding money to a losing trade after a margin call, hoping it turns around.",
                          show="Adding money to save a loser"),
                     dict(say="Opening several leveraged trades at once that all move together, so one bad move "
                              "hits them all.", show="Many trades that move together"),
                     dict(say="And holding big leveraged positions over the weekend or through major news, where "
                              "gaps are most likely.", show="Holding through weekends and big news"),
                 ]),
            dict(id="rules", chapter="Safety rules", kind="flow", heading="Safety rules",
                 nodes=[("Demo first", "Learn with no risk"), ("Risk first", "Small % per trade"),
                        ("Always a stop", "Your exit, not theirs"), ("Low leverage", "Far below the max"),
                        ("Know the rules", "Read the margin page")],
                 segs=[
                     dict(upto=0, say="Here are five safety rules for leverage. One: learn on a demo account first, "
                                      "where a margin call costs you nothing but a lesson."),
                     dict(upto=1, say="Two: decide your risk per trade first, as a small percentage of your account, "
                                      "and size your position from that."),
                     dict(upto=2, say="Three: always use a stop loss, so you choose the exit, not your broker."),
                     dict(upto=3, say="Four: if you use leverage, use far less than the maximum on offer."),
                     dict(upto=4, say="Five: read your broker's margin rules: the margin needed, the margin call level, "
                                      "the stop out level, and whether you have negative balance protection."),
                     dict(upto=4, note="Leverage can't make a bad plan good. It only makes results bigger.",
                          say="Remember: leverage can't turn a bad plan into a good one. It only makes the results "
                              "bigger, good or bad."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="$1,000 of your money at 10:1. How big is the position?",
                          options=["$100", "$1,000", "$10,000"], answer=2, tag="POSITION SIZE?"),
                     dict(text="Your $10,000 position (on $1,000) falls 1%. How much of YOUR money is lost?",
                          options=["1%", "10%", "100%"], answer=1, tag="HOW MUCH LOST?"),
                     dict(text="What is a margin call?",
                          options=["A bonus from your broker", "A warning your equity is too low",
                                   "A new trading strategy"], answer=1, tag="MARGIN CALL?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You have one thousand dollars of your own money, and use ten "
                             "to one leverage. How big is the position? A, one hundred dollars. B, one thousand "
                             "dollars. Or C, ten thousand dollars.",
                          "The answer is C, ten thousand dollars.",
                          "Ten to one means each dollar of your money controls ten dollars of the market. One "
                          "thousand times ten is ten thousand.") +
                       _q(1, "Question two. That ten thousand dollar position falls one percent. How much of your "
                             "own money is lost? A, one percent. B, ten percent. Or C, one hundred percent.",
                          "The answer is B, ten percent.",
                          "One percent of ten thousand dollars is one hundred dollars, and one hundred dollars is "
                          "ten percent of your one thousand.") +
                       _q(2, "Question three. What is a margin call? A, a bonus from your broker. B, a warning that "
                             "your equity is too low. Or C, a new trading strategy.",
                          "The answer is B, a warning that your equity is too low.",
                          "Your losses have eaten into the margin your positions need. You must add money or reduce "
                          "the position, or the broker may close it for you.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Leverage lets you control a position bigger than your money. Ten to one means each "
                         "dollar controls ten.", show="Leverage: a position bigger than your money"),
                dict(say="It multiplies gains and losses by the same amount. A small move against you can become "
                         "a big loss.", show="It multiplies gains AND losses"),
                dict(say="Margin is the deposit held to keep the trade open. When losses eat your free margin, "
                         "you get a margin call, and then a stop out.", show="Margin call, then stop out"),
                dict(say="Gaps can make you lose more than your deposit, so know your broker's rules.",
                     show="You can lose more than your deposit"),
                dict(say="Size every trade from your risk rule and your stop, not from the leverage on offer.",
                     show="Size by risk, not by leverage"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at the costs that eat into every trade, "
                         "slippage, and how to practise properly with paper trading.",
                     show="Next: Trading Costs, Slippage and Paper Trading"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson nine.", show="See you in lesson 9"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-09  (topics 019, 020)
    "a09_costs_slippage_paper_trading": dict(
        code="A-09", track="A", topics=[19, 20], playlist=START_HERE,
        title="Trading Costs, Slippage and Paper Trading",
        titles=["Trading Costs, Slippage and Paper Trading Explained for Complete Beginners",
                "The Hidden Costs of Trading: Commissions, Spread, Slippage (Beginner Lesson 9)",
                "Start Here: How to Paper Trade Properly, and What Trading Really Costs"],
        thumb=("COSTS &", "SLIPPAGE", "START HERE"), thumb_tag="BEGINNER LESSON 9",
        thumb_setup="breakout_retest", panel_tag="START HERE\nlesson 9",
        level="Start Here - lesson 9", seo_setup=None,
        extra_tags=["trading costs explained", "what is slippage", "slippage in trading", "commission vs spread",
                    "paper trading for beginners", "demo account trading", "how to paper trade",
                    "hidden costs of trading", "beginner trading course"],
        hashtags=["#tradingcosts", "#slippage", "#papertrading", "#tradingforbeginners"],
        summary=("Lesson 9 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn the four "
                 "main trading costs (commissions, the spread, slippage and other fees), how slippage happens, "
                 "how small costs add up over many trades, and how to paper trade properly on a demo account "
                 "before risking real money. Costs differ by broker and market, so all numbers are example "
                 "numbers. Includes a chart example, worked examples and a practice quiz."),
        objectives=["The four main trading costs",
                    "What slippage is, and when it happens",
                    "A full round-trip cost, with example numbers",
                    "How small costs add up over many trades",
                    "What paper trading is, and how it differs from real trading",
                    "How to paper trade properly, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Imagine two traders who take exactly the same trades. One ends the month with a "
                              "profit. The other ends with a loss. The only difference is what they paid to trade."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Trading costs are small on each trade, so beginners ignore them. But they add up "
                              "quietly, and they can turn a good plan into a losing one."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn what trading really costs, what "
                              "slippage is, and how to practise safely with paper trading before you risk real money."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, the four main costs of trading.", show="The four main trading costs"),
                dict(say="Then slippage: what it is, and when it happens most.", show="Slippage, and when it happens"),
                dict(say="Next, a full worked example of what one trade really costs, in and out.",
                     show="One trade's full cost, with example numbers"),
                dict(say="Then how those small costs add up over a month of trading.", show="How costs add up"),
                dict(say="And finally, paper trading: what it is, how to do it properly, and when to move on.",
                     show="Paper trading, done properly, and a quiz"),
            ]),
            dict(id="four", chapter="The four main costs", kind="cards", heading="The four main costs", segs=[
                dict(say="Every trade has costs, even when a broker says it's free. Here are the four main ones.",
                     show=None),
                dict(say="One: commissions. A fee your broker charges for each trade. It might be a fixed amount, "
                         "or an amount per share, per contract, or per lot.", show="1. COMMISSIONS: a fee per trade"),
                dict(say="Two: the spread. As you learned in lesson five, you buy at the ask and sell at the bid, "
                         "and the gap is a cost on every trade.", show="2. THE SPREAD: buy at the ask, sell at the bid"),
                dict(say="Three: slippage. The difference between the price you expected and the price you "
                         "actually got.", show="3. SLIPPAGE: expected price vs real fill"),
                dict(say="Four: other fees. Interest or financing for holding leveraged trades overnight, fees for "
                         "data or platforms, exchange fees, and currency conversion.",
                     show="4. OTHER FEES: overnight, data, conversion"),
                dict(say="Every broker publishes its costs. They differ a lot and change over time, so always read "
                         "your broker's pricing page. Taxes are separate, and depend on where you live.",
                     show="Read your broker's pricing page"),
            ]),
            dict(id="roundtrip", chapter="Round trips", kind="cards", heading="Round trips", segs=[
                dict(say="One idea makes costs much easier to understand: the round trip.", show=None),
                dict(say="Every trade has two halves. You get in, and later you get out. Together, that's called "
                         "a round trip.", show="ROUND TRIP = in + out"),
                dict(say="Many costs are paid on both halves. A commission per trade is often charged when you "
                         "enter, and again when you exit.", show="Many costs are paid twice"),
                dict(say="The spread is paid once per round trip, because you buy at the higher price and sell at "
                         "the lower one.", show="The spread: once per round trip"),
                dict(say="And slippage can happen on either half, especially when you exit fast, at a stop loss.",
                     show="Slippage: on the way in, or out"),
                dict(say="So always think about the cost of the whole round trip, not just the entry.",
                     show="Count the whole round trip"),
            ]),
            dict(id="slippage", chapter="What is slippage?", kind="cards", heading="What is slippage?", segs=[
                dict(say="Now let's look closer at slippage, because it surprises a lot of beginners.", show=None),
                dict(say="Slippage happens when your order is filled at a different price from the one you "
                         "expected. Usually that means a worse price.", show="SLIPPAGE = filled at a different price"),
                dict(say="It happens because prices move while your order travels to the market. In a fast "
                         "market, the best price can be gone in a split second.", show="The price moved before your fill"),
                dict(say="It also happens when there aren't enough orders at the best price, like the thin market "
                         "example from lesson six.", show="Not enough orders at the best price"),
                dict(say="Slippage is most common around big news, at the open, in thin markets, and when stop "
                         "losses are hit in a fast move.", show="Worst: news, the open, thin markets, stops"),
                dict(say="Sometimes slippage goes in your favour. But you should plan for it to cost you.",
                     show="Plan for it to cost you"),
            ]),
            dict(id="slipchart", chapter="Slippage on a chart", kind="pattern", fixed=True,
                 heading="Slippage on a chart",
                 path=[[0, 0.45], [3, 0.55], [6, 0.42], [9, 0.55], [12, 0.43], [15, 0.54], [16, 0.56], [17, 0.82],
                       [20, 0.72], [24, 0.86], [27, 0.78], [30, 0.9]], noise=0.025,
                 marks=[dict(kind="hline", y=0.58, label="CLICKED AT 50.00", color="entry", x0=10, phase=2),
                        dict(kind="hline", y=0.66, label="FILLED AT 50.08", color="stop", x0=10, phase=3),
                        dict(kind="measure", x=14, y0=0.58, y1=0.66, label="SLIPPAGE", phase=3)],
                 segs=[
                     dict(upto=16, phase=1, label="EXAMPLE NUMBERS",
                          say="Here's an illustrative example chart with example numbers. The price has been moving "
                              "sideways, just under fifty dollars."),
                     dict(upto=18, phase=2, label="EXAMPLE NUMBERS",
                          say="Suddenly, a big candle shoots higher. You click buy with a market order when you see "
                              "fifty dollars on the screen."),
                     dict(phase=3, label="EXAMPLE NUMBERS",
                          say="But the price was moving so fast that your order was filled at fifty dollars and "
                              "eight cents. That eight cent difference is slippage. The gap is drawn bigger here so "
                              "you can see it."),
                     dict(upto=31, phase=3, label="EXAMPLE NUMBERS",
                          say="On one hundred shares, that's eight dollars more than you planned to pay. Your trade "
                              "might still work out, but it starts further behind."),
                 ]),
            dict(id="orders", chapter="Market vs limit orders", kind="compare", heading="Market vs limit orders",
                 cols=["", "Market order", "Limit order"],
                 rows=[["What it says", "Fill me now", "Only at my price or better"],
                       ["Fill", "Almost always", "Only if price gets there"],
                       ["Price", "Can slip", "No worse than your limit"],
                       ["Main risk", "Paying more than expected", "Missing the trade"]],
                 segs=[
                     dict(rows=0, say="One way to control slippage is the type of order you use. Orders get their own "
                                      "lesson later in Start Here, but here's a first look."),
                     dict(rows=1, say="A market order says: fill me now, at the best price available. A limit order "
                                      "says: fill me only at my price, or better."),
                     dict(rows=2, say="A market order almost always gets filled. A limit order only gets filled if "
                                      "the price reaches your level."),
                     dict(rows=3, say="A market order can slip, especially in a fast market. A limit order can't be "
                                      "filled at a worse price than your limit."),
                     dict(rows=4, say="So the trade-off is simple. With a market order, you risk paying more. With a "
                                      "limit order, you risk missing the trade completely."),
                 ]),
            dict(id="example", chapter="Example: one trade's full cost", kind="flow", fixed=True,
                 heading="Example: one trade's full cost",
                 nodes=[("Fees", "Commission: $1 + $1 = $2"), ("Spread", "$0.05 × 100 = $5"),
                        ("Slippage", "$0.03 × 100 = $3"), ("Total cost", "$10"), ("Vs your risk", "$10 of $50 = 20%")],
                 segs=[
                     dict(upto=0, say="Let's add up one full round trip, with example numbers. You trade one hundred "
                                      "shares. Your broker charges one dollar per trade, so in and out costs two dollars."),
                     dict(upto=1, say="The spread is five cents. Times one hundred shares, that's five dollars."),
                     dict(upto=2, say="Your stop loss is hit in a fast move, and you're filled three cents worse than "
                                      "your stop. Times one hundred shares, that's three dollars of slippage."),
                     dict(upto=3, say="Add them up: two, plus five, plus three. This one trade cost you ten dollars."),
                     dict(upto=4, say="Now say you planned to risk fifty dollars on this trade. Ten dollars of costs "
                                      "is twenty percent of your planned risk."),
                     dict(upto=4, note="Example numbers. Your own costs depend on your broker and market.",
                          say="That's why careful traders include costs when they plan a trade, and why very small "
                              "targets are so hard to make work."),
                 ]),
            dict(id="addup", chapter="How costs add up", kind="cards", fixed=True, heading="How costs add up",
                 segs=[
                     dict(say="Ten dollars doesn't sound like much. So let's see what happens over a month. Example "
                              "numbers only.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Say you take five trades a day, like the one we just costed, on twenty trading days.",
                          show="5 trades a day × 20 days = 100 trades"),
                     dict(say="One hundred trades, at ten dollars each, is one thousand dollars of costs in a single "
                              "month.", show="100 trades × $10 = $1,000 a month"),
                     dict(say="Your trading has to earn that thousand dollars back before you make a single cent of "
                              "profit.", show="You must earn that back first"),
                     dict(say="Trade less often, and the same costs shrink a lot. This is one reason why more trades "
                              "is not the same as more profit.", show="Fewer trades = lower costs"),
                 ]),
            dict(id="winloss", chapter="Costs hit wins and losses", kind="compare", fixed=True,
                 heading="Costs hit wins and losses",
                 cols=["", "A winning trade", "A losing trade"],
                 rows=[["Before costs", "+$30", "-$50"],
                       ["Costs", "-$10", "-$10"],
                       ["After costs", "+$20", "-$60"],
                       ["The effect", "The win shrinks by a third", "The loss grows by a fifth"]],
                 segs=[
                     dict(rows=0, say="Here's another way to see it. Costs make every win smaller, and every loss "
                                      "bigger. Example numbers again."),
                     dict(rows=1, say="Before costs, the winning trade made thirty dollars. The losing trade lost "
                                      "fifty dollars."),
                     dict(rows=2, say="Both trades cost ten dollars."),
                     dict(rows=3, say="After costs, the win is only twenty dollars, and the loss is sixty dollars."),
                     dict(rows=4, say="The win shrank by a third. The loss grew by a fifth. Costs always work against "
                                      "you, on every single trade."),
                 ]),
            dict(id="paper", chapter="What is paper trading?", kind="cards", heading="What is paper trading?",
                 segs=[
                     dict(say="Now let's talk about the safest way to practise: paper trading.", show=None),
                     dict(say="Paper trading means practising trades with pretend money, on real market prices. The "
                              "name comes from the days when people wrote their trades down on paper.",
                          show="PAPER TRADING = pretend money, real prices"),
                     dict(say="Today, most people do it on a demo account. Many brokers and charting platforms offer "
                              "one, often for free.", show="Usually on a DEMO ACCOUNT"),
                     dict(say="It lets you learn the platform, practise your plan, and make your beginner mistakes "
                              "without losing real money.", show="Learn and make mistakes for free"),
                     dict(say="It's how you test whether you can follow your rules, again and again, before your "
                              "money is on the line.", show="Test your rules before your money"),
                 ]),
            dict(id="papervsreal", chapter="Paper vs real", kind="compare", heading="Paper vs real trading",
                 cols=["", "Paper trading", "Real trading"],
                 rows=[["Money at risk", "None", "Yours"],
                       ["Fills", "Often perfect", "Real slippage"],
                       ["Costs", "Sometimes ignored", "Always paid"],
                       ["Emotions", "Calm", "Fear and greed"],
                       ["Main value", "Learn the process", "The real test"]],
                 segs=[
                     dict(rows=0, say="Paper trading is very useful, but it's not the same as real trading. Let's be "
                                      "honest about the differences."),
                     dict(rows=1, say="Money at risk. With paper trading, none. With real trading, it's yours."),
                     dict(rows=2, say="Fills. Demo accounts often fill you instantly at the price you see. Real "
                                      "markets have slippage, and sometimes no fill at all."),
                     dict(rows=3, say="Costs. Some demo accounts ignore commissions and fees. Real trading always "
                                      "charges them."),
                     dict(rows=4, say="Emotions. Losing pretend money is easy. Losing real money brings fear, and "
                                      "winning brings greed. Both can push you to break your rules."),
                     dict(rows=5, say="So paper trading is for learning the process. Real trading, with small size, "
                                      "is where you find out if you can follow it under pressure."),
                 ]),
            dict(id="howto", chapter="How to paper trade properly", kind="flow", heading="How to paper trade properly",
                 nodes=[("Real size", "Trade the size you'd use"), ("Count costs", "Add them to every trade"),
                        ("Written plan", "Entry, stop, target"), ("Journal", "Record every trade"),
                        ("Review", "After a set number")],
                 segs=[
                     dict(upto=0, say="Here's how to make paper trading actually useful. First, trade the same size "
                                      "you'd really use. If the demo gives you a huge balance, ignore it, and pretend "
                                      "you have your real amount."),
                     dict(upto=1, say="Second, count costs. If the demo doesn't charge them, subtract them yourself "
                                      "in your notes."),
                     dict(upto=2, say="Third, have a written plan for every trade: why you're entering, where the stop "
                                      "goes, and where you'll take profit."),
                     dict(upto=3, say="Fourth, keep a journal. Write down every trade, the result, and whether you "
                                      "followed your plan."),
                     dict(upto=4, say="Fifth, review after a set number of trades, not after every single one. One "
                                      "trade tells you almost nothing. Many trades start to show a pattern."),
                     dict(upto=4, note="Treat pretend money like real money, or the practice is wasted.",
                          say="Treat pretend money exactly like real money. If you wouldn't do it with your own "
                              "savings, don't do it on the demo."),
                 ]),
            dict(id="moveon", chapter="When to use real money", kind="cards", heading="When to use real money",
                 segs=[
                     dict(say="So when should you move from paper to real money? There's no magic number, but here "
                              "are honest signs.", show=None),
                     dict(say="You follow your plan on almost every trade, without breaking your rules.",
                          show="You follow your plan, trade after trade"),
                     dict(say="You've taken enough trades to see your results include costs, and they still make "
                              "sense to you.", show="Your results still make sense after costs"),
                     dict(say="Then start with small size, smaller than you think. Expect real trading to feel "
                              "different, and expect your results to be worse at first.",
                          show="Start small. Expect it to feel harder."),
                     dict(say="Only ever trade with money you can truly afford to lose. No practice can promise "
                              "profits later.", show="Only money you can afford to lose"),
                 ]),
            dict(id="mistakes", chapter="Common beginner mistakes", kind="cards", heading="Common beginner mistakes",
                 segs=[
                     dict(say="Here are the cost and practice mistakes beginners make most often.", show=None),
                     dict(say="Ignoring costs, and thinking a strategy works when it only works before costs.",
                          show="Judging results before costs"),
                     dict(say="Trading very often for very small targets, where costs eat most of every win.",
                          show="Tiny targets, many trades"),
                     dict(say="Using market orders in fast, thin markets, and paying big slippage.",
                          show="Market orders in fast, thin markets"),
                     dict(say="Paper trading with a huge pretend balance and huge size, then being shocked by real "
                              "money.", show="Huge pretend size on the demo"),
                     dict(say="And skipping paper trading completely, because it feels boring. The boring practice "
                              "is the point.", show="Skipping practice because it's boring"),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You click buy at $20.00 and are filled at $20.05. What is that called?",
                          options=["Commission", "Slippage", "Margin"], answer=1, tag="WHAT IS IT?"),
                     dict(text="A trade made +$40 before costs. Costs were $10. What's the result after costs?",
                          options=["+$50", "+$40", "+$30"], answer=2, tag="AFTER COSTS?"),
                     dict(text="Paper trading means...",
                          options=["Pretend money, real prices", "Trading paper companies", "A loan from a broker"],
                          answer=0, tag="PAPER TRADING?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You click buy at twenty dollars, and you're filled at twenty "
                             "dollars and five cents. What is that called? A, commission. B, slippage. Or C, margin.",
                          "The answer is B, slippage.",
                          "Slippage is the difference between the price you expected and the price you actually "
                          "got. Here, five cents worse.") +
                       _q(1, "Question two. A trade made forty dollars before costs. The costs were ten dollars. "
                             "What's the result after costs? A, plus fifty dollars. B, plus forty dollars. Or C, "
                             "plus thirty dollars.",
                          "The answer is C, plus thirty dollars.",
                          "Costs always come off the result. Forty dollars minus ten dollars is thirty dollars.") +
                       _q(2, "Question three. What does paper trading mean? A, pretend money on real prices. B, "
                             "trading paper companies. Or C, a loan from a broker.",
                          "The answer is A, pretend money on real prices.",
                          "Paper trading, usually on a demo account, lets you practise your plan without risking "
                          "real money.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The four main costs are commissions, the spread, slippage, and other fees. Think about "
                         "the whole round trip.", show="Commissions, spread, slippage, fees"),
                dict(say="Slippage is getting a different price than you expected. It's worst in fast or thin "
                         "markets, at news, and at stops.", show="Slippage: worst when markets are fast"),
                dict(say="Small costs add up over many trades, and they make every win smaller and every loss "
                         "bigger.", show="Costs shrink wins and grow losses"),
                dict(say="Paper trading means practising with pretend money on real prices. Use your real size, "
                         "count costs, and keep a journal.", show="Paper trade with real size and real costs"),
                dict(say="Move to real money slowly, with small size, and only money you can afford to lose.",
                     show="Then start small, with money you can lose"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at chart types: line charts, bar charts, OHLC "
                         "bars and candlesticks, all drawn from the same prices.",
                     show="Next: Chart Types: Line, Bar, OHLC, Candlestick"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson ten.", show="See you in lesson 10"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-10  (topics 021, 022, 023, 024)
    "a10_chart_types": dict(
        code="A-10", track="A", topics=[21, 22, 23, 24], playlist=START_HERE,
        title="Chart Types: Line, Bar, OHLC and Candlestick",
        titles=["Chart Types Explained for Beginners: Line, Bar, OHLC and Candlestick Charts",
                "Line vs Bar vs Candlestick Charts: Which Should You Use? (Beginner Lesson 10)",
                "Start Here: How to Read OHLC Bars and Candlesticks, Simply Explained"],
        thumb=("LINE, BAR", "& CANDLES", "START HERE"), thumb_tag="BEGINNER LESSON 10",
        thumb_setup="trendline", panel_tag="START HERE\nlesson 10",
        level="Start Here - lesson 10", seo_setup=None,
        extra_tags=["chart types explained", "line chart vs candlestick", "what is an ohlc bar",
                    "bar chart trading", "candlestick chart for beginners", "how to read a price chart",
                    "open high low close", "best chart type for trading", "beginner trading course"],
        hashtags=["#candlesticks", "#ohlc", "#chartreading", "#tradingforbeginners"],
        summary=("Lesson 10 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn how a "
                 "price chart works, what open, high, low and close mean, and how line charts, OHLC bar charts "
                 "and candlestick charts show the same prices in different ways. Includes the same example data "
                 "drawn three ways, one OHLC bar next to one candle, a worked example with example numbers, "
                 "common mistakes and a practice quiz."),
        objectives=["How a price chart works: price, time and periods",
                    "Open, high, low and close, with example numbers",
                    "The line chart, and when it helps",
                    "The OHLC bar and the candlestick, side by side",
                    "The same data drawn three ways",
                    "Which chart to use, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="trendline", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Open any trading platform, and you'll see a chart like this one. But there's a menu "
                              "that can turn it into a simple line, a row of little bars, or these coloured candles."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="They all show the same prices. They just show different amounts of detail, and once "
                              "you can read all of them, no chart will ever confuse you again."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn line charts, bar charts, OHLC bars and "
                              "candlestick charts, and which one to use."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, how a price chart works: what's on each axis, and what one bar means.",
                     show="How a price chart works"),
                dict(say="Then the four prices behind every bar: open, high, low and close.",
                     show="Open, high, low and close"),
                dict(say="Next, the line chart, the simplest of all.", show="The line chart"),
                dict(say="Then the OHLC bar and the candlestick, side by side, and the same data drawn three ways.",
                     show="OHLC bars, candles, and the same data 3 ways"),
                dict(say="Finally, which chart to use, the common mistakes, and a quiz.",
                     show="Which to use, mistakes, and a quiz"),
            ]),
            dict(id="howworks", chapter="How a price chart works", kind="cards", heading="How a price chart works",
                 segs=[
                     dict(say="Let's start with the basics of every price chart.", show=None),
                     dict(say="The vertical axis, up and down, is price. Higher on the screen means a higher price.",
                          show="Up and down = PRICE"),
                     dict(say="The horizontal axis, left to right, is time. The newest prices are on the right.",
                          show="Left to right = TIME (newest on the right)"),
                     dict(say="Most charts split time into equal periods, like one minute, one hour, or one day. "
                              "That period is called the timeframe.", show="TIMEFRAME = the period of each bar"),
                     dict(say="Each bar or candle sums up everything that happened in one period. On a daily chart, "
                              "one candle is one whole day of trading.", show="One bar = one period of trading"),
                     dict(say="Timeframes get a full lesson later in Start Here. For now, just remember: one bar, "
                              "one period.", show="One bar, one period"),
                 ]),
            dict(id="ohlc", chapter="The four prices: OHLC", kind="cards", fixed=True,
                 heading="The four prices: OHLC", segs=[
                     dict(say="In every period, four prices matter most. Together they're called O H L C. Here they "
                              "are with example numbers for one day.", show="EXAMPLE NUMBERS: one day"),
                     dict(say="The open is the first price of the period. Say this day opened at fifty dollars.",
                          show="OPEN: the first price = $50"),
                     dict(say="The high is the highest price reached during the period. Here, fifty three dollars.",
                          show="HIGH: the highest price = $53"),
                     dict(say="The low is the lowest price reached. Here, forty nine dollars.",
                          show="LOW: the lowest price = $49"),
                     dict(say="The close is the last price of the period. Here, fifty two dollars. Many traders see "
                              "the close as the most important of the four.", show="CLOSE: the last price = $52"),
                     dict(say="Every chart type in this lesson is just a different way of drawing these four "
                              "numbers, or some of them.", show="Every chart type draws these four"),
                 ]),
            dict(id="line", chapter="The line chart", kind="pattern", heading="The line chart", style="line",
                 path=[[0, 0.7], [6, 0.5], [9, 0.58], [15, 0.3], [19, 0.42], [24, 0.35], [33, 0.82]], noise=0.03,
                 segs=[
                     dict(upto=17, label="LINE CHART",
                          say="Here's the simplest chart type: the line chart. This is an illustrative example drawn "
                              "from made-up prices."),
                     dict(upto=34, label="LINE CHART",
                          say="A line chart takes one price from each period, usually the close, and joins the dots "
                              "with a line."),
                     dict(label="LINE CHART",
                          say="It's clean and easy to read. You can see at a glance that the price fell for a while, "
                              "then turned and climbed."),
                     dict(label="LINE CHART",
                          say="But it hides a lot. You can't see where each period opened, or how high and how low "
                              "the price went in between."),
                 ]),
            dict(id="linegood", chapter="When line charts help", kind="cards", heading="When line charts help",
                 segs=[
                     dict(say="So when is a line chart actually useful?", show=None),
                     dict(say="For the big picture. Over months or years, a line chart shows the overall direction "
                              "without the noise of every single bar.", show="Seeing the big picture"),
                     dict(say="For comparing markets. Two lines on one chart make it easy to compare how two things "
                              "moved.", show="Comparing two markets"),
                     dict(say="And for seeing clean levels. Because it only uses closes, some traders use it to spot "
                              "areas where price keeps closing and turning.", show="Spotting closing levels"),
                     dict(say="For actually planning trades, most traders want more detail. That's where bars and "
                              "candles come in.", show="For trading, you'll want more detail"),
                 ]),
            dict(id="anatomy", chapter="One OHLC bar vs one candle", kind="anatomy",
                 heading="One OHLC bar vs one candle",
                 candles=[dict(o=0.3, h=0.88, l=0.12, c=0.7, name="OHLC BAR", style="bar"),
                          dict(o=0.3, h=0.88, l=0.12, c=0.7, name="CANDLE", style="candle")],
                 segs=[
                     dict(upto=1, tags=[],
                          say="Now let's look at one single period, drawn two ways. On the left is an O H L C bar. "
                              "It's an illustrative example."),
                     dict(upto=1, tags=["high", "low"],
                          say="The tall vertical line runs from the high at the top to the low at the bottom. It "
                              "shows the full range of the period."),
                     dict(upto=1, tags=["high", "low", "open", "close"],
                          say="The small tick on the left is the open. The small tick on the right is the close. "
                              "Here the close is higher than the open, so the price rose during this period."),
                     dict(upto=2, tags=["high", "low", "open", "close"],
                          say="On the right is a candlestick, drawn from exactly the same four prices."),
                     dict(upto=2, tags=["high", "low", "open", "close", "1:body"],
                          say="The thick part is called the body. It's the area between the open and the close. "
                              "Green usually means the close was higher than the open."),
                     dict(upto=2, tags=["high", "low", "open", "close", "1:upper wick", "1:lower wick"],
                          say="The thin lines above and below the body are called wicks, or shadows. They show the "
                              "high and the low. The next lesson is all about reading candles like this."),
                 ]),
            dict(id="updown", chapter="Up periods and down periods", kind="anatomy",
                 heading="Up periods and down periods",
                 candles=[dict(o=0.32, h=0.85, l=0.2, c=0.72, name="BAR", style="bar"),
                          dict(o=0.32, h=0.85, l=0.2, c=0.72, name="CANDLE", style="candle"),
                          dict(o=0.72, h=0.82, l=0.15, c=0.3, name="BAR", style="bar"),
                          dict(o=0.72, h=0.82, l=0.15, c=0.3, name="CANDLE", style="candle")],
                 segs=[
                     dict(upto=2, tags=[],
                          say="Every period either closes higher than it opened, or lower. Here's an up period, as "
                              "a bar and then as a candle."),
                     dict(upto=2, tags=["0:close", "1:body"],
                          say="On the up bar, the close tick on the right is above the open tick on the left. The up "
                              "candle has a green body, with the close at the top."),
                     dict(upto=4, tags=[],
                          say="And here's a down period. The price opened high and closed low."),
                     dict(upto=4, tags=["2:close", "3:body"],
                          say="On the down bar, the close tick on the right is now below the open. The down candle "
                              "has a red body, with the close at the bottom."),
                     dict(upto=4, tags=[],
                          say="Candles make this much faster to see. One look at the colours, and you know which "
                              "periods went up, and which went down."),
                 ]),
            dict(id="threeways", chapter="The same data, three ways", kind="pattern",
                 heading="The same data, three ways",
                 path=[[0, 0.25], [5, 0.45], [8, 0.38], [14, 0.62], [17, 0.52], [23, 0.78], [26, 0.7], [31, 0.88]],
                 noise=0.035,
                 segs=[
                     dict(upto=32, style="line", label="LINE CHART",
                          say="Here's the key idea of this lesson. This illustrative example uses one set of made-up "
                              "prices. First, as a line chart."),
                     dict(style="line", label="LINE CHART",
                          say="You can see the uptrend clearly: the price climbs, pulls back a little, and climbs "
                              "again. But that's all you can see."),
                     dict(style="bars", label="OHLC BAR CHART",
                          say="Now the exact same prices as an O H L C bar chart. Suddenly you can see each period's "
                              "high, low, open and close."),
                     dict(style="bars", label="OHLC BAR CHART",
                          say="There's much more information here, but the little ticks take a moment to read, "
                              "especially on a small screen."),
                     dict(style="candles", label="CANDLESTICK CHART",
                          say="And now the same prices again, as candlesticks. Same information as the bars, but "
                              "the coloured bodies make up and down periods jump out."),
                     dict(style="candles", label="CANDLESTICK CHART",
                          say="Nothing about the market changed. Only the drawing changed. That's why most traders "
                              "today use candles, and why this course does too."),
                 ]),
            dict(id="compare", chapter="Line vs bar vs candlestick", kind="compare",
                 heading="Line vs bar vs candlestick",
                 cols=["", "Line chart", "OHLC bar chart", "Candlestick chart"],
                 rows=[["Shows", "Usually the close", "Open, high, low, close", "Open, high, low, close"],
                       ["Easy to read?", "Very easy", "Takes practice", "Easy, once learned"],
                       ["Best for", "Big picture, comparing", "Detail, small space", "Detail at a glance"],
                       ["Downside", "Hides highs and lows", "Ticks are hard to see", "Can look busy"],
                       ["Used by", "News, long-term views", "Some traditional traders", "Most traders today"]],
                 segs=[
                     dict(rows=0, say="Let's compare the three chart types side by side."),
                     dict(rows=1, say="What they show. A line chart shows one price per period, usually the close. "
                                      "Bars and candles both show all four: open, high, low and close."),
                     dict(rows=2, say="How easy they are to read. Line charts are the easiest. Bars take practice. "
                                      "Candles are easy once you've learned them."),
                     dict(rows=3, say="What they're best for. Lines for the big picture and comparing markets. Bars "
                                      "for detail in a small space. Candles for detail you can see at a glance."),
                     dict(rows=4, say="The downsides. Lines hide the highs and lows. Bar ticks can be hard to see. "
                                      "And candle charts can look busy at first."),
                     dict(rows=5, say="And who uses them. Lines are common in news and long-term charts. Some "
                                      "traditional traders prefer bars. Most traders today use candles."),
                 ]),
            dict(id="worked", chapter="Example: one day, three ways", kind="cards", fixed=True,
                 heading="Example: one day, three ways", segs=[
                     dict(say="Let's go back to our example day: open fifty, high fifty three, low forty nine, and "
                              "close fifty two dollars. Example numbers only.",
                          show="O $50 · H $53 · L $49 · C $52"),
                     dict(say="On a line chart, this whole day becomes a single dot at fifty two dollars, the close. "
                              "Everything else is hidden.", show="Line chart: one dot at $52"),
                     dict(say="On a bar chart, you'd see a line from forty nine up to fifty three, with an open tick "
                              "at fifty and a close tick at fifty two.", show="Bar: $49 to $53, ticks at $50 and $52"),
                     dict(say="As a candle, it's a green body from fifty to fifty two, with wicks up to fifty three "
                              "and down to forty nine.", show="Candle: green body $50 to $52"),
                     dict(say="The range of the day, high minus low, is four dollars. The close was two dollars "
                              "above the open, so it was an up day.", show="Range $4. Close − open = +$2: up day"),
                     dict(say="If the next day opened at fifty two and closed at forty eight fifty, it would be a "
                              "down day, and its candle would be red.", show="Open $52, close $48.50: a red candle"),
                 ]),
            dict(id="settings", chapter="Colours and chart settings", kind="cards",
                 heading="Colours and chart settings", segs=[
                     dict(say="A few practical tips for your own charts.", show=None),
                     dict(say="Almost every platform has a chart type menu, usually at the top of the chart. Try "
                              "switching between line, bars and candles on the same market.",
                          show="Find the chart type menu"),
                     dict(say="Colours aren't the same everywhere. Many platforms use green and red, some use white "
                              "and black, or hollow and filled. Check your settings.",
                          show="Colours differ: check your settings"),
                     dict(say="In some countries the colours are even reversed, with red for up. Never assume. Look "
                              "at where the open and close are.", show="Some places use red for up"),
                     dict(say="You'll also see other chart types in the menu, like Heikin-Ashi and Renko. They get "
                              "their own lesson soon in Start Here.", show="Heikin-Ashi, Renko and more: coming soon"),
                 ]),
            dict(id="mistakes", chapter="Common beginner mistakes", kind="cards", heading="Common beginner mistakes",
                 segs=[
                     dict(say="Here are the mistakes beginners make most often with chart types.", show=None),
                     dict(say="Trading from a line chart, and getting surprised by highs and lows they couldn't see.",
                          show="Trading from a line chart alone"),
                     dict(say="Mixing up the open and close ticks on a bar chart. Remember: left is the open, right "
                              "is the close.", show="Mixing up the ticks: left open, right close"),
                     dict(say="Reading colours without checking the platform settings.", show="Trusting colours blindly"),
                     dict(say="Forgetting which timeframe they're looking at, so a one minute candle gets treated "
                              "like a whole day.", show="Forgetting the timeframe"),
                     dict(say="And switching chart types every day. Pick one, usually candles, and train your eyes "
                              "on it.", show="Switching chart types every day"),
                 ]),
            dict(id="routine", chapter="A 5-minute practice", kind="flow", heading="A 5-minute practice",
                 nodes=[("Open a chart", "Any liquid market"), ("Line", "Find the direction"),
                        ("Bars", "Read 3 bars' OHLC"), ("Candles", "Up or down? Range?"),
                        ("Write it", "One line in your journal")],
                 segs=[
                     dict(upto=0, say="Here's a five minute practice for today. Open a chart of any liquid market, on "
                                      "a demo or a free charting site."),
                     dict(upto=1, say="Switch to a line chart. Is the price mostly going up, down, or sideways?"),
                     dict(upto=2, say="Switch to bars. Pick three bars, and say out loud where each one opened, its "
                                      "high, its low, and where it closed."),
                     dict(upto=3, say="Switch to candles. For the same three periods, were they up or down? Which "
                                      "one had the biggest range?"),
                     dict(upto=4, say="Write one line in your journal about what you saw. Do this for a few days, and "
                                      "reading charts will start to feel natural."),
                     dict(upto=4, note="Same prices, three drawings. Train your eyes on all three.",
                          say="No trades needed. This is practice for your eyes."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A line chart usually joins which price from each period?",
                          options=["The open", "The close", "The high"], answer=1, tag="WHICH PRICE?"),
                     dict(text="On an OHLC bar, the small tick on the RIGHT shows the...",
                          options=["Open", "Close", "Low"], answer=1, tag="READ THE BAR"),
                     dict(text="Open $50, close $52. What kind of period is it?",
                          options=["An up period", "A down period", "No change"], answer=0, tag="UP OR DOWN?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A line chart usually joins which price from each period? A, "
                             "the open. B, the close. Or C, the high.",
                          "The answer is B, the close.",
                          "A line chart joins one price per period, and that's usually the close. The open, high and "
                          "low are hidden.") +
                       _q(1, "Question two. On an O H L C bar, the small tick on the right shows what? A, the open. "
                             "B, the close. Or C, the low.",
                          "The answer is B, the close.",
                          "The left tick is the open, and the right tick is the close. The top and bottom of the "
                          "line are the high and the low.") +
                       _q(2, "Question three. A period opens at fifty dollars and closes at fifty two. What kind of "
                             "period is it? A, an up period. B, a down period. Or C, no change.",
                          "The answer is A, an up period.",
                          "It closed higher than it opened, so the price rose. On most platforms its candle would be "
                          "green.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A price chart shows price up and down, and time left to right. Each bar is one period.",
                     show="Price up and down, time left to right"),
                dict(say="Every period has four key prices: open, high, low and close.",
                     show="Open, high, low, close"),
                dict(say="A line chart joins the closes. It's clean, but it hides the highs and lows.",
                     show="Line: clean, but hides highs and lows"),
                dict(say="An OHLC bar shows all four prices with a line and two ticks: open on the left, close on "
                         "the right.", show="OHLC bar: left tick open, right tick close"),
                dict(say="A candle shows the same four prices, with a coloured body and wicks. It's what most "
                         "traders use.", show="Candle: same prices, easier to read"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll go deeper into candles: how to read the body and "
                         "the wicks, and what bullish and bearish candles tell you.",
                     show="Next: How to Read a Candle"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson eleven.", show="See you in lesson 11"),
            ]),
        ]),
}
