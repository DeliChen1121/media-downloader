@echo off
echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Checking for ffmpeg...
where ffmpeg >nul 2>&1
if %errorlevel% neq 0 (
    echo ffmpeg is not installed. MP3 downloads require ffmpeg.
    echo Run: winget install Gyan.FFmpeg
) else (
    echo ffmpeg is installed.
)

echo.
echo Setup complete. Usage examples:
echo   python download_media.py "https://www.youtube.com/watch?v=xxxxx"
echo   python download_media.py "https://www.bilibili.com/video/BVxxxxx" -f mp3
