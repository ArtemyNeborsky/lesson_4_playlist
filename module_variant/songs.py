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