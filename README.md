# Video Downloader Utility

A command-line utility to download videos from YouTube and other supported sites using yt-dlp.

## Supported Sites

This tool supports 1000+ sites including:
- YouTube (videos and playlists)
- Vimeo
- Twitter/X
- TikTok
- Facebook
- Instagram
- And many more...

Full list: https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md

## Installation

1. Install Python 3.7+ if not already installed

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Optional) Install FFmpeg for audio extraction and format conversion:
   - Ubuntu/Debian: `sudo apt install ffmpeg`
   - macOS: `brew install ffmpeg`
   - Windows: Download from https://ffmpeg.org/download.html

## Usage

### Basic Usage

Download a video in best quality:
```bash
python video_downloader.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Options

```
usage: video_downloader.py [-h] [-o OUTPUT] [-q {best,1080,720,480,360,worst}]
                           [-a] [-p] [-s] [-v] [--info] [--formats] url

positional arguments:
  url                   Video URL to download

optional arguments:
  -h, --help            show help message and exit
  -o, --output OUTPUT   Output directory (default: ./downloads)
  -q, --quality QUALITY Video quality: best, 1080, 720, 480, 360, worst
  -a, --audio-only      Download audio only (as MP3)
  -p, --playlist        Download entire playlist
  -s, --subtitles       Download subtitles if available
  -v, --verbose         Show verbose output
  --info                Show video info without downloading
  --formats             List available formats
```

### Examples

Download in 720p quality:
```bash
python video_downloader.py -q 720 "https://www.youtube.com/watch?v=VIDEO_ID"
```

Download to a specific directory:
```bash
python video_downloader.py -o ~/Videos "https://www.youtube.com/watch?v=VIDEO_ID"
```

Download audio only (MP3):
```bash
python video_downloader.py --audio-only "https://www.youtube.com/watch?v=VIDEO_ID"
```

Download an entire playlist:
```bash
python video_downloader.py --playlist "https://www.youtube.com/playlist?list=PLAYLIST_ID"
```

Download with subtitles:
```bash
python video_downloader.py --subtitles "https://www.youtube.com/watch?v=VIDEO_ID"
```

Show video information without downloading:
```bash
python video_downloader.py --info "https://www.youtube.com/watch?v=VIDEO_ID"
```

List available formats:
```bash
python video_downloader.py --formats "https://www.youtube.com/watch?v=VIDEO_ID"
```

## Programmatic Usage

You can also use the downloader as a Python module:

```python
from video_downloader import download_video, get_video_info

# Download a video
download_video(
    url="https://www.youtube.com/watch?v=VIDEO_ID",
    output_dir="./my_videos",
    quality="720",
    audio_only=False
)

# Get video info
info = get_video_info("https://www.youtube.com/watch?v=VIDEO_ID")
print(info['title'])
```

## License

MIT License
