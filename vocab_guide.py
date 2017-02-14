#!/usr/bin/env python3
"""
Save-IT Crypto Vocabulary Guide and Preprocessor.

Standard NLP models (Word2Vec, GloVe) have no idea what
"HODL" or "rekt" means. This preprocessor maps crypto slang
to semantic tokens that the LSTM can actually learn from.

Also used as a teaching tool - students learn how language
is used to manipulate financial markets.
"""

# Crypto slang -> semantic meaning mapping
# These get swapped in before tokenization so the model
# sees meaningful tokens instead of unknown words
CRYPTO_SLANG = {
    "hodl": "hold_long_term",
    "hodling": "hold_long_term",
    "to the moon": "extreme_price_rise",
    "mooning": "extreme_price_rise",
    "rekt": "financial_loss",
    "got rekt": "severe_financial_loss",
    "whale": "large_holder_market_mover",
    "whales": "large_holders_market_movers",
    "fud": "negative_propaganda",
    "fomo": "fear_of_missing_opportunity",
    "bagholder": "holding_crashed_asset",
    "bagholders": "holding_crashed_assets",
    "lambo": "extreme_wealth_signal",
    "lambos": "extreme_wealth_signal",
    "pump and dump": "market_manipulation_scheme",
    "diamond hands": "hold_long_term_strong",
    "paper hands": "sell_at_first_loss",
    "ath": "all_time_high_price",
    "btfd": "buy_the_price_dip",
    "buy the dip": "buy_the_price_dip",
    "shilling": "promoting_for_profit",
    "rug pull": "exit_scam",
    "no brainer": "manipulative_certainty",
    "guaranteed": "manipulative_certainty",
    "easy money": "manipulative_promise",
    "last chance": "artificial_urgency",
    "don't miss out": "artificial_urgency",
}

# Sentiment signals for the lesson plan
MANIPULATION_SIGNALS = {
    "artificial_urgency": {
        "description": "Creates pressure to buy NOW before thinking",
        "lesson": "If someone says 'last chance', ask why they're telling YOU",
        "risk_level": "HIGH",
    },
    "manipulative_certainty": {
        "description": "Nothing in investing is guaranteed. Ever.",
        "lesson": "Anyone who says 'guaranteed returns' is either lying or selling",
        "risk_level": "EXTREME",
    },
    "extreme_wealth_signal": {
        "description": "Fantasies about getting rich distract from real analysis",
        "lesson": "When people talk about lambos, they're selling a dream, not data",
        "risk_level": "HIGH",
    },
    "manipulative_promise": {
        "description": "Money is never 'easy'. If it were, everyone would be rich.",
        "lesson": "Easy money usually means someone else is making money off of you",
        "risk_level": "EXTREME",
    },
}


def preprocess(text):
    """Clean text and replace crypto slang with semantic tokens.

    Run this BEFORE feeding text to the LSTM so the model
    sees meaningful tokens instead of unknown slang words.
    """
    text = text.lower().strip()

    # Replace slang (longest matches first to catch phrases)
    sorted_slang = sorted(CRYPTO_SLANG.keys(), key=len, reverse=True)
    for slang in sorted_slang:
        if slang in text:
            text = text.replace(slang, CRYPTO_SLANG[slang])

    return text


def detect_manipulation(text):
    """Flag manipulation signals in text for the lesson plan.

    Returns list of (signal_name, details) for any manipulation
    patterns found. Used in Module A: The Hype Test.
    """
    processed = preprocess(text)
    flags = []

    for token, signal_info in MANIPULATION_SIGNALS.items():
        if token in processed:
            flags.append((token, signal_info))

    return flags


def print_vocab_guide():
    """Print the vocabulary guide for classroom use."""
    print("=" * 60)
    print("Save-IT Crypto Vocabulary Guide")
    print("=" * 60)
    print()
    print("{:<20} {:<35} {}".format("SLANG", "MEANING", "SENTIMENT"))
    print("-" * 70)

    sentiment_map = {
        "hold_long_term": "Bullish",
        "hold_long_term_strong": "Strong Bullish",
        "extreme_price_rise": "Euphoria / High Risk",
        "financial_loss": "Extreme Bearish",
        "severe_financial_loss": "Extreme Bearish",
        "large_holder_market_mover": "Volatility Alert",
        "large_holders_market_movers": "Volatility Alert",
        "negative_propaganda": "Bearish / Manipulation",
        "fear_of_missing_opportunity": "Anxiety / Risk",
        "holding_crashed_asset": "Despair",
        "holding_crashed_assets": "Despair",
        "extreme_wealth_signal": "Peak Hype",
        "all_time_high_price": "Euphoria",
        "buy_the_price_dip": "Contrarian Bullish",
        "promoting_for_profit": "Manipulation",
        "exit_scam": "Extreme Danger",
        "manipulative_certainty": "MANIPULATION",
        "manipulative_promise": "MANIPULATION",
        "artificial_urgency": "MANIPULATION",
        "sell_at_first_loss": "Bearish",
        "market_manipulation_scheme": "DANGER",
    }

    seen = set()
    for slang, meaning in CRYPTO_SLANG.items():
        if meaning not in seen:
            sentiment = sentiment_map.get(meaning, "Unknown")
            print("{:<20} {:<35} {}".format(slang, meaning, sentiment))
            seen.add(meaning)

    print()


if __name__ == "__main__":
    print_vocab_guide()
