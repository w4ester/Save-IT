#!/usr/bin/env python3
"""Save-IT Sentiment Predictor. Scores text for market sentiment."""

import sys
import pickle
from vocab_guide import preprocess

try:
    from keras.models import load_model
    from keras.preprocessing.sequence import pad_sequences
except ImportError:
    print("Install keras: pip install keras==1.2.2")
    sys.exit(1)

MAX_LEN = 50


def load_sentiment_model():
    model = load_model("data/sentiment_model.h5")
    with open("data/tokenizer.pkl", "rb") as f:
        tokenizer = pickle.load(f)
    return model, tokenizer


def analyze_mood(text, model, tokenizer):
    processed = preprocess(text)
    sequence = tokenizer.texts_to_sequences([processed])
    padded = pad_sequences(sequence, maxlen=MAX_LEN, padding="post")
    prediction = model.predict(padded)[0][0]
    return float(prediction)


if __name__ == "__main__":
    model, tokenizer = load_sentiment_model()
    while True:
        text = input("> ").strip()
        if not text or text == "quit":
            break
        score = analyze_mood(text, model, tokenizer)
        print("  Sentiment: {:.2f}".format(score))
