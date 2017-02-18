#!/usr/bin/env python3
"""
Save-IT Sentiment Model Trainer.

Trains an LSTM to classify financial tweets as bullish or bearish.
"""

import sys
import numpy as np
import pandas as pd
from vocab_guide import preprocess

try:
    from keras.models import Sequential
    from keras.layers import Embedding, LSTM, Dense, Dropout
    from keras.preprocessing.text import Tokenizer
    from keras.preprocessing.sequence import pad_sequences
except ImportError:
    print("Install keras and tensorflow:")
    print("  pip install keras==1.2.2 tensorflow==1.0.0")
    sys.exit(1)

MAX_WORDS = 5000
MAX_LEN = 50
EMBEDDING_DIM = 128
LSTM_UNITS = 64
EPOCHS = 20
BATCH_SIZE = 16


def load_training_data(filepath="data/sample_tweets.csv"):
    df = pd.read_csv(filepath)
    print("Loaded {} samples".format(len(df)))
    return df["text"].tolist(), df["sentiment"].tolist()


def train():
    print("Save-IT Sentiment Trainer")
    print("=" * 40)

    texts, labels = load_training_data()
    processed = [preprocess(t) for t in texts]

    tokenizer = Tokenizer(nb_words=MAX_WORDS)
    tokenizer.fit_on_texts(processed)
    sequences = tokenizer.texts_to_sequences(processed)
    X = pad_sequences(sequences, maxlen=MAX_LEN, padding="post")
    y = np.array(labels)

    model = Sequential()
    model.add(Embedding(MAX_WORDS, EMBEDDING_DIM, input_length=MAX_LEN))
    model.add(LSTM(LSTM_UNITS, dropout_W=0.2, dropout_U=0.2))
    model.add(Dropout(0.5))    model.add(Dense(1, activation="sigmoid"))

    model.compile(loss="binary_crossentropy", optimizer="adam", metrics=["accuracy"])
    model.summary()

    model.fit(X, y, epochs=EPOCHS, batch_size=BATCH_SIZE, validation_split=0.2)

    model.save("data/sentiment_model.h5")
    print("\nModel saved.")


if __name__ == "__main__":
    train()
