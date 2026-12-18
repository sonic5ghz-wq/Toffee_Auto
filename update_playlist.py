from pathlib import Path
from urllib.request import urlopen


SOURCE_URL = (
    "https://raw.githubusercontent.com/sm-monirulislam/"
    "Toffee-Auto-Update/refs/heads/main/toffee_playlist.m3u"
)
PLAYLIST_PATH = Path(__file__).with_name("toffee_auto.m3u")


def update_playlist():
    with urlopen(SOURCE_URL, timeout=30) as response:
        playlist = response.read()
    if not playlist.strip() or not playlist.lstrip().startswith(b"#EXTM3U"):
        raise ValueError("The downloaded file is not a valid M3U playlist.")

    PLAYLIST_PATH.write_bytes(playlist)
    print("Playlist updated successfully.")


if __name__ == "__main__":
    update_playlist()
