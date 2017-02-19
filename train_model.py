#!/usr/bin/env python3
"""
Save-IT Sentiment Model Trainer.

Trains an LSTM neural network to classify financial tweets
as bullish (1) or bearish (0) based on their text.

The model learns patterns in language that indicate positive
or negative market sentiment. Students see how "AI" is really
just pattern matching on a massive scale.

Architecture:
  Embedding(5000, 128) -> LSTM(64) -> Dense(1, sigmoid)

This is intentionally simple so students can understand each
layer. The Embedding turns words into vectors, the LSTM reads
the sequence, and the Dense layer outputs a probability.
"""

import os
import sys
import numpy as np
import pandas as pd
from vocab_guide import preprocess

try:
    from keras.models import Sequential
    from keras.layers import Embedding, LSTM, Dense, Dropout
    from keras.preprocessing.text import Tokenizer
    from keras.preprocessing.sequence import pad_sequences
    from keras.callbacks import EarlyStopping
except ImportError:
    print("Install keras and tensorflow:")
    print("  pip install keras==1.2.2 tensorflow==1.0.0")
    sys.exit(1)

# Config
MAX_WORDS = 5000       # Vocabulary size
MAX_LEN = 50           # Max tweet length in tokens
EMBEDDING_DIM = 128    # Word vector dimensions
LSTM_UNITS = 64        # LSTM hidden state size
EPOCHS = 20
BATCH_SIZE = 16
VALIDATION_SPLIT = 0.2


def load_training_data(filepath="data/sample_tweets.csv"):
    """Load labeled tweets from CSV."""
    df = pd.read_csv(filepath)
    print("Loaded {} labeled samples".format(len(df)))
    return df["text"].tolist(), df["sentiment"].tolist()


def prepare_data(texts, labels):
    """Convert raw text to padded sequences for the LSTM.

    This is where students learn about tokenization - turning
    human words into numbers that a neural network can process.
    """
    # Apply crypto slang preprocessing
    processed = [preprocess(t) for t in texts]

    # Tokenize
    tokenizer = Tokenizer(nb_words=MAX_WORDS)
    tokenizer.fit_on_texts(processed)
    sequences = tokenizer.texts_to_sequences(processed)

    # Pad to uniform length
    X = pad_sequences(sequences, maxlen=MAX_LEN, padding="post")
    y = np.array(labels)

    print("Vocabulary size: {}".format(min(len(tokenizer.word_index), MAX_WORDS)))
    print("Sequence length: {}".format(MAX_LEN))

    return X, y, tokenizer


def build_model():
    """Build the LSTM sentiment classifier.

    Layer by layer explanation for students:
    1. Embedding: Each word becomes a 128-dimensional vector.
       The model LEARNS these vectors during training.
    2. LSTM: Reads the sequence left to right, remembering
       important patterns. The 64-unit hidden state captures
       the "gist" of the tweet.
    3. Dropout: Randomly turns off 50% of neurons during training.
       Prevents memorization, forces generalization.
    4. Dense: Single neuron with sigmoid activation.
       Outputs probability: 0.0=bearish, 1.0=bullish.
    """
    model = Sequential()
    model.add(Embedding(MAX_WORDS, EMBEDDING_DIM, input_length=MAX_LEN))
    model.add(LSTM(LSTM_UNITS, dropout_W=0.2, dropout_U=0.2))
    model.add(Dropout(0.5))
    model.add(Dense(1, activation="sigmoid"))

    model.compile(
        loss="binary_crossentropy",
        optimizer="adam",
        metrics=["accuracy"]
    )

    model.summary()
    return model


def train():
    """Full training pipeline."""
    print("Save-IT Sentiment Model Trainer")
    print("=" * 40)
    print()

    # Load data
    texts, labels = load_training_data()

    # Prepare sequences
    X, y, tokenizer = prepare_data(texts, labels)

    # Build model
    model = build_model()

    # Train with early stopping
    early_stop = EarlyStopping(
        monitor="val_loss",
        patience=3
    )

    print("\nTraining...")
    history = model.fit(
        X, y,
        epochs=EPOCHS,
        batch_size=BATCH_SIZE,
        validation_split=VALIDATION_SPLIT,
        callbacks=[early_stop],
        verbose=1
    )

    # Save model
    model_path = "data/sentiment_model.h5"
    model.save(model_path)
    print("\nModel saved to {}".format(model_path))

    # Save tokenizer (Keras 1.x has no to_json, use pickle)
    import pickle
    with open("data/tokenizer.pkl", "wb") as f:
        pickle.dump(tokenizer, f)
    print("Tokenizer saved to data/tokenizer.pkl")

    # Print final metrics
    val_loss = min(history.history["val_loss"])
    val_acc = max(history.history["val_acc"])
    print("\nBest validation loss: {:.4f}".format(val_loss))
    print("Best validation accuracy: {:.2%}".format(val_acc))


if __name__ == "__main__":
    train()
