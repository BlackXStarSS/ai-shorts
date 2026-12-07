"""lessons_part_a25.py - A-134 .. A-139 of the ShinobiMaster Trading Academy (indices series, button-only).
Added Dec 6, 2026. Plan: artifacts/.metadata/lesson_kit/SERIES_PLAN.md. Every lesson has series="indices".

A-134 Trading the Index Open and Close                 (topic 573)
A-135 Earnings Season and Index Moves                  (topic 574)
A-136 The VIX and Market Fear                          (topic 575)
A-137 Market Breadth: Advance-Decline and New Highs    (topic 576)
A-138 Sector Rotation and the 11 Sectors               (topic 577)
A-139 Building an Index Trading Plan (SERIES FINALE)   (topic 578)

Every index level and price in these lessons is an ILLUSTRATIVE example, never a real or current value.
Every example number was checked in Python on 2026-12-06. Real-world facts come only from INDICES_FACTS.md.
These lessons post with the series button at any time, so they never cite main-course lesson codes.
"""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

INDICES = "Stock Indices Trading"
SERIES = "indices"

# ---------------------------------------------------------------- sources (all from INDICES_FACTS.md)
_NYSE_HOURS = ("NYSE - Holidays and trading hours", "https://www.nyse.com/markets/hours-calendars")
_NYSE_AUCT = ("NYSE - Auctions", "https://www.nyse.com/trade/auctions")
_NDQ_CROSS = ("Nasdaq - Closing Cross", "https://www.nasdaq.com/solutions/nasdaq-closing-cross")
_FINRA_EXT = ("FINRA on Nasdaq.com - Extended-hours trading", "https://www.nasdaq.com/articles/extended-hours-trading-know-facts")
_ML_23 = ("Morgan Lewis - NYSE Arca and Nasdaq 23-hour sessions (Dec 2026)",
          "https://www.morganlewis.com/pubs/2026/12/nyse-arca-and-nasdaq-to-launch-23-hour-trading-sessions")
_NDQ_FAQ = ("Nasdaq - Global trading hours FAQ", "https://www.nasdaq.com/docs/nasdaq-global-trading-hours-faqs")
_MWCB = ("NYSE - Market-wide circuit breakers FAQ", "https://www.nyse.com/publicdocs/nyse/NYSE_MWCB_FAQ.pdf")
_INV_CB = ("SEC Investor.gov - Stock market circuit breakers",
           "https://www.investor.gov/introduction-investing/investing-basics/glossary/stock-market-circuit-breakers")
_LULD = ("LULD Plan - Limit Up-Limit Down", "https://www.luldplan.com/")
_FS_OCT16 = ("FactSet - Earnings Insight (Oct 16, 2026)",
             "https://advantage.factset.com/hubfs/Website/Resources%20Section/Research%20Desk/Earnings%20Insight/EarningsInsight_101626.pdf")
_FS_OCT30 = ("FactSet - S&P 500 earnings season update (Oct 30, 2026)",
             "https://insight.factset.com/sp-500-earnings-season-update-october-30-2026")
_FS_AUG7 = ("FactSet - S&P 500 earnings season update (Aug 7, 2026)",
            "https://insight.factset.com/sp-500-earnings-season-update-august-7-2026")
_ES = ("CME Group - E-mini S&P 500 contract specs",
       "https://www.cmegroup.com/markets/equities/sp/e-mini-sandp500.contractSpecs.html")
_MES = ("CME Group - Micro E-mini S&P 500 contract specs",
        "https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500.contractSpecs.html")
_NQ = ("CME Group - E-mini Nasdaq-100 contract specs",
       "https://www.cmegroup.com/markets/equities/nasdaq/e-mini-nasdaq-100.contractSpecs.html")
_MNQ = ("CME Group - Micro E-mini Nasdaq-100 contract specs",
        "https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100.contractSpecs.html")
_VIX_METH = ("Cboe - VIX methodology",
             "https://cdn.cboe.com/api/global/us_indices/governance/Volatility_Index_Methodology_Cboe_Volatility_Index.pdf")
_VIX_FAQ = ("Cboe - VIX FAQ", "https://www.cboe.com/tradable_products/vix/faqs/")
_SC_AD = ("StockCharts ChartSchool - Advance-Decline Line",
          "https://chartschool.stockcharts.com/table-of-contents/market-indicators/advance-decline-line")
_SC_HL = ("StockCharts ChartSchool - High-Low Index",
          "https://chartschool.stockcharts.com/table-of-contents/market-indicators/high-low-index")
_SC_PCT = ("StockCharts ChartSchool - Percent above moving average",
           "https://chartschool.stockcharts.com/table-of-contents/market-indicators/percent-above-moving-average")
_SC_MCO = ("StockCharts ChartSchool - McClellan Oscillator",
           "https://chartschool.stockcharts.com/table-of-contents/market-indicators/mcclellan-oscillator")
_GICS = ("MSCI - Global Industry Classification Standard (GICS)", "https://www.msci.com/indexes/index-resources/gics")
_SPY = ("State Street - SPDR S&P 500 ETF Trust (SPY)",
        "https://www.ssga.com/us/en/intermediary/etfs/state-street-spdr-sp-500-etf-trust-spy")
_SP500 = ("S&P Dow Jones Indices - S&P 500", "https://www.spglobal.com/spdji/en/indices/equity/sp-500/")
_NDX = ("Nasdaq - Nasdaq-100 index methodology", "https://indexes.nasdaq.com/docs/Methodology_NDX.pdf")
_RUSSELL = ("CME Group - The 2026 Russell reconstitution",
            "https://www.cmegroup.com/articles/2026/the-2026-russell-reconstitution.html")

# Example chart paths (y is a chart level 0..1, not a real price or index level).
_IDX_UP = [[0, 0.24], [4, 0.36], [7, 0.30], [11, 0.46], [14, 0.40], [18, 0.56], [21, 0.50], [25, 0.66],
           [28, 0.60], [31, 0.72]]
# Yesterday's quiet session, then a gap up at the open (x=16), a pullback and a push higher.
_GAP_OPEN = [[0, 0.40], [4, 0.50], [8, 0.43], [12, 0.52], [15, 0.47], [16, 0.62, "gap"], [18, 0.68], [22, 0.56],
             [26, 0.64], [30, 0.72]]
# A quiet afternoon range, then a late push in the last part of the session.
_LATE_PUSH = [[0, 0.44], [4, 0.52], [8, 0.45], [12, 0.53], [16, 0.46], [20, 0.52], [23, 0.48], [26, 0.60],
              [29, 0.66]]
# A sharp sell-off, a low, and a recovery (used for "fear" charts).
_SELLOFF = [[0, 0.70], [4, 0.74], [7, 0.66], [10, 0.70], [13, 0.52], [15, 0.40], [17, 0.28], [19, 0.36],
            [22, 0.30], [25, 0.42], [28, 0.48], [31, 0.46]]
# An uptrend that makes a final higher high (x=27) after an earlier high (x=17): used for a breadth divergence.
_DIVERGE = [[0, 0.22], [4, 0.34], [8, 0.30], [12, 0.48], [17, 0.62], [21, 0.50], [24, 0.58], [27, 0.70],
            [30, 0.60], [33, 0.56]]
# A steady uptrend with shallow pullbacks (sector leadership chart).
_LEADER = [[0, 0.20], [3, 0.30], [6, 0.27], [10, 0.42], [13, 0.38], [17, 0.54], [20, 0.50], [24, 0.64],
           [27, 0.60], [31, 0.74]]
_RANGE = [[0, 0.40], [3, 0.52], [6, 0.44], [9, 0.56], [12, 0.46], [15, 0.55], [18, 0.47], [21, 0.58],
          [24, 0.50], [27, 0.53]]

LESSONS = {
    # ------------------------------------------------------------------ A-134  (topic 573)
    "a134_index_open_close": dict(
        code="A-134", track="A", topics=[573], playlist=INDICES, series=SERIES,
        title="Trading the Index Open and Close",
        titles=["Trading the Stock Market Open and Close: Auctions, Gaps and the Closing Cross (Indices 7)",
                "How the US Market Opens and Closes: Closing Auction, Nasdaq Cross, Early Closes, 23/5 Trading",
                "The Opening Bell and the Closing Bell Explained for Index Traders (S&P 500, Nasdaq-100)"],
        thumb=("THE OPEN", "AND THE", "CLOSE"), thumb_tag="INDICES LESSON 7",
        thumb_setup="orb", panel_tag="INDICES\nlesson 7",
        level="Stock Indices Trading - lesson 7", seo_setup=None,
        extra_tags=["stock market open", "closing auction explained", "nasdaq closing cross", "market on close order",
                    "opening gap index", "early close stock market", "23 hour trading nasdaq", "circuit breakers s&p 500",
                    "index trading for beginners"],
        hashtags=["#stockmarket", "#sp500", "#daytrading", "#learntotrade"],
        summary=("Lesson 7 of the Stock Indices Trading series from the ShinobiMaster Trading Academy. Learn how the "
                 "US stock market opens and closes: the 9:30 to 4:00 Eastern core session, the new 23/5 overnight "
                 "sessions on Nasdaq and NYSE Arca, opening gaps, the NYSE closing auction, the Nasdaq Closing Cross, "
                 "early closes and market-wide circuit breakers. Every index level is an illustrative example. "
                 "Education, not financial advice."),
        objectives=["The US session map, including the new 23/5 hours",
                    "What the opening auction does, and why opens gap",
                    "How the NYSE closing auction works",
                    "What the Nasdaq Closing Cross is",
                    "Early closes, holidays and circuit breakers",
                    "A simple routine for the open and the close"],
        facts_checked="2026-12-06",
        sources=[_NYSE_HOURS, _NYSE_AUCT, _NDQ_CROSS, _FINRA_EXT, _ML_23, _MWCB],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_GAP_OPEN, noise=0.012,
                 segs=[
                     dict(upto=15, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Two moments of the trading day matter more than almost any other: the opening bell and "
                              "the closing bell."),
                     dict(upto=22, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="At the open, a whole night of news meets the market at once. At the close, huge orders "
                              "from funds are matched to set the official price of the day."),
                     dict(upto=31, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to this lesson of the Stock Indices Trading series. Today, how the US market "
                              "opens and closes, and what that means for anyone who trades an index."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, the map of the trading day, including the new nearly round-the-clock sessions that "
                         "some exchanges now offer.", show="The session map, including 23/5"),
                dict(say="Then the open: what the opening auction does, and why index prices often jump, or gap, at "
                         "the bell.", show="The open, and why prices gap"),
                dict(say="Next, the close: the NYSE closing auction and the Nasdaq Closing Cross.",
                     show="The closing auction and the closing cross"),
                dict(say="Then early closes, holidays, and the circuit breakers that can pause the whole market.",
                     show="Early closes and circuit breakers"),
                dict(say="And finally, common mistakes, a simple routine, and a short quiz.",
                     show="Mistakes, a routine, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="One honest note first. This lesson is education, not financial advice.",
                     show="Education, not financial advice"),
                dict(say="Every index level and price you see here is an illustrative example. It's not today's value, "
                         "and it's not a forecast.", show="Index levels are illustrative"),
                dict(say="The open and the close are the fastest parts of the day. Prices can jump, and orders can fill "
                         "worse than you expect.", show="The open and close can be very fast"),
                dict(say="Trading hours and rules change from time to time, so always check your broker and the "
                         "exchange calendar.", show="Check your broker and the exchange"),
            ]),
            dict(id="sessions", chapter="The session map", kind="compare", fixed=True,
                 heading="US stock sessions (Eastern Time)",
                 cols=["Session", "Time (ET)", "What to know"],
                 rows=[["Pre-market", "4:00 - 9:30 am", "Thinner trading, wider spreads"],
                       ["Core session", "9:30 am - 4:00 pm", "Official open and close set here"],
                       ["After-hours", "4:00 - 8:00 pm", "Earnings news often lands here"],
                       ["Overnight", "8:00 pm - 4:00 am", "Some venues only, limit orders"]],
                 segs=[
                     dict(rows=0, say="Let's start with a map of the US stock trading day. All times are Eastern Time, "
                                      "New York time."),
                     dict(rows=1, say="The pre-market runs from four a.m. to nine thirty. Fewer people trade, so prices "
                                      "can move more on smaller orders, and spreads are usually wider."),
                     dict(rows=2, say="The core session runs from nine thirty a.m. to four p.m. This is regular trading "
                                      "hours, and it's where the official opening and closing prices are set."),
                     dict(rows=3, say="After-hours runs from four p.m. to eight p.m. Many companies release earnings "
                                      "right after the close, so prices can jump here."),
                     dict(rows=4, say="And overnight, from eight p.m. to four a.m., trading happens only on some venues, "
                                      "usually with limit orders only. Your broker sets its own rules for all of these."),
                     dict(rows=4, say="One key fact from FINRA: the official closing price is set by the regular session "
                                      "close. Trades in the extended sessions don't change it."),
                 ]),
            dict(id="new235", chapter="New: 23/5 trading", kind="cards", fixed=True,
                 heading="New from Dec 6, 2026: 23/5 trading", segs=[
                     dict(say="Here's something brand new at the time of recording. From Sunday, December sixth, twenty "
                              "twenty six, Nasdaq and NYSE Arca start trading twenty three hours a day, five days a week.",
                          show="Nasdaq + NYSE Arca: 23 hours, 5 days"),
                     dict(say="Their new overnight session runs from nine p.m. to four a.m. Eastern, Sunday to Thursday "
                              "evenings, with a one hour pause from eight to nine p.m.",
                          show="Overnight: 9 pm - 4 am ET, pause 8-9 pm"),
                     dict(say="Overnight there are extra safety rules: limit orders only, and price bands of twenty "
                              "percent around reference prices.", show="Overnight: limit orders, 20% price bands"),
                     dict(say="The New York Stock Exchange itself is not extending its hours, although NYSE-listed "
                              "stocks can trade overnight on Arca and other venues.",
                          show="The NYSE itself keeps its hours"),
                     dict(say="And the most important part: the main session is still nine thirty to four, and that is "
                              "where the official open and close are set.", show="Official open and close: unchanged"),
                 ]),
            dict(id="open", chapter="The opening auction", kind="cards", fixed=True,
                 heading="What happens at 9:30 am", segs=[
                     dict(say="So what actually happens at nine thirty? Overnight and before the bell, orders pile up: "
                              "people who want to buy, and people who want to sell.",
                          show="Orders pile up before the bell"),
                     dict(say="The NYSE runs an opening auction at nine thirty. An auction matches as many of those "
                              "waiting orders as it can, at one single price.",
                          show="Opening auction: one price for many orders"),
                     dict(say="That first price can be far from yesterday's close, because news from the night is "
                              "priced in all at once.", show="The first price can be far from yesterday"),
                     dict(say="An index like the S&P 500 is calculated from the prices of its member stocks. Not every "
                              "stock opens in the very first second, so the index can take a few moments to settle.",
                          show="The index updates as members open"),
                     dict(say="Index futures, like E S and N Q, trade almost around the clock on CME Globex. So by nine "
                              "thirty, the futures have often already moved on the overnight news.",
                          show="Index futures already moved overnight"),
                 ]),
            dict(id="gap", chapter="A gap at the open", kind="pattern", path=_GAP_OPEN, noise=0.012, fixed=True,
                 heading="A GAP UP (EXAMPLE NUMBERS)",
                 marks=[dict(kind="hline", y=0.47, label="YESTERDAY'S CLOSE 6,000", color="level", x0=8.5, phase=1),
                        dict(kind="hline", y=0.62, label="OPEN 6,030", color="entry", x0=13.5, phase=2),
                        dict(kind="measure", x=17, y0=0.47, y1=0.62, label="+30 PTS", phase=3)],
                 segs=[
                     dict(upto=16, phase=1,
                          say="Here's an illustrative chart with example numbers. Say an index closed yesterday at six "
                              "thousand."),
                     dict(upto=17, phase=2,
                          say="Overnight there's good news, and the next morning it opens at six thousand and thirty. "
                              "The empty space between the two prices is called a gap."),
                     dict(upto=17, phase=3,
                          say="Thirty points on six thousand is a gap of half a percent. On one E S futures contract, at "
                              "fifty dollars a point, thirty points is one thousand five hundred dollars."),
                     dict(upto=17, phase=3,
                          say="On one micro contract, M E S, at five dollars a point, it's one hundred and fifty. Gaps "
                              "work the same way downward, and losses scale exactly like gains."),
                     dict(upto=30, phase=3,
                          say="After a gap, the first minutes are often messy. Price may pull back toward yesterday's "
                              "close, or keep going. We cover opening range methods in our Futures Trading playlist."),
                 ]),
            dict(id="closeflow", chapter="The NYSE closing auction", kind="flow", fixed=True,
                 heading="The NYSE closing auction (ET)",
                 nodes=[("Orders in", "MOC and LOC"), ("3:50 pm", "Imbalance info"), ("After 3:50", "Offsets only"),
                        ("4:00 pm", "Auction runs"), ("Close", "Official price")],
                 segs=[
                     dict(upto=0, say="Now the close. On the NYSE, the closing auction is where the official closing "
                                      "price is set. It starts with special orders."),
                     dict(upto=0, say="A market on close order, or M O C, says: fill me at whatever the closing price "
                                      "is. A limit on close order, or L O C, adds a price limit."),
                     dict(upto=1, say="From three fifty p.m., the NYSE publishes imbalance information every second. "
                                      "That shows whether more shares are waiting to buy or to sell at the close."),
                     dict(upto=2, say="Three fifty is also the cutoff to enter or cancel M O C and L O C orders. After "
                                      "that, only orders that offset the imbalance are accepted."),
                     dict(upto=3, say="At four p.m., the auction matches the orders at one single price."),
                     dict(upto=4, note="Rules from NYSE Rule 7.35. Check the NYSE for current details.",
                          say="That price becomes the official close. Funds value their holdings with it, and index "
                              "values for the day are based on it."),
                 ]),
            dict(id="imbalance", chapter="An imbalance example", kind="compare", fixed=True,
                 heading="An imbalance (example numbers)",
                 cols=["Closing order", "Shares"],
                 rows=[["Market on close: buy", "1,200,000"],
                       ["Market on close: sell", "800,000"],
                       ["Imbalance", "400,000 to buy"],
                       ["Who can fill it?", "Offsetting sellers"]],
                 segs=[
                     dict(rows=0, say="Let's see what an imbalance is with example numbers, for one stock."),
                     dict(rows=1, say="Say one million two hundred thousand shares are waiting to buy at the close."),
                     dict(rows=2, say="And eight hundred thousand shares are waiting to sell."),
                     dict(rows=3, say="The difference, four hundred thousand shares, is the buy imbalance. More buyers "
                                      "than sellers are waiting."),
                     dict(rows=4, say="To match those extra buyers, the auction needs more sellers. Traders who see the "
                                      "imbalance can send offsetting sell orders, and the closing price adjusts until the "
                                      "match works."),
                     dict(rows=4, say="Imbalances don't predict tomorrow. They only describe today's closing orders, and "
                                      "they can shrink or grow right up to the bell."),
                 ]),
            dict(id="cross", chapter="The Nasdaq Closing Cross", kind="cards", fixed=True,
                 heading="The Nasdaq Closing Cross", segs=[
                     dict(say="Nasdaq has its own version, called the Nasdaq Closing Cross. It launched in April two "
                              "thousand four.", show="Nasdaq Closing Cross: since April 2004"),
                     dict(say="It crosses buy and sell orders at a single price in the final moments of the day.",
                          show="One price, in the final moments"),
                     dict(say="That price becomes the official closing price for every Nasdaq-listed stock, including the "
                              "giants in the Nasdaq-100.", show="Official close for Nasdaq-listed stocks"),
                     dict(say="It's big. Nasdaq says that on average about seventeen percent of its daily volume trades "
                              "in the cross, based on twenty twenty five data.",
                          show="About 17% of daily Nasdaq volume (2025)"),
                     dict(say="So a large slice of the day's trading happens in one moment, at the very end. That's why "
                              "the last minutes can feel so different from the middle of the day.",
                          show="A big slice of volume at one moment"),
                 ]),
            dict(id="whyclose", chapter="Why the close matters", kind="cards", fixed=True,
                 heading="Why the close matters", segs=[
                     dict(say="Why do so many orders wait for the close? Because index funds try to match their index, "
                              "and the index uses closing prices.", show="Index funds aim for the closing price"),
                     dict(say="Index changes also take effect at the close. The S&P 500 updates share counts and float "
                              "after the close on the third Friday of March, June, September and December.",
                          show="S&P 500 rebalance: 3rd Friday, quarterly"),
                     dict(say="FTSE Russell now rebuilds its indexes twice a year. The December twenty twenty six "
                              "reconstitution takes effect after the close on Friday, December eleventh.",
                          show="Russell: June and December, after the close"),
                     dict(say="Those days can be huge. CME notes that about two hundred and seventeen billion dollars "
                              "traded in the closing moments of the June twenty twenty five Russell day.",
                          show="June 2025 Russell close: $217.2B traded"),
                     dict(say="So on rebalance days, expect very large closing volume. That doesn't tell you the "
                              "direction. It only tells you the close will be busy.", show="Busy close, not a direction"),
                 ]),
            dict(id="late", chapter="The last half hour", kind="pattern", path=_LATE_PUSH, noise=0.01,
                 heading="THE LAST HALF HOUR (EXAMPLE)",
                 marks=[dict(kind="zone", y0=0.45, y1=0.53, x0=0, x1=23, label="QUIET AFTERNOON", color="muted",
                             phase=1),
                        dict(kind="text", x=24, y=0.40, text="CLOSING ORDERS ARRIVE", color="accent", phase=2)],
                 segs=[
                     dict(upto=23, phase=1,
                          say="Here's another illustrative chart. Many afternoons are quiet, with price moving sideways "
                              "in a range."),
                     dict(upto=29, phase=2,
                          say="Then in the last half hour, things can change. Imbalance news comes out, closing orders "
                              "arrive, and price can push hard in one direction."),
                     dict(upto=29, phase=2,
                          say="Single stocks also have safety bands called limit up, limit down. If a stock moves too far "
                              "too fast, it gets a short pause, usually five minutes."),
                     dict(upto=29, phase=2,
                          say="For larger stocks those bands double in the last twenty five minutes, so late moves can "
                              "run further before a pause. Plan your exits before this part of the day."),
                 ]),
            dict(id="early", chapter="Early closes and holidays", kind="compare", fixed=True,
                 heading="Early closes (NYSE calendar)",
                 cols=["Date", "What happens"],
                 rows=[["Thu Dec 24, 2026", "Early close, 1:00 pm ET"],
                       ["Fri Dec 25, 2026", "Closed, Christmas"],
                       ["Fri Nov 26, 2027", "Early close, 1:00 pm ET"],
                       ["Mon Jul 3, 2028", "Early close, 1:00 pm ET"]],
                 segs=[
                     dict(rows=0, say="Some days are shorter. Around certain holidays, US stock markets close early, at "
                                      "one p.m. Eastern. Here are a few examples from the NYSE calendar."),
                     dict(rows=1, say="Thursday, December twenty fourth, twenty twenty six, is an early close at one p.m."),
                     dict(rows=2, say="And the next day, Friday, December twenty fifth, the market is closed for "
                                      "Christmas."),
                     dict(rows=4, say="The day after Thanksgiving in twenty twenty seven, and July third, twenty twenty "
                                      "eight, are early closes too."),
                     dict(rows=4, say="On an early close day, the closing auction moves earlier as well, and liquidity is "
                                      "often thin. Check the NYSE calendar every year, and your broker's own hours."),
                 ]),
            dict(id="breakers", chapter="Circuit breakers", kind="compare", fixed=True,
                 heading="Circuit breakers (example)",
                 cols=["Level", "S&P 500 drop", "From 6,000", "What happens"],
                 rows=[["Level 1", "7%", "5,580", "15-min halt (before 3:25 pm)"],
                       ["Level 2", "13%", "5,220", "15-min halt (before 3:25 pm)"],
                       ["Level 3", "20%", "4,800", "Halt until 4 am next day or later"]],
                 segs=[
                     dict(rows=0, say="Finally, the biggest safety net. If the S&P 500 falls too far in one day, all US "
                                      "stock trading pauses. These are market-wide circuit breakers."),
                     dict(rows=1, say="They're measured against the prior day's close. With an example close of six "
                                      "thousand, a seven percent drop is five thousand five hundred and eighty. That's "
                                      "Level 1."),
                     dict(rows=2, say="A thirteen percent drop, to five thousand two hundred and twenty, is Level 2. "
                                      "Before three twenty five p.m., Level 1 or 2 halts trading for fifteen minutes."),
                     dict(rows=3, say="A twenty percent drop, to four thousand eight hundred, is Level 3. Trading stops, "
                                      "and under the twenty twenty six wording it doesn't resume until four a.m. Eastern "
                                      "or later on the next trading day."),
                     dict(rows=3, say="Only declines trigger them. On early close days the three twenty five cutoff "
                                      "becomes twelve twenty five. Index futures have their own price limits, covered in "
                                      "our Futures Trading playlist."),
                 ]),
            dict(id="mistakes", chapter="Mistakes and a routine", kind="cards", fixed=True,
                 heading="Common mistakes, and a routine", segs=[
                     dict(say="Let's finish the teaching with the most common mistakes.", show=None),
                     dict(say="Mistake one: chasing the first big candle after the open. Spreads are wide and moves can "
                              "reverse fast. Many traders wait a few minutes.", show="Don't chase the first candle"),
                     dict(say="Mistake two: using market orders in thin pre-market or overnight trading. Use limit "
                              "orders, and know your broker's rules.", show="Thin sessions: use limit orders"),
                     dict(say="Mistake three: forgetting the calendar. Check for early closes, holidays and rebalance "
                              "days before the week starts.", show="Check the calendar every week"),
                     dict(say="A simple routine: before the open, note yesterday's close and the overnight move. Decide "
                              "your levels and your maximum loss for the day.",
                          show="Before the open: levels and a loss limit"),
                     dict(say="Before the close, decide whether you'll be flat or hold, and act before the last minutes. "
                              "Don't let the closing rush make the decision for you.",
                          show="Before the close: flat or hold, decided early"),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Where is the official closing price set?",
                          options=["In the overnight session", "In the regular-session close",
                                   "In the after-hours session"], answer=1, tag="THE CLOSE"),
                     dict(text="An index closed at 6,000 and opens at 6,030. How big is the gap?",
                          options=["0.5%", "3%", "30%"], answer=0, tag="THE GAP"),
                     dict(text="After a Level 3 circuit breaker, trading resumes...",
                          options=["After 15 minutes", "After 1 hour", "At 4 am ET next trading day or later"],
                          answer=2, tag="LEVEL 3"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Where is the official closing price set? A, in the overnight "
                             "session. B, in the regular session close. Or C, in the after-hours session.",
                          "The answer is B, the regular session close.",
                          "The closing auction or the closing cross sets it. Extended-hours trades don't change the "
                          "official close.") +
                       _q(1, "Question two. An index closed at six thousand and opens at six thousand and thirty. How "
                             "big is the gap? A, half a percent. B, three percent. Or C, thirty percent.",
                          "The answer is A, half a percent.",
                          "Thirty points divided by six thousand is zero point zero zero five, or half a percent.") +
                       _q(2, "Question three. After a Level 3 circuit breaker, when does trading resume? A, after fifteen "
                             "minutes. B, after one hour. Or C, at four a.m. Eastern on the next trading day, or later.",
                          "The answer is C.",
                          "A twenty percent drop stops trading for the day. Under the twenty twenty six wording, it "
                          "resumes at four a.m. Eastern on the next trading day or later.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The core US session is nine thirty to four Eastern. That's where the official open and close "
                         "are set, even with the new 23/5 sessions.", show="Core session 9:30-4:00 ET sets the close"),
                dict(say="At the open, a night of news is priced in at once, so indices often gap.",
                     show="The open: news priced in, gaps"),
                dict(say="At the close, the NYSE auction and the Nasdaq Closing Cross match huge orders at one price.",
                     show="The close: auction and cross, one price"),
                dict(say="Early closes, rebalance days and circuit breakers change the day. Check the calendar.",
                     show="Check early closes and rebalance days"),
                dict(say="Use limit orders in thin sessions, and decide your plan before the bell, not during it.",
                     show="Limit orders in thin sessions; plan first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson of this series, we'll look at the busiest weeks of the quarter: Earnings "
                         "Season and Index Moves.", show="Next: Earnings Season and Index Moves"),
                dict(say="Every lesson in this series is in the Stock Indices Trading playlist, in order.",
                     show="Playlist: Stock Indices Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-135  (topic 574)
    "a135_earnings_season_index": dict(
        code="A-135", track="A", topics=[574], playlist=INDICES, series=SERIES,
        title="Earnings Season and Index Moves",
        titles=["Earnings Season Explained: How Company Results Move the S&P 500 and Nasdaq-100 (Indices 8)",
                "Earnings Beats, Misses and Guidance: What Index Traders Need to Know About Earnings Season",
                "How One Big Earnings Report Can Move a Whole Stock Index (Beginner Explanation)"],
        thumb=("EARNINGS", "SEASON", "AND INDICES"), thumb_tag="INDICES LESSON 8",
        thumb_setup="impulse", panel_tag="INDICES\nlesson 8",
        level="Stock Indices Trading - lesson 8", seo_setup=None,
        extra_tags=["earnings season explained", "earnings beat and miss", "earnings guidance", "eps explained",
                    "how earnings move the stock market", "s&p 500 earnings season", "trading earnings season",
                    "index futures after hours", "stock index for beginners"],
        hashtags=["#earnings", "#sp500", "#stockmarket", "#learntotrade"],
        summary=("Lesson 8 of the Stock Indices Trading series from the ShinobiMaster Trading Academy. Learn what "
                 "earnings season is, when most S&P 500 companies report (using FactSet's 2026 scorecards), what a "
                 "beat, a miss and guidance mean, how one big company's report can move a whole cap-weighted index, "
                 "and how index futures react after hours. Every number is an illustrative example. Education, not "
                 "financial advice."),
        objectives=["What an earnings report is, and what EPS means",
                    "When earnings season happens (FactSet 2026 pace)",
                    "Beats, misses and guidance",
                    "How one big report moves a whole index",
                    "After-hours reactions in index futures",
                    "A careful routine for earnings weeks"],
        facts_checked="2026-12-06",
        sources=[_FS_OCT16, _FS_OCT30, _FS_AUG7, _FINRA_EXT, _NQ, _ES],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_IDX_UP, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Four times a year, thousands of companies tell the world how much money they made. Those "
                              "weeks are called earnings season."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="One report from one giant company can move a whole index, sometimes even after the "
                              "market has closed."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to this lesson of the Stock Indices Trading series. Today, what earnings season "
                              "is, how to read a beat or a miss, and how it all shows up in the index."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what an earnings report is, and what earnings per share means.",
                     show="What earnings reports and EPS are"),
                dict(say="Then when earnings season happens, using real data on the pace of reports.",
                     show="When the season happens"),
                dict(say="Next, beats, misses and guidance, the three words you'll hear all season.",
                     show="Beats, misses and guidance"),
                dict(say="Then how one big company's report can move a whole index, including after hours.",
                     show="How one report moves the index"),
                dict(say="And finally, mistakes to avoid, a careful routine, and a short quiz.",
                     show="Mistakes, a routine, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="As always, this is education, not financial advice. Companies are never named here as tips.",
                     show="Education, not financial advice"),
                dict(say="Every number in this lesson is an example. Earnings dates and results change every quarter, "
                         "so check the company's investor relations page.",
                     show="Check the company's investor relations page"),
                dict(say="Earnings reactions can be big and fast, and they often happen outside regular hours, when "
                         "trading is thinner.", show="Reactions can be big, fast, after hours"),
                dict(say="So the first goal in earnings season is not profit. It's not getting surprised.",
                     show="First goal: don't get surprised"),
            ]),
            dict(id="what", chapter="What earnings are", kind="cards", heading="What an earnings report is", segs=[
                dict(say="A public company in the US reports its results every quarter, which means every three months.",
                     show="Public companies report every quarter"),
                dict(say="Revenue is all the money that came in from sales. Earnings, or profit, is what's left after "
                         "the costs.", show="REVENUE: sales.  EARNINGS: profit after costs"),
                dict(say="Earnings per share, or E P S, is the profit divided by the number of shares. It lets you "
                         "compare one quarter with another.", show="EPS = profit / number of shares"),
                dict(say="Before the report, analysts publish their own estimates. The average of those is called the "
                         "consensus.", show="CONSENSUS: the average analyst estimate"),
                dict(say="The market mostly reacts to the difference between the result and that consensus, not to "
                         "the result on its own.", show="The market reacts to the surprise"),
                dict(say="So a company can report record profits and still drop, if the market hoped for even more. "
                         "Keep that in mind for the rest of the lesson.", show="Record profit can still disappoint"),
            ]),
            dict(id="season", chapter="When the season runs", kind="compare", fixed=True,
                 heading="Pace of S&P 500 reports (FactSet, 2026)",
                 cols=["Quarter", "By this date", "Share reported"],
                 rows=[["Q3 2026", "Oct 16", "9%"],
                       ["Q3 2026", "Oct 23", "24%"],
                       ["Q3 2026", "Oct 30", "60%"],
                       ["Q2 2026", "Jul 31", "61%"],
                       ["Q2 2026", "Aug 7", "88%"]],
                 segs=[
                     dict(rows=0, say="So when is earnings season? FactSet, a financial data company, tracks how many S&P "
                                      "500 companies have reported. Here's the pace from its twenty twenty six reports."),
                     dict(rows=1, say="For the third quarter of twenty twenty six, only about nine percent had reported by "
                                      "October sixteenth."),
                     dict(rows=3, say="By October twenty third it was twenty four percent, and by October thirtieth, sixty "
                                      "percent. That's a fast ramp."),
                     dict(rows=5, say="The second quarter looked similar. Sixty one percent by July thirty first, and "
                                      "eighty eight percent by August seventh."),
                     dict(rows=5, say="So the bulk of reports land from the middle of the month after a quarter ends, to "
                                      "about five or six weeks after it. A few, like some retailers with different "
                                      "business years, report later."),
                 ]),
            dict(id="first", chapter="Who reports first", kind="cards", heading="Who reports first", segs=[
                dict(say="Who goes first? Big US banks are usually among the first to report, so traders watch them as "
                         "an early read on the economy.", show="Big banks: usually among the first"),
                dict(say="That's a widely followed habit, not a rule. Dates are set by each company, so check its "
                         "investor relations page.", show="A habit, not a rule: check each company"),
                dict(say="Then come the giant companies that carry a lot of weight in the big indices. Their weeks are "
                         "usually the busiest.", show="Then the index heavyweights"),
                dict(say="Many companies report right after the four p.m. close, or before the nine thirty open. So "
                         "the reaction often starts in extended hours.", show="Reports: often after 4 pm or before 9:30"),
                dict(say="Most earnings calendars show the date and whether it's before the open or after the close. "
                         "That one detail tells you when the risk arrives.", show="Before the open, or after the close?"),
            ]),
            dict(id="beat", chapter="Beat or miss", kind="flow", fixed=True, heading="A beat (example numbers)",
                 nodes=[("Consensus", "EPS $2.00"), ("Actual", "EPS $2.10"), ("Surprise", "+5% beat"),
                        ("Guidance", "The outlook"), ("Reaction", "Up or down")],
                 segs=[
                     dict(upto=0, say="Let's walk through a beat with example numbers. Analysts expect earnings per share "
                                      "of two dollars. That's the consensus."),
                     dict(upto=1, say="The company reports two dollars and ten cents."),
                     dict(upto=2, say="Ten cents above two dollars is a five percent surprise. FactSet calls this a "
                                      "positive E P S surprise. Everyone else calls it a beat."),
                     dict(upto=2, say="A miss is the opposite: the result comes in below the consensus. The same idea "
                                      "works for revenue."),
                     dict(upto=3, say="But the report has a second part: guidance. That's the company's own forecast for "
                                      "the next quarters."),
                     dict(upto=4, note="A beat is not a promise that the price goes up.",
                          say="And the price reaction depends on both. A stock can fall after a beat if the guidance "
                              "disappoints."),
                 ]),
            dict(id="cases", chapter="Why beats can fall", kind="compare",
                 heading="Result, outlook, reaction",
                 cols=["Result", "Guidance", "A possible reaction"],
                 rows=[["Beat", "Raised", "Often up, if not already expected"],
                       ["Beat", "Cut", "Can fall despite the beat"],
                       ["Miss", "Raised", "Can rise despite the miss"],
                       ["In line", "Unchanged", "Often small, but not always"]],
                 segs=[
                     dict(rows=0, say="Here's why earnings reactions confuse beginners. Look at these combinations."),
                     dict(rows=1, say="A beat with raised guidance often goes up, but not if the market already expected "
                                      "even more."),
                     dict(rows=2, say="A beat with cut guidance can fall. The market cares about the future more than "
                                      "the past quarter."),
                     dict(rows=3, say="A miss with raised guidance can rise, for the same reason."),
                     dict(rows=4, say="And an in-line report is often a small move, but surprises in the details or on "
                                      "the call can still move it."),
                     dict(rows=4, say="So never assume a direction from the headline alone. These are possibilities, not "
                                      "rules."),
                 ]),
            dict(id="guidance", chapter="What guidance is", kind="cards", heading="Guidance, in plain English",
                 segs=[
                     dict(say="Guidance is what the company itself expects for the coming quarter or year: sales, "
                              "profit, sometimes costs.", show="GUIDANCE: the company's own forecast"),
                     dict(say="Not every company gives it, and some give a range instead of one number.",
                          show="Some give a range, some give none"),
                     dict(say="FactSet counts how many companies give negative guidance, below the consensus, and "
                              "positive guidance, above it.", show="Negative or positive vs the consensus"),
                     dict(say="Many reports also come with a conference call, where managers answer analysts' "
                              "questions. Prices can move again during the call.", show="The call can move price again"),
                     dict(say="For index traders, guidance from the biggest members can change the mood of the whole "
                              "market for days.", show="Big members' guidance can move the mood"),
                 ]),
            dict(id="weight", chapter="One stock, whole index", kind="compare", fixed=True,
                 heading="One member's move (example numbers)",
                 cols=["Index weight", "Stock move", "Effect on the index"],
                 rows=[["6%", "+10%", "about +0.6%"],
                       ["6%", "-8%", "about -0.48%"],
                       ["0.1%", "+10%", "about +0.01%"]],
                 segs=[
                     dict(rows=0, say="Why can one company move a whole index? Because the big indices are weighted by "
                                      "company size, as we saw in How Indices Are Weighted: Market Cap vs Price."),
                     dict(rows=1, say="Example numbers. Say one company is six percent of an index, and its stock jumps "
                                      "ten percent after a report. Six percent of ten percent is about zero point six "
                                      "percent for the whole index."),
                     dict(rows=2, say="If it falls eight percent instead, the index loses about zero point four eight "
                                      "percent, with every other stock unchanged."),
                     dict(rows=3, say="But a company that is only zero point one percent of the index, moving the same "
                                      "ten percent, adds only about zero point zero one percent."),
                     dict(rows=3, say="So in earnings season, the few largest members can matter more than hundreds of "
                                      "small ones. Check the index provider for current weights; we don't quote them "
                                      "here."),
                 ]),
            dict(id="afterhours", chapter="After-hours reactions", kind="pattern", path=_GAP_OPEN, noise=0.012,
                 fixed=True, heading="AN AFTER-HOURS REACTION (EXAMPLE)",
                 marks=[dict(kind="hline", y=0.47, label="4 PM CLOSE", color="level", x0=8.5, phase=1),
                        dict(kind="text", x=10, y=0.30, text="REPORT AFTER THE CLOSE", color="accent", phase=2),
                        dict(kind="measure", x=17, y0=0.47, y1=0.62, label="+50 NQ PTS", phase=3)],
                 segs=[
                     dict(upto=16, phase=1,
                          say="Here's an illustrative futures chart. The stock market closes at four p.m., but index "
                              "futures keep trading on CME Globex."),
                     dict(upto=16, phase=2,
                          say="A big Nasdaq-100 company reports right after the close. The news hits the futures market "
                              "straight away."),
                     dict(upto=17, phase=3,
                          say="Say the N Q futures jump fifty points. At twenty dollars a point, that's one thousand "
                              "dollars per contract. On the micro, M N Q, at two dollars a point, it's one hundred."),
                     dict(upto=30, phase=3,
                          say="Fewer people trade at that hour, so moves can be jumpy, and they can reverse when the "
                              "regular session opens. Example numbers only."),
                 ]),
            dict(id="scorecard", chapter="The season scorecard", kind="cards", fixed=True,
                 heading="How the season is scored", segs=[
                     dict(say="Each week, data firms publish a scorecard for the season so far.", show=None),
                     dict(say="FactSet reports the share of S&P 500 companies beating estimates, compared with the five "
                              "year and ten year averages.", show="% beating, vs 5- and 10-year averages"),
                     dict(say="For example, its twenty twenty six reports compared results with a five year average of "
                              "seventy eight percent beating.", show="2026 reports: 5-year average of 78%"),
                     dict(say="Notice how high that average is. Most companies beat in a typical quarter, so a beat on its "
                              "own is ordinary news. The size of the surprise and the guidance matter more.", show="Beats are common news"),
                     dict(say="Scorecards change every week, so we don't quote this season's numbers. Look them up when "
                              "you need them.", show="Scorecards change weekly: look them up"),
                 ]),
            dict(id="stockvsindex", chapter="Index or single stock?", kind="cards",
                 heading="Index or single stock?", segs=[
                     dict(say="Why do many traders follow earnings through an index instead of single stocks? Because "
                              "an index spreads the risk over many companies.", show="An index spreads the risk"),
                     dict(say="One stock can jump or drop by a large amount on its own report. The whole index usually "
                              "moves much less, because good and bad reports partly cancel out.",
                          show="Good and bad reports partly cancel out"),
                     dict(say="But spread out doesn't mean safe. In an index with heavy top weights, a handful of reports "
                              "can still push the whole index in one direction.",
                          show="Heavy top weights still matter"),
                     dict(say="Earnings weeks also overlap with other big events, like inflation and jobs reports. We "
                              "cover economic releases in our Futures Trading playlist.",
                          show="Watch economic releases too"),
                     dict(say="So during the season, keep two calendars side by side: the earnings calendar and the "
                              "economic calendar.", show="Two calendars: earnings + economic"),
                     dict(say="And when the season ends, the market often settles into quieter weeks, until the next "
                              "quarter's reports begin. That's a tendency, not a rule.",
                          show="Quieter weeks between seasons: a tendency"),
                 ]),
            dict(id="routine", chapter="An earnings-week routine", kind="flow",
                 heading="An earnings-week routine",
                 nodes=[("Calendar", "Who reports when"), ("Weights", "Biggest members"), ("Size", "Smaller, or none"),
                        ("Timing", "Before or after"), ("Review", "What happened")],
                 segs=[
                     dict(upto=0, say="Here's a careful routine for earnings weeks. Start with the calendar: who reports, "
                                      "and on which day."),
                     dict(upto=1, say="Mark the biggest index members. Those are the reports that can move your index."),
                     dict(upto=2, say="Decide your size before the week starts. Many traders trade smaller around big "
                                      "reports, or don't hold positions through them at all."),
                     dict(upto=3, say="Note the timing. A report after the close means a possible gap at the next open. "
                                      "Your stop may not protect you inside a gap."),
                     dict(upto=4, say="And afterwards, review. Write down what the report said and how the index "
                                      "reacted. Over a few seasons, you'll learn far more than any headline teaches."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Let's look at the most common mistakes in earnings season.", show=None),
                dict(say="Mistake one: betting on a direction because you think the company will beat. Even a correct "
                         "guess can lose money.", show="Guessing the beat is not a plan"),
                dict(say="Mistake two: holding a big position through a report without knowing the date.",
                     show="Not knowing the report date"),
                dict(say="Mistake three: trusting a stop inside a gap. If price jumps past your stop, the fill can be "
                         "much worse.", show="Stops can't stop gaps"),
                dict(say="Mistake four: reading too much into one report. The index is many companies. One result rarely "
                         "decides the trend.", show="One report rarely decides the trend"),
                dict(say="Mistake five: trading the first seconds after a report. Spreads widen and prices jump around "
                         "while everyone reads the numbers. Many traders wait for things to settle.",
                     show="The first seconds are the messiest"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Consensus EPS is $2.00 and the result is $2.10. This is...",
                          options=["A 5% beat", "A 10% beat", "A miss"], answer=0, tag="BEAT OR MISS"),
                     dict(text="A stock is 6% of an index and rises 10%. The index effect is about...",
                          options=["+0.06%", "+0.6%", "+6%"], answer=1, tag="INDEX WEIGHT"),
                     dict(text="A company beats estimates but cuts guidance. The stock...",
                          options=["Must go up", "Must go down", "Can fall despite the beat"], answer=2,
                          tag="GUIDANCE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Consensus earnings per share is two dollars, and the result is two "
                             "dollars ten. Is this A, a five percent beat? B, a ten percent beat? Or C, a miss?",
                          "The answer is A, a five percent beat.",
                          "Ten cents above two dollars, divided by two dollars, is five percent.") +
                       _q(1, "Question two. A stock is six percent of an index, and it rises ten percent. With everything "
                             "else unchanged, the index effect is about: A, zero point zero six percent. B, zero point "
                             "six percent. Or C, six percent.",
                          "The answer is B, about zero point six percent.",
                          "Six percent of ten percent is zero point six percent.") +
                       _q(2, "Question three. A company beats estimates but cuts its guidance. What happens to the stock? "
                             "A, it must go up. B, it must go down. Or C, it can fall despite the beat.",
                          "The answer is C.",
                          "The market cares about the future, so weak guidance can outweigh a beat. Nothing is a "
                          "must.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Companies report every quarter. Most S&P 500 reports land from mid-month to about six weeks "
                         "after the quarter ends.", show="Most reports: mid-month to ~6 weeks after"),
                dict(say="A beat or a miss is measured against the consensus estimate.",
                     show="Beat or miss = vs the consensus"),
                dict(say="Guidance, the company's forecast, can matter more than the result.",
                     show="Guidance can matter more"),
                dict(say="In a cap-weighted index, the largest members' reports move the index most.",
                     show="Big members move the index most"),
                dict(say="Know the dates and the timing, size carefully, and remember stops can't stop gaps.",
                     show="Know the dates; size carefully"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson of this series, we'll look at the market's fear gauge: The VIX and Market "
                         "Fear.", show="Next: The VIX and Market Fear"),
                dict(say="Every lesson in this series is in the Stock Indices Trading playlist, in order.",
                     show="Playlist: Stock Indices Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-136  (topic 575)
    "a136_vix_market_fear": dict(
        code="A-136", track="A", topics=[575], playlist=INDICES, series=SERIES,
        title="The VIX and Market Fear",
        titles=["The VIX Explained: What the Fear Index Really Measures and How Traders Use It (Indices 9)",
                "What Is the VIX? Implied Volatility, S&P 500 Options and Why You Can't Buy the VIX Itself",
                "VIX for Beginners: Reading a VIX Number, VIX Futures, and Common Myths About Market Fear"],
        thumb=("THE VIX", "AND MARKET", "FEAR"), thumb_tag="INDICES LESSON 9",
        thumb_setup="impulse", panel_tag="INDICES\nlesson 9",
        level="Stock Indices Trading - lesson 9", seo_setup=None,
        extra_tags=["vix explained", "what is the vix", "fear index", "implied volatility explained",
                    "vix futures explained", "cboe volatility index", "s&p 500 options volatility",
                    "how to read the vix", "stock market volatility"],
        hashtags=["#vix", "#volatility", "#sp500", "#learntotrade"],
        summary=("Lesson 9 of the Stock Indices Trading series from the ShinobiMaster Trading Academy. Learn what the "
                 "Cboe Volatility Index (VIX) measures, how it is calculated from S&P 500 options at a high level, how "
                 "to turn a VIX number into a rough expected move, why it tends to rise when stocks fall, and why you "
                 "can't buy the VIX itself, only products like VIX futures and options that behave differently. "
                 "All VIX levels are illustrative. Education, not financial advice."),
        objectives=["What volatility is, in plain English",
                    "What the VIX measures, and where it comes from",
                    "How the VIX is calculated, at a high level",
                    "Turning a VIX number into a rough expected move",
                    "Why you can't buy the VIX itself",
                    "Using the VIX as context, not as a signal"],
        facts_checked="2026-12-06",
        sources=[_VIX_METH, _VIX_FAQ, _MES, _SP500],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_SELLOFF, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="When the stock market drops fast, you'll hear one number on the news again and again: the "
                              "VIX, often called the fear index."),
                     dict(upto=20, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="But what does it actually measure? And why can't you simply buy it, like a stock?"),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to this lesson of the Stock Indices Trading series. Today, the VIX: what it is, "
                              "how to read it, and how traders use it, honestly."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what volatility means, in plain English.", show="What volatility is"),
                dict(say="Then what the VIX measures, where it comes from, and how it's calculated, without the "
                         "heavy maths.", show="What the VIX measures, and how"),
                dict(say="Next, how to turn a VIX number into a rough expected move for the index.",
                     show="A VIX number as a rough move"),
                dict(say="Then why you can't buy the VIX itself, and how VIX futures are different.",
                     show="Why you can't buy the VIX itself"),
                dict(say="And finally, how to use it as context, the myths to avoid, and a short quiz.",
                     show="Context, myths, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This lesson is education, not financial advice.", show="Education, not financial advice"),
                dict(say="Every VIX level in this lesson is an example. We never quote today's reading, because it "
                         "changes all day.", show="VIX levels here are examples"),
                dict(say="Products linked to the VIX, like VIX futures and options, are complex and can lose value "
                         "fast. They're not beginner products.", show="VIX products are complex"),
                dict(say="Our goal today is understanding, so the next time the VIX is in the news, you know what it "
                         "really says, and what it doesn't.", show="Goal: understand what it really says"),
            ]),
            dict(id="vol", chapter="What volatility is", kind="cards", heading="Volatility, in plain English",
                 segs=[
                     dict(say="Volatility is how much prices swing. A calm market moves a little each day. A wild market "
                              "moves a lot, up and down.", show="VOLATILITY: how much prices swing"),
                     dict(say="Historical volatility looks backward. It measures how much prices actually moved in the "
                              "past.", show="HISTORICAL: how much it did move"),
                     dict(say="Implied volatility looks forward. It's the amount of movement that option prices suggest "
                              "people expect.", show="IMPLIED: how much options expect"),
                     dict(say="Options are contracts that pay off if price moves past a level. When people expect bigger "
                              "moves, options cost more, and implied volatility rises.",
                          show="Bigger expected moves = dearer options"),
                     dict(say="The VIX is a measure of implied volatility. It's about what the market expects, not what "
                              "already happened.", show="The VIX = expected, not past, volatility"),
                     dict(say="Volatility is about the size of moves, not their direction. A market can be very volatile "
                              "while going up, and calm while going down.", show="Size of moves, not direction"),
                 ]),
            dict(id="what", chapter="What the VIX is", kind="cards", fixed=True, heading="The Cboe Volatility Index",
                 segs=[
                     dict(say="The VIX is the Cboe Volatility Index. Cboe, an exchange group, introduced it in nineteen "
                              "ninety three.", show="Cboe Volatility Index, since 1993"),
                     dict(say="The first version used options on the S&P 100 index. Today it uses options on the S&P "
                              "500, often written S P X.", show="Today: built from S&P 500 (SPX) options"),
                     dict(say="Cboe says it's designed to measure the market's expectation of thirty day, forward "
                              "looking volatility of the US stock market.", show="Expected volatility, next 30 days"),
                     dict(say="It's shown as an annualized percentage. That means the expected swing is scaled up to a "
                              "full year, even though it looks only thirty days ahead.",
                          show="Shown as an annualized %"),
                     dict(say="So a VIX of twenty, as an example, means options are pricing in yearly swings of about "
                              "twenty percent, up or down.", show="Example: VIX 20 = about 20% a year"),
                 ]),
            dict(id="calc", chapter="How it's calculated", kind="flow", fixed=True,
                 heading="How the VIX is built (simplified)",
                 nodes=[("SPX options", "Many puts, calls"), ("Midpoints", "Bid-ask middle"),
                        ("Two dates", "Around 30 days"), ("30 days", "Interpolated"), ("VIX", "Annual %")],
                 segs=[
                     dict(upto=0, say="Here's how it's built, in simple steps. It starts with S&P 500 options: many out of "
                                      "the money puts and calls."),
                     dict(upto=0, say="Out of the money means the option's level is away from the current price. A put "
                                      "pays if the index falls, a call pays if it rises."),
                     dict(upto=1, say="Cboe uses the midpoint of each option's quote, halfway between the bid and the "
                                      "ask, from its own options exchange."),
                     dict(upto=2, say="It uses two expirations around thirty days away, one nearer and one further out."),
                     dict(upto=3, say="Then it blends the two, so the result always looks exactly thirty days ahead."),
                     dict(upto=4, note="Full details: the Cboe VIX methodology.",
                          say="Finally, it reports the result as an annualized percentage. That number is the VIX."),
                 ]),
            dict(id="read", chapter="Reading a VIX number", kind="compare", fixed=True,
                 heading="A VIX of 20 (example numbers)",
                 cols=["Step", "Maths", "Result"],
                 rows=[["Yearly swing", "VIX 20", "about 20%"],
                       ["One month", "20 / square root of 12", "about 5.8%"],
                       ["On 6,000", "6,000 x 5.8%", "about 346 points"],
                       ["One day", "20 / square root of 252", "about 1.26%"]],
                 segs=[
                     dict(rows=0, say="How do you turn a VIX number into something you can picture? Here's a rough rule "
                                      "of thumb, with example numbers."),
                     dict(rows=1, say="A VIX of twenty means options are pricing yearly swings of about twenty percent."),
                     dict(rows=2, say="To get one month, divide by the square root of twelve, which is about three point "
                                      "four six. Twenty divided by that is about five point eight percent."),
                     dict(rows=3, say="With an illustrative index level of six thousand, that's a typical monthly swing of "
                                      "about three hundred and forty six points, up or down."),
                     dict(rows=4, say="For one day, divide by the square root of two hundred and fifty two, the usual "
                                      "number of trading days. That's about one point two six percent."),
                     dict(rows=4, say="This is a rough guide, not a promise. Real markets jump more than the simple maths "
                                      "assumes, and moves can be much bigger than the estimate."),
                 ]),
            dict(id="levels", chapter="Calm vs nervous", kind="compare", fixed=True,
                 heading="Two example VIX levels",
                 cols=["", "VIX 15 (example)", "VIX 30 (example)"],
                 rows=[["Yearly swing", "about 15%", "about 30%"],
                       ["One month", "about 4.3%", "about 8.7%"],
                       ["On 6,000, one month", "about 260 points", "about 520 points"],
                       ["One day", "about 0.94%", "about 1.89%"]],
                 segs=[
                     dict(rows=0, say="Now compare two example readings: a calmer fifteen and a nervous thirty."),
                     dict(rows=1, say="A VIX of fifteen prices yearly swings of about fifteen percent. Thirty prices about "
                                      "thirty percent, twice as much."),
                     dict(rows=2, say="For one month, that's about four point three percent against about eight point "
                                      "seven."),
                     dict(rows=3, say="On an illustrative index at six thousand, roughly two hundred and sixty points "
                                      "against five hundred and twenty."),
                     dict(rows=4, say="And for one day, about point nine four percent against about one point eight nine. "
                                      "When the VIX doubles, the expected swings double too."),
                 ]),
            dict(id="fear", chapter="Why it's called fear", kind="pattern", path=_SELLOFF, noise=0.012,
                 heading="A SHARP SELL-OFF (EXAMPLE)",
                 marks=[dict(kind="zone", y0=0.26, y1=0.72, x0=11.5, x1=18.5, label="FAST DROP", color="stop",
                             phase=2),
                        dict(kind="text", x=24, y=0.17, text="VIX TENDS TO RISE HERE", color="accent", phase=3)],
                 segs=[
                     dict(upto=11, phase=1,
                          say="Here's an illustrative index chart. At first the market drifts sideways, fairly calm."),
                     dict(upto=19, phase=2,
                          say="Then it drops sharply. Investors rush to protect themselves, and the most common protection "
                              "is buying put options."),
                     dict(upto=19, phase=3,
                          say="More demand makes those options dearer, so implied volatility rises, and the VIX tends to "
                              "rise with it. That's where the nickname, fear index, comes from."),
                     dict(upto=32, phase=3,
                          say="Notice the word tends. The VIX doesn't always move opposite to stocks, and a high VIX "
                              "doesn't tell you where the bottom is."),
                 ]),
            dict(id="whyrise", chapter="Fear and insurance", kind="cards", heading="Fear works like insurance",
                 segs=[
                     dict(say="Think of options as insurance for a portfolio. When people feel safe, few want to pay "
                              "much for insurance.", show="Options work like insurance"),
                     dict(say="When markets fall fast, everyone wants cover at once, and the price of that cover goes up.",
                          show="Panic = everyone wants cover at once"),
                     dict(say="Markets also tend to fall faster than they rise. So drops usually lift expected volatility "
                              "more than rallies do.", show="Drops lift the VIX more than rallies"),
                     dict(say="That's why the VIX often spikes quickly in a sell-off, and then drifts lower slowly as "
                              "things calm down. A tendency, not a rule.",
                          show="Spikes fast, drifts down slowly: a tendency"),
                     dict(say="For index traders, a rising VIX is a reminder that the next few weeks may be rougher than "
                              "the last few. It's a reason to check your size, not a reason to panic.",
                          show="Rising VIX: check your size"),
                 ]),
            dict(id="notbuy", chapter="You can't buy the VIX", kind="cards", fixed=True,
                 heading="You can't buy the VIX itself", segs=[
                     dict(say="Here's the part many beginners miss. The VIX is a calculation. It's an index worked out "
                              "from option quotes.", show="The VIX is a calculation"),
                     dict(say="Cboe notes that the spot VIX values are not tradable prices. There's no button that buys "
                              "the VIX itself.", show="Spot VIX values are not tradable prices"),
                     dict(say="Spot just means the index's current calculated value.", show="SPOT: the current value"),
                     dict(say="What you can trade are products linked to it, mainly VIX futures and VIX options. And they "
                              "don't move one for one with the spot VIX.",
                          show="Only linked products, and they differ"),
                     dict(say="Compare that with the S&P 500. You can't buy an index either, but a fund like S P Y aims to "
                              "match it, before expenses. VIX products don't follow the spot VIX that closely.",
                          show="SPY aims to match the S&P 500; VIX products differ"),
                 ]),
            dict(id="futures", chapter="VIX futures and options", kind="compare", fixed=True,
                 heading="VIX futures and options (Cboe)",
                 cols=["", "VIX futures", "VIX options"],
                 rows=[["Where", "Cboe Futures Exchange (CFE)", "Cboe Options"],
                       ["Versions", "Standard and weekly", "Standard and weekly"],
                       ["Settle to", "A special opening quote", "A special opening quote"],
                       ["Usually expire", "Wednesday mornings", "Wednesday mornings"],
                       ["Price follows", "The expected future VIX", "The expected future VIX"]],
                 segs=[
                     dict(rows=0, say="Here's what Cboe says about the main VIX products."),
                     dict(rows=1, say="VIX futures trade on the Cboe Futures Exchange, C F E. VIX options trade on Cboe "
                                      "Options."),
                     dict(rows=2, say="Both come in standard, monthly versions and weekly versions."),
                     dict(rows=3, say="They settle to a special opening quotation, called the S O Q, on the settlement "
                                      "morning. It's a special calculation for settlement, separate from the regular VIX "
                                      "number."),
                     dict(rows=4, say="And they usually expire on Wednesday mornings, not on Fridays like many other "
                                      "products."),
                     dict(rows=5, say="Most important: their prices follow what the market expects the VIX to be at "
                                      "expiry, not the spot VIX today. Check Cboe for the current details."),
                 ]),
            dict(id="spotfut", chapter="Spot vs futures", kind="cards", heading="Why the products behave differently",
                 segs=[
                     dict(say="Why does that matter? Say the spot VIX jumps today. A VIX future that expires in a few "
                              "months may rise much less, because the market expects things to calm down by then.",
                          show="Far futures may move less than spot"),
                     dict(say="Only near expiry does a VIX future get pulled toward the settlement value.",
                          show="Near expiry, futures meet settlement"),
                     dict(say="So a product built on VIX futures can lose value over time, even when the spot VIX hardly "
                              "changes. Read the issuer's documents before going near one.",
                          show="Futures-based products can lose over time"),
                     dict(say="For most beginners, the VIX is far more useful as a gauge to read than as something to "
                              "trade.", show="Most useful as a gauge"),
                 ]),
            dict(id="context", chapter="Using it as context", kind="flow", fixed=True,
                 heading="The VIX as context (example)",
                 nodes=[("Read", "VIX level, trend"), ("Expect", "Bigger swings"), ("Wider stop", "10 to 20 pts"),
                        ("Smaller size", "2 MES to 1"), ("Same risk", "$100 either way")],
                 segs=[
                     dict(upto=0, say="So how can an index trader use the VIX? As context for planning. Start by noting "
                                      "the level and whether it's rising or falling."),
                     dict(upto=1, say="A higher VIX means bigger expected swings. Stops that worked in calm markets may "
                                      "get hit by normal noise."),
                     dict(upto=2, say="Example numbers. In a calm market, you use a ten point stop on M E S. In a "
                                      "nervous market, you widen it to twenty points."),
                     dict(upto=3, say="To keep the same risk, you cut your size. Two M E S contracts with a ten point stop, "
                                      "at five dollars a point, risk one hundred dollars."),
                     dict(upto=4, say="One contract with a twenty point stop also risks one hundred dollars. Bigger swings, "
                                      "smaller size, same risk."),
                     dict(upto=4, note="Example numbers. Slippage can make real losses bigger.",
                          say="Many traders also simply trade less when the VIX is very high. Sitting out is a valid "
                              "choice."),
                 ]),
            dict(id="myths", chapter="Myths and mistakes", kind="cards", heading="Myths and mistakes", segs=[
                dict(say="Let's clear up the most common myths.", show=None),
                dict(say="Myth one: a high VIX means the bottom is in. Sometimes the VIX stays high, and prices keep "
                         "falling.", show="A high VIX is not a bottom signal"),
                dict(say="Myth two: a low VIX means it's safe. Calm periods can end suddenly.",
                     show="A low VIX is not a safety promise"),
                dict(say="Myth three: the VIX always moves opposite to stocks. It tends to, but not every day.",
                     show="It tends to move opposite, not always"),
                dict(say="Myth four: VIX products track the VIX. They follow futures, which behave differently, as we "
                         "just saw.", show="VIX products don't track spot VIX"),
                dict(say="Treat the VIX like a weather report for the market. It helps you pack, but it doesn't tell you "
                         "where to go.", show="A weather report, not a map"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The VIX measures the market's expected volatility over the next...",
                          options=["30 days", "1 year", "1 week"], answer=0, tag="THE VIX"),
                     dict(text="Can you buy the spot VIX itself?",
                          options=["Yes, like a stock", "No, only linked products", "Only on Fridays"], answer=1,
                          tag="TRADABLE?"),
                     dict(text="Example: VIX 20. A rough one-month swing is about...",
                          options=["20%", "1.26%", "5.8%"], answer=2, tag="DO THE MATH"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The VIX measures the market's expected volatility over the next... "
                             "A, thirty days. B, one year. Or C, one week.",
                          "The answer is A, thirty days.",
                          "It looks thirty days ahead, and shows the result as an annualized percentage.") +
                       _q(1, "Question two. Can you buy the spot VIX itself? A, yes, like a stock. B, no, only linked "
                             "products. Or C, only on Fridays.",
                          "The answer is B.",
                          "The spot VIX is a calculation. You can only trade linked products, such as VIX futures and "
                          "options, and they behave differently.") +
                       _q(2, "Question three. With an example VIX of twenty, a rough one month swing is about: A, twenty "
                             "percent. B, one point two six percent. Or C, five point eight percent.",
                          "The answer is C, about five point eight percent.",
                          "Twenty divided by the square root of twelve is about five point eight. One point two six "
                          "percent is the rough one day figure.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The VIX is a calculation of expected thirty day volatility, from S&P 500 options, shown as a "
                         "yearly percentage.", show="Expected 30-day volatility from SPX options"),
                dict(say="Divide by the square root of twelve for a rough monthly swing.",
                     show="VIX / 3.46 = rough monthly %"),
                dict(say="It tends to rise when stocks fall sharply, because demand for puts rises.",
                     show="Tends to rise when stocks fall"),
                dict(say="You can't buy the VIX itself. VIX futures and options follow the expected future VIX.",
                     show="Can't buy it; futures follow expectations"),
                dict(say="Use it as context: bigger swings mean wider stops and smaller size.",
                     show="Context: wider stops, smaller size"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson of this series, we'll ask whether most stocks are joining a move: Market "
                         "Breadth: Advance-Decline and New Highs.", show="Next: Market Breadth"),
                dict(say="Every lesson in this series is in the Stock Indices Trading playlist, in order.",
                     show="Playlist: Stock Indices Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-137  (topic 576)
    "a137_market_breadth": dict(
        code="A-137", track="A", topics=[576], playlist=INDICES, series=SERIES,
        title="Market Breadth: Advance-Decline and New Highs",
        titles=["Market Breadth Explained: Advance-Decline Line, New Highs and Lows, % Above 200-Day (Indices 10)",
                "Is the Whole Market Rising or Just a Few Giants? Market Breadth for Index Traders",
                "Advance-Decline Line, McClellan Oscillator and New Highs: Breadth Indicators for Beginners"],
        thumb=("MARKET", "BREADTH", "EXPLAINED"), thumb_tag="INDICES LESSON 10",
        thumb_setup="structure", panel_tag="INDICES\nlesson 10",
        level="Stock Indices Trading - lesson 10", seo_setup=None,
        extra_tags=["market breadth explained", "advance decline line", "new highs new lows", "mcclellan oscillator",
                    "percent of stocks above 200 day moving average", "breadth divergence", "stock market internals",
                    "high low index", "index trading for beginners"],
        hashtags=["#marketbreadth", "#stockmarket", "#sp500", "#learntotrade"],
        summary=("Lesson 10 of the Stock Indices Trading series from the ShinobiMaster Trading Academy. Learn what "
                 "market breadth is and why it matters for cap-weighted indices: the advance-decline line, new highs "
                 "and new lows, the percentage of stocks above their 200-day moving average and the McClellan "
                 "Oscillator, with worked example numbers and an honest look at divergences. All readings are "
                 "illustrative. Education, not financial advice."),
        objectives=["What market breadth is, and why it matters",
                    "How a few giants can hide a weak market",
                    "Building an advance-decline line",
                    "New highs, new lows and the High-Low Index",
                    "% above the 200-day and the McClellan Oscillator",
                    "Using divergences as warnings, not signals"],
        facts_checked="2026-12-06",
        sources=[_SC_AD, _SC_HL, _SC_PCT, _SC_MCO, _SP500],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_IDX_UP, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="The index is up on the day. Great news, right? But here's a question most beginners never "
                              "ask: how many stocks actually went up?"),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Sometimes the whole market is rising together. Sometimes a few giant companies are carrying "
                              "everything, while most stocks quietly fall."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to this lesson of the Stock Indices Trading series. Today, market breadth: the "
                              "tools that tell those two situations apart."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what breadth means, and how a few giants can hide a weak market.",
                     show="What breadth is, and why it matters"),
                dict(say="Then the advance-decline line, built step by step with example numbers.",
                     show="The advance-decline line"),
                dict(say="Next, new highs and new lows, and the percentage of stocks above their two hundred day "
                         "average.", show="New highs, new lows, % above 200-day"),
                dict(say="Then the McClellan Oscillator, and what a breadth divergence is.",
                     show="The McClellan Oscillator and divergences"),
                dict(say="And finally, how to use breadth in a plan, its limits, and a short quiz.",
                     show="Using breadth, its limits, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This lesson is education, not financial advice.", show="Education, not financial advice"),
                dict(say="Breadth readings change every day, so we only teach what the indicators measure. Every number "
                         "here is an example.", show="We teach what they measure, not readings"),
                dict(say="Breadth tools give warnings and context. None of them works every time, and none of them "
                         "times the market by itself.", show="Warnings and context, not signals"),
                dict(say="Different data vendors count stocks in slightly different ways, so the same indicator can "
                         "show different values on different sites.", show="Vendors can show different values"),
            ]),
            dict(id="what", chapter="What breadth is", kind="cards", heading="What market breadth is", segs=[
                dict(say="Breadth means how wide a move is. Are most stocks joining in, or only a few?",
                     show="BREADTH: how many stocks join the move"),
                dict(say="A broad rally has many stocks rising together. A narrow rally is carried by a small group.",
                     show="Broad rally vs narrow rally"),
                dict(say="This matters most for indices weighted by company size, like the S&P 500. A few very large "
                         "members can move the whole index.", show="Matters most in cap-weighted indices"),
                dict(say="We saw how that weighting works in How Indices Are Weighted: Market Cap vs Price. Breadth "
                         "is how you check what's going on under the surface.",
                     show="Breadth looks under the surface"),
                dict(say="Traders sometimes call these tools market internals, because they look inside the index "
                         "instead of at its price.", show="Also called market internals"),
            ]),
            dict(id="fivestock", chapter="A five-stock example", kind="compare", fixed=True,
                 heading="A tiny 5-stock index (example)",
                 cols=["Stock", "Weight", "Move today", "Adds to index"],
                 rows=[["Giant", "40%", "+5%", "+2.0%"],
                       ["Stock B", "20%", "-1%", "-0.2%"],
                       ["Stock C", "15%", "-1%", "-0.15%"],
                       ["Stock D", "15%", "-1%", "-0.15%"],
                       ["Stock E", "10%", "-1%", "-0.1%"],
                       ["Index", "100%", "1 up, 4 down", "+1.4%"]],
                 segs=[
                     dict(rows=0, say="Let's see the problem with a tiny made up index of five stocks. Example numbers "
                                      "only."),
                     dict(rows=1, say="The giant is forty percent of the index, and today it rises five percent. Forty "
                                      "percent of five percent adds two percent to the index."),
                     dict(rows=5, say="The other four each fall one percent. Weighted by their size, together they take "
                                      "off only zero point six percent."),
                     dict(rows=6, say="So the index is up one point four percent, a strong looking day. But only one stock "
                                      "rose, and four fell."),
                     dict(rows=6, say="If all five had equal weight, the index would be up only zero point two percent. "
                                      "Same stocks, very different picture. That gap is what breadth tools are built to "
                                      "catch."),
                     dict(rows=6, say="It works the other way too. On some days the giant falls and drags the index "
                                      "down, while most smaller stocks actually rise. The index looks weak, but the "
                                      "market underneath is doing better."),
                 ]),
            dict(id="advdec", chapter="Advances and declines", kind="cards", heading="Advances and declines", segs=[
                dict(say="The simplest breadth count is advances and declines.", show=None),
                dict(say="An advancing stock, or advance, closed higher than the day before. A declining stock, or "
                         "decline, closed lower.", show="ADVANCE: closed up.  DECLINE: closed down"),
                dict(say="Net advances is simply advances minus declines. If three hundred stocks rose and two hundred "
                         "fell, net advances is plus one hundred.", show="NET ADVANCES = advances - declines"),
                dict(say="Each stock counts once, whatever its size. A giant company counts the same as a small one.",
                     show="Every stock counts once"),
                dict(say="You don't need to count them yourself. Charting platforms and data sites publish these counts "
                         "every day.", show="Data sites publish the counts daily"),
                dict(say="That's exactly why breadth is useful next to a cap-weighted index. It's the market's vote, "
                         "one stock, one vote.", show="One stock, one vote"),
            ]),
            dict(id="adline", chapter="Building the A-D line", kind="compare", fixed=True,
                 heading="Building an A-D line (example)",
                 cols=["Day", "Adv / Dec", "Net advances", "A-D line"],
                 rows=[["Day 1", "300 / 200", "+100", "100"],
                       ["Day 2", "250 / 250", "0", "100"],
                       ["Day 3", "180 / 320", "-140", "-40"]],
                 segs=[
                     dict(rows=0, say="The advance-decline line, or A D line, is a running total of net advances. Let's "
                                      "build one with example numbers, starting from zero."),
                     dict(rows=1, say="Day one: three hundred advances and two hundred declines. Net advances, plus one "
                                      "hundred. The line is at one hundred."),
                     dict(rows=2, say="Day two: two hundred and fifty each way. Net advances, zero. The line stays at one "
                                      "hundred."),
                     dict(rows=3, say="Day three: one hundred and eighty advances and three hundred and twenty declines. "
                                      "Net advances, minus one hundred and forty. The line drops to minus forty."),
                     dict(rows=3, say="The level of the line itself doesn't mean much, because it depends on the start. "
                                      "What matters is its direction, and whether it agrees with the index."),
                 ]),
            dict(id="reading", chapter="Reading the A-D line", kind="cards", heading="Reading the A-D line", segs=[
                dict(say="So how do you read it? Compare its direction with the index.", show=None),
                dict(say="If the index and the A D line both rise, most stocks are joining the move. That's called "
                         "confirmation.", show="Both rising = confirmation"),
                dict(say="If the index rises but the A D line falls, fewer and fewer stocks are taking part. That's a "
                         "divergence.", show="Index up, A-D down = divergence"),
                dict(say="The same works downward. If the index falls but the A D line holds up, the selling may be "
                         "narrower than it looks.", show="Index down, A-D up = narrow selling"),
                dict(say="A divergence is a warning to pay attention. It is not a sell signal, and it can last a long "
                         "time before anything happens.", show="A divergence is a warning, not a signal"),
            ]),
            dict(id="divchart", chapter="A breadth divergence", kind="pattern", path=_DIVERGE, noise=0.01,
                 heading="A BREADTH DIVERGENCE (EXAMPLE)",
                 marks=[dict(kind="point", at=17, where="high", label="HIGH", phase=1),
                        dict(kind="point", at=27, where="high", label="HIGHER HIGH", phase=2),
                        dict(kind="text", x=24, y=0.22, text="A-D LINE: LOWER HIGH", color="accent", phase=3)],
                 segs=[
                     dict(upto=18, phase=1,
                          say="Here's an illustrative index chart. The index climbs to a high."),
                     dict(upto=28, phase=2,
                          say="After a pullback, it climbs again and makes a higher high. On price alone, the trend looks "
                              "healthy."),
                     dict(upto=28, phase=3,
                          say="But in this example, the A D line made a lower high at the same time. Fewer stocks joined "
                              "the second push."),
                     dict(upto=34, phase=3,
                          say="Here the index then slipped back. But in real markets, divergences like this can go on for "
                              "weeks while the index keeps rising. Treat it as a reason for caution, never as a "
                              "certainty."),
                 ]),
            dict(id="highs", chapter="New highs and new lows", kind="cards", fixed=True,
                 heading="New highs and new lows", segs=[
                     dict(say="The second family of tools counts new highs and new lows.", show=None),
                     dict(say="A new high here means a stock trading at its highest level of the last fifty two weeks, "
                              "about one year. A new low is its lowest of the year.",
                          show="New 52-week highs vs new 52-week lows"),
                     dict(say="Record High Percent is new highs divided by new highs plus new lows, times one hundred.",
                          show="Record High % = highs / (highs + lows) x 100"),
                     dict(say="Example numbers. Forty new highs and ten new lows. Forty divided by fifty is eighty "
                              "percent.", show="Example: 40 / (40 + 10) = 80%"),
                     dict(say="The High-Low Index smooths that with a ten day simple moving average, so one odd day "
                              "doesn't jump out.", show="High-Low Index = 10-day average of it"),
                     dict(say="Above fifty, more stocks are making new highs than new lows. Below fifty, the opposite.",
                          show="Above 50: highs lead. Below 50: lows lead"),
                 ]),
            dict(id="pct200", chapter="% above the 200-day", kind="cards", fixed=True,
                 heading="% of stocks above the 200-day", segs=[
                     dict(say="The third tool asks: what share of the index's members are above their own two hundred "
                              "day moving average?", show="% of members above their 200-day average"),
                     dict(say="A moving average is the average closing price over a number of days. The two hundred day "
                              "one is a common gauge of a long-term trend.", show="200-day average: a long-term trend gauge"),
                     dict(say="Example numbers. In a five hundred stock index, three hundred and twenty members are above "
                              "their two hundred day average. That's sixty four percent.",
                          show="Example: 320 / 500 = 64%"),
                     dict(say="A fifty day version is used for a shorter-term view.", show="50-day version: shorter term"),
                     dict(say="If the index keeps rising while this percentage keeps shrinking, the rally is getting "
                              "narrower.", show="Index up, % falling = narrowing rally"),
                     dict(say="Very high readings mean most members are already in uptrends, and very low readings mean "
                              "most are in downtrends. Either extreme can last longer than you expect.",
                          show="Extremes can last a long time"),
                 ]),
            dict(id="mcclellan", chapter="The McClellan Oscillator", kind="cards", fixed=True,
                 heading="The McClellan Oscillator", segs=[
                     dict(say="The last tool today is the McClellan Oscillator, created by Sherman and Marian McClellan.",
                          show="By Sherman and Marian McClellan"),
                     dict(say="It takes net advances and compares a fast average with a slow one: a nineteen day "
                              "exponential moving average minus a thirty nine day one.",
                          show="19-day EMA - 39-day EMA of net advances"),
                     dict(say="An exponential moving average gives more weight to recent days. So the oscillator shows "
                              "whether breadth is speeding up or slowing down.", show="Shows breadth speeding up or slowing"),
                     dict(say="If you know the M A C D indicator, it's the same idea, applied to breadth instead of "
                              "price.", show="Like MACD, but for breadth"),
                     dict(say="Some sites ratio adjust it, dividing net advances by total advances plus declines, so "
                              "levels differ between vendors. Compare readings from one source only.",
                          show="Ratio-adjusted versions differ: one source"),
                 ]),
            dict(id="toolkit", chapter="The breadth toolkit", kind="compare",
                 heading="The breadth toolkit",
                 cols=["Tool", "The question it answers"],
                 rows=[["Advance-decline line", "Are most stocks rising or falling?"],
                       ["New highs / new lows", "Are more stocks at yearly highs or lows?"],
                       ["% above 200-day", "How many members are in long uptrends?"],
                       ["McClellan Oscillator", "Is breadth speeding up or slowing down?"]],
                 segs=[
                     dict(rows=0, say="Here are the four tools side by side, each with the question it answers."),
                     dict(rows=1, say="The advance-decline line asks whether most stocks are rising or falling, day after "
                                      "day."),
                     dict(rows=2, say="New highs and new lows ask whether more stocks are breaking out to yearly highs, or "
                                      "breaking down to yearly lows."),
                     dict(rows=3, say="The percentage above the two hundred day asks how many members are in long-term "
                                      "uptrends."),
                     dict(rows=4, say="And the McClellan Oscillator asks whether breadth is gaining or losing speed. "
                                      "Together, they describe what the index price alone can't show you."),
                 ]),
            dict(id="use", chapter="Using breadth in a plan", kind="flow",
                 heading="Using breadth in a plan",
                 nodes=[("Trend", "Read the index"), ("Breadth", "Does it agree?"), ("Agree", "Normal plan"),
                        ("Diverge", "More caution"), ("Review", "Weekly notes")],
                 segs=[
                     dict(upto=0, say="So how does breadth fit into a trading plan? Start with the index itself: what is "
                                      "its trend?"),
                     dict(upto=1, say="Then check breadth. Do the A D line and the other tools agree with that trend?"),
                     dict(upto=2, say="If they agree, you follow your normal plan. Broad participation tends to support a "
                                      "trend."),
                     dict(upto=3, say="If they diverge, you add caution: smaller size, closer attention to your exits, or "
                                      "fewer new trades in the direction of the trend."),
                     dict(upto=3, say="Notice what you don't do: you don't flip to the opposite direction just because "
                                      "breadth looks weak. Price still has the final say."),
                     dict(upto=4, say="And once a week, note what breadth said and what the index did next. Over time, "
                                      "you'll see how often a divergence mattered, and how often it didn't."),
                 ]),
            dict(id="limits", chapter="Limits and mistakes", kind="cards", heading="Limits and common mistakes",
                 segs=[
                     dict(say="Finally, the honest limits.", show=None),
                     dict(say="Mistake one: treating every divergence as a top. Narrow markets can keep rising for a long "
                              "time.", show="Not every divergence is a top"),
                     dict(say="Mistake two: mixing data sources. Different vendors count different stocks, so stick to "
                              "one source for each tool.", show="Use one data source per tool"),
                     dict(say="Mistake three: using breadth alone. It's context for your plan, next to price, risk and "
                              "the calendar.", show="Context next to price, not instead"),
                     dict(say="Mistake four: watching too many tools. Pick one or two, learn them well, and ignore the "
                              "rest.", show="Pick one or two tools"),
                     dict(say="Mistake five: mixing up the universe. Breadth for all stocks on an exchange is not the "
                              "same as breadth for the members of one index. Check which stocks your tool counts.",
                          show="Check which stocks are counted"),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="400 advances and 100 declines. Net advances are...",
                          options=["+300", "+500", "4 to 1"], answer=0, tag="NET ADVANCES"),
                     dict(text="40 new highs and 10 new lows. Record High Percent is...",
                          options=["40%", "80%", "400%"], answer=1, tag="NEW HIGHS"),
                     dict(text="The index makes a higher high, the A-D line a lower high. This is...",
                          options=["A sure sell signal", "Confirmation", "A divergence: a warning"], answer=2,
                          tag="DIVERGENCE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Four hundred stocks advance and one hundred decline. What are net "
                             "advances? A, plus three hundred. B, plus five hundred. Or C, four to one.",
                          "The answer is A, plus three hundred.",
                          "Net advances are advances minus declines. Four hundred minus one hundred is three hundred.") +
                       _q(1, "Question two. There are forty new highs and ten new lows. What is Record High Percent? A, "
                             "forty percent. B, eighty percent. Or C, four hundred percent.",
                          "The answer is B, eighty percent.",
                          "Forty divided by forty plus ten, which is fifty, is zero point eight, or eighty percent.") +
                       _q(2, "Question three. The index makes a higher high, but the A D line makes a lower high. What is "
                             "this? A, a sure sell signal. B, confirmation. Or C, a divergence, which is a warning.",
                          "The answer is C.",
                          "Fewer stocks are joining the move. It's a reason for caution, never a sure signal.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Breadth asks whether most stocks are joining a move, or just a few giants.",
                     show="Most stocks, or just a few giants?"),
                dict(say="The A D line is a running total of advances minus declines.",
                     show="A-D line: running total of net advances"),
                dict(say="New highs and lows, and the percentage above the two hundred day, show how wide trends are.",
                     show="New highs/lows and % above 200-day"),
                dict(say="The McClellan Oscillator is a nineteen day minus thirty nine day E M A of net advances.",
                     show="McClellan: 19-day minus 39-day EMA"),
                dict(say="Divergences are warnings, not signals. Use breadth as context, from one data source.",
                     show="Divergences warn; they don't time"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson of this series, we'll look inside the index from another angle: Sector "
                         "Rotation and the 11 Sectors.", show="Next: Sector Rotation and the 11 Sectors"),
                dict(say="Every lesson in this series is in the Stock Indices Trading playlist, in order.",
                     show="Playlist: Stock Indices Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-138  (topic 577)
    "a138_sector_rotation": dict(
        code="A-138", track="A", topics=[577], playlist=INDICES, series=SERIES,
        title="Sector Rotation and the 11 Sectors",
        titles=["Sector Rotation Explained: The 11 GICS Sectors and How Money Moves Inside an Index (Indices 11)",
                "The 11 Stock Market Sectors, Cyclical vs Defensive, and Relative Strength for Beginners",
                "What Is Sector Rotation? How Index Traders Read Leading and Lagging Sectors"],
        thumb=("SECTOR", "ROTATION", "11 SECTORS"), thumb_tag="INDICES LESSON 11",
        thumb_setup="trendline", panel_tag="INDICES\nlesson 11",
        level="Stock Indices Trading - lesson 11", seo_setup=None,
        extra_tags=["sector rotation explained", "11 stock market sectors", "gics sectors", "cyclical vs defensive stocks",
                    "relative strength sector", "sector rotation strategy", "s&p 500 sectors explained",
                    "business cycle sectors", "index trading for beginners"],
        hashtags=["#sectorrotation", "#stockmarket", "#sp500", "#learntotrade"],
        summary=("Lesson 11 of the Stock Indices Trading series from the ShinobiMaster Trading Academy. Learn what "
                 "GICS is, the 11 sectors and their four tiers, the difference between cyclical and defensive sectors, "
                 "how a sector's weight changes its effect on an index, what sector rotation means, and how to measure "
                 "relative strength with a simple ratio. All numbers are illustrative. Education, not financial "
                 "advice."),
        objectives=["What GICS is, and who maintains it",
                    "The 11 sectors and the four tiers",
                    "Cyclical vs defensive sectors",
                    "How sector weight moves an index",
                    "What sector rotation is, and its limits",
                    "Measuring relative strength with a ratio"],
        facts_checked="2026-12-06",
        sources=[_GICS, _SPY, _NDX, _SP500],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_LEADER, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="An index like the S&P 500 holds hundreds of companies, from oil producers to software "
                              "makers to power companies."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="They don't all move together. Some groups lead for a while, others lag, and the "
                              "leadership changes over time."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to this lesson of the Stock Indices Trading series. Today, the eleven sectors, and "
                              "what traders mean by sector rotation."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, GICS: the system that sorts companies into sectors.", show="What GICS is"),
                dict(say="Then the eleven sectors, and the difference between cyclical and defensive ones.",
                     show="The 11 sectors: cyclical vs defensive"),
                dict(say="Next, how a sector's weight changes its effect on the whole index.",
                     show="How sector weight moves the index"),
                dict(say="Then sector rotation, the popular textbook model, and its honest limits.",
                     show="Sector rotation, and its limits"),
                dict(say="And finally, relative strength, a weekly sector check, and a short quiz.",
                     show="Relative strength, a routine, a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This lesson is education, not financial advice. Funds and sectors are named as examples, not "
                         "recommendations.", show="Education, not financial advice"),
                dict(say="Every price and percentage here is an example. Sector weights change every day, so we don't "
                         "quote current ones.", show="Numbers are examples, not today's weights"),
                dict(say="Sector patterns are tendencies. Markets often break the textbook story, so treat everything "
                         "here as context, not a forecast.", show="Tendencies, not forecasts"),
                dict(say="And if you trade an index, sector analysis is a way to understand it better. It's not a reason "
                         "to take more trades.", show="Understanding, not more trades"),
            ]),
            dict(id="gics", chapter="What GICS is", kind="cards", fixed=True, heading="GICS: sorting companies",
                 segs=[
                     dict(say="GICS stands for the Global Industry Classification Standard. It was developed by MSCI and "
                              "S&P Dow Jones Indices, and both still maintain it.",
                          show="GICS: by MSCI and S&P Dow Jones Indices"),
                     dict(say="It gives every company one classification, based mainly on where its revenues come from. "
                              "Earnings and how the market sees the company also count.",
                          show="Based mainly on revenues"),
                     dict(say="The structure is reviewed every year. The last big change to it came in twenty twenty "
                              "three.", show="Reviewed yearly; big change in 2023"),
                     dict(say="State Street's page for the S P Y fund says the S&P 500 holds companies across all eleven "
                              "GICS sectors.", show="The S&P 500 spans all 11 sectors"),
                     dict(say="One exception to remember: the Nasdaq-100 defines its excluded financial companies using "
                              "a different system, called I C B, from FTSE Russell.",
                          show="Nasdaq-100 uses ICB, not GICS"),
                 ]),
            dict(id="eleven", chapter="The 11 sectors", kind="compare", fixed=True, heading="The 11 GICS sectors",
                 cols=["Sector", "Sector"],
                 rows=[["Energy", "Materials"],
                       ["Industrials", "Utilities"],
                       ["Consumer Discretionary", "Consumer Staples"],
                       ["Health Care", "Financials"],
                       ["Information Technology", "Communication Services"],
                       ["Real Estate", "(11 in total)"]],
                 segs=[
                     dict(rows=0, say="Here are the eleven sectors, as MSCI lists them."),
                     dict(rows=1, say="Energy, which is oil and gas, and Materials, such as chemicals, metals and mining."),
                     dict(rows=2, say="Industrials, such as machinery, airlines and transport, and Utilities, such as "
                                      "power and water companies."),
                     dict(rows=3, say="Consumer Discretionary is things people want but can put off, like cars and "
                                      "travel. Consumer Staples is things people buy anyway, like food and household "
                                      "goods."),
                     dict(rows=4, say="Health Care, and Financials, such as banks and insurers."),
                     dict(rows=5, say="Information Technology, such as software and chips, and Communication Services, "
                                      "such as media and telecoms."),
                     dict(rows=6, say="And Real Estate. That makes eleven."),
                     dict(rows=6, say="You don't need to memorise them today. Just notice that each sector reacts to "
                                      "different things: oil prices, interest rates, spending, or new technology."),
                 ]),
            dict(id="tiers", chapter="The four tiers", kind="flow", fixed=True, heading="GICS has four tiers",
                 nodes=[("Sector", "11 broad groups"), ("Group", "Industry groups"), ("Industry", "Narrower"),
                        ("Sub-Industry", "Most detailed")],
                 segs=[
                     dict(upto=0, say="GICS has four tiers, from broad to detailed. At the top are the eleven sectors."),
                     dict(upto=1, say="Each sector splits into industry groups."),
                     dict(upto=2, say="Each industry group splits into industries."),
                     dict(upto=3, say="And each industry splits into sub-industries, the most detailed level."),
                     dict(upto=3, note="Source: MSCI's GICS page. Check it for the full list.",
                          say="Each company gets exactly one place at every tier. For this lesson, the top tier, the "
                              "sectors, is all you need."),
                     dict(upto=3, say="Classifications can change. If a company's business shifts, or GICS itself is "
                                      "updated, a company can move to a different sector, and index sector weights shift "
                                      "with it."),
                 ]),
            dict(id="cyclical", chapter="Cyclical vs defensive", kind="compare",
                 heading="Cyclical vs defensive (general idea)",
                 cols=["Type", "Often includes", "Why"],
                 rows=[["Cyclical", "Discretionary, Industrials, Materials", "Sales rise and fall with the economy"],
                       ["Defensive", "Staples, Utilities, Health Care", "People buy these in any economy"],
                       ["In between", "Others, depending on the time", "Labels are rough, not exact"]],
                 segs=[
                     dict(rows=0, say="Traders often sort sectors into two rough groups: cyclical and defensive."),
                     dict(rows=1, say="Cyclical sectors, like Consumer Discretionary, Industrials and Materials, tend to do "
                                      "well when the economy grows, and badly when it slows. People buy new cars and "
                                      "machines in good times."),
                     dict(rows=2, say="Defensive sectors, like Consumer Staples, Utilities and Health Care, sell things "
                                      "people need in any economy. Their profits tend to be steadier."),
                     dict(rows=3, say="Other sectors sit in between, and the labels are rough. A sector can behave "
                                      "differently in a different era."),
                     dict(rows=3, say="Technology, for example, can act like a growth engine in one period and like a "
                                      "crowded trade in another. Look at what a sector is doing now, not what a label "
                                      "says."),
                     dict(rows=3, say="When cyclical sectors lead, traders often read it as confidence. When defensive "
                                      "sectors lead, they read caution. Readings, not rules."),
                 ]),
            dict(id="weights", chapter="Sector weight matters", kind="compare", fixed=True,
                 heading="Sector weight and the index (example)",
                 cols=["Weight", "Move", "Effect on the index"],
                 rows=[["30%", "+2%", "about +0.6%"],
                       ["3%", "+4%", "about +0.12%"]],
                 segs=[
                     dict(rows=0, say="Just like single stocks, sectors move a cap-weighted index by their weight. Example "
                                      "numbers."),
                     dict(rows=1, say="A sector that is thirty percent of the index and rises two percent adds about zero "
                                      "point six percent to the index."),
                     dict(rows=2, say="A sector that is three percent of the index rises twice as much, four percent, but "
                                      "adds only about zero point one two percent."),
                     dict(rows=2, say="So the biggest sectors decide most of the index's day. Small sectors can have "
                                      "huge moves and barely show up. Check the index provider for the current "
                                      "weights."),
                     dict(rows=2, say="It also explains why two indices can have very different days. Each index has its "
                                      "own mix of sectors, so the same sector move hits them differently. The Nasdaq-100, "
                                      "for example, leaves out financial companies."),
                 ]),
            dict(id="rotation", chapter="What rotation is", kind="cards", heading="What sector rotation is", segs=[
                dict(say="Sector rotation means money moving from one group of sectors to another over time.",
                     show="ROTATION: money moving between sectors"),
                dict(say="Big investors adjust their holdings as their view of the economy, interest rates and profits "
                         "changes.", show="Views on the economy change"),
                dict(say="As they sell one area and buy another, leadership in the market changes. A sector that led "
                         "last year can lag this year.", show="Leaders can become laggards"),
                dict(say="Rotation can happen while the index barely moves. One sector rises, another falls, and the "
                         "total stays flat.", show="The index can stay flat during rotation"),
                dict(say="That's why a flat index doesn't mean a quiet market. Underneath, a lot can be changing.",
                     show="Flat index, busy market"),
                dict(say="Rotation can also be quick. On some days money jumps between groups because of one piece of "
                         "news, like an interest rate decision, and then jumps back.",
                     show="Some rotations are quick"),
            ]),
            dict(id="rotday", chapter="A rotation day", kind="compare", fixed=True,
                 heading="A rotation day (example numbers)",
                 cols=["", "Weight", "Move", "Effect on index"],
                 rows=[["Sector A", "20%", "+3%", "+0.6%"],
                       ["Sector B", "20%", "-3%", "-0.6%"],
                       ["All others", "60%", "0%", "0%"],
                       ["Index", "100%", "", "0%: flat"]],
                 segs=[
                     dict(rows=0, say="Let's see rotation in numbers. Example numbers only."),
                     dict(rows=1, say="Sector A is twenty percent of the index, and it rises three percent. That adds zero "
                                      "point six percent."),
                     dict(rows=2, say="Sector B is also twenty percent, and it falls three percent. That takes off zero "
                                      "point six percent."),
                     dict(rows=3, say="Every other sector is unchanged."),
                     dict(rows=4, say="So the index closes flat. Someone looking only at the index would say nothing "
                                      "happened."),
                     dict(rows=4, say="But underneath, money moved strongly out of one sector and into another. If that "
                                      "keeps happening day after day, that's rotation."),
                 ]),
            dict(id="cycle", chapter="The textbook cycle", kind="flow", heading="A textbook rotation model",
                 nodes=[("Recovery", "Cyclicals"), ("Expansion", "Tech, industry"), ("Late cycle", "Energy, materials"),
                        ("Slowdown", "Defensives")],
                 segs=[
                     dict(upto=0, say="Here's one popular textbook model of rotation through the business cycle. It's a "
                                      "simplified story, not a rule."),
                     dict(upto=0, say="In an early recovery, cyclical sectors such as Consumer Discretionary and "
                                      "Financials are often said to lead."),
                     dict(upto=1, say="In a steady expansion, the story says Technology and Industrials take the lead."),
                     dict(upto=2, say="Late in the cycle, when prices for raw materials are high, Energy and Materials are "
                                      "said to do well."),
                     dict(upto=3, say="And in a slowdown, defensive sectors like Staples, Utilities and Health Care tend "
                                      "to hold up better."),
                     dict(upto=3, note="A simplified model. Real markets often break it.",
                          say="Real markets often skip steps, repeat them, or ignore the model completely. Nobody knows "
                              "the stage of the cycle for sure until long afterwards."),
                 ]),
            dict(id="relstr", chapter="Relative strength", kind="compare", fixed=True,
                 heading="Relative strength (example numbers)",
                 cols=["", "Start", "End", "Change"],
                 rows=[["Sector fund", "50.00", "55.00", "+10%"],
                       ["Index", "6,000", "6,300", "+5%"],
                       ["Ratio (fund / index)", "0.00833", "0.00873", "about +4.8%"]],
                 segs=[
                     dict(rows=0, say="How do traders see which sector leads? With relative strength. That just means "
                                      "comparing a sector's move with the index's move. Example numbers."),
                     dict(rows=1, say="A sector fund goes from fifty dollars to fifty five. That's up ten percent."),
                     dict(rows=2, say="Over the same time, the index goes from six thousand to six thousand three hundred. "
                                      "That's up five percent."),
                     dict(rows=3, say="Divide the fund by the index, and you get a ratio. It rises from about zero point "
                                      "zero zero eight three three to about zero point zero zero eight seven three, up "
                                      "about four point eight percent."),
                     dict(rows=3, say="The exact ratio number doesn't matter. Its direction does. A rising ratio means the "
                                      "sector is beating the index. A falling ratio means it's lagging, even if its price "
                                      "is going up."),
                 ]),
            dict(id="ratiochart", chapter="A ratio line", kind="pattern", path=_LEADER, style="line", noise=0.008,
                 heading="SECTOR / INDEX RATIO (EXAMPLE)",
                 marks=[dict(kind="seg", x0=2, y0=0.22, x1=30, y1=0.66, color="accent", label="RISING RATIO", phase=2)],
                 segs=[
                     dict(upto=16, phase=1,
                          say="Here's an illustrative ratio line, drawn as a simple line chart. It's the sector divided by "
                              "the index, day by day."),
                     dict(upto=32, phase=2,
                          say="It climbs in a series of higher lows. That means the sector keeps beating the index. "
                              "Traders call that sector a leader."),
                     dict(upto=32, phase=2,
                          say="You can use the same trend tools on a ratio line as on a price chart: trendlines, highs "
                              "and lows, moving averages. We cover those in our Price Action Masterclass."),
                     dict(upto=32, phase=2,
                          say="When a long rising ratio starts making lower highs, leadership may be fading. Again, a "
                              "warning, not a signal."),
                     dict(upto=32, phase=2,
                          say="Most charting platforms let you type a ratio of two symbols, so you can draw this "
                              "yourself. Check your platform's help pages for how."),
                 ]),
            dict(id="routine", chapter="A weekly sector check", kind="flow",
                 heading="A weekly sector check",
                 nodes=[("List", "The 11 sectors"), ("Rank", "Last month"), ("Ratio", "vs the index"),
                        ("Note", "Leaders, laggards"), ("Compare", "With breadth")],
                 segs=[
                     dict(upto=0, say="Here's a simple weekly routine. Start with a list of the eleven sectors."),
                     dict(upto=1, say="Rank them by how they did over the past month, from best to worst."),
                     dict(upto=2, say="Check each sector's ratio against the index. Is it rising or falling?"),
                     dict(upto=3, say="Write down the leaders and the laggards, and whether they're cyclical or "
                                      "defensive."),
                     dict(upto=3, say="Over several weeks, those notes show you which way money is moving: toward "
                                      "confidence, or toward caution."),
                     dict(upto=4, say="Then compare with breadth, from the Market Breadth lesson of this series. Strong "
                                      "breadth with many sectors leading suggests a broad market. A few sectors carrying "
                                      "everything suggests a narrow one."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Let's look at the most common mistakes.", show=None),
                dict(say="Mistake one: trading the textbook cycle as if it were a schedule. It isn't one.",
                     show="The cycle is not a schedule"),
                dict(say="Mistake two: chasing last month's best sector. Leaders can change suddenly.",
                     show="Chasing last month's winner"),
                dict(say="Mistake three: ignoring weights. A small sector's huge move may hardly touch the index you "
                         "trade.", show="Ignoring sector weights"),
                dict(say="Mistake four: mixing systems. GICS and I C B sort some companies differently, so compare like "
                         "with like.", show="Mixing GICS and ICB"),
                dict(say="Mistake five: forgetting that sectors are crowded with the same giants. One huge company can "
                         "dominate its whole sector, so a sector move may really be one stock's move.",
                     show="One giant can dominate a sector"),
                dict(say="And when you look at sector funds, read the issuer's documents first. Each fund has its own "
                         "rules, costs and holdings.", show="Read the fund's own documents"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="How many GICS sectors are there?",
                          options=["9", "11", "24"], answer=1, tag="GICS"),
                     dict(text="A sector is 30% of an index and rises 2%. The index effect is about...",
                          options=["+0.6%", "+2%", "+6%"], answer=0, tag="SECTOR WEIGHT"),
                     dict(text="A sector fund rises, but its ratio to the index falls. The sector is...",
                          options=["Leading the index", "Lagging the index", "Exactly matching it"], answer=1,
                          tag="RELATIVE STRENGTH"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. How many GICS sectors are there? A, nine. B, eleven. Or C, twenty "
                             "four.",
                          "The answer is B, eleven.",
                          "From Energy to Real Estate, GICS has eleven sectors at its top tier.") +
                       _q(1, "Question two. A sector is thirty percent of an index and rises two percent. With everything "
                             "else unchanged, the index effect is about: A, plus zero point six percent. B, plus two "
                             "percent. Or C, plus six percent.",
                          "The answer is A, about zero point six percent.",
                          "Thirty percent of two percent is zero point six percent.") +
                       _q(2, "Question three. A sector fund's price rises, but its ratio to the index falls. Is the sector "
                             "A, leading the index? B, lagging the index? Or C, exactly matching it?",
                          "The answer is B, lagging the index.",
                          "A falling ratio means the index is rising faster than the sector, even though the sector is "
                          "up.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="GICS, from MSCI and S&P Dow Jones Indices, sorts companies into eleven sectors and four tiers.",
                     show="GICS: 11 sectors, 4 tiers"),
                dict(say="Cyclical sectors tend to follow the economy. Defensive sectors tend to hold steadier.",
                     show="Cyclical vs defensive: tendencies"),
                dict(say="Big sectors move a cap-weighted index the most.", show="Big sectors move the index most"),
                dict(say="Rotation is money moving between sectors. The textbook cycle is a model, not a schedule.",
                     show="Rotation: a model, not a schedule"),
                dict(say="Relative strength compares a sector with the index. Watch the ratio's direction.",
                     show="Watch the ratio's direction"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson, the last of this series, we'll put everything together: Building an Index "
                         "Trading Plan.", show="Next: Building an Index Trading Plan"),
                dict(say="Every lesson in this series is in the Stock Indices Trading playlist, in order.",
                     show="Playlist: Stock Indices Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-139  (topic 578)  SERIES FINALE
    "a139_index_trading_plan": dict(
        code="A-139", track="A", topics=[578], playlist=INDICES, series=SERIES,
        title="Building an Index Trading Plan",
        titles=["How to Build an Index Trading Plan: Instrument, Calendar, Context and Risk (Indices Finale)",
                "Index Trading Plan for Beginners: SPY, QQQ, ES, MES, NQ, MNQ and a Written Risk Rule",
                "Putting It All Together: A Step-by-Step Stock Index Trading Plan (Stock Indices 12)"],
        thumb=("INDEX", "TRADING", "PLAN"), thumb_tag="INDICES FINALE",
        thumb_setup="breakout_retest", panel_tag="INDICES\nlesson 12",
        level="Stock Indices Trading - lesson 12", seo_setup=None,
        extra_tags=["index trading plan", "how to trade the s&p 500", "trading plan for beginners", "es vs mes",
                    "nq vs mnq", "spy vs qqq", "position sizing futures", "trading journal", "index trading for beginners"],
        hashtags=["#tradingplan", "#sp500", "#nasdaq100", "#learntotrade"],
        summary=("The final lesson of the Stock Indices Trading series from the ShinobiMaster Trading Academy. Build a "
                 "written index trading plan step by step: choose an instrument (index ETFs such as SPY and QQQ, or CME "
                 "index futures ES, MES, NQ and MNQ), know the sessions and the index calendar, read the context "
                 "(trend, breadth, VIX, sectors), size every trade from a fixed risk rule, and review with a journal. "
                 "Every number is an illustrative example. Education, not financial advice."),
        objectives=["Why a written plan beats a feeling",
                    "Choosing an instrument: ETFs or futures",
                    "Your sessions and the index calendar",
                    "A context checklist: trend, breadth, VIX, sectors",
                    "Sizing from a fixed risk rule (worked example)",
                    "Loss limits, a journal, and a weekly review"],
        facts_checked="2026-12-06",
        sources=[_ES, _MES, _NQ, _MNQ, _SPY, _NYSE_HOURS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_IDX_UP, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Over this series, you've learned how indices are built, how they open and close, how "
                              "earnings, fear, breadth and sectors move them."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Knowledge on its own doesn't protect an account. A written plan does, because it decides "
                              "the important things before the market gets fast."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to the final lesson of the Stock Indices Trading series. Today, we build an index "
                              "trading plan, one step at a time."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, why a written plan matters, and what goes into one.", show="Why a written plan"),
                dict(say="Then choosing what to trade: index funds or index futures, and what each one means for risk.",
                     show="Choosing an instrument"),
                dict(say="Next, your trading hours and the index calendar.", show="Sessions and the calendar"),
                dict(say="Then a context checklist, and sizing every trade from a fixed risk rule.",
                     show="Context and position sizing"),
                dict(say="And finally, loss limits, a journal, the whole series on one page, and a last quiz.",
                     show="Limits, journal, review, quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This lesson is education, not financial advice. Funds and contracts are named as examples, not "
                         "recommendations.", show="Education, not financial advice"),
                dict(say="Every price, account size and contract count here is an example. Nothing is a current value.",
                     show="Every number is an example"),
                dict(say="Futures use leverage, so losses can be larger than you expect, and even larger than your "
                         "deposit. Check your broker and the exchange for current margin and rules.",
                     show="Futures: leverage, large losses possible"),
                dict(say="A plan can't promise profits. Its job is to keep your losses small and your decisions calm.",
                     show="A plan keeps losses small, not profits sure"),
            ]),
            dict(id="why", chapter="Why a written plan", kind="cards", heading="What a plan is", segs=[
                dict(say="A trading plan is a short written document that answers the big questions before you trade.",
                     show="A short document, written before trading"),
                dict(say="What will I trade? When? Under what conditions? How much will I risk? When do I stop for the "
                         "day?", show="What, when, which conditions, how much"),
                dict(say="If it's only in your head, it changes when you're nervous or excited. On paper, it stays the "
                         "same.", show="On paper, it doesn't change with mood"),
                dict(say="Keep it short. One page you actually follow beats ten pages you never read.",
                     show="One page you follow"),
                dict(say="And treat it as a living document. You'll change it after reviews, but never in the middle of a "
                         "trading session.", show="Change it after reviews, not mid-session"),
                dict(say="Let's build that page now, section by section.", show="Let's build it"),
            ]),
            dict(id="instrument", chapter="Choose an instrument", kind="compare", fixed=True,
                 heading="Index instruments (CME and issuers)",
                 cols=["Symbol", "What it is", "Tracks", "Per index point"],
                 rows=[["SPY", "ETF, a unit investment trust", "S&P 500", "Shares, not points"],
                       ["QQQ", "ETF, open-end fund since 2025", "Nasdaq-100", "Shares, not points"],
                       ["ES", "E-mini S&P 500 future", "S&P 500", "$50"],
                       ["MES", "Micro E-mini S&P 500", "S&P 500", "$5"],
                       ["NQ", "E-mini Nasdaq-100 future", "Nasdaq-100", "$20"],
                       ["MNQ", "Micro E-mini Nasdaq-100", "Nasdaq-100", "$2"]],
                 segs=[
                     dict(rows=0, say="Step one: choose what you'll trade. Here are the instruments we met in Index ETFs "
                                      "and Index Futures: SPY, QQQ, ES, NQ."),
                     dict(rows=2, say="S P Y tracks the S&P 500 and is a unit investment trust. Q Q Q tracks the "
                                      "Nasdaq-100, and became an open-end fund on December twenty second, twenty twenty "
                                      "five. You trade them like shares."),
                     dict(rows=3, say="E S, the E-mini S&P 500 future, is worth fifty dollars for every index point."),
                     dict(rows=4, say="M E S, the micro, is a tenth of that: five dollars a point."),
                     dict(rows=6, say="N Q, the E-mini Nasdaq-100, is twenty dollars a point, and the micro, M N Q, is two "
                                      "dollars a point."),
                     dict(rows=6, say="For a new futures trader, the micros make small, careful sizing possible. Check "
                                      "CME's contract pages for the full, current specs."),
                 ]),
            dict(id="notional", chapter="What one contract means", kind="cards", fixed=True,
                 heading="One contract (example numbers)", segs=[
                     dict(say="Before you choose, see what one contract really controls. With an illustrative S&P 500 "
                              "level of six thousand, one E S controls six thousand times fifty dollars.",
                          show="ES at 6,000 x $50 = $300,000"),
                     dict(say="That's three hundred thousand dollars of exposure, from one contract. One M E S controls "
                              "thirty thousand dollars.", show="MES at 6,000 x $5 = $30,000"),
                     dict(say="The smallest price step, one tick, is a quarter of a point. On E S that's twelve dollars "
                              "fifty, and on M E S one dollar twenty five.",
                          show="Tick 0.25: ES $12.50, MES $1.25"),
                     dict(say="On N Q a tick is five dollars, and on M N Q fifty cents.",
                          show="Tick 0.25: NQ $5.00, MNQ $0.50"),
                     dict(say="The deposit your broker asks for is far smaller than that exposure. That's leverage, and "
                              "it's why sizing comes before everything else.", show="Small deposit, big exposure: leverage"),
                 ]),
            dict(id="hours", chapter="When you trade", kind="compare", fixed=True,
                 heading="Your trading hours (ET)",
                 cols=["Instrument", "Main hours", "Note"],
                 rows=[["Index futures", "Sun 6 pm - Fri 5 pm", "Daily break 5 - 6 pm"],
                       ["Index ETFs", "9:30 am - 4:00 pm core", "Extended hours: thinner"],
                       ["Overnight stocks", "Nasdaq, NYSE Arca (23/5)", "Limit orders, price bands"]],
                 segs=[
                     dict(rows=0, say="Step two: decide when you trade. Markets may be open almost all day, but you don't "
                                      "have to be."),
                     dict(rows=1, say="Index futures trade on CME Globex from Sunday six p.m. to Friday five p.m. Eastern, "
                                      "with a daily break from five to six p.m."),
                     dict(rows=2, say="Index E T Fs trade in the core session from nine thirty to four, with thinner "
                                      "extended hours around it."),
                     dict(rows=3, say="And from December sixth, twenty twenty six, Nasdaq and NYSE Arca offer an overnight "
                                      "session, with limit orders and price bands."),
                     dict(rows=3, say="Write down your own window, for example the first two hours of the core session. "
                                      "Outside your window, you don't trade. Check your broker's hours."),
                 ]),
            dict(id="calendar", chapter="The index calendar", kind="compare", fixed=True,
                 heading="The index calendar",
                 cols=["Event", "When", "Why it matters"],
                 rows=[["Earnings season", "Weeks after quarter end", "Big members move the index"],
                       ["S&P 500 rebalance", "3rd Friday Mar/Jun/Sep/Dec", "Heavy closing volume"],
                       ["Nasdaq-100 review", "December, yearly", "Changes at the open after"],
                       ["Russell rebuild", "June and December", "Huge closing volume"],
                       ["Futures expiry", "3rd Fri, 9:30 am ET", "Roll to the next contract"],
                       ["Early closes", "Some holiday dates", "Shorter, thinner day"]],
                 segs=[
                     dict(rows=0, say="Step three: the index calendar. Put these dates in your plan, every quarter."),
                     dict(rows=1, say="Earnings season, in the weeks after each quarter ends, when the biggest members "
                                      "report."),
                     dict(rows=2, say="The S&P 500 quarterly rebalance, after the close on the third Friday of March, "
                                      "June, September and December."),
                     dict(rows=3, say="The Nasdaq-100 annual review in December, with changes at the open on the first "
                                      "trading day after the third Friday. Check Nasdaq's announcement for the exact date."),
                     dict(rows=4, say="FTSE Russell now rebuilds its indexes twice a year, in June and December. The "
                                      "December twenty twenty six change takes effect after the close on December "
                                      "eleventh."),
                     dict(rows=6, say="Index futures stop trading at nine thirty a.m. on the third Friday of the contract "
                                      "month, and early closes shorten some holiday sessions. Check the exchange calendar."),
                 ]),
            dict(id="context", chapter="A context checklist", kind="flow",
                 heading="A context checklist",
                 nodes=[("Trend", "Up, down, range"), ("Breadth", "Broad or narrow"), ("VIX", "Calm or nervous"),
                        ("Sectors", "Who leads"), ("Calendar", "Any events")],
                 segs=[
                     dict(upto=0, say="Step four: a context checklist, read before each session. First, the trend of the "
                                      "index on your chosen timeframe: up, down, or sideways."),
                     dict(upto=1, say="Second, breadth. Are most stocks joining the move, or only a few giants?"),
                     dict(upto=2, say="Third, the VIX. Is the market calm or nervous? That decides how wide your stops "
                                      "need to be, and so how small your size must be."),
                     dict(upto=3, say="Fourth, sectors. Are cyclical or defensive sectors leading?"),
                     dict(upto=4, say="And fifth, the calendar. Is there a big report, a rebalance or an early close today?"),
                     dict(upto=4, say="The checklist doesn't tell you to buy or sell. It tells you whether conditions suit "
                                      "your plan, or whether today is a day to trade smaller, or not at all."),
                 ]),
            dict(id="sizing", chapter="Sizing from your risk", kind="compare", fixed=True,
                 heading="Sizing (example numbers)",
                 cols=["Step", "Example", "Result"],
                 rows=[["Account", "$25,000", ""],
                       ["Risk per trade (1%)", "$25,000 x 1%", "$250"],
                       ["MES, 10-point stop", "10 x $5 = $50 each", "5 contracts"],
                       ["ES, 10-point stop", "10 x $50 = $500 each", "Too big: no trade"],
                       ["MNQ, 25-point stop", "25 x $2 = $50 each", "5 contracts"]],
                 segs=[
                     dict(rows=0, say="Step five, the most important one: sizing. Example numbers only. Say the account is "
                                      "twenty five thousand dollars."),
                     dict(rows=2, say="The plan says risk at most one percent per trade. That's two hundred and fifty "
                                      "dollars."),
                     dict(rows=3, say="On M E S, with a ten point stop, each contract risks ten times five dollars, fifty "
                                      "dollars. Two hundred and fifty divided by fifty is five contracts."),
                     dict(rows=4, say="On E S, the same ten point stop risks five hundred dollars per contract. That's "
                                      "already more than the limit, so the plan says: no trade."),
                     dict(rows=5, say="On M N Q, a twenty five point stop at two dollars a point is fifty dollars per "
                                      "contract, so again five contracts."),
                     dict(rows=5, say="Notice the order: the stop comes from the chart, the risk comes from the plan, and "
                                      "the size comes last. Slippage and costs can make real losses bigger."),
                 ]),
            dict(id="rules", chapter="Entry and exit rules", kind="cards", heading="Entry and exit rules", segs=[
                dict(say="Step six: write your entry and exit rules in plain words.", show=None),
                dict(say="Name the setup you trade, and only that setup. We teach setups in our Price Action "
                         "Masterclass playlist.", show="One named setup"),
                dict(say="Write where the stop goes before you enter, and never move it further away.",
                     show="Stop decided before entry"),
                dict(say="Write where you take profit, or how you trail the stop.", show="Target or trailing rule"),
                dict(say="And write a time rule. For example: flat before the close, and no new trades in the last "
                         "fifteen minutes.", show="A time rule: e.g. flat before the close"),
                dict(say="If you hold overnight or through a report, write that rule too, including the smaller size you "
                         "use, because a gap can jump straight past your stop.",
                     show="Holding overnight? Write that rule too"),
            ]),
            dict(id="limits", chapter="Daily loss limits", kind="cards", fixed=True,
                 heading="Loss limits (example numbers)", segs=[
                     dict(say="Step seven: limits that stop a bad day from becoming a bad month.", show=None),
                     dict(say="A daily loss limit, for example two times your risk per trade. With two hundred and fifty "
                              "dollars per trade, that's five hundred dollars.",
                          show="Example: daily limit 2 x $250 = $500"),
                     dict(say="When you hit it, you stop for the day. No exceptions, no one more trade.",
                          show="Hit the limit: stop for the day"),
                     dict(say="Add a weekly limit too, and a rule for losing streaks. We cover those in the Risk and "
                              "Trading Psychology playlist.", show="Weekly limit + streak rule"),
                     dict(say="And a market rule: if a market-wide circuit breaker halts trading, you don't rush back "
                              "in. You review first.", show="After a halt: review before trading"),
                 ]),
            dict(id="day", chapter="A day with the plan", kind="pattern", path=_GAP_OPEN, noise=0.012,
                 heading="A DAY WITH THE PLAN (EXAMPLE)",
                 marks=[dict(kind="hline", y=0.47, label="YESTERDAY'S CLOSE", color="level", x0=8.5, phase=1),
                        dict(kind="zone", y0=0.53, y1=0.70, x0=15.5, x1=19.5, color="muted", phase=2),
                        dict(kind="text", x=17.5, y=0.38, text="WAIT", color="muted", phase=2),
                        dict(kind="hline", y=0.56, label="PLANNED LEVEL", color="entry", x0=19.5, phase=3)],
                 segs=[
                     dict(upto=15, phase=1,
                          say="Here's an illustrative day with the plan. Before the open, you note yesterday's close and "
                              "run the context checklist."),
                     dict(upto=19, phase=2,
                          say="The index gaps up at the open. The plan says wait through the first minutes, so you do "
                              "nothing."),
                     dict(upto=23, phase=3,
                          say="Price pulls back to a level you marked before the session. Only now do you check whether "
                              "your setup is really there."),
                     dict(upto=30, phase=3,
                          say="If it is, the size comes from the sizing table, and the stop goes in with the order. If it "
                              "isn't, you let the move go. Missing a move costs nothing."),
                 ]),
            dict(id="journal", chapter="Journal and review", kind="cards", heading="Journal and weekly review",
                 segs=[
                     dict(say="Step eight: a journal. After each trade, write the setup, entry, stop, exit, size and "
                              "result in R.", show="Every trade: setup, entry, stop, exit, R"),
                     dict(say="R means your planned risk. A loss of one R is a normal, planned loss. A loss of three R "
                              "means a rule was broken.", show="R = planned risk"),
                     dict(say="Add the context: trend, breadth, VIX, sectors and calendar. Over time you'll see which "
                              "conditions suit your setup.", show="Note the context too"),
                     dict(say="Once a week, review. Did you follow the plan? Which conditions cost you money? Change one "
                              "thing at a time.", show="Weekly: follow-rate, one change"),
                     dict(say="Test on a demo or with the smallest size first. Our Start Here lessons cover paper "
                              "trading.", show="Demo or smallest size first"),
                 ]),
            dict(id="series", chapter="The series on one page", kind="compare",
                 heading="The indices series on one page",
                 cols=["Part", "The big ideas"],
                 rows=[["How indices work", "What an index is, weighting, S&P 500, Nasdaq-100, Dow, Russell"],
                       ["How to access them", "Index ETFs and futures: SPY, QQQ, ES, NQ"],
                       ["What moves them", "Open and close, earnings, the VIX, breadth, sectors"],
                       ["Always", "Written plan, size from risk, check the exchange"]],
                 segs=[
                     dict(rows=0, say="Before the quiz, here's the whole Stock Indices series on one page."),
                     dict(rows=1, say="How indices work: what an index is, how weighting works, and the S&P 500, the "
                                      "Nasdaq-100, the Dow and the Russell 2000."),
                     dict(rows=2, say="How to access them: index E T Fs and index futures."),
                     dict(rows=3, say="What moves them: the open and the close, earnings season, the VIX, breadth and "
                                      "sector rotation."),
                     dict(rows=4, say="And what never changes: a written plan, size from your risk, and check the "
                                      "exchange and the index provider for current details."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Account $25,000, risk 1%. MES with a 10-point stop. How many contracts?",
                          options=["2", "5", "10"], answer=1, tag="DO THE MATH"),
                     dict(text="One ES at an example level of 6,000 controls about...",
                          options=["$6,000", "$30,000", "$300,000"], answer=2, tag="EXPOSURE"),
                     dict(text="You hit your daily loss limit. What does the plan say?",
                          options=["Stop for the day", "Double the size", "One more trade"], answer=0,
                          tag="LOSS LIMIT"),
                 ],
                 segs=(_q(0, "Quiz time, the last of the series. Question one. The account is twenty five thousand dollars, "
                             "and you risk one percent. You trade M E S with a ten point stop. How many contracts? A, two. "
                             "B, five. Or C, ten.",
                          "The answer is B, five contracts.",
                          "One percent is two hundred and fifty dollars. Ten points at five dollars is fifty per contract. "
                          "Two fifty divided by fifty is five.") +
                       _q(1, "Question two. One E S contract, at an example index level of six thousand, controls about "
                             "how much? A, six thousand dollars. B, thirty thousand dollars. Or C, three hundred thousand "
                             "dollars.",
                          "The answer is C, three hundred thousand dollars.",
                          "Six thousand times fifty dollars is three hundred thousand. Thirty thousand is one M E S.") +
                       _q(2, "Question three. You hit your daily loss limit. What does the plan say? A, stop for the day. "
                             "B, double the size. Or C, one more trade.",
                          "The answer is A, stop for the day.",
                          "The limit only works if you follow it every time. Tomorrow is a new day.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap this lesson, and the whole series.", show=None),
                dict(say="Write a one-page plan: what you trade, when, and under what conditions.",
                     show="One page: what, when, which conditions"),
                dict(say="Know your instrument: one E S at six thousand controls three hundred thousand dollars.",
                     show="Know what one contract controls"),
                dict(say="Put earnings, rebalances, expiries and early closes in your calendar.",
                     show="Calendar: earnings, rebalances, expiries"),
                dict(say="Read the context, then size from your risk rule, never from what the broker allows.",
                     show="Size from risk, not from leverage"),
                dict(say="Use loss limits, keep a journal, and review every week.",
                     show="Limits, a journal, a weekly review"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="That's the end of the Stock Indices Trading series. From your first index all the way to a "
                         "written plan, thank you for learning with us.", show="The indices series is complete"),
                dict(say="Keep going with the Risk and Trading Psychology playlist, and the Price Action Masterclass "
                         "playlist. Risk comes first, always.", show="Next: Risk & Psychology + Price Action"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
}
