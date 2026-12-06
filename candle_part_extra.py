"""
candle_part_extra.py - candlestick patterns added after the main series (topics 061-176).

They post AFTER the main series, in topic order (528, 529, ...). New topics, added Dec 6, 2026.
Format and rules: candle_tools.py.  "extra=True" lets the series continue past topic 176.
"""
from candle_tools import body, doji, gap_down, gap_up, green, red, rng, rules  # noqa: F401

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
}
