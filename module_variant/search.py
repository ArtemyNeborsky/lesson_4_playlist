import os
import requests
from dotenv import load_dotenv


def search_songs(query, api_key):
    url = "https://api.genius.com/search"
    payload = {"access_token": api_key, "q": query}
    response = requests.get(url, params=payload)
    data = response.json()

    return data


def main():
    pass


if __name__ == "__main__":
    pass