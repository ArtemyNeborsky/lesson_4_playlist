import os
import requests
from bs4 import BeautifulSoup


def download_art(songs_data):
    for art in songs_data:
        url = art.get("song_art")
        path_part = url.split('?')[0]
        filename, extension = os.path.splitext(path_part)
        root_directory = "song"

        if not os.path.isdir(root_directory):
            os.mkdir(root_directory)

        file_path = f"{root_directory}/{art.get('song_artist')}"
        if not os.path.isdir(file_path):
            os.mkdir(file_path)

        response = requests.get(url)
        with open(os.path.join(file_path, f"{art.get('song_name')}{extension}"), 'wb') as f:
            f.write(response.content)


def get_lyrics_and_save(songs_data):
    for song in songs_data:
        artist = song['song_artist']
        name = song['song_name']
        os.makedirs(f"song/{artist}/lyrics", exist_ok=True)

        page = requests.get(song['annotations_link'])
        soup = BeautifulSoup(page.text, 'html.parser')

        lyrics_div = soup.find('div', {'data-lyrics-container': 'true'}) or soup.find('div', class_='lyrics')
        song_text = lyrics_div.get_text(separator='\n')
        lines = song_text.split('\n')

        if len(lines) > 2:
            if 'Contributors' in lines[0] or 'Lyrics' in lines[1]:
                song_text = '\n'.join(lines[2:])

        with open(f"song/{artist}/lyrics/{name}.txt", 'w', encoding='utf-8') as f:
            f.write(song_text.strip())