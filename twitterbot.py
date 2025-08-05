#!/usr/bin/env python3

import os
import requests
import datetime
from dotenv import load_dotenv
from prompt_toolkit import prompt
from prompt_toolkit.shortcuts import checkboxlist_dialog
from prompt_toolkit.styles import Style

# Load .env
load_dotenv()
BEARER_TOKEN = os.getenv("BEARER_TOKEN")

if not BEARER_TOKEN:
    raise ValueError("Missing BEARER_TOKEN in .env")

HEADERS = {
    "Authorization": f"Bearer {BEARER_TOKEN}"
}

def get_tweet_data(tweet_id):
    url = f"https://api.twitter.com/2/tweets/{tweet_id}"
    params = {
        "tweet.fields": "created_at,public_metrics"
    }
    res = requests.get(url, headers=HEADERS, params=params)
    if res.status_code != 200:
        return f"Error: {res.status_code} - {res.text}"
    return res.json()

def get_post_age(tweet_data):
    created_at = tweet_data['data']['created_at']
    tweet_time = datetime.datetime.strptime(created_at, "%Y-%m-%dT%H:%M:%S.000Z")
    now = datetime.datetime.utcnow()
    delta = now - tweet_time
    return f"Post is {delta.days} days and {delta.seconds // 3600} hours old."

def show_options():
    while True:
        result = checkboxlist_dialog(
            title="TwitterBot Options",
            text="Please select one or more options:",
            values=[
                ("show", "show post data"),
                ("age", "how old is this post"),
            ],
            style=Style.from_dict({
                "dialog": "bg:#000000 #ffffff",
                "button": "bg:#444444",
                "checkbox": "bg:#000000",
            })
        ).run()

        if result is None:
            break

        if "show" in result:
            while True:
                tweet_id = prompt(">(show post data) enter post ID : ")
                if tweet_id.lower() == "exit":
                    break
                data = get_tweet_data(tweet_id)
                print(f">(show post data) showing post data for {tweet_id}")
                print(data)

        if "age" in result:
            while True:
                tweet_id = prompt(">(how old is this post) enter post ID : ")
                if tweet_id.lower() == "exit":
                    break
                data = get_tweet_data(tweet_id)
                if isinstance(data, dict):
                    print(get_post_age(data))
                else:
                    print(data)

def main():
    print("Hi there! Welcome to TwitterBot.")
    while True:
        command = prompt("user:")
        if command.strip() in ["/", "options"]:
            show_options()
        elif command.strip().lower() in ["exit", "quit"]:
            print("Goodbye!")
            break
        else:
            print("Type '/' or 'options' to view available actions.")

if __name__ == "__main__":
    main()
