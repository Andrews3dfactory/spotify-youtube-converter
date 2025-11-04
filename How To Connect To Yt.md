# How to Connect Your Script to YouTube

To run the Spotify to YouTube Converter script, you need to provide your own Google OAuth credentials. Follow these steps carefully.

---

## 1️⃣ Create a Google Cloud Project

1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Click **Select a project → New Project**.
3. Give it a name (e.g., `My YouTube Script`) and click **Create**.

## 2️⃣ Enable YouTube Data API v3

1. In your project, go to **APIs & Services → Library**.
2. Search for **YouTube Data API v3** and click **Enable**.

## 3️⃣ Create OAuth 2.0 Credentials

1. Go to **APIs & Services → Credentials → Create Credentials → OAuth Client ID**.
2. Select **Desktop App** as the application type.
3. Name it (e.g., `YT Spotify Script`) and click **Create**.
4. Download the JSON file and rename it to `client_secret.json`.

## 4️⃣ Place the File

1. Put the `client_secret.json` file inside the `First/` folder of the project.

## 5️⃣ Run the Script

1. Open a terminal in the project folder.

2. Make sure dependencies are installed:

   ```bash
   pip install spotipy google-auth google-auth-oauthlib youtube-dl yt-dlp
   ```

3. Run the main script:

   ```bash
   python First/spotify_to_youtube.py
   ```

4. The first time, a browser window will open asking you to sign in to your Google account and authorize the app.

5. After signing in, the script will save an access token (`token.pkl`) for future use.

## ⚠️ Important Notes

* **Do not share your `client_secret.json` or `token.pkl` files publicly.**
* Each user should create their own Google OAuth credentials.
* Using your own credentials ensures everyone runs the app safely.

---

By following these steps, anyone can connect the script to their YouTube account without needing your private credentials.
