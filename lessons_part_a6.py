"""lessons_part_a6.py - A-47 to A-52 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

FUTURES = "Futures Trading"

# ---------------------------------------------------------------- shared pattern shapes
# A-47: one futures day. Candles 0-17 = overnight (small, quiet), candle 18 = first RTH candle (9:30 ET),
# bigger candles and volume after it.
_DAY24_PATH = [[0, 0.46], [4, 0.51], [8, 0.45], [12, 0.52], [16, 0.47], [17, 0.49], [19, 0.74], [21, 0.62],
               [24, 0.70], [27, 0.60], [31, 0.67], [35, 0.62]]
_DAY24_VOL = [[0, 0.5], [3, 0.4], [6, 0.5], [9, 0.45], [12, 0.6], [15, 0.5], [17, 0.6], [18, 3], [19, 2.8],
              [20, 2.4], [21, 2], [22, 1.6], [26, 1.2], [30, 1.1], [33, 1.6], [35, 2]]
# A-47: weekend gap. Friday candles 0-14 (candle 14 closes at 0.62 = example 5,000), candle 15 = Sunday open,
# gaps down to about 0.49-0.51 (example ~4,970). Price map: y = 0.62 + (P - 5000) * 0.004 -> stop 4,990 = 0.58.
_GAP_PATH = [[0, 0.48], [4, 0.58], [7, 0.54], [10, 0.63], [12, 0.60], [13, 0.64], [14, 0.62],
             [15, 0.49, "gap"], [18, 0.42], [21, 0.47], [25, 0.40], [28, 0.44]]

# A-48: an economic release. Candles 0-14 quiet (0.47-0.55), candle 15 = release spike (high 0.78), candle 17 =
# sharp reversal low 0.36, then a choppy settle.
_NEWS_PATH = [[0, 0.50], [3, 0.53], [6, 0.49], [9, 0.53], [12, 0.50], [14, 0.51], [15, 0.78], [17, 0.36],
              [20, 0.56], [23, 0.46], [27, 0.58], [31, 0.51], [35, 0.60]]
_NEWS_MARKS = [dict(kind="zone", y0=0.46, y1=0.56, x0=-0.5, x1=14.4, label="BEFORE: QUIET", color="muted", phase=1),
               dict(kind="seg", x0=14.5, y0=0.25, x1=14.5, y1=0.86, color="accent", dashed=True, phase=2),
               dict(kind="text", x=21, y=0.88, text="8:30 AM ET RELEASE", color="accent", phase=2),
               dict(kind="arrow", at=15, where="high", text="SPIKE UP", dx=5, dy=0.04, color="up", phase=3),
               dict(kind="arrow", at=17, where="low", text="THEN DOWN", dx=5, dy=-0.04, color="down", phase=4)]

# A-49: overnight range then the RTH open. Overnight = candles 0-15 (high 0.62 at 5, low 0.42 at 11), RTH opens
# at candle 16; opening range = candles 16-19 (0.49-0.58); candle 22 stalls just under the overnight high
# (0.61), retest 0.585 at 24, then price runs above both (0.70 at 27, 0.76 at 33).
_ON_PATH = [[0, 0.50], [3, 0.56], [5, 0.62], [8, 0.50], [11, 0.42], [14, 0.52], [15, 0.54], [16, 0.58],
            [17, 0.52], [18, 0.555], [19, 0.49], [20, 0.53], [22, 0.61], [24, 0.585], [27, 0.70], [30, 0.66],
            [33, 0.76]]
_ON_LINES = [dict(kind="hline", y=0.62, x0=4, label="OVERNIGHT HIGH", dashed=True, phase=1),
             dict(kind="hline", y=0.42, x0=10, label="OVERNIGHT LOW", dashed=True, phase=1)]
# A-49: opening range worked example on 5-minute candles (first 3 candles = 15 minutes).
# Example prices: P = 5004 + (y - 0.50) * 80 -> 0.50 = 5,004, 0.55 = 5,008, 0.60 = 5,012, 0.70 = 5,020.
_OR_PATH = [[0, 0.54], [1, 0.60], [2, 0.50], [4, 0.56], [7, 0.585], [10, 0.53], [12, 0.555], [13, 0.66],
            [15, 0.60], [16, 0.63], [22, 0.74]]
_OR_ZONE = dict(kind="zone", y0=0.50, y1=0.60, x0=-0.5, x1=2.5, label="OR")

# A-50: one futures day with an overnight spike. Overnight = candles 0-11 (spike high 0.78 at 6), RTH = 12-35
# (RTH high 0.66 at 20, low 0.30 at 28). Full-session high 0.78, RTH high 0.66; both lows 0.30.
_TWO_PATH = [[0, 0.50], [3, 0.58], [6, 0.78], [8, 0.60], [11, 0.52], [12, 0.50], [15, 0.40], [20, 0.66],
             [24, 0.45], [28, 0.30], [32, 0.48], [35, 0.42]]
_TWO_MARKS = [dict(kind="seg", x0=11.5, y0=0.22, x1=11.5, y1=0.84, color="muted", dashed=True, phase=1),
              dict(kind="text", x=5.5, y=0.22, text="OVERNIGHT", color="muted", phase=1),
              dict(kind="text", x=24, y=0.22, text="RTH", color="muted", phase=1),
              dict(kind="hline", y=0.78, x0=5, label="FULL-SESSION HIGH", color="accent", dashed=True, phase=2),
              dict(kind="hline", y=0.66, x0=19, label="RTH HIGH", color="level", phase=3)]
# A-50: daily candles, four weeks + this week. Last week = candles 15-19 (high 0.70 at 17, low 0.52 at 19).
# This week: candle 22 tests just under (0.69), candle 24 closes above at 0.78.
_WEEK_PATH = [[0, 0.25], [3, 0.35], [5, 0.30], [8, 0.48], [10, 0.42], [13, 0.60], [15, 0.55], [17, 0.70],
              [19, 0.52], [20, 0.56], [22, 0.69], [23, 0.64], [24, 0.78]]
_WEEK_SEP = [dict(kind="seg", x0=x, y0=0.18, x1=x, y1=0.84, color="muted", dashed=True, phase=1)
             for x in (4.5, 9.5, 14.5, 19.5)]

# A-51: a trend day with a VWAP-like line under price (drawn with seg marks). Pullback lows 0.43 (7),
# 0.51 (15), 0.57 (23), 0.64 (31) sit just above the line (0.41, 0.49, 0.55, 0.60 there).
_VW_PATH = [[0, 0.36], [4, 0.46], [7, 0.43], [11, 0.58], [15, 0.51], [19, 0.66], [23, 0.57], [27, 0.70],
            [31, 0.64], [34, 0.74]]
_VW_LINE = [dict(kind="seg", x0=0, y0=0.36, x1=8, y1=0.42, color="accent"),
            dict(kind="seg", x0=8, y0=0.42, x1=16, y1=0.50, color="accent"),
            dict(kind="seg", x0=16, y0=0.50, x1=24, y1=0.56, color="accent"),
            dict(kind="seg", x0=24, y0=0.56, x1=34, y1=0.6225, color="accent")]
# A-51: one futures day, two VWAPs. Overnight 0-13 (0.36-0.45), RTH from 14 rising. Full-session (ETH) VWAP from
# candle 0; RTH VWAP starts at candle 14. Pullback lows 0.54 (19) and 0.60 (27) hold just above the RTH line.
_VW2_PATH = [[0, 0.40], [4, 0.44], [8, 0.36], [12, 0.43], [13, 0.45], [16, 0.60], [19, 0.54], [23, 0.68],
             [27, 0.60], [31, 0.72], [35, 0.66]]
_VW2_ETH = [dict(kind="seg", x0=0, y0=0.40, x1=14, y1=0.41, color="muted", phase=2),
            dict(kind="seg", x0=14, y0=0.41, x1=35, y1=0.55, color="muted", label="FULL-SESSION", phase=2)]
_VW2_RTH = [dict(kind="seg", x0=14, y0=0.49, x1=24, y1=0.58, color="accent", phase=3),
            dict(kind="seg", x0=24, y0=0.58, x1=35, y1=0.63, color="accent", label="RTH VWAP", phase=3)]

LESSONS = {
    # ------------------------------------------------------------------ A-47  (topics 288, 289, 301)
    "a47_sessions_overnight_exposure_gap": dict(
        code="A-47", track="A", topics=[288, 289, 301], playlist=FUTURES,
        title="Sessions, Overnight Exposure and Gap Risk",
        titles=["Futures Trading Hours Explained: RTH vs Overnight, Weekends and Gap Risk",
                "Holding Futures Overnight or Over the Weekend? Gap Risk Explained With Example Numbers",
                "CME Globex Sessions for Beginners: The Daily Break, Sunday Open and Overnight Risk"],
        thumb=("SESSIONS", "& GAP RISK", "OVERNIGHT"), thumb_tag="FUTURES LESSON 7",
        thumb_setup="sweep", panel_tag="FUTURES\nlesson 7",
        level="Futures Trading - lesson 7", seo_setup=None,
        extra_tags=["futures trading hours", "cme globex hours", "rth vs eth", "overnight futures trading",
                    "holding futures overnight", "futures weekend gap", "gap risk", "sunday futures open",
                    "futures for beginners"],
        hashtags=["#futures", "#futurestrading", "#daytrading", "#riskmanagement"],
        summary=("Lesson 7 of the Futures Trading course of the ShinobiMaster Trading Academy. Learn how the "
                 "nearly 24-hour CME Globex session compares with the 9:30 AM to 4:00 PM Eastern stock session, "
                 "why many futures traders treat regular hours and overnight hours separately, what the daily "
                 "5 to 6 PM break and the Sunday open mean, and how overnight and weekend gaps can skip past a "
                 "stop, with example numbers. Hours were checked at the time of recording; holiday hours differ, "
                 "so always check CME's trading-hours page. Futures carry high risk. Not financial advice."),
        objectives=["The CME Globex week and the daily break, in Eastern Time",
                    "RTH and overnight (ETH) hours, and why traders split them",
                    "What overnight exposure means for a futures position",
                    "The weekend close and the Sunday open",
                    "Gap risk with example numbers: why a stop can fill worse",
                    "Ways to manage it, common mistakes, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("CME Group - Trading hours", "https://www.cmegroup.com/trading-hours"),
                 ("CME Group - Micro E-mini S&P 500 contract specs",
                  "https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500.contractSpecs.html"),
                 ("Schwab - E-mini S&P 500 futures", "https://schwab.com/futures/sp-500-emini"),
                 ("CME Group - Performance bonds / margins",
                  "https://www.cmegroup.com/solutions/risk-management/performance-bonds-margins.html")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="orb", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Stocks close at four in the afternoon. Many futures keep trading through the "
                              "evening and the night. That's useful, and it's also a risk most beginners don't "
                              "see coming."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the futures course. Today we look at the futures clock: when the "
                              "market is open, when it's busy, and when it's thin."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Then we look at what happens when you hold a position overnight or over the "
                              "weekend, and how a gap can jump right past your stop."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, the futures trading week and the short break every day.",
                     show="The futures week and the daily break"),
                dict(say="Then regular hours and overnight hours, and why many traders treat them as two "
                         "different sessions.", show="RTH and overnight: two sessions"),
                dict(say="Next, overnight exposure: what it means to hold a futures position while you sleep.",
                     show="Overnight exposure"),
                dict(say="Then the weekend, the Sunday open, and gap risk, with example numbers.",
                     show="Weekends, the Sunday open and gap risk"),
                dict(say="And finally, ways to manage that risk, common mistakes, and a quiz.",
                     show="Managing it, mistakes, and a quiz"),
            ]),
            dict(id="week", chapter="The futures week", kind="cards", fixed=True, heading="The futures week",
                 segs=[
                     dict(say="Let's start with the clock. All times here are Eastern Time, and they were checked "
                              "at the time of recording.", show=None),
                     dict(say="Most of the CME futures in this course trade on CME Globex, the exchange's "
                              "electronic platform. The week opens on Sunday at 6 PM Eastern Time.",
                          show="CME Globex opens Sunday 6:00 PM ET"),
                     dict(say="It runs nearly around the clock until Friday at 5 PM Eastern Time, when it closes "
                              "for the weekend.", show="Closes Friday 5:00 PM ET"),
                     dict(say="From Monday to Thursday there's a short daily break, from 5 PM to 6 PM Eastern "
                              "Time. Then the next trading day begins.",
                          show="Daily break: 5:00 - 6:00 PM ET, Mon - Thu"),
                     dict(say="Holiday hours are different, with early closes and closed days. CME publishes "
                              "them on its trading-hours page, so check it before every holiday.",
                          show="Holidays differ: check CME's hours page"),
                     dict(say="CME often lists times in Central Time, which is one hour behind Eastern. So 6 PM "
                              "Eastern is 5 PM Central.", show="CME often uses Central Time (ET - 1 hour)"),
                 ]),
            dict(id="oneday", chapter="One futures trading day", kind="flow", fixed=True,
                 heading="One futures trading day",
                 nodes=[("6 PM ET", "Globex reopens"), ("Overnight", "Asia, then Europe"),
                        ("9:30 AM ET", "US stocks open"), ("4 PM ET", "US stocks close"),
                        ("5 PM ET", "Daily break")],
                 segs=[
                     dict(upto=0, say="Here's one futures trading day for a stock index future, like the E-mini "
                                      "S&P 500. It begins the evening before, at 6 PM Eastern Time."),
                     dict(upto=1, say="Through the night, traders in Asia and then Europe are active. Prices "
                                      "move, but usually with fewer orders than in the US daytime."),
                     dict(upto=2, say="At 9:30 in the morning, the US stock market opens. For stock index "
                                      "futures, activity usually jumps here."),
                     dict(upto=3, say="At 4 in the afternoon, the US stock market closes. The futures keep "
                                      "trading for a little longer."),
                     dict(upto=4, say="And at 5 PM comes the one hour break. At 6 PM, the next trading day "
                                      "starts again."),
                     dict(upto=4, note="A futures trading day runs from evening to evening, not midnight to midnight.",
                          say="So a futures trading day runs from one evening to the next. Tuesday's trading day, "
                              "for example, starts on Monday evening."),
                 ]),
            dict(id="rth_eth", chapter="RTH vs overnight", kind="compare", fixed=True,
                 heading="RTH vs overnight (ETH)",
                 cols=["", "RTH (regular hours)", "ETH (overnight)"],
                 rows=[["Index futures", "About 9:30 AM - 4:00 PM ET", "The rest of the Globex day"],
                       ["Activity", "Usually the busiest hours", "Usually fewer orders"],
                       ["Spreads and fills", "Usually tighter", "Can be wider, jumpier"],
                       ["News", "US data and stock news", "Overseas news and markets"],
                       ["Many traders use it for", "Opening range, day levels", "Overnight high and low"]],
                 segs=[
                     dict(rows=0, say="Because of that, many futures traders split the day into two parts. "
                                      "Regular trading hours, called RTH, and extended or overnight hours, called "
                                      "ETH."),
                     dict(rows=1, say="For stock index futures, many traders define RTH as the US stock hours, "
                                      "about 9:30 in the morning to 4 in the afternoon, Eastern Time. ETH is "
                                      "everything else in the Globex day."),
                     dict(rows=2, say="RTH is usually the busiest part of the day. Overnight there are usually "
                                      "fewer orders waiting near the price."),
                     dict(rows=3, say="That means overnight spreads can be wider and fills jumpier. Not always, "
                                      "but often enough to plan for it."),
                     dict(rows=4, say="The news is different too. US economic data and stock news hit in the "
                                      "daytime. Overnight, the market reacts to Asia, Europe and world events."),
                     dict(rows=5, say="Many traders build their day levels from RTH, and mark the overnight "
                                      "high and low separately. Definitions vary, so check how your charting "
                                      "platform sets its sessions."),
                 ]),
            dict(id="daychart", chapter="A futures day on a chart", kind="pattern",
                 heading="A futures day on a chart", path=_DAY24_PATH, noise=0.012, volume=True, vol=_DAY24_VOL,
                 marks=[dict(kind="zone", y0=0.40, y1=0.56, x0=-0.5, x1=17.5, label="OVERNIGHT (ETH)",
                             color="muted", phase=2),
                        dict(kind="seg", x0=17.5, y0=0.30, x1=17.5, y1=0.84, color="accent", dashed=True,
                             phase=3),
                        dict(kind="text", x=22.5, y=0.88, text="RTH OPEN 9:30 ET", color="accent", phase=3),
                        dict(kind="zone", y0=0.56, y1=0.77, x0=17.5, x1=35.5, color="level", phase=4),
                        dict(kind="text", x=30, y=0.31, text="REGULAR HOURS (RTH)", color="level", phase=4)],
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE FUTURES DAY",
                          say="Here's an illustrative example of one futures day on a stock index future, with "
                              "volume at the bottom. Made-up prices, not a real market."),
                     dict(upto=18, phase=2, label="AN EXAMPLE FUTURES DAY",
                          say="Overnight, the candles are small and volume is low. Price drifts inside a narrow "
                              "range. That's common, but big overnight news can change it in seconds."),
                     dict(upto=22, phase=3, label="AN EXAMPLE FUTURES DAY",
                          say="At 9:30 Eastern Time the stock market opens. Volume jumps, and the candles get "
                              "much bigger."),
                     dict(upto=36, phase=4, label="AN EXAMPLE FUTURES DAY",
                          say="The rest of the regular session has a wider range and more volume than the whole "
                              "night before it. This is why many traders treat the two parts separately."),
                 ]),
            dict(id="notquiet", chapter="Nights aren't always quiet", kind="cards", fixed=True,
                 heading="Overnight isn't always quiet", segs=[
                     dict(say="A quiet night is common, but it's a tendency, not a rule.", show=None),
                     dict(say="Overnight is daytime somewhere else. Markets in Asia and then Europe are open, and "
                              "their news and data move US futures too.", show="Overnight is daytime in Asia and Europe"),
                     dict(say="Many traders notice activity picking up when Europe's markets open, around 3 in the "
                              "morning Eastern Time, as you saw in the trading sessions lesson.",
                          show="Europe's open: often ~3 AM ET"),
                     dict(say="Unplanned news can arrive at any hour: a political surprise, a big company story, "
                              "or a world event. With fewer orders around, the move can be sharp.",
                          show="Unplanned news can hit at any hour"),
                     dict(say="So overnight trading isn't automatically safer just because candles are often "
                              "small. Small candles can turn into one very large candle.",
                          show="Small candles can suddenly turn large"),
                 ]),
            dict(id="exposure", chapter="Overnight exposure", kind="cards", heading="Overnight exposure", segs=[
                dict(say="Now, what does it mean to hold a position overnight?", show=None),
                dict(say="Overnight exposure means you still have an open futures position after your trading "
                         "day ends, while you're not watching it.", show="OVERNIGHT EXPOSURE: open while you're away"),
                dict(say="The market keeps moving. A news story, a central bank comment or a big move overseas "
                         "can push price a long way before you wake up.",
                     show="News can move price while you sleep"),
                dict(say="Overnight, fewer orders usually sit near the price. So a sudden move can travel further, "
                         "and a stop order can fill worse than its price.",
                     show="Thinner market: stops can fill worse"),
                dict(say="Brokers often set a lower margin for day trades and require more for positions held "
                         "past a set time. The rules and amounts are the broker's, and they can change.",
                     show="Brokers often require more margin overnight"),
                dict(say="If your account doesn't meet that requirement, the broker may close your position for "
                         "you. Check your broker's rules before you ever plan to hold.",
                     show="Check your broker's overnight rules"),
            ]),
            dict(id="weekend", chapter="The weekend and Sunday", kind="cards", fixed=True,
                 heading="The weekend and the Sunday open", segs=[
                     dict(say="The weekend is the biggest gap in the futures week.", show=None),
                     dict(say="Globex closes on Friday at 5 PM Eastern Time and reopens on Sunday at 6 PM. That's "
                              "about 49 hours with no trading at all.", show="Friday 5 PM to Sunday 6 PM ET: ~49 hours"),
                     dict(say="During those hours the world doesn't stop. Elections, wars, company news and "
                              "policy decisions can all happen while no one can trade.",
                          show="The world doesn't stop at weekends"),
                     dict(say="When trading restarts on Sunday evening, the first price can be far from Friday's "
                              "last price. That jump is called a gap.", show="Sunday's first price can gap"),
                     dict(say="The Sunday open is often thin too. Spreads can be wider for a while, until more "
                              "traders arrive.", show="The Sunday open is often thin"),
                     dict(say="Holiday weekends can be longer still. Check CME's holiday hours, and decide in "
                              "advance whether you hold or not.", show="Holiday weekends can be longer"),
                 ]),
            dict(id="gapchart", chapter="A gap on the chart", kind="pattern", heading="A weekend gap",
                 path=_GAP_PATH, noise=0.012,
                 marks=[dict(kind="text", x=6, y=0.30, text="FRIDAY", color="muted", phase=1),
                        dict(kind="seg", x0=14.5, y0=0.28, x1=14.5, y1=0.75, color="muted", dashed=True, phase=2),
                        dict(kind="text", x=21.5, y=0.30, text="SUNDAY EVENING", color="muted", phase=2),
                        dict(kind="zone", y0=0.52, y1=0.61, x0=13.6, x1=15.4, label="GAP", color="accent",
                             phase=3)],
                 segs=[
                     dict(upto=15, phase=1, label="AN EXAMPLE WEEKEND GAP",
                          say="Here's an illustrative example. Made-up prices. On Friday, price climbs and closes "
                              "the week near its high."),
                     dict(upto=16, phase=2, label="AN EXAMPLE WEEKEND GAP",
                          say="Then comes the weekend. On Sunday evening, the very first candle opens far below "
                              "Friday's close."),
                     dict(upto=16, phase=3, label="AN EXAMPLE WEEKEND GAP",
                          say="The empty space between the two candles is the gap. No trades happened at any of "
                              "those prices. The market simply jumped over them."),
                     dict(upto=29, phase=3, label="AN EXAMPLE WEEKEND GAP",
                          say="Sometimes a gap fills back in later. Sometimes it never does. You can't know in "
                              "advance, so you plan for it before you hold."),
                 ]),
            dict(id="gapnumbers", chapter="Gap risk in numbers", kind="pattern", fixed=True,
                 heading="Gap risk in numbers", path=_GAP_PATH, noise=0.012,
                 panel=["Long 5,000", "Stop 4,990 = $50", "Gap open ~4,970", "Loss ~$150", "ES: ~$1,500"],
                 marks=[dict(kind="hline", y=0.62, x0=9, label="LONG 5,000", color="entry", phase=1),
                        dict(kind="hline", y=0.58, x0=9, label="STOP 4,990", color="stop", phase=2),
                        dict(kind="hline", y=0.50, x0=13, label="OPEN ~4,970", color="accent", dashed=True,
                             phase=3)],
                 segs=[
                     dict(upto=15, phase=1, step=0,
                          say="Now example numbers, not a real trade. A trader is long one Micro E-mini S&P 500 "
                              "at 5,000 into the weekend. Each point is worth 5 dollars."),
                     dict(upto=15, phase=2, step=1,
                          say="The stop is at 4,990, 10 points below. 10 times 5 dollars is a planned risk of 50 "
                              "dollars."),
                     dict(upto=16, phase=3, step=2,
                          say="On Sunday evening the market opens around 4,970. That's below the stop. The stop "
                              "becomes a market order and fills at the best available price, around 4,970, or "
                              "even worse."),
                     dict(upto=16, phase=3, step=3,
                          say="The loss is about 30 points. 30 times 5 dollars is about 150 dollars, three times "
                              "the planned risk, plus costs."),
                     dict(upto=16, phase=3, step=4,
                          say="With the full-size E-mini, at 50 dollars a point, the same gap costs about 1,500 "
                              "dollars on one contract. A stop limits normal moves. It can't stop a gap."),
                 ]),
            dict(id="manage", chapter="Managing gap risk", kind="compare", heading="Managing gap risk",
                 cols=["", "What it means", "Trade-off"],
                 rows=[["Be flat at the close", "No position overnight or at weekends", "You miss overnight moves"],
                       ["Size for the gap", "Smaller size if you hold", "Smaller gains too"],
                       ["Use micros", "One tenth of the E-mini", "Still real risk"],
                       ["Know the calendar", "Avoid holding into big events", "Some news is unscheduled"],
                       ["Hedge with options", "An advanced tool, later lessons", "Costs money, needs skill"]],
                 segs=[
                     dict(rows=0, say="So how do traders handle gap risk? Here are common choices, and each one "
                                      "has a cost."),
                     dict(rows=1, say="The simplest: be flat by the end of your session. Many day traders close "
                                      "everything before the close and never hold overnight. The trade-off is "
                                      "that you miss any move that happens while you're out."),
                     dict(rows=2, say="If you do hold, size for the gap, not just the stop. Ask: if price opened "
                                      "far beyond my stop, could I accept that loss?"),
                     dict(rows=3, say="Micro contracts are one tenth of the E-mini, so the same gap costs one "
                                      "tenth as much. It's still real money."),
                     dict(rows=4, say="Know the calendar. Many traders avoid holding into big scheduled events. "
                                      "But some news, by its nature, can't be scheduled."),
                     dict(rows=5, say="Some professionals protect positions with options. That's an advanced "
                                      "tool with its own costs and risks, and it's not for beginners."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with sessions and gaps.", show=None),
                dict(say="One: thinking a stop order is a guarantee. It isn't. In a gap, it fills at the next "
                         "available price.", show="1. Thinking a stop is a guarantee"),
                dict(say="Two: holding a losing day trade overnight, hoping it comes back. That turns a day "
                         "trade into an unplanned overnight trade.", show="2. Holding a loser overnight in hope"),
                dict(say="Three: forgetting the daily break, or holiday hours, and being surprised when the "
                         "market is closed.", show="3. Forgetting breaks and holiday hours"),
                dict(say="Four: trading the thin overnight hours with the same size as the busy daytime.",
                     show="4. Same size in thin overnight hours"),
                dict(say="And five: not knowing the broker's overnight margin rules, and getting a position "
                         "closed automatically.", show="5. Not knowing the overnight margin rules"),
            ]),
            dict(id="routine", chapter="An end-of-day routine", kind="flow", heading="An end-of-day routine",
                 nodes=[("Check time", "Before your close"), ("Open trades?", "Close or hold"),
                        ("If holding", "Size for a gap"), ("Calendar", "Tonight, tomorrow"),
                        ("Write it", "Plan and reason")],
                 segs=[
                     dict(upto=0, say="Here's a simple end-of-day routine to practise. First, set an alarm a "
                                      "little before your session ends, so the close never surprises you."),
                     dict(upto=1, say="Second, look at every open position and decide on purpose: close it, or "
                                      "hold it. No drifting into the night."),
                     dict(upto=2, say="Third, if you hold, check the size. Could you accept a gap well beyond "
                                      "your stop? If not, make it smaller, or close it."),
                     dict(upto=3, say="Fourth, check the calendar for tonight, tomorrow morning, or the weekend. "
                                      "Holidays and big events change the picture."),
                     dict(upto=4, say="And fifth, write one line: what you hold, why, and what you'll do at the "
                                      "next open."),
                     dict(upto=4, note="Decide on purpose. Never hold by accident.",
                          say="Beginners are usually best served by being flat at the close while they learn. "
                              "Holding is a decision, never an accident."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="When is the daily CME Globex break, Monday to Thursday?",
                          options=["9:30 - 10:30 AM ET", "5:00 - 6:00 PM ET", "There is none"], answer=1,
                          tag="DAILY BREAK?"),
                     dict(text="What is the space between Friday's close and a lower Sunday open called?",
                          options=["A gap", "A spread", "A tick"], answer=0,
                          pattern=dict(path=_GAP_PATH, noise=0.012, upto=16, phase=1, reveal_upto=16,
                                       reveal_phase=2,
                                       marks=[dict(kind="zone", y0=0.52, y1=0.61, x0=13.6, x1=15.4, label="GAP",
                                                   color="accent", phase=2)])),
                     dict(text="Long 1 MES, stop 10 points away. It gaps 30 points past entry. Rough loss?",
                          options=["$50", "$150", "$1,500"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Monday to Thursday, when is the daily CME Globex break? A, "
                             "9:30 to 10:30 in the morning. B, 5 to 6 in the evening, Eastern Time. Or C, there is "
                             "none.",
                          "The answer is B, 5 to 6 PM Eastern Time.",
                          "At the time of recording, most CME Globex futures pause for one hour each day, then "
                          "the next trading day starts at 6 PM. Holiday hours differ.") +
                       _q(1, "Question two. Price closes on Friday, and on Sunday it opens much lower. What is the "
                             "empty space between them called? A, a gap. B, a spread. Or C, a tick.",
                          "The answer is A, a gap.",
                          "No trades happened inside it. A stop placed inside a gap fills at the next available "
                          "price.") +
                       _q(2, "Question three. These are example numbers. You're long one Micro E-mini S&P 500, at 5 "
                             "dollars a point, with a stop 10 points away. Price gaps open 30 points below your "
                             "entry. What's the rough loss? A, 50 dollars. B, 150 dollars. Or C, 1,500 dollars.",
                          "The answer is B, about 150 dollars.",
                          "30 points times 5 dollars is 150 dollars, plus costs. The planned 50 dollars only "
                          "applies when the stop can fill near its price.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="CME Globex runs from Sunday 6 PM to Friday 5 PM Eastern Time, with a daily break from "
                         "5 to 6 PM. Holiday hours differ.", show="Sun 6 PM - Fri 5 PM ET, break 5 - 6 PM"),
                dict(say="Many traders split the day into regular hours, about 9:30 to 4 for index futures, and "
                         "the overnight session.", show="RTH and overnight: treat them separately"),
                dict(say="Overnight, there are usually fewer orders, wider spreads and different news.",
                     show="Overnight: thinner, different news"),
                dict(say="A gap can jump past your stop, so the loss can be much bigger than planned.",
                     show="Gaps can skip your stop"),
                dict(say="Be flat at the close, or size for the gap. Hold on purpose, never by accident.",
                     show="Flat at the close, or size for the gap"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next futures lesson, we'll look at trading around economic releases, like "
                         "inflation data, the jobs report and Fed decisions.",
                     show="Next: Trading Around Economic Releases"),
                dict(say="Every lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in lesson eight.", show="See you in lesson 8"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-48  (topic 290)
    "a48_trading_around_economic_releases": dict(
        code="A-48", track="A", topics=[290], playlist=FUTURES,
        title="Trading Around Economic Releases",
        titles=["Trading Futures Around CPI, the Jobs Report and FOMC: What Beginners Should Know",
                "Economic Releases Explained: Release Times, Slippage and Why Many Traders Stand Aside",
                "How to Use an Economic Calendar for Futures Trading (Beginner Lesson)"],
        thumb=("NEWS DAYS", "CPI, JOBS", "& THE FED"), thumb_tag="FUTURES LESSON 8",
        thumb_setup="impulse", panel_tag="FUTURES\nlesson 8",
        level="Futures Trading - lesson 8", seo_setup=None,
        extra_tags=["economic calendar", "trading the news", "cpi release time", "jobs report trading",
                    "fomc futures", "news slippage", "economic releases futures", "8:30 am data",
                    "futures for beginners"],
        hashtags=["#futures", "#economiccalendar", "#daytrading", "#riskmanagement"],
        summary=("Lesson 8 of the Futures Trading course of the ShinobiMaster Trading Academy. Learn what big "
                 "scheduled economic releases are, including the Consumer Price Index, the Employment Situation "
                 "(jobs report) and FOMC decisions, when they are usually released in Eastern Time, where the "
                 "official dates come from, and what can happen to liquidity, spreads and stop fills around them, "
                 "with example numbers. We never predict the data. Times were checked at the time of recording; "
                 "always check the official calendars. Futures carry high risk. Not financial advice."),
        objectives=["What a scheduled economic release is",
                    "CPI, the jobs report and FOMC decisions, and their usual times",
                    "Where the official dates come from, and how to check them",
                    "What happens to liquidity and spreads around a release",
                    "Slippage with example numbers",
                    "Three ways to handle a release, your news rules, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("BLS - Release and dissemination policy (8:30 a.m. ET releases)",
                  "https://www.bls.gov/about-bls/dissemination.htm"),
                 ("BLS - Release calendar", "https://www.bls.gov/schedule/"),
                 ("Federal Reserve - FOMC meeting calendars", "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"),
                 ("Federal Reserve - January 2026 calendar (2 p.m. statement, 2:30 p.m. press conference)",
                  "https://www.federalreserve.gov/newsevents/2026-january.htm"),
                 ("BLS - Revised release dates after funding lapses",
                  "https://www.bls.gov/bls/2025-lapse-revised-release-dates.htm"),
                 ("CME Group - Trading hours", "https://www.cmegroup.com/trading-hours")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="ONE CANDLE CAN CHANGE THE DAY",
                 path=_NEWS_PATH, noise=0.01, marks=[],
                 segs=[
                     dict(upto=15, phase=1,
                          say="For an hour the market barely moves. Then, at one exact minute, a single candle "
                              "travels further than the whole morning."),
                     dict(upto=18, phase=1,
                          say="And a moment later it turns and goes the other way. That's what a big scheduled "
                              "economic release can look like."),
                     dict(upto=36, phase=1,
                          say="In this futures lesson you'll learn what these releases are, when they happen, "
                              "where to check the dates, and why so many traders simply step aside."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a scheduled economic release is, and why markets care.",
                     show="What an economic release is"),
                dict(say="Then three big ones: inflation data, the jobs report, and Federal Reserve decisions.",
                     show="CPI, the jobs report and the Fed"),
                dict(say="Next, where the official dates and times come from, and how to check them.",
                     show="Where the dates come from"),
                dict(say="Then what happens to the market around a release, with an example of slippage.",
                     show="Liquidity, spreads and slippage"),
                dict(say="And finally, three ways to handle a release, your own news rules, and a quiz.",
                     show="Your choices, your rules, and a quiz"),
            ]),
            dict(id="what", chapter="What is a release?", kind="cards", heading="What is an economic release?",
                 segs=[
                     dict(say="Let's start with the basics.", show=None),
                     dict(say="An economic release is an official report about the economy, published at a set "
                              "date and time. Things like inflation, jobs, and interest rate decisions.",
                          show="Official economic data, at a set time"),
                     dict(say="Before the release, economists publish forecasts. The average forecast is often "
                              "called the consensus, or the expected number.",
                          show="CONSENSUS: the average forecast"),
                     dict(say="Markets often react less to the number itself and more to the surprise: how far "
                              "it lands from what was expected.", show="Markets react to the SURPRISE"),
                     dict(say="And the first reaction isn't always the final one. Traders read the details, "
                              "revisions to earlier numbers, and what it may mean for interest rates.",
                          show="The first move isn't always the last"),
                     dict(say="Stock index futures, interest rate futures, gold, oil and currencies can all move "
                              "sharply on the same report.", show="Many markets can move at once"),
                     dict(say="Scheduled releases are the predictable part. You know the minute they arrive, even "
                              "if no one knows the number. That's exactly what lets you plan around them.",
                          show="You know WHEN, never WHAT"),
                 ]),
            dict(id="bigthree", chapter="Three big releases", kind="compare", fixed=True,
                 heading="Three big releases",
                 cols=["", "What it covers", "Usual time (ET)"],
                 rows=[["CPI (Consumer Price Index)", "Prices consumers pay: inflation", "8:30 AM"],
                       ["Jobs report", "Jobs and the unemployment rate", "8:30 AM, often a Friday"],
                       ["FOMC decision", "The Fed's interest rate decision", "2:00 PM statement"],
                       ["Many others", "Producer prices, spending, more", "Check the calendar"]],
                 segs=[
                     dict(rows=0, say="Here are three of the releases futures traders watch most. Times are "
                                      "Eastern Time, at the time of recording."),
                     dict(rows=1, say="The Consumer Price Index, or CPI, from the Bureau of Labor Statistics. It "
                                      "measures changes in prices that consumers pay, so it's a key inflation "
                                      "report. It's usually released at 8:30 in the morning."),
                     dict(rows=2, say="The Employment Situation, usually called the jobs report. It covers jobs "
                                      "and the unemployment rate. It's also released at 8:30 in the morning, often "
                                      "on a Friday early in the month."),
                     dict(rows=3, say="The FOMC decision. The Federal Open Market Committee sets the Federal "
                                      "Reserve's interest rate policy. Its statement is usually released at 2 in "
                                      "the afternoon."),
                     dict(rows=4, say="And there are many others, like producer prices and consumer spending. You "
                                      "don't need to memorise them. You need to check the calendar."),
                 ]),
            dict(id="fomc", chapter="The Fed's decision days", kind="cards", fixed=True,
                 heading="The Fed's decision days", segs=[
                     dict(say="FOMC days deserve a closer look.", show=None),
                     dict(say="The FOMC holds eight regularly scheduled meetings a year, and other meetings when "
                              "needed. The dates are published in advance on the Federal Reserve's website.",
                          show="8 scheduled meetings a year"),
                     dict(say="On decision days, the statement has usually been released at 2 PM Eastern Time, "
                              "and the Chair's press conference has started at 2:30 PM.",
                          show="Statement 2:00 PM, press conference 2:30 PM ET"),
                     dict(say="That means two possible waves of movement: one on the statement, and another "
                              "while the Chair answers questions.", show="Two waves: statement, then questions"),
                     dict(say="The minutes of each regular meeting are released about three weeks later, and they "
                              "can move markets too.", show="Minutes: about three weeks later"),
                     dict(say="Unscheduled meetings and announcements can happen, but they're rare. Always check "
                              "the official calendar for the current times.", show="Check the Fed's calendar"),
                 ]),
            dict(id="where", chapter="Where the dates come from", kind="cards", fixed=True,
                 heading="Where the dates come from", segs=[
                     dict(say="Never trust a date from memory. Here's where it really comes from.", show=None),
                     dict(say="The Bureau of Labor Statistics publishes its release calendar in advance, usually "
                              "in the fall for the next year. Its main reports, like CPI and the jobs report, are "
                              "set for 8:30 AM Eastern.", show="BLS calendar: CPI, jobs, 8:30 AM ET"),
                     dict(say="The Federal Reserve publishes its FOMC meeting calendar on its own website.",
                          show="Fed website: FOMC meeting calendar"),
                     dict(say="Economic calendar websites and trading platforms collect all of these in one "
                              "place. They're handy, but double-check big events against the official source.",
                          show="Calendar sites: handy, but double-check"),
                     dict(say="Dates can change. The BLS has had to reschedule releases before, for example "
                              "after government funding lapses in 2025 and 2026.",
                          show="Dates can change: re-check every week"),
                     dict(say="And notice the timing. 8:30 AM is an hour before the 9:30 stock open, but stock "
                              "index futures are already trading. They often take the first hit.",
                          show="8:30 AM: futures react before stocks open"),
                 ]),
            dict(id="chart", chapter="A release on the chart", kind="pattern", heading="A release on the chart",
                 path=_NEWS_PATH, noise=0.01, marks=_NEWS_MARKS,
                 segs=[
                     dict(upto=15, phase=1, label="AN EXAMPLE RELEASE",
                          say="Here's an illustrative example, made-up prices, on one minute candles. Before the "
                              "release, price moves in a narrow, quiet range. Many traders are waiting."),
                     dict(upto=15, phase=2, label="AN EXAMPLE RELEASE",
                          say="At 8:30, the number comes out."),
                     dict(upto=16, phase=3, label="AN EXAMPLE RELEASE",
                          say="The first candle shoots up. In one minute it covers several times the range of "
                              "the whole quiet period."),
                     dict(upto=18, phase=4, label="AN EXAMPLE RELEASE",
                          say="Then it reverses hard and falls below where it started. Traders who bought the "
                              "spike, and traders who were short before it, both got hurt."),
                     dict(upto=36, phase=4, label="AN EXAMPLE RELEASE",
                          say="After a while the swings get smaller. Not every release looks like this. Some "
                              "barely move the market. But you can't know which kind it will be in advance."),
                 ]),
            dict(id="liquidity", chapter="Liquidity and spreads", kind="cards", heading="Liquidity and spreads",
                 segs=[
                     dict(say="Why are the moves so sharp? It's mostly about the orders waiting near the price.",
                          show=None),
                     dict(say="Just before a big release, many traders cancel their resting orders, because they "
                              "don't want to be filled on a surprise.", show="Before: many traders pull orders"),
                     dict(say="So fewer orders sit near the price. That's called thin liquidity. The order book "
                              "has holes in it.", show="Fewer orders = THIN LIQUIDITY"),
                     dict(say="The spread, the gap between the best bid and the best ask, can widen for a few "
                              "seconds or longer.", show="Spreads can widen"),
                     dict(say="When the news hits, market orders sweep through those holes, and price can skip "
                              "several levels at once.", show="Price can skip levels"),
                     dict(say="This is when slippage happens: your order fills at a worse price than the one you "
                              "asked for.", show="SLIPPAGE: a worse fill than planned"),
                     dict(say="Usually, after a few minutes, orders come back, spreads narrow and the candles "
                              "shrink. But how long that takes is different every time.",
                          show="Liquidity usually returns, at its own pace"),
                 ]),
            dict(id="slip", chapter="Slippage in numbers", kind="flow", fixed=True, heading="Slippage in numbers",
                 nodes=[("Long 1 MNQ", "At 15,000"), ("Stop", "14,980: $40 risk"), ("Release", "Price jumps down"),
                        ("Stop fills", "At 14,950"), ("Result", "-50 points = -$100")],
                 segs=[
                     dict(upto=0, say="Let's use example numbers, not a real trade. A trader is long one Micro "
                                      "E-mini Nasdaq-100 at 15,000, a few minutes before a release. Each point is "
                                      "worth 2 dollars."),
                     dict(upto=1, say="The stop is at 14,980, 20 points below. 20 times 2 dollars is a planned "
                                      "risk of 40 dollars."),
                     dict(upto=2, say="The number comes out, and price drops straight through 14,980 with almost "
                                      "no trades in between."),
                     dict(upto=3, say="The stop triggers and becomes a market order. The first available price is "
                                      "14,950."),
                     dict(upto=4, say="The loss is 50 points. 50 times 2 dollars is 100 dollars, not 40. The extra "
                                      "30 points, 60 dollars, is slippage."),
                     dict(upto=4, note="A stop limits your risk in normal markets. In a fast market it can slip.",
                          say="With the full-size E-mini, at 20 dollars a point, the same slip would cost ten "
                              "times as much. This is why news sizing matters."),
                 ]),
            dict(id="choices", chapter="Three ways to handle it", kind="compare",
                 heading="Three ways to handle a release",
                 cols=["", "Stand aside", "Wait, then trade", "Trade the release"],
                 rows=[["What you do", "Flat before, no trades", "Trade after it calms", "Hold through the number"],
                       ["Slippage risk", "None from the release", "Lower, still possible", "Highest"],
                       ["You might miss", "The whole move", "The first burst", "Nothing, but..."],
                       ["Suits", "Beginners, most traders", "Patient, practised traders", "Very experienced only"]],
                 segs=[
                     dict(rows=0, say="So what can you do? Traders usually pick one of three approaches."),
                     dict(rows=1, say="One, stand aside. Be flat before the release and take no new trades until "
                                      "it's over. Two, wait, then trade once things calm down. Three, hold a "
                                      "position through the number itself."),
                     dict(rows=2, say="Standing aside removes the release's slippage risk completely. Waiting "
                                      "lowers it. Holding through it carries the most."),
                     dict(rows=3, say="The cost is missed moves. Standing aside can miss the whole move. Waiting "
                                      "misses the first burst."),
                     dict(rows=4, say="For beginners, standing aside is usually the sensible choice. Many "
                                      "professional traders do the same. Missing a move costs you nothing."),
                 ]),
            dict(id="predict", chapter="Don't predict the number", kind="cards",
                 heading="Don't predict the number", segs=[
                     dict(say="One more honest point. This lesson will never tell you what a number will be, or "
                              "which way the market will move.", show=None),
                     dict(say="Even if you guessed the number right, you could still get the reaction wrong. A "
                              "good-looking number can send the market down, and a bad one can send it up.",
                          show="Right number, wrong reaction: it happens"),
                     dict(say="The first move often reverses, as you saw on the chart.",
                          show="The first move often reverses"),
                     dict(say="Revisions to earlier months, details inside the report and comments afterwards "
                              "can all change the picture minutes later.", show="Details and revisions matter too"),
                     dict(say="So treat releases as risk events to plan around, not as bets to win.",
                          show="Releases are risk events, not bets"),
                 ]),
            dict(id="rules", chapter="Your news rules", kind="cards", fixed=True, heading="Your news rules",
                 segs=[
                     dict(say="Write your news rules down before you need them. Here's an example set, with "
                              "example numbers. Adjust them to your own plan.", show=None),
                     dict(say="Check the calendar for the week on Sunday, and again each morning.",
                          show="1. Check the calendar: weekly and daily"),
                     dict(say="Be flat, for example, 5 minutes before a big release, and take no new trade "
                              "until, say, 15 minutes after.", show="2. Example: flat 5 min before, wait 15 after"),
                     dict(say="Don't simply widen your stop to survive the news. A wider stop with the same size "
                              "means a bigger loss. If the stop must be wider, the size must be smaller.",
                          show="3. Never widen a stop without cutting size"),
                     dict(say="Remember that releases can land outside your session. 8:30 AM data can move an "
                              "overnight position before you're even at your desk.",
                          show="4. 8:30 AM data hits overnight positions"),
                     dict(say="And on the biggest days, like CPI, jobs or FOMC days, it's fine to take the whole "
                              "day off.", show="5. Big days: a day off is a valid plan"),
                     dict(say="Finally, review. After each big release day, note what happened, whether you kept "
                              "your rules, and what you'd change. Over time your rules get better.",
                          show="6. Review: did you keep your rules?"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often around releases.", show=None),
                dict(say="One: not knowing there was a release at all, and being surprised by a giant candle.",
                     show="1. Not checking the calendar"),
                dict(say="Two: placing a tight stop right before the number and expecting it to fill exactly.",
                     show="2. Expecting tight stops to fill exactly"),
                dict(say="Three: chasing the first spike, then getting caught in the reversal.",
                     show="3. Chasing the first spike"),
                dict(say="Four: trading bigger on news days to catch the big move.",
                     show="4. Trading bigger on news days"),
                dict(say="And five: using a calendar's time without checking the time zone. Many sites show "
                         "your local time, others show Eastern.", show="5. Mixing up time zones"),
            ]),
            dict(id="routine", chapter="A weekly calendar check", kind="flow", heading="A weekly calendar check",
                 nodes=[("Open", "Official calendars"), ("List", "This week's big ones"), ("Convert", "To your time"),
                        ("Set rules", "Flat, wait, size"), ("Re-check", "Every morning")],
                 segs=[
                     dict(upto=0, say="Here's a routine to practise every week. First, open the official "
                                      "calendars, or a calendar site you've checked against them."),
                     dict(upto=1, say="Second, list the big releases for the week: inflation, jobs, the Fed, and "
                                      "anything your market is known to react to."),
                     dict(upto=2, say="Third, convert every time to your own local time, and write it down."),
                     dict(upto=3, say="Fourth, apply your rules: when you'll be flat, how long you'll wait, and "
                                      "whether you'll trade that day at all."),
                     dict(upto=4, say="And fifth, check again every morning. Dates and times can change."),
                     dict(upto=4, note="Five minutes of checking can save a very bad day.",
                          say="It takes five minutes, and it removes one of the most common surprises in futures "
                              "trading."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Many big BLS reports, like CPI, are usually released at...",
                          options=["8:30 AM ET", "12:00 PM ET", "6:00 PM ET"], answer=0, tag="RELEASE TIME?"),
                     dict(text="Your stop fills at a worse price than planned in a fast move. That's...",
                          options=["Slippage", "Settlement", "A tick"], answer=0,
                          pattern=dict(path=_NEWS_PATH, noise=0.01, upto=15, phase=1, reveal_upto=18,
                                       reveal_phase=4, marks=_NEWS_MARKS)),
                     dict(text="Long 1 MNQ ($2 a point). Planned stop 20 points, filled 50 points away. Loss?",
                          options=["$40", "$100", "$1,000"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Many big reports from the Bureau of Labor Statistics, like "
                             "CPI, are usually released at what time? A, 8:30 in the morning, Eastern Time. B, noon. "
                             "Or C, 6 in the evening.",
                          "The answer is A, 8:30 AM Eastern Time.",
                          "That's an hour before the stock market opens, while stock index futures are already "
                          "trading. Always check the official calendar for the date.") +
                       _q(1, "Question two. In a fast move after a release, your stop fills at a worse price than "
                             "you planned. What is that called? A, slippage. B, settlement. Or C, a tick.",
                          "The answer is A, slippage.",
                          "When liquidity is thin, a stop becomes a market order and fills at the next available "
                          "price, which can be far away.") +
                       _q(2, "Question three. These are example numbers. You're long one Micro E-mini Nasdaq-100, "
                             "at 2 dollars a point. Your stop was 20 points away, but it filled 50 points away. "
                             "What's the loss, before costs? A, 40 dollars. B, 100 dollars. Or C, 1,000 dollars.",
                          "The answer is B, 100 dollars.",
                          "50 points times 2 dollars is 100 dollars. The plan was 40 dollars, so 60 dollars was "
                          "slippage.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Economic releases are official reports at set times. Markets react to the surprise "
                         "against the forecast.", show="Set times. Markets react to surprises."),
                dict(say="CPI and the jobs report are usually at 8:30 AM Eastern. FOMC statements have usually "
                         "come at 2 PM, with a press conference at 2:30.", show="CPI, jobs 8:30 AM. FOMC 2:00 PM ET."),
                dict(say="Get the dates from official calendars, like the BLS and the Federal Reserve, and "
                         "re-check them.", show="Official calendars. Re-check often."),
                dict(say="Around releases, liquidity thins, spreads widen, and stops can slip.",
                     show="Thin liquidity, wide spreads, slippage"),
                dict(say="Many traders stand aside. Plan around releases. Never bet on the number.",
                     show="Stand aside or plan. Never predict."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next futures lesson, we'll look at the opening range and the initial balance, "
                         "and what's different about them in futures.",
                     show="Next: Opening Range and Initial Balance"),
                dict(say="Every lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in lesson nine.", show="See you in lesson 9"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-49  (topics 291, 292)
    "a49_opening_range_initial_balance": dict(
        code="A-49", track="A", topics=[291, 292], playlist=FUTURES,
        title="Opening Range and Initial Balance",
        titles=["Opening Range and Initial Balance in Futures: RTH Open, Overnight High and Low",
                "Futures Opening Range Explained: Which Open, Overnight Levels and Ranges in Dollars",
                "Initial Balance for Futures Traders: What Changes When the Market Trades All Night"],
        thumb=("OPENING", "RANGE", "IN FUTURES"), thumb_tag="FUTURES LESSON 9",
        thumb_setup="orb", panel_tag="FUTURES\nlesson 9",
        level="Futures Trading - lesson 9", seo_setup="orb",
        extra_tags=["futures opening range", "initial balance futures", "overnight high and low",
                    "rth open futures", "es opening range", "globex overnight range", "opening range breakout",
                    "futures for beginners"],
        hashtags=["#futures", "#openingrange", "#daytrading", "#futurestrading"],
        summary=("Lesson 9 of the Futures Trading course of the ShinobiMaster Trading Academy. Futures trade "
                 "through the night, so which open do you measure from? Learn the difference between the Globex "
                 "open and the 9:30 AM Eastern RTH open for stock index futures, how the overnight high and low "
                 "fit in, how to turn an opening range into ticks and dollars per contract with example numbers, "
                 "the initial balance in futures, and why metals and energy need their own reference times. "
                 "Hours were checked at the time of recording. Futures carry high risk. Not financial advice."),
        objectives=["Why futures have more than one 'open'",
                    "Globex open vs the RTH open for stock index futures",
                    "The overnight high and low, and how they meet the opening range",
                    "An opening range in points, ticks and dollars",
                    "The initial balance in futures, and metals and energy",
                    "Platform settings, a failed breakout, mistakes, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("CME Group - Trading hours", "https://www.cmegroup.com/trading-hours"),
                 ("CME Group - Micro E-mini S&P 500 contract specs",
                  "https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500.contractSpecs.html"),
                 ("Schwab - E-mini S&P 500 futures", "https://schwab.com/futures/sp-500-emini"),
                 ("CME Group - Micro E-mini Nasdaq-100 contract specs",
                  "https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100.contractSpecs.html")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="WHICH OPEN DO YOU USE?", path=_ON_PATH,
                 noise=0.012, marks=[],
                 segs=[
                     dict(upto=16, phase=1,
                          say="Stock traders have one simple open: 9:30 in the morning. But by then, stock index "
                              "futures have already been trading for hours."),
                     dict(upto=22, phase=1,
                          say="So when a futures trader talks about the opening range, the first question is: "
                              "which open?"),
                     dict(upto=34, phase=1,
                          say="In this lesson you'll learn how futures traders answer that, how the overnight "
                              "high and low fit in, and how to measure a range in ticks and dollars."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why futures have more than one open, and which one most index futures traders "
                         "use for the opening range.", show="Which open?"),
                dict(say="Then the overnight high and low, and how they meet the opening range.",
                     show="The overnight high and low"),
                dict(say="Next, an opening range in points, ticks and dollars, with example numbers.",
                     show="A range in points, ticks and dollars"),
                dict(say="Then the initial balance in futures, and what changes for metals and energy.",
                     show="Initial balance, metals and energy"),
                dict(say="And finally, platform settings, a failed breakout, common mistakes, and a quiz.",
                     show="Settings, a failure, mistakes, and a quiz"),
            ]),
            dict(id="whichopen", chapter="Which open?", kind="cards", fixed=True, heading="Which open?", segs=[
                dict(say="In the opening range lesson of the price action course, the open was simple. For "
                         "futures it isn't.", show=None),
                dict(say="Stock index futures on CME Globex start each trading day at 6 PM Eastern Time, the "
                         "evening before. That's the session open.", show="Globex session open: 6:00 PM ET"),
                dict(say="But the biggest wave of orders usually arrives at 9:30 in the morning, when the US "
                         "stock market opens.", show="Biggest wave: the 9:30 AM ET stock open"),
                dict(say="So for stock index futures like the E-mini S&P 500 and Nasdaq-100, many traders "
                         "measure the opening range and initial balance from 9:30 Eastern Time.",
                     show="Index futures: OR and IB from 9:30 AM ET"),
                dict(say="The hours before that still matter. They give you the overnight high and low, which "
                         "we'll look at next.", show="The night before gives you more levels"),
            ]),
            dict(id="opens", chapter="Globex open vs RTH open", kind="compare", fixed=True,
                 heading="Globex open vs RTH open",
                 cols=["", "Globex open", "RTH open (index futures)"],
                 rows=[["Time", "6:00 PM ET, the evening before", "9:30 AM ET"],
                       ["Activity", "Often thin at first", "Usually a big jump in volume"],
                       ["Linked to", "The new futures trading day", "The US stock market open"],
                       ["Many traders use it for", "Overnight high and low", "Opening range, initial balance"]],
                 segs=[
                     dict(rows=0, say="Here are the two opens side by side. Times are Eastern Time, at the time of "
                                      "recording."),
                     dict(rows=1, say="The Globex open is at 6 PM, the evening before. The RTH open, for stock "
                                      "index futures, is 9:30 in the morning."),
                     dict(rows=2, say="The Globex open is often thin at first. The RTH open usually brings a big "
                                      "jump in volume."),
                     dict(rows=3, say="The Globex open starts the futures trading day. The RTH open is tied to the "
                                      "stock market, where the index's own shares trade."),
                     dict(rows=4, say="So many traders use the night for overnight levels, and the RTH open for "
                                      "the opening range and initial balance. Whatever you choose, use it every "
                                      "day."),
                 ]),
            dict(id="onhl", chapter="Overnight high and low", kind="cards", heading="Overnight high and low",
                 segs=[
                     dict(say="Now the levels the night leaves behind.", show=None),
                     dict(say="The overnight high is the highest price traded between the Globex open and the "
                              "RTH open. The overnight low is the lowest.", show="ON HIGH / ON LOW: the night's extremes"),
                     dict(say="Traders often shorten them to O N H and O N L. Many mark them before the open, "
                              "next to yesterday's high and low.", show="Short names: ONH and ONL"),
                     dict(say="They're shared levels. Many traders can see them, so orders and stops often "
                              "gather just beyond them.", show="Shared levels: stops gather beyond them"),
                     dict(say="Because they come from thinner hours, some traders give them less weight than "
                              "levels made in the busy daytime. That's a judgement call, not a rule.",
                          show="Made in thin hours: weigh them carefully"),
                 ]),
            dict(id="onchart", chapter="The night meets the open", kind="pattern",
                 heading="The night meets the open", path=_ON_PATH, noise=0.012,
                 marks=_ON_LINES + [
                     dict(kind="seg", x0=15.5, y0=0.30, x1=15.5, y1=0.84, color="accent", dashed=True, phase=2),
                     dict(kind="text", x=21, y=0.88, text="RTH OPEN 9:30 ET", color="accent", phase=2),
                     dict(kind="zone", y0=0.49, y1=0.58, x0=15.5, x1=19.5, color="level", phase=3),
                     dict(kind="text", x=17.5, y=0.455, text="OPENING RANGE", color="level", size=18, phase=3),
                     dict(kind="arrow", at=22, where="high", text="STALLS", dx=-4, dy=0.10, color="accent",
                          phase=4),
                     dict(kind="arrow", at=27, where="high", text="ABOVE BOTH", dx=3, dy=0.12, color="up",
                          phase=5)],
                 segs=[
                     dict(upto=16, phase=1, label="AN EXAMPLE MORNING",
                          say="Here's an illustrative example, made-up prices. The overnight part is drawn "
                              "shorter so it fits. The night made a high and a low, marked here."),
                     dict(upto=16, phase=2, label="AN EXAMPLE MORNING",
                          say="At 9:30 Eastern Time, the regular session opens inside the overnight range."),
                     dict(upto=20, phase=3, label="AN EXAMPLE MORNING",
                          say="The first few candles of the session form the opening range, the box."),
                     dict(upto=24, phase=4, label="AN EXAMPLE MORNING",
                          say="Price breaks above the opening range, but the overnight high sits just above it. "
                              "Price stalls under that level and pulls back. This is the futures-specific trap: "
                              "a nearby level can cap the breakout."),
                     dict(upto=34, phase=5, label="AN EXAMPLE MORNING",
                          say="Here, the pullback holds and price later climbs above both levels. It could just "
                              "as well have failed. Knowing where the overnight levels are helps you plan "
                              "either way."),
                 ]),
            dict(id="where", chapter="Where RTH opens", kind="cards", heading="Where the RTH open lands", segs=[
                dict(say="Where the 9:30 open lands, compared with the night, gives useful context.", show=None),
                dict(say="If it opens inside the overnight range, the overnight high and low are nearby "
                         "levels that a breakout may have to get through.", show="Inside the overnight range: levels nearby"),
                dict(say="If it opens above the overnight high or below the overnight low, the market has "
                         "already moved before the stock open. Some traders watch whether that move holds.",
                     show="Outside it: a move already under way"),
                dict(say="Compare it with yesterday's range too. Opening far outside yesterday's range is a "
                         "kind of gap, even though futures traded all night.", show="Compare with yesterday's range too"),
                dict(say="None of these predicts the day. They're context that helps you decide which levels "
                         "matter and how much room a trade has.", show="Context, not a prediction"),
            ]),
            dict(id="worked", chapter="A range in points", kind="pattern", fixed=True, noise=0.012,
                 path=_OR_PATH,
                 panel=["Range 5,004-5,012", "Close above 5,012", "Buy 5,012 retest", "Stop 5,008: 4 pts",
                        "Target 5,020 (2R)"],
                 marks=[dict(_OR_ZONE, phase=1),
                        dict(kind="hline", y=0.60, x0=2.5, label="OR HIGH 5,012", dashed=True, phase=1, until=3),
                        dict(kind="arrow", at=13, where="high", text="CLOSE ABOVE", dx=-5, dy=0.12, color="up",
                             phase=2, until=3),
                        dict(kind="hline", y=0.60, x0=13, label="BUY 5,012", color="entry", phase=3),
                        dict(kind="hline", y=0.55, x0=13, label="STOP 5,008", color="stop", phase=4),
                        dict(kind="hline", y=0.70, x0=13, label="TARGET 5,020", color="target", dashed=True,
                             phase=5)],
                 segs=[
                     dict(upto=3, phase=1, step=0,
                          say="Now example numbers on a Micro E-mini S&P 500, 5 minute candles, made-up prices. "
                              "The first 15 minutes after 9:30 make a high of 5,012 and a low of 5,004. That's an "
                              "8 point range."),
                     dict(upto=14, phase=2, step=1,
                          say="Later, a candle closes above 5,012."),
                     dict(upto=16, phase=3, step=2,
                          say="Price comes back to the old high, and a buy order at 5,012 fills on the retest."),
                     dict(upto=16, phase=4, step=3,
                          say="The stop goes at the middle of the range, 5,008. That's 4 points, or 16 ticks of a "
                              "quarter point. At 5 dollars a point, the risk is 20 dollars per Micro contract."),
                     dict(upto=16, phase=5, step=4,
                          say="A 2 R target is 8 points above the entry, at 5,020. That's 40 dollars per Micro "
                              "contract, before costs."),
                     dict(upto=23, phase=5, step=4,
                          say="With the full-size E-mini, at 50 dollars a point, the same 4 point stop would risk "
                              "200 dollars per contract. Same chart, ten times the money."),
                 ]),
            dict(id="dollars", chapter="Ranges in dollars", kind="compare", fixed=True,
                 heading="An 8-point range in dollars",
                 cols=["", "Value per point", "8 points per contract"],
                 rows=[["MES (Micro S&P 500)", "$5", "$40"], ["ES (E-mini S&P 500)", "$50", "$400"],
                       ["MNQ (Micro Nasdaq-100)", "$2", "$16"], ["NQ (E-mini Nasdaq-100)", "$20", "$160"]],
                 segs=[
                     dict(rows=0, say="Points only mean something once you turn them into dollars. Here's the same "
                                      "8 point range on four contracts, using CME's contract sizes. Check CME's "
                                      "contract pages for current specs."),
                     dict(rows=1, say="On the Micro E-mini S&P 500, at 5 dollars a point, 8 points is 40 dollars "
                                      "per contract."),
                     dict(rows=2, say="On the E-mini S&P 500, at 50 dollars a point, it's 400 dollars."),
                     dict(rows=3, say="On the Micro E-mini Nasdaq-100, at 2 dollars a point, it's 16 dollars."),
                     dict(rows=4, say="And on the E-mini Nasdaq-100, at 20 dollars a point, it's 160 dollars. But "
                                      "each index moves a different number of points on a normal day, so always "
                                      "compare ranges in dollars, never in points alone."),
                 ]),
            dict(id="ib", chapter="Initial balance in futures", kind="cards", fixed=True,
                 heading="The initial balance in futures", segs=[
                     dict(say="Now the initial balance, the bigger box.", show=None),
                     dict(say="For stock index futures, many traders measure it as the first hour of the regular "
                              "session, 9:30 to 10:30 in the morning, Eastern Time.",
                          show="Index futures: often 9:30 - 10:30 AM ET"),
                     dict(say="In futures it sits inside a bigger picture. The initial balance may stay inside the "
                              "overnight range, or it may break out of it.",
                          show="Inside or outside the overnight range?"),
                     dict(say="A first hour that already breaks the overnight high or low shows the daytime "
                              "market pushing beyond where the night went. Some traders treat that as a sign of "
                              "strength. It's a tendency, not a rule.",
                          show="IB beyond the night: often read as strength"),
                     dict(say="And measure it in dollars too. A wide first hour means a wide stop, and fewer "
                              "contracts for the same risk.", show="Wide IB = wide stop = fewer contracts"),
                 ]),
            dict(id="metals", chapter="Metals and energy", kind="cards", heading="Metals and energy", segs=[
                dict(say="What about gold, silver or crude oil futures? They're different.", show=None),
                dict(say="They also trade nearly around the clock on Globex. But there's no stock market open "
                         "built into them.", show="Also nearly 24 hours, but no stock open"),
                dict(say="Their busy hours depend on their own market: when the big physical traders, "
                         "producers and banks are active, and when their own reports come out.",
                     show="Busy hours follow their own market"),
                dict(say="So traders choose their own reference time for an opening range. Some use the US "
                         "morning, some use a time linked to the product's busiest hours. There's no single "
                         "standard.", show="No single standard: pick a reference time"),
                dict(say="Whatever you choose, write it down, check the product's hours on CME, and use the "
                         "same time every day so your levels mean the same thing.",
                     show="Write it down. Use it every day."),
            ]),
            dict(id="settings", chapter="Platform settings", kind="cards", fixed=True,
                 heading="Check your platform settings", segs=[
                     dict(say="Your charting platform quietly decides a lot of this for you. Check three settings.",
                          show=None),
                     dict(say="One, the session template. Is your chart showing the full Globex day, or only "
                              "regular hours? That changes every high, low and indicator on it.",
                          show="1. Session: full Globex day or RTH only?"),
                     dict(say="Two, the time zone. CME often lists times in Central Time, one hour behind "
                              "Eastern. Your platform might show either, or your local time.",
                          show="2. Time zone: CT, ET or local?"),
                     dict(say="Three, the candle start times. A 15 minute opening range only works if a candle "
                              "starts exactly at 9:30.", show="3. Do candles start exactly at 9:30?"),
                     dict(say="After every daylight saving change, check these again, especially if you trade "
                              "from outside the US.", show="Re-check after clock changes"),
                 ]),
            dict(id="failed", chapter="When it fails", kind="chart", setup="orb", dir="bull", fail=True,
                 panel=["Opening range", "Breakout", "Retest", "Entry", "Stop + 2R target"], segs=[
                     dict(phase=1, say="Opening range breakouts fail in futures too. Here's an honest, illustrative "
                                       "example."),
                     dict(phase=2, say="Price breaks above the range with a strong close."),
                     dict(phase=3, say="It retests the edge."),
                     dict(phase=4, say="The entry triggers."),
                     dict(phase=5, say="The stop and the target are planned in points, and turned into dollars "
                                       "before the trade."),
                     dict(phase=6, say="But price falls back into the range and hits the stop. A small, planned "
                                       "loss."),
                     dict(phase=6, say="In futures, a common reason is a nearby overnight high or low that "
                                       "attracts sellers. Mark those levels first, so you know how much room a "
                                       "breakout really has."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes futures beginners make most often with these ranges.", show=None),
                dict(say="One: measuring the range from the wrong open, because the chart shows the full Globex "
                         "day.", show="1. Measuring from the wrong open"),
                dict(say="Two: ignoring the overnight high and low sitting just beyond the range.",
                     show="2. Ignoring the overnight levels"),
                dict(say="Three: thinking in points instead of dollars, and taking an E-mini when the stop only "
                         "fits a Micro.", show="3. Points, not dollars"),
                dict(say="Four: using a stock-market open for a product that doesn't follow it, like crude oil.",
                     show="4. One open time for every market"),
                dict(say="And five: forgetting that big economic releases can land before or during the range, "
                         "as you saw in the last lesson.", show="5. Forgetting the news calendar"),
            ]),
            dict(id="routine", chapter="A pre-open routine", kind="flow", fixed=True, heading="A pre-open routine",
                 nodes=[("Check", "Session settings"), ("Mark", "ONH and ONL"), ("Note", "Where 9:30 opens"),
                        ("Measure", "Range in dollars"), ("Decide", "Size, or skip")],
                 segs=[
                     dict(upto=0, say="Here's a routine to practise before each session. First, check your chart: "
                                      "the right session template, the right time zone, and candles that start at "
                                      "9:30."),
                     dict(upto=1, say="Second, mark the overnight high and low, next to yesterday's high and low."),
                     dict(upto=2, say="Third, at 9:30, note where the open lands: inside the overnight range, "
                                      "above it, or below it."),
                     dict(upto=3, say="Fourth, when your opening range window ends, measure it in points, then in "
                                      "dollars per contract for the contract you trade."),
                     dict(upto=4, say="And fifth, decide. Does a stop at the middle or the other side of the range "
                                      "fit your risk? If it only fits a Micro, trade a Micro. If it fits nothing, "
                                      "skip the trade."),
                     dict(upto=4, note="Practise this on 20 past sessions before trading it live.",
                          say="Practise this on twenty past sessions, then in a demo account, before you ever use "
                              "real money."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="For stock index futures, many traders measure the opening range from...",
                          options=["6:00 PM ET", "9:30 AM ET", "Midnight"], answer=1, tag="WHICH OPEN?"),
                     dict(text="The highest price between the Globex open and the RTH open is the...",
                          options=["Overnight high", "Settlement price", "Initial balance"], answer=0,
                          pattern=dict(path=_ON_PATH, noise=0.012, upto=16, phase=0, reveal_upto=16,
                                       reveal_phase=1, marks=_ON_LINES)),
                     dict(text="MES is $5 a point. Your stop is 4 points. Risk per contract?",
                          options=["$4", "$20", "$200"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. For stock index futures, many traders measure the opening "
                             "range from what time? A, 6 PM Eastern, the Globex open. B, 9:30 AM Eastern, the RTH "
                             "open. Or C, midnight.",
                          "The answer is B, 9:30 AM Eastern Time.",
                          "That's when the US stock market opens and volume usually jumps. Some traders use other "
                          "times. Be consistent.") +
                       _q(1, "Question two. The highest price traded between the Globex open and the RTH open is "
                             "called what? A, the overnight high. B, the settlement price. Or C, the initial "
                             "balance.",
                          "The answer is A, the overnight high.",
                          "The overnight high and low are levels many futures traders mark before the open.") +
                       _q(2, "Question three. These are example numbers. The Micro E-mini S&P 500 is 5 dollars a "
                             "point, and your stop is 4 points away. What's the risk per contract, before costs? "
                             "A, 4 dollars. B, 20 dollars. Or C, 200 dollars.",
                          "The answer is B, 20 dollars.",
                          "4 points times 5 dollars is 20 dollars. On the full-size E-mini, at 50 dollars a point, "
                          "it would be 200.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Futures have a Globex open at 6 PM Eastern and, for index futures, an RTH open at 9:30 "
                         "AM.", show="Globex open 6 PM, RTH open 9:30 AM ET"),
                dict(say="Many index futures traders build the opening range and initial balance from 9:30.",
                     show="OR and IB: often from 9:30 AM ET"),
                dict(say="The overnight high and low are nearby levels that can cap or confirm a breakout.",
                     show="Mark the overnight high and low"),
                dict(say="Turn every range into ticks and dollars per contract before you trade.",
                     show="Points into dollars, every time"),
                dict(say="Metals and energy need their own reference times. Check your platform's session "
                         "settings.", show="Other markets: own times. Check settings."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next futures lesson, we'll look at previous day and week highs and lows, and "
                         "which version of yesterday a futures trader should use.",
                     show="Next: Previous Day and Week Highs and Lows"),
                dict(say="Every lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in lesson ten.", show="See you in lesson 10"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-50  (topics 293, 294)
    "a50_previous_day_week_highs": dict(
        code="A-50", track="A", topics=[293, 294], playlist=FUTURES,
        title="Previous Day and Week Highs and Lows",
        titles=["Previous Day and Week Highs and Lows in Futures: RTH vs Full Session Levels",
                "Which Yesterday? Marking Previous Day High and Low on Futures Charts",
                "Previous Week High and Low for Futures Traders, With Example Numbers"],
        thumb=("YESTERDAY'S", "LEVELS", "IN FUTURES"), thumb_tag="FUTURES LESSON 10",
        thumb_setup="sr_flip", panel_tag="FUTURES\nlesson 10",
        level="Futures Trading - lesson 10", seo_setup="breakout_retest",
        extra_tags=["previous day high futures", "previous week high", "rth high low", "globex high low",
                    "futures key levels", "pdh pdl futures", "weekly high and low", "futures for beginners"],
        hashtags=["#futures", "#keylevels", "#daytrading", "#futurestrading"],
        summary=("Lesson 10 of the Futures Trading course of the ShinobiMaster Trading Academy. Futures trade "
                 "nearly around the clock, so 'yesterday's high' has more than one meaning. Learn the difference "
                 "between regular-hours and full-session highs and lows, how the settlement price fits in, how "
                 "the futures week defines the previous week's high and low, and how to turn a level trade into "
                 "points and dollars with example numbers. Hours were checked at the time of recording. Futures "
                 "carry high risk. Not financial advice."),
        objectives=["Why 'yesterday' has more than one meaning in futures",
                    "RTH high and low vs full-session high and low",
                    "Settlement as a reference level",
                    "The previous week's high and low in futures",
                    "A worked example in points and dollars",
                    "Crowded levels, stale breaks, a level map, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("CME Group - Trading hours", "https://www.cmegroup.com/trading-hours"),
                 ("CME Group - About settlements", "https://www.cmegroup.com/trading/about-settlements.html"),
                 ("CME Group - Micro E-mini Nasdaq-100 contract specs",
                  "https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100.contractSpecs.html"),
                 ("Schwab - E-mini Nasdaq-100 futures", "https://schwab.com/futures/nasdaq-100-emini")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="WHICH HIGH IS YESTERDAY'S HIGH?",
                 path=_TWO_PATH, noise=0.012, marks=_TWO_MARKS,
                 segs=[
                     dict(upto=12, phase=1,
                          say="Yesterday's high sounds like a simple idea. In futures, it isn't. This market "
                              "traded all night before the regular session even started."),
                     dict(upto=36, phase=2,
                          say="So is yesterday's high the top of the whole futures day, here?"),
                     dict(upto=36, phase=3,
                          say="Or the top of the regular session, here? In this lesson you'll learn both, plus "
                              "the previous week's high and low, and how to use them with real risk numbers."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why yesterday has more than one meaning in futures.",
                     show="Which 'yesterday'?"),
                dict(say="Then regular-hours levels versus full-session levels, side by side and on a chart.",
                     show="RTH levels vs full-session levels"),
                dict(say="Next, the settlement price as a reference level, and how charts build a day.",
                     show="Settlement, and how charts build a day"),
                dict(say="Then the previous week's high and low, and a worked example with example numbers.",
                     show="Previous week levels and a worked example"),
                dict(say="And finally, crowded levels, stale breaks, your level map, mistakes, and a quiz.",
                     show="Crowded levels, a level map, and a quiz"),
            ]),
            dict(id="which", chapter="Which yesterday?", kind="cards", fixed=True, heading="Which yesterday?",
                 segs=[
                     dict(say="In the price action course, you learned to mark yesterday's high and low. Futures "
                              "add a twist.", show=None),
                     dict(say="A futures trading day on CME Globex runs from 6 PM Eastern Time, the evening "
                              "before, to 5 PM. So yesterday includes a whole night.",
                          show="A futures day: 6 PM ET to 5 PM ET"),
                     dict(say="That gives two versions of yesterday's levels. The full-session high and low, from "
                              "the whole Globex day.", show="FULL-SESSION high/low: the whole Globex day"),
                     dict(say="And the RTH high and low, from the regular hours only. For stock index futures, "
                              "many traders use about 9:30 AM to 4 PM Eastern.",
                          show="RTH high/low: regular hours only"),
                     dict(say="On many days the two are the same. On others, the night made a high or low that "
                              "the daytime never reached.", show="Often the same. Sometimes very different."),
                     dict(say="One more detail: Sunday evening's trading belongs to Monday's trading day. So on "
                              "Monday, yesterday means Friday's session, which began on Thursday evening.",
                          show="Monday's 'yesterday' = Friday's session"),
                 ]),
            dict(id="compare", chapter="RTH vs full session", kind="compare",
                 heading="RTH vs full-session levels",
                 cols=["", "RTH high and low", "Full-session high and low"],
                 rows=[["Covers", "Regular hours only", "The whole futures trading day"],
                       ["Includes the night?", "No", "Yes"],
                       ["Often used by", "Index futures day traders", "Traders who hold overnight, many others"],
                       ["Watch out for", "Ignoring a big overnight move", "Thin overnight spikes"]],
                 segs=[
                     dict(rows=0, say="Here they are side by side."),
                     dict(rows=1, say="The RTH levels cover only the regular hours. The full-session levels cover "
                                      "the whole futures trading day."),
                     dict(rows=2, say="So the full-session version includes the overnight move. The RTH version "
                                      "leaves it out."),
                     dict(rows=3, say="Many stock index futures day traders use the RTH levels, because that's when "
                                      "most of the volume trades. Traders who hold overnight often prefer the full "
                                      "session."),
                     dict(rows=4, say="Each has a weakness. RTH levels can ignore a big overnight move. Full-session "
                                      "levels can include a thin spike that few people traded. Many traders mark "
                                      "both, and label them clearly."),
                 ]),
            dict(id="twohighs", chapter="Two highs, one day", kind="pattern", heading="Two highs, one day",
                 path=_TWO_PATH, noise=0.012, marks=_TWO_MARKS,
                 segs=[
                     dict(upto=12, phase=1, label="AN EXAMPLE FUTURES DAY",
                          say="Here's an illustrative example, made-up prices. Overnight, news pushes price up in a "
                              "quick spike, then it falls back before the regular session opens."),
                     dict(upto=36, phase=1, label="AN EXAMPLE FUTURES DAY",
                          say="During the regular hours, price rallies, then falls to the low of the day, and "
                              "bounces."),
                     dict(upto=36, phase=2, label="AN EXAMPLE FUTURES DAY",
                          say="The full-session high is the top of that overnight spike."),
                     dict(upto=36, phase=3, label="AN EXAMPLE FUTURES DAY",
                          say="The RTH high is much lower: the top of the daytime rally. Tomorrow, a trader using "
                              "only one of these lines could be surprised by the other. That's why many traders "
                              "mark both."),
                 ]),
            dict(id="settle", chapter="Settlement as a level", kind="cards", heading="Settlement as a level",
                 segs=[
                     dict(say="There's one more 'yesterday' number in futures: the settlement price.", show=None),
                     dict(say="Each day, the exchange sets an official settlement price for every contract. It's "
                              "used to work out daily gains and losses. The next lesson covers it in detail.",
                          show="SETTLEMENT: the official daily price"),
                     dict(say="On CME's settlement reports, a contract's change for the day is measured from the "
                              "previous day's settlement, not from the last trade.",
                          show="Daily change: measured from settlement"),
                     dict(say="So when your platform says a contract is up or down today, it's often compared "
                              "with yesterday's settlement. Check how yours calculates it.",
                          show="Your 'up or down today' often uses it"),
                     dict(say="Some traders mark the previous settlement as a level, next to the high and low. "
                              "It's another reference point, not a magic line.", show="Another reference point"),
                 ]),
            dict(id="platform", chapter="How charts build a day", kind="cards", fixed=True,
                 heading="How your chart builds a day", segs=[
                     dict(say="Your chart decides where its daily high and low come from. Check it.", show=None),
                     dict(say="Many futures charts build a daily candle from the full Globex trading day, starting "
                              "at 6 PM Eastern the evening before.", show="Often: the full Globex day from 6 PM ET"),
                     dict(say="Others let you choose a regular-hours session instead. Then the daily candle only "
                              "covers those hours.", show="Or: a regular-hours session only"),
                     dict(say="If two traders use different settings, they'll see different daily highs and lows "
                              "on the same contract.", show="Different settings, different levels"),
                     dict(say="Check your platform's session settings once, write down what it uses, and make "
                              "sure your intraday chart and daily chart agree.",
                          show="Check once. Write it down. Keep it consistent."),
                 ]),
            dict(id="week", chapter="Previous week levels", kind="cards", fixed=True,
                 heading="The previous week's high and low", segs=[
                     dict(say="Now the bigger version: last week's high and low.", show=None),
                     dict(say="For CME Globex futures, the trading week runs from Sunday 6 PM to Friday 5 PM "
                              "Eastern Time.", show="Futures week: Sun 6 PM - Fri 5 PM ET"),
                     dict(say="The previous week high is the highest price of that whole week. The previous "
                              "week low is the lowest. Traders shorten them to P W H and P W L.",
                          show="PWH and PWL: last week's extremes"),
                     dict(say="They're usually further from the price than yesterday's levels, so they're "
                              "reached less often. When price does reach one, many traders are watching.",
                          show="Further away. Reached less often."),
                     dict(say="Like the daily levels, they can act as support or resistance, or get swept by a "
                              "quick spike. They're shared reference points, not predictions.",
                          show="Support, resistance, or a sweep"),
                     dict(say="Some traders also mark the previous month's high and low the same way. The idea is "
                              "identical, just on a bigger scale and with even fewer touches.",
                          show="Monthly levels: same idea, bigger scale"),
                 ]),
            dict(id="weekchart", chapter="Weekly levels on a chart", kind="pattern",
                 heading="Weekly levels on a chart", path=_WEEK_PATH, noise=0.02,
                 marks=_WEEK_SEP + [
                     dict(kind="zone", y0=0.52, y1=0.70, x0=14.5, x1=19.5, label="LAST WEEK", color="muted",
                          phase=2),
                     dict(kind="hline", y=0.70, x0=14.5, label="PWH", color="level", dashed=True, phase=3),
                     dict(kind="hline", y=0.52, x0=14.5, label="PWL", color="level", dashed=True, phase=3),
                     dict(kind="arrow", at=22, where="high", text="TESTS", dx=-5, dy=0.16, color="accent",
                          phase=4),
                     dict(kind="arrow", at=24, where="high", text="CLOSE ABOVE", dx=-2, dy=0.08, color="up",
                          phase=5)],
                 segs=[
                     dict(upto=20, phase=1, label="AN EXAMPLE: DAILY CANDLES",
                          say="Here's an illustrative example on daily candles, made-up prices. Each section "
                              "between the dashed lines is one trading week."),
                     dict(upto=20, phase=2, label="AN EXAMPLE: DAILY CANDLES",
                          say="This is last week. Its highest and lowest prices form the weekly range."),
                     dict(upto=20, phase=3, label="AN EXAMPLE: DAILY CANDLES",
                          say="Extend those two prices into this week: the previous week high and the previous "
                              "week low."),
                     dict(upto=23, phase=4, label="AN EXAMPLE: DAILY CANDLES",
                          say="This week, price climbs back toward last week's high and stalls just under it."),
                     dict(upto=25, phase=5, label="AN EXAMPLE: DAILY CANDLES",
                          say="Later in the week, a daily candle closes above it. Some swing traders watch for "
                              "exactly this. It could also have failed and fallen back, so the plan comes first."),
                 ]),
            dict(id="dayweek", chapter="Daily vs weekly levels", kind="compare",
                 heading="Daily vs weekly levels",
                 cols=["", "Previous day", "Previous week"],
                 rows=[["Distance from price", "Usually closer", "Usually further away"],
                       ["Reached", "Often, many days", "Less often"],
                       ["Typical users", "Day traders", "Day and swing traders"],
                       ["Stop if traded", "Usually smaller", "Often bigger"],
                       ["A new level", "Every day", "Every week"]],
                 segs=[
                     dict(rows=0, say="How do daily and weekly levels compare? These are tendencies, not rules."),
                     dict(rows=1, say="Yesterday's levels are usually closer to the current price. Last week's are "
                                      "usually further away, because a week covers more movement."),
                     dict(rows=2, say="So yesterday's levels get reached on many days. Weekly levels are reached "
                                      "less often, which is part of why traders pay attention when they are."),
                     dict(rows=3, say="Day traders lean on the daily levels. Swing traders, who hold for days, "
                                      "often watch the weekly ones too. Many day traders keep both on the chart."),
                     dict(rows=4, say="A trade planned around a weekly level often needs a wider stop, because "
                                      "the moves around it tend to be bigger. A wider stop means fewer contracts, "
                                      "or a Micro instead of an E-mini."),
                     dict(rows=5, say="And they refresh at different speeds. Daily levels change every day. Weekly "
                                      "levels stay the same all week, so you can mark them once on Sunday."),
                 ]),
            dict(id="worked", chapter="A worked example", kind="flow", fixed=True, heading="A worked example",
                 nodes=[("Level", "PDH 15,200"), ("Retest", "Buy 15,205"), ("Stop", "15,185: 20 pts"),
                        ("Risk", "MNQ $40, NQ $400"), ("Target", "2R at 15,245")],
                 segs=[
                     dict(upto=0, say="Let's put example numbers on a level trade, on the Micro E-mini Nasdaq-100. "
                                      "These are made-up teaching numbers. Yesterday's RTH high is 15,200, and "
                                      "today a candle closes above it."),
                     dict(upto=1, say="Price pulls back, holds above the level, and the trader buys at 15,205."),
                     dict(upto=2, say="The stop goes back below the level, at 15,185. That's 20 points from the "
                                      "entry."),
                     dict(upto=3, say="At 2 dollars a point, 20 points is a risk of 40 dollars per Micro contract. "
                                      "On the full-size E-mini, at 20 dollars a point, it would be 400 dollars."),
                     dict(upto=4, say="A 2 R target is 40 points above the entry, at 15,245. That's 80 dollars per "
                                      "Micro contract, before costs."),
                     dict(upto=4, note="Mark the level. Size from the stop. Turn points into dollars.",
                          say="Before the trade, the trader also checks the full-session high. If the overnight "
                              "high sat at, say, 15,230, the target might run into it first."),
                 ]),
            dict(id="crowded", chapter="Crowded levels", kind="cards", heading="When levels crowd together",
                 segs=[
                     dict(say="Once you mark everything, your chart can get crowded. Here's how to think about it.",
                          show=None),
                     dict(say="When two levels sit close together, like yesterday's high and last week's high, "
                              "many traders treat that area as more important. That's sometimes called "
                              "confluence.", show="Levels close together: CONFLUENCE"),
                     dict(say="Treat it as a zone, not a single exact price.", show="Treat it as a zone"),
                     dict(say="When levels are scattered everywhere, every trade runs into something. That's a "
                              "sign to trade smaller, or wait.", show="Levels everywhere: smaller, or wait"),
                     dict(say="Keep your map simple. Many traders mark only a few: previous day, overnight, and "
                              "previous week. More lines don't mean better trades.", show="Few lines. Clear labels."),
                 ]),
            dict(id="stale", chapter="When the night broke it", kind="cards", heading="When the night broke it",
                 segs=[
                     dict(say="Here's a futures-specific trap with yesterday's levels.", show=None),
                     dict(say="Sometimes price breaks yesterday's high overnight, while most day traders are "
                              "asleep.", show="The break happened overnight"),
                     dict(say="By the regular open, price may already be well above it. The breakout isn't fresh "
                              "anymore. Chasing it at 9:30 can mean buying late, with a far-away stop.",
                          show="At 9:30 it's no longer fresh"),
                     dict(say="Instead, many traders wait to see whether price comes back to the level and holds, "
                              "or falls back below it.", show="Wait: does the level hold on a retest?"),
                     dict(say="And when the open lands back inside yesterday's range after an overnight break, "
                              "that failed break can matter more than the break itself.",
                          show="Back inside? The break may have failed"),
                 ]),
            dict(id="map", chapter="Your level map", kind="flow", heading="Your level map",
                 nodes=[("Week", "PWH and PWL"), ("Yesterday", "RTH and full"), ("Settle", "Previous settle"),
                        ("Night", "ONH and ONL"), ("Label", "Clear names")],
                 segs=[
                     dict(upto=0, say="Here's a level map to build before each session. Start big: last week's "
                                      "high and low."),
                     dict(upto=1, say="Then yesterday's high and low. Decide whether you use RTH, full session, "
                                      "or both, and label them."),
                     dict(upto=2, say="Then yesterday's settlement, if you use it."),
                     dict(upto=3, say="Then the overnight high and low, from the last lesson."),
                     dict(upto=4, say="And label every line clearly, so you never mistake one level for another "
                                      "in the middle of a fast move."),
                     dict(upto=4, note="Build it before the open. Practise it on 20 past sessions.",
                          say="Build it before the open, every day. Practise on twenty past sessions and note "
                              "how price behaved at each level."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes futures beginners make most often with these levels.", show=None),
                dict(say="One: mixing up RTH and full-session levels, because the chart's settings changed.",
                     show="1. Mixing up RTH and full-session levels"),
                dict(say="Two: chasing a break that already happened overnight.",
                     show="2. Chasing an overnight break at 9:30"),
                dict(say="Three: putting the stop exactly on the level, where a normal retest can reach it.",
                     show="3. A stop right on the level"),
                dict(say="Four: forgetting the weekly levels, then getting stopped by a spike into last week's "
                         "high.", show="4. Forgetting the weekly levels"),
                dict(say="And five: thinking in points, not dollars. Twenty points on a Micro and twenty points "
                         "on an E-mini are very different risks.", show="5. Points, not dollars"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which line includes the overnight spike?",
                          options=["The RTH high", "The full-session high", "Neither"], answer=1,
                          pattern=dict(path=_TWO_PATH, noise=0.012, upto=36, phase=1, reveal_upto=36,
                                       reveal_phase=3, marks=_TWO_MARKS)),
                     dict(text="For CME Globex futures, the trading week runs from...",
                          options=["Mon 9:30 AM - Fri 4 PM ET", "Sun 6 PM - Fri 5 PM ET", "Every day, all day"],
                          answer=1, tag="THE FUTURES WEEK"),
                     dict(text="MNQ ($2 a point): buy 15,205, stop 15,185. Risk per contract?",
                          options=["$20", "$40", "$400"], answer=1, tag="EXAMPLE NUMBERS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. On this futures chart, price spiked overnight. Which line "
                             "includes that spike? A, the RTH high. B, the full-session high. Or C, neither.",
                          "The answer is B, the full-session high.",
                          "The full session covers the whole futures trading day, including the night. The RTH "
                          "high only covers regular hours.") +
                       _q(1, "Question two. For CME Globex futures, the trading week runs from when? A, Monday 9:30 "
                             "AM to Friday 4 PM Eastern. B, Sunday 6 PM to Friday 5 PM Eastern. Or C, every day, "
                             "all day.",
                          "The answer is B, Sunday 6 PM to Friday 5 PM Eastern Time.",
                          "That's the futures week the previous week high and low come from, at the time of "
                          "recording. Holiday weeks differ.") +
                       _q(2, "Question three. These are example numbers. On the Micro E-mini Nasdaq-100, at 2 "
                             "dollars a point, you buy at 15,205 with a stop at 15,185. What's the risk per "
                             "contract, before costs? A, 20 dollars. B, 40 dollars. Or C, 400 dollars.",
                          "The answer is B, 40 dollars.",
                          "The stop is 20 points away. 20 times 2 dollars is 40 dollars. On the full-size E-mini "
                          "it would be 400.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="In futures, yesterday runs from 6 PM to 5 PM Eastern, so it includes a night.",
                     show="A futures day includes the night"),
                dict(say="RTH levels cover regular hours. Full-session levels cover the whole Globex day. Many "
                         "traders mark both.", show="RTH vs full session: label both"),
                dict(say="The previous settlement is another reference. Daily changes are often measured from it.",
                     show="Settlement: another reference"),
                dict(say="The futures week runs from Sunday 6 PM to Friday 5 PM Eastern. Its high and low are "
                         "bigger, slower levels.", show="Weekly levels: bigger and slower"),
                dict(say="Size from the stop, turn points into dollars, and keep your level map simple.",
                     show="Points into dollars. Simple map."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next futures lesson, we'll look at the settlement price in detail, and at "
                         "session VWAP, the volume-weighted average price.",
                     show="Next: Settlement Price and Session VWAP"),
                dict(say="Every lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in lesson eleven.", show="See you in lesson 11"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-51  (topics 295, 296)
    "a51_settlement_price_session_vwap": dict(
        code="A-51", track="A", topics=[295, 296], playlist=FUTURES,
        title="Settlement Price and Session VWAP",
        titles=["Futures Settlement Price and Session VWAP Explained for Beginners",
                "What Is the Daily Settlement Price? Mark-to-Market With Example Numbers",
                "Session VWAP in Futures: RTH vs Full-Session VWAP and How It Resets"],
        thumb=("SETTLEMENT", "& SESSION", "VWAP"), thumb_tag="FUTURES LESSON 11",
        thumb_setup="trendline_bounce", panel_tag="FUTURES\nlesson 11",
        level="Futures Trading - lesson 11", seo_setup=None,
        extra_tags=["futures settlement price", "daily settlement", "mark to market futures", "vwap explained",
                    "session vwap", "rth vwap", "anchored vwap", "volume weighted average price",
                    "futures for beginners"],
        hashtags=["#futures", "#vwap", "#daytrading", "#futurestrading"],
        summary=("Lesson 11 of the Futures Trading course of the ShinobiMaster Trading Academy. Learn what the "
                 "daily settlement price is, how CME sets it from trading in a short window near each product's "
                 "close, how it marks every open position to market each day with example numbers, and how it "
                 "differs from the last price. Then learn session VWAP: how it is calculated, why it resets each "
                 "session, and why the session you anchor it to changes the line. Details were checked at the "
                 "time of recording; check CME's settlement procedures. Futures carry high risk. Not financial "
                 "advice."),
        objectives=["What the daily settlement price is",
                    "How CME sets it, and when, at the time of recording",
                    "Mark-to-market with example numbers",
                    "Settlement vs the last traded price",
                    "What VWAP is, with a worked example",
                    "Session VWAP: resets, anchors, uses, mistakes and a quiz"],
        facts_checked="2026-12-03",
        sources=[("CME Group - Mark-to-market (introduction to futures)",
                  "https://www.cmegroup.com/education/courses/introduction-to-futures/mark-to-market"),
                 ("CME Group - SER 8591: equity index settlement time moved to 3:00 p.m. CT",
                  "https://www.cmegroup.com/notices/ser/2020/09/SER-8591.pdf"),
                 ("CME Group - E-mini S&P 500 daily settlement procedure",
                  "https://www.cmegroup.com/confluence/display/EPICSANDBOX/E-Mini+Standard+and+Poors+500+Futures"),
                 ("CME Group - NYMEX energy futures daily settlement procedure",
                  "https://www.cmegroup.com/trading/energy/files/NYMEX_Energy_Futures_Daily_Settlement_Procedure.pdf"),
                 ("CME Group - About settlements", "https://www.cmegroup.com/trading/about-settlements.html")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="TWO PRICES YOU SHOULD KNOW",
                 path=_VW_PATH, noise=0.012, marks=[dict(m, phase=2) for m in _VW_LINE],
                 segs=[
                     dict(upto=35, phase=1,
                          say="Every futures contract has one official price each day that decides your daily "
                              "profit or loss. Most beginners never look at it."),
                     dict(upto=35, phase=2,
                          say="And many futures traders watch a moving line that shows the average price paid "
                              "today, weighted by volume."),
                     dict(upto=35, phase=2,
                          say="The first is the settlement price. The second is the session VWAP. In this lesson "
                              "you'll learn what both are, how they're calculated, and how traders use them."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what the daily settlement price is, and how the exchange sets it.",
                     show="The settlement price, and how it's set"),
                dict(say="Then mark-to-market: how settlement moves money in and out of your account every day, "
                         "with example numbers.", show="Mark-to-market, with numbers"),
                dict(say="Next, why the settlement price and the last price can be different.",
                     show="Settlement vs the last price"),
                dict(say="Then VWAP, the volume-weighted average price, with a worked example.",
                     show="VWAP, step by step"),
                dict(say="And finally, session VWAP: why it resets, why the anchor matters, mistakes, and a quiz.",
                     show="Session VWAP, anchors, and a quiz"),
            ]),
            dict(id="whatis", chapter="The settlement price", kind="cards", heading="The settlement price", segs=[
                dict(say="Let's start with the settlement price.", show=None),
                dict(say="The daily settlement price is the official price the exchange sets for each futures "
                         "contract, once per trading day.", show="SETTLEMENT: the official daily price"),
                dict(say="It's the same for everyone. Every open position in that contract is valued at the "
                         "same settlement price.", show="The same price for every position"),
                dict(say="It isn't simply the last trade of the day. Each product has a published procedure "
                         "that says exactly how it's worked out.", show="Not just the last trade"),
                dict(say="The exchange uses it to calculate every account's gain or loss for the day, and "
                         "brokers use it for margin.", show="Used for daily gains, losses and margin"),
            ]),
            dict(id="howset", chapter="How it's set", kind="cards", fixed=True, heading="How it's set", segs=[
                dict(say="So how is it set? Here's the general idea, as CME describes it at the time of recording.",
                     show=None),
                dict(say="For each product, CME looks at trading in a short settlement window near that product's "
                         "close. Often the settlement is the volume-weighted average price of trades in that "
                         "window.", show="A short window near the close"),
                dict(say="For CME stock index futures, like the E-mini S&P 500, that window ends at 3 PM Central "
                         "Time, which is 4 PM Eastern, the same time as the US stock close.",
                     show="Index futures: window ends 3 PM CT / 4 PM ET"),
                dict(say="Other products have their own windows. For NYMEX WTI crude oil, CME's procedure uses "
                         "2:28 to 2:30 PM Eastern Time.", show="WTI crude oil: 2:28 - 2:30 PM ET"),
                dict(say="If there are few or no trades in the window, the procedure uses other rules, like bids "
                         "and offers. These details can change, so check the product's settlement procedure on "
                         "CME.", show="Details differ and can change: check CME"),
            ]),
            dict(id="mtm", chapter="Marked to market", kind="flow", fixed=True, heading="Marked to market",
                 nodes=[("Day 1", "Buy 1 MES at 5,000"), ("Settle 5,010", "+10 pts = +$50"),
                        ("Day 2", "Settle 4,990: -$100"), ("Day 3", "Sell at 4,995: +$25"),
                        ("Total", "-5 pts = -$25")],
                 segs=[
                     dict(upto=0, say="Settlement moves real money every day. This is called mark-to-market. Let's "
                                      "use example numbers. On day one, a trader buys one Micro E-mini S&P 500 at "
                                      "5,000. Each point is worth 5 dollars."),
                     dict(upto=1, say="That day it settles at 5,010. That's 10 points above the entry. 10 times 5 "
                                      "is 50 dollars, credited to the account that night."),
                     dict(upto=2, say="On day two it settles at 4,990, 20 points below the day before. 20 times 5 "
                                      "is 100 dollars, taken from the account."),
                     dict(upto=3, say="On day three the trader sells at 4,995. That's 5 points above the last "
                                      "settlement, so 25 dollars is credited."),
                     dict(upto=4, say="Add them up: plus 50, minus 100, plus 25 is minus 25 dollars. That's the "
                                      "same as the whole trade: 5,000 to 4,995 is 5 points, times 5 dollars."),
                     dict(upto=4, note="Losses are collected every day, not only when you close.",
                          say="The total is the same either way. But losses are collected every day. If a daily "
                              "loss takes your account below the margin requirement, the broker can ask for more "
                              "money or close the position."),
                 ]),
            dict(id="matters", chapter="Why it matters to you", kind="cards", heading="Why it matters to you",
                 segs=[
                     dict(say="Why should a trader care about one official number?", show=None),
                     dict(say="Your daily statement uses it. The gain or loss shown for each day is measured from "
                              "settlement to settlement.", show="Your statement uses it"),
                     dict(say="Margin calls are based on it. Holding a losing position into settlement can lead "
                              "to a margin call that night.", show="Margin calls are based on it"),
                     dict(say="On CME's settlement reports, the daily change is measured from the previous "
                              "settlement. Many platforms show it the same way.",
                          show="'Change today' is often from settlement"),
                     dict(say="And some traders mark yesterday's settlement as a level on their chart, as you "
                              "saw in the last lesson.", show="Some traders use it as a level"),
                 ]),
            dict(id="vslast", chapter="Settlement vs last price", kind="compare", fixed=True,
                 heading="Settlement vs last price",
                 cols=["", "Settlement price", "Last price"],
                 rows=[["Set by", "The exchange, by a procedure", "The most recent trade"],
                       ["How often", "Once per trading day", "Changes all the time"],
                       ["Index futures timing", "Window ending 4 PM ET", "Trading goes on until 5 PM ET"],
                       ["Used for", "Daily gains, losses, margin", "Your live position value"]],
                 segs=[
                     dict(rows=0, say="Here's how the settlement price differs from the last price."),
                     dict(rows=1, say="The settlement price is set by the exchange using its procedure. The last "
                                      "price is simply the most recent trade."),
                     dict(rows=2, say="Settlement happens once per trading day. The last price changes all the time."),
                     dict(rows=3, say="For stock index futures, the settlement window ends at 4 PM Eastern, but "
                                      "trading carries on until the daily break at 5 PM. So the price can move away "
                                      "from settlement before the day ends."),
                     dict(rows=4, say="That's why your platform's live profit and your statement can show different "
                                      "numbers for the same day. Neither is wrong. They use different prices."),
                 ]),
            dict(id="vwap", chapter="What is VWAP?", kind="cards", heading="What is VWAP?", segs=[
                dict(say="Now the second price: VWAP.", show=None),
                dict(say="VWAP stands for volume-weighted average price. It's the average price of every "
                         "contract traded so far in a session, weighted by how many contracts traded at each "
                         "price.", show="VWAP: volume-weighted average price"),
                dict(say="Prices where lots of contracts traded count more. Prices where only a few traded "
                         "count less.", show="Heavy-volume prices count more"),
                dict(say="It's drawn as one line that updates as the session goes on. Early in the session it "
                         "moves a lot. Later it moves slowly, because so much volume is already in it.",
                     show="Moves fast early, slowly later"),
                dict(say="You can think of it as the fair average price for the session so far. Many large "
                         "traders use it as a benchmark for their own fills.",
                     show="Often used as a benchmark"),
            ]),
            dict(id="vwapcalc", chapter="VWAP, worked out", kind="compare", fixed=True,
                 heading="VWAP, worked out",
                 cols=["", "Contracts", "Price", "Contracts x price"],
                 rows=[["Trade 1", "10", "100", "1,000"], ["Trade 2", "30", "102", "3,060"],
                       ["Trade 3", "10", "101", "1,010"], ["Total", "50", "", "5,070"],
                       ["VWAP", "5,070 / 50", "= 101.4", "Simple average: 101"]],
                 segs=[
                     dict(rows=0, say="Let's work one out with example numbers. Imagine a session with only three "
                                      "trades."),
                     dict(rows=1, say="Trade one: 10 contracts at 100. 10 times 100 is 1,000."),
                     dict(rows=2, say="Trade two: 30 contracts at 102. 30 times 102 is 3,060."),
                     dict(rows=3, say="Trade three: 10 contracts at 101. 10 times 101 is 1,010."),
                     dict(rows=4, say="Add them up. 50 contracts in total, and 5,070 when you multiply contracts by "
                                      "price."),
                     dict(rows=5, say="Divide 5,070 by 50, and the VWAP is 101.4. A simple average of the three "
                                      "prices would be 101. VWAP sits closer to 102, because that's where most of "
                                      "the volume traded."),
                 ]),
            dict(id="vwapchart", chapter="VWAP on a chart", kind="pattern", heading="VWAP on a chart",
                 path=_VW_PATH, noise=0.012,
                 marks=[dict(_VW_LINE[0], phase=1), dict(_VW_LINE[1], phase=2), dict(_VW_LINE[2], phase=3),
                        dict(_VW_LINE[3], phase=4, label="SESSION VWAP"),
                        dict(kind="text", x=4, y=0.29, text="VWAP LINE", color="accent", size=18, phase=1),
                        dict(kind="point", at=15, where="low", label="HOLDS", phase=2),
                        dict(kind="point", at=23, where="low", label="HOLDS", phase=3)],
                 segs=[
                     dict(upto=9, phase=1, label="AN EXAMPLE SESSION",
                          say="Here's an illustrative example, made-up prices, with a VWAP-style line drawn in. "
                              "Price rises and stays above the line."),
                     dict(upto=17, phase=2, label="AN EXAMPLE SESSION",
                          say="On a pullback, price dips toward the line and holds above it. Buyers are still "
                              "paying above the session's average price."),
                     dict(upto=25, phase=3, label="AN EXAMPLE SESSION",
                          say="It happens again. Some traders call price above VWAP a sign that buyers are in "
                              "control for the session, and below it, sellers."),
                     dict(upto=35, phase=4, label="AN EXAMPLE SESSION",
                          say="It's a guide, not a signal on its own. On choppy days price crosses VWAP back and "
                              "forth many times, and the line tells you very little."),
                 ]),
            dict(id="anchor", chapter="Which session?", kind="cards", fixed=True,
                 heading="Which session is it anchored to?", segs=[
                     dict(say="Here's the part that matters most for futures.", show=None),
                     dict(say="Session VWAP resets at the start of each session. It starts again from zero, with "
                              "only the new session's trades.", show="It resets every session"),
                     dict(say="But futures have two common sessions. A full-session VWAP starts at the Globex "
                              "open, 6 PM Eastern the evening before.", show="Full-session VWAP: from 6 PM ET"),
                     dict(say="An RTH VWAP, for stock index futures, starts at 9:30 AM Eastern and ignores the "
                              "night.", show="RTH VWAP: from 9:30 AM ET"),
                     dict(say="Same contract, same moment, two different VWAP values. Your platform's session "
                              "setting decides which one you see.", show="Two different lines. Check your setting."),
                     dict(say="Some platforms also offer an anchored VWAP, which starts from any candle you pick, "
                              "like a big news candle. Same maths, your own starting point.",
                          show="ANCHORED VWAP: you pick the start"),
                 ]),
            dict(id="twovwaps", chapter="Two VWAPs, one day", kind="pattern", heading="Two VWAPs, one day",
                 path=_VW2_PATH, noise=0.012,
                 marks=[dict(kind="seg", x0=13.5, y0=0.25, x1=13.5, y1=0.84, color="muted", dashed=True,
                             phase=1),
                        dict(kind="text", x=6.5, y=0.27, text="OVERNIGHT", color="muted", phase=1),
                        dict(kind="text", x=24, y=0.27, text="RTH", color="muted", phase=1)] + _VW2_ETH + _VW2_RTH,
                 segs=[
                     dict(upto=36, phase=1, label="AN EXAMPLE FUTURES DAY",
                          say="Here's an illustrative futures day, made-up prices. A quiet, lower night, then a "
                              "rally in the regular session."),
                     dict(upto=36, phase=2, label="AN EXAMPLE FUTURES DAY",
                          say="The full-session VWAP includes all those lower overnight trades. So it sits well "
                              "below the price."),
                     dict(upto=36, phase=3, label="AN EXAMPLE FUTURES DAY",
                          say="The RTH VWAP starts at 9:30 and only counts the daytime trades. It sits much "
                              "closer to price, and the pullbacks hold near it."),
                     dict(upto=36, phase=3, label="AN EXAMPLE FUTURES DAY",
                          say="Neither line is wrong. They answer different questions. Pick one, label it, and "
                              "make sure you know which one you're looking at."),
                 ]),
            dict(id="uses", chapter="How traders use VWAP", kind="cards", heading="How traders use VWAP", segs=[
                dict(say="Here are common ways traders use session VWAP. None of them works every time.",
                     show=None),
                dict(say="As a bias. Many look mostly for longs while price holds above VWAP, and shorts below it.",
                     show="Bias: above = buyers, below = sellers"),
                dict(say="As a pullback area. In a trend, some wait for price to come back near VWAP before "
                         "entering.", show="Pullback area in a trend"),
                dict(say="As a stretch measure. When price runs very far from VWAP, some traders avoid chasing, "
                         "because moves often pause or snap back.", show="Far from VWAP? Don't chase."),
                dict(say="As a benchmark. Large traders often compare their fills with VWAP to judge their "
                         "execution.", show="Benchmark for fills"),
                dict(say="Remember that VWAP is built from past trades. It follows price. It never predicts it.",
                     show="It follows price. It doesn't predict."),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes beginners make most often with these two prices.", show=None),
                dict(say="One: thinking the last trade is the settlement price, then being surprised by the "
                         "statement.", show="1. Confusing last price and settlement"),
                dict(say="Two: forgetting that daily losses are collected at settlement, even if you haven't "
                         "closed the trade.", show="2. Forgetting daily mark-to-market"),
                dict(say="Three: comparing your VWAP with someone else's without checking which session it "
                         "uses.", show="3. Mixing full-session and RTH VWAP"),
                dict(say="Four: buying every touch of VWAP on a choppy day, when price is crossing it again "
                         "and again.", show="4. Trading every VWAP touch"),
                dict(say="And five: treating VWAP as a signal on its own, instead of one piece of the plan.",
                     show="5. VWAP as the whole plan"),
            ]),
            dict(id="practice", chapter="A practice routine", kind="flow", heading="A practice routine",
                 nodes=[("Look up", "Yesterday's settle"), ("Compare", "With the last price"),
                        ("Set VWAP", "Choose the session"), ("Watch", "Pullbacks and crosses"),
                        ("Journal", "Trend or chop?")],
                 segs=[
                     dict(upto=0, say="Here's a routine to practise for two weeks, on a demo account or just by "
                                      "watching. First, look up yesterday's settlement price for your contract on "
                                      "CME's website or in your platform."),
                     dict(upto=1, say="Second, compare it with the last price from yesterday's chart. Notice how "
                                      "often they differ, and by how much."),
                     dict(upto=2, say="Third, put a session VWAP on your chart, and decide on purpose whether it's "
                                      "the full session or regular hours. Label it."),
                     dict(upto=3, say="Fourth, during the session, watch how price behaves near the line: does it "
                                      "hold on pullbacks, or cross back and forth?"),
                     dict(upto=4, say="And fifth, at the end of the day, write one line in your journal: was it a "
                                      "trend day, where VWAP held, or a choppy day, where it didn't?"),
                     dict(upto=4, note="Watch first. Trade it only after you've studied it.",
                          say="After a few weeks you'll have your own notes on how VWAP behaves in your market, "
                              "which is worth more than any rule from a video."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Settled 5,010 yesterday, 4,990 today. Long 1 MES ($5 a point). Today's change?",
                          options=["-$20", "-$100", "+$100"], answer=1, tag="EXAMPLE NUMBERS"),
                     dict(text="10 contracts at 100, 30 at 102, 10 at 101. What is the VWAP?",
                          options=["101.0", "101.4", "102.0"], answer=1, tag="WORK IT OUT"),
                     dict(text="Which line includes the overnight trades?",
                          options=["RTH VWAP", "Full-session VWAP", "Both"], answer=1,
                          pattern=dict(path=_VW2_PATH, noise=0.012, upto=36, phase=1, reveal_upto=36,
                                       reveal_phase=3,
                                       marks=[dict(kind="seg", x0=13.5, y0=0.25, x1=13.5, y1=0.84, color="muted",
                                                   dashed=True, phase=1)] + _VW2_ETH + _VW2_RTH)),
                 ],
                 segs=(_q(0, "Quiz time. Question one. These are example numbers. You're long one Micro E-mini S&P "
                             "500, at 5 dollars a point. It settled at 5,010 yesterday and 4,990 today. What's "
                             "today's mark-to-market change? A, minus 20 dollars. B, minus 100 dollars. Or C, plus "
                             "100 dollars.",
                          "The answer is B, minus 100 dollars.",
                          "The settlement fell 20 points. 20 times 5 dollars is 100 dollars, taken from the account "
                          "that day.") +
                       _q(1, "Question two. A session has three trades: 10 contracts at 100, 30 at 102, and 10 at "
                             "101. What is the VWAP? A, 101.0. B, 101.4. Or C, 102.0.",
                          "The answer is B, 101.4.",
                          "1,000 plus 3,060 plus 1,010 is 5,070. Divide by 50 contracts, and you get 101.4.") +
                       _q(2, "Question three. On this chart, which VWAP line includes the overnight trades? A, the "
                             "RTH VWAP. B, the full-session VWAP. Or C, both.",
                          "The answer is B, the full-session VWAP.",
                          "It starts at the Globex open, the evening before. The RTH VWAP starts at 9:30 and "
                          "ignores the night.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The settlement price is the exchange's official daily price, the same for every "
                         "position.", show="Settlement: the official daily price"),
                dict(say="CME sets it from a short window near each product's close. For index futures, that "
                         "window ends at 4 PM Eastern, at the time of recording.",
                     show="Index futures: window ending 4 PM ET"),
                dict(say="Positions are marked to market daily, so losses are collected every day.",
                     show="Marked to market every day"),
                dict(say="VWAP is the volume-weighted average price of the session. It resets each session.",
                     show="VWAP: volume-weighted, resets each session"),
                dict(say="Full-session and RTH VWAP give different lines. Know which one you use.",
                     show="Full-session vs RTH VWAP: know yours"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next futures lesson, we'll learn futures position sizing and exchange fees: how "
                         "many contracts to trade, and what each trade really costs.",
                     show="Next: Futures Position Sizing and Exchange Fees"),
                dict(say="Every lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in lesson twelve.", show="See you in lesson 12"),
            ]),
        ]),

    # ------------------------------------------------------------------ A-52  (topics 297, 298)
    "a52_futures_position_sizing_exchange": dict(
        code="A-52", track="A", topics=[297, 298], playlist=FUTURES,
        title="Futures Position Sizing and Exchange Fees",
        titles=["Futures Position Sizing Explained: How Many Contracts Should You Trade?",
                "How to Size Futures Trades With Micros, Plus Exchange, Clearing, NFA and Broker Fees",
                "Futures Contracts, Point Values and Fees: Position Sizing With Example Numbers"],
        thumb=("HOW MANY", "CONTRACTS?", "+ FEES"), thumb_tag="FUTURES LESSON 12",
        thumb_setup="breakout_retest", panel_tag="FUTURES\nlesson 12",
        level="Futures Trading - lesson 12", seo_setup=None,
        extra_tags=["futures position sizing", "how many contracts", "micro futures sizing", "futures fees",
                    "exchange fees futures", "nfa fee", "round turn commission", "futures risk management",
                    "futures for beginners"],
        hashtags=["#futures", "#positionsizing", "#riskmanagement", "#futurestrading"],
        summary=("Lesson 12 of the Futures Trading course of the ShinobiMaster Trading Academy. Learn how to size "
                 "a futures trade: contracts = dollars at risk divided by (stop in points times value per point), "
                 "always rounded down, with worked examples on the Micro and E-mini S&P 500 and Nasdaq-100. Then "
                 "learn the parts of a futures trading cost: exchange fees, clearing, the NFA fee and broker "
                 "commission, per side and round turn, using made-up example numbers only. Fees and contract "
                 "details change: check CME, NFA and your broker. Futures carry high risk. Not financial advice."),
        objectives=["Why futures come only in whole contracts",
                    "The sizing formula, step by step",
                    "Worked examples with Micros and E-minis",
                    "Rounding down, using Micros, and why margin is not risk",
                    "The parts of a futures fee, per side and round turn",
                    "How fees change small trades, a checklist, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("CME Group - Micro E-mini S&P 500 contract specs",
                  "https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500.contractSpecs.html"),
                 ("CME Group - Micro E-mini Nasdaq-100 contract specs",
                  "https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100.contractSpecs.html"),
                 ("Schwab - E-mini S&P 500 futures", "https://schwab.com/futures/sp-500-emini"),
                 ("Schwab - E-mini Nasdaq-100 futures", "https://schwab.com/futures/nasdaq-100-emini"),
                 ("CME Group - Clearing & trading fees", "https://www.cmegroup.com/company/clearing-fees.html"),
                 ("NFA - Assessment fees FAQ", "https://www.nfa.futures.org/faqs/members/nfa-assessment-fees.html")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull",
                 panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Two traders take the same futures trade, with the same entry and the same stop. One "
                              "loses 40 dollars. The other loses 400."),
                     dict(phase=2, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="The only difference is which contract they used, and how many. That's position "
                              "sizing, and in futures it matters more than almost anything else."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="In this lesson you'll learn how to work out the number of contracts, step by step, "
                              "and what the fees on every futures trade are made of."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why futures only come in whole contracts, and why that changes sizing.",
                     show="Whole contracts only"),
                dict(say="Then the sizing formula, step by step, and the value per point of popular contracts.",
                     show="The formula and point values"),
                dict(say="Next, worked examples with Micros and E-minis, using example numbers.",
                     show="Worked examples"),
                dict(say="Then rounding down, Micros for fine sizing, and why margin is not your risk.",
                     show="Rounding, Micros, and margin"),
                dict(say="And finally, the parts of a futures fee, how fees affect small trades, a checklist, "
                         "and a quiz.", show="Fees, a checklist, and a quiz"),
            ]),
            dict(id="whole", chapter="Whole contracts only", kind="cards", heading="Whole contracts only", segs=[
                dict(say="With shares, you can buy 37 or 212 of them. Futures work differently.", show=None),
                dict(say="You trade futures in whole contracts: one, two, three. There's no such thing as half "
                         "a contract.", show="Whole contracts: 1, 2, 3..."),
                dict(say="And each contract has a fixed value per point, set by the exchange. One point on one "
                         "contract is always worth the same number of dollars.", show="Each has a fixed value per point"),
                dict(say="So your size moves in steps. If one contract is too much risk, the only smaller step "
                         "is zero, or a smaller contract.", show="Sizes move in steps"),
                dict(say="That's why many futures traders start with Micro contracts. They're one tenth of the "
                         "E-mini, which gives you smaller steps.", show="Micros: smaller steps"),
                dict(say="Ticks matter too. A stop is often measured in ticks, the smallest price step. Convert "
                         "ticks to points, or straight to dollars, before you size.",
                     show="Ticks, points, dollars: convert first"),
            ]),
            dict(id="formula", chapter="The sizing formula", kind="flow", fixed=True, heading="The sizing formula",
                 nodes=[("Risk $", "From your rule"), ("Stop", "In points"), ("Multiply", "x value per point"),
                        ("Divide", "Risk $ / per contract"), ("Round down", "Whole contracts")],
                 segs=[
                     dict(upto=0, say="Here's the formula, step by step. First, your risk rule gives you the dollars "
                                      "you can lose on this trade, as you learned in the risk lessons."),
                     dict(upto=1, say="Second, the chart gives you the stop. Measure the distance from entry to stop "
                                      "in points."),
                     dict(upto=2, say="Third, multiply the stop in points by the contract's value per point. That's "
                                      "the risk for one contract."),
                     dict(upto=3, say="Fourth, divide your dollar risk by the risk per contract."),
                     dict(upto=4, say="And fifth, round down to a whole number. That's your number of contracts."),
                     dict(upto=4, note="Contracts = risk $ / (stop in points x value per point), rounded down.",
                          say="In one line: contracts equal your dollar risk, divided by the stop in points times "
                              "the value per point, rounded down. Costs come on top."),
                 ]),
            dict(id="values", chapter="Value per point", kind="compare", fixed=True, heading="Value per point",
                 cols=["", "Per 1.00 point", "Tick size", "Tick value"],
                 rows=[["ES", "$50", "0.25 point", "$12.50"],
                       ["MES (Micro)", "$5", "0.25 point", "$1.25"],
                       ["NQ", "$20", "0.25 point", "$5.00"],
                       ["MNQ (Micro)", "$2", "0.25 point", "$0.50"]],
                 segs=[
                     dict(rows=0, say="Here are the point values we'll use, from CME's contract details. Always check "
                                      "CME's contract page for the current specs."),
                     dict(rows=1, say="The E-mini S&P 500 is 50 dollars per point. Its smallest move, a tick, is a "
                                      "quarter point, worth 12 dollars 50."),
                     dict(rows=2, say="The Micro E-mini S&P 500 is one tenth of that: 5 dollars a point, and 1 dollar "
                                      "25 a tick."),
                     dict(rows=3, say="The E-mini Nasdaq-100 is 20 dollars a point, with a 5 dollar tick."),
                     dict(rows=4, say="And the Micro E-mini Nasdaq-100 is 2 dollars a point, with a 50 cent tick."),
                 ]),
            dict(id="ex1", chapter="Example: S&P 500", kind="flow", fixed=True, heading="Example: S&P 500 futures",
                 nodes=[("Risk", "$100 (1% of $10,000)"), ("Stop", "8 points"), ("MES", "8 x $5 = $40"),
                        ("MES size", "2.5 -> 2 contracts"), ("ES", "8 x $50 = $400: 0")],
                 segs=[
                     dict(upto=0, say="Example numbers, not advice. An example account of 10,000 dollars, with a "
                                      "rule of risking 1 percent. That's 100 dollars on this trade."),
                     dict(upto=1, say="The chart puts the stop 8 points from the entry."),
                     dict(upto=2, say="On the Micro E-mini S&P 500, 8 points times 5 dollars is 40 dollars of risk "
                                      "per contract."),
                     dict(upto=3, say="100 divided by 40 is 2.5. Round down: 2 contracts. The real risk is 2 times "
                                      "40, which is 80 dollars, inside the rule."),
                     dict(upto=4, say="On the full-size E-mini, 8 points times 50 dollars is 400 dollars for just "
                                      "one contract. 100 divided by 400 is a quarter, which rounds down to zero."),
                     dict(upto=4, note="If the answer is zero, the trade is too big for this account.",
                          say="Zero means this trade doesn't fit the account with that contract. Use the Micro, or "
                              "skip the trade. Never trade one E-mini anyway."),
                 ]),
            dict(id="ex2", chapter="Example: Nasdaq-100", kind="flow", fixed=True,
                 heading="Example: Nasdaq-100 futures",
                 nodes=[("Risk", "$100"), ("Stop", "30 points"), ("MNQ", "30 x $2 = $60"),
                        ("MNQ size", "1.67 -> 1 contract"), ("NQ", "30 x $20 = $600: 0")],
                 segs=[
                     dict(upto=0, say="Same example account, same 100 dollar risk, but on Nasdaq-100 futures."),
                     dict(upto=1, say="This time the chart puts the stop 30 points away."),
                     dict(upto=2, say="On the Micro E-mini Nasdaq-100, 30 points times 2 dollars is 60 dollars per "
                                      "contract."),
                     dict(upto=3, say="100 divided by 60 is about 1.67. Round down: 1 contract, with a real risk of "
                                      "60 dollars."),
                     dict(upto=4, say="On the E-mini Nasdaq-100, 30 points times 20 dollars is 600 dollars per "
                                      "contract. That rounds down to zero."),
                     dict(upto=4, note="Round down, even when 1.67 feels close to 2.",
                          say="Why not round 1.67 up to 2? Because 2 contracts would risk 120 dollars, more than "
                              "the rule allows. Always round down."),
                 ]),
            dict(id="micros", chapter="Rounding and Micros", kind="cards", heading="Rounding down and Micros",
                 segs=[
                     dict(say="A few rules that keep sizing honest.", show=None),
                     dict(say="Always round down. Rounding up quietly breaks your risk rule on every trade.",
                          show="Always round DOWN"),
                     dict(say="Never shrink the stop to make a bigger size fit. The chart decides the stop, the "
                              "rule decides the dollars, and the size comes last.",
                          show="Never squeeze the stop to fit the size"),
                     dict(say="Micros give you finer steps. Ten Micros carry about the same risk per point as one "
                              "E-mini, so you can size in tenths.", show="10 Micros = about 1 E-mini per point"),
                     dict(say="If even one Micro is too much risk for the stop the chart needs, the honest answer "
                              "is no trade.", show="One Micro too big? No trade."),
                     dict(say="And remember that the real loss can be bigger than planned, because of slippage "
                              "and gaps, as you saw in earlier futures lessons.",
                          show="Real losses can exceed the plan"),
                 ]),
            dict(id="streak", chapter="When sizing goes wrong", kind="compare", fixed=True,
                 heading="Five losses in a row",
                 cols=["", "2 MES", "2 ES"],
                 rows=[["Risk per trade (8-point stop)", "$80", "$800"],
                       ["Share of a $10,000 account", "0.8%", "8%"],
                       ["After 5 losses in a row", "-$400 (4%)", "-$4,000 (40%)"],
                       ["Gain needed to get back", "About 4.2%", "About 67%"]],
                 segs=[
                     dict(rows=0, say="Here's what happens when the size is wrong, with example numbers. Two traders "
                                      "take the same five trades, with the same 8 point stop, and all five lose. "
                                      "Losing streaks like this are normal."),
                     dict(rows=1, say="One trades 2 Micros, risking 80 dollars a trade. The other trades 2 E-minis, "
                                      "risking 800."),
                     dict(rows=2, say="On an example account of 10,000 dollars, that's 0.8 percent per trade, versus "
                                      "8 percent."),
                     dict(rows=3, say="After five losses, the first trader is down 400 dollars, 4 percent. The "
                                      "second is down 4,000 dollars, 40 percent, before costs and slippage."),
                     dict(rows=4, say="To get back to 10,000, the first needs a gain of about 4.2 percent. The "
                                      "second needs about 67 percent. Same trades, same skill. Only the size was "
                                      "different."),
                 ]),
            dict(id="margin", chapter="Margin is not risk", kind="cards", heading="Margin is not your risk", segs=[
                dict(say="One common mistake deserves its own chapter.", show=None),
                dict(say="Margin is the deposit your broker requires to hold a contract. The exchange sets "
                         "minimums, and brokers set their own, often higher.", show="MARGIN: a deposit, not a loss limit"),
                dict(say="Margin says nothing about how much you can lose. Your loss depends on the stop, the "
                         "contract and the market, and it can be more than the margin.",
                     show="Your loss can be more than the margin"),
                dict(say="So never size by asking how many contracts your margin allows. That number is often "
                         "far bigger than your risk rule allows.", show="Never size by available margin"),
                dict(say="Margin amounts change often, so check CME and your broker for the current numbers.",
                     show="Margins change: check CME and your broker"),
                dict(say="Think of it this way: margin decides whether you're allowed to hold the trade. Your "
                         "risk rule decides whether you should.", show="Margin: allowed? Risk rule: should you?"),
            ]),
            dict(id="fees", chapter="The parts of a fee", kind="cards", fixed=True, heading="The parts of a fee",
                 segs=[
                     dict(say="Now costs. A futures trade usually has several small fees added together.", show=None),
                     dict(say="Exchange fees. CME charges for trading and clearing each contract. The amount "
                              "depends on the product, membership status, volume and how the trade is made.",
                          show="1. EXCHANGE fees: set by CME, vary by product"),
                     dict(say="Clearing fees. Your broker's clearing firm may add its own charge for handling the "
                              "trade.", show="2. CLEARING fees: from the clearing firm"),
                     dict(say="The NFA fee. The National Futures Association, the industry's self-regulatory body, "
                              "charges a small assessment fee on futures trades, passed on to customers.",
                          show="3. NFA fee: a small regulatory fee"),
                     dict(say="Broker commission. What your broker charges you for the service. This is the part "
                              "that differs most between brokers.", show="4. COMMISSION: your broker's charge"),
                     dict(say="Some brokers and platforms also charge for software or market data. Ask for the "
                              "full, all-in cost per contract before you start.",
                          show="Plus platform or data fees? Ask for all-in"),
                 ]),
            dict(id="sides", chapter="Per side and round turn", kind="flow", fixed=True,
                 heading="Per side and round turn",
                 nodes=[("Per side", "One buy OR sell"), ("Round turn", "Open + close"),
                        ("Example", "$1.25 per side"), ("Round turn", "$2.50 per contract"),
                        ("Total", "2 contracts: $5.00")],
                 segs=[
                     dict(upto=0, say="Fees are quoted in two ways. Per side means one buy, or one sell. CME's fee "
                                      "schedule, for example, charges per side."),
                     dict(upto=1, say="A round turn means the whole trade: opening it and closing it. That's two "
                                      "sides."),
                     dict(upto=2, say="Let's use made-up example numbers, not real fees. Say all the parts together "
                                      "come to 1 dollar 25 per side, per Micro contract."),
                     dict(upto=3, say="A round turn is two sides, so 2 dollars 50 per contract."),
                     dict(upto=4, say="With 2 contracts, the whole trade costs 5 dollars, win or lose."),
                     dict(upto=4, note="Made-up example. Check your broker's all-in cost.",
                          say="So in the S&P 500 example, a 2 R win of 160 dollars becomes 155 after costs, and an "
                              "80 dollar loss becomes 85. Costs always work against you."),
                 ]),
            dict(id="feeimpact", chapter="Fees vs target size", kind="compare", fixed=True,
                 heading="Fees vs target size (1 MES)",
                 cols=["", "Gross profit", "Example cost", "Cost as a share"],
                 rows=[["2-point target", "$10", "$2.50", "25%"], ["8-point target", "$40", "$2.50", "6.25%"],
                       ["20-point target", "$100", "$2.50", "2.5%"]],
                 segs=[
                     dict(rows=0, say="Here's why fees matter more for small targets. One Micro E-mini S&P 500, the "
                                      "same made-up cost of 2 dollars 50 per round turn."),
                     dict(rows=1, say="A 2 point target is 10 dollars gross. The cost takes 2 dollars 50 of it. "
                                      "That's a quarter of the profit."),
                     dict(rows=2, say="An 8 point target is 40 dollars. The cost is 6.25 percent of it."),
                     dict(rows=3, say="A 20 point target is 100 dollars. The cost is only 2.5 percent."),
                     dict(rows=3, say="Very small targets need a much higher win rate just to cover costs. You'll see "
                                      "this again in the next lesson, on scalping and swing trading."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the sizing and fee mistakes futures beginners make most often.", show=None),
                dict(say="One: picking the number of contracts first, then placing the stop wherever it fits.",
                     show="1. Size first, stop second"),
                dict(say="Two: rounding up, because 1.7 contracts feels like 2.", show="2. Rounding up"),
                dict(say="Three: starting with E-minis when the account and stop only fit Micros.",
                     show="3. E-minis when only Micros fit"),
                dict(say="Four: sizing by margin, not by risk.", show="4. Sizing by margin"),
                dict(say="And five: ignoring fees, especially on small, frequent trades.",
                     show="5. Ignoring fees on small trades"),
            ]),
            dict(id="checklist", chapter="A sizing checklist", kind="flow", heading="A sizing checklist",
                 nodes=[("Dollars?", "From my rule"), ("Stop?", "From the chart"), ("Contract?", "Micro or E-mini"),
                        ("Size?", "Rounded down"), ("Costs?", "Still worth it?")],
                 segs=[
                     dict(upto=0, say="Before every futures trade, run this checklist. First, how many dollars "
                                      "does my rule allow me to risk?"),
                     dict(upto=1, say="Second, where does the chart say the stop belongs, and how many points away "
                                      "is it?"),
                     dict(upto=2, say="Third, which contract, and what's its value per point?"),
                     dict(upto=3, say="Fourth, what's the size, rounded down? If it's zero, there's no trade."),
                     dict(upto=4, say="And fifth, after costs, is the target still worth it?"),
                     dict(upto=4, note="Write the numbers down before you click.",
                          say="Write the numbers down before you click, and practise this on a demo account until "
                              "it takes less than a minute."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Risk $100. Stop 8 points on MES ($5 a point). How many contracts?",
                          options=["1", "2", "3"], answer=1, tag="EXAMPLE NUMBERS"),
                     dict(text="The formula gives 1.67 contracts. What do you trade?",
                          options=["1", "2", "1.67"], answer=0, tag="ROUND IT"),
                     dict(text="Example cost $1.25 per side. Cost of one round turn, one contract?",
                          options=["$1.25", "$2.50", "$5.00"], answer=1, tag="PER SIDE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. These are example numbers. You can risk 100 dollars. The stop "
                             "is 8 points away on the Micro E-mini S&P 500, at 5 dollars a point. How many "
                             "contracts? A, 1. B, 2. Or C, 3.",
                          "The answer is B, 2 contracts.",
                          "8 points times 5 dollars is 40 dollars per contract. 100 divided by 40 is 2.5, rounded "
                          "down to 2.") +
                       _q(1, "Question two. The formula gives you 1.67 contracts. What do you trade? A, 1. B, 2. Or "
                             "C, 1.67.",
                          "The answer is A, 1 contract.",
                          "You can't trade part of a contract, and rounding up would break your risk rule. Always "
                          "round down.") +
                       _q(2, "Question three. Using a made-up cost of 1 dollar 25 per side, what does one round turn "
                             "cost on one contract? A, 1 dollar 25. B, 2 dollars 50. Or C, 5 dollars.",
                          "The answer is B, 2 dollars 50.",
                          "A round turn is two sides, opening and closing. Check your broker for the real all-in "
                          "cost.")),
                 ),
            dict(id="summary", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Futures come in whole contracts, each with a fixed value per point.",
                     show="Whole contracts, fixed value per point"),
                dict(say="Contracts equal dollar risk divided by the stop in points times the value per point.",
                     show="Risk $ / (stop pts x point value)"),
                dict(say="Always round down. If it's zero, use a Micro or skip the trade.",
                     show="Round down. Zero means Micro or no trade."),
                dict(say="Margin is a deposit, not your risk. Never size by it.", show="Margin is not risk"),
                dict(say="Fees come from the exchange, clearing, the NFA and your broker, per side. They matter "
                         "most on small targets.", show="Fees: four parts, per side, all-in"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next futures lesson, we'll compare futures scalping and swing trading, and which "
                         "style might suit you.", show="Next: Futures Scalping vs Swing Trading"),
                dict(say="Every lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in lesson thirteen.", show="See you in lesson 13"),
            ]),
        ]),
}
