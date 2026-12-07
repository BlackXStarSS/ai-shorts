"""lessons_part_a18.py - A-96 .. A-100 of the ShinobiMaster Trading Academy (forex beginner 1).
Forex series, Beginner to Advanced (added Dec 6, 2026). Facts: artifacts/.metadata/lesson_kit/FOREX_FACTS.md

A-96  What Forex Is: Currencies, Pairs and Who Trades       (topic 535)
A-97  Reading a Forex Quote: Base, Quote, Bid, Ask, Spread   (topic 536)
A-98  Pips, Pipettes and Pip Value                           (topic 537)
A-99  Lots and Position Size: Standard, Mini, Micro          (topic 538)
A-100 Forex Leverage and Margin: The Real Rules              (topic 539)

Every price in these lessons is an ILLUSTRATIVE example, never a real or current rate. Every example
number was checked in Python (Decimal) on 2026-12-06. Real-world facts come only from FOREX_FACTS.md.
"""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

FOREX = "Forex Trading: Beginner to Advanced"

# ---------------------------------------------------------------- sources (all from FOREX_FACTS.md)
_BIS_QR = ("BIS Quarterly Review (Dec 2025) - global FX markets",
           "https://www.bis.org/publications/qr-202512/global-fx-markets-when-hedging-takes-centre-stage")
_BIS_COM = ("BIS - Triennial Survey 2025 commentary",
            "https://www.bis.org/publications/202509-commentary-otc-derivatives")
_BIS_PR = ("BIS - Triennial Survey 2025 press release",
           "https://www.bis.org/media-releases/20250930-global-fx-trading-hits-96-trillion-day-april-2025-and-otc-interest-rate-derivatives-surge-79")
_CFTC_FRAUD = ("CFTC - Forex Frauds", "https://www.cftc.gov/LearnAndProtect/forexfrauds")
_CFTC_ADV = ("CFTC - Foreign currency trading fraud advisory",
             "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/fraudadv_forex.html")
_NFA_GUIDE = ("NFA - Forex regulatory guide",
              "https://www.nfa.futures.org/members/member-resources/files/forex-regulatory-guide.html")
_OANDA_PIP = ("OANDA - What is a pip?",
              "https://www.oanda.com/us-en/skills-and-insights/education/introduction-trading/basics/what-is-a-pip")
_BABY_LOTS = ("BabyPips - Lots, leverage and profit and loss",
              "https://www.babypips.com/learn/forex/lots-leverage-and-profit-and-loss")
_OANDA_HOURS = ("OANDA US - Hours of operation", "https://www.oanda.com/us-en/trading/hours-of-operation/")
_CFR_59 = ("17 CFR 5.9 - Security deposits for forex (Cornell LII)", "https://www.law.cornell.edu/cfr/text/17/5.9")
_ESMA = ("ESMA - Public statement on CFD measures (Feb 2026)",
         "https://www.esma.europa.eu/sites/default/files/2026-02/ESMA35-243228190-8024_-_Public_statement_on_derivatives_in_scope_of_the_CFD_product_intervention_measures.pdf")
_FCA = ("FCA - Permanent restrictions on CFDs for retail clients",
        "https://www.fca.org.uk/news/press-releases/fca-confirms-permanent-restrictions-sale-cfds-and-cfd-options-retail-consumers")


# Example chart paths (y is a chart level 0..1, not a real price).
_UPTREND = [[0, 0.22], [4, 0.34], [7, 0.27], [11, 0.44], [14, 0.37], [18, 0.55], [21, 0.48], [25, 0.66],
            [28, 0.60], [31, 0.72]]
_DOWNTREND = [[0, 0.74], [4, 0.62], [7, 0.68], [11, 0.52], [14, 0.58], [18, 0.42], [21, 0.48], [25, 0.32],
              [28, 0.37], [31, 0.26]]

_RANGE = [[0, 0.40], [3, 0.52], [6, 0.44], [9, 0.56], [12, 0.46], [15, 0.55], [18, 0.47], [21, 0.58],
          [24, 0.50], [27, 0.53]]
# A +25-pip winner (1.1000 -> 1.1025) and a -20-pip loser (1.1000 -> stop 1.0980), drawn to scale per chart.
_WIN = [[0, 0.30], [4, 0.38], [7, 0.31], [10, 0.34], [13, 0.48], [15, 0.43], [19, 0.60], [21, 0.55], [25, 0.72],
        [27, 0.70]]
_LOSS = [[0, 0.45], [4, 0.55], [7, 0.50], [10, 0.60], [13, 0.56], [15, 0.63], [18, 0.50], [21, 0.40], [23, 0.36],
         [25, 0.38]]


def _loss_marks(entry="BUY 1.1000", stop="STOP 1.0980", text="STOPPED OUT: -20 PIPS"):
    return [dict(kind="hline", y=0.60, label=entry, color="entry", x0=9.5, phase=1),
            dict(kind="hline", y=0.44, label=stop, color="stop", x0=9.5, phase=1),
            dict(kind="arrow", at=21, where="low", text=text, dx=-9, dy=0.1, color="stop", phase=2)]

LESSONS = {
    # ------------------------------------------------------------------ A-96  (topic 535)
    "a96_what_forex_is": dict(
        code="A-96", track="A", topics=[535], playlist=FOREX,
        title="What Forex Is: Currencies, Pairs and Who Trades",
        titles=["What Is Forex? Currencies, Currency Pairs and Who Trades Them (Forex for Beginners 1)",
                "Forex Explained for Beginners: How the Currency Market Works and Who Really Trades It",
                "The Forex Market, Honestly: Size, Pairs, Players and What Retail Traders Should Know"],
        thumb=("WHAT IS", "FOREX?", "PAIRS & PLAYERS"), thumb_tag="FOREX LESSON 1",
        thumb_setup="trendline", panel_tag="FOREX\nlesson 1",
        level="Forex Trading - lesson 1", seo_setup=None,
        extra_tags=["what is forex", "forex for beginners", "forex market explained", "currency pairs explained",
                    "how forex works", "who trades forex", "forex trading basics", "eur/usd explained",
                    "foreign exchange market"],
        hashtags=["#forex", "#forextrading", "#currencypairs", "#learntotrade"],
        summary=("Lesson 1 of the Forex Trading: Beginner to Advanced series from the ShinobiMaster Trading Academy. "
                 "Learn what the foreign exchange market is, why currencies always trade in pairs, how big the "
                 "market is according to the BIS Triennial Survey, which currencies and pairs dominate, who the "
                 "real players are, and where retail traders fit in. Every price is an illustrative example. "
                 "Education, not financial advice."),
        objectives=["What forex is, in plain English",
                    "Why currencies always trade in pairs",
                    "How big the market is (BIS 2025 survey)",
                    "The most traded currencies and pairs",
                    "Who trades forex, and why",
                    "Where retail traders fit in, honestly"],
        facts_checked="2026-12-06",
        sources=[_BIS_QR, _BIS_COM, _BIS_PR, _CFTC_ADV, _NFA_GUIDE, _OANDA_HOURS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_UPTREND, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Every time someone pays for a holiday abroad, a company buys parts from another country, "
                              "or a fund buys foreign shares, one currency gets swapped for another."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="All of those swaps together make the biggest financial market in the world: the foreign "
                              "exchange market, or forex for short."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to the first lesson of a brand new series: Forex Trading, from beginner to "
                              "advanced. Today, what forex is, why currencies come in pairs, and who really trades them."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what forex actually is, in plain English, with no jargon.",
                     show="What forex is, in plain English"),
                dict(say="Then why currencies always trade in pairs, and how to read a pair's name.",
                     show="Why currencies trade in pairs"),
                dict(say="Next, how big this market really is, using the official survey numbers.",
                     show="How big the market is"),
                dict(say="Then the most traded currencies and pairs, and the people and firms behind the trades.",
                     show="The main currencies, pairs and players"),
                dict(say="And finally, where retail traders like you and me fit in, honestly, plus a short quiz.",
                     show="Where retail traders fit in, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="One honest note before we begin. This series is education, not financial advice.",
                     show="Education, not financial advice"),
                dict(say="Every price you see in these lessons is an illustrative example. It's not today's rate, and "
                         "it's not a forecast.", show="Prices are illustrative, not today's rates"),
                dict(say="Retail forex is usually traded with leverage, so losses can come fast. Most retail forex "
                         "traders lose money.", show="Leverage: losses can come fast"),
                dict(say="So we'll go slowly, build the basics properly, and always put risk first.",
                     show="Basics first, risk first"),
            ]),
            dict(id="what", chapter="What forex is", kind="cards", heading="What forex is", segs=[
                dict(say="Forex stands for foreign exchange. It's simply the buying of one currency with another.",
                     show="FOREX = FOReign EXchange"),
                dict(say="A currency is the money a country or region uses: the US dollar, the euro, the Japanese yen, "
                         "the British pound, and many more.", show="Currencies: USD, EUR, JPY, GBP ..."),
                dict(say="The price of one currency in another is called an exchange rate. It tells you how much of "
                         "one money you need to buy one unit of the other.",
                     show="EXCHANGE RATE: the price of one money in another"),
                dict(say="Exchange rates move all the time, because people and companies keep changing how much of "
                         "each currency they want.", show="Rates move as demand changes"),
                dict(say="Unlike shares, there's no single central exchange. Forex trades over the counter, which "
                         "means directly between banks, dealers and their customers.",
                     show="OVER THE COUNTER: no single central exchange"),
                dict(say="We touched on forex in our Start Here lessons, next to commodities and crypto. This series goes much "
                         "deeper.", show="First met in Start Here"),
            ]),
            dict(id="pairs", chapter="Always in pairs", kind="cards", fixed=True,
                 heading="Currencies always come in pairs", segs=[
                     dict(say="Here's the key idea. You can't just buy currency on its own. Every trade swaps one "
                              "currency for another, so prices are always shown as a pair.",
                          show="Every trade swaps one currency for another"),
                     dict(say="A pair is written like this: E U R slash U S D, the euro against the US dollar.",
                          show="EUR/USD = euro vs US dollar"),
                     dict(say="The first currency is the one you're pricing. The second is the money you price it in. "
                              "We'll name these two parts properly in the next lesson.",
                          show="First = what you price. Second = priced in."),
                     dict(say="Each currency has a three letter code. U S D is the US dollar, E U R the euro, J P Y the "
                              "yen, G B P the pound, and C H F the Swiss franc.",
                          show="3-letter codes: USD EUR JPY GBP CHF"),
                     dict(say="So when you buy one pair, you're buying the first currency and selling the second, both "
                              "at the same time.", show="Buy the pair = buy the 1st, sell the 2nd"),
                 ]),
            dict(id="tourist", chapter="A tourist's exchange", kind="flow", fixed=True,
                 heading="A tourist's exchange (example)",
                 nodes=[("You have", "1,000 USD"), ("Rate", "1.10 USD per EUR"), ("You get", "909.09 EUR"),
                        ("Rate moves", "Euro gets dearer"), ("Same idea", "Traders do this")],
                 segs=[
                     dict(upto=0, say="Let's start with something everyone knows: changing money for a trip. Example "
                                      "numbers only. You have one thousand US dollars."),
                     dict(upto=1, say="Say the illustrative rate is one euro for one dollar and ten cents."),
                     dict(upto=2, say="One thousand divided by one point one is about nine hundred and nine euros, "
                                      "before any fees the exchange office charges."),
                     dict(upto=3, say="If the euro later costs more dollars, the same thousand dollars buys fewer euros. "
                                      "The euro got stronger, and the dollar got weaker."),
                     dict(upto=4, say="A forex trader does the same swap, but for a different reason. Not for a holiday, "
                                      "but to try to profit from the change in the rate."),
                     dict(upto=4, note="A rate is the price of one money in another.",
                          say="So at its heart, forex is just this: one money priced in another, and that price "
                              "moving over time."),
                 ]),
            dict(id="size", chapter="How big it is", kind="cards", fixed=True,
                 heading="How big forex is (BIS survey)", segs=[
                     dict(say="How big is this market? The best source is the Bank for International Settlements, "
                              "the B I S. Every three years it runs a big survey of foreign exchange trading.",
                          show="BIS Triennial Survey: every 3 years"),
                     dict(say="In its April twenty twenty five survey, foreign exchange turnover averaged about nine and "
                              "a half trillion dollars a day.", show="About $9.5 trillion a day (April 2025, BIS)"),
                     dict(say="That's up about twenty seven percent from the twenty twenty two survey. The next survey "
                              "is due in twenty twenty eight.", show="Up about 27% from 2022"),
                     dict(say="Turnover means the total value of all trades, counted on one side. It's a measure of "
                              "activity, not of money anyone made.", show="TURNOVER: total value traded"),
                     dict(say="These numbers change with every survey, so treat them as a snapshot, as of the latest "
                              "survey at the time of recording.", show="A snapshot that changes every survey"),
                 ]),
            dict(id="currencies", chapter="The main currencies", kind="compare", fixed=True,
                 heading="Share of all trades (BIS, April 2025)",
                 cols=["Currency", "Code", "On one side of"],
                 rows=[["US dollar", "USD", "89.2% of trades"],
                       ["Euro", "EUR", "28.9%"],
                       ["Japanese yen", "JPY", "16.8%"],
                       ["British pound", "GBP", "10.2%"],
                       ["Chinese renminbi", "CNY", "8.5%"],
                       ["Swiss franc", "CHF", "6.4%"]],
                 segs=[
                     dict(rows=0, say="Which currencies get traded most? Here are the B I S numbers from the twenty "
                                      "twenty five survey."),
                     dict(rows=1, say="The US dollar was on one side of about eighty nine percent of all trades. It's "
                                      "the centre of the whole market."),
                     dict(rows=3, say="Next come the euro, at about twenty nine percent, and the Japanese yen, at about "
                                      "seventeen percent."),
                     dict(rows=6, say="Then the British pound at about ten percent, the Chinese renminbi at eight and a "
                                      "half, and the Swiss franc at about six and a half."),
                     dict(rows=6, say="Wait, those add up to more than one hundred percent. That's right. Every trade "
                                      "has two currencies, so all the shares together add up to two hundred percent."),
                 ]),
            dict(id="toppairs", chapter="The most traded pairs", kind="cards", heading="The most traded pairs",
                 segs=[
                     dict(say="Now the pairs themselves.", show=None),
                     dict(say="The euro against the dollar, E U R U S D, is the most traded pair in the world.",
                          show="#1: EUR/USD"),
                     dict(say="Next comes the dollar against the yen, U S D J P Y.", show="#2: USD/JPY"),
                     dict(say="And according to the B I S, all ten of the most traded pairs include the US dollar.",
                          show="All top-10 pairs include the US dollar"),
                     dict(say="Pairs with lots of trading usually have smaller costs, because many buyers and sellers "
                              "are always around. We'll sort pairs into majors, minors and exotics in a later lesson.",
                          show="Busy pairs tend to cost less to trade"),
                 ]),
            dict(id="where", chapter="Where it trades", kind="cards", fixed=True, heading="Where forex trades",
                 segs=[
                     dict(say="Because there's no central exchange, forex trades through a worldwide network of banks "
                              "and dealers, linked by electronic systems.", show="A worldwide network, not one exchange"),
                     dict(say="The B I S also counts where the trading desks sit. The United Kingdom is the biggest "
                              "centre, with about thirty eight percent of trading.",
                          show="United Kingdom: about 38%"),
                     dict(say="The United States is second, with about nineteen percent. Singapore and Hong Kong come "
                              "next.", show="United States: about 19%"),
                     dict(say="Together, those top four centres handle about three quarters of all forex trading.",
                          show="Top 4 centres: about 75%"),
                     dict(say="And because these centres sit in different time zones, the market runs around the clock "
                              "on weekdays. We covered trading sessions in our Start Here lessons.",
                          show="Around the clock on weekdays (see Start Here)"),
                 ]),
            dict(id="who", chapter="Who trades forex", kind="compare",
                 heading="Who trades forex, and why",
                 cols=["Who", "Main reason"],
                 rows=[["Banks and dealers", "Make prices, handle client orders"],
                       ["Companies", "Pay for imports, protect sales abroad"],
                       ["Funds and investors", "Buy foreign assets, manage risk"],
                       ["Central banks", "Manage reserves, sometimes step in"],
                       ["Retail traders", "Speculate on price moves"]],
                 segs=[
                     dict(rows=0, say="So who's on the other side of all these trades? Here are the main groups."),
                     dict(rows=1, say="Big banks and dealers sit at the centre. They quote prices to everyone else and "
                                      "handle their clients' orders."),
                     dict(rows=2, say="Companies need foreign money to pay suppliers abroad, and they often lock in rates "
                                      "to protect sales they make in other countries. That's called hedging."),
                     dict(rows=3, say="Funds and investors swap currencies to buy foreign shares and bonds, and to manage "
                                      "the currency risk that comes with them."),
                     dict(rows=4, say="Central banks, like the US Federal Reserve, manage their country's reserves, and "
                                      "sometimes trade to influence their own currency."),
                     dict(rows=5, say="And then there are retail traders, people like us, trading through a broker to "
                                      "speculate on price moves. We're a small part of the whole."),
                 ]),
            dict(id="turnover", chapter="What the turnover is", kind="compare", fixed=True,
                 heading="Turnover by type (BIS, 2025)",
                 cols=["Type of trade", "What it is", "Share"],
                 rows=[["FX swaps", "Swap now, swap back later", "about 42%"],
                       ["Spot", "A simple exchange, now", "about 31%"],
                       ["Outright forwards", "A rate fixed for a later date", "about 19%"]],
                 segs=[
                     dict(rows=0, say="Here's something many forex videos leave out. Most of that nine and a half "
                                      "trillion is not people trading charts."),
                     dict(rows=1, say="The biggest piece is F X swaps, about forty two percent. Two sides swap "
                                      "currencies now and agree to swap them back later. Banks and companies use "
                                      "them to manage cash."),
                     dict(rows=2, say="Spot trading, a simple exchange at today's price, is about thirty one percent."),
                     dict(rows=3, say="Outright forwards, where a rate is fixed today for a future date, are about "
                                      "nineteen percent. Companies use them to protect future payments."),
                     dict(rows=3, say="So the giant headline number is mostly banks, companies and funds managing money. "
                                      "Retail speculation is only a small slice of it."),
                 ]),
            dict(id="retail", chapter="How retail traders trade", kind="cards", fixed=True,
                 heading="How retail traders get access", segs=[
                     dict(say="So how does an ordinary person trade forex? Through a broker, as we covered in our Start Here lessons.", show="Through a broker (see Start Here)"),
                     dict(say="Retail traders usually don't take delivery of any currency. Positions are rolled from day "
                              "to day, and you simply gain or lose the difference in price.",
                          show="No delivery: you gain or lose the difference"),
                     dict(say="In the United States, a firm that offers retail forex must be registered with the C F T C "
                              "as a futures commission merchant or retail foreign exchange dealer, and be an N F A "
                              "member.", show="US: CFTC-registered + NFA member"),
                     dict(say="In Europe and the UK, retail forex is usually offered as contracts for difference, or "
                              "spread bets in the UK, with their own rules.", show="EU/UK: often CFDs or spread bets"),
                     dict(say="The retail forex week runs roughly from Sunday five p.m. to Friday five p.m., New York "
                              "time. Check your broker's exact hours.", show="About Sun 5 pm - Fri 5 pm ET"),
                 ]),
            dict(id="moves", chapter="Why rates move", kind="cards", heading="Why exchange rates move", segs=[
                dict(say="Why do exchange rates move at all? Here's the short version. We'll go deeper later in the "
                         "series.", show=None),
                dict(say="Interest rates matter a lot. Money tends to flow toward currencies that pay more, so central "
                         "bank decisions can move a pair.", show="Interest rates and central banks"),
                dict(say="Economic news, like jobs and inflation reports, changes what people expect, and prices "
                         "adjust.", show="Economic news and surprises"),
                dict(say="Trade and investment flows matter too. A country that sells lots abroad receives foreign "
                         "money that has to be exchanged.", show="Trade and investment flows"),
                dict(say="And risk mood. When markets get nervous, money often moves into currencies seen as safer. "
                         "These are tendencies, not rules.", show="Risk mood: tendencies, not rules"),
            ]),
            dict(id="truth", chapter="The honest truth", kind="cards", fixed=True, heading="The honest truth",
                 segs=[
                     dict(say="Now the honest part, before you trade a single pair.", show=None),
                     dict(say="Most retail forex traders lose money. The C F T C says about two out of three retail "
                              "forex traders end each quarter in the red.",
                          show="About 2 in 3 end each quarter in the red (CFTC)"),
                     dict(say="Leverage makes small price moves count for a lot. That cuts both ways, and it's the "
                              "main reason accounts get wiped out.", show="Leverage cuts both ways"),
                     dict(say="Forex also attracts scams: guaranteed returns, secret signals, and unregistered firms. "
                              "We'll cover how to check a broker later in this series.",
                          show="Beware guaranteed returns and secret signals"),
                     dict(say="None of that means you can't learn it. It means you learn it properly, practise on a "
                              "demo account, and keep your risk small.", show="Learn properly, demo first, risk small"),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="In the pair EUR/USD, buying the pair means you...",
                          options=["Buy USD, sell EUR", "Buy EUR, sell USD", "Buy both"], answer=1, tag="PAIRS"),
                     dict(text="Every trade has two currencies. All currency shares add up to...",
                          options=["100%", "150%", "200%"], answer=2, tag="THE BIS SHARES"),
                     dict(text="What is the biggest part of daily forex turnover?",
                          options=["FX swaps", "Retail spot trading", "Crypto"], answer=0, tag="TURNOVER"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In the pair E U R slash U S D, what does buying the pair mean? A, "
                             "you buy dollars and sell euros. B, you buy euros and sell dollars. Or C, you buy both.",
                          "The answer is B. You buy euros and sell dollars.",
                          "Buying a pair always means buying the first currency and selling the second, at the same "
                          "time.") +
                       _q(1, "Question two. Every trade has two currencies. So all the currency shares in the B I S survey "
                             "add up to how much? A, one hundred percent. B, one hundred and fifty. Or C, two hundred.",
                          "The answer is C, two hundred percent.",
                          "Each trade is counted once for each of its two currencies, so the shares add up to two "
                          "hundred percent.") +
                       _q(2, "Question three. What is the biggest part of daily forex turnover? A, F X swaps. B, retail "
                             "spot trading. Or C, crypto.",
                          "The answer is A, F X swaps.",
                          "F X swaps were about forty two percent of turnover in twenty twenty five. Retail spot "
                          "trading is only a small slice.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Forex is the exchange of one currency for another. The exchange rate is the price of one "
                         "money in another.", show="Forex: one money priced in another"),
                dict(say="Currencies always trade in pairs. Buying a pair means buying the first and selling the "
                         "second.", show="Buy the pair = buy 1st, sell 2nd"),
                dict(say="The B I S measured about nine and a half trillion dollars a day in April twenty twenty five, "
                         "with the dollar on one side of about eighty nine percent of trades.",
                     show="About $9.5 trillion a day; USD in ~89%"),
                dict(say="Most of that is banks, companies and funds. Retail traders are a small slice.",
                     show="Mostly banks, firms and funds"),
                dict(say="Most retail traders lose money, so learn properly and keep risk small.",
                     show="Learn first, keep risk small"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next forex lesson, we'll learn to read a price properly: Reading a Forex Quote: Base, "
                         "Quote, Bid, Ask, Spread.", show="Next: Reading a Forex Quote"),
                dict(say="Every lesson in this series is in the Forex Trading: Beginner to Advanced playlist, in order.",
                     show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in forex lesson two.", show="See you in lesson 2"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-97  (topic 536)
    "a97_reading_forex_quote": dict(
        code="A-97", track="A", topics=[536], playlist=FOREX,
        title="Reading a Forex Quote: Base, Quote, Bid, Ask, Spread",
        titles=["How to Read a Forex Quote: Base and Quote Currency, Bid, Ask and Spread (Forex Lesson 2)",
                "Forex Quotes Explained for Beginners: What EUR/USD 1.1000 Really Means",
                "Base vs Quote Currency, Bid vs Ask, and What the Spread Costs You in Forex"],
        thumb=("READING A", "FOREX QUOTE", "BID / ASK"), thumb_tag="FOREX LESSON 2",
        thumb_setup="sr_bounce", panel_tag="FOREX\nlesson 2",
        level="Forex Trading - lesson 2", seo_setup=None,
        extra_tags=["how to read a forex quote", "base currency and quote currency", "forex bid and ask",
                    "forex spread explained", "eur/usd quote explained", "buying and selling currency pairs",
                    "forex for beginners", "what is the spread in forex", "direct and indirect quotes"],
        hashtags=["#forex", "#forextrading", "#spread", "#learntotrade"],
        summary=("Lesson 2 of the Forex Trading: Beginner to Advanced series from the ShinobiMaster Trading Academy. "
                 "Learn to read any forex quote: the base and quote currency, what a rising or falling pair means, "
                 "what buying and selling a pair really does, the bid and the ask, and how to turn the spread into "
                 "a cost in money, with worked example numbers. All prices are illustrative, not today's rates. "
                 "Education, not financial advice."),
        objectives=["Base currency and quote currency",
                    "What a rising or falling pair means",
                    "What buying or selling a pair really does",
                    "Bid, ask and the spread",
                    "Turning the spread into a cost in money",
                    "Common mistakes, a routine and a quiz"],
        facts_checked="2026-12-06",
        sources=[_OANDA_PIP, _BABY_LOTS, _BIS_COM, _OANDA_HOURS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_RANGE, noise=0.01,
                 segs=[
                     dict(upto=14, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="E U R slash U S D, one point one zero zero zero. To a beginner, that's just a string of "
                              "letters and numbers."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="But that one line tells you exactly what you're buying, what you're paying with, and how "
                              "much. And the two prices next to it tell you what every trade costs before it starts."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the forex series. Today, how to read a forex quote: base, quote, bid, ask "
                              "and spread."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the two currencies in every pair: the base and the quote.",
                     show="Base currency and quote currency"),
                dict(say="Then what it means when a pair's price rises or falls.",
                     show="What a rising or falling pair means"),
                dict(say="Next, what buying or selling a pair really does with your money.",
                     show="What buying or selling a pair does"),
                dict(say="Then the bid, the ask and the spread, and how to turn the spread into a cost in dollars.",
                     show="Bid, ask, spread, and its cost"),
                dict(say="And finally, the common mistakes, a quote reading routine, and a quiz.",
                     show="Mistakes, a routine, and a quiz"),
            ]),
            dict(id="basequote", chapter="Base and quote", kind="cards", fixed=True,
                 heading="Base and quote currency", segs=[
                     dict(say="Every pair has two parts. The first currency is called the base currency. The second "
                              "is called the quote currency.", show="EUR/USD: EUR = base, USD = quote"),
                     dict(say="The price always tells you how much of the quote currency you need to buy one unit of "
                              "the base currency.", show="Price = quote money for 1 unit of base"),
                     dict(say="So if E U R U S D is one point one zero zero zero, one euro costs one dollar and ten "
                              "cents. Illustrative price, not today's rate.", show="EUR/USD 1.1000: 1 euro = $1.10"),
                     dict(say="The base is always one unit. The quote currency is the money the price is counted in.",
                          show="Base = 1 unit. Quote = what it costs."),
                     dict(say="Profits and losses on a pair are first counted in the quote currency. That matters a "
                              "lot when we work out pip values in the next lesson.",
                          show="P&L is counted in the quote currency"),
                 ]),
            dict(id="direction", chapter="When a pair rises", kind="pattern", path=_UPTREND, noise=0.012, fixed=True,
                 heading="EUR/USD RISING (EXAMPLE)",
                 marks=[dict(kind="hline", y=0.22, label="1.0800", color="muted", phase=1),
                        dict(kind="hline", y=0.72, label="1.1000", color="muted", phase=2),
                        dict(kind="text", x=17, y=0.16, text="EURO STRONGER, DOLLAR WEAKER", color="up", phase=3)],
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's an illustrative chart of E U R U S D. It starts at an example price of one point "
                              "zero eight."),
                     dict(upto=32, phase=2,
                          say="Then it climbs to one point one zero. One euro used to cost one dollar and eight cents. "
                              "Now it costs one dollar and ten cents."),
                     dict(upto=32, phase=3,
                          say="So a rising pair means the base currency got stronger against the quote currency. Here, "
                              "the euro got stronger, and the dollar got weaker."),
                     dict(upto=32, phase=3,
                          say="A falling pair means the opposite: the base got weaker, or the quote got stronger. A "
                              "chart of a pair always shows one currency measured in the other."),
                 ]),
            dict(id="buysell", chapter="Buying and selling a pair", kind="compare",
                 heading="Buying vs selling a pair",
                 cols=["", "Buy EUR/USD", "Sell EUR/USD"],
                 rows=[["You buy", "Euros", "US dollars"],
                       ["You sell", "US dollars", "Euros"],
                       ["Also called", "Going long", "Going short"],
                       ["You gain if", "The pair rises", "The pair falls"],
                       ["You lose if", "The pair falls", "The pair rises"]],
                 segs=[
                     dict(rows=0, say="Now what happens when you trade a pair. In forex, buying and selling are two "
                                      "sides of the same swap."),
                     dict(rows=2, say="When you buy E U R U S D, you buy euros and sell dollars. When you sell it, you "
                                      "sell euros and buy dollars."),
                     dict(rows=3, say="Buying is called going long, and selling first is called going short. We covered "
                                      "long and short in the Start Here lessons."),
                     dict(rows=4, say="A long position gains when the pair rises. A short gains when the pair falls."),
                     dict(rows=5, say="And of course, each one loses when the pair moves the other way. In forex, going "
                                      "short is as normal as going long, because you're always selling one currency to "
                                      "buy another."),
                 ]),
            dict(id="inverse", chapter="Flipping a pair", kind="cards", fixed=True,
                 heading="Flipping a pair (example numbers)", segs=[
                     dict(say="Some pairs have the dollar first, like U S D J P Y, the dollar against the yen.",
                          show="USD/JPY: USD = base, JPY = quote"),
                     dict(say="At an illustrative price of one hundred fifty, one dollar costs one hundred fifty yen.",
                          show="USD/JPY 150.00: $1 = 150 yen"),
                     dict(say="Flip it around, and one yen costs one divided by one hundred fifty dollars, about zero "
                              "point zero zero six seven. Same information, just turned upside down.",
                          show="1 yen = 1 / 150 = about $0.0067"),
                     dict(say="The market uses one standard way to write each pair. You'll see U S D J P Y, not J P Y "
                              "U S D, and E U R U S D, not U S D E U R.",
                          show="Each pair has one standard order"),
                     dict(say="So always check which currency is first. Buying U S D J P Y means buying dollars, while "
                              "buying E U R U S D means selling dollars.", show="Check which currency comes first"),
                 ]),
            dict(id="bidask", chapter="Bid and ask", kind="cards", fixed=True,
                 heading="Bid and ask (example numbers)", segs=[
                     dict(say="Your broker always shows two prices for a pair. We met them in our Start Here lessons: the bid and "
                              "the ask.", show="Two prices: bid and ask (see Start Here)"),
                     dict(say="The bid is the price you can sell at. The ask is the price you can buy at. The ask is "
                              "always a little higher.", show="BID = you sell.  ASK = you buy."),
                     dict(say="Say E U R U S D shows a bid of one point one zero zero zero zero, and an ask of one point "
                              "one zero zero one two. Illustrative prices only.",
                          show="Bid 1.10000  /  Ask 1.10012"),
                     dict(say="Notice the five decimals. Many platforms show a fifth decimal, a tiny fraction that we'll "
                              "name in the next lesson.", show="Many platforms show 5 decimals"),
                     dict(say="The gap between the two prices is the spread. It's one of the main costs of trading "
                              "forex.", show="SPREAD = ask - bid"),
                 ]),
            dict(id="spreadchart", chapter="The spread on a chart", kind="pattern", path=_RANGE, noise=0.01,
                 fixed=True, heading="BID, ASK AND THE SPREAD",
                 marks=[dict(kind="hline", y=0.62, x0=21, label="ASK 1.10012", color="entry", phase=1),
                        dict(kind="hline", y=0.56, x0=21, label="BID 1.10000", color="stop", phase=1),
                        dict(kind="zone", y0=0.56, y1=0.62, x0=21, x1=28, label="SPREAD 1.2 PIPS", color="accent",
                             phase=2)],
                 segs=[
                     dict(upto=24, phase=1,
                          say="Here are the same two prices on an illustrative chart. The gap is drawn much bigger than "
                              "it really is, so you can see it."),
                     dict(upto=28, phase=2,
                          say="One point one zero zero one two minus one point one zero zero zero zero is zero point zero "
                              "zero zero one two. Forex traders call that one point two pips."),
                     dict(upto=28, phase=2,
                          say="A pip is the standard small step in a pair's price. For E U R U S D it's the fourth "
                              "decimal. The full story of pips is the next lesson."),
                     dict(upto=28, phase=2,
                          say="Every buyer pays the higher price, and every seller gets the lower one. That gap is how the "
                              "dealer or broker gets paid, and you pay it on every trade."),
                 ]),
            dict(id="spreadcost", chapter="What the spread costs", kind="compare", fixed=True,
                 heading="A 1.2-pip spread on EUR/USD",
                 cols=["Units traded", "Spread x units", "Cost"],
                 rows=[["1,000 euros", "1,000 x 0.00012", "$0.12"],
                       ["10,000 euros", "10,000 x 0.00012", "$1.20"],
                       ["100,000 euros", "100,000 x 0.00012", "$12.00"]],
                 segs=[
                     dict(rows=0, say="How much does that spread cost in money? Multiply the spread by the number of "
                                      "units of the base currency you trade. Example numbers only."),
                     dict(rows=1, say="On one thousand euros, zero point zero zero zero one two times one thousand is "
                                      "twelve cents."),
                     dict(rows=2, say="On ten thousand euros, it's one dollar and twenty cents."),
                     dict(rows=3, say="On one hundred thousand euros, it's twelve dollars."),
                     dict(rows=3, say="The answer comes out in dollars because the dollar is the quote currency here. "
                                      "The bigger your trade, the bigger the cost, and you pay it whether the trade wins "
                                      "or loses."),
                 ]),
            dict(id="behind", chapter="You start a little behind", kind="flow", fixed=True,
                 heading="You start a little behind",
                 nodes=[("Buy", "At ask 1.10012"), ("Value now", "At bid 1.10000"), ("Behind", "-1.2 pips = -$1.20"),
                        ("Break even", "Bid rises 1.2 pips")],
                 segs=[
                     dict(upto=0, say="Here's what the spread means in practice. Example numbers. You buy ten thousand "
                                      "euros of E U R U S D at the ask, one point one zero zero one two."),
                     dict(upto=1, say="The moment you're in, your trade is valued at the price you could sell at, the "
                                      "bid: one point one zero zero zero zero."),
                     dict(upto=2, say="So you start one point two pips behind. On ten thousand euros, that's minus one "
                                      "dollar twenty, before anything has moved."),
                     dict(upto=3, say="To break even, the bid has to rise by the whole spread, back to the price you "
                                      "paid."),
                     dict(upto=3, note="Every trade starts at minus the spread.",
                          say="That's why traders who make lots of small trades care so much about the spread. It's "
                              "paid again on every single trade."),
                 ]),
            dict(id="screen", chapter="Reading a quote screen", kind="compare", fixed=True,
                 heading="Reading a quote screen (example)",
                 cols=["Pair", "Bid", "Ask", "Spread"],
                 rows=[["EUR/USD", "1.10000", "1.10012", "1.2 pips"],
                       ["GBP/USD", "1.24990", "1.25005", "1.5 pips"],
                       ["USD/JPY", "149.995", "150.010", "1.5 pips"]],
                 segs=[
                     dict(rows=0, say="Let's read a small quote screen together. Illustrative prices only, not today's "
                                      "rates or spreads."),
                     dict(rows=1, say="E U R U S D: bid one point one zero zero zero zero, ask one point one zero zero "
                                      "one two. The spread is one point two pips."),
                     dict(rows=2, say="G B P U S D, the pound against the dollar: bid one point two four nine nine zero, "
                                      "ask one point two five zero zero five. A spread of one point five pips."),
                     dict(rows=3, say="U S D J P Y: bid one four nine point nine nine five, ask one fifty point zero one "
                                      "zero. Yen pairs show fewer decimals, and a pip there is the second decimal. So "
                                      "this spread is also one point five pips."),
                     dict(rows=3, say="On ten thousand dollars of U S D J P Y, that spread is one hundred fifty yen, "
                                      "which is one dollar at a price of one hundred fifty."),
                 ]),
            dict(id="widen", chapter="When spreads widen", kind="cards", heading="When spreads get wider", segs=[
                dict(say="Spreads are not fixed. Most brokers show a spread that changes all day.",
                     show="Most spreads change all day"),
                dict(say="They tend to widen when trading is thin, for example around the daily rollover in the late "
                         "New York afternoon, or when big markets are closed.", show="Thin trading: wider spreads"),
                dict(say="They can jump around big news releases, like jobs or inflation reports. We'll cover news days "
                         "later in the series.", show="Big news: spreads can jump"),
                dict(say="Less traded pairs usually have wider spreads than the big ones like E U R U S D.",
                     show="Less traded pairs: wider spreads"),
                dict(say="Some brokers charge a commission as well as, or instead of, a wide spread. Check your broker's "
                         "full cost, not just the headline spread.", show="Check spread AND commission"),
            ]),
            dict(id="charts", chapter="Which price the chart shows", kind="cards",
                 heading="Which price your chart shows", segs=[
                     dict(say="Here's a detail that catches many beginners out.", show=None),
                     dict(say="A chart usually draws one price, not both. Platforms differ: some draw the bid, some the "
                              "middle price. Check your platform's settings.", show="A chart usually shows ONE price"),
                     dict(say="If your chart shows the bid, a buy order fills at the ask, a little above the line you "
                              "see.", show="Buys fill at the ask, above a bid chart"),
                     dict(say="And a buy stop or a sell stop can be triggered by the other price, not the one on your "
                              "chart. When the spread widens, that difference grows.",
                          show="Stops can trigger on the other price"),
                     dict(say="So when you plan a stop, leave a little room for the spread, especially at quiet or "
                              "news-heavy times.", show="Leave room for the spread"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the quote reading mistakes beginners make most often.", show=None),
                dict(say="One: mixing up base and quote. Remember, the price is always quote money for one unit of "
                         "base.", show="1. Mixing up base and quote"),
                dict(say="Two: forgetting that buying a dollar-second pair means selling dollars.",
                     show="2. Forgetting you sell the second currency"),
                dict(say="Three: thinking a trade starts at zero. It starts at minus the spread.",
                     show="3. Ignoring that you start behind"),
                dict(say="Four: reading a yen pair with four decimals. Yen pairs use fewer decimals, so a pip is the "
                         "second decimal.", show="4. Reading yen pairs like EUR/USD"),
                dict(say="Five: trading when spreads are wide, like right at news time, without noticing.",
                     show="5. Not checking the spread first"),
            ]),
            dict(id="routine", chapter="A quote reading routine", kind="flow", heading="A quote reading routine",
                 nodes=[("Name", "Base / quote"), ("Direction", "Buy or sell?"), ("Spread", "Ask minus bid"),
                        ("Cost", "Spread x units"), ("Check", "Right price, time")],
                 segs=[
                     dict(upto=0, say="Here's a short routine for any pair. First, name it: which is the base, and which "
                                      "is the quote?"),
                     dict(upto=1, say="Second, say what your trade does. Buying means buying the base and selling the "
                                      "quote. Selling is the opposite."),
                     dict(upto=2, say="Third, read the spread: the ask minus the bid, in pips."),
                     dict(upto=3, say="Fourth, turn it into money: the spread times your units, in the quote currency."),
                     dict(upto=4, say="And fifth, check the timing. Is the spread normal right now, or is it wide because "
                                      "of news or a quiet market?"),
                     dict(upto=4, note="Practise on a demo account first. This is education, not financial advice.",
                          say="Practise this on a demo account until it's automatic. It takes ten seconds, and it stops "
                              "the most common beginner mistakes."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="In USD/JPY, which currency is the base?",
                          options=["JPY", "USD", "Neither"], answer=1, tag="BASE AND QUOTE"),
                     dict(text="Bid 1.10000, ask 1.10012. How many pips is the spread?",
                          options=["12 pips", "0.12 pips", "1.2 pips"], answer=2, tag="THE SPREAD"),
                     dict(text="EUR/USD rises from 1.0800 to 1.1000. What happened?",
                          options=["Euro stronger", "Dollar stronger", "Nothing"], answer=0, tag="DIRECTION"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. In U S D J P Y, which currency is the base? A, the yen. B, the US "
                             "dollar. Or C, neither.",
                          "The answer is B, the US dollar.",
                          "The first currency is always the base. U S D J P Y shows how many yen one dollar costs.") +
                       _q(1, "Question two. The bid is one point one zero zero zero zero, and the ask is one point one "
                             "zero zero one two. How many pips is the spread? A, twelve pips. B, zero point one two "
                             "pips. Or C, one point two pips.",
                          "The answer is C, one point two pips.",
                          "The gap is zero point zero zero zero one two. A pip is the fourth decimal, so that's one point "
                          "two pips.") +
                       _q(2, "Question three. E U R U S D rises from one point zero eight to one point one zero. What "
                             "happened? A, the euro got stronger. B, the dollar got stronger. Or C, nothing changed.",
                          "The answer is A, the euro got stronger.",
                          "One euro now costs more dollars, so the base, the euro, gained against the quote, the "
                          "dollar.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The first currency is the base, the second is the quote. The price is quote money for one "
                         "unit of base.", show="Price = quote money for 1 base"),
                dict(say="A rising pair means the base got stronger. Buying a pair means buying the base and selling "
                         "the quote.", show="Rising pair = stronger base"),
                dict(say="You buy at the ask and sell at the bid. The gap is the spread.",
                     show="Buy at the ask, sell at the bid"),
                dict(say="Spread times units gives the cost, in the quote currency. Every trade starts that far behind.",
                     show="Spread x units = cost"),
                dict(say="Spreads widen at quiet times and around news, so check them first.",
                     show="Check the spread before you trade"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next forex lesson, we'll measure every price move properly: Pips, Pipettes and Pip "
                         "Value.", show="Next: Pips, Pipettes and Pip Value"),
                dict(say="Every lesson in this series is in the Forex Trading: Beginner to Advanced playlist, in order.",
                     show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in forex lesson three.", show="See you in lesson 3"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-98  (topic 537)
    "a98_pips_pipettes_pip_value": dict(
        code="A-98", track="A", topics=[537], playlist=FOREX,
        title="Pips, Pipettes and Pip Value",
        titles=["Pips, Pipettes and Pip Value Explained: How to Count Forex Profit and Loss (Forex Lesson 3)",
                "What Is a Pip in Forex? Pip Value on EUR/USD, USD/JPY and Cross Pairs, With Examples",
                "How Much Is One Pip Worth? The Pip Value Formula for Forex Beginners"],
        thumb=("PIPS &", "PIP VALUE", "EXPLAINED"), thumb_tag="FOREX LESSON 3",
        thumb_setup="impulse", panel_tag="FOREX\nlesson 3",
        level="Forex Trading - lesson 3", seo_setup=None,
        extra_tags=["what is a pip", "pip value forex", "pipettes explained", "how to calculate pip value",
                    "forex profit and loss", "usd/jpy pip value", "pips for beginners", "forex pip calculator",
                    "fractional pip"],
        hashtags=["#forex", "#pips", "#forextrading", "#learntotrade"],
        summary=("Lesson 3 of the Forex Trading: Beginner to Advanced series from the ShinobiMaster Trading Academy. "
                 "Learn what a pip and a pipette are, how to count pips on normal pairs and yen pairs, the simple "
                 "pip value formula, and how to turn pips into money on EUR/USD, USD/JPY and a cross pair like "
                 "EUR/GBP, with worked wins and losses. All prices are illustrative, not today's rates. Education, "
                 "not financial advice."),
        objectives=["What a pip is, and why yen pairs differ",
                    "Pipettes: the fifth decimal",
                    "Counting pips between two prices",
                    "The pip value formula",
                    "Pip value on EUR/USD, USD/JPY and EUR/GBP",
                    "Worked wins and losses, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[_OANDA_PIP, _BABY_LOTS, _OANDA_HOURS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_WIN, noise=0.015,
                 segs=[
                     dict(upto=11, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Two traders watch the same pair move by the same amount. One makes twenty five dollars. "
                              "The other makes two thousand five hundred."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Same chart, same move. The difference is how many units each one traded, and what each "
                              "small step in price was worth to them."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the forex series. Today we learn to measure every move: pips, pipettes, "
                              "and pip value."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a pip is, and why yen pairs are different.", show="What a pip is"),
                dict(say="Then the pipette, the tiny fifth decimal you see on most platforms.",
                     show="Pipettes: the fifth decimal"),
                dict(say="Next, how to count pips between any two prices.", show="Counting pips"),
                dict(say="Then the one formula that turns pips into money, on three kinds of pair.",
                     show="The pip value formula"),
                dict(say="And finally, worked wins and losses, the common mistakes, and a quiz.",
                     show="Wins, losses, mistakes and a quiz"),
            ]),
            dict(id="pip", chapter="What a pip is", kind="cards", fixed=True, heading="What a pip is", segs=[
                dict(say="A pip is the standard small step that forex traders use to measure price moves. It's a "
                         "convention, not a law, but almost everyone uses it.", show="PIP: the standard small step"),
                dict(say="For most pairs, one pip is zero point zero zero zero one, the fourth decimal place.",
                     show="Most pairs: 1 pip = 0.0001"),
                dict(say="So if E U R U S D moves from one point one zero zero zero to one point one zero zero one, "
                         "that's one pip. Illustrative prices.", show="1.1000 to 1.1001 = 1 pip"),
                dict(say="Pairs quoted in Japanese yen are different. Their prices are bigger numbers, so one pip is "
                         "zero point zero one, the second decimal.", show="Yen pairs: 1 pip = 0.01"),
                dict(say="So if U S D J P Y moves from one hundred fifty point zero zero to one hundred fifty point "
                         "zero one, that's one pip.", show="150.00 to 150.01 = 1 pip"),
            ]),
            dict(id="pipette", chapter="Pipettes", kind="cards", fixed=True, heading="Pipettes: a tenth of a pip",
                 segs=[
                     dict(say="Most platforms show one more decimal than the pip. That extra digit is called a "
                              "pipette, or a fractional pip.", show="PIPETTE: one tenth of a pip"),
                     dict(say="On E U R U S D, prices are shown to five decimals, like one point one zero zero zero "
                              "five. On yen pairs, to three decimals.", show="EUR/USD: 5 decimals. Yen pairs: 3."),
                     dict(say="One point one zero zero zero five minus one point one zero zero zero zero is half a "
                              "pip. The last digit is the pipette.", show="1.10005 - 1.10000 = 0.5 pip"),
                     dict(say="Don't let the extra digit fool you. A move of ten in the last digit is only one pip.",
                          show="10 pipettes = 1 pip"),
                     dict(say="This is why spreads are often shown with a decimal, like one point two pips. The "
                              "point two is two pipettes.", show="1.2 pips = 1 pip + 2 pipettes"),
                 ]),
            dict(id="counting", chapter="Counting pips", kind="compare", fixed=True,
                 heading="Counting pips (example prices)",
                 cols=["Pair", "From", "To", "Pips"],
                 rows=[["EUR/USD", "1.1000", "1.1025", "25 up"],
                       ["EUR/USD", "1.10000", "1.10125", "12.5 up"],
                       ["USD/JPY", "150.00", "149.50", "50 down"],
                       ["USD/JPY", "150.000", "150.125", "12.5 up"]],
                 segs=[
                     dict(rows=0, say="Let's practise counting. Subtract the two prices, then divide by the pip size. "
                                      "Illustrative prices only."),
                     dict(rows=1, say="E U R U S D from one point one zero zero zero to one point one zero two five. "
                                      "The difference is zero point zero zero two five. Divide by zero point zero zero "
                                      "zero one: twenty five pips."),
                     dict(rows=2, say="With five decimals: one point one zero zero zero zero to one point one zero one "
                                      "two five is twelve and a half pips."),
                     dict(rows=3, say="U S D J P Y from one hundred fifty to one hundred forty nine fifty. That's zero "
                                      "point five zero, divided by zero point zero one: fifty pips, downward."),
                     dict(rows=4, say="And with three decimals: one hundred fifty to one hundred fifty point one two "
                                      "five is twelve and a half pips."),
                     dict(rows=4, say="So the method never changes. Difference, divided by the pip size. Just remember "
                                      "which pip size the pair uses."),
                 ]),
            dict(id="formula", chapter="The pip value formula", kind="flow", fixed=True,
                 heading="The pip value formula",
                 nodes=[("Units", "Of the base"), ("Pip size", "x 0.0001 or 0.01"), ("Value", "In quote money"),
                        ("Convert", "To your account")],
                 segs=[
                     dict(upto=0, say="Now the formula that turns pips into money. Start with how many units of the "
                                      "base currency you trade."),
                     dict(upto=1, say="Multiply by the pip size: zero point zero zero zero one for most pairs, or zero "
                                      "point zero one for yen pairs."),
                     dict(upto=2, say="The answer is the value of one pip, in the quote currency. That's the second "
                                      "currency in the pair."),
                     dict(upto=3, say="If your account is in a different currency, convert that amount at the matching "
                                      "exchange rate."),
                     dict(upto=3, note="Pip value = units x pip size, in the quote currency.",
                          say="That's it. Units times pip size, in the quote currency, then convert. Every pip value "
                              "example in this lesson uses exactly that."),
                 ]),
            dict(id="usdquote", chapter="Pip value on EUR/USD", kind="compare", fixed=True,
                 heading="Pip value on EUR/USD (USD account)",
                 cols=["Units of EUR", "Units x 0.0001", "1 pip is worth"],
                 rows=[["100,000", "100,000 x 0.0001", "$10.00"],
                       ["10,000", "10,000 x 0.0001", "$1.00"],
                       ["1,000", "1,000 x 0.0001", "$0.10"]],
                 segs=[
                     dict(rows=0, say="Let's use it on E U R U S D, for an account in US dollars. The dollar is the "
                                      "quote currency, so no conversion is needed."),
                     dict(rows=1, say="One hundred thousand euros times zero point zero zero zero one is ten dollars "
                                      "per pip."),
                     dict(rows=2, say="Ten thousand euros gives one dollar per pip."),
                     dict(rows=3, say="And one thousand euros gives ten cents per pip."),
                     dict(rows=3, say="Whenever the US dollar is the second currency, these values stay fixed, whatever "
                                      "the price. That makes pairs like E U R U S D and G B P U S D easy to count for a "
                                      "dollar account."),
                 ]),
            dict(id="winex", chapter="Worked example: a win", kind="pattern", path=_WIN, noise=0.015, fixed=True,
                 heading="+25 PIPS (EXAMPLE NUMBERS)",
                 marks=[dict(kind="hline", y=0.34, label="BUY 1.1000", color="entry", x0=9.5, phase=1),
                        dict(kind="hline", y=0.70, label="SELL 1.1025", color="target", x0=9.5, phase=2),
                        dict(kind="measure", x=23, y0=0.34, y1=0.70, label="+25 PIPS", phase=3)],
                 segs=[
                     dict(upto=11, phase=1,
                          say="Here's an illustrative chart with example numbers. You buy ten thousand units of E U R "
                              "U S D at one point one zero zero zero."),
                     dict(upto=28, phase=2,
                          say="Price rises, and you sell at one point one zero two five."),
                     dict(upto=28, phase=3,
                          say="That's twenty five pips. At one dollar per pip, the gain is twenty five dollars, before "
                              "the spread and any other costs."),
                     dict(upto=28, phase=3,
                          say="This is the two traders from the start. With one million units, a pip is worth one "
                              "hundred dollars, and the same move is two thousand five hundred dollars. Losses scale up "
                              "exactly the same way."),
                 ]),
            dict(id="lossex", chapter="Worked example: a loss", kind="pattern", path=_LOSS, noise=0.012, fixed=True,
                 heading="A LOSING TRADE (EXAMPLE)", marks=_loss_marks(),
                 segs=[
                     dict(upto=11, phase=1,
                          say="And here's the other side, because losses are part of every plan. You buy ten thousand "
                              "units at one point one zero zero zero, with a stop at one point zero nine eight zero."),
                     dict(upto=26, phase=2,
                          say="Price turns down and hits the stop. That's twenty pips against you."),
                     dict(upto=26, phase=2,
                          say="At one dollar per pip, the loss is twenty dollars, plus the spread. In a fast market, a "
                              "stop can also fill a little worse than its price. That's called slippage."),
                     dict(upto=26, phase=2,
                          say="Notice you knew the loss before you entered: twenty pips times one dollar. That's the "
                              "real reason to learn pip value."),
                 ]),
            dict(id="jpy", chapter="Pip value on USD/JPY", kind="cards", fixed=True,
                 heading="USD/JPY (example price 150.00)", segs=[
                     dict(say="Now a pair where the dollar comes first: U S D J P Y. Here the quote currency is the yen, "
                              "so one extra step is needed.", show="Quote currency = yen: one extra step"),
                     dict(say="One hundred thousand units times a pip size of zero point zero one is one thousand yen "
                              "per pip.", show="100,000 x 0.01 = 1,000 yen a pip"),
                     dict(say="To turn that into dollars, divide by the price. At an illustrative price of one hundred "
                              "fifty, one thousand divided by one fifty is about six dollars sixty seven.",
                          show="1,000 / 150 = about $6.67 a pip"),
                     dict(say="For one thousand units, it's ten yen per pip, or about six point seven cents.",
                          show="1,000 units: 10 yen = about $0.067"),
                     dict(say="So a pip on U S D J P Y is worth less than on E U R U S D, for the same number of units. "
                              "Always work it out, never assume ten dollars.", show="Never assume $10 a pip"),
                 ]),
            dict(id="jpyloss", chapter="A USD/JPY loss in dollars", kind="flow", fixed=True,
                 heading="A USD/JPY loss (example numbers)",
                 nodes=[("Trade", "Long 100,000 USD/JPY"), ("Move", "150.00 to 149.50"), ("Pips", "50 pips down"),
                        ("In yen", "-50,000 yen"), ("In USD", "About -$334.45")],
                 segs=[
                     dict(upto=0, say="Let's put that to work. Example numbers only. You buy one hundred thousand units "
                                      "of U S D J P Y."),
                     dict(upto=1, say="Price falls from one hundred fifty point zero zero to one hundred forty nine "
                                      "point five zero."),
                     dict(upto=2, say="That's fifty pips against you."),
                     dict(upto=3, say="Fifty pips times one thousand yen per pip is a loss of fifty thousand yen."),
                     dict(upto=4, say="Converted at the new price of one hundred forty nine point five zero, that's about "
                                      "three hundred thirty four dollars and forty five cents, before costs."),
                     dict(upto=4, note="Convert at the price when you close.",
                          say="Notice we used the closing price to convert. On a yen pair, the dollar value of a pip "
                              "shifts a little as the price moves."),
                 ]),
            dict(id="cross", chapter="Pip value on a cross pair", kind="cards", fixed=True,
                 heading="EUR/GBP (example numbers)", segs=[
                     dict(say="Some pairs don't include the dollar at all. They're called cross pairs, like E U R G B "
                              "P, the euro against the pound.", show="CROSS PAIR: no US dollar in it"),
                     dict(say="The quote currency is the pound. One hundred thousand units times zero point zero zero "
                              "zero one is ten pounds per pip.", show="100,000 x 0.0001 = 10 pounds a pip"),
                     dict(say="For a dollar account, convert pounds to dollars using G B P U S D. At an illustrative "
                              "rate of one point two five, ten pounds is twelve dollars fifty.",
                          show="10 x 1.25 = $12.50 a pip"),
                     dict(say="So the formula still works. You just need one extra rate to convert into your account "
                              "currency.", show="Same formula + one conversion"),
                     dict(say="Most platforms do this conversion for you. But knowing how it works lets you check them, "
                              "and spot a sizing mistake before it costs you.", show="Platforms convert; you check"),
                 ]),
            dict(id="changes", chapter="When pip value changes", kind="compare", fixed=True,
                 heading="Does the pip value move?",
                 cols=["Pair type", "Example", "Pip value in USD"],
                 rows=[["USD is the quote", "EUR/USD, GBP/USD", "Fixed: $10 per 100,000"],
                       ["USD is the base", "USD/JPY, USD/CAD", "Changes with the price"],
                       ["No USD (cross)", "EUR/GBP", "Changes with another rate"]],
                 segs=[
                     dict(rows=0, say="So does the value of a pip stay the same? It depends on where the dollar sits, "
                                      "for a dollar account."),
                     dict(rows=1, say="If the dollar is the quote currency, the pip value is fixed: ten dollars per one "
                                      "hundred thousand units."),
                     dict(rows=2, say="If the dollar is the base, the pip value changes with the price. On U S D J P Y "
                                      "at one fifty, it's about six sixty seven per one hundred thousand. At one twenty "
                                      "five, it would be exactly eight dollars."),
                     dict(rows=3, say="On a cross pair, it changes with the rate you use to convert, like G B P U S D "
                                      "for E U R G B P."),
                     dict(rows=3, say="For a short trade, the moves usually don't change things much. But for a big "
                              "position or a long hold, recheck the pip value."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the pip mistakes beginners make most often.", show=None),
                dict(say="One: reading the pipette as a pip. Ten in the last digit is only one pip.",
                     show="1. Counting pipettes as pips"),
                dict(say="Two: using four decimal pips on yen pairs. On yen pairs a pip is the second decimal.",
                     show="2. Wrong pip size on yen pairs"),
                dict(say="Three: assuming every pip is worth ten dollars. That's only true for one hundred thousand "
                         "units, when the dollar is the quote currency.", show="3. Assuming $10 a pip everywhere"),
                dict(say="Four: forgetting the spread and slippage. A plan in pips is a plan before costs.",
                     show="4. Forgetting costs"),
                dict(say="Five: thinking in pips, but forgetting the money. Twenty pips can be pocket change or a "
                         "painful loss, depending on your size.", show="5. Pips without the money"),
            ]),
            dict(id="routine", chapter="A pip value routine", kind="flow", heading="A pip value routine",
                 nodes=[("Pip size", "0.0001 or 0.01"), ("Units", "How many?"), ("Value", "Units x pip size"),
                        ("Convert", "To account money"), ("Stop in $", "Pips x value")],
                 segs=[
                     dict(upto=0, say="Here's a routine for every trade. First, check the pip size for the pair. Is it "
                                      "a yen pair or not?"),
                     dict(upto=1, say="Second, decide how many units you're trading."),
                     dict(upto=2, say="Third, multiply them to get the pip value in the quote currency."),
                     dict(upto=3, say="Fourth, convert it into your account currency, if needed."),
                     dict(upto=4, say="And fifth, multiply by your stop distance in pips. That's the money you could "
                                      "lose if the stop is hit, before costs."),
                     dict(upto=4, note="Know the loss in money before you enter. Education, not advice.",
                          say="Do this on a demo account until it's automatic. This is education, not financial "
                              "advice, and your broker's platform is the final word on contract details."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="USD/JPY moves from 150.00 to 149.50. How many pips?",
                          options=["5", "50", "500"], answer=1, tag="COUNT THE PIPS"),
                     dict(text="10,000 units of EUR/USD. What is one pip worth in USD?",
                          options=["$0.10", "$1.00", "$10.00"], answer=1, tag="PIP VALUE"),
                     dict(text="EUR/USD goes from 1.10000 to 1.10005. How far is that?",
                          options=["5 pips", "Half a pip", "50 pips"], answer=1, tag="PIPETTES"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. U S D J P Y moves from one hundred fifty point zero zero to one "
                             "hundred forty nine point five zero. How many pips is that? A, five. B, fifty. Or C, five "
                             "hundred.",
                          "The answer is B, fifty pips.",
                          "On yen pairs a pip is zero point zero one. Zero point five zero divided by zero point zero one "
                          "is fifty.") +
                       _q(1, "Question two. You trade ten thousand units of E U R U S D. What is one pip worth in US "
                             "dollars? A, ten cents. B, one dollar. Or C, ten dollars.",
                          "The answer is B, one dollar.",
                          "Ten thousand times zero point zero zero zero one is one dollar, because the dollar is the "
                          "quote currency.") +
                       _q(2, "Question three. E U R U S D goes from one point one zero zero zero zero to one point one "
                             "zero zero zero five. How far is that? A, five pips. B, half a pip. Or C, fifty pips.",
                          "The answer is B, half a pip.",
                          "The fifth decimal is the pipette. Five pipettes is half a pip.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A pip is zero point zero zero zero one on most pairs, and zero point zero one on yen pairs.",
                     show="Pip: 0.0001, or 0.01 on yen pairs"),
                dict(say="A pipette is a tenth of a pip, the last digit on most platforms.",
                     show="Pipette: 1/10 of a pip"),
                dict(say="Pip value is units times pip size, in the quote currency. Then convert.",
                     show="Pip value = units x pip size"),
                dict(say="On E U R U S D, one hundred thousand units is ten dollars a pip. On U S D J P Y at one fifty, "
                         "about six sixty seven.", show="EUR/USD $10. USD/JPY at 150: ~$6.67"),
                dict(say="Stop distance in pips times pip value is your risk in money, before costs.",
                     show="Stop pips x pip value = risk"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next forex lesson, we'll choose how many units to trade: Lots and Position Size: "
                         "Standard, Mini, Micro.", show="Next: Lots and Position Size"),
                dict(say="Every lesson in this series is in the Forex Trading: Beginner to Advanced playlist, in order.",
                     show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in forex lesson four.", show="See you in lesson 4"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-99  (topic 538)
    "a99_lots_position_size": dict(
        code="A-99", track="A", topics=[538], playlist=FOREX,
        title="Lots and Position Size: Standard, Mini, Micro",
        titles=["Forex Lot Sizes Explained: Standard, Mini and Micro Lots, and How to Size a Trade (Forex Lesson 4)",
                "How Many Lots Should You Trade? Forex Position Size From Your Stop, With Example Numbers",
                "Standard vs Mini vs Micro Lots in Forex: Units, Pip Value and Real Risk"],
        thumb=("STANDARD", "MINI, MICRO", "LOT SIZES"), thumb_tag="FOREX LESSON 4",
        thumb_setup="scaling_8080", panel_tag="FOREX\nlesson 4",
        level="Forex Trading - lesson 4", seo_setup=None,
        extra_tags=["forex lot size", "standard lot mini lot micro lot", "forex position size", "how many lots to trade",
                    "forex position sizing", "lot size calculator forex", "0.01 lot explained", "forex risk per trade",
                    "forex for beginners"],
        hashtags=["#forex", "#positionsizing", "#forextrading", "#learntotrade"],
        summary=("Lesson 4 of the Forex Trading: Beginner to Advanced series from the ShinobiMaster Trading Academy. "
                 "Learn what standard, mini and micro lots are, how lot sizes show up on a platform, what one lot "
                 "really controls, and how to size a forex trade from your stop and a 1% risk rule, on EUR/USD and "
                 "USD/JPY, with worked example numbers. All prices are illustrative. Education, not financial advice."),
        objectives=["What a lot is",
                    "Standard, mini, micro and nano lots",
                    "How lots appear on a platform",
                    "What one lot really controls",
                    "Sizing a trade from your stop and risk rule",
                    "Rounding, mistakes, a routine and a quiz"],
        facts_checked="2026-12-06",
        sources=[_BABY_LOTS, _OANDA_HOURS, _OANDA_PIP],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_LOSS, noise=0.012,
                 segs=[
                     dict(upto=11, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Two beginners take the same trade, with the same stop, and both get stopped out. One "
                              "loses fifty dollars. The other loses two hundred."),
                     dict(upto=26, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Same chart, same stop. The only difference is the size they chose. One worked it out. The "
                              "other guessed."),
                     dict(upto=26, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the forex series. Today, lots and position size: standard, mini and "
                              "micro, and how to choose the right size for every trade."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a lot is, and the main lot sizes.", show="What a lot is, and the main sizes"),
                dict(say="Then how lots show up on a trading platform, as decimals like zero point one.",
                     show="How lots look on a platform"),
                dict(say="Next, how much money one lot really controls.", show="What one lot really controls"),
                dict(say="Then the most important part: sizing a trade from your stop and your risk rule.",
                     show="Sizing from your stop and risk rule"),
                dict(say="And finally, rounding, common mistakes, a sizing routine, and a quiz.",
                     show="Rounding, mistakes, a routine, a quiz"),
            ]),
            dict(id="lot", chapter="What a lot is", kind="cards", fixed=True, heading="What a lot is", segs=[
                dict(say="In forex, trade size is measured in units of the base currency, the first currency in the "
                         "pair.", show="Size = units of the BASE currency"),
                dict(say="A lot is simply a standard bundle of units. It makes sizes easy to talk about.",
                     show="LOT: a standard bundle of units"),
                dict(say="One standard lot is one hundred thousand units. On E U R U S D, that's one hundred thousand "
                         "euros.", show="1 standard lot = 100,000 units"),
                dict(say="On U S D J P Y, one standard lot is one hundred thousand US dollars, because the dollar is "
                         "the base there.", show="USD/JPY: 100,000 US dollars"),
                dict(say="Remember from the last lesson: one hundred thousand units on E U R U S D means ten dollars "
                         "per pip.", show="EUR/USD: 1 standard lot = $10 a pip"),
            ]),
            dict(id="sizes", chapter="Standard, mini, micro", kind="compare", fixed=True,
                 heading="Lot sizes (EUR/USD, USD account)",
                 cols=["Lot", "Units", "Platform size", "1 pip"],
                 rows=[["Standard", "100,000", "1.00", "$10.00"],
                       ["Mini", "10,000", "0.10", "$1.00"],
                       ["Micro", "1,000", "0.01", "$0.10"],
                       ["Nano (some brokers)", "100", "check broker", "$0.01"]],
                 segs=[
                     dict(rows=0, say="Here are the common lot sizes, with pip values on E U R U S D for a dollar "
                                      "account."),
                     dict(rows=1, say="A standard lot is one hundred thousand units, worth ten dollars per pip."),
                     dict(rows=2, say="A mini lot is ten thousand units, one tenth of a standard lot. One dollar per "
                                      "pip."),
                     dict(rows=3, say="A micro lot is one thousand units, one hundredth of a standard lot. Ten cents per "
                                      "pip."),
                     dict(rows=4, say="Some brokers also offer nano lots of one hundred units, or let you type any number "
                                      "of units. That's broker specific, so check yours."),
                     dict(rows=4, say="Many platforms show size as a decimal of a standard lot. Zero point one is a mini "
                                      "lot, zero point zero one is a micro lot. Check how your platform's order ticket "
                                      "shows it."),
                 ]),
            dict(id="decimals", chapter="Reading lot decimals", kind="cards", fixed=True,
                 heading="Reading lot decimals (examples)", segs=[
                     dict(say="Let's practise reading sizes the way a platform shows them.", show=None),
                     dict(say="Zero point two five lots is twenty five thousand units. On E U R U S D, that's two "
                              "dollars fifty per pip.", show="0.25 lots = 25,000 units = $2.50 a pip"),
                     dict(say="One point five lots is one hundred fifty thousand units, fifteen dollars per pip.",
                          show="1.5 lots = 150,000 units = $15 a pip"),
                     dict(say="Zero point zero three lots is three thousand units, thirty cents per pip.",
                          show="0.03 lots = 3,000 units = $0.30 a pip"),
                     dict(say="One slipped decimal is ten times the risk. Zero point one and one point zero look "
                              "similar on a screen, but one is ten times bigger.",
                          show="0.1 vs 1.0: ten times the risk"),
                 ]),
            dict(id="notional", chapter="What one lot controls", kind="compare", fixed=True,
                 heading="What one lot controls (example price)",
                 cols=["Lot", "EUR/USD at 1.1000", "USD/JPY"],
                 rows=[["Standard", "100,000 x 1.10 = $110,000", "$100,000"],
                       ["Mini", "$11,000", "$10,000"],
                       ["Micro", "$1,100", "$1,000"]],
                 segs=[
                     dict(rows=0, say="Now a number beginners rarely work out: how much money a lot really controls. "
                                      "This is called the notional value. Illustrative prices only."),
                     dict(rows=1, say="One standard lot of E U R U S D at one point one zero is one hundred thousand "
                                      "euros, worth one hundred ten thousand dollars. On U S D J P Y it's simply one "
                                      "hundred thousand dollars."),
                     dict(rows=2, say="A mini lot controls about eleven thousand dollars of E U R U S D, or ten thousand "
                                      "of U S D J P Y."),
                     dict(rows=3, say="And a micro lot controls about one thousand one hundred dollars, or one thousand."),
                     dict(rows=3, say="Your broker only asks for a small deposit, called margin, to open these. That's "
                                      "leverage, and it's the topic of the next lesson. We first met it in our Start Here lessons."),
                 ]),
            dict(id="samemove", chapter="Same move, three sizes", kind="compare", fixed=True,
                 heading="A 30-pip move on EUR/USD",
                 cols=["Size", "Pip value", "30 pips"],
                 rows=[["1 standard lot", "$10.00", "$300"],
                       ["1 mini lot", "$1.00", "$30"],
                       ["1 micro lot", "$0.10", "$3"]],
                 segs=[
                     dict(rows=0, say="Here's why size matters more than almost anything else. One thirty pip move on E "
                                      "U R U S D, three different sizes."),
                     dict(rows=1, say="On one standard lot, thirty pips times ten dollars is three hundred dollars."),
                     dict(rows=2, say="On one mini lot, it's thirty dollars."),
                     dict(rows=3, say="On one micro lot, it's three dollars."),
                     dict(rows=3, say="Same chart, same move. The size you pick decides whether a normal move is a small "
                                      "lesson or a painful loss. And remember, the move can just as easily go against "
                                      "you."),
                 ]),
            dict(id="sizing", chapter="Size from your stop", kind="cards", fixed=True,
                 heading="Size from your stop (example numbers)", segs=[
                     dict(say="Now the right way to choose a size. Example numbers only. We covered the one percent idea "
                              "in the risk lessons. Here it is in pips.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Your example account is five thousand dollars. Your rule is to risk at most one percent on "
                              "a trade: fifty dollars.", show="Account $5,000. Risk 1% = $50"),
                     dict(say="You plan to buy E U R U S D at an illustrative price of one point one zero zero zero. The "
                              "chart says your stop belongs at one point zero nine seven five. That's twenty five pips "
                              "away.", show="Buy 1.1000, stop 1.0975 = 25 pips"),
                     dict(say="On one micro lot, twenty five pips times ten cents is two dollars fifty of risk.",
                          show="1 micro: 25 x $0.10 = $2.50"),
                     dict(say="Fifty dollars divided by two dollars fifty is twenty micro lots. That's zero point two "
                              "lots, or twenty thousand units.", show="$50 / $2.50 = 20 micros = 0.20 lots"),
                     dict(say="Notice the order. The chart decides the stop. Your rule decides the dollars. The size "
                              "comes last. You never squeeze the stop to fit a bigger size.",
                          show="Stop first, dollars second, size last"),
                 ]),
            dict(id="jpysize", chapter="Sizing a yen pair", kind="flow", fixed=True,
                 heading="Sizing USD/JPY (example numbers)",
                 nodes=[("Budget", "Risk $50"), ("Stop", "30 pips away"), ("1 micro", "30 x 10 yen"),
                        ("In USD", "300 yen = $2"), ("Size", "25 micros")],
                 segs=[
                     dict(upto=0, say="Now a yen pair. Same account, same fifty dollar budget. Example numbers only."),
                     dict(upto=1, say="This time the chart puts your stop thirty pips away, on U S D J P Y at an "
                                      "illustrative price of one hundred fifty."),
                     dict(upto=2, say="One micro lot is one thousand dollars of U S D J P Y. Each pip is ten yen, so "
                                      "thirty pips is three hundred yen."),
                     dict(upto=3, say="Three hundred yen divided by one fifty is two dollars of risk per micro lot."),
                     dict(upto=4, say="Fifty divided by two is twenty five micro lots, or zero point two five lots. If "
                                      "the stop is hit, you lose about fifty dollars, plus costs."),
                     dict(upto=4, note="Yen pair: convert the pip value before you size.",
                          say="The steps are the same on every pair. Only the pip value changes, so always convert it "
                              "into your account currency first."),
                 ]),
            dict(id="crosssize", chapter="Sizing a cross pair", kind="cards", fixed=True,
                 heading="Sizing EUR/GBP (example numbers)", segs=[
                     dict(say="One more pair type: a cross, like E U R G B P, where neither currency is the dollar. Same "
                              "fifty dollar budget. Example numbers only.", show="Cross pair, $50 budget"),
                     dict(say="On one micro lot, a pip is one thousand times zero point zero zero zero one: ten pence, "
                              "in pounds, the quote currency.", show="1 micro: 1,000 x 0.0001 = 0.10 pounds"),
                     dict(say="Convert with G B P U S D. At an illustrative rate of one point two five, ten pence is "
                              "twelve and a half cents per pip.", show="0.10 x 1.25 = $0.125 a pip"),
                     dict(say="With a twenty pip stop, one micro lot risks twenty times twelve and a half cents: two "
                              "dollars fifty.", show="20 pips x $0.125 = $2.50"),
                     dict(say="Fifty divided by two fifty is twenty micro lots. Same steps, one extra conversion.",
                          show="$50 / $2.50 = 20 micros"),
                 ]),
            dict(id="stopsize", chapter="Wider stop, smaller size", kind="compare", fixed=True,
                 heading="Same $50 risk, different stops",
                 cols=["Stop", "Risk per micro", "Size"],
                 rows=[["10 pips", "$1.00", "50 micros (0.50 lots)"],
                       ["25 pips", "$2.50", "20 micros (0.20 lots)"],
                       ["50 pips", "$5.00", "10 micros (0.10 lots)"]],
                 segs=[
                     dict(rows=0, say="Here's the idea that ties it all together. Keep the same fifty dollar risk, but "
                                      "change the stop. Example numbers on E U R U S D."),
                     dict(rows=1, say="A ten pip stop risks one dollar per micro lot, so you can trade fifty micros."),
                     dict(rows=2, say="A twenty five pip stop risks two fifty per micro, so twenty micros."),
                     dict(rows=3, say="A fifty pip stop risks five dollars per micro, so only ten micros."),
                     dict(rows=3, say="A wider stop means a smaller size, and a tighter stop allows a bigger one. Either "
                                      "way, the money at risk stays at fifty dollars. That's the whole point of sizing "
                                      "from the stop."),
                 ]),
            dict(id="rounding", chapter="Round down, always", kind="cards", fixed=True,
                 heading="Round down, always (example)", segs=[
                     dict(say="Real numbers rarely come out round. Here's what to do.", show=None),
                     dict(say="Say your stop on E U R U S D is thirty two pips. One micro lot risks thirty two times ten "
                              "cents, three dollars twenty.", show="32-pip stop: $3.20 per micro"),
                     dict(say="Fifty divided by three twenty is fifteen point six two five micro lots.",
                          show="$50 / $3.20 = 15.625 micros"),
                     dict(say="You can't trade a fraction of a micro lot on most platforms, so round down to fifteen. "
                              "That risks forty eight dollars, just under your limit.",
                          show="Round DOWN: 15 micros = $48"),
                     dict(say="Never round up. Rounding up quietly breaks your own risk rule. And if even one micro lot "
                              "is too much for your stop, the honest answer is no trade.",
                          show="Too big even at 1 micro? No trade."),
                 ]),
            dict(id="stopped", chapter="When the stop is hit", kind="pattern", path=_LOSS, noise=0.012, fixed=True,
                 heading="SIZED RIGHT, STOPPED OUT",
                 marks=_loss_marks(text="STOPPED OUT: -$50 (PLANNED)"),
                 segs=[
                     dict(upto=11, phase=1,
                          say="Let's watch a correctly sized trade lose. An illustrative chart. Buy at one point one zero "
                              "zero zero, stop at one point zero nine eight zero, twenty pips away."),
                     dict(upto=11, phase=1,
                          say="With fifty dollars of risk and two dollars per micro lot for a twenty pip stop, the size "
                              "is twenty five micro lots, zero point two five lots."),
                     dict(upto=26, phase=2,
                          say="Price falls and hits the stop. The loss is about fifty dollars, one percent of the "
                              "account, plus the spread and any slippage."),
                     dict(upto=26, phase=2,
                          say="That's the beginner from the start who worked it out. The one who guessed traded one "
                              "standard lot with the same stop: twenty pips times ten dollars, a two hundred dollar loss. "
                              "Four percent, on one trade."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the sizing mistakes beginners make most often.", show=None),
                dict(say="One: picking a size first, then placing the stop wherever it fits. The stop comes first.",
                     show="1. Size first, stop second"),
                dict(say="Two: using the same size on every pair. A yen pair or a cross pair has a different pip value.",
                     show="2. Same size on every pair"),
                dict(say="Three: a slipped decimal on the order ticket. One point zero instead of zero point one is ten "
                         "times the risk.", show="3. A slipped decimal"),
                dict(say="Four: rounding up, just this once.", show="4. Rounding up"),
                dict(say="Five: opening several trades that move together, each sized for one percent. Together they "
                         "can be one big bet.", show="5. Several trades, one big bet"),
            ]),
            dict(id="routine", chapter="A sizing routine", kind="flow", heading="A sizing routine",
                 nodes=[("Stop", "From the chart"), ("Budget", "Your risk rule"), ("Pip value", "Per micro lot"),
                        ("Divide", "Budget / stop $"), ("Round", "Down, then check")],
                 segs=[
                     dict(upto=0, say="Here's the routine for every forex trade. First, find your stop from the chart, "
                                      "and count the pips."),
                     dict(upto=1, say="Second, set your budget from your risk rule, for example one percent or less."),
                     dict(upto=2, say="Third, work out the pip value for one micro lot on this pair, in your account "
                                      "currency, and multiply by the stop pips."),
                     dict(upto=3, say="Fourth, divide your budget by that amount. That's how many micro lots."),
                     dict(upto=4, say="And fifth, round down, then read the order ticket before you send it: pair, "
                                      "direction and size."),
                     dict(upto=4, note="This is education, not financial advice. Practise on a demo first.",
                          say="Practise it on a demo account until it's automatic. It's the single habit that most "
                              "protects a new trader."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="How many units is one mini lot?",
                          options=["1,000", "10,000", "100,000"], answer=1, tag="LOT SIZES"),
                     dict(text="Risk $50, stop 25 pips on EUR/USD ($0.10 a pip per micro). How many micros?",
                          options=["20", "50", "200"], answer=0, tag="SIZE IT"),
                     dict(text="Your maths says 15.6 micro lots. What do you trade?",
                          options=["16", "15", "20"], answer=1, tag="ROUNDING"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. How many units is one mini lot? A, one thousand. B, ten thousand. "
                             "Or C, one hundred thousand.",
                          "The answer is B, ten thousand units.",
                          "A standard lot is one hundred thousand, a mini lot ten thousand, and a micro lot one "
                          "thousand.") +
                       _q(1, "Question two. You risk fifty dollars with a twenty five pip stop on E U R U S D. One micro "
                             "lot is ten cents a pip. How many micro lots? A, twenty. B, fifty. Or C, two hundred.",
                          "The answer is A, twenty micro lots.",
                          "Twenty five pips times ten cents is two dollars fifty per micro. Fifty divided by two fifty "
                          "is twenty.") +
                       _q(2, "Question three. Your maths says fifteen point six micro lots. What do you trade? A, "
                             "sixteen. B, fifteen. Or C, twenty.",
                          "The answer is B, fifteen.",
                          "Always round down, so the risk stays at or under your limit.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Size is counted in units of the base currency. A standard lot is one hundred thousand, a mini "
                         "ten thousand, a micro one thousand.", show="Standard 100,000 / mini 10,000 / micro 1,000"),
                dict(say="On E U R U S D, that's ten dollars, one dollar and ten cents per pip.",
                     show="EUR/USD: $10 / $1 / $0.10 a pip"),
                dict(say="One lot controls far more money than the deposit you put down.",
                     show="A lot controls a lot of money"),
                dict(say="Size from the stop: budget divided by the stop's cost per micro lot.",
                     show="Size = budget / (stop pips x pip value)"),
                dict(say="Round down, and check the order ticket every time.", show="Round down, check the ticket"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next forex lesson, we'll look at the deposit behind every trade: Forex Leverage and "
                         "Margin: The Real Rules.", show="Next: Forex Leverage and Margin"),
                dict(say="Every lesson in this series is in the Forex Trading: Beginner to Advanced playlist, in order.",
                     show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in forex lesson five.", show="See you in lesson 5"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-100  (topic 539)
    "a100_forex_leverage_margin_rules": dict(
        code="A-100", track="A", topics=[539], playlist=FOREX,
        title="Forex Leverage and Margin: The Real Rules",
        titles=["Forex Leverage and Margin Rules Explained: US 50:1 and 20:1, EU and UK 30:1 (Forex Lesson 5)",
                "Forex Margin, Margin Close-Out and Negative Balance Protection Explained for Beginners",
                "Why Maximum Forex Leverage Is a Ceiling, Not a Target: The Real Rules and the Real Maths"],
        thumb=("LEVERAGE &", "MARGIN", "THE REAL RULES"), thumb_tag="FOREX LESSON 5",
        thumb_setup="fakeout", panel_tag="FOREX\nlesson 5",
        level="Forex Trading - lesson 5", seo_setup=None,
        extra_tags=["forex leverage explained", "forex margin explained", "cftc forex leverage limits",
                    "nfa 50:1 leverage", "esma leverage 30:1", "fca cfd leverage limits", "margin close out rule",
                    "negative balance protection", "effective leverage forex"],
        hashtags=["#forex", "#leverage", "#riskmanagement", "#learntotrade"],
        summary=("Lesson 5 of the Forex Trading: Beginner to Advanced series from the ShinobiMaster Trading Academy. "
                 "Learn the real retail forex leverage rules: the US CFTC/NFA minimum deposits of 2% on major pairs "
                 "and 5% on others, the EU and UK limits of 30:1 down to 2:1, the 50% margin close-out rule and "
                 "negative balance protection, how to work out margin and effective leverage with example numbers, "
                 "and why a maximum is a ceiling, not a target. Rules can change: check your broker and regulator. "
                 "Education, not financial advice."),
        objectives=["Margin and leverage in one minute",
                    "US rules: 50:1 on majors, 20:1 on others",
                    "EU and UK rules: 30:1 down to 2:1",
                    "Margin close-out and negative balance protection",
                    "Working out margin and effective leverage",
                    "Why the maximum is not a target, and a quiz"],
        facts_checked="2026-12-06",
        sources=[_CFR_59, _CFTC_FRAUD, _CFTC_ADV, _ESMA, _FCA],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_LOSS, noise=0.012,
                 segs=[
                     dict(upto=11, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="A two thousand dollar account can open a one hundred thousand dollar forex position in the "
                              "United States. That's what fifty to one leverage means."),
                     dict(upto=26, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="It sounds like an opportunity. But a quite ordinary move against that position can take a "
                              "big bite out of the account in a single trade."),
                     dict(upto=26, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the forex series. Today, the real leverage and margin rules for retail "
                              "forex, the maths behind them, and why a maximum is a ceiling, not a target."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, a one minute refresher on margin and leverage.", show="Margin and leverage, refreshed"),
                dict(say="Then the real rules in the United States, and in the European Union and the UK.",
                     show="The US, EU and UK rules"),
                dict(say="Next, two protections many traders don't know about: margin close-out and negative balance "
                         "protection.", show="Margin close-out and negative balance"),
                dict(say="Then the maths: margin and effective leverage, with example numbers.",
                     show="Margin and effective leverage maths"),
                dict(say="And finally, why the maximum is not a target, the common mistakes, and a quiz.",
                     show="Ceiling, not target, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This is education, not financial advice. And it's not legal advice either.",
                     show="Education, not financial or legal advice"),
                dict(say="Rules like these can change, and they differ by country. Treat what you hear as correct at "
                         "the time of recording, and check your broker and your regulator.",
                     show="Rules change: check your broker and regulator"),
                dict(say="Leverage makes losses grow just as fast as gains. Most retail forex traders lose money.",
                     show="Losses grow as fast as gains"),
                dict(say="Every price and account size in this lesson is an illustrative example.",
                     show="All numbers are examples"),
            ]),
            dict(id="refresh", chapter="Margin and leverage", kind="cards", fixed=True,
                 heading="Margin and leverage, refreshed", segs=[
                     dict(say="We met leverage and margin in our Start Here lessons. Here's the forex version in one minute.",
                          show="First covered in Start Here"),
                     dict(say="Margin is the deposit your broker holds while a trade is open. It's not a fee, but it's "
                              "locked up.", show="MARGIN: a deposit held while you trade"),
                     dict(say="The notional value is the full size of the position: units times price. One standard "
                              "lot of E U R U S D at one point one zero controls about one hundred ten thousand dollars.",
                          show="NOTIONAL: the full size of the position"),
                     dict(say="Leverage is notional divided by margin. A two percent deposit means fifty to one. A five "
                              "percent deposit means twenty to one.", show="2% deposit = 50:1.  5% deposit = 20:1"),
                     dict(say="Your profit or loss is based on the full notional, not on the deposit. That's the whole "
                              "danger in one sentence.", show="P&L comes from the full size"),
                 ]),
            dict(id="us", chapter="The US rules", kind="compare", fixed=True,
                 heading="US retail forex (CFTC / NFA)",
                 cols=["Pair type", "Minimum deposit", "Maximum leverage"],
                 rows=[["Major pairs", "2% of notional", "50:1"],
                       ["All other pairs", "5% of notional", "20:1"],
                       ["Your broker", "May ask for more", "Often lower"]],
                 segs=[
                     dict(rows=0, say="In the United States, retail forex is regulated by the C F T C, and the rules on "
                                      "deposits are set through the N F A, the National Futures Association."),
                     dict(rows=1, say="The minimum security deposit is two percent of the notional value on major pairs. "
                                      "That's a maximum of fifty to one. The two percent rate only applies when both "
                                      "currencies are majors."),
                     dict(rows=2, say="On all other pairs it's five percent, a maximum of twenty to one."),
                     dict(rows=3, say="N F A can also set higher deposits for some currencies, and your broker may "
                                      "require more than the minimum. Check your broker's margin table."),
                     dict(rows=3, say="The C F T C also warns that a firm offering more leverage than this to US "
                                      "customers is a warning sign of fraud."),
                 ]),
            dict(id="eu", chapter="The EU and UK rules", kind="compare", fixed=True,
                 heading="EU and UK retail CFDs (ESMA / FCA)",
                 cols=["Product", "Max leverage", "Initial margin"],
                 rows=[["Major FX pairs", "30:1", "3.33%"],
                       ["Other FX, gold, top indices", "20:1", "5%"],
                       ["Other commodities", "10:1", "10%"],
                       ["Shares, other", "5:1", "20%"],
                       ["Crypto", "2:1", "50%"]],
                 segs=[
                     dict(rows=0, say="In the European Union and the United Kingdom, retail forex is usually traded as "
                                      "contracts for difference, or C F Ds, and in the UK also as spread bets. Here are "
                                      "the leverage limits for retail clients."),
                     dict(rows=1, say="Major currency pairs: thirty to one, a deposit of about three point three three "
                                      "percent. A major means any two of the dollar, euro, yen, pound, Canadian dollar "
                                      "and Swiss franc."),
                     dict(rows=2, say="Other currency pairs, gold and major stock indices: twenty to one."),
                     dict(rows=3, say="Other commodities and smaller indices: ten to one."),
                     dict(rows=5, say="Single shares: five to one. And crypto: just two to one."),
                     dict(rows=5, say="Notice the two lists of majors are not the same. The US and the EU define them "
                                      "differently, so a pair can be major in one place and not in another. Check your "
                                      "broker's table."),
                 ]),
            dict(id="protect", chapter="Two EU and UK protections", kind="cards", fixed=True,
                 heading="Two EU and UK protections", segs=[
                     dict(say="The European and UK rules add protections on top of the leverage limits.", show=None),
                     dict(say="One: margin close-out. When your account's funds fall to half of the margin needed for "
                              "your open trades, the broker must start closing positions.",
                          show="Close-out at 50% of required margin"),
                     dict(say="Two: negative balance protection. A retail client can't lose more than the money in their "
                              "C F D account.", show="Negative balance protection"),
                     dict(say="Brokers must also show a standard risk warning with the share of their retail accounts "
                              "that lose money, and they can't offer bonuses to get you trading.",
                          show="Risk warning, and no bonuses"),
                     dict(say="In the UK, the F C A made these rules permanent from August twenty nineteen, for C F Ds, "
                              "spread bets and rolling spot forex.", show="UK FCA: permanent since Aug 2019"),
                 ]),
            dict(id="usloss", chapter="The US: no floor", kind="cards", fixed=True,
                 heading="In the US: no federal floor", segs=[
                     dict(say="Here's an important difference. The United States does not have a federal negative "
                              "balance guarantee for retail forex.", show="US: no federal negative balance guarantee"),
                     dict(say="The C F T C warns that trading on margin can make you responsible for losses that greatly "
                              "exceed your deposit.", show="Losses can exceed your deposit (CFTC)"),
                     dict(say="In a big, fast move, prices can jump past your stop, and past the point where the broker "
                              "would close you out.", show="Fast moves can jump past stops"),
                     dict(say="So read your broker's margin call and liquidation policy before you trade. Ask what "
                              "happens if your balance goes below zero.", show="Read the liquidation policy"),
                 ]),
            dict(id="marginmath", chapter="Working out margin", kind="compare", fixed=True,
                 heading="Margin on 1 standard lot (example)",
                 cols=["Rule", "Notional", "Margin needed"],
                 rows=[["US major 2%", "$110,000", "$2,200"],
                       ["EU/UK major 30:1", "$110,000", "$3,666.67"],
                       ["US other 5%", "$100,000", "$5,000"]],
                 segs=[
                     dict(rows=0, say="Let's work out some margin. Example numbers only. Real requirements are set by "
                                      "your broker, and they can be higher."),
                     dict(rows=1, say="One standard lot of E U R U S D at an illustrative one point one zero is one "
                                      "hundred ten thousand dollars. Two percent of that is two thousand two hundred "
                                      "dollars."),
                     dict(rows=2, say="Under the EU and UK limit of thirty to one, it's one hundred ten thousand divided "
                                      "by thirty: about three thousand six hundred sixty six dollars sixty seven."),
                     dict(rows=3, say="And for a five percent pair with one hundred thousand dollars of notional, the "
                                      "deposit is five thousand dollars."),
                     dict(rows=3, say="The margin is what's locked up. But it tells you nothing about how much you could "
                                      "lose. For that you still need the pip value and the stop."),
                 ]),
            dict(id="closeout", chapter="A close-out example", kind="flow", fixed=True,
                 heading="A close-out example (EU/UK)",
                 nodes=[("Account", "$5,000"), ("Margin", "$3,666.67"), ("Close-out", "Funds at $1,833.33"),
                        ("Loss", "About $3,166.67"), ("In pips", "About 317 pips")],
                 segs=[
                     dict(upto=0, say="Here's how the fifty percent close-out works, with example numbers. You have five "
                                      "thousand dollars in an EU or UK account."),
                     dict(upto=1, say="You open one standard lot of E U R U S D. The required margin at thirty to one is "
                                      "about three thousand six hundred sixty seven dollars."),
                     dict(upto=2, say="Half of that is about one thousand eight hundred thirty three dollars. If your "
                                      "funds fall to that level, the broker must start closing the position."),
                     dict(upto=3, say="Going from five thousand to that level is a loss of about three thousand one "
                                      "hundred sixty seven dollars."),
                     dict(upto=4, say="At ten dollars a pip, that's about three hundred seventeen pips. The close-out is "
                                      "a safety net that leaves you with a much smaller account. It's not a stop loss."),
                     dict(upto=4, note="A close-out is a last resort, not a plan.",
                          say="Brokers apply this in their own way, and the exact levels can differ. Check your broker's "
                              "margin policy."),
                 ]),
            dict(id="ceiling", chapter="A ceiling, not a target", kind="pattern", path=_LOSS, noise=0.012, fixed=True,
                 heading="AT MAXIMUM LEVERAGE (EXAMPLE)",
                 marks=_loss_marks(entry="BUY 150.00", stop="149.50 = 50 PIPS", text="LOSS: -$334.45 (16.7%)"),
                 segs=[
                     dict(upto=11, phase=1,
                          say="Now the account from the start: two thousand dollars, in the US. Example numbers only. One "
                              "standard lot of U S D J P Y is one hundred thousand dollars. At two percent, the margin is "
                              "the whole two thousand."),
                     dict(upto=11, phase=1,
                          say="That's the full fifty to one. Legal, but it uses every dollar in the account as margin."),
                     dict(upto=26, phase=2,
                          say="Price falls fifty pips, from one hundred fifty to one hundred forty nine fifty. On one "
                              "standard lot, that's about three hundred thirty four dollars."),
                     dict(upto=26, phase=2,
                          say="That's almost seventeen percent of the account, from one ordinary move. A fifty to one "
                              "maximum is a legal ceiling, not a target. Most professionals use far less."),
                 ]),
            dict(id="effective", chapter="Effective leverage", kind="compare", fixed=True,
                 heading="Effective leverage, $2,000 account",
                 cols=["Position", "Notional / account", "50 pips against"],
                 rows=[["1 standard lot USD/JPY", "$100,000 / $2,000 = 50:1", "-$334.45 (16.7%)"],
                       ["1 mini lot USD/JPY", "$10,000 / $2,000 = 5:1", "-$33.44 (1.7%)"]],
                 segs=[
                     dict(rows=0, say="The number that really matters is your effective leverage: the total notional of "
                                      "your open trades divided by your account. Example numbers again."),
                     dict(rows=1, say="One standard lot on a two thousand dollar account is fifty to one effective "
                                      "leverage. Fifty pips against costs about three hundred thirty four dollars."),
                     dict(rows=2, say="One mini lot is five to one. The same fifty pips costs about thirty three dollars, "
                                      "under two percent."),
                     dict(rows=2, say="The legal maximum tells you what you're allowed to do. Your effective leverage "
                                      "tells you what you're actually doing. And with size from your stop, like in the "
                                      "last lesson, it usually stays low on its own."),
                 ]),
            dict(id="sizedlev", chapter="Sizing keeps it low", kind="cards", fixed=True,
                 heading="Sizing keeps leverage low (example)", segs=[
                     dict(say="Here's the good news. If you size every trade from your stop, leverage mostly takes care "
                              "of itself. Example numbers from the last lesson.", show="Size from the stop first"),
                     dict(say="A five thousand dollar account, risking one percent, fifty dollars, with a twenty five pip "
                              "stop on E U R U S D. That gave twenty micro lots.", show="$5,000, risk $50, 25 pips = 20 micros"),
                     dict(say="Twenty micro lots is twenty thousand euros. At an illustrative one point one zero, that's "
                              "twenty two thousand dollars of notional.", show="20,000 x 1.10 = $22,000 notional"),
                     dict(say="Twenty two thousand divided by five thousand is an effective leverage of four point four "
                              "to one. Far below the legal fifty to one.", show="$22,000 / $5,000 = 4.4:1"),
                     dict(say="So the order is always the same. Stop first, then size from your risk rule, then check "
                              "the margin and the effective leverage. Never the other way round.",
                          show="Stop, size, then check leverage"),
                 ]),
            dict(id="check", chapter="Checking your broker", kind="flow", heading="Checking your broker",
                 nodes=[("Regulator", "Who supervises it?"), ("Margin", "Table per pair"), ("Close-out", "At what level?"),
                        ("Below zero", "Who pays?"), ("Demo", "Practise first")],
                 segs=[
                     dict(upto=0, say="Before you trade with leverage, check five things. First, who regulates your "
                                      "broker, and in which country is your account held?"),
                     dict(upto=1, say="Second, the margin table. What deposit does each pair need? It can be more than "
                                      "the legal minimum."),
                     dict(upto=2, say="Third, the margin call and close-out policy. At what level does the broker start "
                                      "closing your trades?"),
                     dict(upto=3, say="Fourth, what happens if the account goes below zero. Is there negative balance "
                                      "protection, or would you owe the difference?"),
                     dict(upto=4, say="And fifth, practise on a demo account, and watch how margin changes as you open "
                                      "and close trades."),
                     dict(upto=4, note="Check the firm with your regulator before you send money.",
                          say="We'll cover how to check a broker's registration in detail later in this series."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", fixed=True, heading="Common mistakes", segs=[
                dict(say="Here are the leverage mistakes that hurt new forex traders most.", show=None),
                dict(say="One: treating the maximum leverage as a target. Allowed is not the same as sensible.",
                     show="1. Using the maximum because you can"),
                dict(say="Two: thinking margin is the risk. Your risk is the stop distance times the pip value.",
                     show="2. Confusing margin with risk"),
                dict(say="Three: relying on the close-out as a stop. It leaves you with a much smaller account.",
                     show="3. Using the close-out as a stop"),
                dict(say="Four: assuming negative balance protection everywhere. In the US there's no federal "
                         "guarantee.", show="4. Assuming you can't go below zero"),
                dict(say="Five: chasing offers of very high leverage from firms you can't check. That's a red flag, not "
                         "a perk.", show="5. Chasing very high leverage offers"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A 2% minimum deposit equals what maximum leverage?",
                          options=["20:1", "50:1", "30:1"], answer=1, tag="US RULES"),
                     dict(text="EU/UK retail: maximum leverage on a major currency pair?",
                          options=["30:1", "50:1", "100:1"], answer=0, tag="EU AND UK"),
                     dict(text="$2,000 account, $10,000 notional open. Effective leverage?",
                          options=["2:1", "5:1", "50:1"], answer=1, tag="EFFECTIVE LEVERAGE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A two percent minimum deposit equals what maximum leverage? A, "
                             "twenty to one. B, fifty to one. Or C, thirty to one.",
                          "The answer is B, fifty to one.",
                          "One hundred divided by two is fifty. In the US, that's the maximum on major pairs. Five "
                          "percent would be twenty to one.") +
                       _q(1, "Question two. For retail clients in the EU and UK, what's the maximum leverage on a major "
                             "currency pair? A, thirty to one. B, fifty to one. Or C, one hundred to one.",
                          "The answer is A, thirty to one.",
                          "Under the ESMA and F C A rules, major pairs are limited to thirty to one for retail clients.") +
                       _q(2, "Question three. You have a two thousand dollar account and ten thousand dollars of notional "
                             "open. What's your effective leverage? A, two to one. B, five to one. Or C, fifty to one.",
                          "The answer is B, five to one.",
                          "Ten thousand divided by two thousand is five. That's what you're actually using, whatever the "
                          "legal maximum is.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="In the US, the minimum deposit is two percent on major pairs, fifty to one, and five percent "
                         "on others, twenty to one.", show="US: 50:1 majors, 20:1 others"),
                dict(say="In the EU and UK, retail C F Ds are limited from thirty to one on majors down to two to one on "
                         "crypto.", show="EU/UK: 30:1 majors down to 2:1"),
                dict(say="The EU and UK add a fifty percent margin close-out and negative balance protection. The US has "
                         "no federal floor.", show="EU/UK: close-out + negative balance"),
                dict(say="Margin is a deposit. Your real risk is stop pips times pip value.",
                     show="Margin is not risk"),
                dict(say="A maximum is a ceiling, not a target. Watch your effective leverage.",
                     show="A ceiling, not a target"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next forex lesson, we'll sort the pairs themselves: Majors, Minors and Exotics.",
                     show="Next: Majors, Minors and Exotics"),
                dict(say="Every lesson in this series is in the Forex Trading: Beginner to Advanced playlist, in order.",
                     show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in forex lesson six.", show="See you in lesson 6"),
            ]),
        ]),
}
