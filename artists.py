import os
import requests
import argparse
import tools
from dotenv import load_dotenv


def search_songs(api_key, artist_id):
    url = f"https://api.genius.com/artists/{artist_id}/songs"
    payload = {"access_token": api_key}
    response = requests.get(url, params=payload)
    data = response.json()
    print(data)
    return data


def get_song(data):
    songs_data = []
    for song in data["response"]["songs"]:
        song_info = {
            "song_name": song.get("title"),
            "song_artist": song.get("artist_names"),
            "annotations_link": song.get("url"),
            "song_art": song.get("song_art_image_url"),
            "song_release": song.get("release_date_for_display")
        }
        songs_data.append(song_info)
    for song in songs_data:
        print(f"  Название: {song['song_name']}")
        print(f"  Артист(ы): {song['song_artist']}")
        print(f"  Ссылка на аннотации: {song['annotations_link']}")
        print(f"  Обложка: {song['song_art']}")
        print(f"  Дата релиза: {song['song_release']}\n")

    return songs_data


def main():
    load_dotenv()
    api_key = os.getenv("TOKEN")
    parser = argparse.ArgumentParser(description="Прогрмма позволяет сразу получить обложки, текста и названия песен по запросу")
    parser.add_argument("-i", "--id", help="Введите ваш айди песни", required=True)
    args = parser.parse_args()
    song_id = args.id
    data = search_songs(api_key, song_id)
    songs_data = get_song(data)
    tools.download_art(songs_data)
    tools.get_lyrics_and_save(songs_data)


if __name__ == "__main__":
    main()