import os
import tools
import search
import artists
import songs
import argparse
from dotenv import load_dotenv


def main():
    load_dotenv()
    api_key = os.getenv("TOKEN")
    parser = argparse.ArgumentParser(description="Прогрмма позволяет сразу получить обложки, текста и названия песен по запросу")
    parser.add_argument("-q", "--query", help="Введите ваш запрос", required=True)
    args = parser.parse_args()
    return api_key, args


if __name__ == "__main__":
    api_key, args = main()
    data = search.search_songs(args.query, api_key)
    songs_data = songs.get_songs(data)
    artist = artists.get_unique_artists(songs_data)

    artists.print_artists_info(artist)
    songs.print_songs_info(songs_data)
    tools.download_art(songs_data)
    tools.get_lyrics_and_save(songs_data)