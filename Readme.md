# 🎵 Spotify to YouTube Converter (V007)

This Python project connects to Spotify and YouTube to automatically find and download songs from a Spotify playlist, then upload or organize them on YouTube. It includes tools for authentication, downloading, and handling playlists efficiently.

---

## ⚙️ Project Structure

```
V007/
├── First/
│   ├── spotify_to_youtube.py   # Main script that links Spotify songs to YouTube
│   ├── songs.txt               # List of songs to process (one per line)
│   ├── client_secret.json      # Google API credentials (YouTube OAuth)
│   ├── token.pkl               # Stores Google access tokens
└── Second/
    ├── downloader.py           # Handles downloading YouTube videos
    ├── downloader_ytdlp.py     # Alternative downloader using yt-dlp
```

---

## 🔧 Configuration

Before running the scripts, set up your API credentials:

### Spotify

1. Go to the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/).
2. Create an app and get your **Client ID** and **Client Secret**.
3. Add them in the `spotify_to_youtube.py` file under:

   ```python
   SPOTIFY_CLIENT_ID = "YourClientIDHere"
   SPOTIFY_CLIENT_SECRET = "YourClientSecretHere"
   ```

### YouTube (Google API)

1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Enable **YouTube Data API v3**.
3. Download OAuth credentials and save them as `client_secret.json` in the `First/` folder.

### Song List

Add the names of the songs you want to process in `songs.txt`, one per line.

---

## ▶️ How to Run

1. Open a terminal in the project folder.
2. Install dependencies:

   ```bash
   pip install spotipy google-auth google-auth-oauthlib youtube-dl yt-dlp
   ```
3. Run the main script:

   ```bash
   python First/spotify_to_youtube.py
   ```

---

## 💡 Features

* Fetches songs from a Spotify playlist.
* Authenticates with YouTube using OAuth 2.0.
* Downloads songs/videos from YouTube.
* Uses both `youtube-dl` and `yt-dlp` for flexibility.
* Saves access tokens for quicker login next time.

---

## ⚠️ Notes

* Keep your `client_secret.json` and `token.pkl` files private.
* Never upload API keys or OAuth credentials to GitHub.
* Works best with valid Spotify and YouTube API keys.
