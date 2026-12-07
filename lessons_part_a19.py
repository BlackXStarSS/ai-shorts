"""lessons_part_a19.py - A-101 .. A-104 of the ShinobiMaster Trading Academy (forex beginner 2 + swaps).
Forex series, Beginner to Advanced (added Dec 6, 2026). Facts: artifacts/.metadata/lesson_kit/FOREX_FACTS.md

Every price in these lessons is ILLUSTRATIVE (made up for teaching), never today's rate. All arithmetic was
checked in Python (Decimal) on 2026-12-06:
  A-101  EUR/USD 1.1000 x USD/JPY 150.00 = EUR/JPY 165.00 ; EUR/USD 1.1000 / GBP/USD 1.2500 = EUR/GBP 0.8800
         150.00 / 1.1000 = 136.36 (a wrong quiz option). ESMA majors = any two of USD EUR JPY GBP CAD CHF:
         AUD/USD 20:1, NZD/USD 20:1, USD/MXN 20:1, EUR/GBP 30:1, USD/CAD 30:1. 1/30 = 3.33%.
  A-102  Session hours from local business hours with zoneinfo (2026 DST dates). London fix 16:00 London =
         11:00 ET (most of the year), 12:00 ET in the mismatch weeks (Mar 8-29, Oct 25-Nov 1, 2026).
  A-104  T+2 rolls Mon..Fri = 1+1+3+1+1 = 7 days of financing. Mon..next Mon rolls = 8.
         10,000 EUR/USD 1.1000 -> 1.1025 = 25 pips x $1 = $25; with a MADE-UP swap of -$1.00 a day = $17.
"""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

FOREX = "Forex Trading: Beginner to Advanced"

# ---------------------------------------------------------------- sources (all from FOREX_FACTS.md)
S_BIS = ("BIS - Triennial Survey 2025 commentary",
         "https://www.bis.org/publications/202509-commentary-otc-derivatives")
S_BIS_QR = ("BIS Quarterly Review, Dec 2025 - Global FX markets",
            "https://www.bis.org/publications/qr-202512/global-fx-markets-when-hedging-takes-centre-stage")
S_BIS_PR = ("BIS - Press release on the 2025 FX survey",
            "https://www.bis.org/media-releases/20250930-global-fx-trading-hits-96-trillion-day-april-2025-and-otc-interest-rate-derivatives-surge-79")
S_ESMA = ("ESMA - Statement on CFD product intervention measures (2026)",
          "https://www.esma.europa.eu/sites/default/files/2026-02/ESMA35-243228190-8024_-_Public_statement_on_derivatives_in_scope_of_the_CFD_product_intervention_measures.pdf")
S_CFR = ("17 CFR 5.9 - Security deposits for retail forex", "https://www.law.cornell.edu/cfr/text/17/5.9")
S_CFTC = ("CFTC - Forex Frauds", "https://www.cftc.gov/LearnAndProtect/forexfrauds")
S_CFTC_ADV = ("CFTC - Forex fraud advisory",
              "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/fraudadv_forex.html")
S_OANDA_H = ("OANDA - Forex hours of operation", "https://www.oanda.com/us-en/trading/hours-of-operation/")
S_OANDA_T = ("OANDA - Best time for forex trading",
             "https://www.oanda.com/us-en/skills-and-insights/education/trading-asset-classes/forex/when-is-the-best-time-for-forex-trading/")
S_FXPA = ("FXPA - FX benchmarks paper", "https://fxpa.org/wp-content/uploads/2015/06/fxpa-benchmarks-5-22final.pdf")
S_FSB = ("FSB - Foreign exchange benchmarks report (2014)", "https://www.fsb.org/uploads/r_140930.pdf")
S_BLS = ("BLS - Release times", "https://www.bls.gov/about-bls/dissemination.htm")
S_NFA_GUIDE = ("NFA - Forex regulatory guide",
               "https://www.nfa.futures.org/members/member-resources/files/forex-regulatory-guide.html")
S_BASIC = ("NFA BASIC - check a firm", "https://www.nfa.futures.org/BasicNet/")
S_RED = ("CFTC RED List", "https://www.cftc.gov/LearnAndProtect/Resources/Check/redlist.htm")
S_FCA_WL = ("FCA Warning List", "https://www.fca.org.uk/consumers/warning-list-unauthorised-firms")
S_FCA_FC = ("FCA Firm Checker", "https://www.fca.org.uk/consumers/fca-firm-checker")
S_FCA_CFD = ("FCA - Permanent CFD restrictions",
             "https://www.fca.org.uk/news/press-releases/fca-confirms-permanent-restrictions-sale-cfds-and-cfd-options-retail-consumers")
S_IG_ROLL = ("IG - FX rollover calendar", "https://www.ig.com/en-ch/help-and-support/articles/840323-fx-rollover-calendar")
S_IBKR = ("Interactive Brokers - Forex settlement cycle",
          "https://www.interactivebrokers.com/support/faq/content/forex-settlement-cycle-35807762")
S_CIRO = ("CIRO - Settlement date guidance for FX hedge trades",
          "https://www.ciro.ca/newsroom/publications/guidance-regular-settlement-date-be-used-certain-foreign-exchange-hedge-trades")


# ---------------------------------------------------------------- A-101 chart: a gap on an exotic pair
_EXO = [[0, 0.40], [5, 0.47], [9, 0.43], [14, 0.52], [18, 0.48], [19, 0.50], [20, 0.30, "gap"], [24, 0.25],
        [28, 0.33], [32, 0.28], [34, 0.30]]

# ---------------------------------------------------------------- A-102 chart: one illustrative day
# one candle = 30 minutes, x = 0 is 7 pm ET (US winter times). Tokyo 7 pm - 4 am (x 0-18),
# London opens 3 am (x 16), New York 8 am (x 26), London closes 12 pm (x 34). The chart ends at 1 pm.
_DAY = [[0, 0.46], [3, 0.49], [6, 0.44], [9, 0.48], [12, 0.45], [15, 0.48], [17, 0.46], [20, 0.60],
        [22, 0.55], [25, 0.63], [27, 0.50], [30, 0.72], [32, 0.66], [34, 0.74], [36, 0.71]]

# ---------------------------------------------------------------- A-103 chart: a gap through a stop
_GAPSTOP = [[0, 0.55], [5, 0.63], [9, 0.58], [13, 0.66], [16, 0.61], [17, 0.31, "gap"], [21, 0.26], [25, 0.33],
            [28, 0.29], [30, 0.31]]

# ---------------------------------------------------------------- A-104 chart: a swing trade, Mon -> next Tue
# 4 candles a day (Mon x0-3, Tue 4-7, Wed 8-11, Thu 12-15, Fri 16-19, weekend, Mon 20-23, Tue 24-27).
# Price map: y = 0.30 + (price - 1.1000) * 160, so 1.1000 -> 0.30 and 1.1025 -> 0.70.
_SWING = [[0, 0.33], [3, 0.30], [5, 0.39], [7, 0.32], [10, 0.46], [13, 0.41], [17, 0.56], [19, 0.53],
          [20, 0.48, "gap"], [22, 0.51], [26, 0.70], [27, 0.69]]


def _roll(x, n, phase, wed=False):
    """A dashed 5 pm ET rollover line after day x, with the number of days it carries."""
    return [{"kind": "seg", "x0": x, "y0": 0.16, "x1": x, "y1": 0.86, "color": "accent" if wed else "muted",
             "phase": phase},
            {"kind": "text", "x": x - 0.4, "y": 0.11, "text": n, "color": "accent" if wed else "muted",
             "phase": phase}]


_SWING_MARKS = ([{"kind": "hline", "y": 0.30, "x0": 0, "label": "BUY 1.1000", "color": "entry", "phase": 1}] +
                _roll(3.5, "x1", 2) + _roll(7.5, "x1", 2) + _roll(11.5, "x3", 2, wed=True) + _roll(15.5, "x1", 2) +
                _roll(19.5, "x1", 2) + _roll(23.5, "x1", 2) +
                [{"kind": "hline", "y": 0.70, "x0": 20, "label": "SELL 1.1025", "color": "level", "phase": 3}])


LESSONS = {
    # ------------------------------------------------------------------ A-101  (topic 540)
    "a101_majors_minors_exotics": dict(
        code="A-101", track="A", topics=[540], playlist=FOREX,
        title="Majors, Minors and Exotics",
        titles=["Forex Majors, Minors and Exotics Explained: Which Currency Pairs to Learn First",
                "Major, Cross and Exotic Currency Pairs: Liquidity, Spreads and Risk (Forex Lesson 6)",
                "What Are the Major Currency Pairs? Majors vs Minors vs Exotics, Honestly Explained"],
        thumb=("MAJORS", "MINORS", "EXOTICS"), thumb_tag="FOREX LESSON 6",
        thumb_setup="sr_bounce", panel_tag="FOREX\nlesson 6",
        level="Forex Trading - lesson 6 (beginner)", seo_setup=None,
        extra_tags=["forex major pairs", "major minor exotic currency pairs", "what are exotic pairs",
                    "cross currency pairs", "most traded currency pairs", "eur/usd usd/jpy", "forex for beginners",
                    "forex pairs explained"],
        hashtags=["#forex", "#currencypairs", "#forexforbeginners", "#learntotrade"],
        summary=("Lesson 6 of the Forex Trading: Beginner to Advanced playlist of the ShinobiMaster Trading Academy. "
                 "Learn what makes a currency pair a major, a minor (cross) or an exotic, why the US dollar is on "
                 "one side of most trades (BIS 2025 survey), how a cross rate is worked out, why exotics carry "
                 "extra risk, and why 'major' means something different under EU/UK leverage rules. All prices "
                 "are illustrative. Not financial advice."),
        objectives=["Why the US dollar sits in most trades",
                    "The seven majors, and their nicknames",
                    "Minors and crosses, and how a cross is priced",
                    "Exotics: what they are and why they're riskier",
                    "Why 'major' means different things to regulators",
                    "Mistakes, a pair checklist, and a quiz"],
        facts_checked="2026-12-06",
        sources=[S_BIS, S_BIS_QR, S_ESMA, S_CFR, S_CFTC],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Two forex charts can look exactly alike. But one pair might cost you a tiny spread and "
                              "move calmly, while the other has a wide spread and can jump straight past your stop."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Forex Trading, Beginner to Advanced. So far you've learned quotes, pips, "
                              "lots and leverage. Now let's sort the pairs themselves into groups."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Today: majors, minors and exotics. What each group is, why it matters for your costs and "
                              "risk, and which pairs make sense to learn first."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, why one currency, the US dollar, sits on one side of most forex trades.",
                     show="Why the US dollar sits in most trades"),
                dict(say="Then the seven pairs most traders call the majors, and their nicknames.",
                     show="The seven majors, and their nicknames"),
                dict(say="Next, minors, also called crosses, and how a cross rate is worked out.",
                     show="Minors, crosses and cross rates"),
                dict(say="Then exotics, what they are, and why they carry extra risk.",
                     show="Exotics, and why they're riskier"),
                dict(say="And finally, why regulators use the word major differently, the common mistakes, a "
                         "checklist and a quiz.", show="Regulators, mistakes, a checklist and a quiz"),
            ]),
            dict(id="dollar", chapter="The dollar in every pair", kind="cards", fixed=True,
                 heading="The dollar's role (BIS, April 2025)", segs=[
                     dict(say="Let's start with some real numbers. Every three years the Bank for International "
                              "Settlements, the BIS, surveys the whole forex market.",
                          show="BIS Triennial Survey: the market's census"),
                     dict(say="In April 2025 it found about nine point five trillion dollars of forex trading a day. "
                              "Most of that is banks and companies, not retail traders.",
                          show="About $9.5 trillion a day (April 2025)"),
                     dict(say="The US dollar was on one side of eighty nine point two percent of all trades. Up from "
                              "eighty eight point four percent in 2022.",
                          show="USD on one side of 89.2% of trades"),
                     dict(say="The BIS also says the ten most traded pairs all include the US dollar. Euro dollar is "
                              "the most traded pair, followed by dollar yen.",
                          show="Top 10 pairs all include USD"),
                     dict(say="So when you trade forex, you're almost always taking a view on the dollar, even if "
                              "you don't mean to.", show="Most trades are a view on the dollar"),
                 ]),
            dict(id="shares", chapter="Currency shares", kind="compare", fixed=True,
                 heading="Share of trades, April 2025 (BIS)",
                 cols=["Code", "Share of trades", "Currency"],
                 rows=[["USD", "89.2%", "US dollar: in most trades"],
                       ["EUR", "28.9%", "Euro: second"],
                       ["JPY", "16.8%", "Japanese yen: third"],
                       ["GBP", "10.2%", "British pound: fourth"],
                       ["CNY", "8.5%", "Chinese yuan: fifth"],
                       ["CHF", "6.4%", "Swiss franc: now sixth"]],
                 segs=[
                     dict(rows=0, say="Here's the ranking of currencies, from the same BIS survey. One thing first: "
                                      "every trade has two currencies, so all the shares add up to two hundred percent, "
                                      "not one hundred."),
                     dict(rows=1, say="The US dollar, eighty nine point two percent."),
                     dict(rows=2, say="The euro is second, at twenty eight point nine percent."),
                     dict(rows=3, say="The Japanese yen is third, at sixteen point eight percent."),
                     dict(rows=4, say="The British pound is fourth, at ten point two percent."),
                     dict(rows=6, say="Then the Chinese yuan at eight point five, and the Swiss franc at six point four. "
                                      "The Australian and Canadian dollars come next, at about six percent each."),
                 ]),
            dict(id="majors", chapter="The seven majors", kind="cards", fixed=True,
                 heading="The seven majors (traders' habit)", segs=[
                     dict(say="Most traders call seven pairs the majors. Each one has the US dollar on one side and "
                              "another big, heavily traded currency on the other.",
                          show="MAJORS: USD + another big currency"),
                     dict(say="Euro dollar, written E U R slash U S D. Dollar yen, U S D slash J P Y. And pound "
                              "dollar, G B P slash U S D, which traders nickname cable.",
                          show="EUR/USD · USD/JPY · GBP/USD (\"cable\")"),
                     dict(say="Dollar Swiss franc, U S D slash C H F. Australian dollar, A U D slash U S D, nicknamed "
                              "the Aussie.", show="USD/CHF · AUD/USD (\"Aussie\")"),
                     dict(say="Dollar Canadian dollar, U S D slash C A D, nicknamed the loonie. And New Zealand "
                              "dollar, N Z D slash U S D, nicknamed the kiwi.",
                          show="USD/CAD (\"loonie\") · NZD/USD (\"kiwi\")"),
                     dict(say="Remember from the quote lesson: the first currency is the base, the second is the "
                              "quote. So in dollar yen, the price tells you how many yen one dollar buys.",
                          show="First = base, second = quote"),
                     dict(say="This list of seven is a market habit, not a law. As you'll see later, regulators draw "
                              "the line in a different place.", show="Seven majors = a habit, not a law"),
                 ]),
            dict(id="crosses", chapter="Minors and crosses", kind="cards", fixed=True,
                 heading="Minors and crosses", segs=[
                     dict(say="A cross is a pair without the US dollar. Many traders call the most active crosses "
                              "the minors.", show="CROSS (MINOR): a pair without USD"),
                     dict(say="Euro crosses pair the euro with another big currency, like euro pound, E U R slash G "
                              "B P, or euro yen, E U R slash J P Y.", show="Euro crosses: EUR/GBP, EUR/JPY"),
                     dict(say="Yen crosses pair the yen with another currency, like pound yen, G B P slash J P Y. "
                              "Yen crosses can swing a lot.", show="Yen crosses: GBP/JPY, AUD/JPY"),
                     dict(say="Others pair two smaller majors, like Aussie kiwi, A U D slash N Z D.",
                          show="Others: AUD/NZD, EUR/CHF"),
                     dict(say="Crosses usually have wider spreads than the big majors, because fewer people trade "
                              "them. Check your broker's spread on each one.",
                          show="Often wider spreads: check your broker"),
                 ]),
            dict(id="crossrate", chapter="How a cross is priced", kind="flow", fixed=True,
                 heading="A cross rate (illustrative prices)",
                 nodes=[("EUR/USD", "1 EUR = 1.1000 USD"), ("USD/JPY", "1 USD = 150.00 JPY"),
                        ("Multiply", "1.1000 × 150.00"), ("EUR/JPY", "= 165.00")],
                 segs=[
                     dict(upto=0, say="A cross rate comes from two dollar pairs. These prices are illustrative, not "
                                      "today's rates. Say one euro buys one point one zero zero zero dollars."),
                     dict(upto=1, say="And one dollar buys one hundred fifty yen."),
                     dict(upto=2, say="To get from euros to yen, go through the dollar. Multiply one point one by one "
                                      "hundred fifty."),
                     dict(upto=3, say="That gives one hundred sixty five. So in this example, one euro buys one hundred "
                                      "sixty five yen. That's the euro yen price."),
                     dict(upto=3, note="EUR/GBP = EUR/USD ÷ GBP/USD = 1.1000 ÷ 1.2500 = 0.8800",
                          say="When the dollar is the base in one pair and the quote in the other, you multiply. When "
                              "it's the quote in both, you divide. Euro dollar one point one, divided by pound dollar "
                              "one point two five, gives euro pound at zero point eight eight."),
                     dict(upto=3, say="Your broker does this for you. The point is that a cross moves whenever either "
                                      "of its two dollar pairs moves."),
                 ]),
            dict(id="exotics", chapter="Exotics", kind="cards", fixed=True, heading="Exotic pairs", segs=[
                dict(say="An exotic pair puts a major currency against the currency of a smaller or emerging "
                         "economy.", show="EXOTIC: a major vs a smaller economy's currency"),
                dict(say="Examples are the dollar against the Mexican peso, U S D slash M X N, the South African rand, "
                         "U S D slash Z A R, or the Turkish lira, U S D slash T R Y.",
                     show="USD/MXN · USD/ZAR · USD/TRY"),
                dict(say="Fewer people trade them, so spreads are usually much wider, and they can move in big, "
                         "sudden jumps around local news or politics.", show="Wider spreads, sudden jumps"),
                dict(say="Swaps, the overnight charges we cover in lesson A-104, can also be large on exotics.",
                     show="Swaps can be large (lesson A-104)"),
                dict(say="And margin can be higher. In the US, the N F A can set bigger deposits for some "
                         "currencies, and your broker may ask for even more.",
                     show="Margin can be higher: check your broker"),
            ]),
            dict(id="table", chapter="The three groups", kind="compare",
                 heading="Majors vs minors vs exotics",
                 cols=["", "Majors", "Minors (crosses)", "Exotics"],
                 rows=[["Contains", "USD + a big currency", "Two big ones, no USD", "A major + a smaller one"],
                       ["Trading activity", "The most", "Less", "Much less"],
                       ["Typical spread", "Tightest", "Wider", "Widest"],
                       ["Sudden jumps", "Less common", "Sometimes", "More common"],
                       ["Example", "EUR/USD", "EUR/GBP", "USD/ZAR"]],
                 segs=[
                     dict(rows=0, say="Here are the three groups side by side. These are general tendencies, not "
                                      "fixed rules."),
                     dict(rows=1, say="Majors pair the dollar with a big currency. Minors pair two big currencies "
                                      "without the dollar. Exotics pair a major with a smaller one."),
                     dict(rows=2, say="Majors see the most trading. Exotics see much less."),
                     dict(rows=3, say="Less trading usually means wider spreads, so each trade costs more to open and "
                                      "close."),
                     dict(rows=4, say="And thinner markets jump more. A big surprise can move an exotic a long way in "
                                      "moments."),
                     dict(rows=5, say="So the group a pair belongs to tells you a lot about its cost and its risk, "
                                      "before you even look at the chart."),
                 ]),
            dict(id="gap", chapter="A jump past the stop", kind="pattern", path=_EXO, noise=0.012, fixed=True,
                 heading="AN EXOTIC PAIR JUMPS (EXAMPLE)",
                 marks=[{"kind": "hline", "y": 0.40, "x0": 10, "label": "YOUR STOP", "color": "stop", "phase": 2},
                        {"kind": "arrow", "at": 20, "where": "low", "text": "FILLED HERE", "dx": -7.0, "dy": -0.10,
                         "color": "stop", "phase": 3},
                        {"kind": "measure", "x": 17.0, "y0": 0.40, "y1": 0.30, "label": "EXTRA LOSS", "phase": 4}],
                 segs=[
                     dict(upto=19, phase=1, label="AN ILLUSTRATIVE CHART",
                          say="Here's an illustrative chart of an exotic pair. Price drifts up slowly, and you're in a "
                              "long trade."),
                     dict(upto=19, phase=2, label="AN ILLUSTRATIVE CHART",
                          say="Your stop sits below the last swing low. In a calm, busy market it would usually fill "
                              "close to that level."),
                     dict(upto=21, phase=3, label="AN ILLUSTRATIVE CHART",
                          say="Then surprise news hits, and price opens far below. There's no trading in between, so "
                              "your stop fills at the first price available, well below your level."),
                     dict(upto=35, phase=4, label="AN ILLUSTRATIVE CHART",
                          say="That gap is extra loss you never planned for. It can happen on any pair, but it's more "
                              "common on thinly traded exotics, and around weekends and big news."),
                 ]),
            dict(id="regulators", chapter="What regulators call major", kind="compare", fixed=True,
                 heading="'Major' under EU/UK CFD rules",
                 cols=["Pair", "Traders' habit", "EU/UK retail CFD limit"],
                 rows=[["EUR/USD", "Major", "Major: 30:1"],
                       ["USD/CAD", "Major", "Major: 30:1"],
                       ["AUD/USD", "Major", "Non-major: 20:1"],
                       ["EUR/GBP", "Cross", "Major: 30:1"],
                       ["USD/MXN", "Exotic", "Non-major: 20:1"]],
                 segs=[
                     dict(rows=0, say="Now a detail that surprises many people. For retail C F D and spot forex "
                                      "accounts in the E U and U K, a major pair means any two of six currencies: the "
                                      "dollar, euro, yen, pound, Canadian dollar and Swiss franc."),
                     dict(rows=2, say="So euro dollar and dollar Canadian dollar are majors, with a leverage limit of "
                                      "thirty to one."),
                     dict(rows=3, say="But the Australian dollar isn't on that list. So Aussie dollar counts as "
                                      "non-major there, with a limit of twenty to one."),
                     dict(rows=4, say="And euro pound, a cross for most traders, counts as a major, because both "
                                      "currencies are on the list."),
                     dict(rows=5, say="Exotics like dollar peso are non-major, twenty to one."),
                     dict(rows=5, say="In the US, the C F T C rule says two percent margin for major pairs and five "
                                      "percent for all others, and the N F A decides which currencies count. We covered "
                                      "these limits in lesson A-100. Check your broker's margin table."),
                 ]),
            dict(id="overlap", chapter="Pairs that move together", kind="cards",
                 heading="Pairs that move together", segs=[
                     dict(say="Because most majors share the dollar, they often move at the same time.", show=None),
                     dict(say="If you buy euro dollar and also buy pound dollar, you've really made two bets against "
                              "the dollar. If the dollar jumps, both can lose together.",
                          show="Long EUR/USD + long GBP/USD = two dollar bets"),
                     dict(say="Crosses share currencies too. Euro yen and pound yen both depend on the yen.",
                          show="Crosses share currencies too"),
                     dict(say="So count your risk per currency, not just per trade. We'll go deeper on this in the "
                              "correlations lesson.", show="Count risk per currency, not per trade"),
                     dict(say="And remember, these links are tendencies. They change over time and can break.",
                          show="Correlations change: tendencies, not rules"),
                 ]),
            dict(id="learnfirst", chapter="Which pairs to learn first", kind="cards",
                 heading="Which pairs to learn first", segs=[
                     dict(say="So where should a beginner start? This is education, not financial advice, but here's "
                              "how many teachers think about it.", show="Education, not financial advice"),
                     dict(say="Pick one or two liquid majors and learn them deeply. How they move, when they're busy, "
                              "and what a normal day looks like.", show="One or two liquid majors, learned deeply"),
                     dict(say="Lower costs give your plan a fairer test. A wide spread can eat a small target before "
                              "the trade even starts.", show="Lower costs = a fairer test of your plan"),
                     dict(say="Leave exotics until you can size trades properly and live with gaps. Many traders "
                              "never need them at all.", show="Exotics can wait"),
                     dict(say="And practise on a demo account first, with the same pairs you'd trade for real.",
                          show="Demo first, same pairs"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with pair choice.", show=None),
                dict(say="One: judging an exotic by its chart alone. A pattern can look clean while the spread and "
                         "the gaps make it far more expensive.", show="1. Ignoring spread and gap risk"),
                dict(say="Two: trading too many pairs at once. Ten open trades that all lean against the dollar are "
                         "really one big bet.", show="2. Many pairs, one hidden bet"),
                dict(say="Three: forgetting that yen pairs use a different pip size, as we saw in the pips lesson, A-98.",
                     show="3. Forgetting the yen pip size"),
                dict(say="Four: assuming every broker treats a pair the same way. Margin, spreads and swaps differ, "
                         "so read the pair's details first.", show="4. Not reading the pair's details"),
                dict(say="Five: chasing a pair because it moved a lot yesterday. Big moves also mean big losses "
                         "when you're wrong.", show="5. Chasing yesterday's big mover"),
            ]),
            dict(id="routine", chapter="Your pair checklist", kind="flow", heading="Your pair checklist",
                 nodes=[("Group", "Major, cross, exotic?"), ("Spread", "Normal and wide"),
                        ("Margin", "Your broker's rate"), ("Swaps", "Long and short"), ("Overlap", "Same currency?")],
                 segs=[
                     dict(upto=0, say="Here's a checklist to run before you add any pair to your watchlist. First, which "
                                      "group is it in? Major, cross or exotic?"),
                     dict(upto=1, say="Second, look at its spread at a busy time and at a quiet time. Some spreads grow "
                                      "a lot when the market is thin."),
                     dict(upto=2, say="Third, check the margin your broker asks for on this pair. It can differ from "
                                      "pair to pair."),
                     dict(upto=3, say="Fourth, check the swap for holding it overnight, both long and short."),
                     dict(upto=4, say="And fifth, check whether it shares a currency with trades you already have open."),
                     dict(upto=4, note="Know the cost and the risk before the chart.",
                          say="If you can't answer all five, you don't know the real cost of trading that pair yet. "
                              "Check your broker's details, and keep it on demo until you can."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which of these is a cross pair, with no US dollar?",
                          options=["USD/JPY", "EUR/GBP", "GBP/USD"], answer=1, tag="PAIR GROUPS"),
                     dict(text="Illustrative prices: EUR/USD 1.1000, USD/JPY 150.00. What is EUR/JPY?",
                          options=["136.36", "151.10", "165.00"], answer=2, tag="CROSS RATE"),
                     dict(text="Under EU/UK retail CFD rules, what is AUD/USD's leverage limit?",
                          options=["20:1, non-major", "30:1, major", "2:1"], answer=0, tag="THE RULES"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which of these is a cross pair, with no US dollar? A, dollar yen. "
                             "B, euro pound. Or C, pound dollar.",
                          "The answer is B, euro pound.",
                          "Euro pound has the euro and the pound, and no dollar, so it's a cross. The other two are "
                          "majors.") +
                       _q(1, "Question two. With illustrative prices, euro dollar is one point one zero zero zero and "
                             "dollar yen is one hundred fifty. What is euro yen? A, one hundred thirty six point three "
                             "six. B, one hundred fifty one point one. Or C, one hundred sixty five.",
                          "The answer is C, one hundred sixty five.",
                          "One euro buys one point one dollars, and each dollar buys one hundred fifty yen. One point "
                          "one times one hundred fifty is one hundred sixty five.") +
                       _q(2, "Question three. Under E U and U K retail C F D rules, what is the leverage limit on Aussie "
                             "dollar? A, twenty to one, as a non-major. B, thirty to one, as a major. Or C, two to one.",
                          "The answer is A, twenty to one.",
                          "The E U and U K majors are any two of the dollar, euro, yen, pound, Canadian dollar and "
                          "Swiss franc. The Australian dollar isn't one of them.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The US dollar is on one side of most forex trades, and the ten most traded pairs all include "
                         "it.", show="USD is in most trades, and the top 10 pairs"),
                dict(say="The seven majors pair the dollar with a big currency. Crosses, or minors, leave the dollar "
                         "out.", show="Majors have USD. Crosses don't."),
                dict(say="A cross rate comes from two dollar pairs, so it moves when either of them moves.",
                     show="A cross comes from two dollar pairs"),
                dict(say="Exotics usually mean wider spreads, bigger jumps and higher costs.",
                     show="Exotics: wider spreads, bigger jumps"),
                dict(say="And regulators define major in their own way, so always check your broker's margin for each "
                         "pair.", show="Regulators define 'major' their own way"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next forex lesson: Forex Sessions and the Best Hours to Trade. When each market is "
                         "open, in New York time, and why the overlap matters.",
                     show="Next: Forex Sessions and the Best Hours to Trade"),
                dict(say="Every lesson in this series is in the Forex Trading, Beginner to Advanced playlist, in "
                         "order.", show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in forex lesson seven.", show="See you in lesson 7"),
            ]),
        ],
    ),

    # ------------------------------------------------------------------ A-102  (topic 541)
    "a102_forex_sessions_best_hours": dict(
        code="A-102", track="A", topics=[541], playlist=FOREX,
        title="Forex Sessions and the Best Hours to Trade",
        titles=["Forex Trading Sessions in New York Time: Sydney, Tokyo, London, New York and the Overlap",
                "Best Hours to Trade Forex? Sessions, Daylight Saving Weeks and the 4 pm London Fix",
                "When Is the Forex Market Open? Session Times, the Overlap and Quiet Hours (Forex Lesson 7)"],
        thumb=("FOREX", "SESSIONS", "IN ET"), thumb_tag="FOREX LESSON 7",
        thumb_setup="orb", panel_tag="FOREX\nlesson 7",
        level="Forex Trading - lesson 7 (beginner)", seo_setup=None,
        extra_tags=["forex trading sessions", "forex market hours est", "london new york overlap",
                    "best time to trade forex", "forex sessions daylight saving", "london fix 4pm",
                    "tokyo session forex", "when is forex market open"],
        hashtags=["#forex", "#forexsessions", "#forextrading", "#learntotrade"],
        summary=("Lesson 7 of the Forex Trading: Beginner to Advanced playlist of the ShinobiMaster Trading Academy. "
                 "Learn when the forex week opens and closes in New York time, the approximate hours of the Sydney, "
                 "Tokyo, London and New York sessions, why the London-New York overlap is the busiest stretch, how "
                 "daylight saving shifts the hours for a few weeks a year, what the 4 pm London fix is, and how to "
                 "pick hours that fit you. Times are approximate; check your platform's clock. Not financial advice."),
        objectives=["When the forex week opens and closes (ET)",
                    "The four sessions, in New York time",
                    "Why London and New York matter most",
                    "Daylight saving mismatch weeks",
                    "The 4 pm London fix, and quiet hours",
                    "Hours that fit you, a routine, and a quiz"],
        facts_checked="2026-12-06",
        sources=[S_OANDA_H, S_OANDA_T, S_BIS_PR, S_FXPA, S_FSB, S_BLS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="orb", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="The forex market is open around the clock on weekdays. But it isn't equally busy. For "
                              "hours a pair can barely move, and then, within minutes, it wakes up."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Forex Trading, Beginner to Advanced. We met trading sessions in general in our "
                              "Start Here lessons. Today we go deeper, just for forex."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="You'll learn the session hours in New York time, the overlap, the daylight saving weeks "
                              "that catch people out, the 4 pm London fix, and how to choose hours that fit you."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, when the forex week opens and closes, in New York time.",
                     show="When the week opens and closes (ET)"),
                dict(say="Then the four big sessions, and why London and New York matter most.",
                     show="The four sessions, and the overlap"),
                dict(say="Next, the daylight saving weeks, when the usual hours shift by an hour.",
                     show="Daylight saving mismatch weeks"),
                dict(say="Then the 4 pm London fix, and the quiet hours where costs can rise.",
                     show="The London fix and quiet hours"),
                dict(say="And finally, how to pick hours that fit your life, a routine, and a quiz.",
                     show="Your hours, a routine, and a quiz"),
            ]),
            dict(id="week", chapter="The forex week", kind="cards", fixed=True,
                 heading="The forex week (New York time)", segs=[
                     dict(say="Forex has no single exchange. Banks and dealers trade with each other around the world, "
                              "so the market follows the sun from one financial centre to the next.",
                          show="No single exchange: it follows the sun"),
                     dict(say="For retail traders, the week runs from about Sunday five p m to Friday five p m, New "
                              "York time.", show="About Sun 5 pm to Fri 5 pm ET"),
                     dict(say="Each weekday at about five p m New York time there's the daily rollover, often with a "
                              "short break in trading.", show="Daily rollover and short break: ~5 pm ET"),
                     dict(say="Over the weekend the market is closed. So Sunday's open can start at a different price "
                              "from Friday's close. That's a weekend gap.", show="Closed at weekends: gap risk"),
                     dict(say="Exact times differ a little from broker to broker. Session times are approximate and "
                              "shift with daylight saving time, so use your platform's clock.",
                          show="Approximate: use your platform's clock"),
                 ]),
            dict(id="sessions", chapter="The four sessions", kind="compare", fixed=True,
                 heading="Sessions in ET (approximate)",
                 cols=["Session", "US winter (EST)", "US summer (EDT)"],
                 rows=[["Sydney", "3 pm - 12 am", "5 pm - 2 am"],
                       ["Tokyo", "7 pm - 4 am", "8 pm - 5 am"],
                       ["London", "3 am - 12 pm", "3 am - 12 pm"],
                       ["New York", "8 am - 5 pm", "8 am - 5 pm"],
                       ["Overlap (LDN + NY)", "8 am - 12 pm", "8 am - 12 pm"]],
                 segs=[
                     dict(rows=0, say="Here are the four big sessions in New York time, worked out from normal local "
                                      "business hours. They're a convention, and sources differ by about an hour."),
                     dict(rows=1, say="Sydney opens the day. About three p m to midnight in the US winter, and five p m "
                                      "to two a m in the US summer, because Australia's seasons are the other way round."),
                     dict(rows=2, say="Tokyo is next, about seven p m to four a m in winter, and eight p m to five a m in "
                                      "summer. Japan doesn't use daylight saving time."),
                     dict(rows=3, say="London runs about three a m to noon, New York time, for most of the year."),
                     dict(rows=4, say="And New York runs about eight a m to five p m."),
                     dict(rows=5, say="London and New York overlap from about eight a m to noon. Most of the year, that's "
                                      "the most active stretch of the forex day."),
                 ]),
            dict(id="centres", chapter="Why London and New York", kind="cards", fixed=True,
                 heading="Where the trading happens (BIS 2025)", segs=[
                     dict(say="Why are London and New York so important? Look at where forex sales desks are. These "
                              "are BIS numbers from April 2025.", show="By sales-desk location, April 2025"),
                     dict(say="The UK is the top trading centre, with about thirty eight percent of all forex trading.",
                          show="UK: about 38%, the top centre"),
                     dict(say="The US is second, with about nineteen percent.", show="US: about 19%"),
                     dict(say="Then Singapore with eleven point eight percent, and Hong Kong with seven percent.",
                          show="Singapore 11.8% · Hong Kong 7.0%"),
                     dict(say="Those four centres together have seventy five percent. So when London and New York are "
                              "both open, most of the big players are at their desks.",
                          show="Top four together: 75%"),
                 ]),
            dict(id="day", chapter="One day on a chart", kind="pattern", path=_DAY, noise=0.010,
                 heading="ONE ILLUSTRATIVE DAY (ET, WINTER)",
                 marks=[{"kind": "zone", "y0": 0.40, "y1": 0.53, "x0": 0, "x1": 16, "label": "TOKYO", "color": "muted",
                         "phase": 1},
                        {"kind": "zone", "y0": 0.42, "y1": 0.66, "x0": 16, "x1": 26, "label": "LONDON",
                         "color": "level", "phase": 2},
                        {"kind": "zone", "y0": 0.46, "y1": 0.78, "x0": 26, "x1": 34, "label": "LONDON + NY",
                         "color": "accent", "phase": 3},
                        {"kind": "text", "x": 0, "y": 0.30, "text": "7 PM", "color": "muted", "phase": 1},
                        {"kind": "text", "x": 15, "y": 0.30, "text": "3 AM", "color": "muted", "phase": 2},
                        {"kind": "text", "x": 25, "y": 0.30, "text": "8 AM", "color": "muted", "phase": 3},
                        {"kind": "text", "x": 32.5, "y": 0.30, "text": "12 PM", "color": "muted", "phase": 3}],
                 segs=[
                     dict(upto=17, phase=1,
                          say="Here's one illustrative day on a thirty minute chart, in New York winter time. Not every "
                              "day looks like this. In the Tokyo hours, a pair like euro dollar often moves in a small "
                              "range."),
                     dict(upto=26, phase=2,
                          say="At about three a m, London opens. More orders arrive, and the range often grows."),
                     dict(upto=35, phase=3,
                          say="At about eight a m New York joins, and for a few hours both centres are open. In this "
                              "example the biggest swings come here, in the overlap."),
                     dict(upto=37, phase=3,
                          say="After London closes around noon, things often calm down again. The chart shows a common "
                              "rhythm, not a rule. Some days are quiet all day, and some days explode in Asian hours."),
                 ]),
            dict(id="overlap", chapter="The overlap", kind="cards", fixed=True,
                 heading="The London-New York overlap", segs=[
                     dict(say="Let's look closer at the overlap, about eight a m to noon New York time for most of the "
                              "year.", show="About 8 am - 12 pm ET"),
                     dict(say="With both big centres open, there are usually more buyers and sellers. That often means "
                              "tighter spreads on the majors, and bigger moves.",
                          show="Often tighter spreads, bigger moves"),
                     dict(say="Many big US data releases also land here. Jobs and inflation reports from the Bureau of "
                              "Labor Statistics come out at eight thirty a m Eastern.",
                          show="Key US data: 8:30 am ET (BLS)"),
                     dict(say="So the busiest hours are also the most dangerous ones around news. Price can jump in "
                              "seconds. We'll cover news days in their own lesson.",
                          show="Busy also means news risk"),
                     dict(say="More movement is not the same as more profit. It cuts both ways.",
                          show="More movement cuts both ways"),
                 ]),
            dict(id="dst", chapter="Daylight saving time", kind="cards", fixed=True,
                 heading="Daylight saving: three calendars", segs=[
                     dict(say="Now the part that catches many traders out. The US, the UK and Australia change their "
                              "clocks on different dates.", show="Three countries, three dates"),
                     dict(say="In 2026, the US moved its clocks on March eighth and November first. The UK moved on "
                              "March twenty ninth and October twenty fifth.",
                          show="2026: US Mar 8, Nov 1 · UK Mar 29, Oct 25"),
                     dict(say="Sydney, in the southern hemisphere, moved the other way, on April fifth and October "
                              "fourth.", show="2026: Sydney Apr 5, Oct 4"),
                     dict(say="So for two to three weeks in March, and about one week around the start of November, "
                              "London opens one hour later in New York time. About four a m instead of three.",
                          show="Mismatch weeks: London 4 am - 1 pm ET"),
                     dict(say="Sydney's hours move by two hours in New York time over the year. The safe habit is "
                              "simple: check your platform's clock, especially in March, October and November.",
                          show="Check your clock in Mar, Oct and Nov"),
                 ]),
            dict(id="mismatch", chapter="Mismatch weeks", kind="compare", fixed=True,
                 heading="Usual vs mismatch weeks (ET)",
                 cols=["", "Most of the year", "Mismatch weeks"],
                 rows=[["London opens", "About 3 am", "About 4 am"],
                       ["London closes", "About 12 pm", "About 1 pm"],
                       ["Overlap with NY", "About 8 am - 12 pm", "About 8 am - 1 pm"],
                       ["4 pm London fix", "11 am ET", "12 pm ET"]],
                 segs=[
                     dict(rows=0, say="Here's what changes in those mismatch weeks, all in New York time."),
                     dict(rows=1, say="London opens at about four a m instead of three."),
                     dict(rows=2, say="It closes at about one p m instead of noon."),
                     dict(rows=3, say="So the overlap with New York runs from about eight a m to one p m."),
                     dict(rows=4, say="And the London fix, which we'll meet next, moves from eleven a m to noon, New "
                                      "York time."),
                     dict(rows=4, say="If you trade at fixed hours, these weeks can quietly change what you're trading "
                                      "into. Put the dates in your calendar each year."),
                 ]),
            dict(id="fix", chapter="The 4 pm London fix", kind="cards", fixed=True,
                 heading="The 4 pm London fix", segs=[
                     dict(say="Every weekday there's a benchmark rate set at four p m London time. Traders call it the "
                              "London fix.", show="LONDON FIX: a benchmark at 4 pm London"),
                     dict(say="Its full name is the W M Reuters four p m closing spot rate, now run as W M Refinitiv "
                              "by L S E G.", show="WM/Reuters, now WM/Refinitiv (LSEG)"),
                     dict(say="It's worked out from trades and orders in a short window around four p m London. After "
                              "a 2014 review, that window was widened to five minutes.",
                          show="A 5-minute window around 16:00 London"),
                     dict(say="Funds, index providers and companies use it to value their positions, so a lot of orders "
                              "can be aimed at those few minutes.", show="Used to value funds and positions"),
                     dict(say="In New York time it's usually at eleven a m, but at noon in the mismatch weeks. Price "
                              "can be jumpy around it, then fade.", show="Usually 11 am ET · 12 pm in mismatch weeks"),
                     dict(say="For the exact current method, see L S E G's own pages.", show="Details: see LSEG"),
                 ]),
            dict(id="quiet", chapter="Quiet hours and rollover", kind="cards",
                 heading="Quiet hours and the rollover", segs=[
                     dict(say="Now the other side: the quiet hours, when trading costs can rise.", show=None),
                     dict(say="Around the five p m New York rollover, many dealers adjust their books. Spreads can "
                              "widen a lot for a few minutes.", show="Around 5 pm ET: spreads can widen"),
                     dict(say="The hours after New York closes and before Tokyo gets busy are often thin. Fewer "
                              "orders can mean wider spreads and odd spikes.", show="Late New York: often thin"),
                     dict(say="Friday afternoon can get quiet too, and Sunday's open can gap from Friday's close.",
                          show="Friday close and Sunday open: gaps"),
                     dict(say="And bank holidays in big centres, like London or New York, can make a normal day thin. "
                              "Check your broker's holiday schedule.", show="Holidays: check your broker's schedule"),
                 ]),
            dict(id="fit", chapter="Hours that fit you", kind="compare",
                 heading="Choosing your hours (examples)",
                 cols=["If you...", "Hours to consider", "Watch out for"],
                 rows=[["Trade EUR/USD or GBP/USD", "London and the overlap", "US data at 8:30 am ET"],
                       ["Trade USD/JPY or AUD/USD", "Asian hours or the overlap", "Thin hours, wider spreads"],
                       ["Work 9 to 5 in the US", "Early morning or evening", "Fatigue, rushed decisions"],
                       ["Hold trades for days", "Any regular check-in time", "5 pm rollover and swaps"]],
                 segs=[
                     dict(rows=0, say="So what are the best hours to trade? There's no single answer. The best hours are "
                                      "the ones that fit your pair and your life. Here are some examples, not advice."),
                     dict(rows=1, say="Euro and pound pairs tend to be busiest when London is open, and during the "
                                      "overlap. Just watch for big US data at eight thirty."),
                     dict(rows=2, say="Yen and Aussie pairs can also move in Asian hours, but those hours can be thinner, "
                                      "with wider spreads on some pairs."),
                     dict(rows=3, say="If you work a day job, an early morning or evening routine may be all you have. "
                                      "Trading tired, or between meetings, is a common way to make mistakes."),
                     dict(rows=4, say="And if you hold trades for days, the exact hour matters less, but the five p m "
                                      "rollover and swap charges matter more. That's lesson A-104."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the session mistakes we see most often.", show=None),
                dict(say="One: forgetting daylight saving. Your alarm says three a m, but London opened an hour later "
                         "this week.", show="1. Forgetting the mismatch weeks"),
                dict(say="Two: trading in thin hours just because you're awake, and paying wide spreads for small "
                         "moves.", show="2. Trading thin hours out of boredom"),
                dict(say="Three: holding a trade into the five p m rollover without checking the spread and the swap.",
                     show="3. Ignoring the 5 pm rollover"),
                dict(say="Four: being in a trade when big news lands without knowing it was scheduled.",
                     show="4. Not checking the news calendar"),
                dict(say="Five: thinking the busiest hours are always the best. Busy also means fast, and fast can "
                         "hurt.", show="5. Busy is not the same as better"),
            ]),
            dict(id="routine", chapter="Your session routine", kind="flow", heading="Your session routine",
                 nodes=[("Clock", "Platform time zone"), ("Calendar", "News and holidays"), ("Session", "Who is open?"),
                        ("Spread", "Normal right now?"), ("Stop time", "When you finish")],
                 segs=[
                     dict(upto=0, say="Here's a routine for the start of every trading session. First, check your "
                                      "platform's clock and time zone, especially in daylight saving weeks."),
                     dict(upto=1, say="Second, check the news calendar and any bank holidays for today."),
                     dict(upto=2, say="Third, ask which centres are open right now, and whether your pair usually moves in "
                                      "these hours."),
                     dict(upto=3, say="Fourth, look at the spread. If it's much wider than normal, wait or skip."),
                     dict(upto=4, say="And fifth, decide when you'll stop, before you start. A fixed end time protects "
                                      "you from tired, late trades."),
                     dict(upto=4, note="Times are approximate. Your platform's clock wins.",
                          say="Session times are approximate, and they shift with daylight saving. This is education, "
                              "not financial advice. Your platform's clock is the one that counts."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Most of the year, when is the London-New York overlap (ET)?",
                          options=["3 am - 8 am", "8 am - 12 pm", "5 pm - 9 pm"], answer=1, tag="THE OVERLAP"),
                     dict(text="In a daylight saving mismatch week, when is the 4 pm London fix in ET?",
                          options=["11 am", "4 pm", "12 pm"], answer=2, tag="THE LONDON FIX"),
                     dict(text="About when does the retail forex week open, in New York time?",
                          options=["Sunday 5 pm", "Monday 8 am", "Monday 3 am"], answer=0, tag="THE FOREX WEEK"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. For most of the year, when is the London New York overlap, in "
                             "New York time? A, three a m to eight a m. B, eight a m to noon. Or C, five p m to nine p m.",
                          "The answer is B, eight a m to noon.",
                          "New York opens around eight a m and London closes around noon, New York time. That's the "
                          "overlap.") +
                       _q(1, "Question two. In a daylight saving mismatch week, when is the four p m London fix, in New "
                             "York time? A, eleven a m. B, four p m. Or C, noon.",
                          "The answer is C, noon.",
                          "Most of the year London is five hours ahead of New York, so the fix is at eleven. In the "
                          "mismatch weeks the gap is four hours, so it's at noon.") +
                       _q(2, "Question three. About when does the retail forex week open, in New York time? A, Sunday "
                             "five p m. B, Monday eight a m. Or C, Monday three a m.",
                          "The answer is A, Sunday at about five p m.",
                          "The week runs from about Sunday five p m to Friday five p m, New York time. Check your "
                          "broker for its exact hours.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The forex week runs from about Sunday five p m to Friday five p m, New York time.",
                     show="About Sun 5 pm to Fri 5 pm ET"),
                dict(say="London and New York overlap from about eight a m to noon. Most of the year, that's the busiest "
                         "stretch.", show="Overlap: about 8 am - 12 pm ET"),
                dict(say="In the daylight saving mismatch weeks, London and the fix shift one hour later in New York "
                         "time.", show="Mismatch weeks: London 1 hour later"),
                dict(say="The rollover, thin hours, holidays and weekends can bring wider spreads and gaps.",
                     show="Rollover and thin hours: wider spreads"),
                dict(say="The best hours are the ones that fit your pair and your life. Use your platform's clock.",
                     show="Pick hours that fit you"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next forex lesson: Choosing a Forex Broker: Regulation, Costs, Scams. How to check who "
                         "you're sending your money to.",
                     show="Next: Choosing a Forex Broker"),
                dict(say="Every lesson in this series is in the Forex Trading, Beginner to Advanced playlist, in "
                         "order.", show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in forex lesson eight.", show="See you in lesson 8"),
            ]),
        ],
    ),

    # ------------------------------------------------------------------ A-103  (topic 542)
    "a103_choosing_forex_broker": dict(
        code="A-103", track="A", topics=[542], playlist=FOREX,
        title="Choosing a Forex Broker: Regulation, Costs, Scams",
        titles=["How to Choose a Forex Broker: Regulation, Real Costs and Scam Red Flags (Beginner Guide)",
                "Is Your Forex Broker Regulated? NFA BASIC, the CFTC RED List and the FCA Warning List",
                "Forex Broker Checklist: US vs EU/UK Rules, Fees, and How to Spot a Scam (Forex Lesson 8)"],
        thumb=("CHOOSE A", "FOREX BROKER", "SPOT SCAMS"), thumb_tag="FOREX LESSON 8",
        thumb_setup="fakeout", panel_tag="FOREX\nlesson 8",
        level="Forex Trading - lesson 8 (beginner)", seo_setup=None,
        extra_tags=["how to choose a forex broker", "regulated forex broker", "nfa basic check", "cftc red list",
                    "fca warning list", "forex scams red flags", "forex broker fees", "negative balance protection"],
        hashtags=["#forex", "#forexbroker", "#scamawareness", "#learntotrade"],
        summary=("Lesson 8 of the Forex Trading: Beginner to Advanced playlist of the ShinobiMaster Trading Academy. "
                 "Learn what US retail forex rules require (CFTC and NFA), what EU and UK retail CFD rules add "
                 "(leverage limits, margin close-out, negative balance protection), how to check a firm on NFA BASIC, "
                 "the CFTC RED List and the FCA register and Warning List, which costs to compare, and the red flags "
                 "of forex scams. We don't recommend any broker. Not financial advice."),
        objectives=["Why your broker choice matters",
                    "US rules: CFTC, NFA and the leverage limits",
                    "EU and UK rules: close-out and negative balance",
                    "How to check a firm in five minutes",
                    "Costs to compare, and account details",
                    "Scam red flags, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[S_NFA_GUIDE, S_CFTC, S_BASIC, S_RED, S_FCA_WL, S_ESMA],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="fakeout", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="You can learn every chart pattern there is, and still lose all your money in one click. "
                              "Not on a trade, but by sending it to the wrong company."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Forex Trading, Beginner to Advanced. In our Start Here lessons we covered what a "
                              "broker does, and the bid, the ask and the spread."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Today is about choosing a forex broker safely. The rules in the US, the E U and the U K, "
                              "how to check a firm, which costs to compare, and the red flags of scams."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why the broker matters so much in forex.", show="Why the broker matters"),
                dict(say="Then the rules for retail forex in the US, and in the E U and U K.",
                     show="US rules, and EU and UK rules"),
                dict(say="Next, how to check any firm on official registers, in about five minutes.",
                     show="How to check a firm"),
                dict(say="Then the costs to compare, and account details that matter.",
                     show="Costs and account details"),
                dict(say="And finally, the red flags of forex scams, common mistakes, and a quiz. We won't recommend "
                         "any broker. That's your decision.", show="Scam red flags, mistakes and a quiz"),
            ]),
            dict(id="why", chapter="Why the broker matters", kind="cards", fixed=True,
                 heading="Why the broker matters", segs=[
                     dict(say="In stocks, your order usually goes to an exchange. Retail forex is different. It's "
                              "traded off-exchange, and the dealer is often the other side of your trade.",
                          show="Off-exchange: the dealer is often your counterparty"),
                     dict(say="Your broker holds your money, sets your spreads, your margin and your swaps, and fills "
                              "your orders.", show="Holds your money, sets your costs"),
                     dict(say="And forex is hard for most people. The C F T C says about two out of three retail forex "
                              "traders end each quarter in the red.",
                          show="CFTC: about 2 in 3 end each quarter in the red"),
                     dict(say="So the first job is not to find a winning strategy. It's to make sure your money is with "
                              "a properly regulated firm. This is education, not financial advice.",
                          show="Regulation first. Not financial advice."),
                 ]),
            dict(id="us", chapter="US rules", kind="cards", fixed=True,
                 heading="US retail forex (CFTC and NFA)", segs=[
                     dict(say="In the US, a firm that offers forex to retail customers must be registered with the C F "
                              "T C, as a futures commission merchant or a retail foreign exchange dealer, and be a "
                              "member of the N F A.", show="Must be CFTC-registered (FCM or RFED) + NFA member"),
                     dict(say="Any other off-exchange forex with US retail customers is unlawful. The C F T C's Forex "
                              "Frauds page lists the registered retail forex dealers.",
                          show="Anyone else: unlawful for US retail"),
                     dict(say="The list is short. At the time of recording it showed six firms. We won't name or "
                              "endorse any of them. Check the list yourself.",
                          show="Six registered dealers (Dec 2026, CFTC)"),
                     dict(say="Leverage is capped too: up to fifty to one on major pairs and twenty to one on others, "
                              "and your broker may require more margin. We covered this in lesson A-100.",
                          show="Up to 50:1 majors, 20:1 others"),
                     dict(say="And there's no federal negative balance guarantee. The C F T C warns that margin trading "
                              "can make you responsible for losses that greatly exceed your deposit.",
                          show="⚠  No federal negative balance guarantee"),
                 ]),
            dict(id="euuk", chapter="EU and UK rules", kind="cards", fixed=True,
                 heading="EU and UK retail CFDs (ESMA and FCA)", segs=[
                     dict(say="In the E U and U K, most retail forex is offered as C F Ds, rolling spot forex, or in "
                              "the U K, spread bets. Special rules apply to retail clients.",
                          show="Retail CFDs, rolling spot, UK spread bets"),
                     dict(say="Leverage limits run from thirty to one on major pairs, down to two to one on crypto.",
                          show="Leverage: 30:1 majors down to 2:1"),
                     dict(say="There's a margin close-out rule. When your account falls to fifty percent of the "
                              "required margin, the broker must start closing positions.",
                          show="Margin close-out at 50%"),
                     dict(say="There's negative balance protection. You can't lose more than the money in your C F D "
                              "account.", show="Negative balance protection"),
                     dict(say="Bonuses and other incentives to trade are banned, and firms must show a standard risk "
                              "warning with the percentage of their retail accounts that lose money.",
                          show="No bonuses + a % of accounts losing warning"),
                 ]),
            dict(id="compare", chapter="US vs EU and UK", kind="compare", fixed=True,
                 heading="Retail protections side by side",
                 cols=["", "US retail forex", "EU / UK retail CFDs"],
                 rows=[["Regulators", "CFTC and NFA", "ESMA rules, national regulators, FCA"],
                       ["Majors, max leverage", "50:1", "30:1"],
                       ["Other pairs", "20:1", "20:1 (non-major pairs)"],
                       ["Negative balance", "No federal guarantee", "Protected, per account"],
                       ["Check a firm", "NFA BASIC", "FCA register + Warning List (UK)"]],
                 segs=[
                     dict(rows=0, say="Here are the two systems side by side, as of December 2026. Rules can change, so "
                                      "check the regulator's site."),
                     dict(rows=1, say="In the US, the C F T C and N F A. In the E U, ESMA's measures, now national rules, "
                                      "and in the U K, the F C A."),
                     dict(rows=2, say="On major pairs, the US allows up to fifty to one. The E U and U K allow up to "
                                      "thirty to one for retail clients."),
                     dict(rows=3, say="On other pairs, both cap it at twenty to one. Remember, a maximum is a legal "
                                      "ceiling, not a target. Most professionals use far less."),
                     dict(rows=4, say="Negative balance protection exists for E U and U K retail C F D accounts. The US "
                                      "has no federal guarantee."),
                     dict(rows=5, say="And each has its own register to check a firm, which we'll use in a moment."),
                 ]),
            dict(id="gap", chapter="A gap through a stop", kind="pattern", path=_GAPSTOP, noise=0.012, fixed=True,
                 heading="WHY NEGATIVE BALANCE MATTERS (EXAMPLE)",
                 marks=[{"kind": "hline", "y": 0.61, "x0": 10, "label": "BUY (EXAMPLE)", "color": "entry", "phase": 1},
                        {"kind": "hline", "y": 0.53, "x0": 10, "label": "STOP", "color": "stop", "phase": 1},
                        {"kind": "arrow", "at": 17, "where": "low", "text": "FILLED FAR BELOW", "dx": -8.0, "dy": -0.10,
                         "color": "stop", "phase": 2}],
                 segs=[
                     dict(upto=17, phase=1, label="AN ILLUSTRATIVE CHART",
                          say="Here's why that protection matters, on an illustrative chart. You're long, with a stop "
                              "below the last swing low."),
                     dict(upto=19, phase=2, label="AN ILLUSTRATIVE CHART",
                          say="Then a shock, and price opens far below your stop. The stop fills at the next available "
                              "price, a long way down."),
                     dict(upto=31, phase=2, label="AN ILLUSTRATIVE CHART",
                          say="With big leverage, a gap like this can wipe out more than your whole account. With "
                              "negative balance protection, your loss stops at zero. Without it, you could owe the "
                              "broker money."),
                     dict(upto=31, phase=2, label="AN ILLUSTRATIVE CHART",
                          say="Gaps like this are rare on big pairs, but they happen. That's one reason to keep leverage "
                              "low, wherever you live."),
                 ]),
            dict(id="check", chapter="How to check a firm", kind="flow", fixed=True, heading="How to check a firm",
                 nodes=[("NFA BASIC", "US: ID and record"), ("RED List", "CFTC warning list"),
                        ("FCA check", "UK Firm Checker"), ("Warnings", "FCA Warning List"),
                        ("Match", "Name and site")],
                 segs=[
                     dict(upto=0, say="Here's how to check a firm before you send a cent. In the US, search N F A BASIC. "
                                      "It's free, and shows registration, the N F A I D number, and any disciplinary "
                                      "actions."),
                     dict(upto=1, say="Next, the C F T C RED List. It names unregistered foreign firms that appear to "
                                      "need C F T C registration, for things like forex and binary options."),
                     dict(upto=2, say="In the U K, use the F C A Firm Checker, to see whether a firm is authorised and "
                                      "what it may do."),
                     dict(upto=3, say="Then search the F C A Warning List of unauthorised firms."),
                     dict(upto=4, say="And finally, make sure the name, the website and the contact details match the "
                                      "register exactly. Scammers sometimes copy a real firm's name."),
                     dict(upto=4, note="Check the firm before you send money.",
                          say="Check the firm on N F A BASIC in the US, or the F C A register and Warning List in the "
                              "U K, before you send money. If you're elsewhere, find your own country's regulator."),
                 ]),
            dict(id="costs", chapter="Costs to compare", kind="compare",
                 heading="Costs to compare",
                 cols=["Cost", "What it is", "Where to look"],
                 rows=[["Spread", "Ask minus bid", "Live quotes, busy and quiet hours"],
                       ["Commission", "A fee per trade or per lot", "The pricing page"],
                       ["Swap", "Overnight financing (A-104)", "Symbol details, long and short"],
                       ["Slippage", "Fill worse than you asked", "Your own trade history"],
                       ["Other fees", "Deposits, withdrawals, inactivity", "Fee schedule, small print"]],
                 segs=[
                     dict(rows=0, say="Once a firm passes the checks, compare its costs. Every one of them comes out of "
                                      "your results."),
                     dict(rows=1, say="The spread, the gap between the ask and the bid, which we covered in our Start Here lessons. "
                                      "Look at it in busy hours and quiet hours."),
                     dict(rows=2, say="Some accounts add a commission per trade or per lot, often with tighter spreads. "
                                      "Compare the total cost, not one part."),
                     dict(rows=3, say="Swaps, the overnight charges, which are the topic of the next lesson."),
                     dict(rows=4, say="Slippage, when your order fills at a worse price than you asked for. Your own "
                                      "trade history on a small account will tell you more than any advert."),
                     dict(rows=5, say="And the other fees: deposits, withdrawals, inactivity, and currency conversion. "
                                      "They're in the fee schedule, so read it."),
                 ]),
            dict(id="account", chapter="Account details", kind="cards", fixed=True,
                 heading="Account details that matter", segs=[
                     dict(say="Beyond costs, a few account details make a real difference for beginners.", show=None),
                     dict(say="Small sizes. Can you trade micro lots of one thousand units? Some brokers also offer "
                              "even smaller nano lots.", show="Micro lots, or smaller"),
                     dict(say="The margin table for every pair you plan to trade. It may ask for more than the legal "
                              "minimum.", show="The margin table, pair by pair"),
                     dict(say="In the US, N F A rules generally require positions in the same pair to be closed first "
                              "in, first out, and don't allow holding a buy and a sell at once. Ask your broker how it "
                              "works.", show="US: first-in, first-out rules"),
                     dict(say="A demo account, so you can practise on the same platform, and a clear risk disclosure "
                              "document. Read it.", show="A demo, and a risk disclosure"),
                     dict(say="And many traders test a small withdrawal early, to see how smoothly money comes back "
                              "out.", show="Test a small withdrawal early"),
                 ]),
            dict(id="redflags", chapter="Scam red flags", kind="cards", fixed=True,
                 heading="Red flags (from the CFTC)", segs=[
                     dict(say="Now the scams. These red flags come from the C F T C's warnings.", show=None),
                     dict(say="Guaranteed or huge returns in a short time, or claims that there's no bear market. No one "
                              "can guarantee profits.", show="Guaranteed or huge, fast returns"),
                     dict(say="Secret signals, strategies or bots that only they have.", show="Secret signals or bots"),
                     dict(say="Being moved from social media to a private messaging app, and being asked to pay only in "
                              "crypto.", show="Private chat apps, crypto-only payment"),
                     dict(say="Offshore firms that aren't registered, no real physical address, and no risk disclosure "
                              "documents.", show="Unregistered, offshore, no address"),
                     dict(say="Leverage far above the US limits, and pressure to act fast, before you have time to "
                              "check.", show="Leverage above US limits, pressure to hurry"),
                 ]),
            dict(id="signals", chapter="Signals and gurus", kind="cards", fixed=True,
                 heading="Signals, gurus and 'trade our money'", segs=[
                     dict(say="Some red flags look more friendly.", show=None),
                     dict(say="Prop firm or trade our money pitches can hide fees and rules that make payouts unlikely. "
                              "The C F T C lists them among its warning signs.",
                          show="'Trade our money' pitches: read everything"),
                     dict(say="Many people promoting signal sellers and courses are paid affiliates. They earn when you "
                              "sign up, not when you win.", show="Paid affiliates earn when you sign up"),
                     dict(say="Copy trading and signals still tend to lose after fees. A screenshot of a winning trade "
                              "proves nothing.", show="Signals still tend to lose after fees"),
                     dict(say="And anyone who trades forex for you, in a managed account, must be registered too. "
                              "Check them on N F A BASIC.", show="Managed accounts: check BASIC too"),
                 ]),
            dict(id="story", chapter="How a scam unfolds", kind="flow", fixed=True, heading="How a scam often unfolds",
                 nodes=[("Contact", "A friendly stranger"), ("Chat app", "Off social media"),
                        ("Small win", "Looks real"), ("Big deposit", "Pressure, crypto"), ("Blocked", "Fees to withdraw")],
                 segs=[
                     dict(upto=0, say="Here's a pattern many scams follow. It's illustrative, but the steps match the "
                                      "warnings. It often starts with a friendly stranger online."),
                     dict(upto=1, say="They move the chat to a private messaging app, away from the platform that could "
                                      "spot them."),
                     dict(upto=2, say="You make a small deposit, and the screen shows a quick profit. It may not be real "
                                      "at all."),
                     dict(upto=3, say="Then comes the push to deposit much more, quickly, often in crypto."),
                     dict(upto=4, say="And when you try to withdraw, there's a new fee, a tax, or a delay. The money "
                                      "rarely comes back."),
                     dict(upto=4, note="Anyone promising guaranteed returns is a red flag.",
                          say="Anyone promising guaranteed returns, secret signals or trade our money deals is a red "
                              "flag. Stop, check the registers, and talk to someone you trust."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the broker mistakes beginners make most often.", show=None),
                dict(say="One: choosing by the biggest bonus or the highest leverage. Both are warning signs, not "
                         "features.", show="1. Choosing by bonus or leverage"),
                dict(say="Two: trusting a review site or an influencer instead of the official register.",
                     show="2. Reviews instead of the register"),
                dict(say="Three: comparing spreads only, and missing commissions, swaps and fees.",
                     show="3. Comparing spreads only"),
                dict(say="Four: depositing everything at once, before testing deposits, trading and a withdrawal.",
                     show="4. Depositing everything at once"),
                dict(say="Five: not reading the risk disclosure. It tells you how you can lose money.",
                     show="5. Skipping the risk disclosure"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A firm offers US retail clients 500:1 on EUR/USD. What is this?",
                          options=["A normal offer", "A red flag: above US limits", "Good for small accounts"],
                          answer=1, tag="RED FLAGS"),
                     dict(text="Where can you check a US forex firm's registration and record?",
                          options=["The firm's own app", "A review site", "NFA BASIC"], answer=2, tag="CHECK A FIRM"),
                     dict(text="For EU/UK retail CFDs, what does negative balance protection mean?",
                          options=["You can't lose more than the account", "Your profits are protected",
                                   "There are no margin calls"], answer=0, tag="PROTECTIONS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A firm offers US retail clients five hundred to one leverage on "
                             "euro dollar. What is this? A, a normal offer. B, a red flag, above US limits. Or C, good "
                             "for small accounts.",
                          "The answer is B, a red flag.",
                          "US retail forex leverage is capped at fifty to one on major pairs. Offering far more is a "
                          "warning sign the C F T C itself lists.") +
                       _q(1, "Question two. Where can you check a US forex firm's registration and disciplinary record? "
                             "A, the firm's own app. B, a review site. Or C, N F A BASIC.",
                          "The answer is C, N F A BASIC.",
                          "It's free, it's official, and it shows registration, the N F A I D and any disciplinary "
                          "actions.") +
                       _q(2, "Question three. For E U and U K retail C F D accounts, what does negative balance "
                             "protection mean? A, you can't lose more than the money in the account. B, your profits are "
                             "protected. Or C, there are no margin calls.",
                          "The answer is A.",
                          "It limits your loss to the money in your C F D account. It doesn't protect profits, and "
                          "there's still a margin close-out at fifty percent.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="In the US, retail forex firms must be registered with the C F T C and be N F A members.",
                     show="US: CFTC-registered + NFA member"),
                dict(say="E U and U K retail C F Ds add leverage limits, a fifty percent close-out and negative balance "
                         "protection.", show="EU/UK: limits, close-out, negative balance"),
                dict(say="Check every firm on N F A BASIC, the RED List, or the F C A register and Warning List.",
                     show="Check BASIC, the RED List or the FCA"),
                dict(say="Compare the total cost: spread, commission, swaps, slippage and fees.",
                     show="Compare the total cost"),
                dict(say="Guaranteed returns, secret signals, chat apps and pressure are red flags. Walk away.",
                     show="Red flags: walk away"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next forex lesson: Swaps, Rollover and Holding Overnight. What it really costs to keep "
                         "a trade open, and why Wednesday is different.",
                     show="Next: Swaps, Rollover and Holding Overnight"),
                dict(say="Every lesson in this series is in the Forex Trading, Beginner to Advanced playlist, in "
                         "order.", show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in forex lesson nine.", show="See you in lesson 9"),
            ]),
        ],
    ),

    # ------------------------------------------------------------------ A-104  (topic 543)
    "a104_swaps_rollover_overnight": dict(
        code="A-104", track="A", topics=[543], playlist=FOREX,
        title="Swaps, Rollover and Holding Overnight",
        titles=["Forex Swaps and Rollover Explained: The 5 pm ET Charge and the Wednesday Triple Swap",
                "Why Forex Swaps Triple on Wednesday: T+2 Settlement, Rollover and USD/CAD (Forex Lesson 9)",
                "Holding Forex Trades Overnight: Swap Charges, Credits and Costs, With Example Numbers"],
        thumb=("SWAPS AND", "ROLLOVER", "WEDNESDAY x3"), thumb_tag="FOREX LESSON 9",
        thumb_setup="trendline", panel_tag="FOREX\nlesson 9",
        level="Forex Trading - lesson 9 (intermediate)", seo_setup=None,
        extra_tags=["forex swap explained", "forex rollover", "triple swap wednesday", "t+2 settlement forex",
                    "overnight financing forex", "usd/cad t+1", "holding forex trades overnight", "swap fees forex"],
        hashtags=["#forex", "#forexswap", "#forextrading", "#learntotrade"],
        summary=("Lesson 9 of the Forex Trading: Beginner to Advanced playlist of the ShinobiMaster Trading Academy, "
                 "and the first intermediate lesson. Learn what a swap is, why positions are rolled at about 5 pm New "
                 "York time, why Wednesday usually carries three days of financing because spot forex settles T+2, why "
                 "USD/CAD (T+1) can differ, and how to add swaps to a swing trade's costs with clearly made-up example "
                 "numbers. Swap amounts are set by your broker. Not financial advice."),
        objectives=["What a swap is, and who pays it",
                    "Why rollover happens at about 5 pm ET",
                    "T+2 settlement and the Wednesday triple swap",
                    "USD/CAD and T+1",
                    "Adding swaps to a swing trade's cost",
                    "Where to find your swap, mistakes and a quiz"],
        facts_checked="2026-12-06",
        sources=[S_IG_ROLL, S_IBKR, S_CIRO, S_OANDA_H],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="trendline", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="You can be right about the direction, hold the trade for weeks, and still find a cost on "
                              "your statement every single night. That cost is the swap."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Forex Trading, Beginner to Advanced. This is the first intermediate "
                              "lesson. Carry trading has its own lesson in the course. Today is about "
                              "the mechanics behind it."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="You'll learn what a swap is, why it's charged at about five p m New York time, why "
                              "Wednesday usually counts three times, and how to add swaps to your trade plan."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a swap is, and why some traders pay it while others receive it.",
                     show="What a swap is, and who pays it"),
                dict(say="Then the daily rollover at about five p m New York time.",
                     show="The 5 pm ET rollover"),
                dict(say="Next, settlement, T plus two, and why Wednesday is usually a triple swap day.",
                     show="T+2 and the Wednesday triple swap"),
                dict(say="Then the special case of dollar Canadian dollar, which settles T plus one.",
                     show="USD/CAD and T+1"),
                dict(say="And finally, a worked swing trade with made-up swap numbers, where to find your real swaps, "
                         "the mistakes, and a quiz.", show="A worked example, mistakes and a quiz"),
            ]),
            dict(id="what", chapter="What a swap is", kind="cards", fixed=True, heading="What a swap is", segs=[
                dict(say="A swap, also called rollover or overnight financing, is a small charge or credit for keeping a "
                         "forex position open overnight.", show="SWAP: overnight financing on open positions"),
                dict(say="It's applied to positions still open at the daily rollover, at about five p m New York time. "
                         "Close before then, and there's usually no swap for that day.",
                     show="Applied at about 5 pm ET"),
                dict(say="Roughly, it comes from the gap between the two currencies' interest rates, plus the broker's "
                         "markup.", show="Rate gap between the two currencies + markup"),
                dict(say="Think of it like this. When you buy a pair, it's as if you borrow the quote currency to hold "
                         "the base currency. You earn interest on what you hold, and pay interest on what you borrow.",
                     show="Like holding the base and borrowing the quote"),
                dict(say="So it can be a charge or a credit, and it's usually different for a buy and a sell on the "
                         "same pair.", show="Charge or credit, different for long and short"),
                dict(say="The actual amounts are set by your broker and change over time. We'll never quote a real one "
                         "here. Check your broker.", show="Amounts: check your broker"),
            ]),
            dict(id="t2", chapter="Why it exists: T+2", kind="cards", fixed=True,
                 heading="Why it exists: settlement", segs=[
                     dict(say="To understand swaps, you need one word: settlement. That's when the two currencies would "
                              "actually change hands.", show="SETTLEMENT: when currencies change hands"),
                     dict(say="Most spot forex pairs settle two business days after the trade. Traders write that as T "
                              "plus two. That settlement day is called the value date.",
                          show="Most spot pairs: T+2 (two business days)"),
                     dict(say="A retail account never actually delivers euros or dollars. Instead, at each rollover, the "
                              "broker moves your position on to the next value date.",
                          show="Retail accounts never take delivery"),
                     dict(say="Each time it's moved, you pay or receive one day of interest difference. The swap just "
                              "copies how real settlement works.", show="The swap copies the settlement rules"),
                 ]),
            dict(id="chart", chapter="Rollover on a chart", kind="pattern", path=_SWING, noise=0.010, fixed=True,
                 heading="A TRADE HELD 6 NIGHTS (EXAMPLE)", marks=_SWING_MARKS,
                 segs=[
                     dict(upto=4, phase=1, label="ILLUSTRATIVE PRICES",
                          say="Here's a swing trade on an illustrative chart, with prices that are not today's rates. You "
                              "buy ten thousand euros' worth of euro dollar at one point one zero zero zero on a Monday."),
                     dict(upto=28, phase=2, label="ILLUSTRATIVE PRICES",
                          say="Each vertical line is a five p m New York rollover. You hold for six of them. Notice the "
                              "Wednesday one counts as three days. More on that next."),
                     dict(upto=28, phase=3, label="ILLUSTRATIVE PRICES",
                          say="On the following Tuesday you sell at one point one zero two five. That's twenty five pips. "
                              "With ten thousand units, each pip is worth one dollar, so twenty five dollars, before "
                              "costs."),
                     dict(upto=28, phase=3, label="ILLUSTRATIVE PRICES",
                          say="But six rollovers have passed, carrying eight days of financing in total. Those swaps are "
                              "part of this trade's real cost."),
                 ]),
            dict(id="week", chapter="The Wednesday triple", kind="flow", fixed=True,
                 heading="Financing days (T+2 pairs)",
                 nodes=[("Monday", "1 day"), ("Tuesday", "1 day"), ("Wednesday", "3 days"), ("Thursday", "1 day"),
                        ("Friday", "1 day")],
                 segs=[
                     dict(upto=0, say="Here's a normal week for a T plus two pair. Monday's rollover carries one day of "
                                      "financing."),
                     dict(upto=1, say="Tuesday's carries one day."),
                     dict(upto=2, say="Wednesday's carries three days. That's the triple swap."),
                     dict(upto=3, say="Thursday's carries one day."),
                     dict(upto=4, say="And Friday's carries one day, even though the weekend follows."),
                     dict(upto=4, note="1 + 1 + 3 + 1 + 1 = 7 days, one for every day of the week.",
                          say="Add them up: one, one, three, one, one. Seven days, one for every day of the week, "
                              "including Saturday and Sunday. The weekend is simply paid on Wednesday."),
                 ]),
            dict(id="whywed", chapter="Why Wednesday is x3", kind="cards", fixed=True,
                 heading="Why Wednesday carries 3 days", segs=[
                     dict(say="So why Wednesday, and not Friday? It's all about the value date.", show=None),
                     dict(say="A trade on Wednesday settles T plus two, which is Friday.",
                          show="Wednesday trade → value date Friday"),
                     dict(say="When your position rolls over on Wednesday evening, it becomes a Thursday trade. Two "
                              "business days after Thursday is Monday, because banks don't settle at weekends.",
                          show="After the roll → value date Monday"),
                     dict(say="So the value date jumps from Friday to Monday, skipping Saturday and Sunday. That's three "
                              "days of financing in one go.", show="Friday → Monday = 3 days"),
                     dict(say="Bank holidays shift this. A holiday can move the extra days to another night. Check your "
                              "broker's rollover calendar.", show="Holidays shift it: check the calendar"),
                 ]),
            dict(id="usdcad", chapter="USD/CAD: T+1", kind="cards", fixed=True,
                 heading="USD/CAD settles T+1", segs=[
                     dict(say="There's one big exception to learn. Dollar Canadian dollar settles the next business day. "
                              "That's T plus one.", show="USD/CAD: T+1 (next business day)"),
                     dict(say="Canada's market regulator, CIRO, also notes that most spot forex settles T plus one or T "
                              "plus two.", show="Spot FX: T+1 or T+2 (CIRO)"),
                     dict(say="With T plus one, a Thursday trade settles Friday. After the Thursday roll, it settles "
                              "Monday. So the jump over the weekend happens on Thursday instead.",
                          show="Thursday roll: Friday → Monday"),
                     dict(say="That's why some brokers apply dollar Canadian dollar's triple swap on a different day, "
                              "often Thursday. But it depends on the broker.",
                          show="Its triple day may differ, often Thursday"),
                     dict(say="Don't assume. Check your broker's rollover calendar for every pair you hold overnight.",
                          show="Check your broker's rollover calendar"),
                 ]),
            dict(id="credit", chapter="Charge or credit", kind="compare", fixed=True,
                 heading="Charge or credit? (general idea)",
                 cols=["", "Long the higher rate", "Long the lower rate"],
                 rows=[["Before markup", "Tends to earn a credit", "Tends to pay a charge"],
                       ["After broker markup", "Credit is smaller, or a charge", "Charge is bigger"],
                       ["When rates change", "The swap can change or flip", "The swap can change or flip"]],
                 segs=[
                     dict(rows=0, say="So who pays and who receives? Here's the general idea. We won't use any real "
                                      "interest rates. Long the higher rate means you bought the currency with the "
                                      "higher interest rate."),
                     dict(rows=1, say="If you buy the currency with the higher interest rate, and sell the lower one, you "
                                      "tend to earn a credit. The other way round, you tend to pay."),
                     dict(rows=2, say="But the broker adds a markup on both sides. So a credit shrinks, and can even turn "
                                      "into a small charge. A charge gets bigger."),
                     dict(rows=3, say="And when central banks change their rates, swaps change too. A credit can become a "
                                      "charge. That's part of the risk in carry trading."),
                     dict(rows=3, say="This is why the long swap and the short swap on the same pair are almost never "
                                      "mirror images. Check both in your platform."),
                 ]),
            dict(id="maths", chapter="Swap maths (made up)", kind="compare", fixed=True,
                 heading="Swap maths: MADE-UP -$1.00 a day",
                 cols=["Held over", "Days of financing", "At -$1.00 a day"],
                 rows=[["Monday's rollover", "1", "-$1.00"],
                       ["Wednesday's rollover", "3", "-$3.00"],
                       ["A full week, Mon to Fri", "7", "-$7.00"],
                       ["Four full weeks", "28", "-$28.00"]],
                 segs=[
                     dict(rows=0, say="Let's put numbers on it. These swap numbers are completely made up, just to show "
                                      "the maths. Say holding ten thousand euro dollar costs one dollar per day of "
                                      "financing."),
                     dict(rows=1, say="Holding over Monday's rollover costs one dollar."),
                     dict(rows=2, say="Holding over Wednesday's costs three dollars."),
                     dict(rows=3, say="A full week, all five rollovers, is seven days, so seven dollars."),
                     dict(rows=4, say="And four full weeks is twenty eight days, twenty eight dollars."),
                     dict(rows=4, say="At ten thousand units, one pip of euro dollar is worth one dollar. So in this "
                                      "made-up example, four weeks of swaps cost the same as twenty eight pips."),
                 ]),
            dict(id="worked", chapter="The trade, fully costed", kind="cards", fixed=True,
                 heading="The swing trade, costed (example)", segs=[
                     dict(say="Back to our swing trade, with the same made-up swap.", show=None),
                     dict(say="Buy ten thousand euro dollar at one point one zero zero zero, sell at one point one zero "
                              "two five. Twenty five pips at one dollar each is twenty five dollars.",
                          show="25 pips × $1 = +$25 before costs"),
                     dict(say="Held Monday to the next Tuesday, that's six rollovers carrying eight days of financing.",
                          show="6 rollovers = 1+1+3+1+1+1 = 8 days"),
                     dict(say="At the made-up one dollar a day, that's eight dollars. Twenty five minus eight leaves "
                              "seventeen dollars, before the spread.", show="$25 − $8 = $17, before the spread"),
                     dict(say="Swaps took about a third of this small profit. On a losing trade, they make the loss "
                              "bigger. Real swaps can be much smaller, or larger, than this.",
                          show="Swaps can eat a small profit"),
                 ]),
            dict(id="plan", chapter="Swaps and your plan", kind="cards",
                 heading="Swaps and your trading style", segs=[
                     dict(say="How much should you care? It depends on how long you hold.", show=None),
                     dict(say="Day traders who close before five p m New York time usually don't pay swaps at all. But "
                              "they pay the spread on many more trades.", show="Day trades: closed before 5 pm ET"),
                     dict(say="Swing traders who hold for days should add expected swaps to their costs, especially over "
                              "a triple swap night.", show="Swing trades: add swaps to the cost"),
                     dict(say="Position traders and carry traders can see swaps become a big part of the result, in "
                              "either direction.", show="Long holds: swaps can be large"),
                     dict(say="A time-based exit, like always closing a little before five p m, avoids swaps completely. "
                              "But it also cuts some good trades short. Pick the rule that fits your plan.",
                          show="A time exit avoids swaps, but cuts trades short"),
                     dict(say="And around the rollover itself, spreads can widen for a few minutes. Avoid opening or "
                              "closing right at five p m if you can.", show="Spreads can widen right at 5 pm ET"),
                 ]),
            dict(id="weekend", chapter="Holding over the weekend", kind="cards",
                 heading="Holding over the weekend", segs=[
                     dict(say="What about the weekend itself?", show=None),
                     dict(say="The market closes on Friday at about five p m New York time, and reopens on Sunday at "
                              "about five p m.", show="Closed about Fri 5 pm to Sun 5 pm ET"),
                     dict(say="For T plus two pairs, the weekend's financing was already charged on Wednesday. So "
                              "Friday's rollover is a normal single day.", show="T+2 pairs: weekend paid on Wednesday"),
                     dict(say="The bigger weekend risk is the gap. News can land while the market is closed, and "
                              "Sunday's open can jump past your stop.", show="Bigger risk: the Sunday gap"),
                     dict(say="So holding over the weekend is a choice you should make on purpose, with a position size "
                              "you can live with.", show="Hold on purpose, sized for gaps"),
                     dict(say="Some traders close or cut their size before the weekend for that reason. Others accept "
                              "the gap risk and size down. Either way, decide before Friday afternoon, not in a rush at "
                              "the close.", show="Decide before Friday afternoon"),
                 ]),
            dict(id="find", chapter="Finding your swap", kind="flow", heading="Finding your real swap",
                 nodes=[("Symbol info", "In your platform"), ("Long, short", "Two swap rates"),
                        ("Units", "Points, % or cash"), ("Triple day", "Wednesday? Other?"), ("Calendar", "Holidays")],
                 segs=[
                     dict(upto=0, say="Here's how to find your real swaps. First, open the symbol or contract details for "
                                      "the pair in your platform."),
                     dict(upto=1, say="Second, find the two swap rates, one for a buy and one for a sell."),
                     dict(upto=2, say="Third, check the units. Some brokers show swaps in points, some as a percentage, "
                                      "some in money. Convert it to money for your size."),
                     dict(upto=3, say="Fourth, check which day carries the triple swap for that pair. For dollar Canadian "
                                      "dollar it may differ."),
                     dict(upto=4, say="And fifth, check the broker's rollover calendar around holidays."),
                     dict(upto=4, note="Swap amounts change. Check before every multi-day hold.",
                          say="Swaps change as interest rates and markups change, so check before every trade you plan "
                              "to hold for days. This is education, not financial advice."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the swap mistakes we see most often.", show=None),
                dict(say="One: ignoring swaps on a swing trade, then wondering why the profit was smaller than the pips.",
                     show="1. Forgetting swaps on swing trades"),
                dict(say="Two: being surprised by the Wednesday triple, or assuming every pair uses the same day.",
                     show="2. Surprised by the triple day"),
                dict(say="Three: opening a trade just before five p m, into a wide spread.",
                     show="3. Trading into the 5 pm spread"),
                dict(say="Four: holding a trade only to collect a credit, while the price risk is far bigger than the "
                         "credit.", show="4. Holding just for a credit"),
                dict(say="Five: assuming swaps stay the same. They change when rates and markups change.",
                     show="5. Assuming swaps never change"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Most spot pairs settle T+2. Which rollover usually carries 3 days?",
                          options=["Monday", "Friday", "Wednesday"], answer=2, tag="TRIPLE SWAP"),
                     dict(text="Made-up swap: -$1.00 a day. You hold over Mon, Tue and Wed rollovers. Cost?",
                          options=["-$5.00", "-$3.00", "-$7.00"], answer=0, tag="DO THE MATH"),
                     dict(text="Why can USD/CAD's triple swap fall on a different day?",
                          options=["It never has a swap", "It settles T+1", "Canada trades at weekends"], answer=1,
                          tag="USD/CAD"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Most spot pairs settle T plus two. Which rollover usually carries "
                             "three days of financing? A, Monday. B, Friday. Or C, Wednesday.",
                          "The answer is C, Wednesday.",
                          "Rolling on Wednesday moves the value date from Friday to Monday, over the weekend. That's "
                          "three days.") +
                       _q(1, "Question two. With a made-up swap of minus one dollar per day, you hold over the Monday, "
                             "Tuesday and Wednesday rollovers. What's the cost? A, minus five dollars. B, minus three "
                             "dollars. Or C, minus seven dollars.",
                          "The answer is A, minus five dollars.",
                          "One day on Monday, one on Tuesday, and three on Wednesday. That's five days, so five "
                          "dollars.") +
                       _q(2, "Question three. Why can dollar Canadian dollar's triple swap fall on a different day? A, it "
                             "never has a swap. B, it settles T plus one. Or C, Canada trades at weekends.",
                          "The answer is B, it settles T plus one.",
                          "With next-day settlement, the jump over the weekend happens on a different rollover, often "
                          "Thursday. Check your broker's calendar.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A swap is a charge or credit for holding a position over the five p m New York rollover.",
                     show="Swap: charged or credited at ~5 pm ET"),
                dict(say="It comes roughly from the interest rate gap, plus the broker's markup.",
                     show="Rate gap + broker markup"),
                dict(say="Most pairs settle T plus two, so Wednesday's rollover usually carries three days.",
                     show="T+2: Wednesday carries 3 days"),
                dict(say="Dollar Canadian dollar settles T plus one, so its triple day may differ.",
                     show="USD/CAD T+1: its triple day may differ"),
                dict(say="Add swaps to the cost of any trade you hold for days, and check your broker's real numbers.",
                     show="Add swaps to multi-day trade costs"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next forex lesson: What Moves Currencies: Interest Rates and Central Banks. Who sets the "
                         "rates behind every swap, and how often they meet.",
                     show="Next: What Moves Currencies: Rates and Central Banks"),
                dict(say="Every lesson in this series is in the Forex Trading, Beginner to Advanced playlist, in "
                         "order.", show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in forex lesson ten.", show="See you in lesson 10"),
            ]),
        ],
    ),
}
