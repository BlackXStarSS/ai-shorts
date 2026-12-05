"""lessons_part_a14.py - A-76, A-77, A-78, A-79, A-80, A-81 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

PRO_LAB = "Pro Lab: Backtesting & Algo"

LESSONS = {
    # ------------------------------------------------------------------ A-76  (topics 478, 479)
    "a76_risk_limits_kill_switch": dict(
        code="A-76", track="A", topics=[478, 479], playlist=PRO_LAB,
        title="Risk Limits and the Emergency Kill Switch",
        titles=["Hard Risk Limits and a Kill Switch for Your Trading Bot (Algo Safety Explained)",
                "Max Position, Max Daily Loss, Max Orders per Minute: Algo Risk Limits for Beginners",
                "How a Kill Switch Protects an Automated Trading System (Pro Lab 16)"],
        thumb=("RISK LIMITS", "& THE KILL", "SWITCH"), thumb_tag="PRO LAB 16",
        thumb_setup="fakeout", panel_tag="PRO LAB\nlesson 16",
        level="Pro Lab: Backtesting & Algo - lesson 16", seo_setup=None,
        extra_tags=["algo trading risk limits", "trading bot kill switch", "max daily loss limit",
                    "max position size", "order rate limit", "automated trading safety",
                    "pre-trade risk controls", "algorithmic trading for beginners"],
        hashtags=["#algotrading", "#riskmanagement", "#tradingbot", "#backtesting"],
        summary=("Lesson 16 of the Pro Lab: Backtesting & Algo playlist. Learn the hard limits every automated "
                 "trading system needs - max order size, max position, max daily loss and max orders per "
                 "minute - and how an emergency kill switch cancels orders, flattens positions and locks the "
                 "system. Worked example numbers show how limits shrink the damage from a runaway bug. "
                 "Education only, not financial advice."),
        objectives=["Why automated systems need hard limits",
                    "Max order size, max position, max daily loss, max order rate",
                    "A worked runaway-bug example with example numbers",
                    "What a kill switch does, step by step",
                    "Layers of protection: you, your broker, the exchange",
                    "Testing the kill switch, mistakes, and a quiz"],
        facts_checked="2026-12-05",
        sources=[("FIA - Best Practices for Automated Trading Risk Controls (2024)",
                  "https://fia.org/sites/default/files/2024-07/FIA_WP_AUTOMATED%20TRADING%20RISK%20CONTROLS_FINAL_0.pdf"),
                 ("SEC - Knight Capital market access rule case (2013)",
                  "https://www.sec.gov/News/PressRelease/Detail/PressRelease/1370539879795"),
                 ("FINRA - Market Access Rule", "https://www.finra.org/rules-guidance/key-topics/market-access"),
                 ("CME Group - Micro E-mini S&P 500 contract specs",
                  "https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500.contractSpecs.html")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.006, fixed=True,
                 heading="An example day for a trading bot",
                 path=[[0, 0.62], [4, 0.66], [7, 0.55], [10, 0.58], [13, 0.48], [16, 0.51], [19, 0.40],
                       [20, 0.36], [21, 0.36], [30, 0.36]],
                 marks=[dict(kind="hline", y=0.62, label="START: $0", color="muted", dashed=True, phase=1),
                        dict(kind="hline", y=0.36, label="MAX DAILY LOSS -$200", color="stop", phase=1),
                        dict(kind="point", at=20, where="low", label="kill switch", circle=True, color="stop",
                             phase=2),
                        dict(kind="text", x=25.5, y=0.47, text="flat + locked", color="accent", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=1, phase=1, say="Imagine your trading program is running on its own while you're at "
                                               "work. This is an illustrative example of its profit and loss for "
                                               "one day, with example numbers."),
                     dict(upto=20, phase=1, say="It loses a little, then a little more. Maybe the market is unusual "
                                                "today. Maybe there's a bug. You can't see the screen."),
                     dict(upto=21, phase=2, say="Then it touches its written maximum daily loss of two hundred "
                                                "dollars, and a kill switch fires automatically."),
                     dict(upto=30, phase=3, say="Orders are cancelled, the position is closed, and the system is "
                                                "locked until a human checks it. The line stays flat."),
                     dict(upto=30, phase=3, say="In this lesson you'll learn the hard limits every automated system "
                                                "needs, and how to build and test an emergency kill switch, before "
                                                "you ever need one."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why software that trades by itself needs limits it can never break.",
                     show="Why automated systems need hard limits"),
                dict(say="Then the four core limits: order size, position size, daily loss, and how many orders "
                         "per minute.", show="Order size, position, daily loss, order rate"),
                dict(say="Next, a worked example of a runaway bug, with and without limits, in example numbers.",
                     show="A runaway bug, with example numbers"),
                dict(say="Then the kill switch: what it does, what triggers it, and the layers of protection "
                         "around it.", show="The kill switch and its triggers"),
                dict(say="Finally, how a kill switch can fail, how to test it with a fire drill, common mistakes, "
                         "and a quiz.", show="Limits of the switch, fire drills, a quiz"),
            ]),
            dict(id="why", chapter="Why hard limits", kind="cards", fixed=True, heading="Why hard limits", segs=[
                dict(say="Why does an automated system need hard limits? Because software does exactly what it's "
                         "told, even when what it's told is wrong.", show=None),
                dict(say="A small bug, a bad data feed, or a lost connection can make a program send orders over "
                         "and over, much faster than any human could.", show="Bugs repeat mistakes at machine speed"),
                dict(say="This is not a made-up risk. In a case documented by the SEC, a professional firm's order "
                         "router sent more than four million orders in about forty-five minutes.",
                     show="A real case: 4 million+ orders in ~45 minutes"),
                dict(say="It was only trying to fill two hundred and twelve customer orders. The firm lost more than "
                         "four hundred and sixty million dollars, according to the SEC.",
                     show="Trying to fill 212 orders. Loss: $460M+"),
                dict(say="The SEC found the firm's controls were not good enough to stop orders that broke its "
                         "limits. Big firms with whole teams can get this wrong too.",
                     show="The controls failed to stop it"),
                dict(say="A hard limit is a rule inside the code that cannot be overridden while the system runs. "
                         "It's checked before every single order goes out.",
                     show="HARD LIMIT: checked before every order"),
            ]),
            dict(id="limits", chapter="The four core limits", kind="compare", heading="The four core limits",
                 cols=["Limit", "What it stops", "Checked when"],
                 rows=[["Max order size", "One giant 'fat-finger' order", "Before each order"],
                       ["Max position", "Building up far too much", "Before each order"],
                       ["Max daily loss", "A bad day becoming a disaster", "All day, every tick"],
                       ["Max orders per minute", "A loop firing orders nonstop", "Rolling 60 seconds"]],
                 segs=[
                     dict(rows=0, say="Industry risk guides describe several pre-trade controls. Here are four core "
                                      "limits you can build into your own system."),
                     dict(rows=1, say="Max order size. No single order can be bigger than this. It stops the classic "
                                      "fat-finger mistake, like typing an extra zero."),
                     dict(rows=2, say="Max position. The total you hold can't go above this, counting open orders "
                                      "that could still fill. It stops the system piling up a huge position."),
                     dict(rows=3, say="Max daily loss. When today's loss reaches this number, trading stops. It's "
                                      "checked all day, not just when a trade closes."),
                     dict(rows=4, say="And max orders per minute, sometimes called a throttle. It stops a broken "
                                      "loop from flooding the market with orders."),
                     dict(rows=4, say="Every order must pass all four checks. If any check fails, the order is "
                                      "rejected, and the event is written to your log."),
                 ]),
            dict(id="card", chapter="Example limits card", kind="compare", fixed=True,
                 heading="Example limits (example numbers)", cols=["", "Example setting"],
                 rows=[["Account", "$10,000"], ["Max order size", "1 contract"],
                       ["Max position", "2 contracts"], ["Max daily loss", "$200 = 2% of the account"],
                       ["Max orders per minute", "10"], ["Max trades per day", "8"]],
                 segs=[
                     dict(rows=0, say="Here's an example limits card for a small system. These are example numbers "
                                      "for teaching, not advice."),
                     dict(rows=1, say="The account is ten thousand dollars."),
                     dict(rows=2, say="Max order size: one contract. The strategy only ever needs one at a time."),
                     dict(rows=3, say="Max position: two contracts. Even if something goes wrong, it can never hold "
                                      "more than two."),
                     dict(rows=4, say="Max daily loss: two hundred dollars, which is two percent of the account."),
                     dict(rows=5, say="Max orders per minute: ten. A normal strategy might send two or three. Ten in "
                                      "one minute means something is wrong."),
                     dict(rows=6, say="And max trades per day: eight. Set every limit a little above normal use, "
                                      "so it only fires when something is truly wrong."),
                 ]),
            dict(id="runaway", chapter="A runaway bug example", kind="compare", fixed=True,
                 heading="A runaway bug: 10 points against you", cols=["", "No limits", "With limits"],
                 rows=[["Orders in 1 minute", "30 (one every 2 seconds)", "Stopped at the 11th"],
                       ["Contracts held", "30", "2 (the max position)"],
                       ["Value per point", "$5 per contract", "$5 per contract"],
                       ["Loss on a 10-point move", "30 x 10 x $5 = $1,500", "2 x 10 x $5 = $100"],
                       ["Share of a $10,000 account", "15%", "1%"]],
                 segs=[
                     dict(rows=0, say="Now a worked example. A bug makes the system buy one contract every two "
                                      "seconds. We'll use a micro index future worth five dollars per point, as an "
                                      "example."),
                     dict(rows=1, say="With no limits, that's thirty orders in one minute. With the throttle, the "
                                      "eleventh order inside a minute is blocked, and the kill switch fires."),
                     dict(rows=2, say="With no limits, it now holds thirty contracts. With limits, the max position "
                                      "rule had already stopped it at two."),
                     dict(rows=3, say="Each contract is worth five dollars per point, in this example. Check the "
                                      "exchange's contract page for current specs."),
                     dict(rows=4, say="Now price moves ten points against the position. Thirty times ten times five is "
                                      "one thousand five hundred dollars. Two times ten times five is one hundred."),
                     dict(rows=5, say="That's fifteen percent of the account, versus one percent. Same bug, same "
                                      "minute. The limits didn't fix the bug. They kept it small."),
                 ]),
            dict(id="openpl", chapter="Count the open loss too", kind="cards", fixed=True,
                 heading="Count the open loss too", segs=[
                     dict(say="One detail matters a lot with the daily loss limit: what counts as today's loss?",
                          show=None),
                     dict(say="Count closed trades and open trades together. A position that's losing right now is "
                              "a real risk, even if it hasn't closed yet.", show="Today = closed + open profit and loss"),
                     dict(say="Example numbers. Closed trades today: minus one hundred and fifty dollars. The open "
                              "position: minus sixty dollars.", show="Closed -$150, open -$60"),
                     dict(say="Together, that's minus two hundred and ten dollars. That's past the two hundred dollar "
                              "limit, so the kill switch fires now.", show="Total -$210: limit hit, switch fires"),
                     dict(say="If the system only counted closed trades, it would think it was at minus one hundred "
                              "and fifty, and keep trading.", show="Closed only? It would keep trading"),
                     dict(say="Also include costs: commissions and fees. Your limit protects real money, so measure "
                              "real money.", show="Include commissions and fees"),
                 ]),
            dict(id="switch", chapter="What a kill switch is", kind="cards", heading="What a kill switch is", segs=[
                dict(say="Now the kill switch itself.", show=None),
                dict(say="A kill switch is an emergency control that stops all trading for a system at once. It "
                         "cancels working orders and blocks any new ones.", show="Stops ALL trading at once"),
                dict(say="For a small trader, it usually also closes open positions, so you're flat. Flat means you "
                         "hold nothing, so price moves can't hurt you.", show="Usually also closes positions: flat"),
                dict(say="It can fire automatically, when a limit is hit, or manually, when you press it yourself.",
                     show="Automatic, or a manual button"),
                dict(say="Industry guidance describes it as a last line of defence. Your normal limits should catch "
                         "most problems first.", show="The last line of defence"),
                dict(say="And once it fires, it stays off. The system must not switch itself back on. A human checks "
                         "what happened first.", show="Stays off until a human checks"),
            ]),
            dict(id="flow", chapter="The kill switch sequence", kind="flow", heading="What happens when it fires",
                 nodes=[("Trigger", "A limit is hit"), ("Cancel", "All working orders"),
                        ("Flatten", "Close positions"), ("Lock", "No new orders"), ("Alert", "Tell you, log it")],
                 segs=[
                     dict(upto=0, say="Here's the sequence, step by step. It starts with a trigger: a limit is hit, "
                                      "or you press the button."),
                     dict(upto=1, say="Step one: cancel every working order, so nothing new can fill while you're "
                                      "closing out."),
                     dict(upto=2, say="Step two: flatten. Close every open position, usually with market orders, so "
                                      "it happens fast."),
                     dict(upto=3, say="Step three: lock. Set a flag that blocks every new order, and that survives "
                                      "a restart of the program."),
                     dict(upto=4, say="Step four: alert. Send yourself a message, and write everything to the log: "
                                      "the time, the trigger, the orders and the positions."),
                     dict(upto=4, note="Then check with the broker that you really are flat.",
                          say="Finally, check your broker's own platform to confirm you really are flat, with no "
                              "orders left. Don't just trust your program's word for it."),
                 ]),
            dict(id="triggers", chapter="What should trigger it", kind="compare", heading="Example kill switch triggers",
                 cols=["Trigger", "Example threshold", "Why"],
                 rows=[["Daily loss", "Down $200 today", "Cap the bad day"],
                       ["Order rate", "11+ orders in a minute", "A loop is running wild"],
                       ["Position mismatch", "System and broker disagree", "You don't know what you hold"],
                       ["Stale data", "No new price for 30 seconds", "Trading blind"],
                       ["Connection lost", "No broker reply for 30 seconds", "Orders may not be managed"],
                       ["Manual", "You press the button", "Anything feels wrong"]],
                 segs=[
                     dict(rows=0, say="What should trigger the switch? Here are example triggers. The thresholds are "
                                      "example numbers."),
                     dict(rows=1, say="The daily loss limit. Down two hundred dollars today, and it fires."),
                     dict(rows=2, say="The order rate. Eleven or more orders inside a minute means a loop may be "
                                      "running wild."),
                     dict(rows=3, say="A position mismatch. Your program thinks you hold one contract, but the broker "
                                      "says three. When you don't know what you hold, stop."),
                     dict(rows=4, say="Stale data. If no new price has arrived for thirty seconds, the system is "
                                      "trading blind."),
                     dict(rows=5, say="A lost connection. If the broker hasn't replied for thirty seconds, your orders "
                                      "may not be managed properly."),
                     dict(rows=6, say="And manual. If anything feels wrong, you press the button. You never need a "
                                      "reason to make yourself safe."),
                 ]),
            dict(id="layers", chapter="Layers of protection", kind="compare", heading="Layers of protection",
                 cols=["Layer", "Examples", "Your job"],
                 rows=[["Your system", "Your limits and kill switch", "Build it, test it"],
                       ["Your broker", "Order size and loss settings", "Learn what's offered"],
                       ["The exchange", "Price bands, market pauses", "Know they exist"]],
                 segs=[
                     dict(rows=0, say="Your kill switch isn't the only safety net. Protection usually comes in "
                                      "layers."),
                     dict(rows=1, say="Layer one is your own system: your limits and your kill switch. This is the "
                                      "layer you control completely."),
                     dict(rows=2, say="Layer two is your broker. In the US, brokers that give you market access "
                                      "must run their own risk controls, and many let you set limits on your account."),
                     dict(rows=3, say="Layer three is the exchange, with tools like price bands and short market "
                                      "pauses when price moves too far, too fast."),
                     dict(rows=3, say="Features differ a lot between brokers and exchanges, and they change. Check "
                                      "your broker and the exchange for current details. And never rely on their "
                                      "layers instead of your own."),
                 ]),
            dict(id="fail", chapter="When the switch fails", kind="cards", heading="When the switch fails", segs=[
                dict(say="Now the honest part. A kill switch is not magic, and it can fail.", show=None),
                dict(say="The final loss can be bigger than the limit. The switch closes at market, and in a fast "
                         "market you may fill worse than the price you saw.", show="The loss can go past the limit"),
                dict(say="If your internet or the broker connection is down, your program can't send the cancel or "
                         "close orders at all.", show="No connection = it can't act"),
                dict(say="If the kill switch lives inside the same buggy code, the bug can break the switch too. "
                         "Keep it simple and separate.", show="Keep it separate from the strategy"),
                dict(say="So always have a manual backup: know how to cancel and close everything in the broker's "
                         "own app, and keep the broker's trade desk phone number written down.",
                     show="Backup: broker's app and phone number"),
                dict(say="A limit is a trigger, not a promise. It makes losses smaller and rarer. It can't make them "
                         "impossible.", show="A trigger, not a promise"),
            ]),
            dict(id="drill", chapter="Fire drill: test it", kind="flow", heading="A kill switch fire drill",
                 nodes=[("Demo", "Use a demo account"), ("Open", "Small test position"),
                        ("Fire", "Press the switch"), ("Check", "Broker shows flat"), ("Record", "Time it, log it")],
                 segs=[
                     dict(upto=0, say="A switch you've never tested is a switch you can't trust. So run a fire drill, "
                                      "on a demo account first."),
                     dict(upto=1, say="Open a small test position, and leave a couple of working orders in place."),
                     dict(upto=2, say="Press the kill switch. Then test the automatic triggers too, for example by "
                                      "setting a tiny daily loss limit on demo."),
                     dict(upto=3, say="Check the broker's own platform. Are all the orders gone? Is the position "
                                      "closed? Did the lock survive a restart?"),
                     dict(upto=4, say="Record how long it took and what went wrong. Repeat the drill after every code "
                                      "change, and on a regular schedule, like once a month."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes with limits and kill switches.", show=None),
                dict(say="One: no limits at all, because the backtest looked safe. Backtests don't have bugs in the "
                         "live connection.", show="1. No limits, 'the backtest was fine'"),
                dict(say="Two: counting only closed trades in the daily loss, and ignoring the open loss.",
                     show="2. Ignoring open losses"),
                dict(say="Three: letting the system restart itself after the switch fires.",
                     show="3. Automatic restart after a kill"),
                dict(say="Four: raising a limit in the middle of a bad day. A limit that moves isn't a limit.",
                     show="4. Raising limits mid-session"),
                dict(say="Five: never testing the switch, and finding out it's broken on the worst day.",
                     show="5. Never running a fire drill"),
                dict(say="And six: no manual backup plan for when your own computer or connection fails.",
                     show="6. No manual backup plan"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Closed today: -$150. Open trade: -$60. Daily limit: $200. What happens?",
                          options=["Keep trading", "The kill switch fires", "Raise the limit"], answer=1,
                          tag="DAILY LOSS"),
                     dict(text="A bug holds 2 contracts, $5 per point, and price moves 10 points against it. Loss?",
                          options=["$50", "$100", "$1,000"], answer=1, tag="EXAMPLE MATHS"),
                     dict(text="The kill switch fired an hour ago. What should the system do next?",
                          options=["Restart itself", "Stay locked until you check", "Trade double to recover"],
                          answer=1, tag="AFTER A KILL"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Closed trades today are minus one hundred and fifty dollars. The "
                             "open trade is minus sixty. The daily limit is two hundred dollars. What happens? A, keep "
                             "trading. B, the kill switch fires. Or C, raise the limit.",
                          "The answer is B, the kill switch fires.",
                          "Closed plus open is minus two hundred and ten dollars, which is past the limit. Open losses "
                          "are real risk, so they count.") +
                       _q(1, "Question two. A bug holds two contracts worth five dollars per point, and price moves ten "
                             "points against it. What's the loss? A, fifty dollars. B, one hundred dollars. Or C, one "
                             "thousand dollars.",
                          "The answer is B, one hundred dollars.",
                          "Two contracts, times ten points, times five dollars is one hundred dollars. Without the "
                          "position limit, the same bug could have held far more.") +
                       _q(2, "Question three. The kill switch fired an hour ago. What should the system do next? A, "
                             "restart itself. B, stay locked until you check it. Or C, trade double size to recover.",
                          "The answer is B, stay locked until you check it.",
                          "The switch fired for a reason. A human finds and fixes the cause first, and tests on demo, "
                          "before anything trades again.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Automated systems repeat mistakes at machine speed, so they need hard limits that are "
                         "checked before every order.", show="Hard limits, checked before every order"),
                dict(say="The core four: max order size, max position, max daily loss, and max orders per minute.",
                     show="Order size, position, daily loss, order rate"),
                dict(say="Count open losses and costs in the daily limit, not just closed trades.",
                     show="Daily loss = closed + open + costs"),
                dict(say="A kill switch cancels, flattens, locks and alerts, and it stays off until a human checks.",
                     show="Cancel, flatten, lock, alert"),
                dict(say="It's a trigger, not a promise. Keep a manual backup, and test it with regular fire drills "
                         "on demo.", show="Manual backup and regular fire drills"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at logging, why live results differ from backtests, "
                         "and latency, explained in plain words.",
                     show="Next: Logging, Backtest-to-Live Gaps, Latency"),
                dict(say="All the backtesting and automation lessons are in the Pro Lab: Backtesting and Algo "
                         "playlist. Before then, write your own limits card.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-77  (topics 480, 481, 482)
    "a77_logging_live_gaps_latency": dict(
        code="A-77", track="A", topics=[480, 481, 482], playlist=PRO_LAB,
        title="Logging, Backtest-to-Live Gaps and Latency",
        titles=["Why Live Trading Results Differ From Your Backtest: Fills, Slippage, Latency and Logging",
                "What to Log in an Automated Trading System, and Why Live Results Drift From Backtests",
                "Latency and Slippage Explained in Plain Words (Pro Lab 17)"],
        thumb=("BACKTEST", "VS LIVE", "THE GAP"), thumb_tag="PRO LAB 17",
        thumb_setup="breakout_retest", panel_tag="PRO LAB\nlesson 17",
        level="Pro Lab: Backtesting & Algo - lesson 17", seo_setup=None,
        extra_tags=["backtest vs live trading", "slippage explained", "latency in trading", "trading bot logging",
                    "why my backtest fails live", "algo trading for beginners", "fill quality",
                    "automated trading system logs"],
        hashtags=["#algotrading", "#backtesting", "#tradingbot", "#slippage"],
        summary=("Lesson 17 of the Pro Lab: Backtesting & Algo playlist. Learn what an automated trading system "
                 "should log and why, the main reasons live results differ from a backtest - fills, slippage, "
                 "latency, data and costs - and what latency means in plain words. Worked example numbers show "
                 "how a small cost per trade can shrink or erase a backtest edge. Education only, not financial "
                 "advice."),
        objectives=["Why logging is your system's black box recorder",
                    "What to log, and what never to log",
                    "Why live results differ from the backtest",
                    "Slippage and its effect on an edge, with example numbers",
                    "Latency in plain words, and how to measure the gap",
                    "Making backtests more honest, mistakes, and a quiz"],
        facts_checked="2026-12-05",
        sources=[("SEC / Investor.gov - Executing an Order",
                  "https://www.sec.gov/fast-answers/answerstradexhtm.html"),
                 ("SEC - Investor Bulletin: Understanding Order Types",
                  "https://www.sec.gov/oiea/investor-alerts-and-bulletins/ib_ordertypes"),
                 ("OWASP - Logging Cheat Sheet", "https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html"),
                 ("FIA - Best Practices for Automated Trading Risk Controls (2024)",
                  "https://fia.org/sites/default/files/2024-07/FIA_WP_AUTOMATED%20TRADING%20RISK%20CONTROLS_FINAL_0.pdf")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", noise=0.02,
                 heading="The price you planned vs the price you got",
                 path=[[0, 0.40], [3, 0.50], [6, 0.42], [9, 0.52], [12, 0.43], [15, 0.51], [18, 0.60],
                       [19, 0.66], [24, 0.74], [28, 0.71]],
                 marks=[dict(kind="hline", y=0.60, x0=18, label="BACKTEST PRICE", color="muted", dashed=True,
                             phase=2),
                        dict(kind="hline", y=0.65, x0=19, label="LIVE FILL", color="stop", phase=3),
                        dict(kind="arrow", at=18, where="low", text="signal", dx=-2.5, dy=-0.10, color="accent",
                             phase=2)],
                 segs=[
                     dict(upto=18, phase=1, say="Your backtest looked great. Then you ran the same rules live, and "
                                                "the results were worse. Why? This is an illustrative example chart."),
                     dict(upto=19, phase=2, say="Here the rules give a buy signal on this candle. The backtest assumes "
                                                "you bought right at its close."),
                     dict(upto=20, phase=3, say="But live, by the time your order reached the market, price had already "
                                                "moved. You paid more. That small difference is called slippage."),
                     dict(upto=28, phase=3, say="Do that on every trade, and a good-looking backtest can shrink, or "
                                                "even disappear."),
                     dict(upto=28, phase=3, say="In this lesson, you'll learn what to log, why live results differ "
                                                "from backtests, and what latency really means, in plain words."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, logging: why your system needs a black box recorder, and exactly what to write in "
                         "it.", show="Logging: what to record, and why"),
                dict(say="Then the main reasons live results differ from a backtest: fills, slippage, latency, data "
                         "and costs.", show="Why live differs from the backtest"),
                dict(say="Next, a worked example of how slippage eats into an edge, with example numbers.",
                     show="Slippage vs your edge, with example numbers"),
                dict(say="Then latency in plain words, and how to measure the gap between backtest and live.",
                     show="Latency, and measuring the gap"),
                dict(say="Finally, how to make your backtests more honest, common mistakes, and a quiz.",
                     show="More honest backtests, mistakes, a quiz"),
            ]),
            dict(id="whylog", chapter="Why log everything", kind="cards", heading="Why log everything", segs=[
                dict(say="Let's start with logging. A log is a written record of everything your system sees and "
                         "does, line by line, with the time.", show=None),
                dict(say="Think of it as the black box recorder on a plane. When something goes wrong, it tells you "
                         "what happened, and in what order.", show="LOG = your system's black box"),
                dict(say="Without a log, a strange loss is a mystery. With a log, you can find the exact moment and "
                         "the exact reason.", show="No log? A loss stays a mystery"),
                dict(say="Logs also let you compare live trading with the backtest, trade by trade. That's how you "
                         "measure the gap we'll talk about today.", show="Logs measure backtest vs live"),
                dict(say="And they catch slow problems early, like fills getting worse week after week, or errors "
                         "that appear once a day.", show="Spot slow problems early"),
                dict(say="Industry guides list comparing your own records with the broker's records as a basic "
                         "safety check. You can't compare without a log.", show="Compare your records with the broker's"),
            ]),
            dict(id="what", chapter="What to log", kind="compare", heading="What to log",
                 cols=["Event", "What to record", "Why"],
                 rows=[["Signal", "Time, rule, price seen", "What the system wanted"],
                       ["Order sent", "Time, side, size, type, ID", "What it asked for"],
                       ["Broker reply", "Accepted or rejected, reason", "What the broker said"],
                       ["Fill", "Time, price, size, fees", "What really happened"],
                       ["Limit or error", "Which check, which value", "Why it stopped"],
                       ["Heartbeat", "'Still alive' every minute", "Proof it was running"]],
                 segs=[
                     dict(rows=0, say="So what should you log? Here's a simple list for each event."),
                     dict(rows=1, say="The signal: the time, which rule fired, and the price the system saw. That's "
                                      "what it wanted to do."),
                     dict(rows=2, say="The order sent: the time, buy or sell, the size, the order type, and an order "
                                      "number, often called an order ID."),
                     dict(rows=3, say="The broker's reply: accepted or rejected, and the reason. Rejections often "
                                      "point straight at a bug."),
                     dict(rows=4, say="The fill: the time, the real price, the size, and the fees. That's what really "
                                      "happened."),
                     dict(rows=5, say="Any limit or error: which check fired, and the value that broke it."),
                     dict(rows=6, say="And a heartbeat: a short 'still alive' line every minute, so you can prove the "
                                      "system was running, or see exactly when it stopped."),
                 ]),
            dict(id="onetrade", chapter="One trade in the log", kind="compare", fixed=True,
                 heading="One trade in the log (example numbers)", cols=["Time", "Event", "Detail"],
                 rows=[["+0 ms", "Signal: buy", "Last price seen $50.00"],
                       ["+120 ms", "Order sent", "Market buy, 100 shares"],
                       ["+380 ms", "Broker reply", "Accepted, order ID 1042"],
                       ["+410 ms", "Fill", "100 shares at $50.03"],
                       ["Result", "Delay 410 ms", "Slippage $0.03 x 100 = $3"]],
                 segs=[
                     dict(rows=0, say="Here's one trade, as it might look in a log. These are example numbers. Times "
                                      "are in milliseconds, thousandths of a second, after the signal."),
                     dict(rows=1, say="At zero, the signal fires: buy. The last price the system saw was fifty "
                                      "dollars."),
                     dict(rows=2, say="One hundred and twenty milliseconds later, the order goes out: a market buy "
                                      "for one hundred shares."),
                     dict(rows=3, say="At three hundred and eighty milliseconds, the broker replies: accepted, with "
                                      "order ID ten forty-two."),
                     dict(rows=4, say="At four hundred and ten milliseconds, it fills: one hundred shares at fifty "
                                      "dollars and three cents."),
                     dict(rows=5, say="So the delay was four hundred and ten milliseconds, and the slippage was three "
                                      "cents per share, or three dollars on this trade. Small, but it adds up."),
                 ]),
            dict(id="hygiene", chapter="Good logging habits", kind="cards", heading="Good logging habits", segs=[
                dict(say="A few habits make your logs much more useful, and much safer.", show=None),
                dict(say="Use one clock and one time zone for everything. Many people use UTC, the world's "
                         "reference time, so daylight saving changes can't confuse the order.",
                     show="One clock, one time zone (often UTC)"),
                dict(say="Write one line per event, and include the order ID on every line, so you can follow one "
                         "trade from signal to fill.", show="One line per event, with the order ID"),
                dict(say="Never write secrets into the log. No passwords, no API keys, no access tokens. Security "
                         "guides are clear on this.", show="NEVER log passwords or API keys"),
                dict(say="Only add to the log, never edit it, and keep a backup copy somewhere else.",
                     show="Add only, never edit. Keep a backup."),
                dict(say="And actually read it. A short look at the log after every session turns it from a pile "
                         "of text into a safety tool.", show="Read it after every session"),
            ]),
            dict(id="gap", chapter="Why live differs", kind="compare", heading="Backtest vs live",
                 cols=["Cause", "In the backtest", "Live"],
                 rows=[["Fills", "Every order fills", "Some fill late, partly, or not"],
                       ["Slippage", "Exact price", "Often a little worse"],
                       ["Latency", "No delay", "A delay at every step"],
                       ["Data", "Clean, finished bars", "Live ticks, gaps, glitches"],
                       ["Costs", "Often too low", "Every fee, every trade"],
                       ["You", "Never interfere", "Skip, override, panic"]],
                 segs=[
                     dict(rows=0, say="Now, why do live results differ from a backtest? Here are the six big causes."),
                     dict(rows=1, say="Fills. In a simple backtest, every order fills. Live, some orders fill late, "
                                      "only partly, or not at all."),
                     dict(rows=2, say="Slippage. The backtest uses an exact price. Live, you often get a slightly "
                                      "worse price, especially with market and stop orders."),
                     dict(rows=3, say="Latency. In the backtest there's no delay. Live, there's a delay at every step, "
                                      "and prices move during it."),
                     dict(rows=4, say="Data. The backtest uses clean, finished candles. Live, you get raw prices as "
                                      "they happen, with gaps and glitches."),
                     dict(rows=5, say="Costs. Backtests often use costs that are too low. Live, you pay every "
                                      "commission and fee, on every trade."),
                     dict(rows=6, say="And you. In a backtest, nobody interferes. Live, people skip trades, override "
                                      "the system, or switch it off in a panic."),
                 ]),
            dict(id="fills", chapter="Touched isn't filled", kind="cards",
                 heading="Fills: touched isn't filled", segs=[
                     dict(say="Let's look closer at fills, because they fool a lot of backtests.", show=None),
                     dict(say="A limit order waits at your price. Many simple backtests count it as filled the moment "
                              "price touches that level.", show="Backtest: price touched = filled"),
                     dict(say="Live, other orders may be waiting at the same price ahead of you, in a queue. Price can "
                              "touch your level and leave without filling you.", show="Live: you may be behind a queue"),
                     dict(say="And the trades that do fill are often the ones where price keeps going against you. "
                              "The great ones bounce away before you're filled.",
                     show="The best trades are often the ones missed"),
                     dict(say="A more honest rule for testing: only count a limit order as filled if price trades "
                              "through your level, not just touches it.", show="Honest rule: count only a trade-through"),
                 ]),
            dict(id="slip", chapter="Slippage vs your edge", kind="compare", fixed=True,
                 heading="Slippage vs your edge (100 trades)", cols=["", "Backtest", "Live, $5 a side", "Live, $10 a side"],
                 rows=[["Average per trade", "+$15", "+$15", "+$15"],
                       ["Slippage per round trip", "$0", "-$10", "-$20"],
                       ["Real average per trade", "+$15", "+$5", "-$5"],
                       ["After 100 trades", "+$1,500", "+$500", "-$500"]],
                 segs=[
                     dict(rows=0, say="Now a worked example of slippage, with example numbers. Say a backtest makes "
                                      "an average of fifteen dollars per trade, after commissions."),
                     dict(rows=1, say="That's the same starting number in all three columns."),
                     dict(rows=2, say="Live, you slip five dollars when you get in and five when you get out. That's "
                                      "ten dollars per round trip. In a worse case, it's ten a side, so twenty."),
                     dict(rows=3, say="Fifteen minus ten leaves five dollars per trade. Fifteen minus twenty is minus "
                                      "five."),
                     dict(rows=4, say="Over one hundred trades, the backtest says plus one thousand five hundred. Live, "
                                      "it's plus five hundred, or minus five hundred."),
                     dict(rows=4, say="Same rules. The only change is a few dollars per trade. Strategies with many "
                                      "small trades are the most at risk, because the costs repeat every time."),
                 ]),
            dict(id="latency", chapter="Latency in plain words", kind="cards", heading="Latency in plain words", segs=[
                dict(say="Now latency. Latency simply means delay: the time between something happening and your "
                         "system reacting to it.", show=None),
                dict(say="Think of a video call with a delay. You see a face move a moment after it really moved. "
                         "Prices on your screen are a little behind in the same way.",
                     show="Like a video call with a delay"),
                dict(say="Then your order needs time to travel to the broker and the market. Every step adds a "
                         "little more delay.", show="Every step adds a little delay"),
                dict(say="Official investor guides say it plainly: execution isn't instant, and by the time your order "
                         "arrives, the price may be slightly, or very, different.",
                     show="Execution isn't instant"),
                dict(say="Professional firms spend fortunes to shave tiny fractions of a second. A home trader can't "
                         "win that race, and doesn't need to.", show="You can't win the speed race"),
                dict(say="The fix is to choose strategies where a short delay doesn't matter much, like trades that "
                         "last minutes or hours, not seconds.", show="Choose trades where delay matters less"),
            ]),
            dict(id="chain", chapter="Where the delay comes from", kind="flow", heading="Where the delay comes from",
                 nodes=[("Price", "Data arrives"), ("Your code", "Decides"), ("Internet", "Order travels"),
                        ("Broker", "Checks, routes"), ("Market", "Fills, reports back")],
                 segs=[
                     dict(upto=0, say="Let's follow the delay step by step. First, the price has to reach you. Your "
                                      "data feed is already a little behind the market."),
                     dict(upto=1, say="Then your code decides. Slow code, or a busy computer, adds time here."),
                     dict(upto=2, say="The order travels over the internet. A weak home connection or Wi-Fi can add "
                                      "delay, or drop the message."),
                     dict(upto=3, say="The broker checks the order against its risk rules, and routes it to a market."),
                     dict(upto=4, say="Finally the market fills it, and the confirmation travels all the way back to "
                                      "you. Your log records each step, so you can see where the time went."),
                 ]),
            dict(id="latmath", chapter="What a delay costs", kind="compare", fixed=True,
                 heading="What a delay can cost (example numbers)", cols=["", "Delay 0.5 s", "Delay 2 s"],
                 rows=[["Fast market: price moving", "$0.20 per second", "$0.20 per second"],
                       ["Price drift during delay", "$0.10", "$0.40"],
                       ["Cost on 100 shares", "$10", "$40"]],
                 segs=[
                     dict(rows=0, say="How much can a delay cost? Here's an example with example numbers, in a fast "
                                      "market."),
                     dict(rows=1, say="Say price is moving twenty cents per second in your direction, and you want to "
                                      "buy."),
                     dict(rows=2, say="With half a second of delay, price drifts ten cents before you fill. With two "
                                      "seconds, forty cents."),
                     dict(rows=3, say="On one hundred shares, that's ten dollars, or forty dollars, on a single entry."),
                     dict(rows=3, say="In calm markets, the same delay may cost almost nothing. That's why live results "
                                      "are often worst on the fastest, most exciting days."),
                 ]),
            dict(id="measure", chapter="Measure the gap", kind="cards", fixed=True, heading="Measure the gap", segs=[
                dict(say="You can't fix a gap you don't measure. Here's a simple way to do it.", show=None),
                dict(say="For every live trade, write down two prices: the price the backtest would have used, and "
                         "the price you really got.", show="Two prices: backtest vs real fill"),
                dict(say="The difference is your slippage for that trade. Keep a running average, for example in "
                         "ticks, cents or dollars per trade.", show="Track average slippage per trade"),
                dict(say="Every week or two, run the backtest again on the same days you traded live, and compare "
                         "the two lists, trade by trade.", show="Re-run the backtest on your live days"),
                dict(say="Missing trades, extra trades, or different prices each point to a cause: fills, data, "
                         "latency, costs, or you.", show="Each difference points to a cause"),
                dict(say="Then put the real numbers back into the backtest. If the edge disappears with real costs, "
                         "it wasn't a real edge.", show="Real costs in. Does the edge survive?"),
            ]),
            dict(id="honest", chapter="More honest backtests", kind="cards", heading="More honest backtests", segs=[
                dict(say="Here's how to make your backtests closer to real life from the start.", show=None),
                dict(say="Add slippage on every market and stop order, and be generous. It's better to be "
                         "pleasantly surprised than painfully surprised.", show="Add slippage on every trade"),
                dict(say="Use realistic costs: commission, fees and the spread, at your broker's current rates.",
                     show="Use your real costs"),
                dict(say="Enter at the next candle's open, not the close of the signal candle. You can't act on a "
                         "candle before it has finished.", show="Enter on the NEXT candle"),
                dict(say="Count limit orders as filled only when price trades through them.",
                     show="Limit fills: trade-through only"),
                dict(say="And then forward test on a demo account, followed by a small live size, before you trust "
                         "it. Nothing works every time, and every step shows you a bit more of the truth.",
                     show="Demo, then small size, then trust"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes.", show=None),
                dict(say="One: no log at all, or a log with no times or order IDs.", show="1. No log, or no times and IDs"),
                dict(say="Two: API keys or passwords written into the log file.", show="2. Secrets in the log"),
                dict(say="Three: a backtest with zero slippage and zero costs.", show="3. Zero-cost backtests"),
                dict(say="Four: blaming bad luck for the gap, without measuring it trade by trade.",
                     show="4. Blaming luck, not measuring"),
                dict(say="Five: trying to win a speed race against professional firms.",
                     show="5. Racing the professionals on speed"),
                dict(say="And six: going straight from a backtest to full size live, with no demo or small-size "
                         "step in between.", show="6. Backtest straight to full size"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Backtest: +$15 per trade. Live slippage: $10 per round trip. Real average?",
                          options=["+$25", "+$5", "-$10"], answer=1, tag="SLIPPAGE MATHS"),
                     dict(text="Which of these should NEVER be written in your log?",
                          options=["The fill price", "Your API key", "The order ID"], answer=1, tag="LOGGING"),
                     dict(text="Price moves $0.20 a second. Your delay is 2 seconds. Drift on 100 shares?",
                          options=["$4", "$20", "$40"], answer=2, tag="LATENCY MATHS"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A backtest makes plus fifteen dollars per trade. Live slippage is "
                             "ten dollars per round trip. What's the real average? A, plus twenty-five dollars. B, plus "
                             "five dollars. Or C, minus ten dollars.",
                          "The answer is B, plus five dollars.",
                          "Slippage is a cost, so you subtract it. Fifteen minus ten is five. Two thirds of the edge "
                          "is gone.") +
                       _q(1, "Question two. Which of these should never be written in your log? A, the fill price. B, "
                             "your API key. Or C, the order ID.",
                          "The answer is B, your API key.",
                          "Logs get copied, shared and backed up. Anyone who reads a key in a log could use it. Log "
                          "the events, never the secrets.") +
                       _q(2, "Question three. Price is moving twenty cents a second, and your delay is two seconds. "
                             "What's the drift on one hundred shares? A, four dollars. B, twenty dollars. Or C, forty "
                             "dollars.",
                          "The answer is C, forty dollars.",
                          "Twenty cents times two seconds is forty cents per share. Times one hundred shares, that's "
                          "forty dollars.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A log is your system's black box. Record signals, orders, replies, fills, errors and a "
                         "heartbeat, with times and order IDs.", show="Log every step, with times and IDs"),
                dict(say="Never log secrets, use one clock, and read the log after every session.",
                     show="No secrets, one clock, read it"),
                dict(say="Live differs from the backtest because of fills, slippage, latency, data, costs, and you.",
                     show="Fills, slippage, latency, data, costs, you"),
                dict(say="A few dollars of slippage per trade can shrink or erase an edge. Latency is just delay, "
                         "and it costs most in fast markets.", show="Small costs repeat on every trade"),
                dict(say="Measure the gap trade by trade, put real costs into the backtest, and forward test before "
                         "you trust it.", show="Measure, correct, forward test"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at data integrity, the limits of machine learning, "
                         "and drift: why a model that worked can quietly stop working.",
                     show="Next: Data Integrity, ML Limits and Drift"),
                dict(say="All the backtesting and automation lessons are in the Pro Lab: Backtesting and Algo "
                         "playlist. Until then, add a slippage column to your trade log.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-78  (topics 483, 484, 485)
    "a78_data_integrity_ml_drift": dict(
        code="A-78", track="A", topics=[483, 484, 485], playlist=PRO_LAB,
        title="Data Integrity, Machine Learning Limits and Drift",
        titles=["Bad Ticks, Missing Bars and Time Zones: Clean Data Before You Backtest or Automate",
                "Why Machine Learning Often Overfits Markets, and How Model Drift Breaks Trading Bots",
                "Data Integrity, Machine Learning Limits and Model Drift (Pro Lab 18)"],
        thumb=("BAD DATA,", "ML LIMITS", "& DRIFT"), thumb_tag="PRO LAB 18",
        thumb_setup="chop_filter", panel_tag="PRO LAB\nlesson 18",
        level="Pro Lab: Backtesting & Algo - lesson 18", seo_setup=None,
        extra_tags=["bad ticks", "missing bars backtest", "time zones trading data", "machine learning trading",
                    "overfitting machine learning", "model drift", "data quality backtesting",
                    "algo trading for beginners"],
        hashtags=["#algotrading", "#machinelearning", "#backtesting", "#datascience"],
        summary=("Lesson 18 of the Pro Lab: Backtesting & Algo playlist. Learn the data problems that quietly "
                 "break backtests and bots - bad ticks, missing bars, duplicates, time zones and daylight saving, "
                 "adjustments and contract rolls - plus a simple data checklist. Then an honest look at machine "
                 "learning: why it often overfits markets, what model drift is, and how to spot it with example "
                 "numbers. Education only, not financial advice."),
        objectives=["Why bad data gives you a fake backtest",
                    "Bad ticks, missing bars, duplicates and time zones",
                    "A simple data checklist before every test",
                    "What machine learning is, and why it often overfits markets",
                    "Model drift, and how to spot it with example numbers",
                    "Honest rules for machine learning, mistakes, and a quiz"],
        facts_checked="2026-12-05",
        sources=[("NIST - Daylight Saving Time Rules",
                  "https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst"),
                 ("NIST AI RMF - How AI Risks Differ (Appendix B)",
                  "https://airc.nist.gov/airmf-resources/airmf/appendices/app-b-how-ai-risks-differ-from-traditional-software-risks/"),
                 ("Bailey, Borwein, Lopez de Prado, Zhu - Backtest overfitting (SSRN)",
                  "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2308659"),
                 ("CFTC - AI Won't Turn Trading Bots into Money Machines",
                  "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/AITradingBots.html"),
                 ("FINRA - Order Types (regular stock market hours)",
                  "https://www.finra.org/investors/investing/investment-products/stocks/order-types")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", noise=0.015,
                 heading="One wrong price in the data",
                 path=[[0, 0.48], [4, 0.54], [8, 0.50], [12, 0.57], [13, 0.56], [14, 0.14], [15, 0.57],
                       [19, 0.62], [23, 0.58], [27, 0.64]],
                 marks=[dict(kind="point", at=14, where="low", label="bad tick?", circle=True, color="stop",
                             phase=2),
                        dict(kind="hline", y=0.44, x0=9, x1=20, label="a stop here", color="muted", dashed=True,
                             phase=3)],
                 segs=[
                     dict(upto=13, phase=1, say="Before you trust any backtest, look at the data it was built on. This "
                                                "is an illustrative example chart."),
                     dict(upto=16, phase=2, say="Here, one candle suddenly prints far below everything around it, and "
                                                "the next candle is right back where it was. That's very likely a bad "
                                                "tick: a wrong price in the data."),
                     dict(upto=16, phase=3, say="In a backtest, a stop at this level would be hit, at a price that may "
                                                "never really have traded. The test is now telling you a story that "
                                                "didn't happen."),
                     dict(upto=27, phase=3, say="In this lesson you'll learn the common data problems, how to check for "
                                                "them, and then an honest look at machine learning, overfitting and "
                                                "drift."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why bad data gives you a fake backtest, even when your rules are perfect.",
                     show="Bad data = a fake backtest"),
                dict(say="Then the usual problems: bad ticks, missing bars, duplicates, time zones and adjustments.",
                     show="Bad ticks, gaps, duplicates, time zones"),
                dict(say="Next, a simple checklist you can run on any data before you test.",
                     show="A data checklist"),
                dict(say="Then machine learning: what it is, and why it so often overfits markets.",
                     show="Machine learning and overfitting"),
                dict(say="Finally, model drift, how to spot it, honest rules, common mistakes, and a quiz.",
                     show="Drift, honest rules, mistakes, a quiz"),
            ]),
            dict(id="gigo", chapter="Garbage in, garbage out", kind="cards", heading="Garbage in, garbage out", segs=[
                dict(say="Programmers have an old saying: garbage in, garbage out.", show=None),
                dict(say="A backtest is only as good as its data. If the prices are wrong, the results are wrong, "
                         "no matter how good your rules are.", show="Wrong prices = wrong results"),
                dict(say="Data integrity means the data is complete, correct, and in the right order and time. "
                         "Nothing missing, nothing extra, nothing shifted.", show="DATA INTEGRITY: complete, correct, in order"),
                dict(say="Bad data rarely announces itself. The chart looks normal at a glance, and the backtest "
                         "runs without any error message.", show="Bad data looks normal at a glance"),
                dict(say="And it hurts live trading too. A bot that reacts to one wrong price can place a real "
                         "order based on a price that never existed.", show="Live bots can act on wrong prices"),
            ]),
            dict(id="problems", chapter="Common data problems", kind="compare", heading="Common data problems",
                 cols=["Problem", "What it looks like", "What it does"],
                 rows=[["Bad tick", "One wild price, then back", "Fake stops and fake profits"],
                       ["Missing bars", "Gaps in the timeline", "Skipped trades, wrong averages"],
                       ["Duplicates", "The same bar twice", "Doubled volume, double signals"],
                       ["Time zone shift", "Bars an hour off", "Rules fire at the wrong time"],
                       ["Adjustments", "Old prices changed later", "Levels that never existed"],
                       ["Contract rolls", "Jumps between futures months", "Fake gaps in a continuous chart"]],
                 segs=[
                     dict(rows=0, say="Here are six common data problems, what they look like, and what they do."),
                     dict(rows=1, say="A bad tick: one wild price, then straight back. It creates fake stop-outs and "
                                      "fake profits."),
                     dict(rows=2, say="Missing bars: holes in the timeline. Trades get skipped, and indicators like "
                                      "moving averages are calculated on the wrong candles."),
                     dict(rows=3, say="Duplicates: the same candle stored twice. Volume doubles, and a signal can fire "
                                      "twice."),
                     dict(rows=4, say="A time zone shift: every candle is an hour off. A rule meant for the open fires "
                                      "at the wrong time."),
                     dict(rows=5, say="Adjustments. Stock data is often adjusted later for splits and dividends, so "
                                      "old prices on your chart can differ from the prices that really traded."),
                     dict(rows=6, say="And contract rolls. A continuous futures chart joins one contract month to the "
                                      "next, which can create jumps that no one could actually trade."),
                 ]),
            dict(id="ticks", chapter="Catching bad ticks", kind="cards", fixed=True, heading="Catching bad ticks",
                 segs=[
                     dict(say="How do you catch a bad tick? Compare each candle with its neighbours.", show=None),
                     dict(say="Example numbers. Say a normal one minute candle in this market has a range of about "
                              "twenty cents.", show="Normal 1-minute range: about $0.20"),
                     dict(say="Then one candle shows a range of three dollars. That's fifteen times the normal range.",
                          show="One candle: $3.00 range = 15x normal"),
                     dict(say="A simple rule: flag any candle with a range more than ten times the recent normal, "
                              "especially if price snaps straight back on the next candle.",
                          show="Flag anything over 10x normal (example)"),
                     dict(say="Flag it, don't delete it automatically. Real crashes happen too. Check it against a "
                              "second data source before you decide.", show="Flag it, then check a second source"),
                     dict(say="Live, the same check protects your bot: if a new price is wildly far from the last "
                              "one, pause and confirm before acting on it.", show="Live: pause on wild prices"),
                 ]),
            dict(id="missing", chapter="Counting missing bars", kind="cards", fixed=True,
                 heading="Counting missing bars", segs=[
                     dict(say="Missing bars are easy to find if you count.", show=None),
                     dict(say="Example. The regular US stock market session runs from nine thirty in the morning to "
                              "four in the afternoon, Eastern Time. That's six and a half hours.",
                          show="9:30 AM - 4:00 PM ET = 6.5 hours"),
                     dict(say="Six and a half hours is three hundred and ninety minutes, so a full day should have "
                              "three hundred and ninety one minute candles.", show="6.5 x 60 = 390 one-minute bars"),
                     dict(say="If your file has three hundred and seventy one for that day, nineteen candles are "
                              "missing. That day needs a closer look.", show="Only 371? Then 19 are missing"),
                     dict(say="Careful: a quiet market can have minutes with no trades at all. Know whether your data "
                              "provider skips those minutes or fills them in.", show="No trades vs missing data"),
                     dict(say="Half days and holidays have fewer bars too. Check the exchange calendar for the "
                              "current schedule.", show="Check holidays and half days"),
                 ]),
            dict(id="tz", chapter="Time zones and clocks", kind="cards", fixed=True, heading="Time zones and clocks",
                 segs=[
                     dict(say="Time zones cause more silent bugs than almost anything else.", show=None),
                     dict(say="There are at least three clocks: the exchange's time, your computer's time, and "
                              "UTC, the world's reference time, which never changes for daylight saving.",
                          show="Exchange time, your time, UTC"),
                     dict(say="In the US, daylight saving starts on the second Sunday of March and ends on the first "
                              "Sunday of November. Other countries may change on different dates, or not at all.",
                          show="US: 2nd Sunday of March to 1st Sunday of Nov"),
                     dict(say="So the 9:30 AM Eastern open is 14:30 UTC in winter, but 13:30 UTC in summer.",
                          show="9:30 AM ET = 14:30 UTC winter, 13:30 summer"),
                     dict(say="If your data is in UTC and your rule says 'trade at 14:30', it will be an hour wrong "
                              "for most of the year.", show="A fixed UTC time drifts by an hour"),
                     dict(say="The fix: store everything in one zone, write the zone in every file, and convert with "
                              "a proper time zone library, never by adding hours by hand.",
                          show="One zone, labelled, converted by a library"),
                 ]),
            dict(id="check", chapter="A data checklist", kind="flow", heading="Before every test: a data check",
                 nodes=[("Count", "Bars per day"), ("Spikes", "Flag wild bars"), ("Duplicates", "Same time twice"),
                        ("Time zone", "Labelled, correct"), ("Compare", "A second source")],
                 segs=[
                     dict(upto=0, say="Here's a short checklist to run before every backtest. Step one: count the "
                                      "bars per day, and list the days that are short."),
                     dict(upto=1, say="Step two: flag spikes, candles far bigger than their neighbours."),
                     dict(upto=2, say="Step three: look for duplicates, two candles with the same time stamp."),
                     dict(upto=3, say="Step four: check the time zone. Does the first candle of the day appear at the "
                                      "time you expect, in both summer and winter?"),
                     dict(upto=4, say="Step five: compare a few days against a second data source. If they disagree, "
                                      "find out why before you trust either one."),
                     dict(upto=4, note="Write down what you found and what you fixed.",
                          say="Write down what you found and what you changed. If you can't explain the data, you "
                              "can't trust the backtest."),
                 ]),
            dict(id="ml", chapter="What machine learning is", kind="cards", fixed=True,
                 heading="What machine learning is", segs=[
                     dict(say="Now machine learning, often shortened to ML.", show=None),
                     dict(say="Normal rules are written by you: if price closes above this level, buy. With machine "
                              "learning, a program searches past data and builds its own rules.",
                          show="ML: the program builds its own rules"),
                     dict(say="It's very good at finding patterns. That's exactly the problem in markets: it also "
                              "finds patterns that were only luck.", show="It finds patterns, even lucky ones"),
                     dict(say="Overfitting means the model has learned the noise of the past, not a real, repeating "
                              "behaviour. It looks brilliant on old data and fails on new data.",
                          show="OVERFITTING: learned the noise, not the signal"),
                     dict(say="And be very careful with anyone selling AI trading. The CFTC warns that AI can't "
                              "predict the future, and that promises of huge or guaranteed returns are red flags.",
                          show="Regulator warning: AI can't predict the future"),
                 ]),
            dict(id="whyover", chapter="Why ML overfits markets", kind="cards", heading="Why ML overfits markets",
                 segs=[
                     dict(say="Why does machine learning overfit markets so easily? There are four main reasons.",
                          show=None),
                     dict(say="One: markets are noisy. Most small price moves are close to random, so there's very "
                              "little real signal to find.", show="1. Lots of noise, little signal"),
                     dict(say="Two: there's less data than it seems. Millions of candles may hold only a few hundred "
                              "truly different market situations.", show="2. Fewer real examples than it seems"),
                     dict(say="Three: markets change. Patterns that worked in one period can fade as conditions and "
                              "other traders change.", show="3. Markets change over time"),
                     dict(say="Four: too many tries. Research on backtest overfitting shows that the more versions "
                              "you test, the more likely the best one is just lucky.",
                          show="4. More tries = more likely just luck"),
                     dict(say="If you test a thousand random rule sets on purely random data, some will still look "
                              "impressive. Luck alone can produce a great-looking backtest.",
                          show="Random data can make great backtests"),
                 ]),
            dict(id="traintest", chapter="Train vs test", kind="compare", fixed=True,
                 heading="Two models (example numbers)", cols=["", "Complex model", "Simple model"],
                 rows=[["Inputs used", "200", "3"],
                       ["Past data it learned from", "+40R", "+12R"],
                       ["Unseen test data", "-5R", "+6R"],
                       ["Verdict", "Overfit: learned noise", "Weaker, but held up"]],
                 segs=[
                     dict(rows=0, say="Here's how overfitting looks, with two made-up models and example numbers, "
                                      "measured in R."),
                     dict(rows=1, say="The complex model uses two hundred inputs. The simple one uses three."),
                     dict(rows=2, say="On the past data they learned from, the complex model makes plus forty R. The "
                                      "simple one makes plus twelve. The complex one looks far better."),
                     dict(rows=3, say="Then you test both on data they have never seen. The complex model loses five "
                                      "R. The simple model makes six."),
                     dict(rows=4, say="The complex model learned the noise. The simple one found something weaker, "
                                      "but more real. Always judge a model on unseen data, never on what it learned "
                                      "from."),
                 ]),
            dict(id="drift", chapter="What model drift is", kind="cards", heading="What model drift is", segs=[
                dict(say="Even a model that wasn't overfit can stop working later. That's called drift.", show=None),
                dict(say="Drift means the world the model sees today is different from the world it learned from. "
                         "The model hasn't changed, but the market has.", show="DRIFT: the market changed, not the model"),
                dict(say="Data drift: the inputs change. For example, the market becomes twice as jumpy as it was "
                         "in the training data.", show="Data drift: the inputs look different"),
                dict(say="Concept drift: the relationship changes. A signal that used to lead to a rise now leads to "
                         "nothing.", show="Concept drift: the old link breaks"),
                dict(say="The NIST AI risk framework notes that AI systems may need more frequent maintenance "
                         "because of data, model or concept drift. Trading models are no exception.",
                     show="NIST: AI needs maintenance because of drift"),
                dict(say="Drift applies to simple rule-based systems too. Any edge can fade. That's why you keep "
                         "measuring.", show="Any edge can fade"),
            ]),
            dict(id="spot", chapter="Spotting drift", kind="compare", fixed=True,
                 heading="Spotting drift (example numbers)", cols=["Check", "Expected", "Last 50 trades"],
                 rows=[["Average result per trade", "+0.20R", "+0.02R (1R in total)"],
                       ["Market jumpiness (range)", "About 1x", "About 2x"],
                       ["Trades per week", "About 10", "About 25"],
                       ["Example action", "Keep going", "Pause, review, demo"]],
                 segs=[
                     dict(rows=0, say="How do you spot drift? Compare recent live results with what the testing "
                                      "led you to expect. Example numbers."),
                     dict(rows=1, say="Testing suggested plus zero point two R per trade. The last fifty trades made "
                                      "one R in total, which is only plus zero point zero two R per trade."),
                     dict(rows=2, say="The market is now about twice as jumpy as in the training data. That's data "
                                      "drift."),
                     dict(rows=3, say="And the system trades about twenty-five times a week, instead of about ten. "
                                      "Something in its inputs has changed."),
                     dict(rows=4, say="An example rule: if two of these checks are far outside the expected range, "
                                      "pause the system, review it, and go back to demo. Small samples are noisy, so "
                                      "decide your thresholds in advance."),
                 ]),
            dict(id="rules", chapter="Honest rules for ML", kind="cards", heading="Honest rules for ML", segs=[
                dict(say="If you still want to explore machine learning, and it can be a great way to learn, here "
                         "are some honest rules.", show=None),
                dict(say="Start simple. A few clear inputs you understand beat hundreds you don't.",
                     show="Start simple, with inputs you understand"),
                dict(say="Lock away a final test period and touch it only once, at the very end.",
                     show="Lock away unseen test data"),
                dict(say="Count and write down every version you try. The more you try, the more doubt you should "
                         "have about the winner.", show="Write down how many versions you tried"),
                dict(say="Use walk-forward testing, then forward test on demo, before any real money.",
                     show="Walk-forward, then demo"),
                dict(say="And keep every hard limit and kill switch from the risk lessons. A model is never a "
                         "reason to remove a safety net.", show="Keep every limit and kill switch"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes.", show=None),
                dict(say="One: backtesting on data you never checked.", show="1. Never checking the data"),
                dict(say="Two: deleting every spike automatically, including real moves.",
                     show="2. Deleting real moves as 'bad ticks'"),
                dict(say="Three: mixing time zones, or forgetting daylight saving.", show="3. Mixed time zones"),
                dict(say="Four: judging a machine learning model on the data it learned from.",
                     show="4. Judging a model on its training data"),
                dict(say="Five: trying thousands of versions and trusting the best one.",
                     show="5. Thousands of tries, trusting the best"),
                dict(say="And six: never re-checking a live system for drift.", show="6. Never checking for drift"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A full 6.5-hour session of 1-minute bars should have how many bars?",
                          options=["65", "390", "650"], answer=1, tag="COUNT THE BARS"),
                     dict(text="Model A: +40R on training data, -5R on unseen data. What does that suggest?",
                          options=["A great model", "Overfitting", "Not enough inputs"], answer=1,
                          tag="TRAIN VS TEST"),
                     dict(text="Results fall far below expectations, and the market is twice as jumpy. Best step?",
                          options=["Trade bigger", "Pause, review, demo", "Add 100 inputs"], answer=1,
                          tag="DRIFT"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A full six and a half hour session of one minute candles should "
                             "have how many candles? A, sixty-five. B, three hundred and ninety. Or C, six hundred and "
                             "fifty.",
                          "The answer is B, three hundred and ninety.",
                          "Six and a half hours times sixty minutes is three hundred and ninety. Fewer than that on a "
                          "normal day means data is missing.") +
                       _q(1, "Question two. Model A makes plus forty R on its training data, but minus five R on unseen "
                             "data. What does that suggest? A, a great model. B, overfitting. Or C, not enough inputs.",
                          "The answer is B, overfitting.",
                          "Great results on the data it learned from, and losses on new data, is the classic sign that "
                          "a model learned the noise.") +
                       _q(2, "Question three. Live results fall far below expectations, and the market is twice as "
                             "jumpy as in the training data. What's the best step? A, trade bigger. B, pause, review, "
                             "and go back to demo. Or C, add one hundred more inputs.",
                          "The answer is B.",
                          "Those are signs of drift. Pausing protects your money while you find out what changed.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A backtest is only as good as its data. Garbage in, garbage out.",
                     show="Garbage in, garbage out"),
                dict(say="Check for bad ticks, missing bars, duplicates, time zone shifts, adjustments and rolls, "
                         "before every test.", show="Run the data checklist every time"),
                dict(say="Store times in one labelled zone, and remember daylight saving.",
                     show="One time zone, labelled"),
                dict(say="Machine learning finds patterns, including lucky ones. Judge it only on unseen data, and "
                         "count your tries.", show="ML: judge on unseen data only"),
                dict(say="Drift means the market changed. Measure live results against expectations, and pause when "
                         "they break your thresholds.", show="Measure drift, pause when it shows"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll cover monitoring, credential security and broker "
                         "permissions: how to watch your system, and keep your account keys safe.",
                     show="Next: Monitoring, Credentials, Permissions"),
                dict(say="All the backtesting and automation lessons are in the Pro Lab: Backtesting and Algo "
                         "playlist. Try the data checklist on one file before then.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-79  (topics 486, 487, 488)
    "a79_monitoring_credentials_permissions": dict(
        code="A-79", track="A", topics=[486, 487, 488], playlist=PRO_LAB,
        title="Monitoring, Credential Security and Broker Permissions",
        titles=["How to Monitor a Trading Bot and Keep Your API Keys Safe (Beginner Security Guide)",
                "API Key Security for Algo Traders: Secret Stores, IP Allow-Lists, 2FA, No Withdrawals",
                "Monitoring, Credential Security and Broker Permissions (Pro Lab 20)"],
        thumb=("PROTECT", "YOUR BOT", "& API KEYS"), thumb_tag="PRO LAB 20",
        thumb_setup="sweep", panel_tag="PRO LAB\nlesson 20",
        level="Pro Lab: Backtesting & Algo - lesson 20", seo_setup=None,
        extra_tags=["api key security", "trading bot monitoring", "secrets management", "two factor authentication",
                    "ip whitelist api key", "broker api permissions", "algo trading security",
                    "trading bot alerts"],
        hashtags=["#algotrading", "#cybersecurity", "#tradingbot", "#apisecurity"],
        summary=("Lesson 20 of the Pro Lab: Backtesting & Algo playlist. Learn how to monitor your own automated "
                 "trading system with heartbeats, health checks and alert levels, then how to protect the keys "
                 "that let it trade: never in code or public repositories, a secret store, least-privilege keys, "
                 "IP allow-lists, key rotation and two-factor authentication. Finally, broker permission levels, "
                 "and why a trading key must never have withdrawal rights. Education only, not financial advice."),
        objectives=["Why an automated system still needs watching",
                    "What to monitor, alert levels and a daily routine",
                    "What API keys are, and why they must never be in code",
                    "Secret stores, least privilege, IP allow-lists, rotation, 2FA",
                    "Broker permissions: read, trade, and never withdraw",
                    "What to do if a key leaks, mistakes, and a quiz"],
        facts_checked="2026-12-05",
        sources=[("OWASP - Secrets Management Cheat Sheet",
                  "https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html"),
                 ("GitHub Docs - Removing sensitive data from a repository",
                  "https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository"),
                 ("Kraken Docs - API key permissions and security",
                  "https://docs.kraken.com/exchange/guides/rest/api-keys"),
                 ("CISA - Multifactor Authentication", "https://www.cisa.gov/MFA"),
                 ("SEC - Knight Capital market access rule case (2013)",
                  "https://www.sec.gov/News/PressRelease/Detail/PressRelease/1370539879795")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.012,
                 heading="What your bot sees: a frozen price feed",
                 path=[[0, 0.45], [4, 0.55], [8, 0.48], [12, 0.60], [15, 0.56], [16, 0.56], [28, 0.56]],
                 marks=[dict(kind="text", x=21.5, y=0.68, text="no new prices", color="muted", size=22, phase=2),
                        dict(kind="arrow", at=23, where="low", text="ALERT: data stale", dx=0, dy=-0.14,
                             color="stop", phase=3)],
                 segs=[
                     dict(upto=16, phase=1, say="This is an illustrative example of the price feed your trading program "
                                                "is reading. Price moves up and down, as normal."),
                     dict(upto=28, phase=2, say="Then the line goes perfectly flat. The market didn't stop. The data "
                                                "feed froze, and your program thinks nothing is happening."),
                     dict(upto=28, phase=3, say="A simple health check notices that no new price has arrived for thirty "
                                                "seconds, and it sends you an alert. That's monitoring."),
                     dict(upto=28, phase=3, say="In this lesson you'll learn how to watch your own system, how to protect "
                                                "the keys that let it trade, and which broker permissions it should, "
                                                "and should never, have."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why a system that trades by itself still needs watching, and what to watch.",
                     show="Why and what to monitor"),
                dict(say="Then alert levels, and a simple daily monitoring routine.",
                     show="Alert levels and a daily routine"),
                dict(say="Next, credentials: what API keys are, and why they must never sit in your code.",
                     show="API keys, and never in code"),
                dict(say="Then how to store and limit keys: secret stores, least privilege, IP allow-lists, "
                         "rotation and two-factor authentication.", show="Secret stores, least privilege, 2FA"),
                dict(say="Finally, broker permissions, what to do if a key leaks, common mistakes, and a quiz.",
                     show="Permissions, leaks, mistakes, a quiz"),
            ]),
            dict(id="why", chapter="Why monitor at all", kind="cards", fixed=True, heading="Why monitor at all",
                 segs=[
                     dict(say="Automated doesn't mean unattended. Your system can break in ways it can't notice by "
                              "itself.", show=None),
                     dict(say="Feeds freeze, connections drop, computers restart for updates, and code hits a "
                              "situation it was never tested on.", show="Feeds freeze, connections drop"),
                     dict(say="In the case the SEC documented, where a firm's router sent millions of unwanted "
                              "orders, an internal system had sent ninety-seven automated emails before the market "
                              "opened.", show="Real case: 97 warning emails before the open"),
                     dict(say="Those emails pointed to an error, but they weren't designed as alerts, and the SEC "
                              "found nobody acted on them that day.", show="They weren't treated as alerts"),
                     dict(say="The lesson: a warning only helps if it reaches a person, looks urgent, and comes with a "
                              "clear action.", show="An alert must reach a person, with an action"),
                 ]),
            dict(id="watch", chapter="What to watch", kind="compare", heading="What to watch",
                 cols=["Area", "Check", "Healthy looks like"],
                 rows=[["Heartbeat", "Is the program alive?", "A 'still alive' line every minute"],
                       ["Data", "Are prices fresh?", "New prices every few seconds"],
                       ["Connection", "Does the broker reply?", "Quick replies, no errors"],
                       ["Position", "System vs broker", "Both show the same position"],
                       ["Orders", "How many, how fast", "Inside your normal range"],
                       ["Profit and loss", "Versus your limits", "Well inside the daily limit"]],
                 segs=[
                     dict(rows=0, say="What should you monitor? Here are six areas, and what healthy looks like."),
                     dict(rows=1, say="The heartbeat. Is the program still alive? Healthy means a 'still alive' line "
                                      "every minute."),
                     dict(rows=2, say="The data. Are prices fresh? In an active market, new prices should keep "
                                      "arriving every few seconds."),
                     dict(rows=3, say="The connection. Does the broker reply quickly, without errors?"),
                     dict(rows=4, say="The position. Does your system's record match the broker's? This one catches "
                                      "many nasty bugs."),
                     dict(rows=5, say="The orders. How many, and how fast? They should stay inside your normal range."),
                     dict(rows=6, say="And profit and loss, compared with the hard limits from the risk lessons. "
                                      "Healthy is well inside the daily limit."),
                 ]),
            dict(id="levels", chapter="Alert levels", kind="compare", fixed=True,
                 heading="Example alert levels (example numbers)", cols=["Check", "Warning", "Critical"],
                 rows=[["Day's loss (limit $200)", "Down $100", "Down $200: kill switch"],
                       ["Data freshness", "No price for 10 s", "No price for 30 s"],
                       ["Broker rejects", "3 in 10 minutes", "5 in 10 minutes"],
                       ["Position mismatch", "Any mismatch", "Not fixed in 1 minute"],
                       ["Heartbeat", "One missed", "Three missed in a row"]],
                 segs=[
                     dict(rows=0, say="Not every problem is an emergency. Use two levels: warning, and critical. "
                                      "Here are example thresholds, with example numbers."),
                     dict(rows=1, say="The day's loss. With a two hundred dollar daily limit, a warning at minus one "
                                      "hundred, and critical at minus two hundred, where the kill switch fires."),
                     dict(rows=2, say="Data freshness. A warning after ten seconds with no new price, critical after "
                                      "thirty."),
                     dict(rows=3, say="Broker rejections. Three in ten minutes is a warning. Five is critical."),
                     dict(rows=4, say="A position mismatch is a warning straight away, and critical if it isn't fixed "
                                      "within one minute."),
                     dict(rows=5, say="And the heartbeat. One missed beat is a warning. Three in a row is critical. A "
                                      "warning means look soon. Critical means stop and act now."),
                 ]),
            dict(id="alerts", chapter="Alerts that work", kind="cards", heading="Alerts that work", segs=[
                dict(say="An alert is only useful if it works when you need it.", show=None),
                dict(say="Send critical alerts somewhere you'll really see them, like your phone, not just a log file "
                         "on the same computer.", show="Critical alerts go to your phone"),
                dict(say="Use an outside watchdog. A crashed program can't send its own alert, so a separate service "
                         "should alert you when the heartbeat stops.", show="An outside watchdog for the heartbeat"),
                dict(say="Avoid alert fatigue. If your phone buzzes fifty times a day, you'll start ignoring it. Only "
                         "alert on things that need action.", show="Too many alerts = ignored alerts"),
                dict(say="Write the action next to each alert. For example: data stale, check the feed. Critical, "
                         "confirm the kill switch fired and check the broker.", show="Every alert has a written action"),
                dict(say="And test your alerts on purpose, the same way you test the kill switch.",
                     show="Test alerts on purpose"),
            ]),
            dict(id="routine", chapter="A monitoring routine", kind="flow", heading="A daily monitoring routine",
                 nodes=[("Before", "Health check"), ("Start", "Watch first trades"), ("During", "Glance, alerts on"),
                        ("After", "Match the broker"), ("Weekly", "Review the logs")],
                 segs=[
                     dict(upto=0, say="Here's a simple routine. Before the session: check the heartbeat, the data, the "
                                      "connection and the starting position."),
                     dict(upto=1, say="At the start, watch the first trades. Many problems show up in the first few "
                                      "minutes after a restart or a code change."),
                     dict(upto=2, say="During the session, glance at the dashboard now and then, with alerts switched "
                                      "on. You don't need to stare at it."),
                     dict(upto=3, say="After the close, compare your system's trades and position with the broker's "
                                      "statement. They should match exactly."),
                     dict(upto=4, say="And once a week, read the logs for warnings, rejections and slow replies, before "
                                      "they turn into bigger problems."),
                 ]),
            dict(id="keys", chapter="What an API key is", kind="cards", heading="What an API key is", segs=[
                dict(say="Now credentials. To trade through code, your program logs in to the broker with an API "
                         "key.", show=None),
                dict(say="API means application programming interface: the door that lets programs talk to the "
                         "broker. The key is the program's username and password.",
                     show="API KEY = a program's username + password"),
                dict(say="Usually there are two parts: a public key, and a secret. The secret is the part that must "
                         "never be shared.", show="A key, and a secret that's never shared"),
                dict(say="Anyone who has your key and secret can act as you, within whatever the key allows. That "
                         "might include trading in your account.", show="Whoever has it can act as you"),
                dict(say="So treat it exactly like the password to your bank account, because in practice, that's "
                         "what it is.", show="Treat it like your bank password"),
                dict(say="When you create a key, copy the secret straight into your secret store. Never park it in a "
                         "note, an email or a chat, even for a moment.",
                     show="Copy the secret straight into a store"),
            ]),
            dict(id="nocode", chapter="Never in your code", kind="cards", heading="Never in your code", segs=[
                dict(say="Rule number one: never put an API key or secret directly in your code.", show=None),
                dict(say="Security guides warn that many people leave secrets written plainly in their code and "
                         "settings files, and that this is how secrets leak.", show="Hard-coded secrets leak"),
                dict(say="Code gets copied, shared and uploaded. If it goes to a public code site, anyone in the "
                         "world can search it, including automated tools.", show="Public code can be searched by anyone"),
                dict(say="Deleting the file later is not enough. The key can still sit in the project's history, "
                         "and in copies other people made.", show="Deleting it later isn't enough"),
                dict(say="That's why the advice for a leaked secret is: revoke it or replace it first. Then a "
                         "leaked old key can no longer do anything.", show="Leaked? Revoke or replace it first"),
                dict(say="The same goes for screenshots, videos, chat messages and help forums. Never paste a key "
                         "anywhere, even 'just for a second'.", show="No keys in screenshots or chats"),
            ]),
            dict(id="store", chapter="Where keys should live", kind="compare", heading="Where keys should live",
                 cols=["", "Where", "Risk"],
                 rows=[["Bad", "Typed into the code", "Leaks with every copy"],
                       ["Better", "A config file outside the project", "Safer, but can still be copied"],
                       ["Best", "A secret store or OS keychain", "Locked, controlled, logged"]],
                 segs=[
                     dict(rows=0, say="So where should keys live? Here's bad, better and best."),
                     dict(rows=1, say="Bad: typed into the code. It leaks every time the code is copied or shared."),
                     dict(rows=2, say="Better: a separate settings file, or an environment variable, kept outside the "
                                      "project and never uploaded. Safer, but files and settings can still be copied "
                                      "or exposed."),
                     dict(rows=3, say="Best: a secret store. That's a tool built to hold secrets, locked and access "
                                      "controlled, like your computer's built-in keychain or a cloud secrets manager."),
                     dict(rows=3, say="Security guides recommend secret stores because they control who can read each "
                                      "secret, and they log every access."),
                 ]),
            dict(id="hygiene", chapter="Key safety checklist", kind="cards", heading="Key safety checklist", segs=[
                dict(say="Here's a key safety checklist. Each item is common advice from security guides and major "
                         "exchanges.", show=None),
                dict(say="Least privilege: give each key only the permissions it truly needs, and nothing more.",
                     show="Least privilege: only what's needed"),
                dict(say="Separate keys for separate jobs. A dashboard gets a read-only key. The trading program "
                         "gets a trading key.", show="Separate keys for separate jobs"),
                dict(say="IP allow-list: if your broker offers it, lock the key to the internet address your "
                         "program runs from. A stolen key then fails from anywhere else.",
                     show="IP allow-list: only your address"),
                dict(say="Rotate keys: replace them on a schedule, and immediately if you suspect a leak. Delete "
                         "keys you no longer use.", show="Rotate keys, delete unused ones"),
                dict(say="And turn on two-factor authentication for your broker account and your email. Then a "
                         "stolen password alone isn't enough to get in.", show="Turn on two-factor authentication"),
            ]),
            dict(id="perms", chapter="Broker permission levels", kind="compare", heading="Broker permission levels",
                 cols=["Permission", "What it allows", "Trading bot?"],
                 rows=[["Read", "See balances, orders, positions", "Yes"],
                       ["Trade", "Place and cancel orders", "Yes, if it trades"],
                       ["Withdraw", "Move money out of the account", "NEVER"],
                       ["Transfers, addresses", "Add places to send money", "NEVER"]],
                 segs=[
                     dict(rows=0, say="Many brokers and exchanges let you choose what a key can do. The names differ, "
                                      "but the levels usually look like this. Check your broker for its exact options."),
                     dict(rows=1, say="Read: see balances, orders and positions. A trading bot and a dashboard both "
                                      "need this."),
                     dict(rows=2, say="Trade: place and cancel orders. Only the trading program needs this."),
                     dict(rows=3, say="Withdraw: move money out of the account. A trading bot never needs this. Never "
                                      "enable it on a trading key."),
                     dict(rows=4, say="And transfers, or adding new places to send money. Never on a trading key "
                                      "either."),
                     dict(rows=4, say="When you create a key, read every permission box before you save it. Some "
                                      "platforms add options over time, so check your old keys again every few "
                                      "months."),
                 ]),
            dict(id="nowithdraw", chapter="Why never withdrawals", kind="cards", heading="Why never withdrawals",
                 segs=[
                     dict(say="Why is withdrawal permission such a big deal?", show=None),
                     dict(say="If a thief steals a trade-only key, they can place bad trades. That's serious, but your "
                              "hard limits and kill switch still cap the damage.", show="Trade-only key stolen: limits help"),
                     dict(say="If a thief steals a key that can withdraw, they can try to move the money out of your "
                              "account. Your trading limits can't stop that.", show="Withdraw key stolen: money can leave"),
                     dict(say="Exchange security guides say it directly: a key used only for placing orders doesn't "
                              "need withdrawal rights.", show="A trading key doesn't need withdrawals"),
                     dict(say="If you ever must move money, do it yourself, by hand, through the broker's website or "
                              "app, with two-factor authentication.", show="Move money by hand, with 2FA"),
                 ]),
            dict(id="leak", chapter="If a key leaks", kind="flow", heading="If a key might have leaked",
                 nodes=[("Revoke", "Disable the key"), ("Check", "Orders, positions"), ("Replace", "New key, new home"),
                        ("Find", "How it leaked"), ("Review", "Account activity")],
                 segs=[
                     dict(upto=0, say="If you think a key leaked, act fast, in this order. Step one: revoke it. Disable "
                                      "or delete the key in your broker's settings, straight away."),
                     dict(upto=1, say="Step two: log in to the broker by hand and check for orders or positions you "
                                      "didn't make. Cancel and close anything unexpected."),
                     dict(upto=2, say="Step three: create a new key, with the smallest permissions, and store it "
                                      "properly in a secret store."),
                     dict(upto=3, say="Step four: find out how it leaked, so it can't happen again. Code, a screenshot, "
                                      "a shared file?"),
                     dict(upto=4, say="Step five: review your account activity and settings, change your password if "
                                      "needed, and contact the broker if anything looks wrong."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes.", show=None),
                dict(say="One: leaving a bot running with no alerts, and finding out about a problem days later.",
                     show="1. No alerts at all"),
                dict(say="Two: so many alerts that the important one gets ignored.", show="2. Alert fatigue"),
                dict(say="Three: an API key typed into the code, or uploaded to a public project.",
                     show="3. Keys in code or public projects"),
                dict(say="Four: one all-powerful key used for everything.", show="4. One key with every permission"),
                dict(say="Five: withdrawal permission switched on for a trading key.",
                     show="5. Withdrawals enabled on a trading key"),
                dict(say="And six: no two-factor authentication on the broker account or your email.",
                     show="6. No two-factor authentication"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Which permissions should a trading bot's API key have?",
                          options=["Read + trade + withdraw", "Read + trade only", "Every permission"], answer=1,
                          tag="PERMISSIONS"),
                     dict(text="You accidentally uploaded code with your API key. What's the FIRST step?",
                          options=["Delete the file", "Revoke the key", "Hope nobody saw it"], answer=1,
                          tag="A LEAKED KEY"),
                     dict(text="Your program crashed. Who can still alert you that the heartbeat stopped?",
                          options=["The crashed program", "An outside watchdog", "Nobody can"], answer=1,
                          tag="MONITORING"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. Which permissions should a trading bot's API key have? A, read, "
                             "trade and withdraw. B, read and trade only. Or C, every permission.",
                          "The answer is B, read and trade only.",
                          "Least privilege. The bot needs to see and to trade. It never needs to move money out, so "
                          "withdrawals stay off.") +
                       _q(1, "Question two. You accidentally uploaded code containing your API key. What's the first "
                             "step? A, delete the file. B, revoke the key. Or C, hope nobody saw it.",
                          "The answer is B, revoke the key.",
                          "Deleting the file isn't enough, because copies and history can remain. Once the key is "
                          "revoked, a leaked copy can't do anything.") +
                       _q(2, "Question three. Your program has crashed. Who can still alert you that the heartbeat "
                             "stopped? A, the crashed program. B, an outside watchdog. Or C, nobody can.",
                          "The answer is B, an outside watchdog.",
                          "A crashed program can't send anything. A separate watchdog notices the missing heartbeat "
                          "and alerts you.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Automated doesn't mean unattended. Watch the heartbeat, data, connection, position, orders, "
                         "and profit and loss.", show="Monitor health, position, orders, P&L"),
                dict(say="Use warning and critical levels, an outside watchdog, and a written action for every alert.",
                     show="Two levels, a watchdog, written actions"),
                dict(say="An API key is your account's password for programs. Never put it in code, logs, "
                         "screenshots or public projects.", show="Keys never in code or public places"),
                dict(say="Use a secret store, least privilege, separate keys, IP allow-lists, rotation and two-factor "
                         "authentication.", show="Secret store, least privilege, 2FA"),
                dict(say="A trading key gets read and trade only. Never withdrawals. If a key leaks, revoke it first.",
                     show="Never withdrawals. Leaked? Revoke first."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll build your trading playbook, and a weekly and monthly "
                         "performance review routine.", show="Next: Your Trading Playbook and Review"),
                dict(say="All the backtesting and automation lessons are in the Pro Lab: Backtesting and Algo "
                         "playlist. Today, check the permissions on every key you have.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-80  (topics 489, 490)
    "a80_trading_playbook_review": dict(
        code="A-80", track="A", topics=[489, 490], playlist=PRO_LAB,
        title="Your Trading Playbook and Performance Review",
        titles=["How to Write a Trading Playbook and Review Your Performance Every Week and Month",
                "Trading Playbook Template and a Weekly Review Routine, With Example Stats",
                "Your Trading Playbook and Performance Review (Pro Lab 21)"],
        thumb=("YOUR", "TRADING", "PLAYBOOK"), thumb_tag="PRO LAB 21",
        thumb_setup="structure", panel_tag="PRO LAB\nlesson 21",
        level="Pro Lab: Backtesting & Algo - lesson 21", seo_setup=None,
        extra_tags=["trading playbook", "trading plan template", "weekly trading review", "trading performance review",
                    "trading journal statistics", "expectancy", "trading routine", "algo trading for beginners"],
        hashtags=["#tradingplan", "#tradingjournal", "#algotrading", "#riskmanagement"],
        summary=("Lesson 21 of the Pro Lab: Backtesting & Algo playlist. Learn how to write a trading playbook - "
                 "one page per setup, plus risk rules, routines and a section for automated systems - and how to "
                 "run a weekly and monthly performance review with example statistics in R. Learn why small "
                 "samples mislead, and how to change the playbook safely, one tested change at a time. Education "
                 "only, not financial advice."),
        objectives=["What a trading playbook is, and why to write one",
                    "One play, page by page, plus risk and system pages",
                    "A weekly review routine",
                    "Key stats with an example week and month",
                    "Why small samples mislead",
                    "Changing the playbook safely, mistakes, and a quiz"],
        facts_checked="2026-12-05",
        sources=[("FINRA - Day-trading risk disclosure (Rule 2270)",
                  "https://www.finra.org/sites/default/files/2024-10/Attachment_A_Rule_2270.pdf"),
                 ("FINRA - The importance of investment recordkeeping",
                  "https://www.finra.org/investors/insights/save-or-shred-how-long-you-should-keep-financial-documents"),
                 ("CFTC - AI Won't Turn Trading Bots into Money Machines",
                  "https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/AITradingBots.html")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.01, fixed=True,
                 heading="Twelve example weeks, in R",
                 path=[[0, 0.40], [3, 0.47], [5, 0.44], [8, 0.55], [11, 0.50], [14, 0.46], [17, 0.53],
                       [21, 0.60], [24, 0.57], [27, 0.66]],
                 marks=[dict(kind="hline", y=0.40, label="START: 0R", color="muted", dashed=True, phase=1),
                        dict(kind="point", at=14, where="low", label="drawdown: review", circle=True, color="stop",
                             phase=2),
                        dict(kind="text", x=21, y=0.74, text="same playbook, every week", color="accent", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=8, phase=1, say="This is an illustrative example of twelve weeks of results, measured in "
                                               "R, your risk per trade. Example numbers, not real results."),
                     dict(upto=15, phase=2, say="There are good weeks and bad weeks. Here comes a drawdown. Do you "
                                                "panic and change everything, or do you know exactly what to check?"),
                     dict(upto=27, phase=3, say="A trader with a written playbook and a review routine knows what to "
                                                "check. They find the cause, change at most one thing, and keep going."),
                     dict(upto=27, phase=3, say="In this lesson you'll write your own trading playbook, and build a "
                                                "weekly and monthly review routine, with example statistics."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a trading playbook is, and why writing one changes how you trade.",
                     show="What a playbook is, and why"),
                dict(say="Then one play, page by page, plus the risk pages and a section for automated systems.",
                     show="One play, risk pages, system pages"),
                dict(say="Next, a weekly review routine, and the key statistics, with an example week.",
                     show="A weekly review, with example stats"),
                dict(say="Then a monthly review, and why small samples mislead.", show="Monthly review, small samples"),
                dict(say="Finally, how to change the playbook safely, common mistakes, and a quiz.",
                     show="Safe changes, mistakes, a quiz"),
            ]),
            dict(id="what", chapter="What a playbook is", kind="cards", heading="What a playbook is", segs=[
                dict(say="Sports teams have a playbook: a book of planned moves that everyone practises until they "
                         "know them by heart.", show=None),
                dict(say="A trading playbook is the same idea. It's your written set of setups, each with exact "
                         "rules, plus your risk rules and routines.", show="PLAYBOOK: your setups, rules and routines"),
                dict(say="Each setup is one play. If a trade isn't in the playbook, you don't take it.",
                     show="Not in the playbook? Not a trade."),
                dict(say="It's written while you're calm, so it can guide you when you're not. Under pressure, you "
                         "follow the page, not your feelings.", show="Written calm, used under pressure"),
                dict(say="It also makes review possible. You can only check whether you followed the rules if the "
                         "rules are written down.", show="Written rules can be reviewed"),
                dict(say="And it's a living document. It gets a version number, and it changes slowly, through "
                         "testing, never in the middle of a trading day.", show="Versioned, changed slowly"),
            ]),
            dict(id="play", chapter="One play, one page", kind="compare", heading="One play, one page (an example)",
                 cols=["Section", "Example"],
                 rows=[["Name", "Range breakout and retest"],
                       ["Market and time", "One index future, first two hours"],
                       ["Setup", "Clean range, close outside, retest holds"],
                       ["Entry and stop", "Enter after the retest, stop beyond it"],
                       ["Size and exit", "Risk 0.5%, target 2R, or flat by midday"],
                       ["Skip it when", "Big news soon, choppy, a limit is near"]],
                 segs=[
                     dict(rows=0, say="Each play gets one page, with the same sections every time. Here's an example "
                                      "page."),
                     dict(rows=1, say="A clear name, so your journal and your review can refer to it."),
                     dict(rows=2, say="The market and the time of day. Here, one index future, in the first two hours "
                                      "of the session."),
                     dict(rows=3, say="The setup, in words you could test: a clean range, a close outside it, and a "
                                      "retest that holds."),
                     dict(rows=4, say="The entry and the stop: enter after the retest holds, with the stop beyond the "
                                      "retest."),
                     dict(rows=5, say="Size and exit: risk half a percent, aim for two R, or be flat by midday."),
                     dict(rows=6, say="And when to skip it: big news coming, a choppy market, or a daily limit close by. "
                                      "Add a picture of a good example and a bad one from past charts."),
                 ]),
            dict(id="pages", chapter="The other pages", kind="cards", heading="The other pages", segs=[
                dict(say="Around the plays, a playbook has a few more pages.", show=None),
                dict(say="A risk page: risk per trade, daily and weekly loss limits, and the maximum number of trades "
                         "per day.", show="Risk page: per trade, daily, weekly limits"),
                dict(say="A routine page: your pre-market checklist, your session routine, and your end-of-day "
                         "review.", show="Routine page: before, during, after"),
                dict(say="A stop rules page: when you stop for the day, for a while, or step away completely.",
                     show="Stop rules page"),
                dict(say="A what-if page: what you do if the platform freezes, the internet drops, or a trade goes "
                         "far past your stop.", show="What-if page: outages and surprises"),
                dict(say="And a change log: every change, its date, its reason, and the test results behind it.",
                     show="Change log: date, reason, test"),
                dict(say="Keep it short enough to actually use. A few clear pages you read every morning beat a long "
                         "document you never open.", show="Short enough to read every day"),
            ]),
            dict(id="system", chapter="Pages for a trading bot", kind="cards", heading="Pages for a trading bot",
                 segs=[
                     dict(say="If any part of your trading is automated, add a system section.", show=None),
                     dict(say="The exact version of the code that's running, and its settings. If you can't say which "
                              "version traded today, you can't review it.", show="Code version and settings"),
                     dict(say="The limits card and the kill switch triggers, from the risk limits lesson.",
                          show="Limits card and kill switch triggers"),
                     dict(say="A start and stop checklist, including how to flatten everything by hand in the "
                              "broker's own app.", show="Start, stop and manual flatten steps"),
                     dict(say="Which keys exist, what each one may do, and when it was last rotated. Never the keys "
                              "themselves, only the facts about them.", show="Key list: permissions, never the secrets"),
                     dict(say="And the alert list: every alert, what it means, and the written action for it.",
                          show="Alert list with actions"),
                 ]),
            dict(id="weekly", chapter="The weekly review", kind="flow", heading="A weekly review routine",
                 nodes=[("Collect", "Journal, logs, statement"), ("Rules", "Followed or not?"),
                        ("Stats", "The key numbers"), ("Lesson", "One main lesson"), ("Change", "At most one")],
                 segs=[
                     dict(upto=0, say="Now the review. Once a week, at a set time, collect three things: your journal, "
                                      "your system logs, and the broker's statement."),
                     dict(upto=1, say="First, check the rules. For every trade, did you follow the playbook? This "
                                      "matters more than whether it won or lost."),
                     dict(upto=2, say="Then calculate the key numbers. We'll go through them in a moment."),
                     dict(upto=3, say="Write down one main lesson from the week. Just one, so it actually sticks."),
                     dict(upto=4, say="And decide on at most one change to test, never more. Many changes at once make "
                                      "it impossible to know what helped."),
                     dict(upto=4, note="Also check the statement matches your own records.",
                          say="Also check that the broker's statement matches your own records. Regulators advise "
                              "reviewing statements to catch any trade or withdrawal you didn't make."),
                 ]),
            dict(id="stats", chapter="The key stats", kind="compare", heading="The key stats",
                 cols=["Stat", "What it tells you"],
                 rows=[["Number of trades", "How much evidence you have"],
                       ["Win rate", "How often you win, alone it means little"],
                       ["Average win and loss, in R", "How big wins are compared with losses"],
                       ["Expectancy, in R per trade", "The average result per trade"],
                       ["Biggest drawdown, in R", "The deepest dip from a high"],
                       ["Rules followed", "How well you stuck to the plan"]],
                 segs=[
                     dict(rows=0, say="Here are the key stats, and what each one tells you."),
                     dict(rows=1, say="The number of trades. This tells you how much evidence you have. Few trades means "
                                      "weak evidence."),
                     dict(rows=2, say="Win rate: how often you win. On its own, it means very little."),
                     dict(rows=3, say="Average win and average loss, in R. Together with the win rate, they tell the "
                                      "real story."),
                     dict(rows=4, say="Expectancy: the average result per trade, in R. That's the number that matters "
                                      "most over time."),
                     dict(rows=5, say="The biggest drawdown: the deepest dip from a high point, in R."),
                     dict(rows=6, say="And rules followed: the share of trades where you followed the playbook "
                                      "exactly. For many traders, this is the most useful number of all."),
                 ]),
            dict(id="week", chapter="An example week", kind="compare", fixed=True,
                 heading="An example week (example numbers)", cols=["", "Example"],
                 rows=[["Trades", "12"], ["Wins", "5, average +1.8R = +9R"], ["Losses", "7, average -1R = -7R"],
                       ["Total, after costs", "+2R"], ["Expectancy", "+2R / 12 = about +0.17R"],
                       ["Rules followed", "11 of 12 = about 92%"]],
                 segs=[
                     dict(rows=0, say="Let's fill in an example week, with example numbers."),
                     dict(rows=1, say="Twelve trades."),
                     dict(rows=2, say="Five wins, averaging plus one point eight R each. That's plus nine R."),
                     dict(rows=3, say="Seven losses, of minus one R each. That's minus seven R."),
                     dict(rows=4, say="So the total, after costs, is plus two R."),
                     dict(rows=5, say="Expectancy is two R divided by twelve trades: about plus zero point one seven R "
                                      "per trade. Notice it was positive with fewer than half the trades winning."),
                     dict(rows=6, say="And rules were followed on eleven of twelve trades, about ninety-two percent. "
                                      "The review looks closely at that one trade that broke the rules."),
                 ]),
            dict(id="small", chapter="Small samples mislead", kind="cards", fixed=True,
                 heading="Small samples mislead", segs=[
                     dict(say="Now an important warning about those numbers.", show=None),
                     dict(say="Twelve trades is a tiny sample. A good strategy can easily have a losing week, and a "
                              "poor one can easily have a winning week.", show="12 trades = very little evidence"),
                     dict(say="So judge your process weekly, but judge your results over months, and over many "
                              "trades, often a hundred or more.", show="Process weekly, results over months"),
                     dict(say="A weekly review asks: did I follow the playbook? A monthly review asks: is the playbook "
                              "itself still working?", show="Weekly: me. Monthly: the playbook."),
                     dict(say="And never judge a single trade by its result. A rule-following loss is a good trade. A "
                              "rule-breaking win is a bad one.", show="A rule-following loss is a good trade"),
                 ]),
            dict(id="tags", chapter="Tag every mistake", kind="cards", heading="Tag every mistake", segs=[
                dict(say="Here's a simple habit that makes reviews far more useful: give every mistake a short tag.",
                     show=None),
                dict(say="When a trade breaks a rule, write down why, using a small fixed list of tags. For example: "
                         "tired, rushed, fear of missing out, unclear rule, or system bug.",
                     show="Tags: tired, rushed, FOMO, unclear, bug"),
                dict(say="Keep the list short, about five to eight tags, so the same causes get the same name every "
                         "time.", show="A short, fixed list of tags"),
                dict(say="In the monthly review, count the tags. Very often one cause shows up far more than all the "
                         "others.", show="Count the tags each month"),
                dict(say="Fix that one first. If the top tag is 'unclear rule', rewrite the play. If it's 'tired', "
                         "change your routine. If it's 'system bug', go back to demo.",
                     show="Fix the most common cause first"),
                dict(say="This turns vague feelings, like 'I traded badly this month', into a specific problem you "
                         "can actually solve.", show="Vague feelings become fixable problems"),
            ]),
            dict(id="month", chapter="The monthly review", kind="compare", fixed=True,
                 heading="An example month (example numbers)", cols=["", "This month", "Expected from testing"],
                 rows=[["Weekly results", "+2R, -3R, +4R, +1R", "Mixed weeks are normal"],
                       ["Total", "+4R from 48 trades", "About +7R"],
                       ["Expectancy", "+4R / 48 = about +0.08R", "About +0.15R"],
                       ["Biggest drawdown", "-5R", "Up to about -8R"],
                       ["Example decision", "Inside the range: keep going", "Watch the next month"]],
                 segs=[
                     dict(rows=0, say="Once a month, zoom out. Compare the month with what your testing led you to "
                                      "expect. Example numbers."),
                     dict(rows=1, say="The weeks were plus two, minus three, plus four and plus one R. Mixed weeks are "
                                      "completely normal."),
                     dict(rows=2, say="That's plus four R from forty-eight trades. Testing suggested about plus seven."),
                     dict(rows=3, say="Expectancy: four R divided by forty-eight is about plus zero point zero eight R "
                                      "per trade, against about plus zero point one five expected."),
                     dict(rows=4, say="The biggest drawdown was minus five R. Testing showed dips of up to about minus "
                                      "eight R, so this is inside the normal range."),
                     dict(rows=5, say="The example decision: below expectation, but inside the normal range, so keep "
                                      "going and watch closely. If it falls outside your written range, pause and "
                                      "review, as in the drift lesson."),
                 ]),
            dict(id="change", chapter="Changing the playbook", kind="flow", heading="Changing the playbook safely",
                 nodes=[("Idea", "From a review"), ("Past data", "Test it first"), ("Demo", "Forward test"),
                        ("Small", "Small live size"), ("Version", "Update and log")],
                 segs=[
                     dict(upto=0, say="So how do you change the playbook? Slowly, and one change at a time. It starts "
                                      "with an idea from a review."),
                     dict(upto=1, say="First, test it on past charts, honestly, with real costs, and on data you "
                                      "didn't use to come up with the idea."),
                     dict(upto=2, say="Then forward test it on a demo account, for a set number of trades, decided in "
                                      "advance."),
                     dict(upto=3, say="If it still holds up, try it with a small live size."),
                     dict(upto=4, say="Only then does it go into the playbook, with a new version number and a line in "
                                      "the change log. Nothing works every time, so every change is a test, not a "
                                      "promise."),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes.", show=None),
                dict(say="One: a playbook that lives only in your head.", show="1. A playbook only in your head"),
                dict(say="Two: rules so vague you can't tell whether you followed them.", show="2. Vague rules"),
                dict(say="Three: skipping the review after a bad week, exactly when it matters most.",
                     show="3. Skipping reviews after bad weeks"),
                dict(say="Four: judging the playbook on one week, or one trade.", show="4. Judging on tiny samples"),
                dict(say="Five: changing several things at once, in the middle of a drawdown.",
                     show="5. Many changes at once"),
                dict(say="And six: never checking the broker's statement against your own records.",
                     show="6. Never checking the statement"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="A week: 12 trades, total +2R after costs. What is the expectancy?",
                          options=["About +0.17R", "About +2R", "About +6R"], answer=0, tag="EXPECTANCY"),
                     dict(text="A trade followed every rule but lost 1R. How should the review judge it?",
                          options=["A bad trade", "A good trade", "Change the rules"], answer=1, tag="PROCESS"),
                     dict(text="Your review finds three ideas to improve. What's the safe next step?",
                          options=["Apply all three now", "Test one at a time", "Apply them live, no test"],
                          answer=1, tag="CHANGES"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A week had twelve trades, and a total of plus two R after costs. "
                             "What's the expectancy? A, about plus zero point one seven R. B, about plus two R. Or C, "
                             "about plus six R.",
                          "The answer is A, about plus zero point one seven R.",
                          "Expectancy is the total divided by the number of trades. Two divided by twelve is about "
                          "zero point one seven R per trade.") +
                       _q(1, "Question two. A trade followed every rule, but lost one R. How should the review judge it? "
                             "A, a bad trade. B, a good trade. Or C, change the rules.",
                          "The answer is B, a good trade.",
                          "Losses are part of every strategy. Following the plan is the part you control. Judge the "
                          "rules only over many trades.") +
                       _q(2, "Question three. Your review finds three ideas to improve. What's the safe next step? A, "
                             "apply all three now. B, test them one at a time. Or C, apply them live without testing.",
                          "The answer is B, test them one at a time.",
                          "One change at a time shows you what really helped. Test on past data, then demo, then small "
                          "size, before it joins the playbook.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A playbook is your written set of plays, risk rules and routines. If it isn't in the "
                         "playbook, it isn't a trade.", show="Not in the playbook? Not a trade."),
                dict(say="Each play gets one page: name, market, setup, entry, stop, size, exit, and when to skip it.",
                     show="One page per play"),
                dict(say="Automated systems add a system section: code version, limits, keys, alerts and manual "
                         "steps.", show="Add a system section for bots"),
                dict(say="Review weekly for process, and monthly for results, using trades, expectancy, drawdown and "
                         "rules followed.", show="Weekly: process. Monthly: results."),
                dict(say="Small samples mislead. Change one tested thing at a time, and log every change.",
                     show="One tested change at a time"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, you'll take the final simulated trading assessment: a set of "
                         "chart scenarios to work through on paper, with answers.",
                     show="Next: Final Simulated Trading Assessment"),
                dict(say="All the backtesting and automation lessons are in the Pro Lab: Backtesting and Algo "
                         "playlist. Write the first page of your playbook before then.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ A-81  (topic 491)
    "a81_final_simulated_assessment": dict(
        code="A-81", track="A", topics=[491], playlist=PRO_LAB,
        title="Final Simulated Trading Assessment",
        titles=["Final Trading Self-Test: 8 Simulated Chart and Risk Scenarios, With Answers",
                "Can You Pass This Simulated Trading Assessment? Charts, Position Size, Kill Switch, Security",
                "Final Simulated Trading Assessment (Pro Lab 22)"],
        thumb=("FINAL", "TRADING", "SELF-TEST"), thumb_tag="PRO LAB 22",
        thumb_setup="breakout_retest", panel_tag="PRO LAB\nlesson 22",
        level="Pro Lab: Backtesting & Algo - lesson 22", seo_setup="breakout_retest",
        extra_tags=["trading assessment", "trading quiz", "trading self test", "position sizing practice",
                    "breakout and retest quiz", "fakeout", "kill switch", "trading practice scenarios"],
        hashtags=["#tradingquiz", "#tradingpractice", "#algotrading", "#riskmanagement"],
        summary=("Lesson 22 of the Pro Lab: Backtesting & Algo playlist, and its final automation lesson: a "
                 "simulated trading assessment. Work through eight illustrative scenarios on paper - a retest, a "
                 "fakeout, chop, position sizing, a gap through a stop, a daily loss limit, a bot incident and a "
                 "key-security problem - then check your answers and score yourself. A self-test for learning, "
                 "not a certificate, and not financial advice."),
        objectives=["How the assessment works, and how to score it",
                    "Three chart scenarios: retest, fakeout and chop",
                    "Position size and a gap through the stop, in example numbers",
                    "A daily loss limit decision",
                    "A bot incident and a key-security problem",
                    "Your score, your next steps, and a final quiz"],
        facts_checked="2026-12-05",
        sources=[("SEC - Investor Bulletin: Understanding Order Types (stop orders)",
                  "https://www.sec.gov/oiea/investor-alerts-and-bulletins/ib_ordertypes"),
                 ("FINRA - Day-trading risk disclosure (Rule 2270)",
                  "https://www.finra.org/sites/default/files/2024-10/Attachment_A_Rule_2270.pdf"),
                 ("FIA - Best Practices for Automated Trading Risk Controls (2024)",
                  "https://fia.org/sites/default/files/2024-07/FIA_WP_AUTOMATED%20TRADING%20RISK%20CONTROLS_FINAL_0.pdf"),
                 ("Kraken Docs - API key permissions and security",
                  "https://docs.kraken.com/exchange/guides/rest/api-keys")],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", noise=0.03,
                 heading="Your final self-test",
                 path=[[0, 0.40], [4, 0.52], [7, 0.45], [11, 0.58], [14, 0.50], [18, 0.64], [21, 0.57],
                       [26, 0.70]],
                 marks=[],
                 segs=[
                     dict(upto=10, say="Welcome to the final assessment of the Pro Lab automation lessons. Today you "
                                       "don't just watch. You work."),
                     dict(upto=20, say="You'll see eight simulated scenarios: charts, numbers and problems from a live "
                                       "trading system. Every chart is an illustrative example, not a real trade."),
                     dict(upto=26, say="For each one, you pause the video, write your answer on paper, and then check "
                                       "it against the answer and the reasoning."),
                     dict(upto=26, say="It's a self-test for learning, not an exam you can fail, and not a certificate. "
                                       "Grab a pen and some paper, and let's begin."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll work through",
                 segs=[
                     dict(say="Here's what's in the assessment.", show=None),
                     dict(say="Three chart scenarios: a retest, a fakeout, and a choppy market.",
                          show="Charts: retest, fakeout, chop"),
                     dict(say="Two number scenarios: a position size, and a gap through the stop.",
                          show="Numbers: position size, a gap"),
                     dict(say="A decision at the daily loss limit.", show="A daily limit decision"),
                     dict(say="A trading bot incident, and a key-security problem.",
                          show="A bot incident, a security problem"),
                     dict(say="Then you'll score yourself, plan your next steps, and finish with a short quiz.",
                          show="Score, next steps, a final quiz"),
                 ]),
            dict(id="how", chapter="How it works", kind="cards", fixed=True, heading="How it works", segs=[
                dict(say="Here's how to take the assessment.", show=None),
                dict(say="Write the numbers one to eight down the side of a page. That's one line for each "
                         "scenario.", show="Number a page 1 to 8"),
                dict(say="When you hear 'pause now', stop the video and write two things: your decision, and one "
                         "sentence on why.", show="Write a decision, and why"),
                dict(say="Each scenario is worth two points: one for the right decision, and one for the right "
                         "reason. That's sixteen points in total.", show="2 points each, 16 in total"),
                dict(say="Be honest with yourself. Nobody else sees the page. The aim is to find your weak spots, "
                         "not to get a high score.", show="Honest answers find weak spots"),
                dict(say="Use the rules taught in this course: written plays, risk per trade, daily limits, and the "
                         "safety rules for automated systems.", show="Use the course rules"),
            ]),
            dict(id="s1", chapter="Scenario 1: the retest", kind="pattern", noise=0.02,
                 heading="Scenario 1",
                 path=[[0, 0.45], [3, 0.55], [6, 0.41], [9, 0.55], [12, 0.42], [15, 0.54], [17, 0.50], [19, 0.64],
                       [22, 0.57], [24, 0.60], [28, 0.72]],
                 marks=[dict(kind="hline", y=0.55, x1=19, label="RANGE HIGH", color="level", phase=1),
                        dict(kind="point", at=22, where="low", label="retest", circle=True, color="accent", phase=2),
                        dict(kind="hline", y=0.53, x0=21, label="STOP", color="stop", phase=3),
                        dict(kind="hline", y=0.61, x0=21, label="ENTRY", color="entry", phase=3)],
                 segs=[
                     dict(upto=17, phase=1, say="Scenario one. Price has bounced between the same floor and ceiling "
                                                "several times. The ceiling is marked as the range high."),
                     dict(upto=20, phase=1, say="Now a strong candle closes clearly above the range high."),
                     dict(upto=23, phase=2, say="Price pulls back to the old range high, and this candle's low holds "
                                                "just above it. Your question: is this a valid breakout and retest "
                                                "setup, and where do the entry and stop go? Pause now."),
                     dict(upto=23, phase=3, say="Answer. Yes, it's a valid setup: a clean range, a close outside it, "
                                                "and a retest that holds. The entry comes as price moves back up from "
                                                "the retest, and the stop goes just below the retest low."),
                     dict(upto=28, phase=3, say="In this example price continued higher. But a correct setup can still "
                                                "lose. Give yourself the points for the right process, not for the "
                                                "outcome."),
                 ]),
            dict(id="s2", chapter="Scenario 2: the breakout", kind="pattern", noise=0.02,
                 heading="Scenario 2",
                 path=[[0, 0.45], [3, 0.55], [6, 0.41], [9, 0.55], [12, 0.42], [15, 0.53], [17, 0.61], [18, 0.50],
                       [21, 0.46], [25, 0.36], [28, 0.38]],
                 marks=[dict(kind="hline", y=0.55, x1=21, label="RANGE HIGH", color="level", phase=1),
                        dict(kind="arrow", at=18, where="low", text="closed back inside", dx=3.5, dy=-0.12,
                             color="stop", phase=3)],
                 segs=[
                     dict(upto=17, phase=1, say="Scenario two. A similar range, with the same range high."),
                     dict(upto=18, phase=1, say="This candle pushes above the range high. Imagine you bought it as a "
                                                "breakout, with your stop below the range."),
                     dict(upto=19, phase=2, say="The next candle falls and closes back inside the range. Your question: "
                                                "what does this candle tell you, and what does your plan say? Pause "
                                                "now."),
                     dict(upto=19, phase=3, say="Answer. The breakout has failed. A close back inside the range is the "
                                                "classic sign of a fakeout. Follow the exit in your plan. Don't add "
                                                "more, and don't move the stop further away."),
                     dict(upto=28, phase=3, say="In this example price fell through the whole range. A small, planned "
                                                "loss was the good outcome here."),
                     dict(upto=28, phase=3, say="Score one point for 'the breakout failed', and one for 'follow the exit "
                                                "plan'. Hoping it comes back, or adding to a loser, gets no points."),
                 ]),
            dict(id="s3", chapter="Scenario 3: the chop", kind="pattern", noise=0.03,
                 heading="Scenario 3",
                 path=[[0, 0.50], [2, 0.57], [4, 0.46], [6, 0.58], [8, 0.45], [10, 0.56], [12, 0.47], [14, 0.58],
                       [16, 0.46], [18, 0.57], [20, 0.48], [22, 0.56], [24, 0.50]],
                 marks=[dict(kind="zone", y0=0.44, y1=0.59, label="NO CLEAR LEVELS", color="muted", phase=3)],
                 segs=[
                     dict(upto=12, phase=1, say="Scenario three. Look at this market. Candles overlap, and wicks poke "
                                                "out in both directions."),
                     dict(upto=24, phase=2, say="Every move up is sold, and every move down is bought, with no clean "
                                                "levels. Your question: trade it, or skip it? Pause now."),
                     dict(upto=24, phase=3, say="Answer. Skip it. This is chop. Levels keep failing in both "
                                                "directions, and costs and slippage eat every small move."),
                     dict(upto=24, phase=3, say="For a trading bot, the same logic applies. A good system has a filter "
                                                "that recognises chop and simply doesn't trade. Not trading is a "
                                                "position too."),
                     dict(upto=24, phase=3, say="One point for 'skip it', and one for a reason like overlapping candles, "
                                                "failing levels, or costs eating small moves."),
                 ]),
            dict(id="s4", chapter="Scenario 4: position size", kind="compare", fixed=True,
                 heading="Scenario 4: position size (example numbers)", cols=["", "Example"],
                 rows=[["Account", "$10,000"], ["Risk per trade", "0.5% = $50 = 1R"],
                       ["Entry and stop", "$40.00 and $39.50"], ["Risk per share", "$0.50"],
                       ["Position size", "$50 / $0.50 = 100 shares"], ["2R target", "$40.00 + $1.00 = $41.00"]],
                 segs=[
                     dict(rows=0, say="Scenario four, with example numbers. Write down your working."),
                     dict(rows=1, say="The account is ten thousand dollars."),
                     dict(rows=2, say="You risk half a percent per trade. Entry is forty dollars, and the stop is "
                                      "thirty-nine fifty."),
                     dict(rows=3, say="Your question: how many shares, and where is a two R target? Pause now."),
                     dict(rows=4, say="Answer. Half a percent of ten thousand is fifty dollars. That's one R. The risk "
                                      "per share is fifty cents."),
                     dict(rows=5, say="Fifty dollars divided by fifty cents is one hundred shares."),
                     dict(rows=6, say="Two R is two times fifty cents, so one dollar above the entry: forty-one "
                                      "dollars. One point for the size, one for the target."),
                 ]),
            dict(id="s5", chapter="Scenario 5: a gap", kind="pattern", noise=0.02, fixed=True,
                 heading="Scenario 5",
                 path=[[0, 0.45], [5, 0.52], [8, 0.50], [12, 0.58], [14, 0.57], [15, 0.43, "gap"], [18, 0.39],
                       [24, 0.45]],
                 marks=[dict(kind="hline", y=0.56, x0=10, label="ENTRY $40.00", color="entry", phase=1),
                        dict(kind="hline", y=0.50, x0=10, label="STOP $39.50", color="stop", phase=1),
                        dict(kind="point", at=15, where="low", label="opened at $39.20", circle=True, color="stop",
                             phase=3)],
                 segs=[
                     dict(upto=15, phase=1, say="Scenario five uses the same trade: one hundred shares, entry forty "
                                                "dollars, stop thirty-nine fifty. Price rises, and you hold overnight."),
                     dict(upto=16, phase=2, say="The next morning, price opens with a gap, far below your stop. Your "
                                                "question: roughly what is your loss, and what do you do? Pause now."),
                     dict(upto=16, phase=3, say="Answer. A stop becomes a market order once triggered, so it can fill "
                                                "far from the stop price. Here it fills near the open, at thirty-nine "
                                                "twenty."),
                     dict(upto=16, phase=3, say="That's eighty cents per share, times one hundred shares: eighty "
                                                "dollars. With one R at fifty dollars, that's a loss of one point six "
                                                "R, not one R."),
                     dict(upto=24, phase=3, say="What you do: accept it, log it, and check it against your daily limit. "
                                                "No revenge trade. Gaps are one reason to hold less overnight, or "
                                                "trade smaller."),
                 ]),
            dict(id="s6", chapter="Scenario 6: daily limit", kind="compare", fixed=True,
                 heading="Scenario 6: the daily limit (example numbers)", cols=["", "Example"],
                 rows=[["1R and the daily limit", "1R = $50, limit 3R = $150"],
                       ["Closed trades today", "-2R = -$100"], ["Open trade right now", "-0.6R = -$30"],
                       ["Today so far", "-2.6R = -$130"], ["A new setup risks", "1R: worst case -3.6R = -$180"],
                       ["Decision", "Skip it: it could break the limit"]],
                 segs=[
                     dict(rows=0, say="Scenario six, with example numbers. Your playbook says: no new trade if its full "
                                      "risk could take you past the daily limit."),
                     dict(rows=1, say="One R is fifty dollars, and the daily limit is three R, one hundred and fifty "
                                      "dollars."),
                     dict(rows=2, say="Closed trades today: minus two R."),
                     dict(rows=3, say="An open trade is at minus zero point six R."),
                     dict(rows=4, say="Then a great-looking setup appears, risking one R. Your question: do you take it? "
                                      "Pause now."),
                     dict(rows=5, say="Answer. Today is at minus two point six R. If the new trade loses, you'd be at "
                                      "minus three point six R, minus one hundred and eighty dollars."),
                     dict(rows=6, say="That's past the limit, so you skip it. The open loss counts. And a great-looking "
                                      "setup is never a reason to bend a written rule."),
                 ]),
            dict(id="s7", chapter="Scenario 7: a bot incident", kind="compare", fixed=True,
                 heading="Scenario 7: a bot incident (example numbers)", cols=["Check", "What you see"],
                 rows=[["Orders sent", "9 in the last 40 seconds"], ["Your limit", "Max position 2 contracts"],
                       ["Your system says", "Holding 1 contract"], ["The broker says", "Holding 3 contracts"],
                       ["Answer", "Kill switch: cancel, flatten, lock"]],
                 segs=[
                     dict(rows=0, say="Scenario seven. Your trading bot is running, and an alert arrives. Here's what "
                                      "you see. Example numbers."),
                     dict(rows=1, say="Nine orders in the last forty seconds. Your throttle is ten per minute, so it "
                                      "hasn't fired yet."),
                     dict(rows=2, say="Your max position is two contracts."),
                     dict(rows=3, say="Your system thinks it holds one contract."),
                     dict(rows=4, say="But the broker says you hold three. Your question: what's wrong, and what do you "
                                      "do? Pause now."),
                     dict(rows=5, say="Answer. The position doesn't match, and the real position is over your limit. "
                                      "That's a kill switch moment: cancel all orders, flatten, and lock the system."),
                     dict(rows=5, say="Then confirm you're flat in the broker's own app, and don't restart until you've "
                                      "found the bug and tested the fix on demo. The throttle alone wasn't enough here."),
                 ]),
            dict(id="s8", chapter="Scenario 8: security", kind="cards", heading="Scenario 8: security", segs=[
                dict(say="Scenario eight is about security.", show=None),
                dict(say="Your bot has a problem, and a stranger in an online forum offers to help. They ask you to "
                         "paste your whole settings file.", show="A stranger asks for your settings file"),
                dict(say="That file contains your API key and secret. And the key has trade and withdrawal "
                         "permissions switched on. Your question: list everything that's wrong. Pause now.",
                     show="The file holds a key with withdrawals on"),
                dict(say="Answer, part one. Never share a key or secret with anyone, for any reason. Real helpers "
                         "never need it.", show="1. Never share keys or secrets"),
                dict(say="Part two. The key shouldn't sit in a plain settings file at all. It belongs in a secret "
                         "store.", show="2. Keys belong in a secret store"),
                dict(say="Part three. A trading key should never have withdrawal rights. And if you've already "
                         "shared it, revoke it now and create a new one.", show="3. No withdrawals. Shared? Revoke it."),
            ]),
            dict(id="score", chapter="Score yourself", kind="compare", fixed=True,
                 heading="Score yourself (out of 16)", cols=["Score", "What it suggests", "Next step"],
                 rows=[["14 to 16", "Strong understanding", "Keep forward testing on demo"],
                       ["10 to 13", "Some gaps", "Re-watch the lessons you missed"],
                       ["Below 10", "Important gaps", "Go back a step, then retake it"]],
                 segs=[
                     dict(rows=0, say="Now add up your points, out of sixteen."),
                     dict(rows=1, say="Fourteen to sixteen suggests a strong understanding. Keep forward testing on "
                                      "demo, and keep your playbook up to date."),
                     dict(rows=2, say="Ten to thirteen means some gaps. Re-watch the lessons behind the scenarios you "
                                      "missed, then try those scenarios again."),
                     dict(rows=3, say="Below ten means some important gaps. That's useful to know. Go back a step, "
                                      "practise on past charts, and retake the test in a few weeks."),
                     dict(rows=3, say="Whatever your score, it doesn't mean you're ready, or not ready, for real money. "
                                      "Day trading can be extremely risky. Only your forward test results, and money "
                                      "you can truly afford to lose, should guide that decision."),
                 ]),
            dict(id="map", chapter="Where to review", kind="compare", heading="Missed one? Where to review",
                 cols=["Scenarios", "Skill tested", "Review"],
                 rows=[["1 to 3", "Reading the chart", "The price action lessons"],
                       ["4 and 5", "Size, stops and gaps", "The position size and order lessons"],
                       ["6", "Loss limits", "The loss limits lessons"],
                       ["7 and 8", "Running a system safely", "Risk limits, monitoring, security"]],
                 segs=[
                     dict(rows=0, say="If you missed a scenario, here's where to look. Each group of scenarios tests a "
                                      "different skill."),
                     dict(rows=1, say="Scenarios one to three test reading the chart: ranges, breakouts, retests, "
                                      "fakeouts and chop. Review the price action lessons."),
                     dict(rows=2, say="Scenarios four and five test position size, stops and gaps. Review the lessons "
                                      "on position sizing, stop orders and planned versus actual losses."),
                     dict(rows=3, say="Scenario six tests loss limits. Review the risk lessons on daily and weekly loss "
                                      "limits, and when to stop trading."),
                     dict(rows=4, say="Scenarios seven and eight test running a system safely. Review the Pro Lab "
                                      "lessons on risk limits, the kill switch, monitoring and credential security."),
                     dict(rows=4, say="Don't just re-watch. After each lesson, find three examples of that skill on past "
                                      "charts or in your own logs, and write down what you see."),
                 ]),
            dict(id="steps", chapter="Your next steps", kind="flow", heading="After the assessment",
                 nodes=[("Review", "Missed scenarios"), ("Playbook", "Update it"), ("Demo", "Forward test"),
                        ("Review", "Weekly, monthly"), ("Retest", "Again in a month")],
                 segs=[
                     dict(upto=0, say="Here's what to do after the assessment. First, review every scenario you missed, "
                                      "and write down why."),
                     dict(upto=1, say="Then update your playbook. Many mistakes come from rules that aren't written "
                                      "clearly enough."),
                     dict(upto=2, say="Keep forward testing on a demo account, using the exact rules in your playbook."),
                     dict(upto=3, say="Keep your weekly and monthly reviews going, with real numbers from your journal "
                                      "and logs."),
                     dict(upto=4, say="And take this assessment again in a month. Your score should be less important "
                                      "than your reasons getting clearer."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="Account $20,000, risk 0.5% per trade, stop $0.50 away. How many shares?",
                          options=["100", "200", "400"], answer=1, tag="POSITION SIZE"),
                     dict(text="You bought the breakout. The next candle closes back inside the range. Best action?",
                          options=["Add more", "Follow your exit plan", "Move the stop lower"], answer=1,
                          pattern=dict(path=[[0, 0.45], [3, 0.55], [6, 0.41], [9, 0.55], [12, 0.42], [15, 0.53],
                                             [17, 0.61], [18, 0.50], [21, 0.46], [25, 0.36], [28, 0.38]],
                                       marks=[dict(kind="hline", y=0.55, label="RANGE HIGH", color="level", phase=1)],
                                       upto=19, phase=1, reveal_upto=28, reveal_phase=1)),
                     dict(text="Your bot's position doesn't match the broker's. What comes first?",
                          options=["Ignore it", "Kill switch, then check", "Restart the bot"], answer=1,
                          tag="BOT INCIDENT"),
                 ],
                 segs=(_q(0, "Final quiz. Question one. The account is twenty thousand dollars, you risk half a percent "
                             "per trade, and the stop is fifty cents away. How many shares? A, one hundred. B, two "
                             "hundred. Or C, four hundred.",
                          "The answer is B, two hundred shares.",
                          "Half a percent of twenty thousand is one hundred dollars. One hundred dollars divided by "
                          "fifty cents is two hundred shares.") +
                       _q(1, "Question two. You bought the breakout, and the next candle closes back inside the range. "
                             "What's the best action? A, add more. B, follow your exit plan. Or C, move the stop lower.",
                          "The answer is B, follow your exit plan.",
                          "A close back inside the range is a failed breakout. Adding more or widening the stop turns "
                          "a small, planned loss into a bigger one.") +
                       _q(2, "Question three. Your bot's position doesn't match the broker's. What comes first? A, ignore "
                             "it. B, the kill switch, then check the broker. Or C, restart the bot.",
                          "The answer is B.",
                          "When you don't know what you hold, you stop first and investigate second. Restarting could "
                          "repeat the same bug.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap the assessment.", show=None),
                dict(say="Charts: take valid retests, follow your exit on a failed breakout, and skip the chop.",
                     show="Retest: valid. Fakeout: exit. Chop: skip."),
                dict(say="Numbers: size every trade from your risk and your stop, and expect gaps to make some "
                         "losses bigger than one R.", show="Size from risk and stop. Gaps happen."),
                dict(say="Limits: count open losses, and skip any trade that could break the daily limit.",
                     show="Open losses count. Never bend a limit."),
                dict(say="Systems: when your position doesn't match the broker's, kill switch first, questions "
                         "after.", show="Mismatch? Kill switch first."),
                dict(say="Security: never share keys, keep them in a secret store, and never allow withdrawals on a "
                         "trading key.", show="Never share keys. Never allow withdrawals."),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="That was the last automation lesson of the Pro Lab. Well done for working through it, "
                         "whatever your score.", show="The end of the Pro Lab automation lessons"),
                dict(say="Next, we start a new playlist, Advanced Methods: Harmonics, Elliott and Wyckoff. Its first "
                         "lesson covers the ABCD pattern and the three drives pattern.",
                     show="Next: ABCD and Three Drives"),
                dict(say="Thanks for watching, and see you in the next lesson.", show="See you next time"),
            ]),
        ]),
}
