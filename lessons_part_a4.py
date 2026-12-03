"""lessons_part_a4.py - A-23 to A-28 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

LESSONS = {
    # ------------------------------------------------------------------ A-23  (topics 055, 056)
    "a23_ticks_points_real_profit": dict(
        code="A-23", track="A", topics=[55, 56], playlist=START_HERE,
        title="Ticks, Points and Real Profit and Loss",
        titles=["Ticks, Points and Real Profit and Loss Explained for Beginners (With Fees)",
                "How to Calculate Trading Profit and Loss: Ticks, Points, Commissions (Beginner Lesson 23)",
                "Start Here: Tick Value, Point Value and Your Real P&L After Fees"],
        thumb=("TICKS", "& POINTS", "REAL P&L"), thumb_tag="BEGINNER LESSON 23",
        thumb_setup="impulse", panel_tag="START HERE\nlesson 23",
        level="Start Here - lesson 23", seo_setup=None,
        extra_tags=["what is a tick in trading", "tick value explained", "point value futures",
                    "how to calculate profit and loss trading", "trading commissions explained",
                    "net profit after fees trading", "ticks vs points", "beginner trading course"],
        hashtags=["#tradingforbeginners", "#daytrading", "#riskmanagement", "#learntotrade"],
        summary=("Lesson 23 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what "
                 "ticks and points are, how tick value and point value turn a price move into money, and how to "
                 "work out your real profit and loss after commissions, with simple worked examples on a made-up "
                 "example contract. All numbers are example numbers; real contract specs and fees differ, so "
                 "always check your broker and the exchange. Includes common mistakes, a checklist and a quiz."),
        objectives=["What a tick and a point are",
                    "Tick value and point value, with example numbers",
                    "A simple formula for profit and loss",
                    "Worked examples: a win, a loss and a short",
                    "How commissions change your real result",
                    "Break-even in ticks, common mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="impulse", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Price moved up ten ticks. Is that a good trade? You can't answer until you know two "
                              "things: what one tick is worth, and what the trade cost you."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Many new traders look only at the chart and the profit number on the screen. Then "
                              "they're surprised when their account grows more slowly than they expected."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn ticks and points, and how to work out "
                              "your real profit and loss, after commissions, with simple example numbers."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan for this lesson.", show=None),
                dict(say="First, what a tick and a point are, and why traders count in them.",
                     show="What ticks and points are"),
                dict(say="Then tick value and point value: how a price move turns into money.",
                     show="Tick value and point value"),
                dict(say="Next, one simple formula for profit and loss, and three worked examples.",
                     show="A simple P&L formula, with examples"),
                dict(say="Then the part many beginners skip: commissions, and your real result after fees.",
                     show="Commissions and your real result"),
                dict(say="Finally, break-even in ticks, the common mistakes, a checklist, and a quiz.",
                     show="Break-even, mistakes, checklist and quiz"),
            ]),
            dict(id="tick", chapter="What is a tick?", kind="cards", heading="What is a tick?", segs=[
                dict(say="Let's start with the smallest step a price can take.", show=None),
                dict(say="A tick is the smallest price change a market allows. Price can't move by less than one "
                         "tick.", show="TICK = the smallest possible price step"),
                dict(say="Every market sets its own tick size. Many stocks move in steps of one cent. Futures "
                         "contracts each have a tick size set by the exchange.",
                     show="Each market sets its own tick size"),
                dict(say="A point is a bigger, rounder unit: usually a move of one whole number in the price, "
                         "like from one hundred to one hundred and one.",
                     show="POINT = usually one whole unit of price"),
                dict(say="One point often contains several ticks. How many depends on the market, so you always "
                         "have to check.", show="One point = several ticks (check how many)"),
                dict(say="In forex, traders use a similar unit called a pip. The idea is the same: a standard "
                         "small step that you can count.", show="Forex uses a similar unit: the PIP"),
            ]),
            dict(id="contract", chapter="Our example contract", kind="cards", fixed=True,
                 heading="Our example contract", segs=[
                     dict(say="To keep things simple, we'll use a made-up contract for the whole lesson. These are "
                              "example numbers, not the specs of any real market.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Our example contract has a tick size of zero point two five. So price moves from "
                              "one hundred, to one hundred point two five, to one hundred point five, and so on.",
                          show="Tick size: 0.25"),
                     dict(say="That means one point contains four ticks.", show="1 point = 4 ticks"),
                     dict(say="Each tick is worth two dollars, for one contract. That's called the tick value.",
                          show="Tick value: $2 per contract"),
                     dict(say="So one point is four ticks times two dollars, which is eight dollars. That's called "
                              "the point value.", show="Point value: 4 × $2 = $8"),
                     dict(say="Real contracts have their own tick sizes and values, set by the exchange. We'll "
                              "cover real specs in the futures section. Always check the exchange's contract page.",
                          show="Real specs: check the exchange"),
                 ]),
            dict(id="formula", chapter="The P&L formula", kind="flow", fixed=True,
                 heading="The profit and loss formula",
                 nodes=[("Price move", "Exit minus entry"), ("Ticks", "Move ÷ tick size"),
                        ("Money", "Ticks × tick value"), ("Size", "× contracts"), ("Net", "Minus all fees")],
                 segs=[
                     dict(upto=0, say="Now here's one formula that works for every trade. Step one: the price move. "
                                      "For a long trade, that's your exit price minus your entry price."),
                     dict(upto=1, say="Step two: turn the move into ticks, by dividing it by the tick size."),
                     dict(upto=2, say="Step three: turn ticks into money, by multiplying by the tick value."),
                     dict(upto=3, say="Step four: multiply by how many contracts, or shares, you traded."),
                     dict(upto=4, say="Step five: take away every fee. What's left is your net profit or loss: the "
                                      "number that really reaches your account."),
                     dict(upto=4, note="For a short trade, the move is entry minus exit.",
                          say="For a short trade, flip the first step. The move is your entry minus your exit, "
                              "because you sold first and bought back later."),
                 ]),
            dict(id="winex", chapter="Worked example: a win", kind="pattern", fixed=True,
                 heading="Worked example: a win",
                 path=[[0, 0.30], [4, 0.36], [7, 0.28], [10, 0.33], [13, 0.45], [15, 0.41], [19, 0.58],
                       [21, 0.54], [25, 0.72], [27, 0.70]], noise=0.02,
                 marks=[dict(kind="hline", y=0.33, label="ENTRY 100.00", color="entry", x0=9.5, phase=1),
                        dict(kind="hline", y=0.70, label="EXIT 102.50", color="target", x0=9.5, phase=2),
                        dict(kind="measure", x=23, y0=0.33, y1=0.70, label="+10 TICKS", phase=3)],
                 segs=[
                     dict(upto=11, phase=1, label="EXAMPLE CONTRACT, 2 CONTRACTS",
                          say="Here's an illustrative chart of our example contract. You buy two contracts at one "
                              "hundred point zero zero."),
                     dict(upto=28, phase=2, label="EXAMPLE CONTRACT, 2 CONTRACTS",
                          say="Price rises, and you sell both contracts at one hundred and two point five zero."),
                     dict(upto=28, phase=3, label="EXAMPLE CONTRACT, 2 CONTRACTS",
                          say="The move is two point five points. Divide by the tick size of zero point two five, "
                              "and that's ten ticks."),
                     dict(upto=28, phase=3, label="EXAMPLE CONTRACT, 2 CONTRACTS",
                          say="Ten ticks times two dollars is twenty dollars per contract. Times two contracts, "
                              "that's forty dollars. That's the gross profit, before fees."),
                 ]),
            dict(id="fees", chapter="Commissions and fees", kind="cards", fixed=True,
                 heading="Commissions and fees", segs=[
                     dict(say="Forty dollars is what the chart made. Now let's see what you keep.", show=None),
                     dict(say="A commission is the fee your broker charges for each trade. It's often charged per "
                              "contract, or per share, and on each side: once to enter and once to exit.",
                          show="COMMISSION: often per contract, per side"),
                     dict(say="Entering and exiting together is called a round trip. You learned that word in the "
                              "trading costs lesson.", show="ROUND TRIP = entry + exit"),
                     dict(say="Futures often add exchange and regulatory fees on top. Stocks may have small "
                              "regulatory fees too, even at brokers that advertise zero commission.",
                          show="Plus exchange and regulatory fees"),
                     dict(say="In this lesson, we'll use one example total: one dollar fifty per contract, per "
                              "side. So one round trip costs three dollars per contract.",
                          show="Example: $1.50 per side = $3 round trip"),
                     dict(say="Real fees vary a lot between brokers and change over time. Always read your "
                              "broker's pricing page for current details.", show="Real fees: check your broker"),
                 ]),
            dict(id="netwin", chapter="From gross to net", kind="flow", fixed=True, heading="From gross to net",
                 nodes=[("Gross", "+$40"), ("Fees", "$3 × 2 contracts"), ("Total fees", "−$6"), ("Net", "+$34")],
                 segs=[
                     dict(upto=0, say="Back to our winning trade. The gross profit was forty dollars."),
                     dict(upto=1, say="Each contract costs three dollars for the round trip, and you traded two "
                                      "contracts."),
                     dict(upto=2, say="So the total fees are six dollars."),
                     dict(upto=3, say="Forty dollars minus six dollars is a net profit of thirty four dollars. That's "
                                      "the number that really reaches your account."),
                     dict(upto=3, note="Net profit = gross profit minus every fee.",
                          say="Fees took fifteen percent of this win. On smaller wins, they take a much bigger "
                              "share, as you'll see in a moment."),
                 ]),
            dict(id="lossex", chapter="A loss and a short", kind="compare", fixed=True,
                 heading="A loss and a short (example numbers)",
                 cols=["", "Long loss, 2 contracts", "Short win, 1 contract"],
                 rows=[["Entry and exit", "Buy 100.00, sell 99.00", "Sell 105.00, buy 104.00"],
                       ["Ticks", "−4 ticks", "+4 ticks"],
                       ["Gross", "4 × $2 × 2 = −$16", "4 × $2 × 1 = +$8"],
                       ["Fees", "−$6", "−$3"],
                       ["Net", "−$22", "+$5"]],
                 segs=[
                     dict(rows=0, say="Now two more examples side by side, with the same example contract and the same "
                                      "example fees."),
                     dict(rows=1, say="On the left, you buy two contracts at one hundred and your stop sells them at "
                                      "ninety nine. On the right, you go short one contract at one hundred and five, "
                                      "and buy it back at one hundred and four."),
                     dict(rows=2, say="Both moves are one point, which is four ticks. Against you on the left. In your "
                                      "favour on the right, because a short gains when price falls."),
                     dict(rows=3, say="Gross. Four ticks times two dollars times two contracts is a sixteen dollar "
                                      "loss. On the right, four ticks times two dollars is an eight dollar gain."),
                     dict(rows=4, say="Fees. Six dollars for two contracts, three dollars for one."),
                     dict(rows=5, say="So the net loss is twenty two dollars, not sixteen. And the net gain is only "
                                      "five dollars, not eight. Fees make losses bigger and wins smaller, every time."),
                 ]),
            dict(id="day", chapter="One day of trades", kind="compare", fixed=True,
                 heading="One example day: 5 trades, 2 contracts",
                 cols=["", "Ticks", "Gross", "Net after $6 fees"],
                 rows=[["Trade 1", "+10", "+$40", "+$34"], ["Trade 2", "−4", "−$16", "−$22"],
                       ["Trade 3", "+6", "+$24", "+$18"], ["Trade 4", "−4", "−$16", "−$22"],
                       ["Trade 5", "+2", "+$8", "+$2"], ["Day total", "+10", "+$40", "+$10"]],
                 segs=[
                     dict(rows=0, say="Here's why this matters so much. Let's look at one example day of five trades, "
                                      "each with two contracts. Example numbers only."),
                     dict(rows=2, say="Trade one wins ten ticks: forty dollars gross, thirty four net. Trade two "
                                      "loses four ticks: sixteen gross, twenty two net."),
                     dict(rows=4, say="Trade three wins six ticks, and trade four loses four ticks."),
                     dict(rows=5, say="Trade five wins just two ticks. Eight dollars gross, but after six dollars of "
                                      "fees, only two dollars net."),
                     dict(rows=6, say="Add it up. The chart says plus ten ticks and forty dollars. Your account says "
                                      "ten dollars. Fees took three quarters of the day's gross profit."),
                     dict(rows=6, say="Nothing went wrong here. Three winners, two losers, a green day. But the more "
                                      "often you trade, the more of your profit goes to fees."),
                 ]),
            dict(id="breakeven", chapter="Break-even in ticks", kind="cards", fixed=True,
                 heading="Break-even in ticks", segs=[
                     dict(say="Here's a quick way to see the cost of every trade before you take it. Example numbers "
                              "again.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Divide your round trip fees per contract by the tick value. Three dollars divided by "
                              "two dollars is one and a half ticks.", show="$3 fees ÷ $2 per tick = 1.5 ticks"),
                     dict(say="So price must move about one and a half ticks in your favour just to pay the fees. "
                              "Since price moves in whole ticks, you need two ticks to come out ahead at all.",
                          show="Need 2 ticks just to beat the fees"),
                     dict(say="And if you buy at the ask and sell at the bid, the spread costs you too. With a one "
                              "tick spread, that's one more tick to win back.",
                          show="Plus the spread, if you cross it"),
                     dict(say="Every trade starts a little behind zero. Knowing exactly how far behind helps you "
                              "choose sensible targets.", show="Every trade starts behind zero"),
                 ]),
            dict(id="targets", chapter="Small targets vs fees", kind="compare", fixed=True,
                 heading="Fees vs target size (1 contract)",
                 cols=["", "4-tick target", "40-tick target"],
                 rows=[["Gross win", "4 × $2 = $8", "40 × $2 = $80"], ["Fees", "$3", "$3"],
                       ["Net win", "$5", "$77"], ["Fees take", "37.5% of the win", "About 4% of the win"]],
                 segs=[
                     dict(rows=0, say="Now compare a tiny target with a bigger one, on one example contract with "
                                      "the same three dollar fees."),
                     dict(rows=1, say="A four tick win is eight dollars gross. A forty tick win is eighty dollars "
                                      "gross."),
                     dict(rows=2, say="The fees are the same three dollars either way. The broker charges per "
                                      "contract, not per tick."),
                     dict(rows=3, say="So the small win keeps five dollars, and the big win keeps seventy seven."),
                     dict(rows=4, say="On the small target, fees eat thirty seven and a half percent of the win. On "
                                      "the bigger target, only about four percent. Tiny targets are much harder to "
                                      "make work after costs."),
                 ]),
            dict(id="stocks", chapter="The same idea with stocks", kind="cards", fixed=True,
                 heading="The same idea with stocks", segs=[
                     dict(say="The same thinking works for stocks. Example numbers only.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="You buy one hundred shares at fifty dollars, and sell them at fifty dollars and forty "
                              "cents. The move is forty cents per share.",
                          show="Buy 100 at $50.00, sell at $50.40"),
                     dict(say="Forty cents times one hundred shares is forty dollars gross.",
                          show="$0.40 × 100 shares = $40 gross"),
                     dict(say="Say your broker charges an example one dollar to buy and one dollar to sell. The net "
                              "profit is thirty eight dollars.", show="Minus $2 example fees = $38 net"),
                     dict(say="Even with zero commission, the spread and small fees still cost something. Count "
                              "them in your journal, so your records match your real account.",
                          show="Zero commission is not zero cost"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the profit and loss mistakes beginners make most often.", show=None),
                dict(say="One: mixing up ticks and points. A ten point move and a ten tick move can be very "
                         "different amounts of money.", show="1. Mixing up ticks and points"),
                dict(say="Two: guessing the tick value instead of checking it. Every contract is different, and "
                         "small versions of a contract are worth much less per tick.",
                     show="2. Guessing the tick value"),
                dict(say="Three: judging a strategy by its gross results. If it only works before fees, it doesn't "
                         "work.", show="3. Judging results before fees"),
                dict(say="Four: counting fees once instead of twice. Most fees are paid on the way in and on the "
                         "way out.", show="4. Counting fees only once"),
                dict(say="Five: forgetting that size multiplies everything. Twice the contracts means twice the "
                         "gains, twice the losses and twice the fees.", show="5. Forgetting size multiplies fees"),
            ]),
            dict(id="routine", chapter="Your P&L check", kind="flow", heading="Your P&L check",
                 nodes=[("Specs", "Tick size and value"), ("Fees", "Per side, all in"), ("Break-even", "Ticks to cover fees"),
                        ("Stop in $", "Including fees"), ("Journal", "Record the net")],
                 segs=[
                     dict(upto=0, say="Here's a routine to use before you trade any new market. First, look up the "
                                      "tick size and tick value on the exchange's contract page, or your broker's."),
                     dict(upto=1, say="Second, find your total fees per contract, per side, including exchange and "
                                      "regulatory fees."),
                     dict(upto=2, say="Third, work out how many ticks you need just to cover those fees."),
                     dict(upto=3, say="Fourth, before each trade, turn your stop distance into dollars, and add the "
                                      "fees. That's your real planned loss."),
                     dict(upto=4, say="And fifth, in your journal, write down the net result of every trade, not the "
                                      "gross."),
                     dict(upto=4, note="Know what one tick is worth before you trade.",
                          say="If you can't say what one tick is worth for the size you're trading, you're not ready "
                              "to place that trade yet."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Tick size 0.25, tick value $2. Price moves 1 point. How many dollars per contract?",
                          options=["$2", "$8", "$25"], answer=1, tag="POINT VALUE"),
                     dict(text="Gross profit $40, fees $3 per contract, 2 contracts. What's the net profit?",
                          options=["$37", "$34", "$46"], answer=1, tag="NET PROFIT"),
                     dict(text="Fees of $3 and a tick value of $2. How many ticks just to cover fees?",
                          options=["1.5 ticks", "3 ticks", "6 ticks"], answer=0, tag="BREAK-EVEN"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Our example contract has a tick size of zero point two five and "
                             "a tick value of two dollars. Price moves one point. How many dollars is that per "
                             "contract? A, two dollars. B, eight dollars. Or C, twenty five dollars.",
                          "The answer is B, eight dollars.",
                          "One point is four ticks of zero point two five, and four ticks times two dollars is eight "
                          "dollars.") +
                       _q(1, "Question two. A trade makes forty dollars gross. Fees are three dollars per contract for "
                             "the round trip, and you traded two contracts. What's the net profit? A, thirty seven "
                             "dollars. B, thirty four dollars. Or C, forty six dollars.",
                          "The answer is B, thirty four dollars.",
                          "Three dollars times two contracts is six dollars of fees. Forty minus six is thirty four.") +
                       _q(2, "Question three. Your round trip fees are three dollars and the tick value is two dollars. "
                             "How many ticks must price move just to cover the fees? A, one and a half ticks. B, "
                             "three ticks. Or C, six ticks.",
                          "The answer is A, one and a half ticks.",
                          "Three dollars divided by two dollars per tick is one and a half. In practice you need two "
                          "whole ticks to come out ahead.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A tick is the smallest price step. A point is a bigger unit, and it usually holds several "
                         "ticks.", show="Tick = smallest step. Point = several ticks."),
                dict(say="Tick value and point value turn price moves into money. Always check them for the market "
                         "you trade.", show="Tick value turns moves into money"),
                dict(say="Profit and loss is the move in ticks, times the tick value, times your size, minus every "
                         "fee.", show="Ticks × tick value × size − fees"),
                dict(say="Fees make every loss bigger and every win smaller, and they hurt small targets most.",
                     show="Fees grow losses and shrink wins"),
                dict(say="Judge your trading by the net result that reaches your account, never the gross.",
                     show="Judge by NET, never gross"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at margin calls, and why your actual loss can "
                         "be bigger than the loss you planned.", show="Next: Margin Calls and Planned vs Actual Losses"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson twenty four.", show="See you in lesson 24"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-24  (topics 057, 058)
    "a24_margin_calls_planned_actual": dict(
        code="A-24", track="A", topics=[57, 58], playlist=START_HERE,
        title="Margin Calls and Planned vs Actual Losses",
        titles=["Margin Calls and Why Your Real Loss Can Be Bigger Than Your Stop (Beginner Lesson)",
                "Planned vs Actual Losses: Slippage, Gaps and Fees Explained (Beginner Lesson 24)",
                "Start Here: How Margin Calls Work, and Why Stop Losses Can Slip"],
        thumb=("MARGIN CALLS", "PLANNED VS", "REAL LOSS"), thumb_tag="BEGINNER LESSON 24",
        thumb_setup="fakeout", panel_tag="START HERE\nlesson 24",
        level="Start Here - lesson 24", seo_setup=None,
        extra_tags=["margin call explained", "maintenance margin", "initial margin vs maintenance margin",
                    "stop loss slippage", "gap through stop loss", "planned vs actual loss trading",
                    "why stop loss did not protect me", "risk management for beginners", "beginner trading course"],
        hashtags=["#margincall", "#riskmanagement", "#tradingforbeginners", "#stoploss"],
        summary=("Lesson 24 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn the "
                 "difference between initial and maintenance margin, how a margin call works step by step, and "
                 "what your broker can do when your equity runs low. Then see why a real loss can be bigger than "
                 "the loss you planned: fees, slippage, gaps and unfilled orders, with worked example numbers. "
                 "Margin rules differ by broker and market, so always check yours. Includes a quiz."),
        objectives=["Initial margin vs maintenance margin",
                    "A margin call step by step, with example numbers",
                    "What your broker can do, and why margin can change",
                    "Why actual losses can be bigger than planned ones",
                    "Worked examples: slippage and a gap through a stop",
                    "How to build in a buffer and track the difference"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="sr_flip", dir="bear", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="You planned to lose fifty dollars on a trade. Your stop was in place. And yet the "
                              "loss in your account says one hundred and twenty two."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="That isn't a bug. It's how markets work, and it surprises almost every new trader at "
                              "least once."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn how margin calls really work, and why "
                              "an actual loss can be bigger than a planned one. And what you can do about it."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, two kinds of margin: initial margin and maintenance margin.",
                     show="Initial vs maintenance margin"),
                dict(say="Then a margin call step by step, and what your broker can do when your account runs low.",
                     show="A margin call, step by step"),
                dict(say="Next, the gap between the loss you plan and the loss you actually take.",
                     show="Planned loss vs actual loss"),
                dict(say="We'll work through slippage and a price gap with example numbers.",
                     show="Worked examples: slippage and a gap"),
                dict(say="And finally, how to build in a buffer, track the difference, and a quiz.",
                     show="Buffers, tracking, and a quiz"),
            ]),
            dict(id="recap8", chapter="Margin: a quick recap", kind="cards", heading="Margin: a quick recap",
                 segs=[
                     dict(say="In lesson eight, the danger zone, you met leverage and margin. Here's a quick "
                              "reminder.", show=None),
                     dict(say="Margin is a deposit your broker holds while a leveraged position is open. It's your "
                              "money, held as security, not a fee.", show="MARGIN = a deposit held as security"),
                     dict(say="Your equity is your account value right now, including open profits and losses.",
                          show="EQUITY = account value right now"),
                     dict(say="When a trade loses money, your equity falls. If it falls too far, compared with the "
                              "margin your positions need, you get a margin call.",
                          show="Equity falls too far → margin call"),
                     dict(say="Today we go one step further: the two margin levels, and what really happens next.",
                          show="Today: two margin levels, and what's next"),
                 ]),
            dict(id="levels", chapter="Initial vs maintenance", kind="compare",
                 heading="Two margin levels",
                 cols=["", "What it means", "When it matters"],
                 rows=[["Initial margin", "Money needed to OPEN a position", "When you place the trade"],
                       ["Maintenance margin", "Minimum to KEEP it open", "Every moment the trade is open"],
                       ["Margin call", "Equity fell below maintenance", "Add money or reduce the position"]],
                 segs=[
                     dict(rows=0, say="Many markets use two margin levels. You'll see both on your broker's margin "
                                      "page."),
                     dict(rows=1, say="Initial margin is the money you need in the account to open a position in the "
                                      "first place."),
                     dict(rows=2, say="Maintenance margin is lower. It's the minimum equity you must keep while the "
                                      "position stays open."),
                     dict(rows=3, say="If your equity falls below the maintenance level, that's a margin call. You're "
                                      "asked to add money, or make the position smaller."),
                     dict(rows=3, say="Exact levels differ by market, by broker, and sometimes by time of day. We'll "
                                      "use example numbers next."),
                 ]),
            dict(id="callflow", chapter="Margin call, step by step", kind="flow", fixed=True,
                 heading="A margin call, step by step",
                 nodes=[("Open", "Equity $1,000"), ("Lose $150", "Equity $850: OK"), ("Lose $250", "Equity $750"),
                        ("Margin call", "Below $800"), ("Choices", "Add $250, or reduce")],
                 segs=[
                     dict(upto=0, say="Example numbers only. Say one example contract needs one thousand dollars of "
                                      "initial margin, and eight hundred dollars of maintenance margin. You have "
                                      "exactly one thousand dollars, and open one contract."),
                     dict(upto=1, say="The trade loses one hundred and fifty dollars. Your equity is eight hundred "
                                      "and fifty. That's still above the maintenance level, so nothing happens yet."),
                     dict(upto=2, say="It keeps going against you. Now you're down two hundred and fifty dollars, and "
                                      "your equity is seven hundred and fifty."),
                     dict(upto=3, say="That's below the eight hundred dollar maintenance level. In this example, the "
                                      "broker issues a margin call."),
                     dict(upto=4, say="In many futures accounts, you must bring the equity back up to the initial "
                                      "level. Here that means adding two hundred and fifty dollars, or closing or "
                                      "reducing the position."),
                     dict(upto=4, note="Example levels only. Check your broker's margin page.",
                          say="Notice the real problem. This trader had no spare money above the minimum. A normal "
                              "move against them was enough. Trading with only the minimum margin leaves no room "
                              "at all."),
                 ]),
            dict(id="next_steps", chapter="What the broker can do", kind="cards", heading="What the broker can do",
                 segs=[
                     dict(say="So what happens after a margin call? It depends on your broker's rules, so read "
                              "them before you ever trade with margin.", show=None),
                     dict(say="Usually you have three choices: add money, close some of your positions, or close "
                              "them all.", show="Add money, reduce, or close"),
                     dict(say="If you do nothing, or the market moves fast, the broker can close your positions for "
                              "you. This is often called liquidation.", show="LIQUIDATION: the broker closes for you"),
                     dict(say="Many brokers don't have to warn you first. Some close positions automatically the "
                              "moment your equity drops too low.", show="⚠  A warning is not promised"),
                     dict(say="And a forced close happens at the market price at that moment, which can be a bad "
                              "one. You don't choose the exit, and you don't choose the price.",
                          show="You don't choose the exit or the price"),
                     dict(say="Never think of a margin call as your stop loss. Your own stop should always be hit "
                              "long before your margin runs out.", show="Your stop must come long before a margin call"),
                 ]),
            dict(id="change", chapter="Margin can change", kind="cards", heading="Margin can change", segs=[
                dict(say="One more thing beginners don't expect: margin requirements are not fixed forever.",
                     show=None),
                dict(say="Exchanges and brokers can raise margin requirements, often when markets get wild. A "
                         "position that was fine yesterday can need more money today.",
                     show="Requirements can rise, often in wild markets"),
                dict(say="Some brokers offer lower day trading margin during the session, and require full "
                         "margin if you hold a position past a set time or overnight.",
                     show="Day margin vs overnight margin"),
                dict(say="If you forget that cut-off time, your account can suddenly be short of margin, and the "
                         "broker may close the trade.", show="Know your broker's cut-off times"),
                dict(say="These rules differ by broker, by market and by country, and they change over time. Always "
                         "check your broker's current margin page.", show="Rules differ and change: check yours"),
            ]),
            dict(id="planned", chapter="Planned vs actual loss", kind="cards", heading="Planned vs actual loss",
                 segs=[
                     dict(say="Now the second big idea of this lesson. Every trade has two losses: the one you plan, "
                              "and the one you actually get.", show=None),
                     dict(say="Your planned loss is the distance from your entry to your stop, times your size, plus "
                              "the fees. You learned that in the last two lessons.",
                          show="PLANNED: stop distance × size + fees"),
                     dict(say="Your actual loss is what really comes out of your account when the trade is closed.",
                          show="ACTUAL: what really leaves your account"),
                     dict(say="Most of the time, the two are close. But sometimes the actual loss is bigger, and "
                              "occasionally much bigger.", show="Usually close. Sometimes much bigger."),
                     dict(say="A stop loss order is an instruction to exit. It is not a promise of an exact price.",
                          show="A stop is an instruction, not a price promise"),
                 ]),
            dict(id="causes", chapter="Sources of extra loss", kind="compare",
                 heading="Where the extra loss comes from",
                 cols=["", "What happens", "When it's most likely"],
                 rows=[["Fees", "Paid in and out, on every trade", "Always, so plan them in"],
                       ["Slippage", "Stop fills a bit past your price", "Fast markets, news, thin markets"],
                       ["Gaps", "Price jumps past your stop", "Overnight, weekends, big news"],
                       ["Unfilled stop-limit", "Price runs past your limit", "Fast moves through the level"],
                       ["Moving the stop", "You widen it to avoid a loss", "When emotions take over"]],
                 segs=[
                     dict(rows=0, say="Here are the five most common reasons an actual loss is bigger than the plan."),
                     dict(rows=1, say="One: fees. They're paid on the way in and on the way out. Forget them, and "
                                      "every loss is bigger than you thought."),
                     dict(rows=2, say="Two: slippage. A stop-market order becomes a market order when it's "
                                      "triggered, and it fills at the next available price, which can be a little "
                                      "worse."),
                     dict(rows=3, say="Three: gaps. Price can jump straight past your stop, often after a weekend or "
                                      "big news. Your order then fills at the first price available."),
                     dict(rows=4, say="Four: a stop-limit order that never fills. If price runs straight past your "
                                      "limit, you're still in the trade, and the loss keeps growing."),
                     dict(rows=5, say="And five, the one you control completely: moving your stop further away "
                                      "because you don't want to take the loss."),
                 ]),
            dict(id="plan", chapter="Example: the plan", kind="risk", fixed=True,
                 rows=["Example account: $5,000", "Rule: risk 1% = $50", "Buy 50 shares at $100.00",
                       "Stop: $99.00", "Stop distance: $1.00 a share", "$1.00 × 50 = $50",
                       "Example fees: $1 in + $1 out = $2", "Planned loss: $52"],
                 segs=[
                     dict(stage=0, rows=2, say="Let's work through one trade with example numbers. Your example account "
                                               "is five thousand dollars, and you risk one percent, which is fifty "
                                               "dollars."),
                     dict(stage=1, rows=3, say="You buy fifty shares at one hundred dollars."),
                     dict(stage=2, rows=6, say="Your stop is at ninety nine dollars. That's one dollar a share, times "
                                               "fifty shares, which is fifty dollars."),
                     dict(stage=2, rows=8, say="Add example fees of one dollar to buy and one dollar to sell. So the "
                                               "planned loss, if the stop is hit, is fifty two dollars."),
                 ]),
            dict(id="gapchart", chapter="Example: a gap", kind="pattern", fixed=True,
                 heading="Example: a gap through the stop",
                 path=[[0, 0.58], [4, 0.66], [7, 0.57], [10, 0.62], [13, 0.57], [16, 0.61], [18, 0.56], [20, 0.58],
                       [21, 0.24, "gap"], [24, 0.2], [28, 0.27]], noise=0.02,
                 marks=[dict(kind="hline", y=0.62, label="ENTRY $100.00", color="entry", x0=9.5, phase=1),
                        dict(kind="hline", y=0.47, label="STOP $99.00", color="stop", dashed=True, x0=9.5, phase=1),
                        dict(kind="arrow", at=21, where="high", text="GAP", dx=-4, dy=0.12, color="accent", phase=2),
                        dict(kind="hline", y=0.26, label="FILLED $97.60", color="down", x0=20.5, phase=3)],
                 segs=[
                     dict(upto=12, phase=1, label="EXAMPLE: 50 SHARES",
                          say="Here's how a gap can break that plan, on an illustrative chart. You buy at one "
                              "hundred dollars, with your stop at ninety nine."),
                     dict(upto=21, phase=1, label="EXAMPLE: 50 SHARES",
                          say="Price drifts, but your stop isn't touched. The market closes for the night above it."),
                     dict(upto=22, phase=2, label="EXAMPLE: 50 SHARES",
                          say="Overnight, there's bad news. The next morning, price opens far below your stop. There "
                              "was never any trading at ninety nine."),
                     dict(upto=29, phase=3, label="EXAMPLE: 50 SHARES",
                          say="Your stop triggers at the open and fills at the first price available: ninety "
                              "seven sixty. That's two dollars and forty cents a share below your entry."),
                 ]),
            dict(id="table", chapter="Planned vs actual", kind="compare", fixed=True,
                 heading="Same trade, three outcomes",
                 cols=["", "Planned", "With slippage", "With a gap"],
                 rows=[["Exit price", "$99.00", "$98.90", "$97.60"], ["Price loss", "$50", "$55", "$120"],
                       ["Fees", "$2", "$2", "$2"], ["Actual loss", "$52", "$57", "$122"],
                       ["Compared to plan", "As planned", "$5 more", "More than double"]],
                 segs=[
                     dict(rows=0, say="Now let's put the same trade side by side, with three different exits. Example "
                                      "numbers only."),
                     dict(rows=1, say="As planned, the stop fills at ninety nine. With a little slippage, it fills ten "
                                      "cents lower, at ninety eight ninety. With the gap, it fills at ninety seven "
                                      "sixty."),
                     dict(rows=2, say="On fifty shares, the price loss is fifty dollars, fifty five dollars, or "
                                      "one hundred and twenty dollars."),
                     dict(rows=3, say="The fees are the same two dollars each time."),
                     dict(rows=4, say="So the actual loss is fifty two, fifty seven, or one hundred and twenty two "
                                      "dollars."),
                     dict(rows=5, say="A little slippage cost five dollars more than planned. The gap cost more than "
                                      "twice the plan. Same trade, same stop, very different results."),
                 ]),
            dict(id="buffer", chapter="Build in a buffer", kind="cards", fixed=True, heading="Build in a buffer",
                 segs=[
                     dict(say="You can't stop slippage, but you can plan for it. Example numbers again.",
                          show="EXAMPLE NUMBERS ONLY"),
                     dict(say="Start with the fifty dollars you're willing to lose. Take away two dollars of fees, "
                              "and keep five dollars aside for slippage. That leaves forty three dollars.",
                          show="$50 − $2 fees − $5 buffer = $43"),
                     dict(say="Divide forty three dollars by the one dollar stop distance. That's forty three "
                              "shares instead of fifty.", show="$43 ÷ $1.00 = 43 shares"),
                     dict(say="Now if the stop fills ten cents lower, the loss is forty nine dollars and thirty "
                              "cents, including fees. Still inside your fifty dollar limit.",
                          show="Slip to $98.90: about $49.30, inside the plan"),
                     dict(say="But be honest: no buffer protects you from a big gap. With the same gap, forty three "
                              "shares would still lose about one hundred and five dollars.",
                          show="A big gap still breaks the plan: about $105"),
                 ]),
            dict(id="reduce", chapter="Shrinking the difference", kind="cards", heading="Shrinking the difference",
                 segs=[
                     dict(say="So how do careful traders keep their actual losses close to their plan?", show=None),
                     dict(say="They know when gaps are likely: overnight, over weekends, and around big scheduled "
                              "news. Many beginners simply avoid holding positions through those times.",
                          show="Respect overnight, weekend and news risk"),
                     dict(say="They trade liquid markets, with lots of buyers and sellers, where slippage is usually "
                              "smaller.", show="Prefer liquid markets"),
                     dict(say="They understand the trade-off between stop types. A stop-market order gets you out, "
                              "but maybe at a worse price. A stop-limit controls the price, but may not get you out "
                              "at all.", show="Stop-market: out. Stop-limit: maybe not."),
                     dict(say="They keep position sizes small enough that even a bad gap is painful, but "
                              "survivable.", show="Size so a gap is painful, not fatal"),
                     dict(say="And they never move a stop further away once the trade is open.",
                          show="Never widen a stop after entry"),
                 ]),
            dict(id="track", chapter="Track the difference", kind="flow", heading="Track the difference",
                 nodes=[("Planned", "Write it first"), ("Actual", "From the statement"), ("Compare", "Actual − planned"),
                        ("Cause", "Fees, slip, gap, you?"), ("Adjust", "Buffer or size")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine for your journal. Before each trade, write down the "
                                      "planned loss, including fees."),
                     dict(upto=1, say="After the trade, write down the actual result, from your broker's statement, "
                                      "not from memory."),
                     dict(upto=2, say="Work out the difference between the two."),
                     dict(upto=3, say="Then name the cause. Was it fees, slippage, a gap, or did you move the stop?"),
                     dict(upto=4, say="Every few weeks, look at the pattern. If slippage is regular, make your buffer "
                                      "bigger, or your size smaller."),
                     dict(upto=4, note="If you moved the stop, the problem is the plan, not the market.",
                          say="And if the cause keeps being you moving the stop, that's not a market problem. That's "
                              "the habit to fix first."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Maintenance margin is $800. Your equity falls to $750. What happens?",
                          options=["Nothing yet", "A margin call", "You get a bonus"], answer=1, tag="MARGIN CALL?"),
                     dict(text="Price gaps below your stop-market order. Where does it usually fill?",
                          options=["Exactly at your stop", "At the next available price", "It is cancelled"],
                          answer=1, tag="GAP THROUGH STOP"),
                     dict(text="Planned loss $52. Stop fills $0.10 lower on 50 shares. Actual loss?",
                          options=["$52", "$57", "$47"], answer=1, tag="DO THE MATH"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Your maintenance margin is eight hundred dollars, and your equity "
                             "falls to seven hundred and fifty. What happens? A, nothing yet. B, a margin call. Or C, "
                             "you get a bonus.",
                          "The answer is B, a margin call.",
                          "Your equity is below the maintenance level. You must add money or reduce the position, or "
                          "the broker may close it for you.") +
                       _q(1, "Question two. Price gaps below your stop-market order. Where does it usually fill? A, "
                             "exactly at your stop. B, at the next available price. Or C, the order is cancelled.",
                          "The answer is B, at the next available price.",
                          "Once triggered, a stop-market order becomes a market order. After a gap, the next price "
                          "can be far beyond your stop.") +
                       _q(2, "Question three. Your planned loss is fifty two dollars, including fees. The stop fills "
                             "ten cents lower on fifty shares. What's the actual loss? A, fifty two dollars. "
                             "B, fifty seven dollars. Or C, forty seven dollars.",
                          "The answer is B, fifty seven dollars.",
                          "Ten cents times fifty shares is five dollars of slippage, on top of the planned "
                          "fifty two.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Initial margin opens a position. Maintenance margin is the minimum to keep it open.",
                     show="Initial opens. Maintenance keeps it open."),
                dict(say="Fall below maintenance and you get a margin call. The broker may close your positions, "
                         "and a warning isn't promised.", show="Margin call: add money, reduce, or be closed"),
                dict(say="Margin rules can change, and differ by broker and market. Always check yours.",
                     show="Margin rules change: check yours"),
                dict(say="Your actual loss can be bigger than your planned loss, because of fees, slippage, gaps "
                         "and unfilled orders.", show="Actual can exceed planned"),
                dict(say="Plan a buffer, respect gap risk, keep size small, and track the difference in your "
                         "journal.", show="Buffer, small size, and track it"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll practise placing orders on a demo account, and build "
                         "a no-trade checklist: the reasons to stay out.",
                     show="Next: Demo Trading and the No-Trade Checklist"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson twenty five.", show="See you in lesson 25"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-25  (topics 059, 060)
    "a25_demo_trading_no_trade": dict(
        code="A-25", track="A", topics=[59, 60], playlist=START_HERE,
        title="Demo Trading and the No-Trade Checklist",
        titles=["Demo Trading for Beginners: Practise Order Execution and Use a No-Trade Checklist",
                "How to Practise Orders on a Demo Account, and When NOT to Trade (Beginner Lesson 25)",
                "Start Here: Demo vs Live Fills, and the No-Trade Checklist"],
        thumb=("DEMO", "TRADING", "NO-TRADE LIST"), thumb_tag="BEGINNER LESSON 25",
        thumb_setup="chop_filter", panel_tag="START HERE\nlesson 25",
        level="Start Here - lesson 25", seo_setup=None,
        extra_tags=["demo trading for beginners", "demo account vs live account", "practice trading orders",
                    "demo fills vs real fills", "no trade checklist", "when not to trade",
                    "trading checklist for beginners", "order ticket explained", "beginner trading course"],
        hashtags=["#demotrading", "#tradingforbeginners", "#tradingchecklist", "#learntotrade"],
        summary=("Lesson 25 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn how to "
                 "practise order execution on a demo account: an order drill, how to read the order ticket, and "
                 "why demo fills can be kinder than live fills. Then build a no-trade checklist, the list of "
                 "reasons to stay out, and see it in action on three example trade ideas. Includes common "
                 "mistakes, honest signs you're ready for small live trades, and a practice quiz."),
        objectives=["Why practising execution matters",
                    "An order drill to run on a demo account",
                    "How to read an order ticket without mistakes",
                    "How demo fills differ from live fills",
                    "A no-trade checklist, step by step",
                    "The checklist in action, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="chop_filter", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Two of the most expensive beginner mistakes have nothing to do with charts. Clicking "
                              "the wrong button, and taking a trade that should never have been taken."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Both can be fixed before you risk a single real dollar."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn how to practise order execution on a "
                              "demo account, and how to build a no-trade checklist: a list of reasons to stay out."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why practising the mechanics of placing orders matters so much.",
                     show="Why practising execution matters"),
                dict(say="Then an order drill to run on a demo account, and how to read an order ticket.",
                     show="An order drill and the order ticket"),
                dict(say="Next, the honest truth about demo fills, and how to make your demo more realistic.",
                     show="Demo fills vs live fills"),
                dict(say="Then the no-trade checklist, with three example trade ideas.",
                     show="The no-trade checklist, in action"),
                dict(say="And finally, common mistakes, signs you're ready for small live trades, and a quiz.",
                     show="Mistakes, going live, and a quiz"),
            ]),
            dict(id="why", chapter="Why practise execution?", kind="cards", heading="Why practise execution?",
                 segs=[
                     dict(say="In lesson nine, you learned what paper trading is. Today we use the demo account for "
                              "something very specific: placing orders correctly.", show=None),
                     dict(say="Execution means turning your plan into real orders: the right side, the right size, "
                              "the right order type, at the right price.", show="EXECUTION = plan → correct orders"),
                     dict(say="Under pressure, beginners click buy when they meant sell, type an extra zero in the "
                              "size, or forget to attach a stop.", show="Wrong side, wrong size, missing stop"),
                     dict(say="These are called fat finger errors. They can cost more than a whole week of normal "
                              "losses.", show="FAT FINGER errors can be very costly"),
                     dict(say="One simple habit helps a lot. Before you click, say the order out loud: buy, one "
                              "contract, limit order, at this price. It feels silly, and it works.",
                          show="Say the order out loud before you click"),
                     dict(say="On a demo account, the same mistake costs nothing but a lesson. So make your "
                              "mistakes there.", show="On a demo, mistakes cost only a lesson"),
                 ]),
            dict(id="setup", chapter="Set up your demo properly", kind="cards", heading="Set up your demo properly",
                 segs=[
                     dict(say="A demo only teaches you useful things if it looks like the real thing.", show=None),
                     dict(say="Use the same platform you plan to use with real money, so the buttons and screens "
                              "become familiar.", show="Same platform as you'll use live"),
                     dict(say="Set a realistic balance: close to what you'd actually deposit, not a huge pretend "
                              "amount.", show="A realistic balance, not a fortune"),
                     dict(say="Trade the same size you'd trade live, and use the same risk rule from the risk per "
                              "trade lesson.", show="Same size, same risk rule"),
                     dict(say="Turn on commissions in the demo if you can. If you can't, subtract them by hand in "
                              "your journal.", show="Include fees, by hand if needed"),
                 ]),
            dict(id="drill", chapter="The order drill", kind="flow", heading="The order drill",
                 nodes=[("Market", "Buy, then close"), ("Limit", "Place, then move"), ("Stop", "Attach to a trade"),
                        ("Bracket", "Stop + target"), ("Cancel", "Change or cancel")],
                 segs=[
                     dict(upto=0, say="Here's a drill to repeat until it's boring. One: place a small market order, "
                                      "then close it. Check the fill price and the fees."),
                     dict(upto=1, say="Two: place a limit order away from the price. Move it, and watch whether it "
                                      "fills."),
                     dict(upto=2, say="Three: open a trade and attach a stop order. Check that it's on the correct "
                                      "side of your entry."),
                     dict(upto=3, say="Four: place a bracket order, with a stop and a target together, like in the "
                                      "bracket and OCO lesson. Check that when one fills, the other is cancelled."),
                     dict(upto=4, say="Five: practise changing and cancelling orders quickly, and closing everything at "
                                      "once in an emergency."),
                     dict(upto=4, note="Repeat the drill until you can do it calmly, without looking.",
                          say="Do it with both long and short trades. The goal is calm, correct clicks, even when "
                              "price is moving fast."),
                 ]),
            dict(id="ticket", chapter="Read the order ticket", kind="compare", heading="Read the order ticket",
                 cols=["", "What it means", "Common mistake"],
                 rows=[["Side", "Buy or sell", "Selling when you meant to buy"],
                       ["Quantity", "Shares or contracts", "An extra zero"],
                       ["Order type", "Market, limit, stop ...", "Market order by accident"],
                       ["Price", "Your limit or stop price", "Stop on the wrong side"],
                       ["Time in force", "How long the order lasts", "Order left working overnight"]],
                 segs=[
                     dict(rows=0, say="Every order goes through an order ticket. Read it from top to bottom before "
                                      "every click."),
                     dict(rows=1, say="Side: buy or sell. Saying it out loud sounds silly, but it catches mistakes."),
                     dict(rows=2, say="Quantity: how many shares or contracts. One extra zero makes a trade ten times "
                                      "bigger."),
                     dict(rows=3, say="Order type: market, limit, stop and so on. Many platforms remember your last "
                                      "choice, so check it every time."),
                     dict(rows=4, say="Price: your limit or stop price. A buy stop belongs above the price, a sell "
                                      "stop below it."),
                     dict(rows=5, say="Time in force: how long the order stays active. A day order ends with the "
                                      "session. A good till cancelled order can stay working for a long time, even "
                                      "after you've forgotten it."),
                 ]),
            dict(id="fills", chapter="Demo fills vs live fills", kind="compare", heading="Demo fills vs live fills",
                 cols=["", "On many demos", "In a live account"],
                 rows=[["Limit orders", "Often fill as soon as touched", "You wait in a queue"],
                       ["Stop orders", "Often fill near your price", "Can slip, or gap past"],
                       ["Order size", "Usually filled in full", "Can be partly filled"],
                       ["Fees", "Sometimes left out", "Always charged"],
                       ["Emotions", "Calm, nothing at stake", "Fear and greed are real"]],
                 segs=[
                     dict(rows=0, say="Now an honest warning. Demo results usually look better than live results. "
                                      "Here's why."),
                     dict(rows=1, say="Limit orders. Many demo platforms fill your limit as soon as price touches it. "
                                      "Live, other orders were there first, and you wait your turn in a queue."),
                     dict(rows=2, say="Stop orders. Demos often fill stops right at, or near, your price. Live, they "
                                      "can slip, or gap past, as you saw in the last lesson."),
                     dict(rows=3, say="Order size. Demos usually fill everything. Live, a big order in a thin market "
                                      "can be filled only partly, at several prices."),
                     dict(rows=4, say="Fees. Some demos leave them out completely."),
                     dict(rows=5, say="And emotions. With nothing at stake, following rules is easy. With real money, "
                                      "it feels completely different. Every platform's simulator is a little "
                                      "different, so check how yours fills orders."),
                 ]),
            dict(id="queue", chapter="The touch problem", kind="pattern",
                 heading="The touch problem",
                 path=[[0, 0.72], [4, 0.64], [7, 0.68], [11, 0.5], [13, 0.42], [14, 0.48], [16, 0.52], [18, 0.6], [21, 0.56],
                       [25, 0.74], [27, 0.72]], noise=0.02,
                 marks=[dict(kind="hline", y=0.42, label="YOUR BUY LIMIT", color="entry", x0=3.5, phase=1),
                        dict(kind="point", at=13, where="low", label="TOUCHED ONCE", phase=2)],
                 segs=[
                     dict(upto=8, phase=1, label="ILLUSTRATIVE EXAMPLE",
                          say="Here's an illustrative chart. You place a buy limit order down here, hoping to buy a "
                              "pullback."),
                     dict(upto=14, phase=1, label="ILLUSTRATIVE EXAMPLE",
                          say="Price falls, and just touches your price, once."),
                     dict(upto=14, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="On many demo accounts, that touch counts as a fill. But live, other buyers may have "
                              "placed their orders at the same price before you, and only some of them get filled."),
                     dict(upto=28, phase=2, label="ILLUSTRATIVE EXAMPLE",
                          say="Then price rallies. In the demo, it's a lovely winner. Live, you may never have "
                              "bought at all. If your demo is full of trades like this, your results look better than "
                              "they really are."),
                 ]),
            dict(id="realistic", chapter="Make your demo realistic", kind="cards", fixed=True,
                 heading="Make your demo realistic", segs=[
                     dict(say="You can make your demo results more honest with a few simple rules. These are example "
                              "rules, adjust them to your market.", show="EXAMPLE RULES"),
                     dict(say="Count a limit order as filled only if price trades at least one tick through your "
                              "price, not just touches it.", show="Limit fill = price trades 1 tick through"),
                     dict(say="Add one tick of slippage to every stop and market order in your journal.",
                          show="Add 1 tick of slippage to stops"),
                     dict(say="Subtract the real commissions your broker would charge, on the way in and the way out.",
                          show="Subtract real fees, both ways"),
                     dict(say="And for every trade, write down the price you planned and the price you got. The "
                              "difference is your execution cost.", show="Record planned price vs fill price"),
                     dict(say="If a strategy only works with perfect demo fills, it isn't ready for real money.",
                          show="Needs perfect fills? Not ready."),
                 ]),
            dict(id="notrade", chapter="The no-trade checklist", kind="cards", heading="The no-trade checklist",
                 segs=[
                     dict(say="Now the second half of this lesson. Most checklists ask: should I take this trade? "
                              "This one asks the opposite.", show=None),
                     dict(say="A no-trade checklist is a short list of reasons to stay out. If any one of them is "
                              "true, there's no trade. No debate.", show="ANY item true → NO TRADE"),
                     dict(say="Why does it help? Because in the moment, every trade looks tempting. Your excitement "
                              "always has a reason to click.", show="In the moment, every trade looks good"),
                     dict(say="A checklist written in advance, when you're calm, protects you from decisions made "
                              "when you're not.", show="Written calm, used under pressure"),
                     dict(say="Keep it short, five to ten items, and print it or keep it next to your screen. A "
                              "checklist you have to search for won't get used.", show="Short, printed, next to your screen"),
                     dict(say="Not trading is a position too. Sitting out costs nothing, and it's often the best "
                              "decision of the day.", show="Sitting out is a valid decision"),
                 ]),
            dict(id="checklist", chapter="Five questions", kind="flow", heading="Five questions before a trade",
                 nodes=[("Setup?", "Is it in my plan?"), ("Stop?", "Clear on the chart?"), ("Size?", "Fits my risk rule?"),
                        ("News?", "Big event soon?"), ("Me?", "Calm and rested?")],
                 segs=[
                     dict(upto=0, say="Here are five questions to start your list. One: is this a setup from my "
                                      "written plan? If not, no trade."),
                     dict(upto=1, say="Two: can I see a clear place for the stop, where the idea is wrong? If not, no "
                                      "trade."),
                     dict(upto=2, say="Three: with that stop, does the size fit my risk rule? If even the smallest "
                                      "size risks too much, no trade."),
                     dict(upto=3, say="Four: is big scheduled news coming soon, which could cause slippage or a gap? "
                                      "If so, and it's not part of my plan, no trade."),
                     dict(upto=4, say="Five: am I calm, rested and focused? If I'm angry, tired, or trying to win back "
                                      "a loss, no trade."),
                     dict(upto=4, note="One 'no' is enough to stay out.",
                          say="One no is enough. You don't need five reasons to skip a trade. You need five reasons to "
                              "take it."),
                 ]),
            dict(id="more", chapter="More reasons to stay out", kind="cards", heading="More reasons to stay out",
                 segs=[
                     dict(say="Here are more items many traders add to their list.", show=None),
                     dict(say="I've already hit my daily loss limit. That rule has its own lesson in the risk "
                              "series.", show="Daily loss limit already hit"),
                     dict(say="The spread is much wider than usual, so the trade starts deep behind zero.",
                          show="The spread is unusually wide"),
                     dict(say="The market is thin: a holiday, the very early or late hours, or very few buyers and "
                              "sellers.", show="Thin market: holidays, odd hours"),
                     dict(say="I can't explain the trade in one sentence. If you can't explain it, you're probably "
                              "guessing.", show="Can't explain it in one sentence"),
                     dict(say="I'm chasing: price already moved and I'm afraid of missing out.",
                          show="Chasing a move that already happened"),
                 ]),
            dict(id="ideas", chapter="The checklist in action", kind="compare", heading="Three example trade ideas",
                 cols=["", "Idea A", "Idea B", "Idea C"],
                 rows=[["In my plan?", "Yes", "Yes", "No, just a hunch"],
                       ["Clear stop?", "Yes", "Yes", "Not really"],
                       ["Big news soon?", "No", "Yes, in 5 minutes", "No"],
                       ["Calm?", "Yes", "Yes", "Just lost twice"],
                       ["Decision", "Can trade", "No trade", "No trade"]],
                 segs=[
                     dict(rows=0, say="Let's run three made-up trade ideas through the checklist."),
                     dict(rows=1, say="Is it in the plan? A and B are setups from the written plan. C is just a hunch."),
                     dict(rows=2, say="Is there a clear stop? Yes for A and B. Not really for C."),
                     dict(rows=3, say="Big news soon? For B, a major report is due in five minutes."),
                     dict(rows=4, say="Calm? The trader behind idea C has just lost twice and wants it back."),
                     dict(rows=5, say="So only idea A passes. B fails one check, and C fails three. Notice that idea "
                                      "A passing doesn't mean it will win. It only means it's allowed."),
                 ]),
            dict(id="golive", chapter="Before going live", kind="cards", heading="Before going live", segs=[
                dict(say="So when are you ready to move from demo to small real trades? There's no magic date, but "
                         "there are honest signs.", show=None),
                dict(say="You can run the order drill without mistakes, long and short.",
                     show="The order drill, without mistakes"),
                dict(say="You've used the no-trade checklist on every demo trade, for weeks, and written each "
                         "result in a journal.", show="Checklist and journal on every trade"),
                dict(say="Your demo results still make sense after fees and realistic fills.",
                     show="Results hold up after fees and real fills"),
                dict(say="Even then, start smaller than feels necessary, with money you can truly afford to lose. "
                         "Live trading will feel harder, and that's normal.",
                     show="Start smaller than you think"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the demo and checklist mistakes beginners make most often.", show=None),
                dict(say="Treating the demo like a game, with huge sizes and wild trades you'd never take with real "
                         "money.", show="Treating the demo like a game"),
                dict(say="Trusting demo results that depend on perfect fills.", show="Trusting perfect demo fills"),
                dict(say="Writing a checklist, then skipping it when a trade looks exciting.",
                     show="Skipping the checklist when excited"),
                dict(say="Adding exceptions: just this once, the news is probably fine.",
                     show="Adding 'just this once' exceptions"),
                dict(say="And never practising the emergency steps: cancel everything, close everything.",
                     show="Never practising emergency exits"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Price touches your buy limit once, then rallies. Live, were you filled for sure?",
                          options=["Yes, always", "Not for sure", "Only on Mondays"], answer=1, tag="DEMO VS LIVE"),
                     dict(text="One item on your no-trade checklist is true. What do you do?",
                          options=["Trade half size", "No trade", "Trade anyway"], answer=1, tag="CHECKLIST"),
                     dict(text="Which field turns a 1-contract trade into 10 contracts by mistake?",
                          options=["Side", "Quantity", "Time in force"], answer=1, tag="ORDER TICKET"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Price touches your buy limit once, then rallies. In a live "
                             "account, were you filled for sure? A, yes, always. B, not for sure. Or C, only on "
                             "Mondays.",
                          "The answer is B, not for sure.",
                          "Live, other orders at that price may be ahead of you in the queue. A single touch doesn't "
                          "mean every order there was filled.") +
                       _q(1, "Question two. One item on your no-trade checklist is true. What do you do? A, trade half "
                             "size. B, no trade. Or C, trade anyway.",
                          "The answer is B, no trade.",
                          "That's the whole point of the list. One reason to stay out is enough, and sitting out "
                          "costs nothing.") +
                       _q(2, "Question three. Which order ticket field can turn a one contract trade into ten "
                             "contracts by mistake? A, side. B, quantity. Or C, time in force.",
                          "The answer is B, quantity.",
                          "One extra zero in the quantity makes the trade ten times bigger. Read the ticket before "
                          "every click.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Practise execution on a demo: the right side, size, order type and price, until it's "
                         "calm and automatic.", show="Practise execution until it's automatic"),
                dict(say="Read the order ticket from top to bottom before every click.",
                     show="Read the ticket before every click"),
                dict(say="Demo fills are often kinder than live fills, so add realistic rules for fills, slippage "
                         "and fees.", show="Demo fills are kinder: make them realistic"),
                dict(say="A no-trade checklist lists reasons to stay out. One yes is enough to skip the trade.",
                     show="No-trade checklist: one item = no trade"),
                dict(say="Move to small live trades only when your demo results hold up honestly.",
                     show="Go live small, and only when ready"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll compare trading styles: scalping, day trading and "
                         "position trading, and what each one really demands.",
                     show="Next: Scalping, Day Trading, Position Trading"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson twenty six.", show="See you in lesson 26"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-26  (topics 514, 512, 513)
    "a26_scalping_day_trading_position": dict(
        code="A-26", track="A", topics=[514, 512, 513], playlist=START_HERE,
        title="Scalping, Day Trading and Position Trading",
        titles=["Scalping vs Day Trading vs Position Trading: Which Style Fits You? (Beginner Lesson)",
                "Trading Styles Explained: Scalping, HFT, Day Trading and Position Trading (Lesson 26)",
                "Start Here: What Retail Traders Can and Can't Do vs HFT Firms"],
        thumb=("SCALP, DAY", "OR POSITION", "TRADING STYLES"), thumb_tag="BEGINNER LESSON 26",
        thumb_setup="trendline", panel_tag="START HERE\nlesson 26",
        level="Start Here - lesson 26", seo_setup=None,
        extra_tags=["scalping vs day trading", "what is scalping", "what is position trading",
                    "day trading for beginners", "high frequency trading explained", "trading styles explained",
                    "which trading style is best for beginners", "holding period trading", "beginner trading course"],
        hashtags=["#daytrading", "#scalping", "#tradingforbeginners", "#learntotrade"],
        summary=("Lesson 26 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Compare "
                 "trading styles by holding period: ultra-scalping and high-frequency trading, scalping, day "
                 "trading that is flat before the close, and position trading that lasts weeks to months. See "
                 "what retail traders realistically can and can't do compared with HFT firms, how costs per "
                 "trade change with each style, and how stop width changes position size, with example numbers. "
                 "Honest about how hard each style is. Includes a practice quiz."),
        objectives=["How holding period defines a trading style",
                    "Ultra-scalping and HFT: what retail traders can't match",
                    "Scalping and its costs, with example numbers",
                    "Day trading: flat before the close",
                    "Position trading: weeks to months, wider stops, smaller size",
                    "How to choose a style honestly, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="trendline", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Two traders look at the same market. One holds a trade for thirty seconds. The other "
                              "holds for three months. Both call themselves traders."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="They need different skills, different amounts of time, different stops, and they pay "
                              "very different costs."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll compare scalping, day trading and position "
                              "trading, and learn honestly what a retail trader can and can't do."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, how the holding period of a trade defines your trading style.",
                     show="Holding period = trading style"),
                dict(say="Then the fastest end: ultra-scalping and high-frequency trading, and what retail traders "
                         "can't match.", show="Ultra-scalping and HFT"),
                dict(say="Next, scalping and its costs, with example numbers.", show="Scalping and its costs"),
                dict(say="Then day trading, where you're flat before the close, and position trading, which lasts "
                         "weeks to months.", show="Day trading and position trading"),
                dict(say="And finally, how to choose a style honestly, and a quiz.", show="Choosing honestly, and a quiz"),
            ]),
            dict(id="holding", chapter="Holding period = style", kind="cards", heading="Holding period = style",
                 segs=[
                     dict(say="The simplest way to tell trading styles apart is the holding period.", show=None),
                     dict(say="The holding period is how long you usually stay in a trade, from entry to exit.",
                          show="HOLDING PERIOD = time from entry to exit"),
                     dict(say="Shorter holding periods usually mean more trades, smaller targets, tighter stops, "
                              "and more time watching the screen.", show="Shorter: more trades, smaller moves"),
                     dict(say="Longer holding periods usually mean fewer trades, bigger targets, wider stops, and "
                              "more risk from overnight and weekend gaps.", show="Longer: fewer trades, bigger moves"),
                     dict(say="No style is best. Each one trades one set of problems for another.",
                          show="No style is best, only different problems"),
                 ]),
            dict(id="styles", chapter="Four styles side by side", kind="compare", heading="Four styles side by side",
                 cols=["", "Typical hold", "Trades", "Screen time"],
                 rows=[["Ultra-scalping / HFT", "Milliseconds to seconds", "Thousands, by machines", "Computers, not people"],
                       ["Scalping", "Seconds to minutes", "Many a day", "Full focus, all session"],
                       ["Day trading", "Minutes to hours", "A few a day", "Hours in the session"],
                       ["Position trading", "Weeks to months", "A few a month", "Short daily checks"]],
                 segs=[
                     dict(rows=0, say="Here are four styles side by side, from fastest to slowest. These are rough "
                                      "descriptions, not strict rules."),
                     dict(rows=1, say="Ultra-scalping and high-frequency trading hold for milliseconds to seconds. "
                                      "It's done by computers, often thousands of trades a day."),
                     dict(rows=2, say="Scalping holds for seconds to a few minutes. Scalpers take many trades a day, "
                                      "and need full focus for the whole session."),
                     dict(rows=3, say="Day trading holds for minutes to hours, but every trade is closed before the "
                                      "session ends. Usually a few trades a day."),
                     dict(rows=4, say="Position trading holds for weeks to months. Only a few trades a month, and the "
                                      "chart can be checked in a short session each day."),
                     dict(rows=4, say="Between day trading and position trading sits swing trading, which holds for "
                                      "days to a few weeks. It gets its own lesson later in the course."),
                 ]),
            dict(id="hft", chapter="Ultra-scalping and HFT", kind="cards", heading="Ultra-scalping and HFT",
                 segs=[
                     dict(say="Let's start at the fastest end of the market.", show=None),
                     dict(say="High-frequency trading, or HFT, means firms using computer programs to trade in tiny "
                              "fractions of a second, often millions of messages a day.",
                          show="HFT = programs trading in fractions of a second"),
                     dict(say="Many of these firms are market makers. They post buy and sell orders all day, and try "
                              "to earn a tiny amount from the spread, many, many times over.",
                          show="Often market makers, earning the spread"),
                     dict(say="To do that, they place their servers in the same buildings as the exchange's "
                              "computers. This is called co-location.", show="CO-LOCATION: servers next to the exchange"),
                     dict(say="They buy the fastest data feeds, write custom software, and often pay much lower fees "
                              "per trade than any individual can get.", show="Fastest data, custom software, low fees"),
                     dict(say="Ultra-scalping is when a person tries to grab one or two ticks in seconds. In that game, "
                              "you're racing those machines.", show="Ultra-scalping = racing the machines"),
                 ]),
            dict(id="cant", chapter="What retail can't do", kind="compare", heading="HFT firm vs retail trader",
                 cols=["", "HFT firm", "Retail trader"],
                 rows=[["Speed", "Millionths of a second", "Much slower: internet + broker"],
                       ["Location", "Servers next to the exchange", "Home or office"],
                       ["Costs per trade", "Very low, sometimes rebates", "Commissions and the spread"],
                       ["Data", "Direct exchange feeds", "Usually through the broker"],
                       ["Team", "Engineers and big budgets", "Usually just you"]],
                 segs=[
                     dict(rows=0, say="Here's an honest side-by-side of an HFT firm and a retail trader, which means an "
                                      "individual trading their own money."),
                     dict(rows=1, say="Speed. HFT systems react in millionths of a second. Your order travels through "
                                      "your internet connection and your broker's systems first."),
                     dict(rows=2, say="Location. Their servers sit next to the exchange. Yours is wherever you are."),
                     dict(rows=3, say="Costs. Their cost per trade is tiny, and some exchanges even pay them rebates "
                                      "for adding orders. You pay commissions and cross the spread."),
                     dict(rows=4, say="Data. They read the exchange's own feeds directly. You usually see data passed "
                                      "on through your broker or platform."),
                     dict(rows=5, say="And the team. They have engineers and big budgets. You have you. So, if your "
                                      "plan depends on being the fastest, a retail trader will lose that race."),
                 ]),
            dict(id="can", chapter="What retail can do", kind="cards", heading="What retail traders can do",
                 segs=[
                     dict(say="That sounds bleak, but it's only half the story. Retail traders have a few real "
                              "advantages.", show=None),
                     dict(say="You don't have to trade every second. You can wait for one clear setup, and skip "
                              "everything else.", show="You can wait. Machines must keep trading."),
                     dict(say="You can choose longer holding periods, where a few milliseconds of speed don't matter "
                              "at all.", show="Longer holds: speed stops mattering"),
                     dict(say="Your size is small, so you can usually get in and out of liquid markets without "
                              "moving the price.", show="Small size: easy to get in and out"),
                     dict(say="And you answer to nobody. No boss, no client, no quarterly target forcing you to trade.",
                          show="No one forces you to trade"),
                     dict(say="So the realistic plan is not to beat the machines at their game. It's to play a "
                              "slower game where speed isn't the edge.", show="Play a slower game"),
                 ]),
            dict(id="scalping", chapter="Scalping, honestly", kind="cards", heading="Scalping, honestly", segs=[
                dict(say="Now scalping by people, which is slower than HFT, but still very fast.", show=None),
                dict(say="Scalpers aim for small moves, often a few ticks, and hold for seconds to minutes. They "
                         "may take dozens of trades in a session.", show="SCALPING: small moves, seconds to minutes"),
                dict(say="It needs fast decisions, total focus, excellent order execution, and very low costs.",
                     show="Needs focus, fast execution, low costs"),
                dict(say="The hard part is maths. With small targets, the spread and commissions take a big share "
                         "of every win, and slippage on stops hurts more.", show="Costs take a big share of small wins"),
                dict(say="It's also mentally draining. Many beginners who try scalping end up overtrading, which "
                         "has its own lesson in the psychology series.", show="Draining, and easy to overtrade"),
                dict(say="Scalping isn't impossible, but it is one of the hardest styles to make work after costs. "
                         "It's rarely a good place to start.", show="One of the hardest styles after costs"),
            ]),
            dict(id="costs", chapter="Costs per trade", kind="compare", fixed=True,
                 heading="Same fees, different targets",
                 cols=["", "Target", "Gross win", "Fees take"],
                 rows=[["Scalp", "4 ticks", "$8", "37.5%"], ["Day trade", "20 ticks", "$40", "7.5%"],
                       ["Position trade", "400 ticks", "$800", "About 0.4%"]],
                 segs=[
                     dict(rows=0, say="Let's use the example contract from lesson twenty three: two dollars per tick, "
                                      "and an example three dollars of fees per round trip. Example numbers only."),
                     dict(rows=1, say="A scalp aiming for four ticks wins eight dollars gross. The fees take thirty "
                                      "seven and a half percent of it."),
                     dict(rows=2, say="A day trade aiming for twenty ticks wins forty dollars. The fees take seven and "
                                      "a half percent."),
                     dict(rows=3, say="A position trade aiming for four hundred ticks wins eight hundred dollars. The "
                                      "fees take less than half a percent."),
                     dict(rows=3, say="The fee per trade is the same. What changes is how big it is compared with "
                                      "what you're trying to win. And slippage hurts small targets the same way."),
                 ]),
            dict(id="month", chapter="Costs per month", kind="cards", fixed=True, heading="Costs per month",
                 segs=[
                     dict(say="Now multiply by how often each style trades. Same example fees of three dollars per "
                              "trade.", show="EXAMPLE NUMBERS ONLY"),
                     dict(say="A scalper taking ten trades a day, for twenty trading days, makes two hundred trades. "
                              "That's six hundred dollars of fees a month.",
                          show="Scalper: 10 × 20 = 200 trades → $600"),
                     dict(say="A day trader taking two trades a day makes forty trades. That's one hundred and "
                              "twenty dollars.", show="Day trader: 2 × 20 = 40 trades → $120"),
                     dict(say="A position trader making three trades a month pays nine dollars.",
                          show="Position trader: 3 trades → $9"),
                     dict(say="The scalper must earn six hundred dollars every month before making a single cent. "
                              "Position trades have other costs, like financing on leveraged positions, but far "
                              "fewer fees.", show="Scalper starts every month $600 behind"),
                 ]),
            dict(id="daytrading", chapter="Day trading: flat by close", kind="cards",
                 heading="Day trading: flat by the close", segs=[
                     dict(say="Next, day trading.", show=None),
                     dict(say="A day trader opens and closes every trade within the same session. By the close, they "
                              "hold nothing. That's called being flat.", show="FLAT = no open positions"),
                     dict(say="The big benefit: no overnight risk. News that breaks while the market is closed can't "
                              "gap through your stop.", show="✓  No overnight gap risk"),
                     dict(say="The cost: you need to be at the screen during the session, often during the busiest "
                              "hours, and that clashes with most jobs.", show="✗  You must be there in the session"),
                     dict(say="Intraday charts are also noisy, so stops are tighter and get hit more often.",
                          show="✗  Noisy charts, tighter stops"),
                     dict(say="Rules for day trading in margin accounts differ by country, and have recently changed "
                              "in the United States. Check the current rules with your broker.",
                          show="Day trading rules: check your broker"),
                 ]),
            dict(id="dayflow", chapter="A day trader's session", kind="flow", heading="A day trader's session",
                 nodes=[("Prepare", "Levels, news, plan"), ("Wait", "For your setup"), ("Trade", "Few, planned trades"),
                        ("Stop time", "No new trades"), ("Flat", "Closed by the end")],
                 segs=[
                     dict(upto=0, say="Here's the shape of a disciplined day trader's session. Before the open, they "
                                      "prepare: key levels, the news calendar, and the plan for the day."),
                     dict(upto=1, say="Then they wait for a setup from their plan. Many of the best day traders spend "
                                      "most of the session waiting."),
                     dict(upto=2, say="They take a small number of planned trades, each one sized by their risk rule."),
                     dict(upto=3, say="At a set time, or after hitting a daily loss limit, they stop opening new "
                                      "trades."),
                     dict(upto=4, say="And before the session ends, every position is closed. They're flat."),
                     dict(upto=4, note="Flat before the close. Every day.",
                          say="A day trade that's held overnight because it's losing isn't a day trade any more. It's "
                              "an unplanned position trade, with none of the planning."),
                 ]),
            dict(id="position", chapter="Position trading", kind="cards", heading="Position trading", segs=[
                dict(say="Now the slowest style in this lesson: position trading.", show=None),
                dict(say="A position trader holds for weeks to months, trying to catch a large part of a big trend, "
                         "often using daily and weekly charts.", show="POSITION: weeks to months, daily and weekly charts"),
                dict(say="It needs much less screen time. Many position traders check their charts once a day, "
                         "outside working hours.", show="✓  Less screen time"),
                dict(say="Costs per trade matter much less, because targets are much bigger.",
                     show="✓  Fees are small compared to targets"),
                dict(say="But stops must be wide, positions stay open through nights, weekends and news, and gaps "
                         "can jump past the stop.", show="✗  Wide stops, and gap risk"),
                dict(say="It also needs patience. Sitting through weeks of pullbacks, without touching the trade, is "
                         "harder than it sounds.", show="✗  It takes real patience"),
            ]),
            dict(id="size", chapter="Stop width and size", kind="compare", fixed=True,
                 heading="Same $100 risk, two styles",
                 cols=["", "Day trade", "Position trade"],
                 rows=[["Risk on the trade", "$100", "$100"], ["Stop distance", "$0.25 a share", "$5.00 a share"],
                       ["Position size", "$100 ÷ $0.25 = 400 shares", "$100 ÷ $5.00 = 20 shares"],
                       ["Overnight risk", "None, flat by close", "Gaps can jump the stop"]],
                 segs=[
                     dict(rows=0, say="Here's how the style changes your position size. Same risk of one hundred "
                                      "dollars, on an example stock. Example numbers only."),
                     dict(rows=1, say="Both traders risk one hundred dollars on the trade."),
                     dict(rows=2, say="The day trader's stop is twenty five cents away, on an intraday chart. The "
                                      "position trader's stop is five dollars away, on a daily chart."),
                     dict(rows=3, say="So the day trader can hold four hundred shares, and the position trader only "
                                      "twenty. Wider stops mean smaller size, for the same risk."),
                     dict(rows=4, say="And remember the overnight row. The day trader is flat every evening. The "
                                      "position trader's stop can be gapped, so the real loss can be bigger than one "
                                      "hundred dollars, as you saw in lesson twenty four."),
                 ]),
            dict(id="choose", chapter="Choosing honestly", kind="cards", heading="Choosing honestly", segs=[
                dict(say="So which style should you choose? Start with honest answers, not with what looks exciting "
                         "online.", show=None),
                dict(say="How much time do you really have, and when? If you work during market hours, scalping and "
                         "day trading may simply not fit.", show="Your real time, and when you have it"),
                dict(say="How do you handle pressure? Fast styles need quick decisions. Slow styles need patience "
                         "through long pullbacks.", show="Pressure, or patience?"),
                dict(say="And how big is your account compared with the stops your style needs?",
                     show="Account size vs the stops you need"),
                dict(say="Be honest about difficulty, too. Studies of retail day traders have found that most of "
                         "them lose money over time. Faster styles don't make success easier.",
                     show="Most retail day traders lose money"),
                dict(say="Whatever you choose, practise it on a demo first, with realistic costs, and size small.",
                     show="Demo first, realistic costs, small size"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A trader closes every position before the session ends. What style is that?",
                          options=["Day trading", "Position trading", "Investing"], answer=0, tag="WHICH STYLE?"),
                     dict(text="Same $3 fee. Which target do fees hurt most?",
                          options=["4 ticks", "20 ticks", "400 ticks"], answer=0, tag="COSTS"),
                     dict(text="What can a retail trader realistically NOT beat HFT firms at?",
                          options=["Patience", "Raw speed", "Waiting for one setup"], answer=1, tag="RETAIL VS HFT"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A trader closes every position before the session ends. What "
                             "style is that? A, day trading. B, position trading. Or C, investing.",
                          "The answer is A, day trading.",
                          "Day traders are flat before the close, so news overnight can't gap through their stops.") +
                       _q(1, "Question two. With the same three dollar fee per trade, which target do fees hurt most? "
                             "A, four ticks. B, twenty ticks. Or C, four hundred ticks.",
                          "The answer is A, four ticks.",
                          "The fee is the same, but on a small target it's a much bigger share of the win. In our "
                          "example, thirty seven and a half percent.") +
                       _q(2, "Question three. What can a retail trader realistically not beat HFT firms at? A, "
                             "patience. B, raw speed. Or C, waiting for one setup.",
                          "The answer is B, raw speed.",
                          "HFT firms have servers next to the exchange and react in millionths of a second. Retail "
                          "traders compete on patience and timeframe, not speed.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Your holding period defines your style: from milliseconds, to minutes, to hours, to "
                         "months.", show="Holding period defines the style"),
                dict(say="HFT firms win on speed, location and cost. A retail trader shouldn't try to race them.",
                     show="Don't race the machines"),
                dict(say="Scalping has the biggest cost problem: fees and slippage take a big share of small wins.",
                     show="Scalping: costs eat small wins"),
                dict(say="Day traders are flat before the close. Position traders hold for weeks to months, with "
                         "wider stops and smaller size.", show="Day: flat by close. Position: wide stops."),
                dict(say="Choose by your real time, temperament and account, and stay honest about how hard it is.",
                     show="Choose honestly, and practise first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll learn moving averages: the simple, exponential, "
                         "weighted and Hull moving average, and how each one is calculated.",
                     show="Next: Moving Averages: SMA, EMA, WMA, HMA"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson twenty seven.", show="See you in lesson 27"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-27  (topics 237, 238, 241, 242)
    "a27_moving_averages_sma_ema": dict(
        code="A-27", track="A", topics=[237, 238, 241, 242], playlist=START_HERE,
        title="Moving Averages: SMA, EMA, WMA and HMA",
        titles=["Moving Averages Explained: SMA, EMA, WMA and HMA for Beginners (With Examples)",
                "How Moving Averages Are Calculated: SMA vs EMA vs WMA vs Hull (Beginner Lesson 27)",
                "Start Here: Simple vs Exponential Moving Average, and Why Every MA Lags"],
        thumb=("MOVING", "AVERAGES", "SMA VS EMA"), thumb_tag="BEGINNER LESSON 27",
        thumb_setup="trendline_bounce", panel_tag="START HERE\nlesson 27",
        level="Start Here - lesson 27", seo_setup=None,
        extra_tags=["moving average explained", "sma vs ema", "simple moving average", "exponential moving average",
                    "weighted moving average", "hull moving average", "how to calculate ema",
                    "moving average lag", "beginner trading course"],
        hashtags=["#movingaverage", "#technicalanalysis", "#tradingforbeginners", "#learntotrade"],
        summary=("Lesson 27 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn what a "
                 "moving average is and how the four common types are calculated, with tiny worked examples: the "
                 "simple moving average, the exponential moving average and its smoothing factor, the weighted "
                 "moving average, and the idea behind the Hull moving average. See why every moving average lags, "
                 "how each one reacts to a sudden price jump, and when moving averages fail. Includes a quiz."),
        objectives=["What a moving average is, and why traders use it",
                    "The SMA, with a 5-period worked example",
                    "The EMA and its smoothing factor 2 ÷ (N + 1)",
                    "The WMA and its weights, with an example",
                    "The Hull moving average in plain words",
                    "Lag, choosing a period, when MAs fail, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="trendline_bounce", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Price charts are noisy. Every candle wiggles up and down, and it can be hard to see "
                              "the bigger picture."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="A moving average is one of the oldest tools for calming that noise down. It's on almost "
                              "every chart you'll ever see."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn the four common moving averages, how "
                              "each one is calculated, with tiny examples, and what they can and can't tell you."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a moving average is, and why traders use one.",
                     show="What a moving average is"),
                dict(say="Then the simple moving average, worked out by hand.", show="The SMA, worked by hand"),
                dict(say="Next, the exponential moving average and its smoothing factor.",
                     show="The EMA and its smoothing factor"),
                dict(say="Then the weighted moving average, and the idea behind the Hull moving average.",
                     show="The WMA and the Hull MA"),
                dict(say="And finally, lag, choosing a period, when moving averages fail, and a quiz.",
                     show="Lag, periods, failures, and a quiz"),
            ]),
            dict(id="whatis", chapter="What is a moving average?", kind="cards", heading="What is a moving average?",
                 segs=[
                     dict(say="Let's start with the idea.", show=None),
                     dict(say="A moving average is the average price over the last few candles, recalculated on every "
                              "new candle. Joined together, those averages make a smooth line.",
                          show="Average of the last N candles, every candle"),
                     dict(say="The number of candles is called the period, or length. A ten period average uses the "
                              "last ten candles.", show="PERIOD = how many candles"),
                     dict(say="Most moving averages use closing prices, unless you change the setting.",
                          show="Usually uses closing prices"),
                     dict(say="Traders use them to see the direction of the trend, to smooth out noise, and as a "
                              "rough guide to where price has been, on average.",
                          show="Trend direction, smoothing, a rough guide"),
                     dict(say="One thing to remember from the start: a moving average only describes the past. It "
                              "can't know what the next candle will do.", show="It describes the past, not the future"),
                 ]),
            dict(id="sma", chapter="The SMA, by hand", kind="flow", fixed=True, heading="The SMA, by hand",
                 nodes=[("5 closes", "10, 11, 12, 11, 13"), ("Add up", "Total 57"), ("Divide", "57 ÷ 5 = 11.4"),
                        ("New close", "14 comes in"), ("Slide", "Drop 10: 61 ÷ 5 = 12.2")],
                 segs=[
                     dict(upto=0, say="The simple moving average, or SMA, is a plain average. Let's work out a five "
                                      "period SMA with example numbers. The last five closes are ten, eleven, twelve, "
                                      "eleven and thirteen."),
                     dict(upto=1, say="Add them up. The total is fifty seven."),
                     dict(upto=2, say="Divide by five. The five period SMA is eleven point four."),
                     dict(upto=3, say="Now a new candle closes at fourteen."),
                     dict(upto=4, say="The window slides forward. The oldest close, ten, drops out, and fourteen comes "
                                      "in. The new total is sixty one, divided by five is twelve point two."),
                     dict(upto=4, note="Every close in the window counts the same.",
                          say="In an SMA, every close in the window counts exactly the same, whether it happened "
                              "yesterday or five candles ago."),
                 ]),
            dict(id="smachart", chapter="The SMA on a chart", kind="pattern", fixed=True,
                 heading="The SMA on a chart",
                 path=[[0, 0.3], [6, 0.38], [9, 0.33], [15, 0.55], [18, 0.5], [24, 0.72], [27, 0.66], [32, 0.8],
                       [35, 0.76]], noise=0.02,
                 marks=[
                        {"kind": "seg", "x0": 9, "y0": 0.342, "x1": 12, "y1": 0.369, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 12, "y0": 0.369, "x1": 15, "y1": 0.417, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 15, "y0": 0.417, "x1": 18, "y1": 0.463, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 18, "y0": 0.463, "x1": 21, "y1": 0.525, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 21, "y0": 0.525, "x1": 24, "y1": 0.587, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 24, "y0": 0.587, "x1": 27, "y1": 0.631, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 27, "y0": 0.631, "x1": 30, "y1": 0.685, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 30, "y0": 0.685, "x1": 33, "y1": 0.727, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 33, "y0": 0.727, "x1": 35, "y1": 0.738, "color": "accent", "phase": 2,
                         "label": "SMA 10"}],
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart of a steady uptrend. Lots of small ups and downs along "
                              "the way."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The yellow line is a sketch of a ten period SMA, drawn by hand for teaching. It starts "
                              "at the tenth candle, because it needs ten closes first."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Notice two things. The line is much smoother than the candles. And in this uptrend, it "
                              "sits below price, because it's an average of older, lower prices."),
                 ]),
            dict(id="lag", chapter="Every average lags", kind="cards", heading="Every average lags", segs=[
                dict(say="That second point has a name: lag.", show=None),
                dict(say="Lag means a moving average always reacts after price moves, never before. It's built from "
                         "past prices, so it's always a little behind.", show="LAG: the average reacts after price"),
                dict(say="A longer period, like two hundred, is very smooth, but very slow to react.",
                     show="Longer period: smoother, but slower"),
                dict(say="A shorter period, like nine, reacts quickly, but follows more of the noise.",
                     show="Shorter period: faster, but noisier"),
                dict(say="You can't get rid of this trade-off, only choose where you sit on it. The other moving "
                         "averages in this lesson are different attempts to reduce lag.",
                     show="Every MA type is a trade-off on lag"),
            ]),
            dict(id="ema", chapter="The EMA: smoothing factor", kind="cards", fixed=True,
                 heading="The EMA: smoothing factor", segs=[
                     dict(say="The exponential moving average, or EMA, gives more weight to the most recent prices, "
                              "so it reacts faster than an SMA of the same length.", show="EMA: recent prices count more"),
                     dict(say="Each new EMA moves part of the way from yesterday's EMA towards today's close. How far "
                              "it moves is set by the smoothing factor.",
                          show="New EMA = old EMA + k × (close − old EMA)"),
                     dict(say="The usual smoothing factor is two divided by the period plus one. Traders call it k.",
                          show="k = 2 ÷ (N + 1)"),
                     dict(say="For a five period EMA, that's two divided by six, which is one third.",
                          show="N = 5: k = 2 ÷ 6 = 1/3"),
                     dict(say="For a nine period EMA, it's two divided by ten, which is zero point two.",
                          show="N = 9: k = 2 ÷ 10 = 0.2"),
                     dict(say="And for a twenty period EMA, it's two divided by twenty one, about zero point zero "
                              "nine five. The longer the period, the smaller each step.",
                          show="N = 20: k = 2 ÷ 21 ≈ 0.095"),
                 ]),
            dict(id="emaex", chapter="The EMA, by hand", kind="flow", fixed=True, heading="The EMA, by hand",
                 nodes=[("Start", "Old EMA 11.4"), ("New close", "14"), ("Gap", "14 − 11.4 = 2.6"),
                        ("Step", "2.6 × 1/3 ≈ 0.87"), ("New EMA", "≈ 12.27")],
                 segs=[
                     dict(upto=0, say="Let's do one EMA step with the same example numbers. A common way to start an "
                                      "EMA is with an SMA, so our five period EMA starts at eleven point four."),
                     dict(upto=1, say="The new candle closes at fourteen."),
                     dict(upto=2, say="The gap between the close and the old EMA is fourteen minus eleven point four, "
                                      "which is two point six."),
                     dict(upto=3, say="Multiply by the smoothing factor of one third. That's about zero point eight "
                                      "seven."),
                     dict(upto=4, say="Add it to the old EMA. The new EMA is about twelve point two seven."),
                     dict(upto=4, note="EMA ≈ 12.27, SMA = 12.2: the EMA moved a little more.",
                          say="The SMA was twelve point two. The EMA moved a little further towards the new price. "
                              "After one more close at fifteen, the SMA is thirteen and the EMA about thirteen point "
                              "one eight."),
                 ]),
            dict(id="wma", chapter="The WMA: weights", kind="cards", fixed=True, heading="The WMA: weights", segs=[
                dict(say="The weighted moving average, or WMA, also favours recent prices, but in a simpler, fixed "
                         "way.", show="WMA: fixed weights, newest counts most"),
                dict(say="For five periods, the newest close gets a weight of five, the one before gets four, then "
                         "three, two and one.", show="Weights 5, 4, 3, 2, 1 (newest = 5)"),
                dict(say="The weights add up to fifteen, so you divide by fifteen instead of five.",
                     show="Divide by 5 + 4 + 3 + 2 + 1 = 15"),
                dict(say="With our closes of ten, eleven, twelve, eleven and thirteen, that's ten times one, plus "
                         "eleven times two, plus twelve times three, plus eleven times four, plus thirteen times "
                         "five. The total is one hundred and seventy seven.",
                     show="10×1 + 11×2 + 12×3 + 11×4 + 13×5 = 177"),
                dict(say="One hundred and seventy seven divided by fifteen is eleven point eight. That's above the "
                         "SMA of eleven point four, because the newest close, thirteen, counts most.",
                     show="177 ÷ 15 = 11.8 (SMA was 11.4)"),
                dict(say="Unlike the EMA, a WMA forgets old prices completely once they leave the window.",
                     show="Old prices drop out completely"),
            ]),
            dict(id="hma", chapter="The Hull MA in plain words", kind="cards", heading="The Hull MA in plain words",
                 segs=[
                     dict(say="The Hull moving average, or HMA, was designed by Alan Hull to be both smooth and fast. "
                              "Here's the idea in plain words.", show=None),
                     dict(say="Step one: take a fast WMA, using half the period, and a normal WMA, using the full "
                              "period.", show="1. A half-length WMA and a full WMA"),
                     dict(say="Step two: double the fast one and subtract the slow one. This pushes the line ahead, "
                              "towards the latest price, to cancel out some of the lag.",
                          show="2. 2 × fast − slow: pushes towards price"),
                     dict(say="Step three: smooth that result with another short WMA, whose length is the square root "
                              "of the period.", show="3. Smooth it with a √N-length WMA"),
                     dict(say="The result follows price very closely and stays fairly smooth. But because it pushes "
                              "ahead, it can overshoot price after a sudden move.",
                          show="Fast and smooth, but it can overshoot"),
                     dict(say="You don't need to calculate it by hand. Your platform does it. What matters is knowing "
                              "how it behaves.", show="Know how it behaves, let the platform calculate"),
                 ]),
            dict(id="jump", chapter="The jump test", kind="compare", fixed=True,
                 heading="Price jumps from 10 to 15 (5-period)",
                 cols=["", "1 candle later", "2 candles later", "5 candles later"],
                 rows=[["SMA", "11.0", "12.0", "15.0"], ["EMA", "About 11.67", "About 12.78", "About 14.34"],
                       ["WMA", "About 11.67", "13.0", "15.0"], ["HMA", "About 13.33", "About 16.33: overshoots", "About 15.11"]],
                 segs=[
                     dict(rows=0, say="Here's a simple test with example numbers. Price sits at ten for a while, then "
                                      "jumps to fifteen and stays there. How do five period averages react?"),
                     dict(rows=1, say="The SMA climbs in equal steps, eleven, then twelve, and reaches fifteen only "
                                      "after five candles, when the old prices have all left the window."),
                     dict(rows=2, say="The EMA jumps to about eleven point six seven, then twelve point seven eight. "
                                      "It gets close, but never fully forgets the old prices. After five candles, "
                                      "it's still about fourteen point three four."),
                     dict(rows=3, say="The WMA moves faster than the SMA. Thirteen after two candles, and fifteen after "
                                      "five."),
                     dict(rows=4, say="Using one common formula, the HMA reacts fastest of all, but after two candles "
                                      "it overshoots to about sixteen point three three, above the price itself, "
                                      "before settling back."),
                     dict(rows=4, say="So faster isn't simply better. Faster averages react sooner, but they also "
                                      "react more to noise and can overshoot."),
                 ]),
            dict(id="smaema", chapter="SMA vs EMA at a turn", kind="pattern", fixed=True,
                 heading="SMA vs EMA at a turn",
                 path=[[0, 0.3], [8, 0.45], [11, 0.42], [20, 0.78], [22, 0.74], [23, 0.8], [27, 0.55], [29, 0.6],
                       [35, 0.3]], noise=0.02,
                 marks=[
                        {"kind": "seg", "x0": 9, "y0": 0.382, "x1": 12, "y1": 0.417, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 12, "y0": 0.417, "x1": 15, "y1": 0.466, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 15, "y0": 0.466, "x1": 18, "y1": 0.535, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 18, "y0": 0.535, "x1": 21, "y1": 0.634, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 21, "y0": 0.634, "x1": 24, "y1": 0.712, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 24, "y0": 0.712, "x1": 27, "y1": 0.71, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 27, "y0": 0.71, "x1": 30, "y1": 0.66, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 30, "y0": 0.66, "x1": 33, "y1": 0.565, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 33, "y0": 0.565, "x1": 35, "y1": 0.489, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 9, "y0": 0.382, "x1": 12, "y1": 0.407, "color": "accent", "phase": 3},
                        {"kind": "seg", "x0": 12, "y0": 0.407, "x1": 15, "y1": 0.47, "color": "accent", "phase": 3},
                        {"kind": "seg", "x0": 15, "y0": 0.47, "x1": 18, "y1": 0.558, "color": "accent", "phase": 3},
                        {"kind": "seg", "x0": 18, "y0": 0.558, "x1": 21, "y1": 0.65, "color": "accent", "phase": 3},
                        {"kind": "seg", "x0": 21, "y0": 0.65, "x1": 24, "y1": 0.699, "color": "accent", "phase": 3},
                        {"kind": "seg", "x0": 24, "y0": 0.699, "x1": 27, "y1": 0.656, "color": "accent", "phase": 3},
                        {"kind": "seg", "x0": 27, "y0": 0.656, "x1": 30, "y1": 0.619, "color": "accent", "phase": 3},
                        {"kind": "seg", "x0": 30, "y0": 0.619, "x1": 33, "y1": 0.539, "color": "accent", "phase": 3},
                        {"kind": "seg", "x0": 33, "y0": 0.539, "x1": 35, "y1": 0.468, "color": "accent", "phase": 3},
                        {"kind": "text", "x": 36.4, "y": 0.524, "text": "SMA 10", "color": "entry", "ha": "left",
                         "phase": 2},
                        {"kind": "text", "x": 36.4, "y": 0.433, "text": "EMA 10", "color": "accent", "ha": "left",
                         "phase": 3}],
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Now an illustrative chart where the trend turns. Price rises, makes a top, and then "
                              "falls."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The blue line is a hand-drawn sketch of a ten period SMA. Look how long it keeps "
                              "rising, and then stays flat, after price has already turned down."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="The yellow line is a sketch of a ten period EMA. It turns down a few candles earlier, "
                              "because recent prices count more."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="But neither line called the top. Both turned down only after price had already "
                              "started falling, and the SMA much later. That's lag, and every moving average has it."),
                 ]),
            dict(id="periods", chapter="Which period?", kind="compare", heading="Common periods",
                 cols=["", "Often used for", "Behaviour"],
                 rows=[["Short: 9 to 21", "Short-term momentum, pullbacks", "Fast, follows noise"],
                       ["Medium: 50", "The medium-term trend", "Smoother, slower"],
                       ["Long: 200", "The big-picture trend", "Very smooth, very slow"]],
                 segs=[
                     dict(rows=0, say="Which period should you use? There's no correct number, but some are very "
                                      "common, so many traders watch them."),
                     dict(rows=1, say="Short periods, like nine to twenty one, are often used for short-term momentum "
                                      "and pullbacks. They're fast, and follow a lot of noise."),
                     dict(rows=2, say="A fifty period average is often used for the medium-term trend."),
                     dict(rows=3, say="And a two hundred period average, often on the daily chart, is used to judge the "
                                      "big-picture trend. It's very smooth, and very slow."),
                     dict(rows=3, say="Remember that the same period means different things on different timeframes. "
                                      "A two hundred period average on a five minute chart covers about sixteen hours "
                                      "of trading. On a daily chart, it covers most of a year."),
                 ]),
            dict(id="fail", chapter="When moving averages fail", kind="cards", heading="When moving averages fail",
                 segs=[
                     dict(say="Moving averages are useful, but they fail in predictable ways.", show=None),
                     dict(say="In a sideways, choppy market, price crosses the average again and again. Every cross "
                              "looks like a signal, and most of them go nowhere. These are called whipsaws.",
                          show="Chop: endless crosses, called WHIPSAWS"),
                     dict(say="At turning points, lag means the average confirms the turn late, after much of the "
                              "move has already happened.", show="At turns: confirmation comes late"),
                     dict(say="An average isn't a wall. Price often bounces near one, but it also slices straight "
                              "through. It's not support or resistance by magic.",
                          show="Not a magic support or resistance"),
                     dict(say="And small changes in settings, SMA or EMA, close or another price, can change where the "
                              "line sits. Don't treat one exact touch as important.",
                          show="Settings change the line: don't trust exact touches"),
                 ]),
            dict(id="practice", chapter="Practice routine", kind="flow", heading="Practice routine",
                 nodes=[("One MA", "Add a single average"), ("Compare", "SMA and EMA"), ("Replay", "Trends and chop"),
                        ("Note", "Where it helped"), ("Keep simple", "One or two lines")],
                 segs=[
                     dict(upto=0, say="Here's a simple way to practise. First, add one moving average to a chart, for "
                                      "example a twenty period SMA."),
                     dict(upto=1, say="Then add an EMA with the same period, and watch how differently they move."),
                     dict(upto=2, say="Use bar replay, which you met in the using your charts lesson, to step through "
                                      "both trending and choppy periods."),
                     dict(upto=3, say="Write down where the average helped you see the trend, and where it whipsawed."),
                     dict(upto=4, say="And keep your chart clean. One or two averages are plenty. Ten lines on a chart "
                                      "won't make your decisions ten times better."),
                     dict(upto=4, note="A moving average is a summary of the past, not a prediction.",
                          say="Whatever you see in practice, remember: a moving average summarises the past. It never "
                              "guarantees what happens next."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The last 5 closes are 10, 11, 12, 11 and 13. What is the 5-period SMA?",
                          options=["11.4", "12.0", "13.0"], answer=0, tag="DO THE MATH"),
                     dict(text="What is the usual EMA smoothing factor for a 9-period EMA?",
                          options=["0.1", "0.2", "0.9"], answer=1, tag="SMOOTHING FACTOR"),
                     dict(text="Why does every moving average lag price?",
                          options=["It is built from past prices", "The broker delays it", "It only uses highs"],
                          answer=0, tag="WHY THE LAG?"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The last five closes are ten, eleven, twelve, eleven and "
                             "thirteen. What is the five period SMA? A, eleven point four. B, twelve. Or C, thirteen.",
                          "The answer is A, eleven point four.",
                          "The five closes add up to fifty seven, and fifty seven divided by five is eleven point "
                          "four.") +
                       _q(1, "Question two. What is the usual smoothing factor for a nine period EMA? A, zero point "
                             "one. B, zero point two. Or C, zero point nine.",
                          "The answer is B, zero point two.",
                          "The smoothing factor is two divided by the period plus one. Two divided by ten is zero point "
                          "two.") +
                       _q(2, "Question three. Why does every moving average lag price? A, because it's built from "
                             "past prices. B, because the broker delays it. Or C, because it only uses highs.",
                          "The answer is A, because it's built from past prices.",
                          "An average of past closes can only react after price has moved. Faster averages lag less, "
                          "but never zero.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A moving average is the average of the last N closes, recalculated on every candle.",
                     show="Average of the last N closes"),
                dict(say="The SMA weights every close equally. The EMA moves part of the way to each new close, "
                         "using k equals two divided by N plus one.", show="SMA: equal. EMA: k = 2 ÷ (N + 1)"),
                dict(say="The WMA uses fixed weights, with the newest close counting most.",
                     show="WMA: fixed weights, newest most"),
                dict(say="The Hull MA pushes ahead to reduce lag, and can overshoot.", show="HMA: fast, can overshoot"),
                dict(say="Every moving average lags, and all of them whipsaw in choppy markets.",
                     show="All lag. All whipsaw in chop."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll look at popular EMA setups: the nine and twenty one, "
                         "and the twenty, fifty and two hundred.", show="Next: Popular EMA Setups: 9/21 and 20/50/200"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson twenty eight.", show="See you in lesson 28"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-28  (topics 239, 240)
    "a28_popular_ema_setups_9": dict(
        code="A-28", track="A", topics=[239, 240], playlist=START_HERE,
        title="Popular EMA Setups: 9/21 and 20/50/200",
        titles=["Popular EMA Setups Explained: 9/21 Crossover and 20/50/200 Trend Filter (Beginner Lesson)",
                "9 and 21 EMA Crossover, 20/50/200 EMAs and Pullbacks: Honest Beginner Guide (Lesson 28)",
                "Start Here: How Traders Use the 9/21 and 20/50/200 EMAs, and Where They Fail"],
        thumb=("EMA 9/21", "& 20/50/200", "SETUPS"), thumb_tag="BEGINNER LESSON 28",
        thumb_setup="trendline_bounce", panel_tag="START HERE\nlesson 28",
        level="Start Here - lesson 28", seo_setup=None,
        extra_tags=["9 21 ema crossover", "20 50 200 ema", "ema crossover strategy explained", "200 ema trend filter",
                    "ema pullback", "golden cross death cross", "moving average whipsaw", "ema for beginners",
                    "beginner trading course"],
        hashtags=["#ema", "#movingaverage", "#tradingforbeginners", "#technicalanalysis"],
        summary=("Lesson 28 of Start Here, the beginner course of the ShinobiMaster Trading Academy. Learn how "
                 "traders commonly use two popular EMA combinations: the fast 9 and 21 EMA pair, and the 20, 50 "
                 "and 200 EMA stack. See crossovers, trend filters and pullbacks to an EMA on illustrative sketch "
                 "charts, with a worked risk example in example numbers. Then see honestly where EMA setups fail: "
                 "lag, whipsaws in choppy markets, and late signals. No setup is a guaranteed signal. Includes a quiz."),
        objectives=["Why some EMA settings are so popular",
                    "The 9/21 pair and how a crossover works",
                    "Whipsaws: why crossovers fail in chop",
                    "The 20/50/200 stack as a trend filter",
                    "Pullbacks to an EMA, with a risk example",
                    "Lag in numbers, testing a rule, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="flag", dir="bull", panel_mode="title",
                 segs=[
                     dict(phase=1, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Open almost any trading video and you'll hear the same numbers: the nine and twenty "
                              "one EMA, and the twenty, fifty and two hundred."),
                     dict(phase=3, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="They're popular for good reasons. But they're often sold as magic signals, and they're "
                              "not."),
                     dict(phase=5, ops=0, label="AN EXAMPLE PRICE CHART",
                          say="Welcome back to Start Here. Today you'll learn how traders commonly use these EMA "
                              "setups, and, just as important, exactly where they fail."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why a few EMA settings became so popular.", show="Why these settings are popular"),
                dict(say="Then the nine and twenty one pair, how a crossover works, and why it whipsaws in chop.",
                     show="The 9/21 pair, crossovers and whipsaws"),
                dict(say="Next, the twenty, fifty and two hundred stack as a trend filter.",
                     show="The 20/50/200 stack as a trend filter"),
                dict(say="Then pullbacks to an EMA, with a worked risk example.", show="Pullbacks to an EMA, with risk"),
                dict(say="And finally, lag in numbers, how to test a rule honestly, and a quiz.",
                     show="Lag, testing a rule, and a quiz"),
            ]),
            dict(id="popular", chapter="Why these numbers?", kind="cards", heading="Why these numbers?", segs=[
                dict(say="In the last lesson, you learned how an EMA is calculated. So why do traders use these "
                         "particular periods?", show=None),
                dict(say="Mostly habit and history. These settings have been used and taught for decades, so many "
                         "traders and platforms show them by default.", show="Habit, history, and default settings"),
                dict(say="Because so many people watch them, price sometimes reacts around them. But many others "
                         "ignore them completely.", show="Many watch them, many ignore them"),
                dict(say="There's nothing special about the numbers themselves. A ten and twenty, or an eight and "
                         "twenty one, behave almost the same way.", show="No magic in the numbers themselves"),
                dict(say="So think of them as common tools for describing a trend, not as secret signals.",
                     show="Tools for describing a trend, not signals"),
            ]),
            dict(id="pair921", chapter="The 9/21 pair", kind="cards", fixed=True, heading="The 9/21 pair", segs=[
                dict(say="Let's start with the fast pair: the nine and the twenty one EMA.", show=None),
                dict(say="The nine EMA is the fast line. Its smoothing factor is two divided by ten, so it moves "
                         "twenty percent of the way towards each new close.", show="EMA 9: k = 0.2, the FAST line"),
                dict(say="The twenty one EMA is the slow line. Its smoothing factor is two divided by twenty two, so "
                         "it moves only about nine percent of the way.", show="EMA 21: k ≈ 0.09, the SLOW line"),
                dict(say="When the fast line is above the slow line, recent prices are higher than older prices. "
                         "Short-term momentum is up.", show="Fast above slow: short-term momentum up"),
                dict(say="When the fast line is below the slow line, short-term momentum is down.",
                     show="Fast below slow: short-term momentum down"),
                dict(say="This pair is popular with day traders and swing traders, on many different timeframes.",
                     show="Used on many timeframes"),
            ]),
            dict(id="cross", chapter="A 9/21 crossover", kind="pattern", fixed=True, heading="A 9/21 crossover",
                 path=[[0, 0.7], [6, 0.55], [8, 0.6], [14, 0.3], [16, 0.36], [18, 0.32], [24, 0.55], [26, 0.5],
                       [32, 0.75], [35, 0.72]], noise=0.02,
                 marks=[
                        {"kind": "seg", "x0": 2, "y0": 0.699, "x1": 5, "y1": 0.649, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 5, "y0": 0.649, "x1": 8, "y1": 0.615, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 8, "y0": 0.615, "x1": 11, "y1": 0.555, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 11, "y0": 0.555, "x1": 14, "y1": 0.451, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 14, "y0": 0.451, "x1": 17, "y1": 0.399, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 17, "y0": 0.399, "x1": 20, "y1": 0.382, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 20, "y0": 0.382, "x1": 23, "y1": 0.429, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 23, "y0": 0.429, "x1": 26, "y1": 0.474, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 26, "y0": 0.474, "x1": 29, "y1": 0.53, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 29, "y0": 0.53, "x1": 32, "y1": 0.62, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 32, "y0": 0.62, "x1": 35, "y1": 0.673, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 2, "y0": 0.726, "x1": 5, "y1": 0.695, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 5, "y0": 0.695, "x1": 8, "y1": 0.665, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 8, "y0": 0.665, "x1": 11, "y1": 0.623, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 11, "y0": 0.623, "x1": 14, "y1": 0.555, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 14, "y0": 0.555, "x1": 17, "y1": 0.502, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 17, "y0": 0.502, "x1": 20, "y1": 0.467, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 20, "y0": 0.467, "x1": 23, "y1": 0.469, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 23, "y0": 0.469, "x1": 26, "y1": 0.483, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 26, "y0": 0.483, "x1": 29, "y1": 0.508, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 29, "y0": 0.508, "x1": 32, "y1": 0.559, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 32, "y0": 0.559, "x1": 35, "y1": 0.601, "color": "entry", "phase": 2},
                        {"kind": "text", "x": 36.4, "y": 0.703, "text": "EMA 9", "color": "accent", "ha": "left", "phase": 2},
                        {"kind": "text", "x": 36.4, "y": 0.571, "text": "EMA 21", "color": "entry", "ha": "left", "phase": 2},
                        {"kind": "arrow", "at": 28, "where": "low", "text": "CROSS", "dx": 3, "dy": 0.25, "color": "text", "phase": 3},
                        {"kind": "point", "at": 14, "where": "low", "label": "LOW", "phase": 3}],
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative chart. Price falls, makes a low, and then rallies."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="The yellow line is a hand-drawn sketch of a nine EMA, and the blue line a twenty one "
                              "EMA. During the fall, the fast line stays below the slow line."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="After the low, the fast line eventually crosses above the slow line. That's a bullish "
                              "crossover. Some traders treat it as a sign that momentum has turned up."),
                     dict(upto=36, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="But look where it happened. The low was many candles earlier, and price had already "
                              "climbed a long way. A crossover confirms a move. It doesn't predict one."),
                 ]),
            dict(id="crossflow", chapter="Using a crossover", kind="flow", heading="One common way to use it",
                 nodes=[("Cross", "Fast crosses slow"), ("Close", "Wait for the close"), ("Bigger trend", "Agrees?"),
                        ("Stop", "Beyond a swing"), ("Size", "From your risk")],
                 segs=[
                     dict(upto=0, say="Here's one common way traders use a crossover. It's a framework to test, not a "
                                      "rule that works on its own. Step one: the fast EMA crosses the slow EMA."),
                     dict(upto=1, say="Step two: wait for the candle to close. Lines can cross and uncross inside a "
                                      "single candle."),
                     dict(upto=2, say="Step three: check the bigger picture. Many traders only take crossovers in the "
                                      "direction of the higher timeframe trend, like you saw in the multi-timeframe "
                                      "lesson."),
                     dict(upto=3, say="Step four: put the stop beyond a recent swing point on the chart, not just on "
                                      "the other side of the lines."),
                     dict(upto=4, say="Step five: size the position from your risk rule, exactly as in lesson twenty "
                                      "two."),
                     dict(upto=4, note="A crossover is a description of momentum, not a promise.",
                          say="Even with all five steps, many crossovers will lose. The point of the steps is to keep "
                              "those losses small."),
                 ]),
            dict(id="whipsaw", chapter="Whipsaws in chop", kind="pattern", fixed=True, heading="Whipsaws in chop",
                 path=[[0, 0.5], [3, 0.6], [6, 0.45], [9, 0.58], [12, 0.42], [15, 0.57], [18, 0.44], [21, 0.6],
                       [24, 0.46], [27, 0.58], [30, 0.43], [33, 0.55], [35, 0.5]], noise=0.02,
                 marks=[
                        {"kind": "seg", "x0": 1, "y0": 0.507, "x1": 3, "y1": 0.535, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 3, "y0": 0.535, "x1": 5, "y1": 0.53, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 5, "y0": 0.53, "x1": 7, "y1": 0.51, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 7, "y0": 0.51, "x1": 9, "y1": 0.528, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 9, "y0": 0.528, "x1": 11, "y1": 0.517, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 11, "y0": 0.517, "x1": 13, "y1": 0.492, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 13, "y0": 0.492, "x1": 15, "y1": 0.512, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 15, "y0": 0.512, "x1": 17, "y1": 0.509, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 17, "y0": 0.509, "x1": 19, "y1": 0.495, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 19, "y0": 0.495, "x1": 21, "y1": 0.524, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 21, "y0": 0.524, "x1": 23, "y1": 0.525, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 23, "y0": 0.525, "x1": 25, "y1": 0.51, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 25, "y0": 0.51, "x1": 27, "y1": 0.529, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 27, "y0": 0.529, "x1": 29, "y1": 0.519, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 29, "y0": 0.519, "x1": 31, "y1": 0.495, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 31, "y0": 0.495, "x1": 33, "y1": 0.508, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 33, "y0": 0.508, "x1": 35, "y1": 0.509, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 1, "y0": 0.503, "x1": 3, "y1": 0.517, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 3, "y0": 0.517, "x1": 5, "y1": 0.518, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 5, "y0": 0.518, "x1": 7, "y1": 0.51, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 7, "y0": 0.51, "x1": 9, "y1": 0.519, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 9, "y0": 0.519, "x1": 11, "y1": 0.515, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 11, "y0": 0.515, "x1": 13, "y1": 0.503, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 13, "y0": 0.503, "x1": 15, "y1": 0.511, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 15, "y0": 0.511, "x1": 17, "y1": 0.51, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 17, "y0": 0.51, "x1": 19, "y1": 0.502, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 19, "y0": 0.502, "x1": 21, "y1": 0.515, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 21, "y0": 0.515, "x1": 23, "y1": 0.517, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 23, "y0": 0.517, "x1": 25, "y1": 0.511, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 25, "y0": 0.511, "x1": 27, "y1": 0.52, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 27, "y0": 0.52, "x1": 29, "y1": 0.517, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 29, "y0": 0.517, "x1": 31, "y1": 0.505, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 31, "y0": 0.505, "x1": 33, "y1": 0.51, "color": "entry", "phase": 2},
                        {"kind": "seg", "x0": 33, "y0": 0.51, "x1": 35, "y1": 0.51, "color": "entry", "phase": 2},
                        {"kind": "text", "x": 36.4, "y": 0.539, "text": "EMA 9", "color": "accent", "ha": "left", "phase": 2},
                        {"kind": "text", "x": 36.4, "y": 0.48, "text": "EMA 21", "color": "entry", "ha": "left", "phase": 2}],
                 segs=[
                     dict(upto=36, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Now the same idea in a sideways, choppy market. Price swings up and down, and goes "
                              "nowhere."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Here are sketches of the same two EMAs. They're flat and tangled together, crossing "
                              "back and forth again and again."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Every one of those crosses would be a signal to a trader who follows crossovers "
                              "blindly. Most would be small losses, plus fees each time. This is called a whipsaw."),
                     dict(upto=36, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Flat, tangled averages are a warning in themselves. Many traders treat them as a reason "
                              "to stay out, which is a good item for your no-trade checklist."),
                 ]),
            dict(id="stack", chapter="The 20/50/200 stack", kind="cards", heading="The 20/50/200 stack", segs=[
                dict(say="Now the second popular combination: the twenty, fifty and two hundred EMA.", show=None),
                dict(say="The twenty shows the short-term trend, the fifty the medium-term trend, and the two "
                         "hundred the long-term trend.", show="20 short, 50 medium, 200 long term"),
                dict(say="In a strong uptrend, they often line up in order: price above the twenty, the twenty above "
                         "the fifty, and the fifty above the two hundred. Traders call this a bullish stack.",
                     show="Price > 20 > 50 > 200 = bullish stack"),
                dict(say="In a strong downtrend, the order flips: price below the twenty, below the fifty, below "
                         "the two hundred.", show="Price < 20 < 50 < 200 = bearish stack"),
                dict(say="When the three are tangled and crossing each other, there's no clear trend. That's "
                         "usually chop.", show="Tangled lines = no clear trend"),
                dict(say="The two hundred is very widely watched, especially on the daily chart, by both traders "
                         "and investors.", show="The 200 on the daily chart: widely watched"),
            ]),
            dict(id="filter", chapter="A trend filter", kind="compare", heading="The 200 EMA as a trend filter",
                 cols=["", "What it suggests", "What many traders do"],
                 rows=[["Price above a rising 200", "Long-term uptrend", "Look mainly for longs"],
                       ["Price below a falling 200", "Long-term downtrend", "Look mainly for shorts, or wait"],
                       ["Price around a flat 200", "No clear long-term trend", "Trade less, or not at all"]],
                 segs=[
                     dict(rows=0, say="One of the most common uses of the two hundred EMA isn't a signal at all. It's "
                                      "a filter: a rule that decides which trades you're even allowed to look for."),
                     dict(rows=1, say="If price is above a rising two hundred, the long-term trend looks up. Many "
                                      "traders then look mainly for long trades."),
                     dict(rows=2, say="If price is below a falling two hundred, the long-term trend looks down. They "
                                      "look mainly for shorts, or simply wait."),
                     dict(rows=3, say="And if price keeps crossing a flat two hundred, there's no clear long-term "
                                      "trend. That's often a time to trade less."),
                     dict(rows=3, say="A filter doesn't tell you when to enter. It removes some of the trades that "
                                      "fight the bigger trend. You still need a setup, a stop and a size."),
                 ]),
            dict(id="pullback", chapter="Pullback to the EMA", kind="pattern", fixed=True,
                 heading="Pullback to the EMA",
                 path=[[0, 0.25], [6, 0.42], [8, 0.38], [14, 0.62], [18, 0.445], [19, 0.5], [24, 0.72], [26, 0.68],
                       [30, 0.82], [33, 0.8]], noise=0.02,
                 marks=[
                        {"kind": "seg", "x0": 1, "y0": 0.226, "x1": 4, "y1": 0.254, "color": "accent", "phase": 1},
                        {"kind": "seg", "x0": 4, "y0": 0.254, "x1": 7, "y1": 0.293, "color": "accent", "phase": 1},
                        {"kind": "seg", "x0": 7, "y0": 0.293, "x1": 10, "y1": 0.327, "color": "accent", "phase": 1},
                        {"kind": "seg", "x0": 10, "y0": 0.327, "x1": 13, "y1": 0.383, "color": "accent", "phase": 1},
                        {"kind": "seg", "x0": 13, "y0": 0.383, "x1": 16, "y1": 0.432, "color": "accent", "phase": 1},
                        {"kind": "seg", "x0": 16, "y0": 0.432, "x1": 19, "y1": 0.444, "color": "accent", "phase": 2},
                        {"kind": "seg", "x0": 19, "y0": 0.444, "x1": 22, "y1": 0.482, "color": "accent", "phase": 4},
                        {"kind": "seg", "x0": 22, "y0": 0.482, "x1": 25, "y1": 0.539, "color": "accent", "phase": 4},
                        {"kind": "seg", "x0": 25, "y0": 0.539, "x1": 28, "y1": 0.585, "color": "accent", "phase": 4},
                        {"kind": "seg", "x0": 28, "y0": 0.585, "x1": 31, "y1": 0.643, "color": "accent", "phase": 4},
                        {"kind": "seg", "x0": 31, "y0": 0.643, "x1": 33, "y1": 0.672, "color": "accent", "phase": 4},
                        {"kind": "text", "x": 11, "y": 0.28, "text": "EMA 20", "color": "accent", "phase": 1},
                        {"kind": "point", "at": 18, "where": "low", "label": "PULLBACK", "phase": 2},
                        {"kind": "hline", "y": 0.53, "label": "ENTRY", "color": "entry", "x0": 19.5, "phase": 3},
                        {"kind": "hline", "y": 0.41, "label": "STOP", "color": "stop", "dashed": True, "x0": 19.5, "phase": 3}],
                 segs=[
                     dict(upto=17, phase=1, label="ILLUSTRATIVE SKETCH",
                          say="Here's an illustrative uptrend, with a sketch of a twenty EMA underneath. Price makes "
                              "higher highs and higher lows."),
                     dict(upto=19, phase=2, label="ILLUSTRATIVE SKETCH",
                          say="Then price pulls back, down to the area of the twenty EMA. In a trend, some traders "
                              "watch for the pullback to stop near the line."),
                     dict(upto=21, phase=3, label="ILLUSTRATIVE SKETCH",
                          say="A careful trader waits for a candle to turn back up, enters above it, and puts the stop "
                              "below the pullback low. Not right on the line, where normal noise could hit it."),
                     dict(upto=34, phase=4, label="ILLUSTRATIVE SKETCH",
                          say="This time, the trend continued. But often, price slices through the EMA and keeps "
                              "falling. The stop is what keeps that outcome small."),
                 ]),
            dict(id="risk", chapter="The pullback trade in $", kind="risk", fixed=True,
                 rows=["Example account: $5,000", "Rule: risk 1% = $50", "Entry: $100.00", "Stop below the low: $99.00",
                       "Risk: $1.00 a share → 50 shares", "Target 2R: $102.00", "Win: +$100, loss: −$50 (before fees)"],
                 segs=[
                     dict(stage=0, rows=2, say="Let's put example numbers on that pullback trade. Your example account is "
                                               "five thousand dollars, and you risk one percent, which is fifty dollars."),
                     dict(stage=1, rows=3, say="You enter at one hundred dollars, after the bounce."),
                     dict(stage=2, rows=5, say="The stop goes below the pullback low, at ninety nine. That's one dollar a "
                                               "share, so fifty dollars divided by one dollar is fifty shares."),
                     dict(stage=4, rows=6, say="A target at two R is one hundred and two dollars, twice the distance to "
                                               "the stop."),
                     dict(stage=4, rows=7, say="If it works, you make one hundred dollars before fees. If it fails, you "
                                               "lose about fifty, plus fees and any slippage. The EMA helped you find the "
                                               "idea. Your risk rule decided the size."),
                 ]),
            dict(id="golden", chapter="Golden and death crosses", kind="cards", heading="Golden and death crosses",
                 segs=[
                     dict(say="You'll also hear two dramatic names in the news.", show=None),
                     dict(say="A golden cross is when the fifty period average crosses above the two hundred. A death "
                              "cross is when it crosses below. Some people use SMAs for this, some EMAs.",
                          show="GOLDEN: 50 above 200. DEATH: 50 below 200."),
                     dict(say="They sound important, and they get headlines. But they're built from two slow "
                              "averages, so they usually happen long after a move has started.",
                          show="Two slow lines = a very late signal"),
                     dict(say="Sometimes the trend continues for a long time afterwards. Sometimes the market turns "
                              "around soon after the cross.", show="Sometimes it continues, sometimes not"),
                     dict(say="So treat them as a slow summary of the trend, not as a buy or sell button.",
                          show="A slow summary, not a button"),
                 ]),
            dict(id="lag", chapter="Lag in numbers", kind="compare", fixed=True, heading="How far each EMA moves",
                 cols=["", "Smoothing factor k", "Move per candle"],
                 rows=[["EMA 9", "2 ÷ 10 = 0.2", "20%"], ["EMA 21", "2 ÷ 22 ≈ 0.091", "About 9%"],
                       ["EMA 50", "2 ÷ 51 ≈ 0.039", "About 4%"], ["EMA 200", "2 ÷ 201 ≈ 0.010", "About 1%"]],
                 segs=[
                     dict(rows=0, say="Here's lag in numbers, using the smoothing factor from the last lesson: two "
                                      "divided by the period plus one."),
                     dict(rows=1, say="The nine EMA moves twenty percent of the way towards each new close."),
                     dict(rows=2, say="The twenty one EMA moves about nine percent."),
                     dict(rows=3, say="The fifty EMA moves about four percent."),
                     dict(rows=4, say="And the two hundred EMA moves only about one percent of the way, each candle."),
                     dict(rows=4, say="That's why the two hundred is so steady, and so slow. It can take a very long "
                                      "time to react to a real change in trend."),
                 ]),
            dict(id="fail", chapter="When EMA setups fail", kind="cards", heading="When EMA setups fail", segs=[
                dict(say="Let's be completely honest about where these setups go wrong.", show=None),
                dict(say="Chop. Sideways markets produce whipsaw after whipsaw, and fees add up on every one.",
                     show="Chop: whipsaw after whipsaw"),
                dict(say="Lag. Crossovers arrive after the move has started, so part of the move is already gone, "
                         "and the stop is often further away.", show="Lag: late entries, wider stops"),
                dict(say="Sudden reversals. News can turn a market faster than any average can react.",
                     show="News moves faster than any average"),
                dict(say="Too many lines. Adding more averages doesn't add certainty. It adds conflicting signals.",
                     show="More lines = more conflicting signals"),
                dict(say="No EMA setup is a guaranteed signal. Results depend on the market, the timeframe, your "
                         "rules and your costs.", show="No EMA setup is guaranteed"),
            ]),
            dict(id="test", chapter="Test before you trust", kind="flow", heading="Test before you trust",
                 nodes=[("One rule", "Write it down"), ("Replay", "Many examples"), ("Record", "Wins, losses, fees"),
                        ("Compare", "With and without"), ("Demo", "Then small live")],
                 segs=[
                     dict(upto=0, say="Before you trust any EMA setup, test it. First, write one exact rule. For "
                                      "example: longs only above a rising two hundred EMA, on a pullback to the twenty."),
                     dict(upto=1, say="Second, use bar replay to find many examples, in trends and in chop, not just "
                                      "the pretty ones."),
                     dict(upto=2, say="Third, record every result in R, including the losers and the fees."),
                     dict(upto=3, say="Fourth, compare. Did the filter actually remove bad trades, or did it just make "
                                      "you trade less?"),
                     dict(upto=4, say="And only then, try it on a demo account, and later with small real size."),
                     dict(upto=4, note="If you haven't tested it, you don't know if it works.",
                          say="A setup that looks great on a few hand-picked charts can look very different over a "
                              "hundred honest examples."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="The 9 EMA crosses above the 21 EMA. What does it tell you?",
                          options=["Price will rise", "Short-term momentum turned up", "The trend is over"],
                          answer=1, tag="CROSSOVER"),
                     dict(text="Where do EMA crossovers usually give the most false signals?",
                          options=["Strong trends", "Sideways, choppy markets", "On weekends"], answer=1,
                          tag="WHIPSAWS"),
                     dict(text="Price is above a rising 200 EMA. As a filter, many traders...",
                          options=["Look mainly for longs", "Look mainly for shorts", "Sell everything"], answer=0,
                          tag="TREND FILTER"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. The nine EMA crosses above the twenty one EMA. What does it tell "
                             "you? A, price will rise. B, short-term momentum has turned up. Or C, the trend is over.",
                          "The answer is B, short-term momentum has turned up.",
                          "A crossover describes what has already happened. It doesn't tell you what price will do "
                          "next.") +
                       _q(1, "Question two. Where do EMA crossovers usually give the most false signals? A, in strong "
                             "trends. B, in sideways, choppy markets. Or C, on weekends.",
                          "The answer is B, in sideways, choppy markets.",
                          "In chop, the averages flatten and tangle, and cross back and forth. Those are called "
                          "whipsaws.") +
                       _q(2, "Question three. Price is above a rising two hundred EMA. Used as a filter, many traders "
                             "do what? A, look mainly for longs. B, look mainly for shorts. Or C, sell everything.",
                          "The answer is A, look mainly for longs.",
                          "A rising two hundred with price above it suggests a long-term uptrend, so many traders "
                          "avoid fighting it. It's a filter, not an entry signal.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="The nine and twenty one are a fast pair for short-term momentum. A crossover confirms a "
                         "move after it starts.", show="9/21: short-term momentum, late confirmation"),
                dict(say="In choppy markets, crossovers whipsaw. Flat, tangled lines are a warning.",
                     show="Chop = whipsaws. Tangled lines = warning."),
                dict(say="The twenty, fifty and two hundred stack describes short, medium and long-term trend. The "
                         "two hundred is often used as a filter.", show="20/50/200: a trend picture and a filter"),
                dict(say="On pullbacks to an EMA, the stop goes below the swing, and size comes from your risk rule.",
                     show="Pullbacks: stop beyond the swing, size by risk"),
                dict(say="No EMA setup is guaranteed. Test your exact rule before you trust it.",
                     show="Test before you trust"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Start Here lesson, we'll learn VWAP and anchored VWAP: averages that include "
                         "volume.", show="Next: VWAP and Anchored VWAP"),
                dict(say="Every beginner lesson is in the Start Here playlist, in order.",
                     show="All lessons: the Start Here playlist"),
                dict(say="Thanks for watching, and see you in lesson twenty nine.", show="See you in lesson 29"),
            ]),
        ]),
}
