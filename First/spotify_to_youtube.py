import os
import pickle
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# ======================================================
# CONFIG
# ======================================================
SPOTIFY_CLIENT_ID = "YourClientIDHere"
SPOTIFY_CLIENT_SECRET = "YourClientSecretHere"
CLIENT_SECRET_FILE = "client_secret.json"  # Google OAuth file
SCOPES = ["https://www.googleapis.com/auth/youtube"]
SONG_LIST_FILE = "songs.txt"

# ======================================================
# SPOTIFY SECTION
# ======================================================
def list_spotify_playlist(playlist_url):
    """Fetches all tracks from a Spotify playlist."""
    sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
        client_id=SPOTIFY_CLIENT_ID,
        client_secret=SPOTIFY_CLIENT_SECRET
    ))

    try:
        results = sp.playlist_tracks(playlist_url)
        tracks = []
        while results:
            for item in results['items']:
                track = item['track']
                if track:
                    name = track['name']
                    artist = ', '.join([a['name'] for a in track['artists']])
                    tracks.append((name, artist))
            if results['next']:
                results = sp.next(results)
            else:
                break
        return tracks
    except Exception as e:
        print(f"Error fetching playlist: {e}")
        return []


def save_tracks_to_file(tracks, file_path):
    """Saves tracks to songs.txt with padded numbering."""
    num_width = len(str(len(tracks)))
    with open(file_path, "w", encoding="utf-8") as f:
        for i, (name, artist) in enumerate(tracks, start=1):
            f.write(f"{i:0{num_width}d}. {name} - {artist}\n")
    print(f"\n✅ Saved {len(tracks)} songs to '{file_path}'\n")


# ======================================================
# YOUTUBE SECTION
# ======================================================
def get_authenticated_service():
    """Authenticate user with Google and return YouTube API client."""
    credentials = None
    if os.path.exists("token.pkl"):
        with open("token.pkl", "rb") as token_file:
            credentials = pickle.load(token_file)

    if not credentials:
        flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET_FILE, SCOPES)
        credentials = flow.run_local_server(port=0)
        with open("token.pkl", "wb") as token_file:
            pickle.dump(credentials, token_file)

    return build("youtube", "v3", credentials=credentials)


def create_playlist(youtube, title="My Playlist", description="Created with Python"):
    """Create a new YouTube playlist."""
    request = youtube.playlists().insert(
        part="snippet,status",
        body={
            "snippet": {"title": title, "description": description},
            "status": {"privacyStatus": "private"}
        }
    )
    response = request.execute()
    print(f"✅ Created playlist: {title}")
    return response["id"]


def search_video(youtube, query):
    """Search for a video on YouTube and return video ID."""
    request = youtube.search().list(
        part="snippet",
        q=query,
        maxResults=1,
        type="video"
    )
    response = request.execute()
    items = response.get("items")
    if not items:
        return None
    return items[0]["id"]["videoId"]


def add_video_to_playlist(youtube, playlist_id, video_id):
    """Add a video to a YouTube playlist."""
    youtube.playlistItems().insert(
        part="snippet",
        body={
            "snippet": {
                "playlistId": playlist_id,
                "resourceId": {
                    "kind": "youtube#video",
                    "videoId": video_id
                }
            }
        }
    ).execute()


def parse_song_list(file_path):
    """Read songs.txt and extract song names."""
    songs = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if "." in line[:3]:
                line = line.split(".", 1)[1].strip()
            if "-" in line:
                parts = line.rsplit("-", 1)
                song_name = parts[0].strip()
                artist = parts[1].strip()
                songs.append(f"{song_name} - {artist}")
    return songs


# ======================================================
# MAIN SCRIPT
# ======================================================
def main():
    print("🎵 Spotify ➜ YouTube Playlist Converter")

    # Step 1: Spotify playlist
    playlist_url = input("Enter Spotify playlist link: ").strip()
    if not playlist_url:
        print("No URL provided. Exiting.")
        return

    tracks = list_spotify_playlist(playlist_url)
    if not tracks:
        print("No tracks found or failed to fetch playlist.")
        return

    for i, (name, artist) in enumerate(tracks, start=1):
        print(f"{i:03d}. {name} - {artist}")

    save_tracks_to_file(tracks, SONG_LIST_FILE)

    # Step 2: YouTube authentication
    youtube = get_authenticated_service()

    # Step 3: Create new playlist
    playlist_title = input("Enter new YouTube playlist name: ").strip() or "My Playlist"
    playlist_description = input("Enter playlist description: ").strip() or "Created from Spotify"
    playlist_id = create_playlist(youtube, playlist_title, playlist_description)

    # Step 4: Add songs
    songs = parse_song_list(SONG_LIST_FILE)
    print(f"\n🔎 Adding {len(songs)} songs to YouTube playlist...")

    for idx, song in enumerate(songs, 1):
        print(f"{idx:03d}. Searching: {song}")
        video_id = search_video(youtube, song)
        if video_id:
            add_video_to_playlist(youtube, playlist_id, video_id)
            print("     ✅ Added to playlist")
        else:
            print("     ❌ Could not find video")

    print(f"\n✅ All done! Playlist URL: https://www.youtube.com/playlist?list={playlist_id}")


# ======================================================
if __name__ == "__main__":
    try:
        main()
    except HttpError as e:
        print(f"❌ An HTTP error occurred: {e}")
