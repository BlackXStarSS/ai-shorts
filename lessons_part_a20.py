"""lessons_part_a20.py - A-105 .. A-109 of the ShinobiMaster Trading Academy (forex intermediate).
Forex series, Beginner to Advanced (added Dec 6, 2026). Facts: artifacts/.metadata/lesson_kit/FOREX_FACTS.md

A-105 What Moves Currencies: Interest Rates and Central Banks   (topic 544, forex lesson 10)
A-106 News Days: The Economic Calendar and Event Risk           (topic 545, forex lesson 11)
A-107 Currency Correlations and the US Dollar Index             (topic 546, forex lesson 12)
A-108 Price Action on Forex Charts                              (topic 547, forex lesson 13)
A-109 Forex Risk Management With Pip-Based Sizing               (topic 548, forex lesson 14)

Every price is an ILLUSTRATIVE example number (never "today's" rate). No current interest rates are quoted.
All arithmetic below was checked in Python (Decimal) on 2026-12-06.
"""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

FOREX = "Forex Trading: Beginner to Advanced"
_FC = "2026-12-06"


# ---------------------------------------------------------------- example price map (EUR/USD style)
# Example EUR/USD prices only. 1.0900 -> y 0.10, 1.1100 -> y 0.90 (one pip = 0.004).
def _p(price):
    return round(0.10 + (price - 1.0900) * 40, 4)


def _h(price, label, color="level", phase=1, **kw):
    m = {"kind": "hline", "y": _p(price), "label": label, "color": color, "phase": phase}
    m.update(kw)
    return m


def _pt(at, where, label, phase, color=None):
    m = {"kind": "point", "at": at, "where": where, "label": label, "phase": phase}
    if color:
        m["color"] = color
    return m


# A range between support 1.0950 and resistance 1.1000, a breakout close above, a retest of 1.1000,
# an entry at 1.1010 (candle 30), a stop at 1.0985 (25 pips) and a 2R target at 1.1060 (50 pips).
_RANGE = [[0, _p(1.0925)], [3, _p(1.0998)], [7, _p(1.0952)], [11, _p(1.0999)], [15, _p(1.0951)],
          [19, _p(1.0997)], [22, _p(1.0960)]]
_BRK = _RANGE + [[26, _p(1.1022)], [29, _p(1.1001)], [30, _p(1.1012)], [35, _p(1.1062)], [37, _p(1.1050)]]
# The same range, a false break above 1.1000 that closes back inside and falls back to support.
_FAKE = _RANGE + [[25, _p(1.1018)], [27, _p(1.0992)], [28, _p(1.0984)], [33, _p(1.0953)], [35, _p(1.0962)]]
# An uptrend: higher highs and higher lows.
_TREND = [[0, _p(1.0920)], [5, _p(1.0975)], [9, _p(1.0945)], [14, _p(1.1010)], [18, _p(1.0980)],
          [23, _p(1.1045)], [27, _p(1.1015)], [32, _p(1.1075)], [34, _p(1.1066)]]
# A quiet market, then a news spike up, a sharp reversal down, then a calmer drift (whipsaw).
_NEWS = [[0, _p(1.0990)], [4, _p(1.1003)], [8, _p(1.0994)], [12, _p(1.1004)], [16, _p(1.0995)],
         [18, _p(1.1000)], [19, _p(1.1055)], [20, _p(1.0975)], [21, _p(1.0940)], [24, _p(1.0985)],
         [28, _p(1.0960)], [32, _p(1.0975)]]
# A slow rise into a decision day ("priced in"), then a small "sell the fact" dip.
_PRICED = [[0, _p(1.0930)], [5, _p(1.0960)], [8, _p(1.0950)], [13, _p(1.0995)], [16, _p(1.0985)],
           [21, _p(1.1035)], [23, _p(1.1040)], [24, _p(1.1010)], [27, _p(1.0995)], [30, _p(1.1005)]]
# An example dollar index chart: a range, then a break lower (the dollar weakens).
_DXY = [[0, 0.62], [4, 0.70], [8, 0.60], [12, 0.69], [16, 0.61], [20, 0.68], [24, 0.55], [27, 0.58],
        [31, 0.40], [34, 0.43]]
# A clean EUR/USD rise while the dollar index above falls (the mirror).
_EURUP = [[0, 0.38], [4, 0.30], [8, 0.40], [12, 0.31], [16, 0.39], [20, 0.32], [24, 0.45], [27, 0.42],
          [31, 0.60], [34, 0.57]]

# empty text high above the chart: gives the heading (top-left) room
_ROOM = {"kind": "text", "x": 0, "y": 0.98, "text": " ", "phase": 1}


LESSONS = {
    # ------------------------------------------------------------------ A-105  (topic 544)
    "a105_rates_central_banks": dict(
        code="A-105", track="A", topics=[544], playlist=FOREX,
        title="What Moves Currencies: Interest Rates and Central Banks",
        titles=["What Moves Currencies? Interest Rates and Central Banks Explained (Forex Lesson 10)",
                "Forex Fundamentals: How Central Banks and Interest Rate Gaps Move Currency Pairs",
                "Hawkish vs Dovish, Priced In, and Rate Decisions: Forex for Intermediate Traders"],
        thumb=("WHAT MOVES", "CURRENCIES", "RATES + BANKS"), thumb_tag="FOREX LESSON 10",
        thumb_setup="impulse", panel_tag="FOREX\nlesson 10",
        level="Forex Trading - lesson 10", seo_setup=None,
        extra_tags=["what moves currencies", "interest rates and forex", "central banks forex",
                    "hawkish vs dovish", "interest rate differential", "fomc and forex", "priced in forex",
                    "forex fundamentals", "forex for intermediate traders"],
        hashtags=["#forex", "#centralbanks", "#interestrates", "#forextrading"],
        summary=("Lesson 10 of the Forex Trading: Beginner to Advanced playlist of the ShinobiMaster Trading "
                 "Academy. Learn why interest rates are one of the biggest drivers of currencies, what an "
                 "interest rate gap is, which central bank sets rates for each major currency and how many "
                 "scheduled decisions each one holds, what hawkish and dovish mean, and why expectations matter "
                 "more than the decision itself. No current rates are quoted: all numbers are made-up examples. "
                 "Check each central bank's own calendar for dates. Not financial advice."),
        objectives=["Why interest rates move currencies",
                    "The interest rate gap, with made-up example rates",
                    "Who decides: eight central banks and their meeting counts",
                    "Hawkish vs dovish, and why expectations matter most",
                    "Priced in: why price can move before the decision",
                    "Mistakes, a central bank routine and a quiz"],
        facts_checked=_FC,
        sources=[("Federal Reserve - FOMC meeting calendars",
                  "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"),
                 ("ECB - Governing Council decisions", "https://www.ecb.europa.eu/ecb/decisions/govc/html/index.so.html"),
                 ("Bank of England - Monetary policy", "https://www.bankofengland.co.uk/monetary-policy"),
                 ("Bank of Japan - Monetary Policy Meetings",
                  "https://www.boj.or.jp/en/about/education/oshiete/seisaku/b20.htm"),
                 ("SNB - Monetary policy assessments FAQ",
                  "https://www.snb.ch/en/services-events/digital-services/faq-overview/qas_gp_strat"),
                 ("RBA - Monetary Policy Board", "https://www.rba.gov.au/about-rba/boards/monetary-policy-board/"),
                 ("Bank of Canada - Key interest rate",
                  "https://www.bankofcanada.ca/core-functions/monetary-policy/key-interest-rate/"),
                 ("RBNZ - OCR decision dates to Feb 2028",
                  "https://www.rbnz.govt.nz/news-and-events/how-we-release-information/ocr-decision-dates-and-financial-stability-report-dates-to-feb-2028")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_PRICED, noise=0.010, marks=[_ROOM],
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="A currency pair can climb for weeks with no big news at all. Then, on the day everyone "
                              "was waiting for, it drops."),
                     dict(upto=31, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="That isn't random. Behind most big currency moves sits one question: what will the "
                              "central bank do with interest rates?"),
                     dict(upto=31, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the forex series. Today we look at what moves currencies: interest "
                              "rates, central banks, and the expectations that drive price before any decision."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, why interest rates matter so much to a currency.",
                     show="Why interest rates move currencies"),
                dict(say="Then the interest rate gap between two currencies, with made-up example rates.",
                     show="The interest rate gap (example rates)"),
                dict(say="Next, who actually decides: the central banks behind the major currencies.",
                     show="Who decides: the central banks"),
                dict(say="Then hawkish and dovish, and why expectations matter more than the decision itself.",
                     show="Hawkish vs dovish, and expectations"),
                dict(say="And finally, common mistakes, a simple routine, and a quiz.",
                     show="Mistakes, a routine and a quiz"),
            ]),
            dict(id="why", chapter="Why rates matter", kind="cards", heading="Why rates matter", segs=[
                dict(say="Start with a simple idea. Money tends to flow toward places where it earns more, as long as "
                         "it feels safe there.", show="Money tends to flow to higher returns"),
                dict(say="A country's interest rate is roughly what you earn for holding its currency in the bank or "
                         "in short term bonds.", show="Rates = the return for holding a currency"),
                dict(say="If one central bank raises rates while another holds still, holding the first currency "
                         "becomes more attractive. Demand for it can rise.", show="Higher rates can raise demand"),
                dict(say="If a central bank cuts rates, the opposite can happen. The currency can lose some appeal.",
                     show="Rate cuts can reduce demand"),
                dict(say="Notice the word can. Rates are a big driver, but not the only one. Growth, inflation, risk "
                         "mood and trade all pull on a currency too.", show="A big driver, not the only one"),
                dict(say="Earning the rate gap is called carry trading, and it has its own lesson. Today the focus is the "
                         "central banks that set those rates.", show="Carry trading: its own lesson"),
            ]),
            dict(id="gap", chapter="The interest rate gap", kind="cards", fixed=True,
                 heading="The rate gap (made-up example rates)", segs=[
                     dict(say="A currency pair has two currencies, so what matters is the gap between their two "
                              "interest rates. Traders call it the interest rate differential.",
                          show="Two currencies, two rates: the gap"),
                     dict(say="Here are made-up example rates, not today's rates. Country A pays four percent. "
                              "Country B pays one and a half percent.",
                          show="Example: A pays 4%, B pays 1.5%"),
                     dict(say="The gap is four minus one and a half, which is two and a half percentage points, in "
                              "favour of currency A.", show="Gap: 4% − 1.5% = 2.5 points"),
                     dict(say="Now say Country B's central bank starts hinting at rate rises. The gap may shrink in "
                              "the future, and currency B can start rising before anything has changed.",
                          show="Hints of a smaller gap can move price"),
                     dict(say="This gap is also behind the overnight swap you pay or earn, which we cover in lesson "
                              "A-104 on swaps and rollover.", show="The gap also drives swaps (lesson A-104)"),
                     dict(say="Never use the rates in this example as real ones. For current rates, check each central "
                              "bank's own website.", show="Real rates: check the central bank"),
                 ]),
            dict(id="banks1", chapter="Who decides: part 1", kind="compare", fixed=True,
                 heading="Central banks, as of Dec 2026 (1 of 2)",
                 cols=["Currency", "Central bank", "Decisions a year"],
                 rows=[["USD", "Fed (FOMC)", "8"],
                       ["EUR", "ECB Governing Council", "Every six weeks (about 8)"],
                       ["GBP", "Bank of England (MPC)", "8"],
                       ["JPY", "Bank of Japan Policy Board", "8 (two-day meetings)"]],
                 segs=[
                     dict(rows=0, say="Each major currency has a central bank, and a small group inside it votes on "
                                      "interest rates. Here's who decides, as of December twenty twenty six."),
                     dict(rows=1, say="The US dollar: the Federal Reserve. Its Federal Open Market Committee, the "
                                      "FOMC, has eight scheduled meetings a year."),
                     dict(rows=2, say="The euro: the European Central Bank's Governing Council. It makes monetary "
                                      "policy decisions every six weeks, so about eight a year."),
                     dict(rows=3, say="The British pound: the Bank of England's Monetary Policy Committee, with eight "
                                      "decisions a year."),
                     dict(rows=4, say="The Japanese yen: the Bank of Japan's Policy Board, at eight Monetary Policy "
                                      "Meetings a year. Each meeting lasts two days."),
                 ]),
            dict(id="banks2", chapter="Who decides: part 2", kind="compare", fixed=True,
                 heading="Central banks, as of Dec 2026 (2 of 2)",
                 cols=["Currency", "Central bank", "Decisions a year"],
                 rows=[["CHF", "Swiss National Bank", "4 (Mar, Jun, Sep, Dec)"],
                       ["AUD", "RBA Monetary Policy Board", "8 (since 2024)"],
                       ["CAD", "Bank of Canada", "8 fixed dates"],
                       ["NZD", "RBNZ Monetary Policy Committee", "7 in 2026, 8 from 2027"]],
                 segs=[
                     dict(rows=0, say="And the other four major currencies."),
                     dict(rows=1, say="The Swiss franc: the Swiss National Bank holds four quarterly assessments, in "
                                      "March, June, September and December."),
                     dict(rows=2, say="The Australian dollar: the Reserve Bank of Australia's Monetary Policy Board, "
                                      "with eight meetings a year since twenty twenty four."),
                     dict(rows=3, say="The Canadian dollar: the Bank of Canada, on eight fixed dates a year."),
                     dict(rows=4, say="The New Zealand dollar: the Reserve Bank of New Zealand. Seven decisions in "
                                      "twenty twenty six, and eight from twenty twenty seven."),
                     dict(rows=4, say="Every one of these banks can also act at an unscheduled meeting if something "
                                      "big happens. For exact dates, always check the bank's own calendar."),
                 ]),
            dict(id="hawk", chapter="Hawkish vs dovish", kind="compare", heading="Hawkish vs dovish",
                 cols=["", "Hawkish", "Dovish"],
                 rows=[["Leans toward", "Higher rates, or holding them high", "Lower rates, or cutting soon"],
                       ["Main worry", "Inflation running too hot", "Weak growth or jobs"],
                       ["Typical words", "Vigilant, further tightening", "Patient, support, easing"],
                       ["Common reaction", "The currency tends to rise", "The currency tends to fall"]],
                 segs=[
                     dict(rows=0, say="Traders describe central banks with two bird words: hawkish and dovish."),
                     dict(rows=1, say="A hawkish bank leans toward higher rates, or keeping them high. A dovish bank "
                                      "leans toward lower rates."),
                     dict(rows=2, say="Hawks worry most about inflation running too hot. Doves worry more about weak "
                                      "growth and jobs."),
                     dict(rows=3, say="You can often hear it in the words. Phrases like further tightening sound "
                                      "hawkish. Words like patient and support sound dovish."),
                     dict(rows=4, say="A more hawkish tone than expected tends to lift the currency. A more dovish tone "
                                      "tends to weigh on it. Tends to, not always."),
                 ]),
            dict(id="sides", chapter="Two banks, one pair", kind="compare", heading="Two banks, one pair: EUR/USD",
                 cols=["Fed (USD side)", "ECB (EUR side)", "Pressure on EUR/USD"],
                 rows=[["More hawkish than expected", "More dovish than expected", "Down: both push the same way"],
                       ["More dovish than expected", "More hawkish than expected", "Up: both push the same way"],
                       ["More hawkish than expected", "More hawkish than expected", "Mixed: they can cancel out"],
                       ["As expected", "As expected", "Often small: little new news"]],
                 segs=[
                     dict(rows=0, say="Remember, every pair has two central banks behind it. Let's use EUR/USD, with "
                                      "the Fed on the dollar side and the ECB on the euro side."),
                     dict(rows=1, say="If the Fed sounds more hawkish than expected and the ECB more dovish, both push "
                                      "EUR/USD down. The dollar side gets stronger, the euro side weaker."),
                     dict(rows=2, say="Flip it, and both push the pair up."),
                     dict(rows=3, say="If both banks surprise in the same direction, the effects can cancel out, and the "
                                      "pair may go nowhere."),
                     dict(rows=4, say="And if both do exactly what was expected, there's often little new news, so the "
                                      "move can be small. These are tendencies, not rules."),
                 ]),
            dict(id="expect", chapter="Expectations matter most", kind="cards", heading="Expectations matter most",
                 segs=[
                     dict(say="Here's the part that surprises most new traders. The market moves on expectations, not "
                              "just on decisions.", show="Markets move on expectations"),
                     dict(say="Long before a meeting, traders and big banks form a view of what the central bank will "
                              "do. That view is already in the price.", show="The expected decision is in the price"),
                     dict(say="So if a rate rise was fully expected and it happens, price may barely move. Nothing new "
                              "was learned.", show="Expected decision: often a small move"),
                     dict(say="What moves price is the surprise: a bigger or smaller change than expected, or a change "
                              "in the bank's hints about the future.", show="The surprise moves price"),
                     dict(say="That's why traders listen closely to the statement and the press conference, not just "
                              "the headline number.", show="Listen to the hints, not just the number"),
                 ]),
            dict(id="priced", chapter="Priced in", kind="pattern", path=_PRICED, noise=0.010,
                 heading="PRICED IN (EXAMPLE)",
                 marks=[_ROOM,
                        {"kind": "arrow", "at": 21, "where": "high", "text": "DECISION DAY", "dx": -6.0, "dy": 0.06,
                         "color": "accent", "phase": 2}],
                 segs=[
                     dict(upto=22, phase=1,
                          say="Here's an illustrative example chart. For weeks the market expects a rate rise, and the "
                              "currency drifts higher as traders position for it."),
                     dict(upto=22, phase=2,
                          say="Decision day arrives. The bank raises rates, exactly as expected."),
                     dict(upto=31, phase=2,
                          say="And the currency falls. The good news was already in the price, so some traders take "
                              "their profit. People call this buy the rumour, sell the fact."),
                     dict(upto=31, phase=2,
                          say="On another day, the same decision could send price higher. The lesson isn't a rule. It's "
                              "that the reaction depends on what was expected."),
                 ]),
            dict(id="day", chapter="A Fed decision day", kind="flow", fixed=True, heading="A Fed decision day (ET)",
                 nodes=[("Statement", "2:00 pm ET"), ("Press talk", "2:30 pm ET"), ("Reaction", "Fast, can whipsaw"),
                        ("Minutes", "3 weeks later")],
                 segs=[
                     dict(upto=0, say="Let's walk through one example of a decision day: the Fed. The FOMC statement "
                                      "comes out at two p.m. Eastern Time."),
                     dict(upto=1, say="At two thirty p.m. Eastern, the Fed Chair holds a press conference and answers "
                                      "questions."),
                     dict(upto=2, say="The market reacts to both. Price can jump one way on the statement, then reverse "
                                      "during the press conference."),
                     dict(upto=3, say="Three weeks after each decision, the Fed publishes the minutes, a detailed record "
                                      "of the discussion. They can move markets too."),
                     dict(upto=3, note="Times as of Dec 2026. Check the Fed's calendar.",
                          say="Those times are as of December twenty twenty six. Other central banks use their own "
                              "times, so check each bank's calendar. We cover news days fully in the next lesson."),
                 ]),
            dict(id="tools", chapter="Tools beyond rates", kind="cards", heading="Tools beyond rates", segs=[
                dict(say="The rate decision is the main tool, but central banks have others, and each one can move a "
                         "currency.", show="More than one tool"),
                dict(say="Forward guidance. That's the bank telling you what it expects to do next. A single sentence "
                         "about future rates can move price more than the decision itself.", show="Forward guidance: hints about the future"),
                dict(say="The balance sheet. Some banks buy bonds to push long term rates down, and later shrink those "
                         "holdings. You'll hear these called Q E and Q T.", show="Buying or shrinking bond holdings"),
                dict(say="Intervention. Sometimes a government or central bank buys or sells its own currency directly "
                         "to slow a move. It's rare, and it can cause very sharp swings.", show="Rare: direct currency intervention"),
                dict(say="You don't need to master these tools. Just know that a quiet rate decision can still bring a "
                         "loud message.", show="A quiet decision can carry a loud message"),
            ]),
            dict(id="drivers", chapter="Other big drivers", kind="cards", heading="Other big drivers", segs=[
                dict(say="Rates sit at the centre, but central banks react to data. So the data moves currencies too.",
                     show="Central banks react to data"),
                dict(say="Inflation. Hotter inflation can push a bank toward higher rates, which can lift the "
                         "currency.", show="Inflation: hotter can mean higher rates"),
                dict(say="Jobs and growth. A strong economy gives a bank room to keep rates high. A weak one pushes "
                         "toward cuts.", show="Jobs and growth"),
                dict(say="Risk mood. In fearful markets, some currencies have tended to rise as safe havens. We look "
                         "at this in the intermarket lesson.", show="Risk mood: safe havens"),
                dict(say="Trade and commodities. Some currencies tend to follow the prices of what their country "
                         "sells abroad. These are tendencies, and they change.", show="Trade and commodity prices"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Now the common mistakes with central bank trading.", show=None),
                dict(say="Trading the headline alone. A rate rise doesn't mean the currency must go up. Compare it "
                         "with what was expected.", show="1. Trading the headline alone"),
                dict(say="Using old rates. Rates change. Never rely on a number from an old video or article. Check "
                         "the bank's website.", show="2. Using old or remembered rates"),
                dict(say="Holding a big position through the decision. Price can jump past your stop, so the loss can "
                         "be bigger than planned.", show="3. Big size through the decision"),
                dict(say="Thinking one driver explains everything. Two currencies, two central banks, plus risk mood. "
                         "Look at both sides of the pair.", show="4. Watching only one side of the pair"),
                dict(say="Trusting confident forecasts. Nobody knows the next decision for sure, and the reaction is "
                         "even harder to predict.", show="5. Trusting confident forecasts"),
            ]),
            dict(id="routine", chapter="A central bank routine", kind="flow", heading="A central bank routine",
                 nodes=[("Calendar", "Mark the dates"), ("Both sides", "Two banks"), ("Expected", "What's priced in?"),
                        ("Plan", "Size or stay out"), ("Review", "Note the reaction")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine to practise. First, at the start of each week, mark the "
                                      "central bank dates for the currencies you trade."),
                     dict(upto=1, say="Second, remember a pair has two currencies. Know both central banks, and which "
                                      "one is meeting."),
                     dict(upto=2, say="Third, find out what the market expects. Financial news usually reports it before "
                                      "the meeting."),
                     dict(upto=3, say="Fourth, decide your plan before the event: smaller size, no new trades, or no "
                                      "change. This is education, not financial advice."),
                     dict(upto=4, say="Fifth, after the event, write down what was expected, what happened, and how price "
                                      "reacted. Over time you'll see patterns in your own notes."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="How many scheduled FOMC meetings does the Fed hold a year?",
                          options=["4", "8", "12"], answer=1, tag="WHO DECIDES"),
                     dict(text="A central bank sounds 'hawkish'. What does it lean toward?",
                          options=["Lower rates", "Higher rates", "No decisions"], answer=1, tag="HAWK OR DOVE"),
                     dict(text="Example rates: country A 4%, country B 1.5%. What's the gap?",
                          options=["2.5 points", "5.5 points", "1.5 points"], answer=0, tag="THE RATE GAP"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. How many scheduled FOMC meetings does the Fed hold a year? A, "
                             "four. B, eight. Or C, twelve.",
                          "The answer is B, eight.",
                          "The FOMC has eight scheduled meetings a year, and it can add unscheduled ones if needed.") +
                       _q(1, "Question two. A central bank sounds hawkish. What does it lean toward? A, lower rates. B, "
                             "higher rates. Or C, no decisions at all.",
                          "The answer is B, higher rates.",
                          "Hawkish means leaning toward higher rates, or keeping them high, usually because of "
                          "inflation worries.") +
                       _q(2, "Question three. With made-up example rates, country A pays four percent and country B pays "
                             "one and a half percent. What's the gap? A, two and a half points. B, five and a half. Or "
                             "C, one and a half.",
                          "The answer is A, two and a half points.",
                          "Four minus one and a half is two and a half percentage points, in favour of currency A.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="Interest rates are one of the biggest drivers of currencies, and the gap between two rates "
                         "matters most.", show="Rates, and the gap between two rates"),
                dict(say="Each major currency has a central bank. Most hold about eight scheduled decisions a year. "
                         "The Swiss National Bank holds four.", show="Most banks: about 8 decisions a year"),
                dict(say="Hawkish leans toward higher rates. Dovish leans toward lower rates.",
                     show="Hawkish = higher, dovish = lower"),
                dict(say="Price moves on surprises. The expected decision is often already priced in.",
                     show="Surprises move price, not the expected"),
                dict(say="Never use old rates. Check each central bank's calendar and website.",
                     show="Check the bank's own calendar"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next in the forex series: News Days: The Economic Calendar and Event Risk. We'll look at jobs "
                         "reports, inflation data and decision days, and how to protect yourself.",
                     show="Next: News Days and Event Risk"),
                dict(say="You'll find it in the Forex Trading: Beginner to Advanced playlist.",
                     show="Playlist: Forex Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-106  (topic 545)
    "a106_news_days_event_risk": dict(
        code="A-106", track="A", topics=[545], playlist=FOREX,
        title="News Days: The Economic Calendar and Event Risk",
        titles=["Forex News Days: How to Read the Economic Calendar (NFP, CPI, FOMC) - Forex Lesson 11",
                "Trading Around News: Spreads, Slippage and Event Risk Explained With Example Numbers",
                "NFP, CPI and Fed Days in Forex: What Happens to Price and How to Protect Your Account"],
        thumb=("NEWS DAYS", "NFP · CPI · FOMC", "EVENT RISK"), thumb_tag="FOREX LESSON 11",
        thumb_setup="fakeout", panel_tag="FOREX\nlesson 11",
        level="Forex Trading - lesson 11", seo_setup=None,
        extra_tags=["economic calendar forex", "forex news trading", "nfp forex", "cpi forex",
                    "fomc forex", "event risk", "spread widening news", "slippage forex",
                    "forex for intermediate traders"],
        hashtags=["#forex", "#economiccalendar", "#nfp", "#forextrading"],
        summary=("Lesson 11 of the Forex Trading: Beginner to Advanced playlist of the ShinobiMaster Trading "
                 "Academy. Learn how to read an economic calendar, which US releases move forex the most (the jobs "
                 "report and CPI at 8:30 am ET, the FOMC statement at 2:00 pm ET), why the surprise against the "
                 "forecast matters, and what news does to spreads and stop fills, worked in pips and dollars with "
                 "example numbers. Release dates move, so check the BLS schedule and the Fed's calendar. "
                 "Not financial advice."),
        objectives=["What the economic calendar shows, and impact levels",
                    "The big US releases and their times in ET",
                    "Forecast vs actual: why the surprise moves price",
                    "What a news spike and a whipsaw look like",
                    "Wider spreads and stop slippage, in example numbers",
                    "Three ways to handle news, a routine and a quiz"],
        facts_checked=_FC,
        sources=[("BLS - Release dissemination policy (8:30 a.m. ET)", "https://www.bls.gov/about-bls/dissemination.htm"),
                 ("BLS - Employment Situation FAQ (release timing)", "https://stats.bls.gov/web/empsit/cesfaq.htm"),
                 ("Federal Reserve - December 2026 calendar", "https://www.federalreserve.gov/newsevents/2026-december.htm"),
                 ("Federal Reserve - FOMC meeting calendars",
                  "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"),
                 ("OANDA US - Forex hours of operation", "https://www.oanda.com/us-en/trading/hours-of-operation/"),
                 ("BIS - Triennial Survey 2025 commentary", "https://www.bis.org/publications/202509-commentary-otc-derivatives")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_NEWS, noise=0.006, marks=[_ROOM],
                 segs=[
                     dict(upto=18, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="For an hour the market barely moves. Small candles, tight spreads, nothing happening."),
                     dict(upto=22, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Then one number is published, and price jumps about fifty pips up, then more than a "
                              "hundred pips down, in a few minutes."),
                     dict(upto=33, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the forex series. Today is all about news days: the economic calendar, "
                              "the releases that move currencies, and how to protect your account when they hit."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's what we'll cover.", show=None),
                dict(say="First, what an economic calendar is, and how to read its impact levels.",
                     show="The economic calendar and impact levels"),
                dict(say="Then the big US releases, and the times they come out.",
                     show="The big US releases and their times"),
                dict(say="Next, why the surprise against the forecast matters more than the number itself.",
                     show="Forecast vs actual: the surprise"),
                dict(say="Then what news does to price, to spreads and to your stop, with example numbers.",
                     show="Spikes, spreads and slippage"),
                dict(say="And finally, three ways to handle news, a routine, and a quiz.",
                     show="How to handle news, a routine, a quiz"),
            ]),
            dict(id="calendar", chapter="The economic calendar", kind="cards", heading="The economic calendar",
                 segs=[
                     dict(say="An economic calendar is a list of scheduled reports and events, with the date, the time, "
                              "and the country.", show="Scheduled reports: date, time, country"),
                     dict(say="Most broker platforms and financial news sites have one for free. Set it to your own "
                              "time zone, or to New York time, so you're not off by hours.",
                          show="Set it to your time zone"),
                     dict(say="Each line usually shows three numbers: the previous result, the forecast, and, once it's "
                              "out, the actual result.", show="Previous, forecast, actual"),
                     dict(say="The forecast is the average guess of economists. It's what the market expects, so it's "
                              "already in the price.", show="Forecast = what the market expects"),
                     dict(say="Many calendars also rate each event by expected impact, often with colours or stars. "
                              "That's the calendar's opinion, not a law.", show="Impact ratings are a guide only"),
                 ]),
            dict(id="impact", chapter="Impact levels", kind="compare", heading="Impact levels (a rough guide)",
                 cols=["", "Examples", "What to expect"],
                 rows=[["High impact", "Jobs report, inflation, rate decisions", "Big, fast moves; wide spreads"],
                       ["Medium impact", "Retail sales, business surveys", "Moves that can be sharp but short"],
                       ["Low impact", "Smaller regional or minor data", "Often little reaction"],
                       ["Surprise events", "Unscheduled speeches, shocks", "Not on any calendar at all"]],
                 segs=[
                     dict(rows=0, say="Here's a rough guide to impact levels."),
                     dict(rows=1, say="High impact events are the ones that can move a pair dozens of pips in minutes: "
                                      "the jobs report, inflation data and interest rate decisions."),
                     dict(rows=2, say="Medium impact events, like retail sales or business surveys, can cause a sharp "
                                      "move that often fades quickly."),
                     dict(rows=3, say="Low impact events often pass with little reaction, unless the number is a big "
                                      "surprise."),
                     dict(rows=4, say="And some of the biggest moves aren't on the calendar at all: surprise speeches, "
                                      "political news, or shocks. That's why you always trade with a stop."),
                 ]),
            dict(id="us", chapter="The big US releases", kind="compare", fixed=True,
                 heading="Big US releases (ET, Dec 2026)",
                 cols=["Release", "Time (ET)", "When"],
                 rows=[["Jobs report (NFP)", "8:30 am", "Usually the first Friday of the month"],
                       ["CPI (inflation)", "8:30 am", "Monthly; check the BLS schedule"],
                       ["FOMC statement", "2:00 pm", "8 scheduled meetings a year"],
                       ["Fed Chair press conference", "2:30 pm", "Right after the statement"],
                       ["FOMC minutes", "Varies", "Three weeks after each decision"]],
                 segs=[
                     dict(rows=0, say="Because the US dollar is on one side of most forex trades, US releases matter "
                                      "for almost every major pair. Here are the big ones, in Eastern Time."),
                     dict(rows=1, say="The jobs report, called the Employment Situation, includes non-farm payrolls, or "
                                      "N F P. It comes out at eight thirty a.m. Eastern, usually on the first Friday of "
                                      "the month."),
                     dict(rows=2, say="The consumer price index, or C P I, is the main inflation report. It's also "
                                      "released at eight thirty a.m. Eastern."),
                     dict(rows=3, say="On Fed decision days, the FOMC statement comes out at two p.m. Eastern."),
                     dict(rows=4, say="The Fed Chair's press conference starts at two thirty p.m. Eastern."),
                     dict(rows=5, say="And the minutes of each meeting come three weeks after the decision. Dates move, "
                                      "so always check the Bureau of Labor Statistics schedule and the Fed's calendar."),
                 ]),
            dict(id="nfp", chapter="The jobs report", kind="cards", fixed=True, heading="The jobs report (NFP)", segs=[
                dict(say="The jobs report is often the most watched release of the month in forex.",
                     show="Often the most watched release"),
                dict(say="Its headline number is non-farm payrolls: how many jobs the US economy added or lost last "
                         "month, outside farming.", show="NFP: jobs added or lost last month"),
                dict(say="It also includes the unemployment rate and average hourly earnings, which is a clue about "
                         "wage inflation.", show="Also: unemployment and wages"),
                dict(say="It's usually on the first Friday of the month, at eight thirty a.m. Eastern. But not always. "
                         "The rule is the third Friday after the survey week, and holidays or shutdowns can shift it.",
                     show="Usually the first Friday, 8:30 am ET"),
                dict(say="So don't assume the date. Check the Bureau of Labor Statistics release schedule.",
                     show="Check the BLS schedule for the date"),
            ]),
            dict(id="cpi", chapter="Inflation: CPI", kind="cards", fixed=True, heading="Inflation: CPI", segs=[
                dict(say="C P I, the consumer price index, measures how fast the prices people pay are rising.",
                     show="CPI: how fast consumer prices rise"),
                dict(say="Why does forex care? Because central banks fight inflation with interest rates, as we saw in "
                         "the last lesson.", show="Inflation shapes rate decisions"),
                dict(say="A hotter number than expected can make traders expect higher rates, which tends to lift the "
                         "currency. A cooler number can do the opposite.", show="Hotter than expected: currency can rise"),
                dict(say="In the US it comes out at eight thirty a.m. Eastern. Other countries publish their own "
                         "inflation reports at their own times.", show="US CPI: 8:30 am ET"),
                dict(say="Every major currency has its own big releases. If you trade the pound, the yen or the "
                         "Australian dollar, add those countries to your calendar too.",
                     show="Add the other country's releases too"),
            ]),
            dict(id="surprise", chapter="Forecast vs actual", kind="compare", fixed=True,
                 heading="Forecast vs actual (made up)",
                 cols=["Forecast", "Actual", "Surprise", "First reaction"],
                 rows=[["+150,000 jobs", "+250,000 jobs", "Much stronger", "USD tends to rise"],
                       ["+150,000 jobs", "+40,000 jobs", "Much weaker", "USD tends to fall"],
                       ["+150,000 jobs", "+155,000 jobs", "Close to forecast", "Often a smaller move"]],
                 segs=[
                     dict(rows=0, say="Here's how traders read a release, using made-up numbers, not real data. Say "
                                      "the forecast is one hundred fifty thousand new jobs."),
                     dict(rows=1, say="The actual is two hundred fifty thousand. That's much stronger than expected. "
                                      "The dollar tends to rise, because higher rates look more likely."),
                     dict(rows=2, say="Now the actual is forty thousand. Much weaker than expected. The dollar tends "
                                      "to fall."),
                     dict(rows=3, say="And if the actual is one hundred fifty five thousand, close to the forecast, "
                                      "there's little surprise, and the move is often smaller."),
                     dict(rows=3, say="Two warnings. First, the market reads the whole report, including wages and "
                                      "revisions to older months. Second, the first move often reverses. Tends to is not "
                                      "always."),
                 ]),
            dict(id="spike", chapter="A news spike", kind="pattern", path=_NEWS, noise=0.006,
                 heading="A NEWS SPIKE (EXAMPLE)",
                 marks=[_ROOM,
                        {"kind": "zone", "y0": _p(1.0990), "y1": _p(1.1006), "x0": 0, "x1": 18,
                         "label": "QUIET BEFORE", "color": "muted", "phase": 1},
                        {"kind": "arrow", "at": 19, "where": "high", "text": "THE RELEASE", "dx": 5.0, "dy": 0.04,
                         "color": "accent", "phase": 2},
                        {"kind": "arrow", "at": 21, "where": "low", "text": "WHIPSAW", "dx": 5.0, "dy": -0.03,
                         "color": "stop", "phase": 3}],
                 segs=[
                     dict(upto=18, phase=1,
                          say="Here's an illustrative example chart on a short timeframe. Before a big release, price "
                              "often goes quiet. Many traders wait."),
                     dict(upto=20, phase=2,
                          say="The number comes out, and price jumps up in a single candle."),
                     dict(upto=22, phase=3,
                          say="Then it reverses hard and drops far below where it started. This back-and-forth is "
                              "called a whipsaw. Traders who chased the first move can be stopped out on both sides."),
                     dict(upto=33, phase=3,
                          say="After the storm, price settles down and moves at a calmer pace. Many traders prefer to wait for this "
                              "part, when the picture is clearer."),
                 ]),
            dict(id="spreads", chapter="Spreads widen", kind="cards", fixed=True,
                 heading="Spreads widen (example numbers)", segs=[
                     dict(say="We covered the spread in our Start Here lessons. It's the gap between the bid and the ask, and "
                              "it's a cost you pay on every trade.", show="The spread: a cost on every trade"),
                     dict(say="Around big news, many market makers step back, and spreads can widen sharply for a few "
                              "seconds or minutes.", show="News: spreads can widen sharply"),
                     dict(say="Example numbers only. A normal spread of one pip on ten thousand units costs about one "
                              "dollar on EUR/USD.", show="Normal: 1 pip × $1 = $1"),
                     dict(say="If the spread widens to eight pips at the release, the same trade costs about eight "
                              "dollars, just to get in.", show="At the release: 8 pips × $1 = $8"),
                     dict(say="Wider spreads can also trigger stops and pending orders even when the chart price barely "
                              "touches them. Real spreads depend on your broker, so check them.",
                          show="Wide spreads can trigger stops"),
                 ]),
            dict(id="slip", chapter="Slippage on your stop", kind="cards", fixed=True,
                 heading="Stop slippage (example numbers)", segs=[
                     dict(say="Slippage is when your order fills at a worse price than you asked for. On news, it can be "
                              "large.", show="Slippage: a worse fill than planned"),
                     dict(say="Example numbers only. You buy ten thousand units of EUR/USD at one point zero nine eight "
                              "zero, with a stop at one point zero nine five zero. That's thirty pips.",
                          show="Buy 1.0980, stop 1.0950 = 30 pips"),
                     dict(say="At ten thousand units, one pip is worth about one dollar, so the planned loss is thirty "
                              "dollars.", show="Planned loss: 30 × $1 = $30"),
                     dict(say="The news hits, and price falls straight through your stop. Your stop becomes a market "
                              "order, and it fills at one point zero nine three eight, twelve pips worse.",
                          show="Filled at 1.0938: 12 pips of slippage"),
                     dict(say="Your real loss is forty two pips, about forty two dollars. That's forty percent more than "
                              "planned. A stop limits risk, but on news it's not an exact price.",
                          show="Real loss: 42 × $1 = $42"),
                 ]),
            dict(id="weekend", chapter="Weekend gaps", kind="cards", heading="Weekend gaps", segs=[
                dict(say="One more kind of event risk: the weekend.", show=None),
                dict(say="The retail forex week runs about from Sunday at five p.m. to Friday at five p.m. New York "
                         "time. Check your platform's clock for the exact hours.", show="About Sun 5 pm to Fri 5 pm ET"),
                dict(say="If big news breaks while the market is closed, the first price on Sunday can be far from "
                         "Friday's close. That jump is called a gap.", show="Weekend news can cause a gap"),
                dict(say="Your stop can't fill inside a gap. It fills at the first available price, which can be much "
                         "worse.", show="Stops fill at the first price after a gap"),
                dict(say="So before the weekend, ask yourself whether you're happy to hold that position through two "
                         "days you can't trade.", show="Decide before Friday's close"),
            ]),
            dict(id="ways", chapter="Three ways to handle news", kind="compare", heading="Three ways to handle news",
                 cols=["", "How it works", "The trade-off"],
                 rows=[["Stay flat", "No open trades around the release", "You miss some moves"],
                       ["Reduce size", "Smaller trade, wider stop, same $ risk", "Slippage can still exceed plan"],
                       ["Trade after", "Wait for the dust to settle", "Price may already have moved"]],
                 segs=[
                     dict(rows=0, say="So how do traders handle news? Here are three common approaches. None is right "
                                      "for everyone."),
                     dict(rows=1, say="One: stay flat. Close or avoid trades a while before a high impact release, and "
                                      "come back after. Simple, and it avoids the spike, but you miss some moves."),
                     dict(rows=2, say="Two: reduce size. If you hold a trade through news, make it smaller, so even a "
                                      "bad fill fits your plan. Slippage can still be bigger than you expect."),
                     dict(rows=3, say="Three: trade after the release. Wait for the first wild minutes to pass, then "
                                      "look for a normal setup with normal spreads. This is education, not financial "
                                      "advice."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Now the common news day mistakes.", show=None),
                dict(say="Not checking the calendar. Many surprise losses happen because a trader didn't know a big "
                         "release was due.", show="1. Not checking the calendar"),
                dict(say="Chasing the first candle. The first move is fast and often reverses.",
                     show="2. Chasing the first candle"),
                dict(say="Trusting a tight stop on news. Slippage and wide spreads can make the real loss far bigger.",
                     show="3. Trusting a tight stop on news"),
                dict(say="Using the wrong time zone. A release at eight thirty a.m. Eastern is a different hour where "
                         "you live, and it shifts with daylight saving time.", show="4. The wrong time zone"),
                dict(say="Forgetting the other currency. A pair has two countries, and both have their own calendar.",
                     show="5. Forgetting the other country"),
            ]),
            dict(id="routine", chapter="A news day routine", kind="flow", heading="A news day routine",
                 nodes=[("Week", "Check the calendar"), ("Mark", "High impact times"), ("Decide", "Flat, small, after"),
                        ("Check", "Spreads and stops"), ("Review", "Note what happened")],
                 segs=[
                     dict(upto=0, say="Here's a routine to practise. On Sunday or Monday, check the calendar for the "
                                      "whole week, for both currencies in each pair you trade."),
                     dict(upto=1, say="Mark the high impact releases, with their times in your own time zone."),
                     dict(upto=2, say="Decide your plan in advance for each one: stay flat, trade smaller, or wait until "
                                      "after. Decide before, not during."),
                     dict(upto=3, say="If you do hold a trade, check your broker's spreads around news, and size the "
                                      "trade so a worse fill still fits your risk."),
                     dict(upto=4, say="After the release, write down the forecast, the actual, and how price reacted. "
                                      "Practise this on a demo account first."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="At what time (ET) are the US jobs report and CPI released?",
                          options=["8:30 am", "2:00 pm", "5:00 pm"], answer=0, tag="RELEASE TIMES"),
                     dict(text="Stop planned 30 pips, filled 12 pips worse. $1 a pip. Real loss?",
                          options=["$30", "$42", "$18"], answer=1, tag="DO THE MATH"),
                     dict(text="Forecast +150,000 jobs, actual +250,000. What's the surprise?",
                          options=["Weaker", "Stronger", "No surprise"], answer=1, tag="FORECAST VS ACTUAL"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. At what time, Eastern Time, are the US jobs report and C P I "
                             "released? A, eight thirty a.m. B, two p.m. Or C, five p.m.",
                          "The answer is A, eight thirty a.m. Eastern.",
                          "Both are major Bureau of Labor Statistics releases at eight thirty a.m. Eastern. Two p.m. is "
                          "the FOMC statement on Fed decision days.") +
                       _q(1, "Question two. Your stop was planned at thirty pips, but on news it fills twelve pips "
                             "worse. Each pip is worth one dollar. What's the real loss? A, thirty dollars. B, forty two "
                             "dollars. Or C, eighteen dollars.",
                          "The answer is B, forty two dollars.",
                          "Thirty planned pips plus twelve pips of slippage is forty two pips, at one dollar each.") +
                       _q(2, "Question three. With made-up numbers, the forecast is one hundred fifty thousand jobs, and "
                             "the actual is two hundred fifty thousand. What's the surprise? A, weaker. B, stronger. Or "
                             "C, no surprise.",
                          "The answer is B, stronger than expected.",
                          "The actual beat the forecast by one hundred thousand jobs. The first reaction often favours "
                          "the dollar, but it can reverse.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="The economic calendar shows scheduled releases, with the forecast and the actual.",
                     show="The calendar: forecast vs actual"),
                dict(say="Big US releases: the jobs report and C P I at eight thirty a.m. Eastern, the FOMC statement at "
                         "two p.m.", show="NFP and CPI 8:30 am ET, FOMC 2:00 pm ET"),
                dict(say="The surprise against the forecast moves price, and the first move often reverses.",
                     show="The surprise moves price"),
                dict(say="News brings wider spreads and slippage, so the real loss can be bigger than planned.",
                     show="Wider spreads and slippage"),
                dict(say="Plan before the release: stay flat, trade smaller, or wait until after.",
                     show="Plan before: flat, smaller or after"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next in the forex series: Currency Correlations and the US Dollar Index. Why some pairs move "
                         "together, and what the dollar index really measures.",
                     show="Next: Correlations and the Dollar Index"),
                dict(say="You'll find it in the Forex Trading: Beginner to Advanced playlist.",
                     show="Playlist: Forex Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-107  (topic 546)
    "a107_correlations_dollar_index": dict(
        code="A-107", track="A", topics=[546], playlist=FOREX,
        title="Currency Correlations and the US Dollar Index",
        titles=["Currency Correlations and the US Dollar Index (DXY) Explained - Forex Lesson 12",
                "Why Forex Pairs Move Together: Correlation, Hidden Double Risk and the DXY Weights",
                "What the Dollar Index Really Measures (EUR 57.6%) and How Correlations Can Break"],
        thumb=("CORRELATIONS", "+ THE DOLLAR", "INDEX (DXY)"), thumb_tag="FOREX LESSON 12",
        thumb_setup="trendline", panel_tag="FOREX\nlesson 12",
        level="Forex Trading - lesson 12", seo_setup=None,
        extra_tags=["currency correlation", "forex correlation", "us dollar index", "dxy explained",
                    "dxy weights", "dollar index euro weight", "correlated forex pairs", "forex risk exposure",
                    "forex for intermediate traders"],
        hashtags=["#forex", "#dxy", "#currencycorrelation", "#forextrading"],
        summary=("Lesson 12 of the Forex Trading: Beginner to Advanced playlist of the ShinobiMaster Trading "
                 "Academy. Learn what correlation means from minus one to plus one, why pairs that share a currency "
                 "tend to move together, how two trades can quietly become one bigger bet, and what the ICE US "
                 "Dollar Index (DXY) measures: six currencies with fixed weights, the euro at 57.6%. Correlations are "
                 "tendencies that change, not rules. Example numbers only. Not financial advice."),
        objectives=["What correlation means, from minus one to plus one",
                    "Why pairs that share a currency move together",
                    "Hidden double risk, in example numbers",
                    "The US Dollar Index: six currencies and their weights",
                    "What the dollar index leaves out, and using it as a guide",
                    "Why correlations change, a routine and a quiz"],
        facts_checked=_FC,
        sources=[("ICE - Managing US dollar risk (USDX)",
                  "https://www.ice.com/insights/indexation-and-etfs/managing-us-dollar-risk-in-uncertain-times"),
                 ("ICE - US Dollar Index brochure", "https://www.ice.com/publicdocs/ICE_USDX_Brochure.pdf"),
                 ("BIS - Triennial Survey 2025 commentary", "https://www.bis.org/publications/202509-commentary-otc-derivatives"),
                 ("BIS Quarterly Review Dec 2025 - Global FX markets",
                  "https://www.bis.org/publications/qr-202512/global-fx-markets-when-hedging-takes-centre-stage"),
                 ("IMF Working Paper 13/8 - Safe haven currencies", "https://www.imf.org/external/pubs/ft/wp/2013/wp1308.pdf")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_EURUP, noise=0.012, marks=[_ROOM],
                 segs=[
                     dict(upto=22, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="You open two trades on two different pairs. Two separate ideas, two separate stops. Or "
                              "so you think."),
                     dict(upto=35, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="But one piece of dollar news can hit both trades at the same moment, because underneath, "
                              "they can be the same bet."),
                     dict(upto=35, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the forex series. Today: currency correlations, why pairs move together, "
                              "and the US Dollar Index, what it measures and what it leaves out."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what correlation means, on a simple scale from minus one to plus one.",
                     show="Correlation, from −1 to +1"),
                dict(say="Then why pairs that share a currency tend to move together.",
                     show="Why pairs move together"),
                dict(say="Next, hidden double risk: how two trades can become one bigger bet, with example numbers.",
                     show="Hidden double risk"),
                dict(say="Then the US Dollar Index: its six currencies, their weights, and what it leaves out.",
                     show="The US Dollar Index (DXY)"),
                dict(say="And finally, why correlations change, a routine, and a quiz.",
                     show="Correlations change, a routine, a quiz"),
            ]),
            dict(id="what", chapter="What correlation means", kind="cards", heading="What correlation means", segs=[
                dict(say="Correlation measures how two things tend to move together over a period of time.",
                     show="How two prices tend to move together"),
                dict(say="If two pairs usually rise and fall together, they're positively correlated.",
                     show="Together: positive correlation"),
                dict(say="If one usually rises when the other falls, they're negatively correlated.",
                     show="Opposite: negative correlation"),
                dict(say="And if there's no clear link, the correlation is close to zero.",
                     show="No clear link: close to zero"),
                dict(say="Correlation is always measured over a window, like the last month or the last year. "
                         "Change the window, and the number can change a lot.", show="It depends on the time window"),
                dict(say="Two more limits. Correlation doesn't tell you why two prices move together, and it doesn't "
                         "tell you the size. Two pairs can move the same way, but one by much more.",
                     show="It doesn't show why, or how far"),
            ]),
            dict(id="scale", chapter="From −1 to +1", kind="compare", fixed=True, heading="The correlation scale",
                 cols=["Value", "Meaning", "What you'd see"],
                 rows=[["+1", "Perfectly together", "Both lines move up and down as one"],
                       ["+0.7", "Strongly together", "Mostly the same direction"],
                       ["0", "No clear link", "No pattern between them"],
                       ["−0.7", "Strongly opposite", "Mostly opposite directions"],
                       ["−1", "Perfectly opposite", "A mirror image"]],
                 segs=[
                     dict(rows=0, say="Correlation is a number between minus one and plus one. Here's how to read it."),
                     dict(rows=1, say="Plus one means the two move perfectly together. In real markets you almost never "
                                      "see a perfect one."),
                     dict(rows=2, say="Something like plus zero point seven means they mostly move the same way."),
                     dict(rows=3, say="Zero means there's no clear link."),
                     dict(rows=4, say="Minus zero point seven means they mostly move in opposite directions."),
                     dict(rows=5, say="And minus one is a perfect mirror image. These values are examples to explain "
                                      "the scale, not measurements of any real pair."),
                     dict(rows=5, say="One more thing: a strong correlation is not proof that one pair causes the other "
                                      "to move. Often both are reacting to the same news."),
                 ]),
            dict(id="why", chapter="Why pairs move together", kind="cards", fixed=True,
                 heading="Why pairs move together", segs=[
                     dict(say="The biggest reason is simple. Many pairs share a currency, and most share the same one: "
                              "the US dollar.", show="Many pairs share a currency"),
                     dict(say="In the Bank for International Settlements survey of April twenty twenty five, the dollar "
                              "was on one side of about eighty nine percent of all forex trades.",
                          show="USD: on ~89% of trades (BIS, Apr 2025)"),
                     dict(say="So when the dollar gets stronger or weaker across the board, many pairs move at the same "
                              "time.", show="A dollar move moves many pairs"),
                     dict(say="Other links come from geography and trade. The euro and the pound, or the Australian and "
                              "New Zealand dollars, often react to similar news.", show="Neighbours often react alike"),
                     dict(say="And some links come from risk mood, which we look at in the intermarket lesson. All of "
                              "these are tendencies, not rules.", show="Tendencies, not rules"),
                 ]),
            dict(id="direction", chapter="When the dollar rises", kind="compare", fixed=True,
                 heading="If the USD rises (vs each)",
                 cols=["Pair", "Where the USD sits", "The pair moves"],
                 rows=[["EUR/USD", "Quote (second)", "Down"],
                       ["GBP/USD", "Quote (second)", "Down"],
                       ["AUD/USD", "Quote (second)", "Down"],
                       ["USD/JPY", "Base (first)", "Up"],
                       ["USD/CHF", "Base (first)", "Up"],
                       ["USD/CAD", "Base (first)", "Up"]],
                 segs=[
                     dict(rows=0, say="Here's a detail that confuses many traders. A stronger dollar pushes some pairs "
                                      "down and others up. It depends on where the dollar sits in the pair."),
                     dict(rows=1, say="We covered base and quote currencies earlier in the series. In EUR/USD, the "
                                      "dollar is the quote currency. If the dollar rises, EUR/USD falls."),
                     dict(rows=3, say="The same goes for GBP/USD and AUD/USD. A stronger dollar pushes them down."),
                     dict(rows=4, say="But in USD/JPY, the dollar is the base currency. If the dollar rises against the "
                                      "yen, USD/JPY goes up."),
                     dict(rows=6, say="Same for USD/CHF and USD/CAD. So EUR/USD and USD/CHF often move in opposite "
                                      "directions, even though both are really about the dollar."),
                 ]),
            dict(id="double", chapter="Hidden double risk", kind="cards", fixed=True,
                 heading="Hidden double risk (example numbers)", segs=[
                     dict(say="Here's why this matters for risk, with example numbers. Your account is ten thousand "
                              "dollars, and you risk one percent, one hundred dollars, per trade.",
                          show="Account $10,000 · 1% = $100 a trade"),
                     dict(say="You buy EUR/USD, risking one hundred dollars. Then you buy GBP/USD, also risking one "
                              "hundred dollars.", show="Long EUR/USD ($100) + long GBP/USD ($100)"),
                     dict(say="It looks like two trades. But both are bets that the dollar will weaken.",
                          show="Both are bets against the dollar"),
                     dict(say="If strong dollar news hits, both stops can be hit together. That's two hundred dollars, "
                              "or two percent, on what was really one idea.", show="Both stopped: −$200 = −2%"),
                     dict(say="One common fix is to treat closely linked trades as one, and split your normal risk "
                              "between them, for example fifty dollars each.", show="Fix: split the risk, e.g. $50 each"),
                     dict(say="The same works on the winning side. Linked trades tend to win together too, so your "
                              "results swing more than the number of trades suggests. Bigger swings mean bigger "
                              "drawdowns.", show="Linked trades also win together: bigger swings"),
                 ]),
            dict(id="mirror", chapter="Opposite pairs, one bet", kind="cards", fixed=True,
                 heading="Opposite pairs, the same bet", segs=[
                     dict(say="The double risk can also hide in pairs that move in opposite directions.",
                          show="It hides in opposite pairs too"),
                     dict(say="Buying EUR/USD is a bet that the dollar weakens against the euro.",
                          show="Long EUR/USD = dollar down vs euro"),
                     dict(say="Selling USD/CHF is a bet that the dollar weakens against the Swiss franc.",
                          show="Short USD/CHF = dollar down vs franc"),
                     dict(say="One is a buy and one is a sell, but both are the same dollar bet. If the dollar jumps, "
                              "both can lose.", show="A buy and a sell, one dollar bet"),
                     dict(say="So before every new trade, ask one question: which currency am I really buying, and "
                              "which am I really selling?", show="Ask: what am I really buying and selling?"),
                 ]),
            dict(id="dxy", chapter="The US Dollar Index", kind="cards", fixed=True, heading="The US Dollar Index (DXY)",
                 segs=[
                     dict(say="To see what the dollar is doing as a whole, many traders watch the U S Dollar Index, "
                              "run by ICE and often called D X Y.", show="The ICE US Dollar Index, 'DXY'"),
                     dict(say="It measures the dollar against a basket of six currencies, each with a fixed weight. "
                              "The values are combined with a geometric average.",
                          show="USD vs 6 currencies, fixed weights"),
                     dict(say="If the index rises, the dollar is getting stronger against that basket. If it falls, the "
                              "dollar is weakening.", show="Index up = dollar stronger"),
                     dict(say="It started in nineteen seventy three. The basket has changed only once, in January "
                              "nineteen ninety nine, when the euro replaced several older European currencies.",
                          show="Since 1973; changed once, in 1999"),
                     dict(say="When you hear someone say the dollar is up today, they often mean this index. It's a "
                              "quick way to see whether a move is about the dollar itself, or about the other currency "
                              "in your pair.", show="Is it the dollar, or the other currency?"),
                 ]),
            dict(id="weights", chapter="The DXY weights", kind="compare", fixed=True,
                 heading="DXY weights (ICE, fixed)",
                 cols=["Currency", "Weight", "Note"],
                 rows=[["EUR", "57.6%", "Euro: more than the other five together"],
                       ["JPY", "13.6%", "Japanese yen"],
                       ["GBP", "11.9%", "British pound"],
                       ["CAD", "9.1%", "Canadian dollar"],
                       ["SEK", "4.2%", "Swedish krona"],
                       ["CHF", "3.6%", "Swiss franc. The six make 100%"]],
                 segs=[
                     dict(rows=0, say="Here are the six currencies and their fixed weights, from ICE."),
                     dict(rows=1, say="The euro is fifty seven point six percent. That's more than the other five "
                                      "together, which add up to forty two point four percent."),
                     dict(rows=2, say="The Japanese yen is thirteen point six percent."),
                     dict(rows=3, say="The British pound is eleven point nine percent."),
                     dict(rows=4, say="The Canadian dollar is nine point one percent."),
                     dict(rows=6, say="Then the Swedish krona at four point two percent, and the Swiss franc at three "
                                      "point six. Together, one hundred percent."),
                 ]),
            dict(id="misses", chapter="What DXY leaves out", kind="cards", heading="What DXY leaves out", segs=[
                dict(say="Those weights lead to an important teaching point.", show=None),
                dict(say="Because the euro is more than half of it, the dollar index often moves like an upside down "
                         "EUR/USD.", show="DXY: mostly an upside-down EUR/USD"),
                dict(say="It has no Chinese yuan, no Mexican peso, and no Australian dollar. So it can miss what the "
                         "dollar does against those currencies.", show="No CNY, no MXN, no AUD"),
                dict(say="It's also not the same as the Federal Reserve's broad trade weighted dollar index. "
                         "That's a different measure.", show="Not the Fed's broad dollar index"),
                dict(say="So read it as a quick guide to the dollar against Europe and a few others, not a full picture "
                         "of the dollar against the world.", show="A quick guide, not the full picture"),
                dict(say="For example, if you trade AUD/USD, the dollar index leaves out the Australian dollar "
                         "completely. It can rise while your pair moves for its own reasons.",
                     show="AUD/USD trader? AUD isn't in it"),
            ]),
            dict(id="filter", chapter="DXY as a guide", kind="pattern", path=_DXY, noise=0.010,
                 heading="AN EXAMPLE DOLLAR INDEX CHART",
                 marks=[_ROOM,
                        {"kind": "hline", "y": 0.60, "x1": 24, "label": "RANGE LOW", "color": "level", "phase": 1},
                        {"kind": "arrow", "at": 24, "where": "low", "text": "DOLLAR WEAKENS", "dx": -6.0, "dy": 0.12,
                         "color": "accent", "phase": 2}],
                 segs=[
                     dict(upto=22, phase=1,
                          say="Here's an illustrative example chart of a dollar index. For weeks it moves sideways in a "
                              "range."),
                     dict(upto=26, phase=2,
                          say="Then it breaks below the range low. The dollar is weakening against the basket."),
                     dict(upto=35, phase=2,
                          say="Some traders use a move like this as background. If they're looking at a buy on EUR/USD, "
                              "a weakening dollar index supports the idea. A rising one argues against it."),
                     dict(upto=35, phase=2,
                          say="It's a guide, not a signal. The dollar index can't tell you where to enter or where your "
                              "stop belongs. Your chart on the pair still does that."),
                 ]),
            dict(id="change", chapter="Correlations change", kind="cards", fixed=True, heading="Correlations change",
                 segs=[
                     dict(say="Now the most important warning of this lesson. Correlations are tendencies, not rules. "
                              "They change, and they can break, especially in shocks.",
                          show="Tendencies that change, not rules"),
                     dict(say="Research from the I M F found that the yen and the Swiss franc, and the dollar too, have "
                              "tended to rise in risk-off episodes, when investors get scared.",
                          show="JPY, CHF, USD: tended to rise in fear"),
                     dict(say="But in April twenty twenty five, during a sharp stock market sell-off, the dollar fell "
                              "instead. The Bank for International Settlements noted it broke its usual pattern.",
                          show="Apr 2025: the dollar fell in a sell-off"),
                     dict(say="So a link that held for years can flip just when you rely on it most.",
                          show="A link can flip when you need it most"),
                     dict(say="Check correlations on recent data before you use them, and never size a trade on the "
                              "assumption that one pair will hedge another.", show="Check recent data, don't assume"),
                     dict(say="Also, correlations often look different on different timeframes. Two pairs can move "
                              "together over months, but go separate ways on a five minute chart during the day.",
                          show="Different timeframes, different links"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the common correlation mistakes.", show=None),
                dict(say="Counting trades instead of currencies. Three dollar trades are one big dollar trade.",
                     show="1. Counting trades, not currencies"),
                dict(say="Forgetting where the dollar sits. A stronger dollar pushes EUR/USD down but USD/JPY up.",
                     show="2. Forgetting base vs quote"),
                dict(say="Treating the dollar index as the whole dollar. It's mostly the euro.",
                     show="3. DXY is mostly the euro"),
                dict(say="Using an old correlation number. Recheck it, because it can change quickly.",
                     show="4. Using an old correlation"),
                dict(say="Thinking an opposite pair is a safe hedge. In a shock, both sides can lose.",
                     show="5. Trusting a hedge that can fail"),
            ]),
            dict(id="routine", chapter="A correlation check", kind="flow", heading="A correlation check",
                 nodes=[("List", "Open trades"), ("Split", "Into currencies"), ("Group", "Same bets"),
                        ("Total", "Risk per currency"), ("Trim", "Cut overlap")],
                 segs=[
                     dict(upto=0, say="Here's a routine to practise before you add any new trade. First, list every open "
                                      "trade, and the one you're planning."),
                     dict(upto=1, say="Second, split each one into the currency you're buying and the currency you're "
                                      "selling."),
                     dict(upto=2, say="Third, group the trades that are really the same bet, like several trades against "
                                      "the dollar."),
                     dict(upto=3, say="Fourth, add up the risk in each group. That's your real exposure to that "
                                      "currency."),
                     dict(upto=4, say="Fifth, if one group is too big for your plan, trim it or skip the new trade. This "
                                      "is education, not financial advice."),
                     dict(upto=4, note="Count currencies, not trades.",
                          say="Many trading platforms and websites show correlation tables you can use for the "
                              "grouping step. Check the time window they use, and recheck them every few weeks."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which currency has the biggest weight in the US Dollar Index?",
                          options=["Japanese yen", "Euro", "British pound"], answer=1, tag="DXY WEIGHTS"),
                     dict(text="The dollar rises against the yen. What does USD/JPY do?",
                          options=["Goes up", "Goes down", "Nothing"], answer=0, tag="BASE OR QUOTE"),
                     dict(text="Long EUR/USD and long GBP/USD, $100 risk each. Both stopped. Loss?",
                          options=["$100", "$200", "$50"], answer=1, tag="DOUBLE RISK"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which currency has the biggest weight in the U S Dollar Index? A, "
                             "the Japanese yen. B, the euro. Or C, the British pound.",
                          "The answer is B, the euro.",
                          "The euro's weight is fifty seven point six percent, more than the other five currencies "
                          "together.") +
                       _q(1, "Question two. The dollar rises against the yen. What does USD/JPY do? A, it goes up. B, it "
                             "goes down. Or C, nothing.",
                          "The answer is A, it goes up.",
                          "In USD/JPY the dollar is the base currency, so a stronger dollar lifts the pair.") +
                       _q(2, "Question three. You're long EUR/USD and long GBP/USD, risking one hundred dollars on each. "
                             "Strong dollar news hits both stops. What's the loss? A, one hundred dollars. B, two "
                             "hundred dollars. Or C, fifty dollars.",
                          "The answer is B, two hundred dollars.",
                          "Both trades were bets against the dollar, so both lost together, before any slippage.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="Correlation runs from minus one to plus one, and it depends on the time window.",
                     show="Correlation: −1 to +1, over a window"),
                dict(say="Pairs that share a currency, especially the dollar, tend to move together.",
                     show="Shared currencies move pairs together"),
                dict(say="Two trades can be one bet. Add up your risk per currency, not per trade.",
                     show="Add up risk per currency"),
                dict(say="The dollar index uses six currencies with fixed weights. The euro is fifty seven point six "
                         "percent.", show="DXY: 6 currencies, EUR 57.6%"),
                dict(say="Correlations are tendencies that change. Check recent data, and never assume a hedge works.",
                     show="Tendencies that change, not rules"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next in the forex series: Price Action on Forex Charts. Support, resistance, trends, and a "
                         "breakout and retest on a currency pair, measured in pips.",
                     show="Next: Price Action on Forex Charts"),
                dict(say="You'll find it in the Forex Trading: Beginner to Advanced playlist.",
                     show="Playlist: Forex Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-108  (topic 547)
    "a108_forex_price_action": dict(
        code="A-108", track="A", topics=[547], playlist=FOREX,
        title="Price Action on Forex Charts",
        titles=["Price Action on Forex Charts: Support, Resistance, Trends and Breakouts in Pips (Forex Lesson 13)",
                "Forex Price Action for Intermediate Traders: A Breakout and Retest on EUR/USD, Step by Step",
                "How to Read a Forex Chart: Levels, Round Numbers, Trends and Fakeouts (Example Numbers)"],
        thumb=("FOREX", "PRICE ACTION", "IN PIPS"), thumb_tag="FOREX LESSON 13",
        thumb_setup="breakout_retest", panel_tag="FOREX\nlesson 13",
        level="Forex Trading - lesson 13", seo_setup="breakout_retest",
        extra_tags=["forex price action", "price action trading forex", "support and resistance forex",
                    "breakout and retest forex", "forex fakeout", "round numbers forex", "eur/usd price action",
                    "forex chart reading", "forex for intermediate traders"],
        hashtags=["#forex", "#priceaction", "#breakoutandretest", "#forextrading"],
        summary=("Lesson 13 of the Forex Trading: Beginner to Advanced playlist of the ShinobiMaster Trading "
                 "Academy. Learn how price action works on currency pairs: support and resistance zones, round "
                 "numbers, trend structure, a full breakout and retest planned in pips, a fakeout that fails, and how "
                 "sessions and news change the picture. All prices are illustrative EUR/USD-style example numbers, "
                 "not real rates. Not financial advice."),
        objectives=["What's different about price action on forex charts",
                    "Support, resistance and round numbers on a pair",
                    "Trend structure: higher highs and higher lows",
                    "A breakout and retest, planned in pips",
                    "A fakeout, and how sessions and news change things",
                    "Mistakes, a checklist and a quiz"],
        facts_checked=_FC,
        sources=[("OANDA - What is a pip", "https://www.oanda.com/us-en/skills-and-insights/education/introduction-trading/basics/what-is-a-pip"),
                 ("OANDA US - Forex hours of operation", "https://www.oanda.com/us-en/trading/hours-of-operation/"),
                 ("BIS - Global FX trading hits $9.6 trillion a day (Sept 2025)",
                  "https://www.bis.org/media-releases/20250930-global-fx-trading-hits-96-trillion-day-april-2025-and-otc-interest-rate-derivatives-surge-79"),
                 ("OANDA US - When is the best time for forex trading",
                  "https://www.oanda.com/us-en/skills-and-insights/education/trading-asset-classes/forex/when-is-the-best-time-for-forex-trading/")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_BRK, noise=0.010, marks=[_ROOM],
                 segs=[
                     dict(upto=23, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="This is a currency pair moving sideways for a while, bouncing between the same two "
                              "prices again and again."),
                     dict(upto=38, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Then it breaks out, comes back to test the old level, and moves on. If you've watched the "
                              "price action lessons, this shape will look familiar."),
                     dict(upto=38, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the forex series. Today we bring price action to forex charts: levels, "
                              "round numbers, trends, a breakout planned in pips, and when it fails."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's what we'll cover.", show=None),
                dict(say="First, what's the same and what's different about price action on forex.",
                     show="What's different on forex charts"),
                dict(say="Then support, resistance and round numbers on a currency pair.",
                     show="Support, resistance and round numbers"),
                dict(say="Next, trend structure: higher highs and higher lows.", show="Trend structure"),
                dict(say="Then a full breakout and retest, planned in pips, and a fakeout that fails.",
                     show="A breakout and retest, and a fakeout"),
                dict(say="And finally, sessions and news, common mistakes, a checklist and a quiz.",
                     show="Sessions, news, mistakes and a quiz"),
            ]),
            dict(id="diff", chapter="What's different on forex", kind="cards", heading="What's different on forex",
                 segs=[
                     dict(say="The good news first. Support, resistance, trends and breakouts work the same way on a "
                              "currency chart as on any other chart.", show="The same price action ideas"),
                     dict(say="But forex has no single central exchange. It trades over the counter, between banks, "
                              "dealers and brokers, so your broker's chart can differ a little from another's.",
                          show="Over the counter: charts differ a little"),
                     dict(say="Because of that, the volume on many forex charts is tick volume, a count of price "
                              "changes, not a count of every unit traded. Use it with care.",
                          show="Volume is often tick volume"),
                     dict(say="The market runs almost twenty four hours, five days a week, so the day has quiet hours "
                              "and busy hours. More on that in a moment.", show="Almost 24 hours, five days a week"),
                     dict(say="And moves are measured in pips. As we covered in lesson A-98, a pip is zero point zero "
                              "zero zero one on most pairs, and zero point zero one on yen pairs.",
                          show="Measure moves in pips (lesson A-98)"),
                 ]),
            dict(id="levels", chapter="Support and resistance", kind="pattern", path=_RANGE, noise=0.010,
                 heading="SUPPORT AND RESISTANCE (EXAMPLE)", fixed=True,
                 marks=[_ROOM, _h(1.1000, "RESISTANCE 1.1000", phase=2), _h(1.0950, "SUPPORT 1.0950", phase=3)],
                 segs=[
                     dict(upto=23, phase=1,
                          say="Here's an illustrative example chart, with example prices like EUR/USD, not today's rates. "
                              "Price keeps turning at the same two areas."),
                     dict(upto=23, phase=2,
                          say="Above, sellers keep stepping in near one point one zero zero zero. That's resistance."),
                     dict(upto=23, phase=3,
                          say="Below, buyers keep stepping in near one point zero nine five zero. That's support."),
                     dict(upto=23, phase=3,
                          say="The gap between them is fifty pips. Inside a range like this, buyers and sellers are "
                              "roughly in balance, and many traders wait for one side to win."),
                 ]),
            dict(id="round", chapter="Round numbers", kind="cards", fixed=True, heading="Round numbers", segs=[
                dict(say="Notice the resistance in that example sat at one point one zero zero zero. That wasn't an "
                         "accident of the drawing.", show="Example resistance: 1.1000"),
                dict(say="Many traders watch round numbers, prices ending in double zero, like one point one zero zero "
                         "zero, or one hundred fifty on USD/JPY.", show="Round numbers: 1.1000, 150.00"),
                dict(say="People tend to put orders, stops and targets near them, so price often reacts there. It's "
                         "a tendency, not a law.", show="Orders tend to cluster there"),
                dict(say="Because so many stops sit just beyond them, price often pokes through a round number "
                         "briefly, then comes back.", show="Brief pokes through are common"),
                dict(say="So treat a round number as an area worth watching, especially when it lines up with a level "
                         "on your chart. Never as a reason to trade on its own.", show="An area to watch, not a signal"),
            ]),
            dict(id="trend", chapter="Trend structure", kind="pattern", path=_TREND, noise=0.010,
                 heading="AN UPTREND (EXAMPLE)",
                 marks=[_ROOM, _pt(5, "high", "HIGH", 1), _pt(9, "low", "LOW", 1), _pt(14, "high", "HH", 2),
                        _pt(18, "low", "HL", 2), _pt(23, "high", "HH", 3), _pt(27, "low", "HL", 3),
                        _pt(32, "high", "HH", 4)],
                 segs=[
                     dict(upto=10, phase=1,
                          say="Trends work the same way on forex. This illustrative example starts with a swing high and "
                              "a swing low."),
                     dict(upto=19, phase=2,
                          say="Then price makes a higher high, H H, and a higher low, H L. Buyers are paying more on "
                              "each push, and defending higher prices on each dip."),
                     dict(upto=28, phase=3,
                          say="Another higher high and another higher low. As long as this continues, the trend is up."),
                     dict(upto=35, phase=4,
                          say="Many traders only look for buys in a structure like this. The trend is broken when price "
                              "makes a lower low, below the last higher low."),
                     dict(upto=35, phase=4,
                          say="A downtrend is the mirror image: lower highs and lower lows. Remember, on a pair, an uptrend "
                              "in EUR/USD means the euro is strengthening against the dollar."),
                 ]),
            dict(id="zones", chapter="Zones, not thin lines", kind="cards", heading="Zones, not thin lines", segs=[
                dict(say="One practical tip for forex charts: draw levels as zones a few pips wide, not as thin "
                         "lines.", show="Draw zones a few pips wide"),
                dict(say="Price rarely turns at the exact same pip twice. In our example, the highs were within a few "
                         "pips of one point one zero zero zero, not exactly on it.", show="Turns are rarely to the pip"),
                dict(say="Remember the spread from our Start Here lessons. Many charts show the bid price, but you buy at the ask. "
                         "So a buy order can fill, or a sell stop can trigger, before the chart seems to touch your "
                         "level.", show="Many charts show bid; you buy at ask"),
                dict(say="And use higher timeframes, like the four hour or daily chart, to find the most important "
                         "levels first.", show="Start on higher timeframes"),
                dict(say="A simple test for a good zone: price turned there clearly at least twice, and the turns are easy "
                         "to see without squinting. If you have to force it, it's probably not a real level.",
                     show="Clear turns, at least twice"),
            ]),
            dict(id="brk", chapter="Breakout and retest", kind="pattern", path=_BRK, noise=0.010, fixed=True,
                 heading="BREAKOUT AND RETEST (EXAMPLE)",
                 marks=[_ROOM,
                        _h(1.1000, "RESISTANCE 1.1000", phase=1, until=3),
                        _h(1.0950, "SUPPORT 1.0950", phase=1, until=3, x1=26),
                        _h(1.1000, " ", color="muted", phase=3, dashed=True),
                        _pt(29, "low", "RETEST", 2),
                        _h(1.1010, "BUY 1.1010", color="entry", phase=3, x0=30),
                        _h(1.0985, "STOP 1.0985", color="stop", phase=3, x0=30),
                        _h(1.1060, "TARGET 1.1060", color="target", phase=4, x0=30)],
                 segs=[
                     dict(upto=23, phase=1,
                          say="Now a full example, with example prices only. The range is the one we saw: support at one "
                              "point zero nine five zero, resistance at one point one zero zero zero."),
                     dict(upto=27, phase=1,
                          say="Price breaks out. A candle closes clearly above resistance, at about one point one zero "
                              "two zero."),
                     dict(upto=30, phase=2,
                          say="Then price pulls back to the old resistance, near one point one zero zero zero, and holds "
                              "there. The old ceiling is acting as a floor. That's the retest."),
                     dict(upto=31, phase=3,
                          say="A candle closes back up at one point one zero one zero. That's the example entry. The stop "
                              "goes below the retest, at one point zero nine eight five."),
                     dict(upto=31, phase=4,
                          say="The target is set at two times the risk, at one point one zero six zero."),
                     dict(upto=38, phase=4,
                          say="In this example, price reaches the target. On another chart it could just as easily come "
                              "back and hit the stop. The full setup has its own masterclass in the Price Action "
                              "playlist."),
                 ]),
            dict(id="pips", chapter="The plan in pips", kind="cards", fixed=True,
                 heading="The plan in pips (example numbers)", segs=[
                     dict(say="Let's measure that plan in pips. Entry one point one zero one zero, stop one point zero "
                              "nine eight five.", show="Entry 1.1010, stop 1.0985"),
                     dict(say="The difference is zero point zero zero two five, which is twenty five pips. That's the "
                              "risk, or one R.", show="Risk: 25 pips = 1R"),
                     dict(say="The target is one point one zero six zero, fifty pips above the entry. That's two R.",
                          show="Target 1.1060: +50 pips = 2R"),
                     dict(say="On ten thousand units of EUR/USD, a pip is worth about one dollar. So the risk is about "
                              "twenty five dollars, and the target about fifty, before costs.",
                          show="10,000 units: risk $25, target $50"),
                     dict(say="Thinking in pips first makes every pair comparable. In the next lesson we turn pips into "
                              "a position size, so the dollars match your risk rule.",
                          show="Next lesson: pips → position size"),
                 ]),
            dict(id="fake", chapter="When it fails: a fakeout", kind="pattern", path=_FAKE, noise=0.010,
                 heading="A FAKEOUT (EXAMPLE)",
                 marks=[_ROOM, _h(1.1000, "RESISTANCE 1.1000", phase=1), _h(1.0950, "SUPPORT 1.0950", phase=1),
                        {"kind": "arrow", "at": 25, "where": "high", "text": "FALSE BREAK", "dx": 4.0, "dy": 0.06,
                         "color": "stop", "phase": 2},
                        {"kind": "arrow", "at": 28, "where": "low", "text": "BACK INSIDE", "dx": 3.0, "dy": 0.15,
                         "color": "accent", "phase": 3}],
                 segs=[
                     dict(upto=23, phase=1,
                          say="Now the same range, on another illustrative example chart. This time it fails."),
                     dict(upto=26, phase=2,
                          say="Price pushes above resistance and pokes above the round number. Breakout traders "
                              "jump in."),
                     dict(upto=29, phase=3,
                          say="But it can't hold. Price closes back inside the range. This is a fakeout, also called a "
                              "false breakout."),
                     dict(upto=36, phase=3,
                          say="Price then drops back toward support. Anyone who bought the break without a stop is now "
                              "deep in a loss. Waiting for the retest, and using a stop, is what keeps this kind of "
                              "failure small."),
                     dict(upto=36, phase=3,
                          say="Some traders treat a fakeout as information. A failed break above resistance shows buyers "
                              "couldn't hold the higher prices, and it can lead to a move the other way. That's a separate "
                              "setup, with its own plan and its own stop."),
                 ]),
            dict(id="sessions", chapter="Sessions change the chart", kind="cards", heading="Sessions change the chart",
                 segs=[
                     dict(say="Forex price action also depends on the time of day. We covered sessions in lesson A-102.",
                          show="Time of day matters (lesson A-102)"),
                     dict(say="During the quieter Asian hours, many pairs like EUR/USD often move in a tighter range.",
                          show="Asian hours: often a tighter range"),
                     dict(say="When London opens, activity often picks up, and some of those quiet ranges break.",
                          show="London open: ranges often break"),
                     dict(say="The London and New York overlap, roughly eight a.m. to noon New York time, is usually "
                              "the most active stretch. Times are approximate and shift with daylight saving.",
                          show="Overlap: about 8 am - 12 pm ET"),
                     dict(say="So a breakout during a quiet hour can mean less than the same breakout during a busy "
                              "one. The session breakout lesson later in the series goes deeper.",
                          show="A quiet-hour breakout can mean less"),
                 ]),
            dict(id="news", chapter="News and your levels", kind="cards", heading="News and your levels", segs=[
                dict(say="And news can override any chart level, as we saw in the news days lesson.",
                     show="News can override any level"),
                dict(say="A clean range can break in seconds when a big report comes out, and the first move often "
                         "reverses.", show="Ranges can break in seconds"),
                dict(say="Spreads can widen too, so stops near a level can be hit by a spike that doesn't even show "
                         "clearly on the chart.", show="Wide spreads can hit nearby stops"),
                dict(say="So before you plan a breakout, check the economic calendar. A setup right before a high impact "
                         "release carries extra risk.", show="Check the calendar first"),
            ]),
            dict(id="frames", chapter="Timeframes for forex", kind="compare", heading="Timeframes: one common approach",
                 cols=["Timeframe", "Used for", "Watch out for"],
                 rows=[["Daily", "The big trend and key levels", "Wide stops in pips"],
                       ["4 hour", "Levels and structure", "Fewer setups"],
                       ["1 hour", "Setups and retests", "Session noise"],
                       ["15 minute", "Fine-tuning the entry", "Spread is a bigger share of the move"]],
                 segs=[
                     dict(rows=0, say="Here's one common way traders combine timeframes on forex. It's an approach, not "
                                      "the only one."),
                     dict(rows=1, say="The daily chart shows the big trend and the key levels. Stops based on it can be "
                                      "wide in pips."),
                     dict(rows=2, say="The four hour chart refines the levels and the structure."),
                     dict(rows=3, say="The one hour chart is where many traders look for the setup and the retest."),
                     dict(rows=4, say="And a fifteen minute chart can fine-tune the entry. On small timeframes, the "
                                      "spread is a bigger share of each move, so costs matter more."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the common price action mistakes on forex.", show=None),
                dict(say="Drawing too many levels. If every price is a level, none of them matter.",
                     show="1. Too many levels"),
                dict(say="Expecting exact turns. Use zones, and allow for the spread.",
                     show="2. Expecting turns to the pip"),
                dict(say="Buying the breakout candle with no plan. Many breakouts fail.",
                     show="3. Chasing breakouts with no plan"),
                dict(say="Ignoring the session and the calendar. The same shape means different things at different "
                         "times.", show="4. Ignoring the session and the news"),
                dict(say="Placing a stop exactly on a round number, where many other stops sit.",
                     show="5. Stops exactly on a round number"),
            ]),
            dict(id="routine", chapter="A price action checklist", kind="flow", heading="A price action checklist",
                 nodes=[("Zoom out", "Daily and 4 hour"), ("Levels", "Zones, round numbers"), ("Trend", "Highs and lows"),
                        ("Context", "Session and news"), ("Plan", "Stop and target")],
                 segs=[
                     dict(upto=0, say="Here's a checklist to practise. First, zoom out to the daily and four hour charts."),
                     dict(upto=1, say="Second, mark a few key zones, and note any round numbers nearby."),
                     dict(upto=2, say="Third, read the trend from the highs and lows."),
                     dict(upto=3, say="Fourth, check the session and the economic calendar."),
                     dict(upto=4, say="Fifth, plan the entry, the stop and the target in pips before you trade. This is "
                                      "education, not financial advice."),
                     dict(upto=4, note="Practise on past charts and a demo account first.",
                          say="Then practise this on past charts and a demo account, and record every setup, the winners "
                              "and the losers."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Entry 1.1010, stop 1.0985. How many pips is the risk?",
                          options=["25", "15", "2.5"], answer=0, tag="COUNT THE PIPS"),
                     dict(text="Price breaks above resistance, then closes back inside. What is it?",
                          options=["A retest", "A fakeout", "A trend"], answer=1, tag="READ THE CHART",
                          pattern=dict(path=_FAKE, noise=0.010, upto=29, phase=1,
                                       marks=[_ROOM, _h(1.1000, "RESISTANCE", phase=1)])),
                     dict(text="In an uptrend, what does price keep making?",
                          options=["Lower highs and lows", "Higher highs and lows", "Equal highs"], answer=1,
                          tag="TREND STRUCTURE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. With example prices, the entry is one point one zero one zero and "
                             "the stop is one point zero nine eight five. How many pips is the risk? A, twenty five. B, "
                             "fifteen. Or C, two and a half.",
                          "The answer is A, twenty five pips.",
                          "The difference is zero point zero zero two five, and a pip is zero point zero zero zero one, "
                          "so it's twenty five pips.") +
                       _q(1, "Question two. Price breaks above resistance, then closes back inside the range. What is "
                             "it? A, a retest. B, a fakeout. Or C, a trend.",
                          "The answer is B, a fakeout.",
                          "A break that can't hold and closes back inside the range is a fakeout, or false breakout.") +
                       _q(2, "Question three. In an uptrend, what does price keep making? A, lower highs and lower lows. "
                             "B, higher highs and higher lows. Or C, equal highs.",
                          "The answer is B, higher highs and higher lows.",
                          "Each push goes higher, and each dip stops higher. A lower low breaks the uptrend.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="Price action works the same on forex, but charts differ a little between brokers, and volume "
                         "is often tick volume.", show="Same ideas; charts and volume differ"),
                dict(say="Draw zones, not thin lines, and watch round numbers.", show="Zones and round numbers"),
                dict(say="Read trends from higher highs and higher lows, or lower ones.", show="Trends from highs and lows"),
                dict(say="Plan every trade in pips first: entry, stop, target.", show="Plan in pips first"),
                dict(say="Sessions and news change what a breakout means, and fakeouts are common.",
                     show="Sessions and news change the picture"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next in the forex series: Forex Risk Management With Pip-Based Sizing. We'll turn a stop in "
                         "pips into the right number of lots.", show="Next: Pip-Based Sizing"),
                dict(say="You'll find it in the Forex Trading: Beginner to Advanced playlist.",
                     show="Playlist: Forex Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
    # ------------------------------------------------------------------ A-109  (topic 548)
    "a109_forex_pip_risk_sizing": dict(
        code="A-109", track="A", topics=[548], playlist=FOREX,
        title="Forex Risk Management With Pip-Based Sizing",
        titles=["Forex Position Sizing: Turn a Stop in Pips Into Lots (1% Risk, Worked Examples) - Forex Lesson 14",
                "How Many Lots Should I Trade? Pip-Based Position Sizing for EUR/USD, USD/JPY and EUR/GBP",
                "Forex Risk Management: The Lot Size Formula, Rounding Down, Costs and Leverage Checks"],
        thumb=("HOW MANY", "LOTS?", "PIP-BASED SIZING"), thumb_tag="FOREX LESSON 14",
        thumb_setup="breakout_retest", panel_tag="FOREX\nlesson 14",
        level="Forex Trading - lesson 14", seo_setup=None,
        extra_tags=["forex position sizing", "forex lot size calculator", "how many lots to trade",
                    "pip based position sizing", "forex risk management", "1 percent risk rule forex",
                    "pip value calculation", "forex money management", "forex for intermediate traders"],
        hashtags=["#forex", "#positionsizing", "#riskmanagement", "#forextrading"],
        summary=("Lesson 14 of the Forex Trading: Beginner to Advanced playlist of the ShinobiMaster Trading "
                 "Academy. Learn to size every forex trade from your stop: risk in dollars divided by the stop in pips "
                 "times the pip value per lot. Worked examples with a 1% risk on EUR/USD, USD/JPY and EUR/GBP, why you "
                 "round down, how to allow for the spread, and how to check the leverage you end up using. All prices "
                 "and accounts are illustrative example numbers. Check your broker. Not financial advice."),
        objectives=["Why the size comes from the stop, not the other way round",
                    "The lot size formula, step by step",
                    "Worked 1% examples on EUR/USD, USD/JPY and EUR/GBP",
                    "Rounding down, and allowing for the spread",
                    "Checking your real leverage and linked trades",
                    "Mistakes, a sizing routine and a quiz"],
        facts_checked=_FC,
        sources=[("OANDA - What is a pip",
                  "https://www.oanda.com/us-en/skills-and-insights/education/introduction-trading/basics/what-is-a-pip"),
                 ("Babypips - Lots, leverage and profit and loss",
                  "https://www.babypips.com/learn/forex/lots-leverage-and-profit-and-loss"),
                 ("eCFR - 17 CFR 5.9 Security deposits", "https://www.ecfr.gov/current/title-17/section-5.9"),
                 ("CFTC - Forex fraud advisory",
                  "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/fraudadv_forex.html"),
                 ("CFTC - Forex frauds", "https://www.cftc.gov/LearnAndProtect/forexfrauds")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_BRK, noise=0.010, marks=[_ROOM],
                 segs=[
                     dict(upto=31, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Two traders take the same trade, on the same chart, with the same stop. One loses one "
                              "percent of the account. The other loses ten percent."),
                     dict(upto=31, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="The only difference is how many lots they traded. And in forex, that's the decision that "
                              "matters most."),
                     dict(upto=31, phase=1, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the forex series. Today: forex risk management with pip-based sizing. "
                              "How to turn a stop in pips into the right number of lots, with worked examples."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why the size always comes from the stop.", show="Why the size comes from the stop"),
                dict(say="Then the lot size formula, one step at a time.", show="The lot size formula"),
                dict(say="Next, worked one percent examples on three different pairs.",
                     show="Worked examples on three pairs"),
                dict(say="Then rounding, the spread, and a leverage check.", show="Rounding, spreads and leverage"),
                dict(say="And finally, linked trades, common mistakes, a routine, and a quiz.",
                     show="Linked trades, mistakes and a quiz"),
            ]),
            dict(id="why", chapter="Size comes from the stop", kind="cards", heading="Size comes from the stop", segs=[
                dict(say="In the risk lessons, we used a simple rule: decide how much of the account you'll risk on "
                         "one trade, often one percent, then size the trade to fit.", show="Risk a fixed % per trade"),
                dict(say="The order matters. First the chart tells you where your stop belongs. Then your rule tells "
                         "you the dollars. The size comes last.", show="Stop first, dollars second, size last"),
                dict(say="Forex adds one extra step. Your stop is measured in pips, and a pip is worth a different "
                         "amount on different pairs.", show="Stops are in pips; pip values differ"),
                dict(say="So you need the pip value before you can find the size. We covered pips in lesson A-98 and "
                         "lots in lesson A-99. Here we put them together.", show="Pips (A-98) + lots (A-99)"),
                dict(say="This is education, not financial advice. The one percent is an example rule, not a "
                         "recommendation for you.", show="1% is an example, not advice"),
            ]),
            dict(id="pipvalue", chapter="Pip value refresher", kind="compare", fixed=True,
                 heading="Pip value per lot (example prices)",
                 cols=["Pair", "Per standard lot", "In USD"],
                 rows=[["EUR/USD", "100,000 × 0.0001 = 10 USD", "$10.00"],
                       ["EUR/USD mini / micro", "1 USD / 0.10 USD", "$1.00 / $0.10"],
                       ["USD/JPY @ 150.00", "100,000 × 0.01 = 1,000 JPY", "1,000 ÷ 150 = $6.67"],
                       ["EUR/GBP", "100,000 × 0.0001 = 10 GBP", "10 × 1.25 (GBP/USD) = $12.50"]],
                 segs=[
                     dict(rows=0, say="First, a quick refresher on pip value, with example prices, not today's rates. "
                                      "Pip value equals units times pip size, in the quote currency."),
                     dict(rows=1, say="On EUR/USD, one standard lot is one hundred thousand euros. One hundred thousand "
                                      "times zero point zero zero zero one is ten dollars a pip."),
                     dict(rows=2, say="A mini lot, ten thousand units, is one dollar a pip. A micro lot, one thousand "
                                      "units, is ten cents."),
                     dict(rows=3, say="On USD/JPY, a pip is zero point zero one, so one lot makes one thousand yen a pip. "
                                      "At an example price of one hundred fifty, that's about six dollars sixty seven."),
                     dict(rows=4, say="On EUR/GBP, a pip is worth ten pounds per lot. With an example GBP/USD price of "
                                      "one point two five, that's twelve dollars fifty."),
                     dict(rows=4, say="If your account isn't in dollars, convert the pip value into your own currency "
                                      "the same way. Many platforms show it for you, but it's worth checking once by "
                                      "hand."),
                 ]),
            dict(id="formula", chapter="The lot size formula", kind="flow", fixed=True, heading="The lot size formula",
                 nodes=[("Risk $", "Account × risk %"), ("Stop", "In pips"), ("Pip value", "Per 1 lot"),
                        ("Lots", "Risk ÷ (pips × value)")],
                 segs=[
                     dict(upto=0, say="Here's the formula in four steps. One: your risk in dollars. That's your account "
                                      "times your risk percent."),
                     dict(upto=1, say="Two: your stop distance in pips, taken from the chart."),
                     dict(upto=2, say="Three: the pip value for one standard lot of that pair, in your account currency."),
                     dict(upto=3, say="Four: divide the risk in dollars by the stop in pips times the pip value. The "
                                      "answer is the number of standard lots."),
                     dict(upto=3, note="Lots = risk $ ÷ (stop pips × pip value per lot)",
                          say="Lots equals risk dollars, divided by stop pips times pip value per lot. Let's use it on "
                              "three pairs, with example numbers."),
                 ]),
            dict(id="eurusd", chapter="Example 1: EUR/USD", kind="cards", fixed=True,
                 heading="EUR/USD (example numbers)", segs=[
                     dict(say="Example one. The account is ten thousand dollars, and the rule is one percent. So the risk "
                              "is one hundred dollars.", show="Account $10,000 · 1% = $100"),
                     dict(say="On EUR/USD, the chart puts the stop twenty five pips from the entry.",
                          show="Stop: 25 pips"),
                     dict(say="One standard lot is worth ten dollars a pip. So one lot would risk twenty five times ten, "
                              "two hundred fifty dollars. Too much.", show="1 lot: 25 × $10 = $250 (too much)"),
                     dict(say="One hundred divided by two hundred fifty is zero point four lots. That's forty thousand "
                              "units, or four mini lots.", show="$100 ÷ $250 = 0.4 lots = 40,000 units"),
                     dict(say="Check it: forty thousand units is four dollars a pip. Twenty five pips times four dollars "
                              "is one hundred dollars. It fits the rule.", show="Check: 25 × $4 = $100 ✓"),
                 ]),
            dict(id="usdjpy", chapter="Example 2: USD/JPY", kind="cards", fixed=True,
                 heading="USD/JPY (example numbers)", segs=[
                     dict(say="Example two. Same account, same one hundred dollars of risk. This time it's USD/JPY, at an "
                              "example price of one hundred fifty point zero zero.", show="Risk $100 · USD/JPY @ 150.00"),
                     dict(say="The stop is thirty pips. Remember, on yen pairs a pip is zero point zero one.",
                          show="Stop: 30 pips (0.30)"),
                     dict(say="One lot is about six dollars sixty seven a pip at this price. Thirty pips on one lot is "
                              "about two hundred dollars.", show="1 lot: 30 × $6.67 ≈ $200"),
                     dict(say="One hundred divided by two hundred is zero point five lots, or fifty thousand units.",
                          show="$100 ÷ $200 = 0.5 lots = 50,000 units"),
                     dict(say="Check it: fifty thousand units is five hundred yen a pip, about three dollars thirty three "
                              "at one fifty. Thirty pips is about one hundred dollars.", show="Check: 30 × $3.33 ≈ $100 ✓"),
                     dict(say="Because the dollar is the base currency here, the pip value in dollars changes as the "
                              "price moves. Recheck it when the price has moved a lot.",
                          show="USD as base: pip value changes with price"),
                 ]),
            dict(id="eurgbp", chapter="Example 3: EUR/GBP", kind="cards", fixed=True,
                 heading="EUR/GBP (example numbers)", segs=[
                     dict(say="Example three: a cross pair with no dollar in it, EUR/GBP. The pip value is in pounds, so "
                              "we convert with GBP/USD, at an example price of one point two five.",
                          show="EUR/GBP: pip value in GBP"),
                     dict(say="One lot is ten pounds a pip, which is twelve dollars fifty.",
                          show="1 lot: 10 GBP × 1.25 = $12.50 a pip"),
                     dict(say="The stop is twenty pips. Twenty times twelve fifty is two hundred fifty dollars per lot.",
                          show="Stop 20 pips: 20 × $12.50 = $250"),
                     dict(say="One hundred divided by two hundred fifty is zero point four lots, the same size as example "
                              "one, but with a shorter stop, because each pip is worth more.",
                          show="$100 ÷ $250 = 0.4 lots"),
                 ]),
            dict(id="round", chapter="Always round down", kind="cards", fixed=True,
                 heading="Round down (example numbers)", segs=[
                     dict(say="Real answers are rarely neat. Say the stop on EUR/USD is thirty five pips, with the same "
                              "one hundred dollars of risk.", show="Risk $100 · stop 35 pips"),
                     dict(say="One hundred divided by thirty five times ten is zero point two eight five seven lots.",
                          show="$100 ÷ (35 × $10) = 0.2857 lots"),
                     dict(say="Your broker only accepts certain sizes. Many accept steps of zero point zero one lots, "
                              "which is one micro lot. Check what yours allows.", show="Size steps: check your broker"),
                     dict(say="Round down, to zero point two eight lots. The risk is thirty five times two dollars eighty, "
                              "ninety eight dollars, just under the limit.", show="Round down: 0.28 lots → $98"),
                     dict(say="Never round up. Rounding up breaks your rule on every trade, and small breaks add up. "
                              "Some brokers also offer nano lots of one hundred units for finer sizing.",
                          show="Never round up"),
                 ]),
            dict(id="stops", chapter="Same risk, any stop", kind="compare", fixed=True,
                 heading="Same $100 risk, 3 stops",
                 cols=["Stop", "Risk per lot", "Size", "Risk"],
                 rows=[["10 pips", "10 × $10 = $100", "1.0 lot", "$100"],
                       ["25 pips", "25 × $10 = $250", "0.4 lots", "$100"],
                       ["50 pips", "50 × $10 = $500", "0.2 lots", "$100"]],
                 segs=[
                     dict(rows=0, say="Here's the key idea in one table. Same one hundred dollars of risk, three "
                                      "different stops."),
                     dict(rows=1, say="A ten pip stop allows one full lot."),
                     dict(rows=2, say="A twenty five pip stop allows zero point four lots."),
                     dict(rows=3, say="A fifty pip stop allows zero point two lots."),
                     dict(rows=3, say="The size changes, but the dollars at risk stay the same. So a wider stop isn't "
                                      "riskier, as long as you trade smaller. And a tight stop doesn't make you safer if "
                                      "you just trade bigger."),
                 ]),
            dict(id="costs", chapter="Allow for the spread", kind="cards", fixed=True,
                 heading="The spread (example numbers)", segs=[
                     dict(say="The stop on your chart isn't your whole cost. You also pay the spread, and you may get "
                              "slippage, as we saw in the news days lesson.", show="Plus spread and slippage"),
                     dict(say="One simple habit: add the spread to the stop distance before you size. With a one pip "
                              "spread, a twenty five pip stop becomes twenty six.", show="25 pips + 1 pip spread = 26"),
                     dict(say="One hundred divided by twenty six times ten is zero point three eight lots, after "
                              "rounding down.", show="$100 ÷ $260 → 0.38 lots"),
                     dict(say="The risk is now twenty six times three dollars eighty, ninety eight dollars eighty, "
                              "with the cost included.", show="26 × $3.80 = $98.80"),
                     dict(say="Around news, or on pairs with wide spreads, allow more. Real spreads depend on your "
                              "broker, so check them.", show="Wide spreads? Allow more"),
                 ]),
            dict(id="leverage", chapter="Check your leverage", kind="cards", fixed=True,
                 heading="Leverage check (example)", segs=[
                     dict(say="Now a leverage check. Zero point four lots of EUR/USD at an example price of one point one "
                              "zero is forty four thousand dollars of currency.",
                          show="0.4 lots @ 1.1000 = $44,000"),
                     dict(say="On a ten thousand dollar account, that's about four point four to one effective leverage.",
                          show="$44,000 ÷ $10,000 = 4.4 : 1"),
                     dict(say="In the US, the minimum deposit on major pairs is two percent, which allows up to fifty to "
                              "one. Here, two percent would be eight hundred eighty dollars. Your broker may ask for "
                              "more.", show="US 2% minimum: $880 here (example)"),
                     dict(say="Notice that the size came from the stop, not from the leverage. Fifty to one is a legal "
                              "ceiling, not a target. Most professionals use far less.",
                          show="50:1 is a ceiling, not a target"),
                     dict(say="And in the US, losses can exceed your deposit. The C F T C warns that margin trading can "
                              "make you responsible for losses that greatly exceed it. We covered the rules in lesson "
                              "A-100.", show="Losses can exceed the deposit (CFTC)"),
                 ]),
            dict(id="linked", chapter="Linked trades", kind="cards", heading="Linked trades", segs=[
                dict(say="One more risk check, from the correlation lesson. Two trades on linked pairs can act like one "
                         "bigger trade.", show="Linked pairs act like one trade"),
                dict(say="If you buy EUR/USD and GBP/USD, risking one percent on each, a strong dollar can stop both. "
                         "That's two percent on one idea.", show="1% + 1% on one idea = 2%"),
                dict(say="A simple rule some traders use is a cap on total open risk, for example three percent at "
                         "once, and a smaller share for linked trades.", show="Cap your total open risk"),
                dict(say="Size each trade from its own stop, then step back and add up the risk by currency.",
                     show="Then add up risk by currency"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the common sizing mistakes.", show=None),
                dict(say="Using the same lot size on every pair. A pip on EUR/GBP is worth more than a pip on USD/JPY "
                         "in our examples.", show="1. The same lots on every pair"),
                dict(say="Choosing the size first, then squeezing the stop to fit. The stop belongs where the chart "
                         "says.", show="2. Squeezing the stop to fit"),
                dict(say="Rounding up. Always round down.", show="3. Rounding up"),
                dict(say="Forgetting costs. Add the spread, and allow for slippage on news.",
                     show="4. Forgetting spread and slippage"),
                dict(say="Moving the stop further away after entry without cutting the size. That quietly raises your "
                         "risk.", show="5. Widening the stop after entry"),
                dict(say="Remember, the C F T C says about two out of three retail forex traders end each quarter in "
                         "the red. Careful sizing won't fix a bad plan, but it keeps losses survivable.",
                     show="CFTC: about 2 in 3 end a quarter in the red"),
            ]),
            dict(id="routine", chapter="A sizing routine", kind="flow", heading="A sizing routine",
                 nodes=[("Stop", "From the chart"), ("Costs", "Add the spread"), ("Size", "Use the formula"),
                        ("Round", "Always down"), ("Check", "Leverage, linked")],
                 segs=[
                     dict(upto=0, say="Here's a sizing routine to use before every trade. First, set the stop where the "
                                      "chart says, and measure it in pips."),
                     dict(upto=1, say="Second, add the spread, and a little more on news days."),
                     dict(upto=2, say="Third, use the formula: risk dollars divided by stop pips times pip value per lot."),
                     dict(upto=3, say="Fourth, round down to a size your broker allows."),
                     dict(upto=4, say="Fifth, check your effective leverage and your linked trades. Then, and only then, "
                                      "place the order with the stop attached. Practise on a demo account first."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Risk $100, EUR/USD stop 25 pips, $10 a pip per lot. How many lots?",
                          options=["0.4", "4.0", "0.25"], answer=0, tag="DO THE MATH"),
                     dict(text="The formula gives 0.2857 lots. What size do you trade?",
                          options=["0.29", "0.28", "0.30"], answer=1, tag="ROUNDING"),
                     dict(text="Same $100 risk. The stop doubles from 25 to 50 pips. The size...",
                          options=["Doubles", "Halves", "Stays the same"], answer=1, tag="WIDER STOP"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You risk one hundred dollars. The EUR/USD stop is twenty five pips, "
                             "and one lot is ten dollars a pip. How many lots? A, zero point four. B, four. Or C, zero "
                             "point two five.",
                          "The answer is A, zero point four lots.",
                          "Twenty five pips times ten dollars is two hundred fifty dollars per lot. One hundred divided "
                          "by two hundred fifty is zero point four.") +
                       _q(1, "Question two. The formula gives zero point two eight five seven lots. What size do you "
                             "trade? A, zero point two nine. B, zero point two eight. Or C, zero point three.",
                          "The answer is B, zero point two eight lots.",
                          "Always round down, so the risk stays inside your rule.") +
                       _q(2, "Question three. Same one hundred dollars of risk, but the stop doubles from twenty five to "
                             "fifty pips. What happens to the size? A, it doubles. B, it halves. Or C, it stays the same.",
                          "The answer is B, it halves.",
                          "Twice the pips means half the lots, from zero point four to zero point two, so the dollars at "
                          "risk stay the same.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap this lesson.", show=None),
                dict(say="The stop comes from the chart, the dollars from your rule, and the size comes last.",
                     show="Stop, then dollars, then size"),
                dict(say="Lots equals risk dollars divided by stop pips times pip value per lot.",
                     show="Lots = risk $ ÷ (pips × pip value)"),
                dict(say="Pip values differ between pairs, so the same stop can need a different size.",
                     show="Pip values differ by pair"),
                dict(say="Round down, add the spread, and allow for slippage.", show="Round down, add costs"),
                dict(say="Check your effective leverage and your linked trades. A legal maximum is not a target.",
                     show="Check leverage and linked trades"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next, the forex series moves into the advanced lessons, starting with Cross Pairs and Currency "
                         "Strength.", show="Next: Cross Pairs and Currency Strength"),
                dict(say="You'll find it in the Forex Trading: Beginner to Advanced playlist.",
                     show="Playlist: Forex Trading"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="Thanks for watching!"),
            ]),
        ],
    ),
}
