"""lessons_part_a5.py - A-41 to A-46 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

LESSONS = {
    # ------------------------------------------------------------------ A-41  (topics 272, 274)
    "a41_index_futures_nq_mnq": dict(
        code="A-41", track="A", topics=[272, 274], playlist="Futures Trading",
        title="Index Futures: NQ/MNQ and ES/MES",
        titles=["Index Futures Explained: NQ, MNQ, ES and MES for Beginners (Tick and Point Values)",
                "Nasdaq and S&P 500 Futures: E-mini vs Micro Contracts Explained (Futures Lesson 1)",
                "NQ vs MNQ and ES vs MES: What They Track and What a Point Is Worth"],
        thumb=("NQ / MNQ", "ES / MES", "EXPLAINED"), thumb_tag="FUTURES LESSON 1",
        thumb_setup="orb", panel_tag="FUTURES\nlesson 1",
        level="Futures Trading - lesson 1", seo_setup=None,
        extra_tags=["nq futures explained", "mnq micro nasdaq futures", "es futures explained",
                    "mes micro e-mini s&p 500", "e-mini vs micro futures", "nasdaq futures tick value",
                    "s&p 500 futures point value", "futures for beginners", "index futures explained"],
        hashtags=["#futurestrading", "#nasdaqfutures", "#sp500futures", "#learntotrade"],
        summary=("Lesson 1 of the Futures Trading playlist of the ShinobiMaster Trading Academy. Learn what the "
                 "E-mini Nasdaq-100 (NQ), Micro E-mini Nasdaq-100 (MNQ), E-mini S&P 500 (ES) and Micro E-mini "
                 "S&P 500 (MES) futures track, what one tick and one point are worth, why micros are one tenth "
                 "of the E-mini, and how traders use micros to size small, with worked example numbers. Contract "
                 "specs can change, so always check CME Group's contract pages. Futures carry high risk. "
                 "Not financial advice."),
        objectives=["What NQ, MNQ, ES and MES track, and how they settle",
                    "Tick size, tick value and point value for each one",
                    "Why a micro is one tenth of an E-mini",
                    "Worked profit and loss examples on all four",
                    "Contract value, and why micros help you size small",
                    "Common mistakes, a contract check routine, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("CME Group - Micro E-mini Nasdaq-100 contract specs",
                  "https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100.contractSpecs.html"),
                 ("CME Group - Micro E-mini S&P 500 contract specs",
                  "https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500.contractSpecs.html"),
                 ("Schwab - E-mini Nasdaq-100 futures", "https://schwab.com/futures/nasdaq-100-emini"),
                 ("Schwab - E-mini S&P 500 futures", "https://schwab.com/futures/sp-500-emini"),
                 ("Nasdaq - Nasdaq-100 index overview", "https://indexes.nasdaq.com/Index/Overview/NDX")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="orb", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Two traders see the same ten point move on the same chart. One makes two hundred "
                              "dollars. The other makes twenty. Same chart, same move. The only difference is "
                              "which contract they chose."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome to the Futures Trading section of the ShinobiMaster Trading Academy. In "
                              "this playlist, we go from what a contract is, to sizing, margin, sessions and risk."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Today we start with four of the most traded stock index futures: N Q and M N Q on "
                              "the Nasdaq-100, and E S and M E S on the S&P 500. What they track, and what every "
                              "point is worth."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what these four contracts track, and how they settle at the end.",
                     show="What NQ, MNQ, ES and MES track"),
                dict(say="Then the numbers that matter most: tick size, tick value and point value.",
                     show="Tick size, tick value and point value"),
                dict(say="Next, why a micro contract is one tenth of an E-mini, and why that matters for "
                         "beginners.", show="Micro = one tenth of the E-mini"),
                dict(say="Then worked examples with simple numbers, and how micros help you size small.",
                     show="Worked examples and sizing small"),
                dict(say="Finally, common mistakes, a routine to check any contract, and a quiz.",
                     show="Mistakes, a routine, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Before we start: risk",
                 segs=[
                     dict(say="One honest warning before any numbers. This is education, not financial advice.",
                          show="Education, not financial advice"),
                     dict(say="Futures use leverage. A small deposit controls a large amount of money, so normal "
                              "price moves can mean big gains, and big losses.",
                          show="Leverage: small deposit, big exposure"),
                     dict(say="With futures, you can lose more than the money in your account. Many people who "
                              "trade them lose money.", show="⚠  Losses can exceed your account"),
                     dict(say="That's why this section teaches the contract maths first. If you know exactly what "
                              "one point costs you, you can size a trade you can survive.",
                          show="Know what one point costs you"),
                 ]),
            dict(id="whatis", chapter="What index futures track", kind="cards", fixed=True,
                 heading="What index futures track", segs=[
                     dict(say="A stock index is one number that tracks a group of company shares. Index futures "
                              "let you trade that number, long or short.", show="INDEX: one number for many stocks"),
                     dict(say="N Q and M N Q track the Nasdaq-100. Nasdaq describes it as one hundred of the "
                              "largest non-financial companies listed on the Nasdaq stock market.",
                          show="NQ, MNQ: the Nasdaq-100 index"),
                     dict(say="E S and M E S track the S&P 500, an index of about five hundred large U.S. "
                              "companies.", show="ES, MES: the S&P 500 index"),
                     dict(say="All four trade at CME Group, and all four are cash-settled. Nobody delivers any "
                              "shares. At expiry, gains and losses are simply paid in cash.",
                          show="CME Group. Cash-settled: no shares delivered"),
                     dict(say="Each contract is worth the index level times a fixed dollar amount, called the "
                              "multiplier. That multiplier is where the whole difference lies.",
                          show="Contract = index × a dollar multiplier"),
                 ]),
            dict(id="specs", chapter="The four contracts", kind="compare", fixed=True,
                 heading="The four contracts (CME specs)",
                 cols=["", "Per 1.00 point", "Tick size", "Tick value"],
                 rows=[["NQ (E-mini)", "$20", "0.25 point", "$5.00"],
                       ["MNQ (micro)", "$2", "0.25 point", "$0.50"],
                       ["ES (E-mini)", "$50", "0.25 point", "$12.50"],
                       ["MES (micro)", "$5", "0.25 point", "$1.25"]],
                 segs=[
                     dict(rows=0, say="Here are the four contracts side by side, as listed at the time of recording. "
                                      "Always check CME Group's contract page for the current specs."),
                     dict(rows=1, say="N Q, the E-mini Nasdaq-100. Each full point is worth twenty dollars. It moves "
                                      "in ticks of a quarter point, so one tick is worth five dollars."),
                     dict(rows=2, say="M N Q, the micro. Two dollars per point, and the same quarter point tick, so "
                                      "one tick is worth fifty cents."),
                     dict(rows=3, say="E S, the E-mini S&P 500. Fifty dollars per point. One quarter point tick is "
                                      "worth twelve dollars and fifty cents."),
                     dict(rows=4, say="And M E S, the micro S&P. Five dollars per point, so one tick is one dollar "
                                      "and twenty five cents."),
                     dict(rows=4, say="Notice the pattern. Every micro is exactly one tenth of its E-mini. Same tick "
                                      "size, one tenth of the money."),
                 ]),
            dict(id="nqticks", chapter="Ticks and points on NQ", kind="flow", fixed=True,
                 heading="Ticks and points on NQ",
                 nodes=[("1 tick", "0.25 pt = $5"), ("4 ticks", "1 point = $20"), ("10 points", "40 ticks = $200"),
                        ("On MNQ", "10 pts = $20")],
                 segs=[
                     dict(upto=0, say="Let's build it up on N Q. The smallest step, one tick, is a quarter of a "
                                      "point, and it's worth five dollars per contract."),
                     dict(upto=1, say="Four ticks make one full point. Four times five dollars is twenty dollars. "
                                      "That's the point value."),
                     dict(upto=2, say="A ten point move is forty ticks. Forty times five dollars, or ten times twenty "
                                      "dollars, is two hundred dollars per contract."),
                     dict(upto=3, say="On M N Q, the same ten point move is worth one tenth as much: twenty dollars."),
                     dict(upto=3, note="Count in points, then multiply by the point value.",
                          say="This is the two traders from the start of the lesson. Same chart, same ten points. "
                              "Two hundred dollars on N Q, twenty dollars on M N Q."),
                 ]),
            dict(id="micro", chapter="Micro = one tenth", kind="cards", fixed=True,
                 heading="Micro = one tenth", segs=[
                     dict(say="So what exactly is a micro?", show=None),
                     dict(say="A micro tracks the same index as its E-mini, at the same price. If N Q is quoted at "
                              "a certain level, M N Q is quoted at almost exactly the same level.",
                          show="Same index, same price, same chart"),
                     dict(say="The only big difference is the multiplier. Two dollars per point instead of twenty. "
                              "Five dollars instead of fifty.", show="MNQ $2 vs NQ $20. MES $5 vs ES $50."),
                     dict(say="So ten micros move the same money as one E-mini. Ten M N Q contracts are worth "
                              "twenty dollars per point, just like one N Q.",
                          show="10 micros = 1 E-mini in money terms"),
                     dict(say="Your chart analysis doesn't change at all. Only the money per point changes. That's "
                              "what makes micros useful for learning and for small accounts.",
                          show="Same analysis, smaller money per point"),
                 ]),
            dict(id="nqex", chapter="Worked example: NQ", kind="pattern", fixed=True,
                 heading="Worked example: a 10-point move",
                 path=[[0, 0.30], [4, 0.37], [7, 0.29], [10, 0.33], [13, 0.46], [15, 0.41], [19, 0.58],
                       [21, 0.54], [25, 0.72], [27, 0.70]], noise=0.02,
                 marks=[dict(kind="hline", y=0.33, label="BUY (EXAMPLE)", color="entry", x0=9.5, phase=1),
                        dict(kind="hline", y=0.70, label="SELL", color="target", x0=9.5, phase=2),
                        dict(kind="measure", x=23, y0=0.33, y1=0.70, label="+10 POINTS", phase=3)],
                 segs=[
                     dict(upto=11, phase=1, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="Here's an illustrative chart, with example numbers. You buy one contract at the "
                              "level marked buy."),
                     dict(upto=28, phase=2, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="Price rises, and you sell at the level marked sell."),
                     dict(upto=28, phase=3, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="The move is ten points. On one N Q contract, ten points times twenty dollars is two "
                              "hundred dollars, before fees."),
                     dict(upto=28, phase=3, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="On one M N Q contract, ten points times two dollars is twenty dollars. And if price "
                              "had fallen ten points instead, those would be losses of the same size."),
                 ]),
            dict(id="esex", chapter="Worked example: ES and MES", kind="compare", fixed=True,
                 heading="ES vs MES (example numbers)",
                 cols=["", "ES ($50 a point)", "MES ($5 a point)"],
                 rows=[["1 tick", "$12.50", "$1.25"],
                       ["1 point", "$50", "$5"],
                       ["4-point stop", "4 × $50 = $200", "4 × $5 = $20"],
                       ["10-pt target", "10 × $50 = $500", "10 × $5 = $50"]],
                 segs=[
                     dict(rows=0, say="Now the same idea on the S&P 500 contracts. Example numbers, one contract, "
                                      "before fees."),
                     dict(rows=1, say="One tick is twelve dollars fifty on E S, and one dollar twenty five on M E S."),
                     dict(rows=2, say="One point, four ticks, is fifty dollars on E S and five dollars on M E S."),
                     dict(rows=3, say="Say your stop is four points away. If it's hit, that's a two hundred dollar "
                                      "loss on E S, or a twenty dollar loss on M E S."),
                     dict(rows=4, say="And a ten point target would be worth five hundred dollars on E S, or fifty "
                                      "dollars on M E S."),
                     dict(rows=4, say="Same chart, same plan, same two and a half to one reward to risk. The micro "
                                      "just puts one tenth of the money on the line."),
                 ]),
            dict(id="notional", chapter="What one contract controls", kind="cards", fixed=True,
                 heading="What one contract controls", segs=[
                     dict(say="Now a number many beginners never work out: how much one contract really controls. "
                              "Example index levels only, not today's prices.", show="EXAMPLE LEVELS ONLY"),
                     dict(say="This is called the notional value: the index level times the point value. At an "
                              "example level of twenty thousand, one N Q controls four hundred thousand dollars.",
                          show="NQ: 20,000 × $20 = $400,000"),
                     dict(say="One M N Q at the same example level controls forty thousand dollars.",
                          show="MNQ: 20,000 × $2 = $40,000"),
                     dict(say="For E S at an example level of six thousand, that's three hundred thousand dollars. "
                              "For M E S, thirty thousand.", show="ES: $300,000. MES: $30,000."),
                     dict(say="The margin deposit is only a small part of that, which is the leverage. Even one "
                              "micro is a big position for a small account.",
                          show="Even one micro is a big position"),
                 ]),
            dict(id="whymicro", chapter="Why traders pick micros", kind="cards", heading="Why traders pick micros",
                 segs=[
                     dict(say="So why do so many newer traders start with micros?", show=None),
                     dict(say="One: a smaller loss per point. The same stop costs one tenth as much, so a normal "
                              "losing trade is something you can survive.", show="1. A smaller loss per point"),
                     dict(say="Two: finer sizing. With micros you can trade one, two or three contracts, instead of "
                              "jumping straight from zero to one big E-mini.", show="2. Finer steps in position size"),
                     dict(say="Three: real practice. You learn how orders, fills and slippage feel with real money, "
                              "but with smaller amounts at stake.", show="3. Real fills, smaller stakes"),
                     dict(say="One thing to watch: fees are charged per contract. Ten micros means ten sets of fees, "
                              "so check your broker's price list before you compare.",
                          show="Fees are per contract: check your broker"),
                     dict(say="And a micro is not a toy. It still uses leverage, and it can still lose more than "
                              "you planned.", show="⚠  A micro is still leveraged"),
                 ]),
            dict(id="sizing", chapter="Sizing with micros", kind="flow", fixed=True,
                 heading="Sizing with micros (example numbers)",
                 nodes=[("Budget", "Risk $100 max"), ("Stop", "20 points away"), ("NQ", "20 × $20 = $400"),
                        ("MNQ", "20 × $2 = $40"), ("Size", "2 MNQ = $80")],
                 segs=[
                     dict(upto=0, say="Here's how micros help with sizing. Example numbers only. Say your plan allows "
                                      "a loss of at most one hundred dollars on this trade."),
                     dict(upto=1, say="Your chart says the stop belongs twenty points from your entry, on the Nasdaq "
                                      "futures."),
                     dict(upto=2, say="On one N Q, twenty points times twenty dollars is a four hundred dollar risk. "
                                      "That's four times your limit, so N Q is simply too big for this plan."),
                     dict(upto=3, say="On one M N Q, twenty points times two dollars is forty dollars."),
                     dict(upto=4, say="Two micros risk eighty dollars, inside your one hundred dollar limit. Three "
                                      "would be one hundred and twenty, which is too much. So the size is two."),
                     dict(upto=4, note="Stop first, then size. Never the other way round.",
                          say="Notice the order. The chart decides the stop, the budget decides the size. You never "
                              "squeeze the stop to fit a bigger contract."),
                 ]),
            dict(id="compareidx", chapter="Comparing NQ and ES", kind="cards", heading="Comparing NQ and ES",
                 segs=[
                     dict(say="Beginners often ask which one is better. Neither. They're different tools.",
                          show=None),
                     dict(say="They track different indexes, so they move differently. The Nasdaq-100 holds fewer "
                              "companies than the S&P 500, and the two indexes don't always move together.",
                          show="Different indexes, different moves"),
                     dict(say="A ten point move does not mean the same thing on both. Compare moves in dollars per "
                              "contract, and as a percentage of the index level.",
                          show="Compare moves in dollars and percent"),
                     dict(say="Look at how far each one usually travels in a session, on your own charts, before "
                              "you pick one. That range changes over time.",
                          show="Measure the usual range yourself"),
                     dict(say="Many traders pick one market and learn it deeply, instead of jumping between all "
                              "four.", show="Pick one market and learn it well"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes new index futures traders make most often.", show=None),
                dict(say="One: mixing up E-mini and micro on the order ticket. One wrong letter means ten times the "
                         "risk you planned.", show="1. Wrong contract on the order ticket"),
                dict(say="Two: counting ticks as points. Ten ticks on N Q is two and a half points, not ten.",
                     show="2. Mixing up ticks and points"),
                dict(say="Three: sizing by the account balance instead of the stop. The stop distance times the "
                         "point value is your real risk.", show="3. Sizing without the stop distance"),
                dict(say="Four: forgetting that micros are leveraged too. Five or six micros can add up to a very "
                         "large position.", show="4. Too many micros adds up"),
                dict(say="Five: trusting old specs. Exchanges can change contracts. Check the official page, not a "
                         "screenshot from a forum.", show="5. Using old or second-hand specs"),
            ]),
            dict(id="routine", chapter="Your contract check", kind="flow", heading="Your contract check",
                 nodes=[("Symbol", "E-mini or micro?"), ("Specs", "Tick, point value"), ("Stop in $", "Points × value"),
                        ("Size", "Fits your budget?"), ("Confirm", "Read the ticket")],
                 segs=[
                     dict(upto=0, say="Here's a routine to use before every index futures trade. First, confirm the "
                                      "symbol. Is it the E-mini or the micro?"),
                     dict(upto=1, say="Second, check the tick size and point value on CME Group's contract page or "
                                      "your platform's contract details."),
                     dict(upto=2, say="Third, turn your stop distance into dollars: points times the point value, "
                                      "times the number of contracts, plus fees."),
                     dict(upto=3, say="Fourth, make sure that dollar amount fits the risk you planned for this trade. "
                                      "If it doesn't, size down or skip it."),
                     dict(upto=4, say="And fifth, read the order ticket before you send it: symbol, quantity, and "
                                      "direction."),
                     dict(upto=4, note="If you can't say what one point costs you, don't trade yet.",
                          say="If you can't say out loud what one point costs you on this trade, you're not ready "
                              "to place it."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="NQ is $20 a point. Price moves 10 points. How much per contract, before fees?",
                          options=["$20", "$200", "$2,000"], answer=1, tag="NQ POINT VALUE"),
                     dict(text="An MES contract is worth $5 a point. What is one tick of 0.25 worth?",
                          options=["$1.25", "$5.00", "$12.50"], answer=0, tag="MES TICK VALUE"),
                     dict(text="How do the micros compare with their E-minis?",
                          options=["Half the size", "One tenth the size", "The same size"], answer=1,
                          tag="MICRO VS E-MINI"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. N Q is worth twenty dollars a point. Price moves ten points in "
                             "your favour. How much is that per contract, before fees? A, twenty dollars. B, two "
                             "hundred dollars. Or C, two thousand dollars.",
                          "The answer is B, two hundred dollars.",
                          "Ten points times twenty dollars is two hundred dollars. On M N Q it would be twenty.") +
                       _q(1, "Question two. An M E S contract is worth five dollars a point. What is one tick of a "
                             "quarter point worth? A, one dollar twenty five. B, five dollars. Or C, twelve dollars "
                             "fifty.",
                          "The answer is A, one dollar twenty five.",
                          "A quarter of five dollars is one dollar twenty five. Twelve fifty is the tick value of "
                          "the full E S.") +
                       _q(2, "Question three. How do the micro contracts compare with their E-minis? A, half the "
                             "size. B, one tenth the size. Or C, the same size.",
                          "The answer is B, one tenth the size.",
                          "M N Q is one tenth of N Q, and M E S is one tenth of E S. Same price and chart, one tenth "
                          "of the money per point.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="N Q and M N Q track the Nasdaq-100. E S and M E S track the S&P 500. All four are "
                         "cash-settled at CME Group.", show="Nasdaq-100 and S&P 500, cash-settled"),
                dict(say="N Q is twenty dollars a point, M N Q two dollars. E S is fifty, M E S five. All four "
                         "move in quarter point ticks.", show="NQ $20, MNQ $2, ES $50, MES $5 per point"),
                dict(say="Every micro is one tenth of its E-mini: same chart, one tenth of the money.",
                     show="Micro = one tenth of the E-mini"),
                dict(say="Size from the stop: points times point value times contracts must fit your budget.",
                     show="Stop × point value × size = your risk"),
                dict(say="Futures are leveraged, even micros. Always check the current specs on CME Group's site.",
                     show="Leveraged, even micros. Check CME specs."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Futures lesson, we'll look at the Dow and Russell futures: Y M and M Y M, and "
                         "R T Y and M 2 K.", show="Next: Dow and Russell Futures: YM/MYM, RTY/M2K"),
                dict(say="Every futures lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in futures lesson two.", show="See you in lesson 2"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-42  (topics 275, 276)
    "a42_dow_russell_futures_ym": dict(
        code="A-42", track="A", topics=[275, 276], playlist="Futures Trading",
        title="Dow and Russell Futures: YM/MYM and RTY/M2K",
        titles=["Dow and Russell 2000 Futures Explained: YM, MYM, RTY and M2K for Beginners",
                "YM vs MYM and RTY vs M2K: Tick Values and Point Values Explained (Futures Lesson 2)",
                "E-mini Dow and Russell 2000 Futures: What a Point and a Tick Are Worth"],
        thumb=("YM / MYM", "RTY / M2K", "EXPLAINED"), thumb_tag="FUTURES LESSON 2",
        thumb_setup="sr_bounce", panel_tag="FUTURES\nlesson 2",
        level="Futures Trading - lesson 2", seo_setup=None,
        extra_tags=["ym futures explained", "mym micro dow futures", "rty futures explained",
                    "m2k micro russell 2000", "dow futures tick value", "russell 2000 futures point value",
                    "e-mini dow futures", "futures for beginners", "index futures explained"],
        hashtags=["#futurestrading", "#dowfutures", "#russell2000", "#learntotrade"],
        summary=("Lesson 2 of the Futures Trading playlist of the ShinobiMaster Trading Academy. Learn what the "
                 "E-mini Dow (YM), Micro E-mini Dow (MYM), E-mini Russell 2000 (RTY) and Micro E-mini Russell "
                 "2000 (M2K) futures track, how their tick sizes differ, what each tick and point is worth, and "
                 "how to compare and size trades across index futures with worked example numbers. Specs can "
                 "change, so always check CME Group's contract pages. Futures carry high risk. Not financial "
                 "advice."),
        objectives=["What the Dow and the Russell 2000 measure",
                    "YM, MYM, RTY and M2K: tick sizes and values",
                    "Why the same $5 tick can mean very different points",
                    "Worked examples, including a short trade",
                    "Comparing stops across markets in percent",
                    "Sizing with micros, mistakes, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("CME Group - E-mini Dow product overview",
                  "https://www.cmegroup.com/education/lessons/e-mini-dow-product-overview"),
                 ("CME Group - Introduction to E-mini Russell 2000 futures",
                  "https://www.cmegroup.com/education/courses/learn-about-e-mini-russell-2000-futures/introduction-to-e-mini-russell-2000"),
                 ("CME Group - Micro E-mini Russell 2000",
                  "https://www.cmegroup.com/markets/equities/russell/micro-e-mini-russell-2000.html"),
                 ("Schwab - Micro futures", "https://schwab.com/futures/micro-futures")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="On one index future, a single tick is five dollars and a quarter of a point. On "
                              "another, a single tick is also five dollars, but it's a whole point. Mix them up, "
                              "and your stop is wrong before you even start."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the Futures Trading playlist. Last time you met the Nasdaq and S&P "
                              "500 futures."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Today we add two more families: the Dow futures, Y M and M Y M, and the Russell "
                              "2000 futures, R T Y and M 2 K. What they track, and what every tick is worth."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what the Dow and the Russell 2000 actually measure, and how they differ from the "
                         "indexes you met last time.", show="What the Dow and Russell 2000 measure"),
                dict(say="Then the four contracts, with their tick sizes and values.",
                     show="YM, MYM, RTY and M2K specs"),
                dict(say="Next, why the same five dollar tick can mean very different moves on the chart.",
                     show="Same $5 tick, different moves"),
                dict(say="Then worked examples, including a short trade, and how to compare stops across markets.",
                     show="Worked examples and comparing stops"),
                dict(say="And finally, sizing with micros, the common mistakes, and a quiz.",
                     show="Sizing, mistakes, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Risk first", segs=[
                dict(say="Quick reminder before the numbers. This is education, not financial advice.",
                     show="Education, not financial advice"),
                dict(say="Every contract in this lesson is leveraged. Normal moves can mean large losses, and you "
                         "can lose more than your account.", show="⚠  Leveraged: losses can exceed the account"),
                dict(say="Specs can change. Treat the numbers here as correct at the time of recording, and check "
                         "CME Group's contract pages before you trade.", show="Check CME Group's pages for current specs"),
                dict(say="And practise the maths on paper or on a demo account first. A wrong decimal on a real "
                         "order can cost far more than any lesson.", show="Practise the maths before real money"),
            ]),
            dict(id="whatis", chapter="What they track", kind="cards", fixed=True,
                 heading="What they track", segs=[
                     dict(say="Let's start with the two indexes behind these contracts.", show=None),
                     dict(say="Y M and M Y M track the Dow Jones Industrial Average. CME describes it as a "
                              "price-weighted index of thirty of the largest companies in leading U.S. sectors.",
                          show="YM, MYM: the Dow, 30 large companies"),
                     dict(say="R T Y and M 2 K track the Russell 2000. CME describes it as a market value "
                              "weighted index of two thousand small cap U.S. stocks.",
                          show="RTY, M2K: the Russell 2000, small caps"),
                     dict(say="Small cap means smaller companies, by total market value. So the Russell gives you a "
                              "view of a very different part of the stock market from the Dow.",
                          show="SMALL CAP: smaller companies by value"),
                     dict(say="Like the Nasdaq and S&P contracts, all four trade at CME Group, expire quarterly, and "
                              "are cash-settled. No shares change hands.",
                          show="CME Group, quarterly, cash-settled"),
                 ]),
            dict(id="weighting", chapter="Two ways to weight", kind="compare",
                 heading="Two ways to weight an index",
                 cols=["", "Price-weighted (Dow)", "Value-weighted (Russell)"],
                 rows=[["Who moves it most", "Shares with the highest price", "Companies with the biggest value"],
                       ["Number of stocks", "Thirty", "About two thousand"],
                       ["What it shows", "A small group of big names", "A wide slice of smaller firms"]],
                 segs=[
                     dict(rows=0, say="These two indexes are built in different ways. You don't need the formulas, "
                                      "just the idea."),
                     dict(rows=1, say="In a price-weighted index like the Dow, a share with a high price moves the "
                                      "index more. In a value-weighted index like the Russell, a company with a "
                                      "bigger total market value moves it more."),
                     dict(rows=2, say="The Dow holds thirty stocks. The Russell 2000 holds about two thousand."),
                     dict(rows=3, say="So the Dow shows a small group of big, well known companies. The Russell shows "
                                      "a wide slice of smaller ones."),
                     dict(rows=3, say="That's why they don't always move together. On some days, small caps and big "
                                      "companies go in different directions."),
                 ]),
            dict(id="specs", chapter="The four contracts", kind="compare", fixed=True,
                 heading="The four contracts (CME specs)",
                 cols=["", "Per 1.00 point", "Tick size", "Tick value"],
                 rows=[["YM (E-mini)", "$5", "1 point", "$5.00"],
                       ["MYM (micro)", "$0.50", "1 point", "$0.50"],
                       ["RTY (E-mini)", "$50", "0.10 point", "$5.00"],
                       ["M2K (micro)", "$5", "0.10 point", "$0.50"]],
                 segs=[
                     dict(rows=0, say="Here are the four contracts, as listed at the time of recording. Check CME "
                                      "Group's contract pages for the current specs."),
                     dict(rows=1, say="Y M, the E-mini Dow. Five dollars per point, and it moves in whole points. So "
                                      "one tick is one point, worth five dollars."),
                     dict(rows=2, say="M Y M, the micro Dow. Fifty cents per point, and one tick is one point, worth "
                                      "fifty cents."),
                     dict(rows=3, say="R T Y, the E-mini Russell 2000. Fifty dollars per point, and it moves in "
                                      "steps of one tenth of a point. So one tick is worth five dollars."),
                     dict(rows=4, say="M 2 K, the micro Russell. Five dollars per point, and one tenth of a point is "
                                      "fifty cents."),
                     dict(rows=4, say="Same rule as last lesson: each micro is one tenth of its E-mini. Same tick "
                                      "size, one tenth of the money."),
                 ]),
            dict(id="dowticks", chapter="Ticks on the Dow", kind="flow", fixed=True,
                 heading="Ticks on the Dow",
                 nodes=[("1 tick", "1 point = $5"), ("100 points", "100 ticks = $500"), ("On MYM", "100 pts = $50"),
                        ("No fractions", "Whole points only")],
                 segs=[
                     dict(upto=0, say="The Dow contracts are the simplest to count. One tick is one whole point. On Y "
                                      "M, that's five dollars per contract."),
                     dict(upto=1, say="So a one hundred point move is one hundred ticks. One hundred times five "
                                      "dollars is five hundred dollars."),
                     dict(upto=2, say="On M Y M, the same one hundred point move is fifty dollars."),
                     dict(upto=3, say="There are no quarter points or tenths here. Prices step in whole points."),
                     dict(upto=3, note="Dow: 1 tick = 1 point. Don't divide by four.",
                          say="Beginners coming from the Nasdaq or S&P contracts sometimes divide by four out of "
                              "habit. On the Dow contracts, ticks and points are the same thing."),
                 ]),
            dict(id="rtyticks", chapter="Ticks on the Russell", kind="flow", fixed=True,
                 heading="Ticks on the Russell",
                 nodes=[("1 tick", "0.10 pt = $5"), ("10 ticks", "1 point = $50"), ("20 points", "200 ticks = $1,000"),
                        ("On M2K", "20 pts = $100")],
                 segs=[
                     dict(upto=0, say="The Russell contracts count the other way. One tick is one tenth of a point. "
                                      "On R T Y, that's five dollars."),
                     dict(upto=1, say="Ten ticks make a full point, so one point is fifty dollars per contract."),
                     dict(upto=2, say="A twenty point move is two hundred ticks. Twenty times fifty dollars is one "
                                      "thousand dollars."),
                     dict(upto=3, say="On M 2 K, the same twenty point move is one hundred dollars."),
                     dict(upto=3, note="Russell: 10 ticks per point.",
                          say="So on the Russell, a move that looks small in points can be a lot of money. Always "
                              "count the decimals."),
                 ]),
            dict(id="shortex", chapter="Worked example: a short", kind="pattern", fixed=True,
                 heading="Worked example: a short",
                 path=[[0, 0.70], [3, 0.74], [6, 0.66], [9, 0.71], [12, 0.58], [14, 0.62], [17, 0.47],
                       [19, 0.51], [23, 0.33], [26, 0.35]], noise=0.02,
                 marks=[dict(kind="hline", y=0.71, label="SELL SHORT (EXAMPLE)", color="entry", x0=8.5, phase=1),
                        dict(kind="hline", y=0.35, label="BUY BACK", color="target", x0=8.5, phase=2),
                        dict(kind="measure", x=21, y0=0.71, y1=0.35, label="60 POINTS DOWN", phase=3)],
                 segs=[
                     dict(upto=10, phase=1, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="Here's an illustrative chart of the Dow futures, with example numbers. You go short "
                              "one contract, selling first, at the level marked."),
                     dict(upto=27, phase=2, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="Price falls, and you buy the contract back to close the trade."),
                     dict(upto=27, phase=3, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="Price fell sixty points. A short gains when price falls. On one M Y M, sixty points "
                              "times fifty cents is thirty dollars."),
                     dict(upto=27, phase=3, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="On one Y M, sixty points times five dollars is three hundred dollars. If price had "
                              "risen sixty points instead, those would be the losses."),
                 ]),
            dict(id="same5", chapter="Same $5 tick, different", kind="compare", fixed=True,
                 heading="Same $5 tick, different points",
                 cols=["", "Tick size", "Ticks per point", "Per 1.00 point"],
                 rows=[["NQ", "0.25 point", "4", "$20"], ["YM", "1 point", "1", "$5"],
                       ["RTY", "0.10 point", "10", "$50"]],
                 segs=[
                     dict(rows=0, say="Here's the trap from the start of the lesson. Three E-minis, and each one has "
                                      "a tick worth five dollars."),
                     dict(rows=1, say="On N Q, a tick is a quarter point. Four ticks per point, so twenty dollars "
                                      "per point."),
                     dict(rows=2, say="On Y M, a tick is a whole point. One tick per point, so five dollars per "
                                      "point."),
                     dict(rows=3, say="On R T Y, a tick is a tenth of a point. Ten ticks per point, so fifty dollars "
                                      "per point."),
                     dict(rows=3, say="So a ten point stop costs fifty dollars on Y M, two hundred on N Q, and five "
                                      "hundred on R T Y. Same tick value, very different risk. Always use the point "
                                      "value for your stop."),
                 ]),
            dict(id="notional", chapter="What one contract controls", kind="cards", fixed=True,
                 heading="What one contract controls", segs=[
                     dict(say="Now the size of each contract. Example index levels only, not today's prices.",
                          show="EXAMPLE LEVELS ONLY"),
                     dict(say="Notional value is the index level times the point value. At an example Dow level of "
                              "forty thousand, one Y M controls two hundred thousand dollars.",
                          show="YM: 40,000 × $5 = $200,000"),
                     dict(say="One M Y M at the same level controls twenty thousand dollars.",
                          show="MYM: 40,000 × $0.50 = $20,000"),
                     dict(say="At an example Russell level of two thousand, one R T Y controls one hundred thousand "
                              "dollars, and one M 2 K controls ten thousand.",
                          show="RTY: $100,000. M2K: $10,000."),
                     dict(say="Your margin deposit is only a small part of that. Leverage is why even a micro "
                              "deserves respect.", show="Margin is a small part: that's leverage"),
                 ]),
            dict(id="percent", chapter="Compare stops in percent", kind="compare", fixed=True,
                 heading="A 0.5% stop (example levels)",
                 cols=["", "Dow at 40,000", "Russell at 2,000"],
                 rows=[["0.5% in points", "200 points", "10 points"],
                       ["E-mini cost", "YM: 200 × $5 = $1,000", "RTY: 10 × $50 = $500"],
                       ["Micro cost", "MYM: 200 × $0.50 = $100", "M2K: 10 × $5 = $50"]],
                 segs=[
                     dict(rows=0, say="Points don't compare well between indexes at different levels. Percent does. "
                                      "Say your chart gives a stop half a percent away. Example levels only."),
                     dict(rows=1, say="Half a percent of an example Dow level of forty thousand is two hundred "
                                      "points. Half a percent of an example Russell level of two thousand is ten "
                                      "points."),
                     dict(rows=2, say="On the E-minis, that's one thousand dollars on Y M, and five hundred dollars "
                                      "on R T Y, per contract."),
                     dict(rows=3, say="On the micros, it's one hundred dollars on M Y M, and fifty dollars on M 2 K."),
                     dict(rows=3, say="Same half percent, very different dollars. Your stop belongs where the chart "
                                      "says, and your size comes from the dollars."),
                 ]),
            dict(id="sizing", chapter="Sizing a Russell trade", kind="flow", fixed=True,
                 heading="Sizing a Russell trade",
                 nodes=[("Budget", "Risk $75 max"), ("Stop", "6 points away"), ("RTY", "6 × $50 = $300"),
                        ("M2K", "6 × $5 = $30"), ("Size", "2 M2K = $60")],
                 segs=[
                     dict(upto=0, say="Let's size one trade. Example numbers only. Your plan allows a loss of at most "
                                      "seventy five dollars."),
                     dict(upto=1, say="The chart puts your stop six points from your entry on the Russell futures."),
                     dict(upto=2, say="On one R T Y, six points times fifty dollars is three hundred dollars. Four "
                                      "times your budget. Too big."),
                     dict(upto=3, say="On one M 2 K, six points times five dollars is thirty dollars."),
                     dict(upto=4, say="Two micros risk sixty dollars. Three would risk ninety, over your limit. So the "
                                      "answer is two micros, plus fees."),
                     dict(upto=4, note="The chart sets the stop. The budget sets the size.",
                          say="If even one micro were too big, the honest answer would be no trade, not a tighter "
                              "stop."),
                 ]),
            dict(id="why", chapter="Why traders use them", kind="cards", heading="Why traders use them", segs=[
                dict(say="So why would anyone choose the Dow or the Russell over the Nasdaq or the S&P?", show=None),
                dict(say="Some traders want a view on big, well known companies. Others want a view on smaller "
                         "companies, which the Russell gives them.", show="Big companies vs small companies"),
                dict(say="Some like the Dow contracts because whole point ticks are simple to count.",
                     show="Dow: simple whole-point ticks"),
                dict(say="But activity differs between contracts, and between E-minis and micros. Check volume and "
                         "the usual bid-ask spread on your platform before you choose.",
                     show="Check volume and spread first"),
                dict(say="And whichever you pick, learn how far it usually moves in a session. That number shapes "
                         "every stop you'll set.", show="Learn its usual range"),
                dict(say="A simple way to do that: write down the high and the low of each session for a few weeks, "
                         "on your own charts. The average tells you what a normal day looks like.",
                     show="Log session highs and lows for a few weeks"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the mistakes to avoid with these four contracts.", show=None),
                dict(say="One: dividing Dow points by four, as if a tick were a quarter point. On Y M and M Y M, "
                         "one tick is one point.", show="1. Treating Dow ticks as quarter points"),
                dict(say="Two: ignoring the decimal on the Russell. A move of three point five is thirty five "
                         "ticks.", show="2. Missing the Russell decimal"),
                dict(say="Three: judging risk by the tick value. Five dollars a tick tells you nothing until you "
                         "know how many ticks your stop is.", show="3. Judging risk by tick value alone"),
                dict(say="Four: assuming all indexes move together. Small caps and large caps can split apart.",
                     show="4. Assuming all indexes move together"),
                dict(say="Five: holding several index futures at once, long on all of them. That can be one big "
                         "bet on the same market, not several small ones.", show="5. Several indexes = one big bet"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="On YM, one tick is 1 point = $5. A 100-point move is worth?",
                          options=["$50", "$500", "$5,000"], answer=1, tag="YM MATH"),
                     dict(text="RTY is $50 a point, tick 0.10. What is one tick worth?",
                          options=["$0.50", "$5", "$50"], answer=1, tag="RTY TICK VALUE"),
                     dict(text="Your stop is 6 Russell points. What does one M2K ($5 a point) risk?",
                          options=["$30", "$300", "$6"], answer=0, tag="M2K RISK"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. On Y M, one tick is one point, worth five dollars. A one "
                             "hundred point move is worth how much per contract? A, fifty dollars. B, five hundred "
                             "dollars. Or C, five thousand dollars.",
                          "The answer is B, five hundred dollars.",
                          "One hundred points times five dollars is five hundred. On M Y M it would be fifty.") +
                       _q(1, "Question two. R T Y is worth fifty dollars a point, with a tick of one tenth of a point. "
                             "What is one tick worth? A, fifty cents. B, five dollars. Or C, fifty dollars.",
                          "The answer is B, five dollars.",
                          "One tenth of fifty dollars is five dollars. Fifty cents is the tick value of the micro, "
                          "M 2 K.") +
                       _q(2, "Question three. Your stop is six points away on the Russell. How much does one M 2 K, at "
                             "five dollars a point, risk before fees? A, thirty dollars. B, three hundred dollars. Or "
                             "C, six dollars.",
                          "The answer is A, thirty dollars.",
                          "Six points times five dollars is thirty dollars. On the full R T Y it would be three "
                          "hundred.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Y M and M Y M track the Dow, thirty large companies. R T Y and M 2 K track the Russell "
                         "2000, small caps. All are cash-settled at CME.", show="Dow: 30 large. Russell: 2,000 small."),
                dict(say="Y M is five dollars a point with whole point ticks. R T Y is fifty dollars a point with "
                         "tenth of a point ticks.", show="YM $5 a point. RTY $50 a point."),
                dict(say="Each micro is one tenth: fifty cents a point on M Y M, five dollars on M 2 K.",
                     show="MYM $0.50. M2K $5. One tenth."),
                dict(say="The same tick value can hide very different risk. Use the point value and the stop "
                         "distance.", show="Risk = stop points × point value"),
                dict(say="Compare markets in percent and in dollars, and size from your budget.",
                     show="Compare in percent and dollars"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Futures lesson, we leave stock indexes and look at metals and energy: gold, "
                         "silver and crude oil, and their micro contracts.", show="Next: Metals and Energy: GC, SI, CL"),
                dict(say="Every futures lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in futures lesson three.", show="See you in lesson 3"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-43  (topics 273, 278, 277)
    "a43_metals_energy_gc_mgc": dict(
        code="A-43", track="A", topics=[273, 278, 277], playlist="Futures Trading",
        title="Metals and Energy: GC/MGC, SI/SIL, CL/MCL",
        titles=["Gold, Silver and Crude Oil Futures Explained: GC, MGC, SI, SIL, CL and MCL for Beginners",
                "Gold and Oil Futures Tick Values Explained: Full-Size vs Micro (Futures Lesson 3)",
                "Metals and Energy Futures: What a Tick Is Worth on Gold, Silver and Crude"],
        thumb=("GOLD, SILVER", "& CRUDE OIL", "FUTURES"), thumb_tag="FUTURES LESSON 3",
        thumb_setup="impulse", panel_tag="FUTURES\nlesson 3",
        level="Futures Trading - lesson 3", seo_setup=None,
        extra_tags=["gold futures explained", "micro gold futures mgc", "silver futures explained",
                    "crude oil futures explained", "micro crude oil mcl", "gc futures tick value",
                    "cl futures tick value", "physical delivery futures", "futures for beginners"],
        hashtags=["#futurestrading", "#goldfutures", "#crudeoil", "#learntotrade"],
        summary=("Lesson 3 of the Futures Trading playlist of the ShinobiMaster Trading Academy. Learn how COMEX "
                 "Gold (GC) and Micro Gold (MGC), COMEX Silver (SI) and Micro Silver (SIL), and NYMEX WTI Crude "
                 "Oil (CL) and Micro WTI (MCL) are sized, what their ticks and dollar moves are worth, why they "
                 "are physically delivered and what that means for traders, with worked example numbers. Specs "
                 "can change, so always check CME Group's contract pages. Futures carry high risk. Not "
                 "financial advice."),
        objectives=["How metal and energy futures are priced",
                    "Gold: GC and MGC, with example numbers",
                    "Silver: SI and SIL, and how silver ticks work",
                    "Crude oil: CL and MCL, with example numbers",
                    "Physical delivery, contract months, and news risk",
                    "Sizing with micros, mistakes, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("CME Group - Micro Gold and Micro Silver overview",
                  "https://www.cmegroup.com/education/lessons/micro-gold-and-micro-silver-futures-product-overview"),
                 ("CME Group - Micro WTI Crude Oil overview",
                  "https://www.cmegroup.com/education/courses/understanding-micro-futures-contracts-at-cme-group/micro-crude-futures/micro-wti-crude-oil-futures-overview"),
                 ("CME Group - WTI Crude Oil futures",
                  "https://www.cmegroup.com/markets/energy/crude-oil/light-sweet-crude.contractSpecs.html"),
                 ("Schwab - Crude oil futures", "https://www.schwab.com/futures/crude-oil-futures"),
                 ("Barchart - Gold futures profile", "https://www.barchart.com/futures/quotes/GC*0/profile"),
                 ("Interactive Brokers - Physical delivery rules",
                  "https://www.interactivebrokers.ca/en/trading/marginRequirements/physicalDeliveryLiquidationRules.php")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="impulse", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Gold moves five dollars. On one contract, that's five hundred dollars. On another, "
                              "it's fifty. And on silver, a move of just fifty cents can be worth two and a half "
                              "thousand dollars."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the Futures Trading playlist. So far we've covered stock index "
                              "futures, which are priced in index points."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Today we move to metals and energy: gold, silver and crude oil, and their smaller "
                              "micro contracts. They're priced differently, and some of them come with one extra "
                              "risk: physical delivery."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, how metal and energy futures are priced, in dollars per ounce or per barrel.",
                     show="Priced per ounce and per barrel"),
                dict(say="Then gold, silver and crude oil, one at a time, each with its micro version.",
                     show="Gold, silver and crude, with micros"),
                dict(say="Next, physical delivery: what it means, and why traders close or roll before it.",
                     show="Physical delivery, and why to avoid it"),
                dict(say="Then contract months, and why these markets can move fast on news.",
                     show="Contract months and news risk"),
                dict(say="And finally, sizing with micros, the common mistakes, and a quiz.",
                     show="Sizing, mistakes, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Risk first", segs=[
                dict(say="As always, this is education, not financial advice.", show="Education, not financial advice"),
                dict(say="These contracts are leveraged, and they can move very fast. You can lose more than the "
                         "money in your account.", show="⚠  Fast, leveraged, losses can exceed the account"),
                dict(say="Specs, hours and calendars can change. The numbers here are correct at the time of "
                         "recording. Check CME Group's contract pages before you trade.",
                     show="Check CME Group's pages for current specs"),
                dict(say="And with physically delivered contracts, there's one more rule: know your broker's "
                         "deadlines for closing before delivery. We'll explain why in this lesson.",
                     show="Know your broker's delivery deadlines"),
            ]),
            dict(id="priced", chapter="How they're priced", kind="cards", fixed=True,
                 heading="How they're priced", segs=[
                     dict(say="Index futures are priced in index points. Metal and energy futures are priced in "
                              "dollars per unit of the real thing.", show="Priced in dollars per unit"),
                     dict(say="Gold and silver are priced in dollars per troy ounce, the standard weight unit for "
                              "precious metals. Crude oil is priced in dollars per barrel.",
                          show="Metals: per troy ounce. Oil: per barrel."),
                     dict(say="Each contract covers a fixed amount. Standard gold, G C, covers one hundred troy "
                              "ounces.", show="GC = 100 troy ounces"),
                     dict(say="So if gold moves one dollar per ounce, one contract moves one hundred dollars. The "
                              "amount in the contract is the multiplier.", show="$1 per ounce × 100 oz = $100"),
                     dict(say="Gold and silver trade on COMEX, and crude oil on NYMEX. Both exchanges are part of "
                              "CME Group.", show="COMEX and NYMEX: part of CME Group"),
                 ]),
            dict(id="gold", chapter="Gold: GC and MGC", kind="compare", fixed=True,
                 heading="Gold: GC and MGC (CME specs)",
                 cols=["", "GC (standard)", "MGC (micro)"],
                 rows=[["Contract size", "100 troy ounces", "10 troy ounces"],
                       ["$1.00 move", "$100", "$10"],
                       ["1 tick ($0.10)", "$10", "$1"],
                       ["A $5 move", "5 × $100 = $500", "5 × $10 = $50"]],
                 segs=[
                     dict(rows=0, say="Here's gold, as listed at the time of recording. Check CME Group for the "
                                      "current specs."),
                     dict(rows=1, say="Standard gold, G C, covers one hundred troy ounces. Micro gold, M G C, covers "
                                      "ten. One tenth, just like the index micros."),
                     dict(rows=2, say="So a one dollar move is worth one hundred dollars on G C, and ten dollars on "
                                      "M G C."),
                     dict(rows=3, say="Both move in ticks of ten cents per ounce. One tick is ten dollars on G C, and "
                                      "one dollar on M G C."),
                     dict(rows=4, say="So a five dollar move in gold is five hundred dollars on one G C, and fifty "
                                      "dollars on one M G C. Example numbers, before fees."),
                     dict(rows=4, say="Notice that one point of gold means one dollar per ounce, and it holds ten "
                                      "ticks of ten cents. Count the ticks, or count the dollars. Both give the same "
                                      "answer."),
                 ]),
            dict(id="silver", chapter="Silver: SI and SIL", kind="compare", fixed=True,
                 heading="Silver: SI and SIL (CME specs)",
                 cols=["", "SI (standard)", "SIL (micro)"],
                 rows=[["Contract size", "5,000 troy ounces", "1,000 troy ounces"],
                       ["Share of SI", "Full size", "One fifth"],
                       ["$1.00 move", "$5,000", "$1,000"],
                       ["1 tick", "$0.005 = $25", "Check CME's page"],
                       ["A $0.50 move", "$2,500", "$500"]],
                 segs=[
                     dict(rows=0, say="Now silver. This one is different, so go slowly."),
                     dict(rows=1, say="Standard silver, S I, covers five thousand troy ounces. Micro silver, S I L, "
                                      "covers one thousand."),
                     dict(rows=2, say="So the silver micro is one fifth of the standard contract, not one tenth. "
                                      "That's the exception in this lesson."),
                     dict(rows=3, say="A one dollar move in silver is five thousand dollars on S I, and one thousand "
                                      "dollars on S I L."),
                     dict(rows=4, say="On S I, one tick is half a cent per ounce, worth twenty five dollars. For the "
                                      "micro, check CME's contract page for its current tick size and value."),
                     dict(rows=5, say="So a fifty cent move is two and a half thousand dollars on S I, and five "
                                      "hundred on S I L. Silver's big contract size is why small moves cost so much."),
                 ]),
            dict(id="siticks", chapter="Counting silver ticks", kind="flow", fixed=True,
                 heading="Counting silver ticks (SI)",
                 nodes=[("1 tick", "$0.005 = $25"), ("1 cent", "2 ticks = $50"), ("50 cents", "100 ticks = $2,500"),
                        ("$1.00", "200 ticks = $5,000")],
                 segs=[
                     dict(upto=0, say="Let's count silver ticks on the standard contract. One tick is half a cent, "
                                      "and it's worth twenty five dollars."),
                     dict(upto=1, say="Two ticks make one cent, so one cent is fifty dollars per contract."),
                     dict(upto=2, say="Fifty cents is one hundred ticks. One hundred times twenty five dollars is two "
                                      "thousand five hundred dollars."),
                     dict(upto=3, say="And a full dollar is two hundred ticks, or five thousand dollars, on one "
                                      "contract."),
                     dict(upto=3, note="A small-looking silver move can be a big loss.",
                          say="This is why many beginners never touch the standard silver contract. A move that "
                              "looks tiny on the chart can be a very large loss."),
                 ]),
            dict(id="crude", chapter="Crude oil: CL and MCL", kind="compare", fixed=True,
                 heading="Crude oil: CL and MCL (CME specs)",
                 cols=["", "CL (standard)", "MCL (micro)"],
                 rows=[["Contract size", "1,000 barrels", "100 barrels"],
                       ["$1.00 move", "$1,000", "$100"],
                       ["1 tick ($0.01)", "$10", "$1"],
                       ["A $0.50 move", "50 ticks = $500", "50 ticks = $50"]],
                 segs=[
                     dict(rows=0, say="Now crude oil: West Texas Intermediate, or W T I, traded on NYMEX. As listed at "
                                      "the time of recording."),
                     dict(rows=1, say="Standard crude, C L, covers one thousand barrels. Micro crude, M C L, covers "
                                      "one hundred. One tenth again."),
                     dict(rows=2, say="So a one dollar move per barrel is one thousand dollars on C L, and one hundred "
                                      "dollars on M C L."),
                     dict(rows=3, say="Both move in ticks of one cent per barrel. One tick is ten dollars on C L, and "
                                      "one dollar on M C L."),
                     dict(rows=4, say="So a fifty cent move is fifty ticks: five hundred dollars on C L, fifty dollars "
                                      "on M C L. Example numbers, before fees."),
                     dict(rows=4, say="Crude often moves many cents in a short time, so those ticks add up quickly. "
                                      "One dollar per barrel is already one hundred ticks."),
                 ]),
            dict(id="goldloss", chapter="Worked example: a loss", kind="pattern", fixed=True,
                 heading="Worked example: a losing gold trade",
                 path=[[0, 0.50], [3, 0.56], [6, 0.52], [9, 0.62], [11, 0.58], [13, 0.64], [15, 0.60],
                       [18, 0.46], [20, 0.36], [23, 0.30], [25, 0.33]], noise=0.02,
                 marks=[dict(kind="hline", y=0.62, label="BUY (EXAMPLE)", color="entry", x0=8.5, phase=1),
                        dict(kind="hline", y=0.44, label="STOP $3 LOWER", color="stop", dashed=True, x0=8.5, phase=1),
                        dict(kind="arrow", at=18, where="low", text="STOP HIT", dx=-5, dy=-0.10, color="stop", phase=2),
                        dict(kind="measure", x=23, y0=0.62, y1=0.44, label="−$3.00 AN OUNCE", phase=3)],
                 segs=[
                     dict(upto=10, phase=1, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="Now an honest example: a trade that loses, on an illustrative gold chart. You buy, "
                              "with a stop three dollars per ounce below your entry."),
                     dict(upto=16, phase=1, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="Price goes a little higher at first. Then it turns down."),
                     dict(upto=19, phase=2, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="Price falls through your stop, and the trade is closed."),
                     dict(upto=26, phase=3, label="EXAMPLE NUMBERS, BEFORE FEES",
                          say="The loss is three dollars an ounce. On one M G C, three times ten dollars is thirty "
                              "dollars. On one G C, three times one hundred is three hundred dollars, plus fees and "
                              "any slippage."),
                 ]),
            dict(id="delivery", chapter="Cash vs physical delivery", kind="compare",
                 heading="Cash-settled vs physically delivered",
                 cols=["", "Cash-settled", "Physically delivered"],
                 rows=[["Examples", "Index futures and their micros", "Gold, silver, crude oil, and micros"],
                       ["At the end", "Gains and losses paid in cash", "Real metal or oil can change hands"],
                       ["What traders do", "Close or roll before expiry", "Close or roll well before delivery"]],
                 segs=[
                     dict(rows=0, say="Here's a big difference between today's contracts and the index futures."),
                     dict(rows=1, say="The index futures are cash-settled. Gold, silver and crude oil futures are "
                                      "physically delivered."),
                     dict(rows=2, say="Cash-settled means that at the end, only money changes hands. Physically "
                                      "delivered means the real metal or oil can change hands, through the exchange's "
                                      "delivery process."),
                     dict(rows=3, say="Traders who only want the price move close their position, or roll it to a "
                                      "later month, well before that delivery process begins."),
                     dict(rows=3, say="Many brokers set their own close-out deadlines before the exchange's delivery "
                                      "dates, and may close your position for you if you miss them. Never plan to "
                                      "take delivery. Check your broker's rules."),
                 ]),
            dict(id="months", chapter="Contract months", kind="cards", heading="Contract months", segs=[
                dict(say="Each of these markets has its own calendar of contract months.", show=None),
                dict(say="Stock index futures use four months a year: March, June, September and December.",
                     show="Index futures: Mar, Jun, Sep, Dec"),
                dict(say="Crude oil has a contract for each month. Trading in each one ends in the month before its "
                         "delivery month, so the active contract changes often.",
                     show="Crude: a contract for each month"),
                dict(say="Gold and silver have their own lists of months, and some months trade much more actively "
                         "than others.", show="Metals: their own calendars"),
                dict(say="When the active contract changes, its price can be different from the old one. Your chart "
                         "may suddenly look different, even though nothing happened in the market.",
                     show="A new contract can trade at a new price"),
                dict(say="The exact last trading days follow rules in each contract's specs. Check the product's "
                         "calendar on CME Group's site. We cover rolling in detail in a later lesson.",
                     show="Check each product's calendar on CME"),
            ]),
            dict(id="notional", chapter="What one contract controls", kind="cards", fixed=True,
                 heading="What one contract controls", segs=[
                     dict(say="How much does one contract control? Example prices only, not today's prices.",
                          show="EXAMPLE PRICES ONLY"),
                     dict(say="At an example gold price of two thousand dollars an ounce, one G C covers one "
                              "hundred ounces: two hundred thousand dollars of gold.",
                          show="GC: 100 oz × $2,000 = $200,000"),
                     dict(say="One M G C at the same example price covers twenty thousand dollars.",
                          show="MGC: 10 oz × $2,000 = $20,000"),
                     dict(say="At an example crude price of seventy dollars a barrel, one C L covers seventy "
                              "thousand dollars of oil, and one M C L covers seven thousand.",
                          show="CL: $70,000. MCL: $7,000."),
                     dict(say="The margin deposit is only a small part of that. That gap is the leverage, and it "
                              "works against you just as fast as for you.", show="Leverage cuts both ways"),
                 ]),
            dict(id="sizing", chapter="Sizing a crude trade", kind="flow", fixed=True,
                 heading="Sizing a crude trade (example)",
                 nodes=[("Budget", "Risk $60 max"), ("Stop", "$0.40 = 40 ticks"), ("CL", "40 × $10 = $400"),
                        ("MCL", "40 × $1 = $40"), ("Size", "1 MCL")],
                 segs=[
                     dict(upto=0, say="Let's size one crude oil trade. Example numbers only. Your plan allows a loss "
                                      "of at most sixty dollars."),
                     dict(upto=1, say="Your chart puts the stop forty cents per barrel from your entry. That's forty "
                                      "ticks."),
                     dict(upto=2, say="On one C L, forty ticks times ten dollars is four hundred dollars. Far too big "
                                      "for this plan."),
                     dict(upto=3, say="On one M C L, forty ticks times one dollar is forty dollars."),
                     dict(upto=4, say="One micro fits. Two would risk eighty dollars, over your limit. So the size is "
                                      "one M C L, plus fees."),
                     dict(upto=4, note="If one micro doesn't fit, the answer is no trade.",
                          say="And if even one micro were too big for your stop, the honest answer would be to skip "
                              "the trade."),
                 ]),
            dict(id="news", chapter="News and fast moves", kind="cards", heading="News and fast moves", segs=[
                dict(say="Metals and energy can move very fast, and that matters for your stops.", show=None),
                dict(say="Crude oil reacts to supply news. For example, U.S. government reports on crude "
                         "inventories are usually released on Wednesdays. Check the economic calendar.",
                     show="Crude: weekly inventory reports"),
                dict(say="Gold and silver often react to big economic news and interest rate news.",
                     show="Metals: economic and rate news"),
                dict(say="Around news, prices can jump past your stop, and your fill can be worse than planned. "
                         "You learned about slippage and gaps in the Start Here lessons.",
                     show="News can cause slippage and gaps"),
                dict(say="Many beginners simply stay flat, with no position, through big scheduled news.",
                     show="Many beginners stay flat through news"),
                dict(say="If you do hold through news, size smaller, so that a jump twice as far as your stop would "
                         "still be a loss you can accept.", show="Holding through news? Size smaller."),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes with these contracts.", show=None),
                dict(say="One: assuming every micro is one tenth. Silver's micro is one fifth.",
                     show="1. Assuming every micro is one tenth"),
                dict(say="Two: underestimating silver. Half a cent is twenty five dollars on the standard "
                         "contract.", show="2. Underestimating silver's size"),
                dict(say="Three: holding a delivered contract too close to its delivery dates, and being closed "
                         "out by the broker.", show="3. Holding too close to delivery"),
                dict(say="Four: trading crude oil right into a scheduled report without a plan.",
                     show="4. Trading into reports with no plan"),
                dict(say="Five: using the same stop distance on every market. Gold, silver and oil each move by "
                         "different amounts.", show="5. Same stop size on every market"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Gold moves $5 an ounce. What is that on one MGC (10 oz)?",
                          options=["$5", "$50", "$500"], answer=1, tag="MGC MATH"),
                     dict(text="What is the micro silver contract, compared with standard silver?",
                          options=["One tenth", "One fifth", "One half"], answer=1, tag="SILVER MICRO"),
                     dict(text="Crude oil moves $0.50. What is that on one CL (1,000 barrels)?",
                          options=["$50", "$500", "$5,000"], answer=1, tag="CL MATH"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Gold moves five dollars an ounce. What is that on one micro "
                             "gold contract of ten ounces? A, five dollars. B, fifty dollars. Or C, five hundred "
                             "dollars.",
                          "The answer is B, fifty dollars.",
                          "Five dollars times ten ounces is fifty dollars. On standard gold, one hundred ounces, it "
                          "would be five hundred.") +
                       _q(1, "Question two. How big is the micro silver contract, compared with standard silver? A, "
                             "one tenth. B, one fifth. Or C, one half.",
                          "The answer is B, one fifth.",
                          "Micro silver covers one thousand ounces, and standard silver covers five thousand. That's "
                          "one fifth.") +
                       _q(2, "Question three. Crude oil moves fifty cents per barrel. What is that on one standard "
                             "crude contract of one thousand barrels? A, fifty dollars. B, five hundred dollars. Or "
                             "C, five thousand dollars.",
                          "The answer is B, five hundred dollars.",
                          "Fifty cents times one thousand barrels is five hundred dollars. On micro crude it would be "
                          "fifty.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Metal and energy futures are priced per ounce or per barrel. The contract size is the "
                         "multiplier.", show="Price per unit × contract size"),
                dict(say="Gold: one hundred dollars per dollar move on G C, ten on M G C. Crude: one thousand on C "
                         "L, one hundred on M C L.", show="GC $100, MGC $10. CL $1,000, MCL $100."),
                dict(say="Silver is big: five thousand dollars per dollar move on S I. The micro is one fifth.",
                     show="SI $5,000 per $1. SIL is one fifth."),
                dict(say="These contracts are physically delivered. Traders close or roll well before delivery, and "
                         "brokers set deadlines.", show="Physically delivered: close or roll early"),
                dict(say="News moves these markets fast. Size from your stop, and check CME's specs.",
                     show="Respect news. Size from the stop."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Futures lesson, we pull it all together: multipliers, tick values and point "
                         "values, and one method that works for any contract.",
                     show="Next: Multipliers, Tick Values and Point Values"),
                dict(say="Every futures lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in futures lesson four.", show="See you in lesson 4"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-44  (topics 279, 280, 281)
    "a44_multipliers_tick_values_point": dict(
        code="A-44", track="A", topics=[279, 280, 281], playlist="Futures Trading",
        title="Multipliers, Tick Values and Point Values",
        titles=["Futures Multipliers, Tick Values and Point Values Explained (One Method for Every Contract)",
                "How to Calculate Futures Tick Value, Point Value and Position Size (Futures Lesson 4)",
                "Futures Math for Beginners: Multiplier, Tick Value, Point Value and Contract Size"],
        thumb=("FUTURES", "MATH", "TICK VALUE"), thumb_tag="FUTURES LESSON 4",
        thumb_setup="body_close", panel_tag="FUTURES\nlesson 4",
        level="Futures Trading - lesson 4", seo_setup=None,
        extra_tags=["futures multiplier explained", "how to calculate tick value", "futures point value",
                    "futures position size calculator", "futures contract math", "tick size vs tick value",
                    "notional value futures", "futures for beginners", "futures risk per trade"],
        hashtags=["#futurestrading", "#riskmanagement", "#positionsizing", "#learntotrade"],
        summary=("Lesson 4 of the Futures Trading playlist of the ShinobiMaster Trading Academy. One method that "
                 "works for any futures contract: the multiplier is the point value, tick value is tick size "
                 "times the multiplier, and your risk is stop distance times point value times contracts. "
                 "Worked example numbers on index, metal and energy contracts, turning dollars back into a "
                 "maximum stop, sizing a trade, mixing E-minis and micros, and dollars per one percent move. "
                 "Always check CME Group's contract pages. Futures carry high risk. Not financial advice."),
        objectives=["Multiplier, tick size, tick value and point value",
                    "Three formulas that work for every contract",
                    "Checking the formulas on real CME specs",
                    "Points to dollars, and dollars back to points",
                    "Position size, mixing E-minis and micros",
                    "Dollars per 1% move, mistakes, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("CME Group - Micro E-mini Nasdaq-100 contract specs",
                  "https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100.contractSpecs.html"),
                 ("CME Group - Micro E-mini S&P 500 contract specs",
                  "https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500.contractSpecs.html"),
                 ("CME Group - Example contract fact card (spec fields)",
                  "https://www.cmegroup.com/markets/equities/files/e-mini-sp-500-equal-weight-futures-fact-card.pdf"),
                 ("Barchart - Silver futures profile", "https://www.barchart.com/futures/quotes/SI*1/profile"),
                 ("Schwab - Crude oil futures", "https://www.schwab.com/futures/crude-oil-futures")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="body_close", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="In the last three lessons you met twelve different contracts, each with its own "
                              "numbers. You don't need to memorise them all. You need one method."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the Futures Trading playlist. Today is the maths lesson, and it's "
                              "the one that protects your account the most."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="You'll learn how multipliers, tick values and point values fit together, and how to "
                              "turn any stop into dollars, and any dollar budget into a position size."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, four words: multiplier, tick size, tick value and point value.",
                     show="Multiplier, tick size, tick value, point value"),
                dict(say="Then three short formulas that work on every futures contract, checked on real specs.",
                     show="Three formulas for every contract"),
                dict(say="Next, turning points into dollars, and dollars back into a maximum stop.",
                     show="Points to dollars, and back again"),
                dict(say="Then position size, mixing E-minis and micros, and dollars per one percent move.",
                     show="Sizing, mixing sizes, 1% moves"),
                dict(say="And finally, the common mistakes, a spec card routine, and a quiz.",
                     show="Mistakes, a routine, and a quiz"),
            ]),
            dict(id="words", chapter="Four words", kind="cards", heading="Four words", segs=[
                dict(say="Let's define the four words first, in plain English.", show=None),
                dict(say="The multiplier is the fixed dollar amount the exchange attaches to one full unit of price. "
                         "On many contract pages, it's shown as the contract unit.",
                     show="MULTIPLIER: dollars per one full unit of price"),
                dict(say="The tick size is the smallest step the price can take. CME lists it as the minimum price "
                         "fluctuation.", show="TICK SIZE: the smallest price step"),
                dict(say="The tick value is what one tick is worth in dollars, for one contract.",
                     show="TICK VALUE: dollars per tick, per contract"),
                dict(say="And the point value is what one full point, or one full dollar of price, is worth for one "
                         "contract.", show="POINT VALUE: dollars per full point"),
                dict(say="In the Start Here lessons you used these words on a made-up contract. Now we'll use them "
                         "on real ones.", show="Now on real contracts"),
            ]),
            dict(id="formulas", chapter="Three formulas", kind="flow", fixed=True,
                 heading="Three formulas for every contract",
                 nodes=[("Point value", "= the multiplier"), ("Tick value", "Tick size × multiplier"),
                        ("Ticks a point", "1 ÷ tick size"), ("Money", "Points × value × size")],
                 segs=[
                     dict(upto=0, say="Formula one. The point value equals the multiplier. If a contract is twenty "
                                      "dollars times the index, one point is twenty dollars."),
                     dict(upto=1, say="Formula two. The tick value equals the tick size times the multiplier. A "
                                      "quarter point times twenty dollars is five dollars."),
                     dict(upto=2, say="And a helper: the number of ticks in one point is one divided by the tick "
                                      "size. One divided by a quarter is four."),
                     dict(upto=3, say="Formula three. Profit or loss equals the points moved, times the point value, "
                                      "times the number of contracts. Then take away fees."),
                     dict(upto=3, note="Three formulas. Every contract. Check the specs first.",
                          say="That's the whole method. Every contract you trade, from index futures to gold and "
                              "oil, works the same way. Only the inputs change."),
                 ]),
            dict(id="master", chapter="The method on real specs", kind="compare", fixed=True,
                 heading="Tick value = tick size × multiplier",
                 cols=["", "Multiplier", "Tick size", "Tick value"],
                 rows=[["NQ", "$20", "0.25", "0.25 × $20 = $5"],
                       ["ES", "$50", "0.25", "0.25 × $50 = $12.50"],
                       ["YM", "$5", "1", "1 × $5 = $5"],
                       ["RTY", "$50", "0.10", "0.10 × $50 = $5"],
                       ["GC", "$100", "$0.10", "0.10 × $100 = $10"],
                       ["CL", "$1,000", "$0.01", "0.01 × $1,000 = $10"]],
                 segs=[
                     dict(rows=0, say="Let's check formula two on real contracts, using the CME specs at the time of "
                                      "recording."),
                     dict(rows=2, say="N Q: a quarter times twenty is five dollars. E S: a quarter times fifty is "
                                      "twelve dollars fifty."),
                     dict(rows=4, say="Y M: one times five is five dollars. R T Y: one tenth times fifty is also five "
                                      "dollars."),
                     dict(rows=5, say="Gold: ten cents times one hundred ounces is ten dollars."),
                     dict(rows=6, say="Crude oil: one cent times one thousand barrels is also ten dollars."),
                     dict(rows=6, say="Every single one matches the tick value on the exchange's page. If your "
                                      "maths ever disagrees with the official page, trust the page and find your "
                                      "mistake."),
                 ]),
            dict(id="silver", chapter="A tricky one: silver", kind="cards", fixed=True,
                 heading="A tricky one: silver", segs=[
                     dict(say="Now let's use the method on a contract with an unusual tick: standard silver, S I.",
                          show=None),
                     dict(say="The multiplier is five thousand, because the contract covers five thousand troy "
                              "ounces. So one full dollar is five thousand dollars.",
                          show="SI multiplier: 5,000 oz = $5,000 per $1"),
                     dict(say="The tick size is half a cent. Half a cent times five thousand is twenty five dollars "
                              "per tick.", show="0.005 × 5,000 = $25 per tick"),
                     dict(say="And one divided by half a cent is two hundred. So there are two hundred ticks in one "
                              "dollar of silver.", show="1 ÷ 0.005 = 200 ticks per $1"),
                     dict(say="The same method works on any contract. You just plug in the multiplier and the tick "
                              "size from the official page.", show="Same method, new inputs"),
                 ]),
            dict(id="ptsdollars", chapter="Points to dollars", kind="flow", fixed=True,
                 heading="Points to dollars (example)",
                 nodes=[("Trade", "Long 3 MES"), ("Move", "+6.5 points"), ("By points", "6.5 × $5 × 3"),
                        ("By ticks", "26 × $1.25 × 3"), ("Result", "+$97.50")],
                 segs=[
                     dict(upto=0, say="Now a worked example. Example numbers only. You're long three M E S contracts, "
                                      "at five dollars a point."),
                     dict(upto=1, say="Price moves six and a half points in your favour, and you close."),
                     dict(upto=2, say="By points: six and a half, times five dollars, times three contracts."),
                     dict(upto=3, say="Or by ticks: six and a half points is twenty six ticks. Twenty six times one "
                                      "dollar twenty five, times three."),
                     dict(upto=4, say="Both ways give ninety seven dollars and fifty cents, before fees."),
                     dict(upto=4, note="Work it out two ways. If they disagree, stop and check.",
                          say="Doing it two ways is a great habit. If the two answers don't match, you've made a "
                              "mistake somewhere, and it's much cheaper to find it now."),
                 ]),
            dict(id="dollarspts", chapter="Dollars back to points", kind="flow", fixed=True,
                 heading="Dollars back to points (example)",
                 nodes=[("Budget", "Risk $150"), ("Contract", "MES, $5 a point"), ("Size", "2 contracts"),
                        ("Per point", "$5 × 2 = $10"), ("Max stop", "$150 ÷ $10 = 15")],
                 segs=[
                     dict(upto=0, say="You can also run the maths backwards. Example numbers only. Your plan allows a "
                                      "loss of at most one hundred and fifty dollars."),
                     dict(upto=1, say="You're looking at M E S, five dollars a point."),
                     dict(upto=2, say="You're thinking of trading two contracts."),
                     dict(upto=3, say="Two contracts at five dollars a point is ten dollars per point, together."),
                     dict(upto=4, say="One hundred and fifty divided by ten is fifteen. So your stop can be at most "
                                      "fifteen points away, before fees and slippage."),
                     dict(upto=4, note="If the chart needs a wider stop, trade fewer contracts.",
                          say="Now compare that with the chart. If the chart says your stop really belongs twenty "
                              "points away, two contracts is too many. You trade one, or you skip it."),
                 ]),
            dict(id="size", chapter="Position size", kind="cards", fixed=True,
                 heading="Position size (example numbers)", segs=[
                     dict(say="Here's the full position size calculation, step by step. Example numbers only. Your "
                              "risk budget for this trade is two hundred dollars.", show="Example budget: $200"),
                     dict(say="The market is M N Q, at two dollars a point, and your chart puts the stop thirty "
                              "points from the entry.", show="MNQ, $2 a point. Stop: 30 points."),
                     dict(say="Thirty points times two dollars is sixty dollars of risk per contract.",
                          show="Risk per contract: 30 × $2 = $60"),
                     dict(say="Two hundred divided by sixty is three point three three.",
                          show="$200 ÷ $60 = 3.33"),
                     dict(say="You always round down, so the size is three contracts. Rounding up would break your "
                              "own limit.", show="Round DOWN: 3 contracts"),
                     dict(say="Three times sixty is a planned risk of one hundred and eighty dollars, plus fees and "
                              "any slippage.", show="Planned risk: $180, plus fees and slippage"),
                 ]),
            dict(id="mixing", chapter="Mixing E-minis and micros", kind="cards", fixed=True,
                 heading="Mixing E-minis and micros", segs=[
                     dict(say="Some traders hold an E-mini and some micros on the same market. Here's how to add it "
                              "up. Example numbers only.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Say you hold one N Q, at twenty dollars a point, and three M N Q, at two dollars a "
                              "point each.", show="1 NQ + 3 MNQ"),
                     dict(say="Twenty dollars plus three times two dollars is twenty six dollars per point, in "
                              "total.", show="$20 + 3 × $2 = $26 per point"),
                     dict(say="That's the same as thirteen micros. Ten for the E-mini, plus three.",
                          show="= 13 micro-equivalents"),
                     dict(say="Always add up your total dollars per point across everything you hold on one market. "
                              "That's your real exposure.", show="Add up total dollars per point"),
                     dict(say="The same goes for related markets. Long N Q and long E S at the same time is mostly one "
                              "bet on U.S. stocks rising, so add those dollars together when you think about risk.",
                          show="Related markets: count them together"),
                 ]),
            dict(id="grid", chapter="Prices sit on a tick grid", kind="cards", fixed=True,
                 heading="Prices sit on a tick grid", segs=[
                     dict(say="Here's a detail that trips up beginners when they place orders.", show=None),
                     dict(say="Prices can only sit on the tick grid. On N Q, every price is a multiple of a quarter "
                              "point. There's no such thing as a stop twelve point six points away.",
                          show="NQ prices: multiples of 0.25 only"),
                     dict(say="So you choose twelve and a half points, which is fifty ticks, or twelve and three "
                              "quarters, which is fifty one ticks.", show="12.5 pts = 50 ticks. 12.75 = 51 ticks."),
                     dict(say="When you calculate risk, use the real stop price you will actually enter, rounded to "
                              "the tick grid.", show="Use the real, rounded stop price"),
                     dict(say="On contracts with tiny ticks, like crude oil, this matters less. On whole point "
                              "ticks, like the Dow, it matters more.", show="Bigger ticks, bigger rounding"),
                 ]),
            dict(id="onepct", chapter="Dollars per 1% move", kind="compare", fixed=True,
                 heading="A 1% move (example levels)",
                 cols=["", "Points", "E-mini", "Micro"],
                 rows=[["Nasdaq-100 at 20,000", "200", "NQ: $4,000", "MNQ: $400"],
                       ["S&P 500 at 6,000", "60", "ES: $3,000", "MES: $300"],
                       ["Dow at 40,000", "400", "YM: $2,000", "MYM: $200"],
                       ["Russell at 2,000", "20", "RTY: $1,000", "M2K: $100"]],
                 segs=[
                     dict(rows=0, say="One more way to see size: what is a one percent move worth? Example index levels "
                                      "only, not today's prices."),
                     dict(rows=1, say="At an example Nasdaq-100 level of twenty thousand, one percent is two hundred "
                                      "points. That's four thousand dollars on N Q, four hundred on M N Q."),
                     dict(rows=2, say="At an example S&P level of six thousand, one percent is sixty points: three "
                                      "thousand dollars on E S, three hundred on M E S."),
                     dict(rows=3, say="At an example Dow level of forty thousand, one percent is four hundred points: "
                                      "two thousand dollars on Y M, two hundred on M Y M."),
                     dict(rows=4, say="And at an example Russell level of two thousand, one percent is twenty points: "
                                      "one thousand dollars on R T Y, one hundred on M 2 K."),
                     dict(rows=4, say="Index moves of one percent or more in a single day do happen. Ask yourself "
                                      "honestly whether your account could take that move against you."),
                 ]),
            dict(id="specs", chapter="Reading a spec page", kind="cards", heading="Reading a spec page", segs=[
                dict(say="Where do the inputs come from? The contract specs page on CME Group's website.", show=None),
                dict(say="Look for the contract unit. That gives you the multiplier, like twenty dollars times the "
                         "index, or one hundred troy ounces.", show="CONTRACT UNIT → the multiplier"),
                dict(say="Look for the minimum price fluctuation. That gives you the tick size, and often the tick "
                         "value too.", show="MINIMUM PRICE FLUCTUATION → the tick"),
                dict(say="Some pages list a different, smaller tick for special order types, like calendar spreads. "
                         "For a normal buy or sell, use the outright tick.", show="Use the OUTRIGHT tick"),
                dict(say="Then check your platform's contract details match. If they ever disagree, ask your broker "
                         "before you trade.", show="Platform and CME should match"),
                dict(say="Many platforms also show your open profit or loss in dollars. Use that to check your own "
                         "maths on a demo account, until the two always agree.", show="Check your maths on a demo"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the maths mistakes that cost futures traders the most.", show=None),
                dict(say="One: mixing up tick value and point value, and being off by four, ten, or even two "
                         "hundred times.", show="1. Tick value vs point value"),
                dict(say="Two: forgetting the number of contracts. Three contracts means three times the risk.",
                     show="2. Forgetting the contract count"),
                dict(say="Three: rounding the position size up instead of down.", show="3. Rounding size up"),
                dict(say="Four: adding micros on top of an E-mini without adding up the total dollars per point.",
                     show="4. Not adding up total exposure"),
                dict(say="Five: doing the maths after the trade is open. Always do it before you click.",
                     show="5. Doing the maths after entry"),
            ]),
            dict(id="routine", chapter="Your spec card", kind="flow", heading="Make a spec card",
                 nodes=[("Contract", "Symbol and name"), ("Unit", "The multiplier"),
                        ("Tick", "Size and value"), ("Check", "Do the formula"), ("Use it", "Before every trade")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine. For every market you trade, make a small spec card. "
                                      "Write the symbol and the full name."),
                     dict(upto=1, say="Write the multiplier, from the contract unit on the official page."),
                     dict(upto=2, say="Write the tick size and the tick value."),
                     dict(upto=3, say="Check the formula: tick size times multiplier must equal the tick value. If it "
                                      "doesn't, find out why before you trade."),
                     dict(upto=4, say="Then keep the card next to your screen, and use it to turn every stop into "
                                      "dollars before every trade."),
                     dict(upto=4, note="Re-check your cards every few months: specs can change.",
                          say="And re-check your cards against the official page every few months. Exchanges can "
                              "change contract details."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A contract is $50 × the index, tick size 0.10. What is the tick value?",
                          options=["$0.50", "$5", "$50"], answer=1, tag="TICK VALUE"),
                     dict(text="Budget $150. Two MES at $5 a point. What is the widest stop allowed?",
                          options=["15 points", "30 points", "75 points"], answer=0, tag="MAX STOP"),
                     dict(text="Risk per contract $60, budget $200. How many contracts?",
                          options=["3", "4", "33"], answer=0, tag="POSITION SIZE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A contract is fifty dollars times the index, with a tick size "
                             "of one tenth of a point. What is the tick value? A, fifty cents. B, five dollars. Or C, "
                             "fifty dollars.",
                          "The answer is B, five dollars.",
                          "Tick value is tick size times multiplier. One tenth times fifty dollars is five dollars. "
                          "That's the E-mini Russell.") +
                       _q(1, "Question two. Your budget is one hundred and fifty dollars, and you plan to trade two M E "
                             "S contracts at five dollars a point. What's the widest stop allowed, before fees? A, "
                             "fifteen points. B, thirty points. Or C, seventy five points.",
                          "The answer is A, fifteen points.",
                          "Two contracts at five dollars is ten dollars per point. One hundred and fifty divided by "
                          "ten is fifteen points.") +
                       _q(2, "Question three. Your risk per contract is sixty dollars, and your budget is two hundred "
                             "dollars. How many contracts? A, three. B, four. Or C, thirty three.",
                          "The answer is A, three.",
                          "Two hundred divided by sixty is three point three three. Always round down, so three "
                          "contracts, risking one hundred and eighty dollars.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The point value equals the multiplier, from the contract unit.",
                     show="Point value = the multiplier"),
                dict(say="The tick value equals the tick size times the multiplier.",
                     show="Tick value = tick size × multiplier"),
                dict(say="Profit or loss is points, times point value, times contracts, minus fees.",
                     show="P&L = points × value × contracts − fees"),
                dict(say="Size from the stop: budget divided by risk per contract, always rounded down.",
                     show="Size = budget ÷ risk per contract, round down"),
                dict(say="Add up total dollars per point, and check your inputs on CME Group's pages.",
                     show="Know your total $ per point"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Futures lesson, we look at time: expiration, rolling to the next contract, and "
                         "why continuous charts can show gaps that never really happened.",
                     show="Next: Expiration, Rollover, Continuous Charts"),
                dict(say="Every futures lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in futures lesson five.", show="See you in lesson 5"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-45  (topics 282, 283, 284)
    "a45_expiration_rollover_continuous_charts": dict(
        code="A-45", track="A", topics=[282, 283, 284], playlist="Futures Trading",
        title="Expiration, Rollover and Continuous Charts",
        titles=["Futures Expiration, Rollover and Continuous Charts Explained for Beginners",
                "How Futures Rollover Works: Roll Dates, Front Month and Fake Gaps (Futures Lesson 5)",
                "Why Futures Charts Show Fake Gaps: Back-Adjusted vs Unadjusted Continuous Contracts"],
        thumb=("EXPIRY", "& ROLLOVER", "EXPLAINED"), thumb_tag="FUTURES LESSON 5",
        thumb_setup="structure", panel_tag="FUTURES\nlesson 5",
        level="Futures Trading - lesson 5", seo_setup=None,
        extra_tags=["futures rollover explained", "futures expiration explained", "futures roll date",
                    "front month futures", "continuous futures chart", "back adjusted futures chart",
                    "futures month codes", "third friday expiration", "futures for beginners"],
        hashtags=["#futurestrading", "#rollover", "#tradingforbeginners", "#learntotrade"],
        summary=("Lesson 5 of the Futures Trading playlist of the ShinobiMaster Trading Academy. Learn why futures "
                 "expire, how month codes work, when equity index futures expire and roll according to CME "
                 "Group, what the front month and the next month are, how to roll a position, how commodity "
                 "expiries differ, and why continuous charts can show fake gaps, with back-adjusted and "
                 "unadjusted charts explained using example numbers. Dates and rules can change, so always "
                 "check CME's calendars. Futures carry high risk. Not financial advice."),
        objectives=["Why futures expire, and how month codes work",
                    "Equity index expiry and CME's roll date rule",
                    "Front month vs next month, and how to roll",
                    "How commodity expiries and delivery differ",
                    "Continuous charts and the fake roll gap",
                    "Back-adjusted vs unadjusted, a checklist, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("CME Group - Equity index roll dates", "https://www.cmegroup.com/trading/equity-index/rolldates.html"),
                 ("CME Group - Understanding contract trading codes",
                  "https://www.cmegroup.com/education/courses/introduction-to-futures/understanding-contract-trading-codes"),
                 ("CME Group - Introduction to E-mini Russell 2000 futures",
                  "https://www.cmegroup.com/education/courses/learn-about-e-mini-russell-2000-futures/introduction-to-e-mini-russell-2000"),
                 ("Barchart - Crude oil futures profile (last trading day)",
                  "https://www.barchart.com/futures/quotes/CLH27/profile"),
                 ("Interactive Brokers - Physical delivery rules",
                  "https://www.interactivebrokers.ca/en/trading/marginRequirements/physicalDeliveryLiquidationRules.php"),
                 ("TradingView - Back-adjustment for continuous futures",
                  "https://www.tradingview.com/support/solutions/43000685266/")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="structure", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="You open your futures chart and see a big jump overnight. You check the news, and "
                              "nothing happened. The jump may not be a real move at all. It may be the roll."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the Futures Trading playlist. Every futures contract has an end "
                              "date, and that changes how you trade it and how you read its charts."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Today: expiration, rolling to the next contract, and continuous charts, including "
                              "why they can show gaps that never really traded."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why futures expire, and how to read the month codes in their symbols.",
                     show="Why futures expire, and month codes"),
                dict(say="Then when stock index futures expire, and CME's roll date rule.",
                     show="Index expiry and the roll date"),
                dict(say="Next, front month versus next month, and how rolling a position works.",
                     show="Front month, next month, rolling"),
                dict(say="Then how commodity expiries differ, because of physical delivery.",
                     show="Commodity expiries and delivery"),
                dict(say="And finally, continuous charts, fake gaps, back-adjustment, a checklist and a quiz.",
                     show="Continuous charts, fake gaps, and a quiz"),
            ]),
            dict(id="why", chapter="Why futures expire", kind="cards", heading="Why futures expire", segs=[
                dict(say="Remember, a futures contract is an agreement about a date in the future. So every "
                         "contract has a last day.", show="Every contract has a last day"),
                dict(say="At any time, several contract months trade side by side. For example, a nearby month, "
                         "and one or more later months.", show="Several months trade at the same time"),
                dict(say="Each month is a separate contract, with its own price. The prices are usually close, but "
                         "rarely exactly the same.", show="Each month: its own contract, its own price"),
                dict(say="Most traders never hold a contract to its last day. They close it, or move to a later "
                         "month before it ends. That move is called rolling.",
                     show="ROLLING: moving to a later month"),
                dict(say="This matters for risk. A position you forget about near expiry can be settled, or closed "
                         "by your broker, at a time you didn't choose.",
                     show="⚠  Forgotten positions near expiry"),
            ]),
            dict(id="codes", chapter="Month codes", kind="compare", fixed=True,
                 heading="Month codes (quarterly months)",
                 cols=["", "Month", "Code letter", "Example symbol"],
                 rows=[["1st quarter", "March", "H", "ES + H + year digit"],
                       ["2nd quarter", "June", "M", "ES + M + year digit"],
                       ["3rd quarter", "September", "U", "ES + U + year digit"],
                       ["4th quarter", "December", "Z", "ES + Z + year digit"]],
                 segs=[
                     dict(rows=0, say="Futures symbols include a code for the month. CME's guide uses this format: "
                                      "the product code, then a month letter, then the last digit of the year."),
                     dict(rows=1, say="March is H. So a March E S contract is E S, then H, then the year digit."),
                     dict(rows=2, say="June is M."),
                     dict(rows=3, say="September is U."),
                     dict(rows=4, say="And December is Z. Those four are the stock index months."),
                     dict(rows=4, say="All twelve letters, from January to December, are F, G, H, J, K, M, N, Q, U, "
                                      "V, X and Z. Platforms can show symbols a little differently, so check yours."),
                 ]),
            dict(id="index", chapter="Index futures expiry", kind="cards", fixed=True,
                 heading="Index futures expiry", segs=[
                     dict(say="Now the stock index futures from the earlier lessons: the Nasdaq, S&P, Dow and "
                              "Russell contracts and their micros.", show=None),
                     dict(say="They are quarterly contracts: March, June, September and December.",
                          show="Quarterly: Mar, Jun, Sep, Dec"),
                     dict(say="The micros follow the same calendar as their E-minis. So M N Q and N Q expire on the "
                              "same day, and roll at the same time.",
                          show="Micros: same calendar as the E-minis"),
                     dict(say="They expire on the third Friday of the contract month. Being cash-settled, the final "
                              "price is based on the index's opening value that morning.",
                          show="Expiry: the third Friday of the month"),
                     dict(say="When that Friday is an exchange holiday, the date can move. CME's own calendar has "
                              "shown an expiry on a Thursday for that reason.", show="Holidays can move the date"),
                     dict(say="So never work it out from memory alone. Check CME Group's calendar for the exact "
                              "dates.", show="Check CME's calendar for exact dates"),
                 ]),
            dict(id="rolldate", chapter="Finding the roll date", kind="flow", fixed=True,
                 heading="Finding the roll date (example)",
                 nodes=[("Month", "Starts on a Wed"), ("Fridays", "3rd, 10th, 17th"), ("3rd Friday", "The 17th"),
                        ("Roll date", "Monday the 13th"), ("After", "Next month leads")],
                 segs=[
                     dict(upto=0, say="CME Group says the equity roll date is the Monday before the third Friday of "
                                      "the expiration month. Let's find it, in an example month that starts on a "
                                      "Wednesday."),
                     dict(upto=1, say="The Fridays fall on the third, the tenth and the seventeenth."),
                     dict(upto=2, say="So the third Friday, the expiry day, is the seventeenth."),
                     dict(upto=3, say="The Monday before it is the thirteenth. That's the roll date."),
                     dict(upto=4, say="After the roll date, CME says it's customary to treat the next contract as the "
                                      "lead month, because the expiring one will soon stop trading and becomes less "
                                      "liquid."),
                     dict(upto=4, note="CME also notes traders can roll at any time they choose.",
                          say="CME also notes that traders can roll whenever they choose. The roll date is a common "
                              "reference point, not a deadline."),
                 ]),
            dict(id="front", chapter="Front month vs next", kind="compare",
                 heading="Front month vs next month",
                 cols=["", "Front month", "Next month"],
                 rows=[["What it is", "The nearest expiry", "The one after it"],
                       ["Before the roll", "Usually the most active", "Activity starts to grow"],
                       ["After the roll", "Activity fades fast", "Becomes the lead month"],
                       ["Near expiry", "Thinner trading, can be wider spreads", "Where most traders are"]],
                 segs=[
                     dict(rows=0, say="Two words you'll hear a lot: the front month and the next month."),
                     dict(rows=1, say="The front month is the contract with the nearest expiry. The next month is the "
                                      "one after it."),
                     dict(rows=2, say="Most of the time, the front month is where most of the trading happens. As the "
                                      "roll gets closer, activity in the next month starts to grow."),
                     dict(rows=3, say="Around the roll date, traders move across. Activity in the old contract fades "
                                      "fast, and the next month becomes the lead month."),
                     dict(rows=4, say="Close to expiry, the old contract can have thinner trading and wider spreads. "
                                      "That's one more reason most traders move before the very end."),
                 ]),
            dict(id="rolling", chapter="Rolling a position", kind="flow", fixed=True,
                 heading="Rolling a position (example)",
                 nodes=[("Hold", "Long 1 MES, front"), ("Close", "Sell the front"), ("Open", "Buy the next"),
                        ("Price gap", "Next is 1.50 higher"), ("Adjust", "Move stop +1.50")],
                 segs=[
                     dict(upto=0, say="Say you're holding one long M E S in the front month, and you want to keep the "
                                      "position after the roll. Example numbers only."),
                     dict(upto=1, say="Rolling means two trades. First, you close the front month contract, by "
                                      "selling it."),
                     dict(upto=2, say="Then you open the same position in the next month, by buying it. Some "
                                      "platforms let you do both at once with a spread order."),
                     dict(upto=3, say="In this example, the next month trades one point five zero higher than the "
                                      "front month, at the same moment. That difference is normal."),
                     dict(upto=4, say="So your stop and your target must move up by the same one point five zero. A "
                                      "stop at ninety five in the old contract becomes ninety six point five zero "
                                      "in the new one."),
                     dict(upto=4, note="Two trades means two sets of fees, and two fills.",
                          say="Remember, rolling is two trades, so it means two sets of fees and possible slippage on "
                              "both. Check how your broker handles it."),
                 ]),
            dict(id="commod", chapter="Commodity expiries", kind="cards", fixed=True,
                 heading="Commodity expiries", segs=[
                     dict(say="Commodity futures work differently, because most are physically delivered.",
                          show=None),
                     dict(say="Crude oil lists a contract for every month. Trading in each one ends in the month "
                              "before its delivery month, usually three business days before the twenty fifth, "
                              "under the current rule.", show="Crude: ends in the month BEFORE delivery"),
                     dict(say="Gold and silver have their own month lists and their own rules. Each contract's specs "
                              "spell them out.", show="Metals: their own months and rules"),
                     dict(say="Physically delivered contracts have a first notice day: roughly, when the delivery "
                              "process can begin. Brokers often set close-out deadlines before it.",
                          show="FIRST NOTICE DAY: delivery can begin"),
                     dict(say="If you miss your broker's deadline, they may close your position for you. Never plan "
                              "to take delivery. Check CME's calendar and your broker's rules.",
                          show="Miss the deadline: broker may close you out"),
                 ]),
            dict(id="continuous", chapter="Continuous charts", kind="cards", heading="Continuous charts", segs=[
                dict(say="Now the charts. One contract only lives a few months. But traders want to see years of "
                         "price history on one chart.", show="One contract only lives for months"),
                dict(say="So charting platforms build a continuous chart. They stitch contracts together: the front "
                         "month, then the next one, then the next.", show="CONTINUOUS: contracts stitched together"),
                dict(say="It looks like one long, smooth market. But it's really many different contracts, joined "
                         "at each roll.", show="Many contracts, joined at each roll"),
                dict(say="And because each month has its own price, the join can leave a step in the chart.",
                     show="The join can leave a step"),
                dict(say="Platforms can switch contracts at different moments, so two platforms may show the step "
                         "on different days. Check your platform's settings and help pages.",
                     show="Switch rules differ: check your platform"),
            ]),
            dict(id="fakegap", chapter="The fake gap", kind="pattern", fixed=True,
                 heading="The fake gap at the roll",
                 path=[[0, 0.32], [3, 0.38], [6, 0.33], [9, 0.41], [12, 0.37], [15, 0.43], [16, 0.62, "gap"],
                       [19, 0.67], [22, 0.61], [25, 0.70], [28, 0.66]], noise=0.02,
                 marks=[dict(kind="hline", y=0.43, label="OLD CONTRACT", color="muted", dashed=True, x0=9.5, x1=16.5,
                             phase=2),
                        dict(kind="arrow", at=16, where="low", text="ROLL: NEW CONTRACT", dx=6, dy=0.2,
                             color="accent", phase=2),
                        dict(kind="measure", x=7, y0=0.43, y1=0.62, label="ROLL GAP", phase=3)],
                 segs=[
                     dict(upto=16, phase=1, label="UNADJUSTED CONTINUOUS CHART",
                          say="Here's an illustrative continuous chart, without any adjustment. Up to here, it shows "
                              "the old front month contract."),
                     dict(upto=17, phase=2, label="UNADJUSTED CONTINUOUS CHART",
                          say="At the roll, the chart switches to the next contract. That contract was already "
                              "trading at a higher price."),
                     dict(upto=29, phase=3, label="UNADJUSTED CONTINUOUS CHART",
                          say="So the chart shows a jump. But nobody traded through that gap. It's just the "
                              "difference between two contracts, not a real move in the market."),
                     dict(upto=29, phase=3, label="UNADJUSTED CONTINUOUS CHART",
                          say="If you treat that step as a real gap, or draw levels across it, you'll read the chart "
                              "wrongly. Some rolls step up, others step down."),
                 ]),
            dict(id="adjusted", chapter="Back-adjusted or not", kind="compare",
                 heading="Two kinds of continuous chart",
                 cols=["", "Unadjusted", "Back-adjusted"],
                 rows=[["Prices shown", "The real prices that traded", "Older prices shifted at each roll"],
                       ["Roll gaps", "Visible as steps", "Removed"],
                       ["Old levels", "Match old trade prices", "Don't match old trade prices"],
                       ["Often used for", "Recent levels, real fills", "Long-term charts, indicators, tests"]],
                 segs=[
                     dict(rows=0, say="Many platforms offer two versions of a continuous chart. They're described "
                                      "here in general terms. Check your own platform's help pages."),
                     dict(rows=1, say="An unadjusted chart shows the real prices each contract traded at. A "
                                      "back-adjusted chart shifts all the older prices at each roll."),
                     dict(rows=2, say="So on the unadjusted chart, roll gaps show up as steps. On the back-adjusted "
                                      "chart, they're removed."),
                     dict(rows=3, say="The cost of back-adjusting: older prices on the chart are no longer the prices "
                                      "that actually traded back then."),
                     dict(rows=4, say="Traders often use unadjusted data for recent levels and real fills, and "
                                      "back-adjusted data for long-term charts, indicators and testing ideas."),
                 ]),
            dict(id="backex", chapter="Back-adjusting, by numbers", kind="cards", fixed=True,
                 heading="Back-adjusting, by numbers", segs=[
                     dict(say="Here's how one simple back-adjustment works. Example numbers only.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="At the roll, the old contract closes at one hundred, and the new contract is at one "
                              "hundred and one point five zero. The difference is one point five zero.",
                          show="Old 100.00, new 101.50: difference 1.50"),
                     dict(say="The platform adds one point five zero to every older bar. So an old support level "
                              "that really traded at ninety five now shows as ninety six point five zero.",
                          show="Old level 95.00 → shown as 96.50"),
                     dict(say="At the next roll, say the difference is zero point seven five. Now that same old "
                              "level shows as ninety seven point two five.", show="Next roll +0.75 → shown as 97.25"),
                     dict(say="The shape of the chart stays honest, but the old numbers drift further from real "
                              "trade prices with every roll.", show="Shape kept. Old numbers drift."),
                 ]),
            dict(id="checklist", chapter="Roll week checklist", kind="flow", heading="Roll week checklist",
                 nodes=[("Dates", "Expiry and roll"), ("Chart", "Which contract?"), ("Ticket", "Right month?"),
                        ("Levels", "Shift by the gap"), ("Delivery", "Close early")],
                 segs=[
                     dict(upto=0, say="Here's a checklist for every roll. First, know the expiry date and the roll "
                                      "date for your market, from CME's calendar."),
                     dict(upto=1, say="Second, check which contract your chart is showing: a single month, or a "
                                      "continuous chart, adjusted or not."),
                     dict(upto=2, say="Third, check that your order ticket is on the contract month you mean to "
                                      "trade. Chart and ticket must match."),
                     dict(upto=3, say="Fourth, if you roll a position or carry levels across, shift them by the "
                                      "difference between the two contracts."),
                     dict(upto=4, say="And fifth, on physically delivered contracts, be out well before your broker's "
                                      "close-out deadline."),
                     dict(upto=4, note="Chart, ticket and levels must all be on the same contract.",
                          say="Most roll mistakes come from one thing: the chart, the order ticket and your levels "
                              "are not on the same contract."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common expiry and roll mistakes.", show=None),
                dict(say="One: trading the old contract after the roll, in thin trading, without meaning to.",
                     show="1. Trading the old month by accident"),
                dict(say="Two: treating a roll gap on a continuous chart as a real price gap.",
                     show="2. Reading a roll gap as a real gap"),
                dict(say="Three: rolling a position but leaving the stop at the old contract's price.",
                     show="3. Not shifting the stop after a roll"),
                dict(say="Four: holding a physically delivered contract too close to its delivery dates.",
                     show="4. Holding too close to delivery"),
                dict(say="Five: working out dates from memory instead of the exchange calendar.",
                     show="5. Dates from memory, not the calendar"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="According to CME, when is the equity index roll date?",
                          options=["The 1st of the month", "Monday before the 3rd Friday", "The last Friday"],
                          answer=1, tag="ROLL DATE"),
                     dict(text="A continuous chart jumps at the roll, with no news. What is it most likely?",
                          options=["A real crash", "A roll gap between contracts", "A data error"], answer=1,
                          tag="FAKE GAP?"),
                     dict(text="You roll; the next month is 1.50 higher. Old stop 95.00. New stop?",
                          options=["95.00", "93.50", "96.50"], answer=2, tag="SHIFT THE STOP"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. According to CME Group, when is the roll date for equity index "
                             "futures? A, the first day of the month. B, the Monday before the third Friday of the "
                             "expiration month. Or C, the last Friday of the month.",
                          "The answer is B, the Monday before the third Friday.",
                          "After that date, the next contract is customarily treated as the lead month. Traders can "
                          "still roll at any time they choose.") +
                       _q(1, "Question two. Your continuous chart shows a big jump at the roll, and there was no news. "
                             "What is it most likely? A, a real crash. B, a roll gap between two contracts. Or C, a "
                             "data error.",
                          "The answer is B, a roll gap between two contracts.",
                          "Different months trade at different prices. An unadjusted continuous chart shows that "
                          "difference as a step that never really traded.") +
                       _q(2, "Question three. You roll a long position, and the next month trades one point five zero "
                             "higher. Your old stop was at ninety five. Where is the matching new stop? A, ninety "
                             "five. B, ninety three point five zero. Or C, ninety six point five zero.",
                          "The answer is C, ninety six point five zero.",
                          "Shift the stop by the same difference as the contracts: ninety five plus one point five "
                          "zero is ninety six point five zero.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Every futures contract expires. Month codes, like H, M, U and Z, tell you which month you "
                         "hold.", show="Every contract expires. Know the month code."),
                dict(say="Equity index futures expire on the third Friday of March, June, September and December. "
                         "CME's roll date is the Monday before.", show="3rd Friday expiry. Roll: the Monday before."),
                dict(say="Rolling means closing one month and opening the next. Shift your stops by the difference.",
                     show="Roll = close one, open the next"),
                dict(say="Physically delivered contracts need you out before your broker's deadline.",
                     show="Delivered contracts: out before the deadline"),
                dict(say="Continuous charts are stitched. Unadjusted ones show roll gaps. Back-adjusted ones shift "
                         "old prices.", show="Continuous charts: roll gaps or shifted prices"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Futures lesson, we look at margin in depth: initial, maintenance and intraday "
                         "margin, and what happens when your account runs short.",
                     show="Next: Futures Margin: Initial, Maintenance, Intraday"),
                dict(say="Every futures lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in futures lesson six.", show="See you in lesson 6"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-46  (topics 285, 286, 287)
    "a46_futures_margin_initial_maintenance": dict(
        code="A-46", track="A", topics=[285, 286, 287], playlist="Futures Trading",
        title="Futures Margin: Initial, Maintenance, Intraday",
        titles=["Futures Margin Explained: Initial, Maintenance and Intraday Margin for Beginners",
                "How Futures Margin Works: Performance Bonds, Day Trading Margin and Margin Calls (Lesson 6)",
                "Futures Day Trading Margin vs Overnight Margin: The Trap Beginners Miss"],
        thumb=("FUTURES", "MARGIN", "EXPLAINED"), thumb_tag="FUTURES LESSON 6",
        thumb_setup="fakeout", panel_tag="FUTURES\nlesson 6",
        level="Futures Trading - lesson 6", seo_setup=None,
        extra_tags=["futures margin explained", "initial margin vs maintenance margin", "intraday margin futures",
                    "day trading margin futures", "performance bond futures", "futures margin call",
                    "mark to market futures", "futures liquidation risk", "futures for beginners"],
        hashtags=["#futurestrading", "#margin", "#riskmanagement", "#learntotrade"],
        summary=("Lesson 6 of the Futures Trading playlist of the ShinobiMaster Trading Academy. Learn what futures "
                 "margin really is (a performance bond, not a down payment), who sets it, the difference between "
                 "initial, maintenance and broker-set intraday margin, how daily mark-to-market works, the day "
                 "margin trap at the overnight cut-off, and why trading with only the minimum margin leads to "
                 "margin calls and liquidation. All margin numbers are made-up example numbers: real "
                 "requirements change often, so check CME Group and your broker. Futures carry high risk. "
                 "Not financial advice."),
        objectives=["Margin as a performance bond, not a down payment",
                    "Who sets margin: CME Clearing and your broker",
                    "Initial, maintenance and intraday margin",
                    "Daily mark-to-market, with example numbers",
                    "The day margin trap and the minimum margin trap",
                    "Liquidation risk, a margin plan, and a quiz"],
        facts_checked="2026-12-03",
        sources=[("CME Group - Performance bonds / margins",
                  "https://www.cmegroup.com/solutions/risk-management/performance-bonds-margins.html"),
                 ("CME Group - Margin: know what's needed",
                  "https://www.cmegroup.com/education/courses/introduction-to-futures/margin-know-what-is-needed"),
                 ("CME Group - Mark-to-market",
                  "https://www.cmegroup.com/education/courses/introduction-to-futures/mark-to-market"),
                 ("CME Group - Money calculations for futures (PDF)",
                  "https://www.cmegroup.com/clearing/files/CME-Money-Calculations-Futures-and-Options.pdf")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="fakeout", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="In the morning, your broker lets you open a futures trade with a small deposit. By "
                              "the end of the day, that same trade can need several times more. If you don't know "
                              "that, the broker may close it for you."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to the Futures Trading playlist. In the Start Here lessons you met "
                              "margin calls. Today we go deeper into how futures margin really works."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="You'll learn who sets margin, the three margin levels, how gains and losses are "
                              "settled every day, and the two margin traps that catch new futures traders."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what futures margin really is: a performance bond, not a down payment.",
                     show="Margin = a performance bond"),
                dict(say="Then who sets it: the exchange's clearing house, and your broker.",
                     show="Who sets margin"),
                dict(say="Next, initial, maintenance and intraday margin, and how they differ.",
                     show="Initial, maintenance and intraday margin"),
                dict(say="Then daily mark-to-market, and the two traps: the day margin trap and the minimum margin "
                         "trap.", show="Mark-to-market and two margin traps"),
                dict(say="And finally, liquidation risk, a simple margin plan, and a quiz.",
                     show="Liquidation risk, a plan, and a quiz"),
            ]),
            dict(id="riskfirst", chapter="Risk first", kind="cards", heading="Risk first", segs=[
                dict(say="This is education, not financial advice.", show="Education, not financial advice"),
                dict(say="Every margin number in this lesson is a made-up example. Real margin requirements differ "
                         "by product and broker, and they change often.", show="EXAMPLE margin numbers only"),
                dict(say="Always check CME Group's margin pages and your broker's current requirements before you "
                         "trade.", show="Check CME and your broker for real numbers"),
                dict(say="And the most important fact of all: with futures, you can lose more than the money in "
                         "your account.", show="⚠  You can lose more than your account"),
            ]),
            dict(id="bond", chapter="A performance bond", kind="cards", fixed=True,
                 heading="Margin is a performance bond", segs=[
                     dict(say="CME Group calls futures margin a performance bond. That name tells you what it is.",
                          show="CME's name: PERFORMANCE BOND"),
                     dict(say="It's money you deposit and keep with your broker, as a promise that you can cover "
                              "losses. It's a good faith deposit, not a fee.",
                          show="A good faith deposit to cover losses"),
                     dict(say="It is not a down payment, as with buying shares on margin. Nothing is borrowed, and "
                              "you don't own any of the underlying.", show="Not a down payment. Nothing borrowed."),
                     dict(say="CME's education pages say futures margin is typically about three to twelve percent "
                              "of the contract's value. Check the current levels for your product.",
                          show="Typically ~3-12% of contract value (CME)"),
                     dict(say="That small percentage is exactly why futures are so leveraged.",
                          show="Small deposit = high leverage"),
                 ]),
            dict(id="who", chapter="Who sets margin", kind="compare",
                 heading="Who sets margin",
                 cols=["", "What they set", "Can it change?"],
                 rows=[["CME Clearing", "Exchange initial and maintenance", "Yes, often with volatility"],
                       ["Your broker", "Its own levels, at or above CME", "Yes, at any time"],
                       ["Your broker", "Intraday or day-trading margin", "Yes, at any time"],
                       ["You", "Your own buffer and size", "Your choice, every trade"]],
                 segs=[
                     dict(rows=0, say="Margin is set at more than one level. Here's who decides what."),
                     dict(rows=1, say="CME Clearing, the exchange's clearing house, sets the exchange margins for each "
                                      "product. They vary by product and change with market conditions."),
                     dict(rows=2, say="Your broker sets its own requirements, at or above the exchange levels."),
                     dict(rows=3, say="Many brokers also set a lower intraday, or day-trading, margin. That one is "
                                      "entirely the broker's decision, and the broker can change it at any time."),
                     dict(rows=4, say="And then there's you. How much spare money you keep above the minimum is your "
                                      "choice, and it's the one that protects you most."),
                 ]),
            dict(id="levels", chapter="Three margin levels", kind="compare",
                 heading="Three margin levels",
                 cols=["", "What it is", "Watch out for"],
                 rows=[["Initial margin", "Needed to open, and to hold overnight", "The highest of the three"],
                       ["Maintenance", "The minimum to keep a position", "Below it: a margin call"],
                       ["Intraday margin", "Broker's lower level, in session", "Ends at the broker's cut-off"]],
                 segs=[
                     dict(rows=0, say="Now the three margin levels you'll see."),
                     dict(rows=1, say="Initial margin is the amount needed to open a position. For positions held "
                                      "past the session, many brokers require at least this level."),
                     dict(rows=2, say="Maintenance margin is lower: the minimum equity to keep the position. CME says "
                                      "that if you fall below it, you may be asked to bring the account back up to the "
                                      "initial level, not just to maintenance."),
                     dict(rows=3, say="Intraday margin is a lower level some brokers offer during the trading "
                                      "session only. It ends at a cut-off time the broker sets, often before the "
                                      "session closes."),
                     dict(rows=3, say="Lower intraday margin does not mean lower risk. The contract moves exactly the "
                                      "same money per point. It only means you can open more contracts with the same "
                                      "account, which is the danger."),
                 ]),
            dict(id="leverage", chapter="Margin and leverage", kind="cards", fixed=True,
                 heading="Margin and leverage (example)", segs=[
                     dict(say="Let's see what a small margin does to your risk. Example numbers only.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Say one contract controls forty thousand dollars, like one M N Q at an example index "
                              "level of twenty thousand. And say the example margin is two thousand dollars.",
                          show="Contract value $40,000. Example margin $2,000."),
                     dict(say="Forty thousand divided by two thousand is twenty. Your money controls twenty times "
                              "its size. That's twenty to one leverage.", show="$40,000 ÷ $2,000 = 20 to 1"),
                     dict(say="Now a one percent move in the index is four hundred dollars. That's twenty percent of "
                              "your margin, gone or gained.", show="1% move = $400 = 20% of the margin"),
                     dict(say="And a five percent move is two thousand dollars: the whole margin. Margin is not the "
                              "most you can lose. It's only the deposit.", show="5% move = $2,000 = all of the margin"),
                 ]),
            dict(id="daytrap", chapter="The day margin trap", kind="flow", fixed=True,
                 heading="The day margin trap (example)",
                 nodes=[("Account", "$1,500"), ("Day margin", "$500 each"), ("Opens", "3 contracts"),
                        ("Cut-off", "Needs $2,000 each"), ("Short by", "$4,500")],
                 segs=[
                     dict(upto=0, say="Here's the trap that catches many new futures traders. Example numbers only, "
                                      "not real margins. Your account holds one thousand five hundred dollars."),
                     dict(upto=1, say="Your broker's example intraday margin is five hundred dollars per contract."),
                     dict(upto=2, say="So the platform lets you open three contracts. One thousand five hundred "
                                      "divided by five hundred."),
                     dict(upto=3, say="But at the broker's cut-off time, the example overnight requirement is two "
                                      "thousand dollars per contract. Three contracts need six thousand dollars."),
                     dict(upto=4, say="You're short by four thousand five hundred dollars. Before the cut-off, the "
                                      "broker may close some or all of your contracts, at whatever price the market "
                                      "gives."),
                     dict(upto=4, note="Know your broker's cut-off time, every day.",
                          say="The fix is simple: size from your stop, not from the day margin, and know your "
                              "broker's cut-off time. Plan to be flat, or properly funded, before it."),
                 ]),
            dict(id="mtm", chapter="Daily mark-to-market", kind="cards", heading="Daily mark-to-market", segs=[
                dict(say="Futures have one more feature that surprises beginners: gains and losses are settled every "
                         "day.", show=None),
                dict(say="Each day, the exchange sets an official settlement price for every contract. CME says that "
                         "price is the same for everyone.", show="One official SETTLEMENT PRICE a day"),
                dict(say="Open positions are marked to that price. The gain or loss since the last settlement is "
                         "paid in cash. CME's phrase for it is that losers pay winners every day.",
                     show="Losers pay winners, every day"),
                dict(say="This daily cash is called settlement variation, or variation margin.",
                     show="VARIATION MARGIN: the daily cash move"),
                dict(say="So a losing position held for days takes cash out of your account each day, not only "
                         "when you close it.", show="Losses leave your account daily"),
                dict(say="Day traders who are flat by the close avoid holding through a settlement. But inside the "
                         "session, the broker still watches your equity live, and can act at any moment.",
                     show="Intraday: the broker watches live"),
            ]),
            dict(id="mtmex", chapter="Mark-to-market example", kind="compare", fixed=True,
                 heading="Mark-to-market, 1 MNQ (example)",
                 cols=["", "Price change", "Cash", "Equity"],
                 rows=[["Start", "-", "-", "$3,000"], ["Day 1", "+30 points", "30 × $2 = +$60", "$3,060"],
                       ["Day 2", "−50 points", "50 × $2 = −$100", "$2,960"],
                       ["Day 3", "+10 points", "10 × $2 = +$20", "$2,980"]],
                 segs=[
                     dict(rows=1, say="Here's a simple example. You hold one long M N Q, at two dollars a point, in an "
                                      "example account of three thousand dollars."),
                     dict(rows=2, say="Day one, the settlement price rises thirty points. Sixty dollars is added to "
                                      "your account. Equity: three thousand and sixty."),
                     dict(rows=3, say="Day two, it falls fifty points. One hundred dollars leaves your account. "
                                      "Equity: two thousand nine hundred and sixty."),
                     dict(rows=4, say="Day three, it rises ten points. Twenty dollars comes back. Equity: two thousand "
                                      "nine hundred and eighty."),
                     dict(rows=4, say="Overall you're down twenty dollars, but the cash moved every day. If a day's "
                                      "loss pushes your equity below maintenance, the margin call comes that day."),
                 ]),
            dict(id="mintrap", chapter="The minimum margin trap", kind="compare", fixed=True,
                 heading="Same move, two accounts (example)",
                 cols=["", "Account = margin", "Account with a buffer"],
                 rows=[["Account", "$2,000", "$6,000"],
                       ["1.5% move against", "300 × $2 = −$600", "300 × $2 = −$600"],
                       ["Equity after", "$1,400", "$5,400"],
                       ["Maintenance $1,800", "Below it: margin call", "Well above it"],
                       ["Loss vs account", "30%", "10%"]],
                 segs=[
                     dict(rows=0, say="Now the second trap: trading with only the minimum. Example numbers only. One M "
                                      "N Q, with an example initial margin of two thousand dollars."),
                     dict(rows=1, say="Trader A deposits exactly two thousand dollars. Trader B deposits six thousand."),
                     dict(rows=2, say="The index moves one and a half percent against both of them. At an example "
                                      "level of twenty thousand, that's three hundred points, or six hundred dollars "
                                      "on one M N Q."),
                     dict(rows=3, say="Trader A has one thousand four hundred dollars left. Trader B has five thousand "
                                      "four hundred."),
                     dict(rows=4, say="With an example maintenance level of one thousand eight hundred, Trader A gets a "
                                      "margin call. Trader B is fine."),
                     dict(rows=5, say="Same trade, same move. For A, it's thirty percent of the account. For B, it's "
                                      "ten percent, which is still a lot. The minimum margin is never a safe amount "
                                      "to trade with."),
                 ]),
            dict(id="liquidation", chapter="Liquidation risk", kind="cards", heading="Liquidation risk", segs=[
                dict(say="What happens if you can't, or don't, meet a margin call?", show=None),
                dict(say="CME's education page says your position may be liquidated automatically once it drops "
                         "below the maintenance level. Many brokers don't wait for you.",
                     show="Positions can be closed automatically"),
                dict(say="A forced close happens at the market price at that moment. In a fast market, that price can "
                         "be far from where you hoped.", show="At the market price, at that moment"),
                dict(say="If the losses are bigger than your account, the account can go negative, and you may owe "
                         "the broker the difference.", show="⚠  A negative balance can be owed"),
                dict(say="Read your broker's margin and liquidation policy before you trade. It's usually in the "
                         "account agreement.", show="Read your broker's liquidation policy"),
                dict(say="Remember from the Start Here lessons: your own stop is your plan. A forced liquidation is "
                         "what happens when there was no plan, or the plan was too big.",
                     show="Liquidation = no plan, or too big a plan"),
            ]),
            dict(id="changes", chapter="Margin can change", kind="cards", heading="Margin can change", segs=[
                dict(say="Margin requirements are not fixed.", show=None),
                dict(say="CME says that when markets become more volatile, its method can lead to higher margin "
                         "requirements. They can be lowered again when conditions calm down.",
                     show="CME margins rise with volatility"),
                dict(say="Brokers can raise their own margins at any time, for example ahead of big news, holidays or "
                         "very fast markets.", show="Brokers can raise margins any time"),
                dict(say="A position that was fine yesterday can be short of margin today, without the price moving "
                         "at all.", show="Short of margin without a price move"),
                dict(say="So check your broker's requirements before each session, not once a year.",
                     show="Check requirements every session"),
            ]),
            dict(id="plan", chapter="Your margin plan", kind="flow", heading="Your margin plan",
                 nodes=[("Know", "All three levels"), ("Size", "From the stop"), ("Buffer", "Spare cash above"),
                        ("Cut-off", "Flat or funded"), ("Alerts", "Before a call")],
                 segs=[
                     dict(upto=0, say="Here's a simple margin plan. First, know all three levels for every contract you "
                                      "trade: initial, maintenance and your broker's intraday margin."),
                     dict(upto=1, say="Second, size every trade from your stop and your risk budget. Margin tells you "
                                      "what you're allowed to open, not what you should open."),
                     dict(upto=2, say="Third, keep a large buffer of spare cash above the margin you use. Many careful "
                                      "traders use only a small part of their account as margin."),
                     dict(upto=3, say="Fourth, know your broker's cut-off time, and be flat or fully funded before it."),
                     dict(upto=4, say="And fifth, set your own alerts on account equity, so you act long before any "
                                      "margin call."),
                     dict(upto=4, note="Your stop should be hit long before a margin call.",
                          say="If your plan is working, your stop loss closes a bad trade long before your margin is "
                              "ever in danger."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the margin mistakes that hurt futures traders most.", show=None),
                dict(say="One: sizing from the day margin. Opening as many contracts as the platform allows.",
                     show="1. Sizing from the day margin"),
                dict(say="Two: forgetting the broker's cut-off time and getting closed out.",
                     show="2. Forgetting the cut-off time"),
                dict(say="Three: thinking margin is the most you can lose. It's only the deposit.",
                     show="3. Thinking margin is the max loss"),
                dict(say="Four: trading with only the minimum in the account, with no buffer.",
                     show="4. No buffer above the minimum"),
                dict(say="Five: quoting margin numbers from old videos or forums. Check the current numbers yourself.",
                     show="5. Using old margin numbers"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Who sets intraday, or day-trading, margin?",
                          options=["The exchange", "Your broker", "The government"], answer=1, tag="WHO SETS IT?"),
                     dict(text="Example: $1,500 account, $500 day margin, 3 contracts. Overnight $2,000 each. Shortfall?",
                          options=["$500", "$4,500", "$6,000"], answer=1, tag="DAY MARGIN TRAP"),
                     dict(text="Is futures margin the most you can lose?",
                          options=["Yes, always", "No, losses can be larger", "Only on micros"], answer=1,
                          tag="TRUE OR FALSE?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Who sets intraday, or day-trading, margin? A, the exchange. B, "
                             "your broker. Or C, the government.",
                          "The answer is B, your broker.",
                          "The exchange sets its own margins. Intraday margin is the broker's own lower level, and "
                          "the broker can change it at any time.") +
                       _q(1, "Question two. Example numbers only. Your account holds one thousand five hundred "
                             "dollars, the day margin is five hundred, and you open three contracts. The overnight "
                             "requirement is two thousand dollars each. How short are you at the cut-off? A, five "
                             "hundred dollars. B, four thousand five hundred dollars. Or C, six thousand dollars.",
                          "The answer is B, four thousand five hundred dollars.",
                          "Three contracts need six thousand dollars overnight. Six thousand minus one thousand five "
                          "hundred is four thousand five hundred.") +
                       _q(2, "Question three. Is futures margin the most you can lose? A, yes, always. B, no, losses can "
                             "be larger. Or C, only on micros.",
                          "The answer is B, no, losses can be larger.",
                          "Margin is only a deposit. Losses can be bigger than the margin, and even bigger than the "
                          "whole account.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", fixed=True, heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Futures margin is a performance bond: a good faith deposit, not a down payment.",
                     show="Margin = a performance bond"),
                dict(say="CME Clearing sets exchange margins. Brokers set their own, at or above them, plus intraday "
                         "margins they can change at any time.", show="CME sets exchange margin. Brokers add theirs."),
                dict(say="Initial margin opens and holds overnight. Below maintenance, you get a margin call.",
                     show="Initial, maintenance, intraday"),
                dict(say="Gains and losses are settled in cash every day, through mark-to-market.",
                     show="Mark-to-market: cash moves daily"),
                dict(say="Size from your stop, keep a buffer, and respect the cut-off. You can lose more than your "
                         "account.", show="Stop, buffer, cut-off"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Futures lesson, we look at sessions, overnight exposure and gap risk: what can "
                         "happen to a position while you sleep.", show="Next: Sessions, Overnight Exposure, Gap Risk"),
                dict(say="Every futures lesson is in the Futures Trading playlist, in order.",
                     show="All lessons: the Futures Trading playlist"),
                dict(say="Thanks for watching, and see you in futures lesson seven.", show="See you in lesson 7"),
            ]),
        ]),
}
