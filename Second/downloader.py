from pytube import Playlist, YouTube
from pydub import AudioSegment
import os

# Ask for the playlist URL
playlist_url = input("Enter your YouTube playlist URL: ")

# Folder to save MP3s
save_path = "Downloaded_Music"
os.makedirs(save_path, exist_ok=True)

# Load the playlist
playlist = Playlist(playlist_url)

print(f"Found {len(playlist.video_urls)} videos in the playlist.")

for video_url in playlist.video_urls:
    try:
        yt = YouTube(video_url)
        print(f"Downloading: {yt.title}")

        # Download the highest quality audio stream
        audio_stream = yt.streams.filter(only_audio=True).first()
        downloaded_file = audio_stream.download(output_path=save_path)

        # Convert to MP3
        mp3_file = os.path.splitext(downloaded_file)[0] + ".mp3"
        AudioSegment.from_file(downloaded_file).export(mp3_file, format="mp3")

        # Remove original file
        os.remove(downloaded_file)

        print(f"Saved as: {mp3_file}\n")

    except Exception as e:
        print(f"Failed to download {video_url}: {e}")

print("All downloads complete!")
