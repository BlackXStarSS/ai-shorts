"""lessons_part_a24.py - A-128 .. A-133 of the ShinobiMaster Trading Academy (indices series, button-only).
Added Dec 6, 2026. Plan: artifacts/.metadata/lesson_kit/SERIES_PLAN.md. Every lesson has series="indices".

A-128 What a Stock Index Is                            (topic 567)
A-129 How Indices Are Weighted: Market Cap vs Price    (topic 568)
A-130 The S&P 500: How It Works                        (topic 569)
A-131 The Nasdaq-100 and Tech Concentration            (topic 570)
A-132 The Dow and the Russell 2000                     (topic 571)
A-133 Index ETFs and Index Futures: SPY, QQQ, ES, NQ   (topic 572)

Real-world facts come only from artifacts/.metadata/lesson_kit/INDICES_FACTS.md (checked 2026-12-06).
Every index level, price and company in these lessons is an ILLUSTRATIVE example, never a real or current
value. Every example number was checked in Python (Decimal) on 2026-12-06. Button-only lessons: they never
cite main-course lesson codes, only playlists ("our Start Here lessons", "our Futures Trading playlist").
"""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

INDICES = "Stock Indices Trading"
SERIES = "indices"

# ---------------------------------------------------------------- sources (all from INDICES_FACTS.md)
_SPX_METH = ("S&P DJI - S&P U.S. Indices Methodology (Jul 2026)", "https://file.hanaw.com/download/etn/700037_B.pdf")
_SPX_PAGE = ("S&P Dow Jones Indices - S&P 500", "https://www.spglobal.com/spdji/en/indices/equity/sp-500/")
_INVESCO_IPO = ("Invesco - Major US equity indexes and IPOs",
                "https://www.invesco.com/apac/en/institutional/insights/etf/major-us-equity-indexes-ipo-treatments.html")
_NDX_METH = ("Nasdaq - Nasdaq-100 Index Methodology", "https://indexes.nasdaq.com/docs/Methodology_NDX.pdf")
_NDX_FAQ = ("Nasdaq - 2026 Nasdaq-100 changes FAQ", "https://indexes.nasdaqomx.com/docs/2026_NDX_Changes_FAQ.pdf")
_NDX_NEWS = ("Nasdaq - Nasdaq-100 methodology update (May 2026)",
             "https://www.nasdaq.com/newsroom/nasdaq100-index-methodology-update-why-now")
_NDX_RECON = ("Nasdaq - 2025 Nasdaq-100 annual reconstitution", "https://www.nasdaq.com/2025-Nasdaq-100-Annual-Reconstitution")
_CME_YM = ("CME Group - E-mini Dow product overview", "https://www.cmegroup.com/education/lessons/e-mini-dow-product-overview")
_SPDJI_MATH = ("S&P DJI - Index Mathematics Methodology",
               "https://www.spice-indices.com/idpfiles/spice-assets/resources/public/documents/methodology-index-math.pdf")
_CNBC_DOW = ("CNBC - How Dow members are chosen (Feb 2024)",
             "https://www.cnbc.com/2024/02/21/walgreens-earns-a-unwanted-title-as-its-booted-from-the-dow-whats-behind-the-decision.html")
_CME_RUSSELL = ("CME Group - The 2026 Russell reconstitution",
                "https://www.cmegroup.com/articles/2026/the-2026-russell-reconstitution.html")
_FTSE_DEC = ("FTSE Russell - December 2026 reconstitution release",
             "https://markets.ft.com/data/announce/full?dockey=600-202612010845PR_NEWS_USPRX____LN08629-1")
_FTSE_SA = ("FTSE Russell - Looking ahead to the Dec 2026 recon",
            "https://seekingalpha.com/article/4957458-looking-ahead-december-2026-russell-us-indexes-reconstitution")
_MSCI_GICS = ("MSCI - Global Industry Classification Standard", "https://www.msci.com/indexes/index-resources/gics")
_SPY = ("State Street - SPDR S&P 500 ETF Trust (SPY)",
        "https://www.ssga.com/us/en/intermediary/etfs/state-street-spdr-sp-500-etf-trust-spy")
_QQQ = ("Invesco - QQQ", "https://www.invesco.com/qqq-etf/en/home.html")
_QQQ_VOTE = ("Invesco - QQQ shareholders approve modernization",
             "https://www.invesco.com/hk/en/investment-ideas/press-and-media/2025/invesco-qqq-shareholders-vote-to-approve-modernization.html")
_CME_ES = ("CME Group - E-mini S&P 500 contract specs",
           "https://www.cmegroup.com/markets/equities/sp/e-mini-sandp500.contractSpecs.html")
_CME_MES = ("CME Group - Micro E-mini S&P 500 contract specs",
            "https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500.contractSpecs.html")
_CME_NQ = ("CME Group - E-mini Nasdaq-100 contract specs",
           "https://www.cmegroup.com/markets/equities/nasdaq/e-mini-nasdaq-100.contractSpecs.html")
_CME_MNQ = ("CME Group - Micro E-mini Nasdaq-100 contract specs",
            "https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100.contractSpecs.html")
_NYSE_HOURS = ("NYSE - Hours and calendars", "https://www.nyse.com/markets/hours-calendars")
_FINRA_EXT = ("FINRA (on Nasdaq.com) - Extended-hours trading", "https://www.nasdaq.com/articles/extended-hours-trading-know-facts")
_INV_CB = ("Investor.gov - Stock market circuit breakers",
           "https://www.investor.gov/introduction-investing/investing-basics/glossary/stock-market-circuit-breakers")

# ---------------------------------------------------------------- example chart paths (y = chart level 0..1)
_IDX_UP = [[0, 0.25], [4, 0.36], [7, 0.30], [11, 0.46], [14, 0.40], [18, 0.56], [21, 0.50], [25, 0.66],
           [28, 0.60], [32, 0.74]]
_IDX_CHOP = [[0, 0.40], [4, 0.58], [7, 0.46], [11, 0.66], [14, 0.50], [18, 0.70], [21, 0.52], [24, 0.62],
             [27, 0.45], [30, 0.56]]
_IDX_DOWN = [[0, 0.74], [4, 0.62], [7, 0.68], [11, 0.52], [14, 0.58], [18, 0.42], [21, 0.48], [25, 0.32],
             [28, 0.37], [31, 0.26]]
_RECON = [[0, 0.45], [4, 0.56], [8, 0.47], [12, 0.57], [16, 0.48], [20, 0.56], [24, 0.49], [27, 0.53]]
_ES_WIN = [[0, 0.30], [4, 0.40], [7, 0.34], [10, 0.42], [13, 0.37], [16, 0.50], [19, 0.45], [24, 0.70],
           [26, 0.66]]

LESSONS = {}


# ------------------------------------------------------------------ A-128  (topic 567)
LESSONS["a128_what_stock_index_is"] = dict(
    code="A-128", track="A", topics=[567], playlist=INDICES, series=SERIES,
    title="What a Stock Index Is",
    titles=["What Is a Stock Index? S&P 500, Nasdaq-100, Dow and Russell 2000 Explained (Indices Lesson 1)",
            "Stock Indices for Beginners: What an Index Measures, Points vs Percent, and Why Traders Watch Them",
            "What Is a Stock Market Index? A Plain-English Guide for New Traders"],
    thumb=("WHAT IS A", "STOCK INDEX?", "THE BASICS"), thumb_tag="INDICES LESSON 1",
    thumb_setup="trendline", panel_tag="INDICES\nlesson 1",
    level="Stock Indices Trading - lesson 1", seo_setup=None,
    extra_tags=["what is a stock index", "stock market index explained", "s&p 500 explained", "nasdaq 100 explained",
                "dow jones explained", "russell 2000 explained", "index points vs percent", "stock indices for beginners",
                "how stock indices work"],
    hashtags=["#stockmarket", "#sp500", "#indextrading", "#learntotrade"],
    summary=("Lesson 1 of the Stock Indices Trading series from the ShinobiMaster Trading Academy. Learn what a stock "
             "index is, who builds indices, how an index turns many share prices into one number, why points and "
             "percent are not the same thing, the four big US indices, and why traders watch them. Every index level "
             "is an illustrative example. Education, not financial advice."),
    objectives=["What a stock index is, in plain English",
                "How many share prices become one number",
                "Who builds indices: the index providers",
                "The four big US indices at a glance",
                "Points vs percent, and why it matters",
                "Why traders watch indices, and common mistakes"],
    facts_checked="2026-12-06",
    sources=[_SPX_PAGE, _NDX_METH, _CME_YM, _CME_RUSSELL, _INV_CB, _SPY],
    scenes=[
        dict(id="intro", chapter="Intro", kind="pattern", path=_IDX_UP, noise=0.012, style="line",
             segs=[
                 dict(upto=12, phase=1, label="AN EXAMPLE INDEX CHART",
                      say="When the news says the market was up today, which market do they mean? There are thousands "
                          "of companies, and they never all move the same way."),
                 dict(upto=24, phase=1, label="AN EXAMPLE INDEX CHART",
                      say="The answer is almost always a stock index: one number that sums up how a whole group of "
                          "shares is doing."),
                 dict(upto=33, phase=1, label="AN EXAMPLE INDEX CHART",
                      say="Welcome to the first lesson of a new series: Stock Indices Trading. Today, what an index "
                          "really is, how it's built, and how to read its moves without being fooled."),
                 dict(upto=33, phase=1, label="AN EXAMPLE INDEX CHART",
                      say="One honest note first. This is education, not financial advice. Index levels in this series "
                          "are illustrative, not today's values, and funds are named as examples, not recommendations."),
                 dict(upto=33, phase=1, label="AN EXAMPLE INDEX CHART",
                      say="Index rules also change from time to time, so for anything current, check the index "
                          "provider or the exchange."),
             ]),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan for this lesson.", show=None),
            dict(say="First, what a stock index is, in plain English, and what it is not.",
                 show="What a stock index is, in plain English"),
            dict(say="Then how an index turns many share prices into a single number, with a tiny example.",
                 show="Many prices become one number"),
            dict(say="Next, who builds indices, and the four big US indices you'll hear about every day.",
                 show="Index providers and the big four"),
            dict(say="Then the difference between points and percent, which trips up a lot of beginners.",
                 show="Points vs percent"),
            dict(say="And finally, why traders watch indices, the common mistakes, and a short quiz.",
                 show="Why traders watch them, mistakes, quiz"),
        ]),
        dict(id="what", chapter="What an index is", kind="cards", heading="What a stock index is", segs=[
            dict(say="A stock index is a measurement. It takes a group of shares, called its members or constituents, "
                     "and combines their prices into one number.", show="A group of shares combined into one number"),
            dict(say="Think of it like a thermometer for a part of the market. It tells you if that part, as a whole, "
                     "got warmer or colder today.", show="A thermometer for part of the market"),
            dict(say="Each index has a job. One might measure large US companies, another small companies, another "
                     "only technology or energy firms.", show="Each index measures one segment"),
            dict(say="Which shares get in, and how much each one counts, is set by a written rulebook called the "
                     "methodology.", show="METHODOLOGY: the index's rulebook"),
            dict(say="And an index is not a company or a fund. Nobody owns it like a share. It's a calculation, "
                     "published again and again through the trading day.", show="A calculation, not something you own"),
        ]),
        dict(id="basket", chapter="A basket of shares", kind="flow", fixed=True,
             heading="A tiny index (example numbers)",
             nodes=[("Pick", "3 example shares"), ("Prices", "$20, $30, $40"), ("Average", "Index = 30"),
                    ("Next day", "Each up 10%"), ("Result", "33 = +10%")],
             segs=[
                 dict(upto=0, say="Let's build a tiny index with example numbers. We pick three made-up companies."),
                 dict(upto=1, say="Their shares cost twenty, thirty and forty dollars."),
                 dict(upto=2, say="The simplest index just averages them. Twenty plus thirty plus forty is ninety. "
                                  "Divided by three, the index is at thirty."),
                 dict(upto=3, say="The next day, every share rises ten percent: to twenty two, thirty three and "
                                  "forty four dollars."),
                 dict(upto=4, say="Add them up and divide by three, and the index is now thirty three. That's up "
                                  "three points, or ten percent, the same as every member."),
                 dict(upto=4, note="Real indices use more members and smarter weights.",
                      say="Real indices have far more members and use smarter ways to decide how much each share "
                          "counts. That's the whole next lesson, on weighting."),
             ]),
        dict(id="mixed", chapter="When members disagree", kind="cards", fixed=True,
             heading="When members disagree (example)", segs=[
                 dict(say="In real life, members don't all move together. So let's change the example.",
                      show=None),
                 dict(say="This time the twenty and thirty dollar shares don't move, but the forty dollar share falls "
                          "to thirty seven.", show="$20 and $30 flat, $40 falls to $37"),
                 dict(say="Twenty plus thirty plus thirty seven is eighty seven. Divided by three, the index is at "
                          "twenty nine.", show="87 / 3 = 29"),
                 dict(say="That's down one point, or about three point three percent, even though two of the three "
                          "shares didn't fall at all.", show="Index down about 3.3%"),
                 dict(say="So an index tells you about the group as a whole. It can hide what single members are "
                          "doing, and it can be pulled around by its biggest members.",
                      show="The group, not every member"),
             ]),
        dict(id="providers", chapter="Who builds indices", kind="cards", fixed=True, heading="Who builds indices", segs=[
            dict(say="Indices are built and maintained by companies called index providers.", show=None),
            dict(say="S&P Dow Jones Indices runs the S&P 500 and the Dow Jones Industrial Average.",
                 show="S&P Dow Jones Indices: S&P 500, the Dow"),
            dict(say="Nasdaq runs the Nasdaq-100. FTSE Russell, part of the London Stock Exchange Group, runs the "
                     "Russell indexes.", show="Nasdaq: Nasdaq-100. FTSE Russell: Russell"),
            dict(say="The provider writes the rules, adds and removes members, handles events like stock splits, and "
                     "publishes the index level.", show="They write rules and maintain members"),
            dict(say="Some indices are chosen by a committee, and others follow mechanical rules. We'll see both "
                     "kinds in this series.", show="Committee-picked or rules-based"),
        ]),
        dict(id="bigfour", chapter="The big four", kind="compare", fixed=True,
             heading="The big four US indices",
             cols=["Index", "What it covers", "Weighting / selection"],
             rows=[["S&P 500", "About 500 large US companies", "Float-adjusted market cap"],
                   ["Nasdaq-100", "About 100 big non-financial Nasdaq firms", "Modified market cap, with caps"],
                   ["Dow (DJIA)", "30 large US companies", "Share price"],
                   ["Russell 2000", "About 2,000 smaller US companies", "Picked by market cap rank"]],
             segs=[
                 dict(rows=0, say="Here are the four US indices you'll hear about most. Each gets its own lesson in "
                                  "this series."),
                 dict(rows=1, say="The S&P 500 measures the large company part of the US market, with about five "
                                  "hundred companies. Bigger companies count for more."),
                 dict(rows=2, say="The Nasdaq-100 holds about one hundred of the largest non-financial companies "
                                  "listed on Nasdaq, with limits on how heavy the giants can get."),
                 dict(rows=3, say="The Dow Jones Industrial Average follows just thirty large companies, and it's "
                                  "weighted by share price, which is unusual."),
                 dict(rows=4, say="And the Russell 2000 follows about two thousand smaller US companies, often called "
                                  "small caps. Its members are picked by ranking companies on size."),
                 dict(rows=4, say="Don't worry about the weighting words yet. Market cap, float and price weighting "
                                  "are all explained in the next lesson."),
             ]),
        dict(id="points", chapter="Points and percent", kind="pattern", path=_IDX_UP, noise=0.012, style="line",
             fixed=True, heading="POINTS VS PERCENT (EXAMPLE)",
             marks=[dict(kind="hline", y=0.25, label="EXAMPLE LEVEL 5,000", color="muted", x0=0, phase=2),
                    dict(kind="hline", y=0.74, label="5,050", color="muted", x0=16, phase=3),
                    dict(kind="text", x=17, y=0.15, text="+50 POINTS = +1%", color="up", phase=4)],
             segs=[
                 dict(upto=14, phase=1,
                      say="An index moves in points. A point is simply one unit of the index number. This is an "
                          "illustrative chart, not a real index."),
                 dict(upto=33, phase=2,
                      say="Say the index starts the day at an example level of five thousand."),
                 dict(upto=33, phase=3,
                      say="And it ends the day at five thousand and fifty. That's a move of fifty points."),
                 dict(upto=33, phase=4,
                      say="Fifty divided by five thousand is one percent. So the same move is fifty points, or one "
                          "percent. Both are true, but percent is the one you can compare."),
             ]),
        dict(id="compare_pts", chapter="Why percent wins", kind="compare", fixed=True,
             heading="Same points, different size (example)",
             cols=["", "Index A", "Index B"],
             rows=[["Example level", "40,000", "5,000"],
                   ["Move", "+100 points", "+100 points"],
                   ["In percent", "+0.25%", "+2%"],
                   ["How big a day?", "A quiet day", "A big day"]],
             segs=[
                 dict(rows=0, say="Here's why that matters. Indices sit at very different levels. Example numbers "
                                  "again."),
                 dict(rows=1, say="Index A is at forty thousand. Index B is at five thousand."),
                 dict(rows=2, say="Both rise one hundred points today. The headlines might sound the same."),
                 dict(rows=3, say="But one hundred out of forty thousand is just a quarter of one percent. One "
                                  "hundred out of five thousand is two percent, eight times bigger."),
                 dict(rows=4, say="So index A had a quiet day, and index B had a big one. Always convert points into "
                                  "percent before you compare two indices."),
             ]),
        dict(id="types", chapter="Kinds of indices", kind="cards", heading="Kinds of indices", segs=[
            dict(say="Indices come in many flavours. Here are the main kinds.", show=None),
            dict(say="Broad market indices try to cover a big part of a country's stock market, like the S&P 500 for "
                     "large US companies.", show="Broad market: a big slice of the market"),
            dict(say="Size indices split companies by how big they are: large caps, mid caps and small caps. Cap is "
                     "short for market capitalization.", show="Size: large, mid and small caps"),
            dict(say="Sector indices hold one part of the economy, such as energy, health care or technology.",
                 show="Sector: one part of the economy"),
            dict(say="Style indices sort companies into growth and value. And there are country and world indices "
                     "too.", show="Style, country and world indices"),
        ]),
        dict(id="return", chapter="Price vs total return", kind="cards", heading="Price vs total return", segs=[
            dict(say="Here's a detail many people miss. Many companies pay dividends, a share of their profits paid "
                     "out in cash to shareholders.", show="DIVIDEND: profit paid out to shareholders"),
            dict(say="The headline index level you see on the news is usually a price index. It tracks prices only, "
                     "so the dividends are left out.", show="Headline level: usually prices only"),
            dict(say="Providers also publish total return versions, which assume the dividends are reinvested. Over "
                     "many years, the two can end up far apart.", show="Total return: dividends added back"),
            dict(say="That's why a fund that tracks an index can say it aims to match the index's price and dividend "
                     "performance, before its own costs.", show="Funds aim to match price and dividends"),
        ]),
        dict(id="cantbuy", chapter="You can't buy an index", kind="cards", fixed=True,
             heading="You can't buy an index itself", segs=[
                 dict(say="Since an index is a calculation, you can't buy it directly. You trade products that "
                          "follow it.", show="An index is a number, not a product"),
                 dict(say="An index fund or an E T F, an exchange traded fund, holds the shares for you. For "
                          "example, SPY tracks the S&P 500. That's an example, not a recommendation.",
                      show="ETFs: e.g. SPY tracks the S&P 500"),
                 dict(say="Index futures, like the E-mini S&P 500 on CME, are contracts whose value is tied to the "
                          "index level, and they trade almost around the clock on weekdays.",
                      show="Futures: e.g. E-mini S&P 500 on CME"),
                 dict(say="There are index options too. Each product has its own costs, hours and risks. We compare "
                          "them in the lesson of this series called Index ETFs and Index Futures.",
                      show="More in: Index ETFs and Index Futures"),
             ]),
        dict(id="why", chapter="Why traders watch them", kind="cards", fixed=True,
             heading="Why traders watch indices", segs=[
                 dict(say="Indices are a benchmark. Fund managers and investors judge their own results against "
                          "an index.", show="BENCHMARK: the yardstick for results"),
                 dict(say="They show the market's mood. A strong index day often lifts many shares, and a weak one "
                          "drags many down, though never all of them.", show="Market mood, at a glance"),
                 dict(say="Big safety rules use them too. US market-wide circuit breakers are measured on the S&P "
                          "500: a seven or thirteen percent drop before three twenty five p.m. Eastern pauses all US "
                          "stock trading for fifteen minutes.", show="Circuit breakers: measured on the S&P 500"),
                 dict(say="A twenty percent drop stops trading for the rest of the day. These are rare events, but "
                          "it shows how central the index is.", show="A 20% drop stops trading for the day"),
                 dict(say="And many traders trade index products directly, because one position gives exposure to "
                          "a whole market segment instead of a single company.", show="One position, a whole segment"),
             ]),
        dict(id="members", chapter="Members change", kind="cards", fixed=True, heading="Members change over time",
             segs=[
                 dict(say="An index is not a fixed list. Members are added and removed over time.", show=None),
                 dict(say="The S&P 500 is changed by a committee whenever needed. The Nasdaq-100 is reviewed every "
                          "December. The Russell indexes are now rebuilt twice a year, in June and December.",
                      show="Committee, yearly review, twice a year"),
                 dict(say="This means a long-term index chart is not the story of any one company. Companies that "
                          "shrink drop out, and growing ones come in.", show="Weak members drop out, new ones come in"),
                 dict(say="So be careful with claims like 'the index always comes back'. The list itself keeps "
                          "changing, and past results don't promise future ones.",
                      show="Past results don't promise future ones"),
             ]),
        dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common beginner mistakes", segs=[
            dict(say="Let's finish the teaching part with the most common mistakes.", show=None),
            dict(say="Mistake one: comparing indices in points. Always convert to percent first.",
                 show="Comparing in points, not percent"),
            dict(say="Mistake two: thinking the index tells you about every share. A rising index can hide many "
                     "falling members.", show="Assuming every member moved"),
            dict(say="Mistake three: thinking you can buy the index itself. You trade a product that follows it, "
                     "with its own costs and risks.", show="Forgetting the product's own risks"),
            dict(say="Mistake four: treating an index product as safe just because it's diversified. Whole markets "
                     "can fall hard, and leverage makes that worse.", show="Diversified does not mean safe"),
        ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="A stock index is best described as...",
                      options=["A fund you can buy", "A calculation from many prices", "A single company"],
                      answer=1, tag="WHAT AN INDEX IS"),
                 dict(text="An index at 5,000 rises 50 points. In percent that is...",
                      options=["0.5%", "1%", "5%"], answer=1, tag="POINTS VS PERCENT"),
                 dict(text="Index A (40,000) and index B (5,000) both rise 100 points. Which moved more?",
                      options=["Index A", "Index B", "They moved the same"], answer=1, tag="COMPARING"),
             ],
             segs=(_q(0, "Quiz time. Question one. A stock index is best described as what? A, a fund you can buy. "
                         "B, a calculation made from many share prices. Or C, a single company.",
                      "The answer is B, a calculation made from many share prices.",
                      "You can't buy an index itself. You trade products that follow it, like E T Fs and futures.") +
                   _q(1, "Question two. Example numbers. An index at five thousand rises fifty points. What is that in "
                         "percent? A, half a percent. B, one percent. Or C, five percent.",
                      "The answer is B, one percent.",
                      "Fifty divided by five thousand is zero point zero one, which is one percent.") +
                   _q(2, "Question three. Index A is at forty thousand and index B is at five thousand. Both rise one "
                         "hundred points. Which one moved more? A, index A. B, index B. Or C, they moved the same.",
                      "The answer is B, index B.",
                      "Index B rose two percent. Index A rose only a quarter of one percent. Percent is what you "
                      "compare.")),
             ),
        dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
            dict(say="Let's recap.", show=None),
            dict(say="A stock index combines the prices of a group of shares into one number, using a written "
                     "rulebook called the methodology.", show="One number from many prices, by rules"),
            dict(say="Index providers like S&P Dow Jones Indices, Nasdaq and FTSE Russell build and maintain them.",
                 show="Providers: S&P DJI, Nasdaq, FTSE Russell"),
            dict(say="The big four in the US are the S&P 500, the Nasdaq-100, the Dow and the Russell 2000.",
                 show="S&P 500, Nasdaq-100, Dow, Russell 2000"),
            dict(say="Indices move in points, but you compare them in percent.", show="Compare in percent, not points"),
            dict(say="You can't buy an index itself, only products that follow it, and each has its own risks.",
                 show="Trade products, not the index itself"),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson of this series, we'll see why some members count far more than others: How "
                     "Indices Are Weighted: Market Cap vs Price.", show="Next: How Indices Are Weighted"),
            dict(say="Every lesson in this series is in the Stock Indices Trading playlist, in order.",
                 show="Playlist: Stock Indices Trading"),
            dict(say="Thanks for watching, and see you in indices lesson two.", show="See you in lesson 2"),
        ]),
    ],
)


# ------------------------------------------------------------------ A-129  (topic 568)
LESSONS["a129_index_weighting_cap_price"] = dict(
    code="A-129", track="A", topics=[568], playlist=INDICES, series=SERIES,
    title="How Indices Are Weighted: Market Cap vs Price",
    titles=["How Stock Indices Are Weighted: Market Cap vs Price Weighting Explained (Indices Lesson 2)",
            "Market Cap Weighted vs Price Weighted vs Equal Weight: Why Some Stocks Move the Index More",
            "Index Weighting for Beginners: Float, Caps, Splits and Why the Giants Matter"],
    thumb=("MARKET CAP", "VS PRICE", "WEIGHTING"), thumb_tag="INDICES LESSON 2",
    thumb_setup="structure", panel_tag="INDICES\nlesson 2",
    level="Stock Indices Trading - lesson 2", seo_setup=None,
    extra_tags=["index weighting explained", "market cap weighted index", "price weighted index",
                "equal weight index", "free float adjustment", "how the s&p 500 is weighted",
                "how the dow is calculated", "index concentration", "stock indices for beginners"],
    hashtags=["#stockmarket", "#indextrading", "#sp500", "#learntotrade"],
    summary=("Lesson 2 of the Stock Indices Trading series from the ShinobiMaster Trading Academy. Learn how an index "
             "decides how much each member counts: market cap weighting, free float, price weighting, equal "
             "weighting and capped weights, with a worked three-company example, plus what stock splits do and why a "
             "few giants can carry an index. All companies and numbers are illustrative. Education, not financial "
             "advice."),
    objectives=["What market capitalization is",
                "Market cap weighting vs price weighting",
                "The same 10% move, two different index moves",
                "Free float and the float factor",
                "Equal weights and capped weights",
                "Splits, concentration and common mistakes"],
    facts_checked="2026-12-06",
    sources=[_SPX_METH, _SPDJI_MATH, _NDX_METH, _CME_YM, _CME_RUSSELL],
    scenes=[
        dict(id="intro", chapter="Intro", kind="pattern", path=_IDX_CHOP, noise=0.015,
             segs=[
                 dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="Two indices can hold some of the same companies, and still move very differently on the "
                          "same day. Why?"),
                 dict(upto=22, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="Because each index has its own way of deciding how much every member counts. That's called "
                          "weighting, and it changes everything about how an index behaves."),
                 dict(upto=31, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="This is lesson two of the Stock Indices Trading series. Today: market cap weighting, price "
                          "weighting, free float, equal weights and caps, with a worked example."),
                 dict(upto=31, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="As always, this is education, not financial advice. Every company and number today is an "
                          "illustrative example."),
             ]),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan for this lesson.", show=None),
            dict(say="First, what market capitalization means, because almost every big index starts there.",
                 show="What market capitalization is"),
            dict(say="Then the two classic methods: weighting by market cap, and weighting by share price.",
                 show="Market cap vs price weighting"),
            dict(say="We'll run one example through both, and watch the same ten percent move give very different "
                     "results.", show="One move, two very different results"),
            dict(say="Then free float, equal weights and capped weights.", show="Float, equal weights and caps"),
            dict(say="And finally stock splits, concentration, the common mistakes, and a quiz.",
                 show="Splits, concentration, mistakes, quiz"),
        ]),
        dict(id="why", chapter="Why weighting matters", kind="cards", heading="Why weighting matters", segs=[
            dict(say="Remember the tiny index from the last lesson? We simply averaged three share prices.",
                 show="Last lesson: a simple average"),
            dict(say="Real indices have to answer a harder question: should a giant company count the same as a "
                     "small one?", show="Should a giant count like a small firm?"),
            dict(say="A weight is the share of the index that one member makes up. If a company's weight is ten "
                     "percent, its moves drive about a tenth of the index's moves.",
                 show="WEIGHT: a member's share of the index"),
            dict(say="All the weights add up to the whole index. Change the weighting method, and you change which "
                     "companies really move the number.", show="Weights decide who moves the index"),
        ]),
        dict(id="mcap", chapter="Market cap", kind="cards", fixed=True, heading="Market capitalization", segs=[
            dict(say="Market capitalization, or market cap, is the total value of a company's shares on the stock "
                     "market.", show="MARKET CAP: total value of all shares"),
            dict(say="The formula is simple: the share price, times the number of shares.",
                 show="Market cap = share price x number of shares"),
            dict(say="Example numbers: a company with a share price of fifty dollars and one thousand million shares, "
                     "that's one billion shares, has a market cap of fifty billion dollars.",
                 show="Example: $50 x 1 billion shares = $50B"),
            dict(say="Notice that the share price on its own tells you nothing about size. A ten dollar share can "
                     "belong to a bigger company than a two hundred dollar share.",
                 show="A high price does not mean a big company"),
        ]),
        dict(id="threeco", chapter="Three example companies", kind="compare", fixed=True,
             heading="Three made-up companies (example)",
             cols=["Company", "Share price", "Shares", "Market cap"],
             rows=[["A", "$50", "1,000 million", "$50 billion"],
                   ["B", "$200", "100 million", "$20 billion"],
                   ["C", "$10", "3,000 million", "$30 billion"],
                   ["Total", "$260 (sum)", "", "$100 billion"]],
             segs=[
                 dict(rows=0, say="Let's build one example and use it for the rest of the lesson. Three made-up "
                                  "companies, with example numbers."),
                 dict(rows=1, say="Company A: a fifty dollar share, one thousand million shares, so a market cap of "
                                  "fifty billion dollars."),
                 dict(rows=2, say="Company B has the highest share price, two hundred dollars, but only one hundred "
                                  "million shares. Its market cap is twenty billion."),
                 dict(rows=3, say="Company C has a cheap ten dollar share, but three thousand million of them. That's "
                                  "thirty billion."),
                 dict(rows=4, say="Together they're worth one hundred billion dollars. And if you add up the three "
                                  "share prices, you get two hundred and sixty dollars. Keep both totals in mind."),
             ]),
        dict(id="weights", chapter="Two ways to weigh", kind="compare", fixed=True,
             heading="Cap weight vs price weight",
             cols=["Company", "Cap weight", "Price weight"],
             rows=[["A ($50, $50B)", "50%", "19.2%"],
                   ["B ($200, $20B)", "20%", "76.9%"],
                   ["C ($10, $30B)", "30%", "3.8%"]],
             segs=[
                 dict(rows=0, say="Now let's weight them two ways. In a market cap weighted index, each weight is the "
                                  "company's market cap divided by the total market cap."),
                 dict(rows=1, say="Company A is fifty out of one hundred billion, so fifty percent cap weight. But in "
                                  "a price weighted index, it's fifty out of two hundred and sixty dollars, about "
                                  "nineteen percent."),
                 dict(rows=2, say="Company B, the smallest company, is only twenty percent by cap. By price it's two "
                                  "hundred out of two hundred and sixty, about seventy seven percent!"),
                 dict(rows=3, say="And company C, worth thirty billion, is thirty percent by cap, but under four "
                                  "percent by price, because its share price is low."),
                 dict(rows=3, say="Same companies, completely different indices. In a price weighted index, the "
                                  "highest share price rules, whatever the company's size."),
             ]),
        dict(id="price", chapter="Price weighting", kind="cards", fixed=True, heading="How price weighting works",
             segs=[
                 dict(say="A price weighted index adds up the share prices and divides by a number called the "
                          "divisor.", show="Price weighted: sum of prices / divisor"),
                 dict(say="Example numbers: our prices add up to two hundred and sixty. With an example divisor of "
                          "two point six, the index is at one hundred.", show="Example: 260 / 2.6 = 100"),
                 dict(say="This method is old and simple. S&P Dow Jones Indices says it's seldom used for new "
                          "indices, but long-standing ones keep it, like the Dow Jones Industrial Average, which "
                          "dates from eighteen ninety six.", show="Seldom used now; the Dow (1896) keeps it"),
                 dict(say="We'll look at the Dow and its divisor properly in the lesson of this series called The "
                          "Dow and the Russell 2000.", show="More in: The Dow and the Russell 2000"),
             ]),
        dict(id="samemove", chapter="Same move, two results", kind="compare", fixed=True,
             heading="One member rises 10% (example)",
             cols=["Rises 10%", "Cap-weighted index", "Price-weighted index"],
             rows=[["Company A", "+5.0%", "+1.9%"],
                   ["Company B", "+2.0%", "+7.7%"],
                   ["Company C", "+3.0%", "+0.4%"]],
             segs=[
                 dict(rows=0, say="Here's where it gets real. Suppose only one company rises ten percent, and the "
                                  "other two don't move. How much does each index rise?"),
                 dict(rows=1, say="If company A rises ten percent, the cap weighted index rises five percent, because "
                                  "A is half of it. The price weighted index rises under two percent."),
                 dict(rows=2, say="If company B rises ten percent, the cap weighted index gains just two percent. But "
                                  "the price weighted index jumps about seven point seven percent."),
                 dict(rows=3, say="And company C, a thirty billion dollar company, barely moves the price weighted "
                                  "index at all: under half a percent."),
                 dict(rows=3, say="The rule of thumb: a member's move times its weight gives its push on the index. "
                                  "Ten percent times fifty percent is five percent."),
             ]),
        dict(id="float", chapter="Free float", kind="flow", fixed=True,
             heading="Free float (example numbers)",
             nodes=[("All shares", "1,000 million"), ("Locked up", "200 million"), ("Free float", "800 million"),
                    ("Float factor", "0.80"), ("Counts", "80% of cap")],
             segs=[
                 dict(upto=0, say="Most big indices, like the S&P 500, go one step further. They only count shares "
                                  "that the public can actually buy. Example numbers again: a company has one "
                                  "thousand million shares."),
                 dict(upto=1, say="But two hundred million are held by founders, other companies or governments, who "
                                  "rarely sell. Those shares are locked up, not available to the public."),
                 dict(upto=2, say="That leaves eight hundred million shares. This is called the free float: the shares "
                                  "available to trade."),
                 dict(upto=3, say="Eight hundred divided by one thousand is zero point eight. S&P calls this the "
                                  "investable weight factor, or I W F."),
                 dict(upto=4, say="So only eighty percent of this company's market cap counts in the index. That's "
                                  "float-adjusted market cap weighting."),
                 dict(upto=4, note="Float = the shares the public can buy.",
                      say="It makes sense: an index fund can only buy shares that are for sale. S&P also requires a "
                          "float factor of at least zero point one for a new member."),
             ]),
        dict(id="equal", chapter="Equal weight", kind="cards", fixed=True, heading="Equal weighting", segs=[
            dict(say="A third method ignores size and price completely: equal weighting. Every member gets the same "
                     "weight.", show="EQUAL WEIGHT: every member counts the same"),
            dict(say="With our three companies, each would be one third, about thirty three point three percent. "
                     "With five hundred members, each would be zero point two percent.",
                 show="3 members: 33.3% each. 500: 0.2% each"),
            dict(say="Prices drift apart over time, so an equal weight index has to be reset to equal weights on a "
                     "schedule. That's called rebalancing.", show="Needs regular rebalancing"),
            dict(say="Comparing an equal weight version of an index with the normal version is a simple way to see "
                     "whether the giants or the typical member are leading.",
                 show="Compare: giants vs the typical member"),
        ]),
        dict(id="caps", chapter="Capped weights", kind="cards", fixed=True, heading="Capped (modified) weights",
             segs=[
                 dict(say="Pure market cap weighting has a problem: one giant company can end up as a huge part of the "
                          "index.", show="Problem: one giant can dominate"),
                 dict(say="So some indices use modified market cap weighting. They start from market caps, then cut "
                          "the biggest weights down to set limits.", show="Modified cap: cut the biggest weights"),
                 dict(say="The Nasdaq-100 is the best-known example. If a company's weight goes above twenty four "
                          "percent, Nasdaq's rules cut the weights back so that no company is above twenty percent.",
                      show="Nasdaq-100: 24% trigger, cut to 20%"),
                 dict(say="The weight that's cut is shared out among the other members. We go through all the Nasdaq "
                          "caps in the lesson of this series called The Nasdaq-100 and Tech Concentration.",
                      show="More in: The Nasdaq-100 lesson"),
             ]),
        dict(id="whouses", chapter="Who uses what", kind="compare", fixed=True,
             heading="Which index uses which method",
             cols=["Index", "Key rule"],
             rows=[["S&P 500", "Float-adjusted market cap weights"],
                   ["Nasdaq-100", "Modified market cap, giants capped"],
                   ["Dow (DJIA)", "Price weighted, 30 members"],
                   ["Russell 2000", "Members chosen by market cap rank"]],
             segs=[
                 dict(rows=0, say="Now let's map this onto the big four indices from the last lesson."),
                 dict(rows=1, say="The S&P 500 is weighted by float-adjusted market cap: only shares the public can "
                                  "buy count."),
                 dict(rows=2, say="The Nasdaq-100 uses modified market cap weights, so the biggest members get "
                                  "capped."),
                 dict(rows=3, say="The Dow is price weighted. A higher priced share moves it more, whatever the "
                                  "company's size."),
                 dict(rows=4, say="And Russell picks the members of the Russell 2000 by ranking companies on market "
                                  "cap. Check FTSE Russell's rules for how the weights are then set."),
             ]),
        dict(id="concentration", chapter="Concentration", kind="cards", heading="When a few giants carry the index",
             segs=[
                 dict(say="Cap weighting has a side effect called concentration. When a few companies grow very large, "
                          "they make up a big part of the index.", show="CONCENTRATION: a few giants, big weights"),
                 dict(say="Then the index can rise even if most of its members fall, just because the giants are "
                          "rising. And it can fall hard if the giants stumble together.",
                      show="Index up, most members down: possible"),
                 dict(say="That's why traders also look at breadth: how many members are actually joining the move. "
                          "It has its own lesson in this series, Market Breadth: Advance-Decline and New Highs.",
                      show="Check breadth, not just the index"),
                 dict(say="Concentration levels change all the time, so we won't quote current weights. Check the "
                          "index provider or the fund's holdings page if you want today's numbers.",
                      show="Weights change: check the provider"),
             ]),
        dict(id="splits", chapter="Stock splits", kind="compare", fixed=True,
             heading="Company B splits 2-for-1 (example)",
             cols=["", "Before split", "After split"],
             rows=[["B's share price", "$200", "$100"],
                   ["Sum of prices", "$260", "$160"],
                   ["Example divisor", "2.6", "1.6"],
                   ["Price index level", "100", "100"],
                   ["B's price weight", "76.9%", "62.5%"]],
             segs=[
                 dict(rows=0, say="One last mechanic: stock splits. In a two for one split, every share becomes two "
                                  "shares at half the price. The company's value doesn't change."),
                 dict(rows=1, say="So in our example, company B's share price drops from two hundred to one hundred "
                                  "dollars. In a cap weighted index nothing changes, because the market cap is the "
                                  "same."),
                 dict(rows=3, say="But in a price weighted index, the sum of prices falls from two sixty to one sixty. "
                                  "So the provider adjusts the divisor, here from two point six to one point six."),
                 dict(rows=4, say="That keeps the index level at one hundred, so it doesn't jump for a reason that has "
                                  "nothing to do with the market."),
                 dict(rows=5, say="But look: B's weight in the price weighted index drops from about seventy seven "
                                  "to sixty two and a half percent. Nothing about the company changed, only its share "
                                  "price."),
             ]),
        dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
            dict(say="Let's finish the teaching part with the most common mistakes.", show=None),
            dict(say="Mistake one: thinking a high share price means a big company. Size is market cap, not price.",
                 show="High price is not the same as big company"),
            dict(say="Mistake two: assuming every index treats members the same way. Always check the weighting "
                     "method first.", show="Not checking the weighting method"),
            dict(say="Mistake three: reading a rising index as a healthy market. In a concentrated index, a few "
                     "giants can hide weakness everywhere else.", show="Ignoring concentration"),
            dict(say="A good habit: when an index moves a lot, ask which heavy members moved it. A member's move "
                     "times its weight is its push on the index.", show="Habit: which heavy members moved it?"),
        ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="Market cap equals...",
                      options=["Price x number of shares", "Price x volume", "Price / shares"], answer=0,
                      tag="MARKET CAP"),
                 dict(text="In a price-weighted index, which member counts most?",
                      options=["The biggest company", "The highest share price", "The newest member"], answer=1,
                      tag="PRICE WEIGHTING"),
                 dict(text="A member with a 50% weight rises 10%. The index rises about...",
                      options=["1%", "5%", "10%"], answer=1, tag="WEIGHT X MOVE"),
             ],
             segs=(_q(0, "Quiz time. Question one. What does market cap equal? A, the share price times the number of "
                         "shares. B, the price times the volume. Or C, the price divided by the shares.",
                      "The answer is A, the share price times the number of shares.",
                      "Market cap is the total value of a company's shares. Volume is how much trades, which is "
                      "something else.") +
                   _q(1, "Question two. In a price weighted index, which member counts the most? A, the biggest "
                         "company. B, the member with the highest share price. Or C, the newest member.",
                      "The answer is B, the highest share price.",
                      "In a price weighted index like the Dow, a higher priced share moves the index more, whatever "
                      "the company's size.") +
                   _q(2, "Question three. Example numbers. A member with a fifty percent weight rises ten percent, and "
                         "nothing else moves. About how much does the index rise? A, one percent. B, five percent. "
                         "Or C, ten percent.",
                      "The answer is B, about five percent.",
                      "Its move times its weight: ten percent times fifty percent is five percent.")),
             ),
        dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
            dict(say="Let's recap.", show=None),
            dict(say="Market cap is the share price times the number of shares. It measures size, and price alone "
                     "does not.", show="Market cap = price x shares"),
            dict(say="Cap weighting lets big companies count more. Price weighting lets high priced shares count "
                     "more.", show="Cap weighted vs price weighted"),
            dict(say="Float adjustment counts only shares the public can buy. Equal weighting treats every member the "
                     "same. Capped weights stop one giant from dominating.", show="Float, equal weights and caps"),
            dict(say="A member's move times its weight is its push on the index.", show="Push = move x weight"),
            dict(say="And in concentrated indices, a few giants can carry the whole number, so check breadth too.",
                 show="Watch concentration and breadth"),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson of this series, we'll take the most watched index of all apart: The S&P 500: "
                     "How It Works.", show="Next: The S&P 500: How It Works"),
            dict(say="Every lesson in this series is in the Stock Indices Trading playlist, in order.",
                 show="Playlist: Stock Indices Trading"),
            dict(say="Thanks for watching, and see you in indices lesson three.", show="See you in lesson 3"),
        ]),
    ],
)


# ------------------------------------------------------------------ A-130  (topic 569)
LESSONS["a130_sp500_how_it_works"] = dict(
    code="A-130", track="A", topics=[569], playlist=INDICES, series=SERIES,
    title="The S&P 500: How It Works",
    titles=["How the S&P 500 Works: The Committee, the Entry Rules and the Rebalance (Indices Lesson 3)",
            "S&P 500 Explained for Beginners: Who Picks the 500, Float Weighting, Sectors and Share Classes",
            "What Is the S&P 500, Really? The Rules Behind the Most Watched Stock Index"],
    thumb=("THE S&P 500", "HOW IT", "WORKS"), thumb_tag="INDICES LESSON 3",
    thumb_setup="sr_bounce", panel_tag="INDICES\nlesson 3",
    level="Stock Indices Trading - lesson 3", seo_setup=None,
    extra_tags=["s&p 500 explained", "how the s&p 500 works", "s&p 500 inclusion rules", "s&p 500 committee",
                "s&p 500 rebalance", "how stocks get added to the s&p 500", "s&p 500 for beginners",
                "float adjusted market cap", "gics sectors"],
    hashtags=["#sp500", "#stockmarket", "#indextrading", "#learntotrade"],
    summary=("Lesson 3 of the Stock Indices Trading series from the ShinobiMaster Trading Academy. Learn how the S&P "
             "500 really works: what it measures, the committee that picks it, the rules a company must pass to get "
             "in (size, float, liquidity and profits), why there is no scheduled reconstitution, what the quarterly "
             "rebalance does, share classes and the 11 GICS sectors. Rules as of the July 2026 methodology; all "
             "example companies and numbers are illustrative. Education, not financial advice."),
    objectives=["What the S&P 500 measures",
                "Who picks it: the Index Committee",
                "The rules a company must pass to get in",
                "No scheduled reconstitution, and what the rebalance does",
                "Share classes and the 11 sectors",
                "Myths, common mistakes and a quiz"],
    facts_checked="2026-12-06",
    sources=[_SPX_METH, _SPX_PAGE, _INVESCO_IPO, _MSCI_GICS, _SPY, _INV_CB],
    scenes=[
        dict(id="intro", chapter="Intro", kind="pattern", path=_IDX_UP, noise=0.015,
             segs=[
                 dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="When people say the stock market hit a record, or had its worst day in months, they usually "
                          "mean one index: the S&P 500."),
                 dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="Most people think it's simply the five hundred biggest US companies. It isn't. There's a "
                          "committee, a rulebook, and even a profit test."),
                 dict(upto=33, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="This is lesson three of the Stock Indices Trading series: The S&P 500, how it works. Rules "
                          "are as of the July twenty twenty six methodology."),
                 dict(upto=33, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="Education, not financial advice. Charts and example companies are illustrative, and the "
                          "rules can change, so check S&P Dow Jones Indices for the current version."),
             ]),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan for this lesson.", show=None),
            dict(say="First, what the S&P 500 is designed to measure.", show="What the S&P 500 measures"),
            dict(say="Then who picks the members, and how often they meet.", show="Who picks it: the Index Committee"),
            dict(say="Next, the rules a company must pass to be added: size, float, liquidity and profits.",
                 show="The rules to get in"),
            dict(say="Then the quarterly rebalance, and why it is not a membership review.",
                 show="What the quarterly rebalance does"),
            dict(say="And finally share classes, the eleven sectors, the common myths, and a quiz.",
                 show="Share classes, sectors, myths, quiz"),
        ]),
        dict(id="what", chapter="What it measures", kind="cards", fixed=True, heading="What the S&P 500 measures",
             segs=[
                 dict(say="The S&P 500 is run by S&P Dow Jones Indices. It's designed to measure the large company "
                          "part of the US stock market.", show="The large-cap segment of the US market"),
                 dict(say="It's made up of five hundred companies, and it's weighted by float-adjusted market cap. "
                          "Only the shares the public can buy count.", show="500 companies, float-adjusted cap weights"),
                 dict(say="So the biggest companies count the most. A move in one giant member can matter more than "
                          "moves in dozens of smaller members together.", show="The biggest members count the most"),
                 dict(say="We covered market cap and free float in the last lesson of this series, How Indices Are "
                          "Weighted. Today is about the rules behind the list.", show="Weighting: see the last lesson"),
             ]),
        dict(id="committee", chapter="Picked by a committee", kind="cards", fixed=True,
             heading="Picked by a committee", segs=[
                 dict(say="Here's the first surprise. The S&P 500 is not picked by a mechanical ranking. An Index "
                          "Committee maintains it.", show="An Index Committee, not a ranking"),
                 dict(say="The committee is made up of S&P Dow Jones Indices staff, and it meets monthly.",
                      show="S&P DJI staff, meets monthly"),
                 dict(say="Changes are made as needed, for example after a takeover, or when the market changes. "
                          "There is no fixed date when members are reviewed.", show="Changes are made as needed"),
                 dict(say="Additions and deletions are usually announced at least three business days ahead, though "
                          "the committee can give less notice.", show="Usually announced 3+ business days ahead"),
                 dict(say="So a company that passes every rule is eligible, but it isn't automatically added. The "
                          "committee still decides.", show="Eligible is not the same as added"),
             ]),
        dict(id="rules", chapter="Rules to get in", kind="compare", fixed=True,
             heading="Main rules for a NEW member (2026)",
             cols=["Rule", "What it asks"],
             rows=[["US domicile", "A US company filing US reports"],
                   ["Size", "Market cap about $22.7 billion+"],
                   ["Float", "Float factor at least 0.10"],
                   ["Liquidity", "Liquidity ratio at least 0.75"],
                   ["Profits", "Positive GAAP earnings (see next)"],
                   ["Not eligible", "ADRs, ETFs, SPACs, closed-end funds"]],
             segs=[
                 dict(rows=0, say="To be added, a company has to pass several rules. Here are the main ones, as of the "
                                  "July twenty twenty six methodology."),
                 dict(rows=1, say="It must be a US company, which means, among other things, that it files the US "
                                  "periodic reports, like the yearly ten K report."),
                 dict(rows=2, say="It must be big: a total market cap of at least about twenty two point seven billion "
                                  "dollars."),
                 dict(rows=3, say="Enough of its shares must be available to the public: a float factor of at least "
                                  "zero point one."),
                 dict(rows=4, say="Its shares must trade actively enough, measured by a liquidity ratio of at least "
                                  "zero point seven five. We'll work one out in a moment."),
                 dict(rows=5, say="It must be profitable, which we'll also look at next."),
                 dict(rows=6, say="And some things can't join at all, like A D Rs, E T Fs, SPACs, closed-end funds and "
                                  "royalty trusts."),
             ]),
        dict(id="size", chapter="The size threshold", kind="cards", fixed=True, heading="The size threshold",
             segs=[
                 dict(say="That market cap threshold of about twenty two point seven billion dollars has been in place "
                          "since July first, twenty twenty five.", show="About $22.7B since July 1, 2025"),
                 dict(say="It was twenty point five billion from January twenty twenty five, and lower before that. "
                          "S&P raises it from time to time as the market grows.", show="Was $20.5B; raised over time"),
                 dict(say="S&P says the threshold aims at about the eighty fifth percentile of the S&P Total Market "
                          "Index, a much broader index of US shares, sorted by size.",
                      show="Aims near the 85th percentile by size"),
                 dict(say="There's a second size test on the share line itself: its float-adjusted market cap must be "
                          "at least half the threshold, so about eleven point three five billion at the twenty twenty six level.",
                      show="Share line: at least half the threshold"),
                 dict(say="These figures will change, so treat them as a snapshot from twenty twenty six, and check "
                          "S&P's methodology for the current numbers.", show="A 2026 snapshot: check the methodology"),
             ]),
        dict(id="profit", chapter="The profit test", kind="compare", fixed=True,
             heading="The profit test (example, $ millions)",
             cols=["Earnings", "Company X", "Company Y"],
             rows=[["Oldest quarter", "+300", "-100"],
                   ["2nd quarter", "+200", "+300"],
                   ["3rd quarter", "+100", "+200"],
                   ["Latest quarter", "-100", "+100"],
                   ["4-quarter sum", "+500", "+500"],
                   ["Passes?", "No: latest is a loss", "Yes"]],
             segs=[
                 dict(rows=0, say="Now the profit test, which S&P calls financial viability. GAAP earnings from "
                                  "continuing operations must be positive in two ways."),
                 dict(rows=0, say="GAAP means the official accounting rules in the US. Both the most recent quarter, "
                                  "and the sum of the last four quarters, must show a profit. Example numbers now."),
                 dict(rows=4, say="Here are two made-up companies, in millions of dollars. Company X earned money in "
                                  "three quarters, then lost one hundred million in the latest one."),
                 dict(rows=5, say="Both companies earned five hundred million in total over the four quarters."),
                 dict(rows=6, say="But company X fails, because its latest quarter is a loss. Company Y passes: its "
                                  "latest quarter and its four quarter total are both positive."),
                 dict(rows=6, say="So even a very large company can be left out if it isn't profitable. Big is not "
                                  "enough. The rule asks for profits too."),
             ]),
        dict(id="liquidity", chapter="The liquidity test", kind="flow", fixed=True,
             heading="The liquidity test (example numbers)",
             nodes=[("Traded", "$30B a year"), ("Float cap", "$25B"), ("Ratio", "30 / 25 = 1.2"),
                    ("Rule", "At least 0.75"), ("Result", "Passes")],
             segs=[
                 dict(upto=0, say="Next, liquidity: whether a share trades actively enough. Example numbers. Over a "
                                  "year, thirty billion dollars' worth of this company's shares changed hands."),
                 dict(upto=1, say="Its float-adjusted market cap is twenty five billion dollars."),
                 dict(upto=2, say="The float-adjusted liquidity ratio is the yearly dollar value traded, divided by "
                                  "the float-adjusted market cap. Thirty divided by twenty five is one point two."),
                 dict(upto=3, say="The rule asks for at least zero point seven five. S&P also wants at least two "
                                  "hundred and fifty thousand shares traded in each of the six months before."),
                 dict(upto=4, say="One point two is above zero point seven five, so this company passes."),
                 dict(upto=4, note="If only $15B traded: 15 / 25 = 0.6, which fails.",
                      say="If only fifteen billion dollars had traded, the ratio would be zero point six, and it would "
                          "fail. Index funds need shares they can actually buy and sell."),
             ]),
        dict(id="members", chapter="Existing members", kind="cards", heading="What about existing members?", segs=[
            dict(say="Here's a detail that confuses many people. Those rules are for adding a company.",
                 show="The rules are for ADDING a company"),
            dict(say="A current member is not removed just because it misses one of them, for example if it has one "
                     "bad quarter, or its market cap drops below the threshold.",
                 show="Members aren't dropped for missing one rule"),
            dict(say="Members are usually removed when something bigger happens: they're taken over, they merge, or "
                     "the committee decides they no longer represent the large company market.",
                 show="Removed after takeovers, mergers, big changes"),
            dict(say="This keeps the index stable, so it isn't changing members every time prices wiggle.",
                 show="Stability: fewer needless changes"),
        ]),
        dict(id="rebalance", chapter="The quarterly rebalance", kind="cards", fixed=True,
             heading="The quarterly rebalance", segs=[
                 dict(say="Now a very common myth: that the S&P 500 adds and removes stocks every quarter. It doesn't. "
                          "There's no scheduled reconstitution.", show="Myth: members change every quarter"),
                 dict(say="What does happen every quarter is a rebalance. S&P updates each member's share count and "
                          "its float factor, so the weights stay accurate.", show="Rebalance: share counts and floats"),
                 dict(say="It takes effect after the close on the third Friday of March, June, September and "
                          "December.", show="After the close, 3rd Friday of Mar/Jun/Sep/Dec"),
                 dict(say="Index funds adjust their holdings to match, so trading near the close on those days can be "
                          "heavy. We look at closing auctions in the lesson of this series called Trading the Index "
                          "Open and Close.", show="Heavy trading near those closes"),
                 dict(say="And in June twenty twenty six, after a public consultation, S&P said there would be no "
                          "changes to the S&P 500 methodology.", show="June 2026: no methodology changes"),
             ]),
        dict(id="classes", chapter="More than 500 lines", kind="cards", heading="500 companies, more share lines",
             segs=[
                 dict(say="Here's a fun fact for your next quiz night. The S&P 500 has about five hundred companies, "
                          "but a few more than five hundred share lines.", show="About 500 companies, a few more lines"),
                 dict(say="That's because some companies have two kinds of listed shares, called share classes. For "
                          "example, two classes with different voting rights.",
                      show="SHARE CLASSES: two kinds of shares"),
                 dict(say="The methodology includes each listed share class separately, but it judges eligibility at "
                          "the company level.", show="Each listed class is included separately"),
                 dict(say="The exact number of lines changes from time to time, so just remember: about five hundred "
                          "companies, and a few more lines.", show="The exact count changes"),
             ]),
        dict(id="sectors", chapter="The 11 sectors", kind="cards", fixed=True, heading="The 11 GICS sectors", segs=[
            dict(say="Every member belongs to a sector. The S&P 500 uses GICS, the Global Industry Classification "
                     "Standard, built by MSCI and S&P Dow Jones Indices.", show="GICS: by MSCI and S&P DJI"),
            dict(say="GICS has eleven sectors: energy, materials, industrials, consumer discretionary and consumer "
                     "staples.", show="Energy, Materials, Industrials, 2 x Consumer"),
            dict(say="Then health care, financials, information technology, communication services, utilities, and "
                     "real estate.", show="Health Care, Financials, IT, Comm, Utilities, RE"),
            dict(say="A company gets its sector mainly from where its revenues come from, and the classification is "
                     "reviewed every year. SPY's issuer says the index holds companies in all eleven sectors.",
                 show="Based mainly on revenues, reviewed yearly"),
            dict(say="Sector weights change all the time, so we won't quote them. The lesson of this series called "
                     "Sector Rotation and the 11 Sectors goes much deeper.", show="More in: Sector Rotation"),
        ]),
        dict(id="addition", chapter="When a stock is added", kind="flow", heading="When a company is added",
             nodes=[("Decision", "Committee agrees"), ("Announced", "Usually days ahead"),
                    ("Funds buy", "Index funds adjust"), ("Effective", "Joins the index"), ("Weight", "Float-adjusted")],
             segs=[
                 dict(upto=0, say="What happens when a company is added? First, the committee agrees on the change."),
                 dict(upto=1, say="It's announced ahead of time, usually at least three business days before it "
                                  "takes effect."),
                 dict(upto=2, say="Funds that track the index must own the new member, and sell the one that leaves. "
                                  "So trading in both can be very heavy around the change."),
                 dict(upto=3, say="On the effective date, the company joins the index, and its float-adjusted market "
                                  "cap sets its weight."),
                 dict(upto=4, say="Some traders try to trade these events, but prices may already have moved by the "
                                  "time you hear the news, and nothing about it is certain. It's not a free lunch."),
             ]),
        dict(id="matters", chapter="Why traders care", kind="cards", fixed=True, heading="Why traders care", segs=[
            dict(say="Why does all this matter to a trader? Because the S&P 500 sits at the centre of a lot of "
                     "products and rules.", show=None),
            dict(say="ETFs like SPY track it, and CME's E-mini S&P 500 futures are based on it. Those are examples, "
                     "not recommendations.", show="SPY and E-mini S&P 500 futures follow it"),
            dict(say="The VIX, often called the fear index, is calculated from S&P 500 option prices. It has its own "
                     "lesson in this series, The VIX and Market Fear.", show="The VIX comes from S&P 500 options"),
            dict(say="And US market-wide circuit breakers are measured on it: a seven or thirteen percent drop before "
                     "three twenty five p.m. Eastern pauses all US stock trading for fifteen minutes, and a twenty "
                     "percent drop stops trading for the day.", show="Circuit breakers: 7%, 13%, 20%"),
        ]),
        dict(id="myths", chapter="Myths and mistakes", kind="cards", heading="Myths and mistakes", segs=[
            dict(say="Let's clear up the common myths.", show=None),
            dict(say="Myth one: it's just the five hundred biggest US companies. No. A committee picks it, using rules "
                     "that include profits and liquidity.", show="Not just the 500 biggest"),
            dict(say="Myth two: it changes members every quarter. No. Changes happen as needed. The quarterly event "
                     "is a rebalance of shares and floats.", show="No quarterly membership review"),
            dict(say="Myth three: every member counts the same. No. It's weighted by float-adjusted market cap, so "
                     "the giants count most.", show="Not equal weights"),
            dict(say="And mistake four: treating its past as a promise. The index has had deep falls, and past "
                     "results don't tell you what comes next.", show="Its past is not a promise"),
        ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="Who decides which companies join the S&P 500?",
                      options=["A computer ranking", "An Index Committee", "The companies themselves"], answer=1,
                      tag="THE COMMITTEE"),
                 dict(text="Latest quarter: a loss. Four-quarter sum: a profit. Can it be added?",
                      options=["Yes", "No", "Only in December"], answer=1, tag="THE PROFIT TEST"),
                 dict(text="What happens on the third Friday of Mar/Jun/Sep/Dec?",
                      options=["Full membership review", "Share and float update", "Nothing"], answer=1,
                      tag="THE REBALANCE"),
             ],
             segs=(_q(0, "Quiz time. Question one. Who decides which companies join the S&P 500? A, a computer ranking. "
                         "B, an Index Committee. Or C, the companies themselves.",
                      "The answer is B, an Index Committee.",
                      "S&P Dow Jones Indices staff sit on the committee. It meets monthly and makes changes as needed.") +
                   _q(1, "Question two. A company's latest quarter shows a loss, but its last four quarters add up to a "
                         "profit. Can it be added? A, yes. B, no. Or C, only in December.",
                      "The answer is B, no.",
                      "Both the latest quarter and the sum of the last four quarters must be positive for a new "
                      "member.") +
                   _q(2, "Question three. What happens after the close on the third Friday of March, June, September "
                         "and December? A, a full membership review. B, an update of share counts and float factors. "
                         "Or C, nothing.",
                      "The answer is B, an update of share counts and float factors.",
                      "That's the quarterly rebalance. Members are added and removed as needed, not on a schedule.")),
             ),
        dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
            dict(say="Let's recap.", show=None),
            dict(say="The S&P 500 measures large US companies, about five hundred of them, weighted by float-adjusted "
                     "market cap.", show="Large US companies, float-cap weighted"),
            dict(say="A committee picks it. New members must pass rules on size, float, liquidity and profits.",
                 show="Committee + rules on size, float, liquidity, profit"),
            dict(say="There's no scheduled reconstitution. The quarterly rebalance updates shares and floats.",
                 show="Quarterly rebalance, not a review"),
            dict(say="It has a few more share lines than companies, and members in all eleven GICS sectors.",
                 show="More lines than companies; 11 sectors"),
            dict(say="Thresholds change, so check S&P Dow Jones Indices for the current rules.",
                 show="Check S&P DJI for current rules"),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson of this series, we'll look at a very different rulebook: The Nasdaq-100 and "
                     "Tech Concentration.", show="Next: The Nasdaq-100 and Tech"),
            dict(say="Every lesson in this series is in the Stock Indices Trading playlist, in order.",
                 show="Playlist: Stock Indices Trading"),
            dict(say="Thanks for watching, and see you in indices lesson four.", show="See you in lesson 4"),
        ]),
    ],
)


# ------------------------------------------------------------------ A-131  (topic 570)
LESSONS["a131_nasdaq100_tech_concentration"] = dict(
    code="A-131", track="A", topics=[570], playlist=INDICES, series=SERIES,
    title="The Nasdaq-100 and Tech Concentration",
    titles=["How the Nasdaq-100 Works: Rules, the December Reconstitution and Weight Caps (Indices Lesson 4)",
            "Nasdaq-100 Explained for Beginners: Fast Entry, the 2026 Rule Changes and Tech Concentration",
            "Why a Few Giants Move the Nasdaq-100: Capped Weights and Concentration, Explained"],
    thumb=("NASDAQ-100", "& TECH", "CONCENTRATION"), thumb_tag="INDICES LESSON 4",
    thumb_setup="impulse", panel_tag="INDICES\nlesson 4",
    level="Stock Indices Trading - lesson 4", seo_setup=None,
    extra_tags=["nasdaq 100 explained", "how the nasdaq 100 works", "nasdaq 100 reconstitution",
                "nasdaq 100 rules 2026", "nasdaq 100 fast entry", "nasdaq 100 weight cap", "tech concentration",
                "nasdaq 100 vs s&p 500", "stock indices for beginners"],
    hashtags=["#nasdaq100", "#stockmarket", "#indextrading", "#learntotrade"],
    summary=("Lesson 4 of the Stock Indices Trading series from the ShinobiMaster Trading Academy. Learn how the "
             "Nasdaq-100 works: who can join, why it is rules-based instead of committee-picked, the December "
             "reconstitution and its buffer, the quarterly checks and the new Fast Entry rule from May 2026, the weight "
             "caps on the giants, and what tech concentration means for traders. Rules as of the 2026 methodology; all "
             "examples are illustrative. Education, not financial advice."),
    objectives=["What the Nasdaq-100 measures",
                "Who can join: the eligibility rules",
                "The December reconstitution and its buffer",
                "Quarterly checks and the new Fast Entry rule",
                "The weight caps on the giants",
                "Tech concentration, mistakes and a quiz"],
    facts_checked="2026-12-06",
    sources=[_NDX_METH, _NDX_FAQ, _NDX_NEWS, _NDX_RECON, _QQQ, _CME_NQ],
    scenes=[
        dict(id="intro", chapter="Intro", kind="pattern", path=_IDX_UP, noise=0.02,
             segs=[
                 dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="Some days, a handful of giant companies report results, and a whole index jumps or drops "
                          "with them. The Nasdaq-100 is famous for that."),
                 dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="To understand why, you need its rulebook: who gets in, how often it changes, and how Nasdaq "
                          "stops the biggest members from taking over."),
                 dict(upto=33, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="This is lesson four of the Stock Indices Trading series: The Nasdaq-100 and Tech "
                          "Concentration. The rules changed in May twenty twenty six, and we'll use the new version."),
                 dict(upto=33, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="Education, not financial advice. Charts and examples are illustrative, and for anything "
                          "current, check Nasdaq's methodology and announcements."),
             ]),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan for this lesson.", show=None),
            dict(say="First, what the Nasdaq-100 is designed to measure, and what it leaves out.",
                 show="What the Nasdaq-100 measures"),
            dict(say="Then the rules a company must pass to join.", show="Who can join"),
            dict(say="Next, the yearly reconstitution in December, and its clever buffer.",
                 show="The December reconstitution"),
            dict(say="Then the quarterly checks, including the new Fast Entry rule, and the caps on the giants.",
                 show="Fast Entry and the weight caps"),
            dict(say="And finally, what tech concentration means for traders, the common mistakes, and a quiz.",
                 show="Concentration, mistakes, quiz"),
        ]),
        dict(id="what", chapter="What it measures", kind="cards", fixed=True, heading="What the Nasdaq-100 measures",
             segs=[
                 dict(say="The Nasdaq-100 is designed to measure one hundred of the largest non-financial companies "
                          "listed on the Nasdaq stock market.", show="100 of the largest non-financial Nasdaq firms"),
                 dict(say="It uses modified market cap weighting. Bigger companies count more, but the giants are "
                          "capped. We met that idea in the lesson of this series called How Indices Are Weighted.",
                      show="Modified market cap weights, with caps"),
                 dict(say="It's calculated in real time, and published from nine thirty and one second in the morning "
                          "until five sixteen p.m. Eastern.", show="Published 9:30:01 am - 5:16 pm ET"),
                 dict(say="And it's not the same thing as 'the Nasdaq' you hear on the news, which usually means the "
                          "broader Nasdaq Composite index, with far more members.",
                      show="Not the same as the Nasdaq Composite"),
             ]),
        dict(id="icb", chapter="Non-financial, by ICB", kind="cards", heading="What 'non-financial' means", segs=[
            dict(say="Non-financial sounds simple, but it has an exact meaning. Nasdaq uses the Industry "
                     "Classification Benchmark, or I C B, run by FTSE Russell.", show="ICB: FTSE Russell's classification"),
            dict(say="That's different from GICS, the sector system the S&P 500 uses. So a company can be labelled "
                     "differently in the two systems.", show="Not GICS, like the S&P 500 uses"),
            dict(say="Companies in the ICB Financials industry, like banks and insurers, are left out.",
                 show="ICB Financials are left out"),
            dict(say="Real estate companies are allowed, unless they're REITs, real estate investment trusts.",
                 show="Real estate allowed, except REITs"),
            dict(say="So the index isn't only technology. It can hold companies from many non-financial "
                     "industries. It's just that tech giants tend to be the biggest members.",
                 show="Not only tech, but tech giants weigh most"),
        ]),
        dict(id="rules", chapter="Rules to get in", kind="compare", fixed=True,
             heading="Main rules to join (2026)",
             cols=["Rule", "What it asks"],
             rows=[["Listing", "Primary listing on a Nasdaq exchange"],
                   ["Industry", "Not in ICB Financials"],
                   ["Size", "No minimum: ranked by market cap"],
                   ["Liquidity", "About $5 million+ traded per day"],
                   ["Seasoning", "Usually 3 full months listed"]],
             segs=[
                 dict(rows=0, say="Here are the main rules to join, from the twenty twenty six methodology."),
                 dict(rows=1, say="The company's primary listing must be on a Nasdaq exchange."),
                 dict(rows=2, say="It must not be in the I C B Financials industry."),
                 dict(rows=3, say="There's no minimum market cap. Instead, companies are ranked by size, and the "
                                  "biggest ones get in."),
                 dict(rows=4, say="Its average daily value traded over three months must be at least five million "
                                  "dollars."),
                 dict(rows=5, say="And it usually needs to have been trading for three full months. That's called "
                                  "seasoning. The new Fast Entry rule, coming up soon, is the big exception."),
             ]),
        dict(id="rulesbased", chapter="Rules, not a committee", kind="compare", fixed=True,
             heading="Nasdaq-100 vs S&P 500: who decides",
             cols=["", "S&P 500", "Nasdaq-100"],
             rows=[["Picked by", "An Index Committee", "Mechanical rules"],
                   ["Profit test", "Yes", "No"],
                   ["Financials", "Included", "Left out"],
                   ["Big review", "None scheduled", "Every December"]],
             segs=[
                 dict(rows=0, say="This is the biggest difference from the S&P 500."),
                 dict(rows=1, say="The S&P 500 is picked by a committee. Nasdaq says that, unlike the S&P 500, "
                                  "Nasdaq-100 additions don't need committee approval. The rules decide."),
                 dict(rows=2, say="The S&P 500 asks for profits. The Nasdaq-100 rules we just saw have no profit "
                                  "test."),
                 dict(rows=3, say="The S&P 500 includes banks and insurers. The Nasdaq-100 leaves financial companies "
                                  "out."),
                 dict(rows=4, say="And the S&P 500 changes members as needed, while the Nasdaq-100 has one big yearly "
                                  "review, every December. Let's look at it."),
             ]),
        dict(id="december", chapter="The December review", kind="flow", fixed=True,
             heading="The yearly reconstitution",
             nodes=[("Snapshot", "Last trading day Nov"), ("Rank", "By market cap"), ("Select", "With a buffer"),
                    ("Announce", "In December"), ("Starts", "Open after 3rd Fri")],
             segs=[
                 dict(upto=0, say="Once a year, Nasdaq rebuilds the list. It's called the annual reconstitution. The "
                                  "reference date is the last trading day of November."),
                 dict(upto=1, say="Eligible companies are ranked by their full market cap."),
                 dict(upto=2, say="Then the members are selected using a buffer, which we'll see on the next screen."),
                 dict(upto=3, say="The changes are announced in December, ahead of the effective date."),
                 dict(upto=4, say="They take effect at the market open on the first trading day after the third "
                                  "Friday of December."),
                 dict(upto=4, note="Dec 2026: 3rd Friday = Dec 18. Check Nasdaq.",
                      say="In December twenty twenty five there were six additions and six deletions. For twenty "
                          "twenty six, the third Friday is December eighteenth, so the rule points to Monday, "
                          "December twenty first. Check Nasdaq's announcement to be sure."),
             ]),
        dict(id="buffer", chapter="The selection buffer", kind="compare", fixed=True,
             heading="Who makes the list (in order)",
             cols=["Step", "Rule"],
             rows=[["1", "Top 75 by market cap: in"],
                   ["2", "Members ranked 1-100: stay"],
                   ["3", "Members ranked 101-125: stay*"],
                   ["4", "Any gaps: largest non-members"],
                   ["*", "If top 100 at the last review, or added since"]],
             segs=[
                 dict(rows=0, say="Here's the selection, in order. It's designed so members don't flip in and out "
                                  "every year."),
                 dict(rows=1, say="Step one: every eligible company ranked in the top seventy five by market cap gets "
                                  "in, member or not."),
                 dict(rows=2, say="Step two: current members ranked in the top one hundred stay."),
                 dict(rows=4, say="Step three: current members ranked one hundred and one to one hundred and twenty "
                                  "five can stay too, if they were in the top one hundred at the last reconstitution, "
                                  "or were added since."),
                 dict(rows=5, say="Step four: any places left are filled by the largest non-members."),
                 dict(rows=5, say="So, example: a non-member ranked number ninety doesn't get in automatically. It "
                                  "only gets in if a place is free. That buffer reduces needless turnover."),
             ]),
        dict(id="quarterly", chapter="Quarterly checks", kind="cards", fixed=True,
             heading="Quarterly checks and Fast Entry", segs=[
                 dict(say="Between the December reviews, there are quarterly rebalances in March, June and September. "
                          "They take effect at the open after the third Friday.", show="Quarterly: March, June, September"),
                 dict(say="Share counts are updated. And any member that has fallen outside the top one hundred and "
                          "twenty five is removed and replaced.", show="Members outside the top 125: removed"),
                 dict(say="New since May first, twenty twenty six: Fast Entry. Any non-member that ranks in the top "
                          "forty is added at the quarterly rebalance.", show="FAST ENTRY: top-40 newcomers added"),
                 dict(say="It's meant for very large new listings, so they don't have to wait for December.",
                      show="For very large new listings"),
                 dict(say="Because of Fast Entry, the index can briefly hold more than one hundred companies. So "
                          "'exactly one hundred' is no longer always true.", show="Can briefly hold more than 100"),
             ]),
        dict(id="changes2026", chapter="What changed in 2026", kind="compare", fixed=True,
             heading="The May 1, 2026 rule changes",
             cols=["Topic", "Before", "From May 2026"],
             rows=[["New giants", "Wait for a review", "Fast Entry if top 40"],
                   ["Low float", "No 3x limit", "Shares capped at 3x float"],
                   ["10% float rule", "Required", "Rule removed"]],
             segs=[
                 dict(rows=0, say="Because so many older articles describe the old rules, here's a quick before and "
                                  "after of the May first, twenty twenty six changes."),
                 dict(rows=1, say="Before, a very large new listing had to wait for a scheduled review. Now, Fast "
                                  "Entry can add a non-member that ranks in the top forty at the next quarterly "
                                  "rebalance."),
                 dict(rows=2, say="Low-float companies, where only a small part of the shares can trade, now have "
                                  "their shares capped at three times the free float for weighting. Nasdaq first "
                                  "proposed five times, then chose three."),
                 dict(rows=3, say="And the old rule that a company needed at least ten percent of its shares in free "
                                  "float was removed. So some low-float companies that were shut out before may now qualify, with a capped weight."),
                 dict(rows=3, say="Nasdaq explained these changes in its newsroom and a frequently asked questions "
                                  "document. Both are linked in the description."),
             ]),
        dict(id="caps", chapter="Caps on the giants", kind="compare", fixed=True,
             heading="Weight caps (2026 methodology)",
             cols=["Rule", "What happens"],
             rows=[["Trigger", "A company above 24%"],
                   ["Stage 1", "No company above 20%"],
                   ["Stage 2", "Firms over 4.5%, if 48%+ in total: cut to 40%"],
                   ["Special", "Can happen after any day's close"],
                   ["Yearly", "Top 5 at 40%+: cut to 38.5%"],
                   ["Low float", "Shares counted: max 3x free float"]],
             segs=[
                 dict(rows=0, say="Now the caps. These rules stop a few giants from swallowing the index. They're "
                                  "detailed, so we'll take them slowly."),
                 dict(rows=1, say="At a quarterly rebalance, the capping starts if any company's weight is above "
                                  "twenty four percent."),
                 dict(rows=2, say="Stage one: no company may be above twenty percent."),
                 dict(rows=3, say="Stage two: take every company weighing more than four and a half percent. If "
                                  "together they make up forty eight percent or more, that group is cut to forty "
                                  "percent in total."),
                 dict(rows=4, say="A special rebalance can also happen if, at any day's close, a company is above "
                                  "twenty four percent, or that big group is above forty eight."),
                 dict(rows=5, say="At the yearly reconstitution there are extra limits. For example, if the top five "
                                  "add up to forty percent or more, they're cut to thirty eight and a half."),
                 dict(rows=6, say="And new in twenty twenty six: for weighting, a company's shares are capped at three "
                                  "times its free float shares, so a company with very few tradable shares can't get "
                                  "an oversized weight."),
             ]),
        dict(id="capexample", chapter="A capping example", kind="flow", fixed=True,
             heading="Stage 2, simplified (example numbers)",
             nodes=[("Giants", "5 at 10% each"), ("Total", "50%: over 48%"), ("Cut", "To 40% in total"),
                    ("Each", "Now 8%"), ("Others", "50% becomes 60%")],
             segs=[
                 dict(upto=0, say="Let's make stage two concrete with example numbers. Say five companies each weigh "
                                  "ten percent, and each is above four and a half percent."),
                 dict(upto=1, say="Together they make up fifty percent, which is above the forty eight percent line."),
                 dict(upto=2, say="So the group is cut to forty percent in total."),
                 dict(upto=3, say="Forty divided by five: each giant now weighs eight percent instead of ten."),
                 dict(upto=4, say="The ten percent that was cut goes to the other members. Together they rise from "
                                  "fifty to sixty percent of the index."),
                 dict(upto=4, note="Simplified: the real process has more steps.",
                      say="The real process has more steps and limits, so this is a simplified picture. But the idea "
                          "is clear: the giants still lead, just a bit less."),
             ]),
        dict(id="concentration", chapter="Tech concentration", kind="cards",
             heading="What tech concentration means", segs=[
                 dict(say="Even after capping, the biggest members of the Nasdaq-100 carry a large share of the index. "
                          "Many of them are technology and internet giants.", show="A few giants carry a big share"),
                 dict(say="That's what people mean by tech concentration: a lot of the index's moves come from a "
                          "small number of companies, often in related businesses.", show="Many moves come from few firms"),
                 dict(say="When those giants rise together, the index can look very strong, even if many smaller "
                          "members are flat or falling.", show="Strong index, weak typical member: possible"),
                 dict(say="And when they fall together, there's little to cushion the drop, because they often react "
                          "to the same news.", show="Falls together: little cushion"),
                 dict(say="Weights change every day, so we won't quote current numbers. Check Nasdaq, or a tracking "
                          "fund's holdings page, for today's figures.", show="Check today's weights at the source"),
             ]),
        dict(id="trading", chapter="What it means for you", kind="cards", heading="What it means for traders",
             segs=[
                 dict(say="So what does this mean if you trade a Nasdaq-100 product, like the QQQ fund or the E-mini "
                          "Nasdaq-100 future? Those are examples, not recommendations.", show=None),
                 dict(say="Earnings from the biggest members can move the whole index. Many companies report after the "
                          "four p.m. close, so index futures can move in the evening.",
                      show="Giant earnings can move the whole index"),
                 dict(say="Its moves can differ a lot from a broader index on the same day, because the mix of "
                          "companies is different.", show="It can diverge from broader indices"),
                 dict(say="Check breadth too: are most members joining the move, or just the giants? That has its own "
                          "lesson in this series, Market Breadth: Advance-Decline and New Highs.",
                      show="Check breadth, not just the level"),
                 dict(say="And remember that concentration is a risk, not a signal. It doesn't tell you which way the "
                          "next move goes.", show="Concentration is a risk, not a signal"),
             ]),
        dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
            dict(say="Let's finish the teaching part with the most common mistakes.", show=None),
            dict(say="Mistake one: mixing up the Nasdaq-100 with the Nasdaq Composite. They're different indices.",
                 show="Nasdaq-100 is not the Composite"),
            dict(say="Mistake two: calling it a pure tech index. It holds many non-financial sectors, even if tech "
                     "giants weigh the most.", show="Not a pure tech index"),
            dict(say="Mistake three: using old rules. The methodology changed in May twenty twenty six, with Fast "
                     "Entry and new float limits.", show="Using pre-2026 rules"),
            dict(say="Mistake four: assuming the giants' weights can grow forever. The caps cut them back when the "
                     "limits are hit.", show="Forgetting the caps"),
        ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="Which companies can NOT join the Nasdaq-100?",
                      options=["Retailers", "ICB Financials", "Drug makers"], answer=1, tag="ELIGIBILITY"),
                 dict(text="When is the Nasdaq-100's big yearly review?", options=["March", "June", "December"],
                      answer=2, tag="RECONSTITUTION"),
                 dict(text="Why can the index briefly hold more than 100 companies?",
                      options=["Fast Entry", "Share classes only", "A mistake"], answer=0, tag="FAST ENTRY"),
             ],
             segs=(_q(0, "Quiz time. Question one. Which companies can not join the Nasdaq-100? A, retailers. B, "
                         "companies in the I C B Financials industry. Or C, drug makers.",
                      "The answer is B, I C B Financials.",
                      "The Nasdaq-100 measures non-financial companies, as defined by I C B, so banks and insurers are "
                      "left out.") +
                   _q(1, "Question two. When is the Nasdaq-100's big yearly review, the reconstitution? A, March. B, "
                         "June. Or C, December.",
                      "The answer is C, December.",
                      "Changes take effect at the open on the first trading day after the third Friday of December.") +
                   _q(2, "Question three. Why can the Nasdaq-100 briefly hold more than one hundred companies? A, Fast "
                         "Entry. B, share classes only. Or C, a mistake.",
                      "The answer is A, Fast Entry.",
                      "Since May twenty twenty six, a non-member ranked in the top forty is added at a quarterly "
                      "rebalance, which can push the count above one hundred for a while.")),
             ),
        dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
            dict(say="Let's recap.", show=None),
            dict(say="The Nasdaq-100 holds about one hundred of the largest non-financial Nasdaq-listed companies, "
                     "with financials defined by I C B.", show="About 100 big non-financial Nasdaq firms"),
            dict(say="It's rules-based, not committee-picked, and reviewed every December with a buffer.",
                 show="Rules-based; yearly review in December"),
            dict(say="Quarterly checks remove members outside the top one hundred and twenty five, and Fast Entry adds "
                     "top forty newcomers.", show="Quarterly checks and Fast Entry"),
            dict(say="Caps cut the giants back, with a twenty four percent trigger and a twenty percent limit.",
                 show="Caps: 24% trigger, 20% limit"),
            dict(say="Even so, a few giants carry a big share. That's tech concentration, a risk to understand, not a "
                     "signal.", show="Concentration: a risk, not a signal"),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson of this series, we'll meet the oldest and the smallest of the big four: The "
                     "Dow and the Russell 2000.", show="Next: The Dow and the Russell 2000"),
            dict(say="Every lesson in this series is in the Stock Indices Trading playlist, in order.",
                 show="Playlist: Stock Indices Trading"),
            dict(say="Thanks for watching, and see you in indices lesson five.", show="See you in lesson 5"),
        ]),
    ],
)


# ------------------------------------------------------------------ A-132  (topic 571)
LESSONS["a132_dow_russell2000"] = dict(
    code="A-132", track="A", topics=[571], playlist=INDICES, series=SERIES,
    title="The Dow and the Russell 2000",
    titles=["The Dow and the Russell 2000 Explained: Price Weighting, the Divisor, Small Caps (Indices Lesson 5)",
            "How the Dow Jones Industrial Average Works, and What the Russell 2000 Measures",
            "Dow vs Russell 2000 for Beginners: 30 Giants vs 2,000 Small Caps, and the 2026 Recon Change"],
    thumb=("THE DOW", "& RUSSELL", "2000"), thumb_tag="INDICES LESSON 5",
    thumb_setup="sr_flip", panel_tag="INDICES\nlesson 5",
    level="Stock Indices Trading - lesson 5", seo_setup=None,
    extra_tags=["dow jones explained", "how the dow is calculated", "dow divisor", "price weighted index",
                "russell 2000 explained", "russell reconstitution", "small cap stocks", "russell 1000 vs 2000",
                "stock indices for beginners"],
    hashtags=["#dowjones", "#russell2000", "#stockmarket", "#learntotrade"],
    summary=("Lesson 5 of the Stock Indices Trading series from the ShinobiMaster Trading Academy. Learn how the Dow "
             "Jones Industrial Average works: 30 companies, price weighting, the divisor and the committee. Then the "
             "Russell 2000: how FTSE Russell ranks US companies by size, what small caps are, and why the Russell "
             "reconstitution now happens twice a year from 2026. All index levels and divisors shown are illustrative. "
             "Education, not financial advice."),
    objectives=["What the Dow is, and how it's calculated",
                "The Dow divisor, with example numbers",
                "Who picks the 30 Dow companies",
                "The Russell 3000, 1000 and 2000",
                "Rank day and the new twice-a-year reconstitution",
                "Comparing the indices, mistakes and a quiz"],
    facts_checked="2026-12-06",
    sources=[_CME_YM, _SPDJI_MATH, _CNBC_DOW, _CME_RUSSELL, _FTSE_DEC, _FTSE_SA],
    scenes=[
        dict(id="intro", chapter="Intro", kind="pattern", path=_IDX_DOWN, noise=0.018,
             segs=[
                 dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="Headlines love big numbers: the Dow drops five hundred points! But is that a big day, or a "
                          "quiet one? You'll be able to tell by the end of this lesson."),
                 dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="Today we cover two very different indices. The Dow: just thirty giants, weighted in an "
                          "unusual way. And the Russell 2000: two thousand smaller companies."),
                 dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="This is lesson five of the Stock Indices Trading series: The Dow and the Russell 2000."),
                 dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="Education, not financial advice. Charts, index levels and divisors in this lesson are "
                          "illustrative, not today's values."),
             ]),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan for this lesson.", show=None),
            dict(say="First, what the Dow is, and how its number is calculated.", show="What the Dow is"),
            dict(say="Then the Dow divisor, with example numbers, and who picks the thirty companies.",
                 show="The divisor and the committee"),
            dict(say="Next, the Russell family: the three thousand, the one thousand and the two thousand.",
                 show="The Russell 3000, 1000 and 2000"),
            dict(say="Then rank day, and the big twenty twenty six change to twice a year reconstitution.",
                 show="Rank day and the 2026 change"),
            dict(say="And finally, a side by side comparison, the common mistakes, and a quiz.",
                 show="Comparison, mistakes, quiz"),
        ]),
        dict(id="dow", chapter="The Dow at a glance", kind="cards", fixed=True, heading="The Dow at a glance",
             segs=[
                 dict(say="The Dow Jones Industrial Average, the D J I A, is run by S&P Dow Jones Indices. It dates "
                          "from eighteen ninety six, which makes it one of the oldest indices still in use.",
                      show="DJIA: dates from 1896"),
                 dict(say="CME describes it as a price weighted index that tracks thirty of the largest companies in "
                          "leading sectors of the US economy.", show="30 large US companies"),
                 dict(say="Despite the name, it's no longer only industrial companies. The name is history.",
                      show="'Industrial' is just history now"),
                 dict(say="The big difference from the S&P 500 and the Nasdaq-100 is price weighting. A higher priced "
                          "share moves it more, whatever the company's size.", show="Price weighted: high price counts more"),
             ]),
        dict(id="calc", chapter="How it's calculated", kind="flow", fixed=True, heading="How the Dow is calculated",
             nodes=[("Add up", "30 share prices"), ("Divide", "By the divisor"), ("Result", "The Dow level"),
                    ("Divisor", "Below 1"), ("So", "$1 = several points")],
             segs=[
                 dict(upto=0, say="The calculation is simple. Take the share prices of all thirty members, and add "
                                  "them up."),
                 dict(upto=1, say="Then divide by a special number called the Dow divisor."),
                 dict(upto=2, say="The result is the Dow level you see on the news."),
                 dict(upto=3, say="Here's the twist. Over the years, the divisor has been adjusted many times, and it "
                                  "is now a small number below one."),
                 dict(upto=4, say="Dividing by a number below one makes the result bigger. So a one dollar move in any "
                                  "single Dow stock moves the Dow by several points."),
                 dict(upto=4, note="The divisor changes: check S&P DJI.",
                      say="The exact divisor changes over time, so we won't quote it. Next, let's use an example "
                          "divisor to see how it works."),
             ]),
        dict(id="divisor", chapter="The divisor in action", kind="compare", fixed=True,
             heading="Made-up divisor: 0.2",
             cols=["Example move", "Dollar change", "Dow points"],
             rows=[["Any member +$1", "$1", "1 / 0.2 = 5 points"],
                   ["$500 share +2%", "$10", "50 points"],
                   ["$50 share +2%", "$1", "5 points"],
                   ["50 pts at 40,000", "", "Only 0.125%"]],
             segs=[
                 dict(rows=0, say="Let's use a made-up divisor of zero point two, chosen to keep the maths easy. It's "
                                  "not the real divisor."),
                 dict(rows=1, say="A one dollar move in any member moves the index by one divided by zero point two, "
                                  "which is five points. Every member, the same."),
                 dict(rows=2, say="Now, a five hundred dollar share rises two percent. That's ten dollars, so the Dow "
                                  "moves fifty points."),
                 dict(rows=3, say="A fifty dollar share also rises two percent. That's only one dollar, so the Dow "
                                  "moves just five points. Same percent move, ten times less impact."),
                 dict(rows=4, say="And remember points versus percent. At an example level of forty thousand, fifty "
                                  "points is only an eighth of one percent. Big numbers don't always mean big days."),
             ]),
        dict(id="adjust", chapter="Why the divisor changes", kind="cards", heading="Why the divisor changes", segs=[
            dict(say="Why does the divisor keep changing? Because the Dow must not jump for reasons that have nothing "
                     "to do with the market.", show="The level must not jump for no reason"),
            dict(say="When a member splits its shares, its price drops, say from two hundred to one hundred dollars. "
                     "Without a fix, the Dow would fall, even though nothing really happened.",
                 show="Splits would make the Dow drop"),
            dict(say="So S&P Dow Jones Indices adjusts the divisor for splits, spin-offs, and member changes, so the "
                     "index level stays the same at that moment.", show="Adjusted for splits, spin-offs, changes"),
            dict(say="Because of all those adjustments over more than a century, the Dow level is not a simple "
                     "average of its share prices any more. It's a sum of prices, scaled by the divisor.",
                 show="Not a simple average any more"),
            dict(say="We saw the same idea with our three company example in the lesson of this series called How "
                     "Indices Are Weighted.", show="See: How Indices Are Weighted"),
        ]),
        dict(id="picked", chapter="Who picks the Dow", kind="cards", heading="Who picks the 30", segs=[
            dict(say="The thirty members are chosen by the Averages Committee of S&P Dow Jones Indices. There's no "
                     "fixed schedule for changes.", show="The Averages Committee, no fixed schedule"),
            dict(say="Selection is not governed by quantitative rules. In other words, there's no mechanical "
                     "ranking. The committee uses its judgment to pick large companies from leading sectors.",
                 show="No mechanical ranking"),
            dict(say="Because the index is price weighted, the committee also pays attention to share prices, so a "
                     "single very high priced share doesn't dominate the average.",
                 show="Share prices matter to the committee"),
            dict(say="So a company with a very high share price can be a poor fit for the Dow, even if it's huge. "
                     "That's a direct result of price weighting.", show="Very high price: a poor fit"),
        ]),
        dict(id="russell", chapter="The Russell family", kind="compare", fixed=True,
             heading="The Russell US indices (FTSE Russell)",
             cols=["Index", "What it covers", "Size ranks"],
             rows=[["Russell 3000", "The broad US market", "About 1 - 3,000"],
                   ["Russell 1000", "The largest companies", "About 1 - 1,000"],
                   ["Russell 2000", "The next ones: small caps", "About 1,001 - 3,000"]],
             segs=[
                 dict(rows=0, say="Now the Russell indices, run by FTSE Russell, part of the London Stock Exchange "
                                  "Group."),
                 dict(rows=1, say="The Russell 3000 covers the broad US market, about three thousand companies."),
                 dict(rows=2, say="The Russell 1000 is the largest one thousand or so of them: large and mid-sized "
                                  "companies."),
                 dict(rows=3, say="And the Russell 2000 is the next two thousand or so, roughly ranks one thousand and "
                                  "one to three thousand. That's the most watched small cap index in the US."),
                 dict(rows=3, say="So a company is in either the Russell 1000 or the Russell 2000, and both together "
                                  "make up the Russell 3000."),
             ]),
        dict(id="smallcaps", chapter="What small caps are", kind="cards", heading="What small caps are", segs=[
            dict(say="Small caps are companies with a small market cap, compared with the giants. Small here is "
                     "relative. Many are still sizeable businesses.", show="SMALL CAPS: smaller, not tiny"),
            dict(say="Smaller companies can move quite differently from the giants. They're often more volatile, "
                     "though not always.", show="Often more volatile"),
            dict(say="Some smaller companies also trade less actively, so their prices can jump more on news, and "
                     "the cost of trading them can be higher.", show="Often less liquid"),
            dict(say="Traders watch the Russell 2000 to see whether the rally or the sell-off is broad, or limited to "
                     "the biggest companies.", show="A check on how broad a move is"),
            dict(say="If the giants rise while small caps fall, the move is narrow. It's one more way to look at "
                     "breadth, which has its own lesson in this series.", show="Giants up, small caps down: narrow"),
        ]),
        dict(id="rankday", chapter="Rank day", kind="cards", fixed=True, heading="Rank day: membership by size",
             segs=[
                 dict(say="Unlike the S&P 500 or the Dow, Russell membership is mostly mechanical. Companies are "
                          "ranked by total market cap on a day called rank day.", show="RANK DAY: ranked by total market cap"),
                 dict(say="Then the indices are rebuilt. That's called the reconstitution. CME says it realigns the "
                          "Russell 1000, 2000 and 3000 by market cap.", show="RECONSTITUTION: the lists are rebuilt"),
                 dict(say="For many years this happened once a year, in June. From twenty twenty six it happens twice "
                          "a year, in June and December.", show="From 2026: June AND December"),
                 dict(say="In June twenty twenty six, rank day was April thirtieth. Preliminary lists came out from "
                          "May twenty second with weekly updates, and the changes took effect after the close on "
                          "Friday, June twenty sixth.", show="June 2026: rank day Apr 30, effective Jun 26"),
             ]),
        dict(id="december", chapter="The December recon", kind="cards", fixed=True,
             heading="The first December reconstitution", segs=[
                 dict(say="Then came the new December reconstitution. FTSE Russell called it the first December "
                          "reconstitution in more than three decades.", show="First December recon in 30+ years"),
                 dict(say="The preliminary list came out on November thirteenth, twenty twenty six, and the lists were "
                          "locked from November thirtieth.", show="Preliminary Nov 13; lockdown from Nov 30"),
                 dict(say="It was scheduled to take effect after the US close on Friday, December eleventh, twenty "
                          "twenty six, with the new membership trading from Monday, December fourteenth.",
                      show="Effective after the close, Fri Dec 11, 2026"),
                 dict(say="FTSE Russell expected about one hundred and twenty five additions to the Russell 2000. And "
                          "in December, growth and value styles are not fully re-run. That full review stays in June.",
                      show="About 125 additions expected"),
                 dict(say="Each reconstitution starts with a rank day a few weeks earlier. Check FTSE Russell's "
                          "calendar for the exact dates.", show="Check FTSE Russell's calendar"),
             ]),
        dict(id="reconday", chapter="Reconstitution day", kind="pattern", path=_RECON, noise=0.015, volume=True,
             vol=[[27, 4.0]], fixed=True,
             marks=[dict(kind="text", x=19, y=0.40, text="LAST BAR: HUGE VOLUME", color="accent", phase=2)],
             segs=[
                 dict(upto=27, phase=1, label="RECON DAY (ILLUSTRATIVE)",
                      say="Why do traders care? Because so much money follows these indices. CME says about eleven "
                          "trillion dollars is benchmarked to Russell indexes."),
                 dict(upto=27, phase=1, label="RECON DAY (ILLUSTRATIVE)",
                      say="Funds that track them must adjust on the same day, at the close, to match the new lists. "
                          "This chart is an illustrative example, not real data."),
                 dict(upto=28, phase=2, label="RECON DAY (ILLUSTRATIVE)",
                      say="So the close on reconstitution day is usually one of the highest volume moments of the "
                          "year. In June twenty twenty five, CME says two hundred and seventeen point two billion "
                          "dollars traded in the closing moments on NYSE and Nasdaq."),
                 dict(upto=28, phase=2, label="RECON DAY (ILLUSTRATIVE)",
                      say="Huge volume doesn't tell you the direction. Prices can jump around near the close, so be "
                          "extra careful with orders on those days."),
             ]),
        dict(id="moving", chapter="Moving between indices", kind="flow", fixed=True, heading="A company moves up (example)",
             nodes=[("Grows", "Shares rise a lot"), ("Rank day", "Now in top 1,000"), ("Leaves", "Russell 2000"),
                    ("Joins", "Russell 1000"), ("Funds", "Sell here, buy there")],
             segs=[
                 dict(upto=0, say="Here's a made-up example. A small company's shares rise a lot during the year."),
                 dict(upto=1, say="On rank day, it now ranks inside the largest one thousand US companies."),
                 dict(upto=2, say="So at the reconstitution, it leaves the Russell 2000."),
                 dict(upto=3, say="And it joins the Russell 1000, where it's now one of the smaller members."),
                 dict(upto=4, say="Funds that track the Russell 2000 sell it, and funds that track the Russell 1000 "
                                  "buy it. Moves like this happen in both directions, at every reconstitution."),
             ]),
        dict(id="compare3", chapter="Side by side", kind="compare", fixed=True, heading="Three indices, side by side",
             cols=["", "Dow", "S&P 500", "Russell 2000"],
             rows=[["Members", "30", "About 500", "About 2,000"],
                   ["Company size", "Large", "Large", "Small"],
                   ["Weighting", "Share price", "Float-adjusted cap", "Picked by cap rank"],
                   ["Chosen by", "Committee", "Committee + rules", "Size ranking"],
                   ["Changes", "No fixed schedule", "As needed", "June and December"]],
             segs=[
                 dict(rows=0, say="Let's put them side by side with the S&P 500."),
                 dict(rows=1, say="The Dow has thirty members, the S&P 500 about five hundred, and the Russell 2000 "
                                  "about two thousand."),
                 dict(rows=2, say="The Dow and the S&P 500 cover large companies. The Russell 2000 covers small ones."),
                 dict(rows=3, say="The Dow is price weighted. The S&P 500 is weighted by float-adjusted market cap. "
                                  "Russell members are picked by ranking market caps."),
                 dict(rows=4, say="The Dow and the S&P 500 are picked by committees. Russell mostly follows the size "
                                  "ranking."),
                 dict(rows=5, say="And changes happen with no fixed schedule for the Dow, as needed for the S&P 500, "
                                  "and every June and December for Russell."),
             ]),
        dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
            dict(say="Let's finish the teaching part with the most common mistakes.", show=None),
            dict(say="Mistake one: judging a Dow move in points. Convert it to percent before you decide whether it "
                     "was a big day.", show="Judging Dow moves in points"),
            dict(say="Mistake two: thinking the biggest Dow company counts the most. In the Dow, the highest share "
                     "price counts the most.", show="Forgetting it's price weighted"),
            dict(say="Mistake three: still thinking Russell rebuilds only in June. From twenty twenty six it's June "
                     "and December.", show="Old news: Russell is now twice a year"),
            dict(say="Mistake four: ignoring reconstitution days. The closing minutes can be extremely busy, so plan "
                     "your orders around them.", show="Ignoring recon-day closes"),
        ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="In the Dow, which member moves the index the most for a 2% move?",
                      options=["The biggest company", "The highest share price", "The newest member"], answer=1,
                      tag="PRICE WEIGHTING"),
                 dict(text="The Russell 2000 covers roughly which size ranks?",
                      options=["1 - 1,000", "1,001 - 3,000", "1 - 2,000"], answer=1, tag="THE RUSSELL 2000"),
                 dict(text="From 2026, how often is the Russell reconstitution?",
                      options=["Once a year", "Twice a year", "Every month"], answer=1, tag="RECONSTITUTION"),
             ],
             segs=(_q(0, "Quiz time. Question one. In the Dow, every member rises two percent. Which one moves the index "
                         "the most? A, the biggest company. B, the member with the highest share price. Or C, the "
                         "newest member.",
                      "The answer is B, the highest share price.",
                      "Two percent of a high share price is more dollars, and in a price weighted index, dollars are "
                      "what move the points.") +
                   _q(1, "Question two. The Russell 2000 covers roughly which size ranks of US companies? A, one to one "
                         "thousand. B, one thousand and one to three thousand. Or C, one to two thousand.",
                      "The answer is B, about one thousand and one to three thousand.",
                      "The largest thousand or so are in the Russell 1000. The next two thousand or so are the Russell "
                      "2000.") +
                   _q(2, "Question three. From twenty twenty six, how often is the Russell reconstitution? A, once a "
                         "year. B, twice a year. Or C, every month.",
                      "The answer is B, twice a year.",
                      "FTSE Russell now rebuilds the Russell indexes twice a year, in June and December.")),
             ),
        dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
            dict(say="Let's recap.", show=None),
            dict(say="The Dow follows thirty large US companies, and it's price weighted: the sum of prices divided by "
                     "the divisor.", show="Dow: 30 firms, price weighted"),
            dict(say="The divisor is below one, so a one dollar move in any member moves the Dow by several points.",
                 show="Divisor below 1: $1 = several points"),
            dict(say="The Russell 2000 follows about two thousand smaller US companies, ranked by market cap on rank "
                     "day.", show="Russell 2000: about 2,000 small caps"),
            dict(say="FTSE Russell now rebuilds the Russell indexes twice a year, in June and December, and the "
                     "closes on those days can be extremely busy.", show="Rebuilt every June and December"),
            dict(say="And always judge index moves in percent, not points.", show="Percent, not points"),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson of this series, we'll see how people actually trade all these indices: Index "
                     "ETFs and Index Futures: SPY, QQQ, ES, NQ.", show="Next: Index ETFs and Index Futures"),
            dict(say="Every lesson in this series is in the Stock Indices Trading playlist, in order.",
                 show="Playlist: Stock Indices Trading"),
            dict(say="Thanks for watching, and see you in indices lesson six.", show="See you in lesson 6"),
        ]),
    ],
)


# ------------------------------------------------------------------ A-133  (topic 572)
LESSONS["a133_index_etfs_futures"] = dict(
    code="A-133", track="A", topics=[572], playlist=INDICES, series=SERIES,
    title="Index ETFs and Index Futures: SPY, QQQ, ES, NQ",
    titles=["Index ETFs vs Index Futures: SPY, QQQ, ES and NQ Explained for Beginners (Indices Lesson 6)",
            "How to Trade an Index: ETFs Like SPY and QQQ vs E-mini Futures Like ES and NQ",
            "SPY vs ES, QQQ vs NQ: What You Own, Hours, Contract Size and Leverage, Explained"],
    thumb=("SPY QQQ", "VS ES NQ", "EXPLAINED"), thumb_tag="INDICES LESSON 6",
    thumb_setup="orb", panel_tag="INDICES\nlesson 6",
    level="Stock Indices Trading - lesson 6", seo_setup=None,
    extra_tags=["spy vs es", "qqq vs nq", "index etf vs index futures", "e-mini s&p 500 explained",
                "micro e-mini nasdaq 100", "how to trade the s&p 500", "how to trade the nasdaq 100",
                "spy etf explained", "qqq etf explained"],
    hashtags=["#sp500", "#nasdaq100", "#indextrading", "#futurestrading"],
    summary=("Lesson 6 of the Stock Indices Trading series from the ShinobiMaster Trading Academy. You can't buy an "
             "index itself, so learn the two main ways people trade one: index ETFs like SPY and QQQ, and CME index "
             "futures like ES, MES, NQ and MNQ. We cover what you actually own, fund structure (QQQ became an open-end "
             "fund in December 2025), trading hours, contract multipliers, tick values, notional size and leverage, "
             "with illustrative example numbers. Funds and contracts are examples, not recommendations. Education, not "
             "financial advice."),
    objectives=["What an index ETF is, and how it tracks",
                "SPY and QQQ: what they track and how they're built",
                "ETF trading hours, including the new overnight sessions",
                "ES, MES, NQ and MNQ: multipliers and tick values",
                "Points to dollars, and notional size",
                "ETFs vs futures side by side, mistakes and a quiz"],
    facts_checked="2026-12-06",
    sources=[_SPY, _QQQ, _QQQ_VOTE, _CME_ES, _CME_NQ, _FINRA_EXT],
    scenes=[
        dict(id="intro", chapter="Intro", kind="pattern", path=_IDX_UP, noise=0.015,
             segs=[
                 dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="By now you know an index is just a number. You can't buy the S&P 500 itself. So how do "
                          "millions of people trade it every day?"),
                 dict(upto=24, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="Mostly through two kinds of products: index E T Fs, like SPY and QQQ, and index futures, "
                          "like the E-mini contracts E S and N Q."),
                 dict(upto=33, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="This is lesson six of the Stock Indices Trading series: Index ETFs and Index Futures. "
                          "We'll compare what you own, the hours, the size and the leverage."),
                 dict(upto=33, phase=1, label="AN EXAMPLE PRICE CHART",
                      say="Funds and contracts are named as examples, not recommendations. Prices are illustrative, and "
                          "futures carry high risk. This is education, not financial advice."),
             ]),
        dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
            dict(say="Here's the plan for this lesson.", show=None),
            dict(say="First, what an index E T F is, and how it follows its index.", show="What an index ETF is"),
            dict(say="Then two famous examples, SPY and QQQ, and an important change to how QQQ is built.",
                 show="SPY and QQQ"),
            dict(say="Next, when E T Fs trade, including the new overnight sessions on some exchanges.",
                 show="ETF trading hours"),
            dict(say="Then the CME index futures: E S, M E S, N Q and M N Q, with their tick values and contract "
                     "sizes.", show="ES, MES, NQ and MNQ"),
            dict(say="And finally, the two side by side, the common mistakes, and a quiz.",
                 show="Side by side, mistakes, quiz"),
        ]),
        dict(id="etf", chapter="What an index ETF is", kind="cards", heading="What an index ETF is", segs=[
            dict(say="An E T F, an exchange traded fund, is a fund whose shares trade on a stock exchange, just like a "
                     "company's shares.", show="ETF: a fund that trades like a share"),
            dict(say="An index E T F tries to follow an index. It holds the index's shares, or something very close, "
                     "so its price moves with the index, before its costs.", show="Holds the index's shares"),
            dict(say="You buy and sell E T F shares with other traders on the exchange. New E T F shares are only "
                     "created, or removed, in large blocks called creation units, by big firms that deal with the fund.",
                 show="CREATION UNITS: big blocks, big firms only"),
            dict(say="That creation process helps keep the E T F's price close to the value of what it holds.",
                 show="Keeps the price close to the holdings"),
            dict(say="Every fund has costs, and its results can differ a little from the index. Check the fund's own "
                     "documents for its fees and details.", show="Costs: check the fund's documents"),
        ]),
        dict(id="spyqqq", chapter="SPY and QQQ", kind="compare", fixed=True, heading="Two famous index ETFs",
             cols=["", "SPY", "QQQ"],
             rows=[["Tracks", "The S&P 500", "The Nasdaq-100"],
                   ["Issuer", "State Street (SPDR)", "Invesco"],
                   ["Started", "Jan 22, 1993", "Mar 10, 1999"],
                   ["Structure", "Unit investment trust", "Open-end fund (since Dec 2025)"]],
             segs=[
                 dict(rows=0, say="Two of the best-known index E T Fs. Again, examples, not recommendations."),
                 dict(rows=1, say="SPY seeks to match, before expenses, the price and yield performance of the S&P 500. "
                                  "QQQ is passively managed and tracks the Nasdaq-100."),
                 dict(rows=2, say="SPY is run by State Street, under the SPDR name. QQQ is run by Invesco."),
                 dict(rows=3, say="SPY launched in January nineteen ninety three. Its issuer says it was the very first "
                                  "E T F listed in the United States. QQQ started in March nineteen ninety nine."),
                 dict(rows=4, say="And here's a change many older videos miss. SPY is still a unit investment trust. "
                                  "But QQQ's shareholders voted on December nineteenth, twenty twenty five, to convert "
                                  "it into an open-end fund with a board of trustees."),
                 dict(rows=4, say="The conversion took effect on December twenty second, twenty twenty five. So the "
                                  "two funds no longer share the same structure."),
             ]),
        dict(id="structure", chapter="Why structure matters", kind="cards", heading="Trust vs open-end fund",
             segs=[
                 dict(say="What's the difference? A unit investment trust follows a fixed set of rules written when it "
                          "was set up, with little room to change how it's run.", show="UIT: fixed rules from the start"),
                 dict(say="An open-end fund has a board of trustees and can be managed with more flexibility, within "
                          "its stated goal of tracking the index.", show="Open-end fund: a board, more flexibility"),
                 dict(say="For a beginner trader, the price still follows the index in both cases. But it's a good "
                          "example of why you should read a fund's current documents, not old summaries.",
                      show="Read current documents, not old summaries"),
                 dict(say="We won't quote fees or past performance here. Issuer marketing isn't lesson material, and "
                          "those numbers change. Check the issuer's page.", show="Fees change: check the issuer"),
             ]),
        dict(id="etfhours", chapter="When ETFs trade", kind="cards", fixed=True, heading="When index ETFs trade",
             segs=[
                 dict(say="E T Fs trade during US stock market hours. The core session is nine thirty a.m. to four "
                          "p.m. Eastern.", show="Core session: 9:30 am - 4:00 pm ET"),
                 dict(say="There are also extended hours: pre-market from four to nine thirty a.m., and after-hours "
                          "from four to eight p.m. Eastern.", show="Pre-market 4-9:30 am; after-hours 4-8 pm"),
                 dict(say="And from December sixth, twenty twenty six, Nasdaq and NYSE Arca started twenty three hour, "
                          "five day trading, with an overnight session from nine p.m. to four a.m. Eastern. The NYSE "
                          "itself did not extend its hours.", show="New: 23/5 trading on Nasdaq and NYSE Arca"),
                 dict(say="Outside the core session, liquidity is thinner, spreads are wider, and brokers often allow "
                          "limit orders only. The official closing price still comes from the regular session.",
                      show="Thinner, wider, rules differ: check your broker"),
                 dict(say="We go deeper into the open, the close and the closing auctions in the lesson of this series "
                          "called Trading the Index Open and Close.", show="More in: Trading the Index Open and Close"),
             ]),
        dict(id="futures", chapter="What an index future is", kind="cards", fixed=True,
             heading="What an index future is", segs=[
                 dict(say="A futures contract is an agreement whose value is tied to something, here an index level. "
                          "You don't own any shares.", show="A contract tied to the index level"),
                 dict(say="Each contract has a multiplier. For example, the E-mini S&P 500 is worth fifty dollars "
                          "times the index level.", show="E-mini S&P 500: $50 x the index"),
                 dict(say="CME's E-mini index futures are financially settled, also called cash settled. At expiry, "
                          "gains and losses are paid in cash. Nobody delivers five hundred shares.",
                      show="Cash settled: no shares delivered"),
                 dict(say="You only put up a margin deposit, a fraction of the contract's value. That's leverage, and "
                          "it makes losses grow just as fast as gains. We won't quote margin amounts: check your broker "
                          "and CME.", show="Margin = leverage: losses grow fast"),
                 dict(say="Our Futures Trading playlist covers ticks, margin, rollover and sizing in depth. Here we "
                          "focus on how they connect to the indices.", show="Depth: our Futures Trading playlist"),
             ]),
        dict(id="specs", chapter="The four contracts", kind="compare", fixed=True,
             heading="CME index futures (specs, Dec 2026)",
             cols=["Symbol", "Contract", "Multiplier", "1 tick (0.25) ="],
             rows=[["ES", "E-mini S&P 500", "$50 x index", "$12.50"],
                   ["MES", "Micro E-mini S&P 500", "$5 x index", "$1.25"],
                   ["NQ", "E-mini Nasdaq-100", "$20 x index", "$5.00"],
                   ["MNQ", "Micro E-mini Nasdaq-100", "$2 x index", "$0.50"]],
             segs=[
                 dict(rows=0, say="Here are the four most common CME index futures, from CME's contract pages at the "
                                  "time of recording."),
                 dict(rows=1, say="E S, the E-mini S&P 500, is fifty dollars times the index. The smallest price step, "
                                  "a tick, is a quarter of a point, worth twelve dollars fifty."),
                 dict(rows=2, say="M E S, the Micro E-mini S&P 500, is one tenth of that: five dollars times the index, "
                                  "so a tick is worth one dollar twenty five."),
                 dict(rows=3, say="N Q, the E-mini Nasdaq-100, is twenty dollars times the index. A quarter point tick "
                                  "is worth five dollars."),
                 dict(rows=4, say="And M N Q, the micro, is two dollars times the index, so a tick is worth fifty cents."),
                 dict(rows=4, say="Specs can change, so always check CME's contract page before you trade."),
             ]),
        dict(id="tenpts", chapter="A 10-point move", kind="pattern", path=_ES_WIN, noise=0.012, fixed=True,
             heading="E-MINI S&P 500 (EXAMPLE)",
             marks=[dict(kind="hline", y=0.42, label="EXAMPLE BUY 6,000", color="entry", x0=10, phase=1),
                    dict(kind="hline", y=0.70, label="EXAMPLE SELL 6,010", color="target", x0=10, phase=2),
                    dict(kind="text", x=13, y=0.20, text="+10 INDEX POINTS", color="up", phase=3)],
             segs=[
                 dict(upto=11, phase=1,
                      say="Let's turn points into dollars. This is an illustrative chart. Say you buy one E S contract "
                          "at an example price of six thousand."),
                 dict(upto=27, phase=2,
                      say="Later you sell at six thousand and ten. That's a gain of ten index points."),
                 dict(upto=27, phase=3,
                      say="Ten points times fifty dollars is five hundred dollars, before costs. With one M E S, the "
                          "same move is fifty dollars."),
                 dict(upto=27, phase=3,
                      say="And if price had fallen ten points instead, you'd lose the same amounts. The multiplier works "
                          "in both directions."),
             ]),
        dict(id="dollars", chapter="Points to dollars", kind="compare", fixed=True,
             heading="Points to dollars (example levels)",
             cols=["Contract", "+10 points", "A 1% move", "1% in dollars"],
             rows=[["ES (at 6,000)", "$500", "60 points", "$3,000"],
                   ["MES (at 6,000)", "$50", "60 points", "$300"],
                   ["NQ (at 20,000)", "$200", "200 points", "$4,000"],
                   ["MNQ (at 20,000)", "$20", "200 points", "$400"]],
             segs=[
                 dict(rows=0, say="Now let's compare all four, with illustrative index levels: six thousand for the "
                                  "S&P 500 futures, and twenty thousand for the Nasdaq-100 futures."),
                 dict(rows=1, say="For E S, ten points is five hundred dollars. A one percent move, sixty points, is "
                                  "three thousand dollars per contract."),
                 dict(rows=2, say="For M E S, ten points is fifty dollars, and a one percent move is three hundred."),
                 dict(rows=3, say="For N Q, ten points is two hundred dollars. A one percent move at twenty thousand "
                                  "is two hundred points, or four thousand dollars."),
                 dict(rows=4, say="And for M N Q, ten points is twenty dollars, and one percent is four hundred."),
                 dict(rows=4, say="Index futures can move one percent in a single day, sometimes much more. So before "
                                  "trading any of these, know exactly what one percent costs you."),
             ]),
        dict(id="notional", chapter="Notional size", kind="cards", fixed=True, heading="Notional size (example)",
             segs=[
                 dict(say="Notional value is the full size of the position a contract controls: the index level "
                          "times the multiplier.", show="NOTIONAL = index level x multiplier"),
                 dict(say="At an example level of six thousand, one E S controls six thousand times fifty: three "
                          "hundred thousand dollars. One M E S controls thirty thousand.",
                      show="ES at 6,000: $300,000. MES: $30,000"),
                 dict(say="At an example level of twenty thousand, one N Q controls four hundred thousand dollars, "
                          "and one M N Q forty thousand.", show="NQ at 20,000: $400,000. MNQ: $40,000"),
                 dict(say="Your margin deposit is much smaller than that, which is why futures are leveraged. Your "
                          "gains and losses follow the full notional value, not the deposit.",
                      show="P&L follows the full notional size"),
                 dict(say="That's why the micro contracts exist: they let smaller accounts trade at one tenth of the "
                          "size. Smaller, but still leveraged.", show="Micros: one tenth the size, still leveraged"),
             ]),
        dict(id="futhours", chapter="Futures hours and expiry", kind="cards", fixed=True,
             heading="Futures hours and expiry", segs=[
                 dict(say="CME index futures trade on CME Globex from Sunday six p.m. to Friday five p.m. Eastern, with "
                          "a daily break from five to six p.m.", show="Sun 6 pm - Fri 5 pm ET, 5-6 pm break"),
                 dict(say="So they react to news overnight, long before the stock market opens. Many traders look at "
                          "them before the open to see the mood.", show="They react to news overnight"),
                 dict(say="They're quarterly contracts: March, June, September and December. Trading in a contract "
                          "ends at nine thirty a.m. Eastern on the third Friday of its month.",
                      show="Quarterly; ends 9:30 am ET, 3rd Friday"),
                 dict(say="Before that, traders usually move to the next contract, called rolling over. Our Futures "
                          "Trading playlist explains rollover step by step.", show="Rollover: see Futures Trading"),
             ]),
        dict(id="sidebyside", chapter="ETFs vs futures", kind="compare", fixed=True,
             heading="Index ETFs vs index futures",
             cols=["", "ETF (e.g. SPY, QQQ)", "Futures (e.g. ES, NQ)"],
             rows=[["What you own", "Shares of a fund", "A contract, no shares"],
                   ["Size", "One share at a time", "Index x multiplier"],
                   ["Hours", "Stock sessions", "Nearly 24h on weekdays"],
                   ["Expiry", "None", "Quarterly"],
                   ["Leverage", "None in a cash account", "Built in via margin"]],
             segs=[
                 dict(rows=0, say="Let's put the two side by side."),
                 dict(rows=1, say="With an E T F you own shares of a fund. With futures you hold a contract, and no "
                                  "shares at all."),
                 dict(rows=2, say="An E T F can be bought one share at a time. A futures contract has a fixed size: the "
                                  "index times its multiplier."),
                 dict(rows=3, say="E T Fs trade in the stock sessions, including extended hours where your broker allows "
                                  "it. Index futures trade nearly around the clock on weekdays."),
                 dict(rows=4, say="E T Fs don't expire. Futures expire every quarter, so positions have to be closed or "
                                  "rolled."),
                 dict(rows=5, say="And an E T F bought in a cash account has no leverage. Futures have leverage built "
                                  "in. Neither one is better. They're different tools with different risks."),
             ]),
        dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
            dict(say="Let's finish the teaching part with the most common mistakes.", show=None),
            dict(say="Mistake one: trading futures without knowing the dollar value of a point. Work it out before the "
                     "first trade.", show="Not knowing the value of a point"),
            dict(say="Mistake two: confusing the margin deposit with the risk. You can lose more than the deposit.",
                 show="Thinking margin is your maximum loss"),
            dict(say="Mistake three: trading thin overnight or extended sessions with market orders. Use the order "
                     "types your broker allows, and expect wider spreads.", show="Market orders in thin sessions"),
            dict(say="Mistake four: relying on old facts, like QQQ's old structure or old trading hours. Check the "
                     "issuer, the exchange and CME for current details.", show="Relying on out-of-date facts"),
        ]),
        dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
             questions=[
                 dict(text="ES moves 10 points. What is that per contract?",
                      options=["$50", "$125", "$500"], answer=2, tag="POINT VALUE"),
                 dict(text="Since Dec 22, 2025, QQQ is structured as...",
                      options=["A unit investment trust", "An open-end fund", "A futures contract"], answer=1,
                      tag="FUND STRUCTURE"),
                 dict(text="When does an ES contract stop trading?",
                      options=["Never", "9:30 am ET, 3rd Friday", "Every Friday 5 pm"], answer=1, tag="EXPIRY"),
             ],
             segs=(_q(0, "Quiz time. Question one. The E-mini S&P 500, E S, moves ten points. What is that worth per "
                         "contract? A, fifty dollars. B, one hundred and twenty five dollars. Or C, five hundred "
                         "dollars.",
                      "The answer is C, five hundred dollars.",
                      "E S is fifty dollars times the index, so ten points times fifty is five hundred. For M E S it "
                      "would be fifty dollars.") +
                   _q(1, "Question two. Since December twenty second, twenty twenty five, how is QQQ structured? A, as a "
                         "unit investment trust. B, as an open-end fund. Or C, as a futures contract.",
                      "The answer is B, an open-end fund.",
                      "Shareholders approved the change in December twenty twenty five. SPY, by contrast, is still a "
                      "unit investment trust.") +
                   _q(2, "Question three. When does an E S contract stop trading? A, never. B, at nine thirty a.m. "
                         "Eastern on the third Friday of its contract month. Or C, every Friday at five p.m.",
                      "The answer is B, nine thirty a.m. Eastern on the third Friday.",
                      "E S is a quarterly contract: March, June, September and December. Most traders roll to the next "
                      "contract before it ends.")),
             ),
        dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
            dict(say="Let's recap.", show=None),
            dict(say="You trade an index through products. Index E T Fs like SPY and QQQ hold the shares, and trade in "
                     "stock market sessions.", show="ETFs hold the shares"),
            dict(say="SPY is still a unit investment trust. QQQ has been an open-end fund since December twenty twenty "
                     "five.", show="SPY: UIT. QQQ: open-end fund"),
            dict(say="Index futures are cash settled contracts: E S and M E S at fifty and five dollars a point, N Q and "
                     "M N Q at twenty and two.", show="ES $50, MES $5, NQ $20, MNQ $2 per point"),
            dict(say="Futures trade nearly around the clock on weekdays, expire quarterly, and are leveraged.",
                 show="Nearly 24h, quarterly, leveraged"),
            dict(say="Know what a point and a one percent move cost you before you trade any of them.",
                 show="Know the cost of a point and of 1%"),
        ]),
        dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
            dict(say="In the next lesson of this series, we'll look at the busiest moments of the trading day: Trading "
                     "the Index Open and Close.", show="Next: Trading the Index Open and Close"),
            dict(say="Every lesson in this series is in the Stock Indices Trading playlist, in order.",
                 show="Playlist: Stock Indices Trading"),
            dict(say="Thanks for watching, and see you in indices lesson seven.", show="See you in lesson 7"),
        ]),
    ],
)
