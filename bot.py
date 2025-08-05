import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Grab the bearer token from environment
BEARER_TOKEN = os.getenv("BEARER_TOKEN")

if not BEARER_TOKEN:
    raise ValueError("BEARER_TOKEN not found in environment variables")

tweet_id = "1952341883650269535"
url = f"https://api.twitter.com/2/tweets/{tweet_id}"
params = {
    "tweet.fields": "created_at,public_metrics"
}
headers = {
    "Authorization": f"Bearer {BEARER_TOKEN}"
}

def get_tweet_info(tweet_id):
    response = requests.get(url, headers=headers, params=params)
    if response.status_code != 200:
        raise Exception(f"Request failed: {response.status_code} {response.text}")

    return response.json()

if __name__ == "__main__":
    tweet_info = get_tweet_info(tweet_id)
    print(tweet_info)
