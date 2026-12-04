"""lessons_part_c3.py - C-11, C-12, C-14, C-15, C-16 of the ShinobiMaster Trading Academy (see lessons_course.py for the format)."""
from lesson_tools import _q, START_HERE, PRICE_ACTION, RISK  # noqa: F401

PRO_LAB = "Pro Lab: Backtesting & Algo"

LESSONS = {
    # ------------------------------------------------------------------ C-11
    "c11_confirmation_bias_loss_aversion": dict(
        code="C-11", track="C", topics=[408, 409], playlist=RISK,
        title="Confirmation Bias and Loss Aversion",
        titles=["Confirmation Bias and Loss Aversion in Trading: How They Cost You and What Helps",
                "Why Traders Move Their Stops and Cut Winners Early (Loss Aversion Explained)",
                "Confirmation Bias in Trading: Stop Seeing Only What You Want to See"],
        thumb=("CONFIRMATION", "BIAS & LOSS", "AVERSION"), thumb_tag="RISK LESSON 11",
        thumb_setup="fakeout", panel_tag="RISK\nlesson 11",
        level="Risk & Trading Psychology - lesson 11", seo_setup=None,
        extra_tags=["confirmation bias trading", "loss aversion trading", "moving stop loss",
                    "cutting winners short", "trading psychology for beginners", "cognitive bias trading",
                    "letting losers run", "trading discipline"],
        hashtags=["#tradingpsychology", "#riskmanagement", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 11 of Risk & Trading Psychology. Learn two thinking traps that quietly shape trading "
                 "decisions: confirmation bias, where you only notice what agrees with your trade, and loss "
                 "aversion, where a loss feels so bad that you move your stop or cut winners early. Example "
                 "numbers show what each habit does to your results in R, and you get practical fixes for both. "
                 "Education only, not financial or medical advice. Includes a practice quiz."),
        objectives=["Why thinking shortcuts affect every trader",
                    "What confirmation bias looks like on a chart",
                    "The echo chamber, and how to test your own idea",
                    "Loss aversion: moving stops, and cutting winners",
                    "What both habits do to your results, in R",
                    "Practical fixes, a journal check, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="One trade, two thinking traps", noise=0.02,
                 path=[[0, 0.30], [4, 0.44], [7, 0.40], [11, 0.60], [13, 0.56], [15, 0.62], [18, 0.515],
                       [20, 0.55], [24, 0.37], [26, 0.42], [28, 0.40]],
                 marks=[dict(kind="hline", y=0.58, label="ENTRY", color="entry", x0=10, phase=1),
                        dict(kind="hline", y=0.50, label="STOP", color="stop", x0=10, phase=1, until=3),
                        dict(kind="text", x=22, y=0.74, text="only reading posts that agree", color="accent",
                             size=22, phase=2),
                        dict(kind="hline", y=0.40, label="STOP, MOVED", color="stop", dashed=True, x0=17,
                             phase=3),
                        dict(kind="point", at=24, where="low", label="a much bigger loss", color="stop",
                             phase=4)],
                 segs=[
                     dict(upto=12, phase=1, say="This is an illustrative example. You buy after a strong move up, "
                                                "with a stop below. You're sure this one is going higher."),
                     dict(upto=19, phase=2, say="Then price drops, close to your stop. You search online, and somehow "
                                                "you only find posts that agree with you. It's just a dip, they say."),
                     dict(upto=19, phase=3, say="So instead of accepting a small loss, you move your stop lower, to "
                                                "give the trade more room."),
                     dict(upto=27, phase=4, say="Price keeps falling and hits the new stop. A small, planned loss has "
                                                "become a much bigger one."),
                     dict(upto=27, phase=4, say="Two thinking traps did that: confirmation bias and loss aversion. In "
                                                "this lesson you'll learn to spot both, see what they cost in R, and "
                                                "build simple rules that protect you from them."),
                 ]),
            dict(id="together", chapter="Two traps, side by side", kind="compare",
                 heading="Two traps, side by side", cols=["", "Confirmation bias", "Loss aversion"],
                 rows=[["The thought", "'Everything says I'm right'", "'I can't take this loss'"],
                       ["What you do", "Ignore warning signs", "Move the stop, exit winners early"],
                       ["What it costs", "Late exits, forced entries", "Bigger losses, smaller wins"],
                       ["The fix", "Write what proves you wrong", "Real stop at entry, think in R"]],
                 segs=[
                     dict(rows=0, say="Here are both traps side by side, so you can recognise them in the moment. They "
                                      "often work as a team."),
                     dict(rows=1, say="The thought. Confirmation bias says: everything tells me I'm right. Loss "
                                      "aversion says: I can't take this loss."),
                     dict(rows=2, say="What you do. With confirmation bias, you ignore the warning signs. With loss "
                                      "aversion, you move the stop, or close winners far too early."),
                     dict(rows=3, say="What it costs. Late exits and trades you shouldn't have taken. Bigger losses, "
                                      "and smaller wins."),
                     dict(rows=4, say="And the fix. Write down what would prove you wrong. Place a real stop at entry, "
                                      "and think in R."),
                     dict(rows=4, say="In the intro example, they worked together. The posts that agreed with you made "
                                      "it easier to move the stop. Break one link, and the chain often breaks."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why thinking shortcuts affect every trader, not just beginners.",
                     show="Why thinking shortcuts affect everyone"),
                dict(say="Then confirmation bias: what it looks like on a chart, and in the posts you read.",
                     show="Confirmation bias on charts and online"),
                dict(say="Next, loss aversion: why traders move their stops and cut their winners early.",
                     show="Loss aversion: moved stops, early exits"),
                dict(say="Then what both habits do to your results, with example numbers in R.",
                     show="What they cost, in R"),
                dict(say="Finally, practical fixes, a simple journal check, and a quiz.",
                     show="Fixes, a journal check, and a quiz"),
            ]),
            dict(id="shortcuts", chapter="Thinking shortcuts", kind="cards", heading="Thinking shortcuts", segs=[
                dict(say="Let's start with an important idea.", show=None),
                dict(say="Our brains use shortcuts to make quick decisions. Most of the time they help us. In "
                         "everyday life, they save a lot of time and energy.", show="Brains use shortcuts to decide fast"),
                dict(say="But markets are full of uncertainty, and money makes feelings stronger. That's where some "
                         "shortcuts start to work against us.", show="Uncertainty + money = shortcuts misfire"),
                dict(say="These patterns are called biases. Everyone has them. Having them doesn't mean anything "
                         "is wrong with you.", show="BIASES: normal patterns everyone has"),
                dict(say="You can't switch them off. But you can learn to notice them, and set up rules that "
                         "work even when a bias is pulling at you.", show="Notice them, and build rules around them"),
                dict(say="Today we'll look at two of the most common in trading: confirmation bias and loss "
                         "aversion.", show="Today: confirmation bias + loss aversion"),
            ]),
            dict(id="confirm", chapter="What is confirmation bias?", kind="cards",
                 heading="What is confirmation bias?", segs=[
                     dict(say="Let's start with confirmation bias.", show=None),
                     dict(say="Confirmation bias is the habit of noticing, and believing, information that agrees "
                              "with what you already think, and skipping what doesn't.",
                          show="Seeing what agrees, skipping what doesn't"),
                     dict(say="Once you're in a long trade, every green candle feels like proof that you're right. "
                              "Red candles feel like noise.", show="Green candles = proof, red = 'noise'"),
                     dict(say="It also happens before the trade. You decide you like a market, then look for reasons "
                              "to buy, instead of checking whether a setup is really there.",
                          show="Deciding first, finding reasons later"),
                     dict(say="The danger is simple. You stop seeing the warning signs that your plan says should "
                              "get you out, or keep you out.", show="You stop seeing the warning signs"),
                 ]),
            dict(id="confchart", chapter="Seeing what you want", kind="pattern",
                 heading="What you saw vs what the chart said", noise=0.02,
                 path=[[0, 0.25], [4, 0.45], [7, 0.37], [11, 0.62], [14, 0.50], [17, 0.57], [20, 0.44],
                       [23, 0.50], [26, 0.34], [28, 0.37]],
                 marks=[dict(kind="point", at=11, where="high", label="high", circle=False, color="text", phase=1),
                        dict(kind="hline", y=0.50, label="LAST HIGHER LOW", color="level", x0=13, phase=2),
                        dict(kind="point", at=17, where="high", label="lower high", color="down", phase=2),
                        dict(kind="point", at=20, where="low", label="breaks below", color="down", phase=3),
                        dict(kind="text", x=22, y=0.80, text="you saw: 'just a pullback'", color="accent", size=22,
                             phase=4),
                        dict(kind="text", x=22, y=0.74, text="the chart said: 'trend weakening'", color="down",
                             size=22, phase=4)],
                 segs=[
                     dict(upto=12, phase=1, say="Here's what it can look like. This is an illustrative example. Price "
                                                "is in an uptrend, and you're long. Every new high feels like proof."),
                     dict(upto=18, phase=2, say="Then price pulls back, and the next rally fails below the old high. "
                                                "That's a lower high. With confirmation bias, you call it just a pause."),
                     dict(upto=21, phase=3, say="Next, price breaks below the last higher low. In the market structure "
                                                "lesson, you learned that this is a warning sign the uptrend may be "
                                                "ending."),
                     dict(upto=29, phase=4, say="The chart didn't hide anything. The information was there. The bias "
                                                "just filtered it out, because it didn't fit the story you wanted."),
                 ]),
            dict(id="echo", chapter="The echo chamber", kind="cards", heading="The echo chamber", segs=[
                dict(say="Confirmation bias gets much stronger online.", show=None),
                dict(say="When you're in a trade, it's tempting to only read posts and videos that agree with you. "
                         "They feel good, and they calm you down.", show="Only reading posts that agree"),
                dict(say="Many apps and sites also show you more of whatever you already clicked on. So the more "
                         "you look for agreement, the more you see.", show="Feeds show you more of the same"),
                dict(say="Soon it feels like everyone agrees with you. But you're only hearing an echo of your own "
                         "opinion.", show="'Everyone agrees' = an echo"),
                dict(say="Remember, many people posting about a trade are already in it. They want it to work, just "
                         "like you do.", show="Posters are often in the trade too"),
                dict(say="The chart and your written plan are the only opinions that should decide your trade.",
                     show="Your chart and your plan decide"),
            ]),
            dict(id="conffix", chapter="Fixes: confirmation bias", kind="cards",
                 heading="Fixes for confirmation bias", segs=[
                     dict(say="So how do you fight a bias you can't switch off? Here are practical fixes.", show=None),
                     dict(say="Before every trade, write down what would prove you wrong. For example: if price "
                              "closes below this level, my idea is wrong. That's your invalidation level.",
                          show="Write what would prove you wrong"),
                     dict(say="Write the case against the trade, too. Give two reasons someone might take the "
                              "opposite side. If you can't find any, you haven't looked.",
                          show="Write the case AGAINST the trade"),
                     dict(say="Use your checklist, not your feeling. If the setup doesn't tick every box, it isn't "
                              "your trade, however much you like it.", show="The checklist decides, not the feeling"),
                     dict(say="Limit what you read during a trade. No searching for opinions once you're in. Your "
                              "stop and target are already set.", show="No opinion-hunting during a trade"),
                     dict(say="And look at the chart from the other side. Some traders flip the chart upside down. "
                              "If it looks like a sell, that's useful information.", show="Look at it from the other side"),
                 ]),
            dict(id="lossav", chapter="What is loss aversion?", kind="cards", heading="What is loss aversion?",
                 segs=[
                     dict(say="Now the second trap: loss aversion.", show=None),
                     dict(say="Loss aversion means a loss feels much stronger than a gain of the same size. Research "
                              "suggests a loss can feel roughly twice as strong.", show="Losses feel about 2x as strong"),
                     dict(say="So losing one hundred dollars hurts more than winning one hundred dollars feels good. "
                              "That's normal and human.", show="Losing $100 hurts more than winning $100"),
                     dict(say="In trading, it shows up in two main ways. First, you avoid taking a loss, by moving "
                              "your stop or hoping price comes back.", show="1. Avoiding the loss: moving the stop"),
                     dict(say="Second, you rush to lock in a small win, because watching a profit shrink feels like "
                              "a loss.", show="2. Grabbing small wins too early"),
                     dict(say="Both habits feel safe in the moment. Over many trades, they do the opposite. Let's see "
                              "why.", show="Feels safe now, costs you later"),
                 ]),
            dict(id="movestop", chapter="Moving the stop", kind="pattern", fixed=True,
                 heading="Moving the stop, step by step", noise=0.02,
                 path=[[0, 0.48], [3, 0.56], [5, 0.54], [7, 0.62], [9, 0.60], [12, 0.53], [14, 0.57], [17, 0.45],
                       [19, 0.49], [22, 0.37], [24, 0.40], [26, 0.30], [28, 0.33]],
                 marks=[dict(kind="hline", y=0.60, label="ENTRY $50", color="entry", x0=4, phase=1),
                        dict(kind="hline", y=0.52, label="STOP $49", color="stop", x0=4, phase=1, until=2),
                        dict(kind="hline", y=0.44, label="MOVED TO $48", color="stop", dashed=True, x0=11, phase=2,
                             until=3),
                        dict(kind="hline", y=0.36, label="MOVED TO $47", color="stop", dashed=True, x0=16, phase=3),
                        dict(kind="point", at=26, where="low", label="out at $47: -3R", color="stop", phase=4)],
                 segs=[
                     dict(upto=9, phase=1, say="Let's see loss aversion in action, with example numbers. You buy one "
                                               "hundred shares at fifty dollars, with a stop at forty nine. So one R "
                                               "is one hundred dollars."),
                     dict(upto=13, phase=2, say="Price falls to just above forty nine. Taking the loss feels awful, so "
                                                "you move the stop down to forty eight dollars. Just a bit more room."),
                     dict(upto=20, phase=3, say="Price bounces a little, then falls again, close to forty eight. You "
                                                "move the stop again, to forty seven dollars."),
                     dict(upto=29, phase=4, say="Then price drops through forty seven, and you're out. That's three "
                                                "dollars a share, three hundred dollars. Minus three R, instead of "
                                                "the planned minus one R."),
                     dict(upto=29, phase=4, say="And to win back three R, you now need three winning trades of one R "
                                                "each, just to get back to where one planned loss would have left "
                                                "you."),
                 ]),
            dict(id="earlyexit", chapter="Cutting winners early", kind="pattern", fixed=True,
                 heading="Grabbing a small win", noise=0.02,
                 path=[[0, 0.40], [3, 0.36], [6, 0.44], [9, 0.50], [11, 0.465], [14, 0.56], [17, 0.52],
                       [21, 0.70], [23, 0.67]],
                 marks=[dict(kind="hline", y=0.44, label="ENTRY", color="entry", x0=5, phase=1),
                        dict(kind="hline", y=0.34, label="STOP", color="stop", x0=5, phase=1),
                        dict(kind="hline", y=0.64, label="TARGET +2R", color="target", x0=5, phase=1),
                        dict(kind="point", at=11, where="low", label="closed early", color="accent", phase=2),
                        dict(kind="point", at=21, where="high", label="target reached", color="target", phase=3)],
                 segs=[
                     dict(upto=8, phase=1, say="Now the other side of loss aversion. This is an illustrative example. "
                                               "You buy with a stop below and a target at plus two R."),
                     dict(upto=12, phase=2, say="Price moves your way, then pulls back a little. Your small profit is "
                                                "shrinking, and it feels like losing. So you close the trade, with a "
                                                "small win."),
                     dict(upto=24, phase=3, say="Then price does exactly what your plan expected, and reaches the two R "
                                                "target, without you."),
                     dict(upto=24, phase=3, say="One early exit doesn't matter much. But if it becomes a habit, your "
                                                "average win shrinks, while your losses stay full size. That's where "
                                                "the damage happens."),
                 ]),
            dict(id="cost", chapter="What it costs, in R", kind="compare", fixed=True,
                 heading="10 example trades: 4 wins, 6 losses", cols=["Habit", "Total", "Per trade"],
                 rows=[["Follow the plan (+2R, \u22121R)", "+2R", "+0.2R"],
                       ["Cut winners (wins only +0.8R)", "\u22122.8R", "\u22120.28R"],
                       ["Move stops (losses \u22121.5R)", "\u22121R", "\u22120.1R"],
                       ["Both habits together", "\u22125.8R", "\u22120.58R"]],
                 segs=[
                     dict(rows=0, say="Let's put numbers on both habits. Ten example trades: four winners and six "
                                      "losers, a forty percent win rate. These are example numbers only."),
                     dict(rows=1, say="Following the plan, each win is plus two R and each loss is minus one R. Plus "
                                      "eight, minus six: plus two R in total, or plus zero point two R per trade."),
                     dict(rows=2, say="Now cut the winners early, so the average win is only plus zero point eight R. "
                                      "Plus three point two, minus six: minus two point eight R."),
                     dict(rows=3, say="Or keep the winners, but move stops, so the average loss grows to minus one and "
                                      "a half R. Plus eight, minus nine: minus one R."),
                     dict(rows=4, say="Do both, and the same ten trades end at minus five point eight R. That's "
                                      "minus zero point five eight R per trade."),
                     dict(rows=4, say="Same market, same setups, same win rate. The only difference is the habits. A "
                                      "strategy that works on paper can lose money in your hands, because of these "
                                      "two traps."),
                 ]),
            dict(id="lossfix", chapter="Fixes: loss aversion", kind="cards", heading="Fixes for loss aversion",
                 segs=[
                     dict(say="Here are practical fixes for loss aversion.", show=None),
                     dict(say="Accept the loss before you enter. Say it out loud: if this trade loses one R, that's "
                              "fine. If it isn't fine, the size is too big.", show="Accept the -1R before you enter"),
                     dict(say="Place the stop as a real order when you enter, for example with a bracket order. A stop "
                              "that only lives in your head is easy to move.", show="A real stop order, placed at entry"),
                     dict(say="Use a simple rule: the stop can only move in your favour, never further away.",
                          show="The stop only moves in your favour"),
                     dict(say="Think in R, not dollars. Some traders even hide the dollar profit and loss on their "
                              "screen, so the numbers feel less personal.", show="Think in R, not dollars"),
                     dict(say="Write your exit rule before the trade, a target or a trailing stop, and let the rule "
                              "close winners, not your nerves.", show="A written exit rule closes winners"),
                 ]),
            dict(id="journal", chapter="Check your journal", kind="flow", heading="Spot them in your journal",
                 nodes=[("Tag", "Moved stop? Early exit?"), ("Count", "How often"), ("Measure", "R lost to each"),
                        ("Pick one", "One fix only"), ("Re-check", "After 20 trades")],
                 segs=[
                     dict(upto=0, say="Your journal from the earlier lesson is the best place to catch both traps. "
                                      "Add two simple tags to every trade: moved stop, and early exit."),
                     dict(upto=1, say="After a few weeks, count them. How often did each one happen?"),
                     dict(upto=2, say="Then measure what they cost. How many R did you give away compared with your "
                                      "plan?"),
                     dict(upto=3, say="Pick the one that cost the most, and choose one fix from this lesson."),
                     dict(upto=4, say="After twenty more trades, check again. Did the tag show up less often?"),
                     dict(upto=4, note="Tag \u2192 count \u2192 measure \u2192 fix one \u2192 re-check.",
                          say="Be kind to yourself here. The goal isn't to never feel these pulls. It's to catch them "
                              "a little earlier each time."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="During a trade, you only read posts that agree with you. Which trap is this?",
                          options=["Loss aversion", "Confirmation bias", "Overtrading"], answer=1, tag="WHICH TRAP?"),
                     dict(text="Entry $50, stop $49, 100 shares. You move the stop to $47 and it's hit. Result?",
                          options=["\u22121R", "\u22122R", "\u22123R"], answer=2, tag="IN R"),
                     dict(text="Which rule helps most against moving your stop?",
                          options=["Stop set at entry, only moves your way", "Keep the stop in your head",
                                   "Widen it when price gets close"], answer=0, tag="THE FIX"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. During a trade, you only read posts that agree with you. Which "
                             "trap is this? A, loss aversion. B, confirmation bias. Or C, overtrading.",
                          "The answer is B, confirmation bias.",
                          "Looking only for information that agrees with you is confirmation bias. Your chart and "
                          "your written plan should decide, not the posts.") +
                       _q(1, "Question two. You buy one hundred shares at fifty dollars, with a stop at forty nine. "
                             "You move the stop to forty seven, and it's hit. What's the result? A, minus one R. B, "
                             "minus two R. Or C, minus three R.",
                          "The answer is C, minus three R.",
                          "One R is one dollar a share, one hundred dollars. Losing three dollars a share is three "
                          "hundred dollars, so minus three R, three times the planned loss.") +
                       _q(2, "Question three. Which rule helps most against moving your stop? A, the stop is set at "
                             "entry and only moves your way. B, keep the stop in your head. Or C, widen it when price "
                             "gets close.",
                          "The answer is A.",
                          "A real stop order placed at entry, that can only move in your favour, removes the "
                          "decision from the painful moment.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Biases are normal thinking shortcuts. Everyone has them. You can't switch them off, but "
                         "you can build rules around them.", show="Biases are normal: build rules around them"),
                dict(say="Confirmation bias makes you see only what agrees with your trade. Write what would prove "
                         "you wrong, and the case against.", show="Confirmation bias: write the case against"),
                dict(say="Loss aversion makes losses feel bigger than gains, so traders move stops and cut winners "
                         "early.", show="Loss aversion: moved stops, early exits"),
                dict(say="Together, these habits can turn a plan that works on paper into a losing one.",
                     show="They can turn +0.2R into -0.58R"),
                dict(say="Use a real stop at entry that only moves your way, think in R, and tag both habits in "
                         "your journal.", show="Real stops, think in R, tag them"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll build discipline and a written trading routine: what to do "
                         "before, during and after every session.",
                     show="Next: Discipline and Your Trading Routine"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-12
    "c12_discipline_trading_routine": dict(
        code="C-12", track="C", topics=[410, 411], playlist=RISK,
        title="Discipline and Your Trading Routine",
        titles=["Trading Discipline and a Daily Routine: Before, During and After Every Session",
                "How to Build a Trading Routine (Pre-Market, In-Session, Post-Session) for Beginners",
                "Trading Discipline Explained: Systems Beat Willpower (Written Routine + Scorecard)"],
        thumb=("DISCIPLINE", "& YOUR", "ROUTINE"), thumb_tag="RISK LESSON 12",
        thumb_setup="breakout_retest", panel_tag="RISK\nlesson 12",
        level="Risk & Trading Psychology - lesson 12", seo_setup=None,
        extra_tags=["trading discipline", "trading routine", "day trading routine", "pre market routine",
                    "how to be a disciplined trader", "trading habits", "trading psychology for beginners",
                    "trading plan routine"],
        hashtags=["#tradingdiscipline", "#tradingroutine", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 12 of Risk & Trading Psychology. Learn what discipline really means in trading, and why "
                 "a written routine works better than willpower. Build a pre-market routine with example times, "
                 "simple in-session rules and a pre-trade check, and a short shut-down routine after the session. "
                 "Then track your discipline with an example weekly scorecard, and learn what to do when it "
                 "slips. Includes a practice quiz."),
        objectives=["What discipline really means in trading",
                    "Why a routine beats motivation and willpower",
                    "A written pre-market routine, with example times",
                    "In-session rules and a 5-step pre-trade check",
                    "A shut-down routine and a discipline scorecard",
                    "What to do when discipline slips, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="chart", setup="breakout_retest", dir="bull",
                 panel_mode="title", segs=[
                     dict(phase=1, say="Here's a question. Two traders know exactly the same strategy. Why does one "
                                       "follow it, and the other keeps breaking it?"),
                     dict(phase=3, say="This chart is an illustrative example. The setup both traders are waiting "
                                       "for is forming: a range, a breakout and a retest."),
                     dict(phase=5, say="The first trader planned for this moment before the session started. The "
                                       "entry, the stop and the size were written down. All that's left is to act."),
                     dict(phase=6, say="The second trader is tired, has already taken three random trades, and misses "
                                       "it. The difference isn't talent. It's routine. In this lesson, you'll build "
                                       "one: before, during and after every session."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what discipline really means, and why it's more about systems than willpower.",
                     show="What discipline really means"),
                dict(say="Then a written pre-market routine, with example times you can adapt.",
                     show="A written pre-market routine"),
                dict(say="Next, rules for during the session, and a short check before every trade.",
                     show="In-session rules and a pre-trade check"),
                dict(say="Then a shut-down routine after the session, and a simple discipline scorecard.",
                     show="Shut-down routine and a scorecard"),
                dict(say="Finally, what to do when discipline slips, common mistakes, and a quiz.",
                     show="When it slips, mistakes, and a quiz"),
            ]),
            dict(id="meaning", chapter="What is discipline?", kind="cards", heading="What is discipline?", segs=[
                dict(say="Let's start with a definition.", show=None),
                dict(say="In trading, discipline means doing what your written plan says, every time, especially "
                         "when you don't feel like it.", show="DISCIPLINE: doing what your plan says"),
                dict(say="That includes not trading. Waiting for your setup, and skipping the ones that aren't "
                         "yours, is discipline too.", show="Not trading is discipline too"),
                dict(say="It isn't about being tough or never feeling anything. Even experienced traders feel the "
                         "pull to break their rules.", show="Not about being tough"),
                dict(say="Disciplined traders aren't stronger. They've made the right action easier, and the wrong "
                         "one harder, with routines and simple rules.", show="Make the right action the easy one"),
                dict(say="Discipline is built, like a habit. A little each day, through repetition. Nobody is born "
                         "with it.", show="Built daily, like any habit"),
                dict(say="Think of brushing your teeth. You don't need motivation to do it each morning. It's just "
                         "what you do. The goal is for your trading routine to feel the same way.",
                     show="Like brushing your teeth: automatic"),
            ]),
            dict(id="routine_vs_mood", chapter="Mood vs routine", kind="compare",
                 heading="Trading on mood vs on a routine", cols=["", "Trading on mood", "Trading on a routine"],
                 rows=[["Start of the day", "Opens charts, looks for action", "Runs the same written steps"],
                       ["Choosing trades", "Whatever looks exciting", "Only setups from the plan"],
                       ["After a loss", "Wants to win it back", "Follows the loss rule"],
                       ["End of the day", "Closes the app, forgets", "Records, grades, prepares"],
                       ["Over months", "Results swing with mood", "Results you can measure"]],
                 segs=[
                     dict(rows=0, say="Here's why a routine matters, side by side."),
                     dict(rows=1, say="At the start of the day, the mood trader opens the charts and looks for "
                                      "something exciting. The routine trader runs the same written steps."),
                     dict(rows=2, say="When choosing trades, the mood trader takes whatever looks good. The routine "
                                      "trader only takes setups from the plan."),
                     dict(rows=3, say="After a loss, the mood trader wants to win it back. The routine trader follows "
                                      "a rule decided in advance."),
                     dict(rows=4, say="At the end of the day, one just closes the app. The other records, grades, and "
                                      "prepares for tomorrow."),
                     dict(rows=5, say="Over months, one gets results that swing with their mood. The other gets "
                                      "results they can measure, and improve."),
                 ]),
            dict(id="parts", chapter="Three parts of a routine", kind="flow", heading="Three parts of a routine",
                 nodes=[("Before", "Pre-market steps"), ("During", "Rules + checks"), ("After", "Shut-down steps"),
                        ("Weekly", "Review the numbers")],
                 segs=[
                     dict(upto=0, say="A complete routine has three parts, plus a weekly review. First, before the "
                                      "session: getting yourself and your plan ready."),
                     dict(upto=1, say="Second, during the session: a few clear rules, and a short check before every "
                                      "trade."),
                     dict(upto=2, say="Third, after the session: a shut-down routine, so every day ends the same way."),
                     dict(upto=3, say="And once a week, the review from the journal lesson, where you look at the "
                                      "numbers and pick one thing to improve."),
                     dict(upto=3, note="Before \u2192 during \u2192 after \u2192 weekly.",
                          say="The most important word here is written. A routine in your head changes with your "
                              "mood. A routine on paper doesn't."),
                 ]),
            dict(id="premarket", chapter="Your pre-market routine", kind="compare", fixed=True,
                 heading="Example pre-market routine", cols=["Example time (ET)", "Step", "Done when..."],
                 rows=[["9:00", "Check yourself", "Sleep, mood, focus scored 1 to 5"],
                       ["9:05", "News and calendar", "Big event times written down"],
                       ["9:10", "Mark levels", "Key highs, lows and zones on the chart"],
                       ["9:20", "Write the plan", "If-then setups for today"],
                       ["9:25", "Set the risk", "1R, daily limit, max trades written"]],
                 segs=[
                     dict(rows=0, say="Here's an example pre-market routine. Say you trade the US stock market, which "
                                      "opens at nine thirty in the morning, Eastern Time. These times are just "
                                      "examples. Adapt them to your market."),
                     dict(rows=1, say="At nine o'clock, check yourself. Score your sleep, mood and focus from one to "
                                      "five. If the scores are low, today is a small-size day, or a day off."),
                     dict(rows=2, say="At nine oh five, check the news and an economic calendar. Write down the times "
                                      "of any big scheduled events."),
                     dict(rows=3, say="At nine ten, mark your levels: yesterday's high and low, and the clearest "
                                      "support and resistance zones."),
                     dict(rows=4, say="At nine twenty, write the plan as if-then sentences, like you learned in the "
                                      "checklist lesson."),
                     dict(rows=5, say="At nine twenty five, set the risk: your one R in dollars, your daily loss "
                                      "limit, and your maximum number of trades. Then you're ready, five minutes "
                                      "early, and calm."),
                 ]),
            dict(id="prepare", chapter="Make it easy to follow", kind="cards", heading="Make it easy to follow",
                 segs=[
                     dict(say="A routine only helps if you actually do it. Here's how to make that easier.",
                          show=None),
                     dict(say="Same time, same place, every day. Habits stick when they're tied to a fixed time.",
                          show="Same time, same place, every day"),
                     dict(say="Keep it short. Twenty to thirty minutes is plenty. A two hour routine won't last a "
                              "week.", show="Short: 20 to 30 minutes"),
                     dict(say="Use a printed or saved checklist, and tick each step. Don't trust your memory.",
                          show="Tick a checklist, don't trust memory"),
                     dict(say="Remove temptations. Close chats and social media during the session, and put your "
                              "phone away.", show="Close chats, put the phone away"),
                     dict(say="And set one rule you never skip: no trades until the routine is done.",
                          show="No routine, no trades"),
                 ]),
            dict(id="insession", chapter="In-session rules", kind="cards", heading="In-session rules", segs=[
                dict(say="Now, during the session. Keep the rules few and clear. Here's an example set.", show=None),
                dict(say="Only trade setups from today's written plan. Anything else is a no.",
                     show="Only setups from today's plan"),
                dict(say="Place the stop and target as real orders the moment you enter.",
                     show="Stop and target placed at entry"),
                dict(say="A maximum number of trades, for example three, and your daily loss limit.",
                     show="Max trades + daily loss limit"),
                dict(say="After any loss, a short cool-down away from the screen before the next trade, as in the "
                         "FOMO and revenge trading lesson.", show="Cool-down after every loss"),
                dict(say="And a fixed trading window. When it ends, you're done, even if nothing happened.",
                     show="A fixed window, then stop"),
                dict(say="Write these rules on the same page as today's plan, and keep it in front of you. A rule "
                         "you can see is much easier to follow than one you have to remember.",
                     show="Keep the rules where you can see them"),
            ]),
            dict(id="pretrade", chapter="The pre-trade check", kind="flow", heading="The 5-step pre-trade check",
                 nodes=[("Setup", "In today's plan?"), ("Level", "At my level?"), ("Stop", "Where am I wrong?"),
                        ("Size", "1R, no more"), ("State", "Calm right now?")],
                 segs=[
                     dict(upto=0, say="Before every single trade, run a five step check. It takes about thirty "
                                      "seconds. One: is this setup in today's plan?"),
                     dict(upto=1, say="Two: is price at one of my marked levels, or is it in the middle of nowhere?"),
                     dict(upto=2, say="Three: where is my stop? Where does the chart say I'm wrong?"),
                     dict(upto=3, say="Four: is the size right, so that the stop costs exactly one R and no more?"),
                     dict(upto=4, say="Five: am I calm? Or am I rushing, angry, or trying to make something back?"),
                     dict(upto=4, note="Five yes answers = you may trade. One no = skip it.",
                          say="Five yes answers, and you may take the trade. One no, and you skip it. No arguing "
                              "with the checklist."),
                 ]),
            dict(id="session", chapter="A disciplined session", kind="pattern", heading="A session, by the routine",
                 noise=0.02,
                 path=[[0, 0.40], [2, 0.48], [4, 0.36], [6, 0.47], [8, 0.38], [10, 0.475], [13, 0.60], [15, 0.49],
                       [18, 0.66], [20, 0.62], [22, 0.66], [24, 0.60], [26, 0.665], [28, 0.61], [30, 0.64]],
                 marks=[dict(kind="hline", y=0.48, label="PLANNED LEVEL", color="level", phase=1),
                        dict(kind="text", x=5, y=0.28, text="no setup: wait", color="muted", size=22, phase=2),
                        dict(kind="arrow", at=15, where="low", text="planned retest: trade", dx=3, dy=-0.2,
                             color="target", phase=3),
                        dict(kind="zone", y0=0.60, y1=0.67, x0=20, x1=30, color="muted", phase=4),
                        dict(kind="text", x=25, y=0.75, text="choppy: no trades", color="muted", size=22, phase=4)],
                 segs=[
                     dict(upto=1, phase=1, say="Here's what a session can look like when you follow the routine. This "
                                               "is an illustrative example. Before the open, you marked this level."),
                     dict(upto=11, phase=2, say="Early on, price chops around below the level. It's tempting, but none "
                                                "of it is your setup. So you wait."),
                     dict(upto=19, phase=3, say="Then price breaks out and comes back to retest the level. That's in "
                                                "your plan. You run the five step check, and take the trade with a "
                                                "normal size."),
                     dict(upto=31, phase=4, say="Later, price goes sideways in a tight, messy range. No planned setup, "
                                                "so no trades. When your window ends, you close the platform."),
                     dict(upto=31, phase=4, say="One trade, taken by the plan. It could just as easily have been a "
                                                "normal loss. Either way, it was a good session, because you followed "
                                                "the routine."),
                 ]),
            dict(id="shutdown", chapter="The shut-down routine", kind="flow", heading="The shut-down routine",
                 nodes=[("Flat", "No open trades"), ("Record", "Journal in R"), ("Score", "Rules followed?"),
                        ("Prepare", "Notes for tomorrow"), ("Switch off", "Leave the screen")],
                 segs=[
                     dict(upto=0, say="After the session, end every day the same way. First, check you're flat: no "
                                      "open trades or forgotten orders, unless your plan says to hold."),
                     dict(upto=1, say="Record every trade in your journal, in R, with a screenshot, as in the "
                                      "journal lesson."),
                     dict(upto=2, say="Score your discipline. For each rule, a simple yes or no: did I follow it today?"),
                     dict(upto=3, say="Write one note for tomorrow, like a level to watch, or one habit to focus on."),
                     dict(upto=4, say="Then switch off. Close the charts and do something else. Replaying trades all "
                                      "evening doesn't help."),
                     dict(upto=4, note="Flat \u2192 record \u2192 score \u2192 prepare \u2192 switch off.",
                          say="Ending the day on purpose helps you start the next one fresh, whatever today's "
                              "result was."),
                 ]),
            dict(id="scorecard", chapter="A discipline scorecard", kind="compare", fixed=True,
                 heading="Example scorecard: 5 rules a day", cols=["Day", "Rules followed", "Note"],
                 rows=[["Monday", "5 of 5", "Clean day"], ["Tuesday", "5 of 5", "No setup, no trades"],
                       ["Wednesday", "3 of 5", "Skipped routine, extra trade"], ["Thursday", "4 of 5", "Late review"],
                       ["Friday", "5 of 5", "Clean day"], ["Week", "22 of 25 = 88%", "Focus: never skip the routine"]],
                 segs=[
                     dict(rows=0, say="Here's an example discipline scorecard, with example numbers. Five rules, "
                                      "scored yes or no every day: routine done, only planned setups, stops at entry, "
                                      "within the limits, and review done."),
                     dict(rows=2, say="Monday and Tuesday, five out of five. On Tuesday there was no setup at all, so "
                                      "no trades. That still counts as a perfect day."),
                     dict(rows=3, say="Wednesday, three out of five. The routine was skipped, and an extra trade was "
                                      "taken outside the plan."),
                     dict(rows=4, say="Thursday, four out of five, because the review was done late."),
                     dict(rows=5, say="Friday, five out of five again."),
                     dict(rows=6, say="That's twenty two out of twenty five, or eighty eight percent for the week. And "
                                      "the note shows the pattern: the bad day started with a skipped routine."),
                     dict(rows=6, say="Notice that the scorecard says nothing about profit. You can't control the "
                                      "result of one trade, but you can control this number."),
                 ]),
            dict(id="slips", chapter="When discipline slips", kind="cards", heading="When discipline slips", segs=[
                dict(say="Everyone has days when the routine breaks. Here's how to handle them.", show=None),
                dict(say="First, be kind to yourself. One bad day doesn't undo weeks of good habits. Beating "
                         "yourself up often leads to more rule breaks.", show="Be kind: one bad day isn't failure"),
                dict(say="Look for the cause, not just the mistake. Were you tired, rushed, or did you skip the "
                         "routine?", show="Find the cause, not just the mistake"),
                dict(say="If a rule keeps breaking, make it easier to follow. For example, use automatic bracket "
                         "orders instead of placing the stop by hand.", show="Make the broken rule easier"),
                dict(say="If the slips keep coming, trade smaller or go back to a demo account for a while, until "
                         "the routine is solid again.", show="Smaller size or demo until it's solid"),
                dict(say="And restart with the next session. Every day is a fresh scorecard.",
                     show="Next session = a fresh scorecard"),
            ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common routine mistakes.", show=None),
                dict(say="One: a routine that's too long or too complicated, so it's dropped after a week.",
                     show="1. Too long to keep up"),
                dict(say="Two: keeping the routine only in your head.", show="2. Not written down"),
                dict(say="Three: only following it on good days, and skipping it when you're tired, which is when "
                         "you need it most.", show="3. Skipping it on bad days"),
                dict(say="Four: judging discipline by profit. A winning day with broken rules is not a good day.",
                     show="4. Judging discipline by profit"),
                dict(say="Five: changing the whole routine after one bad week, instead of fixing one step.",
                     show="5. Changing everything at once"),
                dict(say="And six: no shut-down routine, so trading spills into the whole evening.",
                     show="6. No clear end to the day"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="No setup appeared, so you took no trades. Did you follow your discipline?",
                          options=["No, you wasted the day", "Yes, waiting is discipline", "Only if you profit"],
                          answer=1, tag="DISCIPLINE"),
                     dict(text="Your scorecard: 22 of 25 rules followed this week. What percentage is that?",
                          options=["78%", "88%", "92%"], answer=1, tag="SCORECARD"),
                     dict(text="One answer in your pre-trade check is 'no'. What should you do?",
                          options=["Take it at half size", "Skip the trade", "Take it if it looks good"], answer=1,
                          tag="PRE-TRADE CHECK"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. No setup appeared today, so you took no trades. Did you follow "
                             "your discipline? A, no, you wasted the day. B, yes, waiting is discipline. Or C, only if "
                             "you make a profit.",
                          "The answer is B, yes, waiting is discipline.",
                          "Discipline means doing what your plan says. When the plan says no setup, no trade, then "
                          "a day with no trades is a perfect day.") +
                       _q(1, "Question two. Your scorecard shows twenty two out of twenty five rules followed this "
                             "week. What percentage is that? A, seventy eight percent. B, eighty eight percent. Or C, "
                             "ninety two percent.",
                          "The answer is B, eighty eight percent.",
                          "Twenty two divided by twenty five is zero point eight eight, or eighty eight percent.") +
                       _q(2, "Question three. One answer in your five step pre-trade check is no. What should you do? "
                             "A, take it at half size. B, skip the trade. Or C, take it if it looks good.",
                          "The answer is B, skip the trade.",
                          "The check only works if a single no means no trade. Another setup will come.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Discipline means doing what your written plan says, including waiting and not trading.",
                     show="Discipline = following the written plan"),
                dict(say="It's built with routines and simple rules, not willpower.",
                     show="Routines beat willpower"),
                dict(say="Before the session: check yourself, the news, your levels, your plan and your risk.",
                     show="Before: you, news, levels, plan, risk"),
                dict(say="During: only planned setups, and the five step check before every trade. After: record, "
                         "score, prepare and switch off.", show="During: 5-step check. After: shut down."),
                dict(say="Score your discipline, not your profit, and when it slips, fix one cause at a time.",
                     show="Score the process, fix one thing"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next risk lesson, we'll look at prop-firm evaluations: how they work, how payouts "
                         "and consistency rules affect your risk, and what to watch out for.",
                     show="Next: Prop-Firm Evaluations and Payouts"),
                dict(say="All the risk lessons are in the Risk and Trading Psychology playlist.",
                     show="Playlist: Risk & Trading Psychology"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-14
    "c14_when_to_stop_trading": dict(
        code="C-14", track="C", topics=[415], playlist=RISK,
        title="When to Stop Trading",
        titles=["When to Stop Trading: Daily Loss Limits, Losing Streaks and Knowing When to Step Back",
                "5 Stop-Trading Rules Every Beginner Should Write Down (Risk Management)",
                "When Should You Stop Trading for the Day, for a While, or Step Away? An Honest Guide"],
        thumb=("WHEN TO", "STOP", "TRADING"), thumb_tag="RISK LESSON 14",
        thumb_setup="fakeout", panel_tag="RISK\nlesson 14",
        level="Risk & Trading Psychology - lesson 14", seo_setup=None,
        extra_tags=["when to stop trading", "daily loss limit", "stop trading for the day",
                    "three losses in a row rule", "trading break", "trading psychology", "taking a break from trading",
                    "risk management for beginners", "trading and mental health"],
        hashtags=["#riskmanagement", "#tradingpsychology", "#tradingforbeginners", "#daytrading"],
        summary=("Lesson 14 of Risk & Trading Psychology. Learn when to stop trading: for the day, for a while, "
                 "or stepping away for longer. Write five concrete stop rules - a daily loss limit, losses in a "
                 "row, your emotional state, rule breaks and big news - and see with example numbers why capping a "
                 "bad day matters. Then build a return plan, and an honest word on what to do if trading is "
                 "hurting your finances or wellbeing. Education only. Includes a practice quiz."),
        objectives=["Why stopping is a trading skill, not a failure",
                    "Three kinds of stopping: today, a while, stepping away",
                    "A daily loss limit and why capping bad days matters",
                    "Stop rules: losses in a row, your state, rule breaks, news",
                    "Stepping back, and a written return plan",
                    "When trading hurts you, mistakes, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.006,
                 heading="An example trading day, in R",
                 path=[[0, 0.60], [3, 0.62], [5, 0.52], [8, 0.54], [10, 0.44], [13, 0.46], [15, 0.36], [17, 0.37],
                       [26, 0.37]],
                 marks=[dict(kind="hline", y=0.60, label="START: 0R", color="muted", dashed=True, phase=1),
                        dict(kind="hline", y=0.36, label="DAILY LIMIT -3R", color="stop", phase=1),
                        dict(kind="point", at=5, where="low", label="loss 1", circle=False, color="down", phase=2),
                        dict(kind="point", at=10, where="low", label="loss 2", circle=False, color="down", phase=2),
                        dict(kind="point", at=15, where="low", label="loss 3", circle=False, color="down", phase=2),
                        dict(kind="text", x=21.5, y=0.45, text="stopped: no more trades", color="accent", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=1, phase=1, say="This is an illustrative example of one trading day, measured in R. You "
                                               "start at zero, and your written daily loss limit is minus three R."),
                     dict(upto=16, phase=2, say="The first trade loses. Then the second. Then the third. Each one was a "
                                                "normal, planned loss. But now you're at your limit."),
                     dict(upto=27, phase=3, say="And you stop. No last trade, no trying to win it back. The line stays "
                                                "flat for the rest of the day."),
                     dict(upto=27, phase=3, say="Knowing when to stop is one of the most important skills in trading. "
                                                "In this lesson, you'll write clear stop rules, for the day, for a "
                                                "while, and for stepping away, and learn how to come back well."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, why stopping is a skill, and the three kinds of stopping.",
                     show="Stopping is a skill: three kinds"),
                dict(say="Then the daily loss limit, and why capping a bad day matters so much, with example "
                         "numbers.", show="Daily loss limits, with example numbers"),
                dict(say="Next, four more stop rules: losses in a row, your state, rule breaks, and big news.",
                     show="Losses in a row, state, rule breaks, news"),
                dict(say="Then how to step back for a while, and a written plan for coming back.",
                     show="Stepping back, and a return plan"),
                dict(say="Finally, an honest word on when trading hurts you, the common mistakes, and a quiz.",
                     show="When trading hurts, mistakes, and a quiz"),
            ]),
            dict(id="skill", chapter="Stopping is a skill", kind="cards", heading="Stopping is a skill", segs=[
                dict(say="Let's start with a mindset shift.", show=None),
                dict(say="Many traders see stopping as giving up. In fact, it's one of the main ways good traders "
                         "protect their capital.", show="Stopping protects your capital"),
                dict(say="Most really bad days don't come from one trade. They come from the trades after things "
                         "started going wrong.", show="Bad days grow AFTER things go wrong"),
                dict(say="The problem is that the moment you most need to stop is the moment it's hardest to "
                         "decide. You're frustrated, and you want it back.", show="Hardest to decide when it matters"),
                dict(say="So you decide in advance. You write your stop rules while you're calm, and in the moment, "
                         "you just follow them.", show="Decide in advance, follow in the moment"),
                dict(say="A stop rule is like a stop-loss for your whole day, or your whole account.",
                     show="A stop-loss for your day"),
            ]),
            dict(id="kinds", chapter="Three kinds of stopping", kind="compare", heading="Three kinds of stopping",
                 cols=["", "For the day", "For a while", "Stepping away"],
                 rows=[["Typical trigger", "Daily limit, losses in a row", "Deep drawdown, many slips",
                        "It's hurting money or life"],
                       ["How long", "Until the next session", "Days or weeks", "As long as you need"],
                       ["What you do", "Close the platform, review", "Rest, review, demo trade",
                        "Step away, talk to someone"],
                       ["Coming back", "Normal routine tomorrow", "A written return plan", "Only if it's right for you"]],
                 segs=[
                     dict(rows=0, say="There are three kinds of stopping. Each one has its own triggers, and its own "
                                      "way back."),
                     dict(rows=1, say="Stopping for the day happens when a daily rule is hit. Stopping for a while "
                                      "comes after a deep drawdown, or many slips in a row. Stepping away is for "
                                      "when trading is hurting your money or your life."),
                     dict(rows=2, say="How long? Until the next session. A few days or weeks. Or as long as you "
                                      "need."),
                     dict(rows=3, say="What you do: close the platform and review. Rest, review and trade on demo. Or "
                                      "step away, and talk to someone you trust."),
                     dict(rows=4, say="And coming back: your normal routine tomorrow. A written return plan. Or only "
                                      "if and when it's truly right for you. We'll go through each one."),
                 ]),
            dict(id="daily", chapter="Rule 1: daily loss limit", kind="compare", fixed=True,
                 heading="Example daily and weekly limits", cols=["", "Example numbers"],
                 rows=[["Account", "$10,000"], ["Risk per trade, 1%", "$100 = 1R"],
                       ["Daily loss limit", "3R = $300 = 3%"], ["Weekly loss limit", "6R = $600 = 6%"],
                       ["When a limit is hit", "Stop for the day, or the week"]],
                 segs=[
                     dict(rows=0, say="Rule one is the daily loss limit, from the loss limits lesson. Here's an "
                                      "example, with example numbers, not advice."),
                     dict(rows=1, say="The account is ten thousand dollars."),
                     dict(rows=2, say="You risk one percent per trade, one hundred dollars. That's your one R."),
                     dict(rows=3, say="Your daily loss limit is three R, three hundred dollars, or three percent of "
                                      "the account."),
                     dict(rows=4, say="Many traders add a weekly limit too. Here, six R, or six hundred dollars."),
                     dict(rows=5, say="When a limit is hit, you're done. For the day, or for the rest of the week. It "
                                      "doesn't matter how good the next setup looks."),
                 ]),
            dict(id="cap", chapter="Why capping a day matters", kind="compare", fixed=True,
                 heading="One bad day, two endings", cols=["", "Stopped at \u22123R", "Kept going to \u22128R"],
                 rows=[["The day's loss", "\u22123R = \u2212$300", "\u22128R = \u2212$800"],
                       ["Account after, from $10,000", "$9,700", "$9,200"],
                       ["Trades to win it back at +0.2R", "About 15", "About 40"]],
                 segs=[
                     dict(rows=0, say="Why does the cap matter so much? Compare two endings to the same bad day. "
                                      "Example numbers, with one R equal to one hundred dollars."),
                     dict(rows=1, say="The first trader stops at the limit, minus three R, three hundred dollars. The "
                                      "second keeps going, and ends at minus eight R, eight hundred dollars."),
                     dict(rows=2, say="From ten thousand dollars, that's nine thousand seven hundred, versus nine "
                                      "thousand two hundred."),
                     dict(rows=3, say="Now say the strategy makes plus zero point two R per trade on average. Winning "
                                      "back three R takes about fifteen trades. Winning back eight R takes about forty."),
                     dict(rows=3, say="That's weeks of good trading, lost in one afternoon. The daily limit doesn't "
                                      "stop you having bad days. It stops a bad day from becoming a bad month."),
                 ]),
            dict(id="streak", chapter="Rule 2: losses in a row", kind="cards", heading="Rule 2: losses in a row",
                 segs=[
                     dict(say="Rule two is about losses in a row.", show=None),
                     dict(say="A common example rule: after three losing trades in a row, you stop for the day, even "
                              "if you haven't reached your daily limit.", show="3 losses in a row = done for today"),
                     dict(say="Why? By the third loss, frustration is usually building, and the next decision is more "
                              "likely to come from that feeling than from your plan.", show="Frustration builds with each loss"),
                     dict(say="Three losses in a row can also mean today's market doesn't suit your setups. Maybe it's "
                              "choppy, or unusually fast.", show="Today's market may not suit you"),
                     dict(say="As the losing streaks lesson showed, streaks are normal. Stopping isn't saying your "
                              "strategy is broken. It's just saying: not today.", show="Not 'broken', just 'not today'"),
                 ]),
            dict(id="state", chapter="Rule 3: your state", kind="cards", heading="Rule 3: your state", segs=[
                dict(say="Rule three is about you. You are part of your trading system.", show=None),
                dict(say="Each morning, score your sleep, your mood and your focus from one to five, as part of your "
                         "routine.", show="Score sleep, mood, focus: 1 to 5"),
                dict(say="An example rule: if any score is two or lower, no live trading today. If any score is "
                         "three, trade half size.", show="Any 2 or lower: no live trades (example)"),
                dict(say="The same applies during the session. If you notice you're angry, rushed, or can't stop "
                         "thinking about the last trade, that's a stop signal.", show="Angry or rushed mid-session? Stop."),
                dict(say="Being tired, unwell, or dealing with stress at home affects everyone's decisions. "
                         "Noticing it isn't weakness. It's good risk management.", show="Noticing it is risk management"),
            ]),
            dict(id="rulebreak", chapter="Rule 4: rule breaks", kind="cards", heading="Rule 4: rule breaks", segs=[
                dict(say="Rule four: when you break one of your own rules, you stop.", show=None),
                dict(say="For example, you moved a stop, entered without your checklist, or took a trade that wasn't "
                         "in the plan.", show="Moved a stop? Skipped the check?"),
                dict(say="One rule break often leads to the next. Once the first rule is gone, the others feel "
                         "easier to break too.", show="One break often leads to the next"),
                dict(say="So the rule is simple: one broken rule, and you're done for the session. Even if the trade "
                         "won.", show="One broken rule = session over"),
                dict(say="Then, in your review, write down what happened just before the break. That's usually where "
                         "the real fix is.", show="Review what happened just before"),
            ]),
            dict(id="news", chapter="Rule 5: big news", kind="cards", heading="Rule 5: big news", segs=[
                dict(say="Rule five is about big news.", show=None),
                dict(say="Some scheduled events, like interest rate decisions and major economic reports, can make "
                         "prices jump in seconds.", show="Big scheduled events can move price fast"),
                dict(say="Around them, spreads can widen, and stops can fill well past your price. Your planned one "
                         "R loss can become much bigger.", show="Wider spreads, stops can slip"),
                dict(say="An example rule: no new trades from fifteen minutes before a big event until fifteen "
                         "minutes after it. Check an economic calendar in your morning routine.",
                     show="No new trades around big events (example)"),
                dict(say="And for sudden, unscheduled shocks, when the market goes wild and you don't know why, "
                         "the simplest rule is: step aside until it calms down.", show="Sudden shock? Step aside."),
            ]),
            dict(id="card", chapter="Your stop-rules card", kind="compare", heading="Your stop-rules card",
                 cols=["Stop rule", "Example trigger", "Action"],
                 rows=[["Daily loss limit", "Down 3R today", "Done for today"],
                       ["Losses in a row", "3 losses in a row", "Done for today"],
                       ["Your state", "Any score of 2 or lower", "No live trades today"],
                       ["Rule break", "Any broken rule", "Session over, then review"],
                       ["Big news", "A big event is close", "No new trades around it"]],
                 segs=[
                     dict(rows=0, say="Put all five rules on one card, and keep it next to your screen. Here's an "
                                      "example."),
                     dict(rows=1, say="Daily loss limit: down three R today, and you're done."),
                     dict(rows=2, say="Losses in a row: three in a row, and you're done."),
                     dict(rows=3, say="Your state: any morning score of two or lower, no live trades today."),
                     dict(rows=4, say="Rule break: any broken rule ends the session, followed by a review."),
                     dict(rows=5, say="Big news: no new trades around big scheduled events. Your numbers may differ. "
                                      "What matters is that they're written down before you need them."),
                 ]),
            dict(id="awhile", chapter="Stepping back for a while", kind="cards", heading="Stepping back for a while",
                 segs=[
                     dict(say="Sometimes one day off isn't enough.", show=None),
                     dict(say="Signs that you need a longer break: you've reached the bottom step of your drawdown "
                              "ladder, from the losing streaks lesson.", show="Bottom of your drawdown ladder"),
                     dict(say="Or you've broken rules on several days in a row, or every session feels like a "
                              "fight.", show="Rule breaks on several days"),
                     dict(say="Or life outside trading needs your attention: health, family, work or money stress.",
                          show="Life outside trading needs you"),
                     dict(say="A break isn't the end of your progress. Rest, review your journal, and practice on a "
                              "demo account, so your skills stay sharp without risking money.",
                          show="Rest, review, practice on demo"),
                 ]),
            dict(id="return", chapter="Your return plan", kind="flow", heading="A written return plan",
                 nodes=[("Rest", "Real time off"), ("Review", "Find the cause"), ("Demo", "Prove the routine"),
                        ("Small", "Smallest size"), ("Normal", "Step up slowly")],
                 segs=[
                     dict(upto=0, say="Before you start a break, write how you'll come back. Step one: rest. Real time "
                                      "away from the charts."),
                     dict(upto=1, say="Step two: review. Go through your journal and find the main cause. Was it the "
                                      "strategy, the market, your rules, or your state?"),
                     dict(upto=2, say="Step three: demo. Trade on a demo account until you've followed your routine "
                                      "for a set number of sessions, for example ten."),
                     dict(upto=3, say="Step four: return with your smallest size, so mistakes are cheap while you "
                                      "settle back in."),
                     dict(upto=4, say="Step five: step up slowly, one level at a time, only while the scorecard stays "
                                      "good."),
                     dict(upto=4, note="Rest \u2192 review \u2192 demo \u2192 small \u2192 normal.",
                          say="Coming back slowly can feel frustrating. But it's much cheaper than coming back too "
                              "fast and repeating the same mistakes."),
                 ]),
            dict(id="hurts", chapter="When trading hurts you", kind="cards", heading="When trading hurts you",
                 segs=[
                     dict(say="Now an honest and important part of this lesson.", show=None),
                     dict(say="Sometimes trading stops being a skill you're learning, and starts hurting your money, "
                              "your sleep, your mood, or your relationships.", show="When it hurts money, sleep or mood"),
                     dict(say="Some signs: trading with money meant for bills, borrowing to trade, hiding losses from "
                              "people close to you, or feeling you can't stop.", show="Bill money, borrowing, hiding, can't stop"),
                     dict(say="If any of that sounds familiar, stepping back and talking to someone you trust is a "
                              "strength, not a weakness.", show="Talking to someone is a strength"),
                     dict(say="Many places also have free, confidential support for money worries and for feeling "
                              "out of control, and a qualified professional can help.",
                          show="Free, confidential support exists"),
                     dict(say="And stepping away from trading for good is a valid choice too. Your wellbeing matters "
                              "far more than any trade.", show="Your wellbeing comes first"),
                 ]),
            dict(id="mistakes", chapter="Common mistakes", kind="cards", heading="Common mistakes", segs=[
                dict(say="Here are the most common mistakes with stop rules.", show=None),
                dict(say="One: having no written stop rules, and deciding in the moment.",
                     show="1. No written stop rules"),
                dict(say="Two: one last trade after the limit is hit, to finish the day green.",
                     show="2. 'Just one more trade'"),
                dict(say="Three: moving the limit on a bad day. A limit that moves isn't a limit.",
                     show="3. Moving the limit on a bad day"),
                dict(say="Four: trading through big news without a plan.", show="4. Trading big news with no plan"),
                dict(say="Five: ignoring how you feel, because you think you should be able to push through.",
                     show="5. Ignoring your own state"),
                dict(say="And six: coming back from a break at full size straight away.",
                     show="6. Full size right after a break"),
            ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You're down 3R today, at your limit. A great setup appears. What do you do?",
                          options=["Take it at half size", "Stop for the day", "Take it to win back"], answer=1,
                          tag="DAILY LIMIT"),
                     dict(text="1R = $100 and your daily limit is 3R. What is the limit in dollars?",
                          options=["$100", "$300", "$3,000"], answer=1, tag="IN DOLLARS"),
                     dict(text="You slept badly and feel upset. Your rule: any score of 2 or lower. What fits?",
                          options=["Trade normal size", "No live trades today", "Trade bigger to finish early"],
                          answer=1, tag="YOUR STATE"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You're down three R today, right at your daily limit. Then a "
                             "great setup appears. What do you do? A, take it at half size. B, stop for the day. Or C, "
                             "take it to win back the loss.",
                          "The answer is B, stop for the day.",
                          "A limit only works if it's never moved. The setup may be great, but there will be others "
                          "tomorrow, and your capital is protected.") +
                       _q(1, "Question two. One R is one hundred dollars, and your daily limit is three R. What is "
                             "the limit in dollars? A, one hundred dollars. B, three hundred dollars. Or C, three "
                             "thousand dollars.",
                          "The answer is B, three hundred dollars.",
                          "Three times one hundred dollars is three hundred dollars, or three percent of a ten "
                          "thousand dollar account.") +
                       _q(2, "Question three. You slept badly and feel upset, so you score yourself a two. Your rule "
                             "says: any score of two or lower. What fits? A, trade normal size. B, no live trades "
                             "today. Or C, trade bigger to finish early.",
                          "The answer is B, no live trades today.",
                          "Your state is part of your trading system. On a low day, the kind and sensible choice is "
                          "to rest, or practice on demo.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Stopping is a skill. Decide your stop rules while you're calm, and follow them in the "
                         "moment.", show="Decide calmly, follow in the moment"),
                dict(say="A daily loss limit stops a bad day from becoming a bad month.",
                     show="Daily limit: cap the bad days"),
                dict(say="Also stop after losses in a row, on low-state days, after any rule break, and around big "
                         "news.", show="Streaks, state, rule breaks, news"),
                dict(say="For longer breaks, write a return plan: rest, review, demo, small, then normal.",
                     show="Rest \u2192 review \u2192 demo \u2192 small \u2192 normal"),
                dict(say="And if trading is hurting your money or wellbeing, step back and talk to someone you "
                         "trust. That's a strength.", show="Your wellbeing comes first"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="Next in this track, we start a new playlist, the Pro Lab, with manual, automated and "
                         "forward testing: how to test a strategy honestly before you risk money on it.",
                     show="Next: Manual, Automated and Forward Testing"),
                dict(say="You'll find it in the Pro Lab: Backtesting and Algo playlist. The risk lessons stay in the "
                         "Risk and Trading Psychology playlist.", show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-15
    "c15_manual_automated_forward_testing": dict(
        code="C-15", track="C", topics=[436, 437, 438], playlist=PRO_LAB,
        title="Manual, Automated and Forward Testing",
        titles=["How to Backtest a Trading Strategy: Manual, Automated and Forward Testing Explained",
                "Backtesting for Beginners: Test Your Rules on Past Charts Honestly (Pro Lab 1)",
                "Manual vs Automated Backtesting, and Why You Still Need a Forward Test"],
        thumb=("HOW TO", "BACKTEST", "HONESTLY"), thumb_tag="PRO LAB 1",
        thumb_setup="breakout_retest", panel_tag="PRO LAB\nlesson 1",
        level="Pro Lab: Backtesting & Algo - lesson 1", seo_setup="breakout_retest",
        extra_tags=["how to backtest a trading strategy", "manual backtesting", "automated backtesting",
                    "forward testing", "paper trading", "look ahead bias", "survivorship bias",
                    "backtesting for beginners", "trading strategy testing"],
        hashtags=["#backtesting", "#tradingstrategy", "#algotrading", "#tradingforbeginners"],
        summary=("Lesson 1 of the Pro Lab: Backtesting & Algo playlist. Learn how to test a trading rule set "
                 "honestly on past charts: writing rules you can test, a bar-by-bar manual backtest, recording "
                 "results in R with costs included, and two traps that make tests look better than reality - "
                 "look-ahead bias and survivorship bias. Then compare manual and automated backtests, and see why "
                 "a forward test on new data comes next. Example numbers only, not financial advice."),
        objectives=["What a backtest is, and what it can't tell you",
                    "How to write rules that can be tested",
                    "A manual backtest, bar by bar",
                    "Recording results in R, with costs included",
                    "Look-ahead and survivorship bias",
                    "Automated and forward testing, plus a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", heading="Ask the past first", noise=0.02,
                 path=[[0, 0.40], [3, 0.50], [6, 0.38], [9, 0.50], [12, 0.39], [15, 0.51], [17, 0.58], [19, 0.52],
                       [23, 0.70], [25, 0.66], [28, 0.74], [30, 0.72]],
                 marks=[dict(kind="hline", y=0.51, label="RANGE HIGH", color="level", phase=1),
                        dict(kind="point", at=19, where="low", label="rule: buy the retest", color="entry", phase=2),
                        dict(kind="text", x=25, y=0.84, text="one example, from the past", color="accent", size=22,
                             phase=3)],
                 segs=[
                     dict(upto=16, phase=1, say="You have a trading idea. Maybe it's buying the retest of a range "
                                                "high. Before you risk real money, there's a question worth asking: "
                                                "what would have happened in the past?"),
                     dict(upto=20, phase=2, say="This chart is an illustrative example from made-up past data. Your "
                                                "rule says: buy when price comes back to the range high."),
                     dict(upto=31, phase=3, say="Here it worked. But one example proves nothing. You'd need to find "
                                                "every time this happened, including the losers, and count them "
                                                "honestly."),
                     dict(upto=31, phase=3, say="That's called backtesting. In this lesson you'll learn three ways to "
                                                "test a strategy, manual, automated and forward testing, and the "
                                                "traps that make a test look better than it really is."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what a backtest is, and just as important, what it can't tell you.",
                     show="What a backtest is, and isn't"),
                dict(say="Then how to write rules that can actually be tested.", show="Rules you can test"),
                dict(say="Next, a manual backtest, bar by bar, and how to record the results in R with costs.",
                     show="A manual backtest, recorded in R"),
                dict(say="Then two traps: look-ahead bias and survivorship bias.",
                     show="Look-ahead and survivorship bias"),
                dict(say="Finally, automated testing, forward testing, a testing roadmap, and a quiz.",
                     show="Automated and forward tests, and a quiz"),
            ]),
            dict(id="welcome", chapter="Welcome to the Pro Lab", kind="cards", heading="Welcome to the Pro Lab",
                 segs=[
                     dict(say="Welcome to the Pro Lab, the backtesting and algo section of the ShinobiMaster Trading "
                              "Academy.", show=None),
                     dict(say="Here we move from what a setup looks like, to how well it has really worked, measured "
                              "with numbers.", show="From 'looks good' to 'measured'"),
                     dict(say="Over the coming lessons, we'll cover testing methods, the key statistics, the biases "
                              "that fool traders, and later, simple automated rules.",
                          show="Testing, statistics, biases, automation"),
                     dict(say="You don't need to be a programmer to start. Today's main method needs only a chart and "
                              "a spreadsheet.", show="No coding needed to start"),
                     dict(say="And one honest promise. Testing can't predict the future. It helps you avoid trading "
                              "ideas that never worked, and it shows you what normal looks like.",
                          show="Testing can't predict the future"),
                 ]),
            dict(id="whatis", chapter="What is a backtest?", kind="cards", heading="What is a backtest?", segs=[
                dict(say="So, what exactly is a backtest?", show=None),
                dict(say="A backtest means applying a fixed set of trading rules to past price data, and recording "
                         "every trade those rules would have taken.", show="BACKTEST: fixed rules on past data"),
                dict(say="The result is a list of trades, and statistics like your win rate, your average win and "
                         "loss in R, and your expectancy.", show="Result: a trade list and statistics"),
                dict(say="It shows you how the rules behaved in the past: how long the losing streaks were, and how "
                         "deep the drawdowns went.", show="Shows streaks and drawdowns"),
                dict(say="What it can't do is promise the future. Markets change. A backtest is evidence about the "
                         "past, not a forecast.", show="Evidence, not a promise"),
                dict(say="And a backtest is only as honest as the person running it. Most of this lesson is about "
                         "keeping it honest.", show="Only as honest as the tester"),
            ]),
            dict(id="rules", chapter="Rules you can test", kind="compare", heading="Vague rules vs testable rules",
                 cols=["", "Vague", "Testable (example)"],
                 rows=[["Entry", "Buy when it looks strong", "First retest after a close above range high"],
                       ["Stop", "Somewhere below", "Just below the retest candle's low"],
                       ["Target", "When it feels right", "A fixed 2R target"],
                       ["When", "Whenever I'm free", "Only in my chosen session window"],
                       ["Size", "Depends on my mood", "Always 1R per trade"]],
                 segs=[
                     dict(rows=0, say="Before you can test anything, you need rules that are exact. If two people "
                                      "followed them, they should take the same trades."),
                     dict(rows=1, say="Entry. Buy when it looks strong can't be tested. The first retest after a "
                                      "candle closes above the range high can."),
                     dict(rows=2, say="Stop. Not somewhere below, but a clear place, like just below the retest "
                                      "candle's low."),
                     dict(rows=3, say="Target. Not when it feels right, but a fixed rule, like two R, or a clear "
                                      "trailing stop rule."),
                     dict(rows=4, say="When. Which session or hours you trade, so the test matches real life."),
                     dict(rows=5, say="And size. Always the same risk, like one R per trade, so results can be "
                                      "compared. Write all of it down before you look at a single past chart."),
                 ]),
            dict(id="manual", chapter="The manual backtest", kind="flow", heading="A manual backtest",
                 nodes=[("Choose", "Market and dates"), ("Hide", "Hide the future"), ("Step", "Bar by bar"),
                        ("Record", "Every trade, in R"), ("Repeat", "50 to 100+ trades")],
                 segs=[
                     dict(upto=0, say="The simplest method is a manual backtest. You do it by hand, on a chart. First, "
                                      "choose the market, the timeframe and a range of past dates."),
                     dict(upto=1, say="Scroll back to the start date, and hide everything to the right. Many charting "
                                      "platforms have a replay mode for this. Check your platform's features."),
                     dict(upto=2, say="Move forward one candle at a time. At each candle, ask only: do my rules say "
                                      "anything right now?"),
                     dict(upto=3, say="When the rules give a trade, write down the entry, stop and target before you "
                                      "move on. Then step forward and record the result in R."),
                     dict(upto=4, say="Repeat until you have a decent sample. Many traders aim for at least fifty to "
                                      "one hundred trades, and more is better."),
                     dict(upto=4, note="Choose \u2192 hide \u2192 step \u2192 record \u2192 repeat.",
                          say="It's slow, but it's valuable. You see every trade with your own eyes, and you learn "
                              "how the setup really looks, good and bad."),
                 ]),
            dict(id="barbybar", chapter="Bar by bar", kind="pattern", heading="Replay: one candle at a time",
                 noise=0.02,
                 path=[[0, 0.42], [2, 0.50], [4, 0.40], [6, 0.50], [8, 0.41], [10, 0.505], [12, 0.44], [14, 0.56],
                       [16, 0.51], [19, 0.63], [21, 0.59], [23, 0.68], [25, 0.65]],
                 marks=[dict(kind="hline", y=0.505, label="RANGE HIGH", color="level", phase=1),
                        dict(kind="point", at=14, where="high", label="close above", color="up", phase=2),
                        dict(kind="hline", y=0.53, label="ENTRY", color="entry", x0=15.6, phase=3),
                        dict(kind="hline", y=0.47, label="STOP", color="stop", x0=15.6, phase=3),
                        dict(kind="hline", y=0.65, label="TARGET 2R", color="target", x0=15.6, phase=3),
                        dict(kind="point", at=23, where="high", label="record: +2R", color="target", phase=4)],
                 segs=[
                     dict(upto=11, phase=1, say="Here's a manual backtest in action, on an illustrative example chart. "
                                                "The future is hidden. You only see what a trader would have seen at "
                                                "the time. You mark the range high."),
                     dict(upto=15, phase=2, say="You step forward. A candle closes above the range high. That's the "
                                                "signal, but the rule says wait for the retest, so no trade yet."),
                     dict(upto=17, phase=3, say="Price pulls back to the level. Now the rules give a trade. You write "
                                                "down the entry, the stop below the retest low, and a two R target, "
                                                "before you see another candle."),
                     dict(upto=24, phase=4, say="You keep stepping. Price reaches the target first. You record plus two "
                                                "R, then carry on looking for the next setup."),
                     dict(upto=24, phase=4, say="If the stop had been hit first, you'd record minus one R, just as "
                                                "carefully. Every trade the rules give goes in the list, even the ones "
                                                "you'd rather skip."),
                 ]),
            dict(id="record", chapter="Recording the results", kind="compare", fixed=True,
                 heading="Example: 20 manual test trades", cols=["", "Example numbers"],
                 rows=[["Winners", "8 of 20 = 40%, average +1.8R"], ["Losers", "12 of 20, \u22121R each"],
                       ["Total before costs", "+14.4R \u2212 12R = +2.4R"], ["Per trade before costs", "+0.12R"],
                       ["Costs at 0.05R per trade", "20 \u00d7 0.05R = \u22121R"],
                       ["After costs", "+1.4R in total, +0.07R per trade"]],
                 segs=[
                     dict(rows=0, say="Let's turn a test into numbers. Here are twenty example test trades. Example "
                                      "numbers only, and twenty is still a small sample."),
                     dict(rows=1, say="Eight were winners, a forty percent win rate, with an average win of plus one "
                                      "point eight R."),
                     dict(rows=2, say="Twelve were losers, at minus one R each."),
                     dict(rows=3, say="Eight times one point eight is plus fourteen point four R. Minus twelve R for "
                                      "the losers leaves plus two point four R."),
                     dict(rows=4, say="Divided by twenty trades, that's plus zero point one two R per trade, your "
                                      "expectancy before costs."),
                     dict(rows=5, say="Now include costs. Say fees, spread and slippage are about zero point zero five "
                                      "R per trade. Twenty trades cost one R in total."),
                     dict(rows=6, say="After costs, the result is plus one point four R, or plus zero point zero seven R "
                                      "per trade. Costs took almost half the edge. A test without costs flatters you."),
                 ]),
            dict(id="lookahead", chapter="Look-ahead bias", kind="compare", heading="Look-ahead bias: honest vs not",
                 cols=["", "Honest test", "Look-ahead bias"],
                 rows=[["Signal on a close", "Enter after the candle closes", "Enter at that candle's open"],
                       ["Day's high and low", "Known only after the day ends", "Used during the same day"],
                       ["Stop or target first?", "Unclear? Count it as a loss", "Assume the target came first"],
                       ["Peeking ahead", "Future stays hidden", "Glance right, then decide"]],
                 segs=[
                     dict(rows=0, say="Trap number one is look-ahead bias. It means using information in the test that "
                                      "you couldn't have known at the time. Here are common examples."),
                     dict(rows=1, say="A signal on a candle's close. Honestly, you can only enter after it closes. "
                                      "Entering at that same candle's open uses a close you hadn't seen yet."),
                     dict(rows=2, say="The day's high and low. They're only known when the day is over. A rule that "
                                      "uses them during the day is looking into the future."),
                     dict(rows=3, say="When one big candle touches both the stop and the target, you often can't tell "
                                      "which came first. The honest choice is to count it as a loss."),
                     dict(rows=4, say="And peeking. In a manual test, a quick glance to the right changes your "
                                      "decisions, even if you don't mean it to. Keep the future hidden."),
                     dict(rows=4, say="Look-ahead bias can make almost any rule look brilliant in a test, and then "
                                      "fail in real trading, where the future really is hidden."),
                 ]),
            dict(id="survivor", chapter="Survivorship bias", kind="cards", heading="Survivorship bias", segs=[
                dict(say="Trap number two is survivorship bias.", show=None),
                dict(say="Survivorship bias means testing only on the things that survived, and forgetting the ones "
                         "that disappeared.", show="Testing only on the survivors"),
                dict(say="For example, you test a stock strategy on companies that are listed today. But over the "
                         "years, some companies failed, or were removed from the list. They're missing from your test.",
                     show="Today's list hides the failures"),
                dict(say="That makes the past look better than it was, because the worst losers have quietly been "
                         "left out.", show="So the past looks better than it was"),
                dict(say="The same thing happens when you choose markets that you already know went up, or only "
                         "test the charts you remember.", show="Same with markets you know went up"),
                dict(say="Fixes: use data that includes the companies that were removed, where you can get it, "
                         "choose your markets before you test, and test on several markets, not just the "
                         "famous winners.", show="Choose markets first, include the losers"),
            ]),
            dict(id="auto", chapter="Manual vs automated", kind="compare", heading="Manual vs automated backtests",
                 cols=["", "Manual", "Automated"],
                 rows=[["How it works", "You step through charts by hand", "Code applies the rules to data"],
                       ["Speed", "Slow: dozens of trades a day", "Fast: thousands of trades"],
                       ["Rules", "Can involve some judgement", "Must be completely exact"],
                       ["Main strength", "You learn the setup deeply", "Large samples, many markets"],
                       ["Main risk", "Peeking and tired mistakes", "Hidden bugs, easy to over-tune"]],
                 segs=[
                     dict(rows=0, say="The second method is an automated backtest. Here's how it compares with manual "
                                      "testing."),
                     dict(rows=1, say="In a manual test, you step through charts by hand. In an automated test, a "
                                      "program, or a strategy tester in a charting platform, applies the rules to the "
                                      "data for you."),
                     dict(rows=2, say="Manual testing is slow. An automated test can run thousands of trades in "
                                      "seconds."),
                     dict(rows=3, say="Manual rules can include a little judgement. Code needs every rule to be exact, "
                                      "with no room for interpretation at all."),
                     dict(rows=4, say="Manual testing teaches you the setup deeply. Automated testing gives you large "
                                      "samples, across many markets and years."),
                     dict(rows=5, say="And the risks. Manual tests suffer from peeking and tired mistakes. Automated "
                                      "tests can hide bugs, and make it very easy to tune the rules until they fit the "
                                      "past too well. We'll look at that next lesson."),
                 ]),
            dict(id="forward", chapter="The forward test", kind="cards", heading="The forward test", segs=[
                dict(say="The third method is the forward test.", show=None),
                dict(say="A forward test means following your exact rules on new market data, as it happens, without "
                         "real money, or with a very small size.", show="FORWARD TEST: same rules, live new data"),
                dict(say="It's usually done on a demo account, which is also called paper trading. No changes to the "
                         "rules during the test.", show="Usually on demo: paper trading"),
                dict(say="Why bother, after a backtest? Because the future really is hidden, and there's no way to "
                         "peek.", show="The future is truly hidden"),
                dict(say="It also shows things a backtest can't: real fills and slippage, missed trades, and how you "
                         "feel when you have to click the button.", show="Real fills, missed trades, real feelings"),
                dict(say="A forward test takes time. Weeks or months, depending on how often your setup appears.",
                     show="It takes weeks or months"),
            ]),
            dict(id="compare_bf", chapter="Backtest vs forward", kind="compare", fixed=True,
                 heading="Example: backtest vs forward test", cols=["", "Trades", "Result after costs"],
                 rows=[["Automated backtest", "200", "+0.10R per trade"], ["Forward test on demo", "40", "+0.06R per trade"],
                       ["Somewhat lower", "Normal", "Real fills, fewer perfect trades"],
                       ["Far lower, or negative", "Warning sign", "Check for bias, bugs, or a changed market"]],
                 segs=[
                     dict(rows=0, say="What should you expect when you compare the two? Here are example numbers."),
                     dict(rows=1, say="An automated backtest of two hundred trades gives plus zero point one R per "
                                      "trade, after costs."),
                     dict(rows=2, say="The forward test on demo, forty trades, gives plus zero point zero six R per "
                                      "trade."),
                     dict(rows=3, say="A forward result that's somewhat lower is normal. Real fills are a little worse, "
                                      "and real life isn't as tidy as a test."),
                     dict(rows=4, say="But if the forward test is far lower, or negative, that's a warning sign. Look "
                                      "for look-ahead bias, bugs, or a market that has changed."),
                     dict(rows=4, say="Remember, forty trades is a small sample, so luck plays a big part. Keep the "
                                      "forward test going before you judge it."),
                 ]),
            dict(id="roadmap", chapter="A testing roadmap", kind="flow", heading="A testing roadmap",
                 nodes=[("Rules", "Written, exact"), ("Manual", "Learn the setup"), ("Automated", "Bigger sample"),
                        ("Forward", "New data, demo"), ("Small live", "Tiny real size")],
                 segs=[
                     dict(upto=0, say="Here's how the three methods fit together. It starts with exact, written rules."),
                     dict(upto=1, say="Then a manual backtest, to learn the setup and check the idea isn't hopeless."),
                     dict(upto=2, say="If you can code it, or use a platform's strategy tester, an automated test gives "
                                      "you a much bigger sample. It's optional for beginners."),
                     dict(upto=3, say="Then a forward test on demo, on data the rules have never seen."),
                     dict(upto=4, say="Only then, real money, at a very small size, while you keep recording every "
                                      "trade."),
                     dict(upto=4, note="Rules \u2192 manual \u2192 automated \u2192 forward \u2192 small live.",
                          say="At any step, the idea can fail. That's not a waste of time. Finding out on past charts "
                              "or a demo account is the cheapest way to find out."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="8 wins at +1.8R and 12 losses at \u22121R. What is the total, before costs?",
                          options=["+2.4R", "+14.4R", "\u22122.4R"], answer=0, tag="TOTAL IN R"),
                     dict(text="You test only on stocks that are still listed today. Which bias is this?",
                          options=["Look-ahead bias", "Survivorship bias", "Confirmation bias"], answer=1,
                          tag="WHICH BIAS?"),
                     dict(text="Your test enters at the open of the same candle whose close gives the signal. Problem?",
                          options=["Look-ahead bias", "Too few trades", "No problem"], answer=0, tag="THE PROBLEM"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. A test has eight wins at plus one point eight R, and twelve "
                             "losses at minus one R. What is the total, before costs? A, plus two point four R. B, plus "
                             "fourteen point four R. Or C, minus two point four R.",
                          "The answer is A, plus two point four R.",
                          "Eight times one point eight is fourteen point four. Minus twelve for the losses leaves "
                          "plus two point four R, before costs.") +
                       _q(1, "Question two. You test a stock strategy only on companies that are still listed today. "
                             "Which bias is this? A, look-ahead bias. B, survivorship bias. Or C, confirmation bias.",
                          "The answer is B, survivorship bias.",
                          "Companies that failed or were removed are missing, so the past looks better than it "
                          "really was.") +
                       _q(2, "Question three. Your test enters at the open of the same candle whose close gives the "
                             "signal. What's the problem? A, look-ahead bias. B, too few trades. Or C, there's no "
                             "problem.",
                          "The answer is A, look-ahead bias.",
                          "At the open, you can't know how the candle will close. An honest test enters after the "
                          "close, on the next candle.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="A backtest applies fixed rules to past data. It's evidence, not a promise.",
                     show="Backtest: evidence, not a promise"),
                dict(say="Start with exact rules, so anyone would take the same trades.",
                     show="Exact, written rules first"),
                dict(say="A manual backtest goes bar by bar with the future hidden. Record every trade in R, and "
                         "include costs.", show="Bar by bar, every trade, costs in"),
                dict(say="Watch for look-ahead bias and survivorship bias. Both make the past look better than it "
                         "was.", show="Avoid look-ahead and survivorship bias"),
                dict(say="Automated tests add sample size. A forward test on demo checks the rules on truly new "
                         "data.", show="Then automate, then forward test"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll look at in-sample, out-of-sample and walk-forward tests: "
                         "how to avoid fooling yourself by tuning rules to the past.",
                     show="Next: In-Sample, Out-of-Sample, Walk-Forward"),
                dict(say="All the backtesting lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
    # ------------------------------------------------------------------ C-16
    "c16_in_out_sample_walk_forward": dict(
        code="C-16", track="C", topics=[439, 440, 441], playlist=PRO_LAB,
        title="In-Sample, Out-of-Sample and Walk-Forward Tests",
        titles=["In-Sample vs Out-of-Sample Testing and Walk-Forward Analysis Explained Simply",
                "How to Avoid Overfitting a Trading Strategy: Out-of-Sample and Walk-Forward Tests",
                "Why Your Backtest Looks Great but Fails Live: Overfitting Explained (Pro Lab 2)"],
        thumb=("OVERFITTING", "& WALK-", "FORWARD"), thumb_tag="PRO LAB 2",
        thumb_setup="chop_filter", panel_tag="PRO LAB\nlesson 2",
        level="Pro Lab: Backtesting & Algo - lesson 2", seo_setup=None,
        extra_tags=["in sample vs out of sample", "out of sample testing", "walk forward analysis",
                    "walk forward optimization", "overfitting trading strategy", "curve fitting backtest",
                    "robust trading strategy", "backtesting mistakes", "strategy optimization"],
        hashtags=["#backtesting", "#algotrading", "#tradingstrategy", "#quanttrading"],
        summary=("Lesson 2 of the Pro Lab: Backtesting & Algo playlist. Learn why a backtest can look great and "
                 "still fail: overfitting, and how pure luck can look like an edge. Then split your data into "
                 "in-sample and out-of-sample parts, run a walk-forward test with example numbers, check whether "
                 "your settings sit on a plateau or a spike, and see how sample size changes what a result can "
                 "tell you. Simulated and example numbers only, not financial advice. Includes a practice quiz."),
        objectives=["What overfitting is, and how luck can look like an edge",
                    "In-sample and out-of-sample data, and how to split it",
                    "An example of two rule sets on unseen data",
                    "Walk-forward testing, window by window",
                    "Signs of overfitting: plateaus vs spikes",
                    "How many trades you need, a workflow, and a quiz"],
        scenes=[
            dict(id="intro", chapter="Intro", kind="pattern", style="line", noise=0.006,
                 heading="An example backtest balance",
                 path=[[0, 0.30], [4, 0.36], [6, 0.35], [10, 0.45], [12, 0.44], [16, 0.55], [18, 0.54], [21, 0.64],
                       [24, 0.58], [27, 0.60], [30, 0.50], [33, 0.53], [36, 0.44]],
                 marks=[dict(kind="seg", x0=21, y0=0.18, x1=21, y1=0.80, color="accent", phase=2),
                        dict(kind="text", x=11, y=0.22, text="the tuned past", color="up", size=22, phase=2),
                        dict(kind="text", x=29, y=0.30, text="new data", color="down", size=22, phase=3)],
                 segs=[
                     dict(upto=22, phase=1, say="This is an illustrative example of a backtest: the test account's "
                                                "balance, trade after trade. It climbs smoothly. It looks like a "
                                                "winner."),
                     dict(upto=22, phase=2, say="But there's a catch. The rules were adjusted again and again, until "
                                                "they fitted this exact stretch of past data."),
                     dict(upto=37, phase=3, say="Then the same rules meet data they've never seen, and the curve rolls "
                                                "over. The edge was never real. It was fitted to the past."),
                     dict(upto=37, phase=3, say="In this lesson, you'll learn why this happens, and three tests that "
                                                "help you catch it on past charts, before real money is involved: "
                                                "in-sample, out-of-sample and walk-forward tests."),
                 ]),
            dict(id="objectives", chapter="What you'll learn", kind="cards", heading="What you'll learn", segs=[
                dict(say="Here's the plan.", show=None),
                dict(say="First, what overfitting is, and how pure luck can look like an edge.",
                     show="Overfitting, and luck that looks like skill"),
                dict(say="Then in-sample and out-of-sample data, and an example with two rule sets.",
                     show="In-sample vs out-of-sample"),
                dict(say="Next, the walk-forward test, window by window, with example numbers.",
                     show="Walk-forward testing"),
                dict(say="Then the signs of overfitting, and why a plateau beats a spike.",
                     show="Signs of overfitting: plateau vs spike"),
                dict(say="Finally, how many trades you need, an honest workflow, and a quiz.",
                     show="Sample size, a workflow, and a quiz"),
            ]),
            dict(id="overfit", chapter="What is overfitting?", kind="cards", heading="What is overfitting?", segs=[
                dict(say="Let's start with the main enemy of every backtest.", show=None),
                dict(say="Overfitting, also called curve fitting, means tuning your rules so closely to past data "
                         "that they fit its random noise, not a real pattern.", show="OVERFITTING: rules fitted to noise"),
                dict(say="Think of a student who memorises last year's exam answers. Perfect score on last year's "
                         "paper. Lost on a new one.", show="Like memorising last year's exam"),
                dict(say="In trading, it happens when you keep adding filters and changing settings, each time "
                         "keeping whatever made the old results look better.", show="Tweak, re-test, keep the best... repeat"),
                dict(say="Every tweak looks like progress. But each one also lets the rules fit a few more lucky "
                         "trades from the past.", show="Each tweak fits a bit more luck"),
                dict(say="The scary part: an overfit backtest often looks better than an honest one.",
                     show="Overfit tests often look BETTER"),
            ]),
            dict(id="luck", chapter="Luck can look like an edge", kind="compare", fixed=True,
                 heading="100 random rule sets, no real edge", cols=["", "Approximate simulated result"],
                 rows=[["Each rule set", "50 trades, coin flip: +1R or \u22121R"], ["Real edge", "None: 0R expected"],
                       ["Best of the 100, on the test data", "About +0.36R per trade"],
                       ["Same best rule set, on new data", "About 0R per trade"]],
                 segs=[
                     dict(rows=0, say="Here's how easily luck fools us. I simulated this in Python. The numbers are "
                                      "approximate."),
                     dict(rows=1, say="Imagine one hundred different rule sets. Each one takes fifty trades, and every "
                                      "trade is a coin flip: plus one R or minus one R."),
                     dict(rows=2, say="None of them has a real edge. On average, every single one should make zero."),
                     dict(rows=3, say="But if you test all one hundred and pick the best, it typically shows about plus "
                                      "zero point three six R per trade. That looks like a great strategy."),
                     dict(rows=4, say="Run that same best rule set on new data, and it averages about zero. The edge "
                                      "was pure luck, picked out of a crowd."),
                     dict(rows=4, say="Every time you test many versions and keep the best, you're doing a smaller "
                                      "version of this. That's why you need data the rules have never seen."),
                 ]),
            dict(id="split", chapter="In-sample, out-of-sample", kind="cards", heading="In-sample and out-of-sample",
                 segs=[
                     dict(say="The basic fix is to split your data before you start.", show=None),
                     dict(say="In-sample data is the part you use to build and adjust your rules. You can test on it "
                              "as often as you like.", show="IN-SAMPLE: build and adjust here"),
                     dict(say="Out-of-sample data is a part you lock away, and don't look at while building. It's "
                              "only used at the end, to check the finished rules.", show="OUT-OF-SAMPLE: locked away"),
                     dict(say="A common split is about seventy percent in-sample and thirty percent out-of-sample. "
                              "Often the older data is in-sample, and the newer data is out-of-sample.",
                          show="e.g. 70% older data / 30% newer data"),
                     dict(say="If the rules still work on the out-of-sample part, that's encouraging. If they fall "
                              "apart, you've likely found overfitting, cheaply.", show="Holds up? Encouraging. Fails? Overfit."),
                 ]),
            dict(id="splitchart", chapter="The split on a chart", kind="pattern", heading="Split the data first",
                 noise=0.025,
                 path=[[0, 0.30], [4, 0.40], [7, 0.35], [11, 0.50], [14, 0.44], [18, 0.58], [21, 0.50], [25, 0.62],
                       [28, 0.55], [31, 0.66], [34, 0.57], [37, 0.64], [39, 0.60]],
                 marks=[dict(kind="seg", x0=27.5, y0=0.16, x1=27.5, y1=0.80, color="accent", phase=2),
                        dict(kind="text", x=14, y=0.22, text="IN-SAMPLE, about 70%", color="up", size=22, phase=2),
                        dict(kind="text", x=14, y=0.17, text="build and adjust", color="muted", size=20, phase=2),
                        dict(kind="text", x=33.5, y=0.22, text="OUT-OF-SAMPLE", color="level", size=22, phase=3),
                        dict(kind="text", x=33.5, y=0.17, text="test once", color="muted", size=20, phase=3)],
                 segs=[
                     dict(upto=40, phase=1, say="Here's what that looks like on an illustrative example chart. This "
                                                "is all the past data you have for your test."),
                     dict(upto=40, phase=2, say="You draw a line before you begin. The older part, about seventy "
                                                "percent, is in-sample. You build and adjust your rules only here."),
                     dict(upto=40, phase=3, say="The newer part, about thirty percent, is out-of-sample. You don't look "
                                                "at it, and you don't test on it, until the rules are finished."),
                     dict(upto=40, phase=3, say="Then you run the finished rules on it once, and accept the result, "
                                                "good or bad."),
                 ]),
            dict(id="example", chapter="Two rule sets, tested", kind="compare", fixed=True,
                 heading="Example: two rule sets", cols=["", "In-sample, 120 trades", "Out-of-sample, 50 trades"],
                 rows=[["A: 2 settings", "+0.30R per trade = +36R", "+0.18R per trade = +9R"],
                       ["B: 9 tuned settings", "+0.55R per trade = +66R", "\u22120.10R per trade = \u22125R"],
                       ["What it suggests", "B looks far better", "A holds up, B looks overfit"]],
                 segs=[
                     dict(rows=0, say="Let's compare two rule sets with example numbers."),
                     dict(rows=1, say="Rule set A is simple, with just two settings. In-sample, one hundred and twenty "
                                      "trades made plus zero point three R per trade, plus thirty six R in total. "
                                      "Out-of-sample, fifty trades made plus zero point one eight R each, plus nine R."),
                     dict(rows=2, say="Rule set B has nine settings, all tuned to the in-sample data. In-sample, it made "
                                      "plus zero point five five R per trade, sixty six R. But out-of-sample, minus zero "
                                      "point one R per trade, minus five R."),
                     dict(rows=3, say="In-sample alone, B looks far better. Out-of-sample tells the real story. A got "
                                      "weaker, which is normal, but it held up. B looks overfit."),
                     dict(rows=3, say="Some drop from in-sample to out-of-sample is expected. A collapse, or a flip from "
                                      "positive to negative, is the warning sign."),
                 ]),
            dict(id="clean", chapter="Keep it clean", kind="cards", heading="Keep the out-of-sample clean", segs=[
                dict(say="Out-of-sample data only works if you protect it.", show=None),
                dict(say="Decide the split before you start, and write it down. Don't move the line later.",
                     show="Decide the split first"),
                dict(say="Don't peek. Even scrolling through the out-of-sample charts can shape your rules without "
                         "you noticing.", show="Don't peek, not even a scroll"),
                dict(say="Here's the hard part. If you change the rules after seeing the out-of-sample result, "
                         "and test again on the same data, it has become in-sample.",
                     show="Re-use it = it's now in-sample"),
                dict(say="So you only get to use it once. After that, you need fresh data, or a forward test.",
                     show="Use once, then you need fresh data"),
                dict(say="That's frustrating, but it's what keeps the test honest. There's also a smarter way to "
                         "use your data, called walk-forward testing.", show="Smarter: walk-forward testing"),
            ]),
            dict(id="walk", chapter="What is walk-forward?", kind="cards", heading="What is a walk-forward test?",
                 segs=[
                     dict(say="Let's look at walk-forward testing.", show=None),
                     dict(say="A walk-forward test repeats the in-sample, out-of-sample idea many times, moving "
                              "forward through the data like a window.", show="In-sample + out-of-sample, repeated"),
                     dict(say="You build or adjust the rules on one stretch of data. Then you test them on the next "
                              "stretch, which they haven't seen.", show="Build on one stretch, test on the next"),
                     dict(say="Then you slide the window forward and do it again. And again.", show="Slide forward, repeat"),
                     dict(say="At the end, you join up all the test stretches. Every trade in that result was made on "
                              "data the rules hadn't seen when they were set.", show="Join all the unseen test results"),
                     dict(say="It's closer to real trading, where you set your rules on the past, and then trade an "
                              "unknown future.", show="Closer to real life"),
                 ]),
            dict(id="windows", chapter="Walk-forward, step by step", kind="compare", fixed=True,
                 heading="Example walk-forward: 4 windows", cols=["Window", "Build on", "Test on", "Test result"],
                 rows=[["1", "Years 1 and 2", "Year 3", "40 trades, +0.15R = +6R"],
                       ["2", "Years 2 and 3", "Year 4", "40 trades, \u22120.05R = \u22122R"],
                       ["3", "Years 3 and 4", "Year 5", "40 trades, +0.10R = +4R"],
                       ["4", "Years 4 and 5", "Year 6", "40 trades, +0.12R = +4.8R"],
                       ["All tests", "", "Years 3 to 6", "160 trades, +12.8R = +0.08R"]],
                 segs=[
                     dict(rows=0, say="Here's an example walk-forward test, with example numbers. Six years of data, "
                                      "and four windows."),
                     dict(rows=1, say="Window one: build the rules on years one and two, then test on year three. "
                                      "Forty trades, plus zero point one five R each, plus six R."),
                     dict(rows=2, say="Window two: build on years two and three, test on year four. This time, minus "
                                      "zero point zero five R per trade, minus two R. A losing year is normal."),
                     dict(rows=3, say="Window three: build on years three and four, test on year five. Plus zero point "
                                      "one R per trade, plus four R."),
                     dict(rows=4, say="Window four: build on years four and five, test on year six. Plus zero point one "
                                      "two R per trade, plus four point eight R."),
                     dict(rows=5, say="Join the four test years: one hundred and sixty trades, plus twelve point eight R "
                                      "in total. That's plus zero point zero eight R per trade, all on unseen data."),
                     dict(rows=5, say="That's smaller than any in-sample result would show. But it's a much more honest "
                                      "estimate, and it includes a losing year, which you now know to expect."),
                 ]),
            dict(id="signs", chapter="Signs of overfitting", kind="cards", heading="Signs of overfitting", segs=[
                dict(say="Here are warning signs that a backtest may be overfit.", show=None),
                dict(say="Lots of rules and settings, especially filters added one by one to remove past losing "
                         "trades.", show="Many rules added to remove old losses"),
                dict(say="Very few trades. A great result from twenty trades can easily be luck.",
                     show="Very few trades"),
                dict(say="It only works on one market, or one exact period, and nowhere else.",
                     show="Works on one market or period only"),
                dict(say="A tiny change in one setting ruins the results. We'll look at that next.",
                     show="Tiny setting changes ruin it"),
                dict(say="And an equity curve that looks too smooth to be true. Real strategies have rough patches "
                         "and losing streaks.", show="Too smooth to be true"),
            ]),
            dict(id="plateau", chapter="Plateau or spike?", kind="compare", fixed=True,
                 heading="Example: changing one setting", cols=["Moving average length", "Plateau", "Spike"],
                 rows=[["18", "+0.10R per trade", "\u22120.05R per trade"], ["20", "+0.12R per trade", "+0.40R per trade"],
                       ["22", "+0.11R per trade", "\u22120.08R per trade"],
                       ["What it suggests", "Robust: neighbours agree", "Fragile: likely luck at 20"]],
                 segs=[
                     dict(rows=0, say="A simple robustness check is to change a setting a little, and see what happens. "
                                      "Say your rules use a moving average length of twenty. Example numbers only."),
                     dict(rows=1, say="In the plateau example, a length of eighteen makes plus zero point one R per "
                                      "trade. In the spike example, it makes minus zero point zero five R."),
                     dict(rows=2, say="At twenty, the plateau makes plus zero point one two R. The spike makes plus zero "
                                      "point four R, which looks amazing."),
                     dict(rows=3, say="At twenty two, the plateau makes plus zero point one one R. The spike makes minus "
                                      "zero point zero eight R."),
                     dict(rows=4, say="In the plateau, neighbouring settings give similar results. That suggests the "
                                      "idea itself has some strength. In the spike, only one exact number works, which "
                                      "is much more likely to be luck."),
                     dict(rows=4, say="So prefer the boring plateau over the exciting spike. Markets never repeat the "
                                      "past exactly, so your rules need some room to be a little wrong."),
                 ]),
            dict(id="samplesize", chapter="How many trades?", kind="compare", fixed=True,
                 heading="Same coin-flip strategy, 50% real win rate", cols=["Trades in the test", "Likely win rate range"],
                 rows=[["20 trades", "About 30% to 70%"], ["200 trades", "About 43% to 57%"],
                       ["What it means", "Small tests can show almost anything"]],
                 segs=[
                     dict(rows=0, say="How many trades do you need before a result means much? Here's a simulated "
                                      "example, with approximate numbers."),
                     dict(rows=1, say="Take a strategy whose real win rate is fifty percent. In a test of only twenty "
                                      "trades, about ninety five times out of a hundred, the win rate lands somewhere "
                                      "between about thirty and seventy percent."),
                     dict(rows=2, say="With two hundred trades, the range narrows to about forty three to fifty seven "
                                      "percent."),
                     dict(rows=3, say="So a small test can show almost anything, just by luck. More trades won't make a "
                                      "strategy better, but they make the test much more trustworthy."),
                     dict(rows=3, say="That's one more reason to be careful when you split data. Each part still needs "
                                      "enough trades to mean something."),
                 ]),
            dict(id="workflow", chapter="An honest workflow", kind="flow", heading="An honest testing workflow",
                 nodes=[("Rules", "Written first"), ("Build", "In-sample only"), ("Check", "Out-of-sample, once"),
                        ("Walk", "Walk-forward windows"), ("Forward", "Demo, new data")],
                 segs=[
                     dict(upto=0, say="Let's put it all together. First, write your rules and your data split before "
                                      "you run anything."),
                     dict(upto=1, say="Build and adjust the rules on the in-sample data only. Keep the number of "
                                      "settings small."),
                     dict(upto=2, say="When the rules are finished, run them once on the out-of-sample data, and "
                                      "accept the answer."),
                     dict(upto=3, say="If you can, run a walk-forward test, to see how the rules hold up across many "
                                      "unseen stretches."),
                     dict(upto=4, say="Then a forward test on demo, on data that didn't exist when you started, as in "
                                      "the last lesson."),
                     dict(upto=4, note="Rules \u2192 build \u2192 check once \u2192 walk-forward \u2192 forward test.",
                          say="Nothing in this workflow proves a strategy will work in the future. It just removes a "
                              "lot of the ways you can fool yourself."),
                 ]),
            dict(id="quiz", chapter="Practice quiz", kind="quiz", fixed=True,
                 questions=[
                     dict(text="You tuned 9 settings. In-sample looks great, out-of-sample loses. Most likely?",
                          options=["The rules are overfit", "The out-of-sample is wrong", "It needs more settings"],
                          answer=0, tag="OVERFITTING"),
                     dict(text="4 test windows, 40 trades each: +6R, \u22122R, +4R, +4.8R. Result per trade?",
                          options=["+0.08R", "+0.32R", "+12.8R"], answer=0, tag="WALK-FORWARD"),
                     dict(text="You change the rules after seeing the out-of-sample, then re-test on it. It is now...",
                          options=["Still out-of-sample", "In-sample", "A forward test"], answer=1, tag="CLEAN DATA"),
                 ],
                 segs=(_q(0, "Quiz time. Question one. You tuned nine settings. In-sample, the results look great. "
                             "Out-of-sample, the rules lose. What's most likely? A, the rules are overfit. B, the "
                             "out-of-sample data is wrong. Or C, it needs more settings.",
                          "The answer is A, the rules are overfit.",
                          "Many tuned settings that fail on unseen data is the classic sign of overfitting. Adding "
                          "more settings usually makes it worse.") +
                       _q(1, "Question two. Four walk-forward test windows, forty trades each, make plus six R, minus "
                             "two R, plus four R and plus four point eight R. What's the result per trade? A, plus "
                             "zero point zero eight R. B, plus zero point three two R. Or C, plus twelve point eight R.",
                          "The answer is A, plus zero point zero eight R.",
                          "The total is plus twelve point eight R, over one hundred and sixty trades. Twelve point "
                          "eight divided by one hundred and sixty is zero point zero eight.") +
                       _q(2, "Question three. You change your rules after seeing the out-of-sample result, then test "
                             "again on the same data. What is that data now? A, still out-of-sample. B, in-sample. Or "
                             "C, a forward test.",
                          "The answer is B, in-sample.",
                          "Once your rules have been shaped by that data, it's no longer unseen. You need fresh data, "
                          "or a forward test, for an honest check.")),
                 ),
            dict(id="recap", chapter="Summary", kind="cards", heading="Summary", segs=[
                dict(say="Let's recap.", show=None),
                dict(say="Overfitting means rules fitted to past noise. Testing many versions and keeping the best can "
                         "turn pure luck into a great-looking backtest.", show="Overfitting: luck that looks like skill"),
                dict(say="Split your data first. Build on in-sample, then check once on out-of-sample.",
                     show="Build in-sample, check out-of-sample once"),
                dict(say="A walk-forward test repeats that through the data, window by window, and joins the unseen "
                         "results.", show="Walk-forward: repeat, window by window"),
                dict(say="Prefer settings on a plateau over a spike, and enough trades to trust the result.",
                     show="Plateaus over spikes, enough trades"),
                dict(say="No test proves the future. Honest testing just removes many ways to fool yourself.",
                     show="Honest tests, not perfect predictions"),
            ]),
            dict(id="next", chapter="What's next", kind="cards", heading="What's next", segs=[
                dict(say="In the next Pro Lab lesson, we'll read a backtest report properly: expectancy, drawdown and "
                         "profit factor, and what each one really tells you.",
                     show="Next: Expectancy, Drawdown, Profit Factor"),
                dict(say="All the backtesting lessons are in the Pro Lab: Backtesting and Algo playlist.",
                     show="Playlist: Pro Lab: Backtesting & Algo"),
                dict(say="Thanks for watching, and see you next Sunday.", show="See you next time"),
            ]),
        ]),
}
