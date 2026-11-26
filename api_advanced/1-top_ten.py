#!/usr/bin/python3
"""Module for printing the titles of the first 10 hot posts of a subreddit."""

import requests


def top_ten(subreddit):
    """Print the titles of the first 10 hot posts listed for a subreddit."""
    url = "https://www.reddit.com/r/{}/hot.json?limit=10".format(subreddit)
    headers = {
        "User-Agent": "ALU student Reddit API project"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            allow_redirects=False
        )

        if response.status_code != 200:
            print(None)
            return

        posts = response.json().get("data", {}).get("children", [])
        for post in posts[:10]:
            print(post.get("data", {}).get("title"))

    except (requests.RequestException, ValueError, TypeError):
        print(None)
