"""lessons_part_a3.py - A-17 to A-22 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

LESSONS = {
    # ------------------------------------------------------------------ A-17  (topics 041, 042)
    "a17_market_orders_limit_orders": dict(
        code="A-17", track="A", topics=[41, 42], playlist=START_HERE,
        title="Market Orders vs Limit Orders",
        titles=["Market Orders vs Limit Orders Explained for Complete Beginners",
                "Market Order or Limit Order? How Your Trades Get Filled (Beginner Lesson 17)",
                "Start Here: Market vs Limit Orders, the Spread and Slippage, Simply Explained"],
        thumb=("MARKET", "VS LIMIT", "ORDERS"), thumb_tag="BEGINNER LESSON 17",
        thumb_setup="sr_bounce", panel_tag="START HERE\nlesson 17",
        level="Start Here - lesson 17", seo_setup=None,
        extra_tags=["market order vs limit order", "what is a market order", "what is a limit order",
                    "limit order explained", "how orders get filled", "order types for beginners",
                    "bid ask spread market order", "slippage market order", "beginner trading course"],
        hashtags=["#ordertypes", "#limitorder", "#marketorder", "#tradingforbeginners"],
        summary=("Lesson 17 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what an "
                 "order is, how a market order and a limit order work, why a market order trades price for "
                 "certainty, how the spread and slippage affect your fill, and why a limit order can miss the "
                 "trade completely. Includes chart examples, example numbers, common mistakes, an order checklist "
                 "and a practice quiz. Order handling differs between brokers, so always check your own broker."),
        objectives=["What an order is, and what an order ticket asks for",
                    "How a market order works, and where it gets filled",
                    "How the spread and slippage affect a market order",
                    "How a limit order works, and why it can miss",
                    "Price vs certainty: choosing between the two",
                    "Order duration, common mistakes, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Two traders want to buy the same thing at the same moment. One gets in instantly. The "
                              "other waits for a better price, and never gets in at all."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Neither of them made a mistake. They simply used two different types of order, and "
                              "each type has its own trade-off."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn the two most basic orders in trading: "
                              "market orders and limit orders. What they do, where they get filled, and when to use each."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what an order actually is, and what your broker needs to know.",
                     show="What an order is"),
                dict(say="Then market orders: how they work, and how the spread and slippage affect your price.",
                     show="Market orders, the spread and slippage"),
                dict(say="Next, limit orders: how they work on a chart, and why they sometimes miss.",
                     show="Limit orders, and why they can miss"),
                dict(say="Then the big trade-off between the two: price against certainty.",
                     show="Price vs certainty"),
                dict(say="And finally, how long orders last, common mistakes, a checklist and a quiz.",
                     show="Order duration, mistakes, checklist, quiz"),
            ]),
            dict(id="order", chapter="What is an order?", kind="cards", heading="What is an order?", segs=[
                dict(say="Let's start with the basics. What is an order?", show=None),
                dict(say="An order is an instruction you send to your broker: buy this, or sell this, in this "
                         "amount, in this way.", show="ORDER = an instruction to your broker"),
                dict(say="Every order ticket asks the same few questions. Buy or sell? Which market? How much? And "
                         "what type of order?", show="Buy or sell, which market, how much, which type"),
                dict(say="When your order is matched with someone on the other side, that's called a fill. The "
                         "price you actually get is your fill price.", show="FILL = your order is matched"),
                dict(say="Remember from lesson five: the bid is the best price buyers are offering, and the ask is "
                         "the best price sellers are asking. The gap between them is the spread.",
                     show="Bid, ask and the spread, from lesson 5"),
                dict(say="The type of order decides how your order meets those prices. The two most basic types are "
                         "market and limit.", show="Two basic types: MARKET and LIMIT"),
            ]),
            dict(id="market", chapter="Market orders", kind="cards", heading="Market orders", segs=[
                dict(say="First, the market order.", show=None),
                dict(say="A market order says: fill me now, at the best price available right now.",
                     show="MARKET ORDER = fill me now, at the best price"),
                dict(say="A market buy is usually filled at the ask, the lowest price a seller will accept. A market "
                         "sell is usually filled at the bid.", show="Buy at the ask. Sell at the bid."),
                dict(say="In a busy market it's filled almost instantly. You can be fairly sure you'll get in or out.",
                     show="✓  Almost always filled, fast"),
                dict(say="But you don't choose the price. You accept whatever price is there when your order "
                         "arrives, and that can be worse than the price you saw on screen.",
                     show="✗  You don't choose the price"),
                dict(say="So a market order gives you certainty of a fill, but not certainty of the price.",
                     show="Certain fill. Uncertain price."),
            ]),
            dict(id="spread", chapter="The spread and your fill", kind="cards", fixed=True,
                 heading="The spread and your fill", segs=[
                     dict(say="Let's see what the spread means for a market order, with example numbers.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Say the bid is forty nine dollars ninety eight, and the ask is fifty dollars and two "
                              "cents. The spread is four cents.", show="Bid $49.98, ask $50.02: spread $0.04"),
                     dict(say="You buy one hundred shares with a market order. You're filled at the ask: fifty "
                              "dollars and two cents.", show="Market buy 100 shares: filled at $50.02"),
                     dict(say="If you sold straight away with a market order, you'd be filled at the bid: forty nine "
                              "dollars ninety eight.", show="Market sell straight away: $49.98"),
                     dict(say="That's four cents a share, times one hundred shares. Four dollars lost, before the "
                              "price has even moved.", show="$0.04 × 100 = $4 lost to the spread"),
                     dict(say="In busy markets the spread is often tiny. In quiet markets, it can be much wider, and "
                              "a market order pays all of it.", show="Wide spread = a costly market order"),
                 ]),
            dict(id="depth", chapter="Not enough at one price", kind="flow", fixed=True,
                 heading="When one price isn't enough",
                 nodes=[("Your order", "Buy 200 at market"), ("First 100", "Filled at $50.02"),
                        ("Next 100", "Filled at $50.06"), ("Average", "$50.04 a share"),
                        ("The cost", "$4 more than planned")],
                 segs=[
                     dict(upto=0, say="There's another catch. The ask price only has a certain number of shares for sale. "
                                      "Example numbers again. You send a market order to buy two hundred shares."),
                     dict(upto=1, say="Only one hundred shares are for sale at fifty dollars and two cents. So the first "
                                      "one hundred are filled there."),
                     dict(upto=2, say="The next cheapest seller is asking fifty dollars and six cents. Your market order "
                                      "takes those too, because it must be filled now."),
                     dict(upto=3, say="Your average price is fifty dollars and four cents a share, not the fifty "
                                      "dollars and two cents you saw on the screen."),
                     dict(upto=4, say="Two cents worse on two hundred shares is four dollars more than you planned. "
                                      "This is one kind of slippage, which you met in lesson nine."),
                     dict(upto=4, note="Big orders and thin markets: market orders can slip.",
                          say="It's worst when your order is large, the market is thin, or prices are moving fast, "
                              "like just after big news."),
                 ]),
            dict(id="limit", chapter="Limit orders", kind="cards", heading="Limit orders", segs=[
                dict(say="Now the second type: the limit order.", show=None),
                dict(say="A limit order says: fill me only at my price, or better. That price is called your limit.",
                     show="LIMIT ORDER = my price or better"),
                dict(say="A buy limit means: buy at my limit or lower. It's usually placed below the current price, "
                         "and it waits for price to come down to it.", show="BUY LIMIT: at my price or lower"),
                dict(say="A sell limit means: sell at my limit or higher. It's usually placed above the current "
                         "price, and it waits for price to rise to it.", show="SELL LIMIT: at my price or higher"),
                dict(say="Your order sits waiting in the market until price reaches it, until it expires, or until "
                         "you cancel it.", show="It waits until filled, expired or cancelled"),
                dict(say="You control the price. But you give up certainty, because if price never reaches your "
                         "limit, you're never filled.", show="Controlled price. No promise of a fill."),
            ]),
            dict(id="limitchart", chapter="A limit buy on a chart", kind="pattern", fixed=True,
                 heading="A limit buy on a chart",
                 path=[[0, 0.7], [3, 0.78], [6, 0.68], [9, 0.75], [12, 0.66], [15, 0.7], [18, 0.43], [21, 0.6],
                       [24, 0.54], [28, 0.8], [31, 0.75], [34, 0.92]], noise=0.025,
                 marks=[dict(kind="hline", y=0.72, label="PRICE NOW ABOUT $50.50", color="muted", dashed=True, x1=12,
                             phase=1, until=3),
                        dict(kind="hline", y=0.45, label="BUY LIMIT $50.00", color="entry", x0=12, phase=2),
                        dict(kind="point", at=18, where="low", label="FILLED AT $50.00", color="entry", phase=3)],
                 segs=[
                     dict(upto=13, phase=1, label="EXAMPLE NUMBERS",
                          say="Here's an illustrative example chart, with example numbers. The price is moving "
                              "around fifty dollars and fifty cents."),
                     dict(upto=13, phase=2, label="EXAMPLE NUMBERS",
                          say="You'd like to buy, but only at fifty dollars. So instead of a market order, you place "
                              "a buy limit at fifty dollars, below the current price."),
                     dict(upto=19, phase=2, label="EXAMPLE NUMBERS",
                          say="Now you wait. Your order does nothing while price is above your limit. Then price "
                              "drops down to your level."),
                     dict(upto=19, phase=3, label="EXAMPLE NUMBERS",
                          say="Your limit is reached, and your order is filled at fifty dollars. On one hundred "
                              "shares, that's fifty dollars less than buying at market earlier."),
                     dict(upto=35, phase=3, label="EXAMPLE NUMBERS",
                          say="This time price turned back up. But notice: a limit only controls your entry price. "
                              "It doesn't make the trade a winner. Price could just as easily have kept falling."),
                 ]),
            dict(id="missed", chapter="When a limit misses", kind="pattern", fixed=True,
                 heading="When a limit misses",
                 path=[[0, 0.72], [3, 0.8], [6, 0.7], [9, 0.76], [12, 0.66], [15, 0.7], [18, 0.5], [20, 0.62],
                       [23, 0.82], [26, 0.76], [30, 0.95], [33, 0.9], [35, 1.0]], noise=0.025,
                 marks=[dict(kind="hline", y=0.45, label="BUY LIMIT $50.00", color="entry", x0=12, phase=1),
                        dict(kind="point", at=18, where="low", color="stop", phase=2),
                        dict(kind="measure", x=19.6, y0=0.45, y1=0.5, label="10 CENTS SHORT", color="stop", phase=2),
                        dict(kind="text", x=28, y=0.6, text="NO FILL", color="stop", size=30, phase=3)],
                 segs=[
                     dict(upto=13, phase=1, label="EXAMPLE NUMBERS",
                          say="Now the same idea on a different illustrative chart. You place the same buy limit at "
                              "fifty dollars."),
                     dict(upto=19, phase=1, label="EXAMPLE NUMBERS",
                          say="Price drops towards your level, and it looks like you're about to be filled."),
                     dict(upto=19, phase=2, label="EXAMPLE NUMBERS",
                          say="But the lowest price is fifty dollars and ten cents. Price never reaches your limit, "
                              "so your order is never filled."),
                     dict(upto=36, phase=3, label="EXAMPLE NUMBERS",
                          say="Then price runs higher without you. This is the main risk of a limit order: you can "
                              "miss the move completely. Sometimes that's fine. Missing a trade costs you nothing."),
                 ]),
            dict(id="compare", chapter="Price vs certainty", kind="compare", heading="Market vs limit orders",
                 cols=["", "Market order", "Limit order"],
                 rows=[["It says", "Fill me now", "My price or better"],
                       ["Fill", "Almost always", "Only if price gets there"],
                       ["Price", "Whatever is available", "Your limit or better"],
                       ["Pays the spread", "Yes, all of it", "Can avoid some of it"],
                       ["Main risk", "Paying more than expected", "Missing the trade"]],
                 segs=[
                     dict(rows=0, say="Let's put the two side by side. In lesson nine we took a first look. Now you "
                                      "know how each one really works."),
                     dict(rows=1, say="A market order says: fill me now. A limit order says: fill me at my price or "
                                      "better."),
                     dict(rows=2, say="A market order is almost always filled. A limit order only fills if price "
                                      "reaches it."),
                     dict(rows=3, say="With a market order you take whatever price is available. With a limit order, "
                                      "you never pay more than your limit when buying."),
                     dict(rows=4, say="A market order pays the whole spread. A limit order that waits in the market "
                                      "can avoid some of it."),
                     dict(rows=5, say="So it's a trade-off between price and certainty. A market order risks a worse "
                                      "price. A limit order risks no trade at all."),
                 ]),
            dict(id="details", chapter="Limit order details", kind="cards", heading="Limit order details", segs=[
                dict(say="Here are three details about limit orders that surprise many beginners.", show=None),
                dict(say="One: touching isn't always filling. Orders at the same price wait in a queue, first come, "
                         "first served. Price can touch your limit and leave before your turn.",
                     show="1. A touch doesn't always mean a fill"),
                dict(say="Two: partial fills. If only some shares are available at your price, you might get part of "
                         "your order, with the rest still waiting.", show="2. You may get a partial fill"),
                dict(say="Three: if you place a buy limit above the current price, it's usually filled straight "
                         "away, at the best price available, up to your limit.",
                     show="3. A buy limit above price fills right away"),
                dict(say="That last one can be useful. It works like a market order with a safety cap on the price.",
                     show="Like a market order with a price cap"),
                dict(say="Exact behaviour differs between brokers and markets, so check how your broker handles this.",
                     show="Check how your broker handles this"),
            ]),
            dict(id="duration", chapter="How long orders last", kind="cards", heading="How long orders last", segs=[
                dict(say="A limit order can wait a long time, so you also choose how long it lasts. This is often "
                         "called time in force.", show="TIME IN FORCE = how long it lasts"),
                dict(say="A day order is cancelled automatically at the end of the trading day, if it hasn't been "
                         "filled.", show="DAY: cancelled at the end of the day"),
                dict(say="A good till cancelled order stays active until it's filled or you cancel it. Many brokers "
                         "still cancel it after a set number of days.", show="GTC: until filled or cancelled"),
                dict(say="Old orders are dangerous. It's easy to forget one, and have it fill weeks later, when you "
                         "no longer want the trade.", show="Forgotten orders can fill later"),
                dict(say="Also, many brokers only accept limit orders outside regular trading hours, when markets "
                         "are thin. Check how your broker handles this.", show="Outside regular hours: often limit only"),
            ]),
            dict(id="when", chapter="When to use each", kind="cards", heading="When to use each", segs=[
                dict(say="So when does each order make sense? Here are general guidelines, not rules.", show=None),
                dict(say="A market order can make sense when getting filled matters more than a few cents, in a busy "
                         "market with a tight spread.", show="Market: fill matters most, tight spread"),
                dict(say="It also makes sense when you need to get out of a losing trade now. Waiting for a better "
                         "price can cost much more.", show="Market: getting out of a loser fast"),
                dict(say="A limit order makes sense when price matters most, when the spread is wide, or in thin or "
                         "fast markets.", show="Limit: price matters, wide spread, thin market"),
                dict(say="It's also useful when you've planned an entry at a level in advance, like the support "
                         "levels from the price action lessons.", show="Limit: entering at a planned level"),
                dict(say="And if you really want in, but fear slippage, a limit a little beyond the current price "
                         "gives you a cap.", show="Want in, but with a cap? A limit just beyond price"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the order mistakes beginners make most often.", show=None),
                dict(say="Using market orders in thin markets, or right after big news, and getting a much worse "
                         "price than expected.", show="1. Market orders in thin or fast markets"),
                dict(say="Chasing a limit. Moving the limit higher and higher as price runs away, until you buy at "
                         "the top.", show="2. Chasing price with your limit"),
                dict(say="Forgetting about open orders, and getting filled on a trade you no longer want.",
                     show="3. Forgotten open orders"),
                dict(say="Typing errors: buy instead of sell, an extra zero in the size, or the wrong price. Always "
                         "read the ticket before you confirm.", show="4. Typos: side, size or price"),
                dict(say="And thinking a limit order protects you from losses. It only controls the entry price. "
                         "Protecting a trade needs a stop, which is the next lesson.",
                     show="5. Thinking a limit protects you from losses"),
            ]),
            dict(id="checklist", chapter="Your order checklist", kind="flow", heading="Your order checklist",
                 nodes=[("Spread", "Tight or wide?"), ("Type", "Market or limit"), ("Details", "Side, size, price"),
                        ("Duration", "Day or GTC"), ("Confirm", "Read, then send")],
                 segs=[
                     dict(upto=0, say="Here's a quick checklist for every order, so the order does what you mean. First, "
                                      "look at the spread. Is it tight or wide right now?"),
                     dict(upto=1, say="Second, choose the type. Does getting filled matter most, or does the price "
                                      "matter most?"),
                     dict(upto=2, say="Third, check the details: buy or sell, the size, and the limit price if you "
                                      "use one."),
                     dict(upto=3, say="Fourth, choose how long it lasts: just today, or until you cancel it."),
                     dict(upto=4, say="And fifth, read the whole ticket once more, then send it."),
                     dict(upto=4, note="Practise every order type on a demo account first.",
                          say="Practise each order type on a demo account first, so you see how your platform "
                              "behaves before real money is involved."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You must get out of a trade right now. Which order fits best?",
                          options=["A market order", "A limit order far away", "No order"], answer=0,
                          tag="WHICH ORDER?"),
                     dict(text="You place a buy limit at $20.00. What's the most you can pay per share?",
                          options=["Any price", "$20.00", "$20.40"], answer=1, tag="THE LIMIT"),
                     dict(text="Bid $9.95, ask $10.00. Where does a market buy usually fill?",
                          options=["$9.95", "$9.975", "$10.00"], answer=2, tag="BID OR ASK?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You must get out of a trade right now. Which order fits best? "
                             "A, a market order. B, a limit order far away from the price. Or C, no order.",
                          "The answer is A, a market order.",
                          "A market order is filled almost immediately at the best available price. When getting "
                          "out matters most, certainty of the fill comes first.") +
                       _q(1, "Question two. You place a buy limit at twenty dollars. What's the most you can pay per "
                             "share? A, any price. B, twenty dollars. Or C, twenty dollars and forty cents.",
                          "The answer is B, twenty dollars.",
                          "A buy limit fills only at your limit or lower. You may pay less, but never more.") +
                       _q(2, "Question three. The bid is nine dollars ninety five, and the ask is ten dollars. Where "
                             "does a market buy usually fill? A, nine ninety five. B, halfway, at nine dollars and "
                             "ninety seven and a half cents. Or C, ten dollars.",
                          "The answer is C, ten dollars.",
                          "A market buy takes the ask, the best price a seller is offering. A market sell would take "
                          "the bid.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="An order is an instruction to your broker. A fill is when it's matched, at your fill price.",
                     show="Order = instruction. Fill = matched."),
                dict(say="A market order fills now, at the best price available. Buys take the ask, sells take the "
                         "bid.", show="Market: fill now, buy at ask, sell at bid"),
                dict(say="Market orders pay the spread, and can slip in thin or fast markets, or on big orders.",
                     show="Market orders pay the spread and can slip"),
                dict(say="A limit order fills only at your price or better, but it can miss the trade completely.",
                     show="Limit: your price or better, may never fill"),
                dict(say="Choose by asking one question: does the fill matter most, or the price? And always read "
                         "the ticket before you send it.", show="Fill or price? Then read the ticket."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll learn stop orders: stop-market and stop-limit, how "
                         "they're triggered, and the risk of not being filled.",
                     show="Next: Stop Orders: Stop-Market vs Stop-Limit"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson eighteen.", show="See you in lesson 18"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-18  (topics 043, 044, 045)
    "a18_stop_orders_stop_market": dict(
        code="A-18", track="A", topics=[43, 44, 45], playlist=START_HERE,
        title="Stop Orders: Stop-Market vs Stop-Limit",
        titles=["Stop Orders Explained: Stop-Market vs Stop-Limit for Complete Beginners",
                "Stop-Market or Stop-Limit? How Stop Orders Really Work (Beginner Lesson 18)",
                "Start Here: Stop Orders, Gaps and the Risk of Not Getting Filled"],
        thumb=("STOP", "ORDERS", "EXPLAINED"), thumb_tag="BEGINNER LESSON 18",
        thumb_setup="fakeout", panel_tag="START HERE\nlesson 18",
        level="Start Here - lesson 18", seo_setup=None,
        extra_tags=["stop order explained", "stop market vs stop limit", "what is a stop limit order",
                    "stop loss order", "stop order gap risk", "sell stop vs sell limit", "buy stop order",
                    "order types for beginners", "beginner trading course"],
        hashtags=["#stoploss", "#ordertypes", "#stoplimit", "#tradingforbeginners"],
        summary=("Lesson 18 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what a "
                 "stop order is, where buy stops and sell stops go compared with limit orders, how a stop-market "
                 "order turns into a market order, how a stop-limit order turns into a limit order, and why a "
                 "price gap can make a stop-market fill much worse or leave a stop-limit unfilled. Includes chart "
                 "examples with example numbers, common mistakes, a checklist and a practice quiz. Order handling "
                 "differs between brokers, so always check your own broker."),
        objectives=["What a stop order is, and what the stop price does",
                    "Where buy stops and sell stops go, compared with limits",
                    "How a stop-market order works, on a chart",
                    "What a price gap does to a stop-market order",
                    "How a stop-limit order works, and why it may never fill",
                    "Stop-market vs stop-limit, mistakes, checklist and quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="fakeout", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="You can't watch the screen every second. So what happens if price suddenly falls hard "
                              "while you're away from your desk?"),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Most traders deal with that by placing an order in advance, one that only wakes up "
                              "when price reaches a level they chose. That's called a stop order."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn how stop orders work, the difference "
                              "between stop-market and stop-limit, and the honest risks of each."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what a stop order is, and what the stop price actually does.",
                     show="What a stop order is"),
                dict(say="Then where stops go on a chart, compared with the limit orders from last lesson.",
                     show="Where stops go, compared with limits"),
                dict(say="Next, the stop-market order, and what a price gap can do to it.",
                     show="Stop-market orders, and gaps"),
                dict(say="Then the stop-limit order, and why it can leave you without a fill.",
                     show="Stop-limit orders, and the no-fill risk"),
                dict(say="And finally, the two side by side, common mistakes, a checklist and a quiz.",
                     show="Side by side, mistakes, checklist, quiz"),
            ]),
            dict(id="what", chapter="What is a stop order?", kind="cards", heading="What is a stop order?", segs=[
                dict(say="Let's start with the idea.", show=None),
                dict(say="A stop order is an order that waits, switched off, until price reaches a level you "
                         "choose. That level is called the stop price.", show="STOP ORDER = waits for a stop price"),
                dict(say="When price reaches the stop price, the stop is triggered. That means it turns into a "
                         "normal order and goes to the market.", show="TRIGGERED = it becomes a real order"),
                dict(say="What kind of normal order it becomes is the whole difference between the two types. A "
                         "stop-market becomes a market order. A stop-limit becomes a limit order.",
                     show="Stop-market → market. Stop-limit → limit."),
                dict(say="The most common use is the stop-loss: an order that gets you out of a losing trade at a "
                         "level you planned in advance.", show="Most common use: the STOP-LOSS"),
                dict(say="Stops can also be used to enter, for example buying only if price breaks above a level.",
                     show="Also used to enter on a break of a level"),
                dict(say="One warning before we go on: the stop price is a trigger, not a promise of that price. "
                         "You'll see why in a moment.", show="The stop price is a trigger, not a promise"),
            ]),
            dict(id="where", chapter="Stops vs limits: where", kind="compare", heading="Where each order goes",
                 cols=["Order", "Placed", "Typical use"],
                 rows=[["Buy limit", "Below the current price", "Buying a dip at a better price"],
                       ["Sell limit", "Above the current price", "Taking profit at a target"],
                       ["Sell stop", "Below the current price", "Stop-loss on a long trade"],
                       ["Buy stop", "Above the current price", "Breakout entry, or a short's stop"]],
                 segs=[
                     dict(rows=0, say="Beginners often mix up stops and limits, because both wait for price. The key "
                                      "is where each one sits compared with the current price."),
                     dict(rows=1, say="A buy limit sits below the current price. It waits to buy cheaper, like the "
                                      "example in the last lesson."),
                     dict(rows=2, say="A sell limit sits above the current price. It waits to sell higher, for "
                                      "example at a profit target."),
                     dict(rows=3, say="A sell stop also sits below the current price, but it does the opposite job. "
                                      "It sells if price falls, usually to get you out of a losing long trade."),
                     dict(rows=4, say="And a buy stop sits above the current price. It buys if price rises, to enter "
                                      "a breakout, or to get out of a losing short trade. Shorts are coming in two "
                                      "lessons' time."),
                 ]),
            dict(id="stopmarket", chapter="Stop-market orders", kind="flow", fixed=True,
                 heading="How a stop-market order works",
                 nodes=[("You buy", "At $50.00"), ("Sell stop", "Stop price $48.00"), ("Price falls", "Reaches $48.00"),
                        ("Triggered", "Becomes a market order"), ("Filled", "Next price, e.g. $47.97")],
                 segs=[
                     dict(upto=0, say="Let's walk through a stop-market order with example numbers. You buy one hundred "
                                      "shares at fifty dollars."),
                     dict(upto=1, say="You decide your idea is wrong if price falls to forty eight dollars. So you place "
                                      "a sell stop with a stop price of forty eight dollars."),
                     dict(upto=2, say="Nothing happens while price stays above forty eight. Then price falls and "
                                      "reaches your stop price."),
                     dict(upto=3, say="Your stop is triggered, and becomes a market order to sell."),
                     dict(upto=4, say="Like any market order, it's filled at the next price available. Here, forty "
                                      "seven dollars ninety seven, three cents below your stop."),
                     dict(upto=4, note="Stop-market: you get out, but not at an exact price.",
                          say="So a stop-market order almost always gets you out. But like every market order, the "
                              "exact price isn't promised."),
                 ]),
            dict(id="stopchart", chapter="A stop-market on a chart", kind="pattern", fixed=True,
                 heading="A stop-market on a chart",
                 path=[[0, 0.45], [4, 0.58], [7, 0.52], [10, 0.62], [13, 0.58], [16, 0.68], [19, 0.55], [22, 0.6],
                       [24, 0.45], [25, 0.39], [28, 0.3], [31, 0.34], [34, 0.26]], noise=0.025,
                 marks=[dict(kind="hline", y=0.6, label="BOUGHT AT $50.00", color="entry", x0=10, x1=25, phase=1),
                        dict(kind="hline", y=0.4, label="SELL STOP $48.00", color="stop", x0=10, phase=1),
                        dict(kind="arrow", at=25, where="low", text="FILLED AT $47.97", dx=-6, dy=0.16,
                             color="stop", phase=2)],
                 segs=[
                     dict(upto=11, phase=1, label="EXAMPLE NUMBERS",
                          say="Here's the same trade on an illustrative example chart. You bought at fifty dollars, "
                              "with a sell stop at forty eight dollars."),
                     dict(upto=24, phase=1, label="EXAMPLE NUMBERS",
                          say="Price moves around for a while, and then starts to fall towards your stop."),
                     dict(upto=26, phase=1, label="EXAMPLE NUMBERS",
                          say="A candle trades down through forty eight dollars. Your stop is triggered."),
                     dict(upto=26, phase=2, label="EXAMPLE NUMBERS",
                          say="You're filled at forty seven dollars ninety seven. On one hundred shares, you lose two "
                              "hundred and three dollars, very close to the two hundred you planned."),
                     dict(upto=35, phase=2, label="EXAMPLE NUMBERS",
                          say="Price kept falling after that. The stop did its job: a small, planned loss, instead of "
                              "a much bigger one."),
                 ]),
            dict(id="gap", chapter="When price gaps", kind="pattern", fixed=True,
                 heading="When price gaps past your stop",
                 path=[[0, 0.5], [4, 0.62], [8, 0.56], [11, 0.64], [14, 0.58], [17, 0.62], [20, 0.5], [21, 0.2, "gap"],
                       [24, 0.14], [27, 0.22], [30, 0.12]], noise=0.025,
                 marks=[dict(kind="hline", y=0.6, label="BOUGHT AT $50.00", color="entry", x0=8, x1=21, phase=1),
                        dict(kind="hline", y=0.4, label="SELL STOP $48.00", color="stop", x0=8, phase=1),
                        dict(kind="measure", x=20.4, y0=0.4, y1=0.21, label="THE GAP", color="accent", phase=2),
                        dict(kind="arrow", at=21, where="high", text="FILLED NEAR $46.00", dx=-7, dy=-0.12,
                             color="stop", phase=3)],
                 segs=[
                     dict(upto=21, phase=1, label="EXAMPLE NUMBERS",
                          say="Now the honest part. Same trade, same stop at forty eight dollars, on another "
                              "illustrative chart. The market closes for the night at about forty nine dollars."),
                     dict(upto=22, phase=1, label="EXAMPLE NUMBERS",
                          say="Overnight there's bad news. The next morning, price opens far lower, at about forty "
                              "six dollars. It never traded at forty eight at all."),
                     dict(upto=22, phase=2, label="EXAMPLE NUMBERS",
                          say="That jump is called a gap, from the gaps lesson. Price jumped straight past your stop."),
                     dict(upto=22, phase=3, label="EXAMPLE NUMBERS",
                          say="Your stop is triggered at the open, and the market order fills near forty six dollars. "
                              "You lose about four hundred dollars, double the two hundred you planned."),
                     dict(upto=31, phase=3, label="EXAMPLE NUMBERS",
                          say="That hurts, but you are out, and the loss stopped growing. A stop-market order can't "
                              "promise your price, especially across gaps and big news."),
                 ]),
            dict(id="stoplimit", chapter="Stop-limit orders", kind="cards", fixed=True,
                 heading="Stop-limit orders", segs=[
                     dict(say="So what if you want control over the price? That's what a stop-limit order is for. "
                              "Example numbers again.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="A stop-limit order has two prices. The stop price is the trigger. The limit price is "
                              "the worst price you'll accept.", show="TWO PRICES: a stop and a limit"),
                     dict(say="For example: a sell stop-limit with a stop at forty eight dollars, and a limit at "
                              "forty seven dollars eighty.", show="Stop $48.00, limit $47.80"),
                     dict(say="When price reaches forty eight, the order is triggered. But instead of a market order, "
                              "it becomes a limit order to sell at forty seven eighty or better.",
                          show="Triggered → a limit order at $47.80 or better"),
                     dict(say="If price is still above forty seven eighty, you're filled, and you never sell below "
                              "your limit. That's the benefit.", show="✓  You never sell below your limit"),
                     dict(say="But if price drops below forty seven eighty before you're filled, your order just sits "
                              "there, unfilled. And you're still in the trade.",
                          show="✗  Below your limit? No fill. Still in."),
                 ]),
            dict(id="nofill", chapter="The stop-limit gap risk", kind="pattern", fixed=True,
                 heading="The stop-limit gap risk",
                 path=[[0, 0.5], [4, 0.62], [8, 0.56], [11, 0.64], [14, 0.58], [17, 0.62], [20, 0.5], [21, 0.2, "gap"],
                       [24, 0.14], [27, 0.22], [30, 0.12]], noise=0.025,
                 marks=[dict(kind="hline", y=0.6, label="BOUGHT AT $50.00", color="entry", x0=8, x1=21, phase=1),
                        dict(kind="hline", y=0.4, label="STOP $48.00", color="stop", x0=8, phase=1),
                        dict(kind="hline", y=0.38, label="LIMIT $47.80", color="accent", dashed=True, x0=8, phase=1),
                        dict(kind="text", x=26, y=0.3, text="NO FILL", color="stop", size=30, phase=2)],
                 segs=[
                     dict(upto=21, phase=1, label="EXAMPLE NUMBERS",
                          say="Now let's replay the gap, on the same illustrative chart, with a stop-limit instead. "
                              "Stop at forty eight dollars, limit at forty seven eighty."),
                     dict(upto=22, phase=1, label="EXAMPLE NUMBERS",
                          say="Price opens at about forty six dollars. Your stop is triggered, and a limit order to "
                              "sell at forty seven eighty or better goes to the market."),
                     dict(upto=22, phase=2, label="EXAMPLE NUMBERS",
                          say="But nobody will pay forty seven eighty. Price is far below your limit. So there's no "
                              "fill, and you still own the shares."),
                     dict(upto=31, phase=2, label="EXAMPLE NUMBERS",
                          say="Price keeps falling, to about forty five dollars twenty. Your loss is now about four "
                              "hundred and eighty dollars, and still growing, because your protection never filled."),
                     dict(upto=31, phase=2, label="EXAMPLE NUMBERS",
                          say="This is the key risk of a stop-limit. It controls the price, but in a gap or a fast "
                              "crash, it can leave you with no exit at all. You'd have to act yourself."),
                 ]),
            dict(id="compare", chapter="Side by side", kind="compare", heading="Stop-market vs stop-limit",
                 cols=["", "Stop-market", "Stop-limit"],
                 rows=[["Prices you set", "One: the stop", "Two: the stop and a limit"],
                       ["Once triggered", "Becomes a market order", "Becomes a limit order"],
                       ["Fill", "Almost always", "Only at your limit or better"],
                       ["In a gap", "Filled, maybe much worse", "Maybe no fill at all"],
                       ["Main risk", "A worse price", "Still in a losing trade"]],
                 segs=[
                     dict(rows=0, say="Let's put the two side by side."),
                     dict(rows=1, say="A stop-market needs one price, the stop. A stop-limit needs two, the stop and "
                                      "the limit."),
                     dict(rows=2, say="Once triggered, a stop-market becomes a market order, and a stop-limit becomes "
                                      "a limit order."),
                     dict(rows=3, say="So a stop-market is almost always filled. A stop-limit only fills at your limit "
                                      "or better."),
                     dict(rows=4, say="In a gap, the stop-market gets you out, maybe at a much worse price. The "
                                      "stop-limit may not get you out at all."),
                     dict(rows=5, say="It's the same trade-off as last lesson, price against certainty. For "
                                      "protecting a losing trade, many traders put getting out first."),
                 ]),
            dict(id="entries", chapter="Buy stops for entries", kind="cards", heading="Buy stops for entries", segs=[
                dict(say="Stops aren't only for getting out. Here's how they're used to get in.", show=None),
                dict(say="Say price has been stuck under a resistance level. You only want to buy if it breaks "
                         "above. A buy stop just above the level does that for you.",
                     show="Buy stop above resistance = buy the break"),
                dict(say="If price never breaks out, the order is never triggered, and you never enter.",
                     show="No break? No trade."),
                dict(say="If it does break out, you're filled as price moves up fast. So slippage on breakout "
                         "entries is common, just like with stop-losses.", show="Breakouts move fast: expect slippage"),
                dict(say="And remember the trap lessons: many breakouts fail. A buy stop gets you in on the break, "
                         "but it can't tell a real breakout from a fake one.", show="It can't tell real from fake"),
                dict(say="So an entry stop still needs a plan, including a stop-loss, before it's triggered.",
                     show="An entry stop still needs a stop-loss"),
            ]),
            dict(id="triggers", chapter="Trigger surprises", kind="cards", heading="Trigger surprises", segs=[
                dict(say="Stops can surprise you in a few other ways. Here are the most common.", show=None),
                dict(say="A quick spike. A single fast wick can touch your stop and trigger it, and then price "
                         "turns straight back.", show="A quick wick can trigger your stop"),
                dict(say="What triggers it. Some brokers trigger on the last traded price, others on the bid or the "
                         "ask. In wide spreads, that can matter.", show="Last price, bid or ask? It differs."),
                dict(say="Trading hours. Some stops only work during regular trading hours, and may not trigger in "
                         "early or late sessions.", show="Some stops only work in regular hours"),
                dict(say="And where the stop is held. Some platforms keep your stop on their own servers, others "
                         "send it to the exchange.", show="Held by the broker or the exchange"),
                dict(say="None of this is bad. But it's different everywhere, so check how your broker handles "
                         "this, and test it on a demo account.", show="Check how your broker handles this"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the stop order mistakes beginners make most often.", show=None),
                dict(say="Thinking the stop price is the price you'll get. It's only a trigger. Plan for some "
                         "slippage.", show="1. Treating the stop price as your fill"),
                dict(say="Setting a stop-limit with the limit very close to the stop, so a small jump leaves you "
                         "unfilled.", show="2. A stop-limit with no room"),
                dict(say="Mixing up the side or the type. A sell limit below the price fills straight away, which "
                         "is not what you wanted.", show="3. Sell limit where a sell stop belongs"),
                dict(say="Moving a stop further away to avoid a loss. The loss grows beyond your plan.",
                     show="4. Moving the stop further away"),
                dict(say="And placing the stop where it's simply too close, inside normal price noise, so it's hit "
                         "by every small wiggle.", show="5. A stop inside normal price noise"),
            ]),
            dict(id="checklist", chapter="Your stop order checklist", kind="flow", heading="Your stop order checklist",
                 nodes=[("Level", "Where you're wrong"), ("Side", "Sell or buy stop"),
                        ("Type", "Stop-market or stop-limit"), ("Gaps", "News or overnight?"),
                        ("Broker", "Check how it triggers")],
                 segs=[
                     dict(upto=0, say="Here's a checklist for every stop order. First, the level: where on the chart is "
                                      "your idea clearly wrong? Where stops go gets its own lesson soon."),
                     dict(upto=1, say="Second, the side. A long trade needs a sell stop below. A short trade needs a "
                                      "buy stop above."),
                     dict(upto=2, say="Third, the type. Do you care most about getting out, or about the price you get?"),
                     dict(upto=3, say="Fourth, gaps. Are you holding overnight, over a weekend, or through big news? "
                                      "Then expect that your stop may fill worse than planned."),
                     dict(upto=4, say="And fifth, your broker. Check what triggers the stop, and in which hours it works."),
                     dict(upto=4, note="A stop limits the damage. It can't promise the price.",
                          say="A stop is one of the most important tools you have. It limits the damage. It just "
                              "can't promise the exact price."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="When a stop-market order is triggered, it becomes...",
                          options=["A limit order", "A market order", "Cancelled"], answer=1, tag="WHAT HAPPENS?"),
                     dict(text="You're long. Where does a sell stop usually go?",
                          options=["Below the current price", "Above the current price", "At the current price"],
                          answer=0, tag="WHERE DOES IT GO?"),
                     dict(text="Sell stop-limit: stop $48.00, limit $47.80. Price gaps to $46. What happens?",
                          options=["Filled at $48.00", "Filled at $46.00", "No fill, still in the trade"],
                          answer=2, tag="THE GAP RISK"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. When a stop-market order is triggered, what does it become? A, "
                             "a limit order. B, a market order. Or C, it's cancelled.",
                          "The answer is B, a market order.",
                          "That's why a stop-market is almost always filled, but at the next available price, not an "
                          "exact one.") +
                       _q(1, "Question two. You're in a long trade. Where does a sell stop usually go? A, below the "
                             "current price. B, above the current price. Or C, at the current price.",
                          "The answer is A, below the current price.",
                          "A sell stop gets you out if price falls, so it sits below the current price, at the level "
                          "where your idea is wrong.") +
                       _q(2, "Question three. You have a sell stop-limit with a stop at forty eight dollars and a "
                             "limit at forty seven eighty. Price gaps down to forty six dollars. What happens? A, "
                             "filled at forty eight. B, filled at forty six. Or C, no fill, and you're still in the "
                             "trade.",
                          "The answer is C, no fill, and you're still in the trade.",
                          "The stop is triggered, but the limit order won't sell below forty seven eighty, and price "
                          "is far below that. That's the stop-limit gap risk.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A stop order waits until price reaches your stop price. Then it's triggered and becomes a "
                         "real order.", show="Stop price = a trigger"),
                dict(say="Sell stops sit below the current price, buy stops above. Limits are the other way round.",
                     show="Sell stop below, buy stop above"),
                dict(say="A stop-market becomes a market order. It almost always fills, but gaps can make the price "
                         "much worse.", show="Stop-market: fills, maybe at a worse price"),
                dict(say="A stop-limit becomes a limit order. It controls the price, but in a gap it may never fill.",
                     show="Stop-limit: price control, may not fill"),
                dict(say="Stop orders behave differently between brokers, so check how yours handles them, and "
                         "practise on a demo account first.", show="Check your broker. Practise on demo."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll put entries, stops and targets together with bracket "
                         "orders and OCO orders.", show="Next: Bracket and OCO Orders"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson nineteen.", show="See you in lesson 19"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-19  (topics 046, 047)
    "a19_bracket_oco_orders": dict(
        code="A-19", track="A", topics=[46, 47], playlist=START_HERE,
        title="Bracket and OCO Orders",
        titles=["Bracket Orders and OCO Orders Explained for Complete Beginners",
                "What Is a Bracket Order? OCO Orders, Stops and Targets (Beginner Lesson 19)",
                "Start Here: One-Cancels-Other and Bracket Orders, Simply Explained"],
        thumb=("BRACKET", "& OCO", "START HERE"), thumb_tag="BEGINNER LESSON 19",
        thumb_setup="breakout_retest", panel_tag="START HERE\nlesson 19",
        level="Start Here - lesson 19", seo_setup=None,
        extra_tags=["bracket order explained", "what is an oco order", "one cancels other order",
                    "bracket order stop loss take profit", "oco order breakout", "order types for beginners",
                    "how to set a stop and target", "beginner trading course"],
        hashtags=["#bracketorder", "#ocoorder", "#ordertypes", "#tradingforbeginners"],
        summary=("Lesson 19 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what an "
                 "OCO, or one-cancels-other, order is, how a bracket order joins an entry, a stop-loss and a "
                 "take-profit into one plan, and how OCO orders can catch a breakout in either direction. Includes "
                 "flow diagrams, chart examples with a win and an honest loss, example numbers, the limits of these "
                 "orders, common mistakes and a practice quiz. Order handling differs between brokers, so always "
                 "check your own broker."),
        objectives=["Why separate exit orders can cause trouble",
                    "What an OCO order is, and how it works",
                    "What a bracket order is: entry, stop and target",
                    "A bracket that wins and a bracket that loses, on charts",
                    "Using OCO orders for a breakout in either direction",
                    "Their limits, common mistakes, a routine and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Every trade needs two exits: one for when you're wrong, and one for when you're right. "
                              "But you can't be glued to the screen waiting for either."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="In the last two lessons you learned limit orders and stop orders. Today you'll learn "
                              "how to link them together, so your whole plan is in the market at once."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. This lesson is about two order types: OCO orders, and "
                              "bracket orders. What they do, how they help, and where they can still let you down."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, the problem these orders solve: what can go wrong with separate exit orders.",
                     show="The problem with separate exits"),
                dict(say="Then OCO orders: what one-cancels-other means, step by step.", show="OCO: one cancels other"),
                dict(say="Next, bracket orders, which put your entry, stop and target together.",
                     show="Brackets: entry, stop and target together"),
                dict(say="We'll watch a bracket win and a bracket lose, and use OCO orders for a breakout.",
                     show="A win, a loss, and a breakout"),
                dict(say="And finally, the limits of these orders, common mistakes, a routine and a quiz.",
                     show="Limits, mistakes, a routine and a quiz"),
            ]),
            dict(id="problem", chapter="The problem", kind="cards", heading="The problem with separate exits", segs=[
                dict(say="Imagine you've bought a stock, and you want two exits waiting in the market.", show=None),
                dict(say="Below the price, a sell stop, to get you out if you're wrong. Above the price, a sell "
                         "limit, to take profit if you're right.", show="A sell stop below, a sell limit above"),
                dict(say="Now say the profit target is hit. You've sold your shares. Great.",
                     show="The target fills: you're out"),
                dict(say="But the stop order is still sitting there. If price later falls to it, it sells shares "
                         "you no longer own.", show="The old stop is still waiting"),
                dict(say="Depending on your account, that can open a brand new short trade you never wanted, or "
                         "simply be rejected. Either way, it's a mess.", show="It can open a trade you never wanted"),
                dict(say="Leftover orders like this are sometimes called orphan orders. Linking your orders "
                         "together is how you avoid them.", show="Leftover orders: link them instead"),
            ]),
            dict(id="oco", chapter="What is an OCO order?", kind="cards", heading="What is an OCO order?", segs=[
                dict(say="That's exactly what an OCO order fixes.", show=None),
                dict(say="OCO stands for one cancels other. It's two orders linked together as a pair.",
                     show="OCO = One Cancels Other"),
                dict(say="When one of the two orders is filled, the other one is cancelled automatically.",
                     show="One fills → the other is cancelled"),
                dict(say="The most common use is a stop-loss and a take-profit on the same trade. Only one of them "
                         "can ever happen, so the other should disappear.", show="Most common: a stop and a target"),
                dict(say="A take-profit is simply a limit order at your profit target. A stop-loss is a stop order "
                         "at the level where your idea is wrong.", show="Take-profit = a limit. Stop-loss = a stop."),
                dict(say="If only part of one order fills, platforms handle the other order in different ways. "
                         "Check how your broker handles this.", show="Partial fills: check your broker"),
            ]),
            dict(id="ocoflow", chapter="OCO step by step", kind="flow", fixed=True, heading="OCO step by step",
                 nodes=[("Long trade", "Bought at $50.00"), ("Stop", "Sell stop at $49.00"),
                        ("Target", "Sell limit at $52.00"), ("One fills", "Target hit at $52"),
                        ("Cancelled", "The stop is removed")],
                 segs=[
                     dict(upto=0, say="Let's walk through it with example numbers. You bought one hundred shares at "
                                      "fifty dollars."),
                     dict(upto=1, say="One half of the pair is a sell stop at forty nine dollars. If it's hit, you lose "
                                      "about one hundred dollars."),
                     dict(upto=2, say="The other half is a sell limit at fifty two dollars. If it's hit, you make about "
                                      "two hundred dollars."),
                     dict(upto=3, say="Price rises, and the target is hit first. Your shares are sold at fifty two."),
                     dict(upto=4, say="The moment that happens, the stop order is cancelled automatically. Nothing is "
                                      "left behind."),
                     dict(upto=4, note="Whichever fills first, the other is cancelled.",
                          say="It works the same way the other way round. If the stop is hit first, the target is "
                              "cancelled."),
                 ]),
            dict(id="ocochart", chapter="OCO on a chart", kind="pattern", fixed=True, heading="OCO on a chart",
                 path=[[0, 0.48], [3, 0.55], [6, 0.47], [9, 0.58], [12, 0.52], [15, 0.63], [18, 0.57], [21, 0.72],
                       [23, 0.66], [26, 0.75], [29, 0.7], [32, 0.78]], noise=0.022,
                 marks=[dict(kind="hline", y=0.5, label="BOUGHT AT $50.00", color="entry", x1=21, phase=1),
                        dict(kind="hline", y=0.7, label="TARGET: SELL LIMIT $52.00", color="target", x0=1, phase=2),
                        dict(kind="hline", y=0.4, label="STOP: SELL STOP $49.00", color="stop", x0=1, phase=2,
                             until=4),
                        dict(kind="point", at=21, where="high", label="TARGET FILLED", color="target", phase=3),
                        dict(kind="text", x=12, y=0.4, text="STOP CANCELLED", color="muted", size=26, phase=4)],
                 segs=[
                     dict(upto=3, phase=1, label="EXAMPLE NUMBERS",
                          say="Here it is on an illustrative example chart. You've just bought at fifty dollars."),
                     dict(upto=3, phase=2, label="EXAMPLE NUMBERS",
                          say="You place an OCO pair: a stop at forty nine dollars below, and a target at fifty two "
                              "dollars above. Now you don't need to watch every candle."),
                     dict(upto=20, phase=2, label="EXAMPLE NUMBERS",
                          say="Price moves up and down for a while. Neither order is touched, so both keep waiting."),
                     dict(upto=22, phase=2, label="EXAMPLE NUMBERS",
                          say="Then a strong candle pushes up to fifty two dollars."),
                     dict(upto=22, phase=3, label="EXAMPLE NUMBERS",
                          say="Your target is filled. You've made about two hundred dollars, before costs."),
                     dict(upto=22, phase=4, label="EXAMPLE NUMBERS",
                          say="And the stop is cancelled at the same moment. Your trade is completely finished, with "
                              "no orders left behind."),
                 ]),
            dict(id="bracket", chapter="What is a bracket order?", kind="cards", heading="What is a bracket order?",
                 segs=[
                     dict(say="Now let's go one step further: the bracket order.", show=None),
                     dict(say="A bracket order is an entry order with a stop-loss and a take-profit attached to it, "
                              "all sent together.", show="BRACKET = entry + stop + target"),
                     dict(say="It's called a bracket because the stop and the target sit on either side of your entry, "
                              "like brackets around it.", show="Stop and target sit either side of the entry"),
                     dict(say="The stop and the target only become active once the entry is filled. If the entry "
                              "never fills, they never do anything.", show="Exits wake up only after the entry fills"),
                     dict(say="Once they're active, they work as an OCO pair. Whichever fills first cancels the other.",
                          show="Then the exits work as an OCO pair"),
                     dict(say="The big benefit is discipline. Your whole plan is decided and placed before the trade "
                              "starts, when you're calm.", show="Your whole plan, placed while you're calm"),
                 ]),
            dict(id="bracketflow", chapter="A bracket step by step", kind="flow", fixed=True,
                 heading="A bracket step by step",
                 nodes=[("Entry", "Buy limit at $50.00"), ("Filled", "You own 100 shares"),
                        ("Exits on", "Stop $49, target $52"), ("One fills", "Stop OR target"),
                        ("Done", "The other is cancelled")],
                 segs=[
                     dict(upto=0, say="Here's a bracket, step by step, with example numbers. The entry is a buy limit at "
                                      "fifty dollars, for one hundred shares."),
                     dict(upto=1, say="Price comes down to fifty dollars, and the entry is filled."),
                     dict(upto=2, say="Only now do the two exits become active: a stop at forty nine dollars, and a "
                                      "target at fifty two dollars."),
                     dict(upto=3, say="From here, price decides. Either the stop is hit, for a loss of about one hundred "
                                      "dollars, or the target is hit, for a gain of about two hundred."),
                     dict(upto=4, say="Whichever happens first, the other order is cancelled, and the trade is over."),
                     dict(upto=4, note="Example: risk about $100 to make about $200.",
                          say="So before the trade even starts, you know the most you planned to lose, and what you're "
                              "aiming to make."),
                 ]),
            dict(id="bracketloss", chapter="A bracket that loses", kind="pattern", fixed=True,
                 heading="A bracket that loses",
                 path=[[0, 0.62], [3, 0.68], [6, 0.6], [9, 0.65], [12, 0.49], [14, 0.56], [17, 0.52], [19, 0.58],
                       [22, 0.38], [25, 0.3], [28, 0.33], [31, 0.25]], noise=0.022,
                 marks=[dict(kind="hline", y=0.5, label="BUY LIMIT $50.00", color="entry", x0=4, phase=1),
                        dict(kind="hline", y=0.7, label="TARGET $52.00", color="target", x0=4, phase=1, until=4,
                             dashed=True),
                        dict(kind="hline", y=0.4, label="STOP $49.00", color="stop", x0=4, phase=1, dashed=True),
                        dict(kind="point", at=12, where="low", label="ENTRY FILLED", color="entry", phase=2),
                        dict(kind="point", at=22, where="low", color="stop", phase=3),
                        dict(kind="text", x=14, y=0.33, text="STOPPED OUT AT $49", color="stop", size=24, phase=3),
                        dict(kind="text", x=17, y=0.76, text="TARGET CANCELLED", color="muted", size=26, phase=4)],
                 segs=[
                     dict(upto=5, phase=1, label="EXAMPLE NUMBERS",
                          say="Now an honest one, on another illustrative chart. Same bracket: buy limit at fifty, "
                              "stop at forty nine, target at fifty two. The dashed exits are waiting, not active yet."),
                     dict(upto=13, phase=1, label="EXAMPLE NUMBERS",
                          say="Price falls to fifty dollars."),
                     dict(upto=13, phase=2, label="EXAMPLE NUMBERS",
                          say="The entry is filled, and both exits are now live."),
                     dict(upto=23, phase=2, label="EXAMPLE NUMBERS",
                          say="Price bounces a little, but then it turns and falls through forty nine dollars."),
                     dict(upto=23, phase=3, label="EXAMPLE NUMBERS",
                          say="The stop is hit. You lose about one hundred dollars, which is what you planned, plus "
                              "any slippage and costs."),
                     dict(upto=32, phase=4, label="EXAMPLE NUMBERS",
                          say="The target is cancelled automatically. Price kept falling, but you were already out. A "
                              "bracket can't make a trade win. It makes sure the plan is followed."),
                 ]),
            dict(id="breakout", chapter="OCO for breakouts", kind="pattern", fixed=True,
                 heading="OCO for breakouts",
                 path=[[0, 0.5], [3, 0.6], [6, 0.46], [9, 0.6], [12, 0.45], [15, 0.59], [18, 0.46], [21, 0.58],
                       [23, 0.54], [24, 0.74], [27, 0.69], [30, 0.82]], noise=0.022,
                 marks=[dict(kind="zone", y0=0.45, y1=0.6, x0=0, x1=23, label="RANGE", color="level", phase=1),
                        dict(kind="hline", y=0.63, label="BUY STOP", color="entry", x0=14, phase=2),
                        dict(kind="hline", y=0.42, label="SELL STOP", color="stop", x0=14, phase=2, until=4),
                        dict(kind="point", at=24, where="high", label="BUY STOP TRIGGERED", color="entry", phase=3),
                        dict(kind="text", x=27, y=0.38, text="SELL STOP CANCELLED", color="muted", size=24, phase=4)],
                 segs=[
                     dict(upto=23, phase=1,
                          say="OCO orders can also be used to enter. Here's an illustrative example chart. Price has "
                              "been stuck in a range, and you don't know which way it will break."),
                     dict(upto=23, phase=2,
                          say="So you place an OCO pair: a buy stop just above the range, and a sell stop just below "
                              "it. Whichever side breaks first gets you in."),
                     dict(upto=25, phase=2, say="Price breaks out upwards."),
                     dict(upto=25, phase=3, say="The buy stop is triggered, and you're in a long trade."),
                     dict(upto=31, phase=4,
                          say="The sell stop is cancelled, so you don't also get pulled into a short. You'd still need "
                              "a stop-loss for the new trade, and remember: many breakouts fail."),
                 ]),
            dict(id="compare", chapter="Side by side", kind="compare", heading="Separate vs OCO vs bracket",
                 cols=["", "Separate orders", "OCO pair", "Bracket"],
                 rows=[["What it is", "Each order alone", "Two linked orders", "Entry + linked exits"],
                       ["After one exit fills", "Other stays open", "Other is cancelled", "Other is cancelled"],
                       ["Placed", "One at a time", "Once you're in", "Before you're in"],
                       ["Main risk", "Leftover orders", "Gaps and slippage", "Gaps and slippage"]],
                 segs=[
                     dict(rows=0, say="Let's compare the three ways to manage your exits."),
                     dict(rows=1, say="Separate orders stand alone. An OCO pair is two linked orders. A bracket is an "
                                      "entry with linked exits attached."),
                     dict(rows=2, say="When one exit fills, separate orders leave the other one open. OCO and bracket "
                                      "orders cancel it for you."),
                     dict(rows=3, say="You usually place an OCO pair once you're already in a trade. A bracket is "
                                      "placed before you're in, together with the entry."),
                     dict(rows=4, say="And the risks. Separate orders can leave leftovers behind. Linked orders still "
                                      "face gaps and slippage, because the stop inside them is still a stop order."),
                 ]),
            dict(id="limits", chapter="What they can't do", kind="cards", heading="What they can't do", segs=[
                dict(say="These orders are helpful, but let's be honest about what they can't do.", show=None),
                dict(say="They don't remove gap risk. The stop inside a bracket is a normal stop order. As you saw "
                         "last lesson, price can jump straight past it.", show="Gaps can still jump your stop"),
                dict(say="They don't pick good trades. A bracket on a bad idea is still a bad idea, just an "
                         "organised one.", show="They don't make a bad idea good"),
                dict(say="Partial fills can be messy. If only part of your entry fills, platforms size the exits in "
                         "different ways.", show="Partial fills are handled differently"),
                dict(say="Some platforms hold linked orders on their own computers, not at the exchange. If the "
                         "connection fails, behaviour can differ.", show="Where are the links held?"),
                dict(say="And not every broker offers every type, or names them the same way. Check how your broker "
                         "handles this, and practise on a demo account.", show="Check how your broker handles this"),
            ]),
            dict(id="modify", chapter="Changing a live bracket", kind="cards", heading="Changing a live bracket",
                 segs=[
                     dict(say="Once a bracket is live, most platforms let you change the stop or the target. That's "
                              "useful, but it's also where many beginners break their own plan.", show=None),
                     dict(say="Changing an order usually means dragging the line on the chart, or editing the price "
                              "in the order list. The link between the exits normally stays in place.",
                          show="Drag the line, or edit the order"),
                     dict(say="A simple rule keeps you safe. You may move a stop to reduce your risk, but never move "
                              "it further away to avoid a loss.", show="Move a stop to cut risk, never to add it"),
                     dict(say="Moving the target is less dangerous, but ask yourself why. Is it your plan, or is it "
                              "hope?", show="Moving the target? Plan or hope?"),
                     dict(say="Trailing stops and break-even stops get their own lesson in the risk playlist.",
                          show="Trailing stops: in the risk playlist"),
                     dict(say="And whenever you change an order, check the order list again, so you know exactly "
                              "what's waiting in the market.", show="After any change, check the order list"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the bracket and OCO mistakes beginners make most often.", show=None),
                dict(say="Closing a trade by hand, and forgetting that separate exit orders are still open.",
                     show="1. Closing by hand, leaving orders behind"),
                dict(say="Putting the stop and the target the wrong way round, like a sell limit below the price, "
                         "which fills straight away.", show="2. Stop and target the wrong way round"),
                dict(say="Setting the target so far away it's almost never hit, while the stop is close by.",
                     show="3. Targets far beyond reason"),
                dict(say="Cancelling the stop when the trade goes against you, but keeping the target. That removes "
                         "your protection.", show="4. Cancelling the stop to 'give it room'"),
                dict(say="And never checking the order list after a trade. Always make sure nothing is left behind.",
                     show="5. Not checking open orders afterwards"),
            ]),
            dict(id="routine", chapter="Your bracket routine", kind="flow", heading="Your bracket routine",
                 nodes=[("Plan", "Entry, stop, target"), ("Check", "Sizes and sides"), ("Place", "As one bracket"),
                        ("Confirm", "All three show"), ("After", "No orders left")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine for every bracket. First, plan the three prices: the "
                                      "entry, the stop, and the target, from your chart."),
                     dict(upto=1, say="Second, check the size, and that each order is on the right side of the price."),
                     dict(upto=2, say="Third, place them together, as one bracket, so they're linked."),
                     dict(upto=3, say="Fourth, confirm that all three orders show on your platform, and that the exits "
                                      "are linked to the entry."),
                     dict(upto=4, say="And fifth, after the trade ends, check that no orders are left behind."),
                     dict(upto=4, note="Practise brackets on a demo account first.",
                          say="Try this on a demo account a few times first. Every platform's order screen looks a "
                              "little different."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="In an OCO pair, the target is filled. What happens to the stop?",
                          options=["It's cancelled", "It stays open", "It's filled too"], answer=0, tag="ONE CANCELS..."),
                     dict(text="Bracket: entry $50, stop $49, target $52, 100 shares. Planned loss if stopped?",
                          options=["About $49", "About $100", "About $200"], answer=1, tag="DO THE MATH"),
                     dict(text="A bracket's entry order never fills. What do the stop and target do?",
                          options=["The stop fills anyway", "The target fills anyway", "They never become active"],
                          answer=2, tag="NO ENTRY?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In an OCO pair, the target is filled. What happens to the stop? "
                             "A, it's cancelled. B, it stays open. Or C, it's filled too.",
                          "The answer is A, it's cancelled.",
                          "That's what one cancels other means. When one order fills, the other is cancelled "
                          "automatically.") +
                       _q(1, "Question two. A bracket has an entry at fifty dollars, a stop at forty nine, and a target "
                             "at fifty two, for one hundred shares. What's the planned loss if the stop is hit? A, "
                             "about forty nine dollars. B, about one hundred dollars. Or C, about two hundred dollars.",
                          "The answer is B, about one hundred dollars.",
                          "The stop is one dollar below the entry. One dollar times one hundred shares is one hundred "
                          "dollars, plus any slippage and costs.") +
                       _q(2, "Question three. A bracket's entry order never fills. What do the stop and the target do? "
                             "A, the stop fills anyway. B, the target fills anyway. Or C, they never become active.",
                          "The answer is C, they never become active.",
                          "In a bracket, the exits only wake up once the entry is filled. No entry means no trade, "
                          "and nothing to exit.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Separate exit orders can leave leftovers behind after a trade ends.",
                     show="Separate exits can leave leftovers"),
                dict(say="OCO means one cancels other. Two linked orders. When one fills, the other is cancelled.",
                     show="OCO: one fills, the other is cancelled"),
                dict(say="A bracket is an entry with a stop and a target attached. The exits wake up only after the "
                         "entry fills.", show="Bracket: entry + stop + target"),
                dict(say="OCO orders can also catch a breakout in either direction, but they can't tell a real "
                         "breakout from a fake one.", show="OCO entries: either direction"),
                dict(say="Linked orders still face gaps and slippage. Check how your broker handles them, and "
                         "always check for leftover orders.", show="Gaps still apply. Check for leftovers."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at going long and going short: trading rising "
                         "prices, trading falling prices, and the risks of each.",
                     show="Next: Going Long and Going Short"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson twenty.", show="See you in lesson 20"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-20  (topics 048, 049)
    "a20_going_long_going_short": dict(
        code="A-20", track="A", topics=[48, 49], playlist=START_HERE,
        title="Going Long and Going Short",
        titles=["Going Long vs Going Short Explained for Complete Beginners",
                "What Is Short Selling? Long and Short Positions, Simply Explained (Beginner Lesson 20)",
                "Start Here: How Going Long and Going Short Work, and the Risks of Each"],
        thumb=("LONG", "VS SHORT", "START HERE"), thumb_tag="BEGINNER LESSON 20",
        thumb_setup="trendline", panel_tag="START HERE\nlesson 20",
        level="Start Here - lesson 20", seo_setup=None,
        extra_tags=["going long vs going short", "what is short selling", "short selling explained",
                    "long and short positions", "how to short a stock", "short selling risk",
                    "shorting futures vs stocks", "trading for beginners", "beginner trading course"],
        hashtags=["#shortselling", "#longandshort", "#tradingbasics", "#tradingforbeginners"],
        summary=("Lesson 20 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what "
                 "going long and going short mean, how short selling a stock works (borrow, sell, buy back), why a "
                 "short has no limit on its loss in theory, the extra costs and rules of shorting, and how shorting "
                 "futures differs from shorting stocks in general terms. Includes example numbers, a winning and a "
                 "losing short on charts, common mistakes and a practice quiz. Rules and costs differ between "
                 "brokers and countries, so always check your own broker."),
        objectives=["What going long means, with example numbers",
                    "What going short means: borrow, sell, buy back",
                    "Long vs short, side by side",
                    "Why a short's loss has no limit in theory",
                    "The extra costs and rules of shorting, and futures vs stocks",
                    "Common mistakes, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern",
                 path=[[0, 0.78], [3, 0.88], [6, 0.8], [9, 0.85], [12, 0.66], [14, 0.72], [17, 0.55], [19, 0.6],
                       [22, 0.42], [24, 0.48], [27, 0.3], [29, 0.36], [32, 0.2], [34, 0.25], [36, 0.14]], noise=0.025,
                 segs=[
                     dict(upto=14, label="AN EXAMPLE PRICE CHART",
                          say="Look at this chart. The price is falling. Most beginners think the only thing to do "
                              "here is wait. But some traders try to profit from moves like this."),
                     dict(upto=26, label="AN EXAMPLE PRICE CHART",
                          say="To do that, they go short. It sounds strange at first: selling something you don't own. "
                              "And it carries a risk that buying doesn't have."),
                     dict(upto=37, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn what going long and going short really "
                              "mean, how short selling works step by step, and the honest risks of each."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, going long, the kind of trade most people already understand.",
                     show="Going long, with example numbers"),
                dict(say="Then going short: how you can sell first and buy later.",
                     show="Going short: borrow, sell, buy back"),
                dict(say="We'll compare the two, and see why a short's loss has no limit in theory.",
                     show="Long vs short, and the unlimited-loss risk"),
                dict(say="Then the extra costs and rules of shorting, and how futures are different from stocks.",
                     show="Costs, rules, and futures vs stocks"),
                dict(say="And finally, common mistakes, a checklist and a quiz.", show="Mistakes, a checklist and a quiz"),
            ]),
            dict(id="long", chapter="Going long", kind="cards", heading="Going long", segs=[
                dict(say="Let's start with going long.", show=None),
                dict(say="Going long means buying something, hoping to sell it later at a higher price. If you own "
                         "it, you're long.", show="LONG = buy first, sell later, higher"),
                dict(say="You profit if the price rises, and lose if it falls. It's how most people first think "
                         "about trading and investing.", show="Price up = profit. Price down = loss."),
                dict(say="An open trade is called a position. So if you bought and still hold it, you have a long "
                         "position.", show="POSITION = a trade you still hold"),
                dict(say="Without leverage, the worst case is that the price falls to zero. You'd lose everything "
                         "you paid, but no more than that.", show="Worst case without leverage: price to zero"),
                dict(say="With leverage, from the leverage lesson, losses can be bigger than your deposit. So size "
                         "and stops matter on both sides.", show="With leverage, you can lose more"),
            ]),
            dict(id="longex", chapter="A long trade in numbers", kind="flow", fixed=True,
                 heading="A long trade in numbers",
                 nodes=[("Buy", "100 shares at $50"), ("Cost", "$5,000"), ("Rises", "Sell at $55: +$500"),
                        ("Falls", "Sell at $45: −$500")],
                 segs=[
                     dict(upto=0, say="Here's a long trade with example numbers. You buy one hundred shares at fifty "
                                      "dollars each."),
                     dict(upto=1, say="That costs five thousand dollars, before fees."),
                     dict(upto=2, say="If the price rises to fifty five dollars and you sell, you make five dollars a "
                                      "share. Times one hundred, that's a profit of five hundred dollars."),
                     dict(upto=3, say="If the price falls to forty five dollars and you sell, you lose five dollars a "
                                      "share. That's a loss of five hundred dollars."),
                     dict(upto=3, note="Long: you profit when the price rises.",
                          say="So a long trade is simple: buy low, sell higher. Or, when it goes wrong, sell lower "
                              "than you paid."),
                 ]),
            dict(id="short", chapter="Going short", kind="cards", heading="Going short", segs=[
                dict(say="Now the opposite: going short.", show=None),
                dict(say="Going short means selling first, hoping to buy back later at a lower price. You profit if "
                         "the price falls.", show="SHORT = sell first, buy back later, lower"),
                dict(say="But how can you sell shares you don't own? With stocks, your broker lends them to you, "
                         "from its own stock or from other clients.", show="With stocks: you BORROW the shares"),
                dict(say="You sell the borrowed shares straight away, at today's price.",
                     show="Then you SELL them at today's price"),
                dict(say="Later, you buy the same number of shares back, hopefully cheaper, and return them to the "
                         "lender. This is called covering your short.", show="Later you BUY BACK and return them"),
                dict(say="Your profit or loss is the difference between the price you sold at and the price you "
                         "bought back at.", show="Result = sell price − buy-back price"),
            ]),
            dict(id="shortflow", chapter="Short selling step by step", kind="flow", fixed=True,
                 heading="Short selling, step by step",
                 nodes=[("Borrow", "100 shares"), ("Sell", "At $50: +$5,000"), ("Price falls", "To $45"),
                        ("Buy back", "At $45: −$4,500"), ("Return", "Keep $500")],
                 segs=[
                     dict(upto=0, say="Let's walk through a short with example numbers. First, you borrow one hundred "
                                      "shares through your broker."),
                     dict(upto=1, say="You sell them at fifty dollars each. Five thousand dollars comes into your "
                                      "account, but you still owe one hundred shares."),
                     dict(upto=2, say="Then the price falls to forty five dollars."),
                     dict(upto=3, say="You buy one hundred shares back at forty five dollars. That costs four thousand "
                                      "five hundred dollars."),
                     dict(upto=4, say="You return the shares to the lender. Five thousand in, four thousand five hundred "
                                      "out. You keep five hundred dollars, before fees and borrowing costs."),
                     dict(upto=4, note="Short: you profit when the price falls.",
                          say="Most platforms do the borrowing for you when you press sell. But it's still happening, "
                              "and it has a cost."),
                 ]),
            dict(id="shortchart", chapter="A short on a chart", kind="pattern", fixed=True,
                 heading="A short trade on a chart",
                 path=[[0, 0.55], [3, 0.66], [6, 0.6], [9, 0.74], [12, 0.66], [14, 0.71], [17, 0.6], [19, 0.64],
                       [22, 0.46], [24, 0.52], [27, 0.33], [28, 0.3], [31, 0.36], [34, 0.27]], noise=0.022,
                 marks=[dict(kind="hline", y=0.7, label="SOLD SHORT AT $50.00", color="entry", x0=12, phase=1),
                        dict(kind="hline", y=0.3, label="BOUGHT BACK AT $45.00", color="target", x0=12, phase=3),
                        dict(kind="measure", x=30, y0=0.7, y1=0.3, label="+$5 A SHARE", color="target", phase=4)],
                 segs=[
                     dict(upto=15, phase=1, label="EXAMPLE NUMBERS",
                          say="Here's the same short on an illustrative example chart. You sell short at fifty "
                              "dollars, near the top of a rally."),
                     dict(upto=29, phase=2, label="EXAMPLE NUMBERS",
                          say="Price starts to fall. On a short, every drop in price is money in your favour."),
                     dict(upto=29, phase=3, label="EXAMPLE NUMBERS",
                          say="At forty five dollars, you buy the shares back and close the trade."),
                     dict(upto=29, phase=4, label="EXAMPLE NUMBERS",
                          say="Sold at fifty, bought back at forty five. Five dollars a share, times one hundred "
                              "shares, is five hundred dollars, before costs. The chart is upside down from a long "
                              "trade, but the maths is the same."),
                 ]),
            dict(id="compare", chapter="Long vs short", kind="compare", heading="Long vs short",
                 cols=["", "Long", "Short"],
                 rows=[["First step", "Buy", "Sell (stocks: borrowed)"],
                       ["You profit when", "Price rises", "Price falls"],
                       ["You exit by", "Selling", "Buying back"],
                       ["Worst case", "Price falls to zero", "Price keeps rising"],
                       ["Biggest loss", "What you paid (no leverage)", "No limit, in theory"]],
                 segs=[
                     dict(rows=0, say="Let's put long and short side by side."),
                     dict(rows=1, say="A long trade starts with buying. A short trade starts with selling, and with "
                                      "stocks, those shares are borrowed."),
                     dict(rows=2, say="A long profits when the price rises. A short profits when the price falls."),
                     dict(rows=3, say="You exit a long by selling. You exit a short by buying back."),
                     dict(rows=4, say="The worst case for a long is the price falling to zero. The worst case for a "
                                      "short is the price rising, and rising, and rising."),
                     dict(rows=5, say="So without leverage, a long can lose what you paid, and no more. A short has no "
                                      "limit on its loss, in theory. Let's see why."),
                 ]),
            dict(id="unlimited", chapter="The unlimited-loss risk", kind="compare", fixed=True,
                 heading="Short 100 shares at $50",
                 cols=["", "If the price rises to", "Your loss"],
                 rows=[["A small move", "$55", "−$500"],
                       ["A big move", "$75", "−$2,500"],
                       ["Price doubles", "$100", "−$5,000"],
                       ["Price triples", "$150", "−$10,000"]],
                 segs=[
                     dict(rows=0, say="Here's why shorts are riskier in theory. You're short one hundred shares at fifty "
                                      "dollars. Example numbers only."),
                     dict(rows=1, say="If price rises to fifty five dollars, you lose five hundred dollars."),
                     dict(rows=2, say="If it rises to seventy five, you lose two thousand five hundred dollars."),
                     dict(rows=3, say="If it doubles to one hundred dollars, you lose five thousand dollars. That's "
                                      "already as much as a long could lose if the price went to zero."),
                     dict(rows=4, say="And if it triples to one hundred and fifty, you lose ten thousand dollars, twice "
                                      "the money you received when you sold."),
                     dict(rows=4, say="A price can only fall to zero, but there's no ceiling on how high it can go. "
                                      "That's why a stop-loss on every short isn't optional."),
                 ]),
            dict(id="shortloss", chapter="A short that goes wrong", kind="pattern", fixed=True,
                 heading="A short that goes wrong",
                 path=[[0, 0.4], [3, 0.5], [6, 0.42], [9, 0.53], [11, 0.47], [14, 0.55], [16, 0.44], [18, 0.56],
                       [20, 0.6], [21, 0.78], [23, 0.84], [26, 0.95], [29, 0.88], [32, 0.98]], noise=0.022,
                 marks=[dict(kind="hline", y=0.5, label="SOLD SHORT AT $50.00", color="entry", x0=9, phase=1),
                        dict(kind="hline", y=0.7, label="BUY STOP $52.00", color="stop", x0=9, phase=1),
                        dict(kind="arrow", at=21, where="high", text="STOPPED OUT: ABOUT −$200", dx=-8, dy=0.06,
                             color="stop", phase=2),
                        dict(kind="text", x=29, y=0.6, text="NO STOP: ABOUT −$480", color="muted", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=12, phase=1, label="EXAMPLE NUMBERS",
                          say="Now the honest side, on another illustrative chart. You sell short one hundred shares "
                              "at fifty dollars, with a buy stop at fifty two. Remember, a short's stop goes above."),
                     dict(upto=22, phase=1, label="EXAMPLE NUMBERS",
                          say="Price drifts sideways, then suddenly jumps higher, maybe on good news for the company."),
                     dict(upto=22, phase=2, label="EXAMPLE NUMBERS",
                          say="Your buy stop is triggered, and you buy back near fifty two dollars. You lose about two "
                              "hundred dollars, plus any slippage."),
                     dict(upto=33, phase=3, label="EXAMPLE NUMBERS",
                          say="Without that stop, price kept climbing to about fifty four eighty. That's a loss of "
                              "about four hundred and eighty dollars, and nothing says it had to stop there."),
                 ]),
            dict(id="costs", chapter="Extra costs and rules", kind="cards", heading="Extra costs and rules of shorting",
                 segs=[
                     dict(say="Shorting stocks comes with extra costs and rules that buying doesn't have.", show=None),
                     dict(say="You usually need a margin account, a type of account that lets you borrow. Your broker "
                              "decides if you qualify.", show="Usually needs a MARGIN account"),
                     dict(say="Borrowing shares has a fee, often charged every day you hold the short. Some shares are "
                              "hard to borrow, and cost much more, or can't be shorted at all.",
                          show="A borrow fee, and some can't be borrowed"),
                     dict(say="If the company pays a dividend while you're short, you usually have to pay that amount "
                              "to the lender.", show="You may owe the dividend"),
                     dict(say="The lender can ask for the shares back, and your broker may close your short, even at a "
                              "bad moment.", show="Your short can be closed by the broker"),
                     dict(say="And regulators sometimes limit short selling, for example after very big falls. Rules "
                              "differ by country and change over time, so check how your broker handles this.",
                          show="Rules differ by country: check your broker"),
                 ]),
            dict(id="futures", chapter="Shorting futures vs stocks", kind="compare",
                 heading="Shorting futures vs stocks",
                 cols=["", "Stocks", "Futures"],
                 rows=[["Borrowing", "Yes, shares are borrowed", "No, you sell a contract"],
                       ["Borrow fees", "Yes, can be high", "None"],
                       ["Long and short", "Short has extra rules", "Work the same way"],
                       ["Account", "Usually a margin account", "A futures account, with margin"],
                       ["Loss in theory", "No limit on a short", "Can exceed your deposit"]],
                 segs=[
                     dict(rows=0, say="Shorting works differently in different markets. Here are stocks and futures, "
                                      "in general terms. Futures had their own lesson earlier in Start Here."),
                     dict(rows=1, say="With stocks, you must borrow the shares before selling. With futures, there's "
                                      "nothing to borrow. A futures contract is an agreement, so you can simply sell one."),
                     dict(rows=2, say="So stocks come with borrow fees. Futures don't."),
                     dict(rows=3, say="With futures, going long and going short work the same way. With stocks, the "
                                      "short side has extra rules."),
                     dict(rows=4, say="Both need the right kind of account. Futures always use margin, a deposit held "
                                      "against the trade."),
                     dict(rows=5, say="And both can lose more than you put in. A short stock has no limit in theory, "
                                      "and futures losses can exceed your deposit. Check your broker for current details."),
                 ]),
            dict(id="beginners", chapter="Should beginners short?", kind="cards", heading="Should beginners short?",
                 segs=[
                     dict(say="So should a beginner short at all? Here's an honest view.", show=None),
                     dict(say="Shorting is a normal part of trading. It lets you act on falling markets, and some "
                              "people use it to protect long positions.", show="A normal tool, used on falling markets"),
                     dict(say="But falling markets can be fast and wild, and sudden jumps against shorts can be "
                              "violent, as many traders rush to buy back at once.",
                          show="Moves against shorts can be violent"),
                     dict(say="So learn the long side first. Then practise shorts on a demo account, with small size.",
                          show="Learn long first. Practise shorts on demo."),
                     dict(say="And never hold a short without a stop-loss. The unlimited-loss risk is real.",
                          show="Never short without a stop-loss"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the long and short mistakes beginners make most often.", show=None),
                dict(say="Putting the stop on the wrong side. A long's stop goes below the entry. A short's stop "
                         "goes above.", show="1. The stop on the wrong side"),
                dict(say="Shorting something just because it has gone up a lot. Prices that look too high can keep "
                         "rising for a long time.", show="2. Shorting because it 'looks too high'"),
                dict(say="Forgetting borrow fees and dividends, which quietly eat into a short held for weeks.",
                     show="3. Forgetting borrow fees and dividends"),
                dict(say="Holding a short through big company news, like earnings, where price can gap far above "
                         "your stop.", show="4. Holding a short through big news"),
                dict(say="And adding to a losing short as price rises, making the position bigger exactly when it's "
                         "going wrong.", show="5. Adding to a losing short"),
            ]),
            dict(id="checklist", chapter="Your direction checklist", kind="flow", heading="Your direction checklist",
                 nodes=[("Direction", "Long or short?"), ("Allowed?", "Can you short it?"),
                        ("Stop side", "Below long, above short"), ("Costs", "Fees, borrow, dividends"),
                        ("Size", "Small, on demo first")],
                 segs=[
                     dict(upto=0, say="Here's a checklist before any trade. First, the direction. Do you expect the price "
                                      "to rise, or to fall?"),
                     dict(upto=1, say="Second, if it's a short, check that your account and your broker allow it, and "
                                      "that the shares can be borrowed."),
                     dict(upto=2, say="Third, the stop side. Below the entry for a long, above the entry for a short."),
                     dict(upto=3, say="Fourth, costs. Normal fees for both, plus borrow fees and dividends for a short "
                                      "stock."),
                     dict(upto=4, say="And fifth, size. Keep it small, and practise shorts on a demo account first."),
                     dict(upto=4, note="Long or short: the stop comes first.",
                          say="Whichever direction you choose, the stop is planned before the entry. Every single time."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You sell short at $40 and buy back at $36, 100 shares. Result before costs?",
                          options=["+$400", "−$400", "+$36"], answer=0, tag="DO THE MATH"),
                     dict(text="Where does the stop-loss go on a short trade?",
                          options=["Below the entry", "Above the entry", "No stop is needed"], answer=1,
                          tag="WHICH SIDE?"),
                     dict(text="Why is a short riskier than a long, in theory?",
                          options=["Prices can't fall", "Price has no ceiling", "Shorts have no fees"], answer=1,
                          tag="THE BIG RISK"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You sell short one hundred shares at forty dollars, and buy them "
                             "back at thirty six. What's the result before costs? A, plus four hundred dollars. B, "
                             "minus four hundred dollars. Or C, plus thirty six dollars.",
                          "The answer is A, plus four hundred dollars.",
                          "You sold at forty and bought back at thirty six, four dollars lower. Four dollars times one "
                          "hundred shares is four hundred dollars.") +
                       _q(1, "Question two. Where does the stop-loss go on a short trade? A, below the entry. B, above "
                             "the entry. Or C, no stop is needed.",
                          "The answer is B, above the entry.",
                          "A short loses money when price rises, so the stop is a buy stop above the entry.") +
                       _q(2, "Question three. Why is a short riskier than a long, in theory? A, prices can't fall. B, "
                             "price has no ceiling. Or C, shorts have no fees.",
                          "The answer is B, price has no ceiling.",
                          "A price can only fall to zero, but it can keep rising without limit. So a short's possible "
                          "loss has no limit, in theory.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Going long means buy first, sell later. You profit if the price rises.",
                     show="Long: buy first, profit if price rises"),
                dict(say="Going short means sell first, buy back later. With stocks, you borrow the shares. You "
                         "profit if the price falls.", show="Short: borrow, sell, buy back"),
                dict(say="Without leverage, a long can lose what you paid. A short has no limit on its loss, in "
                         "theory.", show="A short's loss has no limit in theory"),
                dict(say="Shorting stocks has extra costs and rules: margin, borrow fees, dividends and possible "
                         "recalls. Futures need no borrowing.", show="Borrow fees, dividends, rules. Futures differ."),
                dict(say="Long or short, plan the stop first: below for a long, above for a short.",
                     show="Stop below a long, above a short"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll learn where to put a stop-loss and a take-profit on a "
                         "chart, and how to measure reward against risk.",
                     show="Next: Stop-Loss, Take-Profit and Reward-to-Risk"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson twenty one.", show="See you in lesson 21"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-21  (topics 051, 052, 053)
    "a21_stop_loss_take_profit": dict(
        code="A-21", track="A", topics=[51, 52, 53], playlist=START_HERE,
        title="Stop-Loss, Take-Profit and Reward-to-Risk",
        titles=["Stop-Loss, Take-Profit and Reward-to-Risk Explained for Complete Beginners",
                "Where to Put Your Stop-Loss and Take-Profit, and How to Measure R:R (Beginner Lesson 21)",
                "Start Here: Reward-to-Risk Ratio Explained with Simple Example Numbers"],
        thumb=("STOP-LOSS", "TAKE-PROFIT", "& R:R"), thumb_tag="BEGINNER LESSON 21",
        thumb_setup="trendline_bounce", panel_tag="START HERE\nlesson 21",
        level="Start Here - lesson 21", seo_setup=None,
        extra_tags=["stop loss and take profit", "where to put a stop loss", "reward to risk ratio",
                    "risk reward ratio explained", "how to set a take profit", "stop loss placement",
                    "risk management for beginners", "beginner trading course"],
        hashtags=["#stoploss", "#takeprofit", "#riskreward", "#tradingforbeginners"],
        summary=("Lesson 21 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what a "
                 "stop-loss and a take-profit are, where they usually go on a chart, and how to measure the "
                 "reward-to-risk ratio of a trade, with worked example numbers for long and short trades. See how "
                 "reward-to-risk links to the win rate you need, how costs shrink it, and the honest limits of "
                 "chasing big ratios. Includes a chart example, common mistakes, a checklist and a practice quiz."),
        objectives=["What a stop-loss is, and where it goes on a chart",
                    "What a take-profit is, and where targets come from",
                    "How to measure reward-to-risk, step by step",
                    "Worked examples for long and short trades",
                    "How reward-to-risk links to the win rate you need",
                    "Honest limits, mistakes, a checklist and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="trendline_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Before you enter any trade, you should be able to answer two questions. Where will I "
                              "get out if I'm wrong? And where will I get out if I'm right?"),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Most beginners only think about the entry. But the two exits decide how much you can "
                              "lose, how much you can make, and whether the trade is worth taking at all."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn the stop-loss, the take-profit, and the "
                              "reward-to-risk ratio, with simple example numbers you can check yourself."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, the stop-loss: what it is, and where it usually goes on a chart.",
                     show="The stop-loss, and where it goes"),
                dict(say="Then the take-profit, and where targets usually come from.",
                     show="The take-profit, and where targets come from"),
                dict(say="Next, the reward-to-risk ratio, measured step by step.", show="Reward-to-risk, step by step"),
                dict(say="Then worked examples, and how reward-to-risk links to how often you need to win.",
                     show="Worked examples, and the win rate you need"),
                dict(say="And finally, the honest limits, common mistakes, a checklist and a quiz.",
                     show="Limits, mistakes, a checklist and a quiz"),
            ]),
            dict(id="stoploss", chapter="What is a stop-loss?", kind="cards", heading="What is a stop-loss?", segs=[
                dict(say="Let's start with the stop-loss.", show=None),
                dict(say="A stop-loss is the price where you accept that your trade idea was wrong, and get out with "
                         "a small, planned loss.", show="STOP-LOSS = where your idea is wrong"),
                dict(say="In lesson eighteen you saw the order that does this job: a stop order. On a long trade "
                         "it's a sell stop below the entry. On a short, a buy stop above.",
                     show="Long: below the entry. Short: above."),
                dict(say="You decide it before you enter, when you're calm, not in the middle of a losing trade.",
                     show="Decided BEFORE you enter"),
                dict(say="The key idea: a stop belongs where the chart says you're wrong, not at a random amount of "
                         "money you feel like losing.", show="The chart decides the stop, not your wallet"),
                dict(say="And a stop can't promise your exact price. Gaps and fast markets can fill it worse, as "
                         "you saw with stop orders.", show="It limits the loss, but can't promise the price"),
            ]),
            dict(id="placement", chapter="Exits on a chart", kind="pattern", fixed=True,
                 heading="Where stops and targets go",
                 path=[[0, 0.8], [3, 0.9], [6, 0.7], [8, 0.74], [11, 0.37], [13, 0.6], [15, 0.52], [17, 0.38],
                       [19, 0.5], [21, 0.62], [23, 0.56], [25, 0.72], [27, 0.92], [30, 0.8]], noise=0.022,
                 marks=[dict(kind="zone", y0=0.34, y1=0.4, x0=2, label="SUPPORT", color="level", phase=1),
                        dict(kind="hline", y=0.9, label="PREVIOUS HIGH", color="muted", dashed=True, x0=2, phase=1,
                             until=4),
                        dict(kind="hline", y=0.5, label="ENTRY $100.00", color="entry", x0=17, phase=2),
                        dict(kind="hline", y=0.3, label="STOP $99.00", color="stop", x0=17, phase=3),
                        dict(kind="hline", y=0.9, label="TARGET $102.00", color="target", x0=17, phase=4)],
                 segs=[
                     dict(upto=18, phase=1, label="EXAMPLE NUMBERS",
                          say="Here's an illustrative example chart, with example numbers. Price has fallen to a "
                              "support area, around ninety nine fifty, and bounced from it twice."),
                     dict(upto=20, phase=2, label="EXAMPLE NUMBERS",
                          say="You decide to buy at one hundred dollars, as price starts to lift away from support."),
                     dict(upto=20, phase=3, label="EXAMPLE NUMBERS",
                          say="Where's the stop? If price breaks clearly below support, the idea is wrong. So the stop "
                              "goes a little below the support area, at ninety nine dollars, with some room for noise."),
                     dict(upto=20, phase=4, label="EXAMPLE NUMBERS",
                          say="Where's the target? A sensible place is just before the next obvious level, here the "
                              "previous high, at about one hundred and two dollars."),
                     dict(upto=31, phase=4, label="EXAMPLE NUMBERS",
                          say="This time price reached the target. It won't always. The point is that both exits came "
                              "from the chart, before the trade started."),
                 ]),
            dict(id="stoprules", chapter="Good stop placement", kind="cards", heading="Good stop placement", segs=[
                dict(say="Here are some general guidelines for placing a stop.", show=None),
                dict(say="Put it beyond a level that matters: below support for a long, above resistance for a short.",
                     show="Beyond a level that matters"),
                dict(say="Give it a little room. Prices wiggle, and a stop right on the level is often hit by a "
                         "single wick.", show="Leave room for normal wiggles"),
                dict(say="Not too tight. A tiny stop looks cheap, but it gets hit by noise again and again.",
                     show="Too tight = stopped out by noise"),
                dict(say="Not too far either. A very distant stop means a big loss per share, so your position must "
                         "be much smaller. That's the next lesson.", show="Too far = a much smaller position"),
                dict(say="And if there's no sensible place for a stop, that's a sign to skip the trade.",
                     show="No sensible stop? No trade."),
            ]),
            dict(id="takeprofit", chapter="What is a take-profit?", kind="cards", heading="What is a take-profit?",
                 segs=[
                     dict(say="Now the other exit: the take-profit.", show=None),
                     dict(say="A take-profit is the price where you plan to close a winning trade and lock in the gain. "
                              "It's often called the target.", show="TAKE-PROFIT = your planned exit in profit"),
                     dict(say="It's usually a limit order: a sell limit above the entry on a long, or a buy limit below "
                              "the entry on a short.", show="Usually a limit order"),
                     dict(say="Targets often go just before the next obvious level, like a previous high or low, where "
                              "price may stall.", show="Often: just before the next level"),
                     dict(say="Some traders use a fixed multiple of their risk instead, like twice the distance to the "
                              "stop. We'll measure that in a moment.", show="Or: a multiple of your risk"),
                     dict(say="Without a target, many beginners watch a winner turn into a loser, hoping for more.",
                          show="No plan = winners turn into losers"),
                 ]),
            dict(id="targets", chapter="Two ways to set a target", kind="compare", heading="Two ways to set a target",
                 cols=["", "Level target", "Fixed multiple of risk"],
                 rows=[["Based on", "The next level on the chart", "Your stop distance, e.g. 2×"],
                       ["Good at", "Respecting where price may stall", "Simple and consistent"],
                       ["Weak at", "The ratio changes every trade", "Can ignore a level in the way"],
                       ["Often used for", "Reading charts by hand", "Testing a set of rules"]],
                 segs=[
                     dict(rows=0, say="There are two common ways to choose a target, and many traders combine them."),
                     dict(rows=1, say="A level target is based on the chart: the next support, resistance, or previous "
                                      "high or low. A fixed target is a multiple of your risk, like twice the stop "
                                      "distance."),
                     dict(rows=2, say="Level targets respect the places where price often stalls. Fixed targets are "
                                      "simple, and the same every time."),
                     dict(rows=3, say="The weakness of level targets is that the ratio changes from trade to trade. The "
                                      "weakness of fixed targets is that a big level might sit right in the way."),
                     dict(rows=4, say="So a sensible habit is to set a fixed target, then check the chart. If a level "
                                      "blocks the path, the trade may not be worth it."),
                 ]),
            dict(id="rr", chapter="Reward-to-risk", kind="cards", fixed=True, heading="Reward-to-risk", segs=[
                dict(say="Now we can measure whether a trade is worth taking. Example numbers only.",
                     show="EXAMPLE NUMBERS ONLY"),
                dict(say="Risk is the distance from your entry to your stop. Entry one hundred, stop ninety nine: "
                         "your risk is one dollar a share.", show="RISK = entry − stop = $1"),
                dict(say="Reward is the distance from your entry to your target. Entry one hundred, target one "
                         "hundred and two: your reward is two dollars a share.", show="REWARD = target − entry = $2"),
                dict(say="The reward-to-risk ratio is the reward divided by the risk. Two dollars divided by one "
                         "dollar is two. We say two to one.", show="R:R = reward ÷ risk = $2 ÷ $1 = 2:1"),
                dict(say="In the risk lessons, one unit of risk is called one R. So this target is plus two R, and "
                         "the stop is minus one R.", show="Target = +2R. Stop = −1R."),
                dict(say="You'll also hear it called risk-to-reward, or risk reward. The idea is the same: how much "
                         "you aim to make for every dollar you risk.", show="Same idea, different names"),
            ]),
            dict(id="ladder", chapter="The ladder", kind="risk", fixed=True,
                 rows=["Entry: $100", "Stop: $99", "Risk: $1 a share = 1R", "Target: $102",
                       "Reward: $2 a share = 2R", "R:R = $2 ÷ $1 = 2:1"],
                 segs=[
                     dict(stage=1, rows=1, say="Here's the same trade as a price ladder. The entry is one hundred "
                                               "dollars."),
                     dict(stage=2, rows=3, say="The stop is at ninety nine. The red area is your risk: one dollar a share, "
                                               "which we call one R."),
                     dict(stage=3, rows=3, say="The dashed line is one R of profit, one dollar above the entry. Some "
                                               "traders use it as a checkpoint."),
                     dict(stage=4, rows=5, say="The target is one hundred and two dollars. The green area is your "
                                               "reward: two dollars a share, or two R."),
                     dict(stage=4, rows=6, say="Two dollars of reward for one dollar of risk. That's a reward-to-risk "
                                               "ratio of two to one."),
                 ]),
            dict(id="examples", chapter="Three worked examples", kind="compare", fixed=True,
                 heading="Three worked examples",
                 cols=["", "Trade A", "Trade B", "Trade C"],
                 rows=[["Entry", "$50.00", "$20.00", "$80.00"],
                       ["Stop", "$49.00", "$19.50", "$78.00"],
                       ["Target", "$53.00", "$21.00", "$81.00"],
                       ["Risk / reward", "$1 / $3", "$0.50 / $1", "$2 / $1"],
                       ["R:R", "3:1", "2:1", "0.5:1"]],
                 segs=[
                     dict(rows=0, say="Let's practise with three long trades. Example numbers only. Try to work out each "
                                      "one before I do."),
                     dict(rows=1, say="The entries are fifty dollars, twenty dollars, and eighty dollars."),
                     dict(rows=2, say="The stops are forty nine, nineteen fifty, and seventy eight."),
                     dict(rows=3, say="And the targets are fifty three, twenty one, and eighty one."),
                     dict(rows=4, say="Trade A risks one dollar to make three. Trade B risks fifty cents to make one "
                                      "dollar. Trade C risks two dollars to make just one."),
                     dict(rows=5, say="So A is three to one, B is two to one, and C is zero point five to one. Trade C "
                                      "risks more than it can make. Many traders would skip it, or look for a better "
                                      "entry."),
                 ]),
            dict(id="short", chapter="Reward-to-risk on a short", kind="cards", fixed=True,
                 heading="Reward-to-risk on a short", segs=[
                     dict(say="On a short trade, everything is flipped, but the maths is the same. Example numbers "
                              "again.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="You sell short at forty dollars. The stop goes above, at forty one dollars.",
                          show="Short at $40, stop above at $41"),
                     dict(say="The target goes below, at thirty seven dollars.", show="Target below at $37"),
                     dict(say="Your risk is forty one minus forty: one dollar a share.", show="Risk = $41 − $40 = $1"),
                     dict(say="Your reward is forty minus thirty seven: three dollars a share.",
                          show="Reward = $40 − $37 = $3"),
                     dict(say="So the reward-to-risk is three to one. Just remember: for a short, the stop is above "
                              "and the target is below.", show="R:R = 3:1. Stop above, target below."),
                 ]),
            dict(id="winrate", chapter="R:R and the win rate", kind="compare", fixed=True,
                 heading="Win rate needed to break even",
                 cols=["", "Win rate to break even", "Out of 12 trades"],
                 rows=[["R:R 1:1", "50%", "6 wins, 6 losses"],
                       ["R:R 2:1", "About 33%", "4 wins, 8 losses"],
                       ["R:R 3:1", "25%", "3 wins, 9 losses"]],
                 segs=[
                     dict(rows=0, say="Reward-to-risk matters because it decides how often you need to win. You met this "
                                      "idea in the risk playlist. Here's a quick reminder, before costs."),
                     dict(rows=1, say="At one to one, you need to win half your trades just to break even. Six wins and "
                                      "six losses out of twelve."),
                     dict(rows=2, say="At two to one, about one trade in three. Four wins make eight R, and eight losses "
                                      "cost eight R."),
                     dict(rows=3, say="At three to one, one trade in four. Three wins make nine R, and nine losses cost "
                                      "nine R."),
                     dict(rows=3, say="But here's the catch. Bigger targets are further away, so they're usually hit less "
                                      "often. A higher ratio doesn't automatically mean a better strategy."),
                 ]),
            dict(id="honest", chapter="The honest limits", kind="cards", fixed=True, heading="The honest limits",
                 segs=[
                     dict(say="Reward-to-risk is useful, but it's easy to fool yourself with it.", show=None),
                     dict(say="A planned ratio is just a plan. Price doesn't know where your target is.",
                          show="A plan, not a prediction"),
                     dict(say="You can fake a great ratio by squeezing your stop very tight. On paper it's five to one. "
                              "In real life, it gets stopped out by noise.", show="A squeezed stop fakes a good ratio"),
                     dict(say="Costs shrink it. With example costs of ten cents a share, a one dollar risk becomes one "
                              "dollar ten, and a two dollar reward becomes one dollar ninety.",
                          show="Costs: risk $1.10, reward $1.90"),
                     dict(say="So a planned two to one is really about one point seven to one after costs.",
                          show="2:1 becomes about 1.7:1"),
                     dict(say="And slippage on the stop can make real losses a little bigger than one R. Track your "
                              "real results, not just the plan.", show="Track real results, not just the plan"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the stop and target mistakes beginners make most often.", show=None),
                dict(say="Trading with no stop at all, and hoping a losing trade will come back.",
                     show="1. No stop, just hope"),
                dict(say="Placing the stop by money, like 'I'll lose fifty dollars', instead of where the chart says "
                         "you're wrong.", show="2. Stops placed by money, not the chart"),
                dict(say="Moving the stop further away once the trade goes against you.",
                     show="3. Moving the stop further away"),
                dict(say="Setting targets far beyond any sensible level, just to make the ratio look good.",
                     show="4. Dream targets to fake a good ratio"),
                dict(say="And closing winners early out of fear, while letting losers run to the stop. That quietly "
                         "turns a two to one plan into something much worse.", show="5. Cutting winners, keeping losers"),
            ]),
            dict(id="checklist", chapter="Your exit checklist", kind="flow", heading="Your exit checklist",
                 nodes=[("Level", "Support or resistance"), ("Stop", "Beyond it, with room"),
                        ("Target", "Before the next level"), ("Measure", "Reward ÷ risk"), ("Decide", "Take or skip")],
                 segs=[
                     dict(upto=0, say="Here's a checklist for every trade. First, find the level your trade is based on, "
                                      "like support for a long."),
                     dict(upto=1, say="Second, put the stop beyond that level, with a little room for normal wiggles."),
                     dict(upto=2, say="Third, put the target just before the next obvious level in your direction."),
                     dict(upto=3, say="Fourth, measure: reward divided by risk, ideally after costs."),
                     dict(upto=4, say="And fifth, decide. If the ratio is poor, or there's no sensible stop, skip the "
                                      "trade. There will be others."),
                     dict(upto=4, note="Both exits come from the chart, before the entry.",
                          say="Do this on a demo account until it becomes a habit. Both exits come from the chart, "
                              "before you ever press buy or sell."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Long at $30, stop $29, target $32. What's the reward-to-risk?",
                          options=["1:1", "2:1", "3:1"], answer=1, tag="DO THE MATH"),
                     dict(text="On a long trade from support, where does the stop usually go?",
                          options=["A little below support", "Right at the entry", "Above the target"], answer=0,
                          tag="WHERE IS THE STOP?"),
                     dict(text="At 1:1 reward-to-risk, what win rate breaks even (before costs)?",
                          options=["25%", "50%", "75%"], answer=1, tag="BREAK EVEN?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You go long at thirty dollars, with a stop at twenty nine and a "
                             "target at thirty two. What's the reward-to-risk? A, one to one. B, two to one. Or C, "
                             "three to one.",
                          "The answer is B, two to one.",
                          "The risk is one dollar, from thirty to twenty nine. The reward is two dollars, from thirty "
                          "to thirty two. Two divided by one is two to one.") +
                       _q(1, "Question two. On a long trade from support, where does the stop usually go? A, a little "
                             "below support. B, right at the entry. Or C, above the target.",
                          "The answer is A, a little below support.",
                          "If price breaks clearly below support, the idea is wrong. A little extra room helps you "
                          "avoid being stopped out by a single wick.") +
                       _q(2, "Question three. At one to one reward-to-risk, what win rate breaks even, before costs? A, "
                             "twenty five percent. B, fifty percent. Or C, seventy five percent.",
                          "The answer is B, fifty percent.",
                          "Each win makes one R and each loss costs one R, so you need to win half your trades just to "
                          "break even. Costs push that a little higher.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A stop-loss is where your idea is wrong. It comes from the chart, and it's set before you "
                         "enter.", show="Stop-loss: where the chart says you're wrong"),
                dict(say="A take-profit is your planned exit in profit, often just before the next obvious level.",
                     show="Take-profit: before the next level"),
                dict(say="Risk is entry to stop. Reward is entry to target. Reward divided by risk is the ratio.",
                     show="R:R = reward ÷ risk"),
                dict(say="A higher ratio means you can win less often, but far targets are hit less often too.",
                     show="Higher R:R = fewer wins needed, hit less often"),
                dict(say="Costs and slippage shrink the real ratio, so track your real results.",
                     show="Costs shrink it. Track real results."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll turn your stop into a position size: how much to buy "
                         "or sell, so each loss stays the size you planned.",
                     show="Next: Risk per Trade and Position Size"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson twenty two.", show="See you in lesson 22"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-22  (topics 054, 050)
    "a22_risk_per_trade_position": dict(
        code="A-22", track="A", topics=[54, 50], playlist=START_HERE,
        title="Risk per Trade and Position Size",
        titles=["Risk per Trade and Position Size Explained for Complete Beginners",
                "How Many Shares Should You Buy? Position Sizing Step by Step (Beginner Lesson 22)",
                "Start Here: Position Size = Risk ÷ Stop Distance, with Worked Examples"],
        thumb=("POSITION", "SIZE", "STEP BY STEP"), thumb_tag="BEGINNER LESSON 22",
        thumb_setup="impulse", panel_tag="START HERE\nlesson 22",
        level="Start Here - lesson 22", seo_setup=None,
        extra_tags=["position size calculator", "how to calculate position size", "risk per trade",
                    "position sizing for beginners", "how many shares to buy", "1 percent risk rule",
                    "stop distance position size", "risk management for beginners", "beginner trading course"],
        hashtags=["#positionsizing", "#riskmanagement", "#riskpertrade", "#tradingforbeginners"],
        summary=("Lesson 22 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn how to "
                 "turn your risk per trade into a position size: dollar risk divided by stop distance, then round "
                 "down. Worked example numbers show why the same risk gives very different sizes for tight and "
                 "wide stops, how buying power and costs change the answer, how it works for a short, and why "
                 "contracts sometimes mean you should skip the trade. Includes common mistakes, a routine and a "
                 "practice quiz."),
        objectives=["What risk per trade means, in one minute",
                    "The position size formula: risk ÷ stop distance",
                    "Worked examples, and why you always round down",
                    "Same risk, different stops: why sizes change",
                    "Buying power, costs, shorts and contracts",
                    "When sizing still goes wrong, mistakes and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="impulse", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Two traders take the same trade, with the same entry and the same stop. One loses fifty "
                              "dollars when it fails. The other loses five hundred."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="The chart was the same. The only difference was how much each one bought. That number is "
                              "the position size, and it's one of the most important decisions in trading."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn how to work out your position size, step "
                              "by step, so every loss stays the size you planned."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, a one-minute reminder of what risk per trade means.", show="Risk per trade, in one minute"),
                dict(say="Then the position size formula, and worked examples with example numbers.",
                     show="The formula, with worked examples"),
                dict(say="Next, why you always round down, and why tight and wide stops give very different sizes.",
                     show="Rounding down, and tight vs wide stops"),
                dict(say="Then buying power, costs, short trades, and contracts.",
                     show="Buying power, costs, shorts, contracts"),
                dict(say="And finally, when sizing still goes wrong, common mistakes, a routine and a quiz.",
                     show="What can still go wrong, and a quiz"),
            ]),
            dict(id="recap1", chapter="Risk per trade, recap", kind="cards", fixed=True,
                 heading="Risk per trade, in one minute", segs=[
                     dict(say="In the first risk lesson, on fixed-dollar and percentage risk, we covered this in depth. "
                              "Here's the short version.", show=None),
                     dict(say="Risk per trade is the money you'll lose if your stop is hit. You decide it before every "
                              "trade.", show="RISK PER TRADE = what you lose at the stop"),
                     dict(say="Many traders use a small percentage of their account. A common guideline is one percent "
                              "or less.", show="A common guideline: 1% or less"),
                     dict(say="For example, on a five thousand dollar account, one percent is fifty dollars. That's the "
                              "example we'll use today.", show="Example: $5,000 × 1% = $50"),
                     dict(say="Your risk rule gives you dollars. But your broker asks for shares, contracts or lots. "
                              "Position sizing is the bridge between the two.", show="Sizing turns dollars into shares"),
                 ]),
            dict(id="formula", chapter="The formula", kind="cards", fixed=True, heading="The formula", segs=[
                dict(say="Here's the whole idea in one line.", show=None),
                dict(say="First, find your risk per share: the distance from your entry to your stop.",
                     show="Risk per share = entry − stop"),
                dict(say="Then divide your dollar risk by that distance. The answer is how many shares to trade.",
                     show="SIZE = dollar risk ÷ risk per share"),
                dict(say="If the stop is hit, shares times risk per share comes back to your dollar risk. That's the "
                         "whole point.", show="Size × risk per share = your dollar risk"),
                dict(say="Notice the order, from the last lesson. The chart gives you the stop. Your rule gives you "
                         "the dollars. The size comes last.", show="Chart → stop → dollars → size"),
                dict(say="You never choose a size first and then squeeze the stop to fit.",
                     show="Never squeeze the stop to fit a size"),
            ]),
            dict(id="ladder", chapter="Example one: the ladder", kind="risk", fixed=True,
                 rows=["Account: $5,000", "Risk 1% = $50", "Entry: $100", "Stop: $99",
                       "Risk per share: $1", "Size: $50 ÷ $1 = 50 shares", "Position value: 50 × $100 = $5,000",
                       "But the risk is only $50"],
                 segs=[
                     dict(stage=0, rows=2, say="Let's start with simple example numbers. Account: five thousand dollars. "
                                               "One percent risk: fifty dollars."),
                     dict(stage=1, rows=3, say="You plan to buy at one hundred dollars."),
                     dict(stage=2, rows=5, say="The chart puts your stop at ninety nine dollars. So your risk per share "
                                               "is one dollar."),
                     dict(stage=2, rows=6, say="Fifty dollars divided by one dollar is fifty shares."),
                     dict(stage=2, rows=7, say="Here's something that surprises beginners. Fifty shares at one hundred "
                                               "dollars is worth five thousand dollars, your whole account."),
                     dict(stage=2, rows=8, say="But the money at risk is only fifty dollars, because the stop is one "
                                               "dollar away. Position value and risk are two different things."),
                 ]),
            dict(id="example2", chapter="Example two: rounding", kind="flow", fixed=True,
                 heading="Example two: an uneven answer",
                 nodes=[("Risk", "$50"), ("Entry", "$25.00"), ("Stop", "$24.40: $0.60 away"),
                        ("Divide", "$50 ÷ $0.60 = 83.3"), ("Round down", "83 shares")],
                 segs=[
                     dict(upto=0, say="Real numbers are rarely that tidy. Same account, same fifty dollar risk. Example "
                                      "numbers again."),
                     dict(upto=1, say="This time you plan to buy at twenty five dollars."),
                     dict(upto=2, say="The stop belongs at twenty four dollars forty. That's sixty cents below the entry."),
                     dict(upto=3, say="Fifty dollars divided by sixty cents is eighty three point three, and a bit."),
                     dict(upto=4, say="You can't usually buy a third of a share, so you round down, to eighty three "
                                      "shares."),
                     dict(upto=4, note="83 × $0.60 = $49.80, just under your $50.",
                          say="Check it: eighty three times sixty cents is forty nine dollars eighty. Just under your "
                              "fifty dollar limit."),
                 ]),
            dict(id="rounddown", chapter="Always round down", kind="cards", fixed=True, heading="Always round down",
                 segs=[
                     dict(say="Why down, and never up? Example numbers again.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="If you rounded eighty three point three up to eighty four shares, the risk would be "
                              "eighty four times sixty cents.", show="84 × $0.60 = $50.40"),
                     dict(say="That's fifty dollars forty. Only forty cents over, but now you've broken your own rule.",
                          show="$50.40 is over your $50 limit"),
                     dict(say="Small habits grow. Round up a little on every trade, add slippage and costs, and your "
                              "real losses creep well above your plan.", show="Small overs add up"),
                     dict(say="Rounding down keeps every loss at or under your limit. If the answer rounds down to "
                              "zero, the trade is too big for your account, so you skip it.",
                          show="Rounds down to zero? Skip the trade."),
                     dict(say="Some brokers offer fractional shares. Check how your broker handles this, but the rule "
                              "stays the same: never above your limit.", show="Fractional shares: check your broker"),
                 ]),
            dict(id="stops", chapter="Same risk, different stops", kind="compare", fixed=True,
                 heading="Same $50 risk, three stops",
                 cols=["", "Tight stop", "Medium stop", "Wide stop"],
                 rows=[["Stop distance", "$0.10", "$0.60", "$1.50"],
                       ["Shares", "500", "83", "33"],
                       ["Position value", "$12,500", "$2,075", "$825"],
                       ["Risk if stopped", "$50.00", "$49.80", "$49.50"]],
                 segs=[
                     dict(rows=0, say="Now let's keep the risk at fifty dollars and the entry at twenty five, and change "
                                      "only the stop. Example numbers only."),
                     dict(rows=1, say="A tight stop, ten cents away. A medium stop, sixty cents away. And a wide stop, "
                                      "one dollar fifty away."),
                     dict(rows=2, say="The tight stop allows five hundred shares. The medium stop, eighty three. The wide "
                                      "stop, only thirty three."),
                     dict(rows=3, say="So the position values are very different: twelve thousand five hundred dollars, "
                                      "two thousand and seventy five, and eight hundred and twenty five."),
                     dict(rows=4, say="But the risk is almost the same every time: about fifty dollars. That's the power "
                                      "of sizing. A wider stop isn't more risk. It just means a smaller position."),
                 ]),
            dict(id="buyingpower", chapter="Size vs buying power", kind="cards", fixed=True,
                 heading="Size vs buying power", segs=[
                     dict(say="Look again at that tight stop. Example numbers only.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Five hundred shares at twenty five dollars is twelve thousand five hundred dollars. But "
                              "the account only has five thousand.", show="500 × $25 = $12,500, account $5,000"),
                     dict(say="Without borrowing, the most you can buy is five thousand divided by twenty five: two "
                              "hundred shares.", show="Most you can buy: $5,000 ÷ $25 = 200"),
                     dict(say="So you'd take two hundred shares. With the ten cent stop, your risk is only twenty "
                              "dollars. That's fine. Less risk than allowed is always allowed.",
                          show="200 × $0.10 = $20 risk. That's fine."),
                     dict(say="What you should not do is use leverage just to reach a bigger size. As the leverage "
                              "lesson showed, it makes gaps and mistakes much more expensive.",
                          show="Don't borrow just to force a size"),
                     dict(say="So your size is the smaller of two numbers: what your risk allows, and what your account "
                              "can afford.", show="Size = the SMALLER of risk and buying power"),
                 ]),
            dict(id="short", chapter="Sizing a short trade", kind="cards", fixed=True,
                 heading="Sizing a short trade", segs=[
                     dict(say="The formula works the same way for shorts. You just measure the stop distance upwards. "
                              "Example numbers again.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="You plan to sell short at forty dollars, with a buy stop above at forty dollars eighty.",
                          show="Short at $40.00, stop $40.80"),
                     dict(say="The risk per share is eighty cents: stop minus entry.", show="Risk per share = $0.80"),
                     dict(say="Fifty dollars divided by eighty cents is sixty two point five. Round down to sixty two "
                              "shares.", show="$50 ÷ $0.80 = 62.5 → 62 shares"),
                     dict(say="Check: sixty two times eighty cents is forty nine dollars sixty. Under the limit.",
                          show="62 × $0.80 = $49.60  ✓"),
                     dict(say="Remember from lesson twenty: a short can jump far past its stop on a gap, so many "
                              "traders size shorts even more carefully.", show="Shorts can gap: size carefully"),
                 ]),
            dict(id="costs", chapter="Leave room for costs", kind="cards", fixed=True,
                 heading="Leave room for costs", segs=[
                     dict(say="One more refinement. Your real loss includes costs and slippage, not just the stop "
                              "distance. Example numbers only.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Say you expect about five cents a share in costs and slippage on the way out.",
                          show="Expected costs + slippage: $0.05 a share"),
                     dict(say="Add it to the stop distance. Sixty cents plus five cents is sixty five cents of real risk "
                              "per share.", show="$0.60 + $0.05 = $0.65 per share"),
                     dict(say="Fifty dollars divided by sixty five cents is seventy six point nine. Round down to "
                              "seventy six shares.", show="$50 ÷ $0.65 = 76.9 → 76 shares"),
                     dict(say="Now even with costs, the loss is about seventy six times sixty five cents: forty nine "
                              "dollars forty.", show="76 × $0.65 = $49.40  ✓"),
                     dict(say="Your own costs depend on your broker and market, so check your broker's pricing.",
                          show="Your costs: check your broker"),
                 ]),
            dict(id="contracts", chapter="Contracts and lots", kind="flow", fixed=True,
                 heading="Sizing in contracts",
                 nodes=[("Value", "Made-up: $50 a point"), ("Stop", "3 points = $150"),
                        ("Risk $500", "500 ÷ 150 = 3.3"), ("Round down", "3 contracts = $450"),
                        ("Risk $100", "0.67 → 0: skip")],
                 segs=[
                     dict(upto=0, say="Futures and forex use contracts or lots instead of shares, but the idea is "
                                      "identical. Here's a made-up contract that gains or loses fifty dollars for every "
                                      "point it moves."),
                     dict(upto=1, say="Your stop is three points away. So the risk is three times fifty: one hundred and "
                                      "fifty dollars per contract."),
                     dict(upto=2, say="If your risk is five hundred dollars, five hundred divided by one hundred and "
                                      "fifty is three point three."),
                     dict(upto=3, say="Round down to three contracts, for a planned risk of four hundred and fifty "
                                      "dollars."),
                     dict(upto=4, say="But if your risk is only one hundred dollars, the answer is zero point six seven. "
                                      "That rounds down to zero. Even one contract is too big, so you skip the trade."),
                     dict(upto=4, note="Made-up contract values. Check the exchange for real details.",
                          say="Real contract values differ a lot. The next lesson covers ticks and points properly. "
                              "Always check the exchange or your broker for current details."),
                 ]),
            dict(id="wrong", chapter="When sizing still fails", kind="cards", fixed=True, heading="When sizing still fails",
                 segs=[
                     dict(say="Position sizing is powerful, but it can't protect you from everything. Here's the honest "
                              "part.", show=None),
                     dict(say="Gaps. If price jumps past your stop, the loss can be much bigger than planned, as you "
                              "saw in the stop orders lesson.", show="Gaps can jump past your plan"),
                     dict(say="Several similar trades. Three trades in markets that move together can act like one "
                              "big trade, with three times the risk.", show="Similar trades add up to one big bet"),
                     dict(say="So add up your open risk. Three open trades at fifty dollars each is one hundred and "
                              "fifty dollars, three percent of a five thousand dollar account. Example numbers only.",
                          show="3 × $50 = $150 = 3% of $5,000"),
                     dict(say="Old numbers. If your account has changed, yesterday's size may be wrong today. "
                              "Recalculate before each trade.", show="Recalculate before every trade"),
                     dict(say="And typing errors. One extra zero turns fifty shares into five hundred. Read the ticket "
                              "before you send it.", show="One extra zero = ten times the risk"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the sizing mistakes beginners make most often.", show=None),
                dict(say="Using the same number of shares on every trade, no matter where the stop is.",
                     show="1. Same size on every trade"),
                dict(say="Rounding up, so every loss is a little over the plan.", show="2. Rounding up"),
                dict(say="Confusing position value with risk, and thinking a big position must mean a big risk, or "
                         "the other way round.", show="3. Mixing up position value and risk"),
                dict(say="Tightening the stop just to buy more shares. It looks the same on paper, but it gets "
                         "stopped out by noise.", show="4. Squeezing the stop to buy more"),
                dict(say="And forgetting costs, slippage, and the many trades you might have open at once.",
                     show="5. Forgetting costs and open trades"),
            ]),
            dict(id="routine", chapter="Your sizing routine", kind="flow", heading="Your sizing routine",
                 nodes=[("Risk", "Account × your %"), ("Distance", "Entry to stop"), ("Divide", "Risk ÷ distance"),
                        ("Round down", "Never up"), ("Check", "Buying power, costs")],
                 segs=[
                     dict(upto=0, say="Here's the routine for every trade. First, your dollar risk: your account times "
                                      "your risk percentage."),
                     dict(upto=1, say="Second, the distance from entry to stop, from the chart, plus a little for costs."),
                     dict(upto=2, say="Third, divide the dollar risk by that distance."),
                     dict(upto=3, say="Fourth, round down. Always down. If it's zero, skip the trade."),
                     dict(upto=4, say="And fifth, check the position value against your buying power, then read the "
                                      "ticket before you send it."),
                     dict(upto=4, note="Many platforms have a position size calculator. Learn it by hand first.",
                          say="Many platforms can calculate this for you. But do it by hand on a demo account first, so "
                              "you can spot when a number looks wrong."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You'll risk $60 and the stop is $0.40 away. How many shares?",
                          options=["15 shares", "150 shares", "240 shares"], answer=1, tag="DO THE MATH"),
                     dict(text="Your calculation says 47.8 shares. What do you buy?",
                          options=["47 shares", "48 shares", "50 shares"], answer=0, tag="ROUND WHICH WAY?"),
                     dict(text="Same dollar risk, but the stop is twice as far away. Your size...",
                          options=["Halves", "Doubles", "Stays the same"], answer=0, tag="WIDER STOP?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You'll risk sixty dollars, and the stop is forty cents away. How "
                             "many shares? A, fifteen. B, one hundred and fifty. Or C, two hundred and forty.",
                          "The answer is B, one hundred and fifty shares.",
                          "Sixty dollars divided by forty cents is one hundred and fifty. If the stop is hit, one "
                          "hundred and fifty times forty cents is your sixty dollars.") +
                       _q(1, "Question two. Your calculation says forty seven point eight shares. What do you buy? A, "
                             "forty seven. B, forty eight. Or C, fifty.",
                          "The answer is A, forty seven shares.",
                          "Always round down, so the loss stays at or under your limit. Rounding up would put you "
                          "slightly over it.") +
                       _q(2, "Question three. Your dollar risk stays the same, but the stop is twice as far away. What "
                             "happens to your size? A, it halves. B, it doubles. Or C, it stays the same.",
                          "The answer is A, it halves.",
                          "Twice the risk per share means half the shares for the same dollar risk. A wider stop means "
                          "a smaller position, not a bigger loss.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Your risk rule gives you dollars. Position sizing turns those dollars into shares, "
                         "contracts or lots.", show="Sizing turns dollar risk into shares"),
                dict(say="Size equals dollar risk divided by the distance from entry to stop.",
                     show="Size = dollar risk ÷ stop distance"),
                dict(say="Always round down. If it rounds down to zero, skip the trade.",
                     show="Round down. Zero? Skip it."),
                dict(say="Tight stops mean bigger positions, wide stops mean smaller ones, but the risk stays the same. "
                         "Check buying power too.", show="Same risk, different sizes. Check buying power."),
                dict(say="Leave room for costs and slippage, recalculate every trade, and remember that gaps can "
                         "still beat your plan.", show="Add costs, recalculate, respect gaps"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll learn ticks and points, and how to work out your real "
                         "profit and loss after commissions.",
                     show="Next: Ticks, Points and Real Profit and Loss"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson twenty three.", show="See you in lesson 23"),
            ]),
        ]),
}
