"""lessons_part_a26.py - A-140 .. A-145 of the ShinobiMaster Trading Academy (futures series, button-only).
Added Dec 6, 2026. Plan: artifacts/.metadata/lesson_kit/SERIES_PLAN.md. Every lesson has series="futures".

A-140 Calendar Spreads and Inter-Commodity Spreads          (topic 579)
A-141 Basis, Fair Value and Cash vs Futures                  (topic 580)
A-142 Price Limits, Circuit Breakers and Halts               (topic 581)
A-143 Advanced Futures Orders and Execution                  (topic 582)
A-144 Volume, Open Interest and Settlement                   (topic 583)
A-145 Interest Rate Futures: ZN, ZB and SOFR (ADD-ON FINALE)  (topic 584)

Every price is an ILLUSTRATIVE example, never a real or current price. Every example number was checked in
Python (Decimal) on 2026-12-06. Real-world facts come only from FUTURES_ADV_FACTS.md.
"""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

FUTURES = "Futures Trading"
SERIES = "futures"

# ---------------------------------------------------------------- sources (all from FUTURES_ADV_FACTS.md)
_SPREAD_OV = ("CME Group - Futures spread overview",
              "https://www.cmegroup.com/education/courses/understanding-futures-spreads/futures-spread-overview")
_CRACK = ("CME Group - Crude oil crack spread",
          "https://www.cmegroup.com/education/courses/introduction-to-crude-oil/crude-oil-fundamentals/crude-oil-crack-spread")
_TSY_ICS = ("CME Group - Treasury inter-commodity spreads (Jan 2026)",
            "https://www.cmegroup.com/trading/interest-rates/files/treasury-ics-overview.pdf")
_IDX_SPREAD = ("CME Group - Stock index spread opportunities",
               "https://www.cmegroup.com/education/whitepapers/stock-index-spread-opportunities")
_SER9834 = ("CME Group - SER-9834 ZN spread tick (Oct 2026)",
            "https://www.cmegroup.com/content/dam/cmegroup/notices/ser/2026/10/ser-9834.pdf")
_SPAN_ICS = ("CME Group - SPAN inter-commodity spreading tiers",
             "https://www.cmegroup.com/confluence/display/pubspan/Intercommodity+Spreading+Tier+Requirements+Report")
_EQ_BASIS = ("CME Group - What is equity index basis",
             "https://www.cmegroup.com/education/courses/introduction-to-equity-index-products/what-is-equity-index-basis")
_FAIRVALUE = ("CME Group - Equity index fair value", "https://www.cmegroup.com/trading/equity-index/fairvalue.html")
_FV_FAQ = ("CME Group - Fair value FAQ", "https://www.cmegroup.com/trading/equity-index/fairvaluefaq.html")
_UTF = ("CME Group - Understanding Treasury futures",
        "https://www.cmegroup.com/content/dam/cmegroup/markets/interest-rates/files/understanding-treasury-futures.pdf")
_INVESTOR_CB = ("Investor.gov - Stock market circuit breakers",
                "https://www.investor.gov/introduction-investing/investing-basics/glossary/stock-market-circuit-breakers")
_NYSE_MWCB = ("NYSE - Market-wide circuit breaker FAQ", "https://www.nyse.com/publicdocs/nyse/NYSE_MWCB_FAQ.pdf")
_CME_LIMITS = ("CME Group - Price limits", "https://www.cmegroup.com/trading/price-limits.html")
_CME_CB = ("CME Group - Understanding price limits and circuit breakers",
           "https://www.cmegroup.com/education/articles-and-reports/understanding-price-limits-and-circuit-breakers")
_SER8661 = ("CME Group - SER-8661 equity price limits (2020)", "https://www.cmegroup.com/notices/ser/2020/09/SER-8661.pdf")
_CBOT_10 = ("CME Group - CBOT Rulebook Chapter 10 (corn)", "https://www.cmegroup.com/rulebook/CBOT/I/10.pdf")
_ILINK_TYPES = ("CME Group - iLink order types",
                "https://cmegroupclientsite.atlassian.net/wiki/display/EPICSANDBOX/iLink+Order+Types")
_ILINK_QUAL = ("CME Group - iLink order qualifiers",
               "https://cmegroupclientsite.atlassian.net/wiki/display/EPICSANDBOX/iLink+-+Order+Qualifiers")
_ORDER_EDU = ("CME Group - Futures order types",
              "https://www.cmegroup.com/education/courses/things-to-know-before-trading-cme-futures/futures-order-types")
_OI = ("CME Group - Open interest", "https://www.cmegroup.com/education/lessons/open-interest")
_SER8591 = ("CME Group - SER-8591 equity settlement window", "https://www.cmegroup.com/notices/ser/2020/09/SER-8591.pdf")
_MTM = ("CME Group - Mark-to-market",
        "https://www.cmegroup.com/education/courses/introduction-to-futures/mark-to-market")
_TSY_SETTLE = ("CME Group - Treasury settlement procedure", "https://cmegroup.com/confluence/display/EPICSANDBOX/Treasuries")
_TSY_BASICS = ("CME Group - Basics of US Treasury futures",
               "https://www.cmegroup.com/trading/interest-rates/basics-of-us-treasury-futures.html")
_SR3_RULE = ("CME Rulebook Ch. 460 - Three-Month SOFR futures",
             "https://www.cmegroup.com/content/dam/cmegroup/rulebook/CME/V/450/460/460.pdf")
_SOFR_EDU = ("CME Group - Understanding SOFR futures",
             "https://www.cmegroup.com/education/articles-and-reports/understanding-sofr-futures")
_MICRO_TSY = ("CME Group - Micro Treasury futures", "https://www.cmegroup.com/markets/interest-rates/micro-treasury-futures")
_YIELD_FUT = ("CME Group - Yield futures", "https://www.cmegroup.com/markets/interest-rates/yield-futures")

# Example chart paths (y is a chart level 0..1, not a real price).
_RANGE = [[0, 0.40], [3, 0.52], [6, 0.44], [9, 0.56], [12, 0.46], [15, 0.55], [18, 0.47], [21, 0.58],
          [24, 0.50], [27, 0.53]]
_SPREAD_UP = [[0, 0.25], [5, 0.33], [8, 0.29], [13, 0.45], [16, 0.40], [21, 0.58], [24, 0.53], [29, 0.70]]
_SPREAD_DN = [[0, 0.60], [4, 0.66], [7, 0.58], [11, 0.50], [14, 0.54], [18, 0.40], [21, 0.44], [25, 0.30],
              [28, 0.33]]

LESSONS = {
    # ------------------------------------------------------------------ A-140  (topic 579)
    "a140_calendar_intercommodity_spreads": dict(
        code="A-140", track="A", topics=[579], playlist=FUTURES, series=SERIES,
        title="Calendar Spreads and Inter-Commodity Spreads",
        titles=["Futures Spreads Explained: Calendar Spreads and Inter-Commodity Spreads (Advanced Futures 1)",
                "Calendar Spreads, Crack Spreads and the NOB: How Futures Spread Trading Works",
                "Trading the Difference: Futures Calendar and Inter-Commodity Spreads for Beginners"],
        thumb=("FUTURES", "SPREADS", "EXPLAINED"), thumb_tag="ADVANCED FUTURES 1",
        thumb_setup="trendline", panel_tag="FUTURES\nadvanced 1",
        level="Futures Trading - advanced lesson 1", seo_setup=None,
        extra_tags=["futures spreads explained", "calendar spread futures", "inter-commodity spread",
                    "crack spread explained", "notes over bonds spread", "soybean crush spread",
                    "spread trading futures", "implied pricing cme", "futures spread margin"],
        hashtags=["#futurestrading", "#spreadtrading", "#futures", "#learntotrade"],
        summary=("Advanced Futures lesson 1 from the ShinobiMaster Trading Academy. Learn what a futures spread "
                 "is, how calendar spreads, inter-commodity spreads and product spreads like the crack and the "
                 "crush work, how spreads are quoted and traded on CME Globex, why they usually need less margin, "
                 "and why they are not risk-free. Every price is an illustrative example. Education, not "
                 "financial advice."),
        objectives=["What a futures spread is, in plain English",
                    "Calendar spreads: two months of one contract",
                    "Inter-commodity and product spreads",
                    "How spreads are quoted and traded on Globex",
                    "A worked calendar spread example",
                    "Margin, risks, a routine and a quiz"],
        facts_checked="2026-12-06",
        sources=[_SPREAD_OV, _CRACK, _TSY_ICS, _IDX_SPREAD, _SER9834, _SPAN_ICS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_RANGE, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Most futures traders ask one question: will the price go up or down? Spread traders "
                              "ask a different one: will the gap between two prices get bigger or smaller?"),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="That small change of question opens up a whole new way to use futures, used every day "
                              "by farmers, refiners, banks and professional traders."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to the advanced add-on of our Futures Trading playlist. Today: calendar spreads "
                              "and inter-commodity spreads, what they are, how they trade, and where they can hurt you."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what a spread actually is, in plain English.", show="What a futures spread is"),
                dict(say="Then the calendar spread: two different months of the same contract.",
                     show="Calendar spreads"),
                dict(say="Next, spreads between two related markets, like crude oil and gasoline, or notes and bonds.",
                     show="Inter-commodity and product spreads"),
                dict(say="Then how spreads are quoted and traded on the exchange, with a worked example.",
                     show="Quoting, trading and a worked example"),
                dict(say="And finally margin, the real risks, a routine, and a short quiz.",
                     show="Margin, risks, a routine and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="One honest note first. This is education, not financial advice.",
                     show="Education, not financial advice"),
                dict(say="Every price in this lesson is an illustrative example. It's not today's price, and it's not "
                         "a forecast.", show="Prices are illustrative, not today's prices"),
                dict(say="Futures use leverage, and losses can be larger than the money in your account. Spreads "
                         "change the risk, but they don't remove it.", show="Spreads change risk, they don't remove it"),
                dict(say="This lesson assumes you know the basics from our Futures Trading playlist: contracts, ticks, "
                         "margin and rollover.", show="Basics: see our Futures Trading playlist"),
            ]),
            dict(id="what", chapter="What a spread is", kind="cards", fixed=True, heading="What a spread is", segs=[
                dict(say="A spread means buying one futures contract and selling another at the same time. You hold "
                         "both together, as one position.", show="SPREAD: buy one contract, sell another, together"),
                dict(say="You're no longer betting on the price itself. You're betting on the difference between the "
                         "two prices, and how that difference changes.", show="You trade the DIFFERENCE"),
                dict(say="If both prices rise by the same amount, a spread trader gains nothing and loses nothing. "
                         "Only a change in the gap matters.", show="Both move the same: the spread doesn't change"),
                dict(say="Each part of a spread is called a leg. A spread has a long leg, the one you buy, and a short "
                         "leg, the one you sell.", show="LEGS: one long leg, one short leg"),
                dict(say="CME Group says spreads can be less risky than outright futures, and they tend to have lower "
                         "margin requirements. Less risky is not the same as safe.",
                     show="CME: often less risky, lower margin. Not safe."),
            ]),
            dict(id="types", chapter="Three kinds of spread", kind="compare", fixed=True,
                 heading="Three kinds of spread (CME)",
                 cols=["Kind", "What you trade", "Example"],
                 rows=[["Calendar (intramarket)", "Two months of the same contract", "Buy March, sell June"],
                       ["Inter-commodity", "Two different, related markets", "Gold vs silver"],
                       ["Product spread", "A raw input vs what it makes", "Soybeans vs meal and oil"]],
                 segs=[
                     dict(rows=0, say="CME Group sorts spreads into three families. Let's meet them one at a time."),
                     dict(rows=1, say="A calendar spread, also called an intramarket spread, buys one month and sells "
                                      "another month of the same contract. For example, buy March and sell June."),
                     dict(rows=2, say="An inter-commodity spread, or intermarket spread, trades two different but "
                                      "related markets, usually in the same month. CME's own example is gold against "
                                      "silver."),
                     dict(rows=3, say="A product spread trades a raw input against the products made from it. The "
                                      "classic is the soybean crush: soybeans against soybean meal and soybean oil."),
                     dict(rows=3, say="All three share one idea. You're trading a relationship between prices, not a "
                                      "single price on its own."),
                 ]),
            dict(id="calendar", chapter="Calendar spreads", kind="cards", fixed=True,
                 heading="Calendar spreads", segs=[
                     dict(say="Let's start with the calendar spread, the most common kind. Every futures contract is "
                              "listed in several months, and each month has its own price.",
                          show="Each contract month has its own price"),
                     dict(say="The gap between two months reflects things like storage costs, interest rates, and "
                              "how tight supply is right now compared with later.",
                          show="The gap reflects carry and supply"),
                     dict(say="A calendar spread is quoted as the front leg minus the back leg. The front leg is the "
                              "nearer month, the back leg is the later one.", show="Quote = FRONT leg minus BACK leg"),
                     dict(say="Buying the spread means buying the front month and selling the back month. Selling the "
                              "spread is the opposite.", show="Buy the spread = buy front, sell back"),
                     dict(say="Hedgers use calendar spreads to roll a position forward, closing the expiring month and "
                              "opening the next one in a single trade. We covered rollover in our Futures Trading "
                              "playlist.", show="Hedgers use them to roll forward"),
                 ]),
            dict(id="worked", chapter="A worked calendar spread", kind="flow", fixed=True,
                 heading="A calendar spread (example numbers)",
                 nodes=[("Buy March", "at 70.00"), ("Sell June", "at 71.50"), ("Spread", "-1.50"),
                        ("Later", "68.00 / 68.90"), ("New spread", "-0.90")],
                 segs=[
                     dict(upto=0, say="Here's a worked example with made-up numbers. Imagine a contract where one "
                                      "dollar of price move is worth one thousand dollars. You buy March at seventy "
                                      "dollars."),
                     dict(upto=1, say="At the same time, you sell June at seventy one dollars fifty."),
                     dict(upto=2, say="Front minus back: seventy, minus seventy one fifty, is minus one fifty. You "
                                      "bought the spread at minus one point five zero."),
                     dict(upto=3, say="Later, both prices fall. March drops to sixty eight, and June drops further, to "
                                      "sixty eight ninety."),
                     dict(upto=4, say="The new spread is minus zero point nine zero. It went up by sixty cents, so the "
                                      "spread made sixty cents, or six hundred dollars, even though both prices fell."),
                     dict(upto=4, note="Leg by leg: -2.00 on March, +2.60 on June = +0.60.",
                          say="Check it leg by leg. The long March lost two dollars. The short June gained two sixty. "
                              "Net, plus sixty cents. Same answer, before any fees."),
                 ]),
            dict(id="chart", chapter="Charting the spread", kind="pattern", path=_SPREAD_UP, noise=0.01,
                 style="line", fixed=True, heading="MARCH MINUS JUNE (EXAMPLE)",
                 marks=[dict(kind="hline", y=0.25, label="-1.50 (YOU BUY)", color="entry", phase=1, x1=12),
                        dict(kind="hline", y=0.70, label="-0.90", color="target", phase=2, x0=14),
                        dict(kind="text", x=18, y=0.15, text="SPREAD WENT UP: +0.60", color="up", phase=3)],
                 segs=[
                     dict(upto=6, phase=1,
                          say="Here's that spread as its own illustrative chart. Many platforms can chart a spread "
                              "directly, as one line: front month minus back month."),
                     dict(upto=30, phase=2,
                          say="The line climbs from minus one fifty to minus zero point nine zero. Notice that this "
                              "chart says nothing about whether the prices themselves went up or down."),
                     dict(upto=30, phase=3,
                          say="That's the point of a spread. You stop watching the price and start watching the "
                              "relationship. Your chart, your levels and your stop are all on the spread."),
                 ]),
            dict(id="loss", chapter="When the spread goes wrong", kind="pattern", path=_SPREAD_DN, noise=0.01,
                 style="line", fixed=True, heading="A SPREAD MOVING AGAINST YOU",
                 marks=[dict(kind="hline", y=0.60, label="-1.50 (YOU BUY)", color="entry", phase=1, x1=10),
                        dict(kind="hline", y=0.30, label="-2.00", color="stop", phase=2, x0=12),
                        dict(kind="text", x=4, y=0.20, text="SPREAD WENT DOWN: -0.50", color="down", phase=3)],
                 segs=[
                     dict(upto=8, phase=1,
                          say="Now the honest side. Same example spread, bought at minus one fifty. Illustrative "
                              "numbers again."),
                     dict(upto=29, phase=2,
                          say="This time March falls to sixty nine, and June only falls to seventy one. The spread "
                              "drops to minus two point zero zero."),
                     dict(upto=29, phase=3,
                          say="That's a loss of fifty cents, or five hundred dollars on our example contract. The long "
                              "leg lost one dollar, the short leg only made fifty cents back."),
                     dict(upto=29, phase=3,
                          say="A spread can move against you just like a single price can. And in a supply squeeze, "
                              "the gap between two months can jump sharply."),
                 ]),
            dict(id="inter", chapter="Inter-commodity spreads", kind="cards", fixed=True,
                 heading="Inter-commodity spreads", segs=[
                     dict(say="Now spreads between two different markets that are related. They usually use the same "
                              "contract month.", show="Two related markets, usually the same month"),
                     dict(say="CME's example is the gold silver ratio: how many ounces of silver one ounce of gold "
                              "buys. With example prices of two thousand and twenty five, the ratio is eighty.",
                          show="Gold-silver ratio: 2,000 / 25 = 80 (example)"),
                     dict(say="The crack spread is the gap between crude oil and refined products, a gauge of refinery "
                              "profit. A common form is three, two, one: three crude, two gasoline, one diesel.",
                          show="Crack spread 3:2:1: crude vs gasoline + diesel"),
                     dict(say="Interest rate traders have the N O B, notes over bonds: the ten year T-Note against the "
                              "T-Bond, a bet on the yield curve. CME sets its leg ratios from D V 0 1, the dollar "
                              "change for a one basis point move in yield.", show="NOB: 10-Year vs T-Bond, DV01 ratios"),
                     dict(say="Stock index spreads, like S&P 500 against Nasdaq-100, are relative-value trades: which "
                              "index does better. The idea is always the same. You trade the gap.",
                          show="Index vs index: which one does better"),
                 ]),
            dict(id="balance", chapter="Balancing ES and NQ", kind="compare", fixed=True,
                 heading="ES vs NQ (example numbers)",
                 cols=["", "ES", "NQ"],
                 rows=[["Multiplier", "$50 per point", "$20 per point"],
                       ["Example index level", "6,000", "20,000"],
                       ["One contract's value", "$300,000", "$400,000"],
                       ["Contracts to balance", "4 ES = $1,200,000", "3 NQ = $1,200,000"]],
                 segs=[
                     dict(rows=0, say="Here's a trap in inter-commodity spreads. The two legs are often different "
                                      "sizes. Let's use E S and N Q, with illustrative index levels."),
                     dict(rows=1, say="E S is worth fifty dollars per index point. N Q is worth twenty dollars per "
                                      "point."),
                     dict(rows=2, say="Say the S&P 500 is at an example level of six thousand, and the Nasdaq-100 at "
                                      "twenty thousand."),
                     dict(rows=3, say="Then one E S controls three hundred thousand dollars, and one N Q controls four "
                                      "hundred thousand. One against one is not balanced."),
                     dict(rows=4, say="Four E S and three N Q both come to one point two million dollars. CME says you "
                                      "balance by notional value, the total dollar value, not by contract count."),
                     dict(rows=4, say="One more note. We couldn't confirm a CME listed E S against N Q spread with a "
                                      "margin credit, so treat it as two separate legs, and check with your broker."),
                 ]),
            dict(id="globex", chapter="How spreads trade", kind="cards", fixed=True,
                 heading="How spreads trade on CME Globex", segs=[
                     dict(say="You don't have to enter two separate orders. CME lists many spreads as their own "
                              "instruments, with their own order books.", show="Spreads have their own order books"),
                     dict(say="When your spread order fills, both legs fill together. That avoids legging risk: "
                              "filling one leg, then watching the other run away.",
                          show="Both legs fill together: no legging risk"),
                     dict(say="CME also uses implied pricing. The matching engine can build spread prices out of "
                              "orders in the single months, and single month prices out of spread orders.",
                          show="IMPLIED PRICING links the books"),
                     dict(say="CME describes that as automated arbitrage between the outright and spread order books. "
                              "It helps keep the prices consistent.", show="Keeps spread and outright prices in line"),
                     dict(say="And the spread tick can be smaller than the outright tick. Since November second, twenty "
                              "twenty six, a Z N calendar spread moves in eighths of a thirty second, about three "
                              "dollars ninety, while a Z N outright tick is fifteen dollars sixty two and a half.",
                          show="ZN: spread tick $3.90625 vs outright $15.625"),
                 ]),
            dict(id="margin", chapter="Margin and spreads", kind="cards", fixed=True,
                 heading="Why spreads need less margin", segs=[
                     dict(say="Why do spreads usually need less margin? Because the two legs tend to move together, so "
                              "losses on one leg are partly offset by gains on the other.",
                          show="The legs partly offset each other"),
                     dict(say="CME's margin system, called SPAN, recognises this. It gives spread charges for calendar "
                              "spreads and spread credits for inter-commodity spreads.",
                          show="CME SPAN: spread charges and spread credits"),
                     dict(say="So a recognised spread usually needs less margin than the two legs held separately. But "
                              "the rates change, and brokers can ask for more.",
                          show="Less margin than two legs. Rates change."),
                     dict(say="We won't quote any dollar amounts. Check CME and your broker for current margins before "
                              "you trade any spread.", show="Check CME and your broker for current margins"),
                     dict(say="And lower margin is not lower risk per dollar. It can tempt you to trade more contracts, "
                              "which brings the risk right back.", show="Lower margin can tempt you to oversize"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", fixed=True, heading="Common mistakes", segs=[
                dict(say="Let's go through the mistakes that hurt spread traders most.", show=None),
                dict(say="Thinking a spread is risk-free. It isn't. Both legs can move against you, and a spread can "
                         "widen sharply, especially near expiry or in a supply shock.",
                     show="Thinking spreads can't lose"),
                dict(say="Getting the sign wrong. Always write the spread as front minus back, and know which side "
                         "you're on before you click.", show="Getting the sign wrong"),
                dict(say="Unbalanced legs. One E S against one N Q is not a balanced trade. Balance the dollar value, "
                         "or the rate risk for Treasuries.", show="Unbalanced legs"),
                dict(say="Legging in by hand. Filling one leg and waiting for a better price on the other turns a "
                         "spread into an outright bet.", show="Legging in by hand"),
                dict(say="And forgetting expiry. The front leg expires first, so check the last trading day and roll "
                         "or close in time.", show="Forgetting the front leg expires first"),
            ]),
            dict(id="routine", chapter="A spread checklist", kind="flow", heading="Spread checklist",
                 nodes=[("Define", "Front minus back"), ("Why", "Reason it moves"), ("Balance", "Equal dollars or DV01"),
                        ("Risk", "Stop on the spread"), ("Practise", "Demo first")],
                 segs=[
                     dict(upto=0, say="Here's a simple checklist before any spread trade. First, write the spread down: "
                                      "which leg is long, which is short, and front minus back."),
                     dict(upto=1, say="Second, write down why the gap should change. Storage, a refinery margin, the "
                                      "yield curve, or one index beating another."),
                     dict(upto=2, say="Third, balance the legs, by dollar value for indexes and metals, or by the "
                                      "exchange's ratio for Treasuries."),
                     dict(upto=3, say="Fourth, set your risk on the spread itself. Decide where the spread proves you "
                                      "wrong, and size so that loss is small."),
                     dict(upto=4, say="And fifth, practise on a demo account first, and check margins and contract "
                                      "details with CME and your broker."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A calendar spread is...",
                          options=["Two months of one contract", "Two different markets", "One contract, one month"],
                          answer=0, tag="CALENDAR"),
                     dict(text="Bought at -1.50, the spread is now -0.90. The spread...",
                          options=["Lost 0.60", "Gained 0.60", "Didn't change"], answer=1, tag="EXAMPLE NUMBERS"),
                     dict(text="A spread usually needs less margin. So it is...",
                          options=["Risk-free", "Still risky", "Guaranteed to profit"], answer=1, tag="MARGIN"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. What is a calendar spread? A, two months of the same contract. "
                             "B, two different markets. Or C, one contract in one month.",
                          "The answer is A, two months of the same contract.",
                          "You buy one month and sell another month of the same contract. Two different markets would "
                          "be an inter-commodity spread.") +
                       _q(1, "Question two, example numbers. You bought a spread at minus one fifty. It's now minus "
                             "zero point nine zero. A, it lost sixty cents. B, it gained sixty cents. Or C, no change.",
                          "The answer is B. It gained sixty cents.",
                          "Minus zero point nine zero is higher than minus one fifty, by sixty cents. Bought spreads "
                          "gain when the spread goes up.") +
                       _q(2, "Question three. A spread usually needs less margin. So what is it? A, risk-free. B, still "
                             "risky. Or C, guaranteed to profit.",
                          "The answer is B. Still risky.",
                          "Both legs can move against you and the gap can widen sharply. Lower margin is not the same "
                          "as no risk.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A spread is buying one futures contract and selling another together. You trade the "
                         "difference.", show="Spread: trade the difference"),
                dict(say="Calendar spreads use two months of one contract, quoted front minus back.",
                     show="Calendar: two months, front minus back"),
                dict(say="Inter-commodity spreads use two related markets, and product spreads like the crack and the "
                         "crush measure a business margin.", show="Inter-commodity and product spreads"),
                dict(say="Balance the legs by dollar value or by the exchange's ratio, and trade listed spreads so "
                         "both legs fill together.", show="Balance the legs; trade them together"),
                dict(say="Spreads usually need less margin, but they are not risk-free. Check CME and your broker.",
                     show="Less margin, not risk-free"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next advanced futures lesson, we look at the gap between futures and the cash market: "
                         "Basis, Fair Value and Cash vs Futures.", show="Next: Basis, Fair Value and Cash vs Futures"),
                dict(say="This add-on lives in our Futures Trading playlist, next to the core futures lessons.",
                     show="Playlist: Futures Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you in the next lesson"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-141  (topic 580)
    "a141_basis_fair_value": dict(
        code="A-141", track="A", topics=[580], playlist=FUTURES, series=SERIES,
        title="Basis, Fair Value and Cash vs Futures",
        titles=["Basis and Fair Value Explained: Why Futures and Cash Prices Differ (Advanced Futures 2)",
                "Cash vs Futures: Basis, Cost of Carry and Fair Value for Beginners",
                "What Is Fair Value in Index Futures? Basis, Carry and Convergence Explained"],
        thumb=("BASIS &", "FAIR VALUE", "EXPLAINED"), thumb_tag="ADVANCED FUTURES 2",
        thumb_setup="sr_flip", panel_tag="FUTURES\nadvanced 2",
        level="Futures Trading - advanced lesson 2", seo_setup=None,
        extra_tags=["futures basis explained", "fair value futures", "cost of carry explained",
                    "cash vs futures price", "futures premium discount", "futures convergence expiry",
                    "s&p 500 fair value", "treasury basis cheapest to deliver", "es futures fair value"],
        hashtags=["#futurestrading", "#fairvalue", "#futures", "#learntotrade"],
        summary=("Advanced Futures lesson 2 from the ShinobiMaster Trading Academy. Learn what basis is and why "
                 "its sign depends on who is quoting it, how cost of carry and dividends set an index future's fair "
                 "value, why futures and cash converge at expiry, how to read a pre-market fair value quote, and "
                 "how basis works for Treasuries and commodities. Every price is an illustrative example. "
                 "Education, not financial advice."),
        objectives=["Cash, spot and futures prices",
                    "What basis is, and its two sign conventions",
                    "Cost of carry: interest minus dividends",
                    "Fair value, with a worked example",
                    "Convergence at expiry, and pre-market fair value",
                    "Treasury and commodity basis, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[_EQ_BASIS, _FAIRVALUE, _FV_FAQ, _UTF],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_RANGE, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Before the stock market opens, the news says futures are up twenty points. Then the "
                              "market opens, and stocks barely move. What happened?"),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Usually nothing went wrong. Futures and the cash market are simply priced differently, "
                              "and that gap has a name, a formula, and a predictable path."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the advanced futures add-on. Today: basis, fair value, and cash versus "
                              "futures."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, the cash price and the futures price, and the gap between them, called the basis.",
                     show="Cash, futures and the basis"),
                dict(say="Then why that gap exists: interest, dividends, and something called cost of carry.",
                     show="Cost of carry"),
                dict(say="Next, fair value, with a worked example you can check with a calculator.",
                     show="Fair value, worked out"),
                dict(say="Then why futures and cash meet at expiry, and how to read a pre-market fair value quote.",
                     show="Convergence and pre-market fair value"),
                dict(say="And finally Treasury and commodity basis, common mistakes, and a short quiz.",
                     show="Treasuries, commodities, mistakes, quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="A quick honest note. This is education, not financial advice.",
                     show="Education, not financial advice"),
                dict(say="All index levels, rates and prices here are illustrative examples, not today's numbers.",
                     show="All numbers are illustrative"),
                dict(say="Futures carry high risk, and losses can be larger than your deposit. Understanding fair "
                         "value won't remove that risk, but it will stop you misreading the market.",
                     show="Futures are high risk"),
                dict(say="We covered index futures, contract values and expiry in our Futures Trading playlist. Today "
                         "builds on that.", show="Builds on our Futures Trading playlist"),
            ]),
            dict(id="cash", chapter="Cash and futures prices", kind="compare",
                 heading="Two prices for one market",
                 cols=["", "Cash (spot) price", "Futures price"],
                 rows=[["What it is", "The price for now", "A price agreed today for later"],
                       ["Index example", "The S&P 500 index level", "The ES futures price"],
                       ["Grain example", "What a local buyer pays now", "The corn futures price"],
                       ["At expiry", "Where it ends", "Meets the cash price"]],
                 segs=[
                     dict(rows=0, say="Most markets with futures have two prices at the same time. Let's name them."),
                     dict(rows=1, say="The cash price, also called the spot price, is the price for buying the real "
                                      "thing right now. The futures price is a price agreed today for a date in the "
                                      "future."),
                     dict(rows=2, say="For stock indexes, the cash price is the index level itself, and the futures "
                                      "price is the E S or N Q contract on your screen."),
                     dict(rows=3, say="For grain, the cash price is what a local buyer pays a farmer today. The futures "
                                      "price is the exchange price for a later month."),
                     dict(rows=4, say="And at expiry, the two meet. We'll see exactly why in a few minutes."),
                 ]),
            dict(id="basis", chapter="What basis is", kind="cards", fixed=True, heading="Basis: and its sign", segs=[
                dict(say="The gap between the cash price and the futures price is called the basis.",
                     show="BASIS: the gap between cash and futures"),
                dict(say="In most futures teaching, basis means the cash price minus the futures price. That's the "
                         "convention we'll use in this lesson.", show="This lesson: BASIS = CASH minus FUTURES"),
                dict(say="But watch out. CME's own equity index pages quote it the other way round: the futures price "
                         "minus the spot index value.", show="CME equity pages: FUTURES minus SPOT"),
                dict(say="Same gap, opposite sign. So whenever you read a basis number, first check which way round "
                         "it was calculated.", show="Same gap, opposite sign. Always check."),
                dict(say="To keep it simple, we'll also say premium when futures are above cash, and discount when "
                         "futures are below cash. Those words don't depend on the sign.",
                     show="PREMIUM: futures above cash. DISCOUNT: below."),
            ]),
            dict(id="carry", chapter="Cost of carry", kind="cards", fixed=True, heading="Cost of carry (index)", segs=[
                dict(say="Why would an index future trade at a different price from the index? Think about two ways "
                         "to own the same exposure.", show="Two ways to own the same exposure"),
                dict(say="Way one: buy all the shares. You pay the full price now, so you lose interest on that money, "
                         "but you collect the dividends.", show="Buy shares: lose interest, get dividends"),
                dict(say="Way two: buy the future. You don't pay the full price now, so you keep earning interest, but "
                         "futures don't pay dividends.", show="Buy futures: keep interest, no dividends"),
                dict(say="So the futures price reflects the financing cost, meaning interest, minus the dividends. "
                         "That's called the cost of carry.", show="COST OF CARRY = interest minus dividends"),
                dict(say="If short-term rates are above the dividend yield, futures trade at a premium. If rates are "
                         "below the dividend yield, futures trade at a discount. CME calls that second case positive "
                         "carry.", show="Rates > dividends: premium. Else: discount."),
            ]),
            dict(id="fair", chapter="What fair value is", kind="cards", fixed=True, heading="Fair value (CME)", segs=[
                dict(say="CME defines fair value as the theoretical assumption of where a futures contract should be "
                         "priced, given the index level, dividends, days to expiration and interest rates.",
                     show="FAIR VALUE: where the future 'should' trade"),
                dict(say="CME's carry formula is: the index, plus days to expiration over three hundred sixty five, "
                         "times the interest rate, times the index.", show="Index + (days / 365) × rate × index"),
                dict(say="Here, the rate is a net carry rate: an interest rate minus the expected dividends.",
                     show="Rate = interest minus expected dividends"),
                dict(say="Fair value is a theory, not a price anyone must trade at. Real futures trade a little above "
                         "or below it all day.", show="A theory, not a forced price"),
                dict(say="CME has a fair value page on its website, and many financial news sites show a fair value "
                         "number before the stock market opens. Check a current source rather than working from old "
                         "numbers.", show="CME publishes a fair value page"),
            ]),
            dict(id="worked", chapter="Fair value, worked out", kind="flow", fixed=True,
                 heading="Fair value (example numbers)",
                 nodes=[("Index", "6,000"), ("Days left", "73 of 365"), ("Net carry", "2% a year"),
                        ("Carry", "+24 points"), ("Fair value", "6,024")],
                 segs=[
                     dict(upto=0, say="Let's work it out with made-up numbers. Say the index is at six thousand."),
                     dict(upto=1, say="The future expires in seventy three days. Seventy three divided by three hundred "
                                      "sixty five is zero point two, or one fifth of a year."),
                     dict(upto=2, say="Say the net carry rate, interest minus dividends, is two percent a year. "
                                      "Illustrative, not today's rate."),
                     dict(upto=3, say="Zero point two, times two percent, times six thousand, is twenty four points."),
                     dict(upto=4, say="So fair value is six thousand and twenty four. The future should trade about "
                                      "twenty four points above the index: a premium."),
                     dict(upto=4, note="Basis (cash minus futures) = -24.",
                          say="In our convention, cash minus futures, the basis is minus twenty four. On CME's equity "
                              "pages, the same gap would be written as plus twenty four."),
                 ]),
            dict(id="discount", chapter="When futures are cheaper", kind="cards", fixed=True,
                 heading="A discount (example numbers)", segs=[
                     dict(say="Now flip it. Say the dividend yield is higher than short-term interest rates, so the "
                              "net carry rate is minus one percent. Example numbers.",
                          show="Net carry rate: -1% (example)"),
                     dict(say="Same index of six thousand, same seventy three days. Zero point two, times one percent, "
                              "times six thousand, is twelve points.", show="0.2 × 1% × 6,000 = 12 points"),
                     dict(say="So fair value is five thousand nine hundred and eighty eight, twelve points below the "
                              "index. Futures trade at a discount.", show="Fair value 5,988: a discount"),
                     dict(say="Nothing is wrong with a future below the index. It just means dividends are worth more "
                              "than the interest you save.", show="A discount isn't a warning sign"),
                     dict(say="Premium or discount, the size of the gap depends on how much time is left before "
                              "expiry. Less time, less carry. And that brings us to convergence.",
                          show="Less time left = a smaller gap"),
                 ]),
            dict(id="converge", chapter="Convergence at expiry", kind="pattern",
                 path=[[0, 0.78], [6, 0.70], [9, 0.72], [15, 0.55], [18, 0.57], [24, 0.40], [27, 0.41], [32, 0.25]],
                 noise=0.008, style="line", fixed=True, heading="FUTURES PREMIUM (EXAMPLE)",
                 marks=[dict(kind="hline", y=0.78, label="+24 POINTS (73 DAYS)", color="accent", phase=1, x1=10),
                        dict(kind="hline", y=0.515, label="+12 (36.5 DAYS)", color="muted", phase=2, x0=12, x1=24),
                        dict(kind="hline", y=0.25, label="0 AT EXPIRY", color="target", phase=3, x0=20)],
                 segs=[
                     dict(upto=8, phase=1,
                          say="This illustrative line shows the premium, futures minus the index, over time. With "
                              "seventy three days left, our example premium is twenty four points."),
                     dict(upto=17, phase=2,
                          say="Halfway there, with thirty six and a half days left, the same formula gives twelve "
                              "points. Less time means less carry."),
                     dict(upto=33, phase=3,
                          say="At expiry there's no time left, so the carry is zero. Futures and cash meet. That's "
                              "called convergence."),
                     dict(upto=33, phase=3,
                          say="In real markets the line wiggles, because rates, dividends and trading change. But the "
                              "gap is pulled toward zero as expiry gets close."),
                 ]),
            dict(id="premarket", chapter="Pre-market fair value", kind="compare", fixed=True,
                 heading="Reading 'futures are up' (example)",
                 cols=["Step", "Example numbers"],
                 rows=[["Index closed yesterday at", "6,000"],
                       ["Fair value premium today", "+24 points"],
                       ["Futures now trade at", "6,054"],
                       ["Futures minus premium", "6,054 - 24 = 6,030"],
                       ["Implied index move", "+30, not +54"]],
                 segs=[
                     dict(rows=0, say="Here's why this matters every morning. Let's read a pre-market quote with "
                                      "example numbers."),
                     dict(rows=1, say="The index closed yesterday at six thousand."),
                     dict(rows=2, say="Today's fair value premium is twenty four points. That premium is there even if "
                                      "nothing happens at all."),
                     dict(rows=3, say="The future is trading at six thousand and fifty four, fifty four points above "
                                      "yesterday's close."),
                     dict(rows=4, say="Take away the premium: six thousand and fifty four minus twenty four is six "
                                      "thousand and thirty."),
                     dict(rows=5, say="So the market is pointing to an index open about thirty points higher, not fifty "
                                      "four. Many news sites quote futures against fair value for exactly this reason."),
                 ]),
            dict(id="tsy", chapter="Treasury basis", kind="flow", fixed=True,
                 heading="Treasury basis (example numbers)",
                 nodes=[("Cash bond", "98.00"), ("Futures", "112.00"), ("Factor", "0.8700"),
                        ("Adjusted", "97.44"), ("Basis", "0.56 points")],
                 segs=[
                     dict(upto=0, say="Treasury futures have their own basis formula. Say a Treasury note costs "
                                      "ninety eight points in the cash market. Example numbers only."),
                     dict(upto=1, say="The futures price is one hundred and twelve."),
                     dict(upto=2, say="Treasury futures can be settled with many different notes, so each one gets a "
                                      "conversion factor to make them comparable. Say this note's factor is zero point "
                                      "eight seven."),
                     dict(upto=3, say="One hundred and twelve, times zero point eight seven, is ninety seven point four "
                                      "four."),
                     dict(upto=4, say="CME's formula: basis equals the cash price minus the futures price times the "
                                      "conversion factor. Ninety eight minus ninety seven forty four is zero point five "
                                      "six points."),
                     dict(upto=4, say="The note with the lowest basis is usually the cheapest to deliver, and the "
                                      "futures price tracks it most closely. More on that in the Interest Rate Futures "
                                      "lesson."),
                 ]),
            dict(id="commod", chapter="Commodity basis", kind="cards", fixed=True, heading="Commodity basis", segs=[
                dict(say="In commodities, basis is local. A farmer in one town and a farmer in another can see a "
                         "different basis on the same day.", show="Commodity basis is LOCAL"),
                dict(say="Example numbers. A local buyer pays four dollars twenty a bushel for corn, and the futures "
                         "price is four fifty. Cash minus futures is minus thirty cents.",
                     show="4.20 - 4.50 = -0.30 (30 cents 'under')"),
                dict(say="Grain traders say that as thirty cents under the futures.", show="Said as '30 under'"),
                dict(say="Commodity basis reflects location, quality, storage and transport costs. It also ties into "
                         "contango and backwardation, which are covered in our Commodities series.",
                     show="Location, quality, storage, transport"),
                dict(say="A hedger who sells futures still carries basis risk: the risk that the local price and the "
                         "futures price don't move together.", show="BASIS RISK: cash and futures drift apart"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", fixed=True, heading="Common mistakes", segs=[
                dict(say="Here are the mistakes that trip people up with basis and fair value.", show=None),
                dict(say="Mixing up the sign. Cash minus futures and futures minus cash give opposite numbers. Check "
                         "which one you're reading.", show="Mixing up the sign"),
                dict(say="Reading futures up as the market up. Compare futures with fair value, not with yesterday's "
                         "close.", show="Ignoring fair value pre-market"),
                dict(say="Thinking a premium is a free profit. Moving money between cash and futures costs money and "
                         "takes size. Big firms do it, with tiny margins.", show="Thinking the gap is free money"),
                dict(say="Using an old fair value. It changes every day with rates, dividends and days left. Check a "
                         "current source.", show="Using yesterday's fair value"),
                dict(say="And comparing different contract months as if they had the same basis. A later month has "
                         "more carry.", show="Mixing contract months"),
            ]),
            dict(id="routine", chapter="A fair value routine", kind="flow", heading="Fair value routine",
                 nodes=[("Sign", "Pick a convention"), ("Inputs", "Rate, dividends, days"), ("Fair value", "Work it out"),
                        ("Compare", "Futures vs fair"), ("Read", "Implied open")],
                 segs=[
                     dict(upto=0, say="Here's a short routine. First, pick your sign convention and write it at the top "
                                      "of your notes."),
                     dict(upto=1, say="Second, know the inputs: the index level, interest rates, expected dividends, and "
                                      "days to expiry."),
                     dict(upto=2, say="Third, work out fair value, or take it from a trusted source such as CME's fair "
                                      "value page."),
                     dict(upto=3, say="Fourth, compare the live futures price with fair value, not with yesterday's "
                                      "close."),
                     dict(upto=4, say="And fifth, read the gap as the implied open. It's a guide, not a promise of where "
                                      "the market opens."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Index 6,000, 73 days, net carry 2% a year. Fair value is...",
                          options=["6,012", "6,024", "6,120"], answer=1, tag="EXAMPLE NUMBERS"),
                     dict(text="At expiry, the gap between futures and cash...",
                          options=["Doubles", "Goes to zero", "Stays the same"], answer=1, tag="CONVERGENCE"),
                     dict(text="Rates are below the dividend yield. Futures usually trade at...",
                          options=["A premium", "A discount", "Exactly the index"], answer=1, tag="CARRY"),
                 ],
                 segs=(_q(0, "Quiz time. Question one, example numbers. The index is six thousand, seventy three days "
                             "to expiry, and the net carry rate is two percent a year. What is fair value? A, six "
                             "thousand and twelve. B, six thousand and twenty four. Or C, six thousand one hundred and "
                             "twenty.",
                          "The answer is B, six thousand and twenty four.",
                          "Seventy three days is zero point two of a year. Zero point two times two percent times six "
                          "thousand is twenty four points.") +
                       _q(1, "Question two. At expiry, what happens to the gap between futures and cash? A, it doubles. "
                             "B, it goes to zero. Or C, it stays the same.",
                          "The answer is B. It goes to zero.",
                          "With no time left, there is no carry, so futures and cash converge.") +
                       _q(2, "Question three. Short-term rates are below the dividend yield. Futures usually trade at "
                             "what? A, a premium. B, a discount. Or C, exactly the index.",
                          "The answer is B, a discount.",
                          "Dividends are worth more than the interest saved, so the carry is negative and the future "
                          "sits below the index.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Basis is the gap between cash and futures. Here we used cash minus futures; CME's equity "
                         "pages use futures minus spot.", show="Basis: check the sign convention"),
                dict(say="For indexes, the cost of carry is interest minus dividends.",
                     show="Carry = interest minus dividends"),
                dict(say="Fair value is the index, plus days over three sixty five, times the net rate, times the "
                         "index.", show="Fair value = index + carry"),
                dict(say="The gap shrinks as expiry nears and is zero at expiry.", show="Convergence at expiry"),
                dict(say="Pre-market, compare futures with fair value, not with yesterday's close.",
                     show="Compare futures with fair value"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next advanced futures lesson, we look at what happens when markets move too far, too "
                         "fast: Price Limits, Circuit Breakers and Halts.",
                     show="Next: Price Limits, Circuit Breakers and Halts"),
                dict(say="This add-on lives in our Futures Trading playlist, next to the core futures lessons.",
                     show="Playlist: Futures Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you in the next lesson"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-142  (topic 581)
    "a142_price_limits_circuit_breakers": dict(
        code="A-142", track="A", topics=[581], playlist=FUTURES, series=SERIES,
        title="Price Limits, Circuit Breakers and Halts",
        titles=["Futures Price Limits and Circuit Breakers Explained: What Happens in a Crash (Advanced Futures 3)",
                "Circuit Breakers, Limit Down and Trading Halts: How Stock and Futures Markets Pause",
                "Limit Up, Limit Down: CME Price Limits, LULD and Market-Wide Halts for Beginners"],
        thumb=("LIMITS &", "CIRCUIT", "BREAKERS"), thumb_tag="ADVANCED FUTURES 3",
        thumb_setup="impulse", panel_tag="FUTURES\nadvanced 3",
        level="Futures Trading - advanced lesson 3", seo_setup=None,
        extra_tags=["futures price limits", "circuit breakers explained", "limit down futures",
                    "market wide circuit breaker", "luld explained", "trading halt explained",
                    "cme price limits", "velocity logic cme", "es futures limit down"],
        hashtags=["#futurestrading", "#circuitbreakers", "#futures", "#learntotrade"],
        summary=("Advanced Futures lesson 3 from the ShinobiMaster Trading Academy. Learn how stock market "
                 "circuit breakers work at 7%, 13% and 20%, what limit up limit down does for single stocks, how "
                 "CME equity index futures limits work in the day session and overnight, what dynamic circuit "
                 "breakers, velocity logic and price banding do, and how grain and livestock limits are reset. "
                 "Rules as of December 2026; check CME's Price Limits page. Education, not financial advice."),
        objectives=["Why markets have limits and halts",
                    "Stock market circuit breakers: 7%, 13%, 20%",
                    "LULD pauses for single stocks",
                    "CME equity index futures limits, day and night",
                    "Other products: energy, metals, grains, cattle",
                    "Globex protections, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[_INVESTOR_CB, _NYSE_MWCB, _CME_LIMITS, _CME_CB, _SER8661, _CBOT_10],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_RANGE, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Imagine the market is falling fast, and suddenly your platform stops filling orders. "
                              "Prices freeze. Nothing you click does anything."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="That's not your platform breaking. Markets have built-in brakes, called price limits and "
                              "circuit breakers. If you trade futures, you need to know where they are before you need "
                              "them."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the advanced futures add-on. Today: price limits, circuit breakers, and "
                              "trading halts."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, the stock market's circuit breakers, which pause the whole market.",
                     show="Stock market circuit breakers"),
                dict(say="Then the pauses for single stocks, called limit up limit down.",
                     show="LULD pauses for single stocks"),
                dict(say="Next, the CME price limits on stock index futures, in the day session and overnight.",
                     show="CME index futures limits"),
                dict(say="Then limits on other futures, like energy, metals, grains and cattle.",
                     show="Energy, metals, grains and cattle"),
                dict(say="And finally the exchange's fast-market protections, common mistakes, and a quiz.",
                     show="Globex protections, mistakes and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", fixed=True, heading="Before we start", segs=[
                dict(say="This is education, not financial advice. Futures carry high risk, and losses can be larger "
                         "than your deposit.", show="Education, not financial advice"),
                dict(say="These rules can change. Everything in this lesson is as of December twenty twenty six. Check "
                         "CME's Price Limits page for current levels.", show="Rules as of Dec 2026: check CME"),
                dict(say="Price limits and circuit-breaker levels are recalculated daily, and some limits are reset "
                         "every six months.", show="Limits are recalculated daily"),
                dict(say="And one key point: a limit doesn't protect your account. It can stop you getting out. Your "
                         "stop loss may not fill while the market is paused or locked.",
                     show="A limit can stop you getting OUT"),
            ]),
            dict(id="mwcb", chapter="Stock market breakers", kind="compare", fixed=True,
                 heading="Market-wide circuit breakers",
                 cols=["Level", "S&P 500 fall", "What happens"],
                 rows=[["Level 1", "7%", "15-minute halt (before 3:25 pm ET)"],
                       ["Level 2", "13%", "15-minute halt (before 3:25 pm ET)"],
                       ["Level 3", "20%", "Closed for the rest of the day"]],
                 segs=[
                     dict(rows=0, say="Let's start with the stock market. Why have brakes at all? In a panic, prices can "
                                      "fall faster than anyone can think. A short pause gives everyone time to catch "
                                      "up."),
                     dict(rows=0, say="Market-wide circuit breakers are set by stock market rules, and they're triggered "
                                      "by a fall in the S&P 500 compared with the previous day's close."),
                     dict(rows=1, say="Level one is a seven percent fall. Before three twenty five p.m. Eastern, trading "
                                      "in all stocks halts for fifteen minutes."),
                     dict(rows=2, say="Level two is a thirteen percent fall. Again, before three twenty five p.m. "
                                      "Eastern, a fifteen minute halt."),
                     dict(rows=3, say="Level three is a twenty percent fall, at any time of day. Trading stops for the "
                                      "rest of the day."),
                     dict(rows=3, say="Two timing rules matter. If Level one or Level two is hit at or after three "
                                      "twenty five p.m. Eastern, there's no halt. And Levels one and two can each "
                                      "trigger only once a day."),
                     dict(rows=3, say="In plain words: a seven or thirteen percent drop in the S&P 500 before three "
                                      "twenty five p.m. Eastern halts trading for fifteen minutes. A twenty percent drop "
                                      "closes it for the day."),
                 ]),
            dict(id="luld", chapter="LULD: single stocks", kind="cards", fixed=True,
                 heading="Limit Up Limit Down (single stocks)", segs=[
                     dict(say="Single stocks have their own brakes, called limit up limit down, or L U L D.",
                          show="LULD: brakes for single stocks"),
                     dict(say="Trades can't print outside a band around the stock's average price over the previous "
                              "five minutes.", show="A band around the last 5 minutes' average"),
                     dict(say="If the price sits at the edge of the band for fifteen seconds, the stock pauses for five "
                              "minutes.", show="At the band for 15 seconds: 5-minute pause"),
                     dict(say="The bands are five, ten or twenty percent, or smaller dollar bands for very cheap stocks, "
                              "depending on the price and tier. They double in the last twenty five minutes for the main "
                              "tier.", show="Bands 5%, 10%, 20%; doubled near the close"),
                     dict(say="L U L D applies from nine thirty a.m. to four p.m. Eastern. It's why one stock can pause "
                              "while the rest of the market keeps trading.", show="9:30 am - 4:00 pm ET"),
                 ]),
            dict(id="cmeday", chapter="Index futures limits", kind="compare", fixed=True,
                 heading="CME equity index futures (Dec 2026)",
                 cols=["Time (ET)", "Limits"],
                 rows=[["9:30 am - 3:25 pm", "7%, 13%, 20% DOWN limits"],
                       ["3:25 pm - 4:00 pm", "Only the 20% down limit"],
                       ["Overnight 6:00 pm - 9:30 am", "7% up AND down"],
                       ["4:00 pm - 5:00 pm", "7% up and down"],
                       ["Reference price", "Prior day's fixing price"]],
                 segs=[
                     dict(rows=0, say="Now futures. These rules cover CME stock index futures like E S, M E S, N Q, "
                                      "M N Q, Y M and R T Y, as of December twenty twenty six."),
                     dict(rows=1, say="During the U S day session, from nine thirty a.m. to three twenty five p.m. "
                                      "Eastern, there are three down limits: seven, thirteen and twenty percent."),
                     dict(rows=2, say="From three twenty five to four p.m. Eastern, only the twenty percent limit "
                                      "applies."),
                     dict(rows=3, say="Overnight, from six p.m. to nine thirty a.m. Eastern, there's a seven percent "
                                      "limit, both up and down."),
                     dict(rows=4, say="The same seven percent up and down limit applies from four to five p.m. Eastern, "
                                      "and it never goes past the twenty percent level."),
                     dict(rows=5, say="All of these are measured from a reference price: the fixing price, the volume "
                                      "weighted average price in the thirty seconds up to three p.m. Central, four p.m. "
                                      "Eastern, the day before."),
                 ]),
            dict(id="levels", chapter="The levels, worked out", kind="compare", fixed=True,
                 heading="Limit levels (example numbers)",
                 cols=["Limit", "Sum", "Example level"],
                 rows=[["Reference price", "Prior day's fixing", "6,000.00"],
                       ["7% down", "6,000 x 0.93", "5,580.00"],
                       ["13% down", "6,000 x 0.87", "5,220.00"],
                       ["20% down", "6,000 x 0.80", "4,800.00"],
                       ["7% up (overnight)", "6,000 x 1.07", "6,420.00"]],
                 segs=[
                     dict(rows=0, say="Let's turn those percentages into levels with example numbers. These are "
                                      "illustrative, not today's levels."),
                     dict(rows=1, say="Say yesterday's fixing price was six thousand."),
                     dict(rows=2, say="Seven percent down is six thousand times zero point nine three: five thousand "
                                      "five hundred and eighty."),
                     dict(rows=3, say="Thirteen percent down is five thousand two hundred and twenty."),
                     dict(rows=4, say="Twenty percent down is four thousand eight hundred."),
                     dict(rows=5, say="And overnight, seven percent up would be six thousand four hundred and twenty. "
                                      "CME publishes the real levels every day, so you never need to guess."),
                 ]),
            dict(id="atlimit", chapter="Trading at the limit", kind="pattern",
                 path=[[0, 0.80], [4, 0.84], [7, 0.76], [10, 0.70], [12, 0.73], [16, 0.52], [18, 0.56], [22, 0.30],
                       [24, 0.33], [26, 0.30], [30, 0.31]],
                 noise=0.01, fixed=True, heading="AN OVERNIGHT DROP (EXAMPLE)",
                 marks=[dict(kind="hline", y=0.80, label="REFERENCE 6,000", color="muted", phase=1),
                        dict(kind="hline", y=0.30, label="7% LIMIT 5,580", color="stop", phase=2),
                        dict(kind="text", x=15, y=0.20, text="TRADING AT THE LIMIT, NOT THROUGH IT", color="text",
                             phase=3)],
                 segs=[
                     dict(upto=8, phase=1,
                          say="Here's an illustrative overnight session, starting near our example reference price of "
                              "six thousand."),
                     dict(upto=8, phase=2,
                          say="The overnight seven percent limit sits at five thousand five hundred and eighty."),
                     dict(upto=23, phase=2,
                          say="Bad news hits, and the market sells off hard, all the way down to the limit."),
                     dict(upto=31, phase=3,
                          say="Here's the key point. Hitting the limit does not halt futures. They can keep trading at "
                              "the limit, or above it, but not through it."),
                     dict(upto=31, phase=3,
                          say="If you're long and want out, there may be no buyers at the limit price. Sell orders queue "
                              "up, and your stop may not fill until the limit lifts or the next session opens."),
                 ]),
            dict(id="dcb", chapter="Overnight speed bumps", kind="cards", fixed=True,
                 heading="Dynamic circuit breakers", segs=[
                     dict(say="Overnight, there's also a speed bump called a dynamic circuit breaker, set at three and a "
                              "half percent.", show="Overnight dynamic circuit breaker: 3.5%"),
                     dict(say="If an index future moves more than three and a half percent, up or down, within an hour, "
                              "trading pauses for two minutes.", show="More than 3.5% within an hour: 2-minute pause"),
                     dict(say="With our example price of six thousand, three and a half percent is two hundred and ten "
                              "points.", show="Example: 3.5% of 6,000 = 210 points"),
                     dict(say="These overnight rules took effect in October twenty twenty, when CME moved from a five "
                              "percent limit to today's seven percent. Some older CME pages still show five percent, so "
                              "check the current Price Limits page.", show="7% since Oct 2020 (not the old 5%)"),
                 ]),
            dict(id="halt", chapter="When stocks halt", kind="flow", fixed=True, heading="A Level 1 halt, step by step",
                 nodes=[("S&P 500", "Falls 7%"), ("Stocks", "Halt 15 min"), ("Futures", "Halt too"),
                        ("Reopen", "After 10 min"), ("Next limit", "13%, 20%")],
                 segs=[
                     dict(upto=0, say="What happens to futures when the stock market hits a circuit breaker? Let's walk "
                                      "through a Level one event during the day."),
                     dict(upto=1, say="The S&P 500 falls seven percent before three twenty five p.m. Eastern. The stock "
                                      "market halts for at least fifteen minutes."),
                     dict(upto=2, say="Index futures halt too. In fact, futures only halt when the stock market halts. "
                                      "Futures touching seven percent on their own does not halt them."),
                     dict(upto=3, say="CME equity futures reopen after ten minutes, and the next limit level, thirteen "
                                      "percent, now applies."),
                     dict(upto=4, say="If the fall reaches thirteen percent, the same thing happens again. At twenty "
                                      "percent, both markets are closed for the rest of the day."),
                 ]),
            dict(id="others", chapter="Other futures limits", kind="compare", fixed=True,
                 heading="Other CME products (Dec 2026)",
                 cols=["Products", "How the brakes work"],
                 rows=[["Energy, metals, crypto", "10% in 60 minutes: 2-minute halt"],
                       ["Interest rates", "Same idea, product-specific values"],
                       ["Grains (corn, soy, wheat)", "Hard daily limits, reset every 6 months"],
                       ["Live and feeder cattle", "Limits reset in June and December"]],
                 segs=[
                     dict(rows=0, say="Other futures have their own rules. Here's a quick map, as of December twenty "
                                      "twenty six."),
                     dict(rows=1, say="Energy, metals and crypto use dynamic circuit breakers over a rolling sixty "
                                      "minute window. A ten percent move brings a two minute halt."),
                     dict(rows=2, say="Interest rate futures use the same idea, with values set for each product."),
                     dict(rows=3, say="Grains have hard daily limits. Corn, wheat and soybeans can't trade beyond them "
                                      "for the day, and the limits are reset every six months."),
                     dict(rows=4, say="Live and feeder cattle limits are now reset twice a year, in June and December, "
                                      "after a CME change in November twenty twenty six."),
                 ]),
            dict(id="corn", chapter="Corn limits, worked out", kind="flow", fixed=True,
                 heading="Corn's limit (example numbers)",
                 nodes=[("Average", "$4.30 a bushel"), ("7%", "$0.301"), ("Round", "$0.30"), ("Expanded", "x 1.5"),
                        ("New limit", "$0.45")],
                 segs=[
                     dict(upto=0, say="Corn's limit has a formula in CBOT's rulebook. It's reset on the first trading "
                                      "day of May and November. Say the average settlement price of the reference "
                                      "contract, over forty five days, was four dollars thirty. Example numbers."),
                     dict(upto=1, say="The limit is seven percent of that average. Seven percent of four thirty is about "
                                      "thirty point one cents."),
                     dict(upto=2, say="It's rounded to the nearest five cents, so thirty cents a bushel, with a minimum "
                                      "of twenty cents."),
                     dict(upto=3, say="If the market settles at the limit, the next day's limit can be expanded to one "
                                      "and a half times."),
                     dict(upto=4, say="One and a half times thirty cents is forty five cents. Check CME's Price Limits "
                                      "page for the real current numbers."),
                 ]),
            dict(id="globex", chapter="Fast-market protections", kind="compare",
                 heading="CME Globex protections",
                 cols=["Protection", "What it does"],
                 rows=[["Velocity logic", "Pauses a too-fast move for seconds"],
                       ["Price banding", "Rejects orders priced too far away"],
                       ["Stop logic", "Pauses instead of firing stop after stop"]],
                 segs=[
                     dict(rows=0, say="On top of limits, CME's Globex system has protections against moves that go too "
                                      "far, too fast."),
                     dict(rows=1, say="Velocity logic watches for very fast moves. If triggered, the market pauses for "
                                      "a few seconds. You can enter, change or cancel orders, but nothing matches until "
                                      "it reopens."),
                     dict(rows=2, say="Price banding rejects orders priced too far from the last price. That's why a "
                                      "badly mistyped limit order can bounce straight back."),
                     dict(rows=3, say="Stop logic, added in two thousand and three, stops a chain of stop orders from "
                                      "causing a wild move. The market pauses briefly instead of firing stop after "
                                      "stop."),
                     dict(rows=3, say="CME doesn't publish one simple number for these, and they vary by product. Just "
                                      "know they exist, and that your order can be paused or rejected."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", fixed=True, heading="Common mistakes", segs=[
                dict(say="Here are the mistakes traders make around limits and halts.", show=None),
                dict(say="Thinking a limit is a safety net. It can lock you into a losing trade with no way out.",
                     show="Thinking limits protect you"),
                dict(say="Trusting your stop in a locked market. A stop can't fill if nobody trades, and it can fill "
                         "far away when trading restarts.", show="Trusting stops in a locked market"),
                dict(say="Using old numbers. The overnight equity limit is seven percent, not the old five, and grain "
                         "limits change every six months.", show="Using out-of-date limits"),
                dict(say="Forgetting the reference price. Limits come from the prior day's fixing price, not from "
                         "today's open.", show="Using the wrong reference price"),
                dict(say="And oversizing. If one limit move would wipe out your account, the position is far too big.",
                     show="A limit move you can't survive"),
            ]),
            dict(id="routine", chapter="A limits routine", kind="flow", heading="Before-the-session check",
                 nodes=[("Check", "CME limits page"), ("Note", "Today's levels"), ("Size", "Survive a limit"),
                        ("Plan", "If halted"), ("Calendar", "Big news days")],
                 segs=[
                     dict(upto=0, say="Here's a short routine before each session. First, open CME's Price Limits page "
                                      "for your contract."),
                     dict(upto=1, say="Second, note today's limit levels on your chart, so you know where the brakes "
                                      "are."),
                     dict(upto=2, say="Third, check your size. Could your account survive a move all the way to the "
                                      "first limit?"),
                     dict(upto=3, say="Fourth, decide in advance what you'll do if the market halts or locks. Don't "
                                      "make that plan in a panic."),
                     dict(upto=4, say="And fifth, check the calendar for big news days, when fast moves are more "
                                      "likely."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The S&P 500 falls 20%. The stock market...",
                          options=["Halts 15 minutes", "Closes for the day", "Keeps trading"], answer=1,
                          tag="LEVEL 3"),
                     dict(text="As of Dec 2026, the overnight limit on CME index futures is...",
                          options=["5%", "7%", "20%"], answer=1, tag="OVERNIGHT"),
                     dict(text="Index futures hit the 7% limit overnight. They...",
                          options=["Halt for the day", "Trade at or above it", "Trade through it"], answer=1,
                          tag="AT THE LIMIT"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The S&P 500 falls twenty percent. What does the stock market do? "
                             "A, halts for fifteen minutes. B, closes for the rest of the day. Or C, keeps trading.",
                          "The answer is B. It closes for the rest of the day.",
                          "Level three, a twenty percent fall, stops trading for the rest of the day, at any time.") +
                       _q(1, "Question two. As of December twenty twenty six, what is the overnight limit on CME stock "
                             "index futures? A, five percent. B, seven percent. Or C, twenty percent.",
                          "The answer is B, seven percent.",
                          "It changed from five to seven percent in October twenty twenty. Some old pages still say "
                          "five, so check the current Price Limits page.") +
                       _q(2, "Question three. Index futures hit the seven percent limit overnight. What happens? A, they "
                             "halt for the day. B, they trade at or above the limit. Or C, they trade through it.",
                          "The answer is B. They can trade at or above the limit.",
                          "Futures don't halt just for touching the limit. They can trade at the limit, but not through "
                          "it.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Stock market breakers: seven and thirteen percent before three twenty five p.m. Eastern mean "
                         "a fifteen minute halt; twenty percent closes the day.", show="Stocks: 7% / 13% halt, 20% close"),
                dict(say="L U L D pauses single stocks for five minutes when they sit at their band.",
                     show="LULD: 5-minute single-stock pauses"),
                dict(say="CME index futures: seven, thirteen and twenty percent down in the day session, seven percent "
                         "up and down overnight, plus a three and a half percent speed bump.",
                     show="Futures: 7/13/20% day, 7% overnight"),
                dict(say="Grains have hard limits reset every six months, and cattle limits reset in June and December.",
                     show="Grains and cattle: reset limits"),
                dict(say="A limit can trap you, so size to survive one. Check CME's Price Limits page.",
                     show="Size to survive a limit move"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next advanced futures lesson, we look at the order types that matter when markets move "
                         "fast: Advanced Futures Orders and Execution.",
                     show="Next: Advanced Futures Orders and Execution"),
                dict(say="This add-on lives in our Futures Trading playlist, next to the core futures lessons.",
                     show="Playlist: Futures Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you in the next lesson"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-143  (topic 582)
    "a143_advanced_futures_orders": dict(
        code="A-143", track="A", topics=[582], playlist=FUTURES, series=SERIES,
        title="Advanced Futures Orders and Execution",
        titles=["Advanced Futures Orders: Stop-Limit, Protection, Iceberg, FAK and FOK (Advanced Futures 4)",
                "How Futures Orders Really Work on CME Globex: Native vs Broker-Side Orders",
                "Futures Order Types Explained: Market-Limit, Stop With Protection, OCO and Brackets"],
        thumb=("FUTURES", "ORDER TYPES", "EXPLAINED"), thumb_tag="ADVANCED FUTURES 4",
        thumb_setup="breakout_retest", panel_tag="FUTURES\nadvanced 4",
        level="Futures Trading - advanced lesson 4", seo_setup=None,
        extra_tags=["futures order types", "cme globex order types", "stop with protection",
                    "market with protection order", "stop limit vs stop market futures", "iceberg order futures",
                    "fill and kill fill or kill", "oco bracket orders futures", "trailing stop futures"],
        hashtags=["#futurestrading", "#ordertypes", "#futures", "#learntotrade"],
        summary=("Advanced Futures lesson 4 from the ShinobiMaster Trading Academy. Learn which order types are "
                 "native on CME Globex (limit, market-limit, market with protection, stop-limit, stop with "
                 "protection, iceberg display quantity, and the Day, GTC, GTD, FAK and FOK qualifiers) and which "
                 "are usually run by your broker or platform (market-if-touched, trailing stops, OCO and "
                 "brackets), why that matters in fast markets, and how to choose. Every price is an illustrative "
                 "example. Education, not financial advice."),
        objectives=["Native exchange orders vs broker-side orders",
                    "Why there's no plain 'market' order on Globex",
                    "Stop-limit vs stop with protection, worked out",
                    "Time-in-force: Day, GTC, GTD, FAK, FOK",
                    "Iceberg orders and broker-side orders",
                    "Mistakes, a routine and a quiz"],
        facts_checked="2026-12-06",
        sources=[_ILINK_TYPES, _ILINK_QUAL, _ORDER_EDU, _CME_CB],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_RANGE, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="You click market on your platform. But the exchange never actually receives a plain "
                              "market order. So what did you really send?"),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="And that trailing stop you set: is it sitting at the exchange, or on your broker's "
                              "computer? In a fast market, the answer decides how your order behaves."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the advanced futures add-on. Today: advanced futures orders, and how they "
                              "really get executed."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, the difference between orders the exchange runs itself, and orders your broker runs "
                         "for you.", show="Native orders vs broker-side orders"),
                dict(say="Then what really happens to a market order on CME Globex.",
                     show="What happens to a 'market' order"),
                dict(say="Next, stop-limit against stop with protection, with worked example numbers.",
                     show="Stop-limit vs stop with protection"),
                dict(say="Then time-in-force: how long an order lives, and iceberg orders.",
                     show="Time-in-force and iceberg orders"),
                dict(say="And finally broker-side orders like O C O and brackets, mistakes, and a quiz.",
                     show="Brackets and OCO, mistakes and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This is education, not financial advice. Futures carry high risk, and losses can be larger "
                         "than your deposit.", show="Education, not financial advice"),
                dict(say="Every price in this lesson is an illustrative example, not today's price.",
                     show="Prices are illustrative"),
                dict(say="Order types and their settings differ between brokers and platforms. Always check how your "
                         "broker handles each one.", show="Check how your broker handles each order"),
                dict(say="We covered the basics, market, limit, stop and bracket orders, in our Start Here lessons. "
                         "Today goes one level deeper, into how futures orders are executed.",
                     show="Basics: see our Start Here lessons"),
            ]),
            dict(id="native", chapter="Native vs broker-side", kind="compare", fixed=True,
                 heading="Who holds your order?",
                 cols=["", "Native on CME Globex", "Broker or platform side"],
                 rows=[["Who holds it", "The exchange's order book", "Your broker's server or platform"],
                       ["Examples", "Limit, market-limit, stop-limit", "Market-if-touched, trailing stop"],
                       ["Also", "Stop with protection, iceberg", "OCO, brackets"],
                       ["In an outage", "Still at the exchange", "May not trigger as expected"]],
                 segs=[
                     dict(rows=0, say="Here's the first big idea. Some orders are native, meaning CME Globex itself "
                                      "understands them and holds them. Others are simulated by your broker or platform."),
                     dict(rows=1, say="A native order sits in the exchange's own order book. A broker-side order sits "
                                      "on your broker's server, or even on your own computer, waiting for a condition."),
                     dict(rows=2, say="Native examples include limit orders, market-limit orders and stop-limit orders. "
                                      "Market-if-touched and trailing stops are usually broker-side."),
                     dict(rows=3, say="Stop with protection and iceberg orders are native too. O C O and bracket orders "
                                      "are usually run by the broker."),
                     dict(rows=4, say="When the broker-side condition is met, the broker sends a native order to the "
                                      "exchange. So in outages, gaps and fast markets, they can behave differently."),
                 ]),
            dict(id="nomarket", chapter="No plain market order", kind="cards", fixed=True,
                 heading="What happens to 'market'", segs=[
                     dict(say="Here's something many traders never learn. There's no plain, unprotected market order on "
                              "CME Globex.", show="No plain 'market' order on Globex"),
                     dict(say="When you click market, your platform sends it to CME as either a market with protection "
                              "order, or a market-limit order.", show="It arrives as PROTECTED or MARKET-LIMIT"),
                     dict(say="A market-limit order fills at the best price available. Anything left unfilled becomes a "
                              "limit order at that price. If there's nobody on the other side, it's rejected.",
                          show="MARKET-LIMIT: fills at the best price, rest = limit"),
                     dict(say="A market with protection order fills only within a protected range. CME adds protection "
                              "points to the best offer for buys, or takes them away from the best bid for sells.",
                          show="PROTECTION: fills only within a set range"),
                     dict(say="CME sets the protection points for each product, so check your broker for how market "
                              "orders are sent.", show="Protection points: set by CME per product"),
                 ]),
            dict(id="protect", chapter="Protection, worked out", kind="flow", fixed=True,
                 heading="Market with protection (example)",
                 nodes=[("You buy", "10 contracts"), ("Best offer", "6,000.00"), ("Range", "+3.00 points"),
                        ("Max fill", "6,003.00"), ("Rest", "Waits at 6,003.00")],
                 segs=[
                     dict(upto=0, say="Let's see protection with example numbers. You send a buy market order for ten "
                                      "contracts."),
                     dict(upto=1, say="The best offer is six thousand point zero zero. Illustrative price."),
                     dict(upto=2, say="Say the protection for this example is three points. That's a made-up number; "
                                      "the real value is set by CME for each product."),
                     dict(upto=3, say="Your order can fill at any price up to six thousand and three. It won't chase "
                                      "beyond that."),
                     dict(upto=4, say="If only some contracts fill inside that range, the rest waits as a limit order "
                                      "at six thousand and three."),
                     dict(upto=4, say="That's protection working for you. In a thin, fast market, it stops a market "
                                      "order from filling miles away from where you clicked."),
                 ]),
            dict(id="stops", chapter="Two kinds of stop", kind="compare", fixed=True,
                 heading="Native stop orders on Globex",
                 cols=["", "Stop-limit", "Stop with protection"],
                 rows=[["Triggered by", "A trade at the stop price", "A trade at or through the stop"],
                       ["Then becomes", "A limit order at your limit", "A market order, within a range"],
                       ["In a fast market", "May NOT fill at all", "Fills only within protection"],
                       ["Main risk", "You stay in a losing trade", "Partial fill if price jumps"]],
                 segs=[
                     dict(rows=0, say="Now stops. On Globex there are two native stop orders. We met stop-market and "
                                      "stop-limit in our Start Here lessons; here's how CME actually runs them."),
                     dict(rows=1, say="Both are triggered by a trade at your stop price. The stop with protection also "
                                      "triggers on a trade through the stop."),
                     dict(rows=2, say="A stop-limit then becomes a limit order at your limit price. A stop with "
                                      "protection executes like a market order, but only within its protection range."),
                     dict(rows=3, say="So in a fast market, a stop-limit may not fill at all. A stop with protection "
                                      "fills only within its protection range."),
                     dict(rows=4, say="The stop-limit's main risk is that you stay in a losing trade. The stop with "
                                      "protection's risk is a partial fill if price jumps past the range."),
                 ]),
            dict(id="gap", chapter="A stop-limit gapped", kind="pattern",
                 path=[[0, 0.64], [4, 0.72], [7, 0.64], [10, 0.73], [13, 0.67], [14, 0.36, "gap"], [17, 0.30],
                       [20, 0.38], [24, 0.28]],
                 noise=0.01, fixed=True, heading="A GAP THROUGH A STOP-LIMIT (EXAMPLE)",
                 marks=[dict(kind="hline", y=0.56, label="SELL STOP 5,990", color="stop", phase=1),
                        dict(kind="hline", y=0.52, label="LIMIT 5,989", color="muted", phase=1, dashed=True),
                        dict(kind="arrow", at=14, where="low", text="OPENS AT 5,985: NO FILL", dx=-7, dy=0.08,
                             color="stop", phase=2)],
                 segs=[
                     dict(upto=13, phase=1,
                          say="Here's an illustrative E S chart. You're long, with a sell stop-limit: stop at five "
                              "thousand nine hundred and ninety, limit at five thousand nine hundred and eighty nine."),
                     dict(upto=15, phase=2,
                          say="Bad news. The market gaps straight down and opens at five thousand nine hundred and "
                              "eighty five, below both your stop and your limit."),
                     dict(upto=25, phase=2,
                          say="Your stop triggers, but your limit says sell no lower than five nine eight nine. Nobody "
                              "is buying up there, so nothing fills. You're still long."),
                     dict(upto=25, phase=2,
                          say="At this point you're already five points past your stop, two hundred and fifty dollars "
                              "per E S contract at fifty dollars a point, and the loss can keep growing."),
                 ]),
            dict(id="swp", chapter="Stop with protection", kind="flow", fixed=True,
                 heading="Stop with protection (example)",
                 nodes=[("Sell stop", "5,990.00"), ("Range", "2.00 points"), ("Lowest fill", "5,988.00"),
                        ("Calm", "Fills near 5,990"), ("Fast", "May part-fill")],
                 segs=[
                     dict(upto=0, say="Same position, but now with a stop with protection. CME's own example uses a "
                                      "sell stop at eight with two protection points, which can sell as low as six. "
                                      "Let's do the same with our example price."),
                     dict(upto=1, say="Sell stop at five thousand nine hundred and ninety, with two points of "
                                      "protection."),
                     dict(upto=2, say="So once it triggers, it can sell as low as five thousand nine hundred and eighty "
                                      "eight, but no lower."),
                     dict(upto=3, say="In a normal market, it fills at or near your stop, a lot like a stop-market order."),
                     dict(upto=4, say="In a gap or a very fast market, it fills only within its protection range. Any "
                                      "contracts that can't fill inside the range are not sold below it. So you could "
                                      "still be partly in the trade."),
                     dict(upto=4, say="No stop order can promise a fill at your price. Every stop is a trade-off "
                                      "between getting out, and the price you get out at."),
                 ]),
            dict(id="tif", chapter="Time-in-force", kind="compare", fixed=True,
                 heading="How long an order lives (native)",
                 cols=["Qualifier", "What it means"],
                 rows=[["Day", "Expires at the end of the trading day"],
                       ["GTC", "Good till cancelled"],
                       ["GTD", "Good till a date you choose"],
                       ["FAK", "Fill what you can now, cancel the rest"],
                       ["FOK", "Fill all of it now, or none of it"]],
                 segs=[
                     dict(rows=0, say="Every order also has a time-in-force: a rule for how long it lives. CME Globex "
                                      "supports these natively."),
                     dict(rows=1, say="Day is the default. The order expires at the end of the trading day."),
                     dict(rows=2, say="G T C means good till cancelled. It stays until it fills or you cancel it, so "
                                      "don't forget about it."),
                     dict(rows=3, say="G T D means good till date. It lives until a date you choose."),
                     dict(rows=4, say="F A K means fill and kill. Fill whatever you can right now, and cancel the rest. "
                                      "Other markets call this immediate or cancel, I O C."),
                     dict(rows=5, say="F O K means fill or kill. Fill the whole order right now, or nothing at all. "
                                      "F A K and F O K only work while the market is open."),
                 ]),
            dict(id="fakfok", chapter="FAK and FOK, worked out", kind="cards", fixed=True,
                 heading="FAK vs FOK (example numbers)", segs=[
                     dict(say="Example numbers. You want to buy ten contracts at your limit price, but only six are "
                              "offered at that price right now.", show="Want 10. Only 6 offered at your price."),
                     dict(say="With fill and kill, you get the six, and the other four are cancelled straight away. "
                              "Ten minus six is four.", show="FAK: 6 filled, 4 cancelled"),
                     dict(say="With fill or kill, you get none. The whole order needed to fill at once, and it couldn't.",
                          show="FOK: 0 filled, all cancelled"),
                     dict(say="Neither one rests in the book. They're useful when you don't want an order left behind "
                              "that could fill later, when you're no longer watching.",
                          show="Neither one waits in the book"),
                 ]),
            dict(id="iceberg", chapter="Iceberg orders", kind="cards", fixed=True, heading="Iceberg orders", segs=[
                dict(say="An iceberg order, called display quantity on CME, is native on Globex. Only part of your "
                         "order is shown to the market.", show="ICEBERG = display quantity (native)"),
                dict(say="Example numbers. You want to buy fifty contracts, but you only show five at a time.",
                     show="Order 50, show 5 (example)"),
                dict(say="When those five fill, a new slice of five appears. Fifty divided by five is ten slices.",
                     show="50 / 5 = 10 slices"),
                dict(say="Here's the catch: each new slice goes to the back of the queue at that price, so it waits "
                         "behind orders that were already there.", show="Each new slice goes to the BACK of the queue"),
                dict(say="Large traders use icebergs to avoid showing their full size. For most small traders, a "
                         "normal limit order is simpler.", show="Mostly a tool for large orders"),
            ]),
            dict(id="broker", chapter="Broker-side orders", kind="cards", fixed=True,
                 heading="Usually broker-side", segs=[
                     dict(say="Now the orders that are usually not native on Globex. Market-if-touched, trailing stops "
                              "and brackets are usually run by your broker or platform, not by the exchange.",
                          show="MIT, trailing stops, brackets: broker-side"),
                     dict(say="Market-if-touched, or M I T, becomes a market order when price touches your level. It's "
                              "not a native CME Globex order type.", show="MIT: not a native Globex order"),
                     dict(say="A trailing stop follows price at a set distance. The broker keeps moving your stop, then "
                              "sends a native order when it's hit.", show="TRAILING STOP: the broker moves it"),
                     dict(say="O C O, one cancels the other, and brackets, an entry with a stop and a target attached, "
                              "are also held by the broker.", show="OCO and brackets: held by the broker"),
                     dict(say="If your broker's server or your internet goes down, these may not trigger as you "
                              "expect. Check how your broker handles them, and whether they're held on its server or "
                              "your computer.", show="Check where your broker holds them"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", fixed=True, heading="Common mistakes", segs=[
                dict(say="Here are the order mistakes that cost futures traders the most.", show=None),
                dict(say="Using a stop-limit as a safety stop, then watching the market gap through it with no fill.",
                     show="A stop-limit as your only protection"),
                dict(say="Assuming every order lives at the exchange. A trailing stop or bracket may live on your "
                         "broker's server or your computer.", show="Assuming every order is at the exchange"),
                dict(say="Forgetting a G T C order. It can fill weeks later, when you no longer want the trade.",
                     show="Forgotten GTC orders"),
                dict(say="Trading big size near news with market orders. Even protected orders can fill far from "
                         "where you clicked.", show="Market orders into news"),
                dict(say="And not testing. Every platform is a little different, so test each order type on a demo "
                         "account first.", show="Not testing on a demo first"),
            ]),
            dict(id="routine", chapter="An order routine", kind="flow", heading="Order check",
                 nodes=[("Where", "Exchange or broker"), ("Type", "Limit or stop"), ("Time", "Day, GTC, FAK"),
                        ("Worst case", "Gap or outage"), ("Demo", "Test it first")],
                 segs=[
                     dict(upto=0, say="Here's a quick routine for every order type you use. First, find out where it "
                                      "lives: at the exchange, or with your broker."),
                     dict(upto=1, say="Second, know exactly what it becomes when triggered: a limit order, or a "
                                      "protected market order."),
                     dict(upto=2, say="Third, set the time-in-force on purpose. Day for most trades, and be careful "
                                      "with good till cancelled."),
                     dict(upto=3, say="Fourth, ask the worst-case question: what happens to this order in a gap, a "
                                      "halt, or an outage?"),
                     dict(upto=4, say="And fifth, test it on a demo account before you trust it with real money."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which order is NOT a native CME Globex order type?",
                          options=["Stop-limit", "Market-if-touched", "Market-limit"], answer=1, tag="NATIVE"),
                     dict(text="Price gaps below your stop AND your limit. A stop-limit...",
                          options=["Fills at the stop", "May not fill", "Fills at the open"], answer=1,
                          tag="STOP-LIMIT"),
                     dict(text="Buy 10 FAK, only 6 available at your price. You get...",
                          options=["0", "6, rest cancelled", "10"], answer=1, tag="FAK"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which of these is not a native CME Globex order type? A, "
                             "stop-limit. B, market-if-touched. Or C, market-limit.",
                          "The answer is B, market-if-touched.",
                          "Market-if-touched is usually run by your broker or platform. Stop-limit and market-limit "
                          "are native at the exchange.") +
                       _q(1, "Question two. The price gaps below both your stop and your limit. What does a stop-limit "
                             "order do? A, fills at the stop. B, may not fill. Or C, fills at the open.",
                          "The answer is B. It may not fill.",
                          "After it triggers, it's a limit order. If nobody trades at your limit or better, you stay in "
                          "the trade.") +
                       _q(2, "Question three. You send a fill and kill order to buy ten, but only six are available at "
                             "your price. What do you get? A, zero. B, six, with the rest cancelled. Or C, ten.",
                          "The answer is B. Six, and the other four are cancelled.",
                          "Fill and kill takes what it can now and cancels the rest. Fill or kill would have given you "
                          "zero.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Native orders live at the exchange. Market-if-touched, trailing stops, O C O and brackets "
                         "usually live with your broker.", show="Native vs broker-side"),
                dict(say="There's no plain market order on Globex. It arrives as market with protection or "
                         "market-limit.", show="'Market' = protected or market-limit"),
                dict(say="A stop-limit may not fill in a fast market. A stop with protection fills only within its "
                         "protection range.", show="Stop-limit may not fill"),
                dict(say="Time-in-force: Day, G T C, G T D, fill and kill, and fill or kill.",
                     show="Day, GTC, GTD, FAK, FOK"),
                dict(say="Know where each order lives, and test it on a demo first.", show="Know it, test it"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next advanced futures lesson, we look at three numbers every futures trader sees: "
                         "Volume, Open Interest and Settlement.", show="Next: Volume, Open Interest and Settlement"),
                dict(say="This add-on lives in our Futures Trading playlist, next to the core futures lessons.",
                     show="Playlist: Futures Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you in the next lesson"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-144  (topic 583)
    "a144_volume_open_interest_settlement": dict(
        code="A-144", track="A", topics=[583], playlist=FUTURES, series=SERIES,
        title="Volume, Open Interest and Settlement",
        titles=["Futures Volume, Open Interest and Settlement Price Explained (Advanced Futures 5)",
                "Open Interest vs Volume in Futures: What They Mean and How Traders Read Them",
                "How the Futures Settlement Price Is Set, and Why Mark-to-Market Hits Your Account Daily"],
        thumb=("VOLUME &", "OPEN INTEREST", "SETTLEMENT"), thumb_tag="ADVANCED FUTURES 5",
        thumb_setup="structure", panel_tag="FUTURES\nadvanced 5",
        level="Futures Trading - advanced lesson 5", seo_setup=None,
        extra_tags=["open interest explained", "futures volume vs open interest", "futures settlement price",
                    "mark to market futures", "variation margin explained", "daily settlement cme",
                    "es settlement time", "open interest and price", "futures for beginners"],
        hashtags=["#futurestrading", "#openinterest", "#futures", "#learntotrade"],
        summary=("Advanced Futures lesson 5 from the ShinobiMaster Trading Academy. Learn the difference between "
                 "volume and open interest, how each trade changes open interest, how traders read price and open "
                 "interest together, how CME sets the daily settlement price for E-mini index, Treasury and corn "
                 "futures, and how daily mark-to-market moves cash in and out of your account. Every price is an "
                 "illustrative example. Education, not financial advice."),
        objectives=["Volume vs open interest",
                    "How each trade changes open interest",
                    "Reading price and open interest together",
                    "How the daily settlement price is set",
                    "Mark-to-market, worked out",
                    "Mistakes, a routine and a quiz"],
        facts_checked="2026-12-06",
        sources=[_OI, _SER8591, _MTM, _TSY_SETTLE, _FV_FAQ],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_RANGE, noise=0.012, volume=True,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Two futures contracts both trade one hundred thousand times today. In one, the number of "
                              "open positions grows. In the other, it shrinks. Same volume, very different story."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="And at the end of the day, the exchange picks one official price, and moves real cash "
                              "into or out of your account based on it."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the advanced futures add-on. Today: volume, open interest, and "
                              "settlement."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, volume and open interest, and why they're not the same thing.",
                     show="Volume vs open interest"),
                dict(say="Then a step by step example of how trades change open interest.",
                     show="How trades change open interest"),
                dict(say="Next, how traders read price and open interest together, honestly.",
                     show="Reading price and open interest"),
                dict(say="Then the daily settlement price, and how the exchange sets it.",
                     show="The daily settlement price"),
                dict(say="And finally mark-to-market with worked numbers, common mistakes, and a quiz.",
                     show="Mark-to-market, mistakes and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This is education, not financial advice. Futures carry high risk, and losses can be larger "
                         "than your deposit.", show="Education, not financial advice"),
                dict(say="All prices here are illustrative examples, not today's prices.",
                     show="Prices are illustrative"),
                dict(say="Volume and open interest are clues, not signals. Nothing in this lesson tells you which way "
                         "a market will move next.", show="Clues, not signals"),
                dict(say="We covered margin and the basics of settlement in our Futures Trading playlist. Today goes "
                         "deeper.", show="Builds on our Futures Trading playlist"),
            ]),
            dict(id="define", chapter="Volume vs open interest", kind="compare",
                 heading="Two different counts",
                 cols=["", "Volume", "Open interest"],
                 rows=[["Counts", "Contracts traded in a period", "Contracts still open"],
                       ["Measured", "During the day, live", "Once a day, after the session"],
                       ["Resets", "Starts again each period", "Carries over day to day"],
                       ["Tells you", "How busy the market is", "How many positions exist"]],
                 segs=[
                     dict(rows=0, say="Let's define the two numbers. They sound alike, but they count very different "
                                      "things."),
                     dict(rows=1, say="Volume is the number of contracts traded in a period. Open interest is the number "
                                      "of contracts still open, not yet closed or expired."),
                     dict(rows=2, say="You can watch volume live during the day. Open interest is published once a day, "
                                      "after the session, and becomes final the next day."),
                     dict(rows=3, say="Volume starts from zero again every day, or every bar on your chart. Open "
                                      "interest carries over from one day to the next."),
                     dict(rows=4, say="So volume tells you how busy the market is. Open interest tells you how many "
                                      "positions are out there."),
                 ]),
            dict(id="howoi", chapter="How open interest changes", kind="compare", fixed=True,
                 heading="OI, trade by trade (example)",
                 cols=["Trade", "Buyer", "Seller", "Volume / OI"],
                 rows=[["1", "Ann opens a long", "Ben opens a short", "1 / 1"],
                       ["2", "Cal opens a long", "Ann closes her long", "2 / 1"],
                       ["3", "Ben closes his short", "Cal closes his long", "3 / 0"]],
                 segs=[
                     dict(rows=0, say="Here's how each trade changes open interest. Every trade has a buyer and a "
                                      "seller. Three made-up traders: Ann, Ben and Cal."),
                     dict(rows=1, say="Trade one. Ann buys to open, and Ben sells to open. Two new positions meet, so "
                                      "open interest rises to one. Volume is one."),
                     dict(rows=2, say="Trade two. Cal buys to open, but Ann sells to close. One position replaces "
                                      "another, so open interest stays at one. Volume is now two."),
                     dict(rows=3, say="Trade three. Ben buys to close, and Cal sells to close. Both are leaving, so open "
                                      "interest falls to zero. Volume is three."),
                     dict(rows=3, say="So: two openers add one, two closers remove one, and one of each leaves open "
                                      "interest unchanged. Volume always goes up with every trade."),
                 ]),
            dict(id="reading", chapter="Price and open interest", kind="compare", fixed=True,
                 heading="Price + OI: a common reading",
                 cols=["Price", "Open interest", "Common reading"],
                 rows=[["Rising", "Rising", "New buying: trend confirmed"],
                       ["Rising", "Falling", "Shorts closing: may fade"],
                       ["Falling", "Rising", "New selling: trend confirmed"],
                       ["Falling", "Falling", "Longs closing: may fade"]],
                 segs=[
                     dict(rows=0, say="Traders often read price and open interest together. CME says rising open "
                                      "interest is typically a confirmation of the trend, and falling open interest can "
                                      "mean the trend is losing strength."),
                     dict(rows=1, say="Price up with open interest up suggests new buyers are opening positions. Many "
                                      "read that as a healthy trend."),
                     dict(rows=2, say="Price up with open interest down suggests the rise is mostly shorts closing. The "
                                      "move may fade once they're done."),
                     dict(rows=3, say="Price down with open interest up suggests new sellers are opening shorts."),
                     dict(rows=4, say="And price down with open interest down suggests longs giving up and closing."),
                     dict(rows=4, say="These are tendencies, not rules. Open interest also changes around rollover and "
                                      "expiry for reasons that have nothing to do with direction."),
                 ]),
            dict(id="volchart", chapter="Volume on the chart", kind="pattern",
                 path=[[0, 0.30], [4, 0.40], [7, 0.34], [11, 0.48], [14, 0.42], [18, 0.58], [21, 0.52], [25, 0.68],
                       [28, 0.63], [31, 0.70]],
                 noise=0.012, volume=True, vol=[[11, 2.2], [18, 2.4], [25, 2.0]], fixed=True,
                 heading="AN UPTREND WITH VOLUME (EXAMPLE)",
                 marks=[dict(kind="arrow", at=18, where="high", text="BUSY BREAKOUT BAR", dx=-6, dy=0.14,
                             color="accent", phase=2),
                        dict(kind="text", x=22, y=0.22, text="OI: CHECK TOMORROW'S REPORT", color="muted", phase=3)],
                 segs=[
                     dict(upto=14, phase=1,
                          say="Here's an illustrative uptrend, with volume bars under the price. Volume is the one you "
                              "can see live, bar by bar."),
                     dict(upto=22, phase=2,
                          say="Busy bars often show up at important moves, like this push to a new high. Volume shows "
                              "that many contracts changed hands."),
                     dict(upto=32, phase=3,
                          say="But volume alone can't tell you if those trades opened new positions or closed old ones. "
                              "For that, you need open interest, which comes after the session."),
                     dict(upto=32, phase=3,
                          say="So many traders use volume during the day, and check open interest at the end of the "
                              "day, to see whether positions were added or removed."),
                 ]),
            dict(id="rollover", chapter="Rollover and expiry", kind="cards", fixed=True,
                 heading="Open interest around rollover", segs=[
                     dict(say="Open interest moves between contract months. As expiry nears, traders close the front "
                              "month and open the next one.", show="OI moves from one month to the next"),
                     dict(say="So front month open interest falls, and next month open interest rises. That's not a "
                              "signal about direction. It's just the calendar.",
                          show="Front month falls, next month rises"),
                     dict(say="Many traders watch where volume and open interest move to decide when to switch their "
                              "chart to the new month. We covered rollover in our Futures Trading playlist.",
                          show="A clue for when to switch months"),
                     dict(say="When comparing open interest over time, compare like with like: the same month, or all "
                              "months added together.", show="Compare like with like"),
                 ]),
            dict(id="data", chapter="Where to find the data", kind="cards", fixed=True,
                 heading="Where to find the numbers", segs=[
                     dict(say="Where do you actually find these numbers? Volume is on almost every futures chart, as bars "
                              "under the price.", show="Volume: on your chart"),
                     dict(say="Open interest is published by CME once a day, after the session. The first number is "
                              "preliminary, and it becomes final the next day.", show="OI: once a day, final the next day"),
                     dict(say="Many platforms also show open interest as a daily line or a number in the quote window. "
                              "Check whether yours shows the preliminary or the final figure.",
                          show="Check: preliminary or final?"),
                     dict(say="And settlement prices are on CME's website and in your broker's statements. Your daily "
                              "profit and loss is based on those, not on your chart.",
                          show="Settlements: CME and your statement"),
                     dict(say="One habit helps a lot: compare today's numbers with a normal day, for example the "
                              "average of the last twenty days. A number on its own means very little.",
                          show="Compare with a normal day"),
                 ]),
            dict(id="settle", chapter="The settlement price", kind="cards", fixed=True,
                 heading="The daily settlement price", segs=[
                     dict(say="Every day, CME sets an official settlement price for each contract. It's used to work out "
                              "everyone's profit and loss for the day.", show="SETTLEMENT PRICE: the official daily price"),
                     dict(say="It's set from trading in a short window near the close, called the settlement window.",
                          show="Set in a short SETTLEMENT WINDOW"),
                     dict(say="Using an average of all the trades in a window means one single trade can't decide the "
                              "official price for everyone.", show="An average: one trade can't decide it"),
                     dict(say="The settlement price is set by the exchange in a short window near the close. It is not "
                              "always the last trade on your chart.", show="Not always the last trade on your chart"),
                     dict(say="It's also not the same as the session's close on your chart. Your platform's close and "
                              "the official settlement can differ by a few ticks or more.",
                          show="Can differ from your chart's close"),
                 ]),
            dict(id="windows", chapter="Settlement windows", kind="compare", fixed=True,
                 heading="Settlement windows (CME, Dec 2026)",
                 cols=["Contracts", "Window (Central)", "Window (Eastern)"],
                 rows=[["ES, MES, NQ, YM, RTY", "2:59:30 - 3:00:00 pm", "3:59:30 - 4:00:00 pm"],
                       ["Treasury futures", "1:59:30 - 2:00:00 pm", "2:59:30 - 3:00:00 pm"],
                       ["Corn", "1:14 - 1:15 pm", "2:14 - 2:15 pm"]],
                 segs=[
                     dict(rows=0, say="Here are three examples. CME publishes Central Time; Eastern Time is always one "
                                      "hour later."),
                     dict(rows=1, say="For E S, M E S, N Q, Y M and R T Y, the lead month settles on the volume weighted "
                                      "average price from two fifty nine and thirty seconds to three p.m. Central. That's "
                                      "the last thirty seconds before four p.m. Eastern."),
                     dict(rows=1, say="CME moved that window in October twenty twenty. Some older CME education pages "
                                      "still show the old three fifteen p.m. Central time, so don't copy them."),
                     dict(rows=2, say="Treasury futures settle on the volume weighted average price in the thirty "
                                      "seconds up to two p.m. Central, three p.m. Eastern."),
                     dict(rows=3, say="And corn settles at one fifteen p.m. Central, from trading in the last minute."),
                     dict(rows=3, say="If there are no trades in the window, CME uses other methods, like the bid and "
                                      "ask midpoint, and other months are set from spread trades."),
                 ]),
            dict(id="mtm", chapter="Mark-to-market", kind="cards", fixed=True, heading="Mark-to-market", segs=[
                dict(say="Now the part that touches your money. Futures are marked to market every day: gains and "
                         "losses hit your account in cash each day.", show="MARK-TO-MARKET: settled in cash daily"),
                dict(say="Each open position gains or loses the difference between yesterday's settlement and today's.",
                     show="Today's settlement minus yesterday's"),
                dict(say="That daily cash flow is called variation margin. Some people sum it up as: losers pay "
                         "winners every day.", show="VARIATION MARGIN: losers pay winners daily"),
                dict(say="If your equity falls below the maintenance margin, you must add money, or the position can "
                         "be closed for you. We covered margin calls in our Start Here lessons.",
                     show="Below maintenance: add money or be closed out"),
            ]),
            dict(id="mtmworked", chapter="Mark-to-market, worked", kind="compare", fixed=True,
                 heading="Long 1 ES (example numbers)",
                 cols=["Day", "Settlement", "Change", "Cash to account"],
                 rows=[["Start", "6,000.00", "-", "-"],
                       ["Day 1", "6,012.50", "+12.5 points", "+$625"],
                       ["Day 2", "5,995.00", "-17.5 points", "-$875"],
                       ["Total", "", "-5 points", "-$250"]],
                 segs=[
                     dict(rows=0, say="Let's see it with example numbers. You're long one E S contract, worth fifty "
                                      "dollars per point."),
                     dict(rows=1, say="It settles at six thousand. That's your starting point."),
                     dict(rows=2, say="Day one settles at six thousand and twelve fifty. Twelve and a half points times "
                                      "fifty dollars is plus six hundred and twenty five dollars, credited that day."),
                     dict(rows=3, say="Day two settles at five thousand nine hundred and ninety five. That's minus "
                                      "seventeen and a half points, or minus eight hundred and seventy five dollars."),
                     dict(rows=4, say="In total, minus five points, or minus two hundred and fifty dollars, before "
                                      "fees. The cash moved every day, not just when you closed the trade."),
                     dict(rows=4, say="Notice day one. You were up six hundred and twenty five dollars, and that cash "
                                      "really was in your account. Then day two took it back, and more. Plan for the "
                                      "worst day, not the best one."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", fixed=True, heading="Common mistakes", segs=[
                dict(say="Here are the mistakes traders make with these numbers.", show=None),
                dict(say="Mixing up volume and open interest. A busy day doesn't mean more positions exist.",
                     show="Treating volume as open interest"),
                dict(say="Treating the open interest table as a rule. It's a tendency, and rollover can distort it.",
                     show="Treating OI readings as rules"),
                dict(say="Using your chart's close as the settlement price. Check the official settlement from CME or "
                         "your broker.", show="Using your chart's close as settlement"),
                dict(say="Forgetting that losses are paid daily. A losing trade can trigger a margin call long before "
                         "you close it.", show="Forgetting daily cash flows"),
                dict(say="And copying old settlement times from out-of-date pages. The E S window ends at three p.m. "
                         "Central, not three fifteen.", show="Using old settlement times"),
            ]),
            dict(id="routine", chapter="A daily routine", kind="flow", heading="End-of-day routine",
                 nodes=[("Volume", "Busy or quiet"), ("Open int.", "Added or removed"), ("Read", "Price + OI"),
                        ("Settle", "Official price"), ("Account", "Cash and margin")],
                 segs=[
                     dict(upto=0, say="Here's a short end-of-day routine. First, note the volume: was today busy or "
                                      "quiet compared with normal?"),
                     dict(upto=1, say="Second, when it's published, check open interest: were positions added or "
                                      "removed?"),
                     dict(upto=2, say="Third, read price and open interest together, remembering that it's a tendency, "
                                      "and checking for rollover."),
                     dict(upto=3, say="Fourth, note the official settlement price, not just your chart's close."),
                     dict(upto=4, say="And fifth, check your account: the cash that moved, and how far you are from a "
                                      "margin call."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A new buyer trades with a seller who is closing. Open interest...",
                          options=["Rises by 1", "Stays the same", "Falls by 1"], answer=1, tag="OPEN INTEREST"),
                     dict(text="Long 1 ES. Settles 6,000.00, then 6,012.50. Cash that day:",
                          options=["+$125", "+$625", "+$1,250"], answer=1, tag="EXAMPLE NUMBERS"),
                     dict(text="The official settlement price is...",
                          options=["Always the last trade", "Set in a short window", "Your chart's close"], answer=1,
                          tag="SETTLEMENT"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A new buyer opens a position, trading with a seller who is "
                             "closing one. What happens to open interest? A, it rises by one. B, it stays the same. Or "
                             "C, it falls by one.",
                          "The answer is B. It stays the same.",
                          "One position opens and one closes, so the total number of open contracts doesn't change. "
                          "Volume still goes up by one.") +
                       _q(1, "Question two, example numbers. You're long one E S. It settles at six thousand, then at six "
                             "thousand and twelve fifty. How much cash is credited that day? A, one hundred and twenty "
                             "five dollars. B, six hundred and twenty five. Or C, one thousand two hundred and fifty.",
                          "The answer is B, six hundred and twenty five dollars.",
                          "Twelve and a half points times fifty dollars per point is six hundred and twenty five "
                          "dollars.") +
                       _q(2, "Question three. What is the official settlement price? A, always the last trade. B, set "
                             "by the exchange in a short window. Or C, your chart's close.",
                          "The answer is B. It's set in a short window.",
                          "CME sets it from trading in a settlement window near the close. It isn't always the last "
                          "trade, or your chart's close.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Volume counts contracts traded. Open interest counts contracts still open.",
                     show="Volume = traded. OI = still open."),
                dict(say="Two openers add one, two closers remove one, one of each leaves it unchanged.",
                     show="Openers add, closers remove"),
                dict(say="Rising open interest typically confirms a trend. Falling open interest can mean it's weakening. "
                         "A tendency, not a rule.", show="Price + OI: a tendency, not a rule"),
                dict(say="The settlement price is set in a short window. For E S, the thirty seconds before three p.m. "
                         "Central.", show="Settlement: a short official window"),
                dict(say="Mark-to-market moves cash every day, so a losing trade costs you before you close it.",
                     show="Gains and losses are paid daily"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="The next advanced futures lesson is the last one of this add-on: Interest Rate Futures: Z N, "
                         "Z B and SOFR.", show="Next: Interest Rate Futures: ZN, ZB and SOFR"),
                dict(say="This add-on lives in our Futures Trading playlist, next to the core futures lessons.",
                     show="Playlist: Futures Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you in the next lesson"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-145  (topic 584)  ADD-ON FINALE
    "a145_interest_rate_futures_zn_zb_sofr": dict(
        code="A-145", track="A", topics=[584], playlist=FUTURES, series=SERIES,
        title="Interest Rate Futures: ZN, ZB and SOFR",
        titles=["Interest Rate Futures Explained: ZN, ZB and SOFR Futures for Beginners (Advanced Futures 6)",
                "Treasury Futures and SOFR Futures: Points, 32nds, Tick Values and How They Move",
                "How to Read ZN and ZB Futures Prices, and Why SOFR Futures Are 100 Minus the Rate"],
        thumb=("ZN, ZB &", "SOFR", "FUTURES"), thumb_tag="ADVANCED FUTURES 6",
        thumb_setup="trendline_bounce", panel_tag="FUTURES\nadvanced 6",
        level="Futures Trading - advanced lesson 6", seo_setup=None,
        extra_tags=["interest rate futures explained", "zn futures 10 year note", "zb futures t-bond",
                    "sofr futures explained", "treasury futures tick value", "points and 32nds explained",
                    "cheapest to deliver", "micro treasury futures", "sr3 sofr futures"],
        hashtags=["#futurestrading", "#treasuryfutures", "#interestrates", "#learntotrade"],
        summary=("Advanced Futures lesson 6, the finale of the add-on, from the ShinobiMaster Trading Academy. Learn "
                 "why Treasury futures move opposite to interest rates, how to read ZT, ZF, ZN, ZB and UB quotes in "
                 "points and 32nds, what one tick is worth, how the delivery basket and cheapest-to-deliver work, "
                 "how Three-Month SOFR futures are priced as 100 minus the rate, and which Treasury micros really "
                 "exist (there is no micro ZN). Contract specs change; check CME's contract pages. Education, not "
                 "financial advice."),
        objectives=["Why rate futures move opposite to yields",
                    "ZT, ZF, ZN, ZB and UB: size, delivery, tick",
                    "Points and 32nds, worked out",
                    "Delivery basket and cheapest-to-deliver",
                    "SOFR futures: 100 minus the rate",
                    "Micros and yield futures, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[_TSY_BASICS, _UTF, _SER9834, _SR3_RULE, _SOFR_EDU, _MICRO_TSY],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_RANGE, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Some of the biggest futures markets in the world aren't about stocks, oil or gold. "
                              "They're about the price of money: interest rates."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Banks, pension funds and governments trade them every day. And they're quoted in a way "
                              "that confuses almost every beginner: points, thirty seconds, and one hundred minus a rate."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to the final lesson of the advanced futures add-on. Today: interest rate futures, "
                              "Z N, Z B and SOFR."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, why interest rate futures move the opposite way to interest rates.",
                     show="Prices move opposite to yields"),
                dict(say="Then the main Treasury contracts, and how to read their prices in points and thirty seconds.",
                     show="Treasury contracts, points and 32nds"),
                dict(say="Next, the delivery basket, and something called cheapest to deliver.",
                     show="Delivery basket and cheapest-to-deliver"),
                dict(say="Then Three-Month SOFR futures, priced as one hundred minus the rate.",
                     show="SOFR futures: 100 minus the rate"),
                dict(say="And finally which micro contracts really exist, common mistakes, and a quiz.",
                     show="Micros, mistakes and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", fixed=True, heading="Before we start", segs=[
                dict(say="This is education, not financial advice. Futures carry high risk, and losses can be larger "
                         "than your deposit.", show="Education, not financial advice"),
                dict(say="Every price and rate in this lesson is an illustrative example. We never quote today's "
                         "interest rates.", show="Prices and rates are illustrative"),
                dict(say="Contract specs change. Check CME's contract page for current specs, months and last trading "
                         "days. These details are as of December twenty twenty six.",
                     show="Specs change: check CME's contract page"),
                dict(say="And one rule for the whole lesson: most traders close or roll before delivery. Never plan to "
                         "take delivery of Treasuries.", show="Close or roll before delivery"),
            ]),
            dict(id="opposite", chapter="Prices vs yields", kind="cards", fixed=True,
                 heading="Why prices move opposite to yields", segs=[
                     dict(say="A Treasury note is a loan to the U S government. It pays a fixed interest payment, called "
                              "the coupon, until it matures.", show="TREASURY NOTE: a loan paying a fixed coupon"),
                     dict(say="Now imagine new notes start paying more interest. Your old note, with its smaller fixed "
                              "coupon, is less attractive, so its price has to fall.",
                          show="New notes pay more: old notes get cheaper"),
                     dict(say="The yield is the return you get at today's price. When prices fall, yields rise, and the "
                              "other way round.", show="YIELD: the return at today's price"),
                     dict(say="Treasury futures track those notes and bonds. So Treasury futures prices move opposite to "
                              "interest rates: yields up, futures down.", show="Yields UP = futures DOWN"),
                 ]),
            dict(id="contracts", chapter="The Treasury contracts", kind="compare", fixed=True,
                 heading="Treasury futures (CME)",
                 cols=["Contract", "Face value", "Delivers (yrs)", "Tick value"],
                 rows=[["ZT 2-Year Note", "$200,000", "1 3/4 to 2", "$7.8125"],
                       ["ZF 5-Year Note", "$100,000", "4 1/6 to 5 1/4", "$7.8125"],
                       ["ZN 10-Year Note", "$100,000", "6 1/2 to 8", "$15.625"],
                       ["ZB T-Bond", "$100,000", "15 to 25", "$31.25"],
                       ["UB Ultra T-Bond", "$100,000", "25 to 30", "$31.25"]],
                 segs=[
                     dict(rows=0, say="Here are the main Treasury futures at CME, as listed at the time of recording. "
                                      "Always check CME's contract page for current specs."),
                     dict(rows=1, say="Z T, the two year note. Careful: its face value is two hundred thousand dollars, "
                                      "not one hundred thousand. One tick is worth seven dollars eighty one and a "
                                      "quarter."),
                     dict(rows=2, say="Z F, the five year note. One hundred thousand dollars face value, and the same "
                                      "tick value, seven dollars eighty one and a quarter."),
                     dict(rows=3, say="Z N, the ten year note. Here's a surprise: it delivers notes with six and a half "
                                      "to eight years left, not ten. One tick is fifteen dollars sixty two and a half."),
                     dict(rows=4, say="Z B, the T-Bond, often called the thirty year. It delivers bonds with fifteen to "
                                      "twenty five years left. One tick is thirty one dollars and twenty five cents."),
                     dict(rows=5, say="And U B, the Ultra T-Bond, for bonds with twenty five to thirty years left, also "
                                      "thirty one twenty five a tick."),
                 ]),
            dict(id="quoting", chapter="Points and 32nds", kind="cards", fixed=True,
                 heading="Reading points and 32nds", segs=[
                     dict(say="Treasury futures are quoted in points and thirty seconds of a point, out of a par value "
                              "of one hundred.", show="Quoted in POINTS and 32nds of par 100"),
                     dict(say="For one hundred thousand dollars of face value, one full point is worth one thousand "
                              "dollars.", show="$100,000 face: 1 point = $1,000"),
                     dict(say="One thirty second of a point is one thousand divided by thirty two: thirty one dollars "
                              "and twenty five cents. That's the Z B tick.", show="1/32 = $1,000 / 32 = $31.25"),
                     dict(say="Z N moves in half of a thirty second, so its tick is fifteen dollars sixty two and a "
                              "half.", show="ZN tick: 1/2 of 1/32 = $15.625"),
                     dict(say="Platforms write it like this: one ten, apostrophe, one six five. That means one hundred "
                              "and ten, plus sixteen and a half thirty seconds. Illustrative price.",
                          show="110'165 = 110 + 16.5/32 (example)"),
                 ]),
            dict(id="worked", chapter="A ZN trade, worked out", kind="flow", fixed=True,
                 heading="Long 1 ZN (example numbers)",
                 nodes=[("Buy", "110'160"), ("Sell", "111'000"), ("Move", "0.5 point"),
                        ("Ticks", "32 x $15.625"), ("Result", "+$500")],
                 segs=[
                     dict(upto=0, say="Let's work a Z N trade with example numbers. You buy one contract at one ten, "
                                      "one six zero. That's one hundred and ten and sixteen thirty seconds."),
                     dict(upto=1, say="Later you sell at one eleven, zero zero zero. Exactly one hundred and eleven."),
                     dict(upto=2, say="The move is sixteen thirty seconds, which is half a point."),
                     dict(upto=3, say="Z N moves in sixty fourths, so half a point is thirty two ticks. Thirty two "
                                      "ticks times fifteen dollars sixty two and a half."),
                     dict(upto=4, say="That's plus five hundred dollars, before fees. Or more simply: half a point "
                                      "times one thousand dollars."),
                     dict(upto=4, say="And the loss side: if it had fallen from one ten, one six zero to one oh nine, a "
                                      "move of one and a half points, you'd lose one thousand five hundred dollars."),
                 ]),
            dict(id="chart", chapter="Yields rise, ZN falls", kind="pattern",
                 path=[[0, 0.72], [4, 0.76], [7, 0.66], [10, 0.70], [14, 0.55], [17, 0.59], [21, 0.44], [24, 0.48],
                       [28, 0.34], [31, 0.37]],
                 noise=0.012, fixed=True, heading="ZN WHEN YIELDS RISE (EXAMPLE)",
                 marks=[dict(kind="hline", y=0.72, label="110'160", color="muted", phase=1, x1=12),
                        dict(kind="hline", y=0.34, label="109'000", color="muted", phase=2, x0=18),
                        dict(kind="text", x=8, y=0.25, text="YIELDS UP = PRICE DOWN", color="down", phase=3)],
                 segs=[
                     dict(upto=8, phase=1,
                          say="Here's an illustrative Z N chart, starting near our example price of one ten, one six "
                              "zero."),
                     dict(upto=32, phase=2,
                          say="Then a strong economic report comes out, and traders expect higher interest rates. Yields "
                              "rise, and Z N slides to one oh nine."),
                     dict(upto=32, phase=3,
                          say="That's one and a half points, or one thousand five hundred dollars per contract against a "
                              "long position. Yields up, price down."),
                     dict(upto=32, phase=3,
                          say="Rate futures react to things like inflation and jobs reports and to what traders expect "
                              "from the Federal Reserve. We covered economic releases in our Futures Trading playlist."),
                 ]),
            dict(id="calendar", chapter="Months, hours, last day", kind="cards", fixed=True,
                 heading="Months, hours and last trading day", segs=[
                     dict(say="Treasury futures are listed quarterly: March, June, September and December.",
                          show="Quarterly: Mar, Jun, Sep, Dec"),
                     dict(say="For Z N, Z B and U B, the last trading day is the seventh business day before the last "
                              "business day of the month.", show="ZN, ZB, UB: 7th business day before month-end"),
                     dict(say="For Z T and Z F, it's the last business day of the month. And delivery can happen on any "
                              "business day of the contract month.", show="ZT, ZF: last business day of the month"),
                     dict(say="On CME Globex they trade Sunday to Friday, six p.m. to five p.m. Eastern, with a daily "
                              "break from five to six p.m. Eastern.", show="Sun-Fri 6:00 pm - 5:00 pm ET"),
                     dict(say="Re-check the last trading days on CME's contract page before you hold a position near "
                              "expiry.", show="Re-check last trading days with CME"),
                 ]),
            dict(id="ctd", chapter="Cheapest to deliver", kind="cards", fixed=True,
                 heading="The delivery basket", segs=[
                     dict(say="Treasury futures are physically delivered. And the seller can deliver any note or bond "
                              "from a list of eligible ones, called the delivery basket.",
                          show="The seller picks from a DELIVERY BASKET"),
                     dict(say="Those bonds have different coupons and maturities, so each gets a conversion factor. It "
                              "roughly turns each one into a bond with a six percent coupon.",
                          show="CONVERSION FACTOR: equal to a 6% coupon"),
                     dict(say="The match isn't perfect, so one bond is usually the cheapest for the seller to deliver. "
                              "It's called the cheapest to deliver, or C T D.", show="CTD: the cheapest one to deliver"),
                     dict(say="The futures price tracks the cheapest to deliver most closely. That's the basis idea we "
                              "met in the Basis, Fair Value and Cash vs Futures lesson.",
                          show="Futures track the CTD most closely"),
                     dict(say="For most traders, the practical lesson is simple. Close or roll before the contract month, "
                              "and never plan to take delivery.", show="Close or roll before delivery"),
                 ]),
            dict(id="sofr", chapter="SOFR futures", kind="cards", fixed=True,
                 heading="Three-Month SOFR futures (SR3)", segs=[
                     dict(say="Now short-term rates. SOFR is the Secured Overnight Financing Rate, a benchmark for "
                              "overnight borrowing.", show="SOFR: a benchmark overnight rate"),
                     dict(say="Three-Month SOFR futures, code S R 3, are priced as one hundred minus the rate. The rate "
                              "is daily SOFR compounded over the contract's three-month reference quarter.",
                          show="SR3 price = 100 minus the rate"),
                     dict(say="CME's example: a price of ninety six point one five five zero means a rate of three point "
                              "eight four five percent.", show="CME example: 96.1550 = 3.845%"),
                     dict(say="One basis point, a hundredth of a percent, is worth twenty five dollars per contract. "
                              "Most months move in half basis points, twelve dollars fifty.",
                          show="1 bp = $25. Most months: 0.005 = $12.50"),
                     dict(say="A contract with four months or less to its last trading day moves in quarter basis "
                              "points, six dollars twenty five. S R 3 is cash-settled, so nothing is delivered.",
                          show="Last ~4 months: 0.0025 = $6.25. Cash-settled."),
                 ]),
            dict(id="sofrworked", chapter="A SOFR trade, worked", kind="flow", fixed=True,
                 heading="SR3 (example numbers)",
                 nodes=[("Price", "96.50"), ("Rate", "3.50%"), ("New price", "96.75"), ("New rate", "3.25%"),
                        ("Long gains", "+$625")],
                 segs=[
                     dict(upto=0, say="Let's work an S R 3 example. Illustrative numbers, not today's rates. The price "
                                      "is ninety six fifty."),
                     dict(upto=1, say="One hundred minus ninety six fifty is three point five zero. So the market is "
                                      "pricing an average rate of three and a half percent for that quarter."),
                     dict(upto=2, say="Then traders start to expect the Federal Reserve to cut rates. The price rises "
                                      "to ninety six seventy five."),
                     dict(upto=3, say="One hundred minus ninety six seventy five is three point two five percent. The "
                                      "expected rate fell by a quarter of a percent, twenty five basis points."),
                     dict(upto=4, say="Twenty five basis points times twenty five dollars is six hundred and twenty five "
                                      "dollars per contract for a long position, before fees. A short would lose the "
                                      "same."),
                     dict(upto=4, say="That's why S R 3 is how markets price expected Fed policy and short-term rates. "
                                      "We never quote a current rate: check the market yourself."),
                 ]),
            dict(id="micros", chapter="Micros: what exists", kind="compare", fixed=True,
                 heading="Smaller rate contracts (CME)",
                 cols=["Contract", "What it is", "Tick value"],
                 rows=[["Micro ZN?", "Does NOT exist", "-"],
                       ["MTN Micro Ultra 10-Year", "1/10 of the Ultra 10-Year", "$1.5625"],
                       ["MWN Micro Ultra T-Bond", "1/10 of the Ultra T-Bond", "$3.125"],
                       ["Yield futures 2Y-30Y", "Quoted in yield, $10 per bp", "$1.00"]],
                 segs=[
                     dict(rows=0, say="Beginners often ask for a micro Z N. Here's what really exists, as of December "
                                      "twenty twenty six."),
                     dict(rows=1, say="There is no micro ten year T-Note. There's no micro Z N, micro Z B, micro Z F or "
                                      "micro Z T."),
                     dict(rows=2, say="CME's Treasury micros are the Micro Ultra ten year, code M T N, and the Micro "
                                      "Ultra T-Bond, code M W N. They launched in March twenty twenty four."),
                     dict(rows=3, say="Each is one tenth of its Ultra contract, and cash-settled. M T N's tick is one "
                                      "dollar fifty six and a quarter. M W N's is about three dollars thirteen."),
                     dict(rows=4, say="Separately, CME lists Yield futures for two, five, ten and thirty years. They're "
                                      "quoted in yield, worth ten dollars per basis point, with a one dollar tick."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", fixed=True, heading="Common mistakes", segs=[
                dict(say="Here are the mistakes that catch new rate futures traders.", show=None),
                dict(say="Reading the decimals as decimals. One ten, one six five is one hundred and ten plus sixteen "
                         "and a half thirty seconds, not one ten point one six five.",
                     show="Reading 32nds as decimals"),
                dict(say="Forgetting that Z T is two hundred thousand dollars face value.", show="Forgetting ZT's $200,000 face"),
                dict(say="Getting direction backwards. If you expect rates to rise, Treasury futures usually fall. And "
                         "SOFR futures are one hundred minus the rate.", show="Getting the rate direction backwards"),
                dict(say="Holding into the delivery month by accident. Check the delivery dates and last trading day "
                         "with CME and your broker.", show="Drifting into delivery"),
                dict(say="And looking for a micro Z N. It doesn't exist; check CME's micro Treasury page instead.",
                     show="Searching for a micro ZN"),
            ]),
            dict(id="routine", chapter="A rate futures checklist", kind="flow", heading="Rate futures check",
                 nodes=[("Contract", "ZN, ZB, SR3"), ("Tick", "Value per tick"), ("Direction", "Rates vs price"),
                        ("Calendar", "Data and Fed days"), ("Expiry", "Roll in time")],
                 segs=[
                     dict(upto=0, say="Here's a short checklist before any rate futures trade. First, know exactly which "
                                      "contract you're trading, and its face value."),
                     dict(upto=1, say="Second, know the tick size and the tick value, and work out your risk in dollars "
                                      "before you enter."),
                     dict(upto=2, say="Third, say your view both ways: what you expect rates to do, and what that means "
                                      "for the futures price."),
                     dict(upto=3, say="Fourth, check the calendar for big economic reports and Federal Reserve "
                                      "meetings."),
                     dict(upto=4, say="And fifth, know the last trading day, and plan to close or roll well before "
                                      "delivery."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Interest rates rise. Treasury futures prices usually...",
                          options=["Rise", "Fall", "Don't change"], answer=1, tag="DIRECTION"),
                     dict(text="An SR3 price of 96.50 means a rate of...",
                          options=["96.50%", "3.50%", "0.965%"], answer=1, tag="100 MINUS"),
                     dict(text="Which of these does NOT exist at CME?",
                          options=["Micro ZN", "Micro Ultra 10-Year", "Yield futures"], answer=0, tag="MICROS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Interest rates rise. What do Treasury futures prices usually do? "
                             "A, rise. B, fall. Or C, not change.",
                          "The answer is B. They fall.",
                          "Prices and yields move opposite ways. Yields up, Treasury futures down.") +
                       _q(1, "Question two. A Three-Month SOFR futures price is ninety six fifty. What rate does that "
                             "mean? A, ninety six and a half percent. B, three and a half percent. Or C, zero point nine "
                             "six five percent.",
                          "The answer is B, three and a half percent.",
                          "SOFR futures are priced as one hundred minus the rate. One hundred minus ninety six fifty is "
                          "three fifty.") +
                       _q(2, "Question three. Which of these does not exist at CME? A, a micro Z N. B, the Micro Ultra "
                             "ten year. Or C, Yield futures.",
                          "The answer is A. There is no micro Z N.",
                          "CME's Treasury micros are the Micro Ultra ten year and the Micro Ultra T-Bond. Yield futures "
                          "are a separate product.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Treasury futures prices move opposite to interest rates.", show="Yields up = futures down"),
                dict(say="They're quoted in points and thirty seconds. One point is one thousand dollars on one hundred "
                         "thousand face. Z N ticks are fifteen sixty two and a half.",
                     show="1 point = $1,000. ZN tick = $15.625"),
                dict(say="Z N delivers notes with six and a half to eight years left, and futures track the cheapest to "
                         "deliver.", show="ZN delivers 6 1/2 to 8 years; CTD"),
                dict(say="SOFR futures are priced as one hundred minus the rate, at twenty five dollars per basis point.",
                     show="SR3 = 100 minus rate; $25 per bp"),
                dict(say="There is no micro ten year T-Note. The Treasury micros are the Micro Ultra ten year and the "
                         "Micro Ultra T-Bond.", show="No micro ZN: MTN and MWN instead"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="That's the end of the Advanced Futures add-on. From spreads and fair value to limits, orders, "
                         "settlement and rates: thank you for learning with us.",
                     show="End of the Advanced Futures add-on: thank you!"),
                dict(say="To keep going, watch our Risk and Trading Psychology playlist, and the Price Action "
                         "Masterclass playlist. They turn this knowledge into a plan you can actually follow.",
                     show="Next: Risk & Trading Psychology + Price Action"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you in the next lesson"),
            ]),
        ]),
}
