import os
import yt_dlp

# Ask for the playlist URL
playlist_url = input("Enter your YouTube or YouTube Music playlist URL: ")

# Folder to save MP3s
save_path = "Downloaded_Music"
os.makedirs(save_path, exist_ok=True)

# yt-dlp options
ydl_opts = {
    "format": "bestaudio/best",
    "outtmpl": os.path.join(save_path, "%(title)s.%(ext)s"),
    "postprocessors": [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": "mp3",
        "preferredquality": "192",
    }],
    "quiet": False,
    "noplaylist": False,
}

# Download playlist
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([playlist_url])

print("\n✅ All songs downloaded as MP3!")
