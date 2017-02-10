#!/usr/bin/env python3
"""
Save-IT Data Collector.

Uses the Twitter API (via Tweepy) to collect tweets about
crypto, stocks, or any financial keyword. Students learn how
"raw data" is harvested from social media.

Requires Twitter API credentials in credentials.py
(not committed to git for obvious reasons).
"""

import csv
import os
import sys
from datetime import datetime

try:
    import tweepy
except ImportError:
    print("Install tweepy: pip install tweepy")
    sys.exit(1)


def get_api():
    """Set up Twitter API connection.

    Students need to create a Twitter developer account and
    get their own API keys. Part of the lesson: understanding
    how APIs work and why companies gate access to data.
    """
    try:
        from credentials import (
            CONSUMER_KEY, CONSUMER_SECRET,
            ACCESS_TOKEN, ACCESS_TOKEN_SECRET
        )
    except ImportError:
        print("Create credentials.py with your Twitter API keys.")
        print("See README for instructions.")
        sys.exit(1)

    auth = tweepy.OAuthHandler(CONSUMER_KEY, CONSUMER_SECRET)
    auth.set_access_token(ACCESS_TOKEN, ACCESS_TOKEN_SECRET)
    return tweepy.API(auth, wait_on_rate_limit=True)


def collect_tweets(keyword, count=100):
    """Search Twitter for tweets matching a keyword.

    Returns a list of (text, timestamp) tuples.
    """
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


def interactive():
    """Interactive collection mode for classroom use."""
    print("Save-IT Data Collector")
    print("=" * 40)
    print()

    keyword = input("Search keyword (e.g. #Bitcoin, $ETH): ").strip()
    if not keyword:
        keyword = "#Bitcoin"

    count_str = input("How many tweets? [50]: ").strip()
    count = int(count_str) if count_str else 50

    tweets = collect_tweets(keyword, count)

    if tweets:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M")
        filename = "tweets_{}_{}.csv".format(
            keyword.replace("#", "").replace("$", ""),
            timestamp
        )
        save_to_csv(tweets, filename)
    else:
        print("No tweets collected.")


if __name__ == "__main__":
    interactive()
