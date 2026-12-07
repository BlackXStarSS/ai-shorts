"""lessons_part_a22.py - A-116 .. A-121 of the ShinobiMaster Trading Academy (commodities series, button-only).
Added Dec 6, 2026. Plan: artifacts/.metadata/lesson_kit/SERIES_PLAN.md. Every lesson has series="commodities".

A-116 What Commodities Are: Metals, Energy, Grains, Softs      (topic 555)
A-117 How Commodities Are Traded: Futures, ETFs and More       (topic 556)
A-118 Gold: What Moves It                                      (topic 557)
A-119 Silver, Copper and Platinum                              (topic 558)
A-120 Crude Oil: OPEC+, Inventories and the EIA Report         (topic 559)
A-121 Natural Gas: Weather, Storage and Volatility             (topic 560)

Every price in these lessons is an ILLUSTRATIVE example, never a real or current price. Every example
number was checked in Python (Decimal) on 2026-12-06. Real-world facts come only from COMMODITIES_FACTS.md.
"""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

COMMODITIES = "Commodities Trading"
SERIES = "commodities"

# ---------------------------------------------------------------- sources (all from COMMODITIES_FACTS.md)
_CME_SETTLE = ("CME Group - Futures expiration and settlement",
               "https://www.cmegroup.com/education/courses/introduction-to-futures/get-to-know-futures-expiration-and-settlement")
_CME_ROLL = ("CME Group - Futures expiration and contract roll",
             "https://www.cmegroup.com/education/courses/introduction-to-futures/understanding-futures-expiration-contract-roll")
_EIA_DELIVERY = ("EIA - Today in Energy: futures and physical delivery", "https://www.eia.gov/todayinenergy/detail.php?id=43495")
_INVESTOR_GOV = ("Investor.gov (SEC) - Commodities",
                 "https://www.investor.gov/introduction-investing/investing-basics/investment-products/commodities")
_FINRA = ("FINRA - Futures and commodities",
          "https://www.finra.org/investors/investing/investment-products/futures-and-commodities")
_CFTC_ETF = ("CFTC - Futures-based ETF advisory",
             "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/BitcoinFuturesETF.html")
_SEC_GOLD = ("SEC filing - physically backed gold trust (2016)",
             "https://www.sec.gov/Archives/edgar/data/1222333/000119312516497843/d157941dfwp.htm")
_CBOT_CORN = ("CME Group - CBOT Corn rulebook (Ch. 10)", "https://www.cmegroup.com/rulebook/CBOT/I/10.pdf")
_ICE_KC = ("ICE - Coffee C futures contract specs", "https://www.ice.com/api/productguide/spec/15/pdf")
_GC_RULE = ("CME Group - COMEX Gold rulebook (Ch. 113)", "https://www.cmegroup.com/rulebook/COMEX/1a/113.pdf")
_MGC_RULE = ("CME Group - COMEX Micro Gold rulebook (Ch. 120)", "https://www.cmegroup.com/rulebook/COMEX/1a/120.pdf")
_GOLD_CARD = ("CME Group - Gold futures and options fact card",
              "https://www.cmegroup.com/market-regulation/files/gold-futures-and-options-fact-card.pdf")
_WGC_FEB26 = ("World Gold Council - Gold market commentary, Feb 2026",
              "https://www.gold.org/goldhub/research/gold-market-commentary-february-2026")
_WGC_CB25 = ("World Gold Council - Gold Demand Trends FY2025: central banks",
             "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025/central-banks")
_WGC_CBQ2 = ("World Gold Council - Gold Demand Trends Q2 2026: central banks",
             "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-q2-2026/central-banks")
_SI_RULE = ("CME Group - COMEX Silver rulebook (Ch. 112)", "https://www.cmegroup.com/rulebook/COMEX/1a/112.pdf")
_SIL_RULE = ("CME Group - COMEX Micro Silver rulebook (Ch. 121)", "https://www.cmegroup.com/rulebook/COMEX/1a/121.pdf")
_SER8635 = ("CME Group - SER-8635 Micro Silver tick change (2020)",
            "https://www.cmegroup.com/notices/ser/2020/08/SER-8635.pdf")
_HG_RULE = ("CME Group - COMEX Copper rulebook (Ch. 111)", "https://www.cmegroup.com/rulebook/COMEX/1a/111.pdf")
_PL_RULE = ("CME Group - NYMEX Platinum rulebook (Ch. 105)", "https://www.cmegroup.com/rulebook/NYMEX/1a/105.pdf")
_CL_RULE = ("CME Group - NYMEX Light Sweet Crude rulebook (Ch. 200)", "https://www.cmegroup.com/rulebook/NYMEX/2/200.pdf")
_MCL_RULE = ("CME Group - NYMEX Micro WTI rulebook (Ch. 309)", "https://www.cmegroup.com/rulebook/NYMEX/3/309.pdf")
_OPEC_MEM = ("OPEC - Member countries", "https://www.opec.org/member-countries.html")
_OPEC_42 = ("OPEC - 42nd OPEC and non-OPEC Ministerial Meeting (Nov 29, 2026)",
            "https://opec.org/pr-detail/628-29-november-2026.html")
_EIA_WPSR = ("EIA - Weekly Petroleum Status Report schedule", "https://www.eia.gov/petroleum/supply/weekly/schedule.php")
_API_WSB = ("API - Weekly Statistical Bulletin", "https://www.api.org/energy-insights/statistics/wsb")
_NG_RULE = ("CME Group - NYMEX Henry Hub Natural Gas rulebook (Ch. 220)", "https://www.cmegroup.com/rulebook/NYMEX/2/220.pdf")
_QG_RULE = ("CME Group - NYMEX E-mini Natural Gas rulebook (Ch. 402)", "https://www.cmegroup.com/rulebook/NYMEX/4/402.pdf")
_EIA_GAS_PEAKS = ("EIA - Today in Energy: natural gas consumption peaks", "https://www.eia.gov/todayinenergy/detail.php?id=42815")
_EIA_NGS_SCHED = ("EIA - Weekly Natural Gas Storage Report schedule", "https://ir.eia.gov/ngs/schedule.html")
_EIA_NGS = ("EIA - Weekly Natural Gas Storage Report", "https://ir.eia.gov/ngs/ngs.html")

# Example chart paths (y is a chart level 0..1, not a real price).
_UPTREND = [[0, 0.22], [4, 0.34], [7, 0.27], [11, 0.44], [14, 0.37], [18, 0.55], [21, 0.48], [25, 0.66],
            [28, 0.60], [31, 0.72]]
_RANGE = [[0, 0.40], [3, 0.52], [6, 0.44], [9, 0.56], [12, 0.46], [15, 0.55], [18, 0.47], [21, 0.58],
          [24, 0.50], [27, 0.53]]
_SWINGS = [[0, 0.30], [4, 0.58], [8, 0.36], [12, 0.70], [16, 0.42], [20, 0.62], [24, 0.28], [28, 0.50],
           [31, 0.40]]
_DOWNUP = [[0, 0.66], [4, 0.54], [7, 0.60], [11, 0.42], [14, 0.48], [17, 0.34], [20, 0.44], [23, 0.40],
           [27, 0.58], [30, 0.52], [33, 0.68]]
# A quiet market, then one report-time candle that jumps, then a calmer drift (A-120 / A-121).
_REPORT = [[0, 0.42], [3, 0.46], [6, 0.41], [9, 0.45], [12, 0.43], [14, 0.44], [15, 0.64], [17, 0.58],
           [20, 0.62], [23, 0.55], [26, 0.60]]
# Wide natural gas swings (A-121): up, down, up again. Peaks kept low so labels stay clear of the heading.
_GAS = [[0, 0.36], [3, 0.52], [5, 0.42], [8, 0.62], [11, 0.32], [14, 0.50], [16, 0.24], [19, 0.44], [22, 0.34],
        [25, 0.60], [28, 0.40], [31, 0.50]]

LESSONS = {
    # ------------------------------------------------------------------ A-116  (topic 555)
    "a116_what_commodities_are": dict(
        code="A-116", track="A", series=SERIES, topics=[555], playlist=COMMODITIES,
        title="What Commodities Are: Metals, Energy, Grains, Softs",
        titles=["What Are Commodities? Metals, Energy, Grains and Softs Explained (Commodities Lesson 1)",
                "Commodities for Beginners: The Four Big Groups, Who Trades Them and Why Prices Move",
                "Commodity Markets Explained: Gold, Oil, Corn, Coffee and How They're Measured"],
        thumb=("WHAT ARE", "COMMODITIES?", "THE 4 GROUPS"), thumb_tag="COMMODITIES LESSON 1",
        thumb_setup="trendline", panel_tag="COMMODITIES\nlesson 1",
        level="Commodities Trading - lesson 1", seo_setup=None,
        extra_tags=["what are commodities", "commodities for beginners", "commodity trading explained",
                    "metals energy grains softs", "hard and soft commodities", "how commodity prices move",
                    "commodity futures basics", "gold oil corn coffee", "commodity markets explained"],
        hashtags=["#commodities", "#commoditytrading", "#futures", "#learntotrade"],
        summary=("Lesson 1 of the Commodities Trading series from the ShinobiMaster Trading Academy. Learn what a "
                 "commodity is, the main groups (metals, energy, grains, softs and livestock), how each one is "
                 "measured and quoted, where they trade, who trades them and why their prices move. All prices "
                 "are illustrative examples, not today's prices. Education, not financial advice."),
        objectives=["What a commodity is, in plain English",
                    "The main groups: metals, energy, grains, softs",
                    "How each commodity is measured and quoted",
                    "Where commodities trade, and when",
                    "Who trades them: hedgers and speculators",
                    "Why prices move, common mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[_CME_SETTLE, _EIA_DELIVERY, _INVESTOR_GOV, _CBOT_CORN, _ICE_KC, _GC_RULE],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_SWINGS, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="The coffee you drank this morning, the fuel in your car, the bread on your table and the "
                              "copper wires inside your walls all started as raw materials."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Those raw materials are bought and sold every day on big exchanges, and their prices move "
                              "for reasons you can learn to understand."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to the first lesson of a brand new series: Commodities Trading. Today, what "
                              "commodities are, the main groups, and what makes their prices move."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what a commodity actually is, in plain English.",
                     show="What a commodity is"),
                dict(say="Then the main groups: metals, energy, grains, softs, and livestock too.",
                     show="Metals, energy, grains, softs, livestock"),
                dict(say="Next, how each one is measured and priced, because gold, oil and corn all use different "
                         "units.", show="How each one is measured and quoted"),
                dict(say="Then where commodities trade, and who is on the other side of the trades.",
                     show="Where they trade, and who trades them"),
                dict(say="And finally, why prices move, the common beginner mistakes, and a short quiz.",
                     show="Why prices move, mistakes, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="One honest note before we begin. This series is education, not financial advice.",
                     show="Education, not financial advice"),
                dict(say="Every price you see in these lessons is an illustrative example. It's not today's price, and "
                         "it's not a forecast.", show="Prices are illustrative, not today's prices"),
                dict(say="Commodities are mostly traded with futures, which use leverage. Small price moves can mean "
                         "big gains or big losses.", show="Futures use leverage: losses can come fast"),
                dict(say="Contract details can change too, so we'll always point you to the exchange's own page.",
                     show="Specs change: check the exchange"),
                dict(say="And you'll never get tips or signals here. The goal is to understand these markets well "
                         "enough to make your own careful decisions.", show="No tips, no signals: understanding first"),
            ]),
            dict(id="what", chapter="What a commodity is", kind="cards", heading="What a commodity is", segs=[
                dict(say="A commodity is a basic raw material that people grow, mine or pump out of the ground, and "
                         "then buy and sell in large amounts.", show="A raw material: grown, mined or pumped"),
                dict(say="The key idea is that one unit is basically the same as another unit of the same grade. A "
                         "bushel of corn of a set quality is a bushel of corn, whoever grew it.",
                     show="Same grade = interchangeable"),
                dict(say="That sameness is what lets an exchange write one standard contract that thousands of people "
                         "can trade.", show="Sameness makes standard contracts possible"),
                dict(say="A pair of trainers from one brand isn't a commodity. The cotton and rubber inside it are.",
                     show="Branded goods: no. Their raw materials: yes"),
                dict(say="In the United States, commodity futures are regulated by the C F T C, the Commodity Futures "
                         "Trading Commission, not by the stock market regulator.",
                     show="US commodity futures: regulated by the CFTC"),
                dict(say="You'll also hear two prices. The spot price is the price for the goods right now. A futures "
                         "price is the price agreed today for a later date. They're close, but usually not the same.",
                     show="SPOT = now. FUTURES = agreed now, for later"),
            ]),
            dict(id="groups", chapter="The main groups", kind="compare", fixed=True,
                 heading="The main commodity groups",
                 cols=["Group", "Examples", "Where it comes from"],
                 rows=[["Metals", "Gold, silver, copper, platinum", "Mined from the ground"],
                       ["Energy", "Crude oil, natural gas", "Pumped from wells"],
                       ["Grains", "Corn, soybeans, wheat", "Grown on farms"],
                       ["Softs", "Coffee, sugar, cocoa, cotton", "Grown, mostly in warm climates"],
                       ["Livestock", "Live cattle, lean hogs", "Raised on farms"]],
                 segs=[
                     dict(rows=0, say="Traders sort commodities into a few big groups. Here they are."),
                     dict(rows=1, say="Metals: gold, silver, copper and platinum. They're mined from the ground."),
                     dict(rows=2, say="Energy: crude oil and natural gas, the fuels that power cars, factories and "
                                      "homes."),
                     dict(rows=3, say="Grains: corn, soybeans and wheat, grown on farms and used for food, animal feed "
                                      "and fuel."),
                     dict(rows=4, say="Softs: coffee, sugar, cocoa and cotton. They're called softs because they're "
                                      "grown, not mined, and many come from warm climates."),
                     dict(rows=5, say="And livestock: live cattle and lean hogs. Grains and livestock together are "
                                      "often called the agricultural markets, or ags for short."),
                 ]),
            dict(id="hardsoft", chapter="Hard vs soft", kind="compare",
                 heading="Hard vs soft commodities",
                 cols=["", "Hard commodities", "Soft commodities"],
                 rows=[["What they are", "Mined or extracted", "Grown or raised"],
                       ["Examples", "Gold, copper, crude oil", "Corn, coffee, cattle"],
                       ["Supply set by", "Mines, wells, refineries", "Harvests, weather, herds"],
                       ["Storage", "Metals store for years", "Crops and animals spoil"]],
                 segs=[
                     dict(rows=0, say="You'll also hear a simpler split: hard and soft commodities."),
                     dict(rows=1, say="Hard commodities are mined or extracted, like metals and energy. Soft "
                                      "commodities are grown or raised, like crops and animals."),
                     dict(rows=2, say="Gold, copper and oil are hard. Corn, coffee and cattle are soft. In the narrow "
                                      "exchange sense, softs means the tropical crops like coffee and cocoa."),
                     dict(rows=3, say="Supply works differently, too. A new mine takes years to open. A crop can be "
                                      "hurt by one bad summer."),
                     dict(rows=4, say="And storage matters. A gold bar can sit in a vault for decades. A harvest has to "
                                      "be sold before it spoils, and animals have to be fed every day."),
                 ]),
            dict(id="units", chapter="How they're measured", kind="compare", fixed=True,
                 heading="Every commodity has its own unit",
                 cols=["Commodity", "Unit", "Price quoted as"],
                 rows=[["Gold", "Troy ounce", "Dollars per ounce"],
                       ["Crude oil", "Barrel", "Dollars per barrel"],
                       ["Natural gas", "MMBtu (energy)", "Dollars per MMBtu"],
                       ["Corn", "Bushel", "Cents per bushel"],
                       ["Coffee", "Pound", "Cents per pound"],
                       ["Cocoa", "Metric ton", "Dollars per ton"]],
                 segs=[
                     dict(rows=0, say="Here's something that confuses many beginners. Every commodity is measured in "
                                      "its own unit."),
                     dict(rows=1, say="Gold is priced in dollars per troy ounce. A troy ounce is the traditional unit "
                                      "for precious metals, a little heavier than a normal ounce."),
                     dict(rows=2, say="Crude oil is priced in dollars per barrel."),
                     dict(rows=3, say="Natural gas is priced per M M B t u, one million British thermal units. That's a "
                                      "measure of energy, not of volume."),
                     dict(rows=5, say="Corn is quoted in cents per bushel, and coffee in cents per pound. Cents, not "
                                      "dollars. That trips people up all the time."),
                     dict(rows=6, say="And cocoa, at the I C E exchange in New York, is priced in dollars per metric "
                                      "ton."),
                 ]),
            dict(id="cents", chapter="Cents, not dollars", kind="flow", fixed=True,
                 heading="A corn price (example numbers)",
                 nodes=[("Quote", "450 cents/bushel"), ("In dollars", "$4.50 a bushel"), ("Contract", "5,000 bushels"),
                        ("Value", "$22,500"), ("1 cent move", "= $50")],
                 segs=[
                     dict(upto=0, say="Let's read a grain price properly. Example numbers only. Say corn is quoted at "
                                      "four hundred and fifty."),
                     dict(upto=1, say="That's four hundred and fifty cents per bushel, which is four dollars and fifty "
                                      "cents a bushel. Not four hundred and fifty dollars."),
                     dict(upto=2, say="One standard corn futures contract on the C B O T, part of C M E Group, covers "
                                      "five thousand bushels."),
                     dict(upto=3, say="Four dollars fifty times five thousand is twenty two thousand five hundred dollars "
                                      "of corn. That's the full value the contract controls."),
                     dict(upto=4, say="And a move of just one cent per bushel changes that value by fifty dollars. "
                                      "Check C M E's contract page for the current specs."),
                 ]),
            dict(id="where", chapter="Where they trade", kind="cards", fixed=True, heading="Where commodities trade",
                 segs=[
                     dict(say="Most commodity trading happens on futures exchanges. A futures contract is a standard "
                              "agreement to buy or sell a set amount at a set date in the future.",
                          show="FUTURES: a standard contract for a later date"),
                     dict(say="C M E Group runs the biggest US commodity exchanges: COMEX and NYMEX for metals and "
                              "energy, and the C B O T for grains, plus C M E itself for livestock.",
                          show="CME Group: COMEX, NYMEX, CBOT, CME"),
                     dict(say="I C E Futures U S, in New York, lists the classic softs: coffee, sugar, cocoa and "
                              "cotton.", show="ICE Futures U.S.: coffee, sugar, cocoa, cotton"),
                     dict(say="Each exchange sets the contract size, the smallest price step, the trading hours and "
                              "the delivery rules.", show="Exchange sets size, tick, hours, delivery"),
                     dict(say="We'll look at the other ways to trade commodities, like funds, in the next lesson of "
                              "this series.", show="Funds and other routes: next lesson"),
                 ]),
            dict(id="hours", chapter="When they trade", kind="compare", fixed=True,
                 heading="Trading hours (ET, as of Dec 2026)",
                 cols=["Group", "Typical hours", "Note"],
                 rows=[["Metals and energy", "Sun-Fri 6 pm - 5 pm", "1-hour break each day"],
                       ["Grains", "Overnight + day session", "Break each morning"],
                       ["Coffee (ICE)", "4:15 am - 1:30 pm", "Day session only"],
                       ["Livestock", "Shorter day session", "Check CME"]],
                 segs=[
                     dict(rows=0, say="Different commodities trade at different times. These are Eastern Time, as of "
                                      "December twenty twenty six."),
                     dict(rows=1, say="Metals and energy on C M E's Globex platform trade almost around the clock: "
                                      "Sunday to Friday, six p.m. to five p.m., with a one hour break each day."),
                     dict(rows=2, say="Grains have an overnight session and a day session, with a break each morning."),
                     dict(rows=3, say="Coffee at I C E trades only a day session, from four fifteen a.m. to one thirty "
                                      "p.m. New York time."),
                     dict(rows=4, say="Livestock trades a shorter day session too. Hours can change, so check the "
                                      "exchange's page before you trade."),
                 ]),
            dict(id="who", chapter="Who trades them", kind="compare",
                 heading="Who trades commodities, and why",
                 cols=["Who", "Example", "Main reason"],
                 rows=[["Producers", "A farmer, a mine, an oil firm", "Lock in a selling price"],
                       ["Consumers", "An airline, a bakery", "Lock in a buying price"],
                       ["Merchants", "Grain and energy traders", "Buy, store, ship, sell"],
                       ["Speculators", "Funds, retail traders", "Try to profit from moves"]],
                 segs=[
                     dict(rows=0, say="So who's on the other side of all these trades? There are two big types: "
                                      "hedgers and speculators."),
                     dict(rows=1, say="Producers, like a farmer or a mining company, can sell futures ahead of time to "
                                      "lock in a price for what they'll produce. That's called hedging."),
                     dict(rows=2, say="Consumers do the opposite. An airline might buy fuel futures to protect itself "
                                      "from rising fuel costs."),
                     dict(rows=3, say="Merchants buy, store, ship and sell the real goods, and use futures to manage the "
                                      "price risk along the way."),
                     dict(rows=4, say="And speculators, from big funds to retail traders like us, don't want the goods "
                                      "at all. They're trying to profit from price changes, and they add liquidity."),
                 ]),
            dict(id="delivery", chapter="Nobody wants the corn", kind="cards", fixed=True,
                 heading="Do traders get a truck of corn?", segs=[
                     dict(say="A common worry: if I buy a corn contract, will five thousand bushels turn up at my "
                              "door? No, but you do need to understand why.", show="Will the corn turn up at my door?"),
                     dict(say="Many commodity futures are physically delivered. If you hold one to the end, the "
                              "contract is settled by handing over the real goods, through the exchange's system.",
                          show="Many contracts: physical delivery"),
                     dict(say="But C M E says only a small percent of commodity futures are actually delivered. The E I "
                              "A puts it at about one percent.", show="Only about 1% go to delivery (EIA)"),
                     dict(say="Most traders close their position, or roll it to a later month, before the end. Your "
                              "broker may make you exit early, so check your broker.",
                          show="Most close or roll first: check your broker"),
                     dict(say="Some contracts are cash settled instead. At the end, there are no goods at all, just a "
                              "final cash credit or debit. We'll compare the two in the next lesson.",
                          show="Others are cash settled: no goods change hands"),
                 ]),
            dict(id="moves", chapter="Why prices move", kind="cards", heading="Why commodity prices move", segs=[
                dict(say="Why do commodity prices move? At the root, it's supply and demand for a real, physical "
                         "thing.", show=None),
                dict(say="Supply shocks: a drought, a frost, a mine strike or a pipeline problem can cut supply "
                         "quickly.", show="Supply: weather, strikes, outages"),
                dict(say="Demand: a growing economy needs more energy and metals. A slowing one needs less.",
                     show="Demand: the economy, the seasons"),
                dict(say="Inventories: how much is sitting in storage. Low stocks can make prices jumpy. Government "
                         "reports on stocks can move markets, as we'll see later in this series.",
                     show="Inventories and official reports"),
                dict(say="Money flows matter too. When big funds pile into or out of a market, prices can run further "
                         "and faster than the news alone would suggest.", show="Fund flows can stretch moves"),
                dict(say="And the US dollar, because most commodities are priced in dollars. These are tendencies, "
                         "not rules, and they can change.", show="The dollar: a tendency, not a rule"),
            ]),
            dict(id="mistakes", chapter="Beginner mistakes", kind="cards", heading="Common beginner mistakes",
                 segs=[
                     dict(say="Here are the mistakes we see most often with new commodity traders.", show=None),
                     dict(say="Reading cents as dollars. Corn at four hundred and fifty means four dollars fifty, not "
                              "four hundred and fifty dollars.", show="Reading cents as dollars"),
                     dict(say="Ignoring the contract size. One contract can control tens of thousands of dollars of "
                              "goods, so small moves add up fast.", show="Ignoring how big one contract is"),
                     dict(say="Forgetting the calendar. Futures expire, and physical contracts have delivery dates you "
                              "must stay away from.", show="Forgetting expiry and delivery dates"),
                     dict(say="Trading through a big report or the wrong session without knowing it was coming. "
                              "Always check the calendar and the hours first.", show="Trading blind into reports"),
                 ]),
            dict(id="routine", chapter="A first-look checklist", kind="flow",
                 heading="Before you look at any commodity",
                 nodes=[("Group", "Metal, energy, ag?"), ("Unit", "Ounce, barrel, bushel?"),
                        ("Contract", "Size and tick"), ("Calendar", "Expiry, reports"), ("Hours", "When it trades")],
                 segs=[
                     dict(upto=0, say="Here's a simple checklist to use before you even open a chart. First, which "
                                      "group is it: a metal, energy, or an agricultural market?"),
                     dict(upto=1, say="Second, what's the unit, and is the price in dollars or cents?"),
                     dict(upto=2, say="Third, how big is one contract, and what is one tick, the smallest price step, "
                                      "worth in dollars?"),
                     dict(upto=3, say="Fourth, the calendar: when does this contract expire, and which reports are "
                                      "coming up?"),
                     dict(upto=4, say="And fifth, when does it trade, and when is it quiet? Write the answers down "
                                      "once, and you'll understand any new commodity much faster."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which group do coffee, sugar and cocoa belong to?",
                          options=["Metals", "Softs", "Energy"], answer=1, tag="THE GROUPS"),
                     dict(text="Corn is quoted at 450. What does that mean?",
                          options=["$450 a bushel", "$4.50 a bushel", "$45 a bushel"], answer=1, tag="CENTS, NOT DOLLARS"),
                     dict(text="About how many futures go to physical delivery (EIA)?",
                          options=["About 1%", "About half", "Almost all"], answer=0, tag="DELIVERY"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which group do coffee, sugar and cocoa belong to? A, metals. B, "
                             "softs. Or C, energy.",
                          "The answer is B, softs.",
                          "Softs are crops that are grown, not mined, and many come from warm climates.") +
                       _q(1, "Question two. Corn is quoted at four hundred and fifty. What does that mean? A, four "
                             "hundred and fifty dollars a bushel. B, four dollars fifty a bushel. Or C, forty five "
                             "dollars a bushel.",
                          "The answer is B, four dollars fifty a bushel.",
                          "Grains are quoted in cents per bushel, so four hundred and fifty cents is four dollars "
                          "fifty.") +
                       _q(2, "Question three. According to the E I A, about how many futures contracts go to physical "
                             "delivery? A, about one percent. B, about half. Or C, almost all of them.",
                          "The answer is A, about one percent.",
                          "Most traders close or roll before the end. Only a small share is actually delivered.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A commodity is a raw material where one unit of a grade is the same as another, so it can "
                         "trade in standard contracts.", show="Raw materials, standard grades"),
                dict(say="The main groups are metals, energy, grains, softs and livestock.",
                     show="Metals, energy, grains, softs, livestock"),
                dict(say="Each has its own unit, and grains and softs are often quoted in cents, not dollars.",
                     show="Know the unit: cents vs dollars"),
                dict(say="Hedgers use futures to protect prices. Speculators try to profit from moves. Only about one "
                         "percent of futures go to delivery.", show="Hedgers, speculators, ~1% delivered"),
                dict(say="Prices move with supply, demand, inventories and the dollar. Tendencies, not rules.",
                     show="Supply, demand, stocks, the dollar"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next commodities lesson, we'll look at every way to get exposure: How Commodities Are "
                         "Traded: Futures, ETFs and More.", show="Next: How Commodities Are Traded"),
                dict(say="Every lesson in this series is in the Commodities Trading playlist, in order.",
                     show="Playlist: Commodities Trading"),
                dict(say="Thanks for watching, and see you in commodities lesson two.", show="See you in lesson 2"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-117  (topic 556)
    "a117_how_commodities_traded": dict(
        code="A-117", track="A", series=SERIES, topics=[556], playlist=COMMODITIES,
        title="How Commodities Are Traded: Futures, ETFs and More",
        titles=["How to Trade Commodities: Futures, Micro Contracts, ETFs and More (Commodities Lesson 2)",
                "Commodity Futures vs Commodity ETFs Explained: Delivery, Rolling and Hidden Costs",
                "Physical Delivery, Cash Settlement, First Notice Day and Roll: Commodities for Beginners"],
        thumb=("HOW TO TRADE", "COMMODITIES", "FUTURES & ETFs"), thumb_tag="COMMODITIES LESSON 2",
        thumb_setup="breakout_retest", panel_tag="COMMODITIES\nlesson 2",
        level="Commodities Trading - lesson 2", seo_setup=None,
        extra_tags=["how to trade commodities", "commodity futures explained", "commodity etf explained",
                    "micro futures commodities", "physical delivery vs cash settlement", "first notice day explained",
                    "futures roll explained", "commodity etf roll cost", "micro gold micro crude"],
        hashtags=["#commodities", "#futures", "#commodityetf", "#learntotrade"],
        summary=("Lesson 2 of the Commodities Trading series from the ShinobiMaster Trading Academy. Learn the main "
                 "ways to get commodity exposure: futures and micro futures, options on futures, commodity ETFs and "
                 "funds, producer shares and physical metal. We cover physical delivery vs cash settlement, first "
                 "notice day, rolling, and why futures-based funds can lag the spot price, with worked example "
                 "numbers. All prices are illustrative. Education, not financial advice."),
        objectives=["The main ways to trade commodities",
                    "How futures and micro futures work",
                    "Physical delivery vs cash settlement",
                    "First notice day, last trading day, rolling",
                    "How commodity ETFs and funds work",
                    "Why futures-based funds can lag spot"],
        facts_checked="2026-12-06",
        sources=[_CME_SETTLE, _CME_ROLL, _FINRA, _CFTC_ETF, _SEC_GOLD, _MCL_RULE],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_UPTREND, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Imagine you think the price of gold or oil will rise. How do you actually act on that "
                              "idea? You can't keep a barrel of crude oil in your kitchen."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="There are several routes: futures, smaller micro futures, funds that trade on the stock "
                              "market, shares of producers, and even physical metal. Each one behaves differently."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the commodities series. Today, how commodities are traded: futures, E T "
                              "Fs and more, and the hidden details that catch beginners out."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, a map of the main routes into commodities.", show="The main routes in"),
                dict(say="Then how futures and the smaller micro contracts work, with example numbers.",
                     show="Futures and micro futures"),
                dict(say="Next, physical delivery versus cash settlement, and the two dates every futures trader must "
                         "know.", show="Delivery, cash settlement, key dates"),
                dict(say="Then how commodity funds work, and why some of them lag the price you see on the news.",
                     show="Commodity ETFs and funds"),
                dict(say="And finally, the common mistakes and a short quiz.", show="Mistakes and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="As always, this is education, not financial advice. We're not recommending any product, fund "
                         "or contract.", show="Education, not financial advice"),
                dict(say="All the prices here are illustrative examples, not today's prices.",
                     show="Prices are illustrative, not today's prices"),
                dict(say="Futures and leveraged funds carry high risk. You can lose more than you expect, and with "
                         "futures you can lose more than your deposit.", show="Futures: you can lose more than you put in"),
                dict(say="Contract specs, margins and fund rules change, so check the exchange, your broker, or the "
                         "fund's prospectus.", show="Check the exchange, broker or prospectus"),
            ]),
            dict(id="routes", chapter="The main routes", kind="compare",
                 heading="The main ways to trade commodities",
                 cols=["Route", "What you hold", "Main catch"],
                 rows=[["Futures", "An exchange contract", "Leverage, expiry, delivery"],
                       ["Options on futures", "A right, not a duty", "Time decay, more complex"],
                       ["Commodity ETFs/funds", "Fund shares", "Rolling costs, fees"],
                       ["Producer shares", "Shares of a miner or driller", "Company risk, not just price"],
                       ["Physical metal", "Coins or bars", "Storage, insurance, spreads"]],
                 segs=[
                     dict(rows=0, say="Here's the map. There are five main routes into commodity prices."),
                     dict(rows=1, say="Futures are the main market. You hold a standard exchange contract, with "
                                      "leverage, an expiry date and, often, delivery rules."),
                     dict(rows=2, say="Options on futures give you the right, but not the duty, to buy or sell a "
                                      "futures contract at a set price. They're more complex and lose value with time."),
                     dict(rows=3, say="Commodity E T Fs and other exchange traded products, or E T Ps, are funds whose "
                                      "shares trade like stocks. Many of them hold futures inside."),
                     dict(rows=4, say="Shares of producers, like a mining or drilling company, follow the commodity "
                                      "only partly. The company's own costs, debt and management matter too."),
                     dict(rows=5, say="And for precious metals, you can own physical coins or bars, but then you deal "
                                      "with storage, insurance and the dealer's buy and sell prices."),
                 ]),
            dict(id="futures", chapter="How futures work", kind="cards", heading="How a futures contract works",
                 segs=[
                     dict(say="A futures contract is a standard agreement to buy or sell a set amount of something, at "
                              "a price agreed today, for a set month in the future.",
                          show="A standard agreement for a later month"),
                     dict(say="The exchange fixes everything except the price: the size, the quality, the expiry month "
                              "and the delivery rules. That's why anyone can trade with anyone.",
                          show="The exchange fixes size, grade, month"),
                     dict(say="You don't pay the full value. You put up margin, a good-faith deposit set by the "
                              "exchange and your broker. Margins change often, so check your broker.",
                          show="MARGIN: a deposit, not the full price"),
                     dict(say="That's leverage. A small deposit controls a large amount of goods, so gains and losses "
                              "are both magnified.", show="Leverage magnifies gains AND losses"),
                     dict(say="Profits and losses are settled every day. If the market moves against you, money leaves "
                              "your account that day. We covered margin in depth in our Futures Trading playlist.",
                          show="Settled daily (see Futures Trading playlist)"),
                 ]),
            dict(id="micros", chapter="Full size vs micro", kind="compare", fixed=True,
                 heading="Full size vs smaller contracts (CME)",
                 cols=["Market", "Full size (tick value)", "Smaller (tick value)"],
                 rows=[["Gold", "GC 100 oz ($10.00)", "MGC 10 oz ($1.00)"],
                       ["Crude oil", "CL 1,000 bbl ($10.00)", "MCL 100 bbl ($1.00)"],
                       ["Silver", "SI 5,000 oz ($25.00)", "SIL 1,000 oz ($5.00)"],
                       ["Natural gas", "NG 10,000 MMBtu ($10.00)", "QG 2,500 MMBtu ($12.50)"]],
                 segs=[
                     dict(rows=0, say="Full size contracts are big. So C M E also lists smaller versions. These are the "
                                      "specs as of December twenty twenty six."),
                     dict(rows=1, say="Gold: the full contract is one hundred troy ounces, and one tick, ten cents an "
                                      "ounce, is worth ten dollars. Micro gold is ten ounces, so one tick is one dollar."),
                     dict(rows=2, say="Crude oil: one thousand barrels, with a one cent tick worth ten dollars. Micro W "
                                      "T I is one hundred barrels, so one tick is one dollar."),
                     dict(rows=3, say="Silver: five thousand ounces, twenty five dollars a tick. Micro silver is one "
                                      "thousand ounces, and its tick is half a cent, worth five dollars."),
                     dict(rows=4, say="Natural gas: ten thousand M M B t u, ten dollars a tick. The E-mini, Q G, is a "
                                      "quarter of the size. We'll see why its tick is worth more in a moment."),
                 ]),
            dict(id="example", chapter="Worked example", kind="flow", fixed=True,
                 heading="A $10 move in gold (example numbers)",
                 nodes=[("Move", "+$10 an ounce"), ("Ticks", "$10 / $0.10 = 100"), ("GC", "100 x $10 = $1,000"),
                        ("MGC", "100 x $1 = $100"), ("Same idea", "Losses too")],
                 segs=[
                     dict(upto=0, say="Let's put numbers on it. Example numbers only. Say gold futures rise by ten "
                                      "dollars an ounce."),
                     dict(upto=1, say="The tick is ten cents, so a ten dollar move is one hundred ticks."),
                     dict(upto=2, say="On the full size gold contract, one hundred ticks times ten dollars is one "
                                      "thousand dollars."),
                     dict(upto=3, say="On micro gold, one hundred ticks times one dollar is one hundred dollars. Same "
                                      "move, one tenth of the money."),
                     dict(upto=4, say="And it works exactly the same way in reverse. A ten dollar drop costs a full "
                                      "size holder one thousand dollars, per contract."),
                 ]),
            dict(id="qg", chapter="A mini with a big tick", kind="cards", fixed=True,
                 heading="Smaller contract, bigger tick", segs=[
                     dict(say="Here's a detail that surprises people. You might think a smaller contract always has a "
                              "smaller tick value. Not always.", show="Smaller contract = smaller tick? Not always"),
                     dict(say="Natural gas, N G, has a tick of one tenth of a cent per M M B t u. Ten thousand times "
                              "that is ten dollars.", show="NG: 10,000 x $0.001 = $10.00"),
                     dict(say="The E-mini, Q G, is only two thousand five hundred M M B t u, but its tick is half a cent. "
                              "That makes one tick worth twelve dollars fifty.", show="QG: 2,500 x $0.005 = $12.50"),
                     dict(say="So one Q G tick is worth more than one N G tick, even though the contract is a quarter "
                              "of the size. It just moves in coarser steps.", show="QG moves in bigger steps"),
                     dict(say="The lesson: always calculate the tick value yourself, from the exchange's contract page. "
                              "Never assume.", show="Always check the tick value yourself"),
                 ]),
            dict(id="settle", chapter="Delivery vs cash", kind="compare", fixed=True,
                 heading="How contracts end (as of Dec 2026)",
                 cols=["", "Physical delivery", "Cash settlement"],
                 rows=[["What happens", "Real goods change hands", "A final cash credit or debit"],
                       ["Examples", "Gold, silver, crude, nat gas", "Micro WTI, E-mini nat gas"],
                       ["Also", "Grains, live cattle, ICE softs", "Lean hogs"],
                       ["Delivery notices", "Yes: watch the dates", "None"]],
                 segs=[
                     dict(rows=0, say="Every futures contract ends in one of two ways."),
                     dict(rows=1, say="With physical delivery, the real goods change hands through the exchange's "
                                      "system. With cash settlement, there are no goods, just a final cash credit or "
                                      "debit."),
                     dict(rows=2, say="Standard gold, silver, crude oil and natural gas are physically delivered. Micro "
                                      "W T I and E-mini natural gas are cash settled, to the big contract's final "
                                      "price."),
                     dict(rows=3, say="Grains, live cattle and the I C E softs are physical too. Lean hogs are cash "
                                      "settled, to an index."),
                     dict(rows=4, say="And only physical contracts have delivery notices. That's where two key dates "
                                      "come in."),
                 ]),
            dict(id="dates", chapter="First notice, last trade", kind="cards", fixed=True,
                 heading="Two dates to know", segs=[
                     dict(say="The last trading day is the last day a contract can be traded. After that, any open "
                              "position is settled, by delivery or by cash.", show="LAST TRADING DAY: last day to trade"),
                     dict(say="First notice day is the first day a seller can give notice that they intend to deliver. "
                              "From then on, a buyer still holding the contract can be assigned delivery.",
                          show="FIRST NOTICE DAY: delivery can start"),
                     dict(say="On many physical contracts, like coffee, cocoa and the metals, first notice comes before "
                              "the last trading day. So the danger starts earlier than many people think.",
                          show="Often first notice comes BEFORE last trade"),
                     dict(say="That's why most retail brokers make you close physical contracts before first notice "
                              "day. Their cut-off rules differ, so check your broker.",
                          show="Brokers often force you out first: check yours"),
                     dict(say="Cash settled contracts, like micro W T I, have no delivery notices at all.",
                          show="Cash-settled: no delivery notices"),
                 ]),
            dict(id="roll", chapter="Rolling a position", kind="flow",
                 heading="Rolling to the next month",
                 nodes=[("Hold", "Front month"), ("Expiry near", "Check the dates"), ("Close", "Sell the front"),
                        ("Open", "Buy the next"), ("Result", "Same idea, later")],
                 segs=[
                     dict(upto=0, say="So what if you want to keep your position past expiry? You roll it."),
                     dict(upto=1, say="You hold the front month, the contract closest to expiry. As its key dates get "
                                      "close, you plan the roll."),
                     dict(upto=2, say="You close the front month with the opposite trade. That's called offsetting."),
                     dict(upto=3, say="And at the same time, you open the same position in a later month."),
                     dict(upto=4, say="Your view stays the same, but now it's in a contract with more time left. C M E "
                                      "calls this a roll. The two months rarely have the same price, and that gap matters."),
                 ]),
            dict(id="funds", chapter="How commodity funds work", kind="cards", fixed=True,
                 heading="Commodity ETFs and funds", segs=[
                     dict(say="Commodity funds and E T Ps let you get exposure through a normal brokerage account, "
                              "without dealing with delivery or storage. That's how FINRA describes them.",
                          show="Exposure without delivery or storage"),
                     dict(say="But many of them don't hold the commodity. They hold futures, and roll them every month "
                              "or so to keep their exposure.", show="Many hold futures and roll them"),
                     dict(say="The C F T C notes that futures-based funds often run a commodity pool that trades the "
                              "futures, and their costs include roll premiums and management fees.",
                          show="Costs: roll premiums + management fees"),
                     dict(say="Some gold funds are different. One large US gold trust's filing says it holds real gold "
                              "bars in London vaults, and each share is a slice of that trust.",
                          show="Some gold funds hold real bars in a vault"),
                     dict(say="Leveraged and inverse commodity products carry extra risks. Whatever the fund, read the "
                              "prospectus before you buy.", show="Leveraged/inverse: extra risk. Read the prospectus"),
                 ]),
            dict(id="rollcost", chapter="Why funds can lag", kind="flow", fixed=True,
                 heading="A roll in contango (example numbers)",
                 nodes=[("Front", "$70.00 a barrel"), ("Next month", "$71.00 a barrel"), ("Roll", "Sell 70, buy 71"),
                        ("Spot stays", "At $70.00"), ("Result", "About -1.4%")],
                 segs=[
                     dict(upto=0, say="Here's why a futures-based fund can lag the price on the news. Example numbers "
                                      "only. The expiring oil contract is at seventy dollars."),
                     dict(upto=1, say="The next month is at seventy one dollars. When later months cost more, that's "
                                      "called contango."),
                     dict(upto=2, say="To roll, the fund sells the contract at seventy and buys the next one at seventy "
                                      "one."),
                     dict(upto=3, say="Now say the spot price simply stays at seventy all month. As expiry gets close, "
                                      "futures move toward the spot price."),
                     dict(upto=4, say="The contract the fund bought at seventy one drifts down to seventy. That's a one "
                                      "dollar loss, about one point four percent, even though the spot price never "
                                      "moved."),
                     dict(upto=4, note="Contango can cost; backwardation can help.",
                          say="FINRA warns that this gap from spot can be significant over time. In backwardation it can "
                              "work the other way. We'll go deeper in the Contango, Backwardation and Roll Yield lesson "
                              "of this series."),
                 ]),
            dict(id="choose", chapter="Questions to ask", kind="compare",
                 heading="Questions to ask before any route",
                 cols=["Question", "Why it matters"],
                 rows=[["How is it settled?", "Delivery dates vs none"],
                       ["What do I really hold?", "Futures, bars, or company shares"],
                       ["What's one tick worth?", "Sets the size of every move"],
                       ["What does it cost to hold?", "Rolls, fees, storage, financing"],
                       ["How much can I lose?", "Leverage can exceed your deposit"]],
                 segs=[
                     dict(rows=0, say="We're not going to tell you which route to pick. But here are the questions to "
                                      "ask about any of them."),
                     dict(rows=1, say="How is it settled? A physical contract has delivery dates you must respect. A "
                                      "fund doesn't."),
                     dict(rows=2, say="What do I really hold? Futures, metal in a vault, or shares in a company?"),
                     dict(rows=3, say="What is one tick, or one percent, worth in dollars? That sets the size of every "
                                      "move you'll feel."),
                     dict(rows=4, say="What does it cost to hold over time? Think rolls, fund fees, storage and "
                                      "financing."),
                     dict(rows=5, say="And how much can I lose? With futures, losses can be bigger than your deposit. "
                                      "Answer that one first."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Let's finish the teaching part with the classic mistakes.", show=None),
                dict(say="Holding a physical contract into first notice day by accident. Know your dates and your "
                         "broker's cut-off.", show="Drifting into first notice day"),
                dict(say="Assuming a commodity fund will match the spot price over months. Rolling can make it lag.",
                     show="Expecting a fund to match spot"),
                dict(say="Trading a full size contract when the account can only handle a micro. Size comes from risk, "
                         "not from hope.", show="Trading too big a contract"),
                dict(say="Guessing the tick value instead of checking it. Remember the E-mini natural gas surprise.",
                     show="Guessing the tick value"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Gold rises $10 an ounce. What does one Micro Gold (MGC) contract gain?",
                          options=["$10", "$100", "$1,000"], answer=1, tag="MICRO GOLD"),
                     dict(text="Which of these is cash settled?",
                          options=["Standard crude oil (CL)", "Gold (GC)", "Micro WTI (MCL)"], answer=2,
                          tag="SETTLEMENT"),
                     dict(text="Why can a futures-based fund lag spot in contango?",
                          options=["Rolling into pricier months", "It holds gold bars", "Spot prices are fake"],
                          answer=0, tag="ROLLING"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Gold rises ten dollars an ounce. What does one micro gold contract "
                             "gain? A, ten dollars. B, one hundred dollars. Or C, one thousand dollars.",
                          "The answer is B, one hundred dollars.",
                          "Ten dollars is one hundred ticks of ten cents, and each micro gold tick is worth one dollar.") +
                       _q(1, "Question two. Which of these is cash settled? A, standard crude oil. B, gold. Or C, micro W "
                             "T I.",
                          "The answer is C, micro W T I.",
                          "Micro W T I settles in cash to the standard contract's final price. Standard crude and gold "
                          "are physically delivered.") +
                       _q(2, "Question three. Why can a futures-based fund lag the spot price in contango? A, because it "
                             "keeps rolling into pricier months. B, because it holds gold bars. Or C, because spot "
                             "prices are fake.",
                          "The answer is A.",
                          "In contango, each roll sells the cheaper expiring contract and buys a dearer one, which can "
                          "cost money over time.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The main routes are futures, options on futures, commodity funds, producer shares and "
                         "physical metal.", show="Futures, options, funds, shares, metal"),
                dict(say="Micro contracts shrink the money per tick, but always check the tick value yourself.",
                     show="Micros: smaller, but check the tick"),
                dict(say="Standard crude, gas, metals and grains are physically delivered. Micro W T I and E-mini "
                         "natural gas are cash settled.", show="Physical vs cash settled"),
                dict(say="First notice day can come before the last trading day. Most traders close or roll first.",
                     show="Watch first notice day"),
                dict(say="Funds that hold futures can lag spot because of rolling. Read the prospectus.",
                     show="Funds can lag: read the prospectus"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next commodities lesson, we start with the most famous metal of all: Gold: What Moves "
                         "It.", show="Next: Gold: What Moves It"),
                dict(say="Every lesson in this series is in the Commodities Trading playlist, in order.",
                     show="Playlist: Commodities Trading"),
                dict(say="Thanks for watching, and see you in commodities lesson three.", show="See you in lesson 3"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-118  (topic 557)
    "a118_gold_what_moves_it": dict(
        code="A-118", track="A", series=SERIES, topics=[557], playlist=COMMODITIES,
        title="Gold: What Moves It",
        titles=["What Moves the Gold Price? Real Rates, the Dollar, Safe Havens and Central Banks (Commodities 3)",
                "Gold Futures for Beginners: GC vs Micro Gold and the Real Drivers of Gold",
                "Why Gold Rises and Falls: The Drivers, the Limits and How to Plan Risk on Micro Gold"],
        thumb=("WHAT MOVES", "GOLD?", "THE REAL DRIVERS"), thumb_tag="COMMODITIES LESSON 3",
        thumb_setup="sr_flip", panel_tag="COMMODITIES\nlesson 3",
        level="Commodities Trading - lesson 3", seo_setup=None,
        extra_tags=["what moves gold price", "gold futures explained", "gold and real interest rates",
                    "gold and the us dollar", "central bank gold buying", "micro gold futures", "gold safe haven",
                    "gold trading for beginners", "world gold council gold drivers"],
        hashtags=["#gold", "#goldtrading", "#commodities", "#learntotrade"],
        summary=("Lesson 3 of the Commodities Trading series from the ShinobiMaster Trading Academy. Learn how gold "
                 "futures work (GC and Micro Gold), and the main forces behind the gold price: real interest rates, "
                 "the US dollar, safe-haven demand, central-bank buying and momentum, using the World Gold Council's "
                 "framework and figures. We also cover the limits of these links and how to plan risk on a micro "
                 "contract. Prices are illustrative. Education, not financial advice."),
        objectives=["Why gold is different from other commodities",
                    "Gold futures: GC and Micro Gold",
                    "Real interest rates and the dollar",
                    "Safe-haven demand and central banks",
                    "Why these links sometimes break",
                    "Planning risk on Micro Gold, and a quiz"],
        facts_checked="2026-12-06",
        sources=[_WGC_FEB26, _WGC_CB25, _WGC_CBQ2, _GC_RULE, _MGC_RULE, _GOLD_CARD],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_DOWNUP, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Gold doesn't pay interest. It doesn't pay a dividend. You can't eat it or burn it for "
                              "fuel. And yet people have treasured it for thousands of years."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Central banks still store tonnes of it. Traders around the world watch its price day and "
                              "night. So what actually makes that price go up and down?"),
                     dict(upto=34, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the commodities series. Today: Gold, what moves it, and just as "
                              "important, when those usual links break down."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why gold behaves differently from oil, corn or copper.",
                     show="Why gold is different"),
                dict(say="Then the gold futures contracts, the full size and the micro.",
                     show="Gold futures: GC and Micro Gold"),
                dict(say="Next, the big drivers: real interest rates, the US dollar, safe-haven demand and central "
                         "banks.", show="Rates, the dollar, fear, central banks"),
                dict(say="Then the honest part: why these links are tendencies, not rules.",
                     show="Tendencies, not rules"),
                dict(say="And finally, how to plan risk on a micro gold trade, the common mistakes, and a quiz.",
                     show="Risk on Micro Gold, mistakes, quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This lesson is education, not financial advice. No forecasts, no tips.",
                     show="Education, not financial advice"),
                dict(say="Every gold price you see here is an illustrative example, not today's price.",
                     show="Prices are illustrative, not today's prices"),
                dict(say="Gold can move fast, especially around big news, and gold futures use leverage.",
                     show="Gold can move fast; futures use leverage"),
                dict(say="Contract specs and margins change, so check C M E Group's contract page and your broker.",
                     show="Check CME and your broker"),
            ]),
            dict(id="special", chapter="Why gold is different", kind="cards", heading="Why gold is different",
                 segs=[
                     dict(say="Most commodities get used up. Oil is burned, corn is eaten. Gold mostly isn't. Much of "
                              "the gold ever mined is still around, as jewellery, bars, coins and vault stock.",
                          show="Gold mostly isn't used up"),
                     dict(say="So the gold price depends less on this year's mine supply and more on how much people "
                              "want to hold it.", show="Price = how much people want to HOLD it"),
                     dict(say="Demand comes from jewellery, investors buying bars, coins and funds, central banks, and "
                              "a little from technology.", show="Jewellery, investors, central banks, tech"),
                     dict(say="Gold is priced in US dollars, and it trades around the world almost around the clock.",
                          show="Priced in US dollars, traded worldwide"),
                     dict(say="That's why gold often behaves more like a currency or a safe asset than like a raw "
                              "material.", show="Often acts more like money than a raw material"),
                 ]),
            dict(id="contracts", chapter="Gold futures", kind="compare", fixed=True,
                 heading="Gold futures at CME (as of Dec 2026)",
                 cols=["", "Gold (GC)", "Micro Gold (MGC)"],
                 rows=[["Size", "100 troy ounces", "10 troy ounces"],
                       ["Tick", "$0.10 an ounce = $10.00", "$0.10 an ounce = $1.00"],
                       ["Hours (ET)", "Sun-Fri 6 pm - 5 pm", "Same, 1-hour daily break"],
                       ["Last trade", "3rd-last business day", "3rd-last business day"],
                       ["Settles", "Physical delivery", "Physical (via certificates)"]],
                 segs=[
                     dict(rows=0, say="Here are the two main gold futures at C M E Group's COMEX exchange, as of "
                                      "December twenty twenty six."),
                     dict(rows=1, say="The full size contract, G C, is one hundred troy ounces. Micro gold, M G C, is ten "
                                      "ounces, one tenth of the size."),
                     dict(rows=2, say="Both move in ten cent steps. One tick is ten dollars on G C, and one dollar on "
                                      "micro gold."),
                     dict(rows=3, say="Both trade from Sunday to Friday, six p.m. to five p.m. Eastern, with a one hour "
                                      "break each afternoon."),
                     dict(rows=4, say="Trading stops on the third-last business day of the contract month."),
                     dict(rows=5, say="And both are physically delivered. Delivery can happen on any business day of the "
                                      "delivery month, so the delivery process starts before the last trade. C M E also "
                                      "lists even smaller gold contracts. Check its page for details."),
                 ]),
            dict(id="gram", chapter="The four big drivers", kind="compare",
                 heading="What drives gold (WGC framework)",
                 cols=["Driver", "What it means"],
                 rows=[["Economic expansion", "Growth lifts jewellery and tech demand"],
                       ["Risk and uncertainty", "Fear and stress lift safe-haven demand"],
                       ["Opportunity cost", "Interest rates and the US dollar"],
                       ["Momentum", "Trends, fund flows and positioning"]],
                 segs=[
                     dict(rows=0, say="The World Gold Council, an industry body for gold, groups the drivers of gold "
                                      "into four themes in its return model. They're a useful map."),
                     dict(rows=1, say="Economic expansion. When economies grow, people buy more jewellery, and industry "
                                      "uses more gold."),
                     dict(rows=2, say="Risk and uncertainty. In times of fear, like wars or market crashes, some "
                                      "investors move money into gold as a safe haven."),
                     dict(rows=3, say="Opportunity cost. That's what you give up by holding gold instead of something "
                                      "that pays interest. This is where interest rates and the dollar come in."),
                     dict(rows=4, say="And momentum: trends, fund flows and how traders are positioned. Moves can feed "
                                      "on themselves for a while."),
                 ]),
            dict(id="realrates", chapter="Real interest rates", kind="cards", fixed=True,
                 heading="Real interest rates", segs=[
                     dict(say="Let's take opportunity cost first. A bond or a savings account pays you interest. Gold "
                              "pays nothing.", show="Bonds pay interest. Gold pays nothing."),
                     dict(say="The real interest rate is the interest rate minus expected inflation. It's what you "
                              "really earn after prices rise.", show="REAL RATE = interest rate - expected inflation"),
                     dict(say="Example numbers only. If a bond pays four percent and inflation is expected to be two "
                              "and a half percent, the real rate is one and a half percent.",
                          show="Example: 4% - 2.5% = 1.5% real"),
                     dict(say="When real rates rise, holding gold costs you more in missed interest, and that has "
                              "tended to weigh on gold.", show="Higher real rates: tended to weigh on gold"),
                     dict(say="When real rates fall, the cost of holding gold shrinks, and that has tended to support "
                              "it. Tended to. We'll see why that word matters.",
                          show="Lower real rates: tended to support gold"),
                 ]),
            dict(id="dollar", chapter="Gold and the dollar", kind="pattern", path=_DOWNUP, noise=0.012, fixed=True,
                 heading="GOLD AND THE DOLLAR (EXAMPLE)",
                 marks=[dict(kind="text", x=4, y=0.40, text="DOLLAR STRONGER", color="down", phase=2),
                        dict(kind="text", x=25, y=0.80, text="DOLLAR WEAKER", color="up", phase=3)],
                 segs=[
                     dict(upto=10, phase=1,
                          say="Next, the US dollar. Here's an illustrative gold chart, made-up data, not a real market."),
                     dict(upto=18, phase=2,
                          say="Gold is priced in dollars. In this made-up example, the dollar gets stronger, and gold "
                              "drifts lower. A stronger dollar makes gold dearer for buyers using other currencies."),
                     dict(upto=34, phase=3,
                          say="Then the dollar weakens, and gold climbs. A weaker dollar has tended to support the "
                              "dollar price of gold."),
                     dict(upto=34, phase=3,
                          say="That's the usual tendency. But in real markets, this link has weakened "
                              "or even broken at times, so never treat it as a rule. We covered the Dollar Index in our "
                              "Forex series."),
                 ]),
            dict(id="haven", chapter="Safe-haven demand", kind="cards", heading="Safe-haven demand", segs=[
                dict(say="A safe haven is an asset people buy when they're scared, hoping it holds its value while "
                         "other things fall.", show="SAFE HAVEN: bought when people are scared"),
                dict(say="Wars, political shocks, banking scares and stock market crashes can all send some money "
                         "into gold.", show="Wars, shocks, crashes"),
                dict(say="But it's not automatic. In a sudden crash, some investors sell gold too, to raise cash or "
                         "cover losses elsewhere.", show="In a panic, some sell gold for cash"),
                dict(say="And fear often fades fast. A spike on scary headlines can reverse when the news calms "
                         "down.", show="Fear spikes can reverse quickly"),
                dict(say="So safe-haven demand is real, but it's a tendency you watch, not a button you can press.",
                     show="Real, but a tendency, not a button"),
            ]),
            dict(id="cbanks", chapter="Central-bank buying", kind="compare", fixed=True,
                 heading="Central-bank buying (WGC)",
                 cols=["Period", "Tonnes", "Note"],
                 rows=[["2010-2021 average", "473t a year", "The longer-run base"],
                       ["2024", "1,092.4t", "Third year above 1,000t"],
                       ["2025", "863.3t", "Down 21% from 2024"],
                       ["2025 top buyer", "Poland: 102t", "National Bank of Poland"],
                       ["Q2 2026", "289t", "A record second quarter (WGC)"]],
                 segs=[
                     dict(rows=0, say="Now the big buyers: central banks. These are World Gold Council estimates, which "
                                      "include purchases that weren't officially reported."),
                     dict(rows=1, say="From twenty ten to twenty twenty one, central banks bought an average of about "
                                      "four hundred and seventy three tonnes a year."),
                     dict(rows=2, say="Then buying jumped. In twenty twenty four it was about one thousand and ninety "
                                      "two tonnes, the third year in a row above one thousand."),
                     dict(rows=3, say="In twenty twenty five it was about eight hundred and sixty three tonnes. That's "
                                      "down twenty one percent, but still far above the older average."),
                     dict(rows=4, say="Poland's central bank was the top buyer in twenty twenty five, with about one "
                                      "hundred and two tonnes."),
                     dict(rows=5, say="And the World Gold Council reported a record second quarter in twenty twenty six, "
                                      "at about two hundred and eighty nine tonnes. Counts that use only officially "
                                      "reported purchases are much lower, so always say whose estimate it is."),
                 ]),
            dict(id="limits", chapter="When the links break", kind="cards", fixed=True,
                 heading="Tendencies, not rules", segs=[
                     dict(say="Here's the most important part of this lesson. These drivers are tendencies, not rules.",
                          show="Tendencies, not rules"),
                     dict(say="Gold's links to interest rates and the dollar have weakened, or even broken, at times. "
                              "The usual pattern can disappear for long stretches.", show="The rate and dollar links have broken"),
                     dict(say="In its February twenty twenty six commentary, the World Gold Council credited a weaker "
                              "dollar and lower ten year Treasury yields for gold's move.",
                          show="WGC Feb 2026: weaker dollar, lower yields"),
                     dict(say="But it also reported a large positive residual. That means a big part of the move was "
                              "something its own model could not explain.", show="And a large move the model can't explain"),
                     dict(say="So if the experts' model can't explain every move, a single headline can't either. Use "
                              "the drivers as context, and let price and risk control your trades.",
                          show="Drivers = context. Price + risk = decisions"),
                 ]),
            dict(id="calendar", chapter="News that moves gold", kind="cards", heading="News to keep an eye on",
                 segs=[
                     dict(say="So which scheduled news can move gold? Mostly the news that changes interest rate and "
                              "dollar expectations.", show=None),
                     dict(say="Central bank decisions, especially the US Federal Reserve, and what its officials say.",
                          show="Fed decisions and speeches"),
                     dict(say="Inflation reports and jobs reports, because they shape where rates may go next.",
                          show="Inflation and jobs reports"),
                     dict(say="And unscheduled shocks: geopolitical news, which can arrive at any hour, even while "
                              "you're asleep.", show="Unscheduled shocks, at any hour"),
                     dict(say="We covered trading around economic releases in our Futures Trading playlist. The rule "
                              "is the same: know the calendar before you trade.", show="Know the calendar first"),
                 ]),
            dict(id="example", chapter="Risk on Micro Gold", kind="flow", fixed=True,
                 heading="MGC risk (example numbers)",
                 nodes=[("Stop", "$15 below entry"), ("Ticks", "$15 / $0.10 = 150"), ("1 MGC", "150 x $1 = $150"),
                        ("Your limit", "$200 a trade"), ("Size", "1 contract")],
                 segs=[
                     dict(upto=0, say="Now let's plan the risk on a trade. Example numbers only. Say your chart gives a "
                                      "stop fifteen dollars an ounce below your entry."),
                     dict(upto=1, say="Fifteen dollars divided by the ten cent tick is one hundred and fifty ticks."),
                     dict(upto=2, say="On one micro gold contract, one hundred and fifty ticks times one dollar is a "
                                      "planned loss of one hundred and fifty dollars."),
                     dict(upto=3, say="Say your own rule is to risk no more than two hundred dollars on one trade."),
                     dict(upto=4, say="One contract risks one hundred and fifty, which fits. Two would risk three "
                                      "hundred, which doesn't. So the answer is one micro, or no trade."),
                     dict(upto=4, note="The same stop on GC risks $1,500.",
                          say="On the full size contract, the same stop would risk one thousand five hundred dollars. "
                              "And gaps or fast news can make a real loss bigger than planned."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes with gold",
                 segs=[
                     dict(say="Here are the mistakes we see most with gold.", show=None),
                     dict(say="Believing gold always goes up in a crisis. Sometimes it's sold for cash first.",
                          show="'Gold always rises in a crisis'"),
                     dict(say="Trading one driver on its own, like rates, and ignoring the dollar, fear and momentum.",
                          show="Watching only one driver"),
                     dict(say="Treating a big headline as a signal. By the time you read it, the price has often "
                              "moved.", show="Trading the headline"),
                     dict(say="Sizing from hope instead of from the stop. Work out the dollars at risk first, every "
                              "time.", show="Sizing without the stop"),
                     dict(say="Forgetting the clock. Gold trades nearly around the clock, so big moves can happen while "
                              "you sleep. Know what you hold overnight.", show="Forgetting gold trades nearly 24 hours"),
                 ]),
            dict(id="routine", chapter="A gold prep routine", kind="flow",
                 heading="A simple gold prep routine",
                 nodes=[("Calendar", "Fed, inflation, jobs"), ("Dollar", "Strong or weak?"), ("Rates", "Yields up or down?"),
                        ("Chart", "Levels and trend"), ("Risk", "Stop, size, limit")],
                 segs=[
                     dict(upto=0, say="Let's turn all of this into a short routine you can run before looking at gold. "
                                      "First, the calendar: is there a Fed decision, an inflation report or a jobs report "
                                      "coming?"),
                     dict(upto=1, say="Second, the dollar. Has it been strong or weak lately? That's context, not a "
                                      "signal."),
                     dict(upto=2, say="Third, interest rates. Have bond yields been rising or falling? Again, context."),
                     dict(upto=3, say="Fourth, the chart itself: the trend, and the key support and resistance levels, "
                                      "as we covered in our Price Action Masterclass playlist."),
                     dict(upto=4, say="And fifth, the risk: where's the stop, what's one contract's risk in dollars, and "
                                      "does it fit your limit? If it doesn't fit, there's no trade. That's a perfectly "
                                      "good result."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A bond pays 4% and expected inflation is 2.5%. What is the real rate?",
                          options=["6.5%", "1.5%", "4%"], answer=1, tag="REAL RATES"),
                     dict(text="Rising real interest rates have tended to...",
                          options=["Weigh on gold", "Always lift gold", "Have no link"], answer=0, tag="OPPORTUNITY COST"),
                     dict(text="A $15 stop on one Micro Gold contract risks...",
                          options=["$15", "$150", "$1,500"], answer=1, tag="MICRO GOLD RISK"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A bond pays four percent and expected inflation is two and a "
                             "half percent. What is the real interest rate? A, six and a half percent. B, one and a half "
                             "percent. Or C, four percent.",
                          "The answer is B, one and a half percent.",
                          "The real rate is the interest rate minus expected inflation: four minus two and a half.") +
                       _q(1, "Question two. Rising real interest rates have tended to do what to gold? A, weigh on it. "
                             "B, always lift it. Or C, nothing at all.",
                          "The answer is A, weigh on it.",
                          "Gold pays no interest, so higher real rates raise the cost of holding it. But remember, "
                          "that's a tendency, not a rule.") +
                       _q(2, "Question three. Your stop is fifteen dollars an ounce away. How much does one micro gold "
                             "contract risk? A, fifteen dollars. B, one hundred and fifty dollars. Or C, one thousand "
                             "five hundred dollars.",
                          "The answer is B, one hundred and fifty dollars.",
                          "Fifteen dollars is one hundred and fifty ticks, at one dollar each on micro gold.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Gold mostly isn't used up, so its price depends on how much people want to hold it.",
                     show="Gold's price: the demand to hold it"),
                dict(say="G C is one hundred ounces at ten dollars a tick. Micro gold is ten ounces at one dollar a "
                         "tick.", show="GC $10 a tick, MGC $1 a tick"),
                dict(say="Higher real rates and a stronger dollar have tended to weigh on gold. Fear has tended to "
                         "support it.", show="Real rates, the dollar, fear"),
                dict(say="Central banks bought about eight hundred and sixty three tonnes in twenty twenty five, by the "
                         "World Gold Council's estimate.", show="Central banks: ~863t in 2025 (WGC)"),
                dict(say="These are tendencies, not rules. Plan your risk from the stop, every time.",
                     show="Tendencies, not rules. Risk first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next commodities lesson, we meet gold's busier cousins: Silver, Copper and Platinum.",
                     show="Next: Silver, Copper and Platinum"),
                dict(say="Every lesson in this series is in the Commodities Trading playlist, in order.",
                     show="Playlist: Commodities Trading"),
                dict(say="Thanks for watching, and see you in commodities lesson four.", show="See you in lesson 4"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-119  (topic 558)
    "a119_silver_copper_platinum": dict(
        code="A-119", track="A", series=SERIES, topics=[558], playlist=COMMODITIES,
        title="Silver, Copper and Platinum",
        titles=["Silver, Copper and Platinum Futures Explained: Specs, Drivers and Risk (Commodities Lesson 4)",
                "Silver vs Gold, Dr. Copper and Platinum: What Moves Each Metal, for Beginners",
                "Micro Silver Tick Value, Copper Futures and the Gold/Silver Ratio, Explained Simply"],
        thumb=("SILVER", "COPPER", "PLATINUM"), thumb_tag="COMMODITIES LESSON 4",
        thumb_setup="impulse", panel_tag="COMMODITIES\nlesson 4",
        level="Commodities Trading - lesson 4", seo_setup=None,
        extra_tags=["silver futures explained", "micro silver futures tick value", "copper futures explained",
                    "platinum futures explained", "gold silver ratio", "dr copper", "metals trading for beginners",
                    "what moves silver price", "comex metals futures"],
        hashtags=["#silver", "#copper", "#commodities", "#learntotrade"],
        summary=("Lesson 4 of the Commodities Trading series from the ShinobiMaster Trading Academy. Learn the three "
                 "metals that sit next to gold: silver, copper and platinum. We cover their CME futures contracts "
                 "(including the correct Micro Silver tick value), worked tick examples, what tends to move each "
                 "metal, the gold/silver ratio, delivery dates and common mistakes. All prices are illustrative. "
                 "Education, not financial advice."),
        objectives=["How silver, copper and platinum differ",
                    "Silver and Micro Silver futures specs",
                    "Why old Micro Silver tick values are wrong",
                    "What moves silver, copper and platinum",
                    "The gold/silver ratio, explained",
                    "Delivery dates, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[_SI_RULE, _SIL_RULE, _SER8635, _HG_RULE, _PL_RULE,
                 ("CME Group - Silver futures product overview",
                  "https://www.cmegroup.com/education/lessons/silver-product-overview")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_SWINGS, noise=0.014,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Gold gets the headlines. But three other metals trade right beside it, and each has a very "
                              "different personality."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Silver is half precious metal, half industrial metal. Copper follows factories and "
                              "building sites. Platinum is a smaller market with its own story."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the commodities series. Today: silver, copper and platinum, how their "
                              "futures work, and what tends to move them."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, how these three metals differ from gold and from each other.",
                     show="How the three metals differ"),
                dict(say="Then silver and micro silver futures, including a tick value that many websites still get "
                         "wrong.", show="Silver futures, and a common error"),
                dict(say="Next, what tends to move each metal, and the gold to silver ratio.",
                     show="The drivers, and the gold/silver ratio"),
                dict(say="Then copper and platinum futures, with worked example numbers.",
                     show="Copper and platinum, with examples"),
                dict(say="And finally, delivery dates, the common mistakes and a quiz.",
                     show="Delivery dates, mistakes, quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This lesson is education, not financial advice. No tips and no forecasts.",
                     show="Education, not financial advice"),
                dict(say="All prices are illustrative examples, not today's prices.",
                     show="Prices are illustrative, not today's prices"),
                dict(say="These metals can swing hard, and futures use leverage, so losses can be large and fast.",
                     show="Big swings + leverage = fast losses"),
                dict(say="Specs can change, so always check C M E Group's contract page and rulebook.",
                     show="Check CME's contract page"),
                dict(say="And there are no trade signals here. The goal is to understand each metal well enough to "
                         "judge the risk for yourself.", show="No signals: understanding and risk first"),
            ]),
            dict(id="overview", chapter="Three metals", kind="compare",
                 heading="Three metals, three personalities",
                 cols=["Metal", "Type", "Main demand (general)"],
                 rows=[["Silver", "Precious + industrial", "Investment, electronics, solar"],
                       ["Copper", "Industrial (base metal)", "Building, power grids, machines"],
                       ["Platinum", "Precious + industrial", "Car exhaust parts, jewellery"]],
                 segs=[
                     dict(rows=0, say="Let's meet the three metals. Here's the big picture, in general terms."),
                     dict(rows=1, say="Silver is a precious metal like gold, held by investors, but it's also used a lot "
                                      "in industry, for example in electronics and solar panels."),
                     dict(rows=2, say="Copper is an industrial, or base, metal. It goes into wiring, buildings, power "
                                      "grids and machines. It's all about real economic activity."),
                     dict(rows=3, say="Platinum is precious too, but much of its demand comes from industry, especially "
                                      "the parts in car exhausts that clean the fumes, plus jewellery."),
                     dict(rows=3, say="So silver and platinum sit between the gold world and the factory world, while "
                                      "copper sits firmly in the factory world."),
                 ]),
            dict(id="silver", chapter="Silver futures", kind="compare", fixed=True,
                 heading="Silver futures at COMEX (Dec 2026)",
                 cols=["", "Silver (SI)", "Micro Silver (SIL)"],
                 rows=[["Size", "5,000 troy ounces", "1,000 troy ounces"],
                       ["Tick", "$0.005 an ounce", "$0.005 an ounce"],
                       ["Tick value", "$25.00", "$5.00"],
                       ["Settles", "Physical delivery", "Physical (in lots of 5)"]],
                 segs=[
                     dict(rows=0, say="Here are the two main silver futures at COMEX, part of C M E Group, as of "
                                      "December twenty twenty six."),
                     dict(rows=1, say="The standard contract, S I, is five thousand troy ounces. Micro silver, S I L, is "
                                      "one thousand ounces, one fifth of the size."),
                     dict(rows=2, say="Both move in steps of half a cent per ounce. That's zero point zero zero five "
                                      "dollars."),
                     dict(rows=3, say="So one tick is twenty five dollars on S I, and five dollars on micro silver."),
                     dict(rows=4, say="Both are physically delivered. For micro silver, deliveries happen in groups of "
                                      "five contracts, which together make one standard size lot."),
                     dict(rows=4, say="And notice how big these are. Example numbers only: at twenty five dollars an "
                                      "ounce, one standard contract controls one hundred and twenty five thousand dollars "
                                      "of silver, and one micro controls twenty five thousand."),
                 ]),
            dict(id="tickfix", chapter="A tick value trap", kind="cards", fixed=True,
                 heading="The Micro Silver tick trap", segs=[
                     dict(say="Here's a trap. Some older guides, even one of C M E's own education pages, say micro "
                              "silver moves in tenths of a cent, worth one dollar a tick.",
                          show="Old guides: $0.001 = $1 a tick"),
                     dict(say="That's out of date. COMEX changed the minimum tick for outright trades to half a cent, "
                              "effective September twenty first, twenty twenty.", show="Changed Sep 21, 2020 (SER-8635)"),
                     dict(say="The current rulebook says zero point zero zero five dollars for outright trades. The "
                              "tenth of a cent step is only used for spreads and settlement prices.",
                          show="Now: $0.005 = $5 a tick (outright)"),
                     dict(say="C M E also lists even smaller silver contracts now. Don't mix them up with micro silver. "
                              "Each has its own size and tick.", show="Even smaller contracts exist: don't mix them up"),
                     dict(say="The lesson: when guides disagree, the exchange rulebook wins. Calculate the tick value "
                              "yourself.", show="The rulebook wins. Check it yourself."),
                 ]),
            dict(id="silverex", chapter="Silver worked example", kind="flow", fixed=True,
                 heading="A 50-cent silver move (example)",
                 nodes=[("Move", "+$0.50 an ounce"), ("Ticks", "$0.50 / $0.005 = 100"), ("SI", "100 x $25 = $2,500"),
                        ("SIL", "100 x $5 = $500"), ("Same idea", "Losses too")],
                 segs=[
                     dict(upto=0, say="Let's do the maths. Example numbers only. Silver futures rise by fifty cents an "
                                      "ounce."),
                     dict(upto=1, say="Fifty cents divided by the half cent tick is one hundred ticks."),
                     dict(upto=2, say="On the standard contract, one hundred ticks times twenty five dollars is two "
                                      "thousand five hundred dollars."),
                     dict(upto=3, say="On micro silver, one hundred ticks times five dollars is five hundred dollars."),
                     dict(upto=4, say="And a fifty cent drop costs exactly the same amounts. Silver can move fifty cents "
                                      "quickly, so size from your stop, not from your hopes."),
                 ]),
            dict(id="silverdrivers", chapter="What moves silver", kind="cards", heading="What tends to move silver",
                 segs=[
                     dict(say="Silver often follows gold's drivers: interest rates, the US dollar and fear. We covered "
                              "those in the Gold: What Moves It lesson of this series.",
                          show="Gold's drivers: rates, dollar, fear"),
                     dict(say="But silver also has industrial demand. When factories are busy, that can help. When the "
                              "economy slows, it can hurt.", show="Plus industrial demand"),
                     dict(say="Silver is a smaller market than gold, so it tends to swing more, in both directions.",
                          show="Smaller market: tends to swing more"),
                     dict(say="That means bigger moves per day, and bigger losses if you're wrong. Size smaller than you "
                              "would on gold.", show="Bigger swings: size smaller"),
                     dict(say="Supply is unusual too. Much of the world's silver comes as a by-product of mining other "
                              "metals, like copper, lead and zinc. So supply doesn't react quickly to silver's own price.",
                          show="Much silver is a by-product of other mines"),
                     dict(say="As always, these are tendencies, not rules.", show="Tendencies, not rules"),
                 ]),
            dict(id="ratio", chapter="The gold/silver ratio", kind="cards", fixed=True,
                 heading="The gold/silver ratio", segs=[
                     dict(say="Traders often watch the gold to silver ratio. It's simply the gold price divided by the "
                              "silver price.", show="RATIO = gold price / silver price"),
                     dict(say="Example numbers only. If gold is two thousand dollars an ounce and silver is twenty five, "
                              "the ratio is eighty.", show="Example: $2,000 / $25 = 80"),
                     dict(say="That means eighty ounces of silver would buy one ounce of gold.",
                          show="80 ounces of silver = 1 ounce of gold"),
                     dict(say="A rising ratio means silver is doing worse than gold. A falling ratio means silver is "
                              "doing better.", show="Rising: silver lagging. Falling: silver leading."),
                     dict(say="Some traders compare today's ratio with its own history, to see whether silver looks "
                              "cheap or dear next to gold. But history is only a guide.",
                          show="Compared with its own history"),
                     dict(say="It's a way to compare the two metals, not a trading signal. The ratio can stay high or "
                              "low for years.", show="A comparison tool, not a signal"),
                 ]),
            dict(id="copper", chapter="Copper and platinum specs", kind="compare", fixed=True,
                 heading="Copper and platinum (as of Dec 2026)",
                 cols=["", "Copper (HG)", "Platinum (PL)"],
                 rows=[["Exchange", "COMEX", "NYMEX"],
                       ["Size", "25,000 pounds", "50 troy ounces"],
                       ["Tick", "$0.0005 a pound", "$0.10 an ounce"],
                       ["Tick value", "$12.50", "$5.00"],
                       ["Settles", "Physical delivery", "Physical delivery"]],
                 segs=[
                     dict(rows=0, say="Now copper and platinum, both at C M E Group, as of December twenty twenty six."),
                     dict(rows=1, say="Copper trades at COMEX. Platinum trades at NYMEX."),
                     dict(rows=2, say="One copper contract is twenty five thousand pounds of metal. One platinum contract "
                                      "is fifty troy ounces."),
                     dict(rows=3, say="Copper is priced in dollars per pound, and moves in steps of five hundredths of a "
                                      "cent. Platinum moves in ten cent steps per ounce."),
                     dict(rows=4, say="So one copper tick is worth twelve dollars fifty, and one platinum tick is worth "
                                      "five dollars."),
                     dict(rows=5, say="Both are physically delivered. A ten dollar move in platinum is one hundred "
                                      "ticks, or five hundred dollars per contract. Example numbers only."),
                     dict(rows=5, say="Size again: at an example price of four dollars a pound, one copper contract "
                                      "controls one hundred thousand dollars of metal. Copper has no micro in this table, "
                                      "so check C M E for smaller versions before you assume one exists."),
                 ]),
            dict(id="copperex", chapter="Copper worked example", kind="flow", fixed=True,
                 heading="A 5-cent copper move (example)",
                 nodes=[("Move", "+5 cents a pound"), ("Ticks", "$0.05 / $0.0005 = 100"), ("1 HG", "100 x $12.50"),
                        ("Result", "= $1,250"), ("Check", "Is that OK?")],
                 segs=[
                     dict(upto=0, say="Let's try copper. Example numbers only. Copper rises five cents a pound."),
                     dict(upto=1, say="Five cents is zero point zero five dollars. Divided by the tick of zero point zero "
                                      "zero zero five, that's one hundred ticks."),
                     dict(upto=2, say="One hundred ticks times twelve dollars fifty..."),
                     dict(upto=3, say="...is one thousand two hundred and fifty dollars, for one contract."),
                     dict(upto=4, say="Now ask yourself: could your account handle that move going the wrong way? If "
                                      "not, the full size contract is too big for you."),
                 ]),
            dict(id="copperdrivers", chapter="Drivers: copper, platinum", kind="cards",
                 heading="Copper and platinum drivers", segs=[
                     dict(say="Copper is often nicknamed Doctor Copper, because traders watch it as a rough check-up on "
                              "the world economy.", show="'Dr. Copper': an economy check-up"),
                     dict(say="Building, power grids, electric vehicles and factories all need copper. Stronger growth "
                              "tends to mean stronger demand.", show="Building, grids, EVs, factories"),
                     dict(say="Supply matters too. A strike or an accident at a big mine can cut supply, and new mines "
                              "take years to open.", show="Mine strikes and outages hit supply"),
                     dict(say="Platinum's demand leans on the car industry and jewellery, and its mine supply comes from "
                              "only a few countries, so local problems can matter a lot.",
                          show="Platinum: cars, jewellery, few suppliers"),
                     dict(say="These are general tendencies. The real drivers change over time, so keep reading, and "
                              "keep your risk small.", show="General tendencies that change"),
                 ]),
            dict(id="delivery", chapter="Dates and hours", kind="cards", fixed=True,
                 heading="Dates, hours and limits", segs=[
                     dict(say="For silver, copper and platinum, trading stops on the third-last business day of the "
                              "contract month.", show="Last trade: 3rd-last business day"),
                     dict(say="But delivery can happen on any business day of the delivery month, so the delivery "
                              "process starts around the end of the month before. Most brokers make you exit before "
                              "that. Check your broker.", show="Delivery risk starts before last trade"),
                     dict(say="They trade on C M E Globex nearly around the clock, Sunday to Friday, six p.m. to five "
                              "p.m. Eastern, with a one hour daily break.", show="Sun-Fri 6 pm - 5 pm ET, 1-hour break"),
                     dict(say="There's no fixed daily price limit on these metals. C M E has dynamic price band rules "
                              "instead, which can briefly pause trading in a fast move.",
                          show="No fixed daily limit: dynamic price bands"),
                     dict(say="These metals have many listed months, but most trading happens in a few active months. "
                              "Check C M E's calendar.", show="Many months, a few active: check CME"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes we see most with these metals.", show=None),
                dict(say="Using an old tick value for micro silver. It's five dollars a tick on outright trades, not "
                         "one.", show="Using the old Micro Silver tick"),
                dict(say="Treating silver like gold. It often follows gold, but it tends to swing harder.",
                     show="Treating silver like gold"),
                dict(say="Trading copper news as if one headline sets the price. Copper reflects the whole economy, "
                         "slowly and noisily.", show="Trading one copper headline"),
                dict(say="Forgetting that delivery can start before the last trading day.",
                     show="Missing the delivery window"),
                dict(say="And forgetting the contract's full value. A small price move on a huge contract is a lot of "
                         "money.", show="Forgetting the full contract value"),
            ]),
            dict(id="routine", chapter="A metals checklist", kind="flow",
                 heading="Before any metals trade",
                 nodes=[("Contract", "Size and tick"), ("Tick value", "Work it out"), ("Drivers", "Gold, economy, supply"),
                        ("Dates", "Delivery window"), ("Risk", "Stop and size")],
                 segs=[
                     dict(upto=0, say="Let's pull it together into a checklist for any of these metals. First, which "
                                      "contract exactly: the standard, the micro, or something smaller?"),
                     dict(upto=1, say="Second, work out the tick value yourself from the rulebook: size times tick. "
                                      "Don't copy it from a blog."),
                     dict(upto=2, say="Third, the drivers. Is the metal following gold today, or the economy, or a supply "
                                      "story? Often it's a mix."),
                     dict(upto=3, say="Fourth, the dates. How far are you from the delivery window, and what is your "
                                      "broker's cut-off?"),
                     dict(upto=4, say="And fifth, the risk. Where's your stop, and what is that in dollars for one "
                                      "contract? If it's too big for your limit, use a smaller contract or skip the trade."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="What is one tick worth on Micro Silver (SIL) outright trades?",
                          options=["$1.00", "$5.00", "$25.00"], answer=1, tag="MICRO SILVER"),
                     dict(text="Gold $2,000 and silver $25 (example). The gold/silver ratio is...",
                          options=["50", "80", "125"], answer=1, tag="THE RATIO"),
                     dict(text="Copper rises 5 cents a pound. One HG contract gains...",
                          options=["$125", "$500", "$1,250"], answer=2, tag="COPPER TICKS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. What is one tick worth on micro silver outright trades? A, one "
                             "dollar. B, five dollars. Or C, twenty five dollars.",
                          "The answer is B, five dollars.",
                          "One thousand ounces times half a cent is five dollars. The one dollar figure is out of date.") +
                       _q(1, "Question two. Example numbers: gold is two thousand dollars and silver is twenty five. What "
                             "is the gold to silver ratio? A, fifty. B, eighty. Or C, one hundred and twenty five.",
                          "The answer is B, eighty.",
                          "Two thousand divided by twenty five is eighty.") +
                       _q(2, "Question three. Copper rises five cents a pound. What does one copper contract gain? A, one "
                             "hundred and twenty five dollars. B, five hundred dollars. Or C, one thousand two hundred "
                             "and fifty dollars.",
                          "The answer is C, one thousand two hundred and fifty dollars.",
                          "Five cents is one hundred ticks, at twelve dollars fifty each.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Silver and platinum are part precious, part industrial. Copper is an industrial metal.",
                     show="Silver, platinum: mixed. Copper: industrial"),
                dict(say="Silver is twenty five dollars a tick. Micro silver is five dollars a tick, not one.",
                     show="SI $25 a tick, SIL $5 a tick"),
                dict(say="Copper is twelve dollars fifty a tick, and platinum is five dollars a tick.",
                     show="HG $12.50, PL $5.00 a tick"),
                dict(say="Silver tends to swing more than gold. Copper tracks the economy. Platinum has few suppliers.",
                     show="Different metals, different drivers"),
                dict(say="Delivery can start before the last trading day, so know your dates.",
                     show="Know your delivery dates"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next commodities lesson, we move to energy: Crude Oil: OPEC Plus, Inventories and the "
                         "E I A Report.", show="Next: Crude Oil: OPEC+, Inventories, EIA"),
                dict(say="Every lesson in this series is in the Commodities Trading playlist, in order.",
                     show="Playlist: Commodities Trading"),
                dict(say="Thanks for watching, and see you in commodities lesson five.", show="See you in lesson 5"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-120  (topic 559)
    "a120_crude_oil_opec_eia": dict(
        code="A-120", track="A", series=SERIES, topics=[559], playlist=COMMODITIES,
        title="Crude Oil: OPEC+, Inventories and the EIA Report",
        titles=["Crude Oil Trading Explained: OPEC+, Inventories and the Weekly EIA Report (Commodities 5)",
                "What Moves Oil Prices? OPEC+, the API and EIA Reports, and Crude Futures for Beginners",
                "Crude Oil Futures (CL vs MCL), Inventory Surprises and the 2020 Negative Oil Price, Explained"],
        thumb=("CRUDE OIL", "OPEC+ & EIA", "EXPLAINED"), thumb_tag="COMMODITIES LESSON 5",
        thumb_setup="orb", panel_tag="COMMODITIES\nlesson 5",
        level="Commodities Trading - lesson 5", seo_setup=None,
        extra_tags=["crude oil trading for beginners", "what moves oil prices", "opec+ explained",
                    "eia weekly petroleum status report", "api crude inventory report", "crude oil inventories",
                    "cl vs mcl futures", "negative oil price 2020", "wti crude oil futures"],
        hashtags=["#crudeoil", "#oiltrading", "#commodities", "#learntotrade"],
        summary=("Lesson 5 of the Commodities Trading series from the ShinobiMaster Trading Academy. Learn how WTI "
                 "crude oil futures work (CL and Micro WTI), what OPEC and OPEC+ are and how they decide output, "
                 "how oil inventories work, and how the weekly API and EIA reports are released and read, with an "
                 "example of an inventory surprise and the true story of the April 2020 negative oil price. All "
                 "prices are illustrative. Education, not financial advice."),
        objectives=["What WTI crude oil is",
                    "Crude futures: CL and Micro WTI",
                    "What OPEC and OPEC+ are, and how they decide",
                    "How oil inventories work",
                    "The weekly API and EIA reports",
                    "The April 2020 lesson, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[_CL_RULE, _MCL_RULE, _OPEC_MEM, _OPEC_42, _EIA_WPSR, _API_WSB],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_RANGE, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Every Wednesday morning, at ten thirty Eastern Time, thousands of traders stare at their "
                              "screens, waiting for one set of numbers about oil in storage."),
                     dict(upto=22, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="And a few times a year, a group of oil-producing countries meets and can change the "
                              "supply of oil for the whole world."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the commodities series. Today, crude oil: O PEC Plus, inventories, and the "
                              "E I A report."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what crude oil is, and the W T I benchmark.", show="Crude oil and WTI"),
                dict(say="Then the crude oil futures contracts, and their unusual expiry dates.",
                     show="CL and Micro WTI futures"),
                dict(say="Next, O PEC and O PEC Plus: who they are and how they make decisions.",
                     show="OPEC and OPEC+"),
                dict(say="Then inventories, and the weekly A P I and E I A reports, with an example surprise.",
                     show="Inventories and the weekly reports"),
                dict(say="And finally, the story of negative oil in twenty twenty, the common mistakes, and a quiz.",
                     show="Negative oil in 2020, mistakes, quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This is education, not financial advice. No forecasts and no signals.",
                     show="Education, not financial advice"),
                dict(say="All prices and inventory numbers in this lesson are illustrative examples, not today's "
                         "figures.", show="Prices and numbers are illustrative"),
                dict(say="Oil can move very fast around reports and headlines, and crude futures use leverage.",
                     show="Oil moves fast; futures use leverage"),
                dict(say="Specs, schedules and O PEC Plus policy all change, so check the exchange, the E I A and O "
                         "PEC's own pages.", show="Check CME, EIA and OPEC directly"),
            ]),
            dict(id="what", chapter="What crude oil is", kind="cards", heading="What crude oil is", segs=[
                dict(say="Crude oil is the raw oil pumped from the ground. On its own it's not much use. Refineries "
                         "turn it into gasoline, diesel, jet fuel and many other products.",
                     show="Raw oil, refined into fuels and products"),
                dict(say="Crude comes in different grades. Light means it flows easily. Sweet means it has little "
                         "sulfur. Light sweet crude is easier to refine.", show="LIGHT = flows easily. SWEET = low sulfur"),
                dict(say="W T I, West Texas Intermediate, is the main US light sweet crude, and the oil behind C M E's "
                         "big crude futures contract.", show="WTI: the main US benchmark"),
                dict(say="Brent, from the North Sea, is the other big world benchmark. The two usually move together, "
                         "but not exactly.", show="Brent: the other big benchmark"),
                dict(say="Crude is priced in US dollars per barrel. This lesson focuses on W T I futures.",
                     show="Priced in dollars per barrel"),
            ]),
            dict(id="contracts", chapter="Crude oil futures", kind="compare", fixed=True,
                 heading="WTI futures at NYMEX (as of Dec 2026)",
                 cols=["", "Crude Oil (CL)", "Micro WTI (MCL)"],
                 rows=[["Size", "1,000 barrels", "100 barrels"],
                       ["Tick", "$0.01 = $10.00", "$0.01 = $1.00"],
                       ["Settles", "Physical, Cushing, Oklahoma", "Cash, to CL's final price"],
                       ["Last trade", "Month BEFORE the contract", "1 business day before CL"],
                       ["Hours (ET)", "Sun-Fri 6 pm - 5 pm", "Same, 1-hour daily break"]],
                 segs=[
                     dict(rows=0, say="Here are the two main W T I futures at NYMEX, part of C M E Group, as of "
                                      "December twenty twenty six."),
                     dict(rows=1, say="The standard contract, C L, is one thousand barrels. Micro W T I, M C L, is one "
                                      "hundred barrels."),
                     dict(rows=2, say="Both move in one cent steps. One tick is ten dollars on C L, and one dollar on "
                                      "the micro."),
                     dict(rows=3, say="C L is physically delivered at Cushing, Oklahoma, a big storage hub. Micro W T I "
                                      "is cash settled, to C L's final settlement price."),
                     dict(rows=4, say="Here's the unusual part. C L stops trading three business days before the twenty "
                                      "fifth calendar day of the month before the contract month. Four business days if "
                                      "the twenty fifth isn't a business day."),
                     dict(rows=4, say="So the February contract stops trading in January. Micro W T I stops one business "
                                      "day before that."),
                     dict(rows=5, say="Both trade Sunday to Friday, six p.m. to five p.m. Eastern, with a one hour daily "
                                      "break. Check C M E's calendar for exact dates."),
                 ]),
            dict(id="example", chapter="Worked example", kind="flow", fixed=True,
                 heading="A $1.50 oil move (example)",
                 nodes=[("Move", "+$1.50 a barrel"), ("Ticks", "$1.50 / $0.01 = 150"), ("CL", "150 x $10 = $1,500"),
                        ("MCL", "150 x $1 = $150"), ("Same idea", "Losses too")],
                 segs=[
                     dict(upto=0, say="Let's put numbers on an oil move. Example numbers only. Crude rises one dollar "
                                      "fifty a barrel."),
                     dict(upto=1, say="One dollar fifty divided by the one cent tick is one hundred and fifty ticks."),
                     dict(upto=2, say="On C L, one hundred and fifty ticks times ten dollars is one thousand five hundred "
                                      "dollars."),
                     dict(upto=3, say="On micro W T I, it's one hundred and fifty dollars."),
                     dict(upto=4, say="Oil can move a dollar fifty on a single report or headline. So the same loss can "
                                      "arrive in minutes. Plan the stop first."),
                 ]),
            dict(id="drivers", chapter="What moves oil", kind="cards", heading="What tends to move oil", segs=[
                dict(say="Oil is a supply and demand story, with a few main characters.", show=None),
                dict(say="Supply: how much the big producers pump, including the O PEC Plus group and US producers.",
                     show="Supply: OPEC+, US production"),
                dict(say="Demand: the world economy, travel and industry. A slowdown usually means less oil is needed.",
                     show="Demand: the economy, travel, industry"),
                dict(say="Seasons: the US summer driving season runs roughly May to September, when refineries run "
                         "hardest. Heating oil and diesel demand peaks in fall and winter.",
                     show="Seasons: summer driving, winter heating"),
                dict(say="Inventories: how much oil is sitting in storage. And shocks: wars, sanctions and outages. "
                         "These are tendencies, not rules.", show="Inventories and shocks"),
            ]),
            dict(id="opec", chapter="What OPEC is", kind="cards", fixed=True, heading="OPEC (as of Dec 2026)",
                 segs=[
                     dict(say="O PEC is the Organization of the Petroleum Exporting Countries. It was founded in "
                              "Baghdad in September nineteen sixty.", show="Founded in Baghdad, September 1960"),
                     dict(say="The five founders were Iran, Iraq, Kuwait, Saudi Arabia and Venezuela.",
                          show="Founders: Iran, Iraq, Kuwait, Saudi Arabia, Venezuela"),
                     dict(say="Today O PEC has twelve member countries. Angola left at the start of twenty twenty four, "
                              "so older videos that say thirteen are out of date.", show="12 members now (Angola left 2024)"),
                     dict(say="The members are Algeria, Congo, Equatorial Guinea, Gabon, Iran, Iraq, Kuwait, Libya, "
                              "Nigeria, Saudi Arabia, the United Arab Emirates and Venezuela.",
                          show="Incl. Saudi Arabia, Iraq, UAE, Kuwait, Iran"),
                     dict(say="Membership can change, so check O PEC's own member page.", show="Check OPEC's member page"),
                 ]),
            dict(id="opecplus", chapter="OPEC+ and decisions", kind="cards", fixed=True,
                 heading="OPEC+ and how it decides", segs=[
                     dict(say="O PEC Plus is O PEC plus a group of other producers, including Russia, Kazakhstan, "
                              "Mexico and Oman, who signed the Declaration of Cooperation on December tenth, twenty "
                              "sixteen.", show="OPEC + non-OPEC producers (since Dec 10, 2016)"),
                     dict(say="O PEC describes it as its members plus ten non-O PEC countries. That's about twenty two "
                              "countries in all.", show="About 22 countries in all"),
                     dict(say="Big decisions are made at the O PEC and non-O PEC Ministerial Meeting. A monitoring "
                              "committee reviews the market every two months, and can call extra meetings.",
                          show="Ministerial meetings; reviews every 2 months"),
                     dict(say="The latest, the forty second meeting, was held by video on November twenty ninth, twenty "
                              "twenty six. It set the next one for June sixth, twenty twenty seven.",
                          show="42nd: Nov 29, 2026. Next: June 6, 2027"),
                     dict(say="A smaller group of eight countries also meets on its own voluntary output changes. O PEC "
                              "Plus can change targets at any meeting, so check O PEC's press releases.",
                          show="Targets can change: check OPEC's releases"),
                 ]),
            dict(id="inventories", chapter="Oil inventories", kind="cards", heading="Oil inventories", segs=[
                dict(say="An inventory is simply oil in storage: in tanks, terminals and pipelines, waiting to be used "
                         "or refined.", show="INVENTORY: oil sitting in storage"),
                dict(say="When stocks rise from one week to the next, that's called a build. When they fall, that's a "
                         "draw.", show="Rise = BUILD. Fall = DRAW."),
                dict(say="A bigger than expected build can hint that supply is running ahead of demand. A bigger than "
                         "expected draw can hint the opposite.", show="Builds and draws hint at the balance"),
                dict(say="Traders also watch Cushing, Oklahoma, the delivery point for the standard W T I contract. Very "
                         "full or very empty tanks there can matter a lot.", show="Cushing: the WTI delivery hub"),
                dict(say="And they watch refined products, like gasoline and distillates, not just crude.",
                     show="Gasoline and distillates matter too"),
            ]),
            dict(id="reports", chapter="API vs EIA", kind="compare", fixed=True,
                 heading="The two weekly oil reports",
                 cols=["", "API bulletin", "EIA report (WPSR)"],
                 rows=[["Who", "Industry trade group", "US government agency"],
                       ["Usual time (ET)", "Tuesday about 4:30 pm", "Wednesday 10:30 am"],
                       ["Holiday weeks", "Wednesday", "Often Thursday 12:00 pm"],
                       ["Access", "Paid subscription", "Free and public"],
                       ["Covers", "Crude, products, refineries", "Stocks, refining, output, trade"]],
                 segs=[
                     dict(rows=0, say="There are two weekly oil inventory reports in the US. Here's how they compare, as "
                                      "of December twenty twenty six."),
                     dict(rows=1, say="The A P I, the American Petroleum Institute, is an industry trade group. The E I "
                                      "A, the Energy Information Administration, is part of the US government."),
                     dict(rows=2, say="The A P I's numbers usually come out Tuesday afternoon, at about four thirty "
                                      "Eastern. The official E I A report follows on Wednesday at ten thirty a.m."),
                     dict(rows=3, say="In holiday weeks they move. If Monday is a federal holiday, the A P I shifts to Wednesday, and the E I A report "
                                      "usually moves to Thursday at noon. Check the E I A's schedule."),
                     dict(rows=4, say="The A P I data is paid for. The E I A report is free for everyone."),
                     dict(rows=5, say="Both are estimates covering roughly ninety percent of the industry, so they don't "
                                      "always agree. From January thirteenth, twenty twenty seven, the E I A releases only "
                                      "its modernized tables. The name, day and time stay the same."),
                 ]),
            dict(id="surprise", chapter="Expectations matter", kind="flow", fixed=True,
                 heading="Inventory surprise (example)",
                 nodes=[("Expected", "Draw of 2.0M bbl"), ("Actual", "Build of 1.0M bbl"),
                        ("Surprise", "3.0M bbl more"), ("Tendency", "Pressure on price"), ("But", "Details can flip it")],
                 segs=[
                     dict(upto=0, say="Markets react to surprises, not just to the numbers. Example numbers only. Say "
                                      "analysts expected crude stocks to fall by two million barrels."),
                     dict(upto=1, say="Instead, the report shows a build of one million barrels."),
                     dict(upto=2, say="That's three million barrels more oil in storage than people expected."),
                     dict(upto=3, say="More oil than expected has tended to put pressure on the price, because it hints "
                                      "that supply is running ahead of demand."),
                     dict(upto=4, say="But traders read the details too: gasoline, distillates, Cushing and refinery use. "
                                      "Those can point the other way, and the first move often reverses."),
                 ]),
            dict(id="reportday", chapter="Report day on a chart", kind="pattern", path=_REPORT, noise=0.008, fixed=True,
                 heading="REPORT DAY (EXAMPLE)",
                 marks=[dict(kind="zone", y0=0.39, y1=0.48, x0=0, x1=14.4, label="QUIET BEFORE THE REPORT",
                             color="muted", phase=1),
                        dict(kind="arrow", at=15, where="high", text="10:30 AM ET: EIA REPORT", dx=4, dy=0.1,
                             color="accent", phase=2),
                        dict(kind="text", x=21, y=0.48, text="THE FIRST MOVE CAN FADE", color="text", phase=3)],
                 segs=[
                     dict(upto=14, phase=1,
                          say="Here's what a report morning can look like, on an illustrative chart with made-up data. "
                              "Before the release, price often goes quiet, as traders wait."),
                     dict(upto=16, phase=1,
                          say="Then the numbers come out, and one candle can cover a big distance in seconds."),
                     dict(upto=16, phase=2,
                          say="That candle is the ten thirty E I A release. Spreads can widen and stop orders can fill "
                              "at worse prices than planned. That's called slippage."),
                     dict(upto=27, phase=3,
                          say="And afterwards, the first move can partly fade as traders digest the details. Many "
                              "beginners are better off flat into the report, and deciding afterwards."),
                 ]),
            dict(id="negative", chapter="Negative oil, 2020", kind="cards", fixed=True,
                 heading="April 20, 2020: negative oil", segs=[
                     dict(say="Now a true story that every oil trader should know. On April twentieth, twenty twenty, "
                              "the May W T I contract was one day from expiry.", show="May 2020 WTI, one day before expiry"),
                     dict(say="It opened at seventeen dollars seventy three, and settled at minus thirty seven dollars "
                              "sixty three a barrel. The first negative price since W T I futures began in nineteen "
                              "eighty three.", show="Opened $17.73, SETTLED -$37.63"),
                     dict(say="During the day it traded as low as about minus forty dollars thirty two. That was the "
                              "low, not the settlement, so don't mix the two up.", show="Intraday low about -$40.32"),
                     dict(say="Why? Demand had collapsed in the pandemic, storage at Cushing was filling up, about "
                              "seventy six percent full, and holders who couldn't take delivery had to get out.",
                          show="Demand collapse, Cushing ~76% full, forced exits"),
                     dict(say="The lesson: physical delivery is real. Know your contract's dates, and never hold into "
                              "expiry by accident. We'll go deeper in the Contango, Backwardation and Roll Yield lesson "
                              "of this series.", show="Delivery is real: know your dates"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes with oil", segs=[
                dict(say="Here are the oil mistakes we see most.", show=None),
                dict(say="Forgetting that C L expires in the month before its name. The February contract stops in "
                         "January.", show="Missing CL's early expiry"),
                dict(say="Holding a big position into the E I A release without a plan for slippage.",
                     show="Holding through the report without a plan"),
                dict(say="Reading only the headline crude number and ignoring the expectations and the details.",
                     show="Reading only the headline number"),
                dict(say="Trading O PEC Plus rumours. Decisions come from official meetings, so wait for the press "
                         "release.", show="Trading OPEC+ rumours"),
                dict(say="And trading full size crude when the micro, or no trade, fits the account.",
                     show="Trading too big"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="When does the EIA's weekly oil report usually come out?",
                          options=["Tuesday 4:30 pm ET", "Wednesday 10:30 am ET", "Friday 3:30 pm ET"], answer=1,
                          tag="THE EIA REPORT"),
                     dict(text="Crude rises $1.50 a barrel. One CL contract gains...",
                          options=["$150", "$1,500", "$15,000"], answer=1, tag="CL TICKS"),
                     dict(text="How many member countries does OPEC have (Dec 2026)?",
                          options=["12", "13", "22"], answer=0, tag="OPEC"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. When does the E I A's weekly oil report usually come out? A, "
                             "Tuesday at four thirty p.m. Eastern. B, Wednesday at ten thirty a.m. Eastern. Or C, Friday "
                             "at three thirty p.m.",
                          "The answer is B, Wednesday at ten thirty a.m. Eastern.",
                          "Tuesday afternoon is the A P I. Holiday weeks can move the E I A report, usually to Thursday.") +
                       _q(1, "Question two. Crude rises one dollar fifty a barrel. What does one C L contract gain? A, one "
                             "hundred and fifty dollars. B, one thousand five hundred dollars. Or C, fifteen thousand "
                             "dollars.",
                          "The answer is B, one thousand five hundred dollars.",
                          "One fifty is one hundred and fifty ticks, at ten dollars each on C L.") +
                       _q(2, "Question three. How many member countries does O PEC have, as of December twenty twenty "
                             "six? A, twelve. B, thirteen. Or C, twenty two.",
                          "The answer is A, twelve.",
                          "Angola left in twenty twenty four. About twenty two is the rough size of the wider O PEC Plus "
                          "group.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="C L is one thousand barrels at ten dollars a tick, physically delivered. Micro W T I is one "
                         "hundred barrels, cash settled.", show="CL $10 a tick; MCL $1, cash settled"),
                dict(say="C L stops trading in the month before its contract month.", show="CL expires a month early"),
                dict(say="O PEC has twelve members. O PEC Plus adds ten more producers and can change targets at any "
                         "meeting.", show="OPEC: 12. OPEC+: about 22"),
                dict(say="The A P I reports Tuesday evening, the E I A Wednesday at ten thirty. Surprises against "
                         "expectations move prices.", show="API Tue, EIA Wed 10:30 am ET"),
                dict(say="Negative oil in twenty twenty showed that delivery is real. Know your dates.",
                     show="2020: delivery is real"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next commodities lesson, we look at oil's jumpier neighbour: Natural Gas: Weather, "
                         "Storage and Volatility.", show="Next: Natural Gas"),
                dict(say="Every lesson in this series is in the Commodities Trading playlist, in order.",
                     show="Playlist: Commodities Trading"),
                dict(say="Thanks for watching, and see you in commodities lesson six.", show="See you in lesson 6"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-121  (topic 560)
    "a121_natural_gas_weather_storage": dict(
        code="A-121", track="A", series=SERIES, topics=[560], playlist=COMMODITIES,
        title="Natural Gas: Weather, Storage and Volatility",
        titles=["Natural Gas Trading Explained: Weather, Storage Reports and Volatility (Commodities Lesson 6)",
                "What Moves Natural Gas Prices? Winter, Summer, the EIA Storage Report and Risk, for Beginners",
                "Natural Gas Futures (NG vs QG), Henry Hub and the Weekly Storage Report, Explained Simply"],
        thumb=("NATURAL GAS", "WEATHER &", "STORAGE"), thumb_tag="COMMODITIES LESSON 6",
        thumb_setup="chop_filter", panel_tag="COMMODITIES\nlesson 6",
        level="Commodities Trading - lesson 6", seo_setup=None,
        extra_tags=["natural gas trading for beginners", "what moves natural gas prices", "natural gas storage report",
                    "eia weekly natural gas storage report", "henry hub natural gas futures", "ng vs qg futures",
                    "natural gas volatility", "natural gas seasonality", "natural gas weather"],
        hashtags=["#naturalgas", "#commodities", "#futures", "#learntotrade"],
        summary=("Lesson 6 of the Commodities Trading series from the ShinobiMaster Trading Academy. Learn how Henry "
                 "Hub natural gas futures work (NG and E-mini QG), why gas has two demand peaks, how weather "
                 "forecasts and the storage cycle move prices, how to read the EIA's weekly storage report, and how "
                 "to size for natural gas volatility, with worked example numbers. All prices are illustrative. "
                 "Education, not financial advice."),
        objectives=["What natural gas is, and Henry Hub",
                    "Gas futures: NG and the E-mini QG",
                    "Winter and summer demand peaks",
                    "Weather forecasts and the storage cycle",
                    "Reading the EIA weekly storage report",
                    "Sizing for volatility, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[_NG_RULE, _QG_RULE, _EIA_GAS_PEAKS,
                 ("EIA - Today in Energy: seasonal natural gas use", "https://www.eia.gov/todayinenergy/detail.php?id=64845"),
                 _EIA_NGS_SCHED, _EIA_NGS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_GAS, noise=0.014,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="A cold snap that hasn't even arrived yet. A weather forecast that changes overnight. A "
                              "weekly number about gas in underground storage."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Those are the things that can send natural gas prices flying, and natural gas is known "
                              "as one of the jumpiest markets traders deal with."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the commodities series. Today: Natural Gas, weather, storage and "
                              "volatility."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what natural gas is, and why a place called Henry Hub matters.",
                     show="Natural gas and Henry Hub"),
                dict(say="Then the two main gas futures, and a tick value surprise.", show="NG and QG futures"),
                dict(say="Next, the two demand peaks in the year, and why weather forecasts move prices.",
                     show="Demand peaks and weather"),
                dict(say="Then the storage cycle, and how to read the E I A's weekly storage report.",
                     show="Storage and the weekly report"),
                dict(say="And finally, how to size for volatility, the common mistakes, and a quiz.",
                     show="Sizing for volatility, mistakes, quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This is education, not financial advice. No forecasts and no signals.",
                     show="Education, not financial advice"),
                dict(say="All prices and storage numbers here are illustrative examples, not today's figures.",
                     show="Prices and numbers are illustrative"),
                dict(say="Natural gas can move a long way in a short time, and gas futures use leverage. Losses can be "
                         "large and fast.", show="Big, fast moves + leverage"),
                dict(say="Specs and report schedules change, so check C M E Group and the E I A directly.",
                     show="Check CME and the EIA"),
                dict(say="And you won't get tips or trade signals here, just the knowledge to judge the risk for "
                         "yourself.", show="No signals: understanding first"),
            ]),
            dict(id="what", chapter="What natural gas is", kind="cards", heading="What natural gas is", segs=[
                dict(say="Natural gas is a fuel pumped from underground, much of it alongside oil. It moves mostly "
                         "through pipelines.", show="A fuel from underground, moved by pipeline"),
                dict(say="It heats homes and offices, it fuels power stations that make electricity, and it's used in "
                         "industry.", show="Heating, electricity, industry"),
                dict(say="It's priced per M M B t u, one million British thermal units. That's a unit of energy, the "
                         "heat the gas gives off when burned.", show="Priced per MMBtu: a unit of energy"),
                dict(say="The main US price is set at Henry Hub, a pipeline meeting point in Louisiana. It's the "
                         "delivery point for C M E's big gas contract.", show="HENRY HUB, Louisiana: the US benchmark"),
                dict(say="Because gas is hard to store and ship compared with oil, regional prices around the world "
                         "can be very different.", show="Hard to store and ship: regional prices"),
            ]),
            dict(id="contracts", chapter="Natural gas futures", kind="compare", fixed=True,
                 heading="Gas futures at NYMEX (as of Dec 2026)",
                 cols=["", "Henry Hub (NG)", "E-mini (QG)"],
                 rows=[["Size", "10,000 MMBtu", "2,500 MMBtu"],
                       ["Tick", "$0.001 = $10.00", "$0.005 = $12.50"],
                       ["Settles", "Physical, Henry Hub", "Cash, to NG's final price"],
                       ["Last trade", "3rd-last business day, prior month", "Business day before NG's"],
                       ["Hours (ET)", "Sun-Fri 6 pm - 5 pm", "Same, 1-hour daily break"]],
                 segs=[
                     dict(rows=0, say="Here are the two main gas futures at NYMEX, part of C M E Group, as of December "
                                      "twenty twenty six."),
                     dict(rows=1, say="The standard contract, N G, is ten thousand M M B t u. The E-mini, Q G, is two "
                                      "thousand five hundred, a quarter of the size."),
                     dict(rows=2, say="N G moves in steps of a tenth of a cent, worth ten dollars. Q G moves in half cent "
                                      "steps, worth twelve dollars fifty. So one Q G tick is worth more than one N G "
                                      "tick."),
                     dict(rows=3, say="N G is physically delivered at Henry Hub. Q G is cash settled, to N G's final "
                                      "settlement price."),
                     dict(rows=4, say="N G stops trading on the third-last business day of the month before the "
                                      "contract month. Q G stops one business day earlier."),
                     dict(rows=5, say="Both trade Sunday to Friday, six p.m. to five p.m. Eastern, with a one hour daily "
                                      "break. Check C M E's calendar for exact dates."),
                 ]),
            dict(id="example", chapter="Worked example", kind="flow", fixed=True,
                 heading="A 10-cent gas move (example)",
                 nodes=[("Move", "+$0.10 per MMBtu"), ("NG ticks", "$0.10 / $0.001 = 100"), ("NG", "100 x $10 = $1,000"),
                        ("QG ticks", "$0.10 / $0.005 = 20"), ("QG", "20 x $12.50 = $250")],
                 segs=[
                     dict(upto=0, say="Let's do the maths. Example numbers only. Natural gas rises ten cents per M M B t "
                                      "u."),
                     dict(upto=1, say="On N G, ten cents divided by a tenth of a cent is one hundred ticks."),
                     dict(upto=2, say="One hundred ticks times ten dollars is one thousand dollars per contract."),
                     dict(upto=3, say="On Q G, the tick is half a cent, so the same ten cents is only twenty ticks."),
                     dict(upto=4, say="Twenty ticks times twelve dollars fifty is two hundred and fifty dollars. That's a "
                                      "quarter of N G, which matches its quarter size. Fewer ticks, but bigger ones."),
                 ]),
            dict(id="peaks", chapter="Two demand peaks", kind="compare", fixed=True,
                 heading="Two demand peaks a year (EIA)",
                 cols=["Season", "What drives gas use", "Size"],
                 rows=[["Winter (often Jan/Feb)", "Heating homes and offices", "The biggest peak"],
                       ["Spring", "Mild weather", "Shoulder season: lower use"],
                       ["Summer (often Jul/Aug)", "Power for air conditioning", "A smaller second peak"],
                       ["Fall", "Mild weather", "Shoulder season: lower use"]],
                 segs=[
                     dict(rows=0, say="Natural gas use follows the seasons. The E I A describes two peaks each year."),
                     dict(rows=1, say="Winter is the big one, usually January and February, when homes and offices need "
                                      "heating."),
                     dict(rows=2, say="Spring is a shoulder season. Mild weather means less heating and less cooling."),
                     dict(rows=3, say="Summer brings a smaller second peak, usually July and August, when power stations "
                                      "burn gas to run air conditioners."),
                     dict(rows=4, say="Then fall is another shoulder season. According to the E I A, home and business "
                                      "gas use roughly triples from summer to winter. Seasonality is a tendency, not a "
                                      "guarantee."),
                 ]),
            dict(id="weather", chapter="Why weather matters", kind="cards", heading="Why weather forecasts matter",
                 segs=[
                     dict(say="Because heating and cooling drive so much demand, the weather is the biggest everyday "
                              "story in natural gas.", show="Weather drives demand"),
                     dict(say="And markets look ahead. Prices often react to forecasts of colder or warmer than normal "
                              "weather, days or weeks before it arrives.", show="Prices react to FORECASTS, ahead of time"),
                     dict(say="When a forecast changes, say a cold spell gets cancelled, the price can reverse just as "
                              "fast.", show="Forecast changes can reverse moves"),
                     dict(say="Supply can't jump quickly to meet a sudden cold snap, so the price does the adjusting. "
                              "That's one reason gas is so volatile.", show="Supply is slow, so price adjusts"),
                     dict(say="Traders watch forecasts for the next week or two, especially for big, cold cities where "
                              "lots of homes heat with gas.", show="Watch the 1-2 week outlook"),
                     dict(say="Storms and outages can also affect supply and demand. These are tendencies, and every "
                              "season is different.", show="Storms and outages: every season differs"),
                 ]),
            dict(id="volchart", chapter="Gas on a chart", kind="pattern", path=_GAS, noise=0.02, fixed=True,
                 heading="NATURAL GAS SWINGS (EXAMPLE)",
                 marks=[dict(kind="arrow", at=8, where="high", text="COLD FORECAST", dx=6, dy=0.0, color="up", phase=2),
                        dict(kind="point", at=16, where="low", label="MILD FORECAST", phase=3),
                        dict(kind="arrow", at=25, where="high", text="STORAGE SURPRISE", dx=4, dy=0.08, color="accent",
                             phase=4)],
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's an illustrative chart with made-up data, to show the kind of swings gas can make."),
                     dict(upto=12, phase=2,
                          say="In this example, a colder forecast lifts the price sharply, then the move fades as the "
                              "forecast eases."),
                     dict(upto=20, phase=3,
                          say="A milder forecast then pushes it down to a new low. Same market, a few days apart, "
                              "pulled both ways by the weather."),
                     dict(upto=32, phase=4,
                          say="And later, a storage number that surprises the market sends it up again, before it "
                              "settles back. Big moves in both directions are normal in gas. Plan for them."),
                 ]),
            dict(id="storage", chapter="The storage cycle", kind="cards", heading="The storage cycle", segs=[
                dict(say="Gas demand swings with the seasons, but production runs fairly steadily. Storage fills the "
                         "gap.", show="Storage bridges steady supply and swingy demand"),
                dict(say="In the warm months, extra gas is pumped into underground storage, like old gas fields and salt "
                         "caverns. That's called injection.", show="Warm months: INJECTION (storage builds)"),
                dict(say="In the cold months, gas is pulled back out to meet heating demand. That's called withdrawal.",
                     show="Cold months: WITHDRAWAL (storage draws)"),
                dict(say="Traders watch whether storage is high or low for the time of year. Low storage going into "
                         "winter can make the market nervous.", show="High or low for the time of year?"),
                dict(say="Storage also has physical limits. It can only hold so much, and in a deep freeze gas can "
                         "only be pulled out so fast. Near those limits, prices can get very jumpy.",
                     show="Storage has limits: near them, prices jump"),
                dict(say="And that's exactly what the weekly storage report measures.", show="Measured every week"),
            ]),
            dict(id="report", chapter="The storage report", kind="compare", fixed=True,
                 heading="EIA gas storage report (Dec 2026)",
                 cols=["", "What to know"],
                 rows=[["Usual release", "Thursday 10:30 am ET"],
                       ["Covers", "The week ending the previous Friday"],
                       ["Measures", "Working gas in underground storage"],
                       ["Unit", "Bcf: billion cubic feet"],
                       ["Compared with", "Last year and the 5-year average"],
                       ["Holiday weeks", "Moves, e.g. Wed Nov 25, 2026, noon"]],
                 segs=[
                     dict(rows=0, say="The E I A's Weekly Natural Gas Storage Report is the big scheduled number in this "
                                      "market."),
                     dict(rows=1, say="It usually comes out on Thursday at ten thirty a.m. Eastern."),
                     dict(rows=2, say="It covers the week that ended the previous Friday, so it's already a few days "
                                      "old."),
                     dict(rows=3, say="It measures working gas in underground storage in the lower forty eight states, "
                                      "with a breakdown by region."),
                     dict(rows=4, say="The unit is B c f, billions of cubic feet of gas."),
                     dict(rows=5, say="And it compares storage with the same week last year, and with the five year "
                                      "average, so you can see whether storage is high or low for the season."),
                     dict(rows=6, say="Holidays move it. Thanksgiving week twenty twenty six, it came out on Wednesday, "
                                      "November twenty fifth, at noon. Check the E I A's schedule."),
                 ]),
            dict(id="surprise", chapter="Reading a surprise", kind="flow", fixed=True,
                 heading="Storage surprise (example)",
                 nodes=[("Expected", "+80 Bcf injection"), ("Actual", "+60 Bcf injection"), ("Gap", "20 Bcf less"),
                        ("Tendency", "Supportive"), ("But", "Weather can win")],
                 segs=[
                     dict(upto=0, say="Like oil, gas reacts to surprises against expectations. Example numbers only. "
                                      "Say analysts expected an injection of eighty B c f this week."),
                     dict(upto=1, say="The report shows an injection of only sixty."),
                     dict(upto=2, say="That's twenty B c f less gas added to storage than expected."),
                     dict(upto=3, say="Less gas than expected has tended to support the price, because supply looks a "
                                      "little tighter."),
                     dict(upto=4, say="But the weather forecast can matter more than the report. A warm forecast can "
                                      "wipe out the move within minutes. Many beginners are better off flat into the "
                                      "release."),
                 ]),
            dict(id="fiveyear", chapter="Versus the 5-year average", kind="cards", fixed=True,
                 heading="Versus the five-year average", segs=[
                     dict(say="The weekly change is one part. The level of storage compared with normal is the other.",
                          show="The change, and the level"),
                     dict(say="Example numbers only. Say storage is three thousand B c f, and the five year average for "
                              "that week is three thousand two hundred.", show="Example: 3,000 vs 3,200 Bcf"),
                     dict(say="That's two hundred B c f below average, or six and a quarter percent below.",
                          show="200 Bcf below = 6.25% below average"),
                     dict(say="Storage below average heading into winter tends to make prices more sensitive to cold "
                              "forecasts. Above average tends to calm things down.",
                          show="Below average: more sensitive to cold"),
                     dict(say="Tendencies, not rules. Don't quote last week's figure as today's. Always check the E I A's "
                              "latest report.", show="Always check the latest EIA report"),
                 ]),
            dict(id="sizing", chapter="Sizing for volatility", kind="flow", fixed=True,
                 heading="Sizing on QG vs NG (example)",
                 nodes=[("Stop", "15 cents away"), ("QG", "30 ticks x $12.50"), ("QG risk", "= $375"),
                        ("NG risk", "150 x $10 = $1,500"), ("Limit $400", "1 QG, or no trade")],
                 segs=[
                     dict(upto=0, say="Volatile markets need wider stops, so size matters even more. Example numbers "
                                      "only. Say your chart needs a stop fifteen cents away."),
                     dict(upto=1, say="On Q G, fifteen cents divided by the half cent tick is thirty ticks, at twelve "
                                      "dollars fifty each."),
                     dict(upto=2, say="That's three hundred and seventy five dollars of planned risk on one contract."),
                     dict(upto=3, say="On N G, the same stop is one hundred and fifty ticks at ten dollars: one thousand "
                                      "five hundred dollars."),
                     dict(upto=4, say="If your limit is four hundred dollars a trade, one Q G fits and N G doesn't. And "
                                      "if the stop must be wider still, the right size is no trade. Margins are set by "
                                      "the exchange and your broker, so check your broker."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes with gas",
                 segs=[
                     dict(say="Here are the natural gas mistakes we see most.", show=None),
                     dict(say="Assuming the smaller contract has the smaller tick. Q G's tick is worth more than N G's.",
                          show="Assuming QG has a smaller tick"),
                     dict(say="Using tight stops in a market that swings this much. You'll get stopped out by normal "
                              "noise.", show="Stops too tight for gas"),
                     dict(say="Trading the Thursday storage report without a plan for slippage.",
                          show="Holding through the report blind"),
                     dict(say="Ignoring the weather forecast, or treating seasonality as a certainty. It's a tendency, "
                              "not a guarantee.", show="Treating seasonality as certain"),
                     dict(say="And forgetting that N G expires in the month before its name, and is physically "
                              "delivered.", show="Forgetting NG's early expiry"),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="When does the EIA weekly gas storage report usually come out?",
                          options=["Wednesday 10:30 am ET", "Thursday 10:30 am ET", "Friday 3:30 pm ET"], answer=1,
                          tag="THE STORAGE REPORT"),
                     dict(text="Which has the bigger tick value?",
                          options=["NG ($0.001 tick)", "QG ($0.005 tick)", "They're the same"], answer=1,
                          tag="NG VS QG"),
                     dict(text="When is natural gas demand usually highest?",
                          options=["Winter", "Spring", "Fall"], answer=0, tag="DEMAND PEAKS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. When does the E I A's weekly natural gas storage report usually "
                             "come out? A, Wednesday at ten thirty. B, Thursday at ten thirty. Or C, Friday at three "
                             "thirty.",
                          "The answer is B, Thursday at ten thirty a.m. Eastern.",
                          "Wednesday at ten thirty is the oil report. Holidays can move both.") +
                       _q(1, "Question two. Which contract has the bigger tick value? A, N G, with its tenth of a cent "
                             "tick. B, Q G, with its half cent tick. Or C, they're the same.",
                          "The answer is B, Q G.",
                          "Q G's tick is worth twelve dollars fifty, and N G's is worth ten dollars, even though Q G is "
                          "a quarter of the size.") +
                       _q(2, "Question three. When is natural gas demand usually highest? A, winter. B, spring. Or C, "
                             "fall.",
                          "The answer is A, winter.",
                          "Heating makes winter the biggest peak. Summer has a smaller peak from air conditioning.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="N G is ten thousand M M B t u at ten dollars a tick, delivered at Henry Hub. Q G is a quarter "
                         "of the size, cash settled, at twelve dollars fifty a tick.", show="NG $10 a tick; QG $12.50, cash"),
                dict(say="Gas has two demand peaks: a big one in winter, a smaller one in summer.",
                     show="Winter peak, smaller summer peak"),
                dict(say="Weather forecasts move prices ahead of the weather itself.", show="Forecasts move prices"),
                dict(say="Storage builds in warm months and draws in cold ones. The E I A reports it Thursdays at ten "
                         "thirty.", show="Storage report: Thursday 10:30 am ET"),
                dict(say="Gas is volatile, so size from a wider stop, and accept that sometimes the answer is no "
                         "trade.", show="Size for volatility"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next commodities lesson, we head to the farm: Grains: Corn, Soybeans, Wheat and the "
                         "U S D A Reports.", show="Next: Grains and the USDA Reports"),
                dict(say="Every lesson in this series is in the Commodities Trading playlist, in order.",
                     show="Playlist: Commodities Trading"),
                dict(say="Thanks for watching, and see you in commodities lesson seven.", show="See you in lesson 7"),
            ]),
        ]),
}
