#!/usr/bin/env python3
"""
Save-IT Crypto Vocabulary Guide and Preprocessor.

Standard NLP models have no idea what "HODL" or "rekt" means.
This preprocessor maps crypto slang to semantic tokens.
"""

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
    "lambo": "extreme_wealth_signal",
    "pump and dump": "market_manipulation_scheme",
}


def preprocess(text):
    """Clean text and replace crypto slang with semantic tokens."""
    text = text.lower().strip()
    sorted_slang = sorted(CRYPTO_SLANG.keys(), key=len, reverse=True)
    for slang in sorted_slang:
        if slang in text:
            text = text.replace(slang, CRYPTO_SLANG[slang])
    return text


if __name__ == "__main__":
    print("Crypto Slang Guide")
    print("=" * 40)
    for slang, meaning in CRYPTO_SLANG.items():
        print("  {} -> {}".format(slang, meaning))
