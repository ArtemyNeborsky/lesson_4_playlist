def get_unique_artists(songs_data):
    artists = []
    for song in songs_data:
        artist = song['song_artist']
        if artist not in artists:
            artists.append(artist)
    return artists


def print_artists_info(artists):
    print("\nНайденные артисты:")
    for i, artist in enumerate(artists, 1):
        print(f"{i}. {artist}")