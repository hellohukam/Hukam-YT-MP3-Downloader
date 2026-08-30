# Hukam YT MP3 Downloader Pro

[![GitHub Release](https://img.shields.io/github/v/release/hellohukam/Hukam-YT-MP3-Downloader?color=27ae60&logo=github)](https://github.com/hellohukam/Hukam-YT-MP3-Downloader/releases)
[![Platform](https://img.shields.io/badge/platform-Windows%20x64-blue.svg)](https://github.com/hellohukam/Hukam-YT-MP3-Downloader/releases)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A robust, high-performance standalone Windows desktop application for downloading audio from YouTube and automatically converting it to pristine 320kbps MP3 format.

---

## Key Features

- **High-Quality Audio Extraction**: Extracts and encodes audio streams directly to 320kbps CBR MP3.
- **Browser Session & Cookie Injection**: Automatically extracts Chrome browser session cookies (`--cookies-from-browser chrome`) to bypass login requirements, bot-checks, and age restrictions.
- **Intelligent Bot Evasion**: Features client fallback mechanisms (iOS, Android, and Web Embedded API clients) to prevent HTTP 403 Forbidden errors.
- **Batch Processing**: Download single tracks or multiple URLs in a single queue.
- **Thread-Safe Modern GUI**: Built with a sleek dark-themed interface, featuring real-time progress indicators, logging console, and emergency STOP control.
- **Standalone Portable Executable**: Zero setup needed — runs immediately on Windows without requiring a Python runtime.

---

## Quick Start (Pre-built Binary)

1. Download the latest `HukamYTDownloader.exe` from the [Releases](https://github.com/hellohukam/Hukam-YT-MP3-Downloader/releases) tab.
2. Ensure `ffmpeg` is available on your system `PATH` (required for MP3 extraction).
3. Launch `HukamYTDownloader.exe`.
4. Paste YouTube video or playlist URLs into the text area (one URL per line).
5. Choose your target output directory.
6. Click **START DOWNLOAD**.

---

## Running from Source

### Prerequisites
- Python 3.10+
- FFmpeg installed and added to PATH

### Installation

```bash
# Clone the repository
git clone https://github.com/hellohukam/Hukam-YT-MP3-Downloader.git
cd Hukam-YT-MP3-Downloader

# Install dependencies
pip install yt-dlp pyinstaller
```

### Run GUI
```bash
python src/main.py
```

---

## Building Standalone Executable

Compile the application into a single portable `.exe` using PyInstaller:

```bash
pyinstaller HukamYTDownloader.spec
```

The resulting executable will be generated in the `dist/` directory.

---

## Technical Stack

- **GUI Framework**: Tkinter / TTK
- **Download Engine**: `yt-dlp`
- **Audio Processing**: FFmpeg
- **Compiler**: PyInstaller

---

## License & Author

Developed and maintained by [hellohukam](https://github.com/hellohukam). Released under the MIT License.
