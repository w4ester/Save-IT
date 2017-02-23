#!/usr/bin/env python3
"""
Save-IT Sentiment Predictor.

Loads the trained model and scores new text for market sentiment.
This is the "Emotion Engine" from the lesson plan.

Score interpretation:
  > 0.8  = Extreme Greed / Hype (be cautious)
  > 0.6  = Bullish
  ~ 0.5  = Neutral
  < 0.4  = Bearish
  < 0.2  = Extreme Fear / Panic (contrarian opportunity?)
"""

import sys
import pickle
from vocab_guide import preprocess, detect_manipulation

try:
    from keras.models import load_model
    from keras.preprocessing.sequence import pad_sequences
except ImportError:
    print("Install keras: pip install keras==1.2.2")
    sys.exit(1)

MAX_LEN = 50


def load_sentiment_model():
    """Load trained model and tokenizer."""
    model = load_model("data/sentiment_model.h5")

    with open("data/tokenizer.pkl", "rb") as f:
        tokenizer = pickle.load(f)

    return model, tokenizer


def analyze_mood(text, model, tokenizer):
    """Score a piece of text for market sentiment.

    Returns a float 0.0-1.0 where:
      0.0 = maximum bearish / fear
      0.5 = neutral
      1.0 = maximum bullish / greed
    """
    processed = preprocess(text)
    sequence = tokenizer.texts_to_sequences([processed])
    padded = pad_sequences(sequence, maxlen=MAX_LEN, padding="post")
    prediction = model.predict(padded)[0][0]
    return float(prediction)


def score_label(score):
    """Human-readable label for a sentiment score."""
    if score > 0.8:
        return "EXTREME GREED / HYPE"
    elif score > 0.6:
        return "Bullish"
    elif score > 0.4:
        return "Neutral"
    elif score > 0.2:
        return "Bearish"
    else:
        return "EXTREME FEAR / PANIC"


def analyze_and_teach(text, model, tokenizer):
    """Full analysis with educational output for students."""
    score = analyze_mood(text, model, tokenizer)
    label = score_label(score)
    manipulation_flags = detect_manipulation(text)

    print("  Text: {}".format(text))
    print("  Sentiment Score: {:.2f} ({})".format(score, label))

    if manipulation_flags:
        print("  ** MANIPULATION SIGNALS DETECTED: **")
        for signal_name, info in manipulation_flags:
            print("     - {} (Risk: {})".format(
                info["description"], info["risk_level"]))
            print("       Lesson: {}".format(info["lesson"]))

    print()
    return score


def interactive():
    """Interactive prediction mode for classroom use."""
    print("Save-IT Emotion Engine")
    print("=" * 40)
    print("Score: 0.0=Fear ... 0.5=Neutral ... 1.0=Greed")
    print("Type text to analyze. Type 'quit' to exit.")
    print()

    try:
        model, tokenizer = load_sentiment_model()
    except Exception as e:
        print("Could not load model: {}".format(e))
        print("Run train_model.py first.")
        return

    while True:
        try:
            text = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break

        if not text or text.lower() == "quit":
            break

        analyze_and_teach(text, model, tokenizer)


if __name__ == "__main__":
    interactive()
