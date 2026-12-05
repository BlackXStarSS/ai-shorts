"""lessons_part_a11.py - A-54 to A-58 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

SMART = "Smart Money & Order Flow"
CHECKED = "2026-12-05"

# Shared sources (checked 2026-12-05).
SRC_CLOB = ("CME Group - How CME Group markets operate (central limit order book)",
            "https://www.cmegroup.com/education/articles-and-reports/overview-what-makes-ags-markets-work.html")
SRC_MBO = ("CME Group - Market by Order (MBO) FAQ", "https://www.cmegroup.com/articles/faqs/market-by-order-mbo.html")
SRC_FEES = ("CME Group - Market data fee list (depth vs top of book)",
            "https://www.cmegroup.com/market-data/files/june-2026-market-data-fee-list.pdf")
SRC_TS = ("Investopedia - Time and sales", "https://www.investopedia.com/terms/t/time-and-sales.asp")
SRC_MATCH = ("CME Group - Globex matching algorithm steps",
             "https://cmegroup.com/confluence/display/EPICSANDBOX/CME+Globex+Matching+Algorithm+Steps")
SRC_MES = ("CME Group - Micro E-mini S&P 500 contract specs",
           "https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500.contractSpecs.html")
SRC_FOOT = ("TradingView - Volume footprint charts guide",
            "https://www.tradingview.com/support/solutions/43000726164-volume-footprint-charts-a-complete-guide/")
SRC_CVD = ("TradingView - Cumulative volume delta", "https://www.tradingview.com/support/solutions/43000725058-cumulative-volume-delta/")
SRC_CFTC = ("CFTC - Guidance on disruptive practices (spoofing)",
            "https://www.cftc.gov/sites/default/files/idc/groups/public/@newsroom/documents/file/dtp_factsheet.pdf")
SRC_575 = ("CME Group - Rule 575 disruptive practices prohibited",
           "https://www.cmegroup.com/education/courses/market-regulation/disruptive-practices-prohibited/"
           "disruptive-practices-prohibited-general-information")
SRC_FXCFD = ("CME Group - The limits of limit orders in retail FX/CFD trading",
             "https://www.cmegroup.com/articles/2026/the-limits-of-limit-orders-in-retail-fx-cfd-trading.html")

# ---------------------------------------------------------------- A-54 charts
# Intro: a plain rising chart with pullbacks, no marks.
_A54_INTRO = [[0, 0.35], [5, 0.55], [9, 0.42], [14, 0.60], [18, 0.48], [23, 0.66], [27, 0.58], [31, 0.75]]
# A key level at ~0.70 tested at candles 14 and 22, broken at candle 27.
_A54_LEVEL = [[0, 0.30], [6, 0.55], [9, 0.45], [14, 0.71], [17, 0.58], [22, 0.70], [24, 0.64], [27, 0.82],
              [30, 0.76]]
_A54_LEVEL_MARKS = [
    dict(kind="zone", y0=0.67, y1=0.72, x0=11, x1=30.5, label="KEY LEVEL", color="level", phase=2),
    dict(kind="arrow", at=22, where="high", text="WATCH BOOK + TAPE HERE", dx=-7.0, dy=0.13, color="accent", phase=3),
    dict(kind="arrow", at=27, where="high", text="BREAKS THROUGH", dx=-1.5, dy=0.08, color="up", phase=4),
]

LESSONS = {
    # ------------------------------------------------------------------ A-54  (topics 361, 362, 363)
    "a54_order_book_dom_time_sales": dict(
        code="A-54", track="A", topics=[361, 362, 363], playlist=SMART,
        title="Order Book, Depth of Market and Time and Sales",
        titles=["Order Book, Depth of Market (DOM) and Time and Sales Explained for Beginners",
                "How to Read a DOM Ladder and the Time and Sales Tape (Order Flow Lesson 12)",
                "What the Order Book Shows, and What It Can't: DOM and Tape Basics"],
        thumb=("ORDER BOOK", "DOM & TIME", "AND SALES"), thumb_tag="SMART MONEY 12",
        thumb_setup="sr_bounce", panel_tag="SMART MONEY\nlesson 12",
        level="Smart Money & Order Flow - lesson 12", seo_setup=None,
        facts_checked=CHECKED,
        sources=[SRC_CLOB, SRC_MBO, SRC_FEES, SRC_TS, SRC_FXCFD],
        extra_tags=["order book explained", "depth of market", "DOM trading", "time and sales",
                    "reading the tape", "level 2 market data", "order flow trading for beginners",
                    "bid and ask explained", "futures order book"],
        hashtags=["#orderflow", "#daytrading", "#futurestrading", "#tradingforbeginners"],
        summary=("Lesson 12 of Smart Money & Order Flow at the ShinobiMaster Trading Academy, and the start of the "
                 "order flow part of the playlist. Learn what an order book is, how a depth of market (DOM) ladder "
                 "shows the bids and offers waiting at each price, and how the time and sales list records the trades "
                 "that actually happened, with a worked example using simple example numbers. We also cover data "
                 "levels and costs in general terms, and the honest limits of order flow. Not financial advice. "
                 "Includes a practice quiz."),
        objectives=["What an order book is: bids, asks and the spread",
                    "How to read a DOM ladder, with example numbers",
                    "Top of book, depth and order-by-order data",
                    "What time and sales shows, trade by trade",
                    "Book and tape together at a key level",
                    "Data costs, feed differences and honest limits, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_A54_INTRO, marks=[],
                 heading="AN EXAMPLE PRICE CHART", segs=[
                     dict(upto=32, phase=1,
                          say="Every candle on your chart is a summary. Inside each one are hundreds, sometimes "
                              "thousands, of separate orders and trades."),
                     dict(upto=32, phase=1,
                          say="Order flow is the study of those orders and trades. It tries to look inside the candle, "
                              "at who was waiting to trade, and who actually traded."),
                     dict(upto=32, phase=1,
                          say="Welcome back to Smart Money and Order Flow. This lesson starts the order flow part of "
                              "the playlist, with three basic tools: the order book, the depth of market, and time and "
                              "sales. This is not financial advice."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for today.", show=None),
                dict(say="First, what an order book is, in plain words: bids, asks and the spread.",
                     show="The order book: bids, asks, spread"),
                dict(say="Then how to read a depth of market ladder, using a small example with simple numbers.",
                     show="Reading a DOM ladder, step by step"),
                dict(say="Next, time and sales: the list of trades that really happened, one line at a time.",
                     show="Time and sales, trade by trade"),
                dict(say="Then how traders use the book and the tape together at a key level on the chart.",
                     show="Book and tape at a key level"),
                dict(say="And finally, data costs, differences between data feeds, the honest limits, and a quiz.",
                     show="Data, limits, mistakes and a quiz"),
            ]),
            dict(id="three", chapter="Three tools, one idea", kind="compare",
                 heading="Three order flow tools",
                 cols=["", "What it shows", "Think of it as"],
                 rows=[["Order book", "Orders waiting to buy and sell", "The queue at each price"],
                       ["Depth of market", "The book drawn as a price ladder", "A picture of the queue"],
                       ["Time and sales", "Trades that already happened", "The receipt of each trade"]],
                 segs=[
                     dict(rows=0, say="Let's meet the three tools side by side before we look at each one."),
                     dict(rows=1, say="The order book is the list of orders that are waiting to be filled. Some want "
                                      "to buy, some want to sell, each at a price they chose."),
                     dict(rows=2, say="The depth of market, often called the DOM, is that same book drawn as a "
                                      "ladder of prices, so you can read it at a glance."),
                     dict(rows=3, say="And time and sales is different. It doesn't show waiting orders at all. It "
                                      "shows trades that already happened, like a receipt for each one."),
                     dict(rows=3, say="Keep that split in mind for the whole lesson. The book shows what might "
                                      "happen. The tape shows what did happen."),
                 ]),
            dict(id="book", chapter="What the order book is", kind="cards", heading="What the order book is", segs=[
                dict(say="On an exchange, waiting orders are collected in one central list. CME Group, for example, "
                         "describes a central limit order book for each futures contract.",
                     show="One central list of waiting orders"),
                dict(say="Orders that wait in the book are limit orders. A limit order says: I'll trade, but only at "
                         "this price or better.", show="Waiting orders = limit orders"),
                dict(say="Orders to buy are called bids. They wait at or below the current price.",
                     show="BIDS: buyers waiting, below"),
                dict(say="Orders to sell are called asks, or offers. They wait at or above the current price.",
                     show="ASKS (offers): sellers waiting, above"),
                dict(say="The highest bid is the best bid. The lowest ask is the best ask. The gap between them is "
                         "the spread, which you met in the lessons on brokers and costs.",
                     show="Best bid, best ask, and the spread"),
                dict(say="Every time someone adds, changes or cancels an order, the book changes. It can update "
                         "many times a second.", show="The book changes all the time"),
            ]),
            dict(id="ladder", chapter="A DOM ladder, example", kind="compare", fixed=True,
                 heading="A small DOM ladder (example numbers)",
                 cols=["Bid size", "Price", "Ask size"],
                 rows=[["-", "100.75", "40"], ["-", "100.50", "25"], ["-", "100.25", "12"],
                       ["18", "100.00", "-"], ["30", "99.75", "-"], ["45", "99.50", "-"]],
                 segs=[
                     dict(rows=0, say="Here's a small DOM ladder. These are example numbers for a made-up market "
                                      "that moves in steps of a quarter, so one tick is zero point two five."),
                     dict(rows=3, say="The middle column is the price. On the right, the ask sizes: forty contracts "
                                      "offered at one hundred seventy five, twenty five at one hundred fifty, and "
                                      "twelve at one hundred twenty five."),
                     dict(rows=6, say="On the left, the bid sizes: eighteen contracts bid at one hundred, thirty at "
                                      "ninety nine seventy five, and forty five at ninety nine fifty."),
                     dict(rows=6, say="Sizes are contracts waiting, not trades. Nothing has traded yet. These are "
                                      "simply orders sitting in the queue at each price."),
                 ]),
            dict(id="read", chapter="Reading the ladder", kind="cards", fixed=True, heading="Reading the ladder",
                 segs=[
                     dict(say="Let's read that ladder together. Same example numbers.", show=None),
                     dict(say="The best bid is one hundred, with eighteen contracts. The best ask is one hundred "
                              "twenty five, with twelve contracts.", show="Best bid 100.00 (18), best ask 100.25 (12)"),
                     dict(say="The spread is one hundred twenty five minus one hundred, which is zero point two "
                              "five. That's one tick, the smallest step this market can make.",
                          show="Spread: 100.25 - 100.00 = 0.25 = 1 tick"),
                     dict(say="Add up the visible size. Eighteen plus thirty plus forty five is ninety three on the "
                              "bid side. Twelve plus twenty five plus forty is seventy seven on the ask side.",
                          show="Visible bids 93, visible asks 77"),
                     dict(say="Does that mean price will go up, because there are more bids? No. Those orders can be "
                              "cancelled in a second, and many orders are never shown at all.",
                          show="More bids does NOT mean price goes up"),
                 ]),
            dict(id="levels", chapter="Levels of book data", kind="compare", fixed=True,
                 heading="How much of the book you see",
                 cols=["", "What you see", "Notes"],
                 rows=[["Top of book", "Best bid and best ask, with sizes", "Often called level 1"],
                       ["Market by price", "Total size at several prices", "CME sends up to 10 price levels"],
                       ["Market by order", "Each order at each price", "Anonymous, every price level"]],
                 segs=[
                     dict(rows=0, say="Not everyone sees the same amount of the book. It depends on the data you "
                                      "pay for, and what your platform shows."),
                     dict(rows=1, say="Top of book is the simplest. Only the best bid and best ask, with their sizes. "
                                      "Many traders call this level one."),
                     dict(rows=2, say="Market by price adds depth: the total size waiting at several prices on each "
                                      "side. CME Group says this format sends up to ten price levels. Many people "
                                      "call depth data level two."),
                     dict(rows=3, say="Market by order goes further. It shows each separate order in the queue, "
                                      "anonymously, at every price. CME Group offers this too."),
                     dict(rows=3, say="These details were checked at the time of recording. Feeds and formats "
                                      "change, so check the exchange and your platform for what you actually get."),
                 ]),
            dict(id="changes", chapter="What changes the book", kind="flow",
                 heading="What changes the book",
                 nodes=[("New order", "Adds size"), ("Cancel", "Removes size"),
                        ("Modify", "Moves or resizes"), ("Trade", "Size gets filled"),
                        ("Redraw", "The ladder updates")],
                 segs=[
                     dict(upto=0, say="Four things change the book. First, a new limit order arrives, and adds size "
                                      "at its price."),
                     dict(upto=1, say="Second, someone cancels an order, and that size simply disappears. No trade "
                                      "happened. The order is just gone."),
                     dict(upto=2, say="Third, someone modifies an order: a new price, or a new size."),
                     dict(upto=3, say="Fourth, a trade. Someone accepts a waiting order, and that size is filled and "
                                      "removed from the book."),
                     dict(upto=4, say="After each of these, the ladder redraws. So when size vanishes from your DOM, "
                                      "ask yourself: was it traded, or was it cancelled? Only the tape can tell you."),
                 ]),
            dict(id="tape", chapter="Time and sales", kind="cards", heading="Time and sales, the tape", segs=[
                dict(say="That brings us to time and sales, also called the tape, after the old paper ticker tape.",
                     show="Time and sales = 'the tape'"),
                dict(say="It's a running list of trades that already happened. Each line, often called a print, "
                         "shows the time, the price and the size of one trade.", show="Each print: time, price, size"),
                dict(say="Many platforms also colour each print by where it traded: at the ask, usually green, or "
                         "at the bid, usually red.", show="Often coloured: at the ask or at the bid"),
                dict(say="A trade at the ask usually means a buyer was in a hurry and accepted the seller's price. A "
                         "trade at the bid usually means a seller was in a hurry.",
                     show="At the ask: a buyer accepted the offer"),
                dict(say="Most platforms let you filter the tape, for example to show only larger trades. That helps "
                         "you see through the noise.", show="Filters can hide the small prints"),
            ]),
            dict(id="tsexample", chapter="A tape, example", kind="compare", fixed=True,
                 heading="Time and sales (example numbers)",
                 cols=["Time", "Price", "Size", "Traded at"],
                 rows=[["10:00:01", "100.25", "3", "The ask"], ["10:00:01", "100.25", "5", "The ask"],
                       ["10:00:02", "100.25", "4", "The ask"], ["10:00:03", "100.50", "6", "The ask"],
                       ["10:00:04", "100.00", "2", "The bid"]],
                 segs=[
                     dict(rows=0, say="Now let's connect the tape to our ladder. Same example market, and the times "
                                      "are made up too. Remember, twelve contracts were offered at one hundred twenty "
                                      "five."),
                     dict(rows=3, say="The first three prints are buys at the ask, at one hundred twenty five: three, "
                                      "then five, then four contracts."),
                     dict(rows=3, say="Three plus five plus four is twelve. That's exactly the twelve contracts that "
                                      "were waiting. The whole ask at that price has been used up."),
                     dict(rows=4, say="So the next buyer has to pay one tick more. The fourth print is six contracts "
                                      "at one hundred fifty, the new best ask."),
                     dict(rows=5, say="Then a seller trades two contracts at the bid, at one hundred. In total, "
                                      "eighteen contracts traded at the ask, and two at the bid."),
                 ]),
            dict(id="together", chapter="Book plus tape", kind="flow", heading="Reading book and tape together",
                 nodes=[("Book", "What is waiting"), ("Tape", "What traded"), ("Level used", "Size runs out"),
                        ("Price ticks", "Next price trades"), ("Context", "Check the chart")],
                 segs=[
                     dict(upto=0, say="Here's how the two tools fit together. The book shows how much is waiting at "
                                      "each price."),
                     dict(upto=1, say="The tape shows how much actually traded there, and on which side."),
                     dict(upto=2, say="When traders keep accepting the size at one price, that level gets used up."),
                     dict(upto=3, say="And then price moves one tick, to the next price with waiting orders. That's "
                                      "how every move on your chart is built, one tick at a time."),
                     dict(upto=4, say="But a single tick means very little. Order flow traders look at it only at "
                                      "places that matter on the chart, like a key support or resistance level."),
                 ]),
            dict(id="atlevel", chapter="Where it fits on a chart", kind="pattern", path=_A54_LEVEL,
                 marks=_A54_LEVEL_MARKS, heading="ORDER FLOW AT A LEVEL", segs=[
                     dict(upto=15, phase=1,
                          say="Here's an illustrative chart, made-up data. Price rises, reaches a high, and turns "
                              "down."),
                     dict(upto=15, phase=2,
                          say="That high becomes a key level, an area where selling showed up before. You found this "
                              "level on the chart, not on the DOM."),
                     dict(upto=23, phase=3,
                          say="Price comes back to test it. This is where an order flow trader opens the book and the "
                              "tape, to see whether offers are being used up, or whether buyers are giving up."),
                     dict(upto=31, phase=4,
                          say="Here, price broke through. But notice: the book and tape couldn't promise that in "
                              "advance. They only showed what traders were doing, one moment at a time."),
                 ]),
            dict(id="data", chapter="Data costs and feeds", kind="cards", heading="Data costs and feeds", segs=[
                dict(say="A practical point. Real-time depth data is often an extra cost. Exchanges such as CME Group "
                         "list depth of market and top of book as separate data products.",
                     show="Real-time depth is often an extra cost"),
                dict(say="Many platforms and data providers also charge extra for order flow tools. Check your "
                         "platform for what's included, and what's not.", show="Check what your platform includes"),
                dict(say="Delayed data is no use for order flow. Ten minutes late is far too late.",
                     show="Delayed data is no use here"),
                dict(say="Data also differs between feeds. Some platforms combine or filter updates, so two screens "
                         "can show slightly different books and tapes for the same market.",
                     show="Different feeds, slightly different data"),
                dict(say="And not every market has one central book. Spot forex and many CFDs are quoted by "
                         "dealers or brokers, so their 'book' is not the whole market.",
                     show="Some markets have no single central book"),
            ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="What order flow can't tell you",
                 segs=[
                     dict(say="Now the honest part. These tools are useful, but they have real limits.", show=None),
                     dict(say="Orders in the book are offers, not promises. Most can be cancelled at any moment, "
                              "before price ever reaches them.", show="Waiting orders can vanish at any time"),
                     dict(say="Part of the book is hidden. Some large orders show only a small piece of their size. "
                              "We'll look at that later in this playlist.", show="Some size is never shown"),
                     dict(say="The tape shows what happened. It doesn't show why, or what a trader plans to do next.",
                              show="It shows what happened, not intent"),
                     dict(say="In fast markets the book changes faster than you can read it, and your own screen "
                              "may lag behind.", show="Fast markets move faster than your eyes"),
                     dict(say="So order flow is a magnifying glass on the chart, not a crystal ball. Nothing works "
                              "every time.", show="A magnifying glass, not a crystal ball"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="compare", heading="Common beginner mistakes",
                 cols=["", "Mistake", "Better habit"],
                 rows=[["Big size", "Trading just because a big order shows", "Wait for trades on the tape"],
                       ["Every tick", "Watching the DOM all day", "Watch it only at key levels"],
                       ["Totals", "More bids means price goes up", "Visible size is only part of it"],
                       ["Data", "Using delayed or unknown data", "Know your feed and its limits"]],
                 segs=[
                     dict(rows=0, say="Here are the mistakes most beginners make with the book and the tape."),
                     dict(rows=1, say="Seeing a big order on the DOM and trading straight away. That order can "
                                      "disappear. Wait to see real trades on the tape."),
                     dict(rows=2, say="Staring at the ladder all day. It's tiring and mostly noise. Use it only at "
                                      "levels you marked on the chart first."),
                     dict(rows=3, say="Adding up the bids and asks and treating the bigger side as the winner. The "
                                      "visible size is only part of the picture."),
                     dict(rows=4, say="And using data without knowing where it comes from. Know your feed, and test "
                                      "on a demo account before any real money."),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's a simple way to start practising, on a demo account.", show=None),
                dict(say="Open a DOM and a time and sales window for one liquid market. Just watch, with no trades, "
                         "for a few sessions.", show="1. One market, watch only"),
                dict(say="Find the best bid, the best ask and the spread, over and over, until you read them "
                         "without thinking.", show="2. Spot best bid, best ask, spread"),
                dict(say="When size disappears from the ladder, check the tape. Was it traded, or cancelled?",
                     show="3. Traded or cancelled? Check the tape"),
                dict(say="Mark two or three levels on the chart first, then watch the book and tape only when price "
                         "gets there. Write down what you see.", show="4. Levels first, then book and tape"),
                dict(say="Review your notes each week. This is practice, not advice, and no tool removes risk.",
                     show="5. Review weekly. Not financial advice."),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Best bid 100.00, best ask 100.25. What is the spread?",
                          options=["0.25 (one tick)", "0.50", "100.125"], answer=0, tag="THE SPREAD"),
                     dict(text="What does time and sales show?",
                          options=["Orders waiting", "Trades that happened", "What traders plan"], answer=1,
                          tag="TIME AND SALES"),
                     dict(text="12 contracts wait at the ask. Buyers take 3, 5 and 4. What now?",
                          options=["That price is used up", "Price must fall", "Nothing changes"], answer=0,
                          tag="BOOK + TAPE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The best bid is one hundred, and the best ask is one hundred "
                             "twenty five. What is the spread? A, zero point two five, one tick. B, zero point five. "
                             "Or C, one hundred point one two five.",
                          "The answer is A, zero point two five, one tick.",
                          "The spread is the best ask minus the best bid. One hundred twenty five minus one hundred is "
                          "zero point two five.") +
                       _q(1, "Question two. What does time and sales show? A, orders that are waiting. B, trades that "
                             "already happened. Or C, what traders plan to do.",
                          "The answer is B, trades that already happened.",
                          "The book shows waiting orders. The tape shows finished trades. Neither one shows intent.") +
                       _q(2, "Question three. Twelve contracts wait at the best ask. Buyers take three, five and four "
                             "contracts. What happens? A, that price is used up. B, price must fall. Or C, nothing "
                             "changes.",
                          "The answer is A, that price is used up.",
                          "Three plus five plus four is twelve, so the waiting size is gone, and the next buyer pays "
                          "the next price up, unless new sellers arrive.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The order book is the list of waiting limit orders: bids below, asks above, and the spread "
                         "between them.", show="Book: waiting bids and asks"),
                dict(say="The DOM draws that book as a price ladder, so you can read the size at each price.",
                     show="DOM: the book as a ladder"),
                dict(say="Time and sales lists the trades that happened: time, price, size, and often the side.",
                     show="Tape: the trades that happened"),
                dict(say="When the size at a price is used up, price moves to the next level. Use this only at key "
                         "levels from your chart.", show="Use it at key levels only"),
                dict(say="Data costs and feeds differ, orders can vanish, and nothing here shows intent. Practise on "
                         "demo first.", show="Know the limits, practise on demo"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll look at market versus passive orders, and at bid and ask volume: "
                         "who was in a hurry, and how to count it.",
                     show="Next: Market vs Passive Orders"),
                dict(say="Every lesson in this series is in the Smart Money and Order Flow playlist.",
                     show="All lessons: Smart Money & Order Flow"),
                dict(say="Thanks for watching, and see you in lesson thirteen.", show="See you in lesson 13"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-55  (topics 364, 365)
    "a55_market_passive_orders_bid_ask": dict(
        code="A-55", track="A", topics=[364, 365], playlist=SMART,
        title="Market vs Passive Orders, Bid and Ask Volume",
        titles=["Market Orders vs Passive Limit Orders in Order Flow: Bid Volume and Ask Volume Explained",
                "Aggressive vs Passive Orders and How Bid and Ask Volume Is Counted (Order Flow Lesson 13)",
                "Who Was in a Hurry? Market vs Limit Orders and Bid/Ask Volume for Beginners"],
        thumb=("MARKET VS", "PASSIVE", "ORDERS"), thumb_tag="SMART MONEY 13",
        thumb_setup="sr_bounce", panel_tag="SMART MONEY\nlesson 13",
        level="Smart Money & Order Flow - lesson 13", seo_setup=None,
        facts_checked=CHECKED,
        sources=[SRC_MATCH, SRC_FXCFD, SRC_MES, SRC_TS, SRC_FOOT],
        extra_tags=["market order vs limit order", "aggressive vs passive orders", "bid volume ask volume",
                    "order flow explained", "aggressor side", "liquidity taker maker", "order queue FIFO",
                    "order flow for beginners", "futures order flow"],
        hashtags=["#orderflow", "#daytrading", "#futurestrading", "#tradingforbeginners"],
        summary=("Lesson 13 of Smart Money & Order Flow at the ShinobiMaster Trading Academy. Learn the difference "
                 "between aggressive market orders that take liquidity and passive limit orders that wait in the "
                 "book, how an exchange queue decides who gets filled, and how trades are counted as bid volume or "
                 "ask volume, with worked examples using simple example numbers. We also cover the cost of crossing "
                 "the spread on a micro futures contract and why bid/ask counts differ between platforms. Not "
                 "financial advice. Includes a practice quiz."),
        objectives=["Aggressive market orders vs passive limit orders",
                    "Why every trade has a buyer and a seller",
                    "How a queue decides who is filled first",
                    "Bid volume and ask volume, counted by hand",
                    "What crossing the spread costs, with example numbers",
                    "Data differences, mistakes and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern",
                 path=[[0, 0.70], [5, 0.52], [8, 0.60], [13, 0.38], [16, 0.46], [20, 0.30], [24, 0.45], [27, 0.40],
                       [31, 0.58]],
                 marks=[], heading="AN EXAMPLE PRICE CHART", segs=[
                     dict(upto=32, phase=1,
                          say="You've probably heard someone say: more buyers than sellers pushed the price up. "
                              "It sounds right, but it isn't how markets work."),
                     dict(upto=32, phase=1,
                          say="Every trade has exactly one buyer and one seller. What really moves price is which "
                              "side was in a hurry."),
                     dict(upto=32, phase=1,
                          say="Welcome back to Smart Money and Order Flow. Today: market orders versus passive orders, "
                              "and how traders count bid volume and ask volume. This is not financial advice."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, aggressive orders and passive orders, and what each one does to the book.",
                     show="Aggressive vs passive orders"),
                dict(say="Then why every trade has a buyer and a seller, and how the queue decides who gets filled.",
                     show="Two sides to every trade, and the queue"),
                dict(say="Next, bid volume and ask volume, counted by hand from a short list of trades.",
                     show="Counting bid and ask volume"),
                dict(say="Then what it costs to cross the spread, with example numbers on a micro futures contract.",
                     show="The cost of crossing the spread"),
                dict(say="And finally, why platforms count differently, the common mistakes, and a quiz.",
                     show="Data differences, mistakes and a quiz"),
            ]),
            dict(id="types", chapter="Aggressive vs passive", kind="compare",
                 heading="Aggressive vs passive orders",
                 cols=["", "Aggressive (market order)", "Passive (resting limit)"],
                 rows=[["What it does", "Trades now, at the best price waiting", "Waits in the book at its price"],
                       ["Liquidity", "Takes it from the book", "Adds it to the book"],
                       ["Spread", "Crosses it", "Doesn't cross it"],
                       ["Fill", "Almost certain, if size is there", "Only if price comes to it"],
                       ["Price", "Can slip in fast markets", "Its price or better"]],
                 segs=[
                     dict(rows=0, say="In the order types lessons you met market orders and limit orders. Order flow "
                                      "traders give them two other names: aggressive and passive."),
                     dict(rows=1, say="An aggressive order trades right now, against the best price waiting in the "
                                      "book. A passive order is a limit order that waits in the book at its price."),
                     dict(rows=2, say="So the aggressive order takes liquidity, meaning it removes waiting orders. "
                                      "The passive order adds liquidity, meaning it gives others something to trade "
                                      "against."),
                     dict(rows=3, say="A market buy pays the ask, so it crosses the spread. A passive buy waits at "
                                      "the bid, and doesn't."),
                     dict(rows=4, say="The aggressive order is almost sure to fill, as long as there's size waiting. "
                                      "The passive order fills only if price trades down to it."),
                     dict(rows=5, say="And the price. A market order can slip in a fast market. A limit order gets "
                                      "its price or better, but it might never fill at all."),
                 ]),
            dict(id="twosides", chapter="Two sides to every trade", kind="cards", heading="Every trade has two sides",
                 segs=[
                     dict(say="Now the key idea of this lesson.", show=None),
                     dict(say="Every contract that's bought is also sold. So in every trade, buying volume and "
                              "selling volume are exactly equal.", show="Every contract bought is also sold"),
                     dict(say="There's never more buyers than sellers in a trade. What differs is who started it.",
                          show="The question: who started the trade?"),
                     dict(say="The trader who sent the market order is called the aggressor. The trader whose limit "
                              "order was waiting is the passive side.", show="AGGRESSOR = the one in a hurry"),
                     dict(say="When aggressive buyers keep using up the asks, price ticks up. When aggressive sellers "
                              "keep using up the bids, price ticks down.", show="Aggressors use up the book"),
                     dict(say="But passive traders matter just as much. A big wall of patient limit orders can soak "
                              "up a lot of aggressive orders without price moving.",
                          show="Patient limit orders can soak them up"),
                 ]),
            dict(id="steps", chapter="One trade, step by step", kind="flow", heading="One trade, step by step",
                 nodes=[("Bids wait", "Passive buyers rest"), ("Seller hits", "Market sell order"),
                        ("Match", "Exchange pairs them"), ("Print", "Trade at the bid"),
                        ("Counted", "As bid volume")],
                 segs=[
                     dict(upto=0, say="Let's follow one trade. First, buyers are waiting with limit orders at the "
                                      "best bid. They're the passive side."),
                     dict(upto=1, say="A seller doesn't want to wait, and sends a market sell order. People say the "
                                      "seller hits the bid."),
                     dict(upto=2, say="The exchange's matching engine pairs the incoming sell with the waiting buy "
                                      "orders."),
                     dict(upto=3, say="The trade prints on the tape at the bid price."),
                     dict(upto=4, say="And order flow tools count it as bid volume, because the aggressive seller "
                                      "traded at the bid. A buyer lifting the ask works the same way in reverse, and "
                                      "counts as ask volume."),
                 ]),
            dict(id="queue", chapter="Who gets filled first", kind="compare", fixed=True,
                 heading="A queue at one price (example numbers)",
                 cols=["Order at 100.00", "Waiting", "Filled", "Left"],
                 rows=[["A (arrived first)", "5", "5", "0"], ["B (second)", "9", "5", "4"],
                       ["C (third)", "20", "0", "20"], ["Total", "34", "10", "24"]],
                 segs=[
                     dict(rows=0, say="When many limit orders wait at the same price, who gets filled first? On many "
                                      "products the rule is first in, first out. Example numbers only."),
                     dict(rows=1, say="Three buy orders wait at one hundred. Order A arrived first, with five "
                                      "contracts. Then a market sell for ten contracts arrives. A is filled in full."),
                     dict(rows=2, say="The other five go to order B, which arrived second. B had nine, so four are "
                                      "still waiting."),
                     dict(rows=3, say="Order C, the last to arrive, gets nothing this time, even though it's the "
                                      "biggest."),
                     dict(rows=4, say="Thirty four were waiting, ten were filled, and twenty four are left. CME Group "
                                      "uses first in, first out on many products, and other rules, such as pro rata, "
                                      "on some. Check the exchange for your contract."),
                 ]),
            dict(id="bidask", chapter="Bid and ask volume", kind="cards", heading="Bid volume and ask volume",
                 segs=[
                     dict(say="Now we can define two words you'll see on every order flow tool.", show=None),
                     dict(say="Ask volume is the number of contracts traded at the ask. It counts aggressive "
                              "buyers.", show="ASK VOLUME = aggressive buying"),
                     dict(say="Bid volume is the number of contracts traded at the bid. It counts aggressive "
                              "sellers.", show="BID VOLUME = aggressive selling"),
                     dict(say="Add the two together and you get the total volume, the same volume bar you know from "
                              "your normal chart.", show="Bid + ask volume = total volume"),
                     dict(say="Some platforms call them sell volume and buy volume instead. It's the same idea, with "
                              "different labels.", show="Also called sell and buy volume"),
                 ]),
            dict(id="count", chapter="Counting a tape, example", kind="compare", fixed=True,
                 heading="Counting bid and ask volume (example)",
                 cols=["Trade", "Price", "Size", "Side"],
                 rows=[["1", "100.25", "4", "At the ask"], ["2", "100.25", "6", "At the ask"],
                       ["3", "100.00", "3", "At the bid"], ["4", "100.00", "8", "At the bid"],
                       ["5", "100.25", "5", "At the ask"], ["Total", "-", "26", "Ask 15, bid 11"]],
                 segs=[
                     dict(rows=0, say="Let's count by hand. Example numbers again: the best bid is one hundred, and "
                                      "the best ask is one hundred twenty five."),
                     dict(rows=2, say="Trades one and two are at the ask: four contracts, then six. Those are "
                                      "aggressive buyers."),
                     dict(rows=4, say="Trades three and four are at the bid: three, then eight. Those are aggressive "
                                      "sellers."),
                     dict(rows=5, say="Trade five is back at the ask, with five contracts."),
                     dict(rows=6, say="So ask volume is four plus six plus five, which is fifteen. Bid volume is three "
                                      "plus eight, which is eleven. Total volume is twenty six."),
                     dict(rows=6, say="Aggressive buyers traded four more contracts than aggressive sellers. In the "
                                      "next lesson, that difference gets its own name."),
                 ]),
            dict(id="cost", chapter="The cost of hurrying", kind="compare", fixed=True,
                 heading="Crossing the spread on MES (example)",
                 cols=["", "Calculation", "Result"],
                 rows=[["One MES tick", "0.25 point x $5 per point", "$1.25"],
                       ["Market buy vs bid", "1-tick spread crossed", "$1.25 more"],
                       ["Market in and out", "2 ticks x $1.25", "$2.50 per round trip"],
                       ["4 contracts", "4 x $2.50", "$10.00 per round trip"]],
                 segs=[
                     dict(rows=0, say="Being aggressive has a cost. Let's use a real contract, the Micro E-mini S&P "
                                      "500 from CME Group, with example trades. Check CME's contract page for current "
                                      "specs."),
                     dict(rows=1, say="One tick is a quarter of a point, and one point is worth five dollars. So one "
                                      "tick is worth one dollar twenty five."),
                     dict(rows=2, say="If the spread is one tick, a market buy pays the ask, one tick more than a "
                                      "passive buyer waiting at the bid. That's one dollar twenty five."),
                     dict(rows=3, say="Use market orders to get in and to get out, and you cross the spread twice. "
                                      "Two ticks, or two dollars fifty per round trip, before fees."),
                     dict(rows=4, say="On four contracts, that's ten dollars per round trip. Small for one trade, but "
                                      "large over hundreds of trades. Example numbers, not your real costs."),
                 ]),
            dict(id="walk", chapter="Walking the book, example", kind="compare", fixed=True,
                 heading="A market buy for 30 (example numbers)",
                 cols=["Ask price", "Waiting", "Your fill", "Note"],
                 rows=[["100.25", "12", "12", "Best ask, now used up"],
                       ["100.50", "25", "18", "One tick higher"],
                       ["All 30", "-", "Average 100.40", "0.6 of a tick extra each"]],
                 segs=[
                     dict(rows=0, say="What happens when your market order is bigger than the size waiting at the best "
                                      "ask? Back to our made-up market, with example numbers."),
                     dict(rows=0, say="Twelve contracts wait at the best ask, one hundred twenty five, and twenty five "
                                      "more at one hundred fifty. You send a market buy for thirty contracts."),
                     dict(rows=1, say="The first twelve fill at one hundred twenty five. That's all the size there was, "
                                      "so that price is now used up."),
                     dict(rows=2, say="The other eighteen fill one tick higher, at one hundred fifty. Traders call this "
                                      "walking the book: a big market order eats through several prices."),
                     dict(rows=3, say="Your average price is twelve times one hundred twenty five, plus eighteen times "
                                      "one hundred fifty, all divided by thirty. That's one hundred point four zero."),
                     dict(rows=3, say="Compared with the best ask you saw, eighteen contracts paid one extra tick. Spread "
                                      "over thirty contracts, that's zero point six of a tick each. This extra cost is "
                                      "called slippage."),
                     dict(rows=3, say="A limit buy at one hundred twenty five would have avoided it, but only twelve "
                                      "would have filled. The thinner the book, the more a market order slips. Same "
                                      "trade-off as before."),
                 ]),
            dict(id="passiverisk", chapter="The passive trade-off", kind="cards", heading="The passive trade-off",
                 segs=[
                     dict(say="So should you always use passive limit orders? Not so fast.", show=None),
                     dict(say="A passive order might never fill. Price can come one tick short of your bid, then run "
                              "away without you.", show="It might never fill"),
                     dict(say="And a passive order tends to fill most easily when price is moving against it. Your buy "
                              "fills because sellers are pushing down through your price.",
                          show="It fills most easily when price runs at it"),
                     dict(say="You're also in a queue. Others who arrived first get filled before you.",
                          show="You wait behind earlier orders"),
                     dict(say="Aggressive orders give certainty and cost the spread. Passive orders save the spread and "
                              "cost certainty. Neither is free.", show="Certainty vs cost: neither is free"),
                 ]),
            dict(id="soak", chapter="Passive size at a level", kind="pattern", volume=True,
                 vol=[[19, 2.4], [20, 3.0], [22, 2.6], [23, 2.2]],
                 path=[[0, 0.75], [5, 0.58], [8, 0.64], [14, 0.40], [16, 0.46], [20, 0.30], [22, 0.36], [23, 0.31],
                       [27, 0.50], [30, 0.46], [33, 0.60]],
                 marks=[
                     dict(kind="zone", y0=0.28, y1=0.33, x0=15, x1=33.5, label="SUPPORT", color="level", phase=2),
                     dict(kind="arrow", at=20, where="low", text="LOTS OF SELLING AT THE BID", dx=6.0, dy=-0.10,
                          color="down", phase=3),
                     dict(kind="arrow", at=27, where="high", text="PRICE HOLDS, THEN RISES", dx=-2.0, dy=0.12,
                          color="up", phase=4),
                 ],
                 heading="PASSIVE BUYERS AT SUPPORT", segs=[
                     dict(upto=19, phase=1,
                          say="Here's an illustrative chart, made-up data, with volume bars underneath. Price falls "
                              "toward an earlier low."),
                     dict(upto=24, phase=2,
                          say="It reaches a support area, and the volume bars grow tall."),
                     dict(upto=24, phase=3,
                          say="Imagine the tape here shows lots of bid volume. Aggressive sellers are hitting the bid "
                              "again and again, yet price stops making new lows."),
                     dict(upto=34, phase=4,
                          say="That suggests patient passive buyers were taking everything sold to them. Here, price "
                              "then rises. We'll look much closer at this idea later in this playlist."),
                     dict(upto=34, phase=4,
                          say="But on a real chart, the same picture can end with support breaking. Heavy selling "
                              "into support is a clue, never a promise."),
                 ]),
            dict(id="tricky", chapter="Why counts differ", kind="cards", heading="Why platforms count differently",
                 segs=[
                     dict(say="One more honest point. Bid and ask volume is not always measured the same way.",
                          show=None),
                     dict(say="Some exchanges report which side started each trade, the aggressor side. Futures "
                              "exchanges such as CME Group do.", show="Some feeds report the aggressor side"),
                     dict(say="When that's not available, platforms estimate. For example, by checking whether the "
                              "trade was nearer the bid or the ask, or whether price ticked up or down.",
                          show="Others estimate it from price"),
                     dict(say="Some charting tools even estimate from small candles inside each bar, which is rougher "
                              "still.", show="Some estimate from smaller candles"),
                     dict(say="So two platforms can show different bid and ask numbers for the same market. Check "
                              "your platform's help pages to see how it counts.", show="Check how YOUR platform counts"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="compare", heading="Common beginner mistakes",
                 cols=["", "Mistake", "Better habit"],
                 rows=[["More buyers", "Thinking buyers outnumber sellers", "Ask who was aggressive"],
                       ["Market orders", "Always using market orders", "Know the spread you pay"],
                       ["Limit orders", "Thinking a limit fill is free", "It often fills when you're wrong"],
                       ["One number", "Trusting one bid/ask count", "Know how it's measured"]],
                 segs=[
                     dict(rows=0, say="Here are the usual mistakes with this topic."),
                     dict(rows=1, say="Saying there were more buyers than sellers. Every trade has both. Ask instead: "
                                      "who was aggressive?"),
                     dict(rows=2, say="Using market orders for everything. Every cross of the spread costs you, and "
                                      "it adds up."),
                     dict(rows=3, say="Thinking a limit order fill is free money. Passive orders often fill just as "
                                      "price runs against you."),
                     dict(rows=4, say="And trusting one bid and ask number without knowing how your platform measures "
                                      "it."),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's how to practise this, on a demo account or with replay data.", show=None),
                dict(say="Watch the tape for a few minutes, and say out loud for each larger print: aggressive buyer, "
                         "or aggressive seller?", show="1. Name the aggressor, print by print"),
                dict(say="Count ask volume and bid volume by hand for one minute, then compare with your platform's "
                         "numbers.", show="2. Count by hand, then compare"),
                dict(say="Place demo limit orders and note how often they fill, and what price does right after.",
                     show="3. Track your demo limit fills"),
                dict(say="Write down your spread cost per round trip for the contract you trade.",
                     show="4. Know your spread cost"),
                dict(say="And keep it on demo until it makes sense. Not financial advice, and futures carry high risk.",
                     show="5. Demo first. Futures are high risk."),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A market sell hits the bid. Which volume goes up?",
                          options=["Bid volume", "Ask volume", "Neither"], answer=0, tag="BID VOLUME"),
                     dict(text="Ask volume 15, bid volume 11. What is the total volume?",
                          options=["4", "26", "15"], answer=1, tag="TOTAL VOLUME"),
                     dict(text="Bids at one price: A 5 (first), B 9. A 10-lot sell arrives. B gets...",
                          options=["9", "5", "0"], answer=1, tag="THE QUEUE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A market sell order hits the bid. Which volume goes up? A, bid "
                             "volume. B, ask volume. Or C, neither.",
                          "The answer is A, bid volume.",
                          "The aggressive seller traded at the bid, so order flow tools count it as bid volume.") +
                       _q(1, "Question two. Ask volume is fifteen, and bid volume is eleven. What is the total volume? "
                             "A, four. B, twenty six. Or C, fifteen.",
                          "The answer is B, twenty six.",
                          "Total volume is bid volume plus ask volume. Fifteen plus eleven is twenty six. Four is the "
                          "difference, which is the next lesson's topic.") +
                       _q(2, "Question three. Two buy orders wait at one price. A has five contracts and arrived first. "
                             "B has nine. A market sell for ten arrives, with first in, first out. How many does B get? "
                             "A, nine. B, five. Or C, zero.",
                          "The answer is B, five.",
                          "Order A is filled first with five. The other five of the ten go to B, which keeps four "
                          "waiting.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Aggressive market orders take liquidity and cross the spread. Passive limit orders add "
                         "liquidity and wait.", show="Aggressive takes, passive waits"),
                dict(say="Every trade has a buyer and a seller. The real question is who was aggressive.",
                     show="Ask who was aggressive"),
                dict(say="Orders at one price wait in a queue. On many products, first in is first filled.",
                     show="Orders wait in a queue"),
                dict(say="Ask volume counts aggressive buyers, bid volume counts aggressive sellers, and together they "
                         "make total volume.", show="Ask vol + bid vol = total volume"),
                dict(say="Crossing the spread costs money, passive fills cost certainty, and platforms count "
                         "differently. Practise on demo first.", show="Know the costs and how it's counted"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll put bid and ask volume inside the candle with footprint charts, "
                         "and learn volume delta and cumulative delta.",
                     show="Next: Footprint Charts and Volume Delta"),
                dict(say="Every lesson in this series is in the Smart Money and Order Flow playlist.",
                     show="All lessons: Smart Money & Order Flow"),
                dict(say="Thanks for watching, and see you in lesson fourteen.", show="See you in lesson 14"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-56  (topics 366, 367, 368)
    "a56_footprint_volume_delta": dict(
        code="A-56", track="A", topics=[366, 367, 368], playlist=SMART,
        title="Footprint Charts and Volume Delta",
        titles=["Footprint Charts, Volume Delta and Cumulative Delta Explained with Simple Examples",
                "How to Read a Footprint Chart and Delta, Step by Step (Order Flow Lesson 14)",
                "Volume Delta and Cumulative Delta for Beginners: What They Show and Their Limits"],
        thumb=("FOOTPRINT", "& VOLUME", "DELTA"), thumb_tag="SMART MONEY 14",
        thumb_setup="impulse", panel_tag="SMART MONEY\nlesson 14",
        level="Smart Money & Order Flow - lesson 14", seo_setup=None,
        facts_checked=CHECKED,
        sources=[SRC_FOOT, SRC_CVD, SRC_FEES, SRC_TS],
        extra_tags=["footprint chart explained", "volume delta", "cumulative delta", "cumulative volume delta",
                    "how to read footprint charts", "order flow trading", "delta divergence",
                    "bid ask footprint", "order flow for beginners"],
        hashtags=["#orderflow", "#footprint", "#daytrading", "#tradingforbeginners"],
        summary=("Lesson 14 of Smart Money & Order Flow at the ShinobiMaster Trading Academy. Learn how a footprint "
                 "chart splits each candle into rows of bid volume and ask volume, how volume delta (ask volume "
                 "minus bid volume) is worked out per row and per bar, and how cumulative delta adds those numbers "
                 "up, with worked examples using simple example numbers. We also cover delta divergence, settings "
                 "that change the numbers, and the honest limits of delta. Not financial advice. Includes a practice "
                 "quiz."),
        objectives=["What a footprint chart shows inside each candle",
                    "Reading one footprint candle, row by row",
                    "Volume delta: ask volume minus bid volume",
                    "Cumulative delta, added up bar by bar",
                    "Delta divergence on an example chart",
                    "Settings, data limits and mistakes, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", volume=True,
                 path=[[0, 0.30], [4, 0.45], [7, 0.40], [12, 0.62], [15, 0.55], [20, 0.72], [23, 0.66], [27, 0.80],
                       [30, 0.74]],
                 marks=[], heading="AN EXAMPLE PRICE CHART", segs=[
                     dict(upto=31, phase=1,
                          say="A normal volume bar tells you how much traded. It doesn't tell you where inside the "
                              "candle it traded, or which side was in a hurry."),
                     dict(upto=31, phase=1,
                          say="Footprint charts and volume delta try to show exactly that, one price row and one bar "
                              "at a time."),
                     dict(upto=31, phase=1,
                          say="Welcome back to Smart Money and Order Flow. Today: footprint charts, volume delta and "
                              "cumulative delta, with simple examples you can check yourself. This is not financial "
                              "advice."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a footprint chart is, and how it splits a candle into rows.",
                     show="What a footprint chart shows"),
                dict(say="Then we'll read one footprint candle together, row by row, with example numbers.",
                     show="One footprint candle, row by row"),
                dict(say="Next, volume delta, per row and per bar, and cumulative delta, which adds it all up.",
                     show="Volume delta and cumulative delta"),
                dict(say="Then delta divergence on an example chart, and what it can and can't tell you.",
                     show="Delta divergence, honestly"),
                dict(say="And finally, the settings that change the numbers, the common mistakes, and a quiz.",
                     show="Settings, mistakes and a quiz"),
            ]),
            dict(id="recapvol", chapter="Quick recap: bid and ask", kind="cards", heading="A quick recap", segs=[
                dict(say="Before we start, two words from the earlier order flow lessons.", show=None),
                dict(say="Ask volume counts contracts traded at the ask. Those trades were started by aggressive "
                         "buyers.", show="Ask volume = aggressive buyers"),
                dict(say="Bid volume counts contracts traded at the bid. Those were started by aggressive sellers.",
                     show="Bid volume = aggressive sellers"),
                dict(say="Add the two together and you get the total volume of the bar, the same number as the normal "
                         "volume bar under your chart.", show="Bid + ask volume = total volume"),
                dict(say="And every trade has both a buyer and a seller. These numbers only tell you who was in a "
                         "hurry.", show="They show who was in a hurry"),
            ]),
            dict(id="whatis", chapter="What a footprint shows", kind="cards", heading="What a footprint chart shows",
                 segs=[
                     dict(say="A footprint chart opens up each candle. Instead of one body and two wicks, you see a "
                              "row for each price the candle traded at.", show="One row for each price traded"),
                     dict(say="In the most common style, each row shows two numbers side by side: bid volume on the "
                              "left, ask volume on the right.", show="Common style: bid volume | ask volume"),
                     dict(say="Other styles show the total volume in each row, or just the difference between the "
                              "two sides.", show="Other styles: total, or the difference"),
                     dict(say="Many footprints also mark the row with the most volume in the candle, and add a "
                              "summary under each bar.", show="Often: busiest row + a summary per bar"),
                     dict(say="Footprint tools are often a paid feature, and they need detailed data. Check your "
                              "platform for what's included.", show="Often a paid feature: check your platform"),
                 ]),
            dict(id="candle", chapter="One footprint candle", kind="compare", fixed=True,
                 heading="One footprint candle (example numbers)",
                 cols=["Price", "Bid volume", "Ask volume", "Row delta"],
                 rows=[["101.00", "2", "9", "+7"], ["100.75", "6", "14", "+8"], ["100.50", "12", "10", "-2"],
                       ["100.25", "15", "8", "-7"], ["100.00", "5", "3", "-2"], ["Whole candle", "40", "44", "+4"]],
                 segs=[
                     dict(rows=0, say="Here's one footprint candle, written as a table. Example numbers for a made-up "
                                      "market that moves in quarter steps."),
                     dict(rows=2, say="At the top, one hundred one: two contracts at the bid and nine at the ask. "
                                      "Below it, six at the bid and fourteen at the ask. Buyers were more aggressive "
                                      "near the top."),
                     dict(rows=5, say="Lower down it flips. At one hundred twenty five, fifteen at the bid and only "
                                      "eight at the ask. Sellers were more aggressive near the bottom."),
                     dict(rows=5, say="The last column is the row delta: ask volume minus bid volume. Nine minus two is "
                                      "plus seven. Eight minus fifteen is minus seven."),
                     dict(rows=6, say="For the whole candle, bid volume adds up to forty and ask volume to forty four. "
                                      "Eighty four contracts traded in total."),
                 ]),
            dict(id="delta", chapter="Volume delta", kind="cards", fixed=True, heading="Volume delta", segs=[
                dict(say="That difference has a name. Volume delta, or just delta, is ask volume minus bid volume.",
                     show="DELTA = ask volume - bid volume"),
                dict(say="For our candle, forty four minus forty is plus four. You can also add the row deltas: "
                         "seven plus eight, minus two, minus seven, minus two. That's plus four too.",
                     show="44 - 40 = +4 (rows add up to +4 too)"),
                dict(say="Positive delta means aggressive buyers traded more than aggressive sellers in that bar. "
                         "Negative delta means the opposite.", show="Positive: more aggressive buying"),
                dict(say="Size matters. Plus four out of eighty four contracts is less than five percent. That's "
                         "close to balanced, not a strong push.", show="+4 of 84 traded: close to balanced"),
                dict(say="And delta says nothing about who will win next. It only describes the bar that just "
                         "closed.", show="It describes the past bar only"),
            ]),
            dict(id="deltashare", chapter="Delta vs volume, example", kind="compare", fixed=True,
                 heading="Same delta, different meaning (example)",
                 cols=["Bar", "Ask - bid", "Delta", "Delta / total volume"],
                 rows=[["Bar A", "120 - 80", "+40", "40 of 200 = 20%"],
                       ["Bar B", "520 - 480", "+40", "40 of 1,000 = 4%"],
                       ["Bar C", "300 - 450", "-150", "-150 of 750 = -20%"]],
                 segs=[
                     dict(rows=0, say="Here's a worked example of why the size of delta matters. Three bars, example "
                                      "numbers only."),
                     dict(rows=1, say="Bar A: one hundred twenty at the ask and eighty at the bid. Delta is plus forty, "
                                      "out of two hundred contracts traded. That's twenty percent of the volume."),
                     dict(rows=2, say="Bar B: five hundred twenty at the ask and four hundred eighty at the bid. Delta is "
                                      "plus forty again, but out of one thousand contracts. That's only four percent."),
                     dict(rows=2, say="Same delta, very different bars. Bar A was clearly one-sided. Bar B was close to "
                                      "balanced, with both sides trading heavily."),
                     dict(rows=3, say="Bar C: three hundred at the ask and four hundred fifty at the bid. Delta is minus "
                                      "one hundred fifty, out of seven hundred fifty. That's minus twenty percent, as "
                                      "one-sided as bar A, but on the selling side."),
                     dict(rows=3, say="So when you compare bars, divide delta by the bar's total volume. You can work it "
                                      "out by hand like this, whatever your platform shows."),
                 ]),
            dict(id="cumdelta", chapter="Delta bar by bar", kind="compare", fixed=True,
                 heading="Delta and cumulative delta (example)",
                 cols=["Bar", "Ask - bid", "Delta", "Cumulative"],
                 rows=[["1", "120 - 80", "+40", "+40"], ["2", "90 - 110", "-20", "+20"],
                       ["3", "150 - 100", "+50", "+70"], ["4", "70 - 100", "-30", "+40"],
                       ["5", "95 - 85", "+10", "+50"]],
                 segs=[
                     dict(rows=0, say="Now five bars in a row, with example numbers. Cumulative delta is a running "
                                      "total: each bar's delta is added to the total so far."),
                     dict(rows=1, say="Bar one: one hundred twenty at the ask, eighty at the bid. Delta plus forty. The "
                                      "running total starts at plus forty."),
                     dict(rows=2, say="Bar two: ninety minus one hundred ten is minus twenty. Forty minus twenty leaves "
                                      "plus twenty."),
                     dict(rows=3, say="Bar three: plus fifty. Twenty plus fifty is plus seventy."),
                     dict(rows=4, say="Bar four: minus thirty. Seventy minus thirty is plus forty."),
                     dict(rows=5, say="Bar five: plus ten, so the running total ends at plus fifty. Each bar's delta "
                                      "goes up and down, while the cumulative line shows the bigger picture."),
                 ]),
            dict(id="reset", chapter="Where the total starts", kind="cards", fixed=True, heading="Where the total starts",
                 segs=[
                     dict(say="A running total has to start somewhere, and that choice changes the line you see.",
                          show=None),
                     dict(say="Many tools reset cumulative delta at a set point, for example at the start of each "
                              "session or each day.", show="Often reset each session or day"),
                     dict(say="So the level of the line, like plus fifty, depends on when it started. The direction it "
                              "moves usually matters more than the exact number.",
                          show="Watch its direction, not its level"),
                     dict(say="Two traders with different reset times can see different cumulative delta for the "
                              "same market, on the same day.", show="Different reset, different line"),
                     dict(say="Always check the settings before you compare your numbers with anyone else's.",
                          show="Check the settings first"),
                 ]),
            dict(id="pairs", chapter="Delta and price together", kind="compare",
                 heading="Reading delta with price",
                 cols=["Price", "Delta", "A possible reading"],
                 rows=[["Rising", "Positive", "Aggressive buying, in line with the move"],
                       ["Rising", "Negative", "Rising despite selling: patient buyers?"],
                       ["Flat", "Very large", "One side soaked up by the other?"],
                       ["Falling", "Positive", "Buyers hitting asks, but price drops"]],
                 segs=[
                     dict(rows=0, say="Delta means most when you read it next to price. Here are four common "
                                      "combinations. Notice the question marks."),
                     dict(rows=1, say="Price rising with positive delta. Aggressive buyers and price agree. That's the "
                                      "normal, unsurprising case."),
                     dict(rows=2, say="Price rising while delta is negative. Sellers were more aggressive, yet price "
                                      "rose. Patient buyers with limit orders may be stepping up."),
                     dict(rows=3, say="Price flat with a very large delta. One side was very aggressive, and got "
                                      "nowhere. Something passive may be soaking it up."),
                     dict(rows=4, say="Price falling with positive delta. Buyers kept lifting the ask, but price fell "
                                      "anyway. These are readings to investigate, not signals to trade."),
                 ]),
            dict(id="diverge", chapter="Delta divergence", kind="pattern", fixed=True,
                 path=[[0, 0.30], [6, 0.60], [10, 0.48], [16, 0.75], [19, 0.66], [24, 0.80], [28, 0.62], [31, 0.55]],
                 marks=[
                     dict(kind="point", at=16, where="high", label="CUM DELTA +900", phase=2),
                     dict(kind="point", at=24, where="high", label="CUM DELTA +600", phase=3),
                     dict(kind="seg", x0=16, y0=0.77, x1=24, y1=0.82, color="accent", label="HIGHER HIGH", phase=3),
                     dict(kind="arrow", at=28, where="low", text="PRICE DROPS (THIS TIME)", dx=-7.0, dy=-0.10,
                          color="down", phase=4),
                 ],
                 heading="DELTA DIVERGENCE (EXAMPLE)", segs=[
                     dict(upto=17, phase=1,
                          say="Here's an illustrative chart, made-up data, with example delta numbers. Price rallies "
                              "to a high."),
                     dict(upto=17, phase=2,
                          say="At that first high, imagine cumulative delta reads plus nine hundred. Aggressive buyers "
                              "were doing a lot of the work."),
                     dict(upto=25, phase=3,
                          say="Price then makes a higher high. But cumulative delta only reaches plus six hundred. "
                              "Price went higher with less aggressive buying behind it. That's called a divergence."),
                     dict(upto=32, phase=4,
                          say="Here, price then drops. But divergences can last for a long time while price keeps "
                              "rising. It's a warning to look closer, never a sell signal on its own."),
                 ]),
            dict(id="settings", chapter="Settings change it", kind="cards", heading="Settings that change the numbers",
                 segs=[
                     dict(say="Footprints and delta look exact, but the numbers depend on several settings.",
                          show=None),
                     dict(say="Row size. One tick per row, or several ticks merged into one row, gives very different "
                              "pictures.", show="Row size: 1 tick or several"),
                     dict(say="The timeframe of each bar. A five minute footprint hides what happened minute by "
                              "minute.", show="Bar timeframe"),
                     dict(say="How the side is decided. Some tools use the aggressor side reported by the exchange. "
                              "Others estimate it, sometimes from price moves inside smaller bars.",
                          show="Reported side or estimated side"),
                     dict(say="And the data itself. Some charting tools use rougher data further back in history, so "
                              "old footprints can be less precise than recent ones.",
                          show="Older history can be less precise"),
                     dict(say="Read your platform's help page, write down your settings, and keep them the same when "
                              "you review.", show="Write your settings down"),
                 ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="What delta can't tell you", segs=[
                dict(say="Now the honest part.", show=None),
                dict(say="Delta only counts aggressive orders. Large patient traders often use limit orders, so their "
                         "activity shows up on the other side of the count.",
                     show="It only counts the aggressive side"),
                dict(say="Positive delta doesn't mean smart money is buying. It means someone, of any size, crossed "
                         "the spread more often to buy.", show="Positive delta is not 'smart money buying'"),
                dict(say="Delta can stay positive while price falls, and negative while price rises, for a long "
                         "time.", show="Delta and price can disagree for long"),
                dict(say="A big delta can also come from just a few large trades. One fifty contract market order "
                         "moves delta as much as fifty separate one contract orders.",
                     show="A few big orders can drive delta"),
                dict(say="It shows what happened, not anyone's intent, and the numbers differ between feeds. "
                         "Nothing here works every time.", show="What happened, not intent"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="compare", heading="Common beginner mistakes",
                 cols=["", "Mistake", "Better habit"],
                 rows=[["Every row", "Reading every number in every bar", "Focus on bars at key levels"],
                       ["Delta = signal", "Buying because delta is positive", "Read delta with price and location"],
                       ["Divergence", "Selling every divergence", "Treat it as a warning only"],
                       ["Settings", "Comparing numbers across tools", "Check row size, reset and data"]],
                 segs=[
                     dict(rows=0, say="Here are the mistakes most people make when they first open a footprint."),
                     dict(rows=1, say="Trying to read every number in every bar. It's overwhelming. Focus on the bars "
                                      "at your key levels."),
                     dict(rows=2, say="Buying just because delta is positive. Read it next to price, and next to "
                                      "where price is on the chart."),
                     dict(rows=3, say="Selling every divergence. Many divergences end with price still rising."),
                     dict(rows=4, say="And comparing numbers from different tools without checking row size, reset "
                                      "time and data source."),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's a practice routine, using past charts or replay on a demo account.", show=None),
                dict(say="Pick one market and one bar timeframe, and write down your footprint settings.",
                     show="1. One market, fixed settings"),
                dict(say="For ten bars, work out delta by hand from the bid and ask totals, and check it against the "
                         "platform.", show="2. Work out delta by hand"),
                dict(say="Keep a running total for those ten bars, so cumulative delta stops being a mystery.",
                     show="3. Add it up yourself"),
                dict(say="At each key level, note price, delta and what happened next. Count the misses as well as "
                         "the hits.", show="4. Log hits AND misses"),
                dict(say="Do this for weeks before trading anything from it. Not financial advice.",
                     show="5. Weeks of review first"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Ask volume 44, bid volume 40. What is the delta?",
                          options=["+4", "-4", "84"], answer=0, tag="VOLUME DELTA"),
                     dict(text="Bar deltas: +40, -20, +50. What is the cumulative delta?",
                          options=["+110", "+70", "+50"], answer=1, tag="CUMULATIVE DELTA"),
                     dict(text="Higher high in price, lower high in cumulative delta. This is...",
                          options=["A divergence, a warning", "A sure reversal", "A data error"], answer=0,
                          tag="DIVERGENCE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Ask volume is forty four, and bid volume is forty. What is the "
                             "delta? A, plus four. B, minus four. Or C, eighty four.",
                          "The answer is A, plus four.",
                          "Delta is ask volume minus bid volume. Forty four minus forty is plus four. Eighty four is "
                          "the total volume.") +
                       _q(1, "Question two. Three bars have deltas of plus forty, minus twenty, and plus fifty. What is "
                             "the cumulative delta? A, plus one hundred ten. B, plus seventy. Or C, plus fifty.",
                          "The answer is B, plus seventy.",
                          "Forty minus twenty is twenty, and twenty plus fifty is seventy. The minus twenty is "
                          "subtracted, not added.") +
                       _q(2, "Question three. Price makes a higher high, but cumulative delta makes a lower high. What "
                             "is this? A, a divergence, a warning. B, a sure reversal. Or C, a data error.",
                          "The answer is A, a divergence, a warning.",
                          "Price rose with less aggressive buying behind it. That's worth a closer look, but price "
                          "can keep rising for a long time.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A footprint chart splits each candle into price rows, often with bid volume and ask volume "
                         "side by side.", show="Footprint: bid and ask volume per row"),
                dict(say="Volume delta is ask volume minus bid volume, for a row or for a whole bar.",
                     show="Delta = ask volume - bid volume"),
                dict(say="Cumulative delta adds each bar's delta to a running total, usually reset each session.",
                     show="Cumulative delta: a running total"),
                dict(say="Read delta with price and location. A divergence is a warning, not a signal.",
                     show="Divergence = a warning only"),
                dict(say="Settings and data change the numbers, and delta shows what happened, not intent. Practise "
                         "on past charts first.", show="Know your settings and the limits"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll use footprints to study absorption, exhaustion and stacked "
                         "imbalances.", show="Next: Absorption, Exhaustion, Imbalances"),
                dict(say="Every lesson in this series is in the Smart Money and Order Flow playlist.",
                     show="All lessons: Smart Money & Order Flow"),
                dict(say="Thanks for watching, and see you in lesson fifteen.", show="See you in lesson 15"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-57  (topics 369, 370, 371)
    "a57_absorption_exhaustion_imbalances": dict(
        code="A-57", track="A", topics=[369, 370, 371], playlist=SMART,
        title="Absorption, Exhaustion and Stacked Imbalances",
        titles=["Absorption, Exhaustion and Stacked Imbalances in Order Flow, Explained with Examples",
                "Footprint Imbalances and Absorption for Beginners (Order Flow Lesson 15)",
                "How to Spot Absorption and Exhaustion on a Footprint Chart, and When It Fails"],
        thumb=("ABSORPTION", "EXHAUSTION", "IMBALANCES"), thumb_tag="SMART MONEY 15",
        thumb_setup="sr_bounce", panel_tag="SMART MONEY\nlesson 15",
        level="Smart Money & Order Flow - lesson 15", seo_setup=None,
        facts_checked=CHECKED,
        sources=[SRC_FOOT, SRC_CVD, SRC_MATCH, SRC_TS],
        extra_tags=["absorption trading", "exhaustion order flow", "stacked imbalances", "footprint imbalance",
                    "diagonal imbalance", "order flow trading", "footprint chart patterns",
                    "order flow for beginners", "futures order flow"],
        hashtags=["#orderflow", "#footprint", "#daytrading", "#tradingforbeginners"],
        summary=("Lesson 15 of Smart Money & Order Flow at the ShinobiMaster Trading Academy. Learn three order flow "
                 "ideas in plain words: absorption (heavy aggressive volume that doesn't move price), exhaustion "
                 "(aggressive volume fading at the end of a move) and stacked imbalances (several footprint rows in a "
                 "row where one side clearly dominated, checked diagonally). Worked examples use simple example "
                 "numbers, and we show honestly how each idea fails. Not financial advice. Includes a practice quiz."),
        objectives=["Absorption, exhaustion and imbalances in plain words",
                    "Absorption at support, with example numbers",
                    "Exhaustion at the end of a move",
                    "Diagonal imbalances, checked row by row",
                    "Stacked imbalances on an example chart",
                    "Context, failures and mistakes, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", volume=True,
                 path=[[0, 0.72], [5, 0.55], [8, 0.60], [13, 0.38], [16, 0.44], [19, 0.32], [22, 0.36], [24, 0.33],
                       [28, 0.55], [31, 0.50], [34, 0.66]],
                 marks=[], heading="AN EXAMPLE PRICE CHART", segs=[
                     dict(upto=35, phase=1,
                          say="Sometimes sellers pour into the market and price simply refuses to go lower. Other "
                              "times a strong rally quietly runs out of buyers."),
                     dict(upto=35, phase=1,
                          say="Order flow traders have names for these moments: absorption, exhaustion, and stacked "
                              "imbalances."),
                     dict(upto=35, phase=1,
                          say="Welcome back to Smart Money and Order Flow. Today you'll learn what each one means, how "
                              "to check it with simple numbers, and how often it fails. This is not financial advice."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the three ideas side by side, in plain words.", show="Three ideas in plain words"),
                dict(say="Then absorption at a support level, with example numbers and a chart.",
                     show="Absorption, with numbers and a chart"),
                dict(say="Next, exhaustion: what it looks like when a move runs out of fuel.",
                     show="Exhaustion at the end of a move"),
                dict(say="Then imbalances, checked diagonally row by row, and what makes them stacked.",
                     show="Diagonal and stacked imbalances"),
                dict(say="And finally, using context, how these ideas fail, the common mistakes, and a quiz.",
                     show="Context, failures, mistakes, a quiz"),
            ]),
            dict(id="three", chapter="Three ideas, plain words", kind="compare",
                 heading="Three ideas side by side",
                 cols=["", "What you see", "What it may mean"],
                 rows=[["Absorption", "Heavy aggressive volume, price stalls", "Passive orders soaking it up"],
                       ["Exhaustion", "Aggressive volume fades at the extreme", "The push is running out"],
                       ["Stacked imbalances", "Several rows where one side dominates", "A strong one-sided push"]],
                 segs=[
                     dict(rows=0, say="All three ideas use the bid and ask volume you met in the earlier order flow "
                                      "lessons. Here they are side by side."),
                     dict(rows=1, say="Absorption: lots of aggressive buying or selling, but price barely moves. "
                                      "Patient limit orders may be soaking it all up."),
                     dict(rows=2, say="Exhaustion: at the end of a move, aggressive volume dries up. The traders "
                                      "pushing price may be running out."),
                     dict(rows=3, say="Stacked imbalances: several price rows in a row where one side traded far more "
                                      "than the other. A sign of a strong, one-sided push."),
                     dict(rows=3, say="Notice the last column says may mean. Each of these is a possible reading, "
                                      "never a fact about anyone's intent."),
                 ]),
            dict(id="absorb", chapter="Absorption", kind="cards", heading="Absorption", segs=[
                dict(say="Let's start with absorption.", show=None),
                dict(say="Picture a level where aggressive sellers keep hitting the bid. Normally, that pushes price "
                         "down tick by tick.", show="Sellers keep hitting the bid..."),
                dict(say="But here, price doesn't go lower. The bids keep getting filled, and new bids keep appearing "
                         "at the same price.", show="...but price won't go lower"),
                dict(say="That suggests a patient buyer, or many of them, with limit orders large enough to take "
                         "everything being sold.", show="Patient buyers taking it all?"),
                dict(say="Absorption can happen on the buy side too: aggressive buyers lifting the ask at a "
                         "resistance level, and price refusing to go higher.", show="It works at resistance too"),
                dict(say="It matters most at a level you already marked on the chart. Absorption in the middle of "
                         "nowhere means much less.", show="Most useful at a marked level"),
            ]),
            dict(id="absorbnums", chapter="Absorption, example", kind="compare", fixed=True,
                 heading="Absorption at 100.00 (example numbers)",
                 cols=["Bar", "Bid volume", "Low", "Close"],
                 rows=[["Bar 1", "300", "100.00", "100.25"], ["Bar 2", "450", "100.00", "100.25"],
                       ["Bar 3", "500", "100.00", "100.50"], ["Total", "1,250", "No new low", "Price lifts"]],
                 segs=[
                     dict(rows=0, say="Here are example numbers for three bars at a support level of one hundred."),
                     dict(rows=1, say="In bar one, three hundred contracts trade at the bid. The low is one hundred, "
                                      "and the bar closes one tick higher."),
                     dict(rows=2, say="In bar two, even more selling: four hundred fifty at the bid. Same low, one "
                                      "hundred."),
                     dict(rows=3, say="In bar three, five hundred at the bid. Still no new low, and this bar closes two "
                                      "ticks above it."),
                     dict(rows=4, say="Three hundred plus four hundred fifty plus five hundred is one thousand two "
                                      "hundred fifty contracts sold aggressively into one price, and price didn't go "
                                      "lower. That's what absorption looks like."),
                 ]),
            dict(id="absorbchart", chapter="Absorption on a chart", kind="pattern", volume=True,
                 vol=[[19, 2.6], [20, 2.2], [21, 2.8], [22, 2.4]],
                 path=[[0, 0.75], [5, 0.58], [8, 0.64], [14, 0.40], [16, 0.46], [19, 0.30], [20, 0.36], [21, 0.30],
                       [22, 0.36], [26, 0.52], [29, 0.47], [33, 0.62]],
                 marks=[
                     dict(kind="zone", y0=0.28, y1=0.33, x0=15, x1=33.5, label="SUPPORT", color="level", phase=2),
                     dict(kind="arrow", at=21, where="low", text="HEAVY SELLING, NO NEW LOW", dx=6.0, dy=-0.10,
                          color="accent", phase=3),
                     dict(kind="arrow", at=26, where="high", text="BUYERS TAKE OVER", dx=-3.0, dy=0.12, color="up",
                          phase=4),
                 ],
                 heading="ABSORPTION AT SUPPORT", segs=[
                     dict(upto=17, phase=1,
                          say="Here's an illustrative chart, made-up data. Price is falling toward an earlier low."),
                     dict(upto=23, phase=2,
                          say="It reaches the support area, and volume jumps. Several bars in a row trade heavily."),
                     dict(upto=23, phase=3,
                          say="On a footprint, these bars would show large bid volume, but every bar stops at the same "
                              "low. Heavy selling, no new low."),
                     dict(upto=34, phase=4,
                          say="Then the selling fades, and price rises away from the level. In this example, the "
                              "absorption came before a bounce."),
                 ]),
            dict(id="absorbfail", chapter="When absorption fails", kind="pattern", volume=True,
                 vol=[[19, 2.6], [20, 2.2], [21, 2.8], [24, 3.0]],
                 path=[[0, 0.75], [5, 0.58], [8, 0.64], [14, 0.40], [16, 0.46], [19, 0.30], [20, 0.36], [21, 0.30],
                       [22, 0.35], [24, 0.18], [27, 0.24], [30, 0.12]],
                 marks=[
                     dict(kind="zone", y0=0.28, y1=0.33, x0=15, x1=30.5, label="SUPPORT", color="level", phase=2),
                     dict(kind="arrow", at=21, where="low", text="LOOKS LIKE ABSORPTION", dx=-6.5, dy=-0.12,
                          color="accent", phase=2),
                     dict(kind="arrow", at=24, where="low", text="THE BUYER IS DONE: BREAKS", dx=-8.0, dy=-0.02,
                          color="down", phase=3),
                 ],
                 heading="WHEN ABSORPTION FAILS", segs=[
                     dict(upto=23, phase=2,
                          say="Now the honest version. Same kind of illustrative chart: heavy selling at support, and "
                              "no new low. It looks just like absorption."),
                     dict(upto=31, phase=3,
                          say="But then the patient buyer is finished, or cancels, and price drops straight through "
                              "the level."),
                     dict(upto=31, phase=3,
                          say="That's why traders who use absorption still place a stop beyond the level. The picture "
                              "is a clue about the past, not a promise about the future."),
                 ]),
            dict(id="exhaust", chapter="Exhaustion", kind="cards", heading="Exhaustion", segs=[
                dict(say="Next, exhaustion. It's almost the opposite of absorption.", show=None),
                dict(say="With absorption, aggressive volume is heavy, and price doesn't move. With exhaustion, "
                         "aggressive volume fades away as price reaches a new extreme.",
                     show="Aggressive volume fades at the extreme"),
                dict(say="In a rally, it means fewer and fewer buyers are willing to pay the ask at higher prices.",
                     show="Fewer buyers willing to pay up"),
                dict(say="On a footprint, you might see tiny ask volume in the top rows of the last candle, with only "
                         "a few contracts traded at the very high.", show="Tiny numbers in the top rows"),
                dict(say="In a sell-off, it's the mirror image: tiny bid volume at the very low.",
                     show="Mirror image at a low"),
            ]),
            dict(id="exhaustnums", chapter="Exhaustion, example", kind="compare", fixed=True,
                 heading="Top rows of the last up candle (example)",
                 cols=["Price", "Bid volume", "Ask volume", "What it shows"],
                 rows=[["101.00", "4", "1", "Almost no buyers left"], ["100.75", "10", "6", "Buying fading"],
                       ["100.50", "18", "25", "Still some buying"], ["100.25", "20", "40", "Strong buying earlier"]],
                 segs=[
                     dict(rows=0, say="Here are the top four rows of the last candle in a rally. Example numbers, read "
                                      "from the bottom up."),
                     dict(rows=4, say="At one hundred twenty five, forty contracts traded at the ask. Buyers were "
                                      "keen."),
                     dict(rows=4, say="Going up: twenty five at the ask, then six, then just one contract at the very "
                                      "top, one hundred one."),
                     dict(rows=4, say="Forty, twenty five, six, one. Aggressive buying faded with every tick higher. "
                                      "That's what exhaustion looks like on a footprint."),
                     dict(rows=4, say="It doesn't mean price must fall. New buyers can arrive a minute later. It only "
                                      "says the push in this candle was running out."),
                 ]),
            dict(id="exhaustchart", chapter="Exhaustion on a chart", kind="pattern", volume=True,
                 vol=[[22, 0.5], [23, 0.4], [24, 0.3], [25, 0.3]],
                 path=[[0, 0.25], [5, 0.42], [8, 0.37], [14, 0.60], [17, 0.54], [22, 0.74], [25, 0.80], [28, 0.62],
                       [30, 0.66], [33, 0.50]],
                 marks=[
                     dict(kind="arrow", at=25, where="high", text="NEW HIGH, LITTLE BUYING", dx=-8.0, dy=0.04,
                          color="accent", phase=2),
                     dict(kind="arrow", at=28, where="low", text="PRICE TURNS DOWN", dx=3.5, dy=-0.12, color="down",
                          phase=3),
                 ],
                 heading="EXHAUSTION AT A HIGH", segs=[
                     dict(upto=22, phase=1,
                          say="Here's an illustrative chart, made-up data. A rally keeps making higher highs."),
                     dict(upto=26, phase=2,
                          say="It pushes to a new high, but look at the volume bars. They shrink as price goes up. On "
                              "a footprint, the top rows would show very little ask volume."),
                     dict(upto=34, phase=3,
                          say="Here, price turns down soon after. In real markets, a quiet new high can also be "
                              "followed by another leg up. Exhaustion is a warning sign, not an exit rule."),
                 ]),
            dict(id="imbal", chapter="Diagonal imbalances", kind="cards", fixed=True, heading="Diagonal imbalances",
                 segs=[
                     dict(say="Now imbalances. An imbalance is a row where one side traded much more than the other.",
                          show="IMBALANCE: one side traded far more"),
                     dict(say="Most footprints check it diagonally. They compare the ask volume at one price with the "
                              "bid volume one tick lower.", show="Ask at a price vs bid one tick lower"),
                     dict(say="Why diagonally? Because at any moment, the best bid sits one tick below the best ask. "
                              "Buyers lift the ask while sellers hit the bid just below it.",
                          show="The bid sits one tick below the ask"),
                     dict(say="The trader picks a ratio in the settings, for example three to one. If the ask is at "
                              "least three times the diagonal bid, it's a buy imbalance.",
                          show="Example setting: 3 to 1"),
                     dict(say="When several imbalances on the same side sit in rows next to each other, they're called "
                              "stacked imbalances. Many traders look for three or more.",
                          show="STACKED: 3 or more rows in a row"),
                 ]),
            dict(id="stacknums", chapter="Stacked, example", kind="compare", fixed=True,
                 heading="Checking imbalances at 3 to 1 (example)",
                 cols=["Price", "Bid", "Ask", "Ask vs bid one row lower"],
                 rows=[["101.00", "10", "12", "12 vs 8 = 1.5x: no"], ["100.75", "8", "30", "30 vs 6 = 5.0x: yes"],
                       ["100.50", "6", "27", "27 vs 7 = 3.9x: yes"], ["100.25", "7", "24", "24 vs 5 = 4.8x: yes"],
                       ["100.00", "5", "9", "9 vs 6 = 1.5x: no"], ["99.75", "6", "4", "Lowest row"]],
                 segs=[
                     dict(rows=0, say="Let's check one candle by hand, with example numbers and a three to one "
                                      "setting. For each row, compare its ask with the bid one row lower."),
                     dict(rows=1, say="Top row, one hundred one. Its ask is twelve. The bid one row lower is eight. "
                                      "Twelve divided by eight is one and a half. Not an imbalance."),
                     dict(rows=2, say="One hundred seventy five. Ask thirty, against a bid of six one row lower. "
                                      "That's five to one. A buy imbalance."),
                     dict(rows=4, say="One hundred fifty: twenty seven against seven, about three point nine. One "
                                      "hundred twenty five: twenty four against five, four point eight. Both are "
                                      "imbalances."),
                     dict(rows=6, say="One hundred: nine against six, only one and a half. And the lowest row has no "
                                      "row below it to compare with."),
                     dict(rows=6, say="So three rows in a row are buy imbalances, from one hundred twenty five up to "
                                      "one hundred seventy five. That's a stacked buy imbalance."),
                 ]),
            dict(id="stackchart", chapter="Stacked imbalances, chart", kind="pattern",
                 path=[[0, 0.30], [5, 0.38], [7, 0.34], [10, 0.60], [14, 0.66], [18, 0.48], [20, 0.53], [24, 0.72],
                       [28, 0.67], [31, 0.80]],
                 marks=[
                     dict(kind="zone", y0=0.40, y1=0.50, x0=7.5, x1=31.5, label="STACKED BUY IMBALANCES",
                          color="accent", phase=2),
                     dict(kind="arrow", at=18, where="low", text="RETEST HOLDS (THIS TIME)", dx=4.5, dy=-0.14,
                          color="up", phase=3),
                 ],
                 heading="STACKED IMBALANCES (EXAMPLE)", segs=[
                     dict(upto=11, phase=1,
                          say="Here's an illustrative chart, made-up data. Price breaks out of a quiet area with a "
                              "fast move up."),
                     dict(upto=11, phase=2,
                          say="Imagine the footprint of that fast candle shows stacked buy imbalances in this zone. "
                              "Aggressive buyers dominated these prices."),
                     dict(upto=21, phase=3,
                          say="Some traders mark that zone and watch it as possible support later. Here, price comes "
                              "back, touches it, and holds."),
                     dict(upto=32, phase=3,
                          say="Then the trend continues. But many stacked zones are broken on the first retest. It's "
                              "an area to watch, nothing more."),
                 ]),
            dict(id="context", chapter="Context first", kind="flow", heading="Using these ideas with context",
                 nodes=[("Location", "A level you marked"), ("Signal", "Absorb, exhaust, stack"),
                        ("Confirm", "Price reacts"), ("Risk", "Stop beyond level"), ("Review", "Log every one")],
                 segs=[
                     dict(upto=0, say="Here's a careful way to use these ideas. First, location. Start with a level you "
                                      "marked on the chart before price got there."),
                     dict(upto=1, say="Second, the order flow clue at that level: absorption, exhaustion, or stacked "
                                      "imbalances."),
                     dict(upto=2, say="Third, confirmation. Does price actually react, for example by moving away from "
                                      "the level?"),
                     dict(upto=3, say="Fourth, risk. Decide where you're wrong, usually beyond the level, and size the "
                                      "trade from that stop, as in the risk lessons."),
                     dict(upto=4, say="And fifth, review. Log every example, including the ones that failed. That's "
                                      "how you learn whether these clues help you at all."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="compare", heading="Common beginner mistakes",
                 cols=["", "Mistake", "Better habit"],
                 rows=[["Everywhere", "Seeing signals in every bar", "Only at levels you marked"],
                       ["Certainty", "Treating a clue as certain", "Always use a stop"],
                       ["Settings", "Changing the ratio until it fits", "Fix settings before review"],
                       ["Hindsight", "Remembering only the winners", "Log every case, win or lose"]],
                 segs=[
                     dict(rows=0, say="Here are the mistakes to avoid."),
                     dict(rows=1, say="Seeing absorption and imbalances in every bar. Footprints are full of them. Only "
                                      "the ones at your levels matter."),
                     dict(rows=2, say="Treating a clue as certain. Absorption fails, exhaustion fails, stacked zones "
                                      "break. Always use a stop."),
                     dict(rows=3, say="Changing the imbalance ratio until old charts look perfect. Fix your settings "
                                      "first, then review."),
                     dict(rows=4, say="And remembering only the winners. Hindsight makes every clue look smarter than "
                                      "it is."),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's a practice routine, on past charts or a demo account.", show=None),
                dict(say="Mark three or four key levels each day before the session starts.",
                     show="1. Mark levels before the session"),
                dict(say="When price reaches one, take a screenshot of the footprint, and name what you see: "
                         "absorption, exhaustion, imbalances, or nothing.", show="2. Screenshot and name it"),
                dict(say="Then record what price did over the next twenty bars, without changing your note.",
                     show="3. Record what happened next"),
                dict(say="After fifty examples, count how often each clue was followed by the move you expected. "
                         "Count the failures too.", show="4. After 50 cases, count honestly"),
                dict(say="Only then decide if it's worth a demo trading plan. This is not financial advice.",
                     show="5. Then, maybe, a demo plan"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="1,250 contracts sold at the bid at support, and no new low. This hints at...",
                          options=["Absorption", "Exhaustion", "A stacked sell imbalance"], answer=0,
                          tag="ABSORPTION"),
                     dict(text="Ask 27 at 100.50, bid 7 at 100.25. The diagonal ratio is...",
                          options=["About 3.9 to 1", "About 1.5 to 1", "27 to 1"], answer=0, tag="IMBALANCE"),
                     dict(text="At a new high, ask volume goes 40, 25, 6, 1. This hints at...",
                          options=["Buyers absorbing sellers", "Buying exhaustion", "A stacked buy imbalance"],
                          answer=1, tag="EXHAUSTION"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. At support, one thousand two hundred fifty contracts are sold at "
                             "the bid, and price makes no new low. What does this hint at? A, absorption. B, "
                             "exhaustion. Or C, a stacked sell imbalance.",
                          "The answer is A, absorption.",
                          "Heavy aggressive selling that doesn't move price suggests patient buyers soaking it up. "
                          "It's a hint, not a promise.") +
                       _q(1, "Question two. The ask at one hundred fifty is twenty seven. The bid one row lower, at one "
                             "hundred twenty five, is seven. What is the diagonal ratio? A, about three point nine to "
                             "one. B, about one and a half to one. Or C, twenty seven to one.",
                          "The answer is A, about three point nine to one.",
                          "Twenty seven divided by seven is about three point nine. With a three to one setting, "
                          "that row is a buy imbalance.") +
                       _q(2, "Question three. At a new high, ask volume in the top rows goes forty, twenty five, six, "
                             "one. What does this hint at? A, buyers absorbing sellers. B, buying exhaustion. Or C, a "
                             "stacked buy imbalance.",
                          "The answer is B, buying exhaustion.",
                          "Aggressive buying faded with every tick higher. The push may be running out, but price can "
                          "still rise later.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Absorption is heavy aggressive volume that doesn't move price. Patient limit orders may be "
                         "soaking it up.", show="Absorption: heavy volume, no progress"),
                dict(say="Exhaustion is aggressive volume fading away at a new high or low.",
                     show="Exhaustion: the push fades"),
                dict(say="Imbalances compare the ask at one price with the bid one tick lower. Three or more in a row "
                         "are stacked.", show="Imbalances: checked diagonally"),
                dict(say="Use them only at levels you marked, with confirmation and a stop.",
                     show="Location, confirmation, a stop"),
                dict(say="All three fail often. They show what happened, not intent. Review honestly on past charts "
                         "first.", show="They fail often: review honestly"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll look at what the book doesn't show you: icebergs, and spoofing "
                         "awareness.", show="Next: Icebergs and Spoofing Awareness"),
                dict(say="Every lesson in this series is in the Smart Money and Order Flow playlist.",
                     show="All lessons: Smart Money & Order Flow"),
                dict(say="Thanks for watching, and see you in lesson sixteen.", show="See you in lesson 16"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-58  (topics 372, 373)
    "a58_icebergs_spoofing": dict(
        code="A-58", track="A", topics=[372, 373], playlist=SMART,
        title="Icebergs and Spoofing Awareness",
        titles=["Iceberg Orders and Spoofing Explained: What the Order Book Doesn't Show You",
                "Hidden Orders, Icebergs and Why Spoofing Is Illegal (Order Flow Lesson 16)",
                "Iceberg Orders and Spoofing Awareness for Beginners: Honest Limits of the DOM"],
        thumb=("ICEBERGS", "& SPOOFING", "AWARENESS"), thumb_tag="SMART MONEY 16",
        thumb_setup="sr_bounce", panel_tag="SMART MONEY\nlesson 16",
        level="Smart Money & Order Flow - lesson 16", seo_setup=None,
        facts_checked=CHECKED,
        sources=[SRC_CFTC, SRC_575, SRC_MATCH, SRC_MBO,
                 ("US Department of Justice - First federal spoofing prosecution, sentencing",
                  "https://www.justice.gov/usao-ndil/pr/high-frequency-trader-sentenced-three-years-prison-disrupting-"
                  "futures-market-first"),
                 ("CFTC - Submit a tip or complaint", "https://www.cftc.gov/complaint")],
        extra_tags=["iceberg orders", "hidden orders", "spoofing trading", "what is spoofing",
                    "spoofing illegal Dodd-Frank", "order book manipulation", "DOM trading", "order flow trading",
                    "order flow for beginners"],
        hashtags=["#orderflow", "#daytrading", "#futurestrading", "#tradingforbeginners"],
        summary=("Lesson 16 of Smart Money & Order Flow at the ShinobiMaster Trading Academy. Learn what an iceberg "
                 "order is (a large limit order that shows only part of its size and refills), how exchanges refresh "
                 "the displayed part, and why traders can only infer icebergs from the book and the tape, with worked "
                 "examples using simple example numbers. Then spoofing awareness: placing orders you intend to cancel "
                 "before execution is illegal in US futures markets under the Commodity Exchange Act, as amended by "
                 "the Dodd-Frank Act. This is awareness only, not legal or financial advice. Includes a practice quiz."),
        objectives=["Why the visible book is not the whole market",
                    "How an iceberg order shows a tip and refills",
                    "Inferring an iceberg from book and tape numbers",
                    "What spoofing is, and why it's illegal",
                    "Normal cancels vs spoofing, and why you can't prove it",
                    "Protecting yourself from fake-looking depth, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern",
                 path=[[0, 0.30], [5, 0.48], [8, 0.42], [13, 0.62], [16, 0.55], [21, 0.70], [24, 0.63], [28, 0.78],
                       [31, 0.72]],
                 marks=[], heading="AN EXAMPLE PRICE CHART", segs=[
                     dict(upto=32, phase=1,
                          say="The order book looks like a full list of everyone who wants to trade. It isn't. Some "
                              "orders hide most of their size, and some orders were never meant to trade at all."),
                     dict(upto=32, phase=1,
                          say="The first kind are called icebergs, and they're allowed. The second kind is called "
                              "spoofing, and in US futures markets it's against the law."),
                     dict(upto=32, phase=1,
                          say="Welcome back to Smart Money and Order Flow. Today is about awareness: what icebergs and "
                              "spoofing are, why you can only guess at them, and how to protect yourself. This is not "
                              "legal or financial advice."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why the visible order book is not the whole market.",
                     show="The visible book is not the whole market"),
                dict(say="Then how an iceberg order works, with example numbers, and how traders try to infer one.",
                     show="Icebergs: how they work, how to infer them"),
                dict(say="Next, what spoofing is, and why it's illegal in US futures markets.",
                     show="Spoofing, and why it's illegal"),
                dict(say="Then the difference between a normal cancel and spoofing, and why you can't prove it from "
                         "your screen.", show="Normal cancels vs spoofing"),
                dict(say="And finally, how to protect yourself, the common mistakes, and a quiz.",
                     show="Protecting yourself, mistakes, a quiz"),
            ]),
            dict(id="hidden", chapter="Not all size is shown", kind="cards", heading="Not all size is shown", segs=[
                dict(say="In the earlier order flow lessons, you read the size waiting at each price. That size is "
                         "only what traders chose to show.", show="The book shows what traders choose to show"),
                dict(say="Large traders have a problem. If they show a huge order, other traders may react, and move "
                         "the price against them before they're filled.", show="Big visible orders move prices"),
                dict(say="So many exchanges let traders show only part of an order. CME Group calls these display "
                         "quantity orders. Traders usually call them icebergs.", show="Display quantity = 'iceberg'"),
                dict(say="The name fits. You see the tip above the water, and most of the size stays hidden below.",
                     show="You see the tip, not the rest"),
                dict(say="Icebergs are a normal, allowed order type. They're used to trade large size quietly, not "
                         "to trick anyone.", show="Icebergs are a normal, allowed order type"),
            ]),
            dict(id="howworks", chapter="How an iceberg works", kind="flow", fixed=True, heading="How an iceberg order works",
                 nodes=[("Big order", "500 to buy"), ("Tip shown", "Only 20 visible"), ("Tip fills", "20 trade"),
                        ("Refill", "New 20 appears"), ("Requeued", "Goes to the back")],
                 segs=[
                     dict(upto=0, say="Let's follow an iceberg, with example numbers. A trader wants to buy five "
                                      "hundred contracts at one price."),
                     dict(upto=1, say="They enter it as an iceberg, with a display size of twenty. The book shows only "
                                      "twenty contracts at that price."),
                     dict(upto=2, say="Sellers hit the bid, and those twenty contracts trade."),
                     dict(upto=3, say="Then the exchange refills the display with another twenty from the hidden part. "
                                      "To you, it looks like a new order of twenty has appeared."),
                     dict(upto=4, say="On CME Globex, a refilled display part goes to the back of the queue at that "
                                      "price, behind orders that were already waiting. Other exchanges and products "
                                      "can work differently."),
                 ]),
            dict(id="icenums", chapter="An iceberg, example", kind="compare", fixed=True,
                 heading="Buy 500, show 20 (example numbers)",
                 cols=["Moment", "Book shows", "Traded so far", "Still hidden"],
                 rows=[["Start", "20", "0", "480"], ["After 1 fill", "20", "20", "460"],
                       ["After 10 fills", "20", "200", "280"], ["After 24 fills", "20", "480", "0"],
                       ["After 25 fills", "0", "500", "0"]],
                 segs=[
                     dict(rows=0, say="Here are the numbers for that iceberg. Example numbers only."),
                     dict(rows=1, say="At the start, the book shows twenty. Five hundred minus twenty leaves four "
                                      "hundred eighty hidden."),
                     dict(rows=2, say="After the first twenty trade, the display refills. Still twenty showing, twenty "
                                      "traded, four hundred sixty hidden."),
                     dict(rows=3, say="After ten fills, two hundred have traded. Three hundred are left: twenty shown, "
                                      "two hundred eighty hidden."),
                     dict(rows=4, say="After twenty four fills, four hundred eighty have traded, and only the last "
                                      "twenty are left, all of them showing."),
                     dict(rows=5, say="After the twenty fifth fill, the order is done. The whole time, the book never "
                                      "showed more than twenty."),
                 ]),
            dict(id="infer", chapter="Inferring an iceberg", kind="compare", fixed=True,
                 heading="Book vs tape at 100.00 (example)",
                 cols=["What you check", "Example number"],
                 rows=[["Largest size shown at the bid", "Never more than 20"],
                       ["Traded at that bid in one minute", "120 contracts"],
                       ["Traded vs largest shown", "120 vs 20 = 6 times"],
                       ["Price after that minute", "Still 100.00"],
                       ["Possible reading", "Hidden or refilling size?"]],
                 segs=[
                     dict(rows=0, say="You can't see an iceberg directly. You can only infer it, by comparing the book "
                                      "with the tape. Example numbers again."),
                     dict(rows=1, say="The bid at one hundred never shows more than twenty contracts."),
                     dict(rows=2, say="But the tape shows one hundred twenty contracts traded at that bid in one "
                                      "minute."),
                     dict(rows=3, say="That's six times more than the book ever showed."),
                     dict(rows=4, say="And price is still at one hundred. The level keeps refilling."),
                     dict(rows=5, say="A possible reading: a hidden or refilling order. But it could also be many "
                                      "different traders adding new bids. Your screen can't tell you which."),
                 ]),
            dict(id="icechart", chapter="An iceberg at a level", kind="pattern",
                 path=[[0, 0.72], [5, 0.52], [8, 0.60], [11, 0.40], [14, 0.52], [17, 0.40], [20, 0.50], [23, 0.40],
                       [25, 0.46], [28, 0.24], [31, 0.30]],
                 marks=[
                     dict(kind="zone", y0=0.38, y1=0.42, x0=9, x1=31.5, label="BID KEEPS REFILLING", color="level",
                          phase=2),
                     dict(kind="arrow", at=28, where="low", text="HIDDEN SIZE USED UP?", dx=-8.0, dy=-0.04,
                          color="down", phase=3),
                 ],
                 heading="A SUSPECTED ICEBERG (EXAMPLE)", segs=[
                     dict(upto=18, phase=1,
                          say="Here's an illustrative chart, made-up data. Price drops to the same price again and "
                              "again, and stops there."),
                     dict(upto=24, phase=2,
                          say="On the DOM, the bid at that price shows small size each time, but the tape shows far "
                              "more traded there. Some traders would suspect an iceberg."),
                     dict(upto=32, phase=3,
                          say="Then price drops through. Maybe the hidden order was filled, maybe it was cancelled. "
                              "Icebergs end, and a level that held three times can still break."),
                 ]),
            dict(id="icequeue", chapter="Icebergs and your queue", kind="compare", fixed=True,
                 heading="Your 5-lot behind an iceberg (example)",
                 cols=["Moment", "Queue at 100.00, front first", "Sold so far", "Your 5 to buy"],
                 rows=[["Start", "Iceberg tip 20, then you", "0", "Waiting"],
                       ["After 20 sold", "You, then the refilled 20", "20", "Now at the front"],
                       ["After 25 sold", "Only the refilled 20", "25", "Filled in full"]],
                 segs=[
                     dict(rows=0, say="One more worked example, because icebergs change your place in the queue. "
                                      "Example numbers, on a product with first in, first out matching."),
                     dict(rows=1, say="The same iceberg buy of five hundred shows a tip of twenty at one hundred. You "
                                      "join the bid with a normal limit order for five, so you're behind that tip."),
                     dict(rows=2, say="Sellers sell twenty. The tip fills, and the iceberg refills twenty from its "
                                      "hidden part. On CME Globex, as we saw, the refill goes to the back of the queue. "
                                      "So now you're at the front."),
                     dict(rows=3, say="Sellers sell five more, and your five are filled in full. Twenty five sold in "
                                      "total, and the iceberg still has its refilled twenty, plus four hundred sixty "
                                      "hidden."),
                     dict(rows=3, say="The lesson: your fill didn't need the iceberg to finish. And if that hidden buyer "
                                      "later cancels, you're long at a level that may break. So your stop goes in "
                                      "before you join any queue."),
                     dict(rows=3, say="Pro rata and other matching rules share fills differently. Check the exchange for "
                                      "the rules on your contract."),
                 ]),
            dict(id="spoof", chapter="What spoofing is", kind="cards", fixed=True, heading="What spoofing is",
                 segs=[
                     dict(say="Now spoofing. This part is about awareness, so you can understand what you might see, "
                              "and stay well clear of it.", show="AWARENESS ONLY, never something to do"),
                     dict(say="The US futures regulator, the CFTC, describes spoofing as bidding or offering with the "
                              "intent to cancel the bid or offer before execution.",
                          show="SPOOFING: orders meant to be cancelled"),
                     dict(say="The Dodd-Frank Act of 2010 added this ban to the Commodity Exchange Act. CME Group's own "
                              "rules ban it too.", show="Banned by law since Dodd-Frank (2010)"),
                     dict(say="The idea is to create a false picture of buying or selling interest, so other traders "
                              "react, and the price moves.", show="It fakes buying or selling interest"),
                     dict(say="Regulators have fined traders and banned them from trading. In the first federal "
                              "criminal case under this law, a trader was sentenced to three years in prison.",
                          show="Fines, bans, even prison"),
                     dict(say="This was checked at the time of recording. Rules differ in other countries and "
                              "markets, so check the regulator where you trade.", show="Check the rules where you trade"),
                 ]),
            dict(id="cancelvs", chapter="Normal cancel vs spoof", kind="compare",
                 heading="A normal cancel vs spoofing",
                 cols=["", "Normal cancel", "Spoofing"],
                 rows=[["When entered", "Meant to trade if price comes", "Meant to cancel before a fill"],
                       ["Why cancelled", "The plan or market changed", "It was never meant to trade"],
                       ["Effect", "Part of normal trading", "A false picture of depth"],
                       ["Legal status", "Allowed", "Illegal in US futures markets"]],
                 segs=[
                     dict(rows=0, say="Cancelling an order is not spoofing. Traders cancel orders all day, for good "
                                      "reasons. The difference is intent."),
                     dict(rows=1, say="A normal order is entered to trade, if price comes to it. CME Group's rule "
                                      "looks at the intent at the moment the order was entered."),
                     dict(rows=2, say="A normal order might be cancelled because the plan changed, news came out, or "
                                      "price moved away. A spoof was never meant to trade at all."),
                     dict(rows=3, say="Normal cancels are part of how markets work. Spoofing creates a false picture of "
                                      "depth."),
                     dict(rows=4, say="So: cancelling is allowed. Entering orders you intend to cancel, to mislead "
                                      "others, is illegal."),
                 ]),
            dict(id="cantprove", chapter="You can't prove it", kind="cards", heading="Why you can't prove it",
                 segs=[
                     dict(say="Here's the hard truth. You can't spot spoofing reliably from your screen.", show=None),
                     dict(say="Spoofing is about intent, and intent is invisible. Large orders appear and vanish all "
                              "the time for normal reasons.", show="Intent is invisible on a DOM"),
                     dict(say="Exchanges and regulators see who placed every order and every cancel. You see "
                              "anonymous size.", show="Regulators see far more than you do"),
                     dict(say="So never accuse anyone based on a DOM. And never copy what you think you saw.",
                          show="Don't accuse, and never copy it"),
                     dict(say="If you have real evidence of market abuse in US futures, the CFTC has a page for "
                              "submitting tips and complaints. Leave the investigating to regulators.",
                          show="Real evidence? The CFTC takes tips"),
                     dict(say="What you can do is make sure fake-looking depth can't push you into a bad trade.",
                          show="Protect yourself instead"),
                 ]),
            dict(id="protect", chapter="Protecting yourself", kind="flow", heading="Protecting yourself",
                 nodes=[("Big size", "Seen on the DOM"), ("Don't chase", "No trade on size"),
                        ("Check tape", "Did it trade?"), ("Chart level", "Does it matter?"),
                        ("Plan risk", "Stop and size first")],
                 segs=[
                     dict(upto=0, say="Here's a simple habit for when you see big size appear on the DOM."),
                     dict(upto=1, say="Don't trade just because of it. Size that only sits in the book can vanish in a "
                                      "second, whether it's an iceberg tip, a normal order or something else."),
                     dict(upto=2, say="Check the tape. Did real trades happen at that price, or did the size disappear "
                                      "before price got there?"),
                     dict(upto=3, say="Check the chart. Is this a level you marked before, or just a random price?"),
                     dict(upto=4, say="And plan the risk first: where you're wrong, and how big the position is. Then "
                                      "a vanishing order can't hurt you much."),
                 ]),
            dict(id="limits", chapter="Honest limits", kind="cards", heading="Honest limits", segs=[
                dict(say="A few honest limits to finish the teaching part.", show=None),
                dict(say="Icebergs can only be inferred. Some are easier to spot with detailed data, and some are "
                         "managed off the exchange and harder to see.", show="Icebergs can only be inferred"),
                dict(say="Tools that claim to detect icebergs or spoofing are making educated guesses from the data "
                         "they get. Data differs between feeds.", show="Detection tools make educated guesses"),
                dict(say="Order flow shows what happened, not what anyone intended, and not what happens next.",
                     show="What happened, not intent"),
                dict(say="And most of the time, there's nothing hidden or fake to find. Ordinary traders adding and "
                         "cancelling orders explain most of what you see on a DOM.",
                     show="Usually it's just ordinary traders"),
                dict(say="So treat hidden size and vanishing size as background noise to respect, not as a "
                         "strategy.", show="Background to respect, not a strategy"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="compare", heading="Common beginner mistakes",
                 cols=["", "Mistake", "Better habit"],
                 rows=[["Big bids", "Buying because a big bid appears", "Wait for real trades"],
                       ["Icebergs", "Being sure you found one", "Call it a possible reading"],
                       ["Spoofing", "Calling every cancel a spoof", "Cancels are normal"],
                       ["Copying", "Trying to 'game' the book", "Never place orders you won't trade"]],
                 segs=[
                     dict(rows=0, say="Here are the common mistakes."),
                     dict(rows=1, say="Buying because a big bid appears. It may vanish. Wait for real trades on the "
                                      "tape."),
                     dict(rows=2, say="Being sure you found an iceberg. You can only call it a possible reading."),
                     dict(rows=3, say="Calling every cancelled order a spoof. Most cancels are completely normal."),
                     dict(rows=4, say="And the serious one: trying to game the book yourself. Only place orders you "
                                      "genuinely intend to trade."),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="Here's a practice routine, on a demo account or replay data.", show=None),
                dict(say="At a key level, write down the largest size the book shows at one price.",
                     show="1. Note the largest size shown"),
                dict(say="Then add up what the tape says traded there over a few minutes, and compare.",
                     show="2. Compare with what traded"),
                dict(say="When big size vanishes, note whether price ever reached it. Most of the time, just move on.",
                     show="3. Note vanishing size, move on"),
                dict(say="Record what price did next, and keep the misses as well as the hits.",
                     show="4. Record what happened next"),
                dict(say="Practise on demo only. This is awareness, not legal or financial advice.",
                     show="5. Demo only. Not advice."),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="An iceberg of 500 shows 20. How much is hidden at the start?",
                          options=["480", "500", "20"], answer=0, tag="ICEBERG MATH"),
                     dict(text="Spoofing means placing orders...",
                          options=["You intend to cancel before a fill", "Larger than 100 contracts",
                                   "Inside the spread"], answer=0, tag="SPOOFING"),
                     dict(text="Big size vanishes before price reaches it. What can you conclude?",
                          options=["Not much: cancels are normal", "It was spoofing", "An iceberg filled"],
                          answer=0, tag="VANISHING SIZE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. An iceberg order for five hundred contracts shows twenty. How "
                             "much is hidden at the start? A, four hundred eighty. B, five hundred. Or C, twenty.",
                          "The answer is A, four hundred eighty.",
                          "Five hundred minus the twenty on display leaves four hundred eighty hidden.") +
                       _q(1, "Question two. Spoofing means placing orders that... A, you intend to cancel before they "
                             "fill. B, are larger than one hundred contracts. Or C, sit inside the spread.",
                          "The answer is A, orders you intend to cancel before they fill.",
                          "Size and price don't matter. The intent to cancel before execution is what makes it "
                          "spoofing, and it's illegal in US futures markets.") +
                       _q(2, "Question three. Big size on the DOM vanishes before price reaches it. What can you "
                             "conclude? A, not much, because cancels are normal. B, it was spoofing. Or C, an iceberg "
                             "filled.",
                          "The answer is A, not much.",
                          "Orders are cancelled all the time for normal reasons. From your screen, you can't know "
                          "why, and an order that never traded didn't fill.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The book only shows what traders choose to show. Iceberg orders display a small tip and "
                         "refill from hidden size.", show="Icebergs: a small tip that refills"),
                dict(say="You can only infer an iceberg, when the tape shows far more traded than the book ever "
                         "showed.", show="Inferred from tape vs book"),
                dict(say="Spoofing means placing orders you intend to cancel before execution. It's illegal in US "
                         "futures markets.", show="Spoofing is illegal: awareness only"),
                dict(say="Cancels are normal, and intent is invisible. Don't accuse, and never copy.",
                     show="Cancels are normal; intent is invisible"),
                dict(say="Protect yourself: don't trade on size alone, check the tape, and plan the risk first.",
                     show="Don't trade on size alone"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, we'll zoom out from single orders to where volume builds up over time, "
                         "with volume profile and market profile.", show="Next: Volume Profile and Market Profile"),
                dict(say="Every lesson in this series is in the Smart Money and Order Flow playlist.",
                     show="All lessons: Smart Money & Order Flow"),
                dict(say="Thanks for watching, and see you in lesson seventeen.", show="See you in lesson 17"),
            ]),
        ]),
}
