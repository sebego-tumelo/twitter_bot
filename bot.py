import requests

# Your Bearer Token (keep this secret!)
BEARER_TOKEN = "YOUR_BEARER_TOKEN_HERE"

# Tweet ID you want to query
tweet_id = "1952341883650269535"

# Endpoint URL for Tweet lookup (v2)
url = f"https://api.twitter.com/2/tweets/{tweet_id}"

# Query params to include created_at and public metrics
params = {
    "tweet.fields": "created_at,public_metrics"
}

# Headers with authentication
headers = {
    "Authorization": f"Bearer {BEARER_TOKEN}"
}

def get_tweet_info(tweet_id):
    response = requests.get(url, headers=headers, params=params)
    if response.status_code != 200:
        raise Exception(f"Request failed: {response.status_code} {response.text}")

    tweet_data = response.json()
    return tweet_data

if __name__ == "__main__":
    tweet_info = get_tweet_info(tweet_id)
    print(tweet_info)
