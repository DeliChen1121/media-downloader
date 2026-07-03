# Media Downloader

A lightweight CLI tool to download **MP4 video** or **MP3 audio** from **YouTube** and **Bilibili**.

Built with [yt-dlp](https://github.com/yt-dlp/yt-dlp).

## Features

- Download from YouTube (`youtube.com`, `youtu.be`)
- Download from Bilibili (`bilibili.com`, `b23.tv`)
- Export as MP4 (video) or MP3 (audio)
- Interactive or command-line usage
- Custom output directory

## Requirements

- Python 3.9+
- [ffmpeg](https://ffmpeg.org/) (required for MP3 conversion)

## Installation

### 1. Install Python dependencies

```bash
pip install -r requirements.txt
```

On Windows, you can also run:

```bat
install.bat
```

### 2. Install ffmpeg (for MP3)

**Windows (winget):**

```powershell
winget install Gyan.FFmpeg
```

**macOS (Homebrew):**

```bash
brew install ffmpeg
```

**Linux (Debian/Ubuntu):**

```bash
sudo apt install ffmpeg
```

Restart your terminal after installing ffmpeg so it is available on PATH.

## Usage

### Interactive mode

```bash
python download_media.py
```

You will be prompted for a URL and output format.

### Command-line mode

```bash
# Download MP4 video
python download_media.py "https://www.youtube.com/watch?v=VIDEO_ID" -f mp4

# Download MP3 audio
python download_media.py "https://www.bilibili.com/video/BVxxxxx" -f mp3

# Save to a custom directory
python download_media.py "https://youtu.be/VIDEO_ID" -f mp3 -o "C:\Users\You\Desktop"
```

### Options

| Flag | Description |
|------|-------------|
| `url` | Video URL (optional; prompted if omitted) |
| `-f`, `--format` | Output format: `mp4` or `mp3` |
| `-o`, `--output` | Output directory (default: `downloads`) |

## Examples

```bash
# YouTube MP3
python download_media.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -f mp3

# Bilibili MP4
python download_media.py "https://www.bilibili.com/video/BV1xx411c7mD" -f mp4 -o ./videos
```

## Notes

- Playlist parameters in URLs are ignored; only the single video is downloaded.
- Some Bilibili videos may require login cookies. See the [yt-dlp FAQ](https://github.com/yt-dlp/yt-dlp/wiki/FAQ#how-do-i-pass-cookies-) if you run into access issues.
- Respect copyright and platform terms of service. Use this tool only for content you are allowed to download.

## License

MIT
