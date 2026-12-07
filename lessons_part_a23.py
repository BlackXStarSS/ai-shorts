"""lessons_part_a23.py - A-122 .. A-127 of the ShinobiMaster Trading Academy (commodities series, button-only).
Added Dec 6, 2026. Plan: artifacts/.metadata/lesson_kit/SERIES_PLAN.md. Every lesson has series="commodities".

A-122 Grains: Corn, Soybeans, Wheat and the USDA Reports     (topic 561)
A-123 Softs and Livestock: Coffee, Sugar, Cocoa, Cattle      (topic 562)
A-124 Contango, Backwardation and Roll Yield                 (topic 563)
A-125 The COT Report: Who Is Long and Who Is Short           (topic 564)
A-126 Commodity Seasonality and Weather                      (topic 565)
A-127 Building a Commodity Trading Plan (SERIES FINALE)      (topic 566)

Every price is an ILLUSTRATIVE example, never a real or current price. Every example number was checked in
Python on 2026-12-06. Real-world facts come only from artifacts/.metadata/lesson_kit/COMMODITIES_FACTS.md.
"""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

COMMODITIES = "Commodities Trading"
SERIES = "commodities"

# ---------------------------------------------------------------- sources (all from COMMODITIES_FACTS.md)
_ZC = ("CME Group - CBOT Corn rulebook (Ch. 10)", "https://www.cmegroup.com/rulebook/CBOT/I/10.pdf")
_ZS = ("CME Group - CBOT Soybean rulebook (Ch. 11)", "https://www.cmegroup.com/rulebook/CBOT/II/11/11.pdf")
_ZW = ("CME Group - CBOT Wheat rulebook (Ch. 14)", "https://www.cmegroup.com/rulebook/CBOT/II/14/14.pdf")
_WASDE = ("USDA - WASDE report", "https://www.usda.gov/oce/commodity/wasde")
_CROP = ("USDA - Crop Progress reports", "https://www.usda.gov/about-usda/news/blog/april-brings-forth-crop-progress-reports")
_NASS = ("USDA NASS - 2026 report schedule", "https://www.nass.usda.gov/Publications/2026-NASS-PFEI-Schedule.pdf")
_KC = ("ICE - Coffee C futures spec", "https://www.ice.com/api/productguide/spec/15/pdf")
_SB = ("ICE - Sugar No. 11 futures spec", "https://www.ice.com/api/productguide/spec/23/pdf")
_CC = ("ICE - Cocoa futures spec", "https://www.ice.com/api/productguide/spec/7/pdf")
_LE = ("CME Group - Live Cattle rulebook (Ch. 101)", "https://www.cmegroup.com/rulebook/CME/II/100/101/101.pdf")
_HE = ("CME Group - Lean Hog rulebook (Ch. 152)",
       "https://www.cmegroup.com/content/dam/cmegroup/rulebook/CME/II/150/152/152.pdf")
_EXPIRY = ("CME Group - Futures expiration and settlement",
           "https://www.cmegroup.com/education/courses/introduction-to-futures/get-to-know-futures-expiration-and-settlement")
_ROLL = ("CME Group - Futures expiration and contract roll",
         "https://www.cmegroup.com/education/courses/introduction-to-futures/understanding-futures-expiration-contract-roll")
_CONTANGO = ("CME Group - What is contango and backwardation",
             "https://www.cmegroup.com/education/courses/introduction-to-ferrous-metals/what-is-contango-and-backwardation")
_CFTC_ETF = ("CFTC - Futures-based ETFs and roll costs",
             "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/BitcoinFuturesETF.html")
_FINRA = ("FINRA - Futures and commodities",
          "https://www.finra.org/investors/investing/investment-products/futures-and-commodities")
_BERK = ("CFTC - Commissioner Berkovitz on the May 2020 WTI contract",
         "https://www.cftc.gov/PressRoom/SpeechesTestimony/berkovitzstatement050720")
_CFTC_INT = ("CFTC - Interim staff report on April 20, 2020", "https://www.cftc.gov/PressRoom/PressReleases/8315-20")
_EIA_NEG = ("EIA - Today in Energy: negative WTI futures", "https://www.eia.gov/todayinenergy/detail.php?id=43495")
_COT_SCHED = ("CFTC - COT release schedule",
              "https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm")
_COT_ABOUT = ("CFTC - About the COT reports",
              "https://www.cftc.gov/MarketReports/CommitmentsofTraders/AbouttheCOTReports/index.htm")
_COT_NOTES = ("CFTC - COT explanatory notes",
              "https://www.cftc.gov/MarketReports/CommitmentsofTraders/ExplanatoryNotes/index.htm")
_COT_DIS = ("CFTC - Disaggregated COT explanatory notes",
            "https://www.cftc.gov/MarketReports/CommitmentsofTraders/DisaggregatedExplanatoryNotes/index.htm")
_COT_TFF = ("CFTC - Traders in Financial Futures notes",
            "https://www.cftc.gov/sites/default/files/idc/groups/public/@commitmentsoftraders/documents/file/tfmexplanatorynotes.pdf")
_EIA_GAS1 = ("EIA - Natural gas: two seasonal peaks", "https://www.eia.gov/todayinenergy/detail.php?id=42815")
_EIA_GAS2 = ("EIA - Today in Energy: natural gas use by season", "https://www.eia.gov/todayinenergy/detail.php?id=64845")
_EIA_PROD = ("EIA - Petroleum products supply and demand", "https://www.eia.gov/finance/markets/products/balance.php")
_EIA_SUMMER = ("EIA - Summer gasoline outlook",
               "https://www.eia.gov/outlooks/steo/report/perspectives/2024/05-summergasoline/article.php")
_EIA_NGS = ("EIA - Natural gas storage report schedule", "https://ir.eia.gov/ngs/schedule.html")
_EIA_WPSR = ("EIA - Weekly Petroleum Status Report schedule", "https://www.eia.gov/petroleum/supply/weekly/schedule.php")
_MCL = ("CME Group - Micro WTI rulebook (Ch. 309)", "https://www.cmegroup.com/rulebook/NYMEX/3/309.pdf")
_OPEC = ("OPEC - 42nd ONOMM press release", "https://opec.org/pr-detail/628-29-november-2026.html")

# ---------------------------------------------------------------- example chart paths (y = chart level 0..1)
_UPTREND = [[0, 0.22], [4, 0.34], [7, 0.27], [11, 0.44], [14, 0.37], [18, 0.55], [21, 0.48], [25, 0.66],
            [28, 0.60], [31, 0.72]]
_DOWNTREND = [[0, 0.74], [4, 0.62], [7, 0.68], [11, 0.52], [14, 0.58], [18, 0.42], [21, 0.48], [25, 0.32],
              [28, 0.37], [31, 0.26]]
_RANGE = [[0, 0.40], [3, 0.52], [6, 0.44], [9, 0.56], [12, 0.46], [15, 0.55], [18, 0.47], [21, 0.58],
          [24, 0.50], [27, 0.53]]
# A quiet range, then a gap on report day (an example USDA surprise), then follow-through.
_REPORT_GAP = [[0, 0.40], [3, 0.47], [6, 0.41], [9, 0.48], [12, 0.42], [15, 0.47], [16, 0.62, "gap"],
               [19, 0.58], [22, 0.68], [25, 0.64], [28, 0.74]]
# Futures curves drawn as a line: x = contract month (near on the left, later on the right).
_CONTANGO_CURVE = [[0, 0.28], [5, 0.38], [10, 0.47], [15, 0.55], [20, 0.61], [23, 0.64]]
_BACKWARD_CURVE = [[0, 0.70], [5, 0.60], [10, 0.51], [15, 0.44], [20, 0.39], [23, 0.37]]
# Two years of an example storage cycle: builds in warm months, draws in cold months.
_STORAGE = [[0, 0.25], [7, 0.74], [12, 0.26], [19, 0.75], [24, 0.27]]
# An example long trade that hits its stop (losses are shown honestly).
_LOSS = [[0, 0.45], [4, 0.55], [7, 0.50], [10, 0.60], [13, 0.56], [15, 0.63], [18, 0.50], [21, 0.40], [23, 0.36],
         [25, 0.38]]


def _next(title, playlist_line=True):
    segs = [dict(say="In the next lesson of this series, we'll cover " + title + ".", show="Next: " + title[:54])]
    if playlist_line:
        segs.append(dict(say="Every lesson of this series is in the Commodities Trading playlist, in order.",
                         show="Playlist: Commodities Trading"))
    segs.append(dict(say="Thanks for watching, and see you in the next lesson.", show="See you in the next lesson"))
    return segs


LESSONS = {
    # ------------------------------------------------------------------ A-122  (topic 561)
    "a122_grains_usda_reports": dict(
        code="A-122", track="A", series=SERIES, topics=[561], playlist=COMMODITIES,
        title="Grains: Corn, Soybeans, Wheat and the USDA Reports",
        titles=["Grain Futures Explained: Corn, Soybeans, Wheat and the USDA Reports (Commodities Lesson 7)",
                "How Corn, Soybean and Wheat Futures Work: Contract Size, Ticks, Limits and WASDE",
                "Trading Grains for Beginners: CBOT Contracts and the USDA Reports That Move Them"],
        thumb=("GRAINS &", "USDA", "REPORTS"), thumb_tag="COMMODITIES LESSON 7",
        thumb_setup="impulse", panel_tag="COMMODITIES\nlesson 7",
        level="Commodities Trading - lesson 7", seo_setup=None,
        extra_tags=["corn futures explained", "soybean futures", "wheat futures", "wasde report",
                    "usda crop progress report", "grain futures for beginners", "cbot grains", "grain price limits",
                    "commodities trading"],
        hashtags=["#commodities", "#corn", "#futurestrading", "#learntotrade"],
        summary=("Lesson 7 of the Commodities Trading series from the ShinobiMaster Trading Academy. Learn how the "
                 "three big CBOT grain futures work (corn, soybeans and Chicago wheat): contract size, cents per "
                 "bushel, tick values, listed months, daily price limits, and the USDA reports that move them, "
                 "including WASDE and Crop Progress. All prices are illustrative. Education, not financial advice."),
        objectives=["What grains are and who uses them",
                    "Corn, soybean and wheat contract specs",
                    "Reading cents per bushel and tick values",
                    "Daily price limits and how they reset",
                    "WASDE, Crop Progress and the big USDA days",
                    "Report-day risk, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[_ZC, _ZS, _ZW, _WASDE, _CROP, _NASS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_UPTREND, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="The bread in your kitchen, the feed for farm animals, and a lot of the fuel in your car "
                              "all start in the same place: a field of grain."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Corn, soybeans and wheat are some of the oldest futures markets in the world. And a few "
                              "government reports can move them more than almost anything else."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the Commodities Trading series. Today: grains, how the contracts work, and "
                              "the U S D A reports every grain trader watches."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what grains are, and who actually uses these markets.",
                     show="What grains are, and who uses them"),
                dict(say="Then the three big contracts: corn, soybeans and wheat, and how their prices are quoted.",
                     show="Corn, soybean and wheat contracts"),
                dict(say="Next, tick values and a worked example, so you can turn a price move into money.",
                     show="Ticks, cents and a worked example"),
                dict(say="Then daily price limits, which grains have and many other markets don't.",
                     show="Daily price limits"),
                dict(say="And finally the U S D A reports, report-day risk, common mistakes, and a quiz.",
                     show="USDA reports, mistakes and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="A quick honest note. This lesson is education, not financial advice.",
                     show="Education, not financial advice"),
                dict(say="Every price you see is an illustrative example. It's not today's price, and it's not a "
                         "forecast.", show="Prices are illustrative, not today's prices"),
                dict(say="Futures use leverage, so a small move in the grain price can mean a large gain or loss. "
                         "Losses can be bigger than you expect.", show="Futures use leverage: losses can be large"),
                dict(say="Contract specs, hours and limits can change, so always check the exchange's contract page "
                         "and your broker.", show="Check CME Group and your broker"),
            ]),
            dict(id="what", chapter="What grains are", kind="cards", heading="What grains are", segs=[
                dict(say="Grains are crops grown for their seeds. In the futures world, the big three are corn, "
                         "soybeans and wheat.", show="The big three: corn, soybeans, wheat"),
                dict(say="Soybeans are technically an oilseed, not a grain, but traders group them together because "
                         "they grow in the same fields and react to the same weather.",
                     show="Soybeans: an oilseed, traded like a grain"),
                dict(say="Corn goes into animal feed, fuel ethanol and food. Soybeans are crushed into meal for feed "
                         "and oil for cooking and fuel.", show="Feed, fuel, food and cooking oil"),
                dict(say="Wheat is mostly for food: flour, bread and pasta. The Chicago contract is soft red winter "
                         "wheat, one of several kinds.", show="Wheat: mostly food (Chicago = SRW)"),
                dict(say="All three trade on the C B O T, the Chicago Board of Trade, which is part of C M E Group.",
                     show="Traded on CBOT, part of CME Group"),
            ]),
            dict(id="who", chapter="Who uses grain futures", kind="compare", heading="Who uses grain futures",
                 cols=["Who", "Why"],
                 rows=[["Farmers", "Lock in a selling price before harvest"],
                       ["Grain buyers", "Elevators and exporters manage price risk"],
                       ["Food and feed firms", "Lock in what they'll pay later"],
                       ["Speculators", "Try to profit from price moves"]],
                 segs=[
                     dict(rows=0, say="Who's on the other side of a grain trade? Here are the main groups."),
                     dict(rows=1, say="A farmer can sell futures in spring to lock in a price for a crop that won't be "
                                      "harvested until the fall. That's called hedging."),
                     dict(rows=2, say="Grain elevators and exporters buy and store grain, so they use futures to manage "
                                      "the price risk while they hold it."),
                     dict(rows=3, say="Food and feed companies do the opposite. They buy futures to lock in what they'll "
                                      "pay for grain they need later."),
                     dict(rows=4, say="And speculators, including retail traders, take the other side, hoping to profit "
                                      "from price moves. They add liquidity, and they carry the risk."),
                 ]),
            dict(id="specs", chapter="The three contracts", kind="compare", fixed=True,
                 heading="CBOT grain contracts (check CME)",
                 cols=["", "Corn (ZC)", "Soybeans (ZS)", "Wheat (ZW)"],
                 rows=[["Size", "5,000 bushels", "5,000 bushels", "5,000 bushels"],
                       ["Quoted in", "Cents per bushel", "Cents per bushel", "Cents per bushel"],
                       ["Min tick", "1/4 cent = $12.50", "1/4 cent = $12.50", "1/4 cent = $12.50"],
                       ["Months", "Mar May Jul Sep Dec", "Jan Mar May Jul Aug Sep Nov", "Mar May Jul Sep Dec"],
                       ["Settles", "Physical delivery", "Physical delivery", "Physical delivery"]],
                 segs=[
                     dict(rows=0, say="Here are the three contracts side by side, from the C B O T rulebooks. Specs can "
                                      "change, so check C M E's contract pages."),
                     dict(rows=1, say="Each one is five thousand bushels. A bushel is a volume measure, roughly a big "
                                      "bucket of grain."),
                     dict(rows=2, say="Prices are quoted in cents per bushel, not dollars. That trips up a lot of "
                                      "beginners."),
                     dict(rows=3, say="The smallest price step, the tick, is one quarter of a cent. On five thousand "
                                      "bushels, that's twelve dollars and fifty cents per contract."),
                     dict(rows=4, say="Corn and wheat list March, May, July, September and December. Soybeans add "
                                      "January, August and November, and skip December."),
                     dict(rows=5, say="All three are physically delivered, through shipping certificates. Most traders "
                                      "close or roll long before that, as we'll see."),
                 ]),
            dict(id="quotes", chapter="Reading a grain quote", kind="cards", fixed=True,
                 heading="Reading a grain quote (example)", segs=[
                     dict(say="Let's read a grain price. Illustrative example only: corn at 450 cents per bushel.",
                          show="Corn 450 = 450 cents = $4.50 a bushel"),
                     dict(say="Grain quotes often show quarter cents with an apostrophe. 450 apostrophe 2 means 450 and "
                              "two eighths, which is 450 and a quarter cents.",
                          show="450'2 = 450.25 cents (example)"),
                     dict(say="A one cent move is four ticks. Four times twelve dollars fifty is fifty dollars per "
                              "contract.", show="1 cent = 4 ticks = $50 per contract"),
                     dict(say="The whole contract at 450 cents is worth five thousand times four dollars fifty, which is "
                              "twenty two thousand five hundred dollars. That's the notional value.",
                          show="Notional: 5,000 x $4.50 = $22,500"),
                     dict(say="You don't pay all of that. You post a margin deposit set by the exchange and your broker. "
                              "Margins change often, so check your broker.",
                          show="Margin: set by exchange + broker; check"),
                 ]),
            dict(id="worked", chapter="A worked example", kind="flow", fixed=True,
                 heading="A corn trade (example numbers)",
                 nodes=[("Buy", "1 corn at 450'0"), ("Stop", "444'0: -6 cents"), ("Target", "462'4: +12.5 cents"),
                        ("If stopped", "-24 ticks = -$300"), ("If target", "+50 ticks = +$625")],
                 segs=[
                     dict(upto=0, say="A worked example, with made-up numbers. You buy one corn contract at 450 cents "
                                      "even."),
                     dict(upto=1, say="Your stop is at 444 cents. That's six cents below your entry."),
                     dict(upto=2, say="Your target is 462 and a half cents, twelve and a half cents above your entry."),
                     dict(upto=3, say="If the stop is hit, six cents is twenty four ticks. Twenty four times twelve "
                                      "dollars fifty is a loss of three hundred dollars, before costs."),
                     dict(upto=4, say="If the target is hit, twelve and a half cents is fifty ticks, a gain of six "
                                      "hundred and twenty five dollars, before costs."),
                     dict(upto=4, note="Costs and slippage come off both results.",
                          say="Commissions and slippage come off both results. And a stop is not a promise: in a fast "
                              "market or a limit move, you can lose more than you planned."),
                 ]),
            dict(id="limits", chapter="Daily price limits", kind="cards", fixed=True,
                 heading="Daily price limits", segs=[
                     dict(say="Grains have something many markets don't: daily price limits. That's the furthest the price "
                              "may move above or below the previous day's settlement in one session.",
                          show="LIMIT: max move from yesterday's settle"),
                     dict(say="C M E resets the grain limits every six months, on the first trading day of May and of "
                              "November. They're based on about seven percent of a reference price, rounded to five "
                              "cents.", show="Reset each May and November (about 7%)"),
                     dict(say="If a contract settles at the limit, the limit expands the next day. And from the second "
                              "business day before the delivery month, the spot month has no limit.",
                          show="Expands after a limit close; none in spot"),
                     dict(say="Here's why it matters. If the price is locked at the limit, there may be nobody to trade "
                              "with, and your stop may not fill until the next day.",
                          show="Locked limit: your stop may not fill"),
                     dict(say="We're not quoting today's limit amounts, because they change. Check C M E for today's "
                              "limits.", show="Check CME for today's limits"),
                 ]),
            dict(id="sessions", chapter="Hours and last trade", kind="cards", fixed=True,
                 heading="Hours and last trading day", segs=[
                     dict(say="Grain futures don't trade around the clock. C M E's wheat page shows an evening session, a "
                              "break each morning, and then a day session.", show="Evening session, break, day session"),
                     dict(say="For wheat, that's about 8 p.m. to 8:45 a.m. Eastern, then 9:30 a.m. to 2:20 p.m. Eastern. "
                              "Times shift with daylight saving, and you should check C M E's hours for each contract.",
                          show="Wheat: ~8:00pm-8:45am, 9:30am-2:20pm ET"),
                     dict(say="The last trading day for corn, soybeans and wheat is the business day before the "
                              "fifteenth calendar day of the contract month.",
                          show="Last trade: business day before the 15th"),
                     dict(say="Because these contracts are physically delivered, your broker may make you exit before "
                              "first notice day, which comes earlier. Check your broker's cut-off.",
                          show="Exit before first notice: check broker"),
                 ]),
            dict(id="wasde", chapter="The WASDE report", kind="cards", fixed=True,
                 heading="The WASDE report", segs=[
                     dict(say="Now the reports. The big one is WASDE, the World Agricultural Supply and Demand Estimates, "
                              "from the U S D A's World Agricultural Outlook Board.",
                          show="WASDE: World Agri Supply & Demand Estimates"),
                     dict(say="It comes out once a month, at 12 noon Eastern Time.",
                          show="Monthly, at 12:00 noon ET"),
                     dict(say="It estimates supply and demand for wheat, rice, coarse grains like corn, oilseeds like "
                              "soybeans, and cotton, for the US and the world. It also covers sugar, meat and dairy.",
                          show="Grains, oilseeds, cotton, sugar, meat, milk"),
                     dict(say="The key line for traders is often ending stocks: how much grain is expected to be left "
                              "over at the end of the season.", show="Watch ending stocks: what's left over"),
                     dict(say="Release dates change every year, so check the U S D A's WASDE calendar for this year's "
                              "dates.", show="Check USDA's calendar for dates"),
                 ]),
            dict(id="reports", chapter="The other USDA reports", kind="compare", fixed=True,
                 heading="Other USDA reports (check calendar)",
                 cols=["Report", "When (ET)", "What it tells you"],
                 rows=[["Crop Progress", "Mondays 4 pm, Apr-Nov", "Planting, harvest and crop condition"],
                       ["Prospective Plantings", "End of March, noon", "What farmers plan to plant"],
                       ["June planted acres", "End of June, noon", "What farmers actually planted"],
                       ["Grain Stocks", "Quarterly, noon", "How much grain is in storage"],
                       ["Crop Production", "Monthly, with WASDE", "Estimated harvest size"]],
                 segs=[
                     dict(rows=0, say="WASDE isn't the only one. Here are the other U S D A reports grain traders mark "
                                      "on their calendar."),
                     dict(rows=1, say="Crop Progress comes out on Monday afternoons, at 4 p.m. Eastern, from April "
                                      "through November. It shows planting and harvest progress, and crop condition "
                                      "ratings from very poor to excellent."),
                     dict(rows=2, say="Prospective Plantings, at the end of March, is a survey of what farmers plan to "
                                      "plant."),
                     dict(rows=3, say="At the end of June, a second survey shows how many acres were actually planted."),
                     dict(rows=4, say="Grain Stocks comes out four times a year, and shows how much grain is in storage. "
                                      "At the end of March and June it lands on the same day as an acreage report."),
                     dict(rows=5, say="And Crop Production comes out with WASDE. U S D A's big reports usually come out at "
                                      "noon Eastern, so check U S D A's calendar for this year's dates."),
                 ]),
            dict(id="reportday", chapter="A report-day surprise", kind="pattern", path=_REPORT_GAP, noise=0.01,
                 fixed=True, heading="A REPORT SURPRISE (EXAMPLE)",
                 marks=[dict(kind="zone", y0=0.40, y1=0.48, x0=0, x1=15, label="QUIET BEFORE THE REPORT",
                             color="muted", phase=1),
                        dict(kind="arrow", at=16, where="low", text="REPORT AT NOON: PRICE GAPS",
                             dx=-8, dy=-0.26, color="accent", phase=2)],
                 segs=[
                     dict(upto=15, phase=1,
                          say="Here's an illustrative chart, not a real market. Before a big report, prices often go "
                              "quiet, because nobody wants to guess the numbers."),
                     dict(upto=17, phase=2,
                          say="Then the report comes out at noon. If the numbers surprise the market, the price can jump "
                              "straight past nearby levels in one move."),
                     dict(upto=29, phase=2,
                          say="A stop sitting inside that jump can fill far away from where you placed it. That's called "
                              "slippage, and on report days it can be large."),
                     dict(upto=29, phase=2,
                          say="The market reacts to the surprise, not to the number itself. A big harvest that everyone "
                              "already expected may barely move the price."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common grain mistakes", segs=[
                dict(say="Here are the mistakes new grain traders make most often.", show=None),
                dict(say="One: reading the price in dollars instead of cents. Four fifty means four dollars fifty a "
                         "bushel.", show="1. Reading cents as dollars"),
                dict(say="Two: holding a position into a noon report without a plan for the gap.",
                     show="2. Holding into a report with no plan"),
                dict(say="Three: forgetting about limit moves. A locked market can stop you from getting out.",
                     show="3. Forgetting locked limit moves"),
                dict(say="Four: holding too close to delivery. Know your broker's exit date for physical contracts.",
                     show="4. Holding too close to delivery"),
                dict(say="Five: mixing up contract months. July and December corn can behave quite differently, "
                         "because one is old crop and one is new crop.", show="5. Mixing up old crop and new crop"),
            ]),
            dict(id="routine", chapter="A grain routine", kind="flow", heading="A weekly grain routine",
                 nodes=[("Calendar", "Mark USDA days"), ("Contract", "Month and specs"), ("Size", "Ticks x $12.50"),
                        ("Report", "Flat or planned"), ("Review", "Journal the result")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine. First, mark the U S D A report days for the week, and "
                                      "the Monday Crop Progress report in season."),
                     dict(upto=1, say="Second, check which contract month you're trading, and confirm its specs and "
                                      "hours on C M E's page."),
                     dict(upto=2, say="Third, size the trade from your stop. Stop distance in ticks, times twelve fifty, "
                                      "must fit inside the amount you're willing to lose."),
                     dict(upto=3, say="Fourth, decide before the report: will you be flat, or holding with a plan for a "
                                      "gap?"),
                     dict(upto=4, say="And fifth, write down what happened in a journal, so you learn how each report "
                                      "tends to move the market."),
                     dict(upto=4, note="Practise on a demo first. Education, not financial advice.",
                          say="Practise this on a demo account first. It's the habit that matters, not any single "
                              "trade."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Corn moves 1 cent per bushel. Per contract that is...",
                          options=["$12.50", "$50", "$500"], answer=1, tag="TICK VALUE"),
                     dict(text="At what time are USDA's big reports like WASDE released?",
                          options=["Noon ET", "9:30 am ET", "After the close"], answer=0, tag="USDA REPORTS"),
                     dict(text="A grain contract settles at its daily limit. Next day the limit...",
                          options=["Is removed", "Shrinks", "Expands"], answer=2, tag="PRICE LIMITS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Corn moves one cent per bushel. How much is that per contract? A, "
                             "twelve dollars fifty. B, fifty dollars. Or C, five hundred dollars.",
                          "The answer is B, fifty dollars.",
                          "One cent is four quarter-cent ticks, and each tick is twelve dollars fifty. Four times twelve "
                          "fifty is fifty dollars.") +
                       _q(1, "Question two. At what time are the U S D A's big reports, like WASDE, usually released? A, "
                             "noon Eastern. B, nine thirty in the morning. Or C, after the close.",
                          "The answer is A, noon Eastern.",
                          "WASDE and the big acreage and stocks reports usually come out at twelve noon Eastern Time. "
                          "Crop Progress is the exception, on Mondays at four.") +
                       _q(2, "Question three. A grain contract settles at its daily limit. What happens to the limit the "
                             "next day? A, it's removed. B, it shrinks. Or C, it expands.",
                          "The answer is C, it expands.",
                          "After a limit settlement, C M E expands the grain limit for the next day. Check C M E for the "
                          "current amounts.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Corn, soybeans and wheat trade on the C B O T in five thousand bushel contracts, quoted in "
                         "cents per bushel.", show="5,000 bushels, quoted in cents"),
                dict(say="One tick is a quarter cent, twelve dollars fifty. One cent is fifty dollars.",
                     show="Tick $12.50; 1 cent = $50"),
                dict(say="Grains have daily price limits that reset every May and November and expand after a limit "
                         "close.", show="Daily limits: reset May and Nov"),
                dict(say="WASDE comes out monthly at noon Eastern. Crop Progress comes out on Mondays at four, from April "
                         "to November.", show="WASDE noon; Crop Progress Mon 4 pm"),
                dict(say="The market reacts to surprises, so plan for gaps on report days.",
                     show="Plan for report-day gaps"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next",
                 segs=_next("Softs and Livestock: Coffee, Sugar, Cocoa, Cattle")),
        ]),
    # ------------------------------------------------------------------ A-123  (topic 562)
    "a123_softs_livestock": dict(
        code="A-123", track="A", series=SERIES, topics=[562], playlist=COMMODITIES,
        title="Softs and Livestock: Coffee, Sugar, Cocoa, Cattle",
        titles=["Soft Commodities and Livestock Futures: Coffee, Sugar, Cocoa and Cattle (Commodities Lesson 8)",
                "How Coffee, Sugar, Cocoa and Cattle Futures Work: Specs, Tick Values and Delivery",
                "Softs and Livestock for Beginners: ICE Softs, Live Cattle and Lean Hogs Explained"],
        thumb=("COFFEE", "SUGAR, COCOA", "& CATTLE"), thumb_tag="COMMODITIES LESSON 8",
        thumb_setup="trendline", panel_tag="COMMODITIES\nlesson 8",
        level="Commodities Trading - lesson 8", seo_setup=None,
        extra_tags=["coffee futures", "sugar futures", "cocoa futures", "live cattle futures", "lean hog futures",
                    "soft commodities explained", "ice futures us", "commodities for beginners", "commodities trading"],
        hashtags=["#commodities", "#coffee", "#futurestrading", "#learntotrade"],
        summary=("Lesson 8 of the Commodities Trading series from the ShinobiMaster Trading Academy. Learn how the "
                 "soft commodities (coffee, sugar, cocoa and cotton on ICE Futures U.S.) and the livestock futures "
                 "(live cattle and lean hogs on CME) work: contract sizes, quotes, tick values, hours, daily limits, "
                 "and physical delivery versus cash settlement. All prices are illustrative. Education, not "
                 "financial advice."),
        objectives=["What softs and livestock are",
                    "Coffee, sugar, cocoa and cotton specs",
                    "Tick values with worked examples",
                    "Live cattle and lean hogs",
                    "Delivery, cash settlement and first notice",
                    "Limits, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[_KC, _SB, _CC, _LE, _HE, _EXPIRY],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_DOWNTREND, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Your morning coffee, the sugar you stir into it, the chocolate bar in the afternoon, and "
                              "the burger at dinner all have futures markets behind them."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="These markets are smaller than oil or gold, they can move sharply, and each one has its "
                              "own quirks."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the Commodities Trading series. Today: the softs, coffee, sugar, cocoa and "
                              "cotton, plus the livestock markets, cattle and hogs."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what soft commodities and livestock actually are, and where they trade.",
                     show="What softs and livestock are"),
                dict(say="Then the four big softs, their contract sizes, and how their prices are quoted.",
                     show="Coffee, sugar, cocoa, cotton specs"),
                dict(say="Next, worked tick value examples, because each soft has a different one.",
                     show="Tick values, worked out"),
                dict(say="Then live cattle and lean hogs, and why one is delivered and the other is cash settled.",
                     show="Live cattle and lean hogs"),
                dict(say="And finally, delivery and first notice day, limits, common mistakes and a quiz.",
                     show="Delivery, limits, mistakes, quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="As always, this is education, not financial advice.", show="Education, not financial advice"),
                dict(say="Every price here is an illustrative example, not today's price.",
                     show="Prices are illustrative, not today's prices"),
                dict(say="Softs and livestock can be thinner markets than the big index or oil futures, so spreads can "
                         "be wider and moves can be sudden.", show="Thinner markets: wider spreads, sudden moves"),
                dict(say="Specs and hours can change. Check the exchange's contract page, I C E or C M E Group, and "
                         "your broker.", show="Check ICE, CME Group and your broker"),
            ]),
            dict(id="what", chapter="What softs are", kind="cards", heading="What softs and livestock are", segs=[
                dict(say="Soft commodities, or softs, are crops that are grown rather than mined, usually in warm "
                         "climates. The big four are coffee, sugar, cocoa and cotton.",
                     show="SOFTS: coffee, sugar, cocoa, cotton"),
                dict(say="In the US, these trade on I C E Futures U S, the Intercontinental Exchange. Their hours are "
                         "published in New York time.", show="Traded on ICE Futures U.S."),
                dict(say="Livestock means farm animals. The main US contracts are live cattle and lean hogs, traded on "
                         "the C M E.", show="LIVESTOCK: live cattle, lean hogs (CME)"),
                dict(say="Weather, disease, crop problems in a few key growing countries, and shipping all affect these "
                         "markets.", show="Weather, disease, supply, shipping"),
                dict(say="That's why they can make big moves on news that most traders never see coming.",
                     show="Big moves on surprise news"),
            ]),
            dict(id="softspecs", chapter="The four softs", kind="compare", fixed=True,
                 heading="ICE softs (check ICE for specs)",
                 cols=["Contract", "Size", "Quoted in", "1 tick ="],
                 rows=[["Coffee C (KC)", "37,500 lb", "Cents per lb", "0.05 cent = $18.75"],
                       ["Sugar No. 11 (SB)", "112,000 lb", "Cents per lb", "0.01 cent = $11.20"],
                       ["Cocoa (CC)", "10 metric tons", "Dollars per ton", "$1 = $10.00"],
                       ["Cotton No. 2 (CT)", "50,000 lb", "Cents per lb", "0.01 cent = $5.00"]],
                 segs=[
                     dict(rows=0, say="Here are the four softs, from I C E's contract specs. Specs can change, so check "
                                      "I C E."),
                     dict(rows=1, say="Coffee C is arabica coffee. One contract is thirty seven thousand five hundred "
                                      "pounds, quoted in cents per pound. One tick of five hundredths of a cent is worth "
                                      "eighteen seventy five."),
                     dict(rows=2, say="Sugar number eleven is raw cane sugar. A hundred and twelve thousand pounds, with "
                                      "a tick of one hundredth of a cent, worth eleven dollars twenty."),
                     dict(rows=3, say="Cocoa is ten metric tons, quoted in dollars per ton. A one dollar tick is worth ten "
                                      "dollars."),
                     dict(rows=4, say="And cotton is fifty thousand pounds. Its one hundredth of a cent tick, called one "
                                      "point, is worth five dollars."),
                 ]),
            dict(id="softcalc", chapter="Tick values in action", kind="compare", fixed=True,
                 heading="Example moves (illustrative)",
                 cols=["Contract", "Example move", "Ticks", "Per contract"],
                 rows=[["Coffee", "200.00 to 205.00 cents", "100", "$1,875"],
                       ["Sugar", "20.00 to 20.50 cents", "50", "$560"],
                       ["Cocoa", "$5,000 to $5,100", "100", "$1,000"],
                       ["Cotton", "1 cent", "100 points", "$500"]],
                 segs=[
                     dict(rows=0, say="Let's turn those ticks into money, with example numbers only."),
                     dict(rows=1, say="Coffee moves from 200 to 205 cents a pound. Five cents is one hundred ticks, times "
                                      "eighteen seventy five, which is one thousand eight hundred seventy five dollars per "
                                      "contract."),
                     dict(rows=2, say="Sugar moves from 20 cents to 20 and a half. Half a cent is fifty ticks, times eleven "
                                      "twenty, which is five hundred sixty dollars."),
                     dict(rows=3, say="Cocoa moves from five thousand to five thousand one hundred dollars a ton. That's "
                                      "a hundred ticks, or one thousand dollars."),
                     dict(rows=4, say="And a one cent move in cotton is one hundred points, or five hundred dollars. Each "
                                      "market's tick is different, so always do this sum before you trade."),
                 ]),
            dict(id="coffeetrade", chapter="A coffee trade, worked", kind="flow", fixed=True,
                 heading="A coffee trade (example numbers)",
                 nodes=[("Buy", "1 coffee at 200.00"), ("Stop", "197.00: -3 cents"), ("Target", "206.00: +6 cents"),
                        ("If stopped", "-60 ticks = -$1,125"), ("If target", "+120 ticks = +$2,250")],
                 segs=[
                     dict(upto=0, say="Now a full worked trade, with made-up prices. You buy one Coffee C contract at an "
                                      "illustrative 200 cents a pound."),
                     dict(upto=1, say="Your stop is at 197 cents, three cents below your entry. That sounds small, but "
                                      "watch what it's worth."),
                     dict(upto=2, say="Your target is 206 cents, six cents above your entry. That's twice the distance of "
                                      "your stop."),
                     dict(upto=3, say="If the stop is hit, three cents is sixty ticks of five hundredths. Sixty times "
                                      "eighteen seventy five is a loss of one thousand one hundred twenty five dollars, "
                                      "before costs."),
                     dict(upto=4, say="If the target is hit, six cents is a hundred and twenty ticks, a gain of two "
                                      "thousand two hundred fifty dollars, before costs."),
                     dict(upto=4, say="Here's a quick check. Three cents is one and a half percent of 200. One and a half "
                                      "percent of the seventy five thousand dollar notional value is the same one thousand "
                                      "one hundred twenty five dollars."),
                     dict(upto=4, note="No daily limit: a gap can skip your stop.",
                          say="So even a modest stop on one coffee contract is a big number for a small account. And with "
                              "no daily limit, a news gap can jump past your stop, so you can lose more than planned."),
                 ]),
            dict(id="notional", chapter="How big a contract is", kind="cards", fixed=True,
                 heading="Notional value (example numbers)", segs=[
                     dict(say="Here's a number many beginners never work out: the notional value, the full value of the "
                              "goods one contract controls.", show="NOTIONAL: the full value one contract controls"),
                     dict(say="Coffee at an example 200 cents a pound: thirty seven thousand five hundred pounds times two "
                              "dollars is seventy five thousand dollars.", show="Coffee: 37,500 x $2.00 = $75,000"),
                     dict(say="Sugar at an example 20 cents: a hundred and twelve thousand pounds times twenty cents is "
                              "twenty two thousand four hundred dollars.", show="Sugar: 112,000 x $0.20 = $22,400"),
                     dict(say="Cocoa at an example five thousand dollars a ton: ten tons is fifty thousand dollars.",
                          show="Cocoa: 10 x $5,000 = $50,000"),
                     dict(say="You only post a margin deposit, but you gain or lose on the whole notional value. Margins "
                              "change often, so check your broker.", show="P&L is on the full notional value"),
                 ]),
            dict(id="softhours", chapter="Softs hours and limits", kind="compare", fixed=True,
                 heading="Hours (New York time) and limits",
                 cols=["Contract", "Hours (ET)", "Daily limit"],
                 rows=[["Coffee C", "4:15 am - 1:30 pm", "None"],
                       ["Sugar No. 11", "3:30 am - 1:00 pm", "None"],
                       ["Cocoa", "4:45 am - 1:30 pm", "None"],
                       ["Cotton No. 2", "9:00 pm - 2:20 pm next day", "Yes, 3 to 7 cents"]],
                 segs=[
                     dict(rows=0, say="Unlike oil or gold, the softs trade a single shorter session each day. Here are "
                                      "I C E's published hours, in New York time. Check I C E for changes."),
                     dict(rows=1, say="Coffee trades from 4:15 in the morning to 1:30 in the afternoon, Eastern."),
                     dict(rows=2, say="Sugar from 3:30 a.m. to 1 p.m."),
                     dict(rows=3, say="Cocoa from 4:45 a.m. to 1:30 p.m. And none of those three has a daily price "
                                      "limit, so moves can run a long way in one day."),
                     dict(rows=4, say="Cotton is different. It opens in the evening, trades into the next afternoon, and "
                                      "does have daily limits, between three and seven cents a pound under I C E's rules."),
                 ]),
            dict(id="livestock", chapter="Live cattle and hogs", kind="compare", fixed=True,
                 heading="CME livestock (check CME)",
                 cols=["", "Live cattle (LE)", "Lean hogs (HE)"],
                 rows=[["Size", "40,000 lb", "40,000 lb"],
                       ["Quoted in", "Cents per lb", "Cents per lb"],
                       ["1 tick", "0.025 cent = $10.00", "0.025 cent = $10.00"],
                       ["Settles", "Physical (live cattle)", "Cash, to the Lean Hog Index"],
                       ["Last trade", "Last business day of month", "10th business day of month"],
                       ["Limits reset", "Twice a year (Jun, Dec)", "Once a year (Sep)"]],
                 segs=[
                     dict(rows=0, say="Now livestock, from the C M E rulebooks. Both contracts are forty thousand "
                                      "pounds, quoted in cents per pound."),
                     dict(rows=3, say="The tick is two and a half hundredths of a cent, which is worth ten dollars. So a "
                                      "one cent move is forty ticks, or four hundred dollars."),
                     dict(rows=4, say="Here's a big difference. Live cattle is physically delivered: real animals. Lean "
                                      "hogs are cash settled, to the C M E Lean Hog Index. No pigs change hands."),
                     dict(rows=5, say="Live cattle stops trading on the last business day of the contract month. Lean "
                                      "hogs stop on the tenth business day."),
                     dict(rows=6, say="Both have daily limits. Live cattle limits now reset twice a year, in June and "
                                      "December. Lean hog limits reset once a year, in September. Check C M E for today's "
                                      "limits."),
                 ]),
            dict(id="cattlecalc", chapter="A cattle example", kind="flow", fixed=True,
                 heading="A live cattle trade (example numbers)",
                 nodes=[("Contract", "40,000 lb"), ("Price", "200 cents/lb"), ("Notional", "$80,000"),
                        ("Move", "-1 cent = -40 ticks"), ("Result", "-$400")],
                 segs=[
                     dict(upto=0, say="A live cattle example, with made-up numbers. One contract is forty thousand "
                                      "pounds of cattle."),
                     dict(upto=1, say="Say the price is an illustrative 200 cents, or two dollars, a pound."),
                     dict(upto=2, say="Forty thousand times two dollars is eighty thousand dollars of cattle, from one "
                                      "contract."),
                     dict(upto=3, say="You buy, and the price falls one cent. One cent is forty ticks of two and a half "
                                      "hundredths."),
                     dict(upto=4, say="Forty ticks times ten dollars is a loss of four hundred dollars, before costs."),
                     dict(upto=4, note="Livestock trades a shorter day session. Check CME.",
                          say="Livestock trades a shorter day session than metals or energy, so check C M E's hours before "
                              "you plan a trade."),
                 ]),
            dict(id="delivery", chapter="Delivery and first notice", kind="cards", fixed=True,
                 heading="Delivery and first notice day", segs=[
                     dict(say="Coffee, sugar, cocoa, cotton and live cattle are all physically delivered. Lean hogs are "
                              "cash settled.", show="Physical: softs + live cattle. Cash: hogs"),
                     dict(say="The first notice day is the first day a seller can announce they'll deliver. From then on, "
                              "a buyer still holding the contract can be handed the goods.",
                          show="FIRST NOTICE: delivery can be assigned"),
                     dict(say="On coffee and cocoa, first notice comes before the last trading day. For coffee, it's seven "
                              "business days before the first business day of the delivery month.",
                          show="Coffee/cocoa: first notice BEFORE last trade"),
                     dict(say="C M E says only a small percent of all commodity futures are physically delivered. Most "
                              "traders close or roll before delivery.",
                          show="Most traders close or roll first"),
                     dict(say="Your broker may make you exit before first notice day. The exact cut-off is up to your "
                              "broker, so check it.", show="Check your broker's cut-off date"),
                 ]),
            dict(id="drivers", chapter="What moves them", kind="compare", heading="What tends to move them",
                 cols=["Market", "Typical drivers"],
                 rows=[["Coffee", "Weather in big growing countries, crop size"],
                       ["Sugar", "Crop size, weather, use for ethanol"],
                       ["Cocoa", "Weather and crop disease in West Africa"],
                       ["Cattle and hogs", "Herd size, feed costs, disease, demand"]],
                 segs=[
                     dict(rows=0, say="What tends to move these markets? These are general tendencies, not rules."),
                     dict(rows=1, say="Coffee is grown in a few big producing countries, so weather there, like frost or "
                                      "drought, can change the size of the crop."),
                     dict(rows=2, say="Sugar depends on crop size and weather too, and on how much sugar cane gets turned "
                                      "into ethanol instead."),
                     dict(rows=3, say="A large share of the world's cocoa comes from West Africa, so weather and crop "
                                      "disease there matter a lot."),
                     dict(rows=4, say="And livestock prices depend on how many animals are being raised, the cost of feed "
                                      "like corn, disease outbreaks and consumer demand."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes that catch traders new to these markets.", show=None),
                dict(say="One: assuming every tick is worth the same. Coffee, sugar and cocoa ticks are all different.",
                     show="1. Assuming every tick is the same"),
                dict(say="Two: forgetting there's no daily limit on coffee, sugar or cocoa. A big day can be very big.",
                     show="2. Forgetting softs have no daily limit"),
                dict(say="Three: trading outside the session. These markets are closed most of the evening.",
                     show="3. Ignoring the short trading hours"),
                dict(say="Four: holding too close to first notice on a physical contract.",
                     show="4. Holding into first notice"),
                dict(say="Five: trading a thin market with a big position. Wide spreads and slippage add up fast.",
                     show="5. Too big for a thin market"),
            ]),
            dict(id="checklist", chapter="A pre-trade checklist", kind="flow",
                 heading="Pre-trade checklist",
                 nodes=[("Specs", "Size and tick"), ("Hours", "Session open?"), ("Notice", "Delivery dates"),
                        ("Size", "Stop x tick value"), ("Spread", "Check liquidity")],
                 segs=[
                     dict(upto=0, say="Before any soft or livestock trade, run this checklist. First, the specs: contract "
                                      "size, and what one tick is worth."),
                     dict(upto=1, say="Second, the hours. Is the market actually open, and when does it close today?"),
                     dict(upto=2, say="Third, the notice dates. When is first notice day, and when does your broker want "
                                      "you out?"),
                     dict(upto=3, say="Fourth, size. Your stop in ticks, times the tick value, must fit your risk limit."),
                     dict(upto=4, say="And fifth, liquidity. Look at the spread and the volume in the month you want to "
                                      "trade."),
                     dict(upto=4, note="Education, not financial advice. Demo first.",
                          say="If any answer is unclear, the trade can wait. Practise on a demo account first."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Coffee C moves 5 cents per lb. Per contract that is...",
                          options=["$187.50", "$1,875", "$18,750"], answer=1, tag="COFFEE TICKS"),
                     dict(text="Which of these contracts is CASH settled?",
                          options=["Live cattle", "Cocoa", "Lean hogs"], answer=2, tag="SETTLEMENT"),
                     dict(text="On coffee, first notice day comes...",
                          options=["Before last trade", "After last trade", "Never"], answer=0, tag="FIRST NOTICE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Coffee C moves five cents a pound. How much is that per contract? "
                             "A, a hundred eighty seven fifty. B, one thousand eight hundred seventy five. Or C, eighteen "
                             "thousand seven hundred fifty.",
                          "The answer is B, one thousand eight hundred seventy five dollars.",
                          "Five cents is one hundred ticks of five hundredths, and each tick is eighteen seventy five. "
                          "Or simply thirty seven thousand five hundred pounds times five cents.") +
                       _q(1, "Question two. Which of these contracts is cash settled? A, live cattle. B, cocoa. Or C, lean "
                             "hogs.",
                          "The answer is C, lean hogs.",
                          "Lean hogs settle in cash to the C M E Lean Hog Index. Live cattle and cocoa are physically "
                          "delivered.") +
                       _q(2, "Question three. On coffee, when does first notice day come? A, before the last trading day. "
                             "B, after it. Or C, there isn't one.",
                          "The answer is A, before the last trading day.",
                          "That's why a coffee buyer can be assigned delivery while the contract is still trading. Check "
                          "your broker's exit date.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Coffee, sugar, cocoa and cotton trade on I C E, each with its own size and tick value.",
                     show="Softs on ICE: each tick is different"),
                dict(say="Coffee's tick is eighteen seventy five, sugar's eleven twenty, cocoa's ten dollars and "
                         "cotton's five.", show="KC $18.75, SB $11.20, CC $10, CT $5"),
                dict(say="Coffee, sugar and cocoa have no daily limit and trade a short session.",
                     show="No daily limit on KC, SB, CC"),
                dict(say="Live cattle and lean hogs are forty thousand pounds, ten dollars a tick. Cattle is delivered, "
                         "hogs are cash settled.", show="LE delivered, HE cash; $10 a tick"),
                dict(say="Know first notice day, and your broker's cut-off, before you trade.",
                     show="Know first notice day"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next",
                 segs=_next("Contango, Backwardation and Roll Yield")),
        ]),
    # ------------------------------------------------------------------ A-124  (topic 563)
    "a124_contango_backwardation_roll": dict(
        code="A-124", track="A", series=SERIES, topics=[563], playlist=COMMODITIES,
        title="Contango, Backwardation and Roll Yield",
        titles=["Contango and Backwardation Explained: The Futures Curve and Roll Yield (Commodities Lesson 9)",
                "Why Oil Went Negative in April 2020: Contango, Backwardation and Rolling Futures",
                "Roll Yield for Beginners: Why Commodity Funds Can Lag the Spot Price"],
        thumb=("CONTANGO", "VS", "BACKWARDATION"), thumb_tag="COMMODITIES LESSON 9",
        thumb_setup="trendline", panel_tag="COMMODITIES\nlesson 9",
        level="Commodities Trading - lesson 9", seo_setup=None,
        extra_tags=["contango explained", "backwardation explained", "roll yield", "futures curve",
                    "negative oil price 2020", "futures roll", "commodity etf roll cost", "term structure",
                    "commodities trading"],
        hashtags=["#commodities", "#contango", "#futurestrading", "#learntotrade"],
        summary=("Lesson 9 of the Commodities Trading series from the ShinobiMaster Trading Academy. Learn what the "
                 "futures curve is, what contango and backwardation mean, why futures converge to spot, how rolling "
                 "creates a gain or a loss (roll yield), why commodity funds can lag the spot price, and what really "
                 "happened when the May 2020 WTI contract settled at minus $37.63. Example prices are illustrative. "
                 "Education, not financial advice."),
        objectives=["What the futures curve is",
                    "Contango and backwardation",
                    "Why futures converge to spot",
                    "Roll yield with worked numbers",
                    "Why commodity funds can lag spot",
                    "April 2020: oil below zero"],
        facts_checked="2026-12-06",
        sources=[_CONTANGO, _CFTC_ETF, _FINRA, _BERK, _CFTC_INT, _EIA_NEG],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_CONTANGO_CURVE, noise=0.003, style="line",
                 segs=[
                     dict(upto=8, phase=1, label="AN EXAMPLE FUTURES CURVE",
                          say="On April the twentieth, twenty twenty, a crude oil futures contract settled below zero. "
                              "Sellers were, in effect, paying buyers to take oil away."),
                     dict(upto=16, phase=1, label="AN EXAMPLE FUTURES CURVE",
                          say="To understand how that could happen, you need one idea that most beginners never learn: "
                              "the shape of the futures curve."),
                     dict(upto=24, phase=1, label="AN EXAMPLE FUTURES CURVE",
                          say="Welcome back to the Commodities Trading series. Today: contango, backwardation, roll yield, "
                              "and the true story of negative oil."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what the futures curve is, and how to read it.", show="What the futures curve is"),
                dict(say="Then the two shapes it can take: contango and backwardation.",
                     show="Contango and backwardation"),
                dict(say="Next, why futures move toward the spot price as they expire, and what rolling means.",
                     show="Convergence and rolling"),
                dict(say="Then roll yield, with worked numbers, and why commodity funds can lag the price you see on the "
                         "news.", show="Roll yield and commodity funds"),
                dict(say="And finally, April twenty twenty, when oil went below zero, plus a quiz.",
                     show="April 2020, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This lesson is education, not financial advice.", show="Education, not financial advice"),
                dict(say="Every curve and price in the examples is illustrative. The April twenty twenty numbers are "
                         "real history, taken from the C F T C and the E I A.",
                     show="Examples illustrative; 2020 = real history"),
                dict(say="Roll costs can quietly eat into a position held for months, so this lesson matters even if you "
                         "never trade a futures contract yourself.", show="Roll costs matter for funds too"),
                dict(say="We covered rollover basics in our Futures Trading playlist. Here we go one step further.",
                     show="Rollover basics: Futures Trading playlist"),
            ]),
            dict(id="curve", chapter="The futures curve", kind="cards", heading="The futures curve", segs=[
                dict(say="A commodity doesn't have just one futures price. It has a different price for each delivery "
                         "month: next month, the month after, and so on.", show="One price for each delivery month"),
                dict(say="The spot price is the price for the physical commodity right now. The front month is the "
                         "nearest futures contract.", show="SPOT = now. FRONT MONTH = nearest future"),
                dict(say="If you line up all the months from nearest to furthest and join the prices, you get the "
                         "futures curve, also called the term structure.", show="All months in a line = the curve"),
                dict(say="The curve tells you what the market is paying today for delivery at each future date. It is "
                         "not a forecast, and it changes every day.", show="A price for later, not a forecast"),
            ]),
            dict(id="contango", chapter="Contango", kind="pattern", path=_CONTANGO_CURVE, noise=0.003, style="line",
                 fixed=True, heading="CONTANGO (EXAMPLE CURVE)",
                 marks=[dict(kind="text", x=1, y=0.20, text="NEAR MONTHS", color="muted", phase=1),
                        dict(kind="text", x=16, y=0.74, text="LATER MONTHS COST MORE", color="up", phase=2)],
                 segs=[
                     dict(upto=24, phase=1,
                          say="Here's an illustrative curve. The near months are on the left, the later months on the "
                              "right."),
                     dict(upto=24, phase=2,
                          say="This curve slopes up. Later months cost more than nearer months. That shape is called "
                              "contango."),
                     dict(upto=24, phase=2,
                          say="Why would later oil cost more? Because someone has to store it until then. Storage, "
                              "insurance and the cost of the money tied up all add up. Traders call this the cost of "
                              "carry."),
                     dict(upto=24, phase=2,
                          say="So contango is common when supply is plentiful and there's plenty of product sitting in "
                              "storage."),
                 ]),
            dict(id="backward", chapter="Backwardation", kind="pattern", path=_BACKWARD_CURVE, noise=0.003,
                 style="line", fixed=True, heading="BACKWARDATION (EXAMPLE CURVE)",
                 marks=[dict(kind="text", x=5, y=0.80, text="NEAR MONTHS COST MORE", color="up", phase=1),
                        dict(kind="text", x=15, y=0.28, text="LATER MONTHS", color="muted", phase=1)],
                 segs=[
                     dict(upto=24, phase=1,
                          say="Now the opposite. This illustrative curve slopes down. Nearer months cost more than later "
                              "months. That's called backwardation."),
                     dict(upto=24, phase=1,
                          say="It tends to happen when supplies are tight. People who need the commodity now will pay "
                              "extra to get it now rather than later."),
                     dict(upto=24, phase=1,
                          say="That extra benefit of holding the real thing is called the convenience yield. It's high "
                              "when inventories are low."),
                     dict(upto=24, phase=1,
                          say="A curve can flip between contango and backwardation, and different parts of the same curve "
                              "can have different shapes."),
                 ]),
            dict(id="readcurve", chapter="How to read a curve", kind="compare", fixed=True,
                 heading="Reading a curve (example prices)",
                 cols=["Contract", "Example price", "Minus front month"],
                 rows=[["Front month", "$70.00", "-"],
                       ["2nd month", "$70.60", "+$0.60"],
                       ["3rd month", "$71.10", "+$1.10"],
                       ["6th month", "$72.40", "+$2.40"]],
                 segs=[
                     dict(rows=0, say="Here's how to read a curve yourself, step by step. These crude oil prices are "
                                      "illustrative, not today's prices. Start by listing the months, nearest first."),
                     dict(rows=1, say="The front month, the nearest contract, is seventy dollars in our example. That's "
                                      "your starting point."),
                     dict(rows=2, say="Next, subtract the front month from each later month. The second month is seventy "
                                      "sixty, so it's sixty cents higher."),
                     dict(rows=4, say="The third month is a dollar ten higher, and the sixth month is two dollars forty "
                                      "higher. Every difference is a plus."),
                     dict(rows=4, say="All plus signs, getting bigger, means the curve slopes up. That's contango. If the "
                                      "differences were all minus signs, the curve would be in backwardation."),
                     dict(rows=4, say="The first gap matters most for a roll. Sixty cents on a thousand barrel crude "
                                      "contract is six hundred dollars, the extra price you'd pay to roll into the second "
                                      "month."),
                     dict(rows=4, say="Check the signs again over the following weeks. The curve changes every day, and "
                                      "the near months can flip shape while the later months don't."),
                     dict(rows=4, say="On a Micro W T I contract, a hundred barrels, the same sixty cents is sixty dollars. The "
                                      "contract size changes the dollars, not the shape of the curve."),
                     dict(rows=4, say="To compare how steep two curves are, divide the gap by the number of months. Two dollars "
                                      "forty over five months is about forty eight cents a month in this example."),
                 ]),
            dict(id="converge", chapter="Futures meet spot", kind="cards", heading="Futures converge to spot", segs=[
                dict(say="Here's a rule that ties it all together. As a futures contract gets close to expiry, its price "
                         "moves toward the spot price.", show="Near expiry, futures move to spot"),
                dict(say="That's called convergence. On the last day, a contract for delivery now is basically the same "
                         "thing as the spot commodity.", show="CONVERGENCE: future and spot meet"),
                dict(say="In contango, the future starts above spot, so if spot stays flat, the future tends to drift "
                         "down toward it.", show="Contango: future drifts DOWN to spot"),
                dict(say="In backwardation, the future starts below spot, so if spot stays flat, it tends to drift up "
                         "toward it.", show="Backwardation: future drifts UP to spot"),
                dict(say="That drift is the heart of roll yield, which we'll work through next.",
                     show="That drift = roll yield"),
            ]),
            dict(id="rolling", chapter="What rolling is", kind="flow", heading="What rolling means",
                 nodes=[("Hold", "Front month"), ("Expiry near", "Must act"), ("Sell", "Close front"),
                        ("Buy", "Open next month"), ("Repeat", "Every expiry")],
                 segs=[
                     dict(upto=0, say="If you want to hold a commodity position for a long time with futures, you have a "
                                      "problem. Every contract expires."),
                     dict(upto=1, say="As expiry gets close, you have to do something, or you'll face delivery or cash "
                                      "settlement."),
                     dict(upto=2, say="So you close the expiring contract, which C M E calls offsetting."),
                     dict(upto=3, say="And at the same time you open the same position in a later month. Doing both "
                                      "together is called rolling."),
                     dict(upto=4, say="A fund that holds commodity futures has to do this again and again, every time a "
                                      "contract nears expiry."),
                 ]),
            dict(id="rollnums", chapter="Roll yield, worked out", kind="compare", fixed=True,
                 heading="Rolling 1 crude contract (example)",
                 cols=["", "Contango", "Backwardation"],
                 rows=[["Front month", "$70.00", "$70.00"],
                       ["Next month", "$71.00", "$69.00"],
                       ["Spot stays at", "$70.00", "$70.00"],
                       ["Next month at expiry", "$70.00 (down $1)", "$70.00 (up $1)"],
                       ["Per crude contract", "-$1,000", "+$1,000"]],
                 segs=[
                     dict(rows=0, say="Let's put numbers on it. Illustrative prices only. You hold one standard crude oil "
                                      "contract, a thousand barrels, and you roll it."),
                     dict(rows=2, say="In contango, the front month is seventy dollars and the next month is seventy one. "
                                      "You sell at seventy and buy at seventy one. In backwardation, the next month is "
                                      "sixty nine."),
                     dict(rows=3, say="Now say the spot price doesn't move at all. It stays at seventy dollars."),
                     dict(rows=4, say="By its own expiry, the next month converges to spot, seventy. In contango it "
                                      "drifted down a dollar. In backwardation it drifted up a dollar."),
                     dict(rows=5, say="On a thousand barrels, that's a loss of one thousand dollars in contango, and a gain "
                                      "of one thousand in backwardation, even though spot never moved. That's roll "
                                      "yield."),
                 ]),
            dict(id="funds", chapter="Why funds can lag spot", kind="cards", fixed=True,
                 heading="Why commodity funds can lag spot", segs=[
                     dict(say="This is why many commodity funds don't match the price you see on the news.",
                          show=None),
                     dict(say="F I N R A explains that many commodity funds track futures, not the spot price, and roll "
                              "their contracts to keep their exposure.", show="Many funds hold futures and roll them"),
                     dict(say="The C F T C notes that in contango, a fund pays a roll premium every time it rolls, on top "
                              "of its management fees.", show="Contango: a roll premium, plus fees"),
                     dict(say="Example numbers: if the next month is one dollar higher every month and spot stays flat, "
                              "twelve rolls cost about twelve dollars a barrel over a year.",
                          show="Example: 12 rolls x $1 = about $12 a year"),
                     dict(say="F I N R A says the gap from spot can be significant. Some gold funds hold real bars in a "
                              "vault instead. Always read the prospectus.", show="Read the prospectus"),
                 ]),
            dict(id="april1", chapter="April 2020: the facts", kind="cards", fixed=True,
                 heading="April 20, 2020: the facts", segs=[
                     dict(say="Now the real history. On April twentieth, twenty twenty, the N Y MEX W T I crude contract "
                              "for May twenty twenty was one day from expiry.", show="May 2020 WTI, the day before expiry"),
                     dict(say="According to the C F T C, it opened that day at seventeen dollars seventy three a barrel.",
                          show="Opened at $17.73 a barrel"),
                     dict(say="It settled at minus thirty seven dollars sixty three. The first negative price since W T I "
                              "futures began in nineteen eighty three.", show="SETTLED at -$37.63 (first since 1983)"),
                     dict(say="During the day it traded even lower, at about minus forty dollars thirty two, at around "
                              "2:30 p.m. Eastern. That was the low, not the settlement.",
                          show="Intraday LOW about -$40.32 (not the settle)"),
                     dict(say="From open to settlement, that's a fall of fifty five dollars thirty six a barrel, or fifty "
                              "five thousand three hundred sixty dollars on one standard contract.",
                          show="$55.36 a barrel = $55,360 per contract"),
                 ]),
            dict(id="april2", chapter="Why it went negative", kind="flow", fixed=True,
                 heading="Why the May contract went negative",
                 nodes=[("Demand fell", "COVID lockdowns"), ("Storage full", "Cushing ~76%"),
                        ("Expiry near", "Delivery looming"), ("Forced exit", "Longs must sell"), ("Below zero", "-$37.63")],
                 segs=[
                     dict(upto=0, say="Why did it happen? First, demand for oil collapsed during the COVID lockdowns."),
                     dict(upto=1, say="Second, storage was filling up. The E I A says the storage hub at Cushing, Oklahoma, "
                                      "where this contract is delivered, was about seventy six percent full as of April "
                                      "seventeenth."),
                     dict(upto=2, say="Third, the contract was about to expire. Anyone still holding a long would have to "
                                      "take physical delivery of a thousand barrels per contract, at Cushing."),
                     dict(upto=3, say="Most holders had no way to take or store oil, so they had to sell, at almost any "
                                      "price, before the contract expired."),
                     dict(upto=4, say="With few buyers who could take the oil, the price went below zero. Traders called "
                                      "the extreme curve a super contango. That's a market nickname, not an official term."),
                 ]),
            dict(id="lessons2020", chapter="What 2020 teaches", kind="cards", heading="What 2020 teaches", segs=[
                dict(say="What should a beginner take from this?", show=None),
                dict(say="One: a futures contract is a real delivery agreement. Holding into expiry is not the same as "
                         "holding a share.", show="A future is a delivery agreement"),
                dict(say="Two: storage matters. When storage gets scarce, the front of the curve can do extreme things.",
                     show="Storage limits can drive extreme moves"),
                dict(say="Three: know your contract. Micro W T I is cash settled, standard crude is physically "
                         "delivered, and your broker may force you out early.",
                     show="Know cash vs physical, and broker rules"),
                dict(say="Four: prices can go where nobody expected. Size every position so the unexpected can't wipe "
                         "you out.", show="Size for the unexpected"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the curve mistakes I see most often.", show=None),
                dict(say="One: treating the curve as a forecast. A higher later price is the cost of carry, not a "
                         "prediction.", show="1. Reading the curve as a forecast"),
                dict(say="Two: comparing a fund's return to the spot price, and forgetting roll costs and fees.",
                     show="2. Forgetting roll costs and fees"),
                dict(say="Three: assuming backwardation means guaranteed profits from rolling. Spot can fall faster than "
                         "the roll helps.", show="3. Thinking a roll gain is certain"),
                dict(say="Four: mixing up the 2020 settlement and the intraday low. Minus thirty seven sixty three was "
                         "the settlement.", show="4. Mixing up settle and intraday low"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Later months cost MORE than nearer months. That is...",
                          options=["Backwardation", "Contango", "Convergence"], answer=1, tag="CURVE SHAPE"),
                     dict(text="In contango, with spot flat, rolling a long position tends to...",
                          options=["Cost you", "Pay you", "Do nothing"], answer=0, tag="ROLL YIELD"),
                     dict(text="Where did the May 2020 WTI contract SETTLE on April 20, 2020?",
                          options=["-$40.32", "$17.73", "-$37.63"], answer=2, tag="APRIL 2020"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Later months cost more than nearer months. What's that called? A, "
                             "backwardation. B, contango. Or C, convergence.",
                          "The answer is B, contango.",
                          "An upward sloping curve is contango. It often reflects storage and financing costs.") +
                       _q(1, "Question two. In contango, with the spot price flat, rolling a long position tends to do "
                             "what? A, cost you. B, pay you. Or C, nothing.",
                          "The answer is A, it tends to cost you.",
                          "You sell the cheaper expiring contract and buy a pricier one, which then drifts down toward "
                          "spot. That's a negative roll.") +
                       _q(2, "Question three. Where did the May twenty twenty W T I contract settle on April twentieth, "
                             "twenty twenty? A, minus forty thirty two. B, seventeen seventy three. Or C, minus thirty "
                             "seven sixty three.",
                          "The answer is C, minus thirty seven dollars sixty three.",
                          "Seventeen seventy three was the open, and about minus forty thirty two was the intraday low. "
                          "The settlement was minus thirty seven sixty three.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The futures curve shows a price for each delivery month. It's not a forecast.",
                     show="The curve: a price per month"),
                dict(say="Contango slopes up, later months cost more. Backwardation slopes down.",
                     show="Contango up, backwardation down"),
                dict(say="Futures converge to spot at expiry, and that drift creates roll yield: usually a cost in "
                         "contango, a help in backwardation.", show="Roll: cost in contango, help in backwardation"),
                dict(say="Funds that hold futures can lag spot because of rolling and fees. Read the prospectus.",
                     show="Funds can lag spot: read the prospectus"),
                dict(say="In April twenty twenty, May W T I settled at minus thirty seven sixty three, with storage "
                         "nearly full at Cushing.", show="April 2020: settled at -$37.63"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next",
                 segs=_next("The COT Report: Who Is Long and Who Is Short")),
        ]),
    # ------------------------------------------------------------------ A-125  (topic 564)
    "a125_cot_report": dict(
        code="A-125", track="A", series=SERIES, topics=[564], playlist=COMMODITIES,
        title="The COT Report: Who Is Long and Who Is Short",
        titles=["The COT Report Explained: Who Is Long and Who Is Short in Futures (Commodities Lesson 10)",
                "How to Read the Commitments of Traders Report: Commercials, Managed Money and Net Positions",
                "CFTC COT Report for Beginners: Legacy, Disaggregated and TFF, and Its Limits"],
        thumb=("THE COT", "REPORT", "EXPLAINED"), thumb_tag="COMMODITIES LESSON 10",
        thumb_setup="structure", panel_tag="COMMODITIES\nlesson 10",
        level="Commodities Trading - lesson 10", seo_setup=None,
        extra_tags=["cot report explained", "commitments of traders", "cftc cot report", "managed money positioning",
                    "commercial hedgers", "disaggregated cot report", "net long net short", "futures positioning",
                    "commodities trading"],
        hashtags=["#commodities", "#cotreport", "#futurestrading", "#learntotrade"],
        summary=("Lesson 10 of the Commodities Trading series from the ShinobiMaster Trading Academy. Learn what the "
                 "CFTC's Commitments of Traders report is, when it comes out and what date its data covers, the "
                 "three report types and their trader groups, how to work out net positions and weekly changes, and "
                 "the honest limits of positioning data. All numbers are illustrative. Education, not financial "
                 "advice."),
        objectives=["What the COT report is",
                    "When it comes out, and its time lag",
                    "Legacy, Disaggregated and TFF reports",
                    "Who the trader groups are",
                    "Net positions and weekly changes",
                    "Honest limits, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[_COT_SCHED, _COT_ABOUT, _COT_NOTES, _COT_DIS, _COT_TFF],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_RANGE, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Every futures market has buyers and sellers. But who are they? Farmers? Oil companies? Hedge "
                              "funds? Traders like you?"),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Once a week, a US government agency publishes a breakdown of exactly that. It's called the "
                              "Commitments of Traders report."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the Commodities Trading series. Today: how to read the C O T report, and "
                              "just as important, what it can't tell you."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what the C O T report is and who publishes it.", show="What the COT report is"),
                dict(say="Then when it comes out, and the time lag built into it.", show="When it comes out: the lag"),
                dict(say="Next, the three main versions of the report and their trader groups.",
                     show="Legacy, Disaggregated, TFF"),
                dict(say="Then how to work out a net position and a weekly change, with example numbers.",
                     show="Net positions, worked out"),
                dict(say="And finally, the honest limits of this data, common mistakes, and a quiz.",
                     show="Limits, mistakes, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This lesson is education, not financial advice.", show="Education, not financial advice"),
                dict(say="All position numbers in this lesson are illustrative examples, not real or current data.",
                     show="All positions here are example numbers"),
                dict(say="The C O T report is background information. It is not a buy or sell signal, and we'll see "
                         "why.", show="Background, not a trading signal"),
            ]),
            dict(id="what", chapter="What the COT report is", kind="cards", fixed=True,
                 heading="What the COT report is", segs=[
                     dict(say="C O T stands for Commitments of Traders. It's published by the C F T C, the Commodity "
                              "Futures Trading Commission, the US regulator for futures.",
                          show="COT = Commitments of Traders (CFTC)"),
                     dict(say="It shows how many contracts different groups of traders hold, long and short, in each "
                              "market.", show="Long and short positions by group"),
                     dict(say="It covers markets where twenty or more traders hold positions at or above the C F T C's "
                              "reporting levels.", show="Markets with 20+ large traders"),
                     dict(say="Those large reportable traders usually hold about seventy to ninety percent of open "
                              "interest. Open interest is the number of contracts still open.",
                          show="Reportables: usually 70-90% of open interest"),
                     dict(say="Everyone else, the smaller traders, are lumped together as non-reportable positions.",
                          show="Smaller traders = non-reportable"),
                 ]),
            dict(id="when", chapter="When it comes out", kind="flow", fixed=True,
                 heading="The COT timeline",
                 nodes=[("Tuesday", "Positions recorded"), ("Wed-Thu", "CFTC compiles"), ("Friday", "Out at 3:30 pm ET"),
                        ("Weekend", "Already 3 days old"), ("Holidays", "Can delay 1-2 days")],
                 segs=[
                     dict(upto=0, say="Here's the timing, and it's the most important thing to understand. The positions "
                                      "are recorded as of Tuesday."),
                     dict(upto=1, say="The C F T C then gathers and checks the data."),
                     dict(upto=2, say="The report is released on Friday, at 3:30 p.m. Eastern Time."),
                     dict(upto=3, say="So by the time you read it, the positions are already three days old. A lot can "
                                      "change between Tuesday and Friday."),
                     dict(upto=4, say="Federal holidays can push the release back by a day or two. Check the C F T C's "
                                      "release schedule."),
                     dict(upto=4, note="Friday afternoon report, Tuesday positions.",
                          say="The short version: the C O T report comes out Friday afternoon, but it shows positions as "
                              "of Tuesday."),
                 ]),
            dict(id="lag", chapter="The time lag in action", kind="flow", fixed=True,
                 heading="The lag in action (example)",
                 nodes=[("Tuesday", "Net long +150,000"), ("Wednesday", "Price falls hard"), ("Friday", "Report: +150,000"),
                        ("Next Friday", "Shows the selling"), ("Lesson", "Old news")],
                 segs=[
                     dict(upto=0, say="Let's see why that lag matters, with example numbers. On Tuesday, managed money "
                                      "holds a net long of one hundred fifty thousand contracts in our example market."),
                     dict(upto=1, say="On Wednesday, a surprise report hits and the price falls hard. Some of those funds "
                                      "may sell that same day."),
                     dict(upto=2, say="On Friday afternoon, the report comes out. It still shows the net long of one "
                                      "hundred fifty thousand, because it shows Tuesday."),
                     dict(upto=3, say="Any selling on Wednesday will only show up in the next report, a full week later."),
                     dict(upto=4, say="So a trader who reads Friday's number as today's crowd is reading old news. Always "
                                      "check what price did after Tuesday before you think about the positions."),
                     dict(upto=4, say="Example: if Wednesday's selling cut the net long to one hundred twenty thousand, next "
                                      "Friday's report would show a change of minus thirty thousand, a week after it happened."),
                     dict(upto=4, say="And if a holiday delays the release by a day or two, the data is even older by the time "
                                      "you see it. Think of it as last Tuesday's photo, not a live video."),
                     dict(upto=4, say="That's why the report works better for slow questions, like how positioning has changed "
                                      "over weeks or months, than for fast ones, like what to do tomorrow."),
                 ]),
            dict(id="types", chapter="Three report types", kind="compare", fixed=True,
                 heading="The three main COT reports",
                 cols=["Report", "Used for", "Trader groups"],
                 rows=[["Legacy", "All markets", "Commercial, Non-commercial"],
                       ["Disaggregated", "Physical commodities", "Producers, Swap Dealers, Managed Money"],
                       ["TFF", "Financial futures", "Dealers, Asset Managers, Leveraged Funds"]],
                 segs=[
                     dict(rows=0, say="The C F T C publishes several versions. Here are the three main ones."),
                     dict(rows=1, say="The Legacy report is the oldest. It splits traders into commercial and "
                                      "non-commercial, plus non-reportable."),
                     dict(rows=2, say="The Disaggregated report, published since September two thousand nine, covers "
                                      "physical commodities like oil, metals and grains, with more detailed groups."),
                     dict(rows=3, say="And the Traders in Financial Futures report, T F F, covers financial futures like "
                                      "stock indices, currencies and interest rates."),
                     dict(rows=3, say="Each comes in a futures-only version and a futures-and-options combined version. "
                                      "For commodities, this lesson focuses on the Disaggregated report."),
                 ]),
            dict(id="groups", chapter="The trader groups", kind="compare",
                 heading="Disaggregated report groups",
                 cols=["Group", "Who they are"],
                 rows=[["Producer/Merchant/Processor/User", "Firms that handle the real commodity"],
                       ["Swap Dealers", "Banks dealing in swaps, often hedging them"],
                       ["Managed Money", "Mostly CTAs, commodity pools, hedge funds"],
                       ["Other Reportables", "Other large traders"],
                       ["Non-reportable", "Smaller traders below reporting levels"]],
                 segs=[
                     dict(rows=0, say="Let's meet the groups in the Disaggregated report."),
                     dict(rows=1, say="Producers, merchants, processors and users are the firms that actually grow, mine, "
                                      "process or use the commodity. Think oil producers, refiners and grain merchants."),
                     dict(rows=2, say="Swap dealers are mostly banks that sell commodity swaps to clients, and use futures "
                                      "to manage that risk."),
                     dict(rows=3, say="Managed money is mostly commodity trading advisers, commodity pools and hedge "
                                      "funds. They're usually the speculators people talk about."),
                     dict(rows=4, say="Other reportables are large traders who don't fit the other groups."),
                     dict(rows=5, say="And non-reportable is everyone below the reporting levels, which includes most "
                                      "retail traders."),
                 ]),
            dict(id="netlong", chapter="Net position, worked", kind="compare", fixed=True,
                 heading="Managed money (example numbers)",
                 cols=["", "Last week", "This week", "Change"],
                 rows=[["Long contracts", "180,000", "200,000", "+20,000"],
                       ["Short contracts", "60,000", "50,000", "-10,000"],
                       ["Net (long - short)", "+120,000", "+150,000", "+30,000"]],
                 segs=[
                     dict(rows=0, say="Now the key calculation: the net position. Example numbers only, not real data."),
                     dict(rows=1, say="This week, managed money holds two hundred thousand long contracts in our example "
                                      "market, up from one hundred eighty thousand."),
                     dict(rows=2, say="And fifty thousand short contracts, down from sixty thousand."),
                     dict(rows=3, say="Net position is longs minus shorts. Two hundred thousand minus fifty thousand is a "
                                      "net long of one hundred fifty thousand. Last week it was one hundred twenty "
                                      "thousand."),
                     dict(rows=3, say="So the net long grew by thirty thousand contracts in a week. That tells you these "
                                      "funds added to bullish positions. It doesn't tell you what they'll do next."),
                 ]),
            dict(id="oishare", chapter="Size it vs open interest", kind="compare", fixed=True,
                 heading="Net vs open interest (example)",
                 cols=["", "Example number", "% of open interest"],
                 rows=[["Open interest", "1,000,000 contracts", "100%"],
                       ["Managed money net long", "150,000", "15%"],
                       ["Reportable traders' longs", "800,000", "80%"]],
                 segs=[
                     dict(rows=0, say="A raw number like one hundred fifty thousand doesn't mean much alone. Is that big "
                                      "or small? One way to judge it is against open interest."),
                     dict(rows=1, say="Open interest is the number of contracts still open. In our example market, it's "
                                      "one million contracts. All of these numbers are made up."),
                     dict(rows=2, say="Managed money's net long of one hundred fifty thousand, divided by one million, is "
                                      "fifteen percent of open interest."),
                     dict(rows=3, say="And if reportable traders hold eight hundred thousand of the longs, that's eighty "
                                      "percent, inside the C F T C's usual range of about seventy to ninety percent."),
                     dict(rows=3, say="Percentages make markets easier to compare, and they let you compare one market "
                                      "with its own history as open interest grows or shrinks. They're still context, not "
                                      "a signal."),
                     dict(rows=3, say="Example: if open interest grows to one million two hundred thousand and the net long "
                                      "stays at one hundred fifty thousand, its share falls to twelve and a half percent."),
                     dict(rows=3, say="Make it a habit: net position, divided by open interest, times one hundred. Write that "
                                      "percentage in your journal each week, next to what the price did."),
                     dict(rows=3, say="Also note which version you're reading. The futures-and-options combined report counts "
                                      "options delta-adjusted, so its numbers differ from futures-only. Compare like with like."),
                     dict(rows=3, say="If you're new to this, track one market's percentage for a few months first. You'll "
                                      "learn what's normal for that market before you call anything an extreme."),
                 ]),
            dict(id="commercials", chapter="Hedgers are not bears", kind="cards", fixed=True,
                 heading="Why commercials are often net short", segs=[
                     dict(say="Now a common misunderstanding. Producers and merchants are very often net short. Does that "
                              "mean they expect prices to fall?", show=None),
                     dict(say="Usually not. A producer who will sell oil or grain later sells futures now to lock in a "
                              "price. That's hedging, not a bet.", show="Producers sell futures to hedge"),
                     dict(say="Example numbers: commercials long one hundred twenty thousand and short two hundred eighty "
                              "thousand is a net short of one hundred sixty thousand contracts.",
                          show="Example: 120,000 - 280,000 = -160,000"),
                     dict(say="That big net short mostly reflects the physical business they're protecting. When prices "
                              "rise, producers often hedge more, so their net short can grow.",
                          show="Big net short = big physical business"),
                     dict(say="So never read a commercial net short as bearish betting.",
                          show="Hedging is not bearish betting"),
                 ]),
            dict(id="extreme", chapter="Positioning extremes", kind="cards", heading="Positioning extremes", segs=[
                dict(say="Some traders watch for extremes: managed money holding a very large net long or net short "
                         "compared with its own history.", show="Watch managed money vs its own history"),
                dict(say="The idea is that if almost everyone who wants to buy has already bought, there may be fewer "
                         "buyers left. It's an idea, not a rule.", show="Crowded trades: an idea, not a rule"),
                dict(say="Markets can stay crowded for a long time, and an extreme can become even more extreme.",
                     show="Extremes can get more extreme"),
                dict(say="So at most, positioning is context. It might make you more careful. It should never be the only "
                         "reason for a trade.", show="Context only, never the only reason"),
            ]),
            dict(id="limits", chapter="The honest limits", kind="cards", heading="What COT can't tell you", segs=[
                dict(say="Here are the honest limits of the C O T report.", show=None),
                dict(say="One: it's three days old when it's published, and weekly. It can't show what happened today.",
                     show="1. Three days old, and weekly"),
                dict(say="Two: the groups are judgment calls. C F T C staff classify each trader by their main "
                         "activity, so one firm's trades can land in a group that doesn't fit all of them.",
                     show="2. Groups are staff judgments"),
                dict(say="Three: it shows positions, not reasons. A short might be a hedge, part of a spread, or a "
                         "bet.", show="3. Positions, not reasons"),
                dict(say="Four: it doesn't predict the timing of anything. Even when positioning is extreme, it can't "
                         "tell you when a turn might come.", show="4. No timing information"),
            ]),
            dict(id="howto", chapter="How to read it weekly", kind="flow",
                 heading="A weekly COT routine",
                 nodes=[("Find", "Your market"), ("Pick", "Disaggregated"), ("Net", "Long minus short"),
                        ("Change", "vs last week"), ("Context", "Not a signal")],
                 segs=[
                     dict(upto=0, say="Here's a simple weekly routine. First, find your market on the C F T C's website, "
                                      "or on a charting tool that shows C O T data."),
                     dict(upto=1, say="Second, for a physical commodity, pick the Disaggregated report."),
                     dict(upto=2, say="Third, work out managed money's net position: longs minus shorts."),
                     dict(upto=3, say="Fourth, compare it with last week and with its own history. Is it growing, "
                                      "shrinking, or near an extreme?"),
                     dict(upto=4, say="And fifth, write it in your journal as context, next to what price did. Never as a "
                                      "signal on its own."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes people make with the C O T report.", show=None),
                dict(say="One: trading Friday's report as if it were today's news. It shows Tuesday.",
                     show="1. Treating it as today's data"),
                dict(say="Two: reading commercial shorts as a bearish bet.", show="2. Reading hedges as bets"),
                dict(say="Three: using it as a timing signal for entries.", show="3. Using it to time entries"),
                dict(say="Four: comparing different report types, like Legacy with Disaggregated, as if the groups were "
                         "the same.", show="4. Mixing up report types"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The COT report released Friday shows positions as of...",
                          options=["That Friday", "The previous Tuesday", "Last month"], answer=1, tag="TIMING"),
                     dict(text="Longs 200,000, shorts 50,000. The net position is...",
                          options=["+150,000", "+250,000", "-150,000"], answer=0, tag="NET POSITION"),
                     dict(text="Producers are heavily net short. That most likely means...",
                          options=["They expect a crash", "They are hedging", "The report is wrong"], answer=1,
                          tag="HEDGERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The C O T report released on Friday shows positions as of when? A, "
                             "that Friday. B, the previous Tuesday. Or C, last month.",
                          "The answer is B, the previous Tuesday.",
                          "The report comes out Friday at three thirty Eastern, with positions as of Tuesday, so it's "
                          "already three days old.") +
                       _q(1, "Question two. A group holds two hundred thousand longs and fifty thousand shorts. What's its "
                             "net position? A, plus one hundred fifty thousand. B, plus two hundred fifty thousand. Or C, "
                             "minus one hundred fifty thousand.",
                          "The answer is A, a net long of one hundred fifty thousand.",
                          "Net position is longs minus shorts. Two hundred thousand minus fifty thousand is one hundred "
                          "fifty thousand.") +
                       _q(2, "Question three. Producers are heavily net short. What does that most likely mean? A, they "
                             "expect a crash. B, they're hedging. Or C, the report is wrong.",
                          "The answer is B, they're hedging.",
                          "Producers sell futures to lock in prices for goods they'll sell later. It reflects their "
                          "business, not a bet.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The C O T report from the C F T C shows how different groups are positioned, long and short.",
                     show="COT: who holds what, by group"),
                dict(say="It comes out Friday at 3:30 p.m. Eastern, with positions as of Tuesday.",
                     show="Friday 3:30 pm ET, Tuesday data"),
                dict(say="For commodities, the Disaggregated report splits producers, swap dealers, managed money and "
                         "others.", show="Disaggregated: producers, swaps, funds"),
                dict(say="Net position is longs minus shorts. Commercial shorts are usually hedges.",
                     show="Net = long - short; hedges aren't bets"),
                dict(say="It's context, not a signal, and it can't time anything.", show="Context, not a signal"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next",
                 segs=_next("Commodity Seasonality and Weather")),
        ]),
    # ------------------------------------------------------------------ A-126  (topic 565)
    "a126_seasonality_weather": dict(
        code="A-126", track="A", series=SERIES, topics=[565], playlist=COMMODITIES,
        title="Commodity Seasonality and Weather",
        titles=["Commodity Seasonality and Weather: Natural Gas, Gasoline and Grains (Commodities Lesson 11)",
                "How Seasons and Weather Move Commodities: Heating Demand, Driving Season and Crop Cycles",
                "Seasonal Patterns in Commodities for Beginners, and Why They Are Not Guarantees"],
        thumb=("SEASONS", "& WEATHER", "IN COMMODITIES"), thumb_tag="COMMODITIES LESSON 11",
        thumb_setup="chop_filter", panel_tag="COMMODITIES\nlesson 11",
        level="Commodities Trading - lesson 11", seo_setup=None,
        extra_tags=["commodity seasonality", "natural gas seasonality", "gasoline driving season",
                    "grain growing season", "weather and commodities", "natural gas storage report",
                    "seasonal trading", "crop progress", "commodities trading"],
        hashtags=["#commodities", "#seasonality", "#naturalgas", "#learntotrade"],
        summary=("Lesson 11 of the Commodities Trading series from the ShinobiMaster Trading Academy. Learn why many "
                 "commodities follow seasonal cycles: the two natural gas demand peaks and the storage cycle, the US "
                 "summer driving season and refinery runs, and the grain calendar from planting to harvest, plus "
                 "how weather can override any seasonal tendency. Seasonality is a tendency, not a guarantee. "
                 "Education, not financial advice."),
        objectives=["Why commodities have seasons",
                    "Natural gas: two demand peaks",
                    "The gas storage build and draw",
                    "Gasoline and the driving season",
                    "The grain calendar and weather",
                    "Using seasonality safely, and a quiz"],
        facts_checked="2026-12-06",
        sources=[_EIA_GAS1, _EIA_GAS2, _EIA_PROD, _EIA_SUMMER, _CROP, _EIA_NGS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_STORAGE, noise=0.004, style="line",
                 segs=[
                     dict(upto=8, phase=1, label="AN EXAMPLE SEASONAL CYCLE",
                          say="A cold snap in January. A heat wave in July. A dry spell in the middle of the growing "
                              "season. Weather shows up in commodity prices in a way it never does in a share price."),
                     dict(upto=16, phase=1, label="AN EXAMPLE SEASONAL CYCLE",
                          say="Many commodities have seasons, because heating, driving and farming all follow the "
                              "calendar."),
                     dict(upto=25, phase=1, label="AN EXAMPLE SEASONAL CYCLE",
                          say="Welcome back to the Commodities Trading series. Today: seasonality and weather in "
                              "commodities, and why a seasonal pattern is never a promise."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why commodities have seasons at all.", show="Why commodities have seasons"),
                dict(say="Then natural gas, with its two demand peaks and its storage cycle.",
                     show="Natural gas: peaks and storage"),
                dict(say="Next, gasoline, the summer driving season, and refinery runs.",
                     show="Gasoline and the driving season"),
                dict(say="Then the grain calendar, from planting to harvest, and the role of weather.",
                     show="The grain calendar and weather"),
                dict(say="And finally, how to use seasonality safely, the common mistakes, and a quiz.",
                     show="Using it safely, mistakes, quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This lesson is education, not financial advice.", show="Education, not financial advice"),
                dict(say="Seasonality is a tendency, not a guarantee. Weather, supply shocks and news can override it "
                         "in any year.", show="Seasonality is a tendency, not a guarantee"),
                dict(say="Every chart here is an illustrative sketch, not real data.", show="Charts are illustrative"),
                dict(say="We covered calendar effects in general in our Seasonality and Calendar Effects playlist. Today is "
                         "about the physical seasons behind commodities.",
                     show="See also: Seasonality and Calendar Effects"),
            ]),
            dict(id="why", chapter="Why commodities have seasons", kind="cards",
                 heading="Why commodities have seasons", segs=[
                     dict(say="A share is a piece of a company. A commodity is a physical thing that gets used up. And "
                              "how much of it people use often depends on the time of year.",
                          show="Commodities are used up, often by season"),
                     dict(say="Demand side: people heat homes in winter, run air conditioning in summer, and drive more "
                              "in the summer months.", show="Demand: heating, cooling, driving"),
                     dict(say="Supply side: crops are planted, grown and harvested at set times, so supply arrives in big "
                              "batches.", show="Supply: crops arrive at harvest"),
                     dict(say="Storage sits in between. Stocks are built up when they're cheap and plentiful, and drawn "
                              "down when they're needed.", show="Storage: build up, then draw down"),
                     dict(say="Because everyone knows the calendar, a lot of the seasonal pattern is usually already in "
                              "the price. Surprises are what move it.", show="Known seasons are often priced in"),
                 ]),
            dict(id="gaspeaks", chapter="Natural gas: two peaks", kind="cards", fixed=True,
                 heading="Natural gas: two demand peaks", segs=[
                     dict(say="Natural gas has two demand peaks every year, according to the E I A.",
                          show="Two peaks a year (EIA)"),
                     dict(say="The biggest is in winter, usually January or February, when gas heats homes and "
                              "businesses.", show="WINTER: heating, the biggest (Jan/Feb)"),
                     dict(say="The E I A says residential and commercial gas use roughly triples from summer to winter.",
                          show="Home + business use about triples in winter"),
                     dict(say="A smaller peak comes in summer, usually July or August, because power plants burn gas to "
                              "make electricity for air conditioning.", show="SUMMER: power for cooling (Jul/Aug)"),
                     dict(say="Spring and fall, in between, are called the shoulder seasons, when demand is usually "
                              "lowest.", show="SHOULDER seasons: spring and fall"),
                 ]),
            dict(id="storage", chapter="The storage cycle", kind="pattern", path=_STORAGE, noise=0.004, style="line",
                 fixed=True, heading="GAS IN STORAGE (EXAMPLE SKETCH)",
                 marks=[dict(kind="text", x=1, y=0.62, text="BUILD: WARM MONTHS", color="up", phase=1),
                        dict(kind="text", x=8, y=0.20, text="DRAW: COLD MONTHS", color="down", phase=2)],
                 segs=[
                     dict(upto=8, phase=1,
                          say="Here's an illustrative sketch of gas in storage over two years. It's not real data. In the "
                              "warm months, more gas is produced than used, so storage builds up."),
                     dict(upto=13, phase=2,
                          say="In the cold months, heating demand is greater than supply, so gas is drawn out of storage."),
                     dict(upto=25, phase=2,
                          say="Then the cycle repeats. That's the pattern the E I A's weekly storage report tracks."),
                     dict(upto=25, phase=2,
                          say="Traders compare each week's change with last year and with the five year average. A build "
                              "that's much smaller than usual, or a draw that's much bigger, is a surprise."),
                 ]),
            dict(id="gasreport", chapter="The weekly gas report", kind="cards", fixed=True,
                 heading="The weekly gas storage report", segs=[
                     dict(say="The E I A's Weekly Natural Gas Storage Report usually comes out on Thursday at 10:30 a.m. "
                              "Eastern, for the week ending the previous Friday.",
                          show="Thursday 10:30 am ET (usually)"),
                     dict(say="It reports working gas in underground storage, in billion cubic feet, B c f, for the lower "
                              "forty eight states and by region.", show="Working gas in storage, in Bcf"),
                     dict(say="It compares the total with last year and with the five year average.",
                          show="vs last year and the 5-year average"),
                     dict(say="Holidays move it. For example, in Thanksgiving week twenty twenty six it came out on "
                              "Wednesday at noon. Check the E I A's schedule.",
                          show="Holidays move it: check EIA's schedule"),
                     dict(say="We went deeper on gas in the lesson Natural Gas: Weather, Storage and Volatility, in this "
                              "series.", show="More: the Natural Gas lesson"),
                 ]),
            dict(id="gasweek", chapter="Reading a storage week", kind="compare", fixed=True,
                 heading="A storage report, read (example)",
                 cols=["", "This week", "5-year average", "Difference"],
                 rows=[["Weekly change", "+60 Bcf", "+80 Bcf", "-20 Bcf"],
                       ["Total in storage", "3,000 Bcf", "3,100 Bcf", "-100 Bcf"]],
                 segs=[
                     dict(rows=0, say="Let's read one week of the gas storage report, with made-up numbers. These are not "
                                      "real or current figures."),
                     dict(rows=1, say="This week, storage rose by sixty billion cubic feet. In the same week, the five "
                                      "year average build was eighty. So the build was twenty smaller than usual."),
                     dict(rows=2, say="Total storage is three thousand B c f, against a five year average of three thousand "
                                      "one hundred. That's one hundred below normal, about three percent."),
                     dict(rows=2, say="A smaller build than usual, with storage already below average, points to a tighter "
                                      "market than normal for the season. A bigger build would point the other way."),
                     dict(rows=2, say="Do the same check against last year, which the report also shows. And remember, "
                                      "traders have usually guessed the number already, so the price reacts to how far the "
                                      "real number lands from their guesses."),
                     dict(rows=2, say="Then think about the season. A build in the warm months is normal, and so is a draw in "
                                      "the cold months. It's the size compared with normal that matters."),
                     dict(rows=2, say="Example: if next week's build is one hundred twenty B c f against an average of eighty, "
                                      "the gap to normal would shrink by forty, to sixty below average."),
                     dict(rows=2, say="One week doesn't make a trend. Watch how the difference from the five year average "
                                      "changes over several weeks."),
                     dict(rows=2, say="So reading it is quick: the weekly change against average, the total against average, "
                                      "and the total against last year. Three comparisons, every report."),
                 ]),
            dict(id="weather", chapter="Weather beats the calendar", kind="compare",
                 heading="When weather beats the calendar",
                 cols=["Surprise", "What tends to happen"],
                 rows=[["Colder winter than expected", "More heating demand, bigger draws"],
                       ["Mild winter", "Less heating, storage stays fuller"],
                       ["Summer heat wave", "More power demand for cooling"],
                       ["Hurricane in the Gulf", "Can disrupt output and refineries"]],
                 segs=[
                     dict(rows=0, say="The calendar tells you what usually happens. The weather decides what actually "
                                      "happens. These are tendencies, not rules."),
                     dict(rows=1, say="A colder winter than expected tends to mean more heating demand and bigger draws "
                                      "from storage."),
                     dict(rows=2, say="A mild winter can do the opposite, and leave storage fuller than usual."),
                     dict(rows=3, say="A strong summer heat wave can lift demand for gas-fired power."),
                     dict(rows=4, say="And a hurricane can disrupt oil and gas production and refineries along the coast. "
                                      "That's why traders watch weather forecasts so closely."),
                 ]),
            dict(id="gasoline", chapter="Gasoline and driving", kind="cards", fixed=True,
                 heading="Gasoline and the driving season", segs=[
                     dict(say="Oil products have seasons too. The E I A describes the US summer driving season as running "
                              "roughly from May to September.", show="Summer driving season: about May-Sep"),
                     dict(say="More driving means more gasoline demand, so gasoline inventories tend to fall in summer and "
                              "recover in winter.", show="Gasoline stocks: fall in summer"),
                     dict(say="Refineries tend to run hardest from May to September to keep up.",
                          show="Refineries run hardest May-Sep"),
                     dict(say="Distillates, like heating oil and diesel, have the opposite pattern: their demand peaks in "
                              "fall and winter.", show="Heating oil/diesel: peaks fall/winter"),
                     dict(say="The weekly E I A oil report, usually on Wednesday at 10:30 a.m. Eastern, tracks these stocks. "
                              "Holidays move it.", show="EIA oil report: usually Wed 10:30 am ET"),
                 ]),
            dict(id="grains", chapter="The grain calendar", kind="flow", fixed=True,
                 heading="The US grain calendar (general)",
                 nodes=[("Spring", "Planting"), ("Summer", "Growing, weather risk"), ("Fall", "Harvest"),
                        ("Winter", "Storage, South America"), ("Reports", "Crop Progress Apr-Nov")],
                 segs=[
                     dict(upto=0, say="Now grains. In the US, corn and soybeans are mostly planted in spring. Exact dates "
                                      "vary by state."),
                     dict(upto=1, say="Over the summer, the crop grows, and the weather matters most. Heat and dryness at "
                                      "key moments can shrink the harvest. The twenty twelve US drought is a famous example."),
                     dict(upto=2, say="In the fall, the harvest comes in. Corn and soybean harvest is usually close to "
                                      "complete by October or November."),
                     dict(upto=3, say="After harvest, the focus moves to storage, demand, and crops grown in the southern "
                                      "half of the world, where the seasons are reversed."),
                     dict(upto=4, say="The U S D A tracks the US season in its weekly Crop Progress report, from April to "
                                      "November."),
                 ]),
            dict(id="weatherpremium", chapter="Weather premium", kind="cards", heading="The weather premium idea",
                 segs=[
                     dict(say="Here's an idea you'll hear from grain traders: the weather premium.", show=None),
                     dict(say="Before and during the growing season, nobody knows how big the crop will be, so prices can "
                              "carry extra value for the risk of bad weather.", show="Uncertain crop = risk built into price"),
                     dict(say="If the weather turns out fine, that extra value can fade. If it turns bad, prices can jump.",
                          show="Good weather: it fades. Bad: prices jump"),
                     dict(say="It's a way of thinking, not a rule. Some years the opposite happens, and that's exactly "
                              "why you need a stop and a small size.", show="A way of thinking, not a rule"),
                 ]),
            dict(id="average", chapter="What an average hides", kind="compare", fixed=True,
                 heading="A seasonal average (example)",
                 cols=["Year", "Example move, June to July"],
                 rows=[["Year 1", "+8%"], ["Year 2", "+6%"], ["Year 3", "-4%"], ["Year 4", "+10%"], ["Year 5", "-5%"],
                       ["Average", "+3%, but down in 2 of 5 years"]],
                 segs=[
                     dict(rows=0, say="Seasonal charts usually show an average. Here's what an average can hide. These are "
                                      "made-up moves for one market, over five example years."),
                     dict(rows=3, say="In years one and two, the price rose eight and six percent from June to July. In "
                                      "year three, it fell four percent."),
                     dict(rows=5, say="In year four it rose ten percent, and in year five it fell five."),
                     dict(rows=6, say="Add them up and divide by five, and the average is plus three percent. A seasonal "
                                      "chart would show a neat rise."),
                     dict(rows=6, say="But the price fell in two of the five years, and the worst year lost more than the "
                                      "average gained. If you had traded the average, those were real losing trades."),
                     dict(rows=6, say="So when you see a seasonal average, ask three questions. How many years is it "
                                      "based on? How many years went the other way? And how bad were those years?"),
                     dict(rows=6, say="Notice the spread too: from plus ten to minus five. That fifteen point range is far "
                                      "bigger than the three percent average."),
                     dict(rows=6, say="Some seasonal tools also show the share of years that went up. Here it's three of five, "
                                      "sixty percent, which is not much better than a coin flip."),
                     dict(rows=6, say="And with only five years, one unusual year can swing the average a lot. Drop year four, "
                                      "and the average falls to plus one and a quarter percent."),
                     dict(rows=6, say="A seasonal tendency can still be useful as context, as long as you've seen the bad years "
                                      "too. Size a seasonal idea like any other trade, with a stop and small size."),
                 ]),
            dict(id="safely", chapter="Using seasonality safely", kind="flow",
                 heading="Using seasonality safely",
                 nodes=[("Context", "Not a signal"), ("Check", "Today's supply"), ("Forecast", "Weather outlook"),
                        ("Price", "Your setup"), ("Risk", "Stop and size")],
                 segs=[
                     dict(upto=0, say="So how do you use seasonality without being fooled by it? First, treat it as "
                                      "background context, never a signal on its own."),
                     dict(upto=1, say="Second, check this year's supply. Is storage above or below normal? Is the crop "
                                      "ahead or behind?"),
                     dict(upto=2, say="Third, check the weather outlook. This year's weather matters more than the "
                                      "average year."),
                     dict(upto=3, say="Fourth, wait for your own price action setup, like the ones in our Price Action "
                                      "Masterclass playlist."),
                     dict(upto=4, say="And fifth, set your stop and size before you enter, because the season can be "
                                      "wrong this year."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the seasonality mistakes traders make most often.", show=None),
                dict(say="One: buying or selling just because of the calendar date.", show="1. Trading the date alone"),
                dict(say="Two: ignoring this year's weather and storage, and trusting the average year.",
                     show="2. Ignoring this year's conditions"),
                dict(say="Three: forgetting that a known season is often already in the price.",
                     show="3. Forgetting it's priced in"),
                dict(say="Four: trusting a seasonal chart from a few years of data. A few years can show a pattern that "
                         "isn't really there.", show="4. Trusting too little data"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Natural gas has its BIGGEST demand peak in...",
                          options=["Spring", "Winter", "Fall"], answer=1, tag="GAS PEAKS"),
                     dict(text="US gasoline inventories tend to fall during...",
                          options=["Summer", "Winter", "Never"], answer=0, tag="DRIVING SEASON"),
                     dict(text="A seasonal pattern is best treated as...",
                          options=["A sure thing", "A trade signal", "Background context"], answer=2, tag="SEASONALITY"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. When does natural gas have its biggest demand peak? A, spring. B, "
                             "winter. Or C, fall.",
                          "The answer is B, winter.",
                          "Heating demand makes winter the biggest peak. A smaller one comes in summer, for air "
                          "conditioning.") +
                       _q(1, "Question two. When do US gasoline inventories tend to fall? A, in summer. B, in winter. Or C, "
                             "never.",
                          "The answer is A, in summer.",
                          "The summer driving season, roughly May to September, lifts gasoline demand, so stocks tend to "
                          "fall.") +
                       _q(2, "Question three. How is a seasonal pattern best treated? A, as a sure thing. B, as a trade "
                             "signal. Or C, as background context.",
                          "The answer is C, background context.",
                          "Seasonality is a tendency, not a guarantee. Weather and news can override it in any year.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Commodities have seasons because heating, driving and farming follow the calendar.",
                     show="Heating, driving, farming"),
                dict(say="Natural gas peaks in winter, with a smaller summer peak. Storage builds in warm months and "
                         "draws in cold ones.", show="Gas: winter peak; build then draw"),
                dict(say="Gasoline demand peaks in the summer driving season, roughly May to September.",
                     show="Gasoline: summer driving season"),
                dict(say="Grains are planted in spring, grow in summer, and are harvested in fall. Summer weather is the "
                         "big risk.", show="Grains: summer weather is key"),
                dict(say="Seasonality is a tendency, not a guarantee. Weather can override it.",
                     show="A tendency, not a guarantee"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next",
                 segs=_next("Building a Commodity Trading Plan")),
        ]),
    # ------------------------------------------------------------------ A-127  (topic 566) SERIES FINALE
    "a127_commodity_trading_plan": dict(
        code="A-127", track="A", series=SERIES, topics=[566], playlist=COMMODITIES,
        title="Building a Commodity Trading Plan",
        titles=["Building a Commodity Trading Plan: Contracts, Sizing, Reports and Delivery (Commodities Lesson 12)",
                "How to Build a Commodity Futures Trading Plan, Step by Step (Series Finale)",
                "Commodity Trading Plan for Beginners: Pick a Market, Size by Ticks, Respect the Calendar"],
        thumb=("YOUR", "COMMODITY", "TRADING PLAN"), thumb_tag="COMMODITIES LESSON 12",
        thumb_setup="sr_bounce", panel_tag="COMMODITIES\nlesson 12",
        level="Commodities Trading - lesson 12", seo_setup=None,
        extra_tags=["commodity trading plan", "futures trading plan", "position sizing futures",
                    "micro crude oil futures", "micro gold futures", "commodity report calendar",
                    "first notice day", "risk management futures", "commodities trading"],
        hashtags=["#commodities", "#tradingplan", "#futurestrading", "#learntotrade"],
        summary=("The finale of the Commodities Trading series from the ShinobiMaster Trading Academy. Put the whole "
                 "series together into one written plan: choose a market and contract size, size every trade from "
                 "the stop and the tick value, build a weekly report calendar (EIA, USDA, COT, OPEC+), handle "
                 "rolls and first notice day, and review your results. All numbers are illustrative. Education, "
                 "not financial advice."),
        objectives=["The parts of a commodity trading plan",
                    "Choosing a market and contract size",
                    "Sizing from the stop and tick value",
                    "A weekly report calendar",
                    "Rolls, first notice day and delivery",
                    "Rules, review and a final quiz"],
        facts_checked="2026-12-06",
        sources=[_EXPIRY, _ROLL, _EIA_WPSR, _COT_SCHED, _WASDE, _OPEC],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_UPTREND, noise=0.012,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Over this series, we've covered metals, energy, grains, softs, livestock, the futures curve, "
                              "the C O T report and the seasons."),
                     dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Knowledge on its own doesn't protect your account. A written plan does, because it decides "
                              "your actions before the market starts moving."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to the final lesson of the Commodities Trading series. Today, we build a complete "
                              "commodity trading plan, step by step."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for the plan.", show=None),
                dict(say="First, the parts every commodity trading plan needs.", show="The parts of a plan"),
                dict(say="Then how to choose one market, and the right contract size for your account.",
                     show="Choosing a market and contract size"),
                dict(say="Next, sizing every trade from your stop and the tick value, with worked numbers.",
                     show="Sizing from the stop"),
                dict(say="Then a weekly report calendar, and how to handle rolls and first notice day.",
                     show="Report calendar, rolls, delivery"),
                dict(say="And finally, rules for bad days, a review routine, and a final quiz.",
                     show="Rules, review, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start", segs=[
                dict(say="This is education, not financial advice. Nobody can guarantee profits, and futures can lose "
                         "you more than you expect.", show="Education, not financial advice"),
                dict(say="Every number in this lesson is an illustrative example. Your account, your stop and your limits "
                         "will be different.", show="All numbers are examples"),
                dict(say="Margins are set by the exchange and your broker and change often. Check your broker.",
                     show="Margins change: check your broker"),
                dict(say="And the plan should be tested on a demo account first, before real money.",
                     show="Test the plan on a demo first"),
            ]),
            dict(id="parts", chapter="The parts of a plan", kind="compare",
                 heading="The parts of a commodity plan",
                 cols=["Part", "The question it answers"],
                 rows=[["Market", "Which one contract will I trade?"],
                       ["Setup", "What must I see before I enter?"],
                       ["Risk", "How much can I lose per trade?"],
                       ["Calendar", "Which reports and dates matter?"],
                       ["Expiry", "When do I roll or exit?"],
                       ["Review", "How will I learn from results?"]],
                 segs=[
                     dict(rows=0, say="A commodity plan answers six questions, in writing, before you trade."),
                     dict(rows=1, say="Market: which one contract will you trade? Not five. One, to start."),
                     dict(rows=2, say="Setup: what exactly must you see on the chart before you enter?"),
                     dict(rows=3, say="Risk: how much can you lose on one trade, and in one day?"),
                     dict(rows=4, say="Calendar: which reports and dates matter for your market?"),
                     dict(rows=5, say="Expiry: when will you roll or exit before delivery?"),
                     dict(rows=6, say="And review: how will you record and learn from every trade? Let's build each "
                                      "part."),
                 ]),
            dict(id="market", chapter="Choose one market", kind="cards", heading="Step 1: choose one market", segs=[
                dict(say="Start with one market. Each one has its own hours, reports, tick value and personality.",
                     show="One market, learned deeply"),
                dict(say="Ask: is it liquid, with tight spreads and steady volume? Busy contracts are usually cheaper to "
                         "trade.", show="Liquid: tight spreads, steady volume"),
                dict(say="Ask: are its hours a good fit for your day? Grains and softs have short sessions. Metals and "
                         "energy trade nearly around the clock.", show="Do its hours fit your day?"),
                dict(say="Ask: can your account handle its tick value? That's the next step, and it decides a lot.",
                     show="Can your account handle the tick value?"),
                dict(say="Go back to the earlier lessons of this series for each market's specs and drivers.",
                     show="Specs: see the earlier lessons"),
            ]),
            dict(id="sizes", chapter="Standard or micro", kind="compare", fixed=True,
                 heading="Standard vs smaller (check CME)",
                 cols=["Market", "Standard", "Smaller", "Settles (smaller)"],
                 rows=[["Gold", "GC: $10 a tick", "MGC: $1 a tick", "Physical"],
                       ["Crude oil", "CL: $10 a tick", "MCL: $1 a tick", "Cash"],
                       ["Natural gas", "NG: $10 a tick", "QG: $12.50 a tick", "Cash"],
                       ["Corn", "ZC: $12.50 a tick", "None in this series", "-"]],
                 segs=[
                     dict(rows=0, say="Some markets have smaller contracts, which make sizing much easier. Here are "
                                      "examples from C M E. Specs can change, so check C M E."),
                     dict(rows=1, say="Gold: the standard contract is ten dollars a tick. Micro gold is one dollar a "
                                      "tick, and it's physically delivered too."),
                     dict(rows=2, say="Crude oil: ten dollars a tick for standard crude, one dollar for Micro W T I, which "
                                      "is cash settled."),
                     dict(rows=3, say="Natural gas is a trap. E-mini gas is a quarter of the size, but its tick is coarser, "
                                      "so one tick is worth twelve fifty, more than standard gas's ten dollars."),
                     dict(rows=4, say="And corn has no micro contract covered in this series, so its smallest risk step is "
                                      "twelve fifty a tick."),
                 ]),
            dict(id="sizing", chapter="Sizing from the stop", kind="compare", fixed=True,
                 heading="Max risk $200 per trade (example)",
                 cols=["Contract", "Stop", "Risk per contract", "Contracts"],
                 rows=[["Micro WTI (MCL)", "$0.50 = 50 ticks", "$50", "4"],
                       ["Crude (CL)", "$0.50 = 50 ticks", "$500", "0 (too big)"],
                       ["Micro gold (MGC)", "$10 = 100 ticks", "$100", "2"],
                       ["Gold (GC)", "$10 = 100 ticks", "$1,000", "0 (too big)"],
                       ["Corn (ZC)", "4 cents = 16 ticks", "$200", "1"]],
                 segs=[
                     dict(rows=0, say="Now the most important step: sizing. Example numbers: a twenty thousand dollar "
                                      "account, risking one percent, which is two hundred dollars per trade."),
                     dict(rows=1, say="Micro W T I with a fifty cent stop. Fifty ticks times one dollar is fifty dollars "
                                      "per contract. Two hundred divided by fifty is four contracts."),
                     dict(rows=2, say="Standard crude with the same stop is five hundred dollars per contract. That's more "
                                      "than the whole limit, so the answer is zero contracts."),
                     dict(rows=4, say="Micro gold with a ten dollar stop is a hundred ticks, one hundred dollars, so two "
                                      "contracts. Standard gold would be a thousand dollars. Too big."),
                     dict(rows=5, say="Corn with a four cent stop is sixteen ticks, times twelve fifty, two hundred "
                                      "dollars. Exactly one contract."),
                     dict(rows=5, say="Notice the rule: stop first, then size. If one contract is too big for your limit, "
                                      "the trade is too big. You never widen the limit to fit the contract."),
                 ]),
            dict(id="loss", chapter="An honest loss", kind="pattern", path=_LOSS, noise=0.012, fixed=True,
                 heading="AN EXAMPLE LOSING TRADE",
                 marks=[dict(kind="hline", y=0.60, label="BUY MCL 70.00 (EXAMPLE)", color="entry", x0=9.5, phase=1),
                        dict(kind="hline", y=0.44, label="STOP 69.50", color="stop", x0=9.5, phase=1),
                        dict(kind="arrow", at=21, where="low", text="STOPPED: 4 x -$50 = -$200", dx=-9, dy=0.1,
                             color="stop", phase=2)],
                 segs=[
                     dict(upto=11, phase=1,
                          say="Here's an illustrative trade, not a real market. Four Micro W T I contracts bought at an "
                              "example seventy dollars, with a stop at sixty nine fifty."),
                     dict(upto=19, phase=1,
                          say="The setup looked fine, but the price turned and started to fall."),
                     dict(upto=26, phase=2,
                          say="The stop was hit. Four contracts times fifty dollars is a loss of two hundred dollars, "
                              "before costs and slippage. Exactly the planned amount, or close to it."),
                     dict(upto=26, phase=2,
                          say="That's a plan working, not failing. A planned, sized loss is part of trading. An unplanned "
                              "loss that's ten times bigger is what ends accounts."),
                 ]),
            dict(id="calendar", chapter="Your report calendar", kind="compare", fixed=True,
                 heading="A weekly report calendar (ET)",
                 cols=["Report", "Usually", "Markets"],
                 rows=[["API inventories", "Tuesday about 4:30 pm", "Crude, products"],
                       ["EIA oil report", "Wednesday 10:30 am", "Crude, gasoline"],
                       ["EIA gas storage", "Thursday 10:30 am", "Natural gas"],
                       ["USDA (WASDE etc.)", "Noon, on set days", "Grains, softs, meat"],
                       ["COT report", "Friday 3:30 pm", "All futures"],
                       ["OPEC+ meetings", "Set dates, can change", "Crude oil"]],
                 segs=[
                     dict(rows=0, say="Step three: your calendar. Here are the regular reports from this series. Holidays "
                                      "move them, so check each source."),
                     dict(rows=2, say="For oil: the industry A P I numbers come out on Tuesday evening, and the official E I "
                                      "A report follows on Wednesday morning at ten thirty. They don't always agree."),
                     dict(rows=3, say="For natural gas: the E I A storage report, usually Thursday at ten thirty."),
                     dict(rows=4, say="For grains: the U S D A's big reports, usually at noon Eastern. Check the U S D A "
                                      "calendar for this year's dates."),
                     dict(rows=5, say="For everyone: the C O T report, Friday afternoon, with Tuesday's positions."),
                     dict(rows=6, say="And for oil: O P E C plus meetings. O P E C plus can change its output targets at any "
                                      "meeting, so check O P E C's press releases."),
                 ]),
            dict(id="rules", chapter="Report-day rules", kind="cards", heading="Rules for report days", segs=[
                dict(say="Now write down what you'll do around those reports. Here are some example rules.", show=None),
                dict(say="Example rule one: no new trades in the last few minutes before a big report in my market.",
                     show="No new entries just before my report"),
                dict(say="Example rule two: if I hold through a report, my size is small enough that a gap past my stop "
                         "won't break my daily limit.", show="Holding through? Size for a gap"),
                dict(say="Example rule three: after the report, I wait for the first move to settle before I look for a "
                         "setup.", show="After the report, let it settle"),
                dict(say="Your rules can differ. What matters is that they're written before the day starts, not "
                         "invented in the moment.", show="Written before, not made up during"),
            ]),
            dict(id="expiry", chapter="Rolls and first notice", kind="flow", fixed=True,
                 heading="Rolls and first notice day",
                 nodes=[("Calendar", "Note FND and LTD"), ("Broker", "Check cut-off"), ("Decide", "Roll or exit"),
                        ("Act early", "Before the rush"), ("Cash or not", "Know settlement")],
                 segs=[
                     dict(upto=0, say="Step four: expiry. For every contract you trade, write down its first notice day and "
                                      "last trading day. C M E and I C E list them in their product calendars."),
                     dict(upto=1, say="Then check your broker's cut-off. Many brokers make you exit before first notice day, "
                                      "and the exact rule is broker-specific."),
                     dict(upto=2, say="Decide in advance: will you roll into the next month, or simply close the trade?"),
                     dict(upto=3, say="Act early, while the expiring month is still liquid. Most traders close or roll "
                                      "before delivery."),
                     dict(upto=4, say="And know your settlement type. Micro W T I and E-mini gas are cash settled. Standard "
                                      "crude, natural gas, metals and grains are physically delivered."),
                 ]),
            dict(id="limitsrules", chapter="Daily and weekly limits", kind="cards", fixed=True,
                 heading="Account limits (example numbers)", segs=[
                     dict(say="Step five: limits for the whole account, not just one trade. Example numbers on a twenty "
                              "thousand dollar account.", show=None),
                     dict(say="Example daily loss limit: three percent, or six hundred dollars. That's three full losing "
                              "trades at two hundred each. Then you stop for the day.",
                          show="Daily limit: 3% = $600, then stop"),
                     dict(say="Example weekly loss limit: six percent, or twelve hundred dollars. Then you stop and review "
                              "before the next week.", show="Weekly limit: 6% = $1,200, then review"),
                     dict(say="Correlated markets count together. Crude and gasoline, or corn and soybeans, can move "
                              "together, so two trades can be one big bet.", show="Correlated trades count as one bet"),
                     dict(say="We covered loss limits and drawdown in depth in our Risk and Trading Psychology playlist.",
                          show="More: Risk & Trading Psychology"),
                 ]),
            dict(id="review", chapter="Review and journal", kind="cards", heading="Step 6: review and journal",
                 segs=[
                     dict(say="The last part of the plan is the review. Without it, you repeat the same mistakes.",
                          show=None),
                     dict(say="For every trade, record the market, contract month, entry, stop, target, size and the "
                              "result in money and in R.", show="Record: entry, stop, size, result"),
                     dict(say="Note the context too: was there a report that day? What did the curve and the C O T report "
                              "look like? What season is it?", show="Note reports, curve, COT, season"),
                     dict(say="Once a week, look for patterns. Do you lose more on report days? In one market? At one "
                              "time of day?", show="Weekly: look for patterns"),
                     dict(say="Then change one rule at a time, and test it on a demo before using it with real money.",
                          show="Change one rule at a time"),
                 ]),
            dict(id="sample", chapter="A sample plan, filled in", kind="compare", fixed=True,
                 heading="A sample plan (example only)",
                 cols=["Part", "Example entry"],
                 rows=[["Market", "Micro WTI (MCL), one market only"],
                       ["Setup", "My written price action setup only"],
                       ["Risk", "$200 a trade; 50-tick stop = 4 contracts"],
                       ["Calendar", "No new entries just before EIA Wednesday"],
                       ["Expiry", "Roll early; MCL is cash settled"],
                       ["Review", "Journal daily, review every Friday"]],
                 segs=[
                     dict(rows=0, say="Let's put all six parts together into one example plan, filled in. This is an "
                                      "example to learn from, not a plan to copy."),
                     dict(rows=1, say="Market: Micro W T I only. One dollar a tick fits a twenty thousand dollar example "
                                      "account, and its hours fit most days."),
                     dict(rows=2, say="Setup: only the price action setup I've written down and practised. Nothing else "
                                      "counts as a reason to trade."),
                     dict(rows=3, say="Risk: two hundred dollars a trade. With a fifty tick stop, that's four contracts, "
                                      "as we worked out earlier."),
                     dict(rows=4, say="Calendar: no new entries just before the E I A oil report on Wednesday morning, and "
                                      "the report-day rules we wrote."),
                     dict(rows=5, say="Expiry: roll well before the last trading day, which for Micro W T I is one business "
                                      "day before standard crude's. It settles in cash, so there's no delivery, but check "
                                      "your broker anyway."),
                     dict(rows=6, say="Review: journal every trade the same day, and review the week every Friday. Your "
                                      "own plan will look different, and that's the point. Write yours down."),
                     dict(rows=6, say="Notice what isn't in it: no prediction about where oil is going. A plan is about what "
                                      "you will do, not what the market will do."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common plan mistakes", segs=[
                dict(say="Here are the plan mistakes that cost commodity traders most.", show=None),
                dict(say="One: trading a contract that's too big for the account, because it's the famous one.",
                     show="1. A contract too big for the account"),
                dict(say="Two: forgetting about first notice day until the broker closes the trade for you.",
                     show="2. Forgetting first notice day"),
                dict(say="Three: no plan for report days.", show="3. No plan for report days"),
                dict(say="Four: trading many markets at once, before learning one.", show="4. Too many markets at once"),
                dict(say="Five: a plan that only lives in your head. If it isn't written, it isn't a plan.",
                     show="5. A plan that isn't written down"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Max risk $200. MCL stop of 50 ticks ($1 a tick). How many contracts?",
                          options=["2", "4", "10"], answer=1, tag="SIZING"),
                     dict(text="One contract's stop risk is bigger than your limit. You should...",
                          options=["Skip the trade", "Raise the limit", "Remove the stop"], answer=0, tag="TOO BIG"),
                     dict(text="Which of these is CASH settled?",
                          options=["Standard crude (CL)", "Micro WTI (MCL)", "Corn (ZC)"], answer=1, tag="SETTLEMENT"),
                 ],
                 segs=(_q(0, "Final quiz. Question one. Your maximum risk is two hundred dollars. Micro W T I with a fifty "
                             "tick stop, at one dollar a tick. How many contracts? A, two. B, four. Or C, ten.",
                          "The answer is B, four contracts.",
                          "Fifty ticks times one dollar is fifty dollars per contract. Two hundred divided by fifty is "
                          "four.") +
                       _q(1, "Question two. The stop risk on just one contract is bigger than your limit. What should you "
                             "do? A, skip the trade. B, raise the limit. Or C, remove the stop.",
                          "The answer is A, skip the trade, or find a smaller contract.",
                          "The limit comes first. If one contract doesn't fit, the trade is too big for this account.") +
                       _q(2, "Question three. Which of these is cash settled? A, standard crude. B, Micro W T I. Or C, "
                             "corn.",
                          "The answer is B, Micro W T I.",
                          "Micro W T I settles in cash to the standard crude final settlement price. Standard crude and "
                          "corn are physically delivered.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap the plan.", show=None),
                dict(say="Pick one liquid market whose hours and tick value fit you.", show="1. One market that fits you"),
                dict(say="Size from the stop: stop ticks times tick value must fit your limit, or you skip.",
                     show="2. Stop first, then size"),
                dict(say="Keep a weekly calendar of E I A, U S D A, C O T and O P E C plus dates, with written report-day "
                         "rules.", show="3. A report calendar and rules"),
                dict(say="Know first notice day, your broker's cut-off, and cash versus physical settlement.",
                     show="4. Know expiry and settlement"),
                dict(say="Set daily and weekly limits, journal every trade, and review once a week.",
                     show="5. Limits, journal, weekly review"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="Thank you", segs=[
                dict(say="That's the end of the Commodities Trading series. You've gone from what a commodity is all the "
                         "way to a complete trading plan. Thank you for learning with us.",
                     show="End of the Commodities Trading series"),
                dict(say="Next, go deeper on protecting your account in the Risk and Trading Psychology playlist, and on "
                         "chart setups in the Price Action Masterclass playlist.",
                     show="Next: Risk & Psychology + Price Action"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you in the next lesson"),
            ]),
        ]),
}
