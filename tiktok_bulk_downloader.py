import yt_dlp
import os
import subprocess

LINKS_FILE = "links.txt"
DOWNLOAD_DIR = "downloads"
FINAL_DIR = "youtube_ready"

# ensure folders exist
os.makedirs(DOWNLOAD_DIR, exist_ok=True)
os.makedirs(FINAL_DIR, exist_ok=True)

ydl_opts = {
    'outtmpl': os.path.join(DOWNLOAD_DIR, '%(uploader)s_%(id)s.%(ext)s'),
    'format': 'bv*+ba/b',  # best video + audio
    'noplaylist': True,
    'quiet': False
}

def convert_for_youtube(input_path):
    filename = os.path.basename(input_path)
    output_path = os.path.join(FINAL_DIR, filename)

    print(f"\nConverting for YouTube: {filename}")

    command = [
        "ffmpeg",
        "-y",
        "-i", input_path,

        # upscale to trigger YouTube high bitrate processing
        "-vf", "scale=2560:1440:flags=lanczos",

        # high quality encode
        "-c:v", "libx264",
        "-preset", "slow",
        "-crf", "16",

        # audio
        "-c:a", "aac",
        "-b:a", "320k",

        output_path
    ]

    subprocess.run(command)

    # delete original after conversion
    if os.path.exists(output_path):
        os.remove(input_path)


def main():
    with open(LINKS_FILE, "r", encoding="utf-8") as file:
        links = [line.strip() for line in file if line.strip()]

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for link in links:
            try:
                print(f"\nDownloading: {link}")

                info = ydl.extract_info(link, download=True)
                filename = ydl.prepare_filename(info)

                convert_for_youtube(filename)

            except Exception as e:
                print(f"Failed: {link}")
                print(e)

if __name__ == "__main__":
    main()
