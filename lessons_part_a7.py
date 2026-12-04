"""lessons_part_a7.py - A-53, A-65 to A-69 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

FUTURES = "Futures Trading"
BEYOND = "Markets Beyond the Chart"

# A-53: a swing long held over a weekend. Entry ~0.56 (candle 15), stop 0.46 (= 30 example points),
# candle 18 opens with a gap at ~0.41 (= 45 points below entry), below the stop.
_GAP_PATH = [[0, 0.30], [4, 0.45], [7, 0.38], [11, 0.60], [13, 0.50], [15, 0.58], [17, 0.62], [18, 0.41, "gap"],
             [21, 0.33], [24, 0.38]]
_GAP_MARKS = [
    dict(kind="hline", y=0.56, x0=13, label="ENTRY", color="entry", phase=2),
    dict(kind="hline", y=0.46, x0=13, label="STOP (30 PTS)", color="stop", dashed=True, phase=2),
    dict(kind="text", x=17.5, y=0.80, text="WEEKEND", color="muted", phase=3),
    dict(kind="arrow", at=18, where="low", text="GAP PAST THE STOP", dx=9.5, dy=0.06, color="down", phase=4),
]

# A-65: a Gann fan from a swing low at candle 2 (y 0.15). Example unit: 0.02 of the chart per candle = "1x1".
# 1x1: 0.15 + 0.02*(x-2); 2x1: 0.04 per candle; 1x2: 0.01 per candle. Candle 11 low touches the 1x1 (0.33);
# price falls through the 1x1 after candle 20 and finds the 1x2 at candle 24 (0.37 -> low 0.38).
_GANN_PATH = [[0, 0.25], [2, 0.15], [8, 0.38], [11, 0.33], [17, 0.52], [20, 0.50], [24, 0.38], [29, 0.50], [31, 0.47]]
_GANN_MARKS = [
    dict(kind="point", at=2, where="low", label="START: SWING LOW", phase=1),
    dict(kind="seg", x0=2, y0=0.15, x1=32, y1=0.75, color="accent", label="1x1", phase=2),
    dict(kind="seg", x0=2, y0=0.15, x1=19, y1=0.83, color="up", label="2x1", phase=3),
    dict(kind="seg", x0=2, y0=0.15, x1=32, y1=0.45, color="level", label="1x2", phase=3),
    dict(kind="arrow", at=11, where="low", text="HOLDS THE 1x1", dx=3.5, dy=0.16, color="text", phase=4, until=5),
    dict(kind="arrow", at=24, where="low", text="NEXT LINE DOWN", dx=4.0, dy=0.18, color="text", phase=5),
]
# A-65: Andrews' Pitchfork. Pivots 1 (1, 0.20 low), 2 (7, 0.44 high), 3 (12, 0.24 low). Midpoint of 2-3 = (9.5, 0.34).
# Slope = 0.14 / 8.5 = 0.01647 per candle. Median at x=33: 0.727; upper tine (through 2) at 33: 0.868;
# lower tine (through 3) at 33: 0.586. Candle 17 high 0.47 touches the median (0.464); candle 20 low 0.40 holds
# above the lower tine (0.372); candle 25 high 0.60 touches the median (0.595); candle 28 low 0.51 on the lower
# tine (0.504); candle 31 at 0.45 is well below the lower tine (0.553).
_FORK_PATH = [[0, 0.26], [1, 0.20], [7, 0.44], [12, 0.24], [17, 0.47], [20, 0.40], [25, 0.60], [28, 0.51],
              [31, 0.45], [33, 0.47]]
_FORK_LINES = [
    dict(kind="seg", x0=1, y0=0.20, x1=33, y1=0.727, color="accent", label="MEDIAN", phase=3),
    dict(kind="seg", x0=7, y0=0.44, x1=33, y1=0.868, color="level", label="UPPER", phase=4),
    dict(kind="seg", x0=12, y0=0.24, x1=33, y1=0.586, color="level", label="LOWER", phase=4),
]
_FORK_MARKS = [
    dict(kind="point", at=1, where="low", label="1", phase=1),
    dict(kind="point", at=7, where="high", label="2", phase=1),
    dict(kind="point", at=12, where="low", label="3", phase=1),
    dict(kind="seg", x0=7, y0=0.44, x1=12, y1=0.24, color="muted", phase=2),
    dict(kind="text", x=8.4, y=0.30, text="MID", color="accent", phase=2),
] + _FORK_LINES
_FORK_ACTION = _FORK_MARKS + [
    dict(kind="arrow", at=17, where="high", text="REACHES THE MEDIAN", dx=-3.0, dy=0.20, color="text", phase=5),
    dict(kind="arrow", at=28, where="low", text="LOWER LINE HOLDS", dx=1.5, dy=0.22, color="up", phase=6, until=7),
    dict(kind="arrow", at=31, where="low", text="BREAKS BELOW", dx=-1.0, dy=0.14, color="down", phase=7),
]
# Intro: the three pitchfork lines only, no labels.
_FORK_INTRO = [dict(m, label=None, phase=2) for m in _FORK_LINES]
# A-67: a crowded rally (high funding) that unwinds fast (a long squeeze), then calms down.
_SQUEEZE_PATH = [[0, 0.20], [5, 0.40], [8, 0.34], [13, 0.58], [16, 0.52], [21, 0.78], [23, 0.73], [25, 0.80],
                 [28, 0.45], [30, 0.38], [33, 0.48]]
_SQUEEZE_MARKS = [
    dict(kind="zone", y0=0.70, y1=0.84, x0=19.5, x1=25.5, label="CROWDED LONGS", color="accent", phase=2),
    dict(kind="arrow", at=28, where="low", text="FAST DROP: LONG SQUEEZE", dx=-6.0, dy=0.12, color="down", phase=3),
    dict(kind="arrow", at=30, where="low", text="FUNDING COOLS", dx=3.0, dy=0.14, color="muted", phase=4),
]

# A-68: a made-up "average year" (line style): x = half-months from January (0) to December (23).
_SEASON_PATH = [[0, 0.30], [3, 0.40], [5, 0.37], [7, 0.55], [10, 0.50], [13, 0.57], [16, 0.47], [19, 0.52],
                [21, 0.60], [23, 0.70]]
_SEASON_MARKS = [
    dict(kind="text", x=0.5, y=0.16, text="JAN", color="muted", phase=1),
    dict(kind="text", x=22.5, y=0.16, text="DEC", color="muted", phase=1),
    dict(kind="zone", y0=0.22, y1=0.76, x0=7.5, x1=19.5, label="MAY TO OCTOBER", color="muted", phase=2),
    dict(kind="text", x=3.5, y=0.66, text="JAN-APR", color="up", phase=3),
    dict(kind="text", x=21.8, y=0.84, text="NOV-DEC", color="up", phase=3),
]

LESSONS = {
    # ------------------------------------------------------------------ A-53  (topics 299, 300)
    "a53_futures_scalping_swing_trading": dict(
        code="A-53", track="A", topics=[299, 300], playlist=FUTURES,
        title="Futures Scalping vs Swing Trading",
        titles=["Futures Scalping vs Swing Trading: Costs, Margin and Overnight Risk Explained",
                "Scalping vs Swing Trading Futures with Micro Contracts (Futures Lesson 13)",
                "Should You Scalp or Swing Trade Futures? Honest Contract Math for Beginners"],
        thumb=("FUTURES", "SCALP OR", "SWING?"), thumb_tag="FUTURES LESSON 13",
        thumb_setup="impulse", panel_tag="FUTURES\nlesson 13",
        level="Futures Trading - lesson 13", seo_setup=None,
        facts_checked="2026-12-03",
        sources=[("CME Group - Micro E-mini S&P 500 contract specs",
                  "https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500.contractSpecs.html"),
                 ("Charles Schwab - E-mini S&P 500 futures", "https://schwab.com/futures/sp-500-emini"),
                 ("CME Group - Trading hours", "https://www.cmegroup.com/trading-hours"),
                 ("CME Group - Performance bonds / margins",
                  "https://www.cmegroup.com/solutions/risk-management/performance-bonds-margins.html"),
                 ("CME Group - Equity index roll dates", "https://www.cmegroup.com/trading/equity-index/rolldates.html"),
                 ("CME Group - Clearing and trading fees", "https://www.cmegroup.com/company/clearing-fees.html")],
        extra_tags=["futures scalping", "swing trading futures", "scalping vs swing trading",
                    "micro e-mini futures", "overnight margin futures", "day trading margin futures",
                    "futures weekend gap risk", "MES futures trading", "futures trading for beginners"],
        hashtags=["#futurestrading", "#scalping", "#swingtrading", "#tradingforbeginners"],
        summary=("Lesson 13 of Futures Trading at the ShinobiMaster Trading Academy. Compare scalping and swing "
                 "trading in futures with real contract specs and clearly labelled example numbers: what costs per "
                 "round trip do to small targets, how slippage changes the break-even win rate, the difference "
                 "between intraday and overnight margin, the daily break, weekend gaps and the quarterly roll. "
                 "Not financial advice; futures carry high risk. Includes a practice quiz."),
        objectives=["Scalping vs swing trading in futures, side by side",
                    "Costs per round trip on a small target, with example numbers",
                    "Why slippage changes the break-even win rate",
                    "Intraday vs overnight margin, in general terms",
                    "Holding through sessions, the daily break, weekends and the roll",
                    "Sizing a swing trade with micros, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="impulse", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE FUTURES CHART",
                          say="One futures trader is in and out of this move in ninety seconds. Another buys the "
                              "same contract and holds it for nine days."),
                     dict(phase=3, ops=0, label="AN EXAMPLE FUTURES CHART",
                          say="They trade the same market, but they pay very different costs, face different margin "
                              "rules, and carry very different risks overnight."),
                     dict(phase=5, ops=0, label="AN EXAMPLE FUTURES CHART",
                          say="Welcome back to the Futures Trading series. Today: scalping versus swing trading in "
                              "futures, with honest contract math. This is not financial advice, and futures carry "
                              "high risk."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the two styles side by side, as they work in the futures market.",
                     show="Scalping vs swing trading in futures"),
                dict(say="Then the cost of a small scalp, with example numbers, and what slippage does to it.",
                     show="Costs and slippage on small targets"),
                dict(say="Next, intraday margin versus overnight margin, and why the difference matters.",
                     show="Intraday vs overnight margin"),
                dict(say="Then holding through sessions and weekends, gaps, and the quarterly roll.",
                     show="Sessions, weekends, gaps and the roll"),
                dict(say="And finally, sizing a swing trade with micro contracts, the common mistakes, and a quiz.",
                     show="Sizing with micros, mistakes, a quiz"),
            ]),
            dict(id="styles", chapter="Two styles, one contract", kind="compare",
                 heading="Scalping vs swing trading futures",
                 cols=["", "Futures scalping", "Futures swing trading"],
                 rows=[["Typical hold", "Seconds to minutes", "Days to a few weeks"],
                       ["Target", "A few ticks", "Many points"],
                       ["Main cost problem", "Fees and slippage on every trade", "Gaps and overnight margin"],
                       ["Charts", "Tick, 1-minute, 5-minute", "Hourly, 4-hour, daily"],
                       ["Screen time", "Full focus in the session", "Short checks, plus alerts"]],
                 segs=[
                     dict(rows=0, say="In the trading styles lesson you compared styles by holding period. Now let's "
                                      "apply that to futures, where one contract can be traded in very different ways."),
                     dict(rows=1, say="A futures scalper holds for seconds to minutes. A swing trader holds for days, "
                                      "sometimes a few weeks."),
                     dict(rows=2, say="The scalper aims for a few ticks. The swing trader aims for a move of many "
                                      "points."),
                     dict(rows=3, say="Each style has its own main cost problem. For scalpers, it's fees and slippage "
                                      "on every single trade. For swing traders, it's gaps and the higher margin "
                                      "needed to hold overnight."),
                     dict(rows=4, say="Scalpers read tick charts and one or five minute charts. Swing traders mostly "
                                      "use hourly, four hour and daily charts."),
                     dict(rows=5, say="And screen time. Scalping needs full focus for the whole session. Swing trading "
                                      "needs short checks, often with price alerts doing the watching."),
                 ]),
            dict(id="specs", chapter="Contract math recap", kind="cards", fixed=True, heading="Contract math recap",
                 segs=[
                     dict(say="We'll use two real contracts from CME Group. These specs were checked at the time of "
                              "recording. Check CME's contract page for the current details.", show=None),
                     dict(say="The E-mini S&P 500, symbol E S, is worth fifty dollars per index point. Its tick is a "
                              "quarter of a point, worth twelve dollars fifty.",
                          show="ES: $50 per point, tick 0.25 = $12.50"),
                     dict(say="The Micro E-mini S&P 500, symbol M E S, is one tenth of that. Five dollars per point, "
                              "and a tick of a quarter point is worth one dollar twenty five.",
                          show="MES: $5 per point, tick 0.25 = $1.25"),
                     dict(say="So one point is four ticks. A four point move on one micro contract is worth twenty "
                              "dollars, and on one E-mini, two hundred dollars.",
                          show="4 points: MES $20, ES $200"),
                     dict(say="Everything in this lesson uses the micro, because its smaller size makes the examples "
                              "easier to follow, and the sizing more flexible.", show="Examples below use MES"),
                 ]),
            dict(id="costs", chapter="What a scalp costs", kind="compare", fixed=True,
                 heading="One MES scalp, example numbers",
                 cols=["", "Amount", "How"],
                 rows=[["Gross target", "$7.50", "6 ticks × $1.25"],
                       ["Costs per round trip", "$1.50", "Example only: fees + commission"],
                       ["Net win", "$6.00", "$7.50 - $1.50"],
                       ["Share of the win lost to costs", "20%", "$1.50 ÷ $7.50"]],
                 segs=[
                     dict(rows=0, say="Now a scalp on one micro contract. Example numbers only, not real fees. A round "
                                      "trip means the buy and the sell together."),
                     dict(rows=1, say="The scalper aims for six ticks. At one dollar twenty five a tick, that's seven "
                                      "dollars fifty, before costs."),
                     dict(rows=2, say="Futures costs come in parts: exchange and clearing fees, a small regulatory fee, "
                                      "and your broker's commission. Here we use an example total of one dollar fifty "
                                      "per round trip."),
                     dict(rows=3, say="So a winning scalp nets six dollars."),
                     dict(rows=4, say="Costs took twenty percent of the win. On a swing target of sixty points, worth "
                                      "three hundred dollars, the same one fifty would be half of one percent."),
                 ]),
            dict(id="breakeven", chapter="Costs move break-even", kind="cards", fixed=True,
                 heading="Costs move your break-even", segs=[
                     dict(say="Here's why that matters. Same scalp, same example numbers. The stop is four ticks away, "
                              "and the target is six ticks.", show="EXAMPLE: stop 4 ticks, target 6 ticks"),
                     dict(say="Before costs, a win pays seven fifty and a loss costs five dollars. You'd break even "
                              "winning forty percent of the time.", show="Before costs: break-even at 40% wins"),
                     dict(say="After costs, a win nets six dollars, and a loss costs six fifty. Now your losses are "
                              "bigger than your wins.", show="After costs: win $6.00, loss $6.50"),
                     dict(say="Break-even jumps to fifty two percent wins. Costs alone moved it up by twelve "
                              "percentage points.", show="After costs: break-even at 52% wins"),
                     dict(say="Add one tick of slippage on a winning exit, and that win drops to four seventy five. "
                              "For a scalper, every tick of slippage is a big deal.",
                          show="1 tick of slippage: win drops to $4.75"),
                 ]),
            dict(id="scalpneeds", chapter="What scalping needs", kind="cards", heading="What futures scalping needs",
                 segs=[
                     dict(say="So what does a futures scalper realistically need?", show=None),
                     dict(say="The most liquid contracts and hours. Thin markets mean wider gaps between bids and "
                              "offers, and more slippage.", show="Liquid contracts, at busy hours"),
                     dict(say="Low costs per round trip. Compare brokers' commissions carefully, and check the "
                              "exchange fee schedule for your contract.", show="Low costs per round trip"),
                     dict(say="Fast, reliable order entry, with the stop placed the moment you enter. There's no time "
                              "to think about it later.", show="Fast entry, stop placed at once"),
                     dict(say="A daily loss limit. Scalpers take many trades, so a bad day can grow quickly.",
                          show="A hard daily loss limit"),
                     dict(say="And honesty. Scalping is not a shortcut. As the trading styles lesson showed, it's one "
                              "of the hardest styles to make work after costs.", show="Not a shortcut: one of the hardest"),
                 ]),
            dict(id="hours", chapter="Sessions and the break", kind="flow", fixed=True,
                 heading="The CME Globex week (Eastern Time)",
                 nodes=[("Sunday", "Opens 6:00 PM ET"), ("Mon-Thu", "Trades almost 24 hours"),
                        ("Daily break", "5:00 to 6:00 PM ET"), ("Friday", "Closes 5:00 PM ET"),
                        ("Weekend", "No trading at all")],
                 segs=[
                     dict(upto=0, say="A swing trader holds through sessions, so you need to know the futures week. "
                                      "For most CME equity index futures, trading opens on Sunday at about six PM "
                                      "Eastern Time."),
                     dict(upto=1, say="From Monday to Thursday the market trades nearly around the clock, through the "
                                      "Asian, European and US sessions."),
                     dict(upto=2, say="There's a daily break from about five to six PM Eastern Time. Your position stays "
                                      "open, but you can't trade out of it during the break."),
                     dict(upto=3, say="The week ends on Friday at about five PM Eastern Time."),
                     dict(upto=4, say="Then nothing trades until Sunday evening. Times shift with daylight saving and "
                                      "holidays, so check CME's trading hours page for the current schedule."),
                     dict(upto=4, note="Overnight hours are often thinner. Weekends: no exits.",
                          say="Overnight hours are often quieter, with fewer orders, so prices can jump more easily. "
                              "And over the weekend, there's no way out at all."),
                 ]),
            dict(id="margin", chapter="Intraday vs overnight", kind="cards", heading="Intraday vs overnight margin",
                 segs=[
                     dict(say="Next, margin. In futures, margin is not a down payment. It's a good faith deposit "
                              "that shows you can cover losses.", show="MARGIN = a good faith deposit"),
                     dict(say="The exchange sets its own margin levels, called performance bonds. They differ by "
                              "contract, and change as markets get calmer or wilder.",
                          show="Exchange margins change with volatility"),
                     dict(say="Many brokers also offer a lower intraday margin, sometimes called day trading margin, "
                              "for positions you close before a set cut-off time.",
                          show="Brokers may offer lower intraday margin"),
                     dict(say="To hold past that cut-off, you need the full overnight margin, which is usually much "
                              "higher. If you don't have it, the broker may close your position for you.",
                          show="Holding overnight needs much more margin"),
                     dict(say="Brokers can change these levels at any time, often with little notice, so check your "
                              "broker and the exchange for the current numbers.", show="Levels change: check your broker"),
                     dict(say="And remember: low margin doesn't mean low risk. It only means more leverage, and the "
                              "losses are still yours.", show="Low margin = more leverage, not less risk"),
                 ]),
            dict(id="gap", chapter="Weekend gap, example", kind="pattern", fixed=True, path=_GAP_PATH,
                 marks=_GAP_MARKS, heading="A WEEKEND GAP (EXAMPLE)", segs=[
                     dict(upto=17, phase=1,
                          say="Here's an illustrative chart, made-up data, of a swing trade on the micro S&P contract. "
                              "Price is in an uptrend."),
                     dict(upto=17, phase=2,
                          say="The trader buys two micro contracts on a pullback, with a stop thirty points below the "
                              "entry. That's one hundred fifty dollars per contract, three hundred in total."),
                     dict(upto=17, phase=3,
                          say="On Friday the trade is in profit. The trader decides to hold it over the weekend."),
                     dict(upto=19, phase=4,
                          say="Then weekend news hits. On Sunday evening the market opens forty five points below the "
                              "entry, straight past the stop."),
                     dict(upto=24, phase=4,
                          say="The stop fills near the open, not at the stop price. The loss is about four hundred and "
                              "fifty dollars, one and a half times the planned risk. Example numbers only."),
                 ]),
            dict(id="size", chapter="Sizing a swing trade", kind="compare", fixed=True,
                 heading="$300 risk, 30-point stop (example)",
                 cols=["", "MES (micro)", "ES (E-mini)"],
                 rows=[["Value per point", "$5", "$50"], ["Risk per contract", "30 × $5 = $150", "30 × $50 = $1,500"],
                       ["Contracts for $300 risk", "$300 ÷ $150 = 2", "None: 1 contract is 5× the budget"],
                       ["If price gaps 45 points", "2 × 45 × $5 = $450", "1 × 45 × $50 = $2,250"]],
                 segs=[
                     dict(rows=0, say="Let's look at the sizing behind that trade. The plan risks three hundred dollars, "
                                      "with a thirty point stop. Example numbers only."),
                     dict(rows=1, say="The micro is worth five dollars a point. The E-mini, fifty dollars a point."),
                     dict(rows=2, say="So a thirty point stop risks one hundred fifty dollars on one micro, and one "
                                      "thousand five hundred on one E-mini."),
                     dict(rows=3, say="With a three hundred dollar budget, that's two micros. Even one E-mini would "
                                      "risk five times the budget, so the honest answer is: no E-mini trade."),
                     dict(rows=4, say="And the gap row. With two micros, a forty five point gap costs four hundred fifty "
                                      "dollars. With one E-mini, it would be two thousand two hundred fifty. Wide swing "
                                      "stops are why micros are so useful."),
                 ]),
            dict(id="roll", chapter="Swings and the roll", kind="cards", fixed=True, heading="Swing trades and the roll",
                 segs=[
                     dict(say="One more thing swing traders must plan for: expiration.", show=None),
                     dict(say="Equity index futures have quarterly contracts: March, June, September and December. "
                              "They expire on the third Friday of the contract month.",
                          show="Quarterly: Mar, Jun, Sep, Dec, 3rd Friday"),
                     dict(say="CME's roll date for equity products is the Monday before that third Friday. After it, "
                              "most trading moves to the next contract.", show="Roll date: the Monday before"),
                     dict(say="A scalper rarely notices, because every trade is closed within minutes. A swing trade "
                              "that's open near the roll must be closed, or rolled into the next contract.",
                          show="A swing trade may need to be rolled"),
                     dict(say="Rolling means closing the old contract and opening the new one, so it costs a round "
                              "trip, and the two prices are usually a little different.", show="Rolling = one more round trip"),
                     dict(say="Check CME's roll calendar for the exact dates, and remember that commodities like gold "
                              "and oil have their own calendars.", show="Check CME's roll calendar"),
                 ]),
            dict(id="mistakes", chapter="When each one fails", kind="compare", heading="How each style usually fails",
                 cols=["", "Scalping", "Swing trading"],
                 rows=[["Classic mistake", "Overtrading after a loss", "Holding a day trade overnight"],
                       ["Hidden cost", "Fees and slippage add up", "Gaps past the stop"],
                       ["Margin trap", "Using all intraday leverage", "Missing the overnight margin"],
                       ["Mindset trap", "Revenge trading", "Moving the stop wider"]],
                 segs=[
                     dict(rows=0, say="Every style fails in its own way. Here are the usual ones, so you can spot them "
                                      "early."),
                     dict(rows=1, say="Scalpers often overtrade after a loss, trying to win it back fast. Swing traders "
                                      "often turn a losing day trade into an overnight hold, with no plan."),
                     dict(rows=2, say="For scalpers, fees and slippage quietly add up over hundreds of trades. For swing "
                                      "traders, the hidden cost is the gap that jumps past the stop."),
                     dict(rows=3, say="Scalpers can be tempted to use every bit of low intraday margin. Swing traders can "
                                      "forget they need the full overnight margin to hold."),
                     dict(rows=4, say="And the mindset traps: revenge trading for scalpers, and moving the stop wider for "
                                      "swing traders. Both turn small planned losses into big unplanned ones."),
                 ]),
            dict(id="choose", chapter="Choosing your style", kind="cards", heading="A checklist before you choose",
                 segs=[
                     dict(say="Before you pick a futures style, answer these questions honestly, and write the "
                              "answers down.", show=None),
                     dict(say="When can you actually watch the market? Scalping needs you there during busy hours. "
                              "Swing trading needs only short daily checks.", show="When can you watch the market?"),
                     dict(say="Can your account handle the stop your style needs, with micros, at your risk per "
                              "trade?", show="Can you size the stop with micros?"),
                     dict(say="Have you tested your strategy with realistic costs and slippage included?",
                          show="Tested with realistic costs?"),
                     dict(say="Do you know your broker's intraday cut-off time and overnight margin for your contract?",
                          show="Know the cut-off and overnight margin?"),
                     dict(say="And do you have a rule for weekends, news events and the roll? If any answer is no, "
                              "stay on a demo account until it's yes.", show="Rules for weekends, news and the roll"),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="An MES scalp targets 6 ticks. What is the gross win on one contract?",
                          options=["$7.50", "$30", "$75"], answer=0, tag="TICK MATH"),
                     dict(text="Who carries the weekend gap risk?",
                          options=["A scalper who is flat", "A swing trader holding", "Both equally"], answer=1,
                          tag="GAP RISK"),
                     dict(text="Risk $300, stop 30 points. How many MES contracts?",
                          options=["1", "2", "6"], answer=1, tag="POSITION SIZE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A micro S&P scalp targets six ticks. What is the gross win on "
                             "one contract? A, seven dollars fifty. B, thirty dollars. Or C, seventy five dollars.",
                          "The answer is A, seven dollars fifty.",
                          "One micro tick is worth one dollar twenty five, and six times one twenty five is seven fifty. "
                          "And that's before costs.") +
                       _q(1, "Question two. Who carries the weekend gap risk? A, a scalper who is flat. B, a swing "
                             "trader holding a position. Or C, both equally.",
                          "The answer is B, the swing trader holding a position.",
                          "A scalper who is flat has nothing to gap. A position held over the weekend can open far past "
                          "its stop on Sunday evening.") +
                       _q(2, "Question three. You risk three hundred dollars with a thirty point stop. How many micro "
                             "S&P contracts can you trade? A, one. B, two. Or C, six.",
                          "The answer is B, two contracts.",
                          "Thirty points times five dollars is one hundred fifty dollars per contract. Three hundred "
                          "divided by one fifty is two.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Futures scalpers hold for seconds to minutes. Swing traders hold for days to weeks, through "
                         "sessions and weekends.", show="Scalp: minutes. Swing: days to weeks."),
                dict(say="On small targets, costs per round trip and slippage take a big share of every win, and push "
                         "your break-even win rate up.", show="Costs push the scalper's break-even up"),
                dict(say="Intraday margin is a broker offer with a cut-off time. Holding overnight needs much more, and "
                         "every level can change.", show="Overnight margin is much higher"),
                dict(say="Swing trades face the daily break, weekend gaps and the quarterly roll. Plan for all three.",
                     show="Plan for the break, gaps and the roll"),
                dict(say="Micros make wide swing stops possible at small risk. Size from the stop, never from the "
                         "margin.", show="Size from the stop, not the margin"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Futures Trading lesson, we'll open the order book: depth of market, and time and "
                         "sales, and what they can and can't tell you.",
                     show="Next: Order Book, DOM and Time and Sales"),
                dict(say="Every lesson in this series is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in lesson fourteen.", show="See you in lesson 14"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-65  (topics 516, 517)
    "a65_gann_angles_andrews_pitchfork": dict(
        code="A-65", track="A", topics=[516, 517], playlist=BEYOND,
        title="Gann Angles and Andrews' Pitchfork",
        titles=["Gann Angles and Andrews' Pitchfork Explained Honestly (How to Draw Them, and Their Limits)",
                "Gann Fan 1x1 Line and Andrews' Pitchfork for Beginners (Beyond the Chart Lesson 2)",
                "How to Draw Andrews' Pitchfork and Gann Angles, Step by Step"],
        thumb=("GANN ANGLES", "& PITCHFORK", "EXPLAINED"), thumb_tag="LESSON 2",
        thumb_setup="trendline", panel_tag="BEYOND THE CHART\nlesson 2",
        level="Markets Beyond the Chart - lesson 2", seo_setup="trendline",
        facts_checked="2026-12-03",
        sources=[("StockCharts ChartSchool - Andrews' Pitchfork",
                  "https://chartschool.stockcharts.com/table-of-contents/chart-analysis/chart-annotation-tools/andrews-pitchfork"),
                 ("TradingView - Gann fan drawing tool", "https://www.tradingview.com/support/solutions/43000518151/"),
                 ("Investopedia - Gann angles", "https://www.investopedia.com/terms/g/gannangles.asp")],
        extra_tags=["gann angles", "gann fan explained", "1x1 gann angle", "andrews pitchfork",
                    "how to draw andrews pitchfork", "median line trading", "pitchfork trading",
                    "technical analysis drawing tools", "trading course"],
        hashtags=["#technicalanalysis", "#gann", "#pitchfork", "#learntotrade"],
        summary=("Lesson 2 of Markets Beyond the Chart at the ShinobiMaster Trading Academy. Learn what a Gann "
                 "angle is (the 1x1 line: one unit of price per unit of time), how a Gann fan is drawn, and why "
                 "it depends completely on the price and time scale you choose. Then draw Andrews' Pitchfork from "
                 "three pivots, with its median line and two parallel lines, using a worked example with simple "
                 "numbers. Both are subjective tools; we cover their limits honestly. Includes a practice quiz."),
        objectives=["What W. D. Gann's angles try to measure",
                    "The 1x1 line and the Gann fan, step by step",
                    "Why Gann angles depend on the chart scale",
                    "Andrews' Pitchfork: three pivots and the median line",
                    "A worked pitchfork example with simple numbers",
                    "Honest limits of both tools, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", path=_FORK_PATH, marks=_FORK_INTRO,
                 heading="AN EXAMPLE PRICE CHART", segs=[
                     dict(upto=34, phase=1,
                          say="Some traders draw more than horizontal levels and simple trendlines. They draw angles "
                              "and channels that try to project where a trend might go next."),
                     dict(upto=34, phase=2,
                          say="Lines like these come from two old tools: Gann angles and Andrews' Pitchfork. You'll "
                              "see them in most charting platforms."),
                     dict(upto=34, phase=2,
                          say="Welcome back to Markets Beyond the Chart. Today you'll learn how both tools are drawn, "
                              "what they try to show, and honestly, where they fall short."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the idea behind Gann angles: linking price and time.",
                     show="Gann's idea: price and time together"),
                dict(say="Then the one by one line and the Gann fan, drawn step by step.", show="The 1x1 line and the fan"),
                dict(say="Next, the big catch: why Gann angles depend on your chart's scale.",
                     show="Why the chart scale changes everything"),
                dict(say="Then Andrews' Pitchfork: three pivots, a median line, and two parallel lines, with a "
                         "worked example.", show="Andrews' Pitchfork, with a worked example"),
                dict(say="And finally, the honest limits of both tools, a practice routine, and a quiz.",
                     show="Honest limits, practice, and a quiz"),
            ]),
            dict(id="subjective", chapter="Two subjective tools", kind="cards", heading="Two subjective tools", segs=[
                dict(say="Before we draw anything, one important point.", show=None),
                dict(say="Both of these tools are subjective. That means two traders can draw them differently on "
                         "the same chart, and both can say they did it correctly.",
                     show="SUBJECTIVE: two traders, two drawings"),
                dict(say="Gann angles are named after W. D. Gann, a trader from the early twentieth century, who "
                         "believed price and time were closely linked.", show="Gann: price and time are linked"),
                dict(say="Andrews' Pitchfork is named after Alan Andrews, who taught a channel built from three turning "
                         "points.", show="Andrews: a channel from three pivots"),
                dict(say="Neither tool predicts the future. At best, they give you possible areas to watch, like "
                         "support and resistance do.", show="Areas to watch, not predictions"),
                dict(say="So treat them as ways to organise a chart, and always test them before you trust them.",
                     show="Organise the chart, then test"),
            ]),
            dict(id="onebyone", chapter="The 1x1 line", kind="cards", fixed=True, heading="The 1x1 line", segs=[
                dict(say="Gann's most important line is called the one by one, written one x one. Example numbers "
                         "only.", show="EXAMPLE NUMBERS ONLY"),
                dict(say="The one by one rises one unit of price for every one unit of time. For example, one dollar "
                         "per day, starting from a swing low.", show="1x1 = 1 unit of price per 1 unit of time"),
                dict(say="So if a one by one starts at a low of fifty dollars, and one unit is one dollar per day, "
                         "after ten days the line is at sixty dollars.", show="Start $50, $1 a day: after 10 days, $60"),
                dict(say="A two by one is steeper. It rises two units of price per unit of time, so two dollars a day "
                         "in this example.", show="2x1 = 2 units of price per unit of time"),
                dict(say="A one by two is flatter. It rises one unit of price every two units of time, so fifty "
                         "cents a day here.", show="1x2 = 1 unit of price per 2 units of time"),
                dict(say="Price above a rising one by one is read as a strong trend. Price below it is read as a "
                         "weaker one.", show="Above the 1x1 = strong. Below = weaker."),
            ]),
            dict(id="fan", chapter="Drawing a Gann fan", kind="pattern", path=_GANN_PATH, marks=_GANN_MARKS,
                 heading="A GANN FAN (EXAMPLE)", segs=[
                     dict(upto=3, phase=1,
                          say="Here's an illustrative chart, made-up data. A Gann fan starts at a clear turning point. "
                              "Here, that's a swing low."),
                     dict(upto=18, phase=2,
                          say="From that low, you draw the one by one, rising at your chosen rate of price per candle. "
                              "As the trend grows, price stays above it."),
                     dict(upto=18, phase=3,
                          say="Then the other lines of the fan. The steeper two by one above, and the flatter one by "
                              "two below. Real fans have more lines, but these three show the idea."),
                     dict(upto=18, phase=4,
                          say="Early on, a pullback dips to the one by one and holds there. Gann followers read that "
                              "as the line acting like support."),
                     dict(upto=32, phase=5,
                          say="Later, price breaks below the one by one. Gann's idea was that price then tends to move "
                              "toward the next line down, here the one by two."),
                     dict(upto=32, phase=5,
                          say="Notice that word: tends. Sometimes price stops there, and sometimes it slices straight "
                              "through. The fan doesn't tell you which."),
                 ]),
            dict(id="scale", chapter="The scale problem", kind="compare", fixed=True,
                 heading="Same 1x1 idea, two different units",
                 cols=["", "Unit A: $1 a day", "Unit B: $0.25 a day"],
                 rows=[["Start (swing low)", "$50", "$50"], ["After 10 days", "$50 + $10 = $60", "$50 + $2.50 = $52.50"],
                       ["Rise as a percent", "20%", "5%"], ["Which one is right?", "No single answer", "No single answer"]],
                 segs=[
                     dict(rows=0, say="Here's the biggest problem with Gann angles. What is one unit of price? Gann's "
                                      "tool doesn't decide that for you. Example numbers only."),
                     dict(rows=1, say="Two traders start a one by one from the same fifty dollar low."),
                     dict(rows=2, say="Trader A uses one dollar per day. After ten days, the line is at sixty. Trader B "
                                      "uses twenty five cents per day, so the line is only at fifty two fifty."),
                     dict(rows=3, say="That's a twenty percent rise against a five percent rise, from the same tool."),
                     dict(rows=4, say="And on screen, the angle you see changes every time you zoom or stretch the price "
                                      "axis. A forty five degree line only means something once you fix the scale."),
                     dict(rows=4, say="Some platforms ask you to set the price per bar yourself. That choice is the "
                                      "whole tool, so write it down, and keep it the same when you test."),
                 ]),
            dict(id="ganngood", chapter="How Gann lines are used", kind="cards", heading="How Gann lines are used",
                 segs=[
                     dict(say="So how do traders who like Gann angles actually use them?", show=None),
                     dict(say="As a speed check on a trend. Is price rising faster or slower than the rate you chose?",
                          show="A speed check on the trend"),
                     dict(say="As possible support in an uptrend, or resistance in a downtrend, just like a trendline.",
                          show="Possible support or resistance"),
                     dict(say="And as a warning. When a strong trend falls below its one by one, it may be losing "
                              "speed.", show="A break of the 1x1 = losing speed?"),
                     dict(say="Gann also wrote about time cycles and squares of price and time. Those ideas are far "
                              "more complex, and much harder to test, so we leave them out here.",
                          show="Gann's cycles: complex and hard to test"),
                 ]),
            dict(id="fork", chapter="Andrews' Pitchfork", kind="cards", heading="Andrews' Pitchfork", segs=[
                dict(say="Now the second tool.", show=None),
                dict(say="Andrews' Pitchfork is a trend channel made of three lines: a median line in the middle, and "
                         "two parallel lines, one on each side, at equal distance.",
                     show="A median line + 2 parallel lines"),
                dict(say="It's drawn from three pivots, also called turning points, picked from left to right on the "
                         "chart.", show="Built from 3 pivots, left to right"),
                dict(say="In an uptrend, pivot one is usually a swing low, pivot two the next swing high, and pivot "
                         "three the next swing low.", show="Uptrend: low, high, low"),
                dict(say="In a downtrend it's the opposite: a high, then a low, then a lower high.",
                     show="Downtrend: high, low, high"),
                dict(say="Unlike the Gann fan, the slope comes from the pivots themselves, not from a unit you choose. "
                         "But choosing the pivots is still up to you.", show="Slope from the pivots, not a chosen unit"),
            ]),
            dict(id="draw", chapter="Drawing the pitchfork", kind="pattern", path=_FORK_PATH, marks=_FORK_MARKS,
                 heading="DRAWING THE PITCHFORK", segs=[
                     dict(upto=13, phase=1,
                          say="Here's another illustrative chart. First, mark the three pivots: the low at one, the "
                              "high at two, and the next low at three."),
                     dict(upto=13, phase=2,
                          say="Second, join pivots two and three, and find the point halfway between them. That's the "
                              "midpoint."),
                     dict(upto=13, phase=3,
                          say="Third, draw the median line. It starts at pivot one, and passes through that midpoint, "
                              "then keeps going to the right."),
                     dict(upto=13, phase=4,
                          say="Fourth, draw two lines parallel to the median, one through pivot two, and one through "
                              "pivot three. That's the full pitchfork."),
                     dict(upto=13, phase=4,
                          say="Your charting platform does the geometry. Your job is to choose the three pivots well, "
                              "and that's where most of the judgement lies."),
                 ]),
            dict(id="action", chapter="The pitchfork in action", kind="pattern", path=_FORK_PATH,
                 marks=_FORK_ACTION, heading="READING THE PITCHFORK", segs=[
                     dict(upto=18, phase=5,
                          say="Now let's watch price after the fork is drawn. Same illustrative chart. Pitchfork users "
                              "expect price to come back to the median line often."),
                     dict(upto=18, phase=5,
                          say="Here it does. The rally from pivot three reaches the median line, and pauses."),
                     dict(upto=29, phase=6,
                          say="In an uptrend, the lower line is watched as support. Here, two pullbacks hold near it, "
                              "and the channel stays intact."),
                     dict(upto=34, phase=7,
                          say="Then price closes clearly below the lower line. Pitchfork users read that as a sign the "
                              "trend inside this channel may be over."),
                     dict(upto=34, phase=7,
                          say="Remember, this chart was made up to show the idea neatly. On real charts, price often "
                              "overshoots the lines, or ignores them completely."),
                 ]),
            dict(id="worked", chapter="A worked example", kind="compare", fixed=True,
                 heading="Pitchfork with example numbers",
                 cols=["", "Calculation", "Result"],
                 rows=[["Pivots", "1: $90 at bar 0, 2: $120 at bar 8, 3: $100 at bar 12", "Low, high, low"],
                       ["Midpoint of 2 and 3", "($120 + $100) ÷ 2, at bar 10", "$110"],
                       ["Median line slope", "($110 - $90) ÷ 10 bars", "$2 per bar"],
                       ["Lines at bar 20", "Median 90 + 2 × 20, upper 120 + 2 × 12", "$130 and $144"],
                       ["Lower line at bar 20", "100 + 2 × 8", "$116"]],
                 segs=[
                     dict(rows=0, say="Let's do the geometry once by hand, with example numbers only, so the tool stops "
                                      "being a mystery."),
                     dict(rows=1, say="Pivot one is a low at ninety dollars, on bar zero. Pivot two is a high at one "
                                      "hundred twenty, on bar eight. Pivot three is a low at one hundred, on bar twelve."),
                     dict(rows=2, say="The midpoint of pivots two and three is halfway in price and in time: one hundred "
                                      "ten dollars, at bar ten."),
                     dict(rows=3, say="The median line rises from ninety to one hundred ten over ten bars. That's a "
                                      "slope of two dollars per bar."),
                     dict(rows=4, say="So at bar twenty, the median line is at one hundred thirty. The upper line, "
                                      "starting from pivot two, is at one hundred forty four."),
                     dict(rows=5, say="And the lower line, from pivot three, is at one hundred sixteen. Both outer lines "
                                      "are fourteen dollars from the median. Equal distance, as the tool requires."),
                 ]),
            dict(id="limits", chapter="Limits and criticism", kind="cards", heading="Honest limits of both tools",
                 segs=[
                     dict(say="Now the honest part. Both tools have real weaknesses.", show=None),
                     dict(say="Pivot choice changes everything. Move pivot one to a different low, and the pitchfork's "
                              "slope changes completely.", show="Different pivots = a different fork"),
                     dict(say="Gann angles depend on the price unit you choose, and on how the chart is scaled. "
                              "There's no single correct setting.", show="Gann: no single correct scale"),
                     dict(say="Hindsight bias. On an old chart, it's easy to find the one drawing that fits perfectly, "
                              "and forget the many that didn't.", show="Hindsight makes them look perfect"),
                     dict(say="And there is little strong, independent evidence that either tool gives an edge on its "
                              "own. Many claims about Gann online are not supported by testing.",
                          show="Little strong evidence of an edge alone"),
                     dict(say="If you use them, use them like trendlines: as areas to watch, combined with structure "
                              "and risk rules you've tested.", show="Use them like trendlines, with tested rules"),
                 ]),
            dict(id="compare", chapter="Gann vs pitchfork", kind="compare", heading="Gann fan vs Andrews' Pitchfork",
                 cols=["", "Gann fan", "Andrews' Pitchfork"],
                 rows=[["Starts from", "One swing high or low", "Three pivots"],
                       ["Slope comes from", "A price-per-time unit you pick", "The pivots themselves"],
                       ["Main lines", "1x1, plus faster and slower angles", "Median line + 2 parallels"],
                       ["Biggest weakness", "Depends on scale and unit", "Depends on pivot choice"]],
                 segs=[
                     dict(rows=0, say="Let's compare the two tools side by side."),
                     dict(rows=1, say="A Gann fan starts from one swing high or low. A pitchfork needs three pivots."),
                     dict(rows=2, say="The Gann fan's slope comes from a rate you choose. The pitchfork's slope comes "
                                      "from the pivots."),
                     dict(rows=3, say="The fan's key line is the one by one, with faster and slower angles around it. "
                                      "The pitchfork has a median line and two parallels."),
                     dict(rows=4, say="And their biggest weaknesses. The fan depends on scale. The pitchfork depends on "
                                      "which pivots you pick. Both depend on you."),
                 ]),
            dict(id="practice", chapter="A practice routine", kind="cards", heading="A practice routine", segs=[
                dict(say="If you want to explore these tools, here's a careful way to practise.", show=None),
                dict(say="Write your rules first: which pivots count, which price unit you use for Gann, and which "
                         "timeframe.", show="1. Write the drawing rules first"),
                dict(say="Scroll back on a chart, hide the right side, and draw using only what you could see at the "
                         "time.", show="2. Hide the future, then draw"),
                dict(say="Then move forward candle by candle, and record every touch, bounce and break, including "
                         "the ones that failed.", show="3. Record every touch, hit or miss"),
                dict(say="Repeat it on many charts before you decide anything. A handful of good examples proves "
                         "nothing.", show="4. Many charts, not a few nice ones"),
                dict(say="And practise on a demo account only. This is not financial advice.",
                     show="5. Demo only, not financial advice"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="What does a Gann 1x1 line represent?",
                          options=["1 unit of price per 1 unit of time", "A 45° line on any chart", "1% a day"],
                          answer=0, tag="THE 1x1 LINE"),
                     dict(text="The pitchfork's median line starts at pivot 1 and passes through...",
                          options=["Pivot 3", "The midpoint of pivots 2 and 3", "The highest close"], answer=1,
                          tag="MEDIAN LINE"),
                     dict(text="Pivot 2 is $120 and pivot 3 is $100. What price is the midpoint?",
                          options=["$105", "$110", "$220"], answer=1, tag="MIDPOINT"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. What does a Gann one by one line represent? A, one unit of price "
                             "per one unit of time. B, a forty five degree line on any chart. Or C, one percent a day.",
                          "The answer is A, one unit of price per one unit of time.",
                          "It only looks like forty five degrees when the chart scale matches your chosen unit. Zoom, "
                          "and the angle on screen changes.") +
                       _q(1, "Question two. The pitchfork's median line starts at pivot one and passes through what? A, "
                             "pivot three. B, the midpoint of pivots two and three. Or C, the highest close.",
                          "The answer is B, the midpoint of pivots two and three.",
                          "Then the two outer lines are drawn parallel to it, through pivots two and three.") +
                       _q(2, "Question three. Pivot two is at one hundred twenty dollars, and pivot three is at one "
                             "hundred. What price is the midpoint? A, one hundred five. B, one hundred ten. Or C, two "
                             "hundred twenty.",
                          "The answer is B, one hundred ten dollars.",
                          "Add the two prices and divide by two. One hundred twenty plus one hundred is two hundred "
                          "twenty, and half of that is one hundred ten.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A Gann one by one line rises one unit of price per unit of time, from a swing high or low. "
                         "The fan adds faster and slower lines.", show="1x1: one unit of price per unit of time"),
                dict(say="Gann angles depend completely on the unit and scale you choose. There's no single right "
                         "setting.", show="Gann depends on scale and unit"),
                dict(say="Andrews' Pitchfork uses three pivots. The median line runs from pivot one through the "
                         "midpoint of two and three.", show="Pitchfork: 3 pivots, median through the midpoint"),
                dict(say="The two outer lines are parallel to the median, and watched as support and resistance.",
                     show="Outer lines: possible support and resistance"),
                dict(say="Both tools are subjective, easy to fit in hindsight, and need honest testing.",
                     show="Subjective: test before you trust"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson of Markets Beyond the Chart, we'll look at intermarket analysis: the US "
                         "dollar index, Treasury yields, the VIX, and E S versus N Q.",
                     show="Next: Intermarket Analysis"),
                dict(say="Every lesson in this series is in the Markets Beyond the Chart playlist.",
                     show="All lessons: Markets Beyond the Chart"),
                dict(say="Thanks for watching, and see you in lesson three.", show="See you in lesson 3"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-66  (topic 518)
    "a66_intermarket_analysis_dxy_yields": dict(
        code="A-66", track="A", topics=[518], playlist=BEYOND,
        title="Intermarket Analysis: DXY, Yields, VIX, ES vs NQ",
        titles=["Intermarket Analysis for Beginners: Dollar Index, Treasury Yields, VIX and ES vs NQ",
                "What DXY, the 10-Year Yield and the VIX Tell Traders (Beyond the Chart Lesson 3)",
                "ES vs NQ Relative Strength and Intermarket Analysis, Explained Honestly"],
        thumb=("DXY, YIELDS", "& THE VIX", "INTERMARKET"), thumb_tag="LESSON 3",
        thumb_setup="sr_flip", panel_tag="BEYOND THE CHART\nlesson 3",
        level="Markets Beyond the Chart - lesson 3", seo_setup=None,
        facts_checked="2026-12-03",
        sources=[("ICE - U.S. Dollar Index components and weights",
                  "https://www.ice.com/insights/indexation-and-etfs/managing-us-dollar-risk-in-uncertain_times"),
                 ("Cboe - What the VIX index attempts to measure",
                  "https://www.cboe.com/insights/posts/what-the-vix-and-vix-1-d-indices-attempt-to-measure-and-how-they-differ"),
                 ("U.S. Treasury - Interest rate statistics",
                  "https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics"),
                 ("Charles Schwab - E-mini S&P 500 futures", "https://schwab.com/futures/sp-500-emini"),
                 ("Charles Schwab - E-mini Nasdaq-100 futures", "https://schwab.com/futures/nasdaq-100-emini")],
        extra_tags=["intermarket analysis", "what is DXY", "us dollar index explained", "treasury yields explained",
                    "what is the VIX", "VIX explained for beginners", "ES vs NQ", "relative strength trading",
                    "10 year yield and stocks"],
        hashtags=["#intermarket", "#VIX", "#DXY", "#learntotrade"],
        summary=("Lesson 3 of Markets Beyond the Chart at the ShinobiMaster Trading Academy. Learn what the US "
                 "dollar index (DXY) measures, how Treasury yields and bond prices move against each other, what the "
                 "Cboe VIX index measures, and how to compare ES and NQ for relative strength, with simple example "
                 "numbers. Every relationship here is a tendency that changes over time, never a rule. Includes a "
                 "pre-market checklist and a practice quiz."),
        objectives=["What intermarket analysis is, and what it isn't",
                    "The US dollar index (DXY) and what's inside it",
                    "Treasury yields, and why they move against bond prices",
                    "What the VIX measures, with example numbers",
                    "ES vs NQ: reading relative strength",
                    "Why these links change over time, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_flip", dir="bear", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Your stock index chart looks fine. Then, in a few minutes, it drops hard, and nothing on "
                              "your chart warned you."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Often the clue was in another market: the dollar jumping, bond yields rising, or a "
                              "measure of fear spiking. Markets are connected."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Markets Beyond the Chart. Today: the dollar index, Treasury yields, the "
                              "VIX, and E S versus N Q. And why every link between them is a tendency, never a rule."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what intermarket analysis is, and what it can't do.",
                     show="What intermarket analysis is"),
                dict(say="Then the US dollar index, and Treasury yields, including why yields and bond prices move "
                         "in opposite directions.", show="The dollar index and Treasury yields"),
                dict(say="Next, the VIX: what it really measures, with example numbers.", show="What the VIX measures"),
                dict(say="Then E S versus N Q, and how to read relative strength between them.",
                     show="ES vs NQ relative strength"),
                dict(say="And finally, why these relationships change, a simple checklist, and a quiz.",
                     show="Changing links, a checklist, a quiz"),
            ]),
            dict(id="what", chapter="What is intermarket?", kind="cards", heading="What is intermarket analysis?",
                 segs=[
                     dict(say="Let's start with the idea.", show=None),
                     dict(say="Intermarket analysis means watching how different markets affect each other: "
                              "currencies, bonds, stocks, commodities and volatility.",
                          show="How markets affect each other"),
                     dict(say="Big money moves between these markets. When it leaves one, it often goes into another, "
                              "and that can show up on several charts at once.", show="Money moves between markets"),
                     dict(say="It's most useful as context: is the background calm or stressed, helpful or hostile "
                              "for the trade you're planning?", show="Context: calm or stressed?"),
                     dict(say="It is not a timing tool. Another market moving doesn't tell you exactly when or how far "
                              "your market will move.", show="Context, not a timing signal"),
                     dict(say="And every relationship in this lesson is a tendency. Tendencies weaken, flip, and come "
                              "back. We'll come back to that at the end.", show="Tendencies, never rules"),
                 ]),
            dict(id="dxy", chapter="The US dollar index", kind="cards", fixed=True, heading="The US dollar index (DXY)",
                 segs=[
                     dict(say="First, the US dollar index, often called by its symbol, D X Y. It's calculated by ICE, "
                              "the Intercontinental Exchange.", show="DXY: the US dollar index, from ICE"),
                     dict(say="It measures the dollar against a basket of six currencies: the euro, Japanese yen, "
                              "British pound, Canadian dollar, Swedish krona and Swiss franc.",
                          show="6 currencies: EUR, JPY, GBP, CAD, SEK, CHF"),
                     dict(say="The euro has by far the biggest weight, about fifty seven point six percent, according "
                              "to ICE at the time of recording.", show="Euro weight: about 57.6%"),
                     dict(say="The index started at one hundred in March nineteen seventy three. Above one hundred "
                              "means the dollar is stronger against this basket than it was then.",
                          show="Base: 100 in March 1973"),
                     dict(say="Because the euro is so heavy, D X Y often moves like an upside down chart of the euro "
                              "against the dollar.", show="Often moves like EUR/USD upside down"),
                     dict(say="One limit: the basket leaves out big trading partners like China and Mexico, so it's a "
                              "partial view of the dollar.", show="A partial view: no CNY or MXN"),
                 ]),
            dict(id="dxyuse", chapter="Why the dollar matters", kind="cards", heading="Why the dollar matters",
                 segs=[
                     dict(say="So why do traders in other markets watch the dollar?", show=None),
                     dict(say="Many commodities, like gold and oil, are priced in dollars. A stronger dollar often "
                              "puts pressure on them, and a weaker dollar can help them.",
                          show="Commodities: often pressured by a strong dollar"),
                     dict(say="Large US companies earn a lot abroad. A strong dollar can shrink those foreign earnings "
                              "when they're converted back.", show="Strong dollar can shrink foreign earnings"),
                     dict(say="A sudden dollar jump can also be a sign of stress, when investors rush into dollars for "
                              "safety.", show="A sudden jump can signal stress"),
                     dict(say="But notice the words often and can. There have been long periods when stocks and the "
                              "dollar rose together.", show="Often, not always"),
                 ]),
            dict(id="yields", chapter="Treasury yields", kind="cards", fixed=True, heading="Treasury yields",
                 segs=[
                     dict(say="Next, Treasury yields. Treasuries are bonds issued by the US government. The yield is "
                              "the yearly return you'd get for buying one at today's price.",
                          show="YIELD = yearly return at today's price"),
                     dict(say="Here's the key idea, with example numbers. A bond pays forty dollars a year. If it costs "
                              "one thousand dollars, the yield is four percent.", show="$40 a year ÷ $1,000 = 4%"),
                     dict(say="If the bond's price falls to eight hundred dollars, the same forty dollars is now a "
                              "five percent yield.", show="$40 a year ÷ $800 = 5%"),
                     dict(say="So when bond prices fall, yields rise. When bond prices rise, yields fall. They always "
                              "move in opposite directions.", show="Bond prices down = yields up"),
                     dict(say="Traders watch the ten year Treasury yield most of all. Many loans and mortgages are "
                              "priced off longer-term rates like it.", show="The 10-year: a key benchmark"),
                     dict(say="The US Treasury publishes daily yield curve rates on its website, if you want an "
                              "official source.", show="Official data: treasury.gov"),
                 ]),
            dict(id="yuse", chapter="Why yields matter", kind="cards", heading="Why yields matter to stocks",
                 segs=[
                     dict(say="Why would a stock trader care about bond yields?", show=None),
                     dict(say="Competition. When safe bonds pay more, some investors need less reason to own riskier "
                              "stocks.", show="Higher safe yields compete with stocks"),
                     dict(say="Valuation. Companies valued mostly on profits far in the future can be hit harder when "
                              "yields rise, because future money is worth less today.",
                          show="Far-future profits are worth less today"),
                     dict(say="Speed matters too. A sudden, sharp jump in yields often worries markets more than a "
                              "slow, steady rise.", show="Sudden jumps worry markets more"),
                     dict(say="But the reason yields move matters. Yields rising on strong growth can feel very "
                              "different from yields rising on inflation fears.", show="Why yields move matters"),
                 ]),
            dict(id="vix", chapter="What the VIX measures", kind="cards", fixed=True, heading="What the VIX measures",
                 segs=[
                     dict(say="Now the VIX, the Cboe Volatility Index. It's often called the fear gauge, but let's be "
                              "precise about what it measures.", show="VIX: the Cboe Volatility Index"),
                     dict(say="According to Cboe, it estimates the expected volatility of the S&P 500 over the next "
                              "thirty days.", show="Expected S&P 500 volatility, next 30 days"),
                     dict(say="It's calculated from the prices of S&P 500 index options. When traders pay more for "
                              "options, the VIX goes up.", show="Built from S&P 500 option prices"),
                     dict(say="It's quoted as a yearly percentage. A rough rule of thumb: divide by about three and a "
                              "half to get a one month figure. Example: a VIX of twenty suggests moves of about six "
                              "percent over a month.", show="Example: VIX 20 ≈ about 6% over a month"),
                     dict(say="Important: the VIX doesn't say which direction. It measures how big the market expects "
                              "moves to be, up or down.", show="Size of expected moves, not direction"),
                 ]),
            dict(id="vixuse", chapter="Reading the VIX", kind="cards", heading="Reading the VIX", segs=[
                dict(say="How do traders use the VIX in practice?", show=None),
                dict(say="The VIX often rises when stocks fall quickly, because demand for protection jumps. That's "
                         "a tendency, not a law.", show="Often rises when stocks drop fast"),
                dict(say="A rising VIX usually means wider daily ranges, so many traders use smaller size and wider "
                         "stops, or simply trade less.", show="Higher VIX: wider ranges, smaller size"),
                dict(say="A low VIX means calm expectations, not safety. Calm periods can end suddenly.",
                     show="Low VIX = calm, not safe"),
                dict(say="And the VIX itself can't be bought directly. Products linked to it behave very differently "
                         "from the index, and can lose value over time. They're for experienced traders only.",
                     show="VIX products: complex, not the index itself"),
            ]),
            dict(id="esnq", chapter="ES vs NQ", kind="compare", fixed=True, heading="ES vs NQ: two index futures",
                 cols=["", "ES (E-mini S&P 500)", "NQ (E-mini Nasdaq-100)"],
                 rows=[["Tracks", "500 large US companies", "100 large Nasdaq-listed non-financials"],
                       ["Mix", "Broad: many sectors", "Heavy in technology"],
                       ["Often", "The broad market's mood", "Growth and tech mood"],
                       ["Usually moves", "Less in % terms", "More in % terms"]],
                 segs=[
                     dict(rows=0, say="Next, two futures you met in the futures lessons: E S and N Q."),
                     dict(rows=1, say="E S follows the S&P 500, an index of five hundred large US companies. N Q follows "
                                      "the Nasdaq one hundred, a hundred of the largest non-financial companies listed "
                                      "on the Nasdaq."),
                     dict(rows=2, say="The S&P 500 is spread across many sectors. The Nasdaq one hundred is much "
                                      "heavier in technology."),
                     dict(rows=3, say="So E S is often read as the broad market's mood, and N Q as the mood for growth "
                                      "and tech companies."),
                     dict(rows=4, say="N Q has often moved more than E S in percent terms, in both directions. Check "
                                      "the index providers for the current make-up of each index."),
                 ]),
            dict(id="rs", chapter="Relative strength, example", kind="compare", fixed=True,
                 heading="Relative strength (example numbers)",
                 cols=["", "ES", "NQ", "Stronger"],
                 rows=[["Week 1", "100 → 102 = +2%", "100 → 105 = +5%", "NQ, by 3 points"],
                       ["Week 2", "+1%", "-1%", "ES, by 2 points"],
                       ["What it suggests", "Broad market holding", "Tech lagging", "Rotation?"]],
                 segs=[
                     dict(rows=0, say="Relative strength means comparing how much two markets moved, in percent, over "
                                      "the same time. Example numbers only, both scaled to start at one hundred."),
                     dict(rows=1, say="In week one, E S rises from one hundred to one hundred two, up two percent. N Q "
                                      "rises from one hundred to one hundred five, up five percent. N Q was stronger, "
                                      "by three percentage points."),
                     dict(rows=2, say="In week two, E S rises one percent, but N Q falls one percent. Now E S is "
                                      "stronger, by two percentage points."),
                     dict(rows=3, say="That might suggest money rotating away from tech into other sectors. Or it might "
                                      "be noise. One week proves very little."),
                     dict(rows=3, say="Some traders pick the stronger index for longs, and the weaker one for shorts. "
                                      "Others simply note when the two disagree, as a warning to be careful."),
                 ]),
            dict(id="checklist", chapter="A pre-market checklist", kind="flow", heading="A pre-market context check",
                 nodes=[("Dollar", "DXY up, down, flat?"), ("Yields", "10-year calm or jumping?"),
                        ("VIX", "Rising or falling?"), ("ES vs NQ", "Who's stronger?"), ("Your plan", "Adjust size, not rules")],
                 segs=[
                     dict(upto=0, say="Here's a simple context check you can run before your session. First, the dollar "
                                      "index. Is it moving sharply, or quiet?"),
                     dict(upto=1, say="Second, the ten year yield. Calm, or making a sudden jump?"),
                     dict(upto=2, say="Third, the VIX. Is expected volatility rising or falling?"),
                     dict(upto=3, say="Fourth, E S versus N Q. Are they moving together, or is one clearly stronger?"),
                     dict(upto=4, say="Then use what you saw to adjust your risk, like trading smaller on a stressed "
                                      "day. Don't use it to invent new entry rules on the spot."),
                     dict(upto=4, note="Context adjusts risk. Your tested plan makes the entries.",
                          say="Context helps you decide how careful to be. Your tested plan still decides where you "
                              "enter and exit."),
                 ]),
            dict(id="scenario", chapter="A made-up morning", kind="cards", heading="A made-up morning, four clues",
                 segs=[
                     dict(say="Let's run that check on an imaginary morning. Nothing here is a real date or a real "
                              "price.", show="AN IMAGINARY EXAMPLE"),
                     dict(say="The dollar index is up sharply overnight, and the ten year yield has jumped much more "
                              "than usual.", show="Dollar up sharply, 10-year yield jumping"),
                     dict(say="The VIX is rising, so the options market expects bigger moves than yesterday.",
                          show="VIX rising: bigger moves expected"),
                     dict(say="And N Q is falling faster than E S, so tech is the weaker side today.",
                          show="NQ weaker than ES"),
                     dict(say="A careful trader doesn't read that as an order to sell. They read it as a stressed "
                              "background. They might cut their size, wait for clearer setups, or prefer the weaker "
                              "index only if their own short setup appears.", show="Stressed background: smaller size"),
                     dict(say="And by lunchtime, the whole picture could reverse. That's why the check is repeated, "
                              "not trusted forever.", show="Re-check: the picture can flip"),
                 ]),
            dict(id="change", chapter="Relationships change", kind="cards", heading="Why relationships change",
                 segs=[
                     dict(say="Now the most important part of this lesson.", show=None),
                     dict(say="The links between markets are not fixed. A pair that moved together for years can start "
                              "moving apart.", show="Links between markets shift"),
                     dict(say="For example, stocks and bonds often moved in opposite directions for long stretches. But "
                              "there have been periods when both fell together.",
                          show="Stocks and bonds: sometimes fall together"),
                     dict(say="What drives markets changes: inflation in one period, growth fears in another, central "
                              "bank surprises in a third.", show="The main driver keeps changing"),
                     dict(say="So don't memorise rules like dollar up means stocks down. Watch what is happening now, "
                              "and expect it to change.", show="Watch what's happening now"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Finally, the mistakes to avoid.", show=None),
                dict(say="Treating a tendency as a rule, and taking a trade only because another market moved.",
                     show="✗  Trading a tendency as a rule"),
                dict(say="Watching too many markets, until you freeze and can't decide anything.",
                     show="✗  Too many screens, no decisions"),
                dict(say="Using one day of data to build a big story about money flows.",
                     show="✗  Big stories from one day"),
                dict(say="And forgetting your own chart. Context is extra information. It doesn't replace your setup, "
                         "your stop, or your position size.", show="✗  Forgetting your own setup and stop"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A bond's price falls. What happens to its yield?",
                          options=["It rises", "It falls", "It stays the same"], answer=0, tag="BONDS AND YIELDS"),
                     dict(text="What does the VIX estimate?",
                          options=["The S&P 500's direction", "Expected 30-day S&P 500 volatility", "The dollar's value"],
                          answer=1, tag="THE VIX"),
                     dict(text="ES +1%, NQ -1% this week. Which was stronger?",
                          options=["ES", "NQ", "Neither"], answer=0, tag="RELATIVE STRENGTH"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A bond's price falls. What happens to its yield? A, it rises. B, "
                             "it falls. Or C, it stays the same.",
                          "The answer is A, it rises.",
                          "The yearly payment stays the same, but you pay less for it, so the yield goes up. Forty "
                          "dollars on one thousand is four percent. On eight hundred, it's five percent.") +
                       _q(1, "Question two. What does the VIX estimate? A, the S&P 500's direction. B, the expected "
                             "thirty day volatility of the S&P 500. Or C, the dollar's value.",
                          "The answer is B, expected thirty day volatility of the S&P 500.",
                          "It comes from S&P 500 option prices, and it measures the expected size of moves, not their "
                          "direction.") +
                       _q(2, "Question three. This week E S rose one percent and N Q fell one percent. Which was "
                             "stronger? A, E S. B, N Q. Or C, neither.",
                          "The answer is A, E S.",
                          "Relative strength compares percent moves over the same time. E S outperformed N Q by two "
                          "percentage points.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="D X Y measures the dollar against six currencies, and the euro is the biggest part of it.",
                     show="DXY: six currencies, mostly the euro"),
                dict(say="Bond prices and yields move in opposite directions. The ten year yield is a key benchmark.",
                     show="Bond prices down = yields up"),
                dict(say="The VIX estimates expected thirty day volatility of the S&P 500, from option prices. Size, "
                         "not direction.", show="VIX: expected 30-day volatility"),
                dict(say="Relative strength compares percent moves, like E S versus N Q, over the same period.",
                     show="Relative strength: compare % moves"),
                dict(say="Every link between markets is a tendency that changes over time. Use it for context and "
                         "risk, not as a rule.", show="Tendencies for context, not rules"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson of Markets Beyond the Chart, we'll look at sentiment and contrarian "
                         "trading: the Commitments of Traders report, the Fear and Greed index, and funding rates.",
                     show="Next: Sentiment and Contrarian Trading"),
                dict(say="Every lesson in this series is in the Markets Beyond the Chart playlist.",
                     show="All lessons: Markets Beyond the Chart"),
                dict(say="Thanks for watching, and see you in lesson four.", show="See you in lesson 4"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-67  (topic 519)
    "a67_sentiment_contrarian_trading": dict(
        code="A-67", track="A", topics=[519], playlist=BEYOND,
        title="Sentiment and Contrarian Trading",
        titles=["Sentiment and Contrarian Trading: COT Report, Fear & Greed Index and Funding Rates",
                "How to Read the Commitments of Traders Report and Crypto Funding Rates (Lesson 4)",
                "Contrarian Trading Explained Honestly: When the Crowd Is Wrong, and When It Isn't"],
        thumb=("SENTIMENT", "& CONTRARIAN", "TRADING"), thumb_tag="LESSON 4",
        thumb_setup="sweep", panel_tag="BEYOND THE CHART\nlesson 4",
        level="Markets Beyond the Chart - lesson 4", seo_setup=None,
        facts_checked="2026-12-03",
        sources=[("CFTC - Commitments of Traders release schedule",
                  "https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm"),
                 ("CFTC - Commitments of Traders", "https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm"),
                 ("CNN - Fear & Greed Index", "https://edition.cnn.com/markets/fear-and-greed"),
                 ("OKX - Perpetual funding fee mechanism", "https://www.okx.com/en-eu/help/perps-funding-fee-mechanism"),
                 ("IG - How funding rates work in perpetual futures",
                  "https://www.ig.com/uk/learn/crypto/how-funding-rates-work-in-perpetual-future-260717")],
        extra_tags=["sentiment analysis trading", "contrarian trading", "commitments of traders report",
                    "how to read the COT report", "fear and greed index explained", "crypto funding rates",
                    "perpetual futures funding rate", "market sentiment indicators", "trading course"],
        hashtags=["#sentiment", "#COTreport", "#contrarian", "#learntotrade"],
        summary=("Lesson 4 of Markets Beyond the Chart at the ShinobiMaster Trading Academy. Learn what market "
                 "sentiment is and the contrarian idea behind it, then three real sentiment tools: the CFTC "
                 "Commitments of Traders report (weekly, Tuesday positions, usually released Friday afternoon), "
                 "CNN's Fear & Greed Index, and funding rates on crypto perpetual futures, with example numbers. "
                 "Honest about the limits: crowds can stay extreme for a long time. Includes a practice quiz."),
        objectives=["What market sentiment is, and the contrarian idea",
                    "The COT report: who's in it and when it's released",
                    "Reading net positions and extremes, with example numbers",
                    "What CNN's Fear & Greed Index combines",
                    "Crypto funding rates and crowded trades",
                    "The limits of contrarian trading, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sweep", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="When almost everyone you hear is sure a market can only go up, is that a reason to buy, "
                              "or a reason to be careful?"),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="That question is the heart of sentiment analysis, and of contrarian trading, which means "
                              "going against the crowd."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Markets Beyond the Chart. Today you'll learn three real sentiment tools, "
                              "and honestly, why going against the crowd is much harder than it sounds."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what sentiment is, and the contrarian idea.", show="Sentiment and the contrarian idea"),
                dict(say="Then the Commitments of Traders report: who's in it, and when it comes out.",
                     show="The COT report and its timing"),
                dict(say="Next, how to read net positions and extremes, with example numbers.",
                     show="Net positions and extremes"),
                dict(say="Then CNN's Fear and Greed index, and funding rates on crypto perpetual futures.",
                     show="Fear & Greed, and funding rates"),
                dict(say="And finally, the limits of contrarian trading, a checklist, and a quiz.",
                     show="The limits, a checklist, a quiz"),
            ]),
            dict(id="sentiment", chapter="What is sentiment?", kind="cards", heading="What is market sentiment?",
                 segs=[
                     dict(say="Let's start with the word.", show=None),
                     dict(say="Market sentiment is the overall mood of traders and investors: how optimistic or "
                              "fearful they are about a market.", show="SENTIMENT = the crowd's mood"),
                     dict(say="Bullish sentiment means most people expect prices to rise. Bearish sentiment means most "
                              "expect them to fall.", show="Bullish = expect up. Bearish = expect down."),
                     dict(say="Sentiment can be measured with surveys, with how traders are actually positioned, or "
                              "with what they pay for options and leverage.",
                          show="Measured by surveys, positions, prices paid"),
                     dict(say="Positions usually tell you more than opinions, because people put money behind them.",
                          show="Positions beat opinions"),
                 ]),
            dict(id="contrarian", chapter="The contrarian idea", kind="cards", heading="The contrarian idea",
                 segs=[
                     dict(say="Now the contrarian idea.", show=None),
                     dict(say="If almost everyone is already bullish and fully invested, there may be few buyers left "
                              "to push prices higher.", show="Everyone already in? Few buyers left."),
                     dict(say="And if almost everyone is fearful and has already sold, there may be few sellers left.",
                          show="Everyone already out? Few sellers left."),
                     dict(say="So contrarians watch for extremes in sentiment, as a warning that a move may be tired.",
                          show="Extremes = a warning, not a signal"),
                     dict(say="But in the middle of a healthy trend, the crowd is often right. Going against a strong "
                              "trend just because many people agree with it is a quick way to lose money.",
                          show="In a trend, the crowd is often right"),
                 ]),
            dict(id="cot", chapter="The COT report", kind="cards", fixed=True, heading="The Commitments of Traders report",
                 segs=[
                     dict(say="Our first tool is the Commitments of Traders report, or C O T. It's published by the "
                              "CFTC, the US Commodity Futures Trading Commission.", show="COT: published by the CFTC"),
                     dict(say="It shows how different groups of large traders are positioned in US futures markets, "
                              "like oil, gold, currencies and stock indexes.",
                          show="Positions of trader groups in US futures"),
                     dict(say="It's weekly. According to the CFTC, it's usually released on Friday at three thirty PM "
                              "Eastern Time, with positions from the previous Tuesday.",
                          show="Usually Friday 3:30 PM ET, Tuesday's data"),
                     dict(say="Federal holidays can delay it by a day or two, so check the CFTC's release schedule.",
                          show="Holidays can delay it: check the schedule"),
                     dict(say="That timing matters. By the time you read it, the data is already three days old, and "
                              "markets may have moved a lot.", show="By release, the data is 3 days old"),
                 ]),
            dict(id="groups", chapter="Who's in the COT report", kind="compare",
                 heading="Main groups in the legacy COT report",
                 cols=["", "Who they are", "Why they trade"],
                 rows=[["Commercials", "Producers and users: hedgers", "To protect a business from price moves"],
                       ["Non-commercials", "Large speculators, like funds", "To profit from price moves"],
                       ["Non-reportable", "Smaller traders", "Positions below the reporting levels"]],
                 segs=[
                     dict(rows=0, say="The classic, or legacy, version of the report splits traders into three main "
                                      "groups. The CFTC also publishes more detailed versions."),
                     dict(rows=1, say="Commercials are businesses that produce or use the product, like an oil producer "
                                      "or an airline. They mostly trade futures to hedge, which means to protect their "
                                      "business from price moves."),
                     dict(rows=2, say="Non-commercials are large speculators, like investment funds. They trade to "
                                      "profit from price changes, and they often follow trends."),
                     dict(rows=3, say="And non-reportable positions belong to smaller traders, whose positions are "
                                      "below the CFTC's reporting levels."),
                     dict(rows=3, say="Contrarians mostly watch the large speculators. When their position reaches an "
                                      "extreme, the trend they're riding may be crowded."),
                 ]),
            dict(id="cotread", chapter="Reading COT, example", kind="cards", fixed=True,
                 heading="Reading COT: example numbers", segs=[
                     dict(say="Here's how a simple reading works. Example numbers only, for an imaginary market.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Large speculators hold two hundred fifty thousand long contracts and fifty thousand "
                              "short. Their net position is long two hundred thousand.",
                          show="250,000 long - 50,000 short = net long 200,000"),
                     dict(say="On its own, that number means little. Compare it with the past. Say over three years, "
                              "their net long ranged from twenty thousand to two hundred ten thousand.",
                          show="3-year range: 20,000 to 210,000"),
                     dict(say="Some traders turn that into a score from zero to one hundred. Here: two hundred thousand "
                              "minus twenty thousand, divided by the range of one hundred ninety thousand.",
                          show="(200,000 - 20,000) ÷ 190,000"),
                     dict(say="That's about ninety five out of one hundred. Speculators are near the most bullish "
                              "they've been in three years: crowded, but not a sell signal on its own.",
                          show="≈ 95 out of 100: crowded, not a signal"),
                 ]),
            dict(id="cotlimits", chapter="COT limits", kind="cards", heading="Limits of the COT report", segs=[
                dict(say="The COT report is useful, but it has real limits.", show=None),
                dict(say="It's slow. Weekly data, released days later, can't time short-term trades.",
                     show="Weekly and delayed: no short-term timing"),
                dict(say="Extremes can last. Speculators can stay heavily long for months while a trend keeps going.",
                     show="Extremes can last for months"),
                dict(say="Commercials aren't always smart money. They're hedging a business, not trying to time the "
                         "market.", show="Hedgers aren't trying to time the market"),
                dict(say="And the groups are broad. One category can hide many different strategies inside it.",
                     show="Broad groups hide many strategies"),
                dict(say="Many traders find it most useful on weekly charts, as background for trades that last weeks, "
                         "and as a reason to tighten risk when speculators are at an extreme.",
                     show="Best as background for longer trades"),
            ]),
            dict(id="feargreed", chapter="Fear & Greed index", kind="cards", fixed=True, heading="CNN's Fear & Greed Index",
                 segs=[
                     dict(say="Our second tool is CNN's Fear and Greed Index, a sentiment gauge for the US stock "
                              "market.", show="CNN's Fear & Greed Index: US stocks"),
                     dict(say="It's a score from zero, extreme fear, to one hundred, extreme greed.",
                          show="0 = extreme fear. 100 = extreme greed."),
                     dict(say="At the time of recording, CNN builds it from seven indicators. Momentum, comparing the "
                              "S&P 500 with its average of the last one hundred twenty five days. And stock price "
                              "strength, meaning new highs against new lows.",
                          show="Momentum, and new highs vs new lows"),
                     dict(say="Breadth, meaning how much volume is in rising stocks against falling ones. Put and call "
                              "options. And market volatility, using the VIX.",
                          show="Breadth, put/call options, the VIX"),
                     dict(say="And two measures of caution: safe haven demand, comparing stocks with bonds, and junk "
                              "bond demand, the extra yield on riskier bonds.",
                          show="Safe haven demand, junk bond demand"),
                     dict(say="Check CNN's page for the current method. Like any blend, it summarises what already "
                              "happened. It doesn't predict.", show="A summary of the past, not a forecast"),
                 ]),
            dict(id="fgread", chapter="Using Fear & Greed", kind="cards", heading="Using Fear & Greed honestly",
                 segs=[
                     dict(say="So how might you use it?", show=None),
                     dict(say="As a reminder of the crowd's mood. Extreme greed after a long rally is a reason to check "
                              "your risk, not to short.", show="Extreme greed: check your risk"),
                     dict(say="Extreme fear during a sharp fall is a reason to be patient, not to buy blindly. Fear can "
                              "turn into more fear.", show="Extreme fear: be patient, not blind"),
                     dict(say="Because it includes momentum and volatility, it often just mirrors what the chart "
                              "already shows you.", show="It often mirrors the chart"),
                     dict(say="Use it as one piece of context, beside price structure, not as an entry signal.",
                          show="Context beside structure, not an entry"),
                     dict(say="And remember it covers US stocks only. It says nothing direct about currencies, "
                              "commodities or crypto, which have their own sentiment gauges, each with its own method.",
                          show="US stocks only: other markets differ"),
                 ]),
            dict(id="funding", chapter="Crypto funding rates", kind="cards", heading="Crypto funding rates",
                 segs=[
                     dict(say="Our third tool comes from crypto: funding rates on perpetual futures.", show=None),
                     dict(say="A perpetual future, or perp, is a futures-style contract with no expiry date. It's very "
                              "popular on crypto exchanges.", show="PERPETUAL FUTURE: no expiry date"),
                     dict(say="To keep its price close to the real coin price, longs and shorts pay each other a small "
                              "fee at set times. That's the funding rate. It's paid between traders, not to the "
                              "exchange.", show="FUNDING: paid between longs and shorts"),
                     dict(say="When the rate is positive, longs pay shorts. When it's negative, shorts pay longs.",
                          show="Positive: longs pay. Negative: shorts pay."),
                     dict(say="Many exchanges settle funding every eight hours, but some use other intervals. Check "
                              "your exchange's rules.", show="Often every 8 hours: check your exchange"),
                     dict(say="Perps carry very high risk, usually with leverage, and they're restricted or unavailable "
                              "in some countries. Check what applies where you live.",
                          show="Very high risk; rules differ by country"),
                 ]),
            dict(id="fundmath", chapter="Funding, example numbers", kind="compare", fixed=True,
                 heading="Funding on a $10,000 long (example)",
                 cols=["", "Rate 0.01% per 8 hours", "Rate 0.10% per 8 hours"],
                 rows=[["Each payment", "$10,000 × 0.01% = $1", "$10,000 × 0.10% = $10"],
                       ["Per day (3 payments)", "$3", "$30"], ["Over 30 days", "$90", "$900"],
                       ["What it suggests", "Mild demand for longs", "Very crowded longs"]],
                 segs=[
                     dict(rows=0, say="Here's the math on a ten thousand dollar long position. Example rates only, and "
                                      "real rates change constantly."),
                     dict(rows=1, say="At a funding rate of zero point zero one percent per eight hours, the long pays "
                                      "one dollar each time. At zero point one percent, it's ten dollars."),
                     dict(rows=2, say="With three payments a day, that's three dollars, or thirty dollars a day."),
                     dict(rows=3, say="Held for thirty days, ninety dollars, or nine hundred. High funding is a real cost "
                                      "for anyone holding the crowded side."),
                     dict(rows=4, say="And it's a sentiment clue. When longs are willing to pay a lot to stay long, the "
                                      "trade may be crowded."),
                 ]),
            dict(id="squeeze", chapter="Crowded trades unwind", kind="pattern", path=_SQUEEZE_PATH,
                 marks=_SQUEEZE_MARKS, heading="A CROWDED RALLY (EXAMPLE)", segs=[
                     dict(upto=26, phase=1,
                          say="Here's an illustrative chart, made-up data. A strong rally, and more and more traders "
                              "pile in with leverage."),
                     dict(upto=26, phase=2,
                          say="Near the top, funding is high and positioning is crowded. Many longs are using borrowed "
                              "money, with stops and liquidation levels close below."),
                     dict(upto=29, phase=3,
                          say="A small drop triggers those stops and forced closes, which push price lower, which "
                              "triggers more. That chain is called a long squeeze."),
                     dict(upto=34, phase=4,
                          say="After the flush, funding cools and positioning is cleaner. But notice: nobody could know "
                              "in advance exactly when the squeeze would start."),
                     dict(upto=34, phase=4,
                          say="High funding warned that the rally was crowded. It didn't say when. Traders who shorted "
                              "early, the moment funding looked high, could have been stopped out many times first."),
                 ]),
            dict(id="limits", chapter="Limits of contrarians", kind="cards", heading="The limits of contrarian trading",
                 segs=[
                     dict(say="Let's be honest about contrarian trading.", show=None),
                     dict(say="Timing is the hard part. Sentiment can be extreme for weeks or months before the turn, "
                              "and being early feels exactly like being wrong.", show="Early looks exactly like wrong"),
                     dict(say="Extreme readings can become more extreme, especially in strong trends and bubbles.",
                          show="Extremes can get more extreme"),
                     dict(say="Different tools can disagree, and each one has delays or blind spots.",
                          show="Tools disagree, and lag"),
                     dict(say="So sentiment is best used as a filter: a reason to be more careful, or to wait for price "
                              "itself to turn, with a clear stop.", show="A filter: wait for price to turn"),
                     dict(say="And watch your own sentiment too. If you feel sure a market can only go one way, that's "
                              "exactly the moment to check your size and your stop.",
                          show="Check your own mood too"),
                 ]),
            dict(id="checklist", chapter="A sentiment checklist", kind="flow", heading="A contrarian checklist",
                 nodes=[("Trend", "What is price doing?"), ("Extreme?", "Several tools agree"),
                        ("Price turns", "Structure breaks"), ("Risk", "Stop and small size"),
                        ("Review", "Log the result")],
                 segs=[
                     dict(upto=0, say="If you want to try a contrarian idea, here's a careful order. First, the trend. "
                                      "What is price actually doing?"),
                     dict(upto=1, say="Second, is sentiment truly extreme? Better if several tools agree, not just one."),
                     dict(upto=2, say="Third, wait for price to turn. For example, a break in market structure, as you "
                                      "learned in the price action lessons."),
                     dict(upto=3, say="Fourth, plan the risk: a clear stop, and a small size, because counter-trend "
                                      "trades fail often."),
                     dict(upto=4, say="And fifth, log the result, win or lose, so you learn whether the idea helps you "
                                      "at all."),
                     dict(upto=4, note="Sentiment warns. Price confirms. Risk comes first.",
                          say="Sentiment can warn you. Only price can confirm. And risk always comes first. This is not "
                              "financial advice."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The COT report released on Friday usually shows positions from...",
                          options=["That Friday", "The previous Tuesday", "The previous month"], answer=1,
                          tag="COT TIMING"),
                     dict(text="The funding rate is positive. Who pays whom?",
                          options=["Longs pay shorts", "Shorts pay longs", "The exchange pays both"], answer=0,
                          tag="FUNDING RATES"),
                     dict(text="Sentiment is at an extreme. What should a careful trader do?",
                          options=["Trade against it at once", "Wait for price to turn", "Ignore risk"], answer=1,
                          tag="CONTRARIAN"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The C O T report released on a Friday usually shows positions "
                             "from when? A, that Friday. B, the previous Tuesday. Or C, the previous month.",
                          "The answer is B, the previous Tuesday.",
                          "According to the CFTC, it's usually released Friday at three thirty PM Eastern Time, with "
                          "Tuesday's positions. Holidays can delay it.") +
                       _q(1, "Question two. The funding rate on a perpetual future is positive. Who pays whom? A, longs "
                             "pay shorts. B, shorts pay longs. Or C, the exchange pays both.",
                          "The answer is A, longs pay shorts.",
                          "Positive funding means the long side pays. It's a payment between traders, and high funding "
                          "can be a sign of crowded longs.") +
                       _q(2, "Question three. Sentiment is at an extreme. What should a careful trader do? A, trade "
                             "against it at once. B, wait for price to turn. Or C, ignore risk.",
                          "The answer is B, wait for price to turn.",
                          "Extremes can last a long time. Sentiment is a warning. Price structure, with a clear stop, "
                          "is the confirmation.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Sentiment is the crowd's mood. Contrarians watch for extremes, when few buyers or sellers may "
                         "be left.", show="Contrarians watch for extremes"),
                dict(say="The COT report is weekly, with Tuesday positions, usually released Friday afternoon. It's "
                         "useful context, but slow.", show="COT: weekly, Tuesday data, slow"),
                dict(say="CNN's Fear and Greed Index blends seven market indicators into a score from zero to one "
                         "hundred.", show="Fear & Greed: 7 indicators, 0 to 100"),
                dict(say="Crypto funding rates show which side is paying to stay in. High positive funding can mean "
                         "crowded longs.", show="High funding: crowded longs"),
                dict(say="Extremes can last. Use sentiment as a warning, and let price and your stop do the rest.",
                     show="Sentiment warns; price confirms"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson of Markets Beyond the Chart, we'll look at seasonality and calendar "
                         "effects, and how to judge whether they're real.",
                     show="Next: Seasonality and Calendar Effects"),
                dict(say="Every lesson in this series is in the Markets Beyond the Chart playlist.",
                     show="All lessons: Markets Beyond the Chart"),
                dict(say="Thanks for watching, and see you in lesson five.", show="See you in lesson 5"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-68  (topic 520)
    "a68_seasonality_calendar_effects": dict(
        code="A-68", track="A", topics=[520], playlist=BEYOND,
        title="Seasonality and Calendar Effects",
        titles=["Seasonality and Calendar Effects in Trading: What the Evidence Really Says",
                "Sell in May, Turn of the Month and the Weekend Effect, Explained Honestly (Lesson 5)",
                "Stock Market Seasonality for Beginners: Real Patterns or Data Mining?"],
        thumb=("SEASONALITY", "& CALENDAR", "EFFECTS"), thumb_tag="LESSON 5",
        thumb_setup="chop_filter", panel_tag="BEYOND THE CHART\nlesson 5",
        level="Markets Beyond the Chart - lesson 5", seo_setup=None,
        facts_checked="2026-12-03",
        sources=[("McConnell & Xu - Equity Returns at the Turn of the Month (CFA Institute)",
                  "https://rpc.cfainstitute.org/research/financial-analysts-journal/2008/equity-returns-at-the-turn-of-the-month"),
                 ("Bouman & Jacobsen - The Halloween Indicator (SSRN)", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=76248"),
                 ("Jacobsen & Zhang - The Halloween Indicator, Everywhere and All the Time (SSRN)",
                  "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2154873"),
                 ("Boston Fed - Revisiting the Weekend Effect (working paper)",
                  "https://fraser.stlouisfed.org/files/docs/historical/frbbos/wp/frbbos_wp98-6.pdf"),
                 ("McLean & Pontiff - Does Academic Research Destroy Return Predictability? (SSRN)",
                  "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2156623")],
        extra_tags=["seasonality trading", "calendar effects stock market", "sell in may and go away",
                    "turn of the month effect", "weekend effect stocks", "halloween indicator",
                    "data mining in trading", "stock market seasonality", "trading course"],
        hashtags=["#seasonality", "#sellinmay", "#tradingresearch", "#learntotrade"],
        summary=("Lesson 5 of Markets Beyond the Chart at the ShinobiMaster Trading Academy. Learn what seasonality "
                 "is, why some seasonal patterns have real causes, and what research has found about the "
                 "turn-of-the-month effect, the weekend effect and 'Sell in May'. Then the honest part: why published "
                 "effects often weaken, how data mining creates fake patterns, and a simple way to test a seasonal "
                 "idea. The evidence is mixed, and no calendar pattern is a promise. Includes a practice quiz."),
        objectives=["What seasonality and calendar effects are",
                    "Seasons with real causes, in commodities and stocks",
                    "Turn of the month, the weekend effect and Sell in May",
                    "Why published effects often weaken",
                    "Data-mining risk, with example numbers",
                    "How to test a seasonal idea, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="chop_filter", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Sell in May and go away. Stocks do better at the start of the month. Mondays are bad "
                              "days. You've probably heard sayings like these."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Some of them have been studied for decades. Some held up for a while. Some faded, and "
                              "some may never have been real at all."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Markets Beyond the Chart. Today: seasonality and calendar effects, what "
                              "the evidence says, and how to avoid fooling yourself."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what seasonality is, and which seasons have real, physical causes.",
                     show="Seasonality, and seasons with real causes"),
                dict(say="Then three famous calendar effects in stocks: the turn of the month, the weekend effect, and "
                         "Sell in May.", show="Turn of the month, weekends, Sell in May"),
                dict(say="Next, why effects that get published often weaken.", show="Why published effects weaken"),
                dict(say="Then data-mining risk, with simple example numbers.", show="Data mining, with example numbers"),
                dict(say="And finally, how to test a seasonal idea, and a quiz.", show="Testing an idea, and a quiz"),
            ]),
            dict(id="what", chapter="What is seasonality?", kind="cards", heading="What is seasonality?", segs=[
                dict(say="Let's start with the words.", show=None),
                dict(say="Seasonality means a tendency for a market to behave differently at certain times of the "
                         "year.", show="SEASONALITY: patterns across the year"),
                dict(say="Calendar effects are the same idea on shorter cycles: certain days of the month, or days of "
                         "the week.", show="CALENDAR EFFECTS: days, weeks, months"),
                dict(say="Seasonal charts usually show an average of many past years. The average can hide huge "
                         "differences between individual years.", show="An average hides very different years"),
                dict(say="And a tendency is not a promise. Even a pattern that held in the past can fail in any single "
                         "year, or stop working altogether.", show="A tendency, never a promise"),
            ]),
            dict(id="causes", chapter="Seasons with real causes", kind="cards", heading="Seasons with real causes",
                 segs=[
                     dict(say="Some seasonal patterns have clear, physical reasons behind them.", show=None),
                     dict(say="Crops are planted and harvested at certain times of year, so supply and weather risk "
                              "change through the seasons.", show="Crops: planting, growing, harvest"),
                     dict(say="Heating fuel and natural gas are used more in winter, and gasoline demand often rises "
                              "in the summer driving season in the US.", show="Energy: winter heating, summer driving"),
                     dict(say="In stocks, the suggested reasons are usually about money flows, like salaries and "
                              "pension contributions arriving around the turn of the month. But as you'll see, that "
                              "explanation is debated.",
                          show="Stocks: suggested reasons, often debated"),
                     dict(say="A real cause makes a pattern more believable. But when everyone knows the cause, prices "
                              "often adjust in advance, and the easy profit shrinks.",
                          show="Known causes get priced in early"),
                 ]),
            dict(id="turn", chapter="The turn of the month", kind="cards", fixed=True, heading="The turn-of-the-month effect",
                 segs=[
                     dict(say="First calendar effect: the turn of the month.", show=None),
                     dict(say="The turn-of-the-month window is usually defined as the last trading day of a month plus "
                              "the first three trading days of the next.", show="Last day + first 3 days of the month"),
                     dict(say="A study by McConnell and Xu, published in two thousand eight, looked at US stocks from "
                              "nineteen twenty six to two thousand five.", show="McConnell & Xu (2008): US data 1926-2005"),
                     dict(say="They found that, on average, returns in that four day window were much higher than on "
                              "other days, and that the effect showed up in thirty one of the thirty five countries "
                              "they examined.",
                          show="They found higher average returns in the window"),
                     dict(say="Interestingly, they reported that month-end buying, measured by trading volume and fund "
                              "flows, did not explain it. They called it a puzzle. A pattern without a clear cause "
                              "deserves extra caution.", show="Not explained by fund flows: a puzzle"),
                     dict(say="But an average over eighty years is not a forecast for next month. Many individual "
                              "months don't follow it, and costs eat into any short-term trade.",
                          show="Many months don't follow the average"),
                     dict(say="Treat it as one documented tendency, and check whether newer data still supports it.",
                          show="A documented tendency: re-check new data"),
                 ]),
            dict(id="weekend", chapter="The weekend effect", kind="cards", fixed=True, heading="The weekend effect",
                 segs=[
                     dict(say="Second: the weekend effect, sometimes called the Monday effect.", show=None),
                     dict(say="Older studies of US stocks found that returns from Friday's close to Monday's close were "
                              "lower on average than on other days.", show="Older studies: weaker average Mondays"),
                     dict(say="Later research disagrees. A Boston Fed working paper reported that the negative weekend "
                              "drift seemed to disappear after nineteen eighty seven in its data.",
                          show="Boston Fed paper: faded after 1987"),
                     dict(say="Other studies say it reversed in some indexes, or still shows up in smaller stocks, or "
                              "in some countries.", show="Others: reversed, or only in some markets"),
                     dict(say="So the honest summary is: the evidence is mixed, and it depends on the market and the "
                              "years you test.", show="Evidence: mixed"),
                 ]),
            dict(id="sellmay", chapter="Sell in May", kind="cards", fixed=True, heading="Sell in May and go away",
                 segs=[
                     dict(say="Third, the most famous saying of all: Sell in May and go away. Researchers call it the "
                              "Halloween indicator.", show="Sell in May = the Halloween indicator"),
                     dict(say="The idea is that stock returns are higher from November to April than from May to "
                              "October.", show="Nov-Apr stronger than May-Oct?"),
                     dict(say="In a widely cited two thousand two paper, Bouman and Jacobsen reported this pattern in "
                              "most of the countries they studied.", show="Bouman & Jacobsen (2002): in most countries"),
                     dict(say="Later work by Jacobsen and Zhang, using much longer data, said the effect looked robust, "
                              "while other researchers have questioned it, and argued about risk and data choices.",
                          show="Later work: some support, some doubt"),
                     dict(say="And selling in May means missing any summer gains. In some years those gains were large. "
                              "Results vary a lot from year to year.", show="Selling means missing summer gains too"),
                 ]),
            dict(id="chart", chapter="An average year", kind="pattern", path=_SEASON_PATH, marks=_SEASON_MARKS,
                 style="line", noise=0.02, heading="A MADE-UP SEASONAL AVERAGE", segs=[
                     dict(upto=24, phase=1,
                          say="Here's what a seasonal chart often looks like. This one is made up, not real data. The "
                              "line is an imaginary average year, from January to December."),
                     dict(upto=24, phase=2,
                          say="In this example, the average from May to October is flat and choppy."),
                     dict(upto=24, phase=3,
                          say="And the months from November to April do most of the rising. That's the shape the Sell "
                              "in May saying describes."),
                     dict(upto=24, phase=3,
                          say="Now the catch. An average of twenty years can be built from a few huge years and many "
                              "ordinary ones. This year can look nothing like the line."),
                 ]),
            dict(id="evidence", chapter="The evidence, side by side", kind="compare",
                 heading="Three calendar effects, honestly",
                 cols=["", "What studies reported", "Main caution"],
                 rows=[["Turn of the month", "Higher average returns in the window", "Averages hide many misses"],
                       ["Weekend effect", "Weak Mondays in older data", "Faded or reversed in later studies"],
                       ["Sell in May", "Nov-Apr stronger in many countries", "Debated; misses summer gains"]],
                 segs=[
                     dict(rows=0, say="Let's put the three effects side by side."),
                     dict(rows=1, say="The turn of the month: higher average returns in the window were reported in "
                                      "long US data. But averages hide many months that didn't follow it."),
                     dict(rows=2, say="The weekend effect: weak Mondays in older data. Later studies say it faded, or "
                                      "even reversed, in major indexes."),
                     dict(rows=3, say="Sell in May: reported in many countries, but still debated, and following it "
                                      "means sitting out half of every year."),
                     dict(rows=3, say="None of these is a trading system on its own. At best, each one is a mild "
                                      "tailwind or headwind for a plan you've already tested."),
                 ]),
            dict(id="rulevshold", chapter="A rule vs holding", kind="compare", fixed=True,
                 heading="Sell in May vs holding (example)",
                 cols=["", "Nov-Apr", "May-Oct", "Whole year"],
                 rows=[["Year A: hold", "+6%", "+3%", "1.06 × 1.03 ≈ +9.2%"],
                       ["Year A: rule", "+6%", "+2% cash", "1.06 × 1.02 ≈ +8.1%"],
                       ["Year B: hold", "+6%", "-5%", "1.06 × 0.95 ≈ +0.7%"],
                       ["Year B: rule", "+6%", "+2% cash", "1.06 × 1.02 ≈ +8.1%"]],
                 segs=[
                     dict(rows=0, say="Here's why a stronger winter isn't enough on its own. Two imaginary years, "
                                      "example numbers only, before costs and taxes."),
                     dict(rows=1, say="In year A, the market rises six percent in winter and three percent in summer. "
                                      "Holding all year makes about nine point two percent."),
                     dict(rows=2, say="The rule sells in May and earns an example two percent in cash over the summer. "
                                      "It makes about eight point one percent. Winter was stronger, and the rule still "
                                      "lost to holding."),
                     dict(rows=3, say="In year B, summer falls five percent. Holding makes only about zero point seven "
                                      "percent."),
                     dict(rows=4, say="Here the rule wins, with about eight point one percent. So the rule only helps "
                                      "when summers are actually weak, and you can't know that in advance."),
                 ]),
            dict(id="weaken", chapter="Why effects weaken", kind="cards", heading="Why published effects weaken",
                 segs=[
                     dict(say="Why do so many patterns weaken after people learn about them?", show=None),
                     dict(say="Traders act on them. If many people buy before the start of each month, they push prices "
                              "up earlier, and the pattern shifts or shrinks.", show="Traders act on them, and shrink them"),
                     dict(say="Researchers McLean and Pontiff studied many published stock return patterns. They found "
                              "returns were clearly lower after the research was published.",
                          show="McLean & Pontiff: weaker after publication"),
                     dict(say="Some patterns were partly luck in the first place, found by searching through lots of "
                              "data.", show="Some were luck from the start"),
                     dict(say="And markets change: trading costs, hours, technology and who the big players are. A "
                              "pattern from one era may not fit the next.", show="Markets change over time"),
                     dict(say="So when you read about a calendar effect, check when the data ends. A result that "
                              "stops decades ago tells you about that era, not necessarily about today.",
                          show="Check when the data ends"),
                 ]),
            dict(id="mining", chapter="Data-mining risk", kind="cards", fixed=True, heading="Data-mining risk",
                 segs=[
                     dict(say="Now the biggest trap with calendar patterns: data mining. Example numbers only.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Data mining means testing so many ideas on the same data that some look good by pure "
                              "chance.", show="DATA MINING: luck that looks like skill"),
                     dict(say="Say you test one hundred random calendar rules: buy on the third Tuesday, sell on the "
                              "ninth day, and so on. None of them has any real cause.", show="Test 100 random calendar rules"),
                     dict(say="With a common five percent test for significance, you'd still expect about five of them "
                              "to look significant, just by luck.", show="100 × 5% = about 5 look 'real' by luck"),
                     dict(say="If you then show only those five, they look impressive. That's why a seasonal chart you "
                              "see online, with no explanation and no test on new data, proves very little.",
                          show="Showing only the winners proves nothing"),
                 ]),
            dict(id="sample", chapter="Small samples", kind="compare", fixed=True,
                 heading="How much data is a season?",
                 cols=["", "Daily pattern", "Yearly pattern"],
                 rows=[["In 20 years of data", "About 5,000 trading days", "Only 20 Mays"],
                       ["Worked 14 of 20 times", "-", "70%: sounds strong"],
                       ["But", "-", "6 misses, and only 20 tries"]],
                 segs=[
                     dict(rows=0, say="Seasonal patterns also suffer from small samples. Example numbers only."),
                     dict(rows=1, say="Twenty years of daily data has about five thousand trading days. But it contains "
                                      "only twenty Mays."),
                     dict(rows=2, say="Say a May rule worked fourteen times out of twenty. Seventy percent sounds strong."),
                     dict(rows=3, say="But that's still six misses, from only twenty tries. A few different years could "
                                      "change the result completely, so treat yearly patterns with extra caution."),
                 ]),
            dict(id="test", chapter="Testing a seasonal idea", kind="flow", heading="Testing a seasonal idea",
                 nodes=[("A reason", "Why would it exist?"), ("Split data", "Find, then check"),
                        ("After costs", "Fees and slippage"), ("Compare", "Vs simply holding"),
                        ("Small size", "Demo, then tiny")],
                 segs=[
                     dict(upto=0, say="If a seasonal idea interests you, test it carefully. First, ask for a reason. Is "
                                      "there a real cause, like money flows or crop cycles?"),
                     dict(upto=1, say="Second, split your data. Find the idea in one period, then check it on a period "
                                      "you never looked at."),
                     dict(upto=2, say="Third, include costs: fees, spreads and slippage. Short calendar trades pay them "
                                      "often."),
                     dict(upto=3, say="Fourth, compare it with simply holding the market. A rule that sits out half the "
                                      "year has to beat that fairly, including the risk."),
                     dict(upto=4, say="And fifth, if it still looks useful, try it on a demo, then with very small size."),
                     dict(upto=4, note="Reason, fresh data, costs, a fair comparison, small size.",
                          say="Most seasonal ideas fail one of these steps. That's normal, and finding out cheaply is "
                              "the whole point."),
                 ]),
            dict(id="use", chapter="Using seasons sensibly", kind="cards", heading="Using seasonality sensibly",
                 segs=[
                     dict(say="So how can seasonality fit into a careful trader's routine?", show=None),
                     dict(say="As background. Knowing a period has often been weak can make you a little more careful, "
                              "not make you sell everything.", show="Background, not a signal"),
                     dict(say="As a calendar of real events: month ends, holidays with thin trading, and reports that "
                              "come out at the same time each year.", show="A calendar of real events"),
                     dict(say="And never as a reason to skip your stop, or to size up. Your setup and your risk rules "
                              "still come first.", show="Never a reason to skip your stop"),
                     dict(say="If you keep a trading journal, you can tag trades by time of month or day of week. "
                              "After a few hundred trades, your own data may tell you more than any famous saying.",
                          show="Your own journal can test it"),
                     dict(say="Be very wary of anyone selling seasonal signals with promises. No calendar pattern comes "
                              "with a guarantee.", show="No calendar pattern is a guarantee"),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You test 100 random calendar rules at a 5% test. About how many look 'real' by luck?",
                          options=["None", "About 5", "About 50"], answer=1, tag="DATA MINING"),
                     dict(text="What often happens to a pattern after it's published?",
                          options=["It gets stronger", "It often weakens", "It never changes"], answer=1,
                          tag="PUBLISHED EFFECTS"),
                     dict(text="'Sell in May' compares which two periods?",
                          options=["Nov-Apr vs May-Oct", "Mondays vs Fridays", "Month end vs mid-month"], answer=0,
                          tag="SELL IN MAY"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You test one hundred random calendar rules, using a five percent "
                             "test. About how many look real, just by luck? A, none. B, about five. Or C, about fifty.",
                          "The answer is B, about five.",
                          "One hundred times five percent is five. That's why a pattern found by searching needs to be "
                          "checked on fresh data.") +
                       _q(1, "Question two. What often happens to a pattern after it's published? A, it gets stronger. "
                             "B, it often weakens. Or C, it never changes.",
                          "The answer is B, it often weakens.",
                          "Traders act on it, and some patterns were partly luck. Research by McLean and Pontiff found "
                          "returns were lower after publication.") +
                       _q(2, "Question three. Sell in May compares which two periods? A, November to April versus May "
                             "to October. B, Mondays versus Fridays. Or C, month end versus mid-month.",
                          "The answer is A, November to April versus May to October.",
                          "Researchers call it the Halloween indicator. The evidence is debated, and selling means "
                          "missing any summer gains.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Seasonality is a tendency across the year. Some seasons have real causes, like harvests, "
                         "heating demand, and month-end money flows.", show="Some seasons have real causes"),
                dict(say="The turn of the month, the weekend effect and Sell in May have all been studied. The "
                         "evidence is mixed, and depends on market and period.", show="Calendar effects: mixed evidence"),
                dict(say="Published effects often weaken, because traders act on them, and some were luck.",
                     show="Published effects often weaken"),
                dict(say="Test enough random rules, and some will look real by chance. That's data mining.",
                     show="Data mining makes luck look real"),
                dict(say="Use seasonality as background only, tested on fresh data, after costs. Risk comes first.",
                     show="Background only; risk comes first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson of Markets Beyond the Chart, we'll look at global macro and fundamental "
                         "analysis: interest rates, inflation, central banks, earnings and valuation.",
                     show="Next: Global Macro and Fundamental Analysis"),
                dict(say="Every lesson in this series is in the Markets Beyond the Chart playlist.",
                     show="All lessons: Markets Beyond the Chart"),
                dict(say="Thanks for watching, and see you in lesson six.", show="See you in lesson 6"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-69  (topics 521, 522)
    "a69_global_macro_fundamental_analysis": dict(
        code="A-69", track="A", topics=[521, 522], playlist=BEYOND,
        title="Global Macro and Fundamental Analysis",
        titles=["Global Macro and Fundamental Analysis for Beginners: Rates, Inflation, Earnings and P/E",
                "How Interest Rates, Inflation and Earnings Move Markets (Beyond the Chart Lesson 6)",
                "Value vs Growth, P/E Ratio and Central Banks, Explained with Simple Numbers"],
        thumb=("MACRO &", "FUNDAMENTALS", "EXPLAINED"), thumb_tag="LESSON 6",
        thumb_setup="breakout_retest", panel_tag="BEYOND THE CHART\nlesson 6",
        level="Markets Beyond the Chart - lesson 6", seo_setup=None,
        facts_checked="2026-12-03",
        sources=[("Federal Reserve - Economic goals of monetary policy",
                  "https://www.federalreserve.gov/faqs/what-economic-goals-does-federal-reserve-seek-to-achieve-through-monetary-policy.htm"),
                 ("St. Louis Fed - The Fed and the dual mandate",
                  "https://www.stlouisfed.org/in-plain-english/the-fed-and-the-dual-mandate"),
                 ("Investor.gov (SEC) - Price-earnings (P/E) ratio",
                  "https://www.investor.gov/introduction-investing/investing-basics/glossary/price-earnings-pe-ratio"),
                 ("Charles Schwab - Stock analysis using the P/E ratio",
                  "https://www.schwab.com/learn/story/stock-analysis-using-pe-ratio")],
        extra_tags=["global macro trading", "fundamental analysis for beginners", "how interest rates affect stocks",
                    "inflation and the stock market", "what is the PE ratio", "value vs growth stocks",
                    "central banks explained", "earnings and stock prices", "trading course"],
        hashtags=["#macro", "#fundamentalanalysis", "#investing", "#learntotrade"],
        summary=("Lesson 6 of Markets Beyond the Chart at the ShinobiMaster Trading Academy. Learn the big macro "
                 "forces behind markets (interest rates, inflation, central banks and growth) and why surprises "
                 "matter more than the numbers themselves. Then the basics of fundamental analysis: earnings, "
                 "revenue growth, the P/E ratio, and value vs growth, with simple example numbers, including why a "
                 "stock can fall even when its earnings grow. Not financial advice. Includes a practice quiz."),
        objectives=["Macro (top-down) vs fundamental (bottom-up) analysis",
                    "Interest rates, central banks and the Fed's mandate",
                    "Inflation, growth, and why surprises move prices",
                    "Earnings, revenue growth and the P/E ratio",
                    "Value vs growth, with a worked example",
                    "How traders combine this with charts, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="A company reports record profits, and its stock falls. A central bank cuts rates, and "
                              "the market drops. Does that make any sense?"),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="It does, once you understand what moves prices underneath the chart: the economy, "
                              "interest rates, and what investors already expected."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Markets Beyond the Chart. Today: global macro and fundamental analysis, "
                              "with simple example numbers. This is not financial advice."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the difference between macro and fundamental analysis.",
                     show="Macro vs fundamental analysis"),
                dict(say="Then the big macro forces: interest rates, central banks, inflation and growth.",
                     show="Rates, central banks, inflation, growth"),
                dict(say="Next, why surprises move markets more than the numbers themselves.",
                     show="Why surprises matter most"),
                dict(say="Then fundamentals: earnings, revenue growth, the P/E ratio, and value versus growth.",
                     show="Earnings, P/E, value vs growth"),
                dict(say="And finally, how traders combine all this with charts, and a quiz.",
                     show="Combining it with charts, and a quiz"),
            ]),
            dict(id="twoways", chapter="Top-down vs bottom-up", kind="compare",
                 heading="Macro vs fundamental analysis",
                 cols=["", "Global macro", "Fundamental analysis"],
                 rows=[["Looks at", "The whole economy", "One company (or asset)"],
                       ["Direction", "Top-down", "Bottom-up"],
                       ["Key inputs", "Rates, inflation, growth, jobs", "Revenue, earnings, debt, valuation"],
                       ["Typical horizon", "Months to years", "Quarters to years"]],
                 segs=[
                     dict(rows=0, say="There are two big ways to study what's under a chart."),
                     dict(rows=1, say="Global macro looks at whole economies. Fundamental analysis looks at one "
                                      "company, or one asset, in detail."),
                     dict(rows=2, say="So macro is top-down: from the world economy down to markets. Fundamentals are "
                                      "bottom-up: from one business up to its share price."),
                     dict(rows=3, say="Macro traders watch interest rates, inflation, growth and jobs. Fundamental "
                                      "analysts read revenue, earnings, debt and valuation."),
                     dict(rows=4, say="Both work on long horizons, usually months or years. That's important for "
                                      "short-term traders, as you'll see later."),
                 ]),
            dict(id="rates", chapter="Rates and central banks", kind="cards", fixed=True,
                 heading="Interest rates and central banks", segs=[
                     dict(say="Let's start with the most powerful macro force: interest rates.", show=None),
                     dict(say="Central banks set short-term interest rates for their currency. In the US, that's the "
                              "Federal Reserve, often called the Fed.", show="Central banks set short-term rates"),
                     dict(say="According to the Fed, Congress gave it two goals: maximum employment and stable prices. "
                              "This is called the dual mandate.", show="Fed: maximum employment + stable prices"),
                     dict(say="The Fed's committee has said that two percent inflation over the longer run, measured by "
                              "the P C E price index, best fits its price goal.",
                          show="Fed inflation goal: 2% over the longer run"),
                     dict(say="Other central banks, like the European Central Bank or the Bank of Japan, have their own "
                              "goals and rules. Check each bank's website for its current mandate.",
                          show="Each central bank has its own mandate"),
                     dict(say="Higher rates make borrowing more expensive, which can slow spending and growth. Lower "
                              "rates usually do the opposite.", show="Higher rates: borrowing costs more"),
                 ]),
            dict(id="inflation", chapter="Inflation", kind="cards", fixed=True, heading="Inflation, with example numbers",
                 segs=[
                     dict(say="Next, inflation. Example numbers only.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Inflation is the rate at which prices in general rise. If a basket of goods cost one "
                              "hundred dollars last year and costs one hundred three today, inflation was three percent.",
                          show="$100 → $103 = 3% inflation"),
                     dict(say="Inflation matters for returns. If your investment earns five percent, but prices rose "
                              "three percent, your real return is only about two percent.",
                          show="5% return - 3% inflation ≈ 2% real"),
                     dict(say="When inflation runs above a central bank's goal, markets often expect higher rates. When "
                              "it falls, they may expect cuts.", show="High inflation: rate hikes expected"),
                     dict(say="That's why inflation reports can move currencies, bonds and stock indexes within "
                              "seconds of their release.", show="Inflation reports can move markets fast"),
                 ]),
            dict(id="growth", chapter="Growth and jobs", kind="cards", heading="Growth and jobs", segs=[
                dict(say="The third macro force is economic growth.", show=None),
                dict(say="G D P, or gross domestic product, measures the total value of what an economy produces. "
                         "Growing G D P usually means more spending and more profits.", show="GDP: the size of the economy"),
                dict(say="Jobs reports show how many people are working, and how fast wages are rising.",
                     show="Jobs reports: employment and wages"),
                dict(say="Business surveys ask companies whether orders are rising or falling. They're watched as "
                         "early clues.", show="Business surveys: early clues"),
                dict(say="Strong growth can be good for profits, but if it pushes inflation up, it can also mean "
                         "higher rates. Good news isn't always good for prices.", show="Good news isn't always good for prices"),
            ]),
            dict(id="flow", chapter="How macro moves prices", kind="flow", heading="How macro news moves prices",
                 nodes=[("Forecast", "What's expected"), ("Release", "The real number"),
                        ("Surprise", "Actual vs forecast"), ("Rates path", "What it means for rates"),
                        ("Prices", "Markets reprice")],
                 segs=[
                     dict(upto=0, say="Here's the chain behind most macro moves. Before a report, economists publish "
                                      "forecasts, and prices already reflect what's expected."),
                     dict(upto=1, say="Then the real number is released, at a set time, on the economic calendar."),
                     dict(upto=2, say="What matters most is the surprise: how far the actual number is from the "
                                      "forecast."),
                     dict(upto=3, say="Traders then ask what the surprise means for interest rates. Will the central "
                                      "bank need to raise, hold, or cut?"),
                     dict(upto=4, say="And prices reprice, sometimes in seconds, with wide spreads and slippage."),
                     dict(upto=4, note="Expected news is already in the price. Surprises move it.",
                          say="That's how record profits can come with a falling stock, or a rate cut with a falling "
                              "market. What was expected was already in the price."),
                 ]),
            dict(id="surprise", chapter="Surprises, example", kind="compare", fixed=True,
                 heading="An inflation report (example)",
                 cols=["", "Forecast", "Actual", "Typical first reading"],
                 rows=[["Case 1", "3.0%", "3.4%", "Hotter: higher rates expected"],
                       ["Case 2", "3.0%", "3.0%", "In line: often little change"],
                       ["Case 3", "3.0%", "2.6%", "Cooler: lower rates expected"]],
                 segs=[
                     dict(rows=0, say="Here's an imaginary inflation report, with example numbers only. The forecast is "
                                      "three percent in every case."),
                     dict(rows=1, say="In case one, inflation comes in at three point four. That's hotter than expected, "
                                      "so markets may price in higher rates. Bonds and stocks often fall at first."),
                     dict(rows=2, say="In case two, it's exactly three percent. In line with the forecast, so often "
                                      "there's little lasting change."),
                     dict(rows=3, say="In case three, it's two point six. Cooler than expected, so markets may expect "
                                      "lower rates."),
                     dict(rows=3, say="These are typical first readings, not rules. The first move often reverses, which "
                                      "is why many traders wait for the dust to settle after big reports."),
                 ]),
            dict(id="fundamentals", chapter="Fundamental analysis", kind="cards", heading="Fundamental analysis",
                 segs=[
                     dict(say="Now let's zoom in from the whole economy to one company.", show=None),
                     dict(say="Fundamental analysis asks: what is this business worth, and is the share price high or "
                              "low compared with that?", show="What is the business worth?"),
                     dict(say="Revenue is the money a company takes in from sales. Earnings, or profit, is what's left "
                              "after costs.", show="REVENUE: sales. EARNINGS: profit after costs."),
                     dict(say="Public companies report these numbers every quarter. In the US, those reports are filed "
                              "with the S E C.", show="Quarterly reports, filed with the SEC"),
                     dict(say="Analysts also look at debt, cash, and profit margins, which is profit as a share of "
                              "revenue.", show="Also: debt, cash, profit margins"),
                     dict(say="And they compare companies with others in the same industry, because what counts as "
                              "normal debt, margins or growth differs a lot between, say, a bank and a software company.",
                          show="Compare within the same industry"),
                 ]),
            dict(id="pe", chapter="The P/E ratio", kind="cards", fixed=True, heading="The P/E ratio", segs=[
                dict(say="The best known valuation number is the P/E ratio, price to earnings. Example numbers only.",
                     show="P/E = share price ÷ earnings per share"),
                dict(say="Earnings per share is the company's profit divided by its number of shares. Say it's two "
                         "dollars fifty a share.", show="EPS (earnings per share): $2.50"),
                dict(say="If the share price is fifty dollars, the P/E is fifty divided by two fifty, which is twenty. "
                         "Investors are paying twenty dollars for each dollar of yearly profit.",
                     show="$50 ÷ $2.50 = P/E of 20"),
                dict(say="Another company at fifty dollars with five dollars of earnings per share has a P/E of ten.",
                     show="$50 ÷ $5.00 = P/E of 10"),
                dict(say="A low P/E isn't automatically cheap, and a high one isn't automatically expensive. It "
                         "depends on how fast earnings are expected to grow, and how risky they are.",
                     show="Low P/E ≠ cheap. High P/E ≠ expensive."),
            ]),
            dict(id="margins", chapter="Revenue and margins", kind="compare", fixed=True,
                 heading="Growth isn't everything (example)",
                 cols=["", "Company A", "Company B"],
                 rows=[["Revenue", "$100M → $110M = +10%", "$100M → $130M = +30%"],
                       ["Profit", "$10M → $12M = +20%", "$10M → $9M = -10%"],
                       ["Profit margin", "10% → about 10.9%", "10% → about 6.9%"]],
                 segs=[
                     dict(rows=0, say="Revenue growth gets a lot of attention, but it isn't the whole story. Two made-up "
                                      "companies, example numbers only. M means million."),
                     dict(rows=1, say="Company A grows revenue from one hundred million to one hundred ten million, up "
                                      "ten percent. Company B grows from one hundred million to one hundred thirty "
                                      "million, up thirty percent."),
                     dict(rows=2, say="But look at profit. Company A's profit rises from ten million to twelve million, "
                                      "up twenty percent. Company B's profit falls from ten million to nine million."),
                     dict(rows=3, say="So Company A's profit margin rises to about ten point nine percent, while Company "
                                      "B's falls to about six point nine percent. B is growing fast, but each sale earns "
                                      "less."),
                     dict(rows=3, say="Analysts look at both together: is the company growing, and is that growth "
                                      "profitable? Fast growth with shrinking margins can worry investors."),
                 ]),
            dict(id="valuegrowth", chapter="Value vs growth", kind="compare", heading="Value vs growth",
                 cols=["", "Value stocks", "Growth stocks"],
                 rows=[["Typical P/E", "Lower", "Higher"], ["Revenue growth", "Slow or steady", "Fast"],
                       ["Investors hope", "The price is too low", "Profits will grow a lot"],
                       ["Main risk", "It's cheap for a reason", "Growth slows, P/E shrinks"]],
                 segs=[
                     dict(rows=0, say="Investors often sort stocks into two broad styles: value and growth."),
                     dict(rows=1, say="Value stocks usually have lower P/E ratios. Growth stocks usually have higher ones."),
                     dict(rows=2, say="Value companies often grow slowly or steadily. Growth companies are expected to "
                                      "grow revenue fast."),
                     dict(rows=3, say="Value investors hope the market is pricing the company too low. Growth investors "
                                      "hope future profits will justify today's high price."),
                     dict(rows=4, say="Each has its own main risk. A value stock can be cheap for a good reason. A growth "
                                      "stock can fall hard if growth slows. Neither style wins every year."),
                 ]),
            dict(id="worked", chapter="A worked example", kind="compare", fixed=True,
                 heading="Two made-up companies",
                 cols=["", "Steady Co", "Rocket Co"],
                 rows=[["Price and EPS", "$40 and $4.00", "$90 and $1.50"], ["P/E", "$40 ÷ $4 = 10", "$90 ÷ $1.50 = 60"],
                       ["Revenue growth", "3% a year", "35% a year"],
                       ["Next year", "EPS flat, P/E 10: $40", "EPS +20% to $1.80, P/E 40: $72"],
                       ["Price change", "0%", "-20%, though profit grew"]],
                 segs=[
                     dict(rows=0, say="Let's compare two made-up companies, with example numbers only."),
                     dict(rows=1, say="Steady Co trades at forty dollars, with four dollars of earnings per share. "
                                      "Rocket Co trades at ninety dollars, with one dollar fifty."),
                     dict(rows=2, say="So Steady Co has a P/E of ten, and Rocket Co a P/E of sixty. Investors are "
                                      "paying much more for each dollar of Rocket's profit."),
                     dict(rows=3, say="That's because Rocket is growing revenue thirty five percent a year, and Steady "
                                      "only three."),
                     dict(rows=4, say="Next year, Rocket's earnings grow twenty percent, to one dollar eighty. But growth "
                                      "was expected to be faster, so investors now pay only forty times earnings. Forty "
                                      "times one eighty is seventy two dollars."),
                     dict(rows=5, say="Rocket's profit grew, and its stock still fell twenty percent. The P/E shrank. "
                                      "Rising interest rates can squeeze high P/E stocks in a similar way."),
                 ]),
            dict(id="limits", chapter="Limits for traders", kind="cards", heading="Limits for short-term traders",
                 segs=[
                     dict(say="So how useful is all this for a short-term trader? Let's be honest.", show=None),
                     dict(say="Fundamentals change slowly. A great company can fall for months, and a weak one can "
                              "rally hard for weeks.", show="Fundamentals are slow"),
                     dict(say="Most public information is already in the price, because many professionals study it "
                              "full time.", show="Public news is mostly priced in"),
                     dict(say="Earnings reports and big macro releases can cause gaps and wide spreads, which can jump "
                              "straight past a stop.", show="Reports can gap past your stop"),
                     dict(say="And macro stories are easy to tell after the fact. Predicting them in advance is much "
                              "harder.", show="Easy to explain later, hard to predict"),
                     dict(say="So for most chart traders, the realistic use is defensive: knowing when big news is "
                              "coming, and not being caught with too much size when it lands.",
                          show="Mainly defensive: know when news lands"),
                 ]),
            dict(id="combine", chapter="Combining with charts", kind="flow", heading="Combining it with your charts",
                 nodes=[("Calendar", "Know the big dates"), ("Context", "Rates and growth trend"),
                        ("Your setup", "From your tested plan"), ("Risk", "Smaller near news"),
                        ("Review", "Did news help or hurt?")],
                 segs=[
                     dict(upto=0, say="Here's a practical way to use macro and fundamentals as a chart trader. First, "
                                      "know the calendar: central bank meetings, inflation and jobs reports, and the "
                                      "earnings dates of anything you trade."),
                     dict(upto=1, say="Second, know the background. Are rates rising or falling? Is growth strong or "
                                      "weak? That's context, not a signal."),
                     dict(upto=2, say="Third, take only setups from your tested plan, as you learned in the price "
                                      "action lessons."),
                     dict(upto=3, say="Fourth, adjust risk near big news: smaller size, or no new trades just before a "
                                      "major release."),
                     dict(upto=4, say="And fifth, review. Did news help or hurt your trades? Over time, your journal "
                                      "will show you."),
                     dict(upto=4, note="Macro and fundamentals: context and calendar. Charts: timing. Risk: always.",
                          say="Macro and fundamentals give you context and a calendar. Your chart gives you timing. And "
                              "risk control comes first, every time."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A stock is $50 and earnings per share are $2.50. What is the P/E?",
                          options=["12.5", "20", "125"], answer=1, tag="P/E RATIO"),
                     dict(text="What usually moves prices most when a report comes out?",
                          options=["The number itself", "The surprise vs the forecast", "The report's length"],
                          answer=1, tag="SURPRISES"),
                     dict(text="The Fed's dual mandate is maximum employment and...",
                          options=["Stable prices", "A strong dollar", "Rising stocks"], answer=0, tag="THE FED"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A stock is fifty dollars, and earnings per share are two dollars "
                             "fifty. What is the P/E? A, twelve point five. B, twenty. Or C, one hundred twenty five.",
                          "The answer is B, twenty.",
                          "P/E is price divided by earnings per share. Fifty divided by two fifty is twenty.") +
                       _q(1, "Question two. What usually moves prices most when an economic report comes out? A, the "
                             "number itself. B, the surprise compared with the forecast. Or C, the report's length.",
                          "The answer is B, the surprise compared with the forecast.",
                          "What's expected is already in the price. The gap between the actual number and the forecast "
                          "is what markets react to.") +
                       _q(2, "Question three. The Fed's dual mandate is maximum employment and what? A, stable prices. "
                             "B, a strong dollar. Or C, rising stocks.",
                          "The answer is A, stable prices.",
                          "Congress gave the Fed two goals: maximum employment and stable prices. The Fed has said two "
                          "percent inflation over the longer run fits its price goal.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Global macro is top-down: rates, inflation, growth and central banks. Fundamental analysis "
                         "is bottom-up: one company's numbers.", show="Macro: top-down. Fundamentals: bottom-up."),
                dict(say="The Fed's goals are maximum employment and stable prices. Rates and inflation drive a lot "
                         "of what markets do.", show="Fed: employment and stable prices"),
                dict(say="Markets react to surprises against expectations, not to the numbers alone.",
                     show="Surprises move prices"),
                dict(say="P/E is price divided by earnings per share. Value and growth stocks each carry their own "
                         "risks, and a shrinking P/E can sink a growing company's stock.",
                     show="P/E = price ÷ EPS; P/E can shrink"),
                dict(say="For traders, macro and fundamentals are context and a calendar. Charts give timing, and risk "
                         "comes first.", show="Context and calendar; risk first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next lesson of Markets Beyond the Chart, we'll open TradingView: the basics of the "
                         "platform, and how Pine Script indicators work.",
                     show="Next: TradingView Basics and Pine Script"),
                dict(say="Every lesson in this series is in the Markets Beyond the Chart playlist.",
                     show="All lessons: Markets Beyond the Chart"),
                dict(say="Thanks for watching, and see you in lesson seven.", show="See you in lesson 7"),
            ]),
        ]),
}
