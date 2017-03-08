# Save-IT

Financial Literacy Sentiment Lab. Uses AI to teach young people the difference between investing and gambling.

## The Problem

In 2017, crypto was everywhere. Kids were hearing "Bitcoin" and "easy money" and "to the moon" and thinking they could get rich quick. Most had zero financial education. The hype machine was on full blast and nobody was teaching critical thinking about money.

## The Idea

Build a tool that connects Social Media -> AI -> Financial Decision, then use it to show students how hype works, how manipulation looks, and why fees destroy most traders. Don't just tell them investing is different from gambling - SHOW them with data.

## What It Does

### Module A: The Hype Test (Critical Thinking)
- Collect tweets about crypto using the Twitter API
- Run them through the sentiment LSTM
- Score of 0.99 = everyone is screaming BUY
- Lesson: Sentiment is not value. When everyone agrees, be suspicious.

### Module B: The Flash Crash Simulator (Emotional Regulation)
- Feed the AI negative news ("Exchange hacked, all funds gone!")
- Score drops to 0.05 (panic)
- Lesson: Would you sell in that moment? That's why you need a plan BEFORE the crash.

### Module C: The Fees Reality Check
- Students "trade" with $1000 in the simulator
- Every trade costs 1% exchange fee + 0.5% slippage
- Most realize the fees eat all their profits
- Lesson: Trading is not free. Long-term investing beats day trading for most people.

## Components

| File | Purpose |
|------|---------|
| `collect.py` | Twitter data collection via Tweepy |
| `vocab_guide.py` | Crypto slang preprocessor + manipulation detector |
| `train_model.py` | LSTM sentiment classifier (Keras/TF) |
| `predict.py` | Score text for bullish/bearish sentiment |
| `simulator.py` | Interactive trading sim with real fee structure |

## Tech Stack (2017)

- Python 3.6
- Keras 1.2.2 + TensorFlow 1.0.0
- Tweepy 3.5.0 (Twitter API)
- Pandas 0.19.2, Matplotlib 2.0.0, NumPy 1.12.0

## Setup

```bash
# Anaconda recommended (handles TF/CUDA dependencies)
conda create -n saveit python=3.6
conda activate saveit
pip install -r requirements.txt
```

## Usage

```bash
# Train the sentiment model
python train_model.py

# Interactive sentiment analysis
python predict.py

# Trading simulator (classroom activity)
python simulator.py

# Print the crypto vocabulary guide
python vocab_guide.py
```

## The Crypto Slang Problem

Standard NLP models have no idea what "HODL" or "rekt" means. The vocab_guide.py preprocessor maps crypto slang to semantic tokens before they hit the LSTM:

- "HODL" -> hold_long_term
- "to the moon" -> extreme_price_rise
- "rekt" -> financial_loss
- "FUD" -> negative_propaganda
- "guaranteed" -> manipulative_certainty (flagged as MANIPULATION)

This also becomes a teaching tool: students learn how language is used to manipulate financial markets.

## What Students Learn

1. AI is pattern matching, not magic
2. Sentiment is not the same as value
3. Trading fees destroy most "active" strategies
4. Having a plan matters more than having a prediction
5. "Easy money" is usually someone else making money off of you
6. Long-term investing with money you can afford to lose is investing. Everything else is gambling.
