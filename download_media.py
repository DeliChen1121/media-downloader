#!/usr/bin/env python3
"""Download MP4 video or MP3 audio from YouTube and Bilibili."""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

try:
    import yt_dlp
except ImportError:
    print("Missing dependency. Run: pip install -r requirements.txt")
    sys.exit(1)

SUPPORTED_HOSTS = (
    r"(?:www\.)?youtube\.com",
    r"youtu\.be",
    r"(?:www\.)?bilibili\.com",
    r"b23\.tv",
)


def is_supported_url(url: str) -> bool:
    return any(re.search(pattern, url, re.IGNORECASE) for pattern in SUPPORTED_HOSTS)


def check_ffmpeg() -> bool:
    return shutil.which("ffmpeg") is not None


def build_ydl_opts(output_dir: Path, mode: str) -> dict:
    output_template = str(output_dir / "%(title).80B [%(id)s].%(ext)s")

    if mode == "mp4":
        return {
            "format": (
                "bestvideo[ext=mp4]+bestaudio[ext=m4a]/"
                "bestvideo+bestaudio/"
                "best[ext=mp4]/best"
            ),
            "merge_output_format": "mp4",
            "outtmpl": output_template,
            "noplaylist": True,
            "quiet": False,
            "no_warnings": False,
        }

    if mode == "mp3":
        return {
            "format": "bestaudio/best",
            "outtmpl": output_template,
            "noplaylist": True,
            "quiet": False,
            "no_warnings": False,
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ],
        }

    raise ValueError(f"Unsupported format: {mode}")


def download(url: str, output_dir: Path, mode: str) -> None:
    if not is_supported_url(url):
        raise ValueError("Only YouTube and Bilibili URLs are supported")

    if mode == "mp3" and not check_ffmpeg():
        raise RuntimeError(
            "ffmpeg is required for MP3 downloads.\n"
            "On Windows, install with: winget install Gyan.FFmpeg\n"
            "Or download from https://ffmpeg.org/download.html and add it to PATH"
        )

    output_dir.mkdir(parents=True, exist_ok=True)
    opts = build_ydl_opts(output_dir, mode)

    print(f"\nDownloading ({mode.upper()}) ...")
    print(f"Output directory: {output_dir.resolve()}\n")

    with yt_dlp.YoutubeDL(opts) as ydl:
        ydl.download([url])

    print("\nDownload complete.")


def choose_mode_interactive() -> str:
    print("\nChoose output format:")
    print("  1. MP4 (video)")
    print("  2. MP3 (audio only)")
    while True:
        choice = input("Enter 1 or 2: ").strip()
        if choice == "1":
            return "mp4"
        if choice == "2":
            return "mp3"
        print("Invalid input. Please try again.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Download MP4 or MP3 from YouTube and Bilibili"
    )
    parser.add_argument("url", nargs="?", help="Video URL")
    parser.add_argument(
        "-f",
        "--format",
        choices=["mp4", "mp3"],
        help="Output format: mp4 or mp3",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="downloads",
        help="Output directory (default: downloads)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    url = args.url
    if not url:
        url = input("Enter a YouTube or Bilibili URL: ").strip()

    if not url:
        print("Error: No URL provided")
        return 1

    mode = args.format or choose_mode_interactive()
    output_dir = Path(args.output)

    try:
        download(url, output_dir, mode)
    except Exception as exc:
        print(f"\nDownload failed: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
