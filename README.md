# Hukam YT MP3 Downloader Pro

[![GitHub Release](https://img.shields.io/github/v/release/hellohukam/Hukam-YT-MP3-Downloader?color=27ae60&logo=github)](https://github.com/hellohukam/Hukam-YT-MP3-Downloader/releases)
[![Platform](https://img.shields.io/badge/platform-Windows%20x64-blue.svg)](https://github.com/hellohukam/Hukam-YT-MP3-Downloader/releases)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A robust, high-performance standalone Windows desktop application for downloading audio from YouTube and automatically converting it to pristine 320kbps MP3 format.

---

## Key Features

- **High-Quality Audio Extraction**: Extracts and encodes audio streams directly to 320kbps CBR MP3.
- **Flexible Cookie & Session Support**: Supports direct download (no cookies needed by default), exported `cookies.txt` files, and optional browser cookies (Chrome, Edge, Firefox, Brave) with automatic direct fallback if cookies fail or browsers are locked.
- **Intelligent Bot & Lock Resilience**: Gracefully handles locked browser cookie databases or cookie session challenges without halting the download queue.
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
pip install -r requirements.txt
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

## Changelog

### v1.1.0 (Latest)
- **Bug Fix**: Resolved `Could not copy Chrome cookie database` error when Chrome is active or locked on Windows.
- **Configurable Cookies**: Added flexible cookie options: Direct download without cookies (default/recommended), local or custom `cookies.txt` files, and multiple browsers (Chrome, Edge, Firefox, Brave, Opera).
- **Auto-Fallback Engine**: Automatically detects cookie database locks or YouTube session issues and seamlessly retries downloads directly without cookies, preventing queue termination.
- **Extractor Optimization**: Improved audio stream selection for high-fidelity audio extraction (Opus to 320kbps MP3) without JS challenge errors.

---

## Technical Stack

- **GUI Framework**: Tkinter / TTK
- **Download Engine**: `yt-dlp`
- **Audio Processing**: FFmpeg
- **Compiler**: PyInstaller

---

## License & Author

Developed and maintained by [hellohukam](https://github.com/hellohukam). Released under the MIT License.
