# Hukam YT MP3 Downloader Pro

A robust, standalone desktop application for downloading high-quality (320kbps) MP3 audio from YouTube.

## Features
* **Browser Session Injection:** Uses local Chrome cookies (`--cookies-from-browser chrome`) to bypass login requirements or age restrictions.
* **Intelligent Bot Evasion:** Automatically falls back to iOS, Android, and Web Embedded API clients to avoid 403 blocks.
* **Auto MP3 Conversion:** Employs FFmpeg in the background to automatically convert streams to high-quality 320kbps MP3s.
* **Thread-Safe GUI:** Beautiful dark-mode user interface, complete with progress bars and an emergency STOP button.
* **Standalone Execution:** Fully compiled `.exe` — no Python installation required!

## Usage
1. Open `HukamYTDownloader.exe`.
2. Paste one or more YouTube URLs (one per line).
3. Select an output folder.
4. Click **START DOWNLOAD**.
5. Wait for the audio extraction and conversion to finish!

## Developer Notes
Built with PyInstaller, `yt-dlp`, and `tkinter`. Ensure `ffmpeg` is available on the system PATH for audio extraction to succeed.
