#!/usr/bin/env python3
"""Save-IT Data Collector. Uses Twitter API to collect tweets."""

import csv
import os
import sys

try:
    import tweepy
except ImportError:
    print("Install tweepy: pip install tweepy")
    sys.exit(1)


def get_api():
    """Set up Twitter API connection."""
    try:
        from credentials import (
            CONSUMER_KEY, CONSUMER_SECRET,
            ACCESS_TOKEN, ACCESS_TOKEN_SECRET
        )
    except ImportError:
        print("Create credentials.py with your Twitter API keys.")
        sys.exit(1)

    auth = tweepy.OAuthHandler(CONSUMER_KEY, CONSUMER_SECRET)
    auth.set_access_token(ACCESS_TOKEN, ACCESS_TOKEN_SECRET)
    return tweepy.API(auth, wait_on_rate_limit=True)


def collect_tweets(keyword, count=100):
    """Search Twitter for tweets matching a keyword."""
    api = get_api()
    tweets = []

    print("Searching for '{}' ({} tweets)...".format(keyword, count))

    try:
        results = api.search(q=keyword, count=count, lang="en",
                             tweet_mode="extended")
        for tweet in results:
            text = tweet.full_text.replace("\n", " ").strip()
            timestamp = tweet.created_at.isoformat()
            tweets.append((text, timestamp))

    except tweepy.TweepError as e:
        print("Twitter API error: {}".format(e))

    return tweets


def save_to_csv(tweets, filename):
    """Save collected tweets to a CSV file."""
    filepath = os.path.join("data", filename)
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["text", "timestamp"])
        for text, ts in tweets:
            writer.writerow([text, ts])
    print("Saved {} tweets to {}".format(len(tweets), filepath))


if __name__ == "__main__":
    keyword = "#Bitcoin"
    tweets = collect_tweets(keyword)
    if tweets:
        save_to_csv(tweets, "tweets_bitcoin.csv")
