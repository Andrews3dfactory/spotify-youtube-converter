# 🎵 Spotify to YouTube Converter (V007)

The **Spotify to YouTube Converter** is a Python script that allows you to automatically convert Spotify playlists into YouTube videos.  
It downloads songs from YouTube based on your Spotify playlist and can manage uploads if desired.  

Perfect for automating music downloads and bridging Spotify playlists with YouTube.

---

## ⚙️ Project Structure

V007/
├── First/
│ ├── spotify_to_youtube.py # Main script linking Spotify songs to YouTube
│ ├── songs.txt # List of songs to process (one per line)
│ ├── client_secret.json # Google API credentials (YouTube OAuth)
│ ├── token.pkl # Stores Google access tokens
│
└── Second/
├── downloader.py # Handles downloading YouTube videos
├── downloader_ytdlp.py # Alternative downloader using yt-dlp


---
