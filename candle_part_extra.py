"""
candle_part_extra.py - candlestick patterns added after the main series (topics 061-176).

They post AFTER the main series, in topic order (528, 529, ...). New topics, added Dec 6, 2026.
Format and rules: candle_tools.py.  "extra=True" lets the series continue past topic 176.
"""
from candle_tools import body, doji, gap_down, gap_up, green, lower, red, rng, rules, upper  # noqa: F401


def wick_gap_up(a, b):
    """A rising window: candle b's LOW is above candle a's HIGH (nothing traded in between)."""
    return b[2] > a[1] + 1e-9


def wick_gap_down(a, b):
    """A falling window: candle b's HIGH is below candle a's LOW."""
    return b[1] < a[2] - 1e-9

PATTERNS = {
    "cp_bullish_doji_star": dict(
        topic=528, extra=True, name="Bullish Doji Star", kind="bull", role="reversal", context="down",
        confirm=("high", 1),
        candles=[(0.0, 0.1, -2.1, -2.0), (-2.35, -2.05, -2.65, -2.37)],
        marks=[dict(candle=1, part="low", text="DOJI GAPS BELOW")],
        check=lambda cs: rules((red(cs[0]) and body(cs[0]) >= 1.5, "long red first candle"),
                               (doji(cs[1]) and rng(cs[1]) >= 0.4, "second candle is a doji with visible wicks"),
                               (gap_down(cs[0], cs[1]), "doji opens below the red candle's body")),
        hooks=[("Bullish Doji Star Explained",
                "A long red candle, then a doji that opens even lower. Here's what that tie is telling you."),
               ("The Two-Candle Doji Star at the Bottom",
                "Only two candles, and the second one goes nowhere. Here's why that can matter after a drop."),
               ("Doji Star vs Morning Doji Star",
                "The morning doji star needs three candles. The doji star is just the first two.")],
        p2="Then a long red candle, followed by a doji that opens below the red body. Open and close are almost the same.",
        p3="Sellers pushed hard, then the doji ended in a tie. It's only a warning. Gaps like this are rare on 24 hour markets.",
        p4="Wait for a candle to close above the doji's high. No close above it, no trade.",
        p5="Go long on that close, with the stop below the doji and a target at two times the risk.",
        tags=["doji star", "bullish doji star", "doji star candlestick", "bullish reversal"]),

    "cp_bearish_doji_star": dict(
        topic=529, extra=True, name="Bearish Doji Star", kind="bear", role="reversal", context="up",
        confirm=("low", 1),
        candles=[(0.0, 2.1, -0.1, 2.0), (2.35, 2.65, 2.05, 2.37)],
        marks=[dict(candle=1, part="high", text="DOJI GAPS ABOVE")],
        check=lambda cs: rules((green(cs[0]) and body(cs[0]) >= 1.5, "long green first candle"),
                               (doji(cs[1]) and rng(cs[1]) >= 0.4, "second candle is a doji with visible wicks"),
                               (gap_up(cs[0], cs[1]), "doji opens above the green candle's body")),
        hooks=[("Bearish Doji Star Explained",
                "A long green candle, then a doji that opens even higher. Here's why buyers should be careful."),
               ("The Two-Candle Doji Star at the Top",
                "Only two candles, and the second one goes nowhere. Here's what that can mean after a rally."),
               ("Doji Star vs Evening Doji Star",
                "The evening doji star needs three candles. The doji star is just the first two.")],
        p2="Then a long green candle, followed by a doji that opens above the green body. Open and close are almost the same.",
        p3="Buyers pushed hard, then the doji ended in a tie. It's only a warning. Gaps like this are rare on 24 hour markets.",
        p4="Wait for a candle to close below the doji's low. No close below it, no trade.",
        p5="Go short on that close, with the stop above the doji and a target at two times the risk.",
        tags=["doji star", "bearish doji star", "doji star candlestick", "bearish reversal"]),

    "cp_bullish_spinning_top": dict(
        topic=530, extra=True, name="Bullish Spinning Top", kind="bull", role="reversal", context="down",
        candles=[(0.0, 1.0, -0.8, 0.3)],
        marks=[dict(candle=0, part="body", text="SMALL GREEN BODY"),
               dict(candle=0, part="low", text="LONG WICKS BOTH WAYS")],
        check=lambda cs: rules((green(cs[0]) and not doji(cs[0]), "a small green body, not a doji"),
                               (body(cs[0]) <= 0.25 * rng(cs[0]), "small body"),
                               (upper(cs[0]) > body(cs[0]) and lower(cs[0]) > body(cs[0]),
                                "both wicks longer than the body")),
        hooks=[("The Bullish Spinning Top Explained",
                "A small green body with long wicks on both sides, at the end of a drop. Here's how to read it."),
               ("Spinning Top After a Drop: What Now?",
                "Sellers have been in control, and then this small candle shows up. Here's what it means."),
               ("Bullish Spinning Top: Sign or Noise?",
                "A spinning top alone is not a buy signal. Here's what you wait for first.")],
        p2="Then a bullish spinning top forms: a small green body, with upper and lower wicks that are both longer than the body.",
        p3="Sellers pushed lower, buyers pushed back, and the candle closed a little higher. The drop has slowed, but it's only a warning.",
        p4="Wait for a candle to close above the spinning top's high. No close above it, no trade.",
        p5="Go long on that close, with the stop below the spinning top's low and a target at two times the risk.",
        tags=["bullish spinning top", "spinning top candlestick", "spinning top reversal"]),

    "cp_bearish_spinning_top": dict(
        topic=531, extra=True, name="Bearish Spinning Top", kind="bear", role="reversal", context="up",
        candles=[(0.0, 0.8, -1.0, -0.3)],
        marks=[dict(candle=0, part="body", text="SMALL RED BODY"),
               dict(candle=0, part="high", text="LONG WICKS BOTH WAYS")],
        check=lambda cs: rules((red(cs[0]) and not doji(cs[0]), "a small red body, not a doji"),
                               (body(cs[0]) <= 0.25 * rng(cs[0]), "small body"),
                               (upper(cs[0]) > body(cs[0]) and lower(cs[0]) > body(cs[0]),
                                "both wicks longer than the body")),
        hooks=[("The Bearish Spinning Top Explained",
                "A small red body with long wicks on both sides, at the end of a rally. Here's how to read it."),
               ("Spinning Top After a Rally: What Now?",
                "Buyers have been in control, and then this small candle shows up. Here's what it means."),
               ("Bearish Spinning Top: Sign or Noise?",
                "A spinning top alone is not a sell signal. Here's what you wait for first.")],
        p2="Then a bearish spinning top forms: a small red body, with upper and lower wicks that are both longer than the body.",
        p3="Buyers pushed higher, sellers pushed back, and the candle closed a little lower. The rally has slowed, but it's only a warning.",
        p4="Wait for a candle to close below the spinning top's low. No close below it, no trade.",
        p5="Go short on that close, with the stop above the spinning top's high and a target at two times the risk.",
        tags=["bearish spinning top", "spinning top candlestick", "spinning top reversal"]),

    "cp_rising_window": dict(
        topic=532, extra=True, name="Rising Window", kind="bull", role="continuation", context="up",
        stop=("low", 1),
        candles=[(0.0, 1.6, -0.1, 1.5), (2.2, 3.3, 2.0, 3.2)],
        marks=[dict(candle=1, part="low", text="THE WINDOW (A GAP)")],
        check=lambda cs: rules((green(cs[0]) and body(cs[0]) >= 1, "green first candle"),
                               (green(cs[1]), "green second candle"),
                               (wick_gap_up(cs[0], cs[1]), "second candle's low is above the first candle's high")),
        hooks=[("The Rising Window Candlestick Explained",
                "In candlestick language, a gap up is called a rising window. Here's how traders use it."),
               ("Rising Window: When a Gap Up Becomes Support",
                "Price jumps and leaves an empty space on the chart. That space can act as support."),
               ("What a Rising Window Tells You",
                "No trades happened inside this gap at all. Here's why that matters in an uptrend.")],
        p2="Then a rising window: the second candle's low is above the first candle's high, so no trades happened in between.",
        p3="Buyers were so eager that price skipped a whole area. Gaps like this are rare on 24 hour markets, so look for them on daily stock charts.",
        p4="Wait for a candle to close above the second candle's high.",
        p5="Go long on that close, with the stop below the second candle's low, at the top of the window, and a target at two times the risk.",
        tags=["rising window", "rising window candlestick", "gap up", "gap continuation pattern"]),

    "cp_falling_window": dict(
        topic=533, extra=True, name="Falling Window", kind="bear", role="continuation", context="down",
        stop=("high", 1),
        candles=[(0.0, 0.1, -1.6, -1.5), (-2.2, -2.0, -3.3, -3.2)],
        marks=[dict(candle=1, part="high", text="THE WINDOW (A GAP)")],
        check=lambda cs: rules((red(cs[0]) and body(cs[0]) >= 1, "red first candle"),
                               (red(cs[1]), "red second candle"),
                               (wick_gap_down(cs[0], cs[1]), "second candle's high is below the first candle's low")),
        hooks=[("The Falling Window Candlestick Explained",
                "In candlestick language, a gap down is called a falling window. Here's how traders use it."),
               ("Falling Window: When a Gap Down Becomes Resistance",
                "Price drops and leaves an empty space on the chart. That space can act as resistance."),
               ("What a Falling Window Tells You",
                "No trades happened inside this gap at all. Here's why that matters in a downtrend.")],
        p2="Then a falling window: the second candle's high is below the first candle's low, so no trades happened in between.",
        p3="Sellers were so eager that price skipped a whole area. Gaps like this are rare on 24 hour markets, so look for them on daily stock charts.",
        p4="Wait for a candle to close below the second candle's low.",
        p5="Go short on that close, with the stop above the second candle's high, at the bottom of the window, and a target at two times the risk.",
        tags=["falling window", "falling window candlestick", "gap down", "gap continuation pattern"]),
}
