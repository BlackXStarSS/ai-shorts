"""lessons_part_a21.py - A-110 .. A-115 of the ShinobiMaster Trading Academy (forex advanced + finale).
Forex series, Beginner to Advanced (added Dec 6, 2026). Facts: artifacts/.metadata/lesson_kit/FOREX_FACTS.md

Every price below is an ILLUSTRATIVE example price, never a real or current rate. All arithmetic was checked
in Python (Decimal) on 2026-12-06:
  A-110  EUR/USD 1.1000 x USD/JPY 150.00 = EUR/JPY 165.00; EUR/USD 1.1000 / GBP/USD 1.2500 = EUR/GBP 0.8800.
         EUR/USD 1.1000 -> 1.1055 (+0.5%), GBP/USD 1.2500 -> 1.2475 (-0.2%) => EUR/GBP 0.8862 (+62 pips, ~+0.7%).
         Long 10,000 EUR/USD + short 10,000 GBP/USD on those moves = +$55 + $25 = +$80.
         Pip values (100,000 units): EUR/JPY 1,000 JPY = $6.67 at 150.00; EUR/GBP 10 GBP = $12.50 at 1.2500.
  A-111  Asian range 1.0950-1.0980 = 30 pips. Buy 1.0985, stop 1.0965 (range middle) = 20 pips, 2R target 1.1025.
         $10,000 x 1% = $100; $100 / (20 pips x $1 a pip per mini lot) = 5 mini lots = 50,000 units ($5 a pip).
  A-112  6E 125,000 EUR x 0.00005 = $6.25 a tick, x 0.0001 = $12.50 a pip; M6E 12,500 x 0.0001 = $1.25;
         6J 12,500,000 x 0.0000005 = $6.25; MJY 1,250,000 x 0.000001 = $1.25; 6B 62,500 x 0.0001 = $6.25;
         M6B 6,250 x 0.0001 = $0.625. 1 / 150 = 0.0066667. 6E +20 pips = $250, M6E = $25; -15 pips = $187.50 / $18.75.
         6E notional at 1.1000 = $137,500, M6E = $13,750.
  A-114  40% wins x 2R - 60% x 1R = +0.2R; 1-pip cost on a 20-pip stop = 0.05R -> +0.15R.
         $5,000 x 1% = $50; $50 / (25 pips x $0.10) = 20 micro lots = 20,000 units ($2 a pip).
         USD/JPY at 150.00: micro pip = 10 JPY = $0.0667; 40-pip stop -> $50 / $2.67 = 18.75 -> round DOWN to 18
         micro lots (18 x 40 x $0.0667 = $48).
  A-115  2 standard lots EUR/USD x $10 x 50 pips = $1,000 = 20% of $5,000; 1% = $50.
"""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

FOREX = "Forex Trading: Beginner to Advanced"
FACTS = "2026-12-06"

# ---------------------------------------------------------------- sources (all from FOREX_FACTS.md)
S_BIS = ("BIS - Triennial Survey 2025 commentary", "https://www.bis.org/publications/202509-commentary-otc-derivatives")
S_PIP = ("OANDA - What is a pip?",
         "https://www.oanda.com/us-en/skills-and-insights/education/introduction-trading/basics/what-is-a-pip")
S_LOTS = ("BabyPips - Lots, leverage and profit and loss",
          "https://www.babypips.com/learn/forex/lots-leverage-and-profit-and-loss")
S_HOURS = ("OANDA US - Forex hours of operation", "https://www.oanda.com/us-en/trading/hours-of-operation/")
S_BEST = ("OANDA - When is the best time for forex trading?",
          "https://www.oanda.com/us-en/skills-and-insights/education/trading-asset-classes/forex/"
          "when-is-the-best-time-for-forex-trading/")
S_BLS = ("BLS - Release times of economic data", "https://www.bls.gov/about-bls/dissemination.htm")
S_CME261 = ("CME Rulebook - Euro FX futures (chapter 261)", "https://www.cmegroup.com/rulebook/CME/III/250/261/261.pdf")
S_CME292 = ("CME Rulebook - Micro EUR/USD futures (chapter 292)",
            "https://www.cmegroup.com/rulebook/CME/III/250/292/292.pdf")
S_CMEOV = ("CME Group - Euro FX product overview", "https://www.cmegroup.com/education/lessons/euro-fx-product-overview")
S_CMEADV = ("CME Clearing Advisory 26-149 - FX serial months",
            "https://www.cmegroup.com/content/dam/cmegroup/notices/clearing/2026/04/chadv26-149.pdf")
S_CMEHRS = ("CME Group - Trading hours and holidays", "https://www.cmegroup.com/trading-hours")
S_RBA = ("RBA - Drivers of the AUD exchange rate",
         "https://www.rba.gov.au/education/resources/explainers/drivers-of-the-aud-exchange-rate.html")
S_BOC = ("Bank of Canada - Staff analytical note 2017-1", "https://www.bankofcanada.ca/2017/02/staff-analytical-note-2017-1/")
S_SCOTIA = ("Scotiabank - CAD and oil decoupling (Apr 2026)",
            "https://www.scotiabank.com/ca/en/about/economics/economics-publications/post.other-publications."
            "insights-views.cad-and-oil-decoupling--april-16--2026-.html")
S_IMF = ("IMF Working Paper 13/8 - safe haven currencies", "https://www.imf.org/external/pubs/ft/wp/2013/wp1308.pdf")
S_BISQR = ("BIS Quarterly Review, Dec 2025 - global FX markets",
           "https://www.bis.org/publications/qr-202512/global-fx-markets-when-hedging-takes-centre-stage")
S_CFTC = ("CFTC - Forex frauds", "https://www.cftc.gov/LearnAndProtect/forexfrauds")
S_CFTCADV = ("CFTC - Foreign currency trading fraud advisory",
             "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/fraudadv_forex.html")
S_BASIC = ("NFA - BASIC registration search", "https://www.nfa.futures.org/BasicNet/")
S_RED = ("CFTC - RED List", "https://www.cftc.gov/LearnAndProtect/Resources/Check/redlist.htm")
S_FCAWL = ("FCA - Warning List of unauthorised firms", "https://www.fca.org.uk/consumers/warning-list-unauthorised-firms")
S_NFAGUIDE = ("NFA - Forex regulatory guide",
              "https://www.nfa.futures.org/members/member-resources/files/forex-regulatory-guide.html")

# an empty label high above the chart: it keeps the heading (top-left) clear of the candles
_ROOM = {"kind": "text", "x": 0, "y": 0.98, "text": " ", "phase": 1}


def _hl(y, label, color, phase, x0=None, dashed=False):
    m = {"kind": "hline", "y": y, "label": label, "color": color, "phase": phase}
    if x0 is not None:
        m["x0"] = x0
    if dashed:
        m["dashed"] = True
    return m


def _arrow(at, where, text, dx, dy, color, phase):
    return {"kind": "arrow", "at": at, "where": where, "text": text, "dx": dx, "dy": dy, "color": color,
            "phase": phase}


# ---------------------------------------------------------------- A-110: EUR/JPY trend (illustrative)
def _j(price):                      # EUR/JPY 160.00 -> y 0.10, 168.00 -> y 0.82
    return round(0.10 + (price - 160.0) * 0.09, 4)


_EURJPY = [[0, _j(161.0)], [4, _j(163.0)], [7, _j(162.0)], [11, _j(164.5)], [14, _j(163.4)], [18, _j(166.0)],
           [21, _j(165.0)], [26, _j(167.6)], [28, _j(167.1)]]

# ---------------------------------------------------------------- A-111: Asian range, London breakout
def _e(price):                      # EUR/USD 1.0940 -> y 0.10, one pip = 0.0085
    return round(0.10 + (price - 1.0940) * 10000 * 0.0085, 4)


_ASIA = [[0, _e(1.0963)], [3, _e(1.0979)], [6, _e(1.0951)], [9, _e(1.0980)], [12, _e(1.0950)], [15, _e(1.0978)],
         [17, _e(1.0967)]]
_ASIA_WIN = _ASIA + [[20, _e(1.0996)], [23, _e(1.0982)], [29, _e(1.1027)], [31, _e(1.1019)]]
_ASIA_FAIL = _ASIA + [[20, _e(1.0994)], [22, _e(1.0982)], [23, _e(1.0988)], [27, _e(1.0948)], [29, _e(1.0954)]]


def _asia_marks(range_phase=1, open_phase=2, trade_phase=3, target=True):
    m = [{"kind": "zone", "y0": _e(1.0950), "y1": _e(1.0980), "x0": 0, "x1": 17, "label": "ASIAN RANGE",
          "color": "level", "phase": range_phase},
         {"kind": "seg", "x0": 17.5, "y0": 0.08, "x1": 17.5, "y1": 0.70, "color": "muted", "label": "LONDON OPEN",
          "phase": open_phase},
         _hl(_e(1.0985), "BUY 1.0985", "entry", trade_phase, x0=21),
         _hl(_e(1.0965), "STOP 1.0965", "stop", trade_phase, x0=21)]
    if target:
        m.append(_hl(_e(1.1025), "TARGET 1.1025", "target", trade_phase, x0=21))
    return m + [_ROOM]


# ---------------------------------------------------------------- A-112: one 6E move (illustrative)
def _f(price):                      # 6E 1.0980 -> y 0.10, one pip = 0.016
    return round(0.10 + (price - 1.0980) * 10000 * 0.016, 4)


_SIXE = [[0, _f(1.0988)], [3, _f(1.0996)], [6, _f(1.0985)], [9, _f(1.0997)], [12, _f(1.0989)], [14, _f(1.1000)],
         [17, _f(1.0995)], [20, _f(1.1010)], [22, _f(1.1005)], [27, _f(1.1022)], [29, _f(1.1017)]]

# ---------------------------------------------------------------- A-113: a risk-off day on AUD/JPY (illustrative)
def _a(price):                      # AUD/JPY 96.00 -> y 0.10, 102.00 -> y 0.82
    return round(0.10 + (price - 96.0) * 0.12, 4)


_RISKOFF = [[0, _a(100.4)], [3, _a(101.2)], [6, _a(100.5)], [9, _a(101.3)], [12, _a(100.6)], [15, _a(101.1)],
            [16, _a(100.9)], [19, _a(98.2)], [21, _a(98.9)], [25, _a(96.8)], [27, _a(97.3)]]

# ---------------------------------------------------------------- A-114: a test's equity curve (illustrative)
def _q_eq(dollars):                 # account $9,600 -> y 0.10, $11,000 -> y 0.80
    return round(0.10 + (dollars - 9600) / 2000.0, 4)


_EQUITY = [[0, _q_eq(10000)], [4, _q_eq(10250)], [7, _q_eq(10150)], [11, _q_eq(10500)], [14, _q_eq(10450)],
           [17, _q_eq(10600)], [22, _q_eq(10000)], [26, _q_eq(10300)], [30, _q_eq(10700)], [33, _q_eq(10650)]]

LESSONS = {
    # ------------------------------------------------------------------ A-110  (topic 549)
    "a110_cross_pairs_currency_strength": dict(
        code="A-110", track="A", topics=[549], playlist=FOREX,
        title="Cross Pairs and Currency Strength",
        titles=["Forex Cross Pairs Explained: EUR/JPY, EUR/GBP, GBP/JPY and Currency Strength",
                "How Cross Rates Are Calculated, and How to Read Currency Strength (Forex Lesson 15)",
                "Cross Pairs and Currency Strength: The Math, the Pip Values and the Hidden Double Bets"],
        thumb=("CROSS PAIRS", "& CURRENCY", "STRENGTH"), thumb_tag="FOREX LESSON 15",
        thumb_setup="trendline", panel_tag="FOREX\nlesson 15",
        level="Forex Trading - lesson 15", seo_setup=None,
        extra_tags=["forex cross pairs", "cross currency pairs explained", "currency strength meter",
                    "how to calculate cross rates", "eur jpy explained", "eur gbp pip value",
                    "currency strength forex", "forex correlation exposure", "advanced forex lesson"],
        hashtags=["#forex", "#forextrading", "#crosspairs", "#learnforex"],
        summary=("Lesson 15 of the Forex Trading: Beginner to Advanced series of the ShinobiMaster Trading Academy. "
                 "Learn what cross pairs are, how a cross rate is built from two dollar pairs, how pip values work "
                 "when neither currency is your account currency, how traders read currency strength, and how two "
                 "dollar trades can secretly be one cross bet. All prices are illustrative, not today's rates. "
                 "Education only, not financial advice."),
        objectives=["What a cross pair is, and why crosses exist",
                    "How a cross rate is built from two dollar pairs",
                    "Pip values on crosses, in your account currency",
                    "Reading currency strength, and its limits",
                    "Hidden double bets and stacked exposure",
                    "Common mistakes, a routine and a quiz"],
        facts_checked=FACTS,
        sources=[S_BIS, S_PIP, S_LOTS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_EURJPY, noise=0.010,
                 marks=[_ROOM],
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="This chart has no US dollar in it at all. It's euro against Japanese yen, and it's "
                              "climbing in clean steps."),
                     dict(upto=22, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Why does a pair like this trend so smoothly some weeks, and chop sideways in others? "
                              "Part of the answer is currency strength."),
                     dict(upto=29, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to the advanced part of the forex series. Today: cross pairs, how their prices "
                              "are built, and how to read which currencies are strong or weak."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what a cross pair is, and why these pairs exist at all.",
                     show="What a cross pair is"),
                dict(say="Then the maths: how a cross rate is built from two dollar pairs, with example numbers.",
                     show="Building a cross rate from two dollar pairs"),
                dict(say="Next, pip values on crosses, when neither currency is your account currency.",
                     show="Pip values on crosses"),
                dict(say="Then currency strength: how traders read it, and why it always looks backwards.",
                     show="Reading currency strength, and its limits"),
                dict(say="And finally, the hidden double bets, the common mistakes, a routine, and a quiz.",
                     show="Hidden double bets, mistakes and a quiz"),
            ]),
            dict(id="what", chapter="What a cross pair is", kind="cards", fixed=True, heading="What a cross pair is", segs=[
                dict(say="A cross pair, or simply a cross, is a currency pair that doesn't include the US dollar.",
                     show="CROSS: a pair without the US dollar"),
                dict(say="Euro against British pound, euro against yen, pound against yen. These are some of the "
                         "best known crosses.", show="EUR/GBP, EUR/JPY, GBP/JPY"),
                dict(say="Back in lesson A-101 we sorted pairs into majors, minors and exotics. Most crosses between "
                         "the big currencies are what traders call minors.",
                     show="Crosses of big currencies are often called minors"),
                dict(say="You'll also hear the word yen crosses, for any pair against the yen, and euro crosses, for "
                         "any pair against the euro.", show="Yen crosses, euro crosses"),
                dict(say="The base and quote rules from lesson A-97 still apply. In euro yen, one euro is priced in "
                         "yen.", show="Same rules: base first, priced in the quote"),
            ]),
            dict(id="why", chapter="Why USD is in the middle", kind="cards", fixed=True,
                 heading="Why the dollar sits in the middle", segs=[
                     dict(say="Here's a real fact worth knowing. In the 2025 survey by the Bank for International "
                              "Settlements, the US dollar was on one side of eighty nine point two percent of all "
                              "currency trades.", show="USD: on one side of 89.2% of trades (BIS 2025)"),
                     dict(say="The same survey says the ten most traded pairs all include the dollar. Crosses are "
                              "traded less than the big dollar pairs.", show="The top 10 pairs all include USD (BIS)"),
                     dict(say="One way to picture it: you can swap euros for yen directly, or go the long way round, "
                              "euros to dollars, then dollars to yen.", show="EUR -> JPY, or EUR -> USD -> JPY"),
                     dict(say="So a cross price is closely tied to the two dollar pairs behind it. If it drifted away "
                              "from them, traders would quickly buy one and sell the other, and close the gap.",
                          show="A cross stays in line with its two dollar pairs"),
                     dict(say="For you, that means a cross has two engines. Every move comes from one currency, the "
                              "other, or both.", show="Two engines: base and quote"),
                 ]),
            dict(id="math", chapter="Building a cross rate", kind="compare", fixed=True,
                 heading="Building a cross rate (example)",
                 cols=["Cross", "From", "Maths", "Result"],
                 rows=[["EUR/JPY", "EUR/USD 1.1000, USD/JPY 150.00", "1.1000 x 150.00", "165.00"],
                       ["GBP/JPY", "GBP/USD 1.2500, USD/JPY 150.00", "1.2500 x 150.00", "187.50"],
                       ["EUR/GBP", "EUR/USD 1.1000, GBP/USD 1.2500", "1.1000 / 1.2500", "0.8800"]],
                 segs=[
                     dict(rows=0, say="Let's build three crosses from dollar pairs. These are illustrative prices, not "
                                      "today's rates."),
                     dict(rows=1, say="Euro dollar at one point one zero, and dollar yen at one hundred fifty. One euro "
                                      "buys one point one dollars, and each dollar buys one hundred fifty yen. Multiply "
                                      "them: one euro buys one hundred sixty five yen."),
                     dict(rows=2, say="Pound yen works the same way. One point two five times one hundred fifty is one "
                                      "hundred eighty seven point five."),
                     dict(rows=3, say="Euro pound is different, because the dollar is the quote in both pairs. So you "
                                      "divide: one point one zero divided by one point two five is zero point eight "
                                      "eight."),
                     dict(rows=3, say="The rule of thumb: if the dollar sits on opposite sides of the two pairs, "
                                      "multiply. If it sits on the same side, divide. Your platform does this for you, "
                                      "but knowing it shows you where a move comes from."),
                 ]),
            dict(id="pipvalue", chapter="Pip values on crosses", kind="compare", fixed=True,
                 heading="Pip value, 100,000 units (illustrative)",
                 cols=["Pair", "Pip value in quote", "In US dollars"],
                 rows=[["EUR/USD", "10 USD", "$10.00"],
                       ["EUR/JPY", "1,000 JPY", "$6.67 (at USD/JPY 150.00)"],
                       ["EUR/GBP", "10 GBP", "$12.50 (at GBP/USD 1.2500)"]],
                 segs=[
                     dict(rows=0, say="In lesson A-98 you learned that a pip's value is the number of units times the "
                                      "pip size, in the quote currency. Crosses need one more step."),
                     dict(rows=1, say="For euro dollar, one standard lot of one hundred thousand units makes ten "
                                      "dollars a pip. The quote is already dollars, so that's the end of it."),
                     dict(rows=2, say="Euro yen is quoted in yen, and a yen pip is zero point zero one. One hundred "
                                      "thousand times zero point zero one is one thousand yen. Divide by dollar yen at "
                                      "one hundred fifty, and that's about six dollars sixty seven a pip."),
                     dict(rows=3, say="Euro pound is quoted in pounds. One hundred thousand times zero point zero zero "
                                      "zero one is ten pounds. Times pound dollar at one point two five is twelve "
                                      "dollars fifty a pip."),
                     dict(rows=3, say="So the same twenty pip stop costs a different amount on each pair. And because "
                                      "the conversion rate moves, these pip values drift too. Check your platform's "
                                      "position calculator before every trade."),
                 ]),
            dict(id="strength", chapter="What currency strength is", kind="cards",
                 heading="What currency strength is", segs=[
                     dict(say="Every price you see is a comparison. A pair can rise because the base currency is "
                              "strong, or because the quote currency is weak.", show="A pair is always a comparison"),
                     dict(say="Currency strength tries to split those two apart. It asks: how is each single currency "
                              "doing against all the others?", show="Strength: one currency against all the others"),
                     dict(say="A simple way is to look at each currency's change against several partners over the "
                              "same period, then rank them from strongest to weakest.",
                          show="Rank each currency's change over one period"),
                     dict(say="Strength meters on websites and platforms do this automatically. Each one uses its own "
                              "pairs, periods and formulas, so two meters can disagree.",
                          show="Strength meters: each uses its own formula"),
                     dict(say="And every meter looks backwards. It tells you what already happened, not what will "
                              "happen next.", show="It measures the past, not the future"),
                 ]),
            dict(id="example", chapter="A strength example", kind="cards", fixed=True,
                 heading="Strength, by hand (example)", segs=[
                     dict(say="Let's do one by hand, with illustrative numbers. Over one day, euro dollar rises from "
                              "one point one zero zero zero to one point one zero five five. That's up half a percent.",
                          show="EUR/USD 1.1000 -> 1.1055 (+0.5%)"),
                     dict(say="On the same day, pound dollar falls from one point two five zero zero to one point two "
                              "four seven five. That's down zero point two percent.",
                          show="GBP/USD 1.2500 -> 1.2475 (-0.2%)"),
                     dict(say="So against the dollar, the euro was strong, and the pound was weak. The dollar sits in "
                              "the middle.", show="Strongest: EUR. Middle: USD. Weakest: GBP"),
                     dict(say="Now the cross. Euro pound moves from zero point eight eight zero zero to about zero "
                              "point eight eight six two. That's sixty two pips, about zero point seven percent.",
                          show="EUR/GBP 0.8800 -> 0.8862 (+62 pips)"),
                     dict(say="The cross of the strongest and the weakest currency moved the most. That's the whole "
                              "idea behind strength trading: pair strong against weak.",
                          show="Strong vs weak = the biggest move, that day"),
                 ]),
            dict(id="engines", chapter="Which engine moved?", kind="compare", fixed=True,
                 heading="EUR/JPY rises: which engine moved?",
                 cols=["EUR/USD", "USD/JPY", "What it tells you"],
                 rows=[["Up", "Flat", "Euro strength is driving it"],
                       ["Flat", "Up", "Yen weakness is driving it"],
                       ["Up", "Up", "Both engines push the same way"],
                       ["Down", "Up a lot", "Yen weakness beats a weak euro"]],
                 segs=[
                     dict(rows=0, say="Here's a habit worth building. When a cross moves, open the two dollar pairs "
                                      "behind it, and ask which engine moved."),
                     dict(rows=1, say="Say euro yen is rising. If euro dollar is up and dollar yen is flat, the euro is "
                                      "doing the work."),
                     dict(rows=2, say="If euro dollar is flat and dollar yen is up, the yen is weakening. The euro is "
                                      "just along for the ride."),
                     dict(rows=3, say="If both are up, both engines push the same way. That's the strong against weak "
                                      "case from a moment ago."),
                     dict(rows=4, say="And if euro dollar is down but dollar yen is up a lot, the yen is weakening even "
                                      "faster than the euro. The cross still rises."),
                     dict(rows=4, say="Why does it matter? Because news hits one currency at a time. If you know which "
                                      "engine moved, you know which country's news, and which central bank, to watch."),
                 ]),
            dict(id="trend", chapter="Strength on a chart", kind="pattern", path=_EURJPY, noise=0.010,
                 heading="EUR/JPY, A STRONG-WEAK TREND (EXAMPLE)",
                 marks=[{"kind": "point", "at": 7, "where": "low", "label": "PULLBACK", "phase": 2},
                        {"kind": "point", "at": 14, "where": "low", "label": "PULLBACK", "phase": 2},
                        {"kind": "point", "at": 21, "where": "low", "label": "PULLBACK", "phase": 2}, _ROOM],
                 segs=[
                     dict(upto=12, phase=1,
                          say="Here's an illustrative euro yen chart. Imagine the euro is among the strongest currencies "
                              "this week, and the yen is among the weakest."),
                     dict(upto=22, phase=2,
                          say="When both engines push the same way, a cross can trend in steps. Price rises, pulls back "
                              "a little, and rises again."),
                     dict(upto=29, phase=2,
                          say="The pullbacks are where many trend traders look for their entries, with the price action "
                              "tools from lesson A-108."),
                     dict(upto=29, phase=2,
                          say="But strength can flip at any time. A central bank surprise or a risk-off day, which we'll "
                              "cover in lesson A-113, can turn the strongest currency into the weakest in hours."),
                 ]),
            dict(id="double", chapter="Hidden double bets", kind="cards", fixed=True,
                 heading="Hidden double bets (example numbers)", segs=[
                     dict(say="Here's a mistake that catches many traders. Say you buy ten thousand euro dollar, and "
                              "you sell ten thousand pound dollar.", show="Long 10,000 EUR/USD + short 10,000 GBP/USD"),
                     dict(say="Two dollar trades, right? Not really. The dollar parts mostly cancel out. What's left is "
                              "a bet that the euro beats the pound.", show="The dollar mostly cancels: it's EUR vs GBP"),
                     dict(say="With the moves from our example, the first trade makes fifty five dollars and the second "
                              "makes twenty five. Eighty dollars, before costs, from one idea.",
                          show="+$55 + $25 = +$80 from ONE idea"),
                     dict(say="And on a bad day, both lose together. You haven't spread your risk. You've doubled "
                              "your bet on one cross.", show="On a bad day, both lose together"),
                     dict(say="The same happens if you buy euro dollar, buy pound dollar and sell dollar yen. That's "
                              "three trades, but really one big bet against the dollar.",
                          show="Three USD trades can be one big USD bet"),
                 ]),
            dict(id="costs", chapter="Costs on crosses", kind="cards", fixed=True, heading="Costs on crosses", segs=[
                dict(say="Crosses are traded less than the big dollar pairs, so check what they cost you before you "
                         "trade them.", show="Less traded: check the costs first"),
                dict(say="Look at your broker's spread on each cross at the hours you trade. Compare it with the "
                         "spread on euro dollar. We covered spreads in lesson A-05.",
                     show="Compare spreads at YOUR trading hours"),
                dict(say="Swaps matter too. A cross carries the interest gap between two non-dollar currencies. "
                         "Lesson A-104 showed how rollover works. Check your broker's swap table.",
                     show="Check the swap on each cross"),
                dict(say="And spreads widen around news for both currencies. A yen cross reacts to Japanese news and "
                         "to news from the other country.", show="Two currencies = two sets of news"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes traders make most often with crosses and strength.", show=None),
                dict(say="Using the same lot size on every pair. The pip value differs, so the same stop in pips "
                         "risks different dollars.", show="Same lots, different pip values"),
                dict(say="Treating a strength meter as a signal. It's a description of the recent past, and it can "
                         "change quickly.", show="A meter is a description, not a signal"),
                dict(say="Stacking trades that share one currency, and thinking the risk is spread out.",
                     show="Stacking trades on one currency"),
                dict(say="Ignoring the wider spreads and swaps on some crosses, especially at quiet hours.",
                     show="Ignoring spreads and swaps"),
                dict(say="And forgetting that a cross has two sets of news, two central banks and two sessions.",
                     show="Forgetting a cross has two sets of news"),
            ]),
            dict(id="routine", chapter="A cross-pair routine", kind="flow", heading="A cross-pair routine",
                 nodes=[("Strength", "Rank the currencies"), ("Pick pair", "Strong vs weak"),
                        ("Chart", "Clean levels?"), ("Exposure", "Shared currencies?"), ("Size", "Pip value first")],
                 segs=[
                     dict(upto=0, say="Here's a routine to practise on a demo account. First, rank the currencies over "
                                      "your chosen period. Use one method and stick with it."),
                     dict(upto=1, say="Second, look at the pair of a strong currency against a weak one. That's only a "
                                      "starting idea, not a reason to trade."),
                     dict(upto=2, say="Third, check the chart itself. Is there a clean trend or clear levels? If the "
                                      "chart is messy, skip it."),
                     dict(upto=3, say="Fourth, list your open trades by currency, not by pair. If the same currency "
                                      "shows up three times, you have one big bet."),
                     dict(upto=4, say="Fifth, work out the pip value in your account currency, then size the trade from "
                                      "your risk rule. This is education, not financial advice."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which of these is a cross pair?",
                          options=["EUR/GBP", "USD/JPY", "GBP/USD"], answer=0, tag="CROSS PAIRS"),
                     dict(text="EUR/USD 1.1000, USD/JPY 150.00 (illustrative). What is EUR/JPY?",
                          options=["136.36", "165.00", "151.10"], answer=1, tag="DO THE MATH"),
                     dict(text="Long EUR/USD and short GBP/USD, same size. What is it mostly a bet on?",
                          options=["The yen", "The US dollar", "Euro against pound"], answer=2, tag="HIDDEN BETS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which of these is a cross pair? A, euro pound. B, dollar yen. "
                             "Or C, pound dollar.",
                          "The answer is A, euro pound.",
                          "A cross is a pair without the US dollar. Dollar yen and pound dollar both include the dollar.") +
                       _q(1, "Question two. With illustrative prices, euro dollar is one point one zero, and dollar yen "
                             "is one hundred fifty. What is euro yen? A, one hundred thirty six point three six. B, one "
                             "hundred sixty five. Or C, one hundred fifty one point one.",
                          "The answer is B, one hundred sixty five.",
                          "The dollar is on opposite sides of the two pairs, so you multiply. One point one times one "
                          "hundred fifty is one hundred sixty five.") +
                       _q(2, "Question three. You buy euro dollar and sell pound dollar, at the same size. What is that "
                             "mostly a bet on? A, the yen. B, the US dollar. Or C, the euro against the pound.",
                          "The answer is C, the euro against the pound.",
                          "The dollar parts mostly cancel out. What's left behaves like one euro pound trade, so the "
                          "risk isn't spread out at all.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="A cross pair is a pair without the US dollar, like euro pound or euro yen.",
                     show="Cross = a pair without the US dollar"),
                dict(say="A cross rate comes from two dollar pairs. Multiply or divide, depending on where the dollar "
                         "sits.", show="Cross rate = two dollar pairs combined"),
                dict(say="Pip values on crosses need a conversion into your account currency, and they drift.",
                     show="Convert pip values to your currency"),
                dict(say="Currency strength ranks single currencies, but it only describes the past.",
                     show="Strength describes the past"),
                dict(say="Count your exposure by currency, not by pair, so a double bet doesn't surprise you.",
                     show="Count exposure by currency, not by pair"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next in the forex series: Session Breakouts: Asian Range and the London Open. We'll trade "
                         "the quiet hours and the busy ones, with a full plan.",
                     show="Next: Session Breakouts: Asian Range and London"),
                dict(say="It's in the Forex Trading: Beginner to Advanced playlist, along with every earlier lesson.",
                     show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-111  (topic 550)
    "a111_session_breakouts_asian_london": dict(
        code="A-111", track="A", topics=[550], playlist=FOREX,
        title="Session Breakouts: Asian Range and the London Open",
        titles=["Asian Range Breakout at the London Open: A Forex Session Breakout Plan, Step by Step",
                "London Open Breakout Strategy Explained: Asian Range, Entry, Stop and Pips (Forex Lesson 16)",
                "Forex Session Breakouts, Honestly: The Asian Range, Fakeouts and Daylight Saving Traps"],
        thumb=("ASIAN RANGE", "LONDON OPEN", "BREAKOUT"), thumb_tag="FOREX LESSON 16",
        thumb_setup="orb", panel_tag="FOREX\nlesson 16",
        level="Forex Trading - lesson 16", seo_setup="orb",
        extra_tags=["asian range breakout", "london open breakout", "london breakout strategy",
                    "forex session breakout", "asian session range", "forex breakout strategy",
                    "london session forex", "forex daylight saving time", "session breakout pips"],
        hashtags=["#forex", "#londonbreakout", "#forextrading", "#learnforex"],
        summary=("Lesson 16 of the Forex Trading: Beginner to Advanced series of the ShinobiMaster Trading Academy. "
                 "Learn how traders mark the Asian session range, why the London open can break it, and how to "
                 "plan a session breakout with an entry, a stop and a target in pips. Includes position sizing with "
                 "example numbers, a failed breakout, range filters, the daylight saving trap and a practice routine. "
                 "Session times are approximate, and all prices are illustrative. Education only, not financial "
                 "advice."),
        objectives=["The sessions in New York time, and the Asian range",
                    "Why the London open can break the range",
                    "A full breakout plan in pips, with a retest",
                    "Sizing the trade from a pip stop",
                    "Fakeouts, range filters and the daylight saving trap",
                    "Mistakes, a test routine and a quiz"],
        facts_checked=FACTS,
        sources=[S_HOURS, S_BEST, S_BIS, S_PIP, S_LOTS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_ASIA_WIN, noise=0.010,
                 marks=[_ROOM],
                 segs=[
                     dict(upto=17, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="For hours, this market barely moves. Price drifts up and down inside a narrow band, "
                              "while most of Europe and America are asleep."),
                     dict(upto=21, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Then London wakes up, and price pushes out of the band."),
                     dict(upto=32, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Today we turn that daily rhythm into a plan you can test: the Asian range and the "
                              "London open breakout, with the entry, the stop, the size, and the honest failures."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, a quick recap of the sessions in New York time, and what the Asian range is.",
                     show="The sessions and the Asian range"),
                dict(say="Then why the London open is often when that range breaks.",
                     show="Why the London open matters"),
                dict(say="Next, a full breakout plan in pips, with a retest entry, and how to size it.",
                     show="A full plan in pips, and the size"),
                dict(say="Then the failures: fakeouts, ranges that are too wide or too narrow, and the daylight "
                         "saving trap.", show="Fakeouts, filters and the clock trap"),
                dict(say="And finally, the common mistakes, a routine to test it, and a quiz.",
                     show="Mistakes, a test routine and a quiz"),
            ]),
            dict(id="sessions", chapter="The sessions recap", kind="compare", fixed=True,
                 heading="Sessions in ET (approximate)",
                 cols=["Session", "US winter (EST)", "US summer (EDT)"],
                 rows=[["Tokyo", "7 pm - 4 am", "8 pm - 5 am"],
                       ["London", "3 am - 12 pm", "3 am - 12 pm"],
                       ["New York", "8 am - 5 pm", "8 am - 5 pm"],
                       ["London-NY overlap", "about 8 am - 12 pm", "about 8 am - 12 pm"]],
                 segs=[
                     dict(rows=0, say="We covered sessions in lesson A-102, so here's only the short version. These "
                                      "times are approximate, in New York time, and they shift with daylight saving. "
                                      "Always use your platform's clock."),
                     dict(rows=1, say="Tokyo runs roughly from seven in the evening to four in the morning in the US "
                                      "winter, and an hour later in the summer, because Japan doesn't change its "
                                      "clocks."),
                     dict(rows=2, say="London runs from about three in the morning to noon, New York time, for most of "
                                      "the year."),
                     dict(rows=3, say="New York runs from about eight in the morning to five in the afternoon."),
                     dict(rows=4, say="And London and New York overlap from about eight until noon, usually the most "
                                      "active stretch of the day."),
                 ]),
            dict(id="range", chapter="What the Asian range is", kind="cards", fixed=True,
                 heading="What the Asian range is", segs=[
                     dict(say="The Asian range is simply the highest and the lowest price during the Asian hours.",
                          show="ASIAN RANGE: the high and low of the Asian hours"),
                     dict(say="You choose the window, and you keep it the same every day. For example, from the Tokyo "
                              "open until just before London, about seven pm to three am New York time in the US "
                              "winter.", show="Pick ONE window and keep it fixed"),
                     dict(say="On many pairs, especially euro and pound pairs, those hours are often quieter. The "
                              "countries behind those currencies are mostly asleep.",
                          show="EUR and GBP pairs are often quieter then"),
                     dict(say="Yen and Australian dollar pairs can be busier in those hours, because their home "
                              "markets are open. So this idea fits some pairs better than others.",
                          show="JPY and AUD pairs can be busier"),
                     dict(say="At the end of the window, you mark the high and the low on your chart. Those two lines "
                              "are your levels for the London open.", show="Mark the high and the low"),
                 ]),
            dict(id="london", chapter="Why the London open", kind="cards", fixed=True,
                 heading="Why the London open matters", segs=[
                     dict(say="The UK is the biggest currency trading centre in the world. The 2025 survey by the Bank "
                              "for International Settlements put it at about thirty eight percent of trading.",
                          show="UK: about 38% of FX trading (BIS 2025)"),
                     dict(say="So when London opens, a lot of new orders arrive at once. Banks, funds and companies "
                              "start their day.", show="London opens: many new orders arrive"),
                     dict(say="Those orders can push price out of a quiet overnight range. That's the idea behind the "
                              "London breakout.", show="New orders can break a quiet range"),
                     dict(say="But more activity doesn't tell you the direction. The first push can be real, or it can "
                              "be a fake that reverses within the hour.", show="More activity, but no direction promised"),
                     dict(say="Later in the morning, New York joins in, and the London and New York overlap begins. That "
                              "second wave of orders can extend the London move, or reverse it.",
                          show="New York joins later: it can extend or reverse"),
                 ]),
            dict(id="setup", chapter="The breakout plan", kind="pattern", path=_ASIA_WIN, noise=0.010, fixed=True,
                 heading="ASIAN RANGE, LONDON BREAKOUT (EXAMPLE)", marks=_asia_marks(),
                 segs=[
                     dict(upto=17, phase=1,
                          say="Here's a full plan on an illustrative euro dollar chart. Overnight, the range runs from one "
                              "point zero nine five zero to one point zero nine eight zero. That's thirty pips."),
                     dict(upto=21, phase=2,
                          say="London opens, and a candle closes above the range high. We don't chase that candle."),
                     dict(upto=24, phase=3,
                          say="Price dips back toward the old range high, and holds. That's the retest. The entry is "
                              "one point zero nine eight five, as price turns back up."),
                     dict(upto=24, phase=3,
                          say="The stop goes at the middle of the range, one point zero nine six five. That's twenty pips "
                              "of risk. The target is two R, forty pips, at one point one zero two five."),
                     dict(upto=32, phase=3,
                          say="In this example, price runs up to the target. That's one good outcome. Next, we'll see "
                              "the other kind."),
                 ]),
            dict(id="rules", chapter="The rules in order", kind="flow", heading="The rules in order",
                 nodes=[("Mark", "Asian high and low"), ("Wait", "London open"), ("Close", "Body outside range"),
                        ("Retest", "Level holds"), ("Plan", "Stop, size, target")],
                 segs=[
                     dict(upto=0, say="Here are the rules in order. First, at the end of your fixed window, mark the "
                                      "Asian high and low."),
                     dict(upto=1, say="Second, wait for London. No trades inside the range before it opens."),
                     dict(upto=2, say="Third, wait for a candle body to close outside the range. A wick poking through "
                                      "doesn't count."),
                     dict(upto=3, say="Fourth, wait for the retest. Price comes back to the broken level, and it holds. "
                                      "Lesson A-108 covered the breakout and retest on forex charts."),
                     dict(upto=4, say="Fifth, before you click anything: the stop, the size, and the target. If one rule "
                                      "is missing, there's no trade."),
                 ]),
            dict(id="size", chapter="Sizing from the stop", kind="cards", fixed=True,
                 heading="Sizing from the stop (example numbers)", segs=[
                     dict(say="Now the size, with example numbers. The account is ten thousand dollars, and the rule is "
                              "to risk one percent, so one hundred dollars.", show="Account $10,000 · risk 1% = $100"),
                     dict(say="Entry one point zero nine eight five, stop one point zero nine six five. That's twenty "
                              "pips.", show="Entry 1.0985, stop 1.0965 = 20 pips"),
                     dict(say="On euro dollar, one mini lot of ten thousand units is worth one dollar a pip. We covered "
                              "lots in lesson A-99.", show="EUR/USD mini lot (10,000 units) = $1 a pip"),
                     dict(say="So one hundred dollars, divided by twenty pips times one dollar, is five mini lots. That's "
                              "fifty thousand units, or five dollars a pip.", show="$100 ÷ (20 × $1) = 5 mini lots"),
                     dict(say="If the target is hit, forty pips at five dollars is two hundred dollars, before costs. If "
                              "the stop is hit, about one hundred dollars, plus spread and slippage.",
                          show="Target: +$200 · stop: −$100 (before costs)"),
                     dict(say="Notice the order. The chart decides the stop in pips. Your rule decides the dollars. The "
                              "size comes last.", show="Stop in pips -> dollars at risk -> size"),
                 ]),
            dict(id="fakeout", chapter="When it fails", kind="pattern", path=_ASIA_FAIL, noise=0.010, fixed=True,
                 heading="A FAILED LONDON BREAKOUT (EXAMPLE)",
                 marks=_asia_marks(target=False) + [_arrow(27, "low", "STOPPED OUT", -6.0, 0.10, "stop", 4)],
                 segs=[
                     dict(upto=21, phase=2,
                          say="Now the same range on another illustrative day. London opens, and price breaks above the "
                              "range high again."),
                     dict(upto=24, phase=3,
                          say="It dips, holds, and turns up a little. Same entry, one point zero nine eight five. Same stop, "
                              "one point zero nine six five."),
                     dict(upto=30, phase=4,
                          say="Then the selling arrives. Price falls back into the range, and through the stop. The "
                              "planned loss is twenty pips, one hundred dollars at our size, plus any slippage."),
                     dict(upto=30, phase=4,
                          say="This is a fakeout, sometimes called a stop run. Early London often pushes one way, takes out "
                              "the orders sitting just beyond the range, and then turns. It's common, so plan for it."),
                 ]),
            dict(id="filters", chapter="Range filters", kind="compare", heading="Not every range is tradable",
                 cols=["Range", "What it can mean", "What some traders do"],
                 rows=[["Very narrow", "A coiled market, or no interest", "Expect fakeouts, wait for the retest"],
                       ["Normal for this pair", "A typical quiet night", "Trade the plan as written"],
                       ["Very wide", "The move may already be done", "Skip, or the stop is too big"]],
                 segs=[
                     dict(rows=0, say="Not every Asian range is worth trading. Compare tonight's range with the last few "
                                      "weeks on the same pair."),
                     dict(rows=1, say="A very narrow range can mean the market is coiled, or that nobody is interested. "
                                      "Breakouts from it are often fake, so the retest matters even more."),
                     dict(rows=2, say="A range that's normal for this pair is the case the plan was built for."),
                     dict(rows=3, say="A very wide range can mean the big move already happened overnight. A stop in the "
                                      "middle would be huge, so many traders skip that day."),
                     dict(rows=3, say="Write your own filter as a rule, for example a range between two sizes you choose "
                                      "from your own testing. Don't decide it fresh each morning."),
                 ]),
            dict(id="stops", chapter="Where the stop goes", kind="compare", heading="Three stop choices",
                 cols=["Stop at", "Good", "Bad"],
                 rows=[["The other side of the range", "Room for noise", "Big stop, small size"],
                       ["The middle of the range", "A balance of room and size", "Some noise can still hit it"],
                       ["Just beyond the retest wick", "Small stop, bigger size", "Hit more often"]],
                 segs=[
                     dict(rows=0, say="Where does the stop go? There are three common choices. None of them is the right "
                                      "one. Each is a trade-off."),
                     dict(rows=1, say="The far side of the range gives price the most room, but the stop is big, so your "
                                      "size is small."),
                     dict(rows=2, say="The middle of the range, which we used, is a balance between room and size."),
                     dict(rows=3, say="Just beyond the retest wick is the tightest. You can trade bigger for the same "
                                      "dollars, but normal noise will stop you out more often."),
                     dict(rows=3, say="Pick one, test it on many past sessions, and keep it the same. Changing the stop "
                                      "rule from trade to trade makes your results meaningless."),
                 ]),
            dict(id="clock", chapter="The daylight saving trap", kind="cards", fixed=True,
                 heading="The daylight saving trap", segs=[
                     dict(say="Here's a trap that catches session traders every year. The US, the UK and Australia "
                              "change their clocks on different dates.", show="Countries change clocks on different dates"),
                     dict(say="In 2026, the US moved on March eighth and November first, and the UK on March twenty "
                              "ninth and October twenty fifth.", show="2026: US Mar 8 / Nov 1, UK Mar 29 / Oct 25"),
                     dict(say="In those gap weeks, London opens about one hour later in New York time, around four am "
                              "instead of three.", show="Gap weeks: London opens about 4 am ET"),
                     dict(say="So if your Asian window is fixed in New York time, it can end at the wrong moment. Set "
                              "the window by the London open itself, and check your platform's clock.",
                          show="Anchor the window to the London open"),
                 ]),
            dict(id="news", chapter="News and quiet days", kind="cards", heading="News and quiet days", segs=[
                dict(say="A session plan assumes a normal day. Some days aren't normal.", show=None),
                dict(say="Check the economic calendar before London opens. A big release can blow through the range in "
                         "one candle. Lesson A-106 covered news days.", show="Check the calendar before London"),
                dict(say="Bank holidays in the UK or Europe can mean a thin London open, with smaller and messier "
                         "moves.", show="Holidays: a thin, messy open"),
                dict(say="And the days around big central bank decisions can be quiet until the news, then very fast.",
                     show="Central bank days: quiet, then fast"),
                dict(say="Many traders simply mark those days in their plan as no-trade days.",
                     show="Write down your no-trade days"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the session breakout mistakes beginners make most often.", show=None),
                dict(say="Buying the very first candle out of the range, before it even closes.",
                     show="Chasing the first candle"),
                dict(say="Changing the Asian window every day, so the levels mean nothing.",
                     show="A different window every day"),
                dict(say="Trading every range, even the very wide ones.", show="Trading every range"),
                dict(say="Forgetting the daylight saving weeks, and the news calendar.",
                     show="Forgetting the clock and the calendar"),
                dict(say="And moving the stop further away once the trade goes against you.",
                     show="Moving the stop after entry"),
            ]),
            dict(id="test", chapter="How to test it", kind="cards", heading="How to test it", segs=[
                dict(say="Before you trade this with real money, test it. Here's a simple way.", show=None),
                dict(say="Use chart replay on one pair. Mark the range every day with the same window.",
                     show="Replay one pair, same window every day"),
                dict(say="Write down every session: the range size, whether it broke, whether it retested, and the "
                         "result in R.", show="Log every session, in R"),
                dict(say="Include the days with no trade. They tell you how often the setup really appears.",
                     show="Log the no-trade days too"),
                dict(say="Collect many sessions across different months before you judge it. A few good weeks prove "
                         "nothing.", show="Many sessions, many months"),
                dict(say="Then move to a demo account, with real spreads, before any real money. This is education, "
                         "not financial advice.", show="Then a demo, with real spreads"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="What is the Asian range?",
                          options=["The high and low of the Asian hours", "The first London candle",
                                   "Yesterday's full range"], answer=0, tag="THE RANGE"),
                     dict(text="Range high 1.0980, range low 1.0950. How many pips is the range?",
                          options=["3", "30", "300"], answer=1, tag="COUNT THE PIPS"),
                     dict(text="Risk $100, stop 20 pips, $1 a pip per mini lot. How many mini lots?",
                          options=["20", "2", "5"], answer=2, tag="DO THE MATH"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. What is the Asian range? A, the high and low of the Asian hours. "
                             "B, the first London candle. Or C, yesterday's full range.",
                          "The answer is A, the high and low of the Asian hours.",
                          "You pick a fixed window, and mark the highest and lowest price inside it.") +
                       _q(1, "Question two. The range high is one point zero nine eight zero, and the low is one point "
                             "zero nine five zero. How many pips is the range? A, three. B, thirty. Or C, three hundred.",
                          "The answer is B, thirty pips.",
                          "On euro dollar, one pip is zero point zero zero zero one. The gap is zero point zero zero "
                          "three zero, which is thirty pips.") +
                       _q(2, "Question three. You risk one hundred dollars, the stop is twenty pips, and one mini lot is "
                             "worth one dollar a pip. How many mini lots? A, twenty. B, two. Or C, five.",
                          "The answer is C, five mini lots.",
                          "Twenty pips at one dollar is twenty dollars per mini lot. One hundred divided by twenty is "
                          "five.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="The Asian range is the high and low of a fixed overnight window.",
                     show="Asian range: a fixed window's high and low"),
                dict(say="The London open brings many new orders, which can break that range, either way.",
                     show="London can break it, either way"),
                dict(say="Wait for a close outside the range and a retest, then plan the stop, size and target.",
                     show="Close, retest, then stop, size, target"),
                dict(say="Fakeouts are common, so filter the ranges and keep the stop rule fixed.",
                     show="Expect fakeouts. Filter. Stay consistent."),
                dict(say="Watch the daylight saving weeks and the news calendar, and test it before real money.",
                     show="Mind the clock and the calendar. Test first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next in the forex series: Forex Futures vs Spot: 6E, M6E and More. Same currencies, a very "
                         "different kind of contract.", show="Next: Forex Futures vs Spot: 6E, M6E and More"),
                dict(say="It's in the Forex Trading: Beginner to Advanced playlist.",
                     show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-112  (topic 551)
    "a112_forex_futures_vs_spot": dict(
        code="A-112", track="A", topics=[551], playlist=FOREX,
        title="Forex Futures vs Spot: 6E, M6E and More",
        titles=["Forex Futures vs Spot Forex: 6E, M6E, 6J and 6B Explained (Tick Values and Contract Sizes)",
                "Euro FX Futures (6E) and Micro EUR/USD (M6E) vs Spot EUR/USD: What's Different? (Forex Lesson 17)",
                "Currency Futures Explained: CME Specs, Inverse Yen Quotes, Expiry and Rolling"],
        thumb=("FOREX", "FUTURES", "VS SPOT"), thumb_tag="FOREX LESSON 17",
        thumb_setup="impulse", panel_tag="FOREX\nlesson 17",
        level="Forex Trading - lesson 17", seo_setup=None,
        extra_tags=["forex futures vs spot", "6e futures explained", "m6e micro euro futures",
                    "euro fx futures tick value", "6j yen futures", "currency futures explained",
                    "cme fx futures", "micro fx futures", "spot forex vs futures"],
        hashtags=["#forex", "#futures", "#currencyfutures", "#learnforex"],
        summary=("Lesson 17 of the Forex Trading: Beginner to Advanced series of the ShinobiMaster Trading Academy. "
                 "Compare spot forex with CME currency futures: the Euro FX (6E), Micro EUR/USD (M6E), yen, pound "
                 "and micro contracts, their sizes and tick values, why yen futures are quoted upside down, contract "
                 "months, expiry and rolling, trading hours, and how the costs differ. Specs were checked on "
                 "Dec 6, 2026 and can change, so always check CME Group. Futures carry high risk. Not financial "
                 "advice."),
        objectives=["Spot forex and currency futures, side by side",
                    "The CME specs: 6E, M6E, 6J, MJY, 6B, M6B",
                    "Ticks, pips and dollars on each contract",
                    "Why yen futures are quoted upside down",
                    "Contract months, expiry, rolling and hours",
                    "Costs, risks, mistakes and a quiz"],
        facts_checked=FACTS,
        sources=[S_CME261, S_CME292, S_CMEOV, S_CMEADV, S_HOURS, S_PIP],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="impulse", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Two traders both buy the euro against the dollar. One uses a forex broker. The other "
                              "uses an exchange in Chicago."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="The chart looks almost the same. But the contract size, the costs, the hours and even "
                              "the way the price is written can be different."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Today: forex futures versus spot forex. Six E, M six E, the yen and pound contracts, "
                              "and how to choose between them."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, spot forex and currency futures side by side.",
                     show="Spot and futures, side by side"),
                dict(say="Then the contract specs from CME Group, and what one tick is worth on each.",
                     show="The CME specs and tick values"),
                dict(say="Next, why yen futures look upside down compared with dollar yen.",
                     show="Why yen futures look upside down"),
                dict(say="Then contract months, expiry, rolling and trading hours.",
                     show="Months, expiry, rolling and hours"),
                dict(say="And finally, costs, risks, the common mistakes, and a quiz.",
                     show="Costs, risks, mistakes and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start: risk", segs=[
                dict(say="One honest warning first. This is education, not financial advice.",
                     show="Education, not financial advice"),
                dict(say="Futures and spot forex both use leverage. A small deposit controls a large amount of "
                         "currency, so normal moves can mean big gains and big losses.",
                     show="Both use leverage: small deposit, big exposure"),
                dict(say="With futures, you can lose more than the money in your account.",
                     show="Futures losses can exceed your account"),
                dict(say="Contract details can change. Everything in this lesson was checked at the time of recording. "
                         "Always check CME Group's contract page for the current specs.",
                     show="Specs can change: check CME Group"),
            ]),
            dict(id="sidebyside", chapter="Spot vs futures", kind="compare", heading="Spot forex vs currency futures",
                 cols=["", "Spot forex (retail)", "Currency futures"],
                 rows=[["Where", "With a forex dealer (over the counter)", "On an exchange (CME Group)"],
                       ["Size", "Flexible, down to micro lots", "Fixed contracts (standard or micro)"],
                       ["Quoted as", "Market style, e.g. USD/JPY", "USD per one foreign unit"],
                       ["Overnight", "A swap at rollover", "No swap: rate gap is in the price"],
                       ["Ends", "Rolls every day until you close", "Expires on a set date"],
                       ["Volume data", "Your dealer's own feed", "Exchange volume, one central market"]],
                 segs=[
                     dict(rows=0, say="Here are the two side by side."),
                     dict(rows=1, say="Spot forex, for retail traders, is traded with a forex dealer, over the counter. "
                                      "Futures are traded on an exchange, here CME Group, and cleared centrally."),
                     dict(rows=2, say="Spot sizes are flexible. You can trade small amounts. Futures come in fixed "
                                      "contracts, a standard size and a micro size."),
                     dict(rows=3, say="Spot is quoted the way the market quotes the pair. Futures are quoted as US "
                                      "dollars per one unit of the foreign currency. We'll see why that matters for "
                                      "the yen."),
                     dict(rows=4, say="Spot positions pay or earn a swap every night, as we saw in lesson A-104. A future "
                                      "has no nightly swap. The interest-rate gap is built into its price instead."),
                     dict(rows=5, say="A spot position rolls until you close it. A future expires on a set date."),
                     dict(rows=6, say="And futures show exchange volume from one central market. Spot volume is only "
                                      "what your own dealer sees."),
                 ]),
            dict(id="specs", chapter="The CME specs", kind="compare", fixed=True,
                 heading="CME FX futures (checked Dec 6, 2026)",
                 cols=["Symbol", "Contract size", "Minimum tick", "Tick value"],
                 rows=[["6E Euro FX", "125,000 EUR", "0.00005", "$6.25"],
                       ["M6E Micro EUR/USD", "12,500 EUR", "0.0001", "$1.25"],
                       ["6J Japanese yen", "12,500,000 JPY", "0.0000005", "$6.25"],
                       ["MJY Micro JPY/USD", "1,250,000 JPY", "0.000001", "$1.25"],
                       ["6B British pound", "62,500 GBP", "0.0001", "$6.25"],
                       ["M6B Micro GBP/USD", "6,250 GBP", "0.0001", "$0.625"]],
                 segs=[
                     dict(rows=0, say="Here are six CME currency futures, from CME's rulebook at the time of "
                                      "recording. Always check CME's contract page for the current specs."),
                     dict(rows=1, say="Six E, the Euro FX future, is one hundred twenty five thousand euros. Its smallest "
                                      "move on Globex, CME's electronic platform, is zero point zero zero zero zero five, "
                                      "worth six dollars twenty five."),
                     dict(rows=2, say="M six E, the micro, is one tenth of that, twelve thousand five hundred euros. It "
                                      "moves in full pips, worth one dollar twenty five each."),
                     dict(rows=3, say="Six J, the yen future, is twelve and a half million yen, with a tick worth six "
                                      "dollars twenty five."),
                     dict(rows=4, say="M J Y, the micro yen, is one point two five million yen, and one tick is worth one "
                                      "dollar twenty five."),
                     dict(rows=5, say="Six B, the British pound, is sixty two thousand five hundred pounds. One tick of "
                                      "zero point zero zero zero one is worth six dollars twenty five."),
                     dict(rows=6, say="And M six B, the micro pound, is six thousand two hundred fifty pounds, about "
                                      "sixty two and a half cents a tick. Micros are one tenth of the standard size."),
                 ]),
            dict(id="ticks", chapter="Ticks, pips and dollars", kind="cards", fixed=True,
                 heading="Ticks, pips and dollars", segs=[
                     dict(say="Let's check the six E numbers. Contract size times tick size gives the tick value.",
                          show="Tick value = contract size × tick size"),
                     dict(say="One hundred twenty five thousand times zero point zero zero zero zero five is six "
                              "dollars twenty five. That tick is half a pip.",
                          show="6E: 125,000 × 0.00005 = $6.25 (half a pip)"),
                     dict(say="So one full pip, zero point zero zero zero one, is worth twelve dollars fifty on six E.",
                          show="6E: 1 pip (0.0001) = $12.50"),
                     dict(say="On M six E, twelve thousand five hundred times zero point zero zero zero one is one dollar "
                              "twenty five a pip.", show="M6E: 12,500 × 0.0001 = $1.25 a pip"),
                     dict(say="Compare that with spot. A spot mini lot of ten thousand euros is one dollar a pip, and a "
                              "standard lot of one hundred thousand is ten dollars. The futures sizes are a bit bigger.",
                          show="Spot: mini $1 a pip, standard $10 a pip"),
                     dict(say="The pound works the same way. Sixty two thousand five hundred times zero point zero zero "
                              "zero one is six dollars twenty five a pip on six B, and the micro is one tenth of that.",
                          show="6B: 62,500 × 0.0001 = $6.25 a pip"),
                 ]),
            dict(id="yen", chapter="Why 6J looks upside down", kind="cards", fixed=True,
                 heading="Why 6J looks upside down", segs=[
                     dict(say="In the spot market, the yen pair is quoted as dollar yen: how many yen one dollar buys. "
                              "Say one hundred fifty, as an illustrative price.", show="Spot USD/JPY: 150.00 (example)"),
                     dict(say="CME quotes currency futures as US dollars per one foreign unit. So the yen future is "
                              "dollars per one yen.", show="6J: US dollars per ONE yen"),
                     dict(say="One divided by one hundred fifty is about zero point zero zero six six seven. That's why "
                              "the yen future looks like a tiny number.", show="1 ÷ 150 = about 0.0066667"),
                     dict(say="And it moves the opposite way. If dollar yen rises, the yen is weaker, so six J falls.",
                          show="USD/JPY up = 6J down"),
                     dict(say="So buying six J is a bet that the yen gets stronger, like selling dollar yen in spot. "
                              "Mix this up, and you're on the wrong side of your own idea.",
                          show="Long 6J ≈ short USD/JPY"),
                 ]),
            dict(id="move", chapter="One move, two contracts", kind="pattern", path=_SIXE, noise=0.008, fixed=True,
                 heading="ONE 6E MOVE (EXAMPLE)",
                 marks=[_hl(_f(1.1000), "LONG 1.1000", "entry", 1, x0=14),
                        _hl(_f(1.1020), "EXIT 1.1020", "target", 2, x0=14),
                        {"kind": "measure", "x": 31, "y0": _f(1.1000), "y1": _f(1.1020), "label": "20 PIPS",
                         "phase": 2}, _ROOM],
                 segs=[
                     dict(upto=15, phase=1,
                          say="Here's an illustrative six E chart. A trader buys one contract at one point one zero zero "
                              "zero."),
                     dict(upto=30, phase=2,
                          say="Later, price reaches one point one zero two zero, and the trader sells. That's twenty pips, "
                              "or forty ticks."),
                     dict(upto=30, phase=2,
                          say="On one six E contract, twenty pips at twelve dollars fifty is two hundred fifty dollars, "
                              "before fees."),
                     dict(upto=30, phase=2,
                          say="On one M six E, twenty pips at one dollar twenty five is twenty five dollars. And if price "
                              "had fallen fifteen pips instead, the losses would be one hundred eighty seven fifty and "
                              "eighteen seventy five."),
                 ]),
            dict(id="notional", chapter="How big is one contract?", kind="compare", fixed=True,
                 heading="Contract value at 1.1000 (example)",
                 cols=["Position", "Euros", "Value in USD", "Per pip"],
                 rows=[["Spot micro lot", "1,000", "$1,100", "$0.10"],
                       ["Spot mini lot", "10,000", "$11,000", "$1.00"],
                       ["M6E (1 contract)", "12,500", "$13,750", "$1.25"],
                       ["6E (1 contract)", "125,000", "$137,500", "$12.50"]],
                 segs=[
                     dict(rows=0, say="How big is one contract? At an illustrative price of one point one zero zero zero, "
                                      "here's the value of each position in dollars."),
                     dict(rows=1, say="A spot micro lot is one thousand euros, about one thousand one hundred dollars, and "
                                      "ten cents a pip."),
                     dict(rows=2, say="A spot mini lot is ten thousand euros, eleven thousand dollars, one dollar a pip."),
                     dict(rows=3, say="One M six E is twelve thousand five hundred euros, thirteen thousand seven hundred "
                                      "fifty dollars."),
                     dict(rows=4, say="And one six E is one hundred twenty five thousand euros, one hundred thirty seven "
                                      "thousand five hundred dollars of currency."),
                     dict(rows=4, say="That's why the micro matters. With futures you can't buy half a contract, so the "
                                      "smallest step decides how finely you can size your risk."),
                 ]),
            dict(id="months", chapter="Contract months", kind="cards", fixed=True,
                 heading="Contract months and expiry", segs=[
                     dict(say="Every future has a contract month. For six E, six J and six B, the main contracts are "
                              "quarterly: March, June, September and December.", show="Main months: Mar, Jun, Sep, Dec"),
                     dict(say="CME also lists monthly contracts for these. For the micros, check CME's page for which "
                              "months are listed.", show="Monthly ones too. Micros: check CME"),
                     dict(say="Trading in a contract ends two business days before the third Wednesday of its month. "
                              "We'll call that the last trading day.",
                          show="Last trade: 2 business days before the 3rd Wed"),
                     dict(say="Six E and M six E are physically delivered. That means real currency changes hands at the "
                              "end. Traders who don't want that close or roll first.",
                          show="Physically delivered: close or roll first"),
                     dict(say="Your broker may also close positions for you before then. Check their rules early.",
                          show="Check your broker's expiry rules"),
                 ]),
            dict(id="roll", chapter="Rolling a position", kind="flow", heading="Rolling a position",
                 nodes=[("Calendar", "Know the dates"), ("Compare", "Next month's price"), ("Close", "The old month"),
                        ("Open", "The next month"), ("Log", "Costs and size")],
                 segs=[
                     dict(upto=0, say="Rolling means moving your position from the expiring month to the next one. First, "
                                      "know the dates well in advance."),
                     dict(upto=1, say="Second, look at the next month's price. It's usually a little different from the "
                                      "current one, because of the interest-rate gap."),
                     dict(upto=2, say="Third, close the old contract."),
                     dict(upto=3, say="Fourth, open the same size in the next contract. Some platforms can do both steps "
                                      "as one order."),
                     dict(upto=4, say="Fifth, write it down, with the fees, and check that your size still fits your risk "
                                      "rule."),
                 ]),
            dict(id="hours", chapter="Trading hours", kind="cards", fixed=True,
                 heading="Trading hours (New York time)", segs=[
                     dict(say="On CME Globex, currency futures trade from Sunday six pm to Friday five pm, New York time, "
                              "with a daily break from five to six pm.",
                          show="CME: Sun 6 pm - Fri 5 pm ET, break 5-6 pm"),
                     dict(say="Retail spot forex runs from about Sunday five pm to Friday five pm New York time, with a "
                              "short daily break around five pm.", show="Spot: about Sun 5 pm - Fri 5 pm ET"),
                     dict(say="So they're very close, but not identical. Futures open about an hour later on Sunday.",
                          show="Close, but not identical"),
                     dict(say="The futures break, from five to six pm New York time, sits right where the spot market "
                              "does its daily rollover. Spreads in both can be wider around that hour.",
                          show="Around 5 pm ET: breaks, rollover, wider spreads"),
                     dict(say="Holidays change both. Check CME's holiday calendar, and your broker's hours page.",
                          show="Holidays: check CME and your broker"),
                 ]),
            dict(id="costs", chapter="Costs and margin", kind="cards", heading="Costs and margin", segs=[
                dict(say="What do the two cost? With spot, you mostly pay the spread, sometimes a commission, and the "
                         "nightly swap.", show="Spot: spread, maybe commission, swap"),
                dict(say="With futures, you pay exchange and broker fees per contract, plus the bid ask spread. There's "
                         "no swap, but the rate gap is built into the price, and rolling costs fees.",
                     show="Futures: fees per contract, spread, roll"),
                dict(say="Margin works differently too. The exchange sets a minimum per contract, and your broker can "
                         "ask for more. It changes over time, so we never quote a number.",
                     show="Futures margin: set per contract, it changes"),
                dict(say="Compare the real all-in cost for your own trade size, on your own platform. That's the only "
                         "comparison that counts.", show="Compare the all-in cost for YOUR size"),
                dict(say="And tax rules differ by country and by product. Ask a tax professional.",
                     show="Taxes differ: ask a tax professional"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes traders make most often when they move from spot to futures.", show=None),
                dict(say="Trading the full six E when the micro would fit the risk rule.",
                     show="Using 6E when M6E fits the risk"),
                dict(say="Forgetting that six J is upside down, and buying when they meant to sell the yen.",
                     show="Forgetting 6J is upside down"),
                dict(say="Missing the last trading day, or holding into delivery by accident.",
                     show="Missing expiry or delivery dates"),
                dict(say="Comparing a futures tick with a spot pip. The six E tick is only half a pip.",
                     show="Mixing up ticks and pips"),
                dict(say="And using old specs from a video or a forum. Always check CME's own page.",
                     show="Using old specs: check CME"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="What is one tick worth on M6E, the Micro EUR/USD future?",
                          options=["$6.25", "$1.25", "$12.50"], answer=1, tag="TICK VALUE"),
                     dict(text="6E rises 20 pips (0.0020). What is that on one contract?",
                          options=["$250", "$25", "$125"], answer=0, tag="DO THE MATH"),
                     dict(text="Why is the 6J yen future quoted like 0.0066?",
                          options=["It's a percentage", "It's US dollars per one yen", "It's the margin rate"],
                          answer=1, tag="UPSIDE DOWN"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. What is one tick worth on M six E, the micro euro dollar future? "
                             "A, six dollars twenty five. B, one dollar twenty five. Or C, twelve dollars fifty.",
                          "The answer is B, one dollar twenty five.",
                          "M six E is twelve thousand five hundred euros, and its tick is one pip. Twelve thousand five "
                          "hundred times zero point zero zero zero one is one dollar twenty five.") +
                       _q(1, "Question two. Six E rises twenty pips. What is that on one contract, before fees? A, two "
                             "hundred fifty dollars. B, twenty five dollars. Or C, one hundred twenty five dollars.",
                          "The answer is A, two hundred fifty dollars.",
                          "One pip on six E is twelve dollars fifty. Twenty pips times twelve fifty is two hundred fifty.") +
                       _q(2, "Question three. Why is the six J yen future quoted like zero point zero zero six six? A, "
                             "it's a percentage. B, it's US dollars per one yen. Or C, it's the margin rate.",
                          "The answer is B, US dollars per one yen.",
                          "CME quotes dollars per one foreign unit. That's the inverse of dollar yen, so the number is "
                          "tiny, and it moves the opposite way.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="Spot forex is traded with a dealer. Currency futures trade on an exchange, in fixed sizes.",
                     show="Spot: a dealer. Futures: an exchange, fixed sizes"),
                dict(say="Six E is one hundred twenty five thousand euros, twelve fifty a pip. M six E is one tenth.",
                     show="6E: $12.50 a pip. M6E: $1.25 a pip"),
                dict(say="Futures are quoted in dollars per foreign unit, so six J moves opposite to dollar yen.",
                     show="6J moves opposite to USD/JPY"),
                dict(say="Futures expire. Know the last trading day, and close or roll in time.",
                     show="Know the dates: close or roll in time"),
                dict(say="Compare the all-in costs for your size, and check CME for current specs.",
                     show="Compare all-in costs. Check CME."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next in the forex series: Intermarket Forex: Yields, Commodities, Risk-On and Risk-Off. How "
                         "other markets push currencies around.",
                     show="Next: Intermarket Forex: Yields, Commodities"),
                dict(say="It's in the Forex Trading: Beginner to Advanced playlist. The Futures Trading playlist goes "
                         "deeper into contracts and margin.", show="Forex playlist + the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-113  (topic 552)
    "a113_intermarket_forex": dict(
        code="A-113", track="A", topics=[552], playlist=FOREX,
        title="Intermarket Forex: Yields, Commodities, Risk-On/Off",
        titles=["Intermarket Analysis for Forex: Bond Yields, Oil, Commodities and Risk-On / Risk-Off",
                "What Moves AUD, CAD, JPY and CHF? Commodity Currencies and Safe Havens (Forex Lesson 18)",
                "Risk-On vs Risk-Off in Forex, Honestly: Tendencies, Not Rules (Intermarket Lesson)"],
        thumb=("INTERMARKET", "FOREX", "RISK ON / OFF"), thumb_tag="FOREX LESSON 18",
        thumb_setup="impulse", panel_tag="FOREX\nlesson 18",
        level="Forex Trading - lesson 18", seo_setup=None,
        extra_tags=["intermarket analysis forex", "risk on risk off forex", "commodity currencies",
                    "safe haven currencies", "bond yields and currencies", "aud and commodity prices",
                    "cad and oil correlation", "yen safe haven", "forex fundamentals"],
        hashtags=["#forex", "#intermarket", "#forextrading", "#learnforex"],
        summary=("Lesson 18 of the Forex Trading: Beginner to Advanced series of the ShinobiMaster Trading Academy. "
                 "Learn how other markets can push currencies around: interest-rate expectations and bond yields, "
                 "commodity currencies like the Australian and Canadian dollars, and the risk-on, risk-off mood "
                 "that has often lifted the yen and the Swiss franc. Every link here is a tendency, not a rule: "
                 "correlations change and can break, as the dollar showed in April 2025. Charts are illustrative. "
                 "Education only, not financial advice."),
        objectives=["What intermarket analysis is",
                    "Yields and interest-rate gaps",
                    "Commodity currencies: AUD and CAD",
                    "Risk-on, risk-off and safe havens",
                    "When the links break, and why",
                    "A context routine, mistakes and a quiz"],
        facts_checked=FACTS,
        sources=[S_RBA, S_BOC, S_SCOTIA, S_IMF, S_BISQR,
                 ("ICE - US Dollar Index brochure", "https://www.ice.com/publicdocs/ICE_USDX_Brochure.pdf")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_RISKOFF, noise=0.010,
                 marks=[_ROOM],
                 segs=[
                     dict(upto=16, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Nothing on this chart warned you. The pair drifted sideways for hours, inside a calm "
                              "range."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Then it fell hard. The cause wasn't on this chart at all. It was in other markets: stocks "
                              "falling, and traders running for safety."),
                     dict(upto=28, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Today: intermarket forex. How yields, commodities and the market's mood can move "
                              "currencies, and why every one of those links can break."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what intermarket analysis means.", show="What intermarket analysis is"),
                dict(say="Then yields and interest-rate gaps, the link from lesson A-105.",
                     show="Yields and interest-rate gaps"),
                dict(say="Next, the commodity currencies: the Australian and Canadian dollars.",
                     show="Commodity currencies: AUD and CAD"),
                dict(say="Then risk-on, risk-off, and the so-called safe haven currencies.",
                     show="Risk-on, risk-off and safe havens"),
                dict(say="And finally, when the links break, a routine, the common mistakes, and a quiz.",
                     show="When links break, a routine and a quiz"),
            ]),
            dict(id="what", chapter="What intermarket means", kind="cards", heading="What intermarket means", segs=[
                dict(say="Intermarket analysis means looking at other markets to understand a currency. Bonds, "
                         "commodities and stocks.", show="Look at other markets: bonds, commodities, stocks"),
                dict(say="The idea is simple. Money moves between markets, and currencies sit in the middle of those "
                         "moves.", show="Money moves between markets"),
                dict(say="It won't give you an entry. It gives you context: why a pair might be trending, or why it "
                         "suddenly moved.", show="It gives context, not entries"),
                dict(say="For example, if traders sell stocks in a panic and buy safer assets, the currencies they buy "
                         "and sell along the way can move sharply, even with no news about those countries at all.",
                     show="A stock panic can move currencies with no news"),
                dict(say="And here's the rule for this whole lesson. These are tendencies, not rules. Correlations "
                         "change, and they can break, especially in shocks.",
                     show="Tendencies, not rules. Correlations change."),
            ]),
            dict(id="yields", chapter="Yields and rate gaps", kind="cards", fixed=True, heading="Yields and rate gaps", segs=[
                dict(say="In lesson A-105 we saw that central banks set short-term interest rates, and that markets "
                         "trade what they expect those banks to do next.", show="Markets trade expected rates"),
                dict(say="Government bond yields are one place you can see those expectations. A yield is the "
                         "interest a bond pays, as a percentage of its price.", show="YIELD: a bond's interest, in %"),
                dict(say="Traders often compare the yields of two countries. That difference is called the yield gap, "
                         "or the rate differential.", show="Yield gap = one country's yield minus another's"),
                dict(say="When one country's yields rise compared with another's, its currency has often found "
                         "support. Higher expected returns can attract money.",
                     show="A widening gap has often supported a currency"),
                dict(say="It's the same force behind the carry trade from lesson A-92. And it can reverse fast when "
                         "expectations change.", show="The carry idea, and it can reverse fast"),
                dict(say="One more twist. Yields can rise for different reasons. Rising because growth looks strong is "
                         "different from rising because investors are worried. The currency can react differently.",
                     show="Why yields rise matters too"),
            ]),
            dict(id="chain", chapter="From news to currency", kind="flow", heading="From news to currency",
                 nodes=[("News", "Data or a speech"), ("Rate view", "Expectations shift"), ("Yields", "Bonds reprice"),
                        ("Gap", "Differential moves"), ("Currency", "Pair may follow")],
                 segs=[
                     dict(upto=0, say="Here's the chain traders watch. It starts with news: a data release, or a speech "
                                      "by a central banker."),
                     dict(upto=1, say="The news changes what traders expect the central bank to do next."),
                     dict(upto=2, say="Bond prices change, so yields move, often within minutes."),
                     dict(upto=3, say="The yield gap between the two countries widens or narrows."),
                     dict(upto=4, say="And the currency pair may follow. May, not must. Other forces, like risk mood or "
                                      "big flows, can push the other way."),
                 ]),
            dict(id="aud", chapter="AUD and commodities", kind="cards", fixed=True,
                 heading="AUD: a commodity currency", segs=[
                     dict(say="The Australian dollar is often called a commodity currency. Australia exports a lot of "
                              "raw materials.", show="AUD: a commodity currency"),
                     dict(say="The Reserve Bank of Australia says the Australian dollar has had a close long-run link "
                              "with Australia's terms of trade, which means the prices of what it exports compared with "
                              "what it imports.", show="RBA: a long-run link with the terms of trade"),
                     dict(say="Those exports include iron ore, natural gas and farm goods. Commodity demand matters, "
                              "including from big buyers such as China.",
                          show="Iron ore, natural gas, farm goods"),
                     dict(say="Day to day, the Aussie dollar also tends to move with risk sentiment, the market's mood. "
                              "We'll get to that in a moment.", show="Day to day: it also tracks risk mood"),
                     dict(say="So the Aussie dollar has two pulls: commodity prices over the long run, and the market's "
                              "mood day to day. Sometimes they agree, and sometimes they fight.",
                          show="Two pulls: commodities and mood"),
                 ]),
            dict(id="cad", chapter="CAD and oil", kind="cards", fixed=True, heading="CAD and oil: a link that changed",
                 segs=[
                     dict(say="The Canadian dollar is often linked with oil, because Canada is a big oil producer.",
                          show="CAD: often linked with oil"),
                     dict(say="Bank of Canada staff found that the Canadian dollar's sensitivity to oil rose during the "
                              "commodity boom of two thousand seven to two thousand fourteen.",
                          show="BoC staff: oil sensitivity rose in 2007-2014"),
                     dict(say="But in April 2026, Scotiabank economists wrote that the link between the Canadian dollar "
                              "and oil has weakened materially over the past decade.",
                          show="Scotiabank (2026): the link has weakened"),
                     dict(say="That's a perfect example of this lesson's rule. A link that looked reliable for years "
                              "can fade. Check it on recent data before you lean on it.",
                          show="Links fade: check recent data"),
                     dict(say="And remember that a pair has two sides. Canadian dollar moves against the US dollar also "
                              "depend on US news, US rates and the US dollar's own mood.",
                          show="USD/CAD: the US side matters too"),
                 ]),
            dict(id="riskmood", chapter="Risk-on and risk-off", kind="cards", heading="Risk-on and risk-off", segs=[
                dict(say="Risk-on means traders feel confident. They buy stocks and higher-yielding currencies.",
                     show="RISK-ON: confidence, buying riskier assets"),
                dict(say="Risk-off means fear. Traders sell risky assets, and look for places that feel safer.",
                     show="RISK-OFF: fear, looking for safety"),
                dict(say="You can often see the mood in stock indexes. A sharp fall in stocks is a common sign of a "
                         "risk-off day.", show="Stock indexes show the mood"),
                dict(say="Currencies that tend to rise when fear rises are called safe havens.",
                     show="SAFE HAVEN: tends to rise when fear rises"),
                dict(say="Why would a currency rise when fear rises? Researchers have offered several explanations, and "
                         "they still debate them. For a trader, the useful point is simpler: it's a tendency you can check.",
                     show="Why? Still debated. Treat it as a tendency"),
                dict(say="On a risk-on day, the picture often flips. Commodity and higher-yielding currencies tend to "
                         "firm up, while safe havens tend to soften.",
                     show="Risk-on: often the reverse"),
            ]),
            dict(id="havens", chapter="Safe havens", kind="compare", fixed=True,
                 heading="In risk-off episodes (tendencies)",
                 cols=["Currency", "Tended to", "But"],
                 rows=[["JPY (yen)", "Rise (IMF research)", "Not every time"],
                       ["CHF (Swiss franc)", "Rise (IMF research)", "Not every time"],
                       ["USD (US dollar)", "Rise in many past episodes", "Fell in the April 2025 sell-off (BIS)"],
                       ["AUD (Aussie dollar)", "Track the risk mood", "Commodities pull too"]],
                 segs=[
                     dict(rows=0, say="Here's what research has found about risk-off episodes. Remember, these are "
                                      "tendencies."),
                     dict(rows=1, say="An IMF working paper found that the Japanese yen tended to rise in risk-off "
                                      "episodes."),
                     dict(rows=2, say="The same research found the Swiss franc tended to do the same."),
                     dict(rows=3, say="The US dollar also tended to rise in many past episodes. But in April 2025, the "
                                      "Bank for International Settlements noted, the dollar fell during the stock "
                                      "sell-off, breaking its usual pattern."),
                     dict(rows=4, say="And the Australian dollar tends to track the risk mood day to day, while "
                                      "commodity prices pull on it too."),
                     dict(rows=4, say="So if you hold a yen or franc position, the stock market's mood matters to you, "
                                      "even if you never trade stocks."),
                 ]),
            dict(id="riskoffchart", chapter="A risk-off day", kind="pattern", path=_RISKOFF, noise=0.010,
                 heading="AUD/JPY ON A RISK-OFF DAY (EXAMPLE)",
                 marks=[{"kind": "zone", "y0": _a(100.4), "y1": _a(101.3), "x0": 0, "x1": 15, "label": "CALM RANGE",
                         "color": "level", "phase": 1},
                        _arrow(19, "low", "STOCKS SLIDE", 4.0, -0.10, "stop", 2), _ROOM],
                 segs=[
                     dict(upto=16, phase=1,
                          say="Here's an illustrative Aussie dollar against yen chart. Some traders watch it as a rough "
                              "gauge of risk mood, because it pairs a risk-sensitive currency with a safe haven."),
                     dict(upto=22, phase=2,
                          say="Imagine stock markets slide on bad news. Traders sell the Aussie and buy the yen, so this "
                              "pair falls on both engines."),
                     dict(upto=28, phase=2,
                          say="The range breaks, and the fall keeps going. On a day like this, anyone who bought "
                              "inside the range needed a stop that was already in place."),
                     dict(upto=28, phase=2,
                          say="But don't read this as a rule. On another day, the same stock fall could barely move "
                              "this pair."),
                 ]),
            dict(id="break", chapter="When the links break", kind="cards", heading="When the links break", segs=[
                dict(say="Why do these links break? Here are the usual reasons.", show=None),
                dict(say="The cause of the shock matters. If the fear starts in one country, that country's currency "
                         "may fall, even if it's usually a safe haven.", show="Where the shock starts matters"),
                dict(say="Central banks can step in. A rate move or a policy change can overpower the usual pattern.",
                     show="Central banks can overpower it"),
                dict(say="Economies change. A country can export less of a commodity, or more of something else.",
                     show="Economies change over time"),
                dict(say="And crowded trades unwind. When everyone holds the same position, the exit can move prices "
                         "the wrong way for everyone.", show="Crowded trades unwind"),
                dict(say="That's why the April 2025 dollar move matters. Even a pattern seen in many past episodes "
                         "didn't hold that time.", show="Even long patterns can fail"),
            ]),
            dict(id="checkit", chapter="Check a link yourself", kind="cards", heading="Check a link yourself",
                 segs=[
                     dict(say="Never take a correlation on trust, including from this lesson. Here's how to check one "
                              "yourself.", show=None),
                     dict(say="Put the two charts side by side, for example the Canadian dollar and oil, on the same "
                              "timeframe.", show="Two charts, same timeframe"),
                     dict(say="Look at the last few months, not the last few years. You want to know how the link "
                              "behaves now.", show="Recent months, not old years"),
                     dict(say="Many charting platforms have a correlation indicator. It shows how closely two markets "
                              "have moved together, on a scale from minus one to plus one.",
                          show="Correlation: from −1 to +1"),
                     dict(say="Watch how it changes over time. A link that swings from strong to weak to strong again "
                              "is a weak foundation for a trade idea.", show="Does it stay steady, or swing?"),
                     dict(say="And write down what you found, with the date. Next month, check it again.",
                          show="Write it down, with the date"),
                 ]),
            dict(id="dashboard", chapter="A simple dashboard", kind="compare", heading="A simple intermarket dashboard",
                 cols=["Watch", "Why", "Mostly for"],
                 rows=[["Two-year yield gaps", "Rate expectations", "Any major pair"],
                       ["Stock indexes", "Risk mood", "JPY, CHF, AUD crosses"],
                       ["Oil prices", "Commodity link (weaker now)", "CAD"],
                       ["Metals and farm prices", "Terms of trade", "AUD"],
                       ["US Dollar Index (DXY)", "The dollar in one number", "USD pairs (mostly EUR)"]],
                 segs=[
                     dict(rows=0, say="Here's a simple dashboard some traders keep next to their charts. It's for "
                                      "context, not signals."),
                     dict(rows=1, say="Short-term bond yield gaps, like the two-year yields of two countries, for rate "
                                      "expectations."),
                     dict(rows=2, say="Stock indexes, for the risk mood. That matters most for the yen, the franc and "
                                      "Aussie crosses."),
                     dict(rows=3, say="Oil, for the Canadian dollar, keeping in mind that link has weakened."),
                     dict(rows=4, say="Metals and farm prices, for the Australian dollar."),
                     dict(rows=5, say="And the US Dollar Index. Remember from lesson A-107 that the euro is fifty seven "
                                      "point six percent of it, so it's mostly a mirror of euro dollar."),
                     dict(rows=5, say="Keep the dashboard short. Five things you check in two minutes are more useful than "
                                      "twenty screens you never really read."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the intermarket mistakes traders make most often.", show=None),
                dict(say="Treating a correlation as a rule, and trading it like a signal.",
                     show="Treating a correlation as a rule"),
                dict(say="Using an old link without checking it on recent data.", show="Using an old link unchecked"),
                dict(say="Watching so many markets that you can't make a decision.", show="Watching too many markets"),
                dict(say="Forgetting that a pair has two currencies, and two sets of drivers.",
                     show="Forgetting the other currency"),
                dict(say="And letting a story about the economy override your stop. The stop still decides the loss.",
                     show="Letting a story override your stop"),
            ]),
            dict(id="routine", chapter="A context routine", kind="cards", heading="A context routine", segs=[
                dict(say="Here's a short routine to try before each session, on a demo account first.", show=None),
                dict(say="One. Is the mood risk-on or risk-off today? Look at the stock indexes.",
                     show="1. Risk-on or risk-off?"),
                dict(say="Two. Have yield gaps moved for the pairs you trade?", show="2. Have yield gaps moved?"),
                dict(say="Three. For commodity currencies, check the relevant commodity, and how closely it has "
                         "tracked the currency lately.", show="3. Commodities, and how close the link is"),
                dict(say="Four. Write one sentence of context in your journal. Then trade your normal setup, with "
                         "your normal risk.", show="4. One sentence of context, normal risk"),
                dict(say="Five. If the context and your chart disagree, for example a buy setup on the Aussie dollar on a "
                         "sharp risk-off morning, you can skip the trade, or keep it small. Write down which one you chose.",
                     show="5. Context against the chart? Skip or go small"),
                dict(say="This is education, not financial advice. Context helps you understand a move. It never "
                         "replaces your plan.", show="Context helps. It never replaces the plan."),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which currencies tended to rise in risk-off episodes (IMF research)?",
                          options=["JPY and CHF", "AUD and CAD", "CAD and NOK"], answer=0, tag="SAFE HAVENS"),
                     dict(text="The RBA links the Australian dollar's long run with what?",
                          options=["Oil only", "Commodity prices and the terms of trade", "The Swiss franc"],
                          answer=1, tag="THE AUD"),
                     dict(text="What is true about currency correlations?",
                          options=["They never change", "They work every day", "They are tendencies that change"],
                          answer=2, tag="THE RULE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which currencies tended to rise in risk-off episodes, according "
                             "to IMF research? A, the yen and the Swiss franc. B, the Australian and Canadian dollars. "
                             "Or C, the Canadian dollar and the Norwegian krone.",
                          "The answer is A, the yen and the Swiss franc.",
                          "They're often called safe havens. But it's a tendency, not a promise.") +
                       _q(1, "Question two. The Reserve Bank of Australia links the Australian dollar's long run with "
                             "what? A, oil only. B, commodity prices and the terms of trade. Or C, the Swiss franc.",
                          "The answer is B, commodity prices and the terms of trade.",
                          "Australia exports iron ore, natural gas and farm goods, so the prices of those exports matter.") +
                       _q(2, "Question three. What is true about currency correlations? A, they never change. B, they "
                             "work every day. Or C, they are tendencies that change.",
                          "The answer is C, they are tendencies that change.",
                          "The Canadian dollar and oil, and the dollar in April 2025, are both reminders. Links can fade "
                          "or break.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="Intermarket analysis uses bonds, commodities and stocks as context for currencies.",
                     show="Other markets give context"),
                dict(say="Changing yield gaps have often supported or weakened a currency.",
                     show="Yield gaps: a common driver"),
                dict(say="The Aussie dollar has a long-run link with commodity prices. The Canadian dollar's oil link "
                         "has weakened.", show="AUD: commodities. CAD: oil, weaker now"),
                dict(say="The yen and the franc tended to rise in risk-off episodes. The dollar didn't in April 2025.",
                     show="JPY, CHF: risk-off tendency"),
                dict(say="Tendencies, not rules. Your stop and your plan still come first.",
                     show="Tendencies, not rules. Plan first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next in the forex series: Building and Testing a Forex Trading Plan. We'll put everything "
                         "together, and test it properly.", show="Next: Building and Testing a Forex Trading Plan"),
                dict(say="It's in the Forex Trading: Beginner to Advanced playlist.",
                     show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-114  (topic 553)
    "a114_forex_trading_plan": dict(
        code="A-114", track="A", topics=[553], playlist=FOREX,
        title="Building and Testing a Forex Trading Plan",
        titles=["How to Build a Forex Trading Plan, and Test It Properly (Pairs, Sessions, Risk, Rules)",
                "Forex Trading Plan Step by Step: Pip-Based Risk, Backtesting and Expectancy (Forex Lesson 19)",
                "Write and Test Your Own Forex Plan: Backtest, Demo, Small Live, Review"],
        thumb=("YOUR FOREX", "TRADING PLAN", "BUILD + TEST"), thumb_tag="FOREX LESSON 19",
        thumb_setup="breakout_retest", panel_tag="FOREX\nlesson 19",
        level="Forex Trading - lesson 19", seo_setup=None,
        extra_tags=["forex trading plan", "how to make a trading plan", "backtesting forex strategy",
                    "forex position sizing pips", "trading expectancy", "forward testing demo account",
                    "forex risk management plan", "trading plan template", "advanced forex lesson"],
        hashtags=["#forex", "#tradingplan", "#backtesting", "#learnforex"],
        summary=("Lesson 19 of the Forex Trading: Beginner to Advanced series of the ShinobiMaster Trading Academy. "
                 "Build a written forex trading plan: the pairs and sessions you trade, testable setup rules, "
                 "pip-based position sizing, loss limits and a news rule. Then test it the honest way, from backtest "
                 "to demo to small live size, with expectancy, costs and drawdowns worked out in example numbers. "
                 "Education only, not financial advice."),
        objectives=["Why a written plan matters",
                    "The six parts of a forex plan",
                    "Testable setup rules",
                    "Pip-based sizing, worked step by step",
                    "Testing: backtest, demo, small live",
                    "Expectancy, costs, drawdowns and a quiz"],
        facts_checked=FACTS,
        sources=[S_CFTC, S_PIP, S_LOTS, S_BLS, S_HOURS],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Two traders see this same chart. One acts on a feeling. The other opens a page of written "
                              "rules, and checks them one by one."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Over one trade, you can't tell them apart. Over a hundred trades, you usually can."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Today we put the whole forex series together. We'll build a written trading plan, and "
                              "then test it the honest way, before any real money."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, why a written plan matters, and the six parts every forex plan needs.",
                     show="Why a plan matters, and its six parts"),
                dict(say="Then how to write setup rules you can actually test.", show="Testable setup rules"),
                dict(say="Next, pip-based position sizing, worked step by step.", show="Pip-based sizing, step by step"),
                dict(say="Then the testing ladder: backtest, demo, small live size.",
                     show="Testing: backtest, demo, small live"),
                dict(say="And finally expectancy, costs, drawdowns, and a quiz.", show="Expectancy, costs and a quiz"),
            ]),
            dict(id="why", chapter="Why a written plan", kind="cards", fixed=True, heading="Why a written plan",
                 segs=[
                     dict(say="Let's start with an honest fact. The CFTC, the US regulator, says about two out of three "
                              "retail forex traders end each quarter in the red.",
                          show="CFTC: about 2 in 3 retail FX traders lose each quarter"),
                     dict(say="A plan doesn't change those odds by magic. What it does is turn trading into something "
                              "you can measure, and then improve.", show="A plan makes trading measurable"),
                     dict(say="Without written rules, every trade is a new decision, made under pressure. You can't test "
                              "a feeling.", show="You can't test a feeling"),
                     dict(say="With written rules, you can test them on past charts, count the results, and find out "
                              "if there's anything there at all.", show="Written rules can be tested"),
                     dict(say="A plan also protects you from yourself. When you're angry after a loss, or excited after a "
                              "win, the written page decides, not the mood.", show="The page decides, not the mood"),
                 ]),
            dict(id="parts", chapter="The six parts", kind="compare", heading="The six parts of a forex plan",
                 cols=["Part", "What you write down"],
                 rows=[["Markets", "Which pairs, and why those"],
                       ["Hours", "Which sessions, in your platform's time"],
                       ["Setup", "Exact entry, stop and target rules"],
                       ["Risk", "Risk per trade, and how you size it"],
                       ["Limits", "Daily and weekly loss limits, news rule"],
                       ["Review", "Journal, and when you review"]],
                 segs=[
                     dict(rows=0, say="Every forex plan needs six parts. Here they are."),
                     dict(rows=1, say="Markets: which pairs you trade, and why. Two or three pairs you know well beat "
                                      "twenty you barely watch."),
                     dict(rows=2, say="Hours: which sessions you trade, written in your platform's clock. Lesson A-102 "
                                      "covered the sessions."),
                     dict(rows=3, say="Setup: the exact rules for entry, stop and target. We'll make those testable in a "
                                      "moment."),
                     dict(rows=4, say="Risk: how much you risk per trade, and how you turn that into a size in lots."),
                     dict(rows=5, say="Limits: when you stop for the day or the week, and what you do around big news."),
                     dict(rows=6, say="And review: how you journal every trade, and when you look back at the results."),
                 ]),
            dict(id="pairs", chapter="Pairs and hours", kind="cards", fixed=True, heading="Choosing pairs and hours", segs=[
                dict(say="Start with the pairs. Many traders begin with the most traded pairs, where spreads are "
                         "usually tighter. Lesson A-101 covered majors, minors and exotics.",
                     show="Start with pairs you know, and their costs"),
                dict(say="Check how your pairs overlap. As we saw in lesson A-110, three dollar pairs can be one big "
                         "dollar bet.", show="Check for overlapping currencies"),
                dict(say="Then choose hours that fit your life. A plan that needs you awake at three am every night "
                         "won't last.", show="Hours that fit your real life"),
                dict(say="Match the pair to the hours. A euro pair in the London morning behaves very differently from "
                         "the same pair late in the evening.", show="Match the pair to the hours"),
            ]),
            dict(id="testable", chapter="Testable rules", kind="compare", fixed=True, heading="Vague rule vs testable rule",
                 cols=["Vague", "Testable"],
                 rows=[["Buy when it looks strong", "Buy on a close above the Asian high, after a retest"],
                       ["Use a sensible stop", "Stop at the middle of the Asian range"],
                       ["Take profit when it feels right", "Target 2R, or exit at noon ET"],
                       ["Avoid big news", "No trades 30 min either side of major news"]],
                 segs=[
                     dict(rows=0, say="A testable rule is one that two people would apply the same way. Here's the "
                                      "difference."),
                     dict(rows=1, say="Buy when it looks strong is vague. Buy on a close above the Asian high, after a "
                                      "retest, is testable. That's the plan from lesson A-111."),
                     dict(rows=2, say="Use a sensible stop is vague. Stop at the middle of the Asian range is testable."),
                     dict(rows=3, say="Take profit when it feels right is vague. Target two R, or exit at noon New York "
                                      "time, is testable."),
                     dict(rows=4, say="And avoid big news becomes a time window you choose, for example no trades half an "
                                      "hour either side of a major release. Those are example rules, not "
                                      "recommendations."),
                 ]),
            dict(id="sizing", chapter="Pip-based sizing", kind="cards", fixed=True,
                 heading="Pip-based sizing (example numbers)", segs=[
                     dict(say="Now the risk part, with example numbers. The account is five thousand dollars, and the "
                              "rule is to risk one percent. That's fifty dollars.", show="Account $5,000 · risk 1% = $50"),
                     dict(say="The setup says the stop is twenty five pips away, on euro dollar.",
                          show="Stop: 25 pips (EUR/USD)"),
                     dict(say="On euro dollar, one micro lot of one thousand units is worth ten cents a pip.",
                          show="Micro lot (1,000 units) = $0.10 a pip"),
                     dict(say="Fifty dollars divided by twenty five pips times ten cents is twenty micro lots. That's "
                              "twenty thousand units, or two dollars a pip.", show="$50 ÷ (25 × $0.10) = 20 micro lots"),
                     dict(say="Check it backwards: twenty five pips times two dollars is fifty dollars. The size fits "
                              "the rule.", show="Check: 25 pips × $2 = $50"),
                 ]),
            dict(id="jpy", chapter="Sizing a yen pair", kind="cards", fixed=True,
                 heading="Sizing a yen pair (example numbers)", segs=[
                     dict(say="Yen pairs need one extra step. Say dollar yen is at one hundred fifty, an illustrative "
                              "price.", show="USD/JPY at 150.00 (illustrative)"),
                     dict(say="A yen pip is zero point zero one. On a micro lot, that's ten yen, or about six point six "
                              "seven cents at one hundred fifty.", show="Micro lot: 10 JPY a pip ≈ $0.0667"),
                     dict(say="With a forty pip stop, each micro lot risks about two dollars sixty seven. Fifty dollars "
                              "divided by that is eighteen point seven five.",
                          show="40 pips × $0.0667 ≈ $2.67 per micro lot"),
                     dict(say="You can't trade three quarters of a lot here, so round down, to eighteen micro lots. That "
                              "risks about forty eight dollars. Always round down, never up.",
                          show="18.75 -> round DOWN to 18 (≈ $48 risk)"),
                     dict(say="Your platform's calculator will do this for you. But check it once by hand, so you know "
                              "what it's doing.", show="Use the calculator, but check it once"),
                 ]),
            dict(id="limits", chapter="Limits and news", kind="cards", fixed=True, heading="Limits and the news rule", segs=[
                dict(say="Next, limits. Decide in advance when you stop trading for the day and for the week. The Risk "
                         "and Trading Psychology playlist covers loss limits in depth.",
                     show="Write daily and weekly loss limits"),
                dict(say="Write a news rule. Key US releases like the jobs report and the CPI inflation report come "
                         "out at eight thirty in the morning, New York time, according to the Bureau of Labor Statistics.",
                     show="Jobs report and CPI: 8:30 am ET (BLS)"),
                dict(say="Decide what you do with open trades over the weekend, and over the five pm rollover, when "
                         "swaps are charged.", show="Weekend and rollover rules"),
                dict(say="And write down your maximum leverage. A legal maximum is a ceiling, not a target. Lesson "
                         "A-100 explained the real rules.", show="A legal maximum is a ceiling, not a target"),
            ]),
            dict(id="onepage", chapter="Your plan on one page", kind="cards", heading="Your plan on one page (example)",
                 segs=[
                     dict(say="Here's what a finished plan can look like, on one page. These are example rules, not "
                              "recommendations.", show=None),
                     dict(say="Markets: euro dollar and pound dollar only. Hours: the London open until noon, New York "
                              "time.", show="EUR/USD, GBP/USD · London open to noon ET"),
                     dict(say="Setup: the Asian range breakout and retest from lesson A-111, with the stop at the middle "
                              "of the range and a two R target.", show="Asian range breakout + retest, 2R target"),
                     dict(say="Risk: one percent per trade, sized from the pip stop, rounded down.",
                          show="Risk 1%, sized from the pip stop"),
                     dict(say="Limits: stop for the day after two losses. No trades in the half hour either side of the "
                              "jobs report or CPI.", show="2 losses = done for the day · news rule"),
                     dict(say="Review: journal every trade, and review every Sunday. One page. Easy to read before every "
                              "session.", show="Journal every trade · review on Sundays"),
                 ]),
            dict(id="ladder", chapter="The testing ladder", kind="flow", heading="The testing ladder",
                 nodes=[("Backtest", "Past charts"), ("Forward", "Live charts, no money"), ("Demo", "Real spreads"),
                        ("Small live", "Smallest size"), ("Review", "Then decide")],
                 segs=[
                     dict(upto=0, say="Now testing. Think of it as a ladder. Step one: backtest. Apply your rules to past "
                                      "charts, with chart replay, trade by trade."),
                     dict(upto=1, say="Step two: forward test. Follow the rules on live charts, and write down every "
                                      "signal, without money."),
                     dict(upto=2, say="Step three: a demo account, with real spreads and real order fills."),
                     dict(upto=3, say="Step four: small live size, the smallest your broker allows. Real money brings "
                                      "real emotions, and that's part of the test."),
                     dict(upto=3, say="Keep the same rules at every step. If you change a rule halfway up the ladder, go "
                                      "back to the first step and test the new version."),
                     dict(upto=4, say="Step five: review. Only then decide whether to keep, change or drop the plan. Each "
                                      "step can tell you to stop. That's the ladder working."),
                 ]),
            dict(id="honest", chapter="Backtesting honestly", kind="cards", heading="Backtesting honestly", segs=[
                dict(say="Backtests are easy to fool. Here's how to keep yours honest.", show=None),
                dict(say="Hide the right side of the chart. Use replay, so you can't see what happens next.",
                     show="Use replay: no peeking"),
                dict(say="Include the costs: the spread, any commission, the swaps, and some slippage.",
                     show="Include spreads, swaps and slippage"),
                dict(say="Test enough trades, across different months and market moods. A handful of trades tells you "
                         "almost nothing.", show="Many trades, many months"),
                dict(say="Keep some data aside. Build the rules on one period, then check them on a period you haven't "
                         "seen.", show="Check on data you haven't seen"),
                dict(say="And don't keep tweaking until the past looks perfect. A plan bent to fit the past often fails "
                         "in the future.", show="Don't over-fit the past"),
                dict(say="Write down every test result, the good and the bad, in one place. If you only remember the "
                         "winners, your test is just a story.", show="Record every result, good and bad"),
            ]),
            dict(id="expectancy", chapter="Expectancy and costs", kind="cards", fixed=True,
                 heading="Expectancy and costs (example)", segs=[
                     dict(say="After testing, measure expectancy: the average result per trade, in R. R is the amount "
                              "you risk on one trade.", show="EXPECTANCY: the average result per trade, in R"),
                     dict(say="Example numbers. Forty percent of trades win two R, and sixty percent lose one R.",
                          show="Wins: 40% at +2R · losses: 60% at −1R"),
                     dict(say="Zero point four times two, minus zero point six times one, is plus zero point two R per "
                              "trade, before costs.", show="0.4 × 2 − 0.6 × 1 = +0.2R"),
                     dict(say="Now add costs. If the spread is one pip and the stop is twenty pips, every trade costs "
                              "about zero point zero five R.", show="1 pip cost ÷ 20 pip stop = 0.05R a trade"),
                     dict(say="So the expectancy drops to about zero point one five R. Costs matter more for tight stops. "
                              "And a positive test is still no promise about the future.",
                          show="+0.2R − 0.05R = +0.15R (still no promise)"),
                     dict(say="One more check. With a two R target, you need to win more than one trade in three just to "
                              "break even before costs. If your test wins less often than that, the plan loses money.",
                          show="2R target: break-even ≈ 1 win in 3 (before costs)"),
                 ]),
            dict(id="equity", chapter="Reading the results", kind="pattern", path=_EQUITY, noise=0.006, style="line",
                 heading="A TEST'S EQUITY CURVE (EXAMPLE)",
                 marks=[_hl(_q_eq(10000), "START", "muted", 1, dashed=True),
                        {"kind": "point", "at": 17, "where": "high", "label": "PEAK", "phase": 2},
                        {"kind": "point", "at": 22, "where": "low", "label": "DRAWDOWN", "phase": 2}, _ROOM],
                 segs=[
                     dict(upto=17, phase=1,
                          say="Here's an illustrative equity curve: the account balance after each trade in a test. It "
                              "climbs, with small dips."),
                     dict(upto=23, phase=2,
                          say="Then a losing streak takes it all the way back to where it started. That drop from the "
                              "peak is called a drawdown."),
                     dict(upto=34, phase=2,
                          say="Then it recovers. Ask yourself honestly: could you have kept following the rules through "
                              "that drawdown, with real money?"),
                     dict(upto=34, phase=2,
                          say="Expect your live drawdowns to be at least as deep as your test's. Size your risk so that "
                              "you could survive a bigger one."),
                 ]),
            dict(id="change", chapter="When to change the plan", kind="cards", heading="When to change the plan", segs=[
                dict(say="When should you change your plan? Not after one loss, and not after one bad day.",
                     show="Not after one loss"),
                dict(say="Review on a schedule, for example once a month, using your journal.",
                     show="Review on a schedule"),
                dict(say="Check if you actually followed the rules. Many losses come from breaking the plan, not from "
                         "the plan itself.", show="First: did you follow it?"),
                dict(say="If you change a rule, change one at a time, and test it again before using it live.",
                     show="Change one rule, then test again"),
                dict(say="And if testing shows no edge, it's fine to drop the plan. That's a successful test, because it "
                         "saved you money.", show="No edge? Dropping it is a win"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="40% of trades win 2R, 60% lose 1R. What is the expectancy?",
                          options=["+0.2R", "+0.8R", "−0.2R"], answer=0, tag="EXPECTANCY"),
                     dict(text="$5,000 account, risk 1%, stop 25 pips, $0.10 a pip per micro lot. How many micro lots?",
                          options=["50", "20", "2"], answer=1, tag="DO THE MATH"),
                     dict(text="What is the best order for testing a new plan?",
                          options=["Live, then demo", "Signals, then live", "Backtest, demo, then small live"],
                          answer=2, tag="THE LADDER"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Forty percent of trades win two R, and sixty percent lose one R. "
                             "What is the expectancy, before costs? A, plus zero point two R. B, plus zero point eight R. "
                             "Or C, minus zero point two R.",
                          "The answer is A, plus zero point two R.",
                          "Zero point four times two is zero point eight. Zero point six times one is zero point six. "
                          "Zero point eight minus zero point six is zero point two.") +
                       _q(1, "Question two. A five thousand dollar account, one percent risk, a twenty five pip stop, and "
                             "ten cents a pip per micro lot. How many micro lots? A, fifty. B, twenty. Or C, two.",
                          "The answer is B, twenty micro lots.",
                          "One percent is fifty dollars. Twenty five pips at ten cents is two dollars fifty per micro "
                          "lot. Fifty divided by two fifty is twenty.") +
                       _q(2, "Question three. What is the best order for testing a new plan? A, live, then demo. B, "
                             "signals, then live. Or C, backtest, demo, then small live.",
                          "The answer is C, backtest, demo, then small live.",
                          "Each step is cheaper than the next. Real money comes last, at the smallest size.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="A written plan has six parts: markets, hours, setup, risk, limits and review.",
                     show="Six parts: markets, hours, setup, risk, limits, review"),
                dict(say="Write rules that two people would apply the same way.", show="Rules must be testable"),
                dict(say="Size from the stop in pips, and always round down.", show="Size from the pip stop, round down"),
                dict(say="Climb the ladder: backtest, forward test, demo, small live, review.",
                     show="Backtest, demo, small live, review"),
                dict(say="Measure expectancy after costs, and plan for drawdowns deeper than your test.",
                     show="Expectancy after costs. Plan for drawdowns."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next is the series finale: Forex Mistakes, Scams and a Pro Routine. How to protect your money, "
                         "and a daily routine to finish the series.",
                     show="Next: Forex Mistakes, Scams and a Pro Routine"),
                dict(say="It's in the Forex Trading: Beginner to Advanced playlist.",
                     show="Playlist: Forex Trading: Beginner to Advanced"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-115  (topic 554, SERIES FINALE)
    "a115_forex_mistakes_scams_routine": dict(
        code="A-115", track="A", topics=[554], playlist=FOREX,
        title="Forex Mistakes, Scams and a Pro Routine",
        titles=["Forex Mistakes, Scams and Red Flags, Plus a Professional Daily Routine (Series Finale)",
                "How to Spot a Forex Scam, Avoid the Biggest Mistakes, and Build a Pro Routine (Forex Lesson 20)",
                "The Forex Finale: Over-Leverage, Signal Sellers, NFA BASIC and a Daily Routine That Lasts"],
        thumb=("MISTAKES,", "SCAMS AND A", "PRO ROUTINE"), thumb_tag="FOREX FINALE",
        thumb_setup="fakeout", panel_tag="FOREX\nlesson 20",
        level="Forex Trading - lesson 20 (finale)", seo_setup=None,
        extra_tags=["forex mistakes", "forex scams", "forex red flags", "how to check a forex broker",
                    "nfa basic check", "cftc red list", "fca warning list", "forex trading routine",
                    "forex signal scams"],
        hashtags=["#forex", "#forexscams", "#tradingroutine", "#learnforex"],
        summary=("Lesson 20, the finale of the Forex Trading: Beginner to Advanced series of the ShinobiMaster Trading "
                 "Academy. The biggest forex mistakes, with an over-leverage example in numbers, the red flags of "
                 "forex scams from the CFTC, how to check a firm on NFA BASIC, the CFTC RED List and the FCA Warning "
                 "List, and a professional routine for before, during and after each session. Prices are "
                 "illustrative. Education only, not financial advice."),
        objectives=["The honest numbers on retail forex",
                    "Over-leverage, in example numbers",
                    "The most common forex mistakes",
                    "Scam red flags, and how to check a firm",
                    "A pro routine: before, during and after",
                    "A weekly review, and a quiz"],
        facts_checked=FACTS,
        sources=[S_CFTC, S_CFTCADV, S_BASIC, S_RED, S_FCAWL, S_NFAGUIDE],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="fakeout", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Most forex accounts aren't lost to one bad chart. They're lost to the same few mistakes, "
                              "repeated, and sometimes to a person who should never have had the money."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="This is the last lesson of the forex series. We'll look at the biggest mistakes, the scams, "
                              "and how to check a firm before you send a cent."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="And we'll finish with a professional routine, the daily habits that hold everything from "
                              "this series together."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this final lesson.", show=None),
                dict(say="First, the honest numbers on retail forex.", show="The honest numbers"),
                dict(say="Then over-leverage, shown in example numbers, and the other common mistakes.",
                     show="Over-leverage and common mistakes"),
                dict(say="Next, the red flags of forex scams, and how to check a firm.",
                     show="Scam red flags, and how to check a firm"),
                dict(say="Then a pro routine: before, during and after each session.",
                     show="A pro routine: before, during, after"),
                dict(say="And finally a weekly review, and one last quiz.", show="A weekly review, and a quiz"),
            ]),
            dict(id="honest", chapter="The honest numbers", kind="cards", fixed=True, heading="The honest numbers",
                 segs=[
                     dict(say="The CFTC, the US regulator, says about two out of three retail forex traders end each "
                              "quarter in the red. That's based on the registered dealers' own reports.",
                          show="CFTC: about 2 in 3 end each quarter in the red"),
                     dict(say="That's not said to scare you. It's said so you plan as if you might be in that group, "
                              "because most people are.", show="Plan as if you could be in that group"),
                     dict(say="Many losing traders do have a strategy. What's often missing is risk control, and the "
                              "same mistakes get repeated.", show="Often missing: risk control"),
                     dict(say="And anyone who tells you that you'll be the exception, for a fee, deserves extra "
                              "suspicion.", show="'You'll be the exception' is a sales pitch"),
                 ]),
            dict(id="leverage", chapter="Mistake 1: over-leverage", kind="compare", fixed=True,
                 heading="A $5,000 account, two sizes (example)",
                 cols=["", "1 mini lot", "2 standard lots"],
                 rows=[["Units of EUR/USD", "10,000", "200,000"],
                       ["US 2% minimum margin", "$220", "$4,400"],
                       ["50 pips against you", "−$50 (1%)", "−$1,000 (20%)"],
                       ["Five losses like that", "about −5%", "about −67%"]],
                 segs=[
                     dict(rows=0, say="Mistake number one is over-leverage. Here's the same five thousand dollar account, "
                                      "with two different sizes, at an illustrative price of one point one zero zero zero."),
                     dict(rows=1, say="One mini lot is ten thousand units. Two standard lots is two hundred thousand."),
                     dict(rows=2, say="In the US, the minimum margin on a major pair is two percent, as we saw in lesson "
                                      "A-100. That's two hundred twenty dollars for the mini lot, and four thousand four "
                                      "hundred for the big position, almost the whole account. Brokers can ask for more."),
                     dict(rows=3, say="Now a normal fifty pip move goes against you. The mini lot loses fifty dollars, one "
                                      "percent. The big position loses one thousand dollars, twenty percent."),
                     dict(rows=4, say="Five losses like that in a row, which happens to every trader sometimes, and the "
                                      "small account is down about five percent. The big one is down about two thirds."),
                     dict(rows=4, say="A legal maximum is a ceiling, not a target. Most professionals use far less."),
                 ]),
            dict(id="mistakes", chapter="More common mistakes", kind="cards", heading="More common mistakes", segs=[
                dict(say="Here are the other mistakes we've met in this series.", show=None),
                dict(say="No stop, or moving the stop further away once the trade goes wrong.",
                     show="No stop, or moving it away"),
                dict(say="Trading every news release without a plan, and getting hit by wide spreads and slippage.",
                     show="Trading news without a plan"),
                dict(say="Ignoring swaps on trades held for days or weeks.", show="Ignoring swaps"),
                dict(say="Stacking trades on one currency, and calling it diversification.",
                     show="Stacking one currency"),
                dict(say="Revenge trading: raising the size to win back a loss. The Risk and Trading Psychology playlist "
                         "has a full lesson on it.", show="Revenge trading after a loss"),
                dict(say="And changing the plan every week, so nothing is ever tested.",
                     show="Changing the plan every week"),
            ]),
            dict(id="redflags", chapter="Scam red flags", kind="cards", fixed=True, heading="Scam red flags (CFTC)",
                 segs=[
                     dict(say="Now scams. These are red flags the CFTC warns about. Promises of guaranteed or huge "
                              "returns in a short time.", show="Guaranteed or huge returns, fast"),
                     dict(say="Secret signals, secret strategies, or a bot that supposedly can't lose.",
                          show="Secret signals, strategies or bots"),
                     dict(say="Prop firm pitches, or offers to trade our money, that put the sale ahead of the risks.",
                          show="'Trade our money' pitches"),
                     dict(say="Being moved to a private messaging app, or asked to pay only in crypto.",
                          show="Private chat apps, crypto-only payment"),
                     dict(say="An offshore firm that isn't registered, with no physical address, and no risk disclosure "
                              "documents.", show="Unregistered, offshore, no address"),
                     dict(say="Leverage above the US limits, and pressure to act fast. Any one of these is a reason to "
                              "stop.", show="Leverage above US limits, pressure to act fast"),
                 ]),
            dict(id="check", chapter="How to check a firm", kind="cards", fixed=True, heading="How to check a firm",
                 segs=[
                     dict(say="In the US, firms that offer forex to retail customers must be registered with the CFTC, "
                              "as a futures commission merchant or a retail foreign exchange dealer, and be NFA members.",
                          show="US: CFTC-registered FCM or RFED + NFA member"),
                     dict(say="Check any US firm or person on NFA BASIC. It's free, and shows registration, the NFA ID, "
                              "and any disciplinary actions.", show="Check NFA BASIC (free)"),
                     dict(say="The CFTC also keeps a RED List of unregistered foreign firms that appear to need "
                              "registration.", show="Check the CFTC RED List"),
                     dict(say="In the UK, check the FCA Firm Checker, and the FCA Warning List of unauthorised firms.",
                          show="UK: FCA Firm Checker + Warning List"),
                     dict(say="And anyone trading forex for you, in a managed account, must be registered too. Check "
                              "them on BASIC as well.", show="Managed accounts: check them too"),
                     dict(say="Check the exact name, address and registration number. Some scams copy the name or website "
                              "of a real, registered firm.", show="Match the exact name and number"),
                 ]),
            dict(id="before", chapter="Before you send money", kind="flow", heading="Before you send money",
                 nodes=[("Register", "BASIC or FCA"), ("Lists", "RED or Warning"), ("Documents", "Risk disclosure"),
                        ("Start small", "Test a withdrawal"), ("Pressure?", "Walk away")],
                 segs=[
                     dict(upto=0, say="Here's a five step check before you send any money. First, look the firm up on the "
                                      "official register. NFA BASIC in the US, the FCA register in the UK."),
                     dict(upto=1, say="Second, search the warning lists: the CFTC RED List and the FCA Warning List."),
                     dict(upto=2, say="Third, read the risk disclosure and the customer agreement. A real firm gives you "
                                      "both."),
                     dict(upto=3, say="Fourth, start small, and try a withdrawal early. Problems getting your own money back "
                                      "are a serious warning sign."),
                     dict(upto=4, say="Fifth, if anyone pressures you to hurry, walk away. A real opportunity will still be "
                                      "there tomorrow. This is education, not financial advice."),
                 ]),
            dict(id="signals", chapter="Signals and copy trading", kind="cards", heading="Signals and copy trading",
                 segs=[
                     dict(say="What about signal groups, copy trading and expensive courses?", show=None),
                     dict(say="The CFTC notes that paid affiliates often promote signal sellers and courses. The person "
                              "praising a service may be paid for every sign-up.",
                          show="Promoters are often paid affiliates"),
                     dict(say="Copying someone else's trades doesn't remove the risk. Copy trading and signals still "
                              "tend to lose after fees.", show="Copying doesn't remove the risk"),
                     dict(say="Screenshots of winning trades prove nothing. Anyone can show the winners and hide the "
                              "losers.", show="Screenshots prove nothing"),
                     dict(say="If a signal seller had a real edge, ask yourself why they'd sell it to strangers for a "
                              "monthly fee.", show="Why sell a real edge to strangers?"),
                     dict(say="If you still want to try a service, test it the way you'd test your own plan: on paper "
                              "or demo first, every trade recorded, with costs included.",
                          show="Test any service like your own plan"),
                 ]),
            dict(id="protect", chapter="Protecting the account", kind="cards", fixed=True, heading="Protecting the account",
                 segs=[
                     dict(say="Before the routine, a few habits that protect your money outside the chart.", show=None),
                     dict(say="Trade only with money you can truly afford to lose. Never with borrowed money, rent or "
                              "savings you need.", show="Only money you can afford to lose"),
                     dict(say="Keep your trading account separate from your everyday money, so losses can't quietly "
                              "spread.", show="Keep trading money separate"),
                     dict(say="Protect the login. Use a strong password and two-step sign-in, and never share access "
                              "with anyone who offers to trade for you.", show="Protect the login. Share it with no one."),
                     dict(say="In the US, there's no general guarantee that you can't lose more than your deposit. The "
                              "CFTC warns that margin trading can make you responsible for losses that greatly exceed "
                              "it.", show="US: losses can exceed your deposit (CFTC)"),
                     dict(say="Rules on this differ by country and by product. Check what protection your regulator and "
                              "your broker really give you, in writing.", show="Check your protection, in writing"),
                 ]),
            dict(id="routine", chapter="The pre-session routine", kind="flow", heading="Before the session",
                 nodes=[("Calendar", "News times"), ("Clock", "Sessions, DST"), ("Levels", "Mark the chart"),
                        ("Exposure", "By currency"), ("Plan", "If-then rules")],
                 segs=[
                     dict(upto=0, say="Now the pro routine, in three parts. Before the session, step one: the economic "
                                      "calendar. Know what's coming, and when."),
                     dict(upto=1, say="Step two: the clock. Which session is open, and is this a daylight saving gap "
                                      "week?"),
                     dict(upto=2, say="Step three: mark the levels on your few pairs. Support, resistance, the Asian "
                                      "range."),
                     dict(upto=3, say="Step four: list your open trades by currency, and your swaps."),
                     dict(upto=4, say="Step five: write simple if-then rules. If price closes above this level, I look for "
                                      "a retest. If not, I don't trade."),
                 ]),
            dict(id="during", chapter="During the session", kind="cards", heading="During the session", segs=[
                dict(say="During the session, the job is simple: follow the plan.", show=None),
                dict(say="Only take trades that match your written rules. No rule, no trade.",
                     show="No rule, no trade"),
                dict(say="Set the stop and size before you enter, every time.", show="Stop and size before entry"),
                dict(say="Respect your daily loss limit. When it's hit, you're done for the day.",
                     show="Daily limit hit? Done for the day"),
                dict(say="Step away before big releases if your plan says so, and don't let a fast market rush you.",
                     show="Don't let a fast market rush you"),
                dict(say="And if something feels wrong, an odd fill, a platform freeze, or your own frustration, it's fine "
                         "to close the platform. Missing a trade costs nothing.", show="Missing a trade costs nothing"),
            ]),
            dict(id="after", chapter="After the session", kind="cards", heading="After the session", segs=[
                dict(say="After the session, close the loop.", show=None),
                dict(say="Journal every trade: the setup, the entry, the stop, the result in R, and your mood.",
                     show="Journal: setup, entry, stop, R, mood"),
                dict(say="Mark one thing: did you follow the plan? Yes or no.", show="Did you follow the plan? Yes / no"),
                dict(say="Take a screenshot of the chart, so you can review it later with fresh eyes.",
                     show="Screenshot the chart"),
                dict(say="Then stop looking at the screen. Rest is part of the routine.", show="Then step away"),
                dict(say="Short sessions done well beat long sessions done tired. Stop when your planned window ends, "
                         "even if the market is still moving.", show="Stop when your window ends"),
            ]),
            dict(id="weekly", chapter="The weekly review", kind="cards", fixed=True, heading="The weekly review",
                 segs=[
                     dict(say="Once a week, look at the bigger picture.", show=None),
                     dict(say="Add up the week in R, and check how many trades followed the plan.",
                          show="Total R, and plan-following trades"),
                     dict(say="Look for patterns. Do your losses cluster at one hour, on one pair, or after one kind of "
                              "news?", show="Look for patterns in the losses"),
                     dict(say="Check your costs: spreads, commissions and swaps. They add up quietly.",
                          show="Check what costs added up to"),
                     dict(say="Pick one thing to improve next week, just one. Small fixes that stick beat big promises you "
                              "forget by Tuesday.", show="One thing to improve next week"),
                     dict(say="And keep your records. Tax rules differ by country and by product, so ask a tax "
                              "professional what you need.", show="Keep records. Ask a tax professional."),
                 ]),
            dict(id="series", chapter="The series on one page", kind="compare", heading="The forex series on one page",
                 cols=["Part", "The big ideas"],
                 rows=[["Beginner", "Pairs, quotes, pips, lots, leverage rules, sessions, brokers"],
                       ["Intermediate", "Swaps, central banks, news days, correlations, price action, sizing"],
                       ["Advanced", "Crosses, session breakouts, futures, intermarket, a tested plan"],
                       ["Always", "Risk first, check the regulator, test before real money"]],
                 segs=[
                     dict(rows=0, say="Before the quiz, here's the whole forex series on one page."),
                     dict(rows=1, say="The beginner lessons: what forex is, how to read a quote, pips and lots, the real "
                                      "leverage rules, the sessions, and how to choose a broker."),
                     dict(rows=2, say="The intermediate lessons: swaps and rollover, central banks, news days, "
                                      "correlations and the dollar index, price action, and pip-based sizing."),
                     dict(rows=3, say="The advanced lessons: cross pairs and strength, session breakouts, futures versus "
                                      "spot, intermarket links, and a written, tested plan."),
                     dict(rows=4, say="And the parts that never change: risk comes first, check the regulator, and test "
                                      "everything before real money. If you forget the rest, keep these."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which of these is a red flag, according to the CFTC?",
                          options=["Guaranteed returns", "A risk disclosure document", "An NFA ID you can check"],
                          answer=0, tag="RED FLAGS"),
                     dict(text="What free tool checks a US firm's registration?",
                          options=["The firm's own reviews", "NFA BASIC", "A chat group"], answer=1, tag="CHECK A FIRM"),
                     dict(text="2 standard lots of EUR/USD, 50 pips against you. What is the loss?",
                          options=["$100", "$500", "$1,000"], answer=2, tag="DO THE MATH"),
                 ],
                 segs=(_q(0, "Quiz time, the last of the series. Question one. Which of these is a red flag, according "
                             "to the CFTC? A, guaranteed returns. B, a risk disclosure document. Or C, an NFA ID you can "
                             "check.",
                          "The answer is A, guaranteed returns.",
                          "No one can guarantee returns in forex. A disclosure document and an NFA ID you can check are "
                          "signs of a registered firm.") +
                       _q(1, "Question two. What free tool checks a US firm's registration? A, the firm's own reviews. B, "
                             "NFA BASIC. Or C, a chat group.",
                          "The answer is B, NFA BASIC.",
                          "It shows registration, the NFA ID, and any disciplinary actions.") +
                       _q(2, "Question three. You hold two standard lots of euro dollar, and price moves fifty pips "
                             "against you. What is the loss? A, one hundred dollars. B, five hundred dollars. Or C, one "
                             "thousand dollars.",
                          "The answer is C, one thousand dollars.",
                          "One standard lot is ten dollars a pip, so two lots are twenty dollars. Fifty pips times twenty "
                          "is one thousand dollars.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson, and the whole series.", show=None),
                dict(say="Most retail forex traders lose. Plan as if you could too.",
                     show="Most retail traders lose: plan for it"),
                dict(say="Size from your risk rule, not from the leverage on offer.",
                     show="Size from risk, not from leverage"),
                dict(say="Promised big returns, secret signals and pressure to hurry are red flags.",
                     show="Promised returns, secrets, pressure = red flags"),
                dict(say="Check every firm on NFA BASIC, the CFTC RED List or the FCA lists before you send money.",
                     show="Check BASIC, the RED List or the FCA"),
                dict(say="Before, during and after each session, follow a routine, and review it every week.",
                     show="A routine: before, during, after, weekly"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="That's the end of the theory track. From your first lesson on markets all the way to advanced "
                         "forex, thank you for learning with us.",
                     show="The theory track is complete"),
                dict(say="Keep going with the Risk and Trading Psychology playlist, and the Price Action Masterclass "
                         "playlist. Risk comes first, always.", show="Next: Risk & Psychology + Price Action"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
}
