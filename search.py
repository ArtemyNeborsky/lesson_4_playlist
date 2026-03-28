import os
import requests
import argparse
import tools
from dotenv import load_dotenv


def search_songs(query, api_key):
    url = "https://api.genius.com/search"
    payload = {"access_token": api_key, "q": query}
    response = requests.get(url, params=payload)
    data = response.json()

    return data


def get_songs(data):
    songs_data = []
    for song in data["response"]["hits"]:
        song_info = {
            "song_name": song["result"].get("title"),
            "song_artist": song["result"].get("artist_names"),
            "annotations_link": song["result"].get("url"),
            "song_art": song["result"].get("song_art_image_url"),
            "song_release": song["result"].get("release_date_for_display")
        }
        songs_data.append(song_info)
    return songs_data


def print_songs_info(songs_data):
    for song in songs_data:
        print(f"  Название: {song['song_name']}")
        print(f"  Артист(ы): {song['song_artist']}")
        print(f"  Ссылка на аннотации: {song['annotations_link']}")
        print(f"  Обложка: {song['song_art']}")
        print(f"  Дата релиза: {song['song_release']}\n")


def main():
    load_dotenv()
    api_key = os.getenv("TOKEN")
    parser = argparse.ArgumentParser(description="Прогрмма позволяет сразу получить обложки, текста и названия песен по запросу")
    parser.add_argument("-q", "--query", help="Введите ваш запрос", required=True)
    args = parser.parse_args()
    return api_key, args


if __name__ == "__main__":
    api_key, args = main()
    data = search_songs(args.query, api_key)
    songs_data = get_songs(data)
    print_songs_info(songs_data)
    tools.download_art(songs_data)
    tools.get_lyrics_and_save(songs_data)