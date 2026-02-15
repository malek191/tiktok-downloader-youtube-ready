TikTok Bulk Downloader & YouTube Converter
==========================================

This script downloads TikTok videos from a list of links and converts them to 
YouTube-ready MP4 files (highest quality, H.264 video codec, AAC audio codec).

Folder Structure
----------------
tiktok_downloader/
 ├── tiktok_bulk_downloader.py   # This Python script
 ├── links.txt                   # Put TikTok video URLs here (one per line)
 ├── downloads/                  # Temporary folder for downloaded videos
 └── youtube_ready/              # Final YouTube-ready MP4 files

Requirements
------------
1. Python 3.10 or higher
2. yt-dlp library
   Install via: pip install yt-dlp
3. FFmpeg installed and added to system PATH
   Windows: https://www.gyan.dev/ffmpeg/builds/
   Verify: ffmpeg -version

How to Use
----------
1. Open `links.txt` in a text editor.
2. Paste TikTok video URLs, one URL per line.
3. Save `links.txt`.
4. Run the script:

   On Windows PowerShell or CMD:
5. Videos will be downloaded to `downloads/` and automatically converted to 
`youtube_ready/` in high-quality MP4 format.
6. Original downloaded files are deleted after conversion.

Notes
-----
- Conversion scales video to 2560x1440 to trigger YouTube's higher bitrate processing.
- Audio is encoded at 320 kbps AAC for best quality.
- If a video fails to download, it will print an error but continue with the next link.
- Make sure `links.txt` URLs are valid TikTok links.

Optional Tips
-------------
- Use VLC or another media player if Windows cannot play HEVC/bytevc1 videos.
- Keep your yt-dlp up to date to handle TikTok changes: